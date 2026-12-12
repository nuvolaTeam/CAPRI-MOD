"""CAPRI's market pre-steps (capri_mod/market/market_prestep.py; arm/simu_prestep.gms, process_solution.gms): the groups'
order and rounds as CAPRI's statements give them, and the sub-models of the lifted market system."""
import numpy as np
import pytest

from capri_mod.market import market_prestep as P
from capri_mod.paths import data_dir_of

M = 15


def _sets():
    from capri_mod.data.definitions import capri_pairs, capri_set
    grp_xx = list(capri_pairs("XXGRP_XX"))
    XXGRP = list(capri_set("XXGRP"))
    singles = [c for c in capri_set("XX") if any(g == c for g, _ in grp_xx)]
    return grp_xx, XXGRP, singles, list(capri_set("SED")), set(capri_set("CAK")), set(capri_set("OIL"))


def test_capris_groups_are_read_from_its_sets():
    """XXGRP_XX (arm/arm_sets.gms l. 515-563, 679-680): a seed's own group holds its oil and cake; XMILK the dairy
    products and MILK; the top groups the union of their intermediate groups."""
    grp_xx, XXGRP, singles, seeds, cak, oil = _sets()
    mem = {}
    for g, x in grp_xx:
        mem.setdefault(g, set()).add(x)
    assert mem["RAPE"] == {"RAPE", "RAPO", "RAPC"} and mem["SOYA"] == {"SOYA", "SOYO", "SOYC"}
    assert "MILK" in mem["XMILK"] and {"BUTT", "CHES"} <= mem["XMILK"]
    assert mem["XFULL"] == mem["XCERE"] | mem["XREST"]
    assert mem["XFPRO"] == mem["XOILS"] | mem["XFRVG"]
    assert mem["XANIM"] == mem["XMEAT"] | mem["XMILK"]
    assert XXGRP[-2:] == ["XLAND", "XFEDE"] and set(seeds) == {"RAPE", "SUNF", "SOYA"}


def test_the_first_step_starts_with_the_single_products():
    """l. 103-112: every single product but the cakes, oils and MILK, at 60; the groups at -1 (not yet solved)."""
    grp_xx, XXGRP, singles, seeds, cak, oil = _sets()
    lst = {}
    x = P.XXGRPS_at_start(1, M, lst, XXGRP, singles, seeds, grp_xx, cak, oil)
    assert x == {c for c in singles if c not in cak | oil | {"MILK"}}
    assert all(lst[g] == -1 for g in XXGRP) and all(lst[c] == 60 for c in x)


def test_a_later_step_starts_with_the_groups():
    """l. 73-96: up to round(4/15 x 15) = 4 every group at 60 (then 70: needing a solve); later only the groups that
    needed one in the previous step, a seed infeasible there (70) with it, XOILS then out (-1); the top groups out while
    their intermediate groups are in (l. 119-121)."""
    grp_xx, XXGRP, singles, seeds, cak, oil = _sets()
    lst = {g: 0.0 for g in XXGRP}
    x = P.XXGRPS_at_start(2, M, lst, XXGRP, singles, seeds, grp_xx, cak, oil)
    assert x == set(XXGRP) - {"XFULL", "XANIM", "XFPRO"} and all(lst[g] == 70 for g in XXGRP)
    lst = {g: 0.0 for g in XXGRP}
    lst.update({"XMILK": 60.0, "RAPE": 70.0})
    x = P.XXGRPS_at_start(5, M, lst, XXGRP, singles, seeds, grp_xx, cak, oil)
    assert x == {"XMILK", "RAPE"} and lst["XMILK"] == 70 and lst["XOILS"] == -1


