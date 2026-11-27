"""ASGE 2019 choledocholithiasis risk stratification (idea 17).

Criteria as recalled from the ASGE 2019 guideline; verify cutoffs against the
source before publication:
  High: CBD stone on US/cross-sectional imaging, OR clinical ascending
        cholangitis, OR total bilirubin > 4 mg/dL AND dilated CBD on imaging.
  Intermediate: abnormal liver biochemical tests, OR age > 55, OR dilated CBD
        on imaging.
  Low: none of the above.
Inputs come from structured labs plus LLM-extracted imaging/clinical findings.
"""
from dataclasses import dataclass
from typing import Optional

@dataclass
class Findings:
    age: int
    cbd_stone_on_imaging: Optional[bool] = None
    ascending_cholangitis: Optional[bool] = None
    total_bilirubin_mg_dl: Optional[float] = None
    cbd_dilated: Optional[bool] = None
    abnormal_liver_tests: Optional[bool] = None

def classify(f: Findings) -> str:
    bili_gt4 = f.total_bilirubin_mg_dl is not None and f.total_bilirubin_mg_dl > 4
    if f.cbd_stone_on_imaging or f.ascending_cholangitis or (bili_gt4 and f.cbd_dilated):
        return "high"
    if f.abnormal_liver_tests or f.age > 55 or f.cbd_dilated:
        return "intermediate"
    return "low"

def avoidable_ercp(risk: str, stone_found: bool) -> bool:
    """Operational definition used in this repo: low risk, went to ERCP, no stone found."""
    return risk == "low" and not stone_found
