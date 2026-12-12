"""The cattle members' model units per CAPRI level unit at 2030 (KNOWN_ISSUES K244): what turns CAPRI's per-level
numbers of a CAPRI cattle activity (its options' cost-saving drop, cost floors) into per model unit in a 2030 run.

A 2030 run's member level is the member's share of its model animal's level times the animal's 2030 level, x_m =
LEVL_share_m X_2030 (capri_mod/feed/ration.py member_rations at the base member shares; the profile
chain_ration_members_2030.csv, tools/build/build_ration_trajectory_2030.py member_rows; X_2030 the 2017 level,
animal_numbers.csv, times the trajectory capri_ref_2030's factor, as capri_mod/projection applies it). Per CAPRI
level unit of the activity at 2030 (sim_ini_21730 DATA LEVL at Y, CAPRI's data of its 2030 calibration point):

    heads_per_levl_m = LEVL_share_m x X_2030 / LEVL_m,2030

with LEVL_share 1 for a model animal of one CAPRI activity (SCOW, PIGF, SOWS, HENS, POUF, SHGM, SHGF: no member
profile). The model's animals are the sums of their CAPRI activities' levels (animal_numbers.csv, since the switch
to CAPRI's activity levels, 9 December 2026), so the factor is 1 where the model's 2030 level is CAPRI's (to the
trajectory's rounding); until then it was the stall places per level (STALL_share, the poultry in thousand head
against CAPRI's million).

Until 2 December 2026 the builders took CAPREG's 2017 HERD / LEVL (tools/build/build_supplement_effects.py
capreg_herd_per_levl), 0.915-1.097 of the 2030 stall-years per animal produced in six regions: the activities' days per
animal produced change from 2017 to 2030.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
RAW_REPO = "nuvolaTeam/capri-mod-raw"
RAW_DATA = "results/simini/sim_ini_21730/DATA.parquet"
TRAJ = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "trajectories"


def _raw_file(raw, rel: str) -> Path:
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def member_heads_per_levl_2030(acts=None, raw=None) -> dict:
    """{(CAPRI region, CAPRI activity): the member's model heads per CAPRI level unit at 2030} (module docstring), keyed
    as tools/build/build_supplement_effects.py capreg_herd_per_levl was: the CAPRI region of each model region
    (tools/lib/_model_regions.region_to_capri), the first model region where several share one. acts: the CAPRI
    activities wanted (None: all)."""
    sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "build")]
    from capri_mod.csvio import read_csv
    from capri_mod.data.loaders import load_regional_animal_numbers
    from capri_mod.projection.trajectory import BaselineTrajectory
    from _model_regions import region_to_capri
    from build_feed_ration import CAPRI_TO_MODEL
    from build_ration_trajectory_2030 import capri_activities
    prof = read_csv(TRAJ / "chain_ration_members_2030.csv", keep_default_na=False)
    st = prof[prof["item"] == "LEVL_share"]
    shares = [(r_.region, r_.animal, r_.member, float(r_.rel)) for r_ in st.itertuples(index=False)]
    # a model animal of one CAPRI activity and no member profile: the activity is the animal (share 1)
    with_members = set(st.animal)
    acts_of = {}
    for x, an in capri_activities(CAPRI_TO_MODEL).items():      # the bulls' and heifers' elementary activities
        acts_of.setdefault(an, []).append(x)
    single = {an: xs[0] for an, xs in acts_of.items() if an not in with_members and len(xs) == 1}
    herds = load_regional_animal_numbers(DATA_DIR)
    shares += [(reg, an, x, 1.0) for reg in herds.index for an, x in single.items()]
    from capri_mod.projection.projection_module import RATION_FACTOR_TRAJECTORY
    from capri_mod.data.inputs import sim_name
    traj = BaselineTrajectory.from_file(DATA_DIR / "scenarios" / sim_name(RATION_FACTOR_TRAJECTORY, 2030))
    d = pd.read_parquet(_raw_file(raw, RAW_DATA), columns=["d1", "d2", "d3", "d4", "value"])
    d = d[(d.d3 == "LEVL") & (d.d4 == "Y")]
    L = {(r, a): float(v) for r, a, v in zip(d.d1, d.d2, d.value)}
    to_c = region_to_capri()
    out = {}
    for reg, an, x, sh in shares:
        if acts is not None and x not in acts:
            continue
        c = to_c.get(reg)
        if c is None or (c, x) in out or reg not in herds.index or an not in herds.columns:
            continue
        x30 = float(herds.at[reg, an] or 0.0) * float(traj.factor("herds", an, 2030, region=reg))
        lv = L.get((c, x), 0.0)
        if x30 > 0 and lv > 0 and sh > 0:
            out[(c, x)] = sh * x30 / lv
    return out
