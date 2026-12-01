"""CAPRI's increased legume share in temporary grassland (LegSh, target BioFix) as envind/leg_share.gms sets it up
(CAPRI star 3.0; run by capmod.gms l. 1107 with %ghgTechLegSh% on, as in CAPRI's Green Deal runs,
pol_input/greendeal/refpol_endotech_all_sup.gms l. 148): the share v of other arable fodder (OFAR) whose temporary
grassland part, the share 1 - FLEG that is not fodder legumes, has its legume share raised; its biological N fixation
x (1 + othImpact(BioFix) x v) in NUTNED_ (supply/supply_model.gms l. 1111-1112), e_BIOFIX (l. 1456-1457), the
fixation's N2O (GWPN2OFIX_, l. 3761) and its leaching's (l. 3890); its cost per ha of OFAR (GHG_Mit_Cost_, l. 5058-5059).

Used by tools/build/build_legsh_option.py. The cost function per ha of OFAR and per share v,

    (costParLin + pmpParLin) v + 0.5 pmpParSqr v^2,

with CAPRI's miti_data_jul15 parameters of the member state (IniShare 0, MaxShare 1, pmpParLin = Subs0 - costParLin,
pmpParSqr = Subs1 - Subs0), inflated to the simulation year by envind/ghgMiti.gms l. 155-158 and scaled here to the
temporary grassland part (l. 40-42), is GHG_Mit_Cost_ on OFAR's level: equations/supply_model/mitigation.py
GHG_Mit_Cost_legSh. leg_share.gms then adds p_fertCostGains, the value of the N need it removes at the member state's
mineral N price (l. 53-73), to pmpParLin; the model calibrates the linear term with its own value of N instead (DEP-30's
rule, the project lead's decision of 31 October 2026: equations/ghgmiti.py pmpParlin_fertTech_DEP30), so p_fertCostGains
is not ported. The soil carbon of l. 80-83 (othImpact CO2SEQ) is othImpact_CO2SEQ_LegSh, read by the carbon balance
(capri_mod/environmental/carbon_balance.py; since 28 November 2026, KNOWN_ISSUES K189).
"""
from __future__ import annotations

from capri_mod.units import M_C, M_CO2


def othImpact_BioFix_LegSh_full(nfixRate_gras_MS, FLEG_LEVL_BAS, BioFix_FLEG):
    r"""p_ghgMiti(RS, OFAR, LegSh, othImpact, bioFix) before its normalisation: OFAR's fixation rate with the temporary
    grassland's rate raised to at least 0.2 x 0.75 (a legume share of 20% at the legumes' rate) (l. 31-36).

    CAPRI's GAMS (envind/leg_share.gms l. 33-36):

      p_ghgMiti(RS,"OFAR","LegSh","othImpact","bioFix") $ ( sum(map_rr(ms,rs),MitiTech_map(MS,"OFAR","LegSh","bioFix"))
                                                          $ sum(map_rr(ms,rs),p_nfixRate_gras(ms)) )
         =  sum(map_rr(ms,rs),max(0.2*0.75,p_nfixRate_gras(MS))  * (1.-DATA(RS,"FLEG","LEVL","BAS"))
                            + p_nitrFact("RALL","FLEG","BioFix") * (   DATA(RS,"FLEG","LEVL","BAS")));

    In this project's notation, g(m) the member state's grassland rate (p_nfixRate_gras, fert/fertpar.gms l. 265-295),
    s(r) the fodder legume share of OFAR (DATA(r, FLEG, LEVL, BAS)), f(FLEG) the legumes' rate (fertpar.gms l. 235):

        F(r) = max(0.15, g(m)) (1 - s(r)) + f(FLEG) s(r)

    Departures from CAPRI: none."""
    s = float(FLEG_LEVL_BAS)
    return max(0.2 * 0.75, float(nfixRate_gras_MS)) * (1.0 - s) + float(BioFix_FLEG) * s


