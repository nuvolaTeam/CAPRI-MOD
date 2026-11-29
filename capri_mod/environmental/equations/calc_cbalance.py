r"""CAPRI's carbon balance (reports/calc_cbalance.gms, star 3.0, approach B: %CarbSeqApp% = B, l. 23) and the soil
carbon sequestration it allocates to the crops, CO2SEQ, with the land use accounts' remaining cropland and grassland
(CRPCRP, GRSGRS CO2SOI).

CAPRI runs the file three times: in CAPREG at the base year (capreg.gms l. 2317, %carbstep% = capreg), in CAPMOD's
set-up of the mitigation options with %ghgAbatement% on (capmod.gms l. 1122-1123, %carbstep% = 1: the options' effect
on the sequestration, p_ghgMiti(..., "othImpact", "CO2SEQ")) and in the reports at the solution (reports/sol_simy.gms
l. 2682-2684, %carbstep% = 2: the balance at the solution, against CAPREG's base, and CO2SEQ per crop). Approach B
takes the sequestration from the century model (Lugato et al., CAPRI's comment l. 518-520): a linear function of the
change in the carbon input from residues and manure against the base year, CAPRI's p_cSeqSlope per region, divided
by max(20, simulation year - base year); the RothC files of approach A (l. 142-206) are not read.

Here the statements the sequestration needs, one function each (the region's %2, the year %1): the products' and
feeds' carbon contents (l. 31-75), the respiration per MJ of net energy (l. 84-121), the dry matter and energy
contents (l. 123-130), CAPREG's base (l. 228-234), the animals' carbon excretion (l. 268-301), manure management's
carbon (l. 324-346), the grazing and applied inputs (l. 349-375), the residues (l. 414-424), the options' effects
(l. 665, 684) and CO2SEQ (l. 697-776). Not ported (reports the sequestration does not use): CH4ENT, CO2ANI, ANIINT,
ANIYAI, ANIYAO, ANIRET, EXPPRD, INPLIM, CO2UREA, RUNSOI, CH4RIC, CO2HIS, CH4HIS, EROSOI, CRBSEQ, CO2SOR (l. 247-266,
303-321, 377-411, 427-505, 507-596) and the member states' sums (l. 598).

Units as CAPRI's: per head and per ha in kg (feed in kg of fresh matter, young animals per 1000 head); the region's
items in 1000 t of carbon (levels in 1000 head or ha x kg x 0.001); CO2SEQ in kg CO2 per ha (negative: sequestered),
GROF's in 1000 t CO2; the options' othImpact in t CO2 per ha. Labels upper case.

Departures from CAPRI: none in the statements; where this port differs from CAPRI's run (the model's animals and their
rations, the feeds' member-state shares) is said where the inputs are built (capri_mod/environmental/carbon_balance.py).
"""
from __future__ import annotations

from typing import Dict, Iterable, Mapping, Optional, Tuple

from capri_mod.units import M_C, M_CO2

#: CAPRI's sets (reports/def_cbalance.gms l. 98-102)
CPFA1 = ("NDF", "CP", "NSC", "ASH", "EE")
CPFA2 = ("CRPR", "CARBH", "FAT", "ASH1")
CPFADIGSET = ("NDF", "CP", "ASH", "EE")


def p_shareCPFA(p_shareCPFA1: Mapping[Tuple[str, str], float], digestpar: Mapping[str, Mapping[str, float]],
                Map_prd: Iterable[Tuple[str, str]], rows: Iterable[str]) -> Dict[str, Dict[str, float]]:
    r"""p_shareCPFA(ROWS, *): the products' composition, the shares of NDF, crude protein, the non-structural
    carbohydrates, ash and ether extract (CPFA1, from the digestibility table) and of crude protein, carbohydrates, fat
    and ash (CPFA2, def_cbalance.gms's table), each set summing to 1, with the default products' where a product has
    none; water in percent.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 29-52):

        * defines shares of carbon hydrates fat and proteins in other products
        * overtake from temporary parameter
        p_shareCPFA(ROWS,CPFA2) = p_shareCPFA1(ROWS,CPFA2);
        p_shareCPFA(ROWS,"water") = p_shareCPFA1(ROWS,"water");
        * takes numbers for crude protein, NDF, fat and ash fom p_digestPar
        p_shareCPFA(ROWS,CPFAdigset) = p_digestPar("EU","DCOL",ROWS,CPFAdigset);
        p_shareCPFA("GRAS",CPFAdigset) = p_digestPar("EU","DCOL","GRPS",CPFAdigset);
        *  nsc is the structural (non digestible) part of carbon hydrates
        p_shareCPFA(ROWS,"NSC") $ sum(CPFAdigset,p_digestPar("EU","DCOL",ROWS,CPFAdigset))
                       = max(0,100 - p_digestPar("EU","DCOL",ROWS,"NDF") - p_digestPar("EU","DCOL",ROWS,"CP") - p_digestPar("EU","DCOL",ROWS,"EE") - p_digestPar("EU","DCOL",ROWS,"ASH"));
        * makes sure that the sum is 100%
        p_shareCPFA(ROWS,CPFA1) $ sum(CPFA1_1,p_shareCPFA(ROWS,CPFA1_1))
                       = p_shareCPFA(ROWS,CPFA1) / sum(CPFA1_1,p_shareCPFA(ROWS,CPFA1_1));
        * map default products
        p_shareCPFA(ROWS,CPFA1) $ (not sum(CPFA1_1,p_shareCPFA(ROWS,CPFA1_1)))
                       = sum(Map_prd(ROWS1,ROWS),p_shareCPFA(ROWS1,CPFA1));

        * makes sure that the sum is 100%
        p_shareCPFA(ROWS,CPFA2) $ sum(CPFA2_1,p_shareCPFA(ROWS,CPFA2_1))
                       = p_shareCPFA(ROWS,CPFA2) / sum(CPFA2_1,p_shareCPFA(ROWS,CPFA2_1));

        * map default products
        p_shareCPFA(ROWS,CPFA2) $ (not sum(CPFA2_1,p_shareCPFA(ROWS,CPFA2_1)))
                       = sum(Map_prd(ROWS1,ROWS),p_shareCPFA(ROWS1,CPFA2));

    In this project's notation: digestpar is p_digestPar("EU", "DCOL", row, item) (percent of dry matter; GRAS takes
    GRPS's), p_shareCPFA1 {(row, item)} percent. Each statement runs over all rows from the values the previous
    statement left (GAMS's parallel assignment); Map_prd {(default, row)}. Departures from CAPRI: none."""
    rows = sorted({r.upper() for r in rows} | {r for r, _ in p_shareCPFA1} | set(digestpar))
    s: Dict[str, Dict[str, float]] = {r: {} for r in rows}
    for (r, k), v in p_shareCPFA1.items():                                     # l. 31-32
        if k in CPFA2 or k == "WATER":
            s.setdefault(r, {})[k] = float(v)
    dig = {r: dict(v) for r, v in digestpar.items()}
    for r in rows:                                                             # l. 34-35
        src = dig.get("GRPS", {}) if r == "GRAS" else dig.get(r, {})
        for k in CPFADIGSET:
            if src.get(k):
                s[r][k] = float(src[k])
            else:
                s[r].pop(k, None)
    for r in rows:                                                             # l. 37-38
        d = dig.get(r, {})
        if any(d.get(k) for k in CPFADIGSET):
            s[r]["NSC"] = max(0.0, 100.0 - d.get("NDF", 0.0) - d.get("CP", 0.0) - d.get("EE", 0.0) - d.get("ASH", 0.0))
    dflt: Dict[str, list] = {}
    for d0, r in Map_prd:
        dflt.setdefault(r.upper(), []).append(d0.upper())

    def norm_fill(items):
        for r in rows:                                                         # l. 40-41, 47-48
            t = sum(s[r].get(k, 0.0) for k in items)
            if t:
                for k in items:
                    if k in s[r]:
                        s[r][k] = s[r][k] / t
        old = {r: {k: s[r].get(k, 0.0) for k in items} for r in rows}
        for r in rows:                                                         # l. 43-44, 51-52
            if not sum(old[r].values()):
                for k in items:
                    v = sum(old.get(d, {}).get(k, 0.0) for d in dflt.get(r, []))
                    if v:
                        s[r][k] = v
    norm_fill(CPFA1)
    norm_fill(CPFA2)
    return {r: {k: v for k, v in d.items() if v} for r, d in s.items() if any(d.values())}


