"""The milk feeds' gross energy (KNOWN_ISSUES K247, register FIX-19): CAPRI's FMIL GE is its products' GE weighted by
the member state's feed use; under %MLK_DISAGG% YES the products WMIO, WHEP and CASE (whole milk powder's parts) have
no composition and no default product (envind/def_digestibility.gms DEF_PRD l. 43-55), so their GE is 0 and FMIL's
falls to 0.0007-4.31 Mcal per kg DM. tools/build/build_enteric_feed_factors_2030.py recomputes it with CAPRI's
statements (equal to CAPRI's p_emisFeed in all 242 regions, 2 December 2026) and writes the value with the model's
default products (capri_data/codes/model_default_products.csv) beside it; environment.milk_products_ge chooses."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
T30 = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "enteric_feed_factors_2030.csv"


def test_the_two_columns_differ_only_in_the_milk_feeds():
    """CAPRI's column keeps France's whey-powder FMIL (0.0721) and Poland's skimmed-milk-powder one (4.31); the default
    products' column gives whey's GE to France's (3.9928: the table's whey row, CP 14.6, EE 0.7, ash 9.8) and leaves
    Poland's nearly as it is; every other feed the same in both."""
    t = pd.read_csv(T30, keep_default_na=False)
    a, b = t.ge_mcal_per_kg_dm.astype(float), t.ge_similar_products_mcal_per_kg_dm.astype(float)
    other = t.feed != "FMIL"
    assert (a[other] == b[other]).all()
    fm = t[(t.feed == "FMIL") & (t.member == "") & (t.animal == "CALV")].set_index("region")
    assert float(fm.at["FR520000", "ge_mcal_per_kg_dm"]) == pytest.approx(0.0721, abs=1e-4)
    assert float(fm.at["FR520000", "ge_similar_products_mcal_per_kg_dm"]) == pytest.approx(3.99, abs=0.02)
    assert float(fm.at["PL220000", "ge_mcal_per_kg_dm"]) == pytest.approx(4.31, rel=1e-3)
    assert float(fm.at["PL220000", "ge_similar_products_mcal_per_kg_dm"]) == pytest.approx(4.31, rel=0.05)
    assert fm.ge_similar_products_mcal_per_kg_dm.astype(float).between(3.9, 5.6).all()


def test_the_setting_chooses_the_column():
    from capri_mod.data import inputs as _inputs
    from capri_mod.environmental.environmental_module import EnvironmentalModule as EM
    from capri_mod.settings import override
    inp = _inputs.current()
    old_year = getattr(inp, "market_year", None)
    try:
        inp.market_year = 2030
        ge = {}
        for v in ("capri", "similar_products"):
            with override({"environment.milk_products_ge": v}):
                f = EM._enteric_factors(EM.__new__(EM))["CALV"]
                ge[v] = EM.enteric_ge(f, "FR520000", "FR000000")
        assert ge["capri"]["FMIL"] == pytest.approx(0.0721, abs=1e-4)
        assert ge["similar_products"]["FMIL"] > 3.9
        assert {k: v for k, v in ge["capri"].items() if k != "FMIL"} == \
            {k: v for k, v in ge["similar_products"].items() if k != "FMIL"}
    finally:
        inp.market_year = old_year
