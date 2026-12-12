"""CAPRI's cost-saving drop of an animal option between its two calibration runs, per model head adopting.

CAPRI calibrates each option's quadratic cost term on two supply-only runs of its own model at the 2030 baseline
(ghgTechCali = ini: the shares held at IniShare; = max: every breeding, supplement and low-N feed option held at its
MaxShare at once, supply/set_miti_bounds.gms), with the options' unit costs at 1e-10, so v_Miti.m is the option's
marginal value in the model ("costsaving"):

    pmpParsqr = max[floor x |c|, c (relSubs1 - relSubs0) - (costsaving0 - costsaving1)] / (MaxShare - IniShare)

(envind/breeding.gms l. 447-458, low_n_feed.gms l. 265-272, line_nitr.gms the same). The planned slope
c (relSubs1 - relSubs0) is the total curvature of the option's net marginal cost between IniShare and MaxShare; the
model's own drop of the marginal value over that range (costsaving0 - costsaving1) is part of it, so CAPRI takes it
out of the option's own term.

costsaving_i = v_Miti.m / (LEVL x DAYS / 365) per place (breeding, low-N feed) or v_Miti.m / (LEVL x DRMA x DAYS /
1000 x ShrOfDM) per unit of supplement (line_nitr.gms); in each case the option's cost c is in the same unit, so per
CAPRI head both become (M0 - M1) / LEVL and the formula holds per head with c per head. Per model head adopting:
the CAPRI members of the model animal weighted by their heads at the maximum share (MaxShare x LEVL, as the effect
tables aggregate them), divided by capri_level_ratio (model heads per CAPRI level unit):

    dsav = sum_m MaxShare_m (M0_m - M1_m) / (capri_level_ratio x sum_m MaxShare_m LEVL_m)

M0, M1: v_Miti.m of CAPRI's ini and max runs (capri_data/sources/intermediate/ghgtech/capri_costsavings_2030.parquet, from the project
lead's costsavings_ini/max_21730_jul15.gdx); MaxShare_m: the max run's level (+2e-6, as CAPRI's adjustment);
LEVL_m: CAPRI's 2030 levels (abatement/ammonia/capri_mann_days_2030.csv). The member records are the region's row,
else its member state's. dsav in the model's 2017 money: CAPRI's 2030 marginals over its inflation to 2030
(tools/lib/_money.deflator; KNOWN_ISSUES K108, 31 October 2026: before, CAPRI's 2030 money beside the options' costs in
2017 money).
"""
from __future__ import annotations

import sys
import importlib.util
from pathlib import Path

import pandas as pd

import functools as _ft
import sys as _sys_sio  # noqa: E402
_sys_sio.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _sources_io import read_source  # noqa: E402  (capri_data/sources: Parquet)

def _read_csv(path, *a, **k):
    """read_csv with floats parsed exactly (K82); a table of capri_data/sources (.parquet) through read_source."""
    if str(path).endswith(".parquet"):
        return read_source(path, *a, **k)
    k.setdefault("float_precision", "round_trip")
    return pd.read_csv(path, *a, **k)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)


def _model_regions():
    spec = importlib.util.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mr)
    return mr


def costsaving_drop(members: dict, technology: str) -> dict:
    """{(model region, model animal): dsav, EUR per model head adopting} for CAPRI's option `technology`
    (GENET_EFF, lowNFeed, LINE_Tot, Nitr_Tot as in the source file) over the model animals' CAPRI members
    {model animal: (CAPRI activity, ...)}. Missing where no member has both runs' records or no level ratio."""
    cs = _read_csv(DATA_DIR / "sources" / "intermediate" / "ghgtech" / "capri_costsavings_2030.parquet")
    cs = cs[cs.technology == technology]
    p = cs.pivot_table(index=["region", "activity"], columns="run", values=["level", "marginal"])
    rec = {k: (float(r[("level", "max")]), float(r[("marginal", "ini")]), float(r[("marginal", "max")]))
           for k, r in p.iterrows()
           if pd.notna(r.get(("level", "max"))) and pd.notna(r.get(("marginal", "ini"))) and pd.notna(r.get(("marginal", "max")))}
    md = _read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "capri_mann_days_2030.csv")
    lev = {(r.region, r.activity): float(r.value) for r in md[md["item"] == "LEVL"].itertuples()}
    ratio = _read_csv(DATA_DIR / "2017" / "supply" / "capri_level_ratio.csv", index_col=0)
    mr = _model_regions()
    to_c8 = mr.region_to_capri()
    _sp = importlib.util.spec_from_file_location("_money", ROOT / "tools" / "lib" / "_money.py")
    _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
    money = _m.deflator(2030)
    out = {}
    for reg in mr.model_regions():
        c8, ms = to_c8.get(reg), mr.national_code(reg)
        for an, mem in members.items():
            if reg not in ratio.index or an not in ratio.columns or not (float(ratio.at[reg, an]) > 0):
                continue
            num = den = 0.0
            for x in mem:
                for c in (c8, ms):
                    r = rec.get((c, x)) if c else None
                    if r is None:
                        continue
                    lv = lev.get((c, x))
                    if lv and lv > 0:
                        mx = min(1.0, r[0] + 2e-6)
                        num += mx * (r[1] - r[2])
                        den += mx * lv
                    break
            if den > 0:
                out[(reg, an)] = num / den / float(ratio.at[reg, an]) / money
    return out


