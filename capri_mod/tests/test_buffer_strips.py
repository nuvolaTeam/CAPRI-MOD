"""CAPRI's buffer strips along water courses (envind/bufferStrips.gms; tools/build/build_buffer_strip_options.py,
capri_mod/supply/equations/buffer_strips.py, CapriRegionalNLP's buffer block, the accounts' runoff factors)."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from capri_mod.supply.equations import buffer_strips as B

ROOT = Path(__file__).resolve().parents[2]
TABLE = ROOT / "capri_data" / "2017" / "abatement" / "mitigation" / "buffer_strip_options.csv"


def test_buffer_statements():
    """bufferStrips.gms l. 1571-1576 (the widths' fill), 1931-1946 and 2013 (the initial shares), 2139-2333 (the
    calibration's cases 1 and 3, read on Bufferbel1's initial share)."""
    mb = B.p_MinBuffer_ru({("waterCourse", "inNVZ", "liquid", "bel12"): 5.0},
                          {("waterCourse", "inNVZ", "liquid", "bel12"): 3.0, ("stagWater", "inNVZ", "liquid", "bel12"): 20.0})
    assert mb[("waterCourse", "inNVZ", "liquid", "bel12")] == 5.0          # the region's own
    assert mb[("stagWater", "inNVZ", "liquid", "abv12")] == 20.0           # national, then the slope class below 12%
    ini = B.IniShare_buff({"NMIN": 3.04, "MANN": 0.0})
    assert ini[("Bufferbel1", "NO3SYN")] == 1.0 and ini[("Buffer1to5", "NO3SYN")] == pytest.approx(0.51)
    assert ini[("Buffer5to10", "NO3SYN")] == 0.0 and ini[("noc", "NO3SYN")] == 0.0
    assert ini[("Bufferbel1", "NO3MAN")] == 0.0 and ini[("noc", "NO3MAN")] == 1.0
    assert B.IniShare_buff({"NMIN": 0.9995, "MANN": 1.0005})[("Bufferbel1", "NO3SYN")] == 1.0   # > 0.999 is 1
    k = B.costParLin_buff({"waterCourse": 7.3, "stagWater": 0.5})
    assert k["Buffer10to30"] == pytest.approx(7.8 * 20 / 10000 * 45)
    mi = B.MaxIncrease_buff(1.0, 0.51)
    # case 1: Bufferbel1's share positive -> 0.8 MaxIncrease; case 3: zero -> 1.2 and 0.2
    assert B.relSubs_buff(k["Bufferbel1"], 0.0, 1.0, mi) == (0.0, pytest.approx(0.8 * 0.49), 1)
    assert B.relSubs_buff(k["Bufferbel1"], 0.0, 0.0, 1.0) == (pytest.approx(0.2), pytest.approx(1.2), 3)
    s1 = B.Subs_buff(0.8 * 0.49, k["Buffer1to5"])
    g = B.pmpParsqr_buff(0.0, s1, 1.0, 0.51)
    # the first-order condition at the initial share: costParLin + pmpParLin + pmpParSqr m0 = Subs0
    assert k["Buffer1to5"] + B.pmpParlin_buff(0.0, k["Buffer1to5"], g, 0.51) + g * 0.51 == pytest.approx(0.0, abs=1e-12)
    assert B.pmpParsqr_buff(0.0, 1.0, 1.0, 1.0) == 0.0                     # the share at MaxShare: no curvature


def test_buffer_table():
    """The built table: 250 units x 4 classes x 2 targets, CAPRI's ini run gives costsaving0 0 (the options not in its
    model), every class's first-order condition at its initial share, the classes' shares narrowing with the width."""
    t = pd.read_csv(TABLE, float_precision="round_trip")
    assert len(t) == 2000 and t["region"].nunique() == 250
    assert (t["costsaving0_eur_ha"] == 0).all()
    foc = t["cost_lin_eur_ha"] + t["pmp_lin"] + t["pmp_sqr"] * t["ini_share"] - t["subs0"]
    assert foc.abs().max() < 1e-12
    w = t.pivot_table(index=["region", "target"], columns="technology", values="ini_share")
    for a, b in (("Bufferbel1", "Buffer1to5"), ("Buffer1to5", "Buffer5to10"), ("Buffer5to10", "Buffer10to30")):
        assert (w[a] >= w[b]).all()
    dk = t[(t["region"] == "DK000000") & (t["technology"] == "Buffer10to30")].iloc[0]
    assert dk["cropyld"] == pytest.approx(dk["meters_per_ha"] * 20 / 10000) and dk["no3mrun"] == pytest.approx(0.2)


def _nlp():
    import casadi as ca
    from capri_mod.supply.capri_regional_nlp import CapriRegionalNLP
    nlp = CapriRegionalNLP.__new__(CapriRegionalNLP)
    nlp._pv = lambda v: ca.DM(float(v)) if np.ndim(v) == 0 else ca.DM(np.asarray(v, float))
    nlp.xb = np.array([300.0, 100.0, 20.0])
    nlp.n0 = 3
    nlp.abat = {}
    return nlp


def test_buffer_block_in_the_regional_nlp():
    """CapriRegionalNLP's buffer block: GHG_Mit_Cost_ on the UAA (supply_model.gms l. 5051-5055), buffer_ for each
    pair of classes (l. 4226-4230), the landscape-feature limits (l. 4248-4281), LscpFeatArea_ with the set-aside
    activity (l. 2324-2345), and the runoff factors of RUNSURFN_ / APPLN_ and RUNTOTNETF_."""
    import casadi as ca
    t = pd.read_csv(TABLE, float_precision="round_trip")
    r = t[t["region"] == "DE110000"]
    techs = []
    for targ in B.TARG_NITR:
        for tech in B.MITI_TECH_BUFF:
            x = r[(r["technology"] == tech) & (r["target"] == targ)].iloc[0]
            techs.append({"tech": tech, "targ": targ, "m0": float(x.ini_share), "ub": 1.0, "k1": float(x.cost_lin_eur_ha),
                          "lin": float(x.pmp_lin), "sqr": float(x.pmp_sqr), "subs0": float(x.subs0),
                          "cropyld": float(x.cropyld), "no3mrun": float(x.no3mrun), "no3srun": float(x.no3srun),
                          "co2ero": float(x.co2ero), "co2seq": float(x.co2seq_t_ha)})
    nlp = _nlp()
    X0 = ca.SX.sym("x", 3)
    g_rows, lbg, ubg, lbx, ubx, new = [], [], [], [np.inf] * 3, [np.inf] * 3, []
    spec = {"buff": {"uaa": 400.0, "techs": techs, "setf": [2]}}
    obj = nlp._buffer_block(spec, X0, 0, g_rows, lbg, ubg, lbx, ubx, new, 3)
    obj = nlp._biod_block(spec, X0, obj, lbx, ubx, new, 3)            # no landscape features: nothing
    nlp._lscp_block(spec, X0, g_rows, lbg, ubg, ubx)
    # set_miti_bounds.gms l. 287-289: a class whose initial share is its MaxShare is fixed there
    assert nlp.abat["buff"]["off"] == 3 and len(new) == 1
    assert lbx[3:] == [tt["m0"] if tt["m0"] == tt["ub"] else 0.0 for tt in techs] and 1.0 in lbx[3:]
    assert len(g_rows) == 2 * 6 + 3 + 1
    X = ca.vertcat(X0, *new)
    m = np.array([tt["m0"] for tt in techs])
    xv = np.concatenate([[300.0, 100.0, 20.0], m])
    want = 400.0 * sum((tt["k1"] + tt["lin"]) * tt["m0"] + 0.5 * tt["sqr"] * tt["m0"] ** 2 for tt in techs)
    assert float(ca.Function("f", [X], [obj])(xv)) == pytest.approx(want, rel=1e-12)
    g = np.asarray(ca.Function("g", [X], [ca.vertcat(*g_rows)])(xv)).ravel()
    assert (g[:12] <= 1e-12).all()                                        # the initial shares narrow with the width
    assert g[-1] == pytest.approx(-20.0)                                  # LscpFeatArea_: 0 + 0 - the set-aside
    man, man0, manx = nlp._buff_man
    want_m0 = 1.0 - sum(tt["no3mrun"] * tt["m0"] for tt in techs if tt["targ"] == "NO3MAN")
    assert man0 == pytest.approx(want_m0) and float(ca.Function("b", [X], [man])(xv)) == pytest.approx(want_m0)
    assert manx == pytest.approx(1.0 - (0.3 + 0.2 + 0.15 + 0.2))
    assert nlp.buff_outputs(xv)[("Buffer1to5", "NO3SYN")] == pytest.approx(techs[5]["m0"])


def test_buffer_factors_in_the_accounts():
    """The accounts take the buffer strips' runoff factors at the solution's shares against the initial shares
    (nitrogen.py buff_factors), 1 without them; the erosion's management factor of the arable crops (soil_erosion.gms
    l. 132-136) and the income's cost on the UAA."""
    from capri_mod.environmental.nitrogen import NitrogenBlock
    from capri_mod.environmental.equations.soil_erosion import p_Cmfactor_arab
    from capri_mod.income.mitigation_items import buffer_strip_items
    nb = NitrogenBlock.__new__(NitrogenBlock)
    assert nb.buff_factors("DK000000", SimpleNamespace(buff_shares={})) == {"man": (1.0, 1.0), "syn": (1.0, 1.0)}
    f = nb.buff_factors("DK000000", SimpleNamespace(buff_shares={("Buffer5to10", "NO3MAN"): 0.5}))
    assert f["man"][1] == pytest.approx(f["man"][0] - 0.15 * 0.5)          # Buffer5to10's initial share 0 in DK
    assert f["syn"][0] == f["syn"][1]
    assert p_Cmfactor_arab(0.9, None, {("Buffer5to10", "NO3MAN"): (0.15, 0.5)}) == pytest.approx(0.9 * (1 - 0.15 * 0.5 / 2))
    t = pd.read_csv(TABLE, float_precision="round_trip")
    rows = {(r.technology, r.target): r for r in t[t["region"] == "DK000000"].itertuples(index=False)}
    it = buffer_strip_items({("Buffer10to30", "NO3SYN"): 0.5}, 2000.0, rows)
    r = rows[("Buffer10to30", "NO3SYN")]
    assert it["mitiI"] == pytest.approx(r.cost_lin_eur_ha * 0.5 * 2000.0)
    assert it["mitiPmp"] == pytest.approx((r.pmp_lin * 0.5 + 0.5 * r.pmp_sqr * 0.25) * 2000.0)


