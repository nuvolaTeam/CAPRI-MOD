"""CAPRI's new energy crops (NECR) as a model activity (register DEP-9, KNOWN_ISSUES K138): a fixed crop on permanent
land, with a level and an output at the simulation year only, its output OCRO at OCRO's unit value."""
from pathlib import Path

import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
NECR_2030 = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "supply" / "necr_2030.csv"


def test_necr_is_a_fixed_crop_on_permanent_land():
    """CAPRI's MFCACT (sets.gms l. 131-143) and its land type FRUN (landTypes_to_pact); one technology."""
    from capri_mod.data.definitions import CROPS
    from capri_mod.supply.regional_supply.tables import FIXED_ACTIVITIES, ACTIVITY_CLASSES
    assert "NECR" in CROPS and "NECR" in FIXED_ACTIVITIES
    assert ACTIVITY_CLASSES["NECR"]["land_type"] == "FRUN" and ACTIVITY_CLASSES["NECR"]["technologies"] == "1"


def test_the_year_data_carry_capris_2030_level_and_output():
    """DATA_NECR_Y: Denmark's 2030 NECR is sim_ini_21730's DATA(DK000000, NECR, LEVL | OCRO, Y) (99.58 thousand ha,
    250 per ha as OCRO / 1000); no level in the base year, as CAPREG's; nothing at another year."""
    from capri_mod.projection.projection_module import ProjectionModule
    t = pd.read_csv(NECR_2030, index_col=0)
    assert t.at["DK000000", "levl_kha"] == pytest.approx(99.58091120402729, rel=1e-12)
    assert t.at["DK000000", "yield"] == pytest.approx(0.24999287726574582, rel=1e-12)
    areas = pd.DataFrame({"OCRO": [1.0, 2.0]}, index=["DK000000", "AT130000"])
    yields = pd.DataFrame({"OCRO": [3.5, 3.0]}, index=["DK000000", "AT130000"])
    data = {"necr_y": t, "areas": areas.copy(), "yields": yields.copy()}
    ProjectionModule.DATA_NECR_Y(data, 2017)
    assert "NECR" not in data["areas"].columns
    ProjectionModule.DATA_NECR_Y(data, 2030)
    assert data["areas"].at["DK000000", "NECR"] == t.at["DK000000", "levl_kha"]
    assert data["yields"].at["DK000000", "NECR"] == t.at["DK000000", "yield"]
    assert data["areas"].at["AT130000", "NECR"] == 0.0 and "AT130000" not in t.index


def test_necr_takes_ocros_unit_value():
    """UVAG_PACT_TO_Y: NECR's one output is OCRO (PACT_TO_Y NECR.OCRO, sets.gms l. 5411), valued at OCRO's unit value;
    an activity with a price of its own keeps it."""
    from capri_mod.supply.regional_supply.region_build import UVAG_PACT_TO_Y
    p = UVAG_PACT_TO_Y(pd.Series({"OCRO": 1364.28, "SWHE": 180.0, "GRAE": 30.0}))
    assert p["NECR"] == 1364.28 and p["SWHE"] == 180.0 and p["GRAE"] == 30.0
    p = UVAG_PACT_TO_Y(pd.Series({"OCRO": 1364.28, "NECR": 999.0}))
    assert p["NECR"] == 999.0


def test_necr_has_capris_2030_premium():
    """KNOWN_ISSUES K216: CAPRI's 2030 reference pays NECR a premium (PRME; pillar one, with national payments in some member states) in 119 units; Denmark's
    298.788732117113 EUR per ha in 2030 money (res_2_1730greendeal_refdefaulta), 233.94 in the model's 2017 money (the
    ported premium module at CAPRI's trend levels, build_price_trajectory_2030.py); the EU's NECR area x premium 51.69
    EUR million (2017 money) in both."""
    root = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730"
    p = pd.read_csv(root / "trajectories" / "capri_cap_premium_2030.csv", index_col=0)["NECR"]
    assert p["DK000000"] == pytest.approx(233.9374886081534, rel=1e-12)
    assert p["DK000000"] == pytest.approx(298.788732117113 / 1.2772, rel=2e-5)
    a = pd.read_csv(NECR_2030, index_col=0)["levl_kha"]
    assert float((a * p.reindex(a.index)).sum()) / 1000 == pytest.approx(51.69, abs=0.01)
    s = pd.read_csv(root / "policy" / "premium_scheme_shares_2030.csv")
    n = s[s.activity == "NECR"]
    sh = n[["DPPIL1", "DPRD_LFA", "DPRD_N2K", "DPAE", "DPNAT"]].sum(axis=1)
    assert len(n) == 119 and (abs(sh - 1.0) < 1e-9).all() and n["DPPIL1"].median() == 1.0   # pillar one; DPNAT in CZ