def LegSh_costPar(costPar_MS, FLEG_LEVL_BAS):
    r"""p_ghgMiti(RS, OFAR, LegSh, bioFix, mitiCostfPars) of a region: the member state's parameter on the temporary
    grassland part of OFAR (l. 38-42).

    CAPRI's GAMS (envind/leg_share.gms l. 40-42):

        p_ghgMiti(RS,"OFAR","LegSh","bioFix",mitiCostfPars) $ sum(map_rr(ms,rs),MitiTech_map(MS,"OFAR","LegSh","bioFix"))
         = sum(map_rr(ms,rs),p_ghgMiti(MS,"OFAR","LegSh","bioFix",mitiCostfPars) * (1.-DATA(RS,"FLEG","LEVL","BAS")))
        ;

    mitiCostfPars: revenue, costParSqr, costParLin, pmpParLin, pmpParSqr, subs0, subs1 (sets.gms l. 9485; the member
    state's values already inflated to the simulation year, envind/ghgMiti.gms l. 155-158, which runs before this file:
    capmod.gms l. 779, 1107). In this project's notation: par(r) = par(m) (1 - s(r)). Departures from CAPRI: none."""
    return float(costPar_MS) * (1.0 - float(FLEG_LEVL_BAS))


def othImpact_BioFix_LegSh(full, p_nitrFact_MS_OFAR_BioFix):
    r"""p_ghgMiti(RS, OFAR, LegSh, othImpact, BioFix): the relative change of OFAR's fixation at v = 1 (l. 44-47).

    CAPRI's GAMS (envind/leg_share.gms l. 45-47):

        p_ghgMiti(RS,"OFAR","LegSh","othImpact","BioFix") $ ( sum(map_rr(ms,rs),MitiTech_map(MS,"OFAR","LegSh","bioFix"))
                                                            $ sum(map_rr(ms,rs),p_nitrFact(MS,"OFAR","BioFix")))
         =   p_ghgMiti(RS,"OFAR","LegSh","othImpact","BioFix") / sum(map_rr(ms,rs),p_nitrFact(MS,"OFAR","BioFix")) - 1;

    In this project's notation, BF(m) = p_nitrFact(m, OFAR, BioFix) = g(m) (1 - s(m)) + f(FLEG) s(m) (fertpar.gms
    l. 300-301; equations/fertpar.py p_nitrFact_BioFix): othImpact(r) = F(r) / BF(m) - 1 (0 where BF(m) = 0, the $
    condition). It is 0 where g(m) >= 0.15. NUTNED_, e_BIOFIX and the fixation's N2O take the member state's value
    (sum over R_RAGG(RUNR, MSACT)). Departures from CAPRI: none."""
    bf = float(p_nitrFact_MS_OFAR_BioFix)
    return float(full) / bf - 1.0 if bf else 0.0