def costsaving_drop_members(members: dict, technology: str, herd_per_levl: dict) -> dict:
    """{(model region, model animal, CAPRI activity): dsav_m, EUR per model head of the activity adopting}: the drop of
    CAPRI's option marginal between its ini and max calibration runs per member (envind/DEP-53's members), per CAPRI
    level unit (M0_m - M1_m) / LEVL_m as costsaving_drop's, over the activity's own model heads per level unit
    herd_per_levl[(CAPRI region, activity)] (the activity's 2030 model heads per level unit, tools/lib/_member_heads.py; costsaving_drop divides the members'
    sum by the model animal's capri_level_ratio). The member record is the region's, else its member state's, as
    costsaving_drop's. In the model's 2017 money."""
    cs = _read_csv(DATA_DIR / "sources" / "intermediate" / "ghgtech" / "capri_costsavings_2030.parquet")
    cs = cs[cs.technology == technology]
    p = cs.pivot_table(index=["region", "activity"], columns="run", values=["level", "marginal"])
    rec = {k: (float(r[("level", "max")]), float(r[("marginal", "ini")]), float(r[("marginal", "max")]))
           for k, r in p.iterrows()
           if pd.notna(r.get(("level", "max"))) and pd.notna(r.get(("marginal", "ini"))) and pd.notna(r.get(("marginal", "max")))}
    md = _read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "capri_mann_days_2030.csv")
    lev = {(r.region, r.activity): float(r.value) for r in md[md["item"] == "LEVL"].itertuples()}
    mr = _model_regions()
    to_c8 = mr.region_to_capri()
    _sp = importlib.util.spec_from_file_location("_money", ROOT / "tools" / "lib" / "_money.py")
    _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
    money = _m.deflator(2030)
    out = {}
    for reg in mr.model_regions():
        c8, ms = to_c8.get(reg), mr.national_code(reg)
        for an, mem in members.items():
            for x in mem:
                for c in (c8, ms):
                    r = rec.get((c, x)) if c else None
                    if r is None:
                        continue
                    lv = lev.get((c, x))
                    h = herd_per_levl.get((c8, x), herd_per_levl.get((ms, x)))
                    if lv and lv > 0 and h and h > 0:
                        out[(reg, an, x)] = (r[1] - r[2]) / lv / h / money
                    break
    return out


def costsaving0_members(members: dict, technology: str, herd_per_levl: dict) -> dict:
    """{(model region, model animal, CAPRI activity): costsaving0_m, EUR per model head of the activity}: CAPRI's marginal
    value of the member's option share in its ini calibration run (v_Miti.m of costsavings_ini_21730, the
    capri_costsavings_2030 parquet's run "ini"), per CAPRI level unit M0_m / LEVL_m, over the activity's own model heads
    per level unit (tools/lib/_member_heads.py), in the model's 2017 money: CAPRI's costsaving0 of envind/line_nitr.gms
    l. 437-443, low_n_feed.gms l. 275-281 and breeding.gms l. 460-466 per model head (capri_mod/supply/equations/
    ghgmiti.py pmpParlin_animal_capri; supply.animal_option_cal "capri", register DEP-30). The member record is the
    region's, else its member state's, as costsaving_drop_members's; missing where CAPRI has no record (3-NOP)."""
    cs = _read_csv(DATA_DIR / "sources" / "intermediate" / "ghgtech" / "capri_costsavings_2030.parquet")
    cs = cs[(cs.technology == technology) & (cs.run == "ini")]
    rec = {(r.region, r.activity): float(r.marginal) for r in cs.itertuples() if pd.notna(r.marginal)}
    md = _read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "capri_mann_days_2030.csv")
    lev = {(r.region, r.activity): float(r.value) for r in md[md["item"] == "LEVL"].itertuples()}
    mr = _model_regions()
    to_c8 = mr.region_to_capri()
    _sp = importlib.util.spec_from_file_location("_money", ROOT / "tools" / "lib" / "_money.py")
    _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
    money = _m.deflator(2030)
    out = {}
    for reg in mr.model_regions():
        c8, ms = to_c8.get(reg), mr.national_code(reg)
        for an, mem in members.items():
            for x in mem:
                for c in (c8, ms):
                    m0 = rec.get((c, x)) if c else None
                    if m0 is None:
                        continue
                    lv = lev.get((c, x))
                    h = herd_per_levl.get((c8, x), herd_per_levl.get((ms, x)))
                    if lv and lv > 0 and h and h > 0:
                        out[(reg, an, x)] = m0 / lv / h / money
                    break
    return out
