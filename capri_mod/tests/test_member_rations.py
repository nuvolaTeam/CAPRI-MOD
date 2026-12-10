"""The rations of CAPRI's cattle activities within a model animal (capri_mod/feed/ration.py member_rations,
member_slopes; the regional NLP's feeding units, supply.cattle_member_terms): the feed PMP slopes per member keep the
model animal's aggregate, the members' rations at the model's base member shares sum to the animal's, and the regional
NLP with them keeps its base."""
from __future__ import annotations

import pytest

from capri_mod.feed.ration import member_slopes


def test_member_slopes_keep_the_animals_aggregate():
    """slope_m = slope x SLOP_m / sum_i w_i SLOP_i rel_i^2: sum_m w_m slope_m rel_m^2 = slope; without a CAPRI slope
    for every member, slope / sum_i w_i rel_i^2 for each."""
    rel = {"DCOL": {"FGRA": 0.8, "FCER": 1.1}, "DCOH": {"FGRA": 1.3, "FCER": 0.85}}
    w = {"DCOL": 0.6, "DCOH": 0.4}
    cs = {"DCOL": {"FGRA": 2.0, "FCER": 3.0}, "DCOH": {"FGRA": 5.0}}
    out = member_slopes({"FGRA": 10.0, "FCER": 4.0}, rel, w, cs)
    for f, agg in (("FGRA", 10.0), ("FCER", 4.0)):
        assert sum(w[m] * out[m][f] * rel[m][f] ** 2 for m in w) == pytest.approx(agg, rel=1e-14)
    assert out["DCOL"]["FGRA"] / out["DCOH"]["FGRA"] == pytest.approx(2.0 / 5.0, rel=1e-14)
    assert out["DCOL"]["FCER"] == out["DCOH"]["FCER"]                 # DCOH has no FCER slope: the fallback


def test_member_rations_sum_to_the_animals_at_the_models_shares():
    """The profile (per unit of CAPRI's level, the chain's own member shares) normalised to the model's base shares:
    sum_m s_m x_m = the animal's ration and requirement, item by item, the members' ratios the profile's; CAPRI's
    slopes per animal produced, the unit of the level, into member_slopes as they are (since the switch to CAPRI's
    activity levels, 9 December 2026; until then x STALL_years = DAYS / 365, per stall-year)."""
    from capri_mod.feed.ration import member_rations
    inp = _toy_inputs()
    shares = {"BULL": 0.3, "BULH": 0.7}                               # the model's, not the profile's 0.4 / 0.6
    out = member_rations(inp, shares)
    rec = inp["rec"]
    for j, f in enumerate(out["BULL"].feeds):
        tot = sum(shares[m] * float(out[m].x0[j]) for m in shares)
        assert tot == pytest.approx(rec["ration"][f], rel=1e-13)
        assert (out["BULL"].x0[j] / out["BULH"].x0[j]
                == pytest.approx(inp["profile"]["BULL"][f] / inp["profile"]["BULH"][f], rel=1e-13))
    e = {m: float(out[m].e @ out[m].x0) for m in shares}
    assert sum(shares[m] * e[m] for m in shares) == pytest.approx(sum(
        float(rec["content"][f]["ENNE"]) * x for f, x in rec["ration"].items()), rel=1e-13)
    # the slopes per animal produced, scaled to keep the animal's aggregate
    sl = {m: out[m].slope for m in shares}
    j = out["BULL"].feeds.index("FCER")
    r_ = {m: float(out[m].x0[j]) / rec["ration"]["FCER"] for m in shares}
    assert sum(shares[m] * sl[m][j] * r_[m] ** 2 for m in shares) == pytest.approx(rec["capri_slope"]["FCER"], rel=1e-12)
    assert sl["BULL"][j] / sl["BULH"][j] == pytest.approx(2e-5 / 1e-5, rel=1e-12)


def _toy_inputs():
    cont = {"FGRA": {"ENNE": 1.2, "CRPR": 0.03, "DRMA": 0.2}, "FCER": {"ENNE": 7.0, "CRPR": 0.1, "DRMA": 0.88},
            "FPRO": {"ENNE": 6.5, "CRPR": 0.4, "DRMA": 0.89}}
    x0 = {"FGRA": 3000.0, "FCER": 1500.0, "FPRO": 400.0}
    E = sum(cont[f]["ENNE"] * x for f, x in x0.items()); P = sum(cont[f]["CRPR"] * x for f, x in x0.items())
    D = sum(cont[f]["DRMA"] * x for f, x in x0.items())
    rec = {"ration": x0, "content": cont, "price": {"FGRA": 0.03, "FCER": 0.2, "FPRO": 0.35},
           "req": {"ENNE": E, "CRPR": P, "DMIN": 0.98 * D, "DMAX": 1.05 * D},
           "capri_slope": {"FGRA": 1e-6, "FCER": 5e-5, "FPRO": 1e-4}}
    prof = {"BULL": {"LEVL_share": 0.4, "FGRA": 1.3, "FCER": 0.8, "FPRO": 0.9, "req_ENNE": 0.9,
                     "req_CRPR": 0.9, "req_DMIN": 1.0, "req_DMAX": 1.0},
            "BULH": {"LEVL_share": 0.6, "FGRA": 0.8, "FCER": 4.4 / 3, "FPRO": 1.4 / 1.2,
                     "req_ENNE": 1.4 / 1.2, "req_CRPR": 1.4 / 1.2, "req_DMIN": 1.0, "req_DMAX": 1.0}}
    return {"rec": rec, "profile": prof, "slop": {"BULL": {"FCER": 2e-5}, "BULH": {"FCER": 1e-5}}, "pc": 0.2}


