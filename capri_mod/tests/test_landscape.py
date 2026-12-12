"""CAPRI's landscape features for biodiversity (envind/landscape.gms; tools/build/build_landscape_options.py,
capri_mod/supply/equations/landscape.py, CapriRegionalNLP's landscape block, the accounts' terms)."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from capri_mod.supply.equations import landscape as L
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
# the 2030 tables (K253)
MITI = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation"


def test_landscape_statements():
    """landscape.gms l. 58-63 (the features' shares: the table, the NUTS 2 data, the total, the member state's),
    118-137 (net of the strips' area; the initial shares), 180-187, 221-240 (the effects; the 13% cap), 251-261 (the
    effects scaled by the strips'), 281-301 (the strips' MaxShare cut) and 386-546 (the calibration)."""
    f = L.p_featCharShares_ru({}, {"woody": 2.0, "grassy": 1.0}, {"woody": 9.0, "wet": 0.5, "stony": 0.2})
    assert f["woody"] == 2.0 and f["wet"] == 0.5 and f["total"] == 3.0 and f["woodygrassy"] == 3.0
    nb = L.p_featCharShares_noBuff(f, 0.02)                        # 0.02 x 100 / 2 = 1 point of the UAA
    assert nb["woodygrassy"] == pytest.approx(2.0) and nb["woody"] == pytest.approx(2.0 * 2 / 3)
    ini = L.IniShare_biod({"woody": 3.0, "grassy": 1.5, "wet": 0.7})
    assert ini["hedge"] == ini["othWood"] == pytest.approx(0.015) and ini["flowStrip"] == pytest.approx(0.003)
    assert ini["smallWet"] == pytest.approx(0.0007)
    assert L.MaxShare_biod({"hedge": 0.1})["hedge"] == 0.1 and L.MaxShare_biod({})["smallWet"] == 0.06
    e = L.othImpact_runoff_biod(L.MaxShare_biod(ini), 900.0, 1000.0)
    assert set(e) == {"hedge", "fieldMarg", "smallWet"}
    assert e["hedge"]["no3run"] == pytest.approx(0.76 / 0.13 * 0.9) and e["smallWet"]["no3lea"] == pytest.approx(4.0)
    run = L.mitiTechBiodRun([e])
    capped = L.IniShare_biod_runCap({"hedge": 0.1, "fieldMarg": 0.05, "smallWet": 0.01, "othWood": 0.1}, run)
    assert sum(capped[t] for t in run) == pytest.approx(0.13) and capped["othWood"] == 0.1
    buff = {("Bufferbel1", "NO3SYN"): {"ini_share": 1.0, "no3srun": 0.3}, ("Bufferbel1", "NO3MAN"): {"ini_share": 0.5,
                                                                                                    "no3mrun": 0.3}}
    eb = L.othImpact_runoff_biod_buff(e, buff, 60.0, 40.0)
    assert eb["hedge"]["no3run"] == pytest.approx(e["hedge"]["no3run"] * (1 - (0.3 * 0.6 + 0.15 * 0.4)))
    assert eb["hedge"]["no3lea"] == e["hedge"]["no3lea"]            # the strips carry no leaching effect
    # the cut, as CAPRI's statements: MaxShare x (red - lower) / width between the thresholds, then the initial share
    assert L.MaxShare_buff_biod(1.0, 0.1, "Buffer10to30", 1.1) == pytest.approx(0.5)
    assert L.MaxShare_buff_biod(1.0, 0.1, "Buffer10to30", 1.25) == 0.1
    assert L.MaxShare_buff_biod(1.0, 0.0, "Buffer5to10", 1.1) == 1.0
    assert L.MaxShare_buff_biod(1.0, 0.0, "Bufferbel1", 1.6) == 1.0 and L.MaxShare_buff_biod(1.0, 0.0, "Buffer1to5", 0.9) == 1.0
    k = L.costParLin_biod()
    assert k["othWood"] == k["hedge"] == 100.0
    mi = L.MaxIncrease_biod(0.06, 0.015)
    r0, r1, case = L.relSubs_biod(k["hedge"], 0.0, 0.015, mi)
    assert (r0, case) == (0.0, 1) and r1 == pytest.approx(0.8 * 0.75)
    assert L.relSubs_biod(k["smallWet"], 0.0, 0.0, 1.0) == (pytest.approx(0.2), pytest.approx(1.2), 3)
    s0, s1 = L.Subs_biod(r0, 100.0), L.Subs_biod(r1, 100.0)
    g = L.pmpParsqr_biod(s0, s1, 0.06, 0.015)
    assert 100.0 + L.pmpParlin_biod(s0, 100.0, g, 0.015) + g * 0.015 == pytest.approx(s0, abs=1e-12)


def test_landscape_tables():
    """The built tables: 250 units x 6 features x the two %ghgTechBuff% cases, every feature's first-order condition
    at its initial share, MaxShare at least 6% and the initial share, costsaving0 0 (CAPRI's ini run holds the features
    at 0), the woody and grassy features net of the strips' area with the strips on; the strips' cut MaxShare between
    the initial share and the strips' own."""
    t = pd.read_csv(MITI / "landscape_options_2030.csv", float_precision="round_trip")
    assert len(t) == 3000 and t["region"].nunique() == 250 and set(t["buff"]) == {0, 1}
    assert (t["costsaving0_eur_ha"] == 0).all() and (t["max_share"] >= np.maximum(0.06, t["ini_share"]) - 1e-15).all()
    foc = t["cost_lin_eur_ha"] + t["pmp_lin"] + t["pmp_sqr"] * t["ini_share"] - t["subs0"]
    assert foc.abs().max() < 1e-9
    dk = t[t["region"] == "DK000000"].set_index(["buff", "technology"])
    assert dk.loc[(0, "hedge"), "woody_pct"] == 3.07 and dk.loc[(0, "hedge"), "ini_share"] == pytest.approx(0.01535)
    assert dk.loc[(1, "hedge"), "woody_pct"] < 3.07 and dk.loc[(1, "smallWet"), "ini_share"] == dk.loc[(0, "smallWet"), "ini_share"]
    run = t.groupby(["region", "buff"]).apply(
        lambda g: g.loc[g["technology"].isin(["hedge", "fieldMarg", "smallWet"]), "ini_share"].sum(), include_groups=False)
    assert run.max() <= 0.13 + 1e-12                                # the 13% cap of the features with an effect
    b = pd.read_csv(MITI / "landscape_buffer_maxshare_2030.csv", float_precision="round_trip")
    assert len(b) == 4000 and (b["max_share_landscape"] <= b["max_share"]).all()
    assert (b["max_share_landscape"] >= b["ini_share"]).all()
    assert (b.loc[b["technology"] == "Bufferbel1", "max_share_landscape"] == b.loc[b["technology"] == "Bufferbel1",
                                                                                   "max_share"]).all()