def NUTNED_LegSh_needShare(DATA_OFAR_NITF, BioFix_OFAR, othImpact_BioFix, multFact_NITF, addFact_NITF):
    r"""The share of other arable fodder's N need in NUTNED_ that the legume share removes at v = 1: the LegSh term of
    NUTNED_'s need (supply/supply_model.gms l. 1095-1137) over OFAR's need at v = 0.

    CAPRI's GAMS, NUTNED_'s need per ha of a crop (supply/supply_model.gms l. 1100-1124; the whole equation is
    equations/supply_model/nutrients.py NUTNED_):

                * (%data%(RUNR,MCACT,FNUT,"Y")
                   ...
                   * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")
        $iftheni.fertn1 %ghgAbatement%==on
                   * sum(R_RAGG(RUNR,MSACT),1. + (  p_ghgMiti(MSACT,MCACT,"LegSh","othImpact","BioFix")
                                                  * v_Miti(RUNR,MCACT,"LegSh","BioFix")) $ SAMEAS(MCACT,"OFAR"))
        $endif.fertn1
                   )
                    * v_cropNutNeedMultFact(RUNR,FNUT,A)
                    + v_cropNutNeedAddFact(RUNR,FNUT))
                   * (p_nitrFact(RUNR,"ALL","DEFR") $ SAMEAS(FNUT,"NITF") + 1 $ (NOT SAMEAS(FNUT,"NITF")))
                   ...

    In this project's notation, D = DATA(r, OFAR, NITF, Y), b = p_nitrFact(r, OFAR, BioFix), o = othImpact (the member
    state's), k = v_cropNutNeedMultFact(r, NITF, A), a = v_cropNutNeedAddFact(r, NITF), and Q the factors common to the
    two parts (the soil factor DEFR, the technology's SQRT(1 + p_technFact(yield, A)) (1 + p_technFact(NITF, A))):

        need(v) = (D (1 - b (1 + o v)) k + a) Q = need(0) (1 - share v),   share = D b o k / (D (1 - b) k + a)

    The same share holds for each technology (CAPRI's k is the same for T, T1 and T2 in sim_ini_21730), so the term is
    the share times OFAR's need columns, the technology mix column's included. At other yields fertned.gms moves D
    alone: the model's need of OFAR moves as (1 - s) r + s, s the additive part's share (NUTNED_needYieldFactor,
    capri_mod/supply/fertilisation.py), and the term takes the columns' part that follows D, r / ((1 - s) r + s) of
    them (the groups' need_yf; capri_regional_nlp's NUTNED_), so it is D(y) b o k Q v as CAPRI's. Until 23 November
    2026 the whole need of OFAR moved as one (register DEP-10 item 1b). Departures from CAPRI: none."""
    D, b, o, k, a = (float(DATA_OFAR_NITF), float(BioFix_OFAR), float(othImpact_BioFix), float(multFact_NITF),
                     float(addFact_NITF))
    den = D * (1.0 - b) * k + a
    return D * b * o * k / den if den > 0 else 0.0


def othImpact_CO2SEQ_LegSh(FLEG_LEVL_BAS, nfixRate_gras_MS, CALYEA_SIM, CALYEA_BAS):
    r"""p_ghgMiti(RU, OFAR, LegSh, othImpact, CO2SEQ): the soil carbon of a higher legume share in temporary grassland
    (t CO2 per ha of OFAR at the option's full share), 0.4 t C per ha and year (Animal Change D 7.3, CAPRI's comment
    l. 75-78) for the share of OFAR that is temporary grassland, scaled down where the grassland's fixation rate is
    already above 0.05; the carbon balance's legume term (reports/calc_cbalance.gms l. 766-768; capri_mod/environmental/
    carbon_balance.py), where the member state has the option.

    CAPRI's GAMS (envind/leg_share.gms l. 80-83):

        p_ghgMiti(RU,"OFAR","LegSh","othImpact","CO2SEQ")  $ sum(map_rr(ms,ru),MitiTech_map(MS,"OFAR","LegSh","bioFix"))
           = 0.4 * 20 / Max(20,CALYEA("20%SIM%")-CALYEA("BAS")) * sum(map_rr(ms,ru),(1.-DATA(RU,"FLEG","LEVL","BAS"))
           * (max(0.75 * 0.2,p_nfixRate_gras(MS)) - p_nfixRate_gras(MS))
           / (max(0.75 * 0.2,p_nfixRate_gras(MS)) - 0.05)) * 44/12;

    In this project's notation: 0.4 x 20 / max(20, sim - BAS) x (1 - s) (max(0.15, g) - g) / (max(0.15, g) - 0.05)
    x 44/12, s the fodder legume share of OFAR at BAS, g the member state's grassland fixation rate. Departures from
    CAPRI: none."""
    g = float(nfixRate_gras_MS)
    m = max(0.75 * 0.2, g)
    return 0.4 * 20.0 / max(20.0, float(CALYEA_SIM) - float(CALYEA_BAS)) * (1.0 - float(FLEG_LEVL_BAS)) \
        * (m - g) / (m - 0.05) * M_CO2 / M_C


