"""KNOWN_ISSUES K267: the supply models' young animals at CAPRI's 2030 producer price, the accounts' at its reported unit
value. CAPRI's LINEAR_ values a young animal at DATA(MS, "UVAG", OMYANI, "Y"), moved by the market's producer price
(arm/set_prices.gms l. 49-51); in its 2030 Green Deal reference that price, PPRI, is the supply balance's dual PSHW,
while the reported UVAG is the accounts' unit value (tools/build/build_young_animal_prices_2030.py)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[2]
TRAJ = ROOT / "capri_data" / "baselines" / "capri_greendeal_ref" / "1730" / "trajectories"


def test_the_prices_file_holds_capris_ppri_and_uvag_per_member_state():
    """Every member state of capri_price_ratios_2030.csv with CAPRI's seven young animals (xxOmYani); the accounts'
    ratio is capri_price_ratios' (the same reference); Austria's young cows PPRI 1418.04 EUR per head against UVAG
    1206.31 (CAPRI's 2030 reference, res_2_1730greendeal_refdefaulta dataOut), Portugal's 2204.47 against 2702.69."""
    t = pd.read_csv(TRAJ / "capri_young_animal_prices_2030.csv").set_index(["ms", "product"])
    pr = pd.read_csv(TRAJ / "capri_price_ratios_2030.csv")
    yani = set(pd.read_csv(ROOT / "capri_data" / "codes" / "capri" / "xxOmYani.csv").code)
    assert set(t.index) == {(m, p) for m in set(pr.ms) for p in yani}
    for r in pr[pr["product"].isin(yani)].itertuples():
        assert t.at[(r.ms, r.product), "ratio_uvag"] == pytest.approx(r.real_ratio, rel=1e-9)
    assert ((t.ratio_ppri / (t.ppri_2030 / t.uvag_bas / t.deflator) - 1).abs() < 1e-12).all()
    assert t.at[("AT", "YCOW"), "ppri_2030"] == pytest.approx(1418.040, abs=1e-3)
    assert t.at[("AT", "YCOW"), "uvag_2030"] == pytest.approx(1206.310, abs=1e-3)
    assert t.at[("PT", "YCOW"), "ppri_2030"] == pytest.approx(2204.472, abs=1e-3)
    assert t.at[("PT", "YCOW"), "uvag_2030"] == pytest.approx(2702.689, abs=1e-3)


def test_the_supply_takes_ppri_the_accounts_uvag_and_the_lambs_their_2030_value():
    """apply_capri_prices: the supply models' factor (young_animal_value_factor) the PPRI ratio, the accounts' young
    animals sold (young_output_value) at the UVAG ratio; the lambs with their factors (until 8 December 2026 none, so
    their base year's value at 2030)."""
    from capri_mod.data.inputs import trajectories_dir
    from capri_mod.projection.prices import apply_capri_prices, load_young_animal_prices
    yt = {"AT120000": {"cows": {"value_eur_head": 1180.85, "produce": {"HFRS": 0.57}, "use": {"DCOW": 0.27}},
                       "lambs": {"value_eur_head": 9.01, "produce": {"SHGM": 1.14}, "use": {"SHGF": 1.33}}}}
    d = {}
    apply_capri_prices(d, trajectories_dir(ROOT / "capri_data", 2030), yt, {}, young_table_base=yt)
    yp = load_young_animal_prices(trajectories_dir(ROOT / "capri_data", 2030))
    f = d["young_animal_value_factor"]["AT120000"]
    assert f["cows"] == pytest.approx(yp[("AT", "YCOW")][0], rel=1e-15)
    assert f["lambs"] == pytest.approx(yp[("AT", "YLAM")][0], rel=1e-15)
    assert 1180.85 * f["cows"] * 1.2772 == pytest.approx(1418.04, rel=1e-4)      # CAPRI's PPRI, 2030 money
    yo = d["young_output_value"]["livestock_output_value_coef"]
    assert yo[("AT120000", "HFRS")] == pytest.approx(0.57 * 1180.85 * yp[("AT", "YCOW")][1], rel=1e-14)
    assert yo[("AT120000", "SHGM")] == pytest.approx(1.14 * 9.01 * yp[("AT", "YLAM")][1], rel=1e-14)


def test_every_regions_young_animal_value_is_its_countrys_base_year_uvag():
    """The young-animal tables' value per head is the country's base year UVAG of CAPRI's (the mean of the good's
    products), in every model region, Turkey's included (until 8 December 2026 Turkey's regions held the median of the
    other countries: tools/build/build_young_animals.py read 8-letter rows only)."""
    import importlib.util as iu
    from capri_mod.data.nested_tables import read_young_animals
    from capri_mod.projection.prices import YOUNG_PRODUCTS
    sp = iu.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = iu.module_from_spec(sp)
    sp.loader.exec_module(mr)
    t = pd.read_csv(TRAJ / "capri_young_animal_prices_2030.csv").set_index(["ms", "product"]).uvag_bas
    for f in (ROOT / "capri_data" / "2017" / "supply" / "young_animals_by_sex_2017.csv",
              ROOT / "capri_data" / "baselines" / "capri_greendeal_ref" / "1730" / "supply" / "young_animals_by_sex_2030.csv"):
        n = 0
        for reg, rec in read_young_animals(f).items():
            cc = mr.national_code(reg)[:2]
            for g, x in rec.items():
                want = sum(t[(cc, p)] for p in YOUNG_PRODUCTS[g]) / len(YOUNG_PRODUCTS[g])
                assert float(x["value_eur_head"]) == pytest.approx(want, rel=1e-9), (f.name, reg, g)
                n += 1
        assert n > 1700
    assert t[("TU", "YCOW")] == pytest.approx(1769.757, abs=1e-3)