def _npk_value(cr, D):
    """The value of NECR's NPK need per ha in a CAPRI region (EUR, the model's money): sum need x UVAG / 1000."""
    from capri_mod.coupling.equations.calc_inc_indic import DATA_TOIN_Y
    from capri_mod.fert.npk import NUTRIENTS
    regs = {n: D.region(cr, n) for n in NUTRIENTS}
    return DATA_TOIN_Y(0.0, 1.0, [D.crop_coef(cr, n, "NECR", "need_kg_ha") for n in NUTRIENTS],
                       [float(regs[n].uvag_eur_t) for n in NUTRIENTS])


def test_necr_inputs_at_the_year_are_its_fertilisers_need():
    """KNOWN_ISSUES K224: crop_toin_y gives NECR, which has no CAPRI base-year data (no column in variable_costs.csv),
    no base cost and CAPRI's TOIN at "Y" of its NPK need's value only (CAPRI's DATA for NECR at "Y" holds no other
    input); a crop with a base cost and no year row (Denmark's pulses) keeps its margin's base cost (not in the
    result), and at the base year (no simulation year) NECR is not there."""
    from types import SimpleNamespace
    from capri_mod.fert.npk import NPKData
    from capri_mod.income.income_module import IncomeDistributionModule as I
    data = SimpleNamespace(input_coefs_y=pd.DataFrame(index=["SWHE"]), sim_year=2030,
                           variable_costs=pd.Series({"SWHE": 1445.6, "PULS": 830.7}))
    m = SimpleNamespace(data=data, net_revenues=pd.Series({"SWHE": 1.0, "PULS": 1.0, "NECR": 1.0}),
                        _input_row_y=lambda a, col: 1000.0 if a == "SWHE" else None,
                        _greendeal_tech_progress=lambda: 1.0)
    out = I.crop_toin_y("DK000000", m)
    v = _npk_value("DK000000", NPKData.get())
    assert set(out) == {"SWHE", "NECR"}
    assert out["NECR"] == (0.0, pytest.approx(v, rel=1e-12))
    assert v == pytest.approx(58.481, abs=1e-3)                  # 74.69 x 1/1.2772 (CAPRI's 2030 money)
    assert I.crop_npk_y("DK000000", m)["NECR"] == pytest.approx(v, rel=1e-12)
    data.sim_year = None
    assert "NECR" not in I.crop_toin_y("DK000000", m)


def test_necr_fertilisers_give_capris_2030_toin():
    """The model's NPK data give CAPRI's 2030 reference TOIN of NECR (res_2_1730greendeal_refdefaulta dataOut, a check
    only) in every regional unit with NECR: TOIN = FERT there (no other input), within 1e-3 EUR per ha in CAPRI's
    2030 money."""
    import pyarrow.dataset as ds
    from capri_mod.data.inputs import money_deflator
    from capri_mod.fert.npk import NPKData
    try:
        from huggingface_hub import hf_hub_download
        f = hf_hub_download("nuvolaTeam/capri-mod-raw", "capri/results/capmod/res_2_1730greendeal_refdefaulta/"
                            "dataOut.parquet", repo_type="dataset")
    except Exception as e:                                      # no access to the raw dataset
        pytest.skip(f"the raw dataset is not available: {e}")
    t = ds.dataset(f).to_table(filter=(ds.field("d3") == "NECR") & (ds.field("d5") == "2030") & (ds.field("d2") == "")
                               & ds.field("d4").isin(["TOIN", "FERT", "LEVL"])).to_pandas()
    ref = {(r, i): float(v) for r, i, v in zip(t.d1, t.d4, t.value)}
    D, money = NPKData.get(), money_deflator(2030)
    units = sorted({r for (r, i), v in ref.items() if i == "LEVL" and v > 0} & {r for r, _n in D.reg})
    assert len(units) >= 119
    for r in units:
        assert ref[(r, "TOIN")] == pytest.approx(ref[(r, "FERT")], abs=1e-9), r
        assert _npk_value(r, D) * money == pytest.approx(ref[(r, "TOIN")], abs=1e-3), r
