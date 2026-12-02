"""The buffer strips' and the landscape features' linear calibration term (supply.buff_biod_option_cal; KNOWN_ISSUES
K235): "capri", CAPRI's pmpParLin as the tables hold it (envind/bufferStrips.gms l. 2327-2356: costParLin + pmpParLin +
pmpParSqr IniShare = costsaving0 + Subs0, costsaving0 0 from CAPRI's jul15 ini run), or "model", DEP-30's increment
with the regional model's own marginal value of the share, on the hand-built dairy region of test_member_rations.py
with one buffer strip class on its land."""
import numpy as np
import pytest

from capri_mod.settings import override
from capri_mod.tests.test_member_rations import _toy_region

#: CAPRI's form (bufferStrips.gms l. 2327-2356) with costsaving0 = 0 and Subs0 = 0: k1 + lin + sqr m0 = 0
K1, SQR, M0 = 30.0, 120.0, 0.02
LIN = -K1 - SQR * M0


def _share(form):
    from capri_mod.supply import capri_regional_nlp as C
    spec = _toy_region(False)
    spec["buff"] = {"uaa": 100.0, "setf": [], "techs": [
        {"tech": "Buffer1to5", "targ": "NO3SYN", "m0": M0, "ub": 1.0, "k1": K1, "lin": LIN, "sqr": SQR, "subs0": 0.0,
         "cropyld": 0.0, "no3mrun": 0.0, "no3srun": 0.0, "co2ero": 0.0, "co2seq": 0.0}]}
    with override({"supply.buff_biod_option_cal": form}):
        cal = C.CapriRegionalNLP(spec).calibrate(np.asarray(spec["x_base"], float))
        assert cal["ok"], cal
        sp = dict(spec, dq=cal["dq"], dcnst=cal["dcnst"], dabat=cal["dabat"])
        N = C.CapriRegionalNLP(sp)
        r = N.solve(N.start(np.asarray(spec["x_base"], float)), tol=1e-12)
    assert r["success"]
    return float(r["x"][N.abat["buff"]["off"]]), cal["dabat"]


def test_the_buffer_strips_calibration_forms():
    """Without effects in the toy the share's own marginal value is 0, as CAPRI's costsaving0: both forms solve the base
    at the initial share, "capri" without an increment."""
    s_c, da_c = _share("capri")
    assert not any(k[0] == "buff" for k in da_c)
    assert s_c == pytest.approx(M0, abs=1e-6)
    s_m, da_m = _share("model")
    assert da_m[("buff", "Buffer1to5", "NO3SYN")] == pytest.approx(0.0, abs=1e-6)
    assert s_m == pytest.approx(M0, abs=1e-6)
