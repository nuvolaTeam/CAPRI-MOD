"""CAPRI's herd in stall places, HERD, reported beside the activity levels (the switch to CAPRI's activity levels, step
S3; KNOWN_ISSUES K271).

The model's animal activities are CAPRI's activity levels (LEVL, since 9 December 2026); CAPRI's herd is a report of
them, the level times the days an animal of the activity stands in the stable over the year (CAPREG, capreg.gms
l. 1925, after the requirements):

    DATA(RS,MAACT,"HERD","Y")   = DATA(RS,MAACT,"LEVL","Y") * DATA(RS,MAACT,"DAYS","Y") / 365;

with CAPMOD's days fixed at the simulation year's (reports/sol_simy.gms l. 162-163; p_animProdDays and p_technFact
set at the simulation start, capmod/create_sim_ini_gdx.gms):

    DATA(RU,MAACT,"DAYS","%SIMY%") $ DATA(RU,MAACT,"LEVL","%SIMY%")
             = SUM(A, p_animProdDays(RU,MAACT,A) * p_technFact(RU,MAACT,"LEVL",A));

and a herd aggregate the sum over its activities (reports/aggreg_res_data.gms l. 135-136):

    p_dataCopy(RSS,herdAgg,"HERD",%1) = SUM(P_T_ActAgg(MPACT,herdAgg), data(RSS,MPACT,"HERD",%1));

The days are CAPRI's of the data set's year (supply/animal_days_<year>.csv, tools/build/build_animal_days.py: the
base year's CAPREG's, 2030's sim_ini_21730's, which CAPRI's 2030 reference solution reports too). The herd is a report
only: nothing in the solve reads it. It keeps the results comparable with the runs before the switch, whose animals
were these stall places (K180).
"""
from __future__ import annotations

import logging
from typing import Dict, Iterable, Mapping, Optional, Tuple

#: the model's input of a year: CAPRI's days per region and animal activity (MAACT)
DAYS_FILE = "animal_days_{SIMY}.csv"

_log = logging.getLogger(__name__)


def DATA_HERD(LEVL: Mapping[str, float], DAYS: Mapping[str, float], acts: Iterable[str]) -> Optional[float]:
    r"""The herd of the activities `acts` of one region, the sum of their herds; None where an activity with a level has
    no days. LEVL {activity: level}, DAYS {activity: days}.

        DATA(RS,MAACT,"HERD","Y")   = DATA(RS,MAACT,"LEVL","Y") * DATA(RS,MAACT,"DAYS","Y") / 365;
        p_dataCopy(RSS,herdAgg,"HERD",%1) = SUM(P_T_ActAgg(MPACT,herdAgg), data(RSS,MPACT,"HERD",%1));
    """
    h = 0.0
    for a in acts:
        lv = float(LEVL.get(a, 0.0) or 0.0)
        if not lv:
            continue
        d = DAYS.get(a)
        if d is None:
            return None
        h += lv * float(d) / 365.0
    return h


def model_animal_members() -> Dict[str, Tuple[str, ...]]:
    """The model's animals and their CAPRI activities (codes/model_activities.csv; OANI, an index, has no days)."""
    from capri_mod.projection.captrd_import import model_animal_members as _m
    return _m()


def animal_days(year: int, inputs=None) -> Dict[str, Dict[str, float]]:
    """{region: {CAPRI activity: days}} of `year` (supply/animal_days_<year>.csv in the year's folder), read once per
    inputs object."""
    from capri_mod.data import inputs as _I
    inp = inputs if inputs is not None else _I.current()

    def load(i):
        df = i.csv(_I.sim_name(DAYS_FILE, int(year)), "supply")
        out: Dict[str, Dict[str, float]] = {}
        for r, a, d in zip(df["region"], df["activity"], df["days"]):
            out.setdefault(str(r), {})[str(a)] = float(d)
        return out

    return inp.cached(f"animal_days_{int(year)}", load)


def herd_report(region: str, activities: Mapping[str, float], member_levels: Optional[Mapping[tuple, float]],
                days: Mapping[str, float], members: Optional[Mapping[str, Tuple[str, ...]]] = None
                ) -> Tuple[Dict[str, float], Dict[str, float]]:
    """The region's herds at a solution: ({model animal: HERD}, {CAPRI activity of a cattle member: HERD}), 1000 heads
    in stall places (CAPRI's poultry unit for HENS and POUF, as their levels).

    An animal of one CAPRI activity: its level x its days / 365. An animal of several (the cattle: DCOW, BULF, HFRS,
    CALV): the sum over its activities of their levels at the solution (member_levels {(animal, activity): level},
    the members form) x their days / 365; without the members' levels, its level x the days where its activities' days
    are all equal (DCOL and DCOH: 365), else not reported (the split is not known; no stand-in). An activity with a level
    and no days: not reported, with a warning (the input holds every regional unit's activity with a level in CAPRI's
    data, tools/build/build_animal_days.py)."""
    members = members if members is not None else model_animal_members()
    ml = dict(member_levels or {})
    herd: Dict[str, float] = {}
    member_herd: Dict[str, float] = {}
    missing = []
    for a, acts in members.items():
        if a not in activities:
            continue
        L = float(activities[a] or 0.0)
        own = {m: float(x) for (a_, m), x in ml.items() if a_ == a}
        if len(acts) == 1:
            h = DATA_HERD({acts[0]: L}, days, acts)
        elif own:
            h = DATA_HERD(own, days, acts)
            if h is not None:
                member_herd.update({m: DATA_HERD(own, days, (m,)) for m in acts if m in own})
        else:
            ds = {float(days[m]) for m in acts if m in days}
            h = L * ds.pop() / 365.0 if len(ds) == 1 else (0.0 if not L else None)
            if h is None and ds:
                continue                              # the members' days differ and their split is not known
        if h is None:
            missing.append(a)
            continue
        herd[a] = h
    if missing:
        _log.warning("%s: no CAPRI days for %s with a level; their herd is not reported", region, ", ".join(missing))
    return herd, member_herd
