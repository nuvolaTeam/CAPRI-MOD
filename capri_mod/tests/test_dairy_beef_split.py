"""The dairy split's cull-cow beef (DEP-9's gap G5) and young animals (G5b): SUPBAL_'s output of CAPRI's two dairy
activities in the model's coordinates (equations/supply_model/markets.py SUPBAL_split_outputs), the split columns'
output per product in the market's bridge (coupling/bridge.py _livestock_products_by_country), the calves and
replacement cows of the dairy column in the young-animal columns and balance, and the builder's terms
(dairy_intensity.csv)."""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from capri_mod.supply.equations.supply_model.markets import SUPBAL_split_outputs
from capri_mod.paths import DATA_DIR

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


def test_the_bridge_sums_supbals_output_per_product():
    """The market's supply of the animals' products is SUPBAL_'s output per product summed over the activities
    (SupplyResult.production "ACT.PRODUCT", the split columns' terms in each product; the sets plan's S5b): cow and
    sheep and goat milk into raw milk, beef from every cattle activity; NaN (an animal without its products per head)
    left out."""
    from capri_mod.coupling.bridge import BridgeBlock
    from capri_mod.model import CAPRIModel
    from capri_mod.supply.supply_module import SupplyModule
    X, d_milk, d_beef = 100.0, -4.5, 0.02
    prod = {"DCOW.COMI": X * 9.0 + d_milk, "DCOW.BEEF": X * 0.1 + d_beef, "SHGM.SGMI": 3.0, "SHGM.SGMT": 0.5,
            "BULF.BEEF": 7.0, "SWHE.SWHE": 500.0, "SOWS.SOWS": float("nan")}
    res = {"DK000000": SimpleNamespace(production=prod)}
    agg = SupplyModule.aggregate_supply(None, res, by_country=True)
    me = SimpleNamespace(LIVESTOCK_PRODUCT_MARKET=CAPRIModel.LIVESTOCK_PRODUCT_MARKET)
    row = BridgeBlock._livestock_products_by_country(me, agg).iloc[0]
    assert row["MILK"] == pytest.approx(X * 9.0 + d_milk + 3.0, rel=1e-14)
    assert row["BEEF"] == pytest.approx(X * 0.1 + d_beef + 7.0, rel=1e-14)
    assert row["SGMT"] == pytest.approx(0.5) and "PORK" not in row.index and "SWHE" not in row.index


def test_the_dairy_tables_beef_terms():
    """dbeef_rel is 0 at 2017 (CAPRI's DCOL and DCOH have the same beef per head in its 2017 results, to its data's
    rounding: 1.6e-11 at most) and CAPRI's 2030 difference is within a few percent of DCOW's beef per head in every
    unit (the builder's record: -2.4% to +2.8%)."""
    di = pd.read_csv(DATA_DIR / "2017" / "supply" / "dairy_intensity.csv", index_col=0,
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


def test_the_milk_for_feeding_of_the_dairy_members():
    """The sets plan's S5: CAPRI's DCOL and DCOH have their own COMF per head (the milk fed to the calves as FCOM). The
    split column's term in the balance, SUPBAL_fodder_split = -t rel, gives the members' output on the balance's output
    side, -(x_low c_low + x_high c_high) = -X c_a + z (-c_a rel); the income's milk for feeding per head of the herd
    takes the same factor 1 + rel z / X. The table: 0 at 2017 (CAPRI's rounding), at 2030 within 0.2% of DCOW's in
    the EU's units and Lithuania's 0.14%, Montenegro's 5.7% the largest."""
    from capri_mod.income.income_module import IncomeDistributionModule as IDM
    from capri_mod.supply.equations.supply_model.markets import SUPBAL_fodder_split
    s, X, z = 0.4, 80.0, 2.5
    c_lo, c_hi = 0.21, 0.19
    c_a = s * c_lo + (1 - s) * c_hi
    rel = (c_lo - c_hi) / c_a
    members = -((s * X + z) * c_lo + ((1 - s) * X - z) * c_hi)
    assert -X * c_a + z * SUPBAL_fodder_split(c_a, rel) == pytest.approx(members, rel=1e-13)
    data = SimpleNamespace(fodder_balance={"FCOM": {"producers": {"DCOW": c_a, "SCOW": 0.05}, "value_eur_t": 300.0}},
                           dairy_intensity=pd.Series({"dcomf_rel": rel}))
    res = SimpleNamespace(fodder_duals={"fodder_FCOM": 250.0}, activities=pd.Series({"DCOW": X, "SCOW": 10.0}),
                          dairy_low_shift=z)
    mff = IDM.milk_for_feeding_output(SimpleNamespace(data=data), res)
    assert mff["DCOW"][0] * X == pytest.approx(-members * 250.0, rel=1e-13)
    assert mff["DCOW"][1] == pytest.approx(c_a * 300.0) and mff["SCOW"] == pytest.approx((0.05 * 250.0, 0.05 * 300.0))
    di = pd.read_csv(DATA_DIR / "2017" / "supply" / "dairy_intensity.csv", index_col=0,
                     float_precision="round_trip")
    assert di["dcomf_rel"].abs().max() < 1e-9
    d30 = di["dcomf_rel_2030"].abs()
    assert d30.notna().all() and d30.max() < 0.06 and d30.idxmax() == "MO000000"
    eu = [r for r in d30.index if r[:2] not in ("MO", "BA", "AL", "MK", "KO", "CS", "TU", "NO", "UK")]
    assert d30[eu].max() < 0.002