def _toy_region(members: bool):
    """A hand-built region: grassland GRAI feeding a dairy herd DCOW (grass, cereals, protein feed; the grass through
    the fodder balance), CAPRI's dairy split column z (DCOL = s0 X + z, DCOH = (1 - s0) X - z, livestock.py), and with
    members the members' rations on their herds (DCOL 60% of the cows with more grass, DCOH the rest)."""
    import numpy as np
    from capri_mod.feed.ration import Ration, member_rations
    cont = {"FGRA": {"ENNE": 1.2, "CRPR": 0.03, "DRMA": 0.2}, "FCER": {"ENNE": 7.0, "CRPR": 0.1, "DRMA": 0.88},
            "FPRO": {"ENNE": 6.5, "CRPR": 0.4, "DRMA": 0.89}}
    x0 = {"FGRA": 10000.0, "FCER": 2000.0, "FPRO": 1000.0}
    E = sum(cont[f]["ENNE"] * x for f, x in x0.items()); P = sum(cont[f]["CRPR"] * x for f, x in x0.items())
    D = sum(cont[f]["DRMA"] * x for f, x in x0.items())
    rec = {"ration": x0, "content": cont, "price": {"FGRA": 0.03, "FCER": 0.2, "FPRO": 0.35},
           "req": {"ENNE": E, "CRPR": P, "DMIN": 0.98 * D, "DMAX": 1.05 * D},
           "capri_slope": {"FGRA": 1e-6, "FCER": 5e-5, "FPRO": 1e-4}}
    r = Ration(rec, 0.2)
    s0, X0 = 0.6, 50.0
    Q = np.diag([20.0, 30.0, 4.0])
    A = np.array([[-5.0, 0.0, 0.0],               # fodder_FGRA: grass fed (FEDUSE_, kt) - 5 t/ha x GRAI <= 0
                  [0.0, -s0, -1.0],               # dairy_z_lo: -DCOL <= 0
                  [0.0, -(1 - s0), 1.0],          # dairy_z_hi: -DCOH <= 0
                  [1.0, 0.0, 0.0]])               # land: GRAI <= 100
    spec = dict(Q=Q, c=np.array([-500.0, -2000.0, 10.0]), A=A, b=np.array([0.0, 1e-9, 1e-9, 100.0]),
                labels=["fodder_FGRA", "dairy_z_lo", "dairy_z_hi", "land"], acts=["GRAI", "DCOW"],
                x_base=np.array([100.0, X0, 0.0]), rations={"DCOW": r}, fodder={"FGRA": 0}, fodder_le={"FGRA"},
                req_extra={"DCOW": [(2, {"E": 0.05 * E, "P": 0.04 * P})]}, split_cols=[2])
    if members:
        prof = {("R", "DCOW"): {"DCOL": {"LEVL_share": s0, "FGRA": 1.1, "FCER": 0.9, "FPRO": 0.85, "req_ENNE": 0.95,
                                         "req_CRPR": 0.95, "req_DMIN": 1.0, "req_DMAX": 1.0},
                                "DCOH": {"LEVL_share": 1 - s0, "FGRA": 0.85, "FCER": 1.15, "FPRO": 1.225,
                                         "req_ENNE": 1.075, "req_CRPR": 1.075, "req_DMIN": 1.0, "req_DMAX": 1.0}}}
        mr = member_rations({"rec": rec, "profile": prof[("R", "DCOW")], "slop": {}, "pc": 0.2},
                            {"DCOL": s0, "DCOH": 1 - s0})
        spec["member_rations"] = {"DCOW": [("DCOH", mr["DCOH"], [(1, 1 - s0), (2, -1.0)]),
                                           ("DCOL", mr["DCOL"], [(1, s0), (2, 1.0)])]}
    return spec


def _calibrated(spec):
    import numpy as np
    from capri_mod.supply import capri_regional_nlp as C
    N0 = C.CapriRegionalNLP(spec)
    cal = N0.calibrate(np.asarray(spec["x_base"], float))
    assert cal["ok"]
    return dict(spec, dq=cal["dq"], dcnst=cal["dcnst"])