def _nlp():
    import casadi as ca
    from capri_mod.supply.capri_regional_nlp import CapriRegionalNLP
    nlp = CapriRegionalNLP.__new__(CapriRegionalNLP)
    nlp._pv = lambda v: ca.DM(float(v)) if np.ndim(v) == 0 else ca.DM(np.asarray(v, float))
    nlp.xb = np.array([300.0, 100.0, 20.0])
    nlp.n0 = 3
    nlp.abat = {}
    return nlp


def test_landscape_block_in_the_regional_nlp():
    """CapriRegionalNLP's landscape block with the buffer strips: GHG_Mit_Cost_ on the UAA (supply_model.gms
    l. 5052-5056), LscpFeatWood_, LscpFeatGrsy_, LscpFeatAll_ with both options' terms (l. 4250-4280), LscpFeatArea_
    (l. 2324-2345), and the runoff factors with the features' no3run (l. 3289-3290, 3313-3314, 3348-3350)."""
    import casadi as ca
    t = pd.read_csv(MITI / "landscape_options_2030.csv", float_precision="round_trip")
    r = t[(t["region"] == "DK000000") & (t["buff"] == 1)].set_index("technology")
    techs = [{"tech": f, "m0": float(r.at[f, "ini_share"]), "ub": float(r.at[f, "max_share"]),
              "k1": float(r.at[f, "cost_lin_eur_ha"]), "lin": float(r.at[f, "pmp_lin"]), "sqr": float(r.at[f, "pmp_sqr"]),
              "subs0": float(r.at[f, "subs0"]), "no3lea": float(r.at[f, "no3lea"]), "no3run": float(r.at[f, "no3run"]),
              "co2ero": float(r.at[f, "co2ero"]), "co2seq": float(r.at[f, "co2seq_t_ha"])} for f in L.MITI_TECH_BIOD]
    bt = [{"tech": "Bufferbel1", "targ": tg, "m0": 1.0, "ub": 1.0, "k1": 0.1, "lin": -0.1, "sqr": 0.0, "subs0": 0.0,
           "cropyld": 0.01, "no3mrun": 0.3, "no3srun": 0.3, "co2ero": 0.3, "co2seq": 0.0} for tg in ("NO3MAN", "NO3SYN")]
    nlp = _nlp()
    X0 = ca.SX.sym("x", 3)
    g_rows, lbg, ubg, lbx, ubx, new = [], [], [], [np.inf] * 3, [np.inf] * 3, []
    spec = {"buff": {"uaa": 400.0, "techs": bt, "setf": [2]}, "biod": {"uaa": 400.0, "techs": techs, "setf": [2]}}
    obj = nlp._buffer_block(spec, X0, 0, g_rows, lbg, ubg, lbx, ubx, new, 3)
    obj = nlp._biod_block(spec, X0, obj, lbx, ubx, new, 3)
    nlp._lscp_block(spec, X0, g_rows, lbg, ubg, ubx)
    assert nlp.abat["biod"]["off"] == 5 and len(new) == 2 and len(g_rows) == 3 + 1   # no buffer_ pair with one class
    X = ca.vertcat(X0, *new)
    m = np.array([tt["m0"] for tt in techs])
    xv = np.concatenate([[300.0, 100.0, 20.0], [1.0, 1.0], m])
    want = sum(400.0 * ((tt["k1"] + tt["lin"]) * tt["m0"] + 0.5 * tt["sqr"] * tt["m0"] ** 2) for tt in bt + techs)
    assert float(ca.Function("f", [X], [obj])(xv)) == pytest.approx(want, rel=1e-12)
    g = np.asarray(ca.Function("g", [X], [ca.vertcat(*g_rows)])(xv)).ravel()
    A0 = 0.02
    wood = sum(tt["m0"] for tt in techs if tt["tech"] in L.MITI_TECH_WOOD)
    assert g[0] == pytest.approx(A0 / 4 + wood) and ubg[0] == pytest.approx(max(0.06, A0 / 4 + wood))
    assert g[2] == pytest.approx(A0 / 2 + m.sum()) and ubg[2] == pytest.approx(max(0.1, A0 / 2 + m.sum()))
    assert g[3] == pytest.approx(-20.0)                             # LscpFeatArea_ at the initial shares
    man, man0, manx = nlp._buff_man
    want_m0 = 1.0 - 0.3 - sum(tt["no3run"] * tt["m0"] for tt in techs)
    assert man0 == pytest.approx(want_m0) and float(ca.Function("b", [X], [man])(xv)) == pytest.approx(want_m0)
    assert manx == pytest.approx(1.0 - 0.3 - sum(tt["no3run"] * tt["ub"] for tt in techs))
    assert nlp.biod_outputs(xv)["hedge"] == pytest.approx(techs[1]["m0"])


