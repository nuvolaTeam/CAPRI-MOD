"""CAPRI's per-loop rules for its supply regions' small production cells in the market (arm/simu_calibration_to_supply.gms
l. 356-357, 374-379, 403-410; KNOWN_ISSUES K230; equations/simu_calibration_to_supply p_hessNQSupp_trd_zero and
V_prodQuant_fx; market/supply_fixings.py hess_trd_zero, hess_fix_adjust), on CAPRI's DATA(RMSSUP, "Prod", XX, "TRD")
of its 2030 Green Deal step's market data (rmssup_prod_trd_2030.csv)."""
import csv
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest

from capri_mod.market.equations.simu_calibration_to_supply import V_prodQuant_fx, p_hessNQSupp_trd_zero
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
TRD = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "rmssup_prod_trd_2030.csv"


def test_the_rules_as_capri_writes_them():
    # l. 356-357: a row at most 0.10 kt at the trend (0 without a record), never a young animal's
    assert [p_hessNQSupp_trd_zero(v, False) for v in (0.0, 0.10, 0.1001, -1e-8)] == [True, True, False, True]
    assert p_hessNQSupp_trd_zero(0.0, True) is False
    # l. 374-379 then 403-404: fixed at CUR where CUR <= 0.25 and the trend <= 0.25; the start 0.26 frees the rest
    assert V_prodQuant_fx(0.2, 0.2, False) == 0.2
    assert V_prodQuant_fx(0.2, 0.3, False) is None
    assert V_prodQuant_fx(0.3, 0.2, False) is None
    # l. 409-410: at the trend where the trend is at most 0, whatever the supply models produce
    assert V_prodQuant_fx(5.0, -1e-8, False) == -1e-8 and V_prodQuant_fx(0.1, 0.0, False) == 0.0
    assert V_prodQuant_fx(0.1, 0.0, True) is None


def test_the_trend_is_capris_and_covers_its_supply_regions():
    """The builder's table: CAPRI's 35 supply regions (the member states, Norway, the UK, Turkey, the Western Balkans);
    the step's trend equals sim_ini_21730's PROD at CAL wherever both have the cell (823 cells, the builder's check)."""
    t = pd.read_csv(TRD, keep_default_na=False)
    assert t.rms.nunique() == 35 and {"NO000000", "UK000000", "TUR", "AL000000", "KO000000", "BL000000"} <= set(t.rms)
    assert not t.duplicated(["rms", "capri_x"]).any()
    si = pd.read_parquet(DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730"
                         / "data_prod_grof_rmssup.parquet")
    cal = si[(si["item"] == "PROD") & (si["col"] == "CAL")].rename(columns={"capri_ms": "rms", "row": "capri_x"})
    j = t.merge(cal, on=["rms", "capri_x"])
    assert len(j) >= 800 and ((j.prod_trd - j.value.astype(float)).abs() <= 1e-9 * j.value.abs().clip(lower=1)).all()


def _mixin(trd, ms_block=None):
    from capri_mod.market.supply_fixings import SupplyFixingsMixin
    m = SupplyFixingsMixin()
    m._prod_trd_cache = (trd, {"SWHE": "WHEA", "TEXT": "TEXT", "TOBA": "TOBA", "PULS": "PULS"})
    m._rms_of_cc = {}
    return m


def test_small_trend_rows_are_zero_in_the_market_products_prices_only():
    """hess_trd_zero: Belgium's and Luxembourg's rows share BL000000's trend (CAPRI's one region); a tobacco row with no
    trend (0) loses its terms in the products' and young animals' prices, keeps those in the feed bulks' prices; soft
    wheat (trend above 0.10) and the young animals' rows are kept."""
    idx = ["SWHE", "TOBA", "YANI:cows"]
    cols = ["SWHE", "TOBA", "YANI:cows", "FEEDBLK:FCER"]
    H = pd.DataFrame([[1.0, 0.1, 0.2, -0.3], [0.05, 0.4, 0.01, -0.02], [0.3, 0.0, 0.5, 0.0]], index=idx, columns=cols)
    m = _mixin({("BL000000", "SWHE"): 2000.0})
    out = m.hess_trd_zero({"BE": H, "LU": H})
    for cc in ("BE", "LU"):
        o = out[cc]
        assert o.loc["TOBA", ["SWHE", "TOBA", "YANI:cows"]].tolist() == [0.0, 0.0, 0.0]
        assert o.loc["TOBA", "FEEDBLK:FCER"] == -0.02
        assert o.loc["SWHE"].tolist() == H.loc["SWHE"].tolist() and o.loc["YANI:cows"].tolist() == H.loc["YANI:cows"].tolist()
    assert H.loc["TOBA", "SWHE"] == 0.05                                      # the input frame unchanged