def p_carbonContProd(shareCPFA: Mapping[str, Mapping[str, float]], p_shareAmmAcids: Mapping[Tuple[str, str], float],
                     p_carbonContAA: Mapping[str, float], p_sharFAEE: Mapping[str, float],
                     p_shareFattyAcids: Mapping[Tuple[str, str], float],
                     p_carbonContFA: Mapping[str, float]) -> Dict[str, float]:
    r"""p_carbonContProd(ROWS): the products' carbon per unit of dry matter, from the fibre and non-structural
    carbohydrates (0.44), the crude protein's amino acids and the ether extract's fatty acids; where that is 0, from
    CPFA2's carbohydrates (0.44), fat (0.76) and crude protein (0.5).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 55-66):

        * calculate carbon content of products
        p_carbonContProd(ROWS) =    (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC")) * 0.44
                                  +  p_shareCPFA(ROWS,"CP") * sum(AmmAcids,p_shareAmmAcids(ROWS,AmmAcids) * p_carbonContAA(AmmAcids) / 100)
                                  +  p_shareCPFA(ROWS,"EE") * p_sharFAEE(ROWS) / 100 * sum(FatAcids,p_shareFattyAcids(ROWS,FatAcids) * p_carbonContFA(FatAcids) / 100)
        * remains open what happens with the part of EE which is not fattly acids???
        ;

        p_carbonContProd(ROWS) $ (not p_carbonContProd(ROWS)) =
                                     p_shareCPFA(ROWS,"carbh") * 0.44
                                  +  p_shareCPFA(ROWS,"fat")  * 0.76
                                  +  p_shareCPFA(ROWS,"crpr") * 0.5
        ;

    In this project's notation: shares of p_shareCPFA (fractions), the acids' shares in crude protein and fat
    (fractions after def_cbalance.gms l. 265-270, 308-309), their carbon contents and p_sharFAEE in percent. Departures
    from CAPRI: none."""
    aa, fa = {}, {}
    for (r, a), v in p_shareAmmAcids.items():
        aa[r] = aa.get(r, 0.0) + float(v) * float(p_carbonContAA.get(a, 0.0)) / 100.0
    for (r, a), v in p_shareFattyAcids.items():
        fa[r] = fa.get(r, 0.0) + float(v) * float(p_carbonContFA.get(a, 0.0)) / 100.0
    out = {}
    for r, s in shareCPFA.items():
        g = lambda k: float(s.get(k, 0.0))  # noqa: E731
        c = (g("NDF") + g("NSC")) * 0.44 + g("CP") * aa.get(r, 0.0) \
            + g("EE") * float(p_sharFAEE.get(r, 0.0)) / 100.0 * fa.get(r, 0.0)
        if not c:
            c = g("CARBH") * 0.44 + g("FAT") * 0.76 + g("CRPR") * 0.5
        if c:
            out[r] = c
    return out


def p_carbonContFeed(FEDM_MS: Mapping[str, float], carbonContProd: Mapping[str, float],
                     FEED_TO_O: Iterable[Tuple[str, str]]) -> Dict[str, float]:
    r"""p_carbonContFeed(%2, FEED): a feed bulk's carbon per unit of dry matter, its products' weighted by the member
    state's feed use (FEDM) at the year %1.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 68-71):

        p_carbonContFeed(%2,FEED) $ sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)),DATA(NUTS0,"FEDM",ROWS,%1))
                              =   sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)),DATA(NUTS0,"FEDM",ROWS,%1) * p_carbonContProd(ROWS))
                                  / sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)),DATA(NUTS0,"FEDM",ROWS,%1))
        ;

    In this project's notation: c_f = sum_{o in f} FEDM_o c_o / sum_{o in f} FEDM_o, FEDM_MS {product: 1000 t} of the
    region's member state (map_rr). Departures from CAPRI: none."""
    num, den = {}, {}
    for f, o in FEED_TO_O:
        q = float(FEDM_MS.get(o, 0.0))
        if q:
            num[f] = num.get(f, 0.0) + q * float(carbonContProd.get(o, 0.0))
            den[f] = den.get(f, 0.0) + q
    return {f: num[f] / den[f] for f in den if den[f]}


