"""The results per CAPRI cattle activity (DEP-9's E4; capri_mod/income/members_report.py): each member's values from its
model animal's and the split columns' differences, T' (I_m) = (I_a, D_k), and their totals equal to what the model
holds."""
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest


def test_the_members_values_of_the_split_system():
    """Two members: the base-share mean and the difference; four calves' members over CALV's three splits (male CAMF -
    CAMR, female CAFF - CAFR, sex CAMR - CAFR): the mean and each difference hold, and sum_m I_m x_m = I_a X + sum_k
    z_k D_k for any herd X and split levels z."""
    from capri_mod.income.members_report import member_values
    v = member_values({"DCOL": 0.5, "DCOH": 0.5}, [("DCOL", "DCOH")], 10000.0, [-4000.0])
    assert v == pytest.approx({"DCOL": 8000.0, "DCOH": 12000.0})
    sh = {"CAMF": 0.18, "CAFF": 0.05, "CAMR": 0.29, "CAFR": 0.48}
    sp = [("CAMF", "CAMR"), ("CAFF", "CAFR"), ("CAMR", "CAFR")]
    d = [120.0, -35.0, 14.0]
    v = member_values(sh, sp, 500.0, d)
    assert sum(sh[m] * v[m] for m in sh) == pytest.approx(500.0)
    assert [v[g] - v[t] for g, t in sp] == pytest.approx(d)
    X, z = 80.0, [1.5, -0.7, 2.2]
    x = {m: sh[m] * X for m in sh}
    for (g, t), zk in zip(sp, z):
        x[g] += zk
        x[t] -= zk
    assert sum(v[m] * x[m] for m in sh) == pytest.approx(500.0 * X + sum(zk * dk for zk, dk in zip(z, d)))
    with pytest.raises(ValueError, match="need 3 splits"):
        member_values(sh, sp[:2], 500.0, d[:2])


def _dairy_region(monkeypatch):
    """A region with a dairy herd of 100 (1000 heads) and its split column at z = 2: DCOL 0.5 X + z, DCOH 0.5 X - z; the
    members' rations, the herd's income (MGVA per head without the tax, the split column's record of E3)."""
    import capri_mod.fert.npk as npk
    man = {"N": 120.0, "P": 40.0, "K": 90.0}
    monkeypatch.setattr(npk, "manure_coef_table", lambda n, year=None: pd.DataFrame({"DCOW": [man[n]]}, index=["XX"]))
    di = pd.Series({"share_low": 0.5, "dcomi_rel": -0.45, "dbeef_rel": 0.02, "dmann_rel": -0.3, "dmanp_rel": -0.2,
                    "dmank_rel": -0.1, "dtoou_rel": -0.4})
    op = {"cols": ["SWHE", "DCOW", "dairy_z"], "y": np.array([50.0, 100.0, 2.0])}
    data = SimpleNamespace(region_id="XX", dairy_intensity=di, cattle_intensity={},
                           livestock_output_by_product=pd.Series({"DCOW.COMI": 9.0, "DCOW.BEEF": 0.05}),
                           livestock_input_cost=pd.DataFrame({"INPO": [300.0], "YOUNG": [400.0], "FEED": [900.0]},
                                                             index=["DCOW"]),
                           fodder_balance=None)
    m = SimpleNamespace(data=data, res=SimpleNamespace(obj_parts=op), premiums=pd.Series({"DCOW": 80.0}),
                        output_items={"DCOW": [("MILK", None, None, 4000.0), ("BEEF", None, None, 150.0),
                                               ("OTHER_O", None, None, 600.0)]},
                        ev=SimpleNamespace(nr_items={"DCOW": [("O", "OTHER_O", 50.0, None, None),
                                                              ("I", "YOUNG", 20.0, None, None)]}))
    # the members' rations, t: DCOL 52 x 3 t of grass and 52 x 1 t of cereals; DCOH 48 x 4 t and 48 x 2 t
    mft = {("DCOW", "DCOL", "FGRA"): 156.0, ("DCOW", "DCOL", "FCER"): 52.0,
           ("DCOW", "DCOH", "FGRA"): 192.0, ("DCOW", "DCOH", "FCER"): 96.0}
    res = SimpleNamespace(activities=pd.Series({"SWHE": 50.0, "DCOW": 100.0}),
                          feed_t={"DCOW": {"FGRA": 348.0, "FCER": 148.0}},
                          feed_price={"DCOW": {"FGRA": 50.0, "FCER": 200.0}}, feed_lin={"DCOW": 900.0},
                          fodder_duals={}, member_feed_t=mft)
    feed_a = (348.0 * 50.0 + 148.0 * 200.0) / 100.0                  # the herd's solved ration per head, EUR
    sp = {"dairy_z": {"a": "DCOW", "z": 2.0, "TOOU": -1900.0, "YANI": -50.0, "RESTI": -150.0, "TOIN": -200.0,
                      "PRME": 3.0}}
    sp["dairy_z"]["MGVA"] = -1900.0 - (-50.0 - 150.0) + 3.0
    res.income = {"MGVA_act": {"DCOW": 3300.0 - feed_a}, "MGVA_split": sp}
    return m, res, feed_a


