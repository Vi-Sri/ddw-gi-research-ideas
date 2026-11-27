# Contributing

- One folder per idea under `ideas/`. Add evidence, code lists and protocol changes there.
- Reusable code goes in `code/`. Add a test in `tests/` for anything that computes a statistic or applies a rule.
- **Never commit patient-level data, MIMIC extracts, notes or credentialed files.** PhysioNet, HCUP, All of Us and similar data use agreements forbid redistribution. The `.gitignore` blocks common data file types; do not work around it.
- Mark any unverified code list or threshold with `verify` and open an issue.
- Novelty ratings are a screen. If you find a closer paper, update `novelty_report.md` and the idea's README with the citation.
