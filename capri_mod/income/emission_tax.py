r"""CAPRI's report of the emission taxes paid by agriculture (reports/sol_simy.gms l. 1720-1751, def_indic.gms l. 96-102,
welfare.gms l. 811-855): per region and taxed category (the scenario's carbon_tax on GWPA, its lur_tax on GLUC) the tax
on the solution's emissions, the allowance on the reference's and the net tax, EUR million (like the EAA's values); the
member states' sums; the EAAG rows (GWPA's); the farms' profit net of the tax, ProfitAgrNetTax.

CAPRI books the taxes on the categories it targets: the tax on GWPA is on the supply model's GGWP (GWPTOT_: CH4, N2O,
the liming and urea CO2, NETTRD), the tax on GLUC on its GLUC (GWPLUC_: the LULUCF gases plus the options' soil carbon
CO2SEQ). The EAAG rows and ProfitAgrNetTax take GWPA's items only (def_indic.gms l. 102, welfare.gms l. 851-853); the
GLUC tax stays an item of its own (DATA(RU, emiTaxPosAgr, "GLUC")), outside the farms' profit as CAPRI's. The welfare
total leaves the taxes out (welfare.gms l. 872-885, the term commented out), and so does ProfitAgr (l. 841-846).

The levels: GGWP the environmental accounts' ghg_ggwp at the solution (kt CO2-eq; EnvironmentalModule's GWPTOT_),
GLUC the LULUCF accounts' GLUC with the carbon balance's CO2SEQ (coupling/result_tables.py _lulucf_table, kt CO2-eq);
v_CO2EquEmis(RU, "GWPA") itself is in no equation of CAPRI's supply model (its level 0 in the report). The reference
(p_carbonTax(RU, ghg, "refgwp")): none in CAPRI's carbon-tax and agmip scenario files (pol_input/ecampa/
carbtax50_endotech_set14td.gms, agmip/agclim50_scenarios.gms: the full tax is paid), the reference run's GGWP and GLUC in
its Green Deal file (pol_input/greendeal/oth_pol.gms l. 103-110); the scenario's emission_tax_reference ("none",
"baseline": this run's baseline at the same key). The taxes on the EU regions only (the scenario files' msNoEU out).

CAPRI's report multiplies the level by p_globWarmPot(ghg) + 1 $ gasRep(ghg) (l. 1734); GWPA and GLUC are gasRep rows,
whose p_globWarmPot is 1 in a run with %ghgAbatement% on (envind/gascoeff.gms l. 508, batincluded by capmod.gms l.
777-778, before the report; reports/ghg_emissions.gms resets it after, l. 138), so the report's tax is twice the tax the
supply model's objective charges (supply_model.gms l. 4712-4724: perton x (level x p_globWarmPot - refGWP)). Setting
income.emission_tax_gwp: "capri", CAPRI's report as coded (the factor 2), or "supply_model", the objective's (1).
"""
from __future__ import annotations

from typing import Mapping, Optional

import pandas as pd

#: CAPRI's p_globWarmPot of its GHG reporting rows (gasRep: GWPA, GWPT, GPRD, GLUC) in a run with %ghgAbatement% on
#: (envind/gascoeff.gms l. 508)
GWP_GASREP = 1.0

#: the taxed categories of the model's scenarios: CAPRI's ghgsOrAggs GWPA (carbon_tax) and GLUC (lur_tax)
TAXED = ("GWPA", "GLUC")

#: CAPRI's emiTaxPosAgr (sets.gms l. 1213): the tax, the allowance, the net tax
POSITIONS = ("emiTaxAgr", "emiAllowAgr", "emiNetTaxAgr")