def test_the_members_report_adds_up(monkeypatch):
    """The members' levels are s_m X + E z; their products, manure, feed and income x level add up to the herd's and the
    split column's: sum MGVA_m x_m = MGVA_a X + z M_k, sum FEED_m x_m = the herd's solved ration's value, TOIN_m with
    its own feed, MGVA_m = TOOU_m - TOIN_m + PRME_m, YANI_m + RESTI_m = TOIN_m - FEED_m."""
    from capri_mod.income.members_report import members_report
    m, res, feed_a = _dairy_region(monkeypatch)
    r = members_report("XX", res, m)
    lo, hi = r[("DCOW", "DCOL")], r[("DCOW", "DCOH")]
    assert (lo["LEVL"], hi["LEVL"]) == pytest.approx((52.0, 48.0)) and lo["share"] == 0.5
    assert lo["COMI"] - hi["COMI"] == pytest.approx(-0.45 * 9.0)
    assert 0.5 * (lo["COMI"] + hi["COMI"]) == pytest.approx(9.0)
    assert lo["MANN"] - hi["MANN"] == pytest.approx(-0.3 * 120.0)
    tot = lambda k: lo[k] * lo["LEVL"] + hi[k] * hi["LEVL"]
    assert tot("COMI") == pytest.approx(9.0 * 100.0 - 0.45 * 9.0 * 2.0)
    assert tot("FEED") == pytest.approx(feed_a * 100.0)
    assert lo["FEED"] == pytest.approx((156.0 * 50.0 + 52.0 * 200.0) / 52.0) and lo["FEED_t"] == pytest.approx(208.0)
    assert tot("MGVA") == pytest.approx(res.income["MGVA_act"]["DCOW"] * 100.0 + 2.0 * res.income["MGVA_split"]
                                        ["dairy_z"]["MGVA"])
    tou_a = 4000.0 + 150.0 + 600.0 + 50.0
    assert tot("TOOU") == pytest.approx(tou_a * 100.0 - 1900.0 * 2.0)
    assert tot("PRME") == pytest.approx(80.0 * 100.0 + 3.0 * 2.0)
    for v in (lo, hi):
        assert v["MGVA"] == pytest.approx(v["TOOU"] - v["TOIN"] + v["PRME"])
        assert v["YANI"] + v["RESTI"] == pytest.approx(v["TOIN"] - v["FEED"])
    # YANI: the table's YOUNG 400 with the solve's change 20 per head, the split record's -50 per head moved
    assert tot("YANI") == pytest.approx(420.0 * 100.0 - 50.0 * 2.0) and lo["YANI"] - hi["YANI"] == pytest.approx(-50.0)
    assert lo["RESTI"] - hi["RESTI"] == pytest.approx(-150.0)
    assert "LEVL_CAPRI" not in lo                                     # no CAPRI 2030 terms of the members
    assert lo["mitiI"] == 0.0 and hi["mitiO"] == 0.0                     # no options in the income
    # the animal options per CAPRI activity (EUR 1000): DCOL's ammonia options 52 (EUR 1000 on 52 thousand heads: 1 EUR
    # per head) and AD revenue, DCOH's 96, a herd option without members 50 on the animal (DCOL's part 52 / 100)
    base = {k: dict(v) for k, v in r.items()}
    res.income = dict(res.income, miti_activity={"DCOW|DCOL": {"mitiI": 52.0, "mitiO": 26.0},
                                                 "DCOW|DCOH": {"mitiI": 96.0, "mitiO": 0.0}},
                      miti_unsplit={"DCOW": 50.0})
    r = members_report("XX", res, m)
    lo, hi = r[("DCOW", "DCOL")], r[("DCOW", "DCOH")]
    assert lo["mitiI"] == pytest.approx((52.0 + 50.0 * 0.52) / 52.0) and lo["mitiO"] == pytest.approx(0.5)
    assert hi["mitiI"] == pytest.approx((96.0 + 50.0 * 0.48) / 48.0)
    for k, v in ((("DCOW", "DCOL"), lo), (("DCOW", "DCOH"), hi)):
        assert v["TOIN"] == pytest.approx(base[k]["TOIN"] + v["mitiI"])
        assert v["RESTI"] == pytest.approx(base[k]["RESTI"] + v["mitiI"])
        assert v["TOOU"] == pytest.approx(base[k]["TOOU"] + v["mitiO"])
        assert v["MGVA"] == pytest.approx(v["TOOU"] - v["TOIN"] + v["PRME"])
    assert tot("MGVA") == pytest.approx(res.income["MGVA_act"]["DCOW"] * 100.0 + 2.0 * res.income["MGVA_split"]
                                        ["dairy_z"]["MGVA"] - (52.0 + 96.0 + 50.0) + 26.0)
    res.income = {k_: v_ for k_, v_ in res.income.items() if not k_.startswith("miti_")}
    # CAPRI's levels (E4c): L_m on the members' base herds s_m X0, here DCOL 60 and DCOH 40 on 50 each of X0 = 100
    m.data.cattle_member_pmp = {"DCOW": {"DCOL": (1.0, 60.0), "DCOH": (1.0, 40.0)}}
    m._base_levels = lambda: pd.Series({"DCOW": 100.0, "SWHE": 50.0})
    r = members_report("XX", res, m)
    lo, hi = r[("DCOW", "DCOL")], r[("DCOW", "DCOH")]
    assert lo["HEADS_PER_LEVL"] == pytest.approx(50.0 / 60.0) and hi["HEADS_PER_LEVL"] == pytest.approx(50.0 / 40.0)
    assert (lo["LEVL_CAPRI"], hi["LEVL_CAPRI"]) == pytest.approx((52.0 * 60.0 / 50.0, 48.0 * 40.0 / 50.0))
    # without the solve's parts or its income: nothing
    assert members_report("XX", SimpleNamespace(activities=res.activities, income={}), m) == {}


