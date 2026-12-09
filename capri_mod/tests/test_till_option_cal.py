"""The tillage options' linear calibration term (supply.till_option_cal; KNOWN_ISSUES K235): "model", DEP-30's
increment to the initial share's first-order condition with the regional model's own marginal value, or "capri",
CAPRI's pmpParLin with its ini-run costsaving0 as the table holds it (envind/tillage.gms l. 834-842), on the hand-built
dairy region of test_member_rations.py with a no-tillage option on its grassland."""
import numpy as np
import pytest

from capri_mod.settings import override
from capri_mod.tests.test_member_rations import _toy_region

#: CAPRI's form of the option (tillage.gms l. 834-842): costParLin k1 + pmpParLin lin + pmpParSqr sqr x IniShare m0 =
#: costsaving0 + Subs0, with costsaving0 -0.3 EUR per ha (CAPRI's ini-run marginal) and Subs0 0
K1, SQR, M0, SAV0 = -44.0, 8.8, 0.05, -0.3
LIN = SAV0 - K1 - SQR * M0


def _share(form, cs0=SAV0):
    from capri_mod.supply import capri_regional_nlp as C
    spec = _toy_region(False)
    spec["till"] = {"cols": [0], "techs": [{"name": "NoTill", "k1": K1, "lin": LIN, "sqr": SQR, "m0": M0, "ub": 1.0,
                                            "n2osyn": 0.0, "subs0": 0.0, "cs0": cs0}]}
    with override({"supply.till_option_cal": form}):
        cal = C.CapriRegionalNLP(spec).calibrate(np.asarray(spec["x_base"], float))
        assert cal["ok"], cal
        sp = dict(spec, dq=cal["dq"], dcnst=cal["dcnst"], dabat=cal["dabat"])
        N = C.CapriRegionalNLP(sp)
        r = N.solve(N.start(np.asarray(spec["x_base"], float)), tol=1e-12)
    assert r["success"]
    return float(r["x"][N.abat["till"]["off"]]), cal["dabat"]


def test_the_tillage_options_calibration_forms():
    """In the toy the option has no effect, so the model's own marginal value of the share is 0 where CAPRI's ini-run
    costsaving0 is -0.3: "model" adds the increment 0.3 and the base solves at the initial share; "capri" adds none and
    the share sits where CAPRI's terms put it with a zero marginal value, M0 - SAV0 / SQR."""
    s_m, da_m = _share("model")
    assert da_m[("till", "NoTill")] == pytest.approx(-SAV0, abs=1e-6)
    assert s_m == pytest.approx(M0, abs=1e-6)
    s_c, da_c = _share("capri")
    assert ("till", "NoTill") not in da_c
    assert s_c == pytest.approx(M0 - SAV0 / SQR, abs=1e-6)


def test_without_capris_ini_run_record_the_capri_form_takes_the_rule():
    """The base year's table (KNOWN_ISSUES K253) has no ini calibration run of 2017, so no costsaving0 (cs0 None): "capri"
    then takes DEP-30's increment as "model" does, and the base solves at the initial share."""
    s_c, da_c = _share("capri", cs0=None)
    s_m, da_m = _share("model", cs0=None)
    assert da_c[("till", "NoTill")] == pytest.approx(da_m[("till", "NoTill")], abs=1e-9)
    assert s_c == pytest.approx(M0, abs=1e-6)
