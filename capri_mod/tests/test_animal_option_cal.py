"""The animal options per CAPRI cattle activity in CAPRI's calibration form (register DEP-30; supply.animal_option_cal
"capri", the project lead's OK of 2 December 2026): the linear term pmpParlin = costsaving0 - costParLin - pmpParsqr
IniShare + relSubs0 costParLin (envind/line_nitr.gms l. 437-443, low_n_feed.gms l. 275-281, breeding.gms l. 460-466)
with CAPRI's ini-run costsaving0 per model head of the member (the member tables' costsaving0,
tools/lib/_capri_costsavings.py costsaving0_members). At the six-region Green Deal base of 2 December 2026 the model's
own marginal value at share 0 was CAPRI's costsaving0 within 1.1% in all 211 cells with a value (3-NOP: both 0), so
none of the 223 cells leaves 0 with CAPRI's numbers."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
M = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation"   # the 2030 run's (K253)


def test_capris_linear_term():
    from capri_mod.supply.equations.ghgmiti import pmpParlin_animal_capri
    cs0, c, r0 = 37.5, 50.0, 0.2
    beta = pmpParlin_animal_capri(cs0, c, r0)
    assert beta == pytest.approx(cs0 - c + r0 * c, rel=1e-15)
    # the first-order condition at share 0 with the model's value V: c + beta - V = relSubs0 c + (costsaving0 - V)
    for V in (30.0, 37.5, 45.0):
        assert c + beta - V == pytest.approx(r0 * c + cs0 - V, rel=1e-15)
    assert pmpParlin_animal_capri(cs0, c, r0, pmpParsqr=4.0, IniShare=0.5) == pytest.approx(beta - 2.0, rel=1e-15)


def test_the_member_tables_carry_capris_costsaving0():
    """Every supplement and low-N feed member has CAPRI's costsaving0 (3-NOP's 0, CAPRI's ini-run marginal); genet_eff's
    wherever its cost-saving drop is (2,133 of 2,451 rows)."""
    for f in ("supplement_effects_members_2030.csv", "lownfeed_effects_members_2030.csv"):
        t = pd.read_csv(M / f)
        assert t.costsaving0.notna().all(), f
    g = pd.read_csv(M / "genetics_effects_members_2030.csv")
    assert (g.costsaving0.notna() == g.dsav.notna()).all()
    s = pd.read_csv(M / "supplement_effects_members_2030.csv")
    assert (s[s.option == "3NOP_Tot"].costsaving0.abs() < 1e-9).all()


def test_the_spec_carries_costsaving0_and_the_setting_picks_the_form():
    from capri_mod.settings import current as _settings
    from capri_mod.supply.supplement_members import _num_or_none
    assert _settings().get("supply.animal_option_cal") == "capri"
    assert _num_or_none({"costsaving0": "12.5"}, "costsaving0") == 12.5
    assert _num_or_none({"costsaving0": float("nan")}, "costsaving0") is None
    assert _num_or_none({}, "costsaving0") is None
