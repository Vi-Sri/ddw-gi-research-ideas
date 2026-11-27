# Data access guide

Time and steps are typical; check each source for current rules.

| Source | Steps | Typical wait | Cost | Notes |
|---|---|---|---|---|
| MIMIC-IV / MIMIC-IV-Note | Create PhysioNet account, complete CITI "Data or Specimens Only Research", sign the DUA, request access | Days | Free | No redistribution. LLM use restricted: no commercial APIs without PhysioNet-compliant terms |
| eICU-CRD | Same PhysioNet credentialing | Days | Free | Limited code-status data |
| FAERS | Download quarterly ASCII files from FDA, or use openFDA | None | Free | Public |
| CMS Part B by Provider and Service | Download from data.cms.gov | None | Free | Public |
| CDC WONDER | Use the web query tool | None | Free | Small counts suppressed |
| NOAA nClimDiv / PRISM / ERA5 | Download gridded or county temperature files | None | Free | Public |
| All of Us | Register as researcher, complete training, sign DUA, work in the Researcher Workbench | Weeks | Free (workspace compute costs) | Output cell counts under 20 suppressed |
| HCUP NIS / NEDS / NRD | Complete HCUP DUA training, purchase files | 1-2 weeks | Paid per year | Use survey weights |
| UNOS / SRTR | Submit a data request | Weeks to months | Varies | Check variable dictionary first |
| NLST (NCI CDAS) | Submit a project request | Weeks | Free | Imaging is separate from clinical data |
| TriNetX / Epic Cosmos / Truveta | Institutional license | Depends on institution | Institutional | Cohort queries, limited export |
| Optum / MarketScan / Premier / Komodo | Institutional license or collaborator | Weeks | Paid | |
| VA CDW | VA research approval | Months | Internal | Veteran population |
| Medicaid T-MSIS (TAF) | Request through CMS/ResDAC | Months | Paid | Plan early |

Keep all patient-level data out of this repository.
