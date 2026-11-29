"""CAPRI's report of the emission taxes paid by agriculture (capri_mod/income/emission_tax.py; reports/sol_simy.gms
l. 1728-1751, def_indic.gms l. 96-102, welfare.gms l. 851-855): the tax, the allowance and the net tax per taxed
category, the member states' sums, the EAAG rows and the farms' profit net of the tax."""
from __future__ import annotations

import pandas as pd
import pytest

from capri_mod.income.emission_tax import (emission_tax_table, p_carbonTax_emiAllowAgr, p_carbonTax_emiNetTaxAgr,
                                           p_carbonTax_emiTaxAgr)
from capri_mod.market.equations.welfare import p_welfareRes_EAAG_ProfitAgrNetTax


def test_capris_statements():
    # GWPA: .001 x 50 x (1 + 1) x (0 + 11725) = 1172.5 (p_globWarmPot of the reporting row 1, gascoeff.gms l. 508)
    assert p_carbonTax_emiTaxAgr(50.0, 1.0, True, 0.0, 11725.0) == pytest.approx(1172.5)
    # the supply model's objective's factor (setting income.emission_tax_gwp "supply_model")
    assert p_carbonTax_emiTaxAgr(50.0, 1.0, False, 0.0, 11725.0) == pytest.approx(586.25)
    assert p_carbonTax_emiTaxAgr(0.0, 1.0, True, 0.0, 11725.0) is None          # no price, no item
    assert p_carbonTax_emiAllowAgr(50.0, 12000.0) == pytest.approx(600.0)
    assert p_carbonTax_emiNetTaxAgr(1172.5, 600.0) == pytest.approx(572.5)
    assert p_welfareRes_EAAG_ProfitAgrNetTax(5000.0, 572.5) == pytest.approx(4427.5)


def test_the_table_per_region_member_state_and_category():
    levels = {"DE110000": {"GGWP": 1000.0, "GLUC": -200.0}, "DE120000": {"GGWP": 500.0, "GLUC": 100.0},
              "NO000000": {"GGWP": 300.0, "GLUC": 0.0}}
    ref = {"DE110000": {"GWPA": 1100.0, "GLUC": -150.0}, "DE120000": {"GWPA": 400.0, "GLUC": 0.0}}
    t = emission_tax_table(levels, {"GWPA": 50.0, "GLUC": 10.0}, ref, "capri",
                           is_eu=lambda r: not r.startswith("NO"), ms_of={"DE000000": {"DE110000", "DE120000"},
                                                                          "FR000000": {"FR100000"}})
    assert "NO000000" not in t.index and "FR000000" not in t.index         # outside the EU; not complete
    d1 = t.loc["DE110000"]
    assert d1["emiTaxAgr_GWPA"] == pytest.approx(.001 * 50 * 2 * 1000.0)
    assert d1["emiAllowAgr_GWPA"] == pytest.approx(.001 * 50 * 1100.0)
    assert d1["emiNetTaxAgr_GWPA"] == pytest.approx(100.0 - 55.0)
    assert d1["emiTaxAgr_GLUC"] == pytest.approx(.001 * 10 * 2 * -200.0)
    assert d1["emiNetTaxAgr_GLUC"] == pytest.approx(-4.0 + 1.5)
    # the EAAG rows are GWPA's (def_indic.gms l. 102): the GLUC tax is not in them
    assert d1["EAAG_emiNetTaxAgr"] == d1["emiNetTaxAgr_GWPA"]
    # the member state's items, its units' sums (sol_simy.gms l. 1750)
    de = t.loc["DE000000"]
    for c in t.columns:
        assert de[c] == pytest.approx(t.loc["DE110000", c] + t.loc["DE120000", c])


def test_no_table_without_a_tax_and_the_reference_none():
    lv = {"DK000000": {"GGWP": 11725.0, "GLUC": -1941.6}}
    assert emission_tax_table(lv, {"GWPA": 0.0, "GLUC": 0.0}) is None
    t = emission_tax_table(lv, {"GWPA": 50.0}, None, "supply_model")
    assert list(t.columns) == ["emiTaxAgr_GWPA", "emiAllowAgr_GWPA", "emiNetTaxAgr_GWPA", "EAAG_emiTaxAgr",
                               "EAAG_emiAllowAgr", "EAAG_emiNetTaxAgr"]
    assert t.loc["DK000000", "emiNetTaxAgr_GWPA"] == pytest.approx(.001 * 50 * 11725.0)
    with pytest.raises(ValueError):
        emission_tax_table(lv, {"GWPA": 50.0}, None, "other")


def test_the_run_tables_levels_and_profit_net_of_the_tax():
    from capri_mod.coupling.result_tables import _emission_levels, _profit_net_tax
    env = pd.DataFrame({"ghg_ggwp": [11725.0]}, index=["DK000000"])
    lul = pd.DataFrame({"GLUC": [-1941.6]}, index=["DK000000"])
    assert _emission_levels(env, lul) == {"DK000000": {"GGWP": 11725.0, "GLUC": -1941.6}}
    ws = pd.DataFrame({"ProfitAgr": [5000.0, 100.0]}, index=["DK000000", "NO000000"])
    et = pd.DataFrame({"EAAG_emiNetTaxAgr": [586.25]}, index=["DK000000"])
    out = _profit_net_tax(ws, et)
    assert out.loc["DK000000", "ProfitAgrNetTax"] == pytest.approx(5000.0 - 586.25)
    assert out.loc["NO000000", "ProfitAgrNetTax"] != out.loc["NO000000", "ProfitAgrNetTax"]   # NaN, no tax there
    assert "ProfitAgrNetTax" not in ws.columns and _profit_net_tax(ws, None) is ws


def test_the_scenario_field():
    from capri_mod.policy.policy_module import PolicyScenario
    from capri_mod.scenarios.definition import Shocks
    assert PolicyScenario(name="x").emission_tax_reference == "none"
    assert Shocks(emission_tax_reference="baseline").emission_tax_reference == "baseline"
    with pytest.raises(Exception):
        Shocks(emission_tax_reference="ref")
