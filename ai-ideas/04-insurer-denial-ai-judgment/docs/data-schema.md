# ny_dfs_external_appeals_digestive_GI_metadata.csv schema

One row per closed external appeal. Source: https://www.dfs.ny.gov/public-appeal/search
(diagnosis filter: Digestive System/ Gastrointestinal), scraped 2026-11-28;
6,812 of 6,845 listed cases loaded (33 case pages failed to load).

Columns: Case Number (e.g. 201810-111285; case page is
https://www.dfs.ny.gov/public-appeals/case-number-<number>), Decision Year
(2019-2026, 2026 partial), Diagnosis (slash-joined categories, always
includes Digestive System/ Gastrointestinal), Treatment (service category),
Appeal Type (Medical necessity / Formulary Exception /
Experimental/Investigational / Step Therapy), Decision (Upheld / Overturned /
Overturned in Part), Health Plan, Coverage Type, Gender, Age Range,
Appeal Agent (external review organization).

The case pages hold metadata only: no clinical narrative, no drug names.
