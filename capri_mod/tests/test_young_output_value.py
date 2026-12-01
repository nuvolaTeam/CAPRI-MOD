"""The young animals sold per head in the 2030 projection (KNOWN_ISSUES K239): the young-animal tables carry the
year's young animals (c x v0 x f in total output, apply_capri_prices_2030), so the yield factor of
ProjectionModule._project_livestock scales the rest of the output value per head, not them."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[2]


def test_the_young_animals_sold_are_recorded_per_head():
    """apply_capri_prices_2030 records c x v0 x f (the year's, in total output) and c0 x v0 (the base year's, in the
    revenue) per region and producing animal; f the mean of the products' real price ratios (DK: YBUL, YHEI)."""
    from capri_mod.data.inputs import trajectories_dir
    from capri_mod.projection.prices import apply_capri_prices_2030, load_price_tables, _ms
    yt = {"DK000000": {"young": {"value_eur_head": 640.0, "produce": {"CALV": 0.75}, "use": {"BULF": 3.2}}}}
    y0 = {"DK000000": {"young": {"value_eur_head": 640.0, "produce": {"CALV": 0.77}, "use": {"BULF": 3.1}}}}
    d = {}
    apply_capri_prices_2030(d, trajectories_dir(ROOT / "capri_data", 2030), yt, {}, young_table_base=y0)
    ratio, eu = load_price_tables(trajectories_dir(ROOT / "capri_data", 2030))[:2]
    f = (ratio[(_ms("DK000000"), "YBUL")] + ratio[(_ms("DK000000"), "YHEI")]) / 2.0
    yo = d["young_output_value"]
    assert yo["livestock_output_value_coef"][("DK000000", "CALV")] == pytest.approx(0.75 * 640.0 * f, rel=1e-14)
    assert yo["livestock_revenue_coef"][("DK000000", "CALV")] == pytest.approx(0.77 * 640.0, rel=1e-14)
    assert ("DK000000", "BULF") not in yo["livestock_output_value_coef"]          # a user, not a producer


def test_the_yield_factor_leaves_the_young_animals_sold():
    """(v - y) x F + y per head: CALV's output value and revenue with its young animals sold apart, BULF's (none)
    scaled whole."""
    from capri_mod.projection.projection_module import ProjectionModule
    R = "DK000000"
    data = {"yields": pd.DataFrame({"CALV": [1.1], "BULF": [1.05]}, index=[R]),
            "livestock_output_value_coef": pd.DataFrame({"CALV": [743.0], "BULF": [3000.0]}, index=[R]),
            "livestock_revenue_coef": pd.DataFrame({"CALV": [706.0], "BULF": [2900.0]}, index=[R]),
            "young_output_value": {"livestock_output_value_coef": {(R, "CALV"): 485.0},
                                   "livestock_revenue_coef": {(R, "CALV"): 490.0}}}
    base = {"yields": pd.DataFrame({"CALV": [1.0], "BULF": [1.0]}, index=[R])}
    ProjectionModule._project_livestock(object.__new__(ProjectionModule), data, base, 2030)
    ov, rv = data["livestock_output_value_coef"], data["livestock_revenue_coef"]
    assert ov.at[R, "CALV"] == pytest.approx((743.0 - 485.0) * 1.1 + 485.0, rel=1e-14)
    assert rv.at[R, "CALV"] == pytest.approx((706.0 - 490.0) * 1.1 + 490.0, rel=1e-14)
    assert ov.at[R, "BULF"] == pytest.approx(3000.0 * 1.05, rel=1e-14)
    assert data["ration_scale"][(R, "CALV")] == pytest.approx((1.1, 1.1, 1.1))
