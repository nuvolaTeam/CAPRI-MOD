"""The purchased feed bulks' prices as CAPRI's (register DEP-14, KNOWN_ISSUES K197): the 2030 baseline's (CAPRI's 2030
UVAG of the bulk over its 2017 one over the deflator; projection/prices.py ration_bulk_price_index) and a scenario's
change from it (arm/set_prices.gms, the Laspeyres version; market/equations/set_prices.py, MarketModule.
feed_bulk_uvag_ratio)."""
from pathlib import Path

import pandas as pd
import pytest

from capri_mod.market.equations.set_prices import DATA_UVAG_FEED_TRD_Y
from capri_mod.projection.prices import FEED_BULKS, ration_bulk_price_index
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
TRAJ = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "trajectories"


def test_the_laspeyres_statement_is_capris():
    """set_prices.gms l. 394-412: UVAG(TRD) x [1 + (sum r w / sum w - 1) x min(1, FOOD / GROF)]; unchanged where
    FOOD at the trend point or in the simulation is below 0.1, or GROF or the weights are zero."""
    w, r = [200.0, 100.0], [1.2, 0.9]
    las = (1.2 * 200 + 0.9 * 100) / 300
    assert DATA_UVAG_FEED_TRD_Y(250.0, w, r, 80.0, 81.0, 100.0) == pytest.approx(250.0 * (1 + (las - 1) * 0.8))
    assert DATA_UVAG_FEED_TRD_Y(250.0, w, r, 120.0, 81.0, 100.0) == pytest.approx(250.0 * las)     # MIN(1, ...)
    assert DATA_UVAG_FEED_TRD_Y(250.0, w, [1.0, 1.0], 80.0, 81.0, 100.0) == 250.0
    for food_trd, food_y, grof in ((0.05, 1.0, 1.0), (1.0, 0.05, 1.0), (1.0, 1.0, 0.0)):
        assert DATA_UVAG_FEED_TRD_Y(250.0, w, r, food_trd, food_y, grof) == 250.0
    assert DATA_UVAG_FEED_TRD_Y(250.0, [0.0, 0.0], r, 1.0, 1.0, 1.0) == 250.0


def test_the_2030_bulk_prices_are_the_values_capris_supply_models_hold():
    """CAPRI's 2030 reference holds every EU member state's bulk prices at their 2017 values (no bulk price in the
    trend, load_base_data_and_trends.gms l. 693): the index is 1 / deflator there; Norway's moves (its trend has them).
    The index takes CAPRI's expected unit value UvagE, its supply models' value (KNOWN_ISSUES K268): FENE in the United
    Kingdom 144.39 EUR per t against the reported UVAG of 364.73, in Norway 146.71 against 191.48, in Turkey 173.06
    against 204.31 (CAPRI's 2030 reference, res_2_1730greendeal_refdefaulta dataOut)."""
    from capri_mod.data.inputs import trajectories_dir
    from capri_mod.projection.prices import load_feed_bulk_prices
    rb = ration_bulk_price_index(load_feed_bulk_prices(trajectories_dir(DATA_DIR, 2030)))
    pr = pd.read_csv(TRAJ / "capri_price_ratios_2030.csv", keep_default_na=False)
    d = float(pr["deflator"].iloc[0])
    for b in FEED_BULKS:
        for ms in ("DE000000", "FR000000", "PL000000", "BL000000"):
            assert rb[(ms, b)] == pytest.approx(1.0 / d, rel=1e-5), (ms, b)
    assert rb[("NO000000", "FCER")] > 1.0
    b = pr[pr["product"].isin(FEED_BULKS)]
    assert len(b) == 173 and (b["uvag_2017"] > 0).all()
    f = pd.read_csv(TRAJ / "capri_feed_bulk_prices_2030.csv").set_index(["ms", "product"])
    assert len(f) == 173
    for ms, ue, u30 in (("UK", 144.394, 364.733), ("NO", 146.706, 191.476), ("TU", 173.059, 204.308)):
        assert f.at[(ms, "FENE"), "uvage_2030"] == pytest.approx(ue, abs=1e-3)
        assert f.at[(ms, "FENE"), "uvag_2030"] == pytest.approx(u30, abs=1e-3)
        reg = "TUR" if ms == "TU" else f"{ms}000000"
        assert rb[(reg, "FENE")] == pytest.approx(
            f.at[(ms, "FENE"), "uvage_2030"] / f.at[(ms, "FENE"), "uvag_2017"] / f.at[(ms, "FENE"), "deflator"], rel=1e-9)
    # elsewhere the expected unit value is the reported one (within 1e-6)
    other = f.drop(index=[("UK", "FENE"), ("NO", "FENE"), ("TU", "FENE")])
    assert ((other.uvage_2030 / other.uvag_2030 - 1).abs() < 1e-5).all()


def test_the_supply_sides_bulk_price_follows_its_ingredients():
    """MarketModule.feed_bulk_uvag_ratio: 1 at the trend point; the ingredients' change weighted by their values, times
    the share of the bulk they cover (DE's FENE: FENI covers 72% of CAPRI's GROF, MOLA has no market)."""
    from capri_mod.model import CAPRIModel
    m = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
    mm = m.market_module
    fb = mm._feed_bulk_params()
    assert mm.feed_bulk_uvag_ratio("DE000000", "FCER", {}) == pytest.approx(1.0, abs=1e-14)
    d = fb["bulks"][("DE000000", "FENE")]
    cover = float(d["q0"].sum()) / d["grof"]
    assert 0.70 < cover < 0.74
    assert mm.feed_bulk_uvag_ratio("DE000000", "FENE", {"FENI": 1.1}) == pytest.approx(1.0 + 0.1 * cover, rel=1e-12)
    d = fb["bulks"][("DE000000", "FCER")]
    want = 1.0 + 0.2 * float(d["s"][list(d["comm"]).index("BARL")]) * min(1.0, float(d["q0"].sum()) / d["grof"])
    assert mm.feed_bulk_uvag_ratio("DE000000", "FCER", {"BARL": 1.2}) == pytest.approx(want, rel=1e-12)
