"""CAPRI's 2030 prices per member state, without a stand-in (capri_mod/projection/prices.py apply_capri_prices): every
crop a model region grows and every animal product it sells has its member state's own ratio
(capri_price_ratios_2030.csv), and every crop it grows its own regional price; until 8 December 2026 a missing ratio
took the EU member states' median, a proxy CAPRI does not have (its prices are the member states'; a product a member
state does not produce has none)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def data():
    """The model's 2030 baseline data (the projection at CAPRI's 2030 reference)."""
    import contextlib
    import io
    from capri_mod import settings as S
    from capri_mod.data.inputs import trajectories_dir
    from capri_mod.model import CAPRIModel
    from capri_mod.projection import ProjectionModule, BaselineTrajectory
    with S.override({"projection.sim_year": 2030}), contextlib.redirect_stdout(io.StringIO()):
        m = CAPRIModel(data_dir=str(ROOT / "capri_data"), verbose=False)
        traj = BaselineTrajectory.from_file(str(ROOT / "capri_data" / "scenarios" / "capri_ref_2030"))
        pmod = ProjectionModule(m, traj, capri_prices_dir=str(trajectories_dir(ROOT / "capri_data", 2030)))
        d, _ = pmod.project_data(2030)
    return d


def test_every_grown_crop_and_sold_animal_product_has_its_member_states_ratio(data):
    """At the 2030 baseline (in 2017 a few fodder crops grew where CAPRI's data hold no unit value: MO000000's fodder
    maize, the fodder roots of CS, CY, LV, MO; CAPRI's 2030 reference grows none of them)."""
    from capri_mod.data.inputs import trajectories_dir
    from capri_mod.projection.prices import load_price_tables, CROP_PRODUCT, FODDER_PRODUCT, MARKET_PRODUCT, _ms
    ratio = load_price_tables(trajectories_dir(ROOT / "capri_data", 2030))[0]
    areas = data["areas"]
    miss = [(r, c) for c in areas.columns for r, a in areas[c].items()
            if (CROP_PRODUCT.get(c) or FODDER_PRODUCT.get(c)) and pd.notna(a) and a > 1e-6
            and (_ms(r), CROP_PRODUCT.get(c) or FODDER_PRODUCT.get(c)) not in ratio]
    assert not miss, miss[:10]
    bym = data["livestock_product_value_by_market_coef"]
    miss = []
    for col in bym.columns:
        act, mkt = col.split(".", 1)
        prod = "SGMI" if (mkt == "MILK" and act in ("SHGM", "SHGF")) else MARKET_PRODUCT.get(mkt)
        if prod:
            miss += [(r, col) for r, v in bym[col].items() if pd.notna(v) and v > 0 and (_ms(r), prod) not in ratio]
    assert not miss, miss[:10]


def test_only_fallow_and_set_aside_take_the_eu_wide_default_price(data):
    """The regions' crop prices are their own (producer_prices_regional.csv), or their main output's where that is
    another model crop's (NECR's OCRO, CAPRI's PACT_TO_Y: region_build.UVAG_PACT_TO_Y); the EU-wide producer_prices.csv
    is the default of an activity without either, which only fallow and set-aside are (no output, price 0)."""
    from capri_mod.data.definitions import PACT_TO_Y
    reg, areas = data["producer_prices_regional"], data["areas"]
    own = lambda r, c: r in reg.index and c in reg.columns and pd.notna(reg.at[r, c]) and reg.at[r, c] > 0  # noqa: E731
    left = {c for c in areas.columns for r, a in areas[c].items()
            if pd.notna(a) and a > 1e-6 and not own(r, c)
            and not (PACT_TO_Y.get(c) not in (None, c) and own(r, PACT_TO_Y[c]))}
    assert left <= {"FALL", "VSET"}, left
    assert all(float(data["producer_prices"].get(c, 0.0) or 0.0) == 0.0 for c in left)


def test_every_sold_animal_product_has_its_value_per_market():
    """Every final product an animal sells (livestock_output_by_product_coef.csv, kt per head > 0, where the region has
    the animal's herd) has its value per head on its market (livestock_product_value_by_market_coef.csv), which moves
    the animal's revenue with that market's price (regional_model._market_revenue_change). Until 9 December 2026 Turkey's
    regions had none (the builder read the national unit values of the '<MS>000000' rows, Turkey's is 'TUR'), so their
    price response fell back to the base year's MREV x the own price change (KNOWN_ISSUES K274)."""
    import sys
    sys.path.insert(0, str(ROOT / "tools" / "build"))
    from build_livestock_output_coef import PRODUCT_MARKET
    from capri_mod.data.loaders import load_regional_animal_numbers
    D = ROOT / "capri_data" / "2017" / "supply"
    q = pd.read_csv(D / "livestock_output_by_product_coef.csv", index_col=0)
    v = pd.read_csv(D / "livestock_product_value_by_market_coef.csv", index_col=0)
    herds = load_regional_animal_numbers(str(ROOT / "capri_data"))
    miss = []
    for col in q.columns:
        act, prod = col.split(".", 1)
        mkt = PRODUCT_MARKET.get(prod)
        if not mkt or act not in herds.columns:
            continue
        vc = f"{act}.{mkt}"
        for r, x in q[col].items():
            if pd.notna(x) and x > 0 and r in herds.index and herds.at[r, act] > 0:
                if not (vc in v.columns and pd.notna(v.at[r, vc]) and v.at[r, vc] > 0):
                    miss.append((r, vc))
    assert not miss, (len(miss), miss[:10])
