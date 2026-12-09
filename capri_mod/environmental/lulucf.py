"""CAPRI's LULUCF coefficients for the model's regional units: envind/calc_lulucf_carbon.gms's supply call
(capmod.gms l. 794: RS the units, MSact CAPRI's member states, r_ragg the unit's member state), from CAPMOD's inputs
(capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_*_2030.csv; tools/build/build_lulucf_parameters.py)
and COCO2's forest correction factors (capri_data/2017/environment/lulucf_corf_coco2.csv; tools/build/
build_lulucf_corf.py). The statements are capri_mod/environmental/equations/calc_lulucf_carbon.py; this module reads
their inputs and calls them.
"""
from __future__ import annotations

from capri_mod.data.inputs import sim_name as _sim_name
from typing import Dict, Iterable, Mapping, Optional

INPUTS = {"p_levlClimLuJRC": "lulucf_land_climzone_jrc_{SIMY}.csv", "p_biomassJrc": "lulucf_biomass_jrc_{SIMY}.csv",
          "p_SOCfactorJRC": "lulucf_soc_factor_jrc_{SIMY}.csv", "p_soilCarbonOrig": "lulucf_soil_carbon_orig_{SIMY}.csv",
          "p_shareOrganicSoil": "lulucf_organic_soil_share_{SIMY}.csv",
          "p_emifacOrganicSoil": "lulucf_organic_soil_ef_{SIMY}.csv", "p_dataCrf": "lulucf_crf_data_{SIMY}.csv",
          "p_CN": "lulucf_cn_ratio_{SIMY}.csv"}
CORF = "lulucf_corf_coco2.csv"


def _keyed(t) -> dict:
    """{key tuple: value} of a table whose last column is the value (labels as written)."""
    return {tuple(r[:-1]) if len(r) > 2 else r[0]: float(r[-1]) for r in t.itertuples(index=False)}


def read_inputs(inp=None) -> Dict[str, dict]:
    """The 8 inputs and COCO2's correction factors, keyed as calc_lulucf_carbon's functions take them."""
    from capri_mod.data.inputs import current
    inp = inp or current()
    kw = dict(keep_default_na=False, dtype=str)
    out = {}
    for name, f in INPUTS.items():
        t = inp.csv(_sim_name(f), "environment", **kw)
        t["value"] = t["value"].astype(float)
        out[name] = _keyed(t)
    t = inp.csv(CORF, "environment", **kw)
    t["value"] = t["value"].astype(float)
    out["corf_coco2"] = _keyed(t)
    return out


def r_ragg_member_states(units: Iterable[str]) -> Dict[str, tuple]:
    """r_ragg(rs, MSact) of the supply call: each unit and its member state (CAPRI's R_RAGG restricted to MS,
    capri_data/codes/capri/R_RAGG.csv and MS.csv)."""
    from capri_mod.data.definitions import capri_pairs, capri_set
    ms = set(capri_set("MS"))
    m: Dict[str, list] = {}
    for r, a in capri_pairs("R_RAGG"):
        if a in ms:
            m.setdefault(r, []).append(a)
    return {u: tuple(m.get(u, ())) for u in units}


def supply_call(units: Iterable[str], data_t: Optional[Mapping] = None, data_bas: Optional[Mapping] = None,
                data_MSact: Optional[Mapping] = None, inputs: Optional[Dict[str, dict]] = None, sets=None,
                p_calcLulucfForReport: int = 0):
    """calc_lulucf_carbon for the units (capmod.gms l. 794). data_t, data_bas {(unit, cols): level at "Y", "BAS"}
    (GRAS, GRSLND, ARAC, FRUN): the land use shares at "Y", which start the supply model's agricultural classes and,
    where a share is missing, leave a soil carbon factor at 0 and so fixed (set_miti_bounds.gms l. 765-767: its upper
    bound is 10 x the start); data_MSact {(member state, luClass): level} (p_sharClim's completion with all land is
    for a class its member state has: ARTIF in most units, settlement having no JRC climate areas). Returns
    calc_lulucf_carbon's parameters plus "p_CN", "data_CORF" and the inputs the rows read."""
    from capri_mod.data.definitions import capri_set
    from capri_mod.environmental.equations.calc_lulucf_carbon import LulucfSets, calc_lulucf_carbon, data_CORF_t
    units = tuple(units)
    inputs = inputs or read_inputs()
    sets = sets or LulucfSets.load()
    MSact = capri_set("MS")
    corf = data_CORF_t(inputs["corf_coco2"], MSact, capri_set("crfLst"))
    inp = dict(inputs, data_t=dict(data_t or {}), data_bas=dict(data_bas or {}), data_CORF=corf,
               data_MSact=dict(data_MSact or {}))
    out = calc_lulucf_carbon(inp, units, MSact, r_ragg_member_states(units), sets,
                             p_calcLulucfForReport=p_calcLulucfForReport)
    out["p_CN"] = {u: inputs["p_CN"][u] for u in units if u in inputs["p_CN"]}
    out["data_CORF"] = corf
    # read by the supply model's rows from the inputs (bioMassPerHa_, SOCFactor_)
    out["p_biomassJrc"], out["p_SOCfactorJRC"] = inputs["p_biomassJrc"], inputs["p_SOCfactorJRC"]
    return out


