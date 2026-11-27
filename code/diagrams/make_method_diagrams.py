"""One methodology diagram per idea, plus a design overview and a data-access route map.
Run: python code/diagrams/make_method_diagrams.py   (needs matplotlib)
Output: docs/figures/methods/*.png. Schematic only: no data. Content mirrors each ideas/NN-*/methodology.md."""
import os, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
OUT = os.path.join(ROOT, "docs", "figures", "methods")
os.makedirs(OUT, exist_ok=True)
HEAD = ["1 Population / data", "2 Exposure / strategy", "3 Analysis", "4 Outcomes", "5 Checks"]
COL = ["#eef3fb", "#e8f0e0", "#fff4d6", "#f3e8fb", "#fde8e8"]

# slug, short title, design, [population, exposure, analysis, outcomes, checks], pitfalls, first steps
SPECS = [
 ("01-lactulose-hypernatremia-he", "Idea 1: lactulose, hypernatremia, HE mortality", "Retrospective cohort, time-varying exposure",
  ["Adults, cirrhosis + HE,\nreceived lactulose\n(MIMIC-IV)", "Sodium >=145 and >=150\nafter lactulose start\n(time-varying)", "Time-varying Cox, then\nmarginal structural model\n(MELD-Na, infection, AKI)", "In-hospital death", "Exclude high Na at admit;\n48 h landmark;\ncumulative lactulose dose"],
  "Reverse causation, irregular Na timing,\nfree water not captured, overlap with Rao 2025", "Read Rao 2025 > build cohort > define Na windows > Cox > MSM"),
 ("02-ibd-after-il17-il13-biologics-faers", "Idea 2: new-onset IBD after IL-17/IL-13 biologics", "Pharmacovigilance disproportionality (FAERS)",
  ["FAERS 2023Q4 onward,\ndedup by CASEID\n(derm indications)", "Target: bimekizumab,\nIL-13 agents vs IL-17A,\nIL-23 comparators", "ROR, PRR, IC with 95% CI;\ntime-to-onset\n(EVENT_DT vs start)", "MedDRA PTs: Crohn,\nUC, colitis, IBD", "Drop pre-existing IBD;\ndrop concomitant biologics;\nreport raw counts"],
  "Stimulated reporting, Weber effect,\nsmall counts, no incidence", "Download FAERS > drug dictionary > disproportionality > time-to-onset"),
 ("03-amitriptyline-ibs-older-adults", "Idea 3: low-dose amitriptyline in IBS, age 65+", "New-user active-comparator cohort",
  ["IBS, age 65+\n(All of Us Workbench)\nexclude IBD, celiac", "Amitriptyline 10-25 mg\nvs dicyclomine or SSRI\n(pick by sample size)", "Propensity weighting;\nCox or Poisson;\nE-values", "Falls, fractures,\narrhythmia, delirium\n(90 and 180 days)", "Cell counts under 20\nsuppressed; negative\ncontrol outcomes"],
  "Cohort may be too small, dose hard to\nrecover, falls under-coded", "Count cohort > pick comparator > code lists > weighted models"),
 ("04-ugib-hb-thresholds-cad", "Idea 4: Hb thresholds 7/8/9 in UGIB with CAD", "Target-trial emulation, clone-censor-weight",
  ["Adults with UGIB + CAD\n(MIMIC-IV hosp + ED)", "Three strategies:\ntransfuse at Hb <7, <8, <9\n(clone each patient)", "Censor on deviation;\ninverse probability of\ncensoring weights", "MI, rebleeding,\n30-day death", "Time-varying confounders\n(Hb trend, hemodynamics,\nanticoagulants)"],
  "Confounding by indication, troponin ordering\ndrives MI, Hb sampling frequency", "Count eligible > check Hb frequency > write protocol > CCW"),
 ("05-aclf-2026-grade-vs-easl-clif", "Idea 5: 2026 ACLF grade vs EASL-CLIF at listing", "Prognostic comparison with competing risks",
  ["Listed adults with cirrhosis\n(UNOS/SRTR STAR files)", "Classify ACLF two ways:\n2026 global definition vs\nEASL-CLIF", "C-statistic, time-dependent\nAUC, calibration, NRI;\nFine-Gray", "Waitlist death,\npost-transplant survival", "Count how many can\nbe classified at all"],
  "Missing vent, pressor, dialysis, HE grade;\nsnapshot at listing; definition is new", "Read Oct 30 2026 definition > map to STAR > estimate coverage"),
 ("06-adhd-stimulants-ischemic-colitis", "Idea 6: ADHD stimulants and ischemic colitis, under 50", "New-user cohort, matched",
  ["Adults 18-49, no prior\nischemic colitis\n(TriNetX or claims)", "Amphetamine or\nmethylphenidate vs\nnon-users or atomoxetine", "Propensity matching;\nCox for time to event;\nstratify by agent, dose", "Ischemic colitis\n(K55.0x, verify)\nwith confirmation", "Negative-control outcomes;\nFAERS cross-check"],
  "Rare outcome, claims misclassification,\ncocaine and constipation drugs", "Count events > code lists > matched cohort > FAERS check"),
 ("07-ed-opioids-dgbi", "Idea 7: ED opioids for DGBI pain flares", "Retrospective cohort with weighting",
  ["Opioid-naive adults,\nED visit for DGBI flare\n(NEDS + claims fills)", "Opioid given or\nprescribed at the visit\nvs not", "Propensity or overlap\nweighting; Poisson or\nlogistic", "Persistent use (fills\nat 90-180 d);\n30-day ED return", "Vary persistence\ndefinitions; stratify by\ndiagnosis"],
  "ED-given opioids invisible in outpatient\nclaims, heterogeneous DGBI coding", "Pick source with ED + fills > define naive > define persistence"),
 ("08-jak-estrogen-vte-ibd", "Idea 8: JAK inhibitor plus estrogen, VTE in IBD", "Matched cohort (feasibility-gated)",
  ["Women with IBD starting\na JAK inhibitor\n(TriNetX or claims)", "Concurrent estrogen\nvs none", "Match on age, BMI, activity,\nsteroids, prior VTE;\nadditive interaction", "VTE", "Count exposed first;\nif under ~50, go\ndescriptive or FAERS"],
  "Likely underpowered, IBD activity itself\nraises VTE, contraceptive type unclear", "Count exposed > reframe if small > matched cohort"),
 ("09-bisphosphonate-cirrhosis-varices", "Idea 9: oral bisphosphonate vs IV zoledronate in varices", "Active-comparator new-user cohort",
  ["Cirrhosis with varices\n(TriNetX, claims, VA CDW)", "Oral bisphosphonate\nvs IV zoledronate\n(new users)", "Propensity weighting;\nCox; competing risk\nof death", "Variceal bleed,\nulcer, fracture", "Stratify by variceal\nsize or banding\nif available"],
  "Few IV users, varix size rarely coded,\nosteoporosis severity confounds", "Read Aug 2026 paper > count IV users > decide viability"),
 ("10-early-rifaximin-first-he", "Idea 10: rifaximin at the first HE episode", "Cohort with immortal-time handling",
  ["First HE hospitalization\non lactulose\n(VA CDW or claims)", "Rifaximin within 30 d\nof discharge vs not", "Describe prescribing;\nweighting; landmark or\ntime-varying exposure", "HE readmission,\ndeath", "Landmark analysis;\nsite and insurance\nadjustment"],
  "Immortal time, indication bias,\nunobserved HE grade, cost drives use", "Define first HE > count early starts > landmark analysis"),
 ("11-cefepime-vs-piptazo-cirrhosis", "Idea 11: cefepime vs pip-tazo in cirrhosis", "Active-comparator cohort",
  ["Hospitalized cirrhosis,\nempiric cefepime or pip-tazo\n(MIMIC-IV, Premier)", "Cefepime vs pip-tazo\n(handle concurrent\nvancomycin)", "Weight on infection source,\nMELD, baseline HE and\ncreatinine; Cox/logistic", "New HE, AKI (KDIGO),\ndeath at 7 and 14 days", "Negative-control\noutcome"],
  "Confounding by infection and renal function,\nvancomycin drives AKI signal, HE detection bias", "Define cohort > handle vancomycin > weighted analysis"),
 ("12-post-albumin-aki-urine-output", "Idea 12: 24 h after albumin in cirrhosis AKI", "Prediction cohort",
  ["Cirrhosis + AKI given\nalbumin (MIMIC-IV)", "Urine output and\noxygen need at 24 h", "Logistic or Cox; ROC and\ndecision curve for urine\noutput thresholds", "AKI recovery,\nrespiratory\ndeterioration", "Congestion from imaging\nNLP or O2 need;\nsmall-cohort check"],
  "Congestion poorly captured, urine output\ncharting varies, small cohort", "Count patients > check congestion proxies > pilot predictors"),
 ("13-ai-deskilling-vs-cade-model", "Idea 13: AI deskilling vs CADe, US model", "Microsimulation / Markov model",
  ["Simulated US screening\ncohort\n(published parameters)", "Scenarios: no CADe,\nCADe no deskilling,\nCADe + deskilling", "Probabilistic sensitivity\nanalysis on ADR change and\ndeskilling size", "Interval cancers, CRC\ndeaths, extra surveillance\nper 100,000", "Threshold analysis:\ndeskilling size that\ncancels benefit"],
  "Deskilling effect from few studies,\nADR to interval-cancer link, calibration", "Extract effect sizes > pick model > scenario grid > threshold"),
 ("14-lung-screening-ct-liver", "Idea 14: lung screening CT as liver screening", "Imaging biomarker cohort with competing risks",
  ["NLST participants whose\nchest CT covers liver\nand spleen (CDAS)", "Liver attenuation, spleen\nvolume, surface nodularity\n(TotalSegmentator)", "Cox with competing risks\n(lung cancer, CV death);\nnet benefit vs FIB-4", "Liver-related death", "Stratify by alcohol\nand BMI; pilot on a\nsample first"],
  "Few liver deaths, liver may be cut off,\nheavy competing mortality", "Submit CDAS request > count liver deaths > pilot segmentation"),
 ("15-heat-cirrhosis-he-mortality", "Idea 15: extreme heat and cirrhosis/HE deaths", "Time series / case-crossover, DLNM",
  ["County or state by month\n(CDC WONDER + NOAA)", "Heat anomaly or\nextreme-heat days", "Distributed-lag nonlinear\nPoisson or quasi-Poisson", "Deaths with cirrhosis\nor HE (code list: verify)", "Seasonality, year,\npopulation; effect\nmodification by region, age"],
  "Small-count suppression, ecological fallacy,\ninconsistent HE coding", "Check suppression > state-month or restricted data > fit DLNM"),
 ("16-llm-metald-reclassification", "Idea 16: MASLD vs MetALD with an LLM", "Information extraction + reclassification",
  ["Steatotic liver disease\npatients\n(MIMIC-IV + Note)", "LLM reads alcohol use\n(drinks or grams/week)\nfrom notes", "Reclassify MASLD vs MetALD\n(2023 thresholds, verify);\nCox or logistic", "Outcomes by\nreclassified group", "Hand-label 200-300 notes;\nprecision, recall, kappa;\ncutoff sensitivity"],
  "Alcohol history missing or vague; must use\nlocal or compliant model on MIMIC notes", "Confirm PhysioNet LLM rules > annotate > validate > compare"),
 ("17-avoidable-ercp-llm-asge", "Idea 17: avoidable ERCP via LLM + ASGE 2019 (starred)", "LLM extraction + rule-based risk strata",
  ["ERCP for suspected\nCBD stones\n(MIMIC-IV + Note + ED)", "LLM + rules extract imaging,\nbilirubin, LFTs, age,\ncholangitis; ASGE strata", "Compare LLM vs clinician\nlabels; logistic model for\npredictors of avoidable ERCP", "Share low-risk ERCPs,\nstone-negative rate,\npancreatitis", "Hand-labelled validation\nset; local model only"],
  "Pre-ERCP imaging not always in notes,\nlab timing, single center", "Read Caliskan 2026 > cohort size > ASGE rules > validate LLM"),
 ("18-nis-biliary-drainage-update", "Idea 18: NIS 2016-2023 biliary drainage", "Serial cross-section, survey-weighted",
  ["NIS discharges with\nbiliary drainage\n(2016-2023)", "Route: ERCP, EUS-guided,\npercutaneous\n(code list: verify)", "Survey-weighted trends\n(joinpoint); multivariable;\npropensity for route", "Mortality, LOS, cost,\ncomplications", "Validate EUS code list\nagainst state data or\nchart review"],
  "No clean EUS-guided code, rescue after\nfailed ERCP indistinguishable", "Build + validate codes > weighted counts > trends"),
 ("19-iv-iron-billing-medicare", "Idea 19: IV iron billing after the FCM vs FDI trial", "Interrupted time series, annual data",
  ["CMS Part B by Provider\nand Service, GI specialty\n(public CSV)", "Formulation share per\ngram of iron: FCM vs FDI\n(HCPCS codes: verify)", "Segmented regression\nby year; control with\nother specialties", "Share of IV iron\nbilled by formulation", "Few time points;\nSept 2026 FDA warning\noverlaps"],
  "Annual data, no IBD diagnosis in claims,\nlatest year may predate the effect", "Download years > confirm HCPCS > plot share > segmented fit"),
 ("20-terlipressin-uptake-us-hospitals", "Idea 20: terlipressin uptake after FDA approval", "Hospital-level cross-section and trend",
  ["HRS-AKI admissions\n(Premier PHD)", "Terlipressin vs midodrine/\noctreotide vs\nnorepinephrine", "Quarterly hospital rates;\nmixed-effects logistic", "Uptake by hospital\ntype and transplant\nstatus", "Exclude contraindicated\n(hypoxia, ACLF grade 3)"],
  "HRS-AKI coding imprecise, true eligibility\nlimited, formulary and price changes", "Read Harmony + 2026 survey > define cohort > uptake by hospital"),
 ("21-early-tips-baveno-vii-uptake", "Idea 21: early TIPS in the Baveno VII era", "Serial cross-section, before/after 2022",
  ["Variceal bleeding in\ncirrhosis (NIS/NRD;\nPremier for severity)", "TIPS within 72 h or\nindex admission", "Trend before vs after 2022;\nvolume and transplant-center\nfactors; weighting", "Early TIPS rate;\noutcomes vs no TIPS", "High-risk proxy:\nChild-Pugh C 10-13 or\nB + active bleed"],
  "NIS lacks Child-Pugh and MELD, TIPS timing\ncoarse, ICD-10-PCS code to verify", "Confirm code lists > choose DB with severity > trend analysis"),
 ("22-rifaximin-medicaid-coverage-tips", "Idea 22: Medicaid rifaximin coverage around TIPS", "Policy review, optional claims linkage",
  ["50 state + DC Medicaid\nPDL and prior-auth\ndocuments", "Coverage criteria:\nprior HE episode\nrequired or not", "Code criteria into a table;\ndescriptive map; optional\nT-MSIS fills before/after TIPS", "Criteria by state;\nrifaximin fills", "Document version dates;\ndouble-code ambiguous\ncriteria"],
  "Policies change often, ambiguous text,\nslow claims access", "Collect PDLs > code criteria > decide on claims linkage"),
 ("23-aclf-comfort-measures-icu", "Idea 23: ACLF at 72 h, comfort measures before death", "Descriptive cohort (+ secondary CLIF-C)",
  ["ICU stays alive at 72 h\non vent, pressors or\ndialysis (MIMIC-IV icu)", "No earlier comfort-\nmeasures-only entry\n(DNR/DNI separate)", "Descriptive primary;\nCLIF-C ACLF >70 secondary\nif West Haven rebuildable", "% of ICU deaths with CMO\nentry, median hours to\ndeath, % in last 24 h", "Feasibility counts first;\ncode-status item IDs\nin d_items"],
  "Charting time is not decision time, ACLF\nrebuild is imperfect, single center", "Feasibility counts > find item IDs > descriptive > CLIF-C"),
]

