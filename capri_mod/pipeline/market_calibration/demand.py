r"""M1: the calibration of the human consumption's Generalised Leontief demand system at the calibration point, per
region, as CAPRI's CAPMOD runs it in baseline mode (arm/trim_par.gms: arm/trimdem_decl.gms once, then
arm/trim_elas.gms l. 540-843 per region of RMS_CAL, all of RMS).

Inputs (labels upper case):
  DATA            {(region, col, row, point): value} of CAPRI's market data (data_market Data_CAL) with col HCON, CPRI,
                  INCE, INHA and point "BAS" or "CAL" (INCE's rows LEVL and PERCAP)
  p_demElaLit     {(region, elaType, good): value}, the literature's elasticities (global/FAO_agg_17's p_demElaLit)
  sets            RMS, RMSSUP, MAP_RR {(aggregate, member)}, XX (the market's products), XX1 (CAPRI's order), XXBiof,
                  XXGRP_XX {(group, product)}, XCERE, XMEAT
  p_calContent    {product: kcal per kg}
  p_infl, years   CAPRI's inflation rate and (base year, calibration year): p_inflationFactor = p_infl ** (Y - BAS)
                  (capmod.gms l. 680)

Departure from CAPRI (registered): CAPRI starts each region's solve from the parameters of the installation's previous
calibration where that file exists (trim_elas.gms l. 32-62 and 722-726, %fileNameToRead%); the port starts from CAPRI's
default start values, as CAPRI does without that file. Using CAPRI's stored calibration as the start would steer the
port with CAPRI's results.
"""
from __future__ import annotations

from capri_mod.pipeline.market_calibration.equations import trimdem_decl as TD
from capri_mod.pipeline.market_calibration.equations import trimdem_ini as TI
from capri_mod.pipeline.market_calibration.equations import trim_elas as TE
from capri_mod.pipeline.market_calibration.equations import trim_elas_collect_solution as TC


def trimdem_decl_once(DATA: dict, p_demElaLit: dict, sets: dict) -> dict:
    """The parts of trimdem_decl.gms run once before the regions: the regression on income and the literature's
    elasticities as the calibration takes them. Returns {"p_demElaLit", "p_nObs", "p_R2", "p_slope", "DATA_BAS"}."""
    XX = sets["XX"]
    X1G = tuple(XX) + TD.G0elem + ("INCE", "INPE")
    percap = {r: DATA.get((r, "INCE", "PERCAP", "BAS"), 0.0) for r in sets["RMS"]}
    reg = TD.regres_demela_on_income(p_demElaLit, sets["RMS"], X1G, TD.p_logIncPerCap(percap, sets["RMS"]))
    data_bas = {(r, c, w): v for (r, c, w, t), v in DATA.items() if t == "BAS" and c in ("INCE", "INHA")}
    lit, data_bas = TD.p_demElaLit_trimdem_decl(p_demElaLit, sets["RMS"], sets["RMSSUP"], sets["MAP_RR"], TD.X0(XX),
                                                data_bas, reg["p_slope"], reg["p_R2"])
    return {"p_demElaLit": lit, "p_nObs": reg["p_nObs"], "p_R2": reg["p_R2"], "p_slope": reg["p_slope"],
            "DATA_BAS": data_bas}


def calibrate_region(RMS: str, DATA: dict, decl: dict, sets: dict, p_calContent: dict, inflationFactor: float,
                     options: dict | None = None, log=None) -> dict:
    """One region's calibration at "CAL": {"p_elasDem", "p_pdGL", "p_pbGL", "p_oriElas", "solve"}."""
    XX, XX1 = sets["XX"], sets["XX1"]
    cal = {(r, c, w): v for (r, c, w, t), v in DATA.items() if t == "CAL" and r == RMS}
    pt = TE.demand_point(RMS, cal, XX, sets["XXBiof"])
    X0G = tuple(XX) + TD.G0elem + ("INPE",)
    ori = {}
    lit = decl["p_demElaLit"]
    if sum(abs(lit.get((RMS, "EXPD", g), 0.0)) for g in X0G):                   # trim_elas.gms l. 586
        y_bas = DATA[(RMS, "INCE", "LEVL", "BAS")] / DATA[(RMS, "INHA", "LEVL", "BAS")]
        upd = TE.p_DemelasLitUpd(RMS, lit, X0G, pt["valueSum"], y_bas, decl["p_slope"], decl["p_R2"], decl["p_nObs"])
        ori = TI.trimdem_ini(RMS, TD.X0(XX), TD.X_TO_GRP(XX), pt["qx"], pt["price"], pt["valueSum"],
                             pt["budgetShare"], upd, XX, XX1)
    ori = TE.p_oriElas_trim_elas(ori, pt["qx"], pt["price"], pt["budgetShare"], XX, XX1, sets["XXGRP_XX"],
                                 sets["XCERE"], sets["XMEAT"])
    st = TE.m_trimDem_start_and_bounds(pt, ori, XX1, sets["XCERE"], p_calContent, inflationFactor)
    out = TC.solve_loop_m_trimDem(st, pt, ori, p_calContent, sets["XCERE"], options, log)
    res = TE.store_demand(st["Q"], st["pos"], st)
    res["p_oriElas"] = ori
    res["solve"] = {k: out[k] for k in ("status", "objective", "max_violation", "p_nTries", "p_nInfesTrimPar", "F_moved")}
    return res
