# ai-03 — The AI-written abstract: how much of GI's own literature is now written by AI?

**Status: analysis complete on a 22,752-abstract corpus.**

## Draft abstract (DDW)

**Title:** Large-language-model vocabulary has tripled in gastroenterology's journals: excess-vocabulary analysis of 22,752 abstracts across 10 GI journals, 2015-2026

**Background:** LLM-assisted writing is known to have changed the vocabulary of biomedical literature overall (Kobak et al., Science Advances 2025 identified a signature "excess vocabulary" across PubMed). How deeply this has penetrated gastroenterology's own journals is unknown.

**Methods:** We sampled up to 200 abstracts per journal-year from 10 leading GI, hepatology and endoscopy journals (Gastroenterology, Gut, Gastrointestinal Endoscopy, Clinical Gastroenterology and Hepatology, American Journal of Gastroenterology, Hepatology, Endoscopy, Alimentary Pharmacology & Therapeutics, Journal of Crohn's & Colitis, Inflammatory Bowel Diseases), 2015-2026, via PubMed E-utilities (n=22,752 abstracts). We counted occurrences of 410 style marker words from the published excess-vocabulary list, and defined a signature subset of 261 markers that were rare in 2019-21 (<10 per million words) to isolate post-ChatGPT change.

**Results:** Overall marker density rose from 52.5 per 1,000 words in 2019 to 68.2 in 2026 (+30%). Signature-word density was flat 2015-2021 (473-589 per million), then climbed steeply after November 2022: 711 (2022), 741 (2023), 1,228 (2024), 1,716 per million (2025) - a 2.8-fold rise in 2024-25 vs 2019-21 and 3.4-fold from 2019 to 2025. The fastest-rising words in GI abstracts (2024-25 vs 2019-21) were "underscores" (1.4 to 28.9 per million, ~20x), "elevate" (2.9 to 50.9, ~18x), "transformative", "delve", "showcases" and "crafted" (all near-zero before 2023). The inflection was visible in all 10 journals.

**Conclusions:** LLM-style writing has penetrated gastroenterology's literature rapidly and uniformly since 2023, with signature-word use roughly tripling. Journals, reviewers and readers should treat AI-assistance disclosure as routine, and studies of "AI vs human" medical writing in GI must now contend with a literature that is already substantially AI-influenced. This also supplies the control corpus for detecting undisclosed AI text in meeting abstracts - including DDW's own.

## Reproduce

```
python code/fetch_pubmed.py 200     # ~6 min, no API key; resumable
python code/analyze_vocab.py        # results/*.csv + figures/
```

Corpus: /tmp/data/pubmed_gi.jsonl (not committed; regenerate with fetch_pubmed.py).
Word list: berenslab/llm-excess-vocab results/excess_words.csv (Kobak et al. 2025).
