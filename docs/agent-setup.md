# Agent setup: environment, keys, and configuration

Everything a coding agent needs to run this repo end to end. Read this first, then `docs/coding-agent-prompt.md` for the mission and the DDW rules.

## Environment

```bash
git clone https://github.com/Vi-Sri/ddw-gi-research-ideas.git
cd ddw-gi-research-ideas
python3 -m venv .venv && source .venv/bin/activate
pip install numpy pandas pyarrow matplotlib statsmodels scipy \
            google-cloud-bigquery pandas-gbq db-dtypes \
            openai anthropic requests
```

- `pyarrow` is required for the parquet shards (WildChat, LMSYS, NSDUH).
- `google-cloud-bigquery` + `pandas-gbq` for the MIMIC-IV BigQuery route (see `docs/data-access/mimic-bigquery.md`).
- `openai` / `anthropic`: install the one matching the key you were given (both is fine).

## Keys and credentials

| Key / credential | Where it goes | What it unlocks |
|---|---|---|
| `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` | env var (`export OPENAI_API_KEY=sk-...`) | The paired-prompt LLM experiments (`docs/llm-experiments.md`). Owner provides the key; total cost per full run is small (see that doc's budget note) |
| Google auth for BigQuery | `gcloud auth application-default login` as **srinivasvishal7@gmail.com**, then `gcloud config set project <your-gcp-project>` | Querying `physionet-data.mimiciv_v3_1_hosp` / `_icu`. Access already granted to that Google account (1 Dec 2026). Queries bill to your GCP project; free tier = 1 TB/month |
| PhysioNet login (username `srinivasvishal7`) | PhysioNet site / wget `--user` for direct file downloads | MIMIC-IV files, MIMIC-IV-Note, MIMIC-IV-ED, eICU. Credentialed + DUA signed |
| GitHub | agent commits locally; pushes are handled by the owner's Instinct via a stored token | `git commit` to `main` freely; do not invent tokens |

No other keys are needed: FAERS, NHAMCS, WONDER, nClimDiv, CMS files, WildChat and the Kaggle bowel-sounds sets are already mirrored (links below) and need no credentials to read from Drive.

## Where the data is

1. **Drive mirror (default for everything pullable).** Every dataset with its exact Drive folder link, part names and rejoin commands is in `docs/dataset-links.md`. Large files are split into 24 MB parts named `<file>.partNN`; rejoin with `cat <file>.part* > <file>` before use.
2. **BigQuery (default for MIMIC-IV analysis).** See `docs/data-access/mimic-bigquery.md` - datasets, dialect notes, cohort example queries.
3. **Full access routes** (public sources, credentialed sources, application routes) are in `docs/data-access/README.md`.

## Hard rules

- Never commit patient-level data (MIMIC extracts, case-level FAERS pulls beyond public aggregates) or the raw NY DFS CSV to this public repo. Aggregates, counts and figures only.
- Null results are fine: report them with full methods and name the dataset that could settle the question.
- DDW submission rules (deadline, character limits, image rules, abbreviation cap) are in `docs/coding-agent-prompt.md` - verified from ddw.org on 1 Dec 2026.
- Breadth: analyze every idea, no pre-picked winners; evidence strength decides which abstracts get submitted.