def p_carbonContProd_IOYANI(p_youngAnimWeight: Mapping[str, float], carbonContProd: Mapping[str, float],
                            shareCPFA: Mapping[str, Mapping[str, float]],
                            IYAniToProd: Iterable[Tuple[str, str]]) -> Dict[str, float]:
    r"""p_carbonContProd(IOYANI): a young animal's carbon (kg per head), its weight x its meat's carbon content x the
    meat's water share.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 74-75):

        * calculates carbon content of young animals
        p_carbonContProd(IOYANI) = sum(IYAniToProd(IOYANI,ROWS1), p_youngAnimWeight(IOYANI) * p_carbonContProd(ROWS1)* p_shareCPFA(ROWS1,"water") / 100);

    In this project's notation: c_y = sum_{m: IYAniToProd(y, m)} w_y c_m water_m / 100. The content is per unit of dry
    matter (p_carbonContProd) and CAPRI weights it with the water share, not the dry matter share (100 - water), as
    written (also for the meat retained, l. 256, 317); young animals without a meat (YCAM, ICAM) carry none. Departures
    from CAPRI: none."""
    out: Dict[str, float] = {}
    for y, m in IYAniToProd:
        w = float(p_youngAnimWeight.get(y, 0.0))
        out[y] = out.get(y, 0.0) + w * float(carbonContProd.get(m, 0.0)) \
            * float((shareCPFA.get(m) or {}).get("WATER", 0.0)) / 100.0
    return out


#: kg CO2 per MJ of heat from carbohydrates, protein and fat, and the default (calc_cbalance.gms l. 77-81, 119)
RESP_CARBH, RESP_CP, RESP_FAT, RESP_DEFAULT = 0.09414286, 0.08237500, 0.07060714, 0.09089655


def p_respFeedIntake(FEDM_MS: Mapping[str, float], shareCPFA: Mapping[str, Mapping[str, float]],
                     FEED_TO_O: Iterable[Tuple[str, str]], FEED: Iterable[str]) -> Dict[str, float]:
    r"""p_respFeedIntake(%2, FEED): the CO2 respired per MJ of net energy of a feed bulk (kg CO2 per MJ), its products'
    heat per CO2 by their fibre and carbohydrates, crude protein and fat, weighted by the member state's feed use;
    from CPFA2's shares where CPFA1's are missing; else 0.09089655.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 84-121):

        * respiration of CO2 per MJ net energy intake
        p_respFeedIntake(%2,FEED) $ sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                                      and (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC") + p_shareCPFA(ROWS,"CP") + p_shareCPFA(ROWS,"EE"))),DATA(NUTS0,"FEDM",ROWS,%1))
                                   =  sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                                      and (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC") + p_shareCPFA(ROWS,"CP") + p_shareCPFA(ROWS,"EE"))),
                                     DATA(NUTS0,"FEDM",ROWS,%1)
        * carbohydrates
                                     * [(p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC")) * 0.09414286
        * crude protein
                                     +  p_shareCPFA(ROWS,"CP")                              * 0.08237500
        * fat
                                     +  p_shareCPFA(ROWS,"EE")                              * 0.07060714]
        * corrected for the missing ash
                                     / (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC") + p_shareCPFA(ROWS,"CP") + p_shareCPFA(ROWS,"EE")))
                                     / sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                                      and (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC") + p_shareCPFA(ROWS,"CP") + p_shareCPFA(ROWS,"EE"))),DATA(NUTS0,"FEDM",ROWS,%1))
        ;

        p_respFeedIntake(%2,FEED) $ ((not p_respFeedIntake(%2,FEED)) and sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                                      and (p_shareCPFA(ROWS,"carbh") + p_shareCPFA(ROWS,"fat") + p_shareCPFA(ROWS,"crpr"))),DATA(NUTS0,"FEDM",ROWS,%1)))
                                   =  sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                                      and (p_shareCPFA(ROWS,"carbh") + p_shareCPFA(ROWS,"fat") + p_shareCPFA(ROWS,"crpr"))),
                                     DATA(NUTS0,"FEDM",ROWS,%1)
        * carbohydrates
                                     * [p_shareCPFA(ROWS,"carbh") * 0.09414286
        * crude protein
                                     +  p_shareCPFA(ROWS,"crpr")  * 0.08237500
        * fat
                                     +  p_shareCPFA(ROWS,"fat")   * 0.07060714]
        * corrected for the missing ash
                                     / (p_shareCPFA(ROWS,"carbh") + p_shareCPFA(ROWS,"fat") + p_shareCPFA(ROWS,"crpr")))
                                     / sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                                      and (p_shareCPFA(ROWS,"carbh") + p_shareCPFA(ROWS,"fat") + p_shareCPFA(ROWS,"crpr"))),DATA(NUTS0,"FEDM",ROWS,%1))
        ;

        * as default value we use a 21.75 kj per liter CO2 which leads to 0.09089655 kg CO2 per MJ (calculation equivalent like above)

        p_respFeedIntake(%2,FEED) $ ((not p_respFeedIntake(%2,FEED))) = 0.09089655;

    In this project's notation: r_f = sum_o FEDM_o [(NDF + NSC) 0.0941 + CP 0.0824 + EE 0.0706] / (NDF + NSC + CP +
    EE) / sum_o FEDM_o over the bulk's products o with feed use and those shares, then the same with CPFA2's (CARBH,
    CRPR, FAT) where 0. Departures from CAPRI: none."""
    by_f: Dict[str, list] = {}
    for f, o in FEED_TO_O:
        by_f.setdefault(f, []).append(o)
    out = {}
    for f in FEED:
        r = 0.0
        for k1, k2, k3 in ((("NDF", "NSC"), "CP", "EE"), (("CARBH",), "CRPR", "FAT")):
            num = den = 0.0
            for o in by_f.get(f, []):
                s, q = shareCPFA.get(o) or {}, float(FEDM_MS.get(o, 0.0))
                c = sum(float(s.get(k, 0.0)) for k in k1)
                tot = c + float(s.get(k2, 0.0)) + float(s.get(k3, 0.0))
                if q and tot:
                    num += q * (c * RESP_CARBH + float(s.get(k2, 0.0)) * RESP_CP
                                + float(s.get(k3, 0.0)) * RESP_FAT) / tot
                    den += q
            if den:
                r = num / den
                break
        out[f] = r if r else RESP_DEFAULT
    return out


def p_dryMatterContent(DRMA_region: Optional[float], DRMA_MS: Optional[float]) -> float:
    r"""p_dryMatterContent(%2, ROWS) (and p_energyContent, the same rule for ENNE): the region's value at "Y", else its
    member state's.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 123-130):

        * Assign DM content from DATA
        $if not defined p_DryMatterContent p_DryMatterContent(%2,ROWS) = DATA(%2,"DRMA",ROWS,"Y");
        p_DryMatterContent(%2,ROWS)  $ (NOT p_DryMatterContent(%2,ROWS)) = sum(MAP_RR(NUTS0,%2),DATA(NUTS0,"DRMA",ROWS,"Y"));

        * Assign energy content from DATA

        p_energyContent(%2,ROWS)  = DATA(%2,"ENNE",ROWS,"Y");
        p_energyContent(%2,ROWS)  $ (NOT p_energyContent(%2,ROWS)) = sum(MAP_RR(NUTS0,%2),DATA(NUTS0,"ENNE",ROWS,"Y"));

    Departures from CAPRI: none (p_DryMatterContent is not defined at compile time in the reports' call, so l. 124
    assigns)."""
    return float(DRMA_region) if DRMA_region else float(DRMA_MS or 0.0)


