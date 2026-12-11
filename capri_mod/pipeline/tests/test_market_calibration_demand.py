"""M1, the calibration of the GL demand system (capri_mod/pipeline/market_calibration): its statements on small cases,
and Belgium's and China's calibration from CAPRI's start against CAPRI's own (elas_2_1730defaulta at "CAL" on the raw
set; tools/check/check_trim_demand.py runs every region)."""
import math
import sys
from pathlib import Path

import pytest

from capri_mod.pipeline.market_calibration.equations import trim_elas as TE
from capri_mod.pipeline.market_calibration.equations import trimdem_decl as TD
from capri_mod.pipeline.market_calibration.equations import trimdem_ini as TI

ROOT = Path(__file__).resolve().parents[3]


def test_the_regression_on_income_and_its_adjusted_r2():
    """global/regres_demela_on_income.gms: the slope of the least squares line on log income, the adjusted R2 (0 with
    two observations or fewer), only the regions with a non-zero elasticity counted."""
    lit = {("A", "EXPD", "G"): 0.5, ("B", "EXPD", "G"): 0.3, ("C", "EXPD", "G"): 0.1, ("D", "EXPD", "G"): 0.0}
    x = {"A": 1.0, "B": 2.0, "C": 3.0, "D": 9.0}
    r = TD.regres_demela_on_income(lit, ["A", "B", "C", "D"], ["G"], x)
    assert r["p_nObs"][("EXPD", "G")] == 3.0
    assert r["p_slope"][("EXPD", "G")] == pytest.approx(-0.2)
    assert r["p_R2"][("EXPD", "G")] == pytest.approx(1.0)
    r2 = TD.regres_demela_on_income({("A", "EXPD", "G"): 0.5, ("B", "EXPD", "G"): 0.3}, ["A", "B"], ["G"], x)
    assert ("EXPD", "G") not in r2["p_R2"]


def test_the_literature_update_is_clipped_to_a_tenth_and_twice():
    """trim_elas.gms l. 588-600: the shift by the slope times the log income ratio, only with R2 > 0.2, more than 20
    observations and (income) a negative slope; kept between 0.1 and 2 times the literature's value."""
    lit = {("R", "EXPD", "G"): 0.4, ("R", "PRIC", "G"): -0.5}
    stats = dict(p_slope={("EXPD", "G"): -1.0, ("PRIC", "G"): 0.5}, p_R2={("EXPD", "G"): 0.5, ("PRIC", "G"): 0.5},
                 p_nObs={("EXPD", "G"): 21, ("PRIC", "G"): 21})
    up = TE.p_DemelasLitUpd("R", lit, ["G"], math.e, 1.0, **stats)
    assert up[("EXPD", "G")] == pytest.approx(0.04)                 # 0.4 - 1 = -0.6, clipped at 0.1 x 0.4
    assert up[("PRIC", "G")] == pytest.approx(-0.05)                # -0.5 + 0.5 = 0, clipped at 0.1 x -0.5
    stats["p_nObs"] = {("EXPD", "G"): 20, ("PRIC", "G"): 20}
    assert TE.p_DemelasLitUpd("R", lit, ["G"], math.e, 1.0, **stats) == {("EXPD", "G"): 0.4, ("PRIC", "G"): -0.5}


def test_the_allen_elasticities_of_a_group_follow_capris_rules():
    """trimdem_ini.gms l. 62-120 on the meat group: 0.6 among the meats, 0.7 for poultry both ways, symmetric; the
    groups' rows (TOPL's table) kept, the default 0.5 only for pairs without a rule."""
    xtg = TD.X_TO_GRP(["BEEF", "PORK", "POUM", "SGMT"])
    a = TI.p_allenElasSubs_STD_group(dict(TD.p_AllenElasSubs_STD), "MEAT", ["BEEF", "PORK", "POUM"], xtg)
    assert a[("BEEF", "PORK")] == a[("PORK", "BEEF")] == .6
    assert a[("POUM", "BEEF")] == a[("BEEF", "POUM")] == .7
    assert ("SGMT", "BEEF") not in a and a[("MEAT", "BRCE")] == a[("BRCE", "MEAT")] == 2.
    b = TI.p_allenElasSubs_STD_group(dict(TD.p_AllenElasSubs_STD), "FRVP", ["POTA", "APPL"], TD.X_TO_GRP(["POTA", "APPL"]))
    assert b[("POTA", "APPL")] == b[("APPL", "POTA")] == .5


def _region(r):
    sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]
    import pandas as pd
    import check_trim_demand as C
    from capri_mod.pipeline.market_calibration import demand as DM
    try:
        inp, capri = C.inputs(), C.capri_results()
    except Exception as e:                       # the raw set unreachable
        pytest.skip(f"CAPRI's files not reachable: {e}")
    decl = DM.trimdem_decl_once(inp["DATA"], inp["p_demElaLit"], inp["sets"])
    res = DM.calibrate_region(r, inp["DATA"], decl, inp["sets"], inp["p_calContent"], inp["inflationFactor"])
    d = pd.DataFrame(C.compare(r, res, capri))
    cal = {(a, c, w): v for (a, c, w, t), v in inp["DATA"].items() if t == "CAL" and a == r}
    pt = TE.demand_point(r, cal, inp["sets"]["XX"], inp["sets"]["XXBiof"])
    F = sum(res["p_pdGL"].get((x,), 0.0) * pt["price"][x] for x in pt["qx"])
    return res, d, F / pt["valueSum"]


@pytest.mark.parametrize("r", ["BL000000", "CHN"])
def test_the_demand_calibration_is_capris(r):
    """m_trimDem from CAPRI's start (no earlier calibration read): every own-price and income elasticity and every
    commitment within 1% of CAPRI's, the commitments' total at its lower bound, 0.1 of income, as CAPRI's (65 of 80
    regions; the other 15 stop inside on a direction where the objective's slope is about 1e-12 and the elasticities do
    not change). China reaches it only with the second solve's scaled objective."""
    res, d, f_share = _region(r)
    assert res["solve"]["status"] in ("Solve_Succeeded", "Solved_To_Acceptable_Level")
    e = d[d.parameter == "p_elasDem"]
    keys = e.key.str.split(".")
    own = e[[a == b for a, b in keys]]
    inc = e[[b == "INCE" for a, b in keys]]
    assert len(own) > 40 and own.within_1pct.all() and inc.within_1pct.all()
    assert d[d.parameter == "p_pdGL"].within_1pct.all()
    assert e.within_1pct.mean() > 0.99
    assert f_share == pytest.approx(0.1, abs=1e-6)
