r"""CAPRI's bounds of the supply models (supply/set_supply_bounds.gms, star 3.0) the model's accounts apply: the loss
shares of the nitrogen cascade between 0 and 1.

Used by capri_mod/environmental/phosphorus.py (PhosphorusBlock._p_runtot).
"""
from __future__ import annotations


def v_emiLoss_bounds(share):
    r"""v_emiLoss.lo / .up (RU, AACT, allmat, EMTYPE): a loss share of the nitrogen cascade held within [0, 1].

    CAPRI's GAMS (supply/set_supply_bounds.gms l. 240-243):

        $ifi %ghgAbatement%==on        v_emiLoss.lo(%REGIONS%,AACT,allmat,EMTYPE) = 0;
        $ifi %ghgAbatement%==on        v_emiLoss.lo(%REGIONS%,"NETF",allmat,EMTYPE) = 0;
        $ifi %ghgAbatement%==on        v_emiLoss.up(%REGIONS%,AACT,allmat,EMTYPE) = 1;
        $ifi %ghgAbatement%==on        v_emiLoss.up(%REGIONS%,"NETF",allmat,EMTYPE) = 1;

    In this project's notation: s' = min(max(s, 0), 1). Departures from CAPRI: CAPRI bounds the variables of its NLP; the
    accounts clip the cascade's shares evaluated at the solution (the same values where the bounds bind)."""
    return min(max(float(share), 0.0), 1.0)


def v_actLevl_up_FALL(share, n_technologies, UAAR):
    r"""v_actLevl.up(REGIONS, "FALL", A) under the landscape floor: half of the region's UAA (share:
    FALL_FLOOR_UP_SHARE), per technology (the model's activity the sum of its technologies, n_technologies).

    CAPRI's GAMS (supply/set_supply_bounds.gms l. 160):

                v_actLevl.up(%REGIONS%,"FALL",A) $ (DATA(%REGIONS%,"FALL","FLOOR","Y") $ v_actLevl.L(%REGIONS%,"uaar","T")) = .5*v_actLevl.L(%REGIONS%,"uaar","T");

    Departures from CAPRI: UAAR the baseline's, as the floor's (greendeal/landscape.py p_baselineDataout_UAAR; the
    caller's), where CAPRI takes the current level of the solve, v_actLevl.L(uaar); the region's land data (the four
    land types of land_availability.csv) until 5 December 2026 (KNOWN_ISSUES K258)."""
    return share * n_technologies * UAAR


def v_actLevl_bounds_cattle(DATA_LEVL_Y, p_technFact=1.0):
    r"""v_actLevl.lo / .up (REGIONS, EACT, A) of one CAPRI cattle activity (the members' herd variables of the regional
    NLP, supply.cattle_member_bounds "capri"): (lo, up) in CAPRI's level units (1000 head), from its level at the run's
    calibration point DATA(LEVL, "Y"); an activity without a level is held at 0 (CAPRI keeps it out of its model).

    CAPRI's GAMS (supply/set_supply_bounds.gms l. 27-38):

        v_actLevl.LO(%REGIONS%,EACT,A) $ ((p_technFact(%REGIONS%,EACT,"LEVL",A)*DATA(%REGIONS%,EACT,"LEVL","Y")) GT 1.E-8)
                             = MAX(DATA(%REGIONS%,EACT,"LEVL","Y") * p_technFact(%REGIONS%,EACT,"LEVL",A)*0.1,1.E-8);
        v_actLevl.UP(%REGIONS%,EACT,A) $ ((p_technFact(%REGIONS%,EACT,"LEVL",A)*DATA(%REGIONS%,EACT,"LEVL","Y")) GT 1.E-8)
                             = MAX(DATA(%REGIONS%,EACT,"LEVL","Y") * p_technFact(%REGIONS%,EACT,"LEVL",A) *  10.,
                                   DATA(%REGIONS%,EACT,"LEVL","Y") * p_technFact(%REGIONS%,EACT,"LEVL",A) + 100.0);
        v_actLevl.L(%REGIONS%,EACT,A)      $ (NOT p_technFact(%REGIONS%,EACT,"LEVL",A)) = 0;

    In this project's notation, L = DATA(LEVL, Y) x p_technFact: lo = max(0.1 L, 1e-8), up = max(10 L, L + 100) where
    L > 1e-8, else lo = up = 0. Departures from CAPRI: one technology per cattle activity (p_technFact 1; CAPRI's
    cattle activities have one technology T in its 2030 data)."""
    L = float(DATA_LEVL_Y) * float(p_technFact)
    if not L > 1e-8:
        return 0.0, 0.0
    return max(0.1 * L, 1e-8), max(10.0 * L, L + 100.0)
