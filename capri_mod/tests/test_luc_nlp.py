"""CAPRI's land-use change estimation and its LULUCF gases in the regional NLP under a GLUC price
(capri_mod/supply/regional_nlp/luc.py), against the same equations solved after the regional solve
(capri_mod/environmental/luc.py) and the rows evaluated there (capri_mod/environmental/lulucf.py unit_accounts):
- the block's rows solved at given land types give the estimation's transitions;
- GLUC at that point is the accounts' GLUC;
- GLUC's total derivative with respect to a land move (through the transitions, the implicit function of the rows) is
  the finite difference of the after-solve chain."""
from __future__ import annotations

import numpy as np
import pytest

ca = pytest.importorskip("casadi")

UNITS = ("DK000000", "MT000000")                 # Malta: six transitions with a spike prior, fixed at their modes
TYPES = ("ARAC", "FRUN", "GRAS", "FORE", "OLND", "ARTIF")


class _Host:
    """The parts of CapriRegionalNLP the block uses: _pv (data values as constants here)."""

    def _pv(self, v):
        a = np.atleast_1d(np.asarray(v, float)).ravel()
        return ca.DM(a) if len(a) > 1 or np.ndim(v) > 0 else float(a[0])


@pytest.fixture(scope="module", params=UNITS)
def block(request):
    UNIT = request.param
    from capri_mod.environmental.luc import LUCModel
    from capri_mod.supply.regional_nlp.luc import NLPLucBlock
    M = LUCModel.get()
    v = M.v[UNIT]
    pri = M.priors(UNIT)
    L0 = {t: float(v[t]) for t in TYPES}                 # the base: CAPRI's 2030 land types
    y = ca.SX.sym("y", len(TYPES))
    spec = {"luc": {"tax": 50.0, "unit": UNIT, "cols": {t: i for i, t in enumerate(TYPES)}, "L0": L0, "pri": pri,
                    "start": {"x": list(pri["level_cal"]), "mu": [0.0] * 6, "lambda": [0.0] * 6}, "hist": {}}}
    h = _Host()
    g_rows, lbg, ubg, lbx, ubx = [], [], [], [], []
    X, obj = NLPLucBlock._luc_block(h, spec, ca.SX.sym("x0", 0), y, 0, g_rows, lbg, ubg, lbx, ubx)
    w = X
    g = ca.vertcat(*g_rows) - ca.DM(lbg)
    G = ca.Function("G", [w, y], [g])
    F = ca.Function("F", [w, y], [obj / 50.0])          # GLUC, kt CO2-eq
    rf = ca.rootfinder("rf", "newton", G, {"abstol": 1e-12, "max_iter": 100})
    L = h.luc
    w0 = np.concatenate([np.ones(L["nz"]), np.zeros(11)])
    return {"M": M, "pri": pri, "L0": L0, "G": G, "F": F, "rf": rf, "w0": w0, "L": L, "w": w, "y": y, "g": g,
            "obj": obj, "unit": UNIT}


def _land(L0, d):
    return np.array([L0[t] + d.get(t, 0.0) for t in TYPES])


def _after(b, d):
    UNIT = b["unit"]
    """The after-solve chain at the land change d: the estimation's transitions and the accounts' GLUC."""
    from capri_mod.environmental.lulucf import supply_coefficients, unit_accounts
    from capri_mod.supply.equations.supply_model.land import e_landTypes_to_LUclass
    out = b["M"].solve(UNIT, d)
    assert out["ok"]
    pri = b["pri"]
    fin = e_landTypes_to_LUclass(dict(pri["classes"]), {t: d.get(t, 0.0) for t in TYPES}, pri["shG"], pri["shW"],
                                 pri["shR"])
    lv = {t: b["L0"][t] + d.get(t, 0.0) for t in ("ARAC", "FRUN", "GRAS")}
    lv.update(CROP=fin["CROP"], GRSLND=fin["GRSLND"])
    sc = supply_coefficients()
    acc = unit_accounts(UNIT, sc["coef"], out["transitions"], lv, {}, levels_y=sc["levels_y"][UNIT])
    return out, float(acc["emissions"]["GLUC"])


@pytest.mark.parametrize("dd", [{}, {"ARAC": 0.02, "FORE": -0.02}, {"GRAS": -0.015, "OLND": 0.01, "ARAC": 0.005}])
def test_the_rows_give_the_estimations_transitions_and_gluc(block, dd):
    """dd: land moves as shares of the unit's arable land."""
    b = block
    d = {t: v * b["L0"]["ARAC"] for t, v in dd.items()}
    yv = _land(b["L0"], d)
    w = np.asarray(b["rf"](b["w0"], yv)).ravel()
    assert float(np.max(np.abs(np.asarray(b["G"](w, yv)).ravel()))) < 1e-9
    out, gl = _after(b, d)
    x_nlp = w[:b["L"]["nz"]] * b["L"]["m"]
    x_aft = np.array([out["transitions"][k] for k in b["pri"]["pos"]])
    assert np.max(np.abs(x_nlp - x_aft) / np.maximum(1.0, np.abs(x_aft))) < 1e-8
    assert float(b["F"](w, yv)) == pytest.approx(gl, rel=1e-9, abs=1e-9)


def test_gluc_derivative_through_the_transitions(block):
    """dGLUC/dL along ARAC + h, FORE - h: the implicit derivative of the block's rows against the after-solve chain's
    central difference."""
    b = block
    w_, y_, g_, F_ = b["w"], b["y"], b["g"], b["obj"] / 50.0
    J = ca.Function("J", [w_, y_], [ca.jacobian(g_, w_), ca.jacobian(g_, y_), ca.jacobian(F_, w_), ca.jacobian(F_, y_)])
    yv = _land(b["L0"], {})
    w = np.asarray(b["rf"](b["w0"], yv)).ravel()
    gw, gy, fw, fy = (np.asarray(m_) for m_ in J(w, yv))
    dy = np.zeros(len(TYPES)); dy[TYPES.index("ARAC")] = 1.0; dy[TYPES.index("FORE")] = -1.0
    dw = -np.linalg.solve(gw, gy @ dy)
    dG = float(np.ravel(fw @ dw + fy @ dy)[0])
    h = 1e-6 * b["L0"]["ARAC"]
    _, gp = _after(b, {"ARAC": h, "FORE": -h})
    _, gm = _after(b, {"ARAC": -h, "FORE": h})
    assert dG == pytest.approx((gp - gm) / (2 * h), rel=1e-5)
    assert abs(dG) > 0                                   # the move has a LULUCF cost or credit