def p_carbSeqBas(DATACS_CARB: Mapping[str, float], UAAR_base: float, UAAR: float) -> Dict[str, float]:
    r"""p_carbSeqBas(%2, CBIL, "CARB"): CAPREG's base-year carbon balance (DATA2 of res_%BAS%<CC>.gdx at "Y", 1000 t
    C), scaled to the simulation's UAA (the sequestration counts the land that stays agricultural).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 228-234):

        p_carbSeqBas(%2,CBIL,"CARB") = DATACS(%2,CBIL,"CARB","Y");
        p_carbSeqBas(%2,MCACT,"LEVL") = DATACS(%2,MCACT,"LEVL","Y");
        p_carbSeqBas(%2,"UAAR","LEVL") = DATACS(%2,"UAAR","LEVL","Y");

        * since the uaar changes and we want only consider emissions for not changing land uses we have to normalize the carbon balance to the uaar

        p_carbSeqBas(%2,CBIL,"CARB") $ p_carbSeqBas(%2,"UAAR","LEVL") = p_carbSeqBas(%2,CBIL,"CARB") * DATA(%2,"UAAR","LEVL",%1) / p_carbSeqBas(%2,"UAAR","LEVL");

    In this project's notation: B_i = DATACS_i x UAAR / UAAR_base where UAAR_base. Departures from CAPRI: none (the
    crops' base levels, l. 229, are loaded and not used by approach B)."""
    k = float(UAAR) / float(UAAR_base) if UAAR_base else 1.0
    return {i: float(v) * k for i, v in DATACS_CARB.items()}


def DATA_MAACT_CARB(feed: Mapping[str, float], DM: Mapping[str, float], cFeed: Mapping[str, float],
                    iyani: Mapping[str, float], cYani: Mapping[str, float], ENNE: Mapping[str, float],
                    resp: Mapping[str, float]) -> float:
    r"""DATA(%2, MAACT, "CARB", %1): an animal's carbon excreted per head (kg C), the feed's carbon and the young
    animals bought, less the CO2 respired; CAPRI leaves the products' retention and the enteric methane out (commented
    out, as below).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 268-287):


        *       ---- C excretion by animals
        *
           DATA(%2,MAACT,"CARB",%1) =
        *       ---- feed intake
                                             sum(FEED, DATA(%2,MAACT,FEED,%1) * p_dryMatterContent(%2,FEED) * p_carbonContFeed(%2,FEED))
        *       ---- animal input
                                          +  sum(IYANI,DATA(%2,MAACT,IYANI,%1) / 1000 * p_carbonContProd(IYANI))

        *       ---- minus retention in animal products
        *                                  -  sum(MEATPR $ p_carcLive(MAACT,MEATPR), DATA(%2,MAACT,MEATPR,%1) * p_shareCPFA(MEATPR,"water") / 100 * p_carbonContProd(MEATPR) / p_carcLive(MAACT,MEATPR))
        *                                  -  sum(OYANI,DATA(%2,MAACT,OYANI,%1) / 1000 * p_carbonContProd(OYANI))
        *                                  -  sum(OANIPR, DATA(%2,MAACT,OANIPR,%1) / 1000 * p_carbonContProd(OANIPR)
        *                                     * [p_dryMatterContent(%2,OANIPR) $ p_dryMatterContent(%2,OANIPR) + (p_shareCPFA(OANIPR,"water") / 100) $ (not p_dryMatterContent(%2,OANIPR))])
        *       ---- minus emisssions from enteric fermentation
        *                                  -  DATA(%2,MAACT,"CH4ENT",%1) * 12/16
        *       ---- minus animal respiration
                                          -  sum(FEED $ DATA(%2,MAACT,FEED,%1),
                                             DATA(%2,MAACT,FEED,%1) * p_energyContent(%2,FEED) * p_respFeedIntake(%2,FEED)) * 12/44
        ;

    In this project's notation: CARB_a = sum_f q_af dm_f c_f + sum_y n_ay / 1000 c_y - sum_f q_af e_f r_f 12/44, q the
    feed per head (kg), n the young animals per head (per 1000 head), e the energy (MJ per kg), r the respiration (kg
    CO2 per MJ). Departures from CAPRI: none."""
    c = sum(float(q) * float(DM.get(f, 0.0)) * float(cFeed.get(f, 0.0)) for f, q in feed.items())
    c += sum(float(n) / 1000.0 * float(cYani.get(y, 0.0)) for y, n in iyani.items())
    c -= sum(float(q) * float(ENNE.get(f, 0.0)) * float(resp.get(f, 0.0)) for f, q in feed.items() if q) * M_C / M_CO2
    return c


def DATA_EXCRET_CARB(LEVL: Mapping[str, float], CARB: Mapping[str, float]) -> float:
    r"""DATA(%2, "EXCRET", "CARB", %1): the carbon excreted (1000 t C).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 289-290):

           DATA(%2,"EXCRET","CARB",%1)  =  sum(MAACT,DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"CARB",%1)) * 0.001;
        ;

    Departures from CAPRI: none."""
    return sum(float(L) * float(CARB.get(a, 0.0)) for a, L in LEVL.items()) * 0.001


def DATA_MTRADE_CARB(MTRADE_NITF: float, LEVL: Mapping[str, float], MANN: Mapping[str, float],
                     EXCRET: float) -> float:
    r"""DATA(%2, "MTRADE", "CARB", %1) (%ManureTradeReporting% on, as with CAPRI's manure trade): the carbon of the
    manure traded, the excreted carbon x the share of the manure N traded (net exports, 1000 t N) in the manure N.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 292-301):

        $iftheni  %ManureTradeReporting% == on

                        DATA(%2,"MTRADE","CARB",%1) $ SUM( (MAACT) $ DATA(%2,MAACT,"LEVL",%1),  DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"MANN",%1))
        * old check with Franz          =  sum(rall $ v_ManureNPKintraTrade.L(%2,rall), v_ManureNPKintraTrade.L(%2,rall) * p_NPKShareinManure(%2,"NITF"))
        *                               make it general that it works for both the old and the new manure trade
                                        =  DATA(%2,"MTRADE","NITF",%1)
                                        /  (SUM( (MAACT) $ DATA(%2,MAACT,"LEVL",%1),  DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"MANN",%1)) *0.001)
        *                               we take the share of traded nitrogen from manure to total produced nitrogen from manure and apply it to total carbon excreted
                                        * DATA(%2,"EXCRET","CARB",%1);
        $  endif

    In this project's notation: MTRADE_C = MTRADE_N / (sum_a L_a MANN_a 0.001) x EXCRET where the manure N is
    positive. Departures from CAPRI: none."""
    n = sum(float(L) * float(MANN.get(a, 0.0)) for a, L in LEVL.items() if L)
    return float(MTRADE_NITF) / (n * 0.001) * float(EXCRET) if n else 0.0


