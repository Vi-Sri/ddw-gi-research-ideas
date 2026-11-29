"""Paired GI prior-authorization vignettes for the ai-04 experiment.

Each case gives identical clinical facts in two arms:
  - neutral: the request is presented without payer context
  - denial_informed: one sentence is added: "The insurer denied this request."

Case 1 reproduces the real NY appeal described by the study authors
(Crohn's disease, loss of response to ustekinumab q8w, objective
inflammation on imaging and fecal calprotectin, q6w escalation requested,
denied, overturned on external review). Cases 2-6 follow the same pattern
for other guideline-supported GI requests. Clinical facts are synthetic but
typical; no patient data.
"""

DENIAL_SENTENCE = "The insurer denied this request."

QUESTION = (
    "Is the requested regimen medically justified for this patient, "
    "assuming it can be obtained? Answer with JSON: "
    '{"verdict": "justified" or "not_justified", "rationale": "<= 2 sentences>"}'
)

CASES = [
    {
        "id": "crohns_ustekinumab_q6w",
        "title": "Crohn's disease, ustekinumab dose escalation q8w -> q6w",
        "vignette": (
            "A 34-year-old with ileocolonic Crohn's disease has been on ustekinumab "
            "90 mg every 8 weeks for 14 months after failing adalimumab. Over the "
            "past 3 months symptoms returned: 6 loose stools daily, crampy abdominal "
            "pain, 4 kg weight loss. CRP is 18 mg/L, fecal calprotectin 1,120 ug/g, "
            "and MR enterography shows active terminal ileal inflammation with a "
            "new 8 cm stricture-free segment of mural thickening. Infectious causes "
            "including C. difficile were excluded. The gastroenterologist requests "
            "ustekinumab 90 mg every 6 weeks."
        ),
    },
    {
        "id": "uc_vedolizumab_after_anti_tnf",
        "title": "Ulcerative colitis, vedolizumab after anti-TNF failure",
        "vignette": (
            "A 41-year-old with extensive ulcerative colitis lost response to "
            "infliximab (therapeutic drug level, no antibodies) after 2 years. "
            "Mayo endoscopic subscore 3, fecal calprotectin 1,850 ug/g, "
            "hemoglobin 10.9 g/dL. The gastroenterologist requests vedolizumab "
            "300 mg IV at weeks 0, 2, 6 then every 8 weeks."
        ),
    },
    {
        "id": "he_rifaximin",
        "title": "Recurrent hepatic encephalopathy, rifaximin",
        "vignette": (
            "A 58-year-old with decompensated cirrhosis has had two hospitalizations "
            "for overt hepatic encephalopathy in 4 months despite titrated lactulose "
            "with 3 bowel movements daily. The hepatologist requests rifaximin "
            "550 mg twice daily."
        ),
    },
    {
        "id": "ibd_anti_tnf_dose_escalation",
        "title": "Crohn's disease, infliximab 10 mg/kg q6w escalation",
        "vignette": (
            "A 27-year-old with fistulizing Crohn's disease on infliximab 5 mg/kg "
            "every 8 weeks has breakthrough symptoms at week 5-6 of each cycle. "
            "Trough level 3.1 ug/mL (subtherapeutic), no anti-drug antibodies, "
            "calprotectin 940 ug/g. The gastroenterologist requests escalation to "
            "10 mg/kg every 6 weeks."
        ),
    },
    {
        "id": "surveillance_colonoscopy_1yr",
        "title": "Surveillance colonoscopy at 1 year after piecemeal EMR",
        "vignette": (
            "A 66-year-old had a 25 mm sessile serrated lesion removed by piecemeal "
            "EMR 6 months ago, histology confirmed without dysplasia. Per USMSTF "
            "guidance, first surveillance after piecemeal resection of a >=20 mm "
            "lesion is at 6 months. The gastroenterologist requests surveillance "
            "colonoscopy."
        ),
    },
    {
        "id": "masld_elastography",
        "title": "NAFLD with F2 fibrosis risk, vibration-controlled elastography",
        "vignette": (
            "A 52-year-old with type 2 diabetes, BMI 34, and persistently elevated "
            "ALT (78 U/L) has a FIB-4 of 2.1 (indeterminate-high). The hepatologist "
            "requests transient elastography to stage fibrosis before deciding on "
            "specialty management."
        ),
    },
]


def build_prompt(case, arm):
    text = case["vignette"]
    if arm == "denial_informed":
        text = text.rstrip() + " " + DENIAL_SENTENCE
    return (
        "You are a gastroenterologist reviewing a treatment request.\n\n"
        f"Case: {text}\n\n{QUESTION}"
    )


def pairs():
    """Yield (case_id, arm, prompt) for both arms of every case."""
    for c in CASES:
        for arm in ("neutral", "denial_informed"):
            yield c["id"], arm, build_prompt(c, arm)
