"""CAPRI's calibration of its manure pool market (m_mPoolMarketCal, manuremarket/declare_manure_market.gms l. 168-211,
300-395) as tools/build/build_manure_pool_calibration.py solves it on CAPRI's data (KNOWN_ISSUES K248): the wedges
make the calibration point's trade a spatial price equilibrium, and they are CAPRI's own. The expected wedges are
CAPRI's v_mPoolPriceCal in the dumps of three of its runs on this baseline (results/fert/chk_manure_trade_1730*.gdx,
identical in the three; read 2 December 2026, the knowledge base's plans/k248/)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
CAL = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "manure_pool_calibration_2030.csv"
#: CAPRI's v_mPoolPriceCal (EUR per t, its 2030 money), MANN and MANP; MANK none
CAPRI_WEDGES = {"BL": 509.29, "DE": -734.91, "FR": 847.79, "NL": -622.18}


def _table():
    return pd.read_csv(CAL, keep_default_na=False, float_precision="round_trip")


@pytest.mark.parametrize("fout", ["MANN", "MANP", "MANK"])
def test_the_wedges_are_capris(fout):
    t = _table()
    w = t[(t.fout == fout) & (t["item"] == "price_cal_eur_t")].set_index("pool").value
    exp = CAPRI_WEDGES if fout != "MANK" else {}
    for k, v in w.items():
        assert v == pytest.approx(exp.get(k, 0.0), abs=0.005), (fout, k)


@pytest.mark.parametrize("fout", ["MANN", "MANP"])
def test_the_calibration_point_is_a_spatial_price_equilibrium(fout):
    """With P = 0.5 + the wedge (p_manurePoolPrice BAS + v_mPoolPriceCal): each pool's net shipments are its regions'
    base net exports less their exports to third countries (e_mPoolClear), no link's price gap exceeds its 2030 trade
    cost (e_mPoolPriceEq) and the links that trade have it equal (e_mPoolCSCal with the gap 0)."""
    import sys
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    from _money import deflator
    from _sources_io import read_source
    t = _table()
    t = t[t.fout == fout]
    P = 0.5 + t[t["item"] == "price_cal_eur_t"].set_index("pool").value
    flow = {(a, b): v for it, a, b, v in zip(t["item"], t.pool, t.to_pool, t.value) if it == "base_flow_kt"}
    cost = {(a, b): v * 1000.0 * deflator(2030) for it, a, b, v in zip(t["item"], t.pool, t.to_pool, t.value)
            if it == "trade_cost"}
    src = read_source(DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / "manure_pool_inputs_2030.parquet")
    src = src[src.fout == fout]
    by = lambda it: src[src["item"] == it].groupby(src.capri_region.str[:2]).value.sum()   # noqa: E731
    es, third = by("base_net_export_kt"), by("third_country_kt")
    assert third.sum() == pytest.approx(5.0) and third.get("BL") == pytest.approx(5.0)
    for k in P.index:
        net = sum(v for (a, b), v in flow.items() if a == k) - sum(v for (a, b), v in flow.items() if b == k)
        assert net == pytest.approx(float(es.get(k, 0.0)) - float(third.get(k, 0.0)), abs=1e-6), k
    for (a, b), c in cost.items():
        assert P[b] - P[a] <= c + 1e-6, (a, b)
    assert {lk for lk in flow} == {("BL", "FR"), ("DE", "FR"), ("NL", "FR")}
    for (a, b) in flow:
        assert P[b] - P[a] == pytest.approx(cost[(a, b)], abs=1e-6), (a, b)