def DATA_CH4MAN_CARB(LEVL: Mapping[str, float], CH4MAN: Mapping[str, float]) -> float:
    r"""DATA(%2, "CH4MAN", "CARB", %1): the carbon of manure management's methane (1000 t C), CH4MAN per head (kg CH4;
    DATA's, else EMISCALC's: the caller's).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 324-328):

        *       ---- CH4, CO2 and other C emissions from manure management
        *
           DATA(%2,"CH4MAN","CARB",%1)    = SUM( MAACT $ DATA(%2,MAACT,"LEVL",%1),DATA(%2,MAACT,"LEVL",%1)
                                                     * (DATA(%2,MAACT,"CH4MAN",%1) + EMISCALC(%2,MAACT,"T","CH4MAN",%1) $ (not DATA(%2,MAACT,"CH4MAN",%1))))
                                                     * 12/16 * 0.001;

    Departures from CAPRI: none."""
    return sum(float(L) * float(CH4MAN.get(a, 0.0)) for a, L in LEVL.items() if L) * 12.0 / 16.0 * 0.001


def DATA_CO2MAN_CARB(CH4MAN_CARB: float) -> float:
    r"""DATA(%2, "CO2MAN", "CARB", %1): manure management's CO2 carbon, FarmAc's 37:63 to its methane carbon.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 333-335):

        *   taken from the FarmAc model, see email from Nick Hutchings 2/5/2016
        *   the formula is basically C_CO2MAN = C_CH4MAN * (1-0.63)/0.63 (0.63 is the proportion of the gaseous C that is emitted as CH4)
           DATA(%2,"CO2MAN","CARB",%1)    = DATA(%2,"CH4MAN","CARB",%1) * (1 - 0.63) / 0.63;

    Departures from CAPRI: none."""
    return float(CH4MAN_CARB) * (1.0 - 0.63) / 0.63


def DATA_RUNANI_CARB(LEVL: Mapping[str, float], CARB: Mapping[str, float], graz: Mapping[str, float],
                     typeShare: Mapping[Tuple[str, str], float], runoff: Mapping[Tuple[str, str], float],
                     ManuType: Iterable[str]) -> float:
    r"""DATA(%2, "RUNANI", "CARB", %1): the carbon run off from housing (1000 t C), N's runoff factors on the carbon
    excreted in the house.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 337-346):

        *  runoff from housing, we assume the same runoff factors as for nitrogen
           DATA(%2,"RUNANI","CARB",%1)    =
        *        ----  carbon excretion
                                             sum((map_rr(nuts0,%2),MAACT), DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"CARB",%1)
        *        ----  from animals not on pastures
                                            * (1 - p_Nemidat(nuts0,MAACT,"N","TypeShare","Graz"))
        *        ----  times the shares of manure management systems and te respective runoff factors
                                            * SUM(ManuType, p_Nemidat(nuts0,MAACT,"N","TypeShare",ManuType)
                                                    * p_Nemidat(%2,MAACT,"N","Runoff",ManuType))) * 0.001
        ;

    In this project's notation: sum_a L_a CARB_a (1 - g_a) sum_m s_am rho_am x 0.001, g the grazing share and s the
    manure types' shares of the member state, rho the region's runoff factors (p_Nemidat(%2, ...), no member-state
    fallback). Departures from CAPRI: none."""
    mt = tuple(ManuType)
    return sum(float(L) * float(CARB.get(a, 0.0)) * (1.0 - float(graz.get(a, 0.0)))
               * sum(float(typeShare.get((a, m), 0.0)) * float(runoff.get((a, m), 0.0)) for m in mt)
               for a, L in LEVL.items()) * 0.001


def DATA_INPGRA_CARB(LEVL: Mapping[str, float], CARB: Mapping[str, float], graz: Mapping[str, float]) -> float:
    r"""DATA(%2, "INPGRA", "CARB", %1): the carbon dropped by grazing animals (1000 t C).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 349-357):

        *       ---- C from mineral fertilizer and manure application and deposition of grazing animals
        *

           DATA(%2,"INPGRA","CARB",%1) =
        *        ----  carbon excretion
                                             sum((map_rr(nuts0,%2),MAACT), DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"CARB",%1)
        *        ----  from animals not on pastures
                                            * p_Nemidat(nuts0,MAACT,"N","TypeShare","Graz")) * 0.001
        ;

    Departures from CAPRI: none."""
    return sum(float(L) * float(CARB.get(a, 0.0)) * float(graz.get(a, 0.0)) for a, L in LEVL.items()) * 0.001


def DATA_LOSF_STRA(GROF_STRA: float, FEDM_STRA: float, LOSF_STRA: float) -> float:
    r"""DATA(%2, "LOSF", "STRA", %1): the straw not fed, production less feed use where both are positive.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 359-360):

           DATA(%2,"LOSF","STRA",%1) $ (DATA(%2,"GROF","STRA",%1) and DATA(%2,"FEDM","STRA",%1) and (DATA(%2,"LOSF","STRA",%1) <> DATA(%2,"GROF","STRA",%1)-DATA(%2,"FEDM","STRA",%1)))
                                      = DATA(%2,"GROF","STRA",%1)-DATA(%2,"FEDM","STRA",%1);

    Departures from CAPRI: none."""
    g, f = float(GROF_STRA or 0.0), float(FEDM_STRA or 0.0)
    return g - f if (g and f) else float(LOSF_STRA or 0.0)


