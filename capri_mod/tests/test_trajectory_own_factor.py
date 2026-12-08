"""KNOWN_ISSUES K269/K270: the projection's growth factors are each region's own (no stand-in).

CAPRI's 2030 reference (capri_data/scenarios/capri_ref_2030) carries every cell CAPRI grows; a region without its factor
stops the projection (projection_module.project_data, _check_no_factor). Until 8 December 2026 such a cell took the
per-activity median of the EU's regions (BaselineTrajectory.factor's fallback), a proxy CAPRI does not have. The trend
trajectory captrd_2030 is built as CAPRI's reference since (captrd_import.trajectory_factors, over CAPTRD's base mean,
K270) and stops the same way."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[2]
REF = ROOT / "capri_data" / "scenarios" / "capri_ref_2030"


def test_strict_factor_is_none_where_the_region_has_no_own_factor():
    from capri_mod.projection import BaselineTrajectory
    t = BaselineTrajectory.from_file(str(REF))
    assert t.factor("yields", "SWHE", 2030, region="AT120000", strict=True) == pytest.approx(
        t.factor("yields", "SWHE", 2030, region="AT120000"), rel=0)
    # a column the trajectory carries no factor of in any region (the herd table's COWS total): no factor, strictly
    assert t.factor("herds", "COWS", 2030, region="AT120000", strict=True) is None
    assert t.factor("herds", "COWS", 2030, region="AT120000") == 1.0


def test_heifers_of_capris_replacement_heifers_alone_take_heirs_factor():
    """Albania, Bosnia and Herzegovina, Montenegro and Slovakia's regions have CAPRI's replacement heifers HEIR alone
    (no HEIF, HEIL, HEIH in 2017 or 2030): the model's heifers' yield there is HEIR's (build_animal_yields.py), its
    factor HEIR's own, 1.0 (YILD 1000 in both years); until 8 December 2026 the EU median of HEIF's, 1.026."""
    r = pd.read_csv(REF / "regional.csv")
    h = r[(r.block == "yields") & (r.item == "HFRS")].set_index("region").factor
    for reg in ("AL000000", "BA000000", "MO000000", "SK010000", "SK020000", "SK030000", "SK040000"):
        assert h[reg] == 1.0, reg
    assert h["AT120000"] == pytest.approx(1.0467, abs=1e-4)          # HEIF's (HEIL, HEIH), as before


def test_the_check_counts_only_cells_with_a_level_at_the_year():
    from capri_mod.projection.projection_module import ProjectionModule
    areas = pd.DataFrame({"SWHE": [10.0, 0.0]}, index=["R1", "R2"])
    herds = pd.DataFrame({"HFRS": [5.0, 0.0]}, index=["R1", "R2"])
    data = {"areas": areas, "animal_numbers": herds}
    nf = [("yields", "R1", "SWHE"), ("yields", "R2", "SWHE"), ("yields", "R1", "HFRS"), ("herds", "R2", "HFRS"),
          ("yields", "R1", "NECR")]
    bad = ProjectionModule._check_no_factor(data, nf, True, 2030)
    assert [(b, r, c) for b, r, c, _ in bad] == [("yields", "R1", "SWHE"), ("yields", "R1", "HFRS")]


def test_trajectory_factors_composites_zeros_and_land():
    """captrd_import.trajectory_factors, the one function of both trajectories: CAPRI's target over base as it is, the
    model's heifers the sum of their CAPRI activities' levels (HEIL + HEIH + HEIR; CAPRI's aggregate row HEIF is not
    one of them, K271), a target level not listed is 0, CAPRI's land aggregates from their crops."""
    from capri_mod.projection.captrd_import import trajectory_factors, DATA_landUseAgg_LEVL
    v = {("AT120000", "HEIF", "LEVL", "2017"): 20.0, ("AT120000", "HEIF", "LEVL", "2030"): 30.0,
         ("AT120000", "HEIR", "LEVL", "2017"): 20.0, ("AT120000", "HEIR", "LEVL", "2030"): 10.0,
         ("AT120000", "SWHE", "LEVL", "2017"): 100.0, ("AT120000", "SWHE", "LEVL", "2030"): 150.0,
         ("AT120000", "OLIV", "LEVL", "2017"): 4.0, ("ES610000", "OLIV", "LEVL", "2030"): 900.0,
         ("AT120000", "APPL", "LEVL", "2017"): 2.0, ("AT120000", "APPL", "LEVL", "2030"): 1.0,
         ("AT120000", "SWHE", "YILD", "2017"): 5.0, ("AT120000", "SWHE", "YILD", "2030"): 0.5}
    DATA_landUseAgg_LEVL(v, ("2017", "2030"))
    assert v[("AT120000", "FRUN", "LEVL", "2017")] == 6.0 and v[("AT120000", "FRUN", "LEVL", "2030")] == 1.0
    growth, reg = trajectory_factors(v, "2017", "2030")
    r = reg["herds"]["AT12"]
    assert r["HFRS"]["2030"] == pytest.approx(0.5)              # HEIR's alone: the HEIF row is not an activity
    assert r["HEIT"]["2030"] == pytest.approx(1.0)              # CAPRI's HEIF row + HEIR (a composite of the series)
    assert r["SWHE"]["2030"] == pytest.approx(1.5)
    # CAPRI's zero (GAMS stores none): the region and the activity reported at 2030, not the cell
    assert r["OLIV"]["2030"] == 0.0
    assert reg["yields"]["AT12"]["SWHE"]["2030"] == pytest.approx(0.1)          # no band
    assert reg["land"]["AT12"]["PERMANENT"]["2030"] == pytest.approx(1.0 / 6.0)
    assert reg["land"]["AT12"]["ARABLE"]["2030"] == pytest.approx(1.5)