def p_carbonTax_emiTaxAgr(perton, gwp, gasRep, v_CO2EquEmis, v_CO2EquEmis_GGWP=0.0):
    r"""p_carbonTax(RU, ghgsOrAggs, "emiTaxAgr"): the tax on the solution's emissions, EUR million (perton EUR per t
    CO2-eq; the levels kt CO2-eq; gwp the category's p_globWarmPot, gasRep whether it is a reporting row;
    v_CO2EquEmis_GGWP the GGWP level, added for GWPA only). Without a price, no item (the $ condition).

    CAPRI's GAMS (reports/sol_simy.gms l. 1732-1738):

          p_carbonTax(RU,ghgsOrAggs,"emiTaxAgr") $ p_carbonTax(RU,ghgsOrAggs,"perton")
        *        [Euro/t CO2]
           =.001*p_carbonTax(RU,ghgsOrAggs,"perton")*((p_globWarmPot(ghgsOrAggs)+1 $ gasRep(ghgsOrAggs))*
        *                                             [1000t CO2eq]
        $ifi not %mitiTecPol%==on                     (v_CO2EquEmis.l(RU,ghgsOrAggs) + v_CO2EquEmis.l(RU,"GGWP") $ sameas(ghgsOrAggs,"GWPA"))
        $ifi     %mitiTecPol%==on                     (v_FxActEmis.l(RU,ghgsOrAggs) + v_FxActEmis.l(RU,"GGWP")  $ sameas(ghgsOrAggs,"GWPA"))
                                                     );

    Departures from CAPRI: none (%mitiTecPol% off: v_CO2EquEmis; the setting income.emission_tax_gwp's
    "supply_model" passes gasRep False, the factor of the supply model's objective)."""
    if not perton:
        return None
    return .001 * float(perton) * ((float(gwp) + (1.0 if gasRep else 0.0))
                                   * (float(v_CO2EquEmis) + float(v_CO2EquEmis_GGWP)))


def p_carbonTax_emiAllowAgr(perton, refgwp):
    r"""p_carbonTax(RU, ghgsOrAggs, "emiAllowAgr"): the allowance, the tax on the reference's emissions, EUR million
    (refgwp kt CO2-eq; 0 without a reference).

    CAPRI's GAMS (reports/sol_simy.gms l. 1741-1743):

          p_carbonTax(RU,ghgsOrAggs,"emiAllowAgr")
        *        [Euro/t CO2]                         [1000t CO2eq]
           =.001*p_carbonTax(RU,ghgsOrAggs,"perton")*p_carbonTax(RU,ghgsOrAggs,"refgwp");
    """
    return .001 * float(perton) * float(refgwp)


def p_carbonTax_emiNetTaxAgr(emiTaxAgr, emiAllowAgr):
    r"""p_carbonTax(RU, ghgsOrAggs, "emiNetTaxAgr"): the net tax, EUR million.

    CAPRI's GAMS (reports/sol_simy.gms l. 1746-1747):

          p_carbonTax(RU,ghgsOrAggs,"emiNetTaxAgr")
           =p_carbonTax(RU,ghgsOrAggs,"emiTaxAgr")-p_carbonTax(RU,ghgsOrAggs,"emiAllowAgr");
    """
    return float(emiTaxAgr) - float(emiAllowAgr)


def p_carbonTax_MS(units):
    r"""p_carbonTax(MS, ghgsOrAggs, emiTaxPosAgr): a member state's item, the sum over its regional units (the values
    of its units; NaN where one is missing).

    CAPRI's GAMS (reports/sol_simy.gms l. 1750-1751):

          p_carbonTax(MS,ghgsOrAggs,emiTaxPosAgr)                         = SUM(Map_RR(MS,RU),       p_carbonTax(RU,ghgsOrAggs,emiTaxPosAgr) );
          p_carbonTax(MSall,ghgsOrAggs,emiTaxPosAgr)  $ (NOT NUTS0(MSall))= SUM(Map_RR(MSall,RMSSUP),p_carbonTax(RMSSUP,ghgsOrAggs,emiTaxPosAgr) );
    """
    return float(sum(float(v) for v in units))