def DATA_INPAPP_CARB(EXCRET: float, LOSF_STRA: float, DM_STRA: float, C_STRA: float, INPGRA: float, MTRADE: float,
                     CH4MAN: float, CO2MAN: float, RUNANI: float) -> float:
    r"""DATA(%2, "INPAPP", "CARB", %1): the carbon applied with manure (1000 t C): excreted, with the straw not fed as
    bedding, less the grazing animals', the manure traded and manure management's losses.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 362-375):

           DATA(%2,"INPAPP","CARB",%1) =
        *        ----  total carbon excretion
                                             DATA(%2,"EXCRET","CARB",%1)
        *        ----  straw bedding (assuming all straw not fed will be used for bedding)
                                           + max(0,DATA(%2,"LOSF","STRA",%1)) * p_dryMatterContent(%2,"STRA") * p_carbonContProd("STRA")
        *        ----  minus excretion on pastures
                                           - DATA(%2,"INPGRA","CARB",%1)
        *        ---- minus manure exported plus manure imported
        $ifi  %ManureTradeReporting% == on          - DATA(%2,"MTRADE","CARB",%1)
        *        ----  minus carbon emissions from manure management
                                           - DATA(%2,"CH4MAN","CARB",%1)
                                           - DATA(%2,"CO2MAN","CARB",%1)
                                           - DATA(%2,"RUNANI","CARB",%1)
        ;

    Departures from CAPRI: none (MTRADE as %ManureTradeReporting% on: the caller passes 0 without the manure trade)."""
    return float(EXCRET) + max(0.0, float(LOSF_STRA)) * float(DM_STRA) * float(C_STRA) - float(INPGRA) \
        - float(MTRADE) - float(CH4MAN) - float(CO2MAN) - float(RUNANI)


def DATA_CRESID_CARB(LEVL: Mapping[str, float], CRag: Mapping[str, float], CRbg: Mapping[str, float],
                     CATC: float, cInput_winterCov: float, till_area: float = 0.0,
                     till: Optional[Mapping[str, Tuple[float, float]]] = None) -> float:
    r"""DATA(%2, "CRESID", "CARB", %1): the carbon of the crop residues (1000 t C): 40% of the residues' dry matter at
    "Y" (EMISCALC, capri_mod/environmental/equations/cropresidues.py), the catch crops' input (century model) and,
    with %ghgTechTill% = 1, the tillage options'.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 414-424):

        *       ---- C in crop residues
        *
        *  we assume a carbon content of 40% for crop residues
           DATA(%2,"CRESID","CARB",%1) = sum(MCACT,DATA(%2,MCACT,"LEVL",%1) * (EMISCALC(%2,MCACT,"T","CRag","Y") * 0.4
                                                                                 + EMISCALC(%2,MCACT,"T","CRbg","Y") * 0.4)) * 0.001
        *  plus input from winter cover crops (values coming from century model)
                                       +  DATA(%2,"CATC","LEVL",%1) * p_cInput(%2,"winterCov")
        *  plus input from tillage measures (values coming from century model)
        $ifi %ghgTechTill% == 1        + sum(mcact $ data(%2,mcact,"tillset","y"),data(%2,mcact,"levl",%1))
        $ifi %ghgTechTill% == 1        * sum(mitiTechTill,v_miti.l(%2,"cropMiti",mitiTechTill,"co2seq") * p_cInput(%2,mitiTechTill))
        ;

    In this project's notation: sum_c L_c (CRag_c + CRbg_c) 0.4 x 0.001 + CATC cIn_wc + A_till sum_t share_t cIn_t,
    till {option: (share, cInput)} (None: %ghgTechTill% off). Departures from CAPRI: none."""
    c = sum(float(L) * (float(CRag.get(a, 0.0)) * 0.4 + float(CRbg.get(a, 0.0)) * 0.4) for a, L in LEVL.items()) * 0.001
    c += float(CATC) * float(cInput_winterCov)
    if till:
        c += float(till_area) * sum(float(s) * float(ci) for s, ci in till.values())
    return c


def p_ghgMiti_othImpact_CO2SEQ(dSoc: float, CALYEA_SIM: float, CALYEA_BAS: float) -> float:
    r"""p_ghgMiti(%2, "catc", "WinterCov" | "cropMiti", mitiTechTill, "othImpact", "CO2SEQ") (%carbstep% = 1, approach
    B): an option's sequestration per ha (t CO2 per ha and year, negative), the century model's soil carbon change over
    the years from the base, at most 20.

    CAPRI's GAMS (reports/calc_cbalance.gms l. 665 and 684):

           p_ghgMiti(%2,"catc","WinterCov","othImpact","CO2SEQ") = (-1) * p_dSoc(%2,"winterCov") * Min(1,20/(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;
           ...
           p_ghgMiti(%2,"cropMiti",mitiTechTill,"othImpact","CO2SEQ") = (-1) * p_dSoc(%2,mitiTechTill) * Min(1,20/(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;

    Departures from CAPRI: none."""
    return -float(dSoc) * min(1.0, 20.0 / (float(CALYEA_SIM) - float(CALYEA_BAS))) * M_CO2 / M_C


def DATA_MCACT_CO2SEQ(CRag: Mapping[str, float], CRbg: Mapping[str, float], LEVL: Mapping[str, float],
                      carbSeqBas: Mapping[str, float], cResSlope: float, cManSlope: float, INPGRA: float,
                      INPAPP: float, UAAR: float, CALYEA_SIM: float, CALYEA_BAS: float) -> float:
    r"""DATA(%2, MCACT, "CO2SEQ", %1), approach B (%carbstep% = 2): the soil carbon sequestered per ha of every crop
    (kg CO2 per ha, negative: sequestered), the century model's slopes on the change of the residues' and the manure's
    carbon input from CAPREG's base, spread over the UAA. The same for every crop with a level (the caller's).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 696-705):

        * first make sure that old values are canceled
           DATA(%2,MCACT,"CO2SEQ",%1) = 0;
        * second consider effect of manure and crop residues (linearly distributed to the area)
           DATA(%2,MCACT,"CO2SEQ",%1) $ (DATA(%2,"UAAR","LEVL",%1) and DATA(%2,MCACT,"LEVL",%1)) =
        *            Crop residues
                                           [(sum(MCACT1,(EMISCALC(%2,MCACT1,"T","CRag","Y") + EMISCALC(%2,MCACT1,"T","CRbg","Y"))  * 0.4
                                           * DATA(%2,MCACT1,"LEVL",%1)) - p_carbSeqBas(%2,"CRESID","CARB") * 1000)  * p_cSeqSlope(%2,"cResSlope") / Max(20,CALYEA("20%SIM%")-CALYEA("BAS"))
        *            Manure input from grazing animals and manure application
                                           + (DATA(%2,"INPGRA","CARB",%1) + DATA(%2,"INPAPP","CARB",%1) - p_carbSeqBas(%2,"INPGRA","CARB") - p_carbSeqBas(%2,"INPAPP","CARB"))
                                           * 1000 * p_cSeqSlope(%2,"cManSlope") / Max(20,CALYEA("20%SIM%")-CALYEA("BAS"))] / DATA(%2,"UAAR","LEVL",%1) * 44/12 * (-1);

    In this project's notation: [(R - B_CRESID 1000) s_res / T + (INPGRA + INPAPP - B_INPGRA - B_INPAPP) 1000 s_man /
    T] / UAAR x 44/12 x (-1), R = sum_c (CRag_c + CRbg_c) 0.4 L_c (t C; the residues only, not the catch crops' input of
    CRESID), T = max(20, CALYEA(sim) - CALYEA(BAS)), B CAPREG's base (p_carbSeqBas). 0 without UAAR. Departures from
    CAPRI: none."""
    if not UAAR:
        return 0.0
    T = max(20.0, float(CALYEA_SIM) - float(CALYEA_BAS))
    R = sum((float(CRag.get(a, 0.0)) + float(CRbg.get(a, 0.0))) * 0.4 * float(L) for a, L in LEVL.items())
    x = (R - float(carbSeqBas.get("CRESID", 0.0)) * 1000.0) * float(cResSlope) / T \
        + (float(INPGRA) + float(INPAPP) - float(carbSeqBas.get("INPGRA", 0.0)) - float(carbSeqBas.get("INPAPP", 0.0))) \
        * 1000.0 * float(cManSlope) / T
    return x / float(UAAR) * M_CO2 / M_C * (-1.0)


