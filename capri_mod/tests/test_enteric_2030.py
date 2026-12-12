"""The cattle's enteric CH4 in a 2030 run takes CAPRI's own 2030 gross energy per region, model animal and CAPRI
activity (KNOWN_ISSUES K245; capri_data/baselines/capri_greendeal_ref/1730/environment/enteric_feed_factors_2030.csv,
tools/build/build_enteric_feed_factors_2030.py, from CAPRI's p_emisFeed of its 2030 calibration run); a base-year run
keeps the base year's table per member state (enteric_feed_factors.csv)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
T30 = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "enteric_feed_factors_2030.csv"


def test_the_2030_table_is_capris_p_emisfeed_ge():
    """CAPRI's values (2 December 2026, from its p_emisFeed): Ym 0.065; the Dutch calves' milk feeds FMIL 0.357 Mcal
    per kg DM (one value per member state: France 0.072, Poland 4.31), their whole milk FCOM 3.9928; the model animal's
    row the level- and feed-weighted mean of its activities', within their range."""
    t = pd.read_csv(T30, keep_default_na=False)
    assert set(t.ym.astype(float)) == {0.065}
    g = {(r.region, r.animal, r.member, r.feed): float(r.ge_mcal_per_kg_dm) for r in t.itertuples(index=False)}
    assert g[("NL220000", "CALV", "CAMR", "FMIL")] == pytest.approx(0.35697, rel=1e-4)
    assert g[("FR520000", "CALV", "CAMR", "FMIL")] == pytest.approx(0.072, rel=5e-3)
    assert g[("PL220000", "CALV", "CAMR", "FMIL")] == pytest.approx(4.31, rel=1e-3)
    assert g[("NL220000", "CALV", "CAMR", "FCOM")] == pytest.approx(3.9928, rel=1e-6)
    for (reg, an, mem, f), v in g.items():
        if mem == "" and reg == "NL220000":
            ms = [x for (r_, a_, m_, f_), x in g.items() if r_ == reg and a_ == an and m_ and f_ == f]
            assert min(ms) - 1e-12 <= v <= max(ms) + 1e-12, (an, f)


def test_every_cattle_herd_has_capris_2030_ge():
    """Every model region's cattle animal with a herd has its row and its CAPRI activities' rows (the bulls' BULL and
    BULH, the heifers' HEIL, HEIH and HEIR: CAPRI's p_emisFeed has its elementary activities, not the aggregates BULF
    and HEIF; the first table of 2 December 2026 had no bulls, which then fell back to the methane per head)."""
    from capri_mod.data.loaders import load_regional_animal_numbers
    h = load_regional_animal_numbers(DATA_DIR)
    t = pd.read_csv(T30, keep_default_na=False)
    have = {(r, a) for r, a, m in zip(t.region, t.animal, t.member) if m == ""}
    miss = [(r, a) for r in h.index for a in ("DCOW", "SCOW", "BULF", "HFRS", "CALV")
            if a in h.columns and float(h.at[r, a] or 0) > 0 and (r, a) not in have]
    assert not miss, miss[:5]
    mem = {a: set(t[(t.animal == a) & (t.member != "")].member) for a in ("BULF", "HFRS")}
    assert mem == {"BULF": {"BULL", "BULH"}, "HFRS": {"HEIL", "HEIH", "HEIR"}}


def test_a_2030_run_reads_capris_table_and_a_base_year_run_its_own():
    """EnvironmentalModule._enteric_factors by the run's market year: 2030, CAPRI's per region and activity (no mean
    for a feed CAPRI has no GE for: no CH4, as CAPRI); the base year, per member state with the table's mean."""
    from capri_mod.data import inputs as _inputs
    from capri_mod.environmental.environmental_module import EnvironmentalModule as EM
    inp = _inputs.current()
    old = getattr(inp, "market_year", None)
    try:
        inp.market_year = 2030
        f30 = EM._enteric_factors(EM.__new__(EM))["CALV"]
        ge = EM.enteric_ge(f30, "NL220000", "NL000000")
        assert ge["FMIL"] == pytest.approx(EM.enteric_ge_member(f30, "NL220000", "CAMR", ge)["FMIL"], rel=0.05)
        assert "_mean" not in ge and "FMIL" in ge
        assert EM.enteric_ge_member(f30, "NL220000", "CAMR", ge)["FMIL"] == pytest.approx(0.35697, rel=1e-4)
        inp.market_year = None
        f17 = EM._enteric_factors(EM.__new__(EM))["CALV"]
        g17 = EM.enteric_ge(f17, "NL220000", "NL000000")
        assert "_mean" in g17 and g17["FMIL"] > 4.0          # the base year's re-derived table
    finally:
        inp.market_year = old