def test_grazing_and_biochar_tables():
    """Rotational grazing (grassMiti.gms) and biochar (biochar.gms): the grazing's MaxShare from the ruminants'
    grazing manure (l. 35-42), its initial share a third of it (l. 46), case 1 (l. 99-107); biochar's case 3 (initial
    share 0: relSubs 0.2 and 1.2, l. 132-148), its effects x the arable share (l. 32-47); each first-order condition at
    its initial share."""
    from capri_mod.supply.equations import grass_miti_biochar as G
    r = pd.read_csv(ROOT / "capri_data" / "2017" / "abatement" / "mitigation" / "rotgraz_option.csv",
                    float_precision="round_trip")
    b = pd.read_csv(ROOT / "capri_data" / "2017" / "abatement" / "mitigation" / "biochar_option.csv",
                    float_precision="round_trip")
    assert len(r) == len(b) == 250
    assert np.allclose(r["max_share"], np.minimum(170.0, r["man_rum_graz_kg_ha"]) / r["man_rum_tot_kg_ha"].clip(lower=1e-12))
    assert np.allclose(r["ini_share"], r["max_share"] / 3.0) and (r["case"] == 1).all()
    assert (b["case"] == 3).all() and (b["subs0"] == 20.0).all() and (b["pmp_lin"] == -80.0).all()
    for t in (r, b):
        foc = t["cost_lin_eur_ha"] + t["pmp_lin"] + t["pmp_sqr"] * t["ini_share"] - t["subs0"]
        assert foc.abs().max() < 1e-9
    dk = b[b["region"] == "DK000000"].iloc[0]
    assert dk["no3lea"] == pytest.approx(0.13 * dk["arab_kha"] / dk["uaar_kha"])
    assert G.othImpact_co2seq_rotGraz(100.0, 13) == pytest.approx(-100.0 * 0.28 / 20 * 44 / 12)