def p_fertCostGains(DATA_OFAR_NITF, BioFix_OFAR, othImpact_BioFix, multFact_NITF, DEFR, GasRunTot_NETF, UVAG_NITF,
                    technFact_Yield_T=0.0, technFact_NITF_T=0.0):
    r"""CAPRI's gain from the mineral N the legume share saves at its maximum implementation, per ha of other arable
    fodder (EUR/ha, the money of UVAG_NITF): the N need it removes, at the member state's unit value of mineral N, added
    to the option's linear calibration term (pmpParLin, l. 73), so that its first-order condition at the initial
    share 0 values the saving at that notional price.

    CAPRI's GAMS (envind/leg_share.gms l. 53-73):

        p_fertCostGains(RU) $ (1.-p_emiLoss(RU,"NETF","N","GasRunTot")) =
        * N requirement (like in NUTNED_ LHS in supplu_model.gms): Difference between standard version and
        * version with maximum implementation of mitigation measure (increased legume share in temporary grassland)
           ((DATA(RU,"OFAR","NITF",%1)* (p_nitrFact(RU,"OFAR","BioFix") * (sum(R_RAGG(RU,MS),1. + p_ghgMiti(MS,"OFAR","LegSh","othImpact","BioFix")) - 1))
                * v_cropNutNeedMultFact.l(RU,"NITF","T"))* p_nitrFact(RU,"ALL","DEFR")
        *
        *      --- increasing fertilizing needs as a function of the yield
        *
                   * SQRT([1.+p_technFact(RU,"OFAR","Yield","T")] $ DATA(RU,"OFAR","NITF",%1))
        *
        *      --- factor describing the changes in removal of nutrients
        *          resulting from yield difference stored in TECHF
        *
                  *(p_technFact(RU,"OFAR","NITF","T")+1.))
        *      --- account for emissions
                  / (1.-p_emiLoss(RU,"NETF","N","GasRunTot"))
        * times fertilizer cost
                  * sum(R_RAGG(RU,MS),data(ms,"UVAG","NITF","Y") * 0.001)
        ;

        p_ghgMiti(RU,"OFAR","LegSh","BioFix","pmpParLin") = p_ghgMiti(RU,"OFAR","LegSh","BioFix","pmpParLin") + p_fertCostGains(RU);

    In this project's notation, D = DATA(r, OFAR, NITF, Y) (kg N/ha), b = p_nitrFact(r, OFAR, BioFix), o the member
    state's othImpact BioFix (sum(R_RAGG(RU, MS), 1 + o) - 1 = o), k = v_cropNutNeedMultFact(r, NITF, T), the soil
    factor DEFR = p_nitrFact(r, ALL, DEFR), G = p_emiLoss(r, NETF, N, GasRunTot), p = DATA(ms, UVAG, NITF, Y) (EUR/t),
    tY and tN the p_technFact of OFAR's Yield and NITF at T:

        gain = D b o k DEFR SQRT(1 + tY) (1 + tN) / (1 - G) x p x 0.001

    p_technFact of the average technology T is 0 in CAPRI's sim_ini_21730 (only T1 and T2 carry values), so the two
    technology factors are 1. 0 where 1 - G is 0 (CAPRI's $). Departures from CAPRI: none (checked against CAPRI's
    2030 reference, tools/build/build_legsh_option.py)."""
    q = 1.0 - float(GasRunTot_NETF)
    if q == 0.0:
        return 0.0
    D = float(DATA_OFAR_NITF)
    tf_y = float(technFact_Yield_T) if D else 0.0
    return (D * float(BioFix_OFAR) * float(othImpact_BioFix) * float(multFact_NITF) * float(DEFR)
            * (1.0 + tf_y) ** 0.5 * (float(technFact_NITF_T) + 1.0) / q * float(UVAG_NITF) * 0.001)