_SUPPLY_COEF: Dict[tuple, dict] = {}


def supply_coefficients() -> Dict[str, object]:
    """supply_call()'s parameters for every regional unit with CAPRI's land-use change data, at CAPRI's 2030 land use
    (environment/luc_2030.csv: ARAC, FRUN, GRAS, and GRSLND at its initial class, as the supply call's "Y" and "BAS"
    data; the member states' classes the sums of their units'), cached per data directory and base year. The rows'
    coefficients of the regional NLP under a GLUC price (capri_mod/supply/regional_nlp/luc.py); with them the rows
    give CAPRI's reported items at its reference (capri_mod/tests/test_lulucf_rows.py). Returns {"coef": the
    parameters, "levels_y": {unit: {ARAC, FRUN, GRAS, CROP, GRSLND: 1000 ha}}} (the rows' conditions at "Y")."""
    from collections import defaultdict
    from capri_mod.data.definitions import capri_set
    from capri_mod.data.inputs import current
    inp = current()
    key = (str(getattr(inp, "root", "")), str(getattr(inp, "base_year", "")))
    if key in _SUPPLY_COEF:
        return _SUPPLY_COEF[key]
    t = inp.csv(_sim_name("luc_{SIMY}.csv"), "environment")
    D = {u: dict(zip(g.item, g.value)) for u, g in t.groupby("capri_region")}
    ru = [str(u) for u in inp.csv("regional_units.csv", "codes", keep_default_na=False).region]
    units = [u for u in ru if u in D]
    rr = r_ragg_member_states(units)
    luClass = capri_set("luClass")
    dt, db, ms = {}, {}, defaultdict(float)
    for u in units:
        d = D[u]
        dt.update({(u, "ARAC"): d["ARAC"], (u, "FRUN"): d["FRUN"], (u, "GRAS"): d["GRAS"], (u, "GRSLND"): d["INIGRS"]})
        db[(u, "GRSLND")] = d["INIGRS"]
        for c in luClass:
            ms[(rr[u][0], c)] += d.get(c, 0.0)
    out = {"coef": supply_call(units, data_t=dt, data_bas=db, data_MSact=ms, inputs=read_inputs(inp)),
           "levels_y": {u: {k: float(D[u][k]) for k in ("ARAC", "FRUN", "GRAS", "CROP", "GRSLND")} for u in units}}
    _SUPPLY_COEF[key] = out
    return out


def p_globWarmPot(gas: str) -> float:
    """CAPRI's p_globWarmPot of a LULUCF gas (AR4: the model's GWP_CH4 and GWP_N2O, CO2 1; sim_ini_21730's values
    for CO2BIO ... N2OBUR are these)."""
    from capri_mod.params import param
    return {"CO2": 1.0, "CH4": float(param("GWP_CH4")), "N2O": float(param("GWP_N2O"))}[gas[:3]]


