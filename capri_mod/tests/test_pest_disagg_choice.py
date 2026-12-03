"""Which pesticide module a run takes (capri_mod/model.py pest_disagg_choice; supply.pest_disagg): the call's value,
else the scenario's, else the setting's; the run's log names it (2 December 2026: ckpt10_gd's log did not say, and its
settings file shows the setting's "agg5" while the Green Deal scenario's "none" held)."""
from __future__ import annotations

from capri_mod.model import pest_disagg_choice


def test_the_call_then_the_scenario_then_the_setting():
    assert pest_disagg_choice("agg5", "none", "none") == ("agg5", "the call's")
    assert pest_disagg_choice(None, "none", "agg5") == ("none", "the scenario's")
    assert pest_disagg_choice(None, None, "agg5") == ("agg5", "the setting supply.pest_disagg")


def test_the_green_deal_scenario_has_the_module_off():
    """The Green Deal group's scenario folder sets pest_disagg "none" (CAPRI's Green Deal step ran without the
    module); with the default setting "agg5" the run takes the scenario's."""
    from pathlib import Path
    import tomllib
    root = Path(__file__).resolve().parents[2] / "capri_data" / "scenarios"
    s = tomllib.loads((root / "greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00" / "settings.toml").read_text())
    pd_ = s.get("pest_disagg", (s.get("scenario") or {}).get("pest_disagg"))
    assert pd_ == "none"
    assert pest_disagg_choice(None, pd_, "agg5") == ("none", "the scenario's")