@pytest.mark.parametrize("members", [False, True])
def test_the_members_rations_keep_the_base_and_sum_to_the_animals(members):
    """The regional NLP with the members' feeding units (supply.cattle_member_terms; regional_nlp/problem.py): after
    the base calibration the base is the solution (the herd, the split and the grass area), the members' feed sums to
    the animal's and, at the base, each member eats its own ration on its herd (DCOL = s0 X + z, DCOH = (1 - s0) X -
    z); a higher margin of the cows moves the herd, with the members' herds still summing to it. Without the members
    the same base (the animal's ration on X)."""
    import numpy as np
    from capri_mod.supply import capri_regional_nlp as C
    spec = _calibrated(_toy_region(members))
    N = C.CapriRegionalNLP(spec)
    # the base is a first-order point of the calibrated problem: calibrating again leaves the linear terms (EUR per
    # unit, about 1000 here) within the fit's ridge term, the members' herd variables' rows taking their multipliers
    # from their own conditions, and IPOPT returns the base within its barrier's distance
    assert float(np.max(np.abs(N.calibrate(np.asarray(spec["x_base"], float))["dq"]))) < 1e-3
    r = N.solve(N.start(np.asarray(spec["x_base"], float)), tol=1e-12)
    assert r["success"]
    y, F, _, _ = N.outputs(r)
    assert np.asarray(y, float)[:3] == pytest.approx([100.0, 50.0, 0.0], abs=1e-5)
    rat = spec["rations"]["DCOW"]
    for j, f in enumerate(rat.feeds):
        assert F[("DCOW", f)] == pytest.approx(50.0 * float(rat.x0[j]), rel=1e-6)
    if members:
        Fm = N.last_F_members
        for m, r_m, pairs in spec["member_rations"]["DCOW"]:
            xm = sum(v * float(y[c]) for c, v in pairs)
            for j, f in enumerate(r_m.feeds):
                assert Fm[("DCOW", m, f)] == pytest.approx(xm * float(r_m.x0[j]), rel=1e-6)
        assert sum(v * float(y[c]) for c, v in spec["member_rations"]["DCOW"][1][2]) == pytest.approx(30.0, rel=1e-6)
    if members:
        # the split columns are calibrated as CAPRI's member activities (their residual their linear term): the grass
        # balance's multiplier at the base stays the grass's base value (0.03 EUR/kg), the feeds' calibration's
        # expected dual, rather than the one the split column's first-order condition would set
        cal = C.CapriRegionalNLP(_toy_region(True)).calibrate(np.asarray(spec["x_base"], float))
        gi = next(k for k, (kind, i, jr, rs) in enumerate(N.gmap) if i == 0)
        assert cal["lam"][gi] / N.gmap[gi][3] == pytest.approx(30.0, rel=1e-6)
    # a 10% higher margin of the cows
    sp2 = dict(spec, c=np.asarray(spec["c"], float) + np.array([0.0, -0.1 * 2000.0, 0.0]))
    N2 = C.CapriRegionalNLP(sp2)
    r2 = N2.solve(N2.start(np.asarray(spec["x_base"], float)), tol=1e-10)
    assert r2["success"]
    y2, F2, _, _ = N2.outputs(r2)
    assert float(y2[1]) > 50.0 + 1e-3
    if members:
        Fm2 = N2.last_F_members
        for f in rat.feeds:
            assert F2[("DCOW", f)] == pytest.approx(sum(v for (a_, m_, f_), v in Fm2.items() if f_ == f), rel=1e-12)
        herds = [sum(v * float(y2[c]) for c, v in pairs) for _m, _r, pairs in spec["member_rations"]["DCOW"]]
        assert sum(herds) == pytest.approx(float(y2[1]), rel=1e-12) and min(herds) >= -1e-7


def test_the_members_manure_methane_is_their_own_on_their_herds():
    """EnvironmentalModule._member_ch4man_delta (supply.cattle_member_terms): with the bulls' split moved by z (BULL
    gains z stalls from BULH), the manure CH4 changes by z x the animal's CH4MAN per head x (rel'_BULL - rel'_BULH),
    the profile normalised to the base shares; nothing without a shift or with the setting off."""
    from types import SimpleNamespace
    import pandas as pd
    from capri_mod.environmental.environmental_module import EnvironmentalModule as E, GWP_CH4
    from capri_mod.settings import override
    ci = {"R1": {"BULF": pd.Series({"share_low": 0.3, "share_high": 0.7})}}
    prof = {("R1", "BULF"): {"BULL": {"ghg_CH4MAN": 0.8}, "BULH": {"ghg_CH4MAN": 1.2}}}
    env = SimpleNamespace(data={"cattle_intensity": ci, "ration_members": prof},
                          _ch4_per_head=lambda kind, r, a: 10.0)                 # kg CH4 per head
    res = SimpleNamespace(cattle_shift={"BULF": 2.0}, dairy_low_shift=0.0)       # 2000 stalls to BULL
    den = 0.3 * 0.8 + 0.7 * 1.2
    want = 2.0 * 1000.0 * 10.0 * (0.8 - 1.2) / den / 1e6 * GWP_CH4              # kt CO2-eq
    with override({"supply.cattle_member_terms": True}):
        assert E._member_ch4man_delta(env, "R1", res) == pytest.approx(want, rel=1e-12)
        assert E._member_ch4man_delta(env, "R1", SimpleNamespace(cattle_shift={}, dairy_low_shift=0.0)) == 0.0
    with override({"supply.cattle_member_terms": False}):
        assert E._member_ch4man_delta(env, "R1", res) == 0.0
