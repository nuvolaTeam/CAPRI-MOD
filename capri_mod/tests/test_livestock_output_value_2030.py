"""CAPRI's 2030 output value per unit of level of the model's animals (KNOWN_ISSUES K273): the table
(tools/build/build_livestock_output_value_2030.py) is the level-weighted mean of CAPRI's TOOU of the animal's
activities, and the projection takes it at the 2030 market year over the deflator (ProjectionModule.DATA_TOOU_Y)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from capri_mod.csvio import read_csv

ROOT = Path(__file__).resolve().parents[2]
TAB = ROOT / "capri_data" / "baselines" / "capri_greendeal_ref" / "1730" / "supply" / "livestock_output_value_coef_2030.csv"
KEEP = (ROOT / "capri_data" / "sources" / "raw" / "capri" / "results" / "res_2_1730greendeal_refdefaulta"
        / "activity_toou_2030.parquet")
MEMBERS = {"DCOW": ("DCOL", "DCOH"), "BULF": ("BULL", "BULH"), "HFRS": ("HEIL", "HEIH", "HEIR"),
           "CALV": ("CAMF", "CAFF", "CAMR", "CAFR")}


@pytest.mark.skipif(not KEEP.exists(), reason="the kept extract of CAPRI's 2030 reference is not present")
def test_the_table_is_the_level_weighted_mean_of_capris_toou():
    t = read_csv(TAB, index_col=0)
    k = pd.read_parquet(KEEP)
    v = {(r, a, i): x for r, a, i, x in zip(k.region, k.activity, k["item"], k.value)}
    n = 0
    for r in t.index:
        for an in t.columns:
            if pd.isna(t.at[r, an]):
                continue
            acts = MEMBERS.get(an, (an,))
            L = sum(v.get((r, a, "LEVL"), 0.0) for a in acts)
            want = sum(v.get((r, a, "LEVL"), 0.0) * v.get((r, a, "TOOU"), 0.0) for a in acts) / L
            assert t.at[r, an] == pytest.approx(want, rel=1e-12), (r, an)
            n += 1
    assert n > 2500
    # Austria's AT330000 heifers: HEIL, HEIH, HEIR's TOOU 1358.21, 2103.13, 1355.10 EUR per head in the reference
    assert 1355.0 < t.at["AT330000", "HFRS"] < 2104.0


def test_the_loader_finds_the_years_table():
    """The table is in the loader's folder map (capri_mod/data/loaders.py _FILE_CATEGORY): without it the model read
    no table and the projection kept its own TOOU (found by the six-unit run of 9 December 2026)."""
    from capri_mod.data.loaders import resolve_data_file
    p = resolve_data_file(ROOT / "capri_data", "livestock_output_value_coef_2030.csv")
    assert p is not None and p.resolve() == TAB.resolve()


def test_the_projection_takes_capris_2030_toou_over_the_deflator():
    from capri_mod.projection.projection_module import ProjectionModule
    from capri_mod.supply import inputs as _inputs
    t = read_csv(TAB, index_col=0)
    toou = pd.DataFrame({"HFRS": [1.0, 2.0], "SCOW": [3.0, float("nan")]}, index=["AT330000", "XX000000"])
    data = {"livestock_output_value_coef_y": t, "livestock_output_value_coef": toou}
    sim = _inputs.sim_year()
    ProjectionModule.DATA_TOOU_Y(data, sim)
    defl = _inputs.money_deflator(sim)
    assert toou.at["AT330000", "HFRS"] == pytest.approx(t.at["AT330000", "HFRS"] / defl, rel=1e-15)
    assert toou.at["AT330000", "SCOW"] == pytest.approx(t.at["AT330000", "SCOW"] / defl, rel=1e-15)
    assert toou.at["XX000000", "HFRS"] == 2.0                    # a region without CAPRI's value keeps its own
    assert pd.isna(toou.at["XX000000", "SCOW"])
    # not at another year (the base year's run keeps its own)
    toou2 = pd.DataFrame({"HFRS": [1.0]}, index=["AT330000"])
    ProjectionModule.DATA_TOOU_Y({"livestock_output_value_coef_y": t, "livestock_output_value_coef": toou2}, 2017)
    assert toou2.at["AT330000", "HFRS"] == 1.0