def test_the_rounds_follow_capris_update():
    """l. 455-554 on a run of quick solves: the single products leave once solved, the intermediate groups enter
    (lst -1 -> 60) with XFEDE and XLAND; when they are solved, the last pre-step (p_lstPreStep 1) with the top groups
    (70, l. 166-170) and XFEDE and XLAND; when those are solved, done (p_lstPreStep 0, no group left)."""
    grp_xx, XXGRP, singles, seeds, cak, oil = _sets()
    present = set(XXGRP) | set(singles)
    lst = {}
    xx = P.XXGRPS_at_start(1, M, lst, XXGRP, singles, seeds, grp_xx, cak, oil)
    for c in list(xx):
        lst[c] = 0.0                                     # every single product solved quickly
    lp = P.XXGRPS_after_round(1, M, lst, xx, -1, XXGRP, singles, grp_xx, present)
    assert xx == {"XCERE", "XREST", "XOILS", "XFRVG", "XMEAT", "XMILK", "XLAND", "XFEDE"} and lp == -1
    for g in list(xx):
        lst[g] = 0.0                                     # every group solved quickly
    lp = P.XXGRPS_after_round(2, M, lst, xx, lp, XXGRP, singles, grp_xx, present)
    assert xx == {"XFULL", "XFPRO", "XANIM", "XFEDE", "XLAND"} and lp == 1
    assert lst["XFULL"] == lst["XFPRO"] == lst["XANIM"] == 70 and lst["XFEDE"] == lst["XLAND"] == 60
    for g in list(xx):
        lst[g] = 0.0
    lp = P.XXGRPS_after_round(3, M, lst, xx, lp, XXGRP, singles, grp_xx, present)
    assert xx == set() and lp == 0


def test_a_group_needing_more_steps_stays():
    """process_solution.gms l. 41-44, 68-73 with Newton's steps for CONOPT's time: more than market.prestep_steps
    steps -> 60 (another round), not converged -> 70 (CAPRI's infeasible), else 0."""
    assert P.p_lstIters_solved(2, True, 3) == 0 and P.p_lstIters_solved(4, True, 3) == 60
    assert P.p_lstIters_solved(1, False, 3) == 70
    assert P._round(6 / 15 * 15) == 6 and P._round(2.5) == 3 and P._round(-2.5) == -3


def test_a_groups_sub_model_pairs_its_unknowns_with_their_equations():
    """group_index on a two-region, three-product layout (two traded, MILK not): a product's r, sigmas, PA slice, its S
    and D column and its lifted use cells; a dairy product's group with MILK's column and the raw milk unknowns, the
    fat and protein ones apart."""
    lay = {"x": [("r_BUTT", 2), ("r_BARL", 2), ("sB_BUTT", 1), ("uE", 6), ("fede", 2), ("dr", 3), ("PA", 4), ("S", 6),
                 ("D", 6), ("L", 2)],
           "cols": ["BUTT", "MILK", "BARL"], "regions": ["A", "B"], "lift_cells": [("feed", 0, 2, 1.0), ("feed", 1, 0, 1.0)]}
    grp_xx = [("BUTT", "BUTT"), ("BARL", "BARL"), ("XMILK", "BUTT"), ("XMILK", "MILK"), ("XFEDE", "FEDE"),
              ("XLAND", "TCRP"), ("XCERE", "BARL"), ("XCERE", "WHEA")]
    g = P.group_index(lay, ["BUTT", "BARL"], {"BUTT": "BUTT", "BARL": "BARL"}, grp_xx)
    # offsets: r_BUTT 0-1, r_BARL 2-3, sB_BUTT 4, uE 5-10, fede 11-12, dr 13-15, PA 16-19, S 20-25, D 26-31, L 32-33
    idx, fp, nd = g["BARL"]
    assert list(idx) == [2, 3, 18, 19, 24, 25, 30, 31, 32] and fp.size == 0 and nd == 0
    idx, fp, nd = g["BUTT"]
    assert set(idx) == {0, 1, 4, 16, 17, 20, 21, 26, 27, 33, 22, 23, 28, 29, 7, 10} and nd == 1
    assert set(fp) == {5, 6, 8, 9}
    assert list(g["XFEDE"][0]) == [11, 12] and list(g["XLAND"][0]) == [13, 14, 15]
    assert set(g["XCERE"][0]) == set(g["BARL"][0])
    assert "MILK" not in g