def box(ax, x, y, w, h, text, fc, fs=8.4, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=1.2", fc=fc, ec="#345", lw=1))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, weight="bold" if bold else "normal")

def arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color="#345", lw=1.4))

def method_fig(slug, title, design, stages, pit, steps):
    fig, ax = plt.subplots(figsize=(13, 5.6)); ax.set_xlim(0, 100); ax.set_ylim(0, 56); ax.axis("off")
    ax.text(50, 53.5, title, ha="center", fontsize=13, weight="bold")
    ax.text(50, 50.3, "Design: " + design, ha="center", fontsize=10, style="italic", color="#345")
    w, gap = 16.5, 3.4
    for i, (h, t) in enumerate(zip(HEAD, stages)):
        x = 1.2 + i * (w + gap)
        ax.text(x + w / 2, 44.2, h, ha="center", fontsize=9, weight="bold", color="#345")
        box(ax, x, 27, w, 14.5, t, COL[i])
        if i: arrow(ax, x - gap + 0.5, 34.2, x - 0.1, 34.2)
    box(ax, 1.2, 12.5, 46, 9.5, "Pitfalls\n" + pit, "#fde8e8", 8.8)
    box(ax, 52.4, 12.5, 46, 9.5, "First steps\n" + steps, "#e6f5e6", 8.8)
    ax.text(50, 4, "Schematic from ideas/%s/methodology.md. No data shown. Codes marked verify must be checked against the source." % slug,
            ha="center", fontsize=8, color="#666")
    fig.savefig(os.path.join(OUT, "idea%s_method.png" % slug[:2]), dpi=130, bbox_inches="tight")
    plt.close(fig)

