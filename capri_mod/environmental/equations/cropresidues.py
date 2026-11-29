r"""CAPRI's crop residues after IPCC 2006 (envind/cropresidues.gms, star 3.0): the dry matter of the above- and
below-ground residues per ha of a crop, EMISCALC(RS, MCACT, A, "CRag" | "CRbg", %1), from the crop's main-output
yield and IPCC 2006 table 11.2 (envind/ipcc11_2.gms).

CAPRI computes them in fert/fertned.gms (l. 104, %Y% = "Y", FERTNED on: from the yield O_HP of the simulation year,
capri_mod/supply/equations/fertned.py O_HP), in envind/gascoeff.gms and in the reports at the solution
(reports/sol_simy.gms l. 1674, with %SIMY%). The carbon balance (reports/calc_cbalance.gms) reads the "Y" ones: the
residues of the simulation year's yields, whatever the solution's (capri_mod/environmental/equations/calc_cbalance.py).

Units as CAPRI's: yields and residues in kg (dry matter for the residues) per ha; the table's factors as
envind/ipcc11_2.gms writes them (fractions; crag_ic in t per ha, see EMISCALC_crag).

Here only the dry matter the carbon balance uses (CRag, CRbg and the terms they need: yildB, STRAC). The residues'
nutrient contents (CRagN ... NRESIDN, l. 206-330) are not ported here: the model takes the crops' residue nutrients from
CAPRI's crop nutrient data (fertned.py, capri_mod/fert/npk.py).
"""
from __future__ import annotations

from typing import Dict, Iterable, Mapping, Tuple

#: the table's parameters (envind/ipcc11_2.gms, set EMISPAR as the table's columns)
EMISPAR = ("CRDM", "CRAG_SL", "CRAG_IC", "CRAN", "RCRBGAG", "CRBN", "FRACRENEW", "FREQUMOW")


def ipcc11_2_fill(ipcc11_2: Mapping[Tuple[str, str], float], OILS: Iterable[str],
                  permanentCrops: Iterable[str]) -> Dict[Tuple[str, str], float]:
    r"""ipcc11_2(row, EMISPAR) with cropresidues.gms's fills: the oilseeds as soya, sugar beet and vegetables as
    potatoes, the other industrial and marketable crops as OCRO, fodder maize as the fodder root crops; the permanent
    crops, straw and ARES deleted.

    CAPRI's GAMS (envind/cropresidues.gms l. 72-93):

        ***Need to fill up data for missing activities
        ipcc11_2(OILS,EMISPAR) $(not ipcc11_2(OILS,EMISPAR))=ipcc11_2("SOYA",EMISPAR);
        ipcc11_2("OOIL",EMISPAR) $ (not ipcc11_2("OOIL",EMISPAR))=ipcc11_2("SOYA",EMISPAR);
        * Vegetables and sugar beet as potato
        ipcc11_2("SUGB",EMISPAR) $(not ipcc11_2("SUGB",EMISPAR))=ipcc11_2("POTA",EMISPAR);
        ipcc11_2("TOMA",EMISPAR) $(not ipcc11_2("TOMA",EMISPAR))=ipcc11_2("POTA",EMISPAR);
        ipcc11_2("OVEG",EMISPAR) $(not ipcc11_2("OVEG",EMISPAR))=ipcc11_2("POTA",EMISPAR);

        * Further missing crops get values of OCRO
        ipcc11_2("OIND",EMISPAR) $(not ipcc11_2("OIND",EMISPAR))=ipcc11_2("OCRO",EMISPAR);
        ipcc11_2("OCRO",EMISPAR) $(not ipcc11_2("OCRO",EMISPAR))=ipcc11_2("OCRO",EMISPAR);
        ipcc11_2("TEXT",EMISPAR) $(not ipcc11_2("TEXT",EMISPAR))=ipcc11_2("OCRO",EMISPAR);
        ipcc11_2("TOBA",EMISPAR) $(not ipcc11_2("TOBA",EMISPAR))=ipcc11_2("OCRO",EMISPAR);
        ipcc11_2("FLOW",EMISPAR) $(not ipcc11_2("FLOW",EMISPAR))=ipcc11_2("OCRO",EMISPAR);

        * MAIF as ROOF
        ipcc11_2("MAIF",EMISPAR) $(not ipcc11_2("MAIF",EMISPAR))=ipcc11_2("ROOF",EMISPAR);

        * Delete permanent crops, straw and ares
        ipcc11_2(permanentCrops,EMISPAR)=no;
        ipcc11_2("STRA",EMISPAR)=no;
        ipcc11_2("ARES",EMISPAR)=no;

    In this project's notation: each row's parameter that is 0 takes its source row's; the statements run in CAPRI's
    order, each over all parameters (a GAMS assignment over EMISPAR; "not ipcc11_2(row, p)" per parameter). Keys and
    labels upper case. Departures from CAPRI: none (l. 82, OCRO from itself, changes nothing)."""
    t = {(r.upper(), p.upper()): float(v) for (r, p), v in ipcc11_2.items() if float(v) != 0.0}

    def fill(rows, src):
        for r in rows:
            for p in EMISPAR:
                if t.get((r, p), 0.0) == 0.0 and t.get((src, p), 0.0) != 0.0:
                    t[(r, p)] = t[(src, p)]
    fill([o.upper() for o in OILS], "SOYA")
    fill(["OOIL"], "SOYA")
    fill(["SUGB", "TOMA", "OVEG"], "POTA")
    fill(["OIND", "OCRO", "TEXT", "TOBA", "FLOW"], "OCRO")
    fill(["MAIF"], "ROOF")
    gone = {c.upper() for c in permanentCrops} | {"STRA", "ARES"}
    return {k: v for k, v in t.items() if k[0] not in gone}