@pytest.mark.slow
def test_the_pre_steps_reach_the_systems_solution():
    """On the base market at wheat +5% (the solver battery's shock), the market system from the base's solution with
    the pre-steps and without them: both converge, to the same solution within 1e-8 (the pre-steps a start, not the
    solve)."""
    from pathlib import Path
    from capri_mod.data.loaders import load_all_data
    from capri_mod.market.market_module import MarketModule
    from capri_mod.market.market_chain import build, solve
    from capri_mod.settings import override
    root = Path(__file__).resolve().parents[2]
    mm = MarketModule(load_all_data(str(data_dir_of(root))))
    exo = mm.capri_base_supply_rows()
    assert mm.solve(exogenous_supply=exo).converged
    e = exo.copy()
    e["SWHE"] = e["SWHE"] * 1.05
    out = {}
    for form in ("capri", "off"):
        with override({"market.prestep": form}):
            ctx = build(mm, mm.sv.bilat_last_r.copy(), e, None)
            x, ok, msg = solve(ctx, "auto")
            assert ok, msg
            out[form] = (np.asarray(x, float), ctx.get("prestep_report"))
    rep = out["capri"][1]
    assert rep is not None and rep["rounds"] and out["off"][1] is None
    assert np.max(np.abs(out["capri"][0] - out["off"][0]) / np.maximum(np.abs(out["off"][0]), 1.0)) < 1e-8


def _retry_case(monkeypatch, outcomes, retry=True):
    """solve_after_prestep on a stub: the pre-steps add 1 to the start and widen nothing; the body records its start
    and the bounds it sees, and answers from outcomes in turn."""
    from types import SimpleNamespace
    monkeypatch.setattr(P, "prestep", lambda ctx, x0, state, st: (x0 + 1.0, {"start": "single products", "rounds": []}))
    ctx = {"x0": np.zeros(3), "mm": SimpleNamespace(sv=SimpleNamespace(prestep_state=None)),
           "bounds": (np.full(3, -1.0), np.full(3, 1.0))}
    seen = []

    def body(c, method):
        seen.append((c["x0"].copy(), c["bounds"][0].copy()))
        c["bounds"] = (np.full(3, -9.0), np.full(3, 9.0))      # a widening inside the solve
        ok = outcomes[len(seen) - 1]
        return c["x0"] + 10.0 * len(seen), ok, f"solve {len(seen)} {'ok' if ok else 'failed'}"

    st = {"market.prestep_retry": retry}
    out = P.solve_after_prestep(ctx, "newton", st, body)
    return out, seen, ctx


def test_the_retry_without_the_pre_steps_acts_only_after_capris_way_failed(monkeypatch):
    """market.prestep_retry (beyond CAPRI): the solve after the pre-steps converges -> its result, one solve; it fails
    -> the same method again from the start without the pre-steps and the start's bounds, its result where it
    converges; both fail -> the first's result, the pre-steps' start kept; the retry off -> one solve."""
    (x, ok, msg), seen, ctx = _retry_case(monkeypatch, [True])
    assert ok and len(seen) == 1 and np.all(seen[0][0] == 1.0) and np.all(x == 11.0)
    (x, ok, msg), seen, ctx = _retry_case(monkeypatch, [False, True])
    assert ok and len(seen) == 2 and np.all(seen[1][0] == 0.0) and np.all(seen[1][1] == -1.0) and np.all(x == 20.0)
    assert ctx["prestep_report"]["retry"] == (True, "solve 2 ok") and "again without the pre-steps" in msg
    (x, ok, msg), seen, ctx = _retry_case(monkeypatch, [False, False])
    assert not ok and len(seen) == 2 and np.all(x == 11.0) and np.all(ctx["x0"] == 1.0)
    (x, ok, msg), seen, ctx = _retry_case(monkeypatch, [False], retry=False)
    assert not ok and len(seen) == 1 and ctx["prestep_report"]["retry"] is None
