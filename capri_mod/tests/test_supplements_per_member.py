"""CAPRI's feed supplements per CAPRI cattle activity in the regional NLP (supply.supplements_per_member, register
DEP-53; capri_mod/supply/regional_nlp/supplement_members.py), on the hand-built dairy region of test_member_rations.py
with a linseed column."""
import numpy as np
import pytest

from capri_mod.tests.test_member_rations import _toy_region

#: the members' linseed data (supplement_effects_members.csv's columns at the run's settings, the form of
#: supply/supplement_members.py supp_members_spec): MaxShare, cost per head adopting, pmpParSqr per unit of the share,
#: relSubs0, the energy and protein supply relative to the requirement at the full share, the enteric CH4 change, ShrOfDM
#: and the dry-matter intake per head and year
MEM = {"DCOL": {"m1": 0.38, "c": 230.0, "r0": 0.05, "d": {"E": -0.14, "P": -0.26}, "ch4": -0.25, "shr": 0.05,
                "D": 6100.0},
       "DCOH": {"m1": 0.35, "c": 270.0, "r0": 0.05, "d": {"E": -0.13, "P": -0.23}, "ch4": -0.25, "shr": 0.05,
                "D": 7200.0}}
FAT = {"FGRA": 0.005, "FCER": 0.02, "FPRO": 0.03}


def _spec():
    """The toy region with DCOW's linseed column z (index 3: heads adopting, livestock.py _genetics_columns' rows
    genet_z_DCOW_LINE_Tot_lo / _hi and its requirement change on DCOW's ration), the members' shares on it and the
    ration fat limit."""
    from capri_mod.projection.equations.breeding import p_ghgMiti_pmpParsqr_genet
    s = _toy_region(True)
    n = 4
    Q = np.zeros((n, n)); Q[:3, :3] = s["Q"]; Q[3, 3] = 0.1
    A = np.hstack([s["A"], np.zeros((s["A"].shape[0], 1))])
    lo = np.zeros(n); lo[3] = -1.0
    hi = np.zeros(n); hi[3] = 1.0; hi[1] = -0.36
    A = np.vstack([A, lo, hi])
    rat = s["rations"]["DCOW"]
    s.update(Q=Q, c=np.concatenate([s["c"], [30.0]]), A=A, b=np.concatenate([s["b"], [1e-9, 1e-9]]),
             labels=list(s["labels"]) + ["genet_z_DCOW_LINE_Tot_lo", "genet_z_DCOW_LINE_Tot_hi"],
             x_base=np.concatenate([s["x_base"], [0.0]]))
    s["req_extra"] = {"DCOW": list(s["req_extra"]["DCOW"]) + [(3, {"E": -0.135 * float(rat.E),
                                                                 "P": -0.245 * float(rat.P)})]}
    mem = {}
    for m, e in MEM.items():
        g = p_ghgMiti_pmpParsqr_genet(e["c"], 1.2, e["r0"], 0.0, 0.1) / e["m1"]
        mem[m] = dict(e, unit=f"DCOW|{m}", gamma=g)
    s["supp_members"] = {"DCOW": [{"option": "LINE_Tot", "col": 3, "ghg": 0.0, "members": mem}]}
    s["supp_fat"] = {"DCOW": {"col": 3, "shr": 0.05, "D": 6500.0, "fat": FAT}}
    return s


def _calibrated(spec):
    from capri_mod.supply import capri_regional_nlp as C
    cal = C.CapriRegionalNLP(spec).calibrate(np.asarray(spec["x_base"], float))
    assert cal["ok"], cal
    return dict(spec, dq=cal["dq"], dcnst=cal["dcnst"], dabat=cal["dabat"]), cal


