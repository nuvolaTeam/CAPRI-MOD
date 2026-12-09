"""The cattle members' option tables convert CAPRI's per-level numbers with the 2030 run's own member heads
(KNOWN_ISSUES K244; tools/lib/_member_heads.py member_heads_per_levl_2030): herd_per_levl x CAPRI's 2030 level is the
member's share of its animal's stalls times the animal's 2030 herd (its 2017 herd times the trajectory's herd factor),
the member herd of a 2030 run (capri_mod/feed/ration.py member_rations at the base shares). Until 2 December 2026
CAPREG's 2017 HERD / LEVL, 0.915-1.097 of the 2030 stall-years per animal produced."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[2]


def test_the_lownfeed_members_heads_are_the_2030_runs_member_herds():
    from capri_mod.projection.trajectory import BaselineTrajectory
    m = pd.read_csv(ROOT / "capri_data" / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation" / "lownfeed_effects_members_2030.csv",
                    keep_default_na=False)
    prof = pd.read_csv(ROOT / "capri_data" / "baselines" / "capri_greendeal_ref" / "1730" / "trajectories" /
                       "chain_ration_members_2030.csv", keep_default_na=False)
    st = {(r.region, r.animal, r.member): float(r.rel) for r in prof[prof["item"] == "STALL_share"].itertuples()}
    from capri_mod.data.loaders import load_regional_animal_numbers
    herds = load_regional_animal_numbers(ROOT / "capri_data")          # the model's names (HFRS) and units
    traj = BaselineTrajectory.from_file(ROOT / "capri_data" / "scenarios" / "capri_ref_2030")
    n = 0
    for r in m.itertuples(index=False):
        if r.region not in ("DK000000", "FR520000", "NL220000", "DE210000") or (r.region, r.animal, r.member) not in st:
            continue
        x30 = float(herds.at[r.region, r.animal]) * traj.factor("herds", r.animal, 2030, region=r.region)
        assert float(r.herd_per_levl) * float(r.levl_capri) == pytest.approx(st[(r.region, r.animal, r.member)] * x30,
                                                                          rel=1e-9), (r.region, r.member)
        n += 1
    assert n >= 20


def test_a_single_activity_animals_heads_are_its_level_ratio():
    """A model animal of one CAPRI activity (SCOW, PIGF, SOWS, HENS, POUF, SHGM, SHGF) has STALL_share 1; its herd
    grows as CAPRI's level from 2017 to 2030 (the trajectory's factor), so its heads per level unit are
    capri_level_ratio.csv's (2 December 2026: within 0.08% in every region; the poultry's 1000 and 186 the model's
    thousand head per CAPRI's million)."""
    m = pd.read_csv(ROOT / "capri_data" / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation" / "lownfeed_effects_members_2030.csv",
                    keep_default_na=False)
    r = pd.read_csv(ROOT / "capri_data" / "2017" / "supply" / "capri_level_ratio.csv", index_col=0)
    one = {"SCOW": "SCOW", "PIGF": "PIGF", "SOWS": "SOWS", "HENS": "HENS", "POUF": "POUF", "SHGM": "SHGM",
           "SHGF": "SHGF"}
    n = 0
    for x in m[m.member.isin(list(one))].itertuples(index=False):
        if x.region in r.index and float(r.at[x.region, one[x.member]]) > 0:
            assert float(x.herd_per_levl) == pytest.approx(float(r.at[x.region, one[x.member]]), rel=1e-3), x
            n += 1
    assert n > 1000