def unit_accounts(unit: str, coef: Mapping, v_actLevl_luc: Mapping[str, float], levels: Mapping[str, float],
                  idle: Optional[Mapping[str, float]] = None, sets=None,
                  levels_y: Optional[Mapping[str, float]] = None) -> Dict[str, object]:
    """CAPRI's LULUCF rows (capri_mod/supply/equations/supply_model/lulucf.py) for one unit at its solution.

    coef: supply_call()'s parameters; v_actLevl_luc {lucpos: 1000 ha} the LUC estimation's transitions (per year for
    a change); levels {FRUN, ARAC, GRAS, CROP, GRSLND: 1000 ha} the land types and the final classes; idle {CROP,
    GRSLND: v_Miti(iHisCr | IHISGR) x (1 - QEmitt)}, the idled histosols' share. The variables CAPRI fixes at the
    coefficients (supply/set_miti_bounds.gms l. 760-772) take them; the agricultural classes' biomass CO2, soil carbon
    factors and grassland's soil carbon are the rows' values at the solution. levels_y: the levels at "Y" for the rows'
    conditions (CAPRI's DATA(r, .., "LEVL", "Y")), by default levels; the values may be CasADi expressions (the regional
    NLP under a GLUC price, capri_mod/supply/regional_nlp/luc.py), the conditions then on levels_y. Returns the gases
    (kt) by CAPRI's item, GLUC (kt CO2-eq; without CO2SEQ, GWPCO2SEQ_'s) and the per-ha values of the transitions."""
    from capri_mod.data.definitions import capri_pairs, capri_set
    from capri_mod.supply.equations.supply_model import lulucf as L
    CLIMZONE = capri_set("climzone")
    luClassAgr, luClassMain = capri_set("luClassAgr"), capri_set("luClassMain")
    LUC3 = capri_pairs("LUC_fromLU_toLU1")
    noLUCagr, mainluc = set(capri_set("noLUCagr")), set(capri_set("mainluc"))
    to_cls = capri_pairs("luc_to_luClass")
    gluc = [g for a, g in capri_pairs("GASrep_TO_GHGS") if a == "GLUC"]
    ly = levels if levels_y is None else levels_y
    ls = L.LANDSHARE_(levels, None if levels_y is None else levels_y)
    # v_BioHisBur: CAPRI's coefficients, the agricultural classes' CO2BIO from bioMassPerHa_ (l. 760-762)
    bhb = {(it, c): v for (r, it, c), v in coef["p_BioHisBur"].items() if r == unit}
    agr = [c for c in luClassAgr if bhb.get(("CO2BIO", c)) and ly.get(c)]
    bhb.update(L.bioMassPerHa_(coef["p_biomassJrc"], coef["p_sharClimLuJRC"], ls, unit, CLIMZONE, agr))
    # v_soilCarbon: CAPRI's SOC per ha, grassland's from socGrslnd_ (l. 771-776)
    psc = {(cz, c, it): v for (r, cz, c, it), v in coef["p_soilCarbon"].items() if r == unit}
    vsc = {(cz, c): v for (cz, c, it), v in psc.items() if it == "SOC"}
    vsc.update(L.socGrslnd_(psc, ls, CLIMZONE))
    # v_SOCfactor: CAPRI's factors, the agricultural classes' from SOCFactor_ where the variable has a range (l. 765-767)
    vf = {(c, cz): v for (r, c, cz), v in coef["p_SOCfactor"].items() if r == unit}
    free = [(c, cz) for (c, cz), v in vf.items() if c in luClassAgr and v and psc.get((cz, c, "climSh"))]
    vf.update(L.SOCFactor_(coef["p_SOCfactorJRC"], ls, unit, free))
    bio = L.GWPCO2BIOlucpos_(bhb, LUC3, noLUCagr)
    soi = L.GWPCO2SOIlucpos_(vsc, vf, psc, LUC3, noLUCagr, mainluc, luClassMain, CLIMZONE)
    e = {"CO2BIO": L.GWPCO2BIO_(v_actLevl_luc, bio), "CO2SOI": L.GWPCO2SOI_(v_actLevl_luc, soi)}
    e["N2OSOI"] = L.GWPN2OSOI_(e["CO2SOI"], coef["p_CN"].get(unit, 0.0))
    e["CO2BUR"] = L.GWPCO2BUR_(v_actLevl_luc, bhb)
    e["CH4BUR"] = L.GWPCH4BUR_(v_actLevl_luc, bhb)
    e["N2OBUR"] = L.GWPN2OBUR_(v_actLevl_luc, bhb)
    e["CO2HIS"] = L.GWPCO2HIS_(v_actLevl_luc, ls, bhb, to_cls, idle or {})
    e["CH4HIS"] = L.GWPCH4HIS_(v_actLevl_luc, ls, bhb, to_cls, idle or {})
    e["GLUC"] = L.GWPLUC_(e, {g: p_globWarmPot(g) for g in gluc}, gluc)
    return {"emissions": e, "co2bio_per_ha": bio, "co2soi_per_ha": soi, "landshare": ls}


