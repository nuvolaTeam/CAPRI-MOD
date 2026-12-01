"""The dairy split's cull-cow beef (DEP-9's gap G5) and young animals (G5b): SUPBAL_'s output of CAPRI's two dairy
activities in the model's coordinates (equations/supply_model/markets.py SUPBAL_split_outputs), the split columns'
change by product in the market's bridge (coupling/bridge.py _livestock_products_by_country), the calves and
replacement cows of the dairy column in the young-animal columns and balance, and the builder's terms
(dairy_intensity.csv)."""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from capri_mod.supply.equations.supply_model.markets import SUPBAL_split_outputs

ROOT = Path(__file__).resolve().parents[2]


def test_the_members_outputs_are_the_animals_plus_the_split():
    """x_low o_low + x_high o_high = X o_a + z o_a rel_o for each output, x_low = s X + z, x_high = (1 - s) X - z,
    o_a = s o_low + (1 - s) o_high and rel_o = (o_low - o_high) / o_a."""
    rng = np.random.default_rng(3)
    for _ in range(20):
        s = rng.uniform(0.05, 0.95)
        X, z = rng.uniform(10, 100), rng.uniform(-3, 3)
        o_lo = {"COMI": rng.uniform(3, 6), "BEEF": rng.uniform(0.05, 0.1)}
        o_hi = {"COMI": rng.uniform(6, 10), "BEEF": rng.uniform(0.05, 0.1)}
        o_a = {p: s * o_lo[p] + (1 - s) * o_hi[p] for p in o_lo}
        rel = {p: (o_lo[p] - o_hi[p]) / o_a[p] for p in o_lo}
        d = SUPBAL_split_outputs(z, o_a, rel)
        for p in o_lo:
            members = (s * X + z) * o_lo[p] + ((1 - s) * X - z) * o_hi[p]
            assert X * o_a[p] + d[p] == pytest.approx(members, rel=1e-13)


def test_the_bridge_gives_the_splits_change_to_its_product():
    """The herd's output at the base composition per head, the split columns' change (SupplyResult.output_shift) to
    its own product: the dairy split's beef change is beef, not milk and beef at the base composition."""
    from capri_mod.coupling.bridge import BridgeBlock
    from capri_mod.model import CAPRIModel
    r = "DK000000"
    coef = pd.DataFrame({"DCOW.COMI": [9.0], "DCOW.BEEF": [0.1]}, index=[r])
    X, d_milk, d_beef = 100.0, -4.5, 0.02
    go = pd.Series({"DCOW": X * 9.1 + d_milk + d_beef})
    res = SimpleNamespace(gross_output=go, output_shift={"DCOW.COMI": d_milk, "DCOW.BEEF": d_beef})
    me = SimpleNamespace(data={"livestock_output_by_product_coef": coef},
                         LIVESTOCK_PRODUCT_MARKET=CAPRIModel.LIVESTOCK_PRODUCT_MARKET)
    out = BridgeBlock._livestock_products_by_country(me, {r: res})
    row = out.iloc[0]
    assert row["MILK"] == pytest.approx(X * 9.0 + d_milk, rel=1e-14)
    assert row["BEEF"] == pytest.approx(X * 0.1 + d_beef, rel=1e-14)
    res.output_shift = {}                     # without the split's record: the base composition, the total the same
    row0 = BridgeBlock._livestock_products_by_country(me, {r: res}).iloc[0]
    assert row0["MILK"] + row0["BEEF"] == pytest.approx(row["MILK"] + row["BEEF"], rel=1e-14)


