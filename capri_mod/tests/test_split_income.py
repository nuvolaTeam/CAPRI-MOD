"""The income of CAPRI's cattle activities on the split columns (DEP-9's E3; capri_mod/income/split_income.py,
coupling/equations/calc_inc_indic.py DATA_MGVA_split): the members' margin per head moved by CAPRI's income items, in
the region's MGVA, PRME, producer surplus and economic accounts."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
SUP = DATA_DIR / "2017" / "supply"


def _read(name, **kw):
    return pd.read_csv(SUP / name, float_precision="round_trip", **kw)


def _dk_model(dairy, cattle, items=None):
    """DK000000's regional model as split_income reads it, at the base year's tables (the model's per head items of
    its animals, CAPRI's 2017 per model head; the input cost table's YOUNG and FEED) or the given per head items
    {animal: (TOOU, YANI, RESTI, PRME)} (no FEED)."""
    R = "DK000000"
    ov, cc, pc = (_read(f, index_col=0).loc[R] for f in ("livestock_output_value_coef.csv", "livestock_cost_coef.csv",
                                                           "livestock_premium_coef.csv"))
    ic = _read("livestock_input_cost.csv").query("region == @R").pivot(index="animal", columns="item", values="eur_head")
    for a, (t, y, r, p) in (items or {}).items():
        ov[a], cc[a], pc[a] = t, y + r, p
        ic.loc[a] = np.nan
        ic.loc[a, "YOUNG"], ic.loc[a, "FEED"] = y, 0.0
    data = SimpleNamespace(region_id=R, dairy_intensity=dairy, cattle_intensity=cattle, livestock_output_value_coef=ov,
                           livestock_cost_coef=cc, livestock_premium_coef=pc, livestock_input_cost=ic,
                           livestock_output_by_product=None)
    return SimpleNamespace(data=data, output_items={})


def _op(cols, y, split_lin, feed_lin):
    return {"cols": cols, "y": np.asarray(y, float), "split_lin": split_lin, "feed_lin": feed_lin}


def test_the_members_margin_difference_is_capris():
    """At the base year the split column's margin per head moved without the feed is CAPRI's difference of its
    members' MGVA + FEEDS (res_17DK.txt; TOOU - YANI - RESTI + PRME): DCOL against DCOH 1,079.409 + 1,524.053 -
    (2,089.982 + 2,058.116) EUR per head; BULL against BULH per unit of CAPRI's level (the model's bulls in CAPRI's
    levels since the switch, plans/projection/k271 in the knowledge base, step S1b; before, per stall: x 365 / DAYS),
    (-157.769 + 70.345) - (2.819 + 297.593) EUR, x CAPRI's levels per model unit (1: the model's unit is the members'
    level); the model animal's RESTI per head is
    its TOIN less the input cost table's FEED and YOUNG, CAPRI's to the table's 1e-4. At CAPRI's 2030 point with CAPRI's
    2030 DCOW per head (TOOU 6,698.332, YANI 367.775, RESTI 570.892, PRME 68.759; res_2_1730greendeal_refdefaulta):
    DCOL 3,243.685 + 1,206.675 against DCOH 5,445.039 + 1,761.449."""
    from capri_mod.income.split_income import split_income
    from capri_mod.projection.projection_module import _split_terms_at_year
    di = _read("dairy_intensity.csv", index_col=0)
    ct = _read("cattle_intensity.csv")
    c = ct[(ct.region == "DK000000") & (ct.animal == "BULF") & (ct.split == "int")].iloc[0]
    ic = _read("livestock_input_cost.csv").query("region == 'DK000000' and item == 'FEED'").set_index("animal").eur_head
    m = _dk_model(di.loc["DK000000"], {"BULF": c})
    op = _op(["DCOW", "dairy_z", "cattle_z_BULF"], [100.0, 2.0, -1.0], {1: (0.0,) * 6, 2: (0.0,) * 6},
             {"DCOW": float(ic["DCOW"]), "BULF": float(ic["BULF"])})
    sp = split_income(m, op)
    assert set(sp) == {"dairy_z", "cattle_z_BULF"}
    d, b = sp["dairy_z"], sp["cattle_z_BULF"]
    assert (d["a"], d["z"], b["a"], b["z"]) == ("DCOW", 2.0, "BULF", -1.0)
    assert d["MGVA"] == d["base"]["MGVA"] == pytest.approx(
        (1079.40898973315 + 1524.05327469952) - (2089.98237177451 + 2058.11641715971), rel=1e-12)
    assert d["TOOU"] == pytest.approx(3247.68210113868 - 4945.11336298836, rel=1e-12)
    assert d["PRME"] == pytest.approx(51.0377017607944 - 25.5188508803972, rel=1e-12)
    L = 60.4869124370022 * 2           # BULL's and BULH's levels (each 60.487 in DK000000)
    assert float(c["heads"]) == pytest.approx(L, rel=1e-12)
    assert b["MGVA"] == pytest.approx(((-157.769433080604 + 70.3449420184819)
                                       - (2.81874287432847 + 297.592853799734)) * L / float(c["heads"]), rel=1e-11)
    # CAPRI's 2030 point: the 2030 columns, CAPRI's 2030 DCOW per head
    d30 = {"dairy_intensity": di}
    _split_terms_at_year(d30, 2030)
    m30 = _dk_model(d30["dairy_intensity"].loc["DK000000"], {}, {"DCOW": (6698.332, 367.775, 570.892, 68.759)})
    r30 = split_income(m30, _op(["dairy_z"], [1.0], {0: (0.0,) * 6}, {"DCOW": 1484.062}))["dairy_z"]
    assert r30["MGVA"] == pytest.approx((3243.685 + 1206.675) - (5445.039 + 1761.449), abs=0.01)


def test_the_solves_changes_by_item():
    """The column's items at the solution: the base part plus the solve's change by item (split_lin's TOOU, YANI,
    RESTI, PRME, whose TOOU - YANI - RESTI + PRME is its margin change), M_k = TOOU - (YANI + RESTI) + PRME, TOIN = YANI
    + RESTI (the feed apart); the model animal's YANI the input cost table's YOUNG, its RESTI its TOIN less the table's
    FEED and YOUNG; the market products at the model animal's values per head at the solution and their quantities per
    head; a record without the items is an error where it has a margin change, as an animal without an input cost
    row; a column whose herd's feed is not in the NLP's objective is left out."""
    from capri_mod.income.split_income import split_income
    di = pd.Series({"dtoou_rel": -0.4, "dyani_rel": -0.1, "dresti_rel": -0.3, "dprme_rel": 0.1, "dcomi_rel": -0.45,
                    "dbeef_rel": 0.02, "dmann_rel": -0.3, "dmanp_rel": -0.2, "dmank_rel": -0.1})
    data = SimpleNamespace(region_id="XX", dairy_intensity=di, cattle_intensity=None,
                           livestock_output_value_coef=pd.Series({"DCOW": 5000.0}),
                           livestock_cost_coef=pd.Series({"DCOW": 3000.0}),
                           livestock_premium_coef=pd.Series({"DCOW": 100.0}),
                           livestock_input_cost=pd.DataFrame({"INPO": [900.0], "YOUNG": [300.0], "FEED": [1800.0]},
                                                             index=["DCOW"]),
                           livestock_output_by_product=pd.Series({"DCOW.COMI": 9.0, "DCOW.BEEF": 0.05}))
    m = SimpleNamespace(data=data, output_items={"DCOW": [("MILK", None, None, 4200.0), ("BEEF", None, None, 150.0),
                                                          ("OTHER_O", None, None, 700.0)]})
    dT, dY, dR, dP = -40.0, 4.0, 2.0, -3.0
    op = _op(["DCOW", "dairy_z"], [50.0, 1.5], {1: (dT - dY - dR + dP, 2.0, dT, dY, dR, dP)}, {"DCOW": 1800.0})
    r = split_income(m, op)["dairy_z"]
    base = {"TOOU": -2000.0, "YANI": -30.0, "RESTI": -270.0, "PRME": 10.0}
    assert r["base"] == pytest.approx({**base, "TOIN": -300.0, "MGVA": -2000.0 - (-30.0 - 270.0) + 10.0})
    assert (r["TOOU"], r["YANI"], r["RESTI"], r["TOIN"], r["PRME"]) == pytest.approx((-2040.0, -26.0, -268.0, -294.0,
                                                                                       7.0))
    assert r["MGVA"] == pytest.approx(r["base"]["MGVA"] + dT - dY - dR + dP)
    assert r["products"]["MILK"] == pytest.approx((-0.45 * 4200.0, "COMI", -0.45 * 9.0))
    assert r["products"]["BEEF"] == pytest.approx((0.02 * 150.0, "BEEF", 0.02 * 0.05))
    assert r["manure"] == pytest.approx({"MANN": -0.3, "MANP": -0.2, "MANK": -0.1})
    with pytest.raises(ValueError, match="no items"):
        split_income(m, _op(["dairy_z"], [1.0], {0: (5.0, 0.0)}, {"DCOW": 1800.0}))
    data.livestock_input_cost = data.livestock_input_cost.drop(index="DCOW")
    with pytest.raises(ValueError, match="no input cost table"):
        split_income(m, op)
    # the herd's feed not in the NLP's objective (supply.animal_cost_form "toin"): the column is left out
    assert split_income(m, _op(["DCOW", "dairy_z"], [50.0, 1.5], op["split_lin"], {})) == {}
    assert split_income(m, None) == {} and split_income(m, _op(["DCOW"], [1.0], {}, {})) == {}


def test_the_producer_surplus_keeps_its_total():
    """The split column's gain in CAPRI's LINEAR_ is its members' margin M_k less the tax: the PMP part loses M_k z and
    MGVA gains it (income_parts), so agProdSurplus = MGVA + PMPLevl + ... is the same as before E3."""
    from capri_mod.income.income_module import IncomeDistributionModule as I
    from capri_mod.tests.test_producer_surplus import _region
    m, op = _region()
    op["split_lin"] = {5: (120.0, 2.0, 100.0, -20.0, -10.0, -10.0)}
    j, z = 5, float(op["y"][5])
    sp = {"dairy_z": {"MGVA": 640.0, "z": z, "a": "DCOW", "PRME": 0.0}}
    before = I(None).producer_surplus("FR810000", m, 50000.0, toin={}, split={})
    after = I(None).producer_surplus("FR810000", m, 50000.0 + 640.0 * z, toin={}, split=sp)
    assert after["pmp_col"]["dairy_z"] - before["pmp_col"]["dairy_z"] == pytest.approx(640.0)
    assert after["PMPLevl"] - before["PMPLevl"] == pytest.approx(-640.0 * z)
    assert after["agProdSurplus"] == pytest.approx(before["agProdSurplus"], rel=1e-14)
    assert after["LINEAR_act"] - before["LINEAR_act"] == pytest.approx(640.0 * z)
    # without the split tables the split income is empty: as before E3
    assert I(None).producer_surplus("FR810000", m, 50000.0, toin={})["pmp_col"]["dairy_z"] == \
        pytest.approx(before["pmp_col"]["dairy_z"])


def test_the_accounts_hold_the_split_columns():
    """The economic accounts by item take the split columns' items with their animal (MILK and BEEF at the solution,
    the rest of TOOU on OTHER_O, the inputs without the feed on TOIN_lin) and their premiums: DIFF to AGGT stays 0;
    the member state's products in quantity take the column's; the manure of the other outputs its manure's terms."""
    from capri_mod.income.eaa import _animal_products_t, eaag_items
    from capri_mod.tests.test_eaa import _region
    m, res, ip = _region()
    z = 2.0
    rec = {"j": 9, "a": "DCOW", "z": z, "TOOU": -1500.0, "YANI": -40.0, "RESTI": -110.0, "TOIN": -150.0, "PRME": 4.0,
           "products": {"MILK": (-1100.0, "COMI", -3.0), "BEEF": (6.0, "BEEF", 0.002)},
           "manure": {"MANN": -0.3, "MANP": -0.2, "MANK": -0.1}}
    rec["MGVA"] = rec["TOOU"] - rec["TOIN"] + rec["PRME"]
    ip["MGVA_split"] = {"dairy_z": rec}
    ip["MGVA"] += rec["MGVA"] * z
    ip["PRME"] += rec["PRME"] * z
    e = eaag_items("FR810000", res, SimpleNamespace(_models={"FR810000": m}), ip=ip)
    it = e["items"].set_index(["side", "item"])
    assert it.loc[("O", "MILK"), "EAAG"] == pytest.approx(25.0 - 1100.0 * z / 1000.0)
    assert it.loc[("O", "OTHER_O"), "EAAG"] == pytest.approx(2.0 + (-1500.0 + 1100.0 - 6.0) * z / 1000.0)
    assert it.loc[("I", "TOIN_lin"), "EAAG"] == pytest.approx(50.0 + -150.0 * z / 1000.0)
    assert abs(e["DIFF"]) < 1e-12
    assert e["DIFF_act"] == pytest.approx({"SWHE": 0.0, "DCOW": 0.0, "BULF": 0.0}, abs=1e-12)
    ba = e["by_act"].set_index(["side", "item", "activity"]).EAAG
    assert ba[("O", "MILK", "DCOW")] == pytest.approx(25.0 - 2.2)
    t = pd.DataFrame({"DCOW.COMI": [9.0], "DCOW.BEEF": [0.05]}, index=["FR810000"])
    pt = _animal_products_t("FR810000", {"livestock_output_by_product_coef": t}, {"DCOW": 10.0}, ip["MGVA_split"])
    pt = pt.set_index(["activity", "item"]).GROF
    assert pt[("DCOW", "COMI")] == pytest.approx(90.0 - 6.0) and pt[("DCOW", "BEEF")] == pytest.approx(0.5 + 0.004)