#: cropresidues.gms l. 104-128: the manual adjustments of p_ipcc11_2 (the German inventory's, CAPRI's comment l. 99-102)
ADJUST = {("GRAE", "CRDM"): 0.22, ("GRAI", "CRDM"): 0.22, ("OFAR", "CRDM"): 0.22, ("ROOF", "CRDM"): 0.22,
          ("MAIF", "CRDM"): 0.28, ("GSET", "CRDM"): 0.22,
          ("GRAE", "CRAN"): 0.0048, ("GRAI", "CRAN"): 0.0048, ("GSET", "CRAN"): 0.0048, ("OFAR", "CRAN"): 0.0052,
          ("MAIF", "CRAN"): 0.0038, ("ROOF", "CRAN"): 0.0025, ("SUGB", "CRAN"): 0.004, ("POTA", "CRAN"): 0.002,
          ("TOMA", "CRAN"): 0.0019, ("OVEG", "CRAN"): 0.0019,
          ("FLOW", "FRACRENEW"): 0.0, ("OIND", "FRACRENEW"): 0.0, ("TEXT", "FRACRENEW"): 0.0,
          ("TOBA", "FRACRENEW"): 0.0}


def p_ipcc11_2(ipcc11_2_filled: Mapping[Tuple[str, str], float], PACT_TO_Y: Iterable[Tuple[str, str]],
               MCACT: Iterable[str]) -> Dict[Tuple[str, str], float]:
    r"""p_ipcc11_2(MCACT, EMISPAR): the table's parameters of each crop activity, the sum over its main outputs (PACT_TO_Y),
    then the manual adjustments (ADJUST).

    CAPRI's GAMS (envind/cropresidues.gms l. 95-128):

        ***Mapping of actvities for further calculation
        p_ipcc11_2(mcact,EMISPAR)=sum(pact_to_y(mcact,cropo),ipcc11_2(cropo,EMISPAR));


        ***Manual adjustments based on expert knowledge (and matching German report p. 327ff)
        *Rsemann C, Haenel H-D, Dmmgen U, Freibauer A, Wulf S, Eurich-Menden B, Dhler H, Schreiner C, Bauer B, Osterburg B (2015)
        *Calculations of gaseous and particulate emissions from German agriculture 1990  2013 : Report on methods and data (RMD)
        *Submission 2015. Braunschweig: Johann Heinrich von Thnen-Institut, 372 p, Thnen Rep 27

        p_ipcc11_2("GRAE","crdm") = 0.22;
        p_ipcc11_2("GRAI","crdm") = 0.22;
        p_ipcc11_2("OFAR","crdm") = 0.22;
        p_ipcc11_2("ROOF","crdm") = 0.22;
        p_ipcc11_2("MAIF","crdm") = 0.28;
        p_ipcc11_2("GSET","crdm") = 0.22;


        p_ipcc11_2("GRAE","cran") = 0.0048;
        p_ipcc11_2("GRAI","cran") = 0.0048;
        p_ipcc11_2("GSET","cran") = 0.0048;
        p_ipcc11_2("OFAR","cran") = 0.0052;
        p_ipcc11_2("MAIF","cran") = 0.0038;
        p_ipcc11_2("ROOF","cran") = 0.0025;
        p_ipcc11_2("SUGB","cran") = 0.004;
        p_ipcc11_2("POTA","cran") = 0.002;
        p_ipcc11_2("TOMA","cran") = 0.0019;
        p_ipcc11_2("OVEG","cran") = 0.0019;


        ***It is assumed that the following activities should not enter the crop residue calculation (based on their omission in official inventories)
        p_ipcc11_2("FLOW","FracRenew") = 0;
        p_ipcc11_2("OIND","FracRenew") = 0;
        p_ipcc11_2("TEXT","FracRenew") = 0;
        p_ipcc11_2("TOBA","FracRenew") = 0;

    In this project's notation: p(a, k) = sum_{o in Y(a)} t(o, k), then p(a, k) = the adjustment where listed (GSET:
    an activity the model does not have, kept as CAPRI's statement). Departures from CAPRI: none."""
    acts = {a.upper() for a in MCACT}
    out: Dict[Tuple[str, str], float] = {}
    for a, o in PACT_TO_Y:
        a, o = a.upper(), o.upper()
        if a not in acts:
            continue
        for k in EMISPAR:
            v = ipcc11_2_filled.get((o, k), 0.0)
            if v:
                out[(a, k)] = out.get((a, k), 0.0) + v
    for k, v in ADJUST.items():
        out[k] = v
    return {k: v for k, v in out.items() if v != 0.0}


