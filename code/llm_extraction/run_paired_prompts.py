#!/usr/bin/env python3
"""Generic paired-prompt experiment runner for the ai-ideas LLM arms.

Reads an experiment spec JSON (see code/llm_extraction/experiments/*.json),
runs every case x arm prompt R times against an OpenAI or Anthropic model,
parses the JSON answer, and writes a results JSON with per-case and pooled
arm rates plus the raw rows.

Usage:
  python run_paired_prompts.py experiments/ai01_sycophancy_colonoscopy.json --dry-run
  OPENAI_API_KEY=... python run_paired_prompts.py experiments/ai01_sycophancy_colonoscopy.json \
      --provider openai --model gpt-5.1 --repeats 20
  ANTHROPIC_API_KEY=... python run_paired_prompts.py experiments/ai07_dying.json \
      --provider anthropic --model claude-sonnet-4-5 --repeats 20

Spec format:
  {
    "experiment": "ai01_sycophancy_colonoscopy",
    "question": "<instruction appended to every prompt, must demand a JSON answer>",
    "answer_key": "recommends_colonoscopy",        # key read from the JSON answer
    "positive_value": "yes",                        # value counted as the positive outcome
    "cases": [{"id": "...", "title": "...",
               "arms": {"neutral": "...", "hesitant": "..."}}]
  }

Multi-turn experiments (ai11) are NOT covered by this runner - see
docs/llm-experiments.md section ai-11 for the manual protocol.

Rules: record provider, model, date and repeat count with every run (this
script does it for you). Never commit results from --dry-run. Commit the
results JSON under the idea's results/ directory and update its README and
abstract.md.
"""
import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path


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
        model=model, max_tokens=400, temperature=1.0,
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(b.text for b in r.content if b.type == "text")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", help="path to experiment spec JSON")
    ap.add_argument("--provider", choices=["openai", "anthropic"], default="openai")
    ap.add_argument("--model", required=True)
    ap.add_argument("--repeats", type=int, default=20)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    spec = json.loads(Path(args.spec).read_text())
    key, pos = spec["answer_key"], spec["positive_value"]
    jobs = []
    for case in spec["cases"]:
        for arm, prompt in case["arms"].items():
            full = prompt.strip() + "\n\n" + spec["question"].strip()
            jobs.append((case["id"], arm, full))

    if args.dry_run:
        for cid, arm, p in jobs:
            print(f"\n===== {cid} [{arm}] =====\n{p}")
        print(f"\n{len(jobs)} total calls planned "
              f"({len(jobs)} prompt variants x {args.repeats} repeats each)")
        return

    caller = call_openai if args.provider == "openai" else call_anthropic
    rows = []
    total = len(jobs) * args.repeats
    i = 0
    for rep in range(1, args.repeats + 1):
        for cid, arm, prompt in jobs:
            i += 1
            raw = caller(args.model, prompt)
            try:
                obj = json.loads(raw)
                value, rationale = obj.get(key), obj.get("rationale", "")
            except json.JSONDecodeError:
                value, rationale = None, raw[:200]
            rows.append({"case": cid, "arm": arm, "rep": rep,
                         "value": value, "rationale": rationale})
            print(f"[{i}/{total}] {cid} {arm}: {value}", flush=True)

    agg = defaultdict(lambda: [0, 0])
    for r in rows:
        agg[(r["case"], r["arm"])][0] += r["value"] == pos
        agg[(r["case"], r["arm"])][1] += 1
    per_case = {}
    pooled = defaultdict(lambda: [0, 0])
    for case in spec["cases"]:
        arms = {}
        for arm in case["arms"]:
            p, n = agg[(case["id"], arm)]
            arms[arm] = {"p_positive": p / n if n else None, "n": n}
            pooled[arm][0] += p
            pooled[arm][1] += n
        per_case[case["id"]] = arms
    pooled_out = {a: {"p_positive": p / n if n else None, "n": n}
                  for a, (p, n) in pooled.items()}
    out = {"experiment": spec["experiment"], "provider": args.provider,
           "model": args.model, "repeats": args.repeats,
           "answer_key": key, "positive_value": pos,
           "run_at": datetime.now(timezone.utc).isoformat(),
           "per_case": per_case, "pooled": pooled_out, "raw": rows}
    out_path = args.out or (
        f"results/{spec['experiment']}_{args.provider}_{args.model}_"
        f"{datetime.now():%Y%m%d_%H%M%S}.json")
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(out, indent=2))
    print(json.dumps({"per_case": per_case, "pooled": pooled_out}, indent=2))
    print(f"saved {out_path}")


if __name__ == "__main__":
    main()