def test_the_anaerobic_digestions_parts_add_up():
    """The AD's change of manure CH4 split by sub-activity (member_emissions._ad_ch4_parts): 1 + the parts' sum is the
    accounts' factor F1 / F0 (ghg.py _ad_ch4_factor), with the sub-activities on their members' herds and without."""
    from capri_mod.environmental.environmental_module import EnvironmentalModule as E
    from capri_mod.settings import override
    subs = [{"key": "XX|DCOL", "w": 0.5, "mrel": 0.8, "ad": (0.9, 0.4), "techs": [{"tech": "AD_AnCh", "ini": 0.05}]},
            {"key": "XX|DCOH", "w": 0.5, "mrel": 1.2, "ad": (0.9, 0.4), "techs": [{"tech": "AD_AnCh", "ini": 0.05}]}]
    me = SimpleNamespace(par=SimpleNamespace(amm_tm={"XX": {"BULF": subs}}), ad_dairy_ch4="model")
    for on in (False, True):
        ms = {("BULF", "AD_AnCh"): 0.2}
        if on:
            ms.update({("BULF", "XX|DCOL", None): 0.42, ("BULF", "XX|DCOL", "AD_AnCh"): 0.3,
                       ("BULF", "XX|DCOH", None): 0.61, ("BULF", "XX|DCOH", "AD_AnCh"): 0.1})
        with override({"supply.amm_member_herds": on}):
            f = E._ad_ch4_factor(me, "XX", "BULF", ms, {"AD_AnCh": 0.05})
            p = E._ad_ch4_parts(me, "XX", "BULF", ms, {"AD_AnCh": 0.05})
        assert set(p) == {"DCOL", "DCOH"}
        assert 1.0 + sum(p.values()) == pytest.approx(f, rel=1e-14) and f != 1.0


def test_capris_items_per_animal():
    """CAPRI's per animal items (E4d): the report's per head values x HEADS_PER_LEVL (t to kg for the products), the
    emissions per activity over CAPRI's level (kt to kg; CO2-eq to the gas by its GWP; NH3 to NH3-N)."""
    from capri_mod.income.members_report import capri_activity_items
    from capri_mod.params import param
    rec = {("BULF", "BULL"): {"LEVL": 10.0, "HEADS_PER_LEVL": 0.25, "LEVL_CAPRI": 40.0, "BEEF": 0.08, "MANN": 20.0,
                              "TOOU": 800.0, "TOIN": 600.0, "FEED": 300.0, "MGVA": 210.0, "YANI": 250.0,
                              "RESTI": 50.0, "PRME": 10.0}}
    em = {("BULF", "BULL"): {"CH4ENT": 2.0 * float(param("GWP_CH4")), "CH4MAN": 0.1 * float(param("GWP_CH4")),
                             "N2OMAN": 0.01 * float(param("GWP_N2O")), "NH3MAN": 0.17, "NOXMAN": 0.004}}
    v = capri_activity_items(rec, em)[("BULF", "BULL")]
    assert v["LEVL"] == 40.0 and v["BEEF"] == pytest.approx(0.08 * 1000.0 * 0.25)
    assert v["MANN"] == pytest.approx(5.0) and v["FEEDS"] == pytest.approx(75.0) and v["MGVA"] == pytest.approx(52.5)
    assert v["CH4ENT"] == pytest.approx(2.0 / 40.0 * 1000.0) and v["GCH4"] == pytest.approx(2.1 / 40.0 * 1000.0)
    assert v["N2OMAN+N2OAPP+N2OGRA"] == pytest.approx(0.25) and v["GNH3"] == pytest.approx(0.14 / 40.0 * 1000.0)
    assert v["NOXMAN"] == pytest.approx(0.1)
    # at the base the per animal value times CAPRI's level is the member's total: MGVA x x_m
    assert v["MGVA"] * v["LEVL"] == pytest.approx(210.0 * 10.0)
    assert capri_activity_items({("BULF", "BULL"): {"LEVL": 10.0}}, em) == {}