def test_grazing_and_biochar_columns():
    """CapriRegionalNLP's two columns: the cost on the option's area (GHG_Mit_Cost_, supply_model.gms l. 5079-5082,
    5097-5098), the start at the initial share; the accounts' biochar term of LEACHN_ (l. 3424)."""
    import casadi as ca
    from capri_mod.environmental.nitrogen import NitrogenBlock
    nlp = _nlp()
    X0 = ca.SX.sym("x", 3)
    lbx, ubx, new = [np.inf] * 3, [np.inf] * 3, []
    sp = {"graz": {"cols": [1], "m0": 0.1, "ub": 0.3, "k1": 100.0, "lin": -126.67, "sqr": 266.7, "subs0": 0.0},
          "biochar": {"cols": [0, 2], "m0": 0.0, "ub": 1.0, "k1": 100.0, "lin": -80.0, "sqr": 100.0, "subs0": 20.0}}
    obj = nlp._graz_biochar_block(sp, X0, 0, lbx, ubx, new, 3)
    assert nlp.abat["graz"]["off"] == 3 and nlp.abat["biochar"]["off"] == 4 and ubx[3:] == [0.3, 1.0]
    X = ca.vertcat(X0, *new)
    xv = np.array([300.0, 100.0, 20.0, 0.1, 0.5])
    want = 100.0 * ((100.0 - 126.67) * 0.1 + 0.5 * 266.7 * 0.01) + 320.0 * ((100.0 - 80.0) * 0.5 + 0.5 * 100.0 * 0.25)
    assert float(ca.Function("f", [X], [obj])(xv)) == pytest.approx(want, rel=1e-12)
    nb = NitrogenBlock.__new__(NitrogenBlock)
    t = pd.read_csv(ROOT / "capri_data" / "2017" / "abatement" / "mitigation" / "biochar_option.csv").set_index("region")
    assert nb.biochar_leaching("DK000000", SimpleNamespace(graz_biochar_shares={"biochar": 0.5})) == pytest.approx(
        0.5 * float(t.at["DK000000", "no3lea"]))
    assert nb.biochar_leaching("DK000000", SimpleNamespace(graz_biochar_shares={})) == 0.0