def report_call(units: Iterable[str], data_t: Mapping, data_luc: Mapping, data_MSact: Mapping,
                idle: Optional[Mapping] = None, inputs: Optional[Dict[str, dict]] = None, sets=None) -> Dict[str, dict]:
    """CAPRI's report call of calc_lulucf_carbon.gms (reports/sol_simy.gms l. 1684-1700: t the simulation year,
    p_calcLulucfForReport = 1, the simulation's DATA), whose data cube gives CAPRI's reported LULUCF items.

    data_t {(unit, cols): level} the simulation's land types and classes (GRAS, GRSLND, ARAC, FRUN, CROP, ...);
    data_luc {unit: {lucpos: 1000 ha}} the transitions (per year for a change); data_MSact {(member state, luClass):
    level}; idle {unit: {CROP | GRSLND: share idled x (1 - QEmitt)}}. Returns {unit: {"GROF": {gas: Gg}, "total":
    {(gas, lucpos): Gg}, "perUnit": {(gas, lucpos): kg per ha}}}, the "CAPRI" source with GLUC and GCO2. CRPCRP's and
    GRSGRS's soil carbon (CO2SEQ, reports/calc_cbalance.gms) is not in it."""
    from capri_mod.data.definitions import capri_pairs, capri_set
    from capri_mod.environmental.equations import calc_lulucf_carbon_report as R
    units = tuple(units)
    inputs = inputs or read_inputs()
    coef = supply_call(units, data_t=data_t, data_bas={}, data_MSact=data_MSact, inputs=inputs, sets=sets,
                       p_calcLulucfForReport=1)
    CLIMZONE, LUCpos, LUC, noLUC = capri_set("climzone"), capri_set("LUCpos"), capri_set("LUC"), capri_set("noLUC")
    LUC3, mainluc, ghgburn = capri_pairs("LUC_fromLU_toLU1"), set(capri_set("mainluc")), set(capri_set("ghgburn"))
    frm = {lp for lp, c in capri_pairs("luc_from_luClass") if c == "FORE"}
    to = {lp for lp, c in capri_pairs("luc_to_luClass") if c == "FORE"}
    carbAgg = capri_pairs("carbAgg_TO_GHGS")
    gwp = {g: p_globWarmPot(g) for _, g in carbAgg}
    ext = capri_set("ghgsLulucfext")
    rr = r_ragg_member_states(units)
    out = {}
    for u in units:
        dl = data_luc.get(u, {})
        bhb = {(it, c): v for (r, it, c), v in coef["p_BioHisBur"].items() if r == u}
        e_pu = {c: v for (r, c), v in coef["p_emis_CO2BIO_perUnit"].items() if r == u}
        psc = {(cz, c, it): v for (r, cz, c, it), v in coef["p_soilCarbon"].items() if r == u}
        socf = {(c, cz): v for (r, c, cz), v in coef["p_SOCfactor"].items() if r == u}
        ipcc = R.p_emis_CO2BIO_total_IPCC(e_pu, dl, LUC3, LUC)
        soi = R.p_emis_CO2SOI_total_IPCC(psc, socf, dl, LUC3, mainluc, CLIMZONE)
        ipcc.update({("CO2SOI", lp): v for lp, v in soi.items()})
        ipcc.update({("N2OSOI", lp): v for lp, v in R.p_emis_N2OSOI_total_IPCC(soi, coef["p_CN"].get(u, 0.0)).items()})
        ipcc.update(R.p_emis_histosol_total_IPCC(bhb, float(coef["p_landshare"].get((u, "grassland", "anyClimZone"),
                                                                                    0.0)), dl, LUC3,
                                                 (idle or {}).get(u, {})))
        # p_dataCrf at the simulation year: its "Y" values (sol_simy.gms l. 1692-1693)
        crf = R.p_emis_CO2BIO_total_CRF(inputs["p_dataCrf"], dl, rr[u], LUC, noLUC, "Y")
        crf.update(R.p_emis_burning_total_CRF(bhb, dl, ghgburn))
        cf, ct = bhb.get(("CO2BIOfrom", "corf"), 0.0), bhb.get(("CO2BIOto", "corf"), 0.0)
        tot = R.p_dataInfoSource_CAPRI(ipcc, crf, cf, ct, LUC, frm, to, ghgburn)
        pu = R.p_dataInfoSource_CAPRI(R.p_emis_perUnit(ipcc, dl), R.p_emis_perUnit(crf, dl), cf, ct, LUC, frm, to,
                                      ghgburn)
        tot = R.p_dataInfoSource_carbAgg(tot, carbAgg, gwp, LUCpos)
        pu = R.p_dataInfoSource_carbAgg(pu, carbAgg, gwp, [lp for lp in LUCpos if dl.get(lp)])
        out[u] = {"GROF": R.p_dataInfoSource_GROF(tot, LUCpos, ext), "total": tot, "perUnit": pu}
    return out


