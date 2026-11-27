# Prompt templates for local-LLM extraction

Run only on a local or compliant model for MIMIC notes. Validate against hand labels.

## Imaging findings (idea 17)
```
You read one radiology report. Answer in JSON with keys:
cbd_stone_on_imaging (true/false/null), cbd_dilated (true/false/null), cbd_diameter_mm (number or null).
Use null if the report does not say. Quote the sentence you used in "evidence".
Report:
{{report_text}}
```

## Alcohol use (idea 16)
```
From this note, extract alcohol use. Answer in JSON with keys:
status (never/former/current/unknown), drinks_per_week (number or null), grams_per_week (number or null),
evidence (exact quote). A standard drink is 14 g. Use null when no amount is stated.
Note:
{{note_text}}
```

## Evaluation
Hand-label 200-300 notes. Report precision, recall and F1 per field, and the share of notes with `unknown`.