def test_the_dairy_tables_beef_terms():
    """dbeef_rel is 0 at 2017 (CAPRI's DCOL and DCOH have the same beef per head in its 2017 results, to its data's
    rounding: 1.6e-11 at most) and CAPRI's 2030 difference is within a few percent of DCOW's beef per head in every
    unit (the builder's record: -2.4% to +2.8%)."""
    di = pd.read_csv(ROOT / "capri_data" / "2017" / "supply" / "dairy_intensity.csv", index_col=0,
                     float_precision="round_trip")
    assert len(di) == 250 and di["dbeef_rel"].abs().max() < 1e-9          # CAPRI's rounding
    assert di["dbeef_rel_2030"].notna().all() and di["dbeef_rel_2030"].abs().max() < 0.03
    # the young animals per cow (G5b): the same at 2017; at 2030 the replacement cows as the beef, the calves < 0.3%
    for c, lim in (("duse_cows_rel", 0.03), ("dprod_calves_m_rel", 0.003), ("dprod_calves_f_rel", 0.003),
                   ("dprod_calves_rel", 0.003)):
        assert di[c].abs().max() < 1e-9 and di[c + "_2030"].notna().all() and di[c + "_2030"].abs().max() < lim, c


def _young_tab():
    """DCOW's young-animal coefficients per head (calves produced, replacement cows used) as young_animal_table's."""
    return {"calves_m": {"produce": {"DCOW": 0.43}, "use": {"CALV": 0.58}, "value_eur_head": 147.0},
            "cows": {"produce": {"HFRS": 0.56}, "use": {"DCOW": 0.26}, "value_eur_head": 1152.0}}


def _dairy_row(**kw):
    return pd.Series({"dprod_calves_m_rel": 0.002, "duse_cows_rel": 0.025, **kw})


def test_the_dairy_splits_young_animals_in_the_young_animal_columns():
    """young_animal_columns: the dairy split's column z carries DCOW's calves produced x dprod and replacement cows
    used x duse (CAPRI's DCOL - DCOH per head; DEP-9's gap G5b); the herd's column its per-head coefficients."""
    from capri_mod.supply.livestock import LivestockBlock
    me = SimpleNamespace(_young_animal_coefs=_young_tab,
                         data=SimpleNamespace(cattle_intensity={}, dairy_intensity=_dairy_row()))
    goods, n, v = LivestockBlock.young_animal_columns(me, ["DCOW", "dairy_z"])
    assert goods == ["calves_m", "cows"]
    assert n[0].tolist() == pytest.approx([0.43, -0.26])
    assert n[1].tolist() == pytest.approx([0.43 * 0.002, -0.26 * 0.025])
    me.data.dairy_intensity = pd.Series({"dprod_calves_m_rel": float("nan")})      # a table without the terms
    assert LivestockBlock.young_animal_columns(me, ["DCOW", "dairy_z"])[1][1].tolist() == [0.0, 0.0]


def test_the_dairy_splits_young_animals_in_the_young_animal_balance(monkeypatch):
    """_young_animal_balance: the region's calves produced and replacement cows used move with the dairy split's
    shift z by DCOW's coefficient x CAPRI's (DCOL - DCOH) / DCOW (DEP-9's gap G5b)."""
    import capri_mod.supply.supply_module as SM
    from capri_mod.coupling.young_animals import YoungAnimalBlock
    monkeypatch.setattr(SM, "young_animal_table", lambda *a, **k: {"R1": _young_tab()})
    me = SimpleNamespace(data={"cattle_intensity": {}, "dairy_intensity": pd.DataFrame([_dairy_row()], index=["R1"])},
                         _yani_market_region=lambda reg: "EU27")
    acts = pd.Series({"DCOW": 100.0, "CALV": 50.0, "HFRS": 40.0})
    net0, _p = YoungAnimalBlock._young_animal_balance(me, {"R1": SimpleNamespace(activities=acts, dairy_low_shift=0.0)})
    net1, _p = YoungAnimalBlock._young_animal_balance(me, {"R1": SimpleNamespace(activities=acts, dairy_low_shift=5.0)})
    assert net1[("EU27", "calves_m")] - net0[("EU27", "calves_m")] == pytest.approx(0.43 * 5.0 * 0.002)
    assert net1[("EU27", "cows")] - net0[("EU27", "cows")] == pytest.approx(-0.26 * 5.0 * 0.025)
