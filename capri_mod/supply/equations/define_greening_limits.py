r"""CAPRI's greening limits (policy/define_greening_limits.gms, star 3.0): the permanent grassland's, and the land
types' levels the ecological set-aside sets.

capri_mod/supply/policy.py (PolicyBlock._cap_rules_spec) calls the first; tools/build/build_buffer_strip_options.py the
second (DATA(RU, ARAB, LEVL, Y), read by envind/bufferStrips.gms l. 1922).
"""
from __future__ import annotations


def p_DPGreeningLimits_permGras(LEVL):
    r"""p_DPGreeningLimits(RU, "permGras"): the permanent grassland limit, the base levels of GRAI and GRAE (the
    caller's sequence over the grassland columns).

    CAPRI's GAMS (policy/define_greening_limits.gms l. 139-140):

        p_DPGreeningLimits(RU,"permGras") $ activeGreeningMeasures("permGras")
          = (DATA(RU,"GRAi","LEVL","Y") + DATA(RU,"GRAE","LEVL","Y"));

    Departures from CAPRI: none (the rule counts the idled histosol grassland too, GRSACT, the caller's row)."""
    return float(sum(LEVL))


def DATA_landTypesSlak_LEVL(LEVL, landTypes_to_pact):
    r"""DATA(RU, landTypesSlak, "LEVL", "BAS" | "Y") with the ecological set-aside active: a land type's level, the sum
    of the levels of its activities (ARAB: CAPRI's arbAct among the model's activities, supply/def_supply_model_par.gms
    l. 106). LEVL {activity: 1000 ha}; landTypes_to_pact: the land type's activities. Without the ecological set-aside
    CAPRI leaves DATA(RU, ARAB, LEVL, Y) unset (sim_ini_21730 holds no ARAB record).

    CAPRI's GAMS (policy/define_greening_limits.gms l. 101-105):

        if(activeGreeningMeasures("ecoSetAside"),

           DATA(RU,landTypesSlak,"LEVL","BAS") = sum(landTypes_to_pact(landTypesSlak,mPact), DATA(RU,mpact,"LEVL","BAS"));
           DATA(RU,landTypesSlak,"LEVL","Y")   = sum(landTypes_to_pact(landTypesSlak,mPact), DATA(RU,mpact,"LEVL","Y"));

    Departures from CAPRI: none."""
    return float(sum(float(LEVL.get(a, 0.0) or 0.0) for a in landTypes_to_pact))