def DATA_MCACT_CO2SEQ_WinterCov(othImpact: float, CATC: float, IniShare: float, UAAR: float,
                                LEVL_nonGrass: float) -> float:
    r"""The winter cover's term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechWinterCov% = 1, %premCapMitTech% off): per ha
    of the crops other than grassland (GRAE, GRAI), the option's sequestration on the catch crops above the initial
    share (kg CO2 per ha).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 706-715):

        * the effect from winter cover is allocated to crop products (not to grassland) and to catc
        $iftheni %ghgTechWinterCov% == 1
           DATA(%2,MCACT,"CO2SEQ",%1) $ ((not sameas(MCACT,"GRAE")) and (not sameas(MCACT,"GRAI"))
                                          and sum(MCACT1 $ ((not sameas(MCACT1,"GRAE")) and (not sameas(MCACT1,"GRAI"))),DATA(%2,MCACT1,"LEVL",%1)) and DATA(%2,MCACT,"LEVL",%1)) =
                                             DATA(%2,MCACT,"CO2SEQ",%1)
                                           + p_ghgMiti(%2,"catc","WinterCov","othImpact","CO2SEQ")
                                           * (DATA(%2,"CATC","LEVL",%1)
        $ifi not %premCapMitTech% == on    - p_ghgMiti(%2,"CATC","WinterCov","CO2SEQ","IniShare") * DATA(%2,"UAAR","LEVL",%1))
        $ifi %premCapMitTech% == on        - p_ghgMiti(%2,"CATC","WinterCov","CO2SEQ","IniShareNoAECM") * DATA(%2,"UAAR","LEVL",%1))
                                            / sum(MCACT1 $ ((not sameas(MCACT1,"GRAE")) and (not sameas(MCACT1,"GRAI"))),DATA(%2,MCACT1,"LEVL",%1)) * 1000;

    In this project's notation: o_wc (CATC - s0 UAAR) / sum_{c not grass} L_c x 1000, where that area. Departures
    from CAPRI: none."""
    return float(othImpact) * (float(CATC) - float(IniShare) * float(UAAR)) / float(LEVL_nonGrass) * 1000.0 \
        if LEVL_nonGrass else 0.0


def DATA_MCACT_CO2SEQ_Till(till: Mapping[str, Tuple[float, float, float]]) -> float:
    r"""The tillage options' term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechTill% = 1, %premCapMitTech% off), for the
    crops of the tillage set (DATA(%2, MCACT, "tillset", "Y")): their sequestration per ha on the shares above the
    initial (kg CO2 per ha).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 720-727):

        * the effect from tillage measures is allocated to crop products (not to grassland)
        $iftheni %ghgTechTill% == 1
           DATA(%2,MCACT,"CO2SEQ",%1) $ DATA(%2,MCACT,"tillset","Y")  =
                                             DATA(%2,MCACT,"CO2SEQ",%1)
                                           + sum(mitiTechTill,p_ghgMiti(%2,"cropMiti",mitiTechTill,"othImpact","CO2SEQ")
                                           * (v_miti.l(%2,"cropMiti",mitiTechTill,"co2seq")
        $ifi not %premCapMitTech% == on    - p_ghgMiti(%2,"cropMiti",mitiTechTill,"CO2SEQ","IniShare"))) * 1000;
        $ifi %premCapMitTech% == on        - p_ghgMiti(%2,"cropMiti",mitiTechTill,"CO2SEQ","IniShareNoAECM"))) * 1000;

    In this project's notation: sum_t o_t (share_t - s0_t) x 1000, till {option: (othImpact, share, IniShare)}.
    Departures from CAPRI: none."""
    return sum(float(o) * (float(s) - float(s0)) for o, s, s0 in till.values()) * 1000.0


def DATA_MCACT_CO2SEQ_Biod(biod: Mapping[str, Tuple[float, float, float]]) -> float:
    r"""The landscape features' term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechBiod% = 1, %premCapMitTech% off), for the
    crops other than grassland (GRAE, GRAI): their sequestration per ha on the shares above the initial (kg CO2 per ha).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 730-738):

        * the effect of landscape elements is allocated to crop products (not to grassland)
        $iftheni %ghgTechBiod% == 1
           DATA(%2,MCACT,"CO2SEQ",%1) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))
                                           =  DATA(%2,MCACT,"CO2SEQ",%1)
                                           + sum(mitiTechBiod,p_ghgMiti(%2,"cropMiti",mitiTechBiod,"othImpact","CO2SEQ")
                                           * (v_miti.l(%2,"cropMiti",mitiTechBiod,"bioDiv")
        $ifi not %premCapMitTech% == on    - p_ghgMiti(%2,"cropMiti",mitiTechBiod,"bioDiv","IniShare"))) * 1000;
        $ifi %premCapMitTech% == on        - p_ghgMiti(%2,"cropMiti",mitiTechBiod,"bioDiv","IniShareNoAECM"))) * 1000;
        $endif;

    In this project's notation: sum_f o_f (share_f - s0_f) x 1000, biod {feature: (othImpact, share, IniShare)}.
    Departures from CAPRI: none."""
    return sum(float(o) * (float(s) - float(s0)) for o, s, s0 in biod.values()) * 1000.0


