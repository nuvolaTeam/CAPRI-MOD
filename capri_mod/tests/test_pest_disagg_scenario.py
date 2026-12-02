"""CAPRI's pesticide module as a scenario setting (supply.pest_disagg, PolicyScenario.pest_disagg, the scenario folder's
pest_disagg; the project lead, 2 December 2026: "keep it off as a scenario setting but on as default"): the module on
by default, off in the Green Deal group's scenarios as CAPRI's own Green Deal step ran, and a scenario's value holding
for its baseline."""
from types import SimpleNamespace

import pytest

from capri_mod.policy.greendeal import farm_to_fork_scenario, greendeal_scenario
from capri_mod.policy.policy_module import PolicyScenario
from capri_mod.scenarios import definition as SD
from capri_mod.settings import defaults

GD = "greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00"


def test_the_module_is_on_by_default_and_off_in_the_green_deal_group():
    """supply.pest_disagg "agg5" by default; the Green Deal group's scenarios "none" (the factory's default, CAPRI's
    Green Deal step), the folders' explicit "none"; another scenario (the carbon tax) None, the run's setting; a
    folder's value reaches the scenario."""
    assert defaults().get("supply.pest_disagg") == "agg5"
    assert greendeal_scenario(lndscpTarg=8, orgTarg=18, pestRedu=20, mineRedu="13crp", surpRedu=30).pest_disagg == "none"
    assert greendeal_scenario(pest_disagg="agg5").pest_disagg == "agg5"
    assert greendeal_scenario(pest_disagg=None).pest_disagg is None
    with pytest.raises(ValueError):
        greendeal_scenario(pest_disagg="agg6")
    assert farm_to_fork_scenario().pest_disagg == "none"
    assert PolicyScenario(name="x").pest_disagg is None
    for name in (GD, "farm_to_fork_jrc121368"):
        d = SD.load(name)
        assert d.pest_disagg == "none" and SD.to_policy_scenario(d).pest_disagg == "none"
    d = SD.load("CARBON_TAX_50")
    assert d.pest_disagg is None and SD.to_policy_scenario(d).pest_disagg is None
    d = SD.load(GD).model_copy(update={"pest_disagg": "agg5"})
    assert SD.to_policy_scenario(d).pest_disagg == "agg5"


def test_a_scenarios_module_holds_for_its_baseline_in_the_projection():
    """ProjectionModule.run: the scenario's pest_disagg goes to the baseline's run and the scenario's on the same
    projected model (as its manure trade); None leaves both to the setting."""
    from capri_mod.projection.projection_module import ProjectionModule
    calls = []

    class PM:
        def run(self, **kw):
            calls.append(kw)
            return {}

    p = ProjectionModule.__new__(ProjectionModule)
    p.trajectory = SimpleNamespace(provenance=lambda: {}, target_years=[2030], is_null=lambda: False)
    p.project_data = lambda year: ({}, {})
    p._model_for = lambda data: PM()
    p._difference = lambda b, s: {}
    p._state_from = lambda b: None
    p.run(policy_scenario=greendeal_scenario(), years=[2030])
    assert [c.get("pest_disagg") for c in calls] == ["none", "none"]
    calls.clear()
    p.run(policy_scenario=PolicyScenario(name="x"), years=[2030])
    assert [c.get("pest_disagg") for c in calls] == [None, None]


def test_a_regional_model_keeps_the_module_it_was_built_with():
    """The regional parameters hold the module a model was built with (RegionBuildBlock._get_or_build_model; checked by
    CAPRIModel.run): a declared slot (a slot class takes no other name; the first run of 2 December 2026 stopped
    there)."""
    from capri_mod.supply.state import RegionalParameters
    p = RegionalParameters()
    p.pest_disagg = "agg5"
    assert p.pest_disagg == "agg5"


def test_the_runs_explicit_setting_wins_over_the_scenarios():
    """model.run_choice (the project lead, 2 December 2026: "the run setting always win over a scenario, because is a
    global one"): an explicit setting of the run (a settings file, --set, an override; Settings.explicit, also at the
    default's value) wins over the call's and the scenario's value; without it the call's, then the scenario's, then
    the default. The explicit keys survive a pickle (the forked workers' copies) and are listed in the saved file."""
    import pickle
    from capri_mod import settings as S
    from capri_mod.model import run_choice
    d = S.defaults()
    assert not d.explicit("supply.pest_disagg")
    with pytest.raises(S.SettingsError):
        d.explicit("supply.no_such_key")
    with S.override({"run.verbosity": S.current().get("run.verbosity")}):    # another key: not explicit here
        assert run_choice("supply.pest_disagg", None, "none") == "none"       # the scenario's over the default
        assert run_choice("supply.pest_disagg", "agg5", "none") == "agg5"     # the call's over the scenario's
        assert run_choice("supply.pest_disagg") == "agg5"                     # the default
    with S.override({"supply.pest_disagg": "agg5"}) as s:                    # explicit at the default's value
        assert s.explicit("supply.pest_disagg")
        assert run_choice("supply.pest_disagg", None, "none") == "agg5"
        assert run_choice("supply.pest_disagg", "none", "none") == "agg5"
        assert pickle.loads(pickle.dumps(s)).explicit("supply.pest_disagg")
        assert "# set explicitly for the run: supply.pest_disagg" in s.to_toml()
    with S.override({"run.manure_trade": False}):
        assert run_choice("run.manure_trade", None, True) is False
    assert run_choice("run.manure_trade", None, True) is True