def test_landscape_in_the_accounts():
    """The accounts with the features' shares: the runoff factors (nitrogen.py buff_factors) and LEACHN_'s term
    (biod_leaching) against the initial shares, the erosion's management factor (soil_erosion.gms l. 138-142), the
    carbon balance's CO2SEQ per crop (calc_cbalance.gms l. 730-764) and the cost on the UAA."""
    from capri_mod.environmental.nitrogen import NitrogenBlock
    from capri_mod.environmental.equations.soil_erosion import p_Cmfactor_arab
    from capri_mod.environmental.equations import calc_cbalance as CB
    from capri_mod.income.mitigation_items import buffer_strip_items
    t = pd.read_csv(MITI / "landscape_options_2030.csv", float_precision="round_trip")
    r = t[(t["region"] == "DK000000") & (t["buff"] == 0)].set_index("technology")
    nb = NitrogenBlock.__new__(NitrogenBlock)
    sh = {f: float(r.at[f, "ini_share"]) for f in L.MITI_TECH_BIOD}
    sh["hedge"] += 0.01
    f = nb.buff_factors("DK000000", SimpleNamespace(buff_shares={}, biod_shares=sh))
    assert f["man"][1] == pytest.approx(f["man"][0] - 0.01 * r.at["hedge", "no3run"]) and f["syn"] == f["man"]
    lea = nb.biod_leaching("DK000000", SimpleNamespace(biod_shares=sh))
    assert lea[1] - lea[0] == pytest.approx(0.01 * r.at["hedge", "no3lea"])
    assert nb.buff_factors("DK000000", SimpleNamespace(buff_shares={}, biod_shares={})) == {"man": (1.0, 1.0),
                                                                                          "syn": (1.0, 1.0)}
    assert p_Cmfactor_arab(0.9, None, None, {"hedge": (0.9 / 0.13, 0.05)}) == pytest.approx(0.9 * (1 - 0.9 / 0.13 * 0.05))
    assert CB.DATA_MCACT_CO2SEQ_Biod({"hedge": (-5.0, 0.03, 0.01)}) == pytest.approx(-100.0)
    assert CB.DATA_MCACT_CO2SEQ_Buff({("Buffer1to5", "NO3SYN"): (-2.0, 1.0, 0.5)}) == pytest.approx(-500.0)
    assert CB.DATA_GRSACT_CO2SEQ_Graz(-1.0, 0.3, 0.1) == pytest.approx(-200.0)
    it = buffer_strip_items({"hedge": 0.03}, 2000.0, {"hedge": r.loc["hedge"]})
    assert it["mitiI"] == pytest.approx(100.0 * 0.03 * 2000.0)
    assert it["mitiPmp"] == pytest.approx((r.at["hedge", "pmp_lin"] * 0.03 + 0.5 * r.at["hedge", "pmp_sqr"] * 0.03 ** 2)
                                          * 2000.0)