def test_fixed_cells_leave_the_regions_sum_and_take_capris_level():
    """hess_fix_adjust: a block of two countries; the Czech TEXT at 0.2 kt with a trend of -1e-8 is fixed at the trend
    (its row out of the block's Hessian, the block's supply -0.2 kt - 1e-8); Slovakia's TEXT at 0.03 kt (trend 0.033)
    fixed at its level (row out, supply unchanged); Slovakia's PULS at 0.2 kt with a trend of 30 kt stays free (the
    start 0.26), as the Czech PULS (50 kt, trend 40 kt). A cell without CAPRI's record reads as 0 at the trend (GAMS),
    so it is fixed at 0 (no produced cell of CAPRI's 2030 base lacks a record: 1,113 cells above 0.25 kt)."""
    from capri_mod.data.definitions import capri_ms
    m = _mixin({("CZ000000", "TEXT"): -1e-8, ("SK000000", "TEXT"): 0.033, ("SK000000", "PULS"): 30.0,
                ("CZ000000", "PULS"): 40.0})
    m._xx_supply_cache = frozenset({"TEXT", "PULS", "WHEA"})
    cols = ["TEXT", "PULS"]
    Hc = pd.DataFrame([[0.5, 0.1], [0.2, 0.7]], index=cols, columns=cols)
    Hs = pd.DataFrame([[0.3, 0.05], [0.1, 0.9]], index=cols, columns=cols)
    Hb = Hc + Hs
    H2, ds, key = m.hess_fix_adjust(Hb, {"CZ": Hc, "SK": Hs}, {"CZ": {"TEXT": 0.2, "PULS": 50.0},
                                                               "SK": {"TEXT": 0.03, "PULS": 0.2}})
    assert capri_ms("CZ") == "CZ000000"
    assert sorted(key) == [("CZ000000", "TEXT"), ("SK000000", "TEXT")]
    assert H2.loc["TEXT"].abs().max() < 1e-15 and H2.loc["PULS"].tolist() == Hb.loc["PULS"].tolist()
    assert ds == {"TEXT": pytest.approx(-0.2 - 1e-8)}
    del m._prod_trd_cache[0][("CZ000000", "PULS")]
    H3, ds3, key3 = m.hess_fix_adjust(Hb, {"CZ": Hc, "SK": Hs}, {"CZ": {"TEXT": 0.2, "PULS": 50.0},
                                                                "SK": {"TEXT": 0.03, "PULS": 0.2}})
    assert ("CZ000000", "PULS") in key3 and ds3["PULS"] == pytest.approx(-50.0)
    assert H3.loc["PULS"].tolist() == pytest.approx(Hs.loc["PULS"].tolist())
    # no trend: unchanged
    m._prod_trd_cache = None
    from capri_mod.settings import override
    with override({"market.capri_small_cells": False}):
        assert m.hess_fix_adjust(Hb, {"CZ": Hc}, {"CZ": {"TEXT": 0.2}})[2] == ()


def test_the_country_codes_reach_capris_supply_regions():
    from capri_mod.market.supply_fixings import SupplyFixingsMixin
    m = SupplyFixingsMixin()
    assert [m._rms_of_country(c) for c in ("GB", "TR", "RS", "XK", "ME", "NO", "BE", "LU", "EL", "DE")] == [
        "UK000000", "TUR", "CS000000", "KO000000", "MO000000", "NO000000", "BL000000", "BL000000", "EL000000",
        "DE000000"]