def DATA_EAAG_emiTaxPosAgr(DATA_emiTaxPosAgr_GWPA):
    r"""DATA(RUNR, "EAAG", emiTaxPosAgr_rows): the account's rows of the taxes, GWPA's items (with the taxes on GWPA and
    GLUC only, DATA(RUNR, emiTaxPosAgr, gasRep) is the category's own item: no single gas is taxed, l. 101).

    CAPRI's GAMS (reports/def_indic.gms l. 96-102):

        $iftheni.carbtax1 defined p_carbonTax
        *    ---- hypothetical carbon tax expenses (or subsidy revenues if negative) in million Euro (like EAA values)
        *
             DATA(RUNR,emiTaxPosAgr,GHGS,%1)      =  p_carbonTax(RUNR,GHGS,emiTaxPosAgr);
             DATA(RUNR,emiTaxPosAgr,GASAGG,%1)    =  p_carbonTax(RUNR,GASAGG,emiTaxPosAgr)+ SUM(GASAGG_TO_GHGS(GASAGG,GHGS), p_carbonTax(RUNR,GHGS,emiTaxPosAgr));
             DATA(RUNR,emiTaxPosAgr,gasRep,%1)    =  p_carbonTax(RUNR,gasRep,emiTaxPosAgr)+ SUM(GASrep_to_GHGS(gasRep,GHGS), p_carbonTax(RUNR,GHGS,emiTaxPosAgr));
             DATA(RUNR,"EAAG",emiTaxPosAgr_rows,%1) =  sum(sameas(emiTaxPosAgr_rows,emiTaxPosAgr), DATA(RUNR,emiTaxPosAgr,"GWPA",%1));
    """
    return float(DATA_emiTaxPosAgr_GWPA)


def emission_tax_table(levels: Mapping[str, Mapping[str, float]], taxes: Mapping[str, float],
                       ref: Optional[Mapping[str, Mapping[str, float]]] = None, gwp_form: str = "capri",
                       is_eu=None, ms_of=None) -> Optional[pd.DataFrame]:
    """Region x the positions per taxed category (columns "<position>_<category>": emiTaxAgr_GWPA, ..., and the EAAG
    rows EAAG_<position>, GWPA's), EUR million, with the member states' sums (the states all of whose units are in
    levels and that are not units themselves); None without a tax. levels {region: {"GGWP": kt, "GLUC": kt}}; taxes
    {"GWPA": EUR per t, "GLUC": EUR per t}; ref {region: {"GWPA": kt, "GLUC": kt}} the allowances' reference (None:
    none); gwp_form "capri" or "supply_model" (module docstring); is_eu(region) where the taxes apply; ms_of
    {member state: set of its units}."""
    if not any(float(taxes.get(g, 0.0) or 0.0) for g in TAXED):
        return None
    if gwp_form not in ("capri", "supply_model"):
        raise ValueError(f"income.emission_tax_gwp {gwp_form!r}: 'capri' or 'supply_model'")
    rows = {}
    for r, lv in levels.items():
        if is_eu is not None and not is_eu(r):
            continue
        row = {}
        for g in TAXED:
            t_ = float(taxes.get(g, 0.0) or 0.0)
            if not t_:
                continue
            # GWPA: v_CO2EquEmis(GWPA), in no equation (0), plus GGWP; GLUC: its level
            v_ = 0.0 if g == "GWPA" else float(lv.get("GLUC", 0.0) or 0.0)
            gg = float(lv.get("GGWP", 0.0) or 0.0) if g == "GWPA" else 0.0
            tax = p_carbonTax_emiTaxAgr(t_, GWP_GASREP, gwp_form == "capri", v_, gg)
            allow = p_carbonTax_emiAllowAgr(t_, float(((ref or {}).get(r) or {}).get(g, 0.0) or 0.0))
            row.update({f"emiTaxAgr_{g}": tax, f"emiAllowAgr_{g}": allow,
                        f"emiNetTaxAgr_{g}": p_carbonTax_emiNetTaxAgr(tax, allow)})
        if row:
            rows[r] = row
    if not rows:
        return None
    t = pd.DataFrame.from_dict(rows, orient="index")
    for ms, units in sorted((ms_of or {}).items()):
        if ms in t.index or not units or not set(units) <= set(t.index):
            continue
        t.loc[ms] = [p_carbonTax_MS(t.loc[sorted(units), c]) for c in t.columns]
    for p in POSITIONS:
        c = f"{p}_GWPA"
        if c in t.columns:
            t[f"EAAG_{p}"] = [DATA_EAAG_emiTaxPosAgr(v) for v in t[c]]
    return t
