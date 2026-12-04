"""CAPRI's cattle activities as the regional NLP's columns (supply.cattle_form "members"; capri_mod/supply/regional_nlp/
member_columns.py; the sets plan's step S4 in form A, plans/dep9/CAPRI_SETS_S1_S4A_2026-12-03.md in the knowledge
base): the model animal and its split columns eliminated by the members' map, the same problem as the split form."""
import numpy as np
import pytest


def test_member_map_inverts_the_members_rows():
    """R = -(J_mem,C)^-1 turns the members' rows h + J X_C = 0 into X_C = R h (a split DCOW: X, z with the members'
    rows h_L = s_L X + z, h_H = s_H X - z in the model's scaling)."""
    from capri_mod.supply.regional_nlp.member_columns import member_map
    sL, sH = 0.42, 0.58
    J = -np.array([[sL, 1.0], [sH, -1.0]])
    R = member_map(J)
    h = np.array([30.0, 45.0])
    X, z = R @ h
    assert X == pytest.approx(75.0) and sL * X + z == pytest.approx(30.0) and sH * X - z == pytest.approx(45.0)


def test_the_members_as_columns_give_the_split_forms_solution():
    """The hand-built dairy region of test_member_rations.py with its members (DCOL, DCOH on their herds), a 10% higher
    margin of the cows: solved in the split form and with the members as the solver's columns, the reduction active only
    in the second (X and z eliminated, the members' herds the variables), and the same primal-dual point: the full
    vector, the objective, the rows' and the bounds' multipliers (the members' rows' from the eliminated columns'
    first-order conditions) to the solver's tolerance."""
    from capri_mod.settings import override
    from capri_mod.supply import capri_regional_nlp as C
    from capri_mod.tests.test_member_rations import _calibrated, _toy_region
    spec = _calibrated(_toy_region(True))
    sp2 = dict(spec, c=np.asarray(spec["c"], float) + np.array([0.0, -0.1 * 2000.0, 0.0]))
    out = {}
    for form in ("splits", "members"):
        with override({"supply.cattle_form": form}):
            N = C.CapriRegionalNLP(sp2)
            red = N.member_reduction()
            r = N.solve(N.start(np.asarray(spec["x_base"], float)), tol=1e-12)
            assert r["success"], (form, r["status"])
            out[form] = (red, r, N)
    assert out["splits"][0] is None
    red = out["members"][0]
    assert red is not None and red["C"] == [1, 2], (red, out["members"][2].member_reduction_skip)
    a, b = out["members"][1], out["splits"][1]
    ya, yb = (np.asarray(out[k][2].outputs(out[k][1])[0], float) for k in ("members", "splits"))
    assert float(yb[1]) > 50.0 + 1e-3                           # the herd moved
    assert np.allclose(ya, yb, rtol=1e-7, atol=1e-7)
    assert a["f"] == pytest.approx(b["f"], rel=1e-9, abs=1e-9)
    assert np.allclose(a["x"], b["x"], rtol=1e-7, atol=1e-7)
    assert np.allclose(a["lam_g"], b["lam_g"], rtol=1e-5, atol=1e-6)
    assert np.allclose(a["lam_x"], b["lam_x"], rtol=1e-5, atol=1e-6)
