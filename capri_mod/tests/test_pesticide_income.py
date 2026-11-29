"""The income's items of CAPRI's pesticide module (capri_mod/income/pesticide_items.py): per crop the output's change by
the yield factor, the five aggregates' use and cost, and the PLAP the margin carries (its year coefficient, the run's
changes on PLAP, the technology mix's T1 - T2), from the solve's terms."""
from __future__ import annotations

from types import SimpleNamespace

import pandas as pd
import pytest

from capri_mod.data.inputs import money_deflator
from capri_mod.income.pesticide_items import pesticide_terms


def _model(last_pest):
    ci = pd.DataFrame({"PLAP": [120.0], "INPO": [80.0]}, index=["SWHE"])
    return SimpleNamespace(
        res=SimpleNamespace(last_pest=last_pest),
        data=SimpleNamespace(crop_inputs_2030=ci, sim_year=2030),
        ev=SimpleNamespace(nr_items={"SWHE": [("I", "PLAP", 4.0, None, None), ("I", "INPO", 2.0, None, None),
                                              ("O", "SWHE", -10.0, -5.0, 200.0)]},
                           mix_parts={"SWHE": {"I": {"PLAP": 6.0, "INPO": 1.0}}}),
        _greendeal_tech_progress=lambda: 0.95)


def test_the_terms_per_crop():
    lp = {("SWHE", "T1"): {"x": 60.0, "y": 0.95, "R": 1000.0, "appl": {"PESTOF": 2.0, "PESTOH": 1.0},
                           "price": {"PESTOF": 10.0, "PESTOH": 20.0}},
          ("SWHE", "T2"): {"x": 40.0, "y": 0.90, "R": 800.0, "appl": {"PESTOF": 1.0, "PESTOH": 0.5},
                           "price": {"PESTOF": 10.0, "PESTOH": 20.0}}}
    t = pesticide_terms(_model(lp))["SWHE"]
    # dR = (60 x 1000 x -0.05 + 40 x 800 x -0.10) / 100 = (-3000 - 3200) / 100
    assert t["dR"] == pytest.approx(-62.0)
    # PESTOF (60 x 2 + 40 x 1) / 100 = 1.6 kg/ha at 10; PESTOH (60 x 1 + 40 x 0.5) / 100 = 0.8 at 20
    assert t["pesto"]["PESTOF"] == pytest.approx((1.6, 10.0)) and t["pesto"]["PESTOH"] == pytest.approx((0.8, 20.0))
    assert t["pesto_cost"] == pytest.approx(1.6 * 10.0 + 0.8 * 20.0)
    assert t["plap_y"] == pytest.approx(120.0 * 0.95 / money_deflator(2030))
    assert t["plap_nr"] == pytest.approx(4.0) and t["plap_mix"] == pytest.approx(6.0)


def test_nothing_without_the_module():
    assert pesticide_terms(_model({})) == {}
    assert pesticide_terms(SimpleNamespace(res=SimpleNamespace(last_pest=None))) == {}


def test_plap_out_of_a_crop_without_module_terms():
    # under the module PLAP is no input of any activity (sets.gms l. 5365-5368): a crop with PLAP and no pesticide
    # data has it taken out with no aggregate in its place
    lp = {("SWHE", "T1"): {"x": 100.0, "y": 1.0, "R": 1000.0, "appl": {"PESTOF": 1.0}, "price": {"PESTOF": 10.0}}}
    m = _model(lp)
    m.data.crop_inputs_2030 = pd.DataFrame({"PLAP": [120.0, 50.0], "INPO": [80.0, 5.0]}, index=["SWHE", "FLOW"])
    t = pesticide_terms(m)
    assert set(t) == {"SWHE", "FLOW"}
    f = t["FLOW"]
    assert f["dR"] == 0.0 and f["pesto"] == {} and f["pesto_cost"] == 0.0
    assert f["plap_y"] == pytest.approx(50.0 * 0.95 / money_deflator(2030))
    assert f["plap_nr"] == 0.0 and f["plap_mix"] == 0.0