def test_the_members_shares_keep_the_base_a_first_order_point():
    """The members' shares s_m (CAPRI's v_Miti per MAACT) replace the animal's column: its upper row dropped, its own
    cost out; the calibration's beta per share (line_nitr.gms l. 436-444 with the model's own marginal value) leaves
    the first-order condition at 0 at relSubs0 c per head, so a second calibration adds nothing, the base solves to
    itself with the shares at 0, and the share's bound multiplier is h0 relSubs0 c."""
    from capri_mod.supply import capri_regional_nlp as C
    spec, cal = _calibrated(_spec())
    assert {("suppm", "DCOW", "LINE_Tot", m) for m in MEM} <= set(cal["dabat"])
    N = C.CapriRegionalNLP(spec)
    assert "genet_z_DCOW_LINE_Tot_hi" in N.dropped
    cal2 = N.calibrate(np.asarray(spec["x_base"], float))
    for m in MEM:
        assert abs(cal2["dabat"][("suppm", "DCOW", "LINE_Tot", m)]) < 1e-6 * MEM[m]["c"]
    r = N.solve(N.start(np.asarray(spec["x_base"], float)), tol=1e-12)
    assert r["success"]
    y = np.asarray(N.f_y(r["x"]), float).ravel()
    assert y[:4] == pytest.approx([100.0, 50.0, 0.0, 0.0], abs=1e-5)
    out = N.suppm_outputs(r["x"])
    assert max(abs(d["share"]) for d in out.values()) < 1e-7
    o = N.suppm["off"]
    for k, v in enumerate(N.suppm["vars"]):
        i_, s_h = N.mem_h[v["u"]]
        h0 = float(r["x"][N.mem_off + i_]) * s_h
        # IPOPT's bound multiplier (lam_x < 0 at a lower bound) = the share's reduced cost at 0
        assert -float(r["lam_x"][o + k]) == pytest.approx(h0 * v["r0"] * v["c"], rel=1e-4)


def test_a_subsidy_moves_the_members_shares_and_the_column_follows():
    """With a subsidy on DCOL's linseed beyond its cost the member adopts up to its MaxShare at most, DCOH not; the
    animal's column equals the members' heads adopting (genet_heads_members), DCOL's energy requirement on the feeds
    falls by d_E s per head (REQSE_supplements) and its ration fat share is the feeds' plus ShrOfDM s
    (SupplementPerc_member)."""
    from capri_mod.supply import capri_regional_nlp as C
    spec, _ = _calibrated(_spec())
    da = dict(spec["dabat"])
    da[("suppm", "DCOW", "LINE_Tot", "DCOL")] -= 1.5 * MEM["DCOL"]["c"]
    N = C.CapriRegionalNLP(dict(spec, dabat=da))
    r = N.solve(N.start(np.asarray(spec["x_base"], float)), tol=1e-10)
    assert r["success"]
    x = r["x"]
    out = N.suppm_outputs(x)
    sL, sH = out[("DCOW", "LINE_Tot", "DCOL")]["share"], out[("DCOW", "LINE_Tot", "DCOH")]["share"]
    assert 1e-3 < sL <= MEM["DCOL"]["m1"] + 1e-8 and abs(sH) < 1e-6
    y = np.asarray(N.f_y(x), float).ravel()
    assert float(y[3]) == pytest.approx(sum(d["heads"] for d in out.values()), rel=1e-8)
    # DCOL's REQSE_ for energy: its feeds' supply over its requirement = 1 + d_E s
    fd = {f: float(x[N.n0 + k]) * N.feeds[k][4] for k, (u, f, r_, j, s_) in enumerate(N.feeds) if u == "DCOW|DCOL"}
    r_m = N.feed_units["DCOW|DCOL"][1]
    E = sum(float(r_m.e[j]) * (fd[f] if f in fd else float(r_m.x0[j])) for j, f in enumerate(r_m.feeds))
    assert E / float(r_m.e @ r_m.x0) == pytest.approx(1.0 + MEM["DCOL"]["d"]["E"] * sL, rel=1e-7)
    # the member's ration fat limit
    fat = N.supplement_fat_share(x, "DCOW|DCOL")
    want = sum(FAT.get(f, 0.0) * (fd[f] if f in fd else float(r_m.x0[j])) for j, f in enumerate(r_m.feeds))
    assert fat == pytest.approx(want / MEM["DCOL"]["D"] + 0.05 * sL, rel=1e-9)
    assert "DCOW" not in N.supp_fat and "DCOW|DCOL" in N.supp_fat
