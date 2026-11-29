# ai-03: how much of GI's literature is AI-written?

- `code/fetch_pubmed.py`: samples up to 200 abstracts per journal-year from
  10 GI journals, 2015-2026 (PubMed E-utilities, no key; resumable).
- `code/analyze_vocab.py`: marker-word counts using the 410 style words from
  Kobak et al. (Science Advances 2025) excess-vocabulary list.
- Results: `results/by_year.csv`, `word_lift.csv`,
  `signature_per_million_by_year.csv`; figures 1-4.
- Headline: signature LLM words per million: 473 (2019) -> 1,716 (2025).