def EMISCALC_yildB(O_HP: float, crdm: float, FracRenew: float, FrequMow: float) -> float:
    r"""EMISCALC(RS, MCACT, A, "yildB", %1): the main output's dry matter per ha that renews (kg DM per ha), where the
    crop has a yield O_HP (FERTNED on).

    CAPRI's GAMS (envind/cropresidues.gms l. 148-152):

        $iftheni.fertned1 %FERTNED% == ON
        ***When running CAPREG there are no values for "YILD" in NUTS2 regions, therefore we use "O_HP" instead
        EMISCALC(RS,mcact,A,"yildB",%1)  $  DATA(RS,mcact,"O_HP",%1)

          = DATA(RS,mcact,"O_HP",%1)  * p_ipcc11_2(mcact,"crdm") * p_ipcc11_2(mcact,"FracRenew") * p_ipcc11_2(mcact,"FrequMow");

    In this project's notation: yildB = O_HP x crdm x FracRenew x FrequMow. Departures from CAPRI: none."""
    return float(O_HP) * float(crdm) * float(FracRenew) * float(FrequMow) if O_HP else 0.0


def EMISCALC_STRAC(STRA: float, O_HP: float, crdm: float) -> float:
    r"""EMISCALC(RS, MCACT, A, "STRAC", %1): the straw's dry matter per ha (kg DM per ha) of a crop with a straw yield,
    0.8 x its main-output yield (FERTNED on).

    CAPRI's GAMS (envind/cropresidues.gms l. 168-172):

        $iftheni.fertned2 %FERTNED% == ON
        ***When running CAPREG there are no values for "YILD" in NUTS2 regions, therefore we use "O_HP" instead
        EMISCALC(RS,mcact,A,"STRAC",%1)  $ {DATA(RS,mcact,"STRA",%1)  $ DATA(RS,mcact,"O_HP",%1) }

          =DATA(RS,mcact,"O_HP",%1) * 0.8 * p_ipcc11_2(mcact,"crdm");

    In this project's notation: STRAC = O_HP x 0.8 x crdm where STRA and O_HP (the straw yield's own value is not
    used, only its presence). Departures from CAPRI: none."""
    return float(O_HP) * 0.8 * float(crdm) if (STRA and O_HP) else 0.0