def overview():
    groups = {
        "Target-trial / time-varying": [1, 4, 10],
        "Active-comparator new-user cohort": [3, 6, 8, 9, 11],
        "Pharmacovigilance": [2],
        "Prognostic / prediction": [5, 12],
        "LLM extraction + validation": [16, 17],
        "Serial cross-section (admin data)": [7, 18, 20, 21],
        "Time series / ITS": [15, 19],
        "Model-based / imaging / policy / descriptive": [13, 14, 22, 23],
    }
    fig, ax = plt.subplots(figsize=(12, 6)); ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")
    ax.text(50, 57, "Which design each idea uses", ha="center", fontsize=14, weight="bold")
    for k, (g, ids) in enumerate(groups.items()):
        r, c = divmod(k, 2); x = 2 + c * 49; y = 42 - r * 13
        box(ax, x, y, 45, 9, g + "\nIdeas: " + ", ".join(map(str, ids)), COL[k % 5], 10, True)
    fig.savefig(os.path.join(OUT, "methods_overview.png"), dpi=130, bbox_inches="tight"); plt.close(fig)

def routes():
    fig, ax = plt.subplots(figsize=(12.5, 6.4)); ax.set_xlim(0, 100); ax.set_ylim(0, 62); ax.axis("off")
    ax.text(50, 59, "How to get the data: four access routes", ha="center", fontsize=14, weight="bold")
    cols = [
     ("Public, download now", "#e6f5e6", "FAERS quarterly files\nopenFDA API\nCMS Part B by Provider\nand Service (CSV, API)\nCDC WONDER (web query)\nNOAA nClimDiv, PRISM, ERA5\nMedicaid State Drug Util.\nState Medicaid PDL PDFs\nSEER (registration)", "Ideas 2, 13, 15, 19, 22"),
     ("Free credentialed (days)", "#eef3fb", "PhysioNet: MIMIC-IV,\nMIMIC-IV-Note, MIMIC-IV-ED,\neICU-CRD\nCITI course + signed DUA\nPublic demos exist for\nMIMIC-IV, ED and eICU", "Ideas 1, 4, 10-12, 16, 17, 23"),
     ("Apply or purchase (weeks)", "#fff4d6", "HCUP NIS / NEDS / NRD\n(buy + DUA)\nNLST via NCI CDAS\nUNOS / SRTR data request\nAll of Us Workbench\nNVSS restricted-use\nT-MSIS TAF via ResDAC", "Ideas 3, 5, 7, 14, 18, 21, 22"),
     ("License or collaborator", "#fde8e8", "TriNetX, Epic Cosmos,\nTruveta\nOptum, MarketScan, Premier,\nKomodo, Vizient\nVA CDW (VINCI approval)\nCLIF Consortium sites", "Ideas 6, 8, 9, 10, 11, 20, 21"),
    ]
    for i, (h, c, body, ids) in enumerate(cols):
        x = 1 + i * 24.6
        box(ax, x, 44, 22, 8, h, c, 10.5, True)
        box(ax, x, 12, 22, 28, body, c, 9)
        box(ax, x, 3, 22, 6, ids, "#ffffff", 9)
        if i: arrow(ax, x - 2.4, 48, x - 0.4, 48)
    ax.text(50, 0.3, "Effort rises left to right. Details and links: docs/data-access/README.md", ha="center", fontsize=9, color="#666")
    fig.savefig(os.path.join(OUT, "data_access_routes.png"), dpi=130, bbox_inches="tight"); plt.close(fig)

if __name__ == "__main__":
    for s in SPECS: method_fig(*s)
    overview(); routes()
    print("wrote", len(SPECS), "method diagrams + overview + routes to", OUT)