def test_the_trend_trajectory_carries_each_regions_factor():
    """captrd_2030 (CAPTRD's series over its base mean BASM, which is CAPRI's 2017 results): Austria's AT12 soft wheat
    161.700 / 179.194, CAPRI's 2030 reference's factor; its heifers HEIF + HEIR (25.178 + 33.430 against 23.830 +
    33.885); its arable land CAPRI's ARAC, the sum of its crops (699.197 against 714.910, CAPRI's 2017 ARAC); every model
    region has the land types."""
    r = pd.read_csv(ROOT / "capri_data" / "scenarios" / "captrd_2030" / "regional.csv")
    f = r.set_index(["block", "region", "item"]).factor
    ref = pd.read_csv(REF / "regional.csv").set_index(["block", "region", "item"]).factor
    assert f[("herds", "AT120000", "SWHE")] == pytest.approx(161.699861 / 179.193578, rel=1e-6)
    assert f[("herds", "AT120000", "SWHE")] == pytest.approx(ref[("herds", "AT120000", "SWHE")], rel=1e-6)
    assert f[("herds", "AT120000", "HFRS")] == pytest.approx((25.177628 + 33.429739) / (23.830089 + 33.885470), rel=1e-6)
    assert f[("land", "AT120000", "ARABLE")] == pytest.approx(699.197304 / 714.910494, rel=1e-6)
    regions = pd.read_csv(ROOT / "capri_data" / "codes" / "regional_units.csv").region
    land = r[r.block == "land"]
    assert set(regions) <= set(land.region)


def test_an_animals_factor_is_its_capri_activities_level_growth():
    """The switch to CAPRI's activity levels (9 December 2026, step S1a): the model's animal is the sum of its CAPRI
    activities' levels (codes/model_activities.csv), so its factor is that sum's growth and its yield's the growth of
    CAPRI's YILD weighted by the activities' levels (the model's yield, build_animal_yields.py). The dairy cows DCOL +
    DCOH (AT12, CAPRI's 2017 results and 2030 reference rounded); the fattening pigs their own; the heifers HEIL + HEIH
    + HEIR (step S1b), a herd-type HEIF row (K271) not used."""
    from capri_mod.projection.captrd_import import trajectory_factors
    L = {"DCOL": (28.5, 26.1), "DCOH": (28.5, 30.2), "PIGF": (300.0, 290.0),
         "HEIL": (11.915045, 12.588815), "HEIH": (11.915045, 12.588813), "HEIR": (33.885470, 33.429742)}
    Y = {"DCOL": (6100.0, 6500.0), "DCOH": (8200.0, 8900.0), "PIGF": (95.0, 97.0),
         "HEIL": (264.547596, 278.030896), "HEIH": (396.821394, 414.231801), "HEIR": (1000.0, 1000.0)}
    v = {}
    for a, (l17, l30) in L.items():
        v[("AT120000", a, "LEVL", "2017")], v[("AT120000", a, "LEVL", "2030")] = l17, l30
        v[("AT120000", a, "YILD", "2017")], v[("AT120000", a, "YILD", "2030")] = Y[a]
    v[("AT120000", "HEIF", "LEVL", "2017")], v[("AT120000", "HEIF", "LEVL", "2030")] = 18.0, 19.5   # herd-type row
    _, reg = trajectory_factors(dict(v), "2017", "2030")
    H = ("HEIL", "HEIH", "HEIR")
    l17, l30 = sum(L[a][0] for a in H), sum(L[a][1] for a in H)
    assert reg["herds"]["AT12"]["HFRS"]["2030"] == pytest.approx(l30 / l17, rel=1e-12)
    y17 = sum(L[a][0] * Y[a][0] for a in H) / l17
    y30 = sum(L[a][1] * Y[a][1] for a in H) / l30
    assert reg["yields"]["AT12"]["HFRS"]["2030"] == pytest.approx(y30 / y17, rel=1e-12)
    assert reg["herds"]["AT12"]["DCOW"]["2030"] == pytest.approx((26.1 + 30.2) / 57.0, rel=1e-12)
    y17 = (28.5 * 6100 + 28.5 * 8200) / 57.0
    y30 = (26.1 * 6500 + 30.2 * 8900) / (26.1 + 30.2)
    assert reg["yields"]["AT12"]["DCOW"]["2030"] == pytest.approx(y30 / y17, rel=1e-12)
    assert reg["herds"]["AT12"]["PIGF"]["2030"] == pytest.approx(290.0 / 300.0, rel=1e-12)
    assert reg["yields"]["AT12"]["PIGF"]["2030"] == pytest.approx(97.0 / 95.0, rel=1e-12)