#: the LULUCF items of the run's results (CAPRI's GROF items of ghgsLulucf, kt of the gas; GLUC kt CO2-eq)
RESULT_ITEMS = ("CO2BIO", "CO2BIOfrom", "CO2BIOto", "CO2SOI", "N2OSOI", "CO2BUR", "CH4BUR", "N2OBUR", "CO2HIS", "CH4HIS",
                "GLUC")


def idle_histosol_shares(res, histosol_row) -> Dict[str, float]:
    """v_Miti.l(iHisCr | IHISGR, fallow, N2OHIS) x (1 - QEmitt) of a unit at its solution: the idled histosol area
    (res.histosol_fallow, 1000 ha; supply/abatement.py) over the histosol area CAPRI's idleHisto_ relates it to
    (supply_model.gms l. 2284-2295: the share x CROP for cropland, the share x GRSLND x v_landshare(GRAS) = the share x
    GRAS for grassland). QEmitt is 0 in the Green Deal runs (histosol.csv; refpol_endotech); where the option has no
    MaxShare it is not there (0)."""
    F = getattr(res, "histosol_fallow", None) or {}
    lt = getattr(res, "land_types", None) or {}
    fin = (getattr(res, "luc", None) or {}).get("final", {})
    out = {}
    for cls, key, area in (("CROP", "crop", float(fin.get("CROP", 0.0) or 0.0)),
                           ("GRSLND", "grass", float(lt.get("GRAS", 0.0) or 0.0))):
        f = float(F.get(key, 0.0) or 0.0)
        sh = float(histosol_row.get(f"share_{key}", 0.0) or 0.0) if histosol_row is not None else 0.0
        mx = histosol_row.get(f"maxshare_{key}") if histosol_row is not None else None
        if f > 0 and sh > 0 and area > 0 and mx is not None and mx == mx and float(mx) > 0:
            out[cls] = f / (sh * area)
    return out


def lulucf_results(supply_results: Mapping, inputs: Optional[Dict[str, dict]] = None):
    """CAPRI's reported LULUCF items per unit at the run's solution (report_call: reports/sol_simy.gms l. 1684-1700),
    from the units' land-use change estimation (res.luc: the transitions and the final classes; environmental/luc.py),
    their land types and the idled histosols. Returns a DataFrame unit x RESULT_ITEMS (kt; GLUC kt CO2-eq), or None
    without a unit with transitions. Not in it: CO2SEQ, the remaining cropland's and grassland's sequestration that
    CAPRI's report adds to CO2SOI and GLUC (reports/calc_cbalance.gms l. 773-776; KNOWN_ISSUES K189)."""
    from collections import defaultdict
    import pandas as pd
    units = [u for u, res in (supply_results or {}).items() if (getattr(res, "luc", None) or {}).get("transitions")]
    if not units:
        return None
    from capri_mod.data.inputs import current
    from capri_mod.data.inputs import sim_name as _sim_name
    hist = current().csv(_sim_name("histosol_{SIMY}.csv"), "environment", required=False)   # the run's year (K253)
    hist = hist.set_index("region") if hist is not None else None
    rr = r_ragg_member_states(units)
    data_t, data_luc, ms, idle = {}, {}, defaultdict(float), {}
    for u in units:
        res = supply_results[u]
        luc = res.luc
        lt = getattr(res, "land_types", None) or {}
        for k in ("ARAC", "FRUN", "GRAS"):
            if k in lt:
                data_t[(u, k)] = float(lt[k])
        for c, v in (luc.get("final") or {}).items():
            data_t[(u, c)] = float(v)
            ms[(rr[u][0], c)] += float(v)
        data_luc[u] = {k: float(v) for k, v in luc["transitions"].items()}
        idle[u] = idle_histosol_shares(res, hist.loc[u] if hist is not None and u in hist.index else None)
    rep = report_call(units, data_t, data_luc, ms, idle, inputs=inputs)
    return pd.DataFrame({u: {k: rep[u]["GROF"].get(k, 0.0) for k in RESULT_ITEMS} for u in units}).T