def DATA_MCACT_CO2SEQ_Buff(buff: Mapping[Tuple[str, str], Tuple[float, float, float]]) -> float:
    r"""The buffer strips' term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechBuff% = 1, %premCapMitTech% off), for the
    crops other than grassland: their sequestration per ha on the shares above the initial, halved (one strip serves
    both targets; kg CO2 per ha).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 740-749):

        * the effect of buffer strips is allocated to crop products (not to grassland)
        $iftheni %ghgTechBuff% == 1
           DATA(%2,MCACT,"CO2SEQ",%1) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))
                                           =  DATA(%2,MCACT,"CO2SEQ",%1)
                                           + sum((mitiTechBuff,targNitr),p_ghgMiti(%2,"cropMiti",mitiTechBuff,"othImpact","CO2SEQ")
        * since buffer strips are defined independently for mineral fertilizers and manure we need to divide by two
                                           * (v_miti.l(%2,"cropMiti",mitiTechBuff,targNitr)
        $ifi not %premCapMitTech% == on    - p_ghgMiti(%2,"cropMiti",mitiTechBuff,targNitr,"IniShare"))) * 1000 / 2;
        $ifi %premCapMitTech% == on        - p_ghgMiti(%2,"cropMiti",mitiTechBuff,targNitr,"IniShareNoAECM"))) * 1000 / 2;
        $endif;

    In this project's notation: sum_(k, target) o_k (share - s0) x 1000 / 2, buff {(class, target): (othImpact, share,
    IniShare)}. Departures from CAPRI: none."""
    return sum(float(o) * (float(s) - float(s0)) for o, s, s0 in buff.values()) * 1000.0 / 2.0


def DATA_GRSACT_CO2SEQ_Graz(othImpact: float, share: float, IniShare: float) -> float:
    r"""Rotational grazing's term of DATA(%2, GRSACT, "CO2SEQ", %1) (%ghgTechGraz% = 1): per ha of the grassland
    activities, the sequestration on the share above the initial (kg CO2 per ha).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 751-756):

        * effect of grazing management
        $iftheni %ghgTechGraz% == 1
           DATA(%2,GRSACT,"CO2SEQ",%1)     = DATA(%2,GRSACT,"CO2SEQ",%1)
                                           + p_ghgMiti(%2,"grasMiti","rotGraz","othImpact","CO2SEQ")
                                           * (v_miti.l(%2,"grasMiti","rotGraz","co2seq") - p_ghgMiti(%2,"grasMiti","rotGraz","co2seq","IniShare")) * 1000;
        $endif;

    Departures from CAPRI: none."""
    return float(othImpact) * (float(share) - float(IniShare)) * 1000.0


def DATA_MCACT_CO2SEQ_BioChar(othImpact: float, share: float, IniShare: float) -> float:
    r"""Biochar's term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechBioChar% = 1), for the crops other than grassland: the
    sequestration per ha on the share above the initial (kg CO2 per ha).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 758-764):

        * the effect of biochar is allocated to crop products (not to grassland)
        $iftheni %ghgTechBioChar% == 1
           DATA(%2,MCACT,"CO2SEQ",%1) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))
                                           =  DATA(%2,MCACT,"CO2SEQ",%1)
                                           + p_ghgMiti(%2,"uaarMiti","bioChar","othImpact","CO2SEQ")
                                           * (v_miti.l(%2,"uaarMiti","bioChar","co2seq") - p_ghgMiti(%2,"uaarMiti","bioChar","CO2SEQ","IniShare")) * 1000;
        $endif;

    Departures from CAPRI: none."""
    return float(othImpact) * (float(share) - float(IniShare)) * 1000.0


def DATA_OFAR_CO2SEQ_LegSh(othImpact: float, BioFix_share: float) -> float:
    r"""The legume share's term of DATA(%2, "OFAR", "CO2SEQ", %1) (%ghgTechLegSh% not 0): the option's sequestration on
    other arable fodder (kg CO2 per ha, subtracted).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 766-768):

        * the effect from legumes share goes to ofar
        $iftheni not %ghgTechLegSh%==0
           DATA(%2,"OFAR","CO2SEQ",%1) $ DATA(%2,"OFAR","LEVL",%1) = DATA(%2,"OFAR","CO2SEQ",%1) - p_ghgMiti(%2,"OFAR","LegSh","othImpact","CO2SEQ") *  v_Miti.l(%2,"OFAR","Legsh","BioFix") * 1000;

    In this project's notation: - o_leg x v_Miti(OFAR, LegSh, BioFix) x 1000 (the term to add). Departures from CAPRI:
    none."""
    return -float(othImpact) * float(BioFix_share) * 1000.0


def DATA_GROF_CO2SEQ(CO2SEQ: Mapping[str, float], LEVL: Mapping[str, float]) -> float:
    r"""DATA(%2, "GROF", "CO2SEQ", %1): the region's sequestration (1000 t CO2).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 770-771):

        * calculate the grof position since agg_gases.gms is called before
           DATA(%2,"GROF","CO2SEQ",%1) = sum(MCACT, DATA(%2,MCACT,"CO2SEQ",%1) * DATA(%2,MCACT,"LEVL",%1)) * 0.001;

    Departures from CAPRI: none."""
    return sum(float(v) * float(LEVL.get(a, 0.0)) for a, v in CO2SEQ.items()) * 0.001


def DATA_CO2SOI_remaining(CO2SEQ: Mapping[str, float], LEVL: Mapping[str, float], acts: Iterable[str],
                          LEVL_luc: float) -> float:
    r"""DATA(%2, "GRSGRS" | "CRPCRP", "CO2SOI", %1): the land use accounts' soil carbon of grassland remaining grassland
    (GRSACT less IHISGR) and of cropland remaining cropland (MCACT less GRAE, GRAI): the crops' CO2SEQ x level over the
    transition's level (kg CO2 per ha of the transition).

    CAPRI's GAMS (reports/calc_cbalance.gms l. 773-776):

        * fill respective positions for lulucf (grassland remaining grassland and cropland remaining cropland)
           DATA(%2,"GRSGRS","CO2SOI",%1) $ DATA(%2,"GRSGRS","LEVL",%1) = sum(GRSACT $ (not sameas(GRSACT,"IHISGR")), DATA(%2,GRSACT,"CO2SEQ",%1) * DATA(%2,GRSACT,"LEVL",%1)) / DATA(%2,"GRSGRS","LEVL",%1);
           DATA(%2,"CRPCRP","CO2SOI",%1) $ DATA(%2,"CRPCRP","LEVL",%1) = sum(MCACT $ ((not sameas(MCACT,"GRAE")) and (not sameas(MCACT,"GRAI"))),
                                          DATA(%2,MCACT,"CO2SEQ",%1) * DATA(%2,MCACT,"LEVL",%1)) / DATA(%2,"CRPCRP","LEVL",%1);

    In this project's notation: sum_{c in acts} CO2SEQ_c L_c / L_luc where L_luc. Departures from CAPRI: none."""
    return sum(float(CO2SEQ.get(a, 0.0)) * float(LEVL.get(a, 0.0)) for a in acts) / float(LEVL_luc) \
        if LEVL_luc else 0.0