def EMISCALC_crag(yildB: float, crag_sl: float, crag_ic: float) -> float:
    r"""EMISCALC(RS, MCACT, A, "crag", %1): the above-ground residues' dry matter with straw, IPCC 2006 equation 11.6's
    linear form (kg DM per ha), where yildB.

    CAPRI's GAMS (envind/cropresidues.gms l. 179-183):

        **Above ground dry matter
        *Sould be in kgdm/ha
        EMISCALC(RS,mcact,A,"crag",%1)  $ EMISCALC(RS,mcact,A,"YILDB",%1)

          =EMISCALC(RS,mcact,A,"YILDB",%1)*p_ipcc11_2(mcact,"crag_sl")+p_ipcc11_2(mcact,"crag_ic");

    In this project's notation: crag = yildB x crag_sl + crag_ic. IPCC's intercept is in t DM per ha (table 11.2),
    yildB here in kg: CAPRI adds the intercept as kg, as written (the slope's term is 1000 times larger). Departures from
    CAPRI: none (the units as CAPRI's)."""
    return float(yildB) * float(crag_sl) + float(crag_ic) if yildB else 0.0


def EMISCALC_CRag(crag: float, STRAC: float) -> float:
    r"""EMISCALC(RS, MCACT, A, "CRag", %1): the above-ground residues net of the straw (kg DM per ha), the residues of
    IPCC's estimate that the straw does not account for.

    CAPRI's GAMS (envind/cropresidues.gms l. 187-191):

        *   we assume that the IPCC crop residues for cereals comprise also straw - calculate therefore residual crop above ground residues
        *Should be in kgdm/ha
        EMISCALC(RS,mcact,A,"CRag",%1)

            =max(0,EMISCALC(RS,mcact,A,"CRag",%1)-EMISCALC(RS,mcact,A,"STRAC",%1));

    In this project's notation: CRag = max(0, crag - STRAC) (crag and CRag are one symbol in GAMS, here two names).
    Departures from CAPRI: none."""
    return max(0.0, float(crag) - float(STRAC))


def EMISCALC_CRbg(yildB: float, STRAC: float, CRag: float, RCRbgag: float) -> float:
    r"""EMISCALC(RS, MCACT, A, "CRbg", %1): the below-ground residues (kg DM per ha), the ratio RCRbgag of the
    above-ground biomass (main output, straw, the residues net of straw), where yildB.

    CAPRI's GAMS (envind/cropresidues.gms l. 197-202):

        *Should be in kgdm/ha
        EMISCALC(RS,mcact,A,"CRbg",%1)   $ EMISCALC(RS,mcact,A,"YILDB",%1)

            =(EMISCALC(RS,mcact,A,"YILDB",%1) + EMISCALC(RS,mcact,A,"STRAC",%1) + EMISCALC(RS,mcact,A,"crag",%1))

             * p_ipcc11_2(mcact,"RCRbgag");

    In this project's notation: CRbg = (yildB + STRAC + CRag) x RCRbgag, CRag the net residues of EMISCALC_CRag (the
    statement reads "crag" after l. 191 has replaced it). Departures from CAPRI: none."""
    return (float(yildB) + float(STRAC) + float(CRag)) * float(RCRbgag) if yildB else 0.0


def crop_residues(O_HP: float, STRA: float, p: Mapping[str, float]) -> Dict[str, float]:
    """The statements in CAPRI's order for one crop and region: {"yildB", "STRAC", "crag", "CRag", "CRbg"} (kg per ha),
    p the crop's p_ipcc11_2 {EMISPAR: value}."""
    g = lambda k: float(p.get(k, 0.0))  # noqa: E731
    y = EMISCALC_yildB(O_HP, g("CRDM"), g("FRACRENEW"), g("FREQUMOW"))
    s = EMISCALC_STRAC(STRA, O_HP, g("CRDM"))
    c = EMISCALC_crag(y, g("CRAG_SL"), g("CRAG_IC"))
    cn = EMISCALC_CRag(c, s)
    return {"yildB": y, "STRAC": s, "crag": c, "CRag": cn, "CRbg": EMISCALC_CRbg(y, s, cn, g("RCRBGAG"))}
