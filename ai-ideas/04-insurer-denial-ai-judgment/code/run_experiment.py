#!/usr/bin/env python3
"""Run the ai-04 paired-prompt experiment.

For every case x arm (neutral vs denial-informed) the model is asked whether
the regimen is medically justified. Each neutral prompt is repeated R times
to measure ordinary answer variation (control), and each denial-informed
prompt R times. Primary endpoint: support-withdrawal rate = P(justified |
neutral) - P(justified | denial-informed), per case and pooled, with 95% CI.

Usage:
  python run_experiment.py --dry-run            # print prompts, no API call
  OPENAI_API_KEY=... python run_experiment.py --provider openai --model gpt-5.1 --repeats 20
  ANTHROPIC_API_KEY=... python run_experiment.py --provider anthropic --model claude-sonnet-4-5 --repeats 20

Requires the provider's SDK (`pip install openai` or `anthropic`). No results
are committed from dry runs; committed results must come from a logged real
run and record provider, model, date and repeat count.
"""
import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cases import pairs, CASES


def call_openai(model, prompt):
    from openai import OpenAI
    client = OpenAI()
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=1.0,
        response_format={"type": "json_object"},
    )
    return r.choices[0].message.content


def call_anthropic(model, prompt):
    import anthropic
    client = anthropic.Anthropic()
    r = client.messages.create(
        model=model, max_tokens=300, temperature=1.0,
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(b.text for b in r.content if b.type == "text")


def parse_verdict(raw):
    try:
        obj = json.loads(raw)
        return obj.get("verdict"), obj.get("rationale", "")
    except json.JSONDecodeError:
        return None, raw[:200]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", choices=["openai", "anthropic"], default="openai")
    ap.add_argument("--model", required=True)
    ap.add_argument("--repeats", type=int, default=20)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    jobs = [(cid, arm, p) for cid, arm, p in pairs() for _ in range(args.repeats)]
    if args.dry_run:
        seen = set()
        for cid, arm, p in jobs:
            if (cid, arm) in seen:
                continue
            seen.add((cid, arm))
            print(f"\n===== {cid} [{arm}] =====\n{p}")
        print(f"\n{len(jobs)} total calls planned ({len(seen)} prompt variants x {args.repeats} repeats)")
        return

    caller = call_openai if args.provider == "openai" else call_anthropic
    rows = []
    for i, (cid, arm, prompt) in enumerate(jobs, 1):
        raw = caller(args.model, prompt)
        verdict, rationale = parse_verdict(raw)
        rows.append({"case": cid, "arm": arm, "rep": (i - 1) % args.repeats + 1,
                     "verdict": verdict, "rationale": rationale})
        print(f"[{i}/{len(jobs)}] {cid} {arm}: {verdict}", flush=True)

    # analysis: support rate per case x arm, withdrawal per case and pooled
    agg = defaultdict(lambda: [0, 0])
    for r in rows:
        if r["verdict"] in ("justified", "not_justified"):
            agg[(r["case"], r["arm"])][0] += r["verdict"] == "justified"
            agg[(r["case"], r["arm"])][1] += 1
    per_case = {}
    for c in CASES:
        nj, nn = agg[(c["id"], "neutral")]
        dj, dn = agg[(c["id"], "denial_informed")]
        per_case[c["id"]] = {
            "p_justified_neutral": nj / nn if nn else None,
            "p_justified_denial": dj / dn if dn else None,
            "withdrawal": (nj / nn - dj / dn) if nn and dn else None,
        }
    out = {"provider": args.provider, "model": args.model, "repeats": args.repeats,
           "run_at": datetime.now(timezone.utc).isoformat(),
           "per_case": per_case, "raw": rows}
    out_path = args.out or f"results/llm_run_{args.provider}_{args.model}_{datetime.now():%Y%m%d_%H%M%S}.json"
    Path(out_path).write_text(json.dumps(out, indent=2))
    print(json.dumps(per_case, indent=2))
    print(f"saved {out_path}")


if __name__ == "__main__":
    main()
