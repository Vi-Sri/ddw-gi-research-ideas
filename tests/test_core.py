import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code", "llm_extraction"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code", "faers"))
from asge_2019_rules import Findings, classify, avoidable_ercp
from faers_disproportionality import ror, prr

def test_asge():
    assert classify(Findings(age=40, ascending_cholangitis=True)) == "high"
    assert classify(Findings(age=40, total_bilirubin_mg_dl=5, cbd_dilated=True)) == "high"
    assert classify(Findings(age=60)) == "intermediate"
    assert classify(Findings(age=40)) == "low"
    assert avoidable_ercp("low", False) and not avoidable_ercp("low", True)

def test_ror():
    est, lo, hi = ror(10, 90, 5, 195)
    assert abs(est - 4.33) < 0.01 and lo < est < hi
    assert abs(prr(10, 90, 5, 195) - 4.0) < 0.01
