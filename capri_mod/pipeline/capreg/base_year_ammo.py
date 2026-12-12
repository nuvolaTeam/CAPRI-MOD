"""CAPREG's base-year N losses (envind/ammo.gms, capri_mod/environmental/equations/ammo.py) for one member state's run:
the two calls of the file the base-year task makes (plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md, section 2, R4).

CAPREG's base-year task (%TIMESERIES% off) skips the time series part (capreg.gms l. 457 jumps to l. 1644), so the
file runs first in capreg/load_restart_point.gms l. 93 (capreg.gms l. 1656), on the time series task's DATA it has
just loaded, and then at capreg.gms l. 2076 after the feed distribution, on the base year's DATA. CAPRI does not reset
p_Nemidat and p_emiLoss in between, so the second call starts from what the first left: the high and low yield
activities' factors that the first copied from their data activity (ammo.gms l. 1145) stay where the second does not
write them again. In a member state that is one regional unit this changes the split activities' runoff (Denmark's
dairy cows: 0.0404 of the N excreted with the first call's factors, 0.0363 without; res_17's RUNANI holds the first).

The settings are CAPREG's (ammo.py's docstring): ScenYear 2000, %endoLeach% off, %storgrazInv% off, %ammoLitRev% on.
"""
from __future__ import annotations

from capri_mod.data.definitions import capri_pairs, capri_set
from capri_mod.environmental.equations import ammo as AM
from capri_mod.pipeline.capreg.miterra_inputs import read_miterra_inputs

#: CAPREG's MITERRA scenario year (envind/Miterra/scenario_settings.gms l. 90: %MODE% CAPREG) and %endoLeach%
#: (capreg/set_global_variables.gms l. 113)
CAPREG_SCEN_YEAR = 2000
CAPREG_ENDO_LEACH = False


def ammo_sets(MS: str, RU, RS) -> AM.Sets:
    """CAPRI's sets of a member state's call of envind/ammo.gms (capri_data/codes/capri). RU: its regional units;
    RS: its regions (the state, its NUTS 1 aggregates, its units)."""
    one = ("SRNUTS2", "AACT", "MDACT", "MACT", "DACT", "MAACT", "MPACT", "SplitActs", "POULTRY", "ani_Liq",
           "atGrazingExtra", "ManuType", "emmat", "emmat_N", "emmatN2O", "allmat", "EMTYPE", "EMIMAN", "ScenAppl")
    two = ("atModelMantype", "ms_to_country", "pact_to_atModel", "manuType_to_atModel", "atModel_to_PACT",
           "DACT_TO_PACT", "MAP_RR", "rs_to_reg", "RU_MS")
    return AM.Sets(MS=MS, RU=tuple(RU), RS=tuple(RS), **{s: tuple(capri_set(s)) for s in one},
                   **{s: tuple(capri_pairs(s)) for s in two})


def levels(DATA: dict, regions, DACT, DACT_TO_PACT, MACT) -> dict:
    r"""{(region, activity): level} of a DATA {(region, column, row): value} at "Y" as envind/ammo.gms reads its
    conditions, after its l. 645 sums the split activities into their data activity.

    CAPRI's GAMS (envind/ammo.gms l. 645):

        %DATA%(RS,DACT,"LEVL",%lY%) = sum(DACT_TO_PACT(DACT,MACT), %DATA%(RS,MACT,"LEVL",%lY%));

    DATA is not changed. Departures from CAPRI: none."""
    out = {(r, c): v for (r, c, w), v in DATA.items() if w == "LEVL" and v and r in set(regions)}
    mact = set(MACT)
    for r in regions:
        for d in DACT:
            out.pop((r, d), None)
            v = sum(out.get((r, a), 0.0) for agg, a in DACT_TO_PACT if agg == d and a in mact)
            if v:
                out[(r, d)] = v
    return out


def base_year_ammo(MS: str, RU, RS, LEVL_restart: dict, LEVL_base_year: dict, M: dict | None = None) -> tuple:
    """The base year's (p_Nemidat, p_emiLoss, p_nitrBalance) of a member state: envind/ammo.gms run on the time series
    task's levels (capreg/load_restart_point.gms l. 93), then on the base year's (capreg.gms l. 2076), the second call
    starting from the first's parameters. LEVL_*: levels() of the two DATA at "Y". M: read_miterra_inputs() (read when
    not given)."""
    M = M or read_miterra_inputs()
    S = ammo_sets(MS, RU, RS)
    first = AM.ammo_call(M, S, LEVL_restart, CAPREG_SCEN_YEAR, endoLeach=CAPREG_ENDO_LEACH)
    return AM.ammo_call(M, S, LEVL_base_year, CAPREG_SCEN_YEAR, endoLeach=CAPREG_ENDO_LEACH, p_Nemidat=first[0],
                        p_emiLoss=first[1], p_nitrBalance_=first[2])
