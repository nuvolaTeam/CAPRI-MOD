"""CAPRI's PMP quadratic of its cattle activities in the model's coordinates (DEP-9's gap G1; supply.cattle_member_pmp
"capri"): equations/supply_model/objective.py QUADRA_cattle_members and the members' terms per model head
(supply/livestock.py _member_pmp_block, pmp_capri_2030_cattle_members.csv)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from capri_mod.supply.equations.supply_model.objective import QUADRA_cattle_members
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
SUP30 = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "supply"


def _calves():
    """CALV's four members and its three splits (capri_data/codes/model_cattle_splits.csv: CALV:male CAMF/CAMR,
    CALV:female CAFF/CAFR, CALV:sex CAMR/CAFR)."""
    mem = ["CAFF", "CAFR", "CAMF", "CAMR"]
    splits = [("CAMF", "CAMR"), ("CAFF", "CAFR"), ("CAMR", "CAFR")]
    E = np.array([[1.0 if m == g else (-1.0 if m == v else 0.0) for g, v in splits] for m in mem])
    return mem, E


def test_the_block_is_capris_quadratic_on_the_members():
    """0.5 y' H y = 0.5 sum_m q_m x_m^2 at x = s X + E z for any (X, z); the herd's term with the splits free is the
    members' harmonic (the Schur complement, the form of before where its units agree), and the members' response to
    their margins is CAPRI's q_m^-1 (the base shares do not enter)."""
    rng = np.random.default_rng(7)
    mem, E = _calves()
    s = rng.uniform(0.05, 1.0, len(mem))
    s /= s.sum()
    q = rng.uniform(0.5, 9.0, len(mem))
    H = QUADRA_cattle_members(s, E, q)
    assert np.allclose(H, H.T) and np.all(np.linalg.eigvalsh(H) > 0)
    T = np.column_stack([s, E])
    for _ in range(20):
        y = rng.normal(size=1 + E.shape[1])
        x = T @ y
        assert 0.5 * y @ H @ y == pytest.approx(0.5 * float(np.sum(q * x * x)), rel=1e-12)
    schur = H[0, 0] - H[0, 1:] @ np.linalg.solve(H[1:, 1:], H[1:, 0])
    assert schur == pytest.approx(1.0 / float(np.sum(1.0 / q)), rel=1e-12)
    dr = rng.normal(size=len(mem))                      # the members' margin changes per head
    dy = np.linalg.solve(H, T.T @ dr)                   # the columns' response: H dy = T' dr
    assert np.allclose(T @ dy, dr / q, rtol=1e-11, atol=1e-13)


def test_the_form_of_before_splits_a_uniform_change_at_base_shares():
    """The form of before (the herd's harmonic term, the split's q_a + q_b, no cross term) splits a margin change of
    one EUR per head on both dairy members at their base shares; CAPRI at 1 / q_m (the gap G1 of plans/dep9)."""
    s = np.array([0.5, 0.5])
    q = np.array([2.0, 3.0])
    E = np.array([[1.0], [-1.0]])
    T = np.column_stack([s, E])
    old = np.diag([1.0 / (1.0 / q[0] + 1.0 / q[1]), q[0] + q[1]])
    dx_old = T @ np.linalg.solve(old, T.T @ np.ones(2))
    dx_new = T @ np.linalg.solve(QUADRA_cattle_members(s, E, q), T.T @ np.ones(2))
    assert dx_old[0] / dx_old.sum() == pytest.approx(0.5)
    assert dx_new[0] / dx_new.sum() == pytest.approx((1 / q[0]) / (1 / q[0] + 1 / q[1]))
    assert dx_old.sum() == pytest.approx(dx_new.sum())


def test_the_dairy_terms_per_head_are_the_dairy_tables():
    """q_m (L_m / (s_m X0))^2 from CAPRI's terms and levels (pmp_capri_2030_cattle_members.csv) is the dairy split's
    q_low / q_high at 2030 (dairy_intensity.csv, the base herd X0 = level_ratio x CAPRI's DCOW level of
    pmp_capri_2030_animals_members.csv): the members' terms per head in the units the model has used for DCOW."""
    t = pd.read_csv(SUP30 / "pmp_capri_2030_cattle_members.csv", float_precision="round_trip")
    pa = pd.read_csv(SUP30 / "pmp_capri_2030_animals_members.csv", float_precision="round_trip").set_index(
        ["region", "animal"])
    di = pd.read_csv(DATA_DIR / "2017" / "supply" / "dairy_intensity.csv", index_col=0,
                     float_precision="round_trip")
    tq = t[t.animal == "DCOW"].set_index(["region", "member"])
    n = 0
    for r in di.index:
        if (r, "DCOW") not in pa.index or (r, "DCOL") not in tq.index or (r, "DCOH") not in tq.index:
            continue
        X0 = float(pa.at[(r, "DCOW"), "level_ratio"]) * float(pa.at[(r, "DCOW"), "x_capri"])
        s = float(di.at[r, "share_low_2030"])
        for m, sh, col in (("DCOL", s, "q_low_capri2030"), ("DCOH", 1.0 - s, "q_high_capri2030")):
            q, L = float(tq.at[(r, m), "q"]), float(tq.at[(r, m), "level"])
            assert q * (L / (sh * X0)) ** 2 == pytest.approx(float(di.at[r, col]), rel=1e-12), (r, m)
        n += 1
    assert n == 250


def test_a_split_whose_member_has_no_level_at_the_year_is_dropped():
    """_split_terms_at_year: a cattle split without its members' shares at the year (CAPRI's year point has no level of
    one of its activities: Finland's CALV:male, no CAMF in CAPRI's 2030 reference) is dropped at the year and kept at
    the base year; the other splits take their year's values (DEP-9's gap G4)."""
    from capri_mod.projection.projection_module import _split_terms_at_year
    row = lambda lo, hi, lo30, hi30: pd.Series({"share_low": lo, "share_high": hi,       # noqa: E731
                                                "share_low_2030": lo30, "share_high_2030": hi30})
    ci = {"FI130000": {"CALV:male": row(0.000245, 0.519, float("nan"), float("nan")),
                       "CALV:female": row(0.02, 0.46, 0.011567, 0.460032)}}
    d30, d17 = {"cattle_intensity": dict(ci)}, {"cattle_intensity": dict(ci)}
    _split_terms_at_year(d30, 2030)
    _split_terms_at_year(d17, 2017)
    assert set(d30["cattle_intensity"]["FI130000"]) == {"CALV:female"}
    assert d30["cattle_intensity"]["FI130000"]["CALV:female"]["share_low"] == 0.011567
    assert set(d17["cattle_intensity"]["FI130000"]) == {"CALV:male", "CALV:female"}
