"""The terms of CAPRI's manure pool market (manuremarket/m_mPoolMarket) per region and nutrient, from CAPRI's fertiliser
distribution results of its 2030 Green Deal baseline (priFertDist_<MS>1730defaulta.gdx, results/fert; the raw dataset
nuvolaTeam/capri-mod-raw, capri/results/fert/priFertDist_<MS>1730defaulta/, as Parquet).

Per CAPRI region r and FOUT (MANN, MANP, MANK; sets.gms FOUT_T_N: NITF, PHOF, POTF), as CAPRI computes them
(manuremarket/declare_manure_market.gms l. 466-505):
  supply_t        sum over the fertiliser groups of p_priFertDist(r, "postMode", "EXCR", FNUT, NGRP, 2030): the manure
                  nutrient distributed to the crops, t (v_fertDist is in t, supply_model.gms fertDistExcr_)
  dual_cal_eur_t  p_dualValueManureCal(r, FOUT): ManureNPK_.M at the calibration point, EUR (CAPRI's 2030 money) per t
  slope_capri     p_mPoolSupSlope = p_manPointSupElas x supply_t / dual_cal_eur_t, p_manPointSupElas = 0.01 (l. 496):
                  CAPRI's number, used by CAPRI with the excess supply in kt (v_netPutQuant, v_manureExports: 1000 t,
                  supply_model.gms e_netMTrade) and prices in EUR per t - so its excess supply responds 1000 times more
                  than the elasticity 0.01 written (supply in t, quantities in kt; docs/dev/MANURE_POOL_PORT.md)
  es_slope        slope_capri in the model's units: excess supply in t per EUR 1000 (the model's 2017 money) per t,
                  slope_capri x 1000 (kt to t) x 1000 (EUR to EUR 1000) x deflator(2030) (tools/lib/_money.py, K108)
  dual_cal        dual_cal_eur_t in the model's units, EUR 1000 (2017 money) per t: the market model's fall-back value
  base_net_export_kt  p_priorMTrade(r, "postMode", FOUT, 2030): the region's net manure export at the calibration point,
                  kt (CAPRI's p_excessSupplyFromSupMod, l. 274-275); summed by pool it gives the links CAPRI's calibration
                  uses (from the pools that export to those that import)
  base_export_kt, base_import_kt  p_manureExports, p_manureImports(r, FOUT, 2030): the region's gross manure exports and
                  imports at the calibration point, kt (the lower bounds of the regional model's trade changes: a region
                  can cut its exports or imports to zero)
  sell_slope, buy_slope  p_manureSellCostSlope, p_manureBuyCostSlope (supply/define_manure_trade_costs.gms l. 66-71:
                  50 / (GROF / 100), EUR per t per kt traded) in the model's units: EUR 1000 (2017 money) per t per t
  open_export, open_import  for a region that does not export (import) at the calibration point, the linear cost of its
                  trade column beyond the pool price's change, in the model's units (EUR 1000, 2017 money, per t):
                  CAPRI's calibrated constant p_manureSellCostConst (BuyCostConst), MAX(10, the pool price less (more)
                  the region's dual) for such a region (FINALIZE, l. 160-185), less (plus) the pool price at the
                  calibration point p_manurePoolPrice(MS, FOUT, "Y") the export earns (the import pays), as CAPRI's
                  supply model has P e - e (cs0 + cs1 e / 2) in its objective; the region's manure value enters through
                  the regional NLP's rows (fertDistExcr_ and the N rows the trade columns enter), so the column's
                  reduced cost at the calibration point is CAPRI's, cs0 + v - P; zero where the region trades that way
                  at the calibration point (its constant is calibrated to its trade, l. 187-206). An importer with a
                  dual of 297 EUR per t (ES410000, N) starts to export once its manure value falls 307 EUR per t, an
                  exporter's imports respond from the calibration point on. (Until 3 December 2026 the column carried
                  cs0 - (P - v), the reduced cost itself, so with the rows' v the first t of exports cost the dual twice:
                  ES410000 opened at a fall of 604 EUR per t; DEP-17)
  buffer, buffer_greendeal  p_mTradeAutarkyBuffer of the region's pool in the model's units (EUR 1000, 2017 money, per
                  t): CAPRI's 10 EUR per t, and in the Green Deal group 50,000 for its isolated pools (UK, MT, NO, CS, AL,
                  MO, BA, MK, KO, TUR, CY; l. 401-420), added to the trade cost of the links unused at the calibration
                  point (p_mTradeAddCost, l. 425-436)
CAPRI's trade cost terms (p_manureSellCost*, p_manureBuyCost*) enter the regional NLP (capri_mod/supply/land.py: the
slopes, the opening costs above; the constants of the trade at the calibration point follow from the model's own base
calibration, as CAPRI's FINALIZE takes them from the duals). The fixed exports to third countries
(p_manureExportsToThirdCountries(r, FOUT, "Y"), l. 142; BL230000 2 and BL250000 3 kt of N and of P2O5, none
elsewhere; until 2 December 2026 read here as given only as EU totals, which the files also hold) and the calibration's
start pool price (p_manurePoolPrice BAS) are kept in the extract for CAPRI's calibration of the pool market,
tools/build/build_manure_pool_calibration.py; the model clears the deviations from CAPRI's base trade, which holds them.

The rows the builder needs are kept in capri_data/sources/raw/capri/results/fert/manure_pool_inputs_2030.parquet, so
it rebuilds without the raw files.

    python tools/build/build_manure_pool_market.py [--year 2030 | 2040 | 2050 | 2017] [--parquet DIR | --download]
        DIR: a copy of the raw dataset's capri/ folder; --download: from the raw dataset (Hugging Face);
        neither: from the kept extract (manure_pool_inputs_<year>.parquet)
Output: capri_data/baselines/capri_ref/17<YY>/environment/manure_pool_market_<year>.csv (2040 and 2050: CAPRI's
2040 and 2050 baselines' results, priFertDist_<MS>1740defaulta and 1750, the same symbols at the year)
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from paths import baseline_data, capri_year_code  # noqa: E402  (a simulation year's folder and CAPRI's year code)
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)
import _money  # noqa: E402

#: the simulation years whose fertiliser distribution results the raw set holds (priFertDist_<CC>17<YY>defaulta)
SIMULATION_YEARS = (2030, 2040, 2050)


def out_path(year: int) -> Path:
    """The simulation year's output: baselines/capri_ref/17<YY>/environment/manure_pool_market_<year>.csv."""
    return baseline_data(year) / "environment" / f"manure_pool_market_{year}.csv"


def keep_path(year: int) -> Path:
    """The kept extract of the year's records (the builder rebuilds from it without the raw files)."""
    return DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / f"manure_pool_inputs_{year}.parquet"


#: manuremarket/declare_manure_market.gms l. 496
POINT_SUP_ELAS = 0.01
#: kt to t and EUR to EUR 1000: CAPRI's pool quantities in kt, prices in EUR per t; the model's in t and EUR 1000 per t
KT_TO_T = 1000.0
EUR_TO_KEUR = 1000.0
#: sets.gms FOUT_T_N
FOUT_T_N = {"MANN": "NITF", "MANP": "PHOF", "MANK": "POTF"}
SYMBOLS = ["p_priFertDist", "p_dualValueManureCal", "p_priorMTrade", "p_manureExports", "p_manureImports",
           "p_manureSellCostConst", "p_manureBuyCostConst", "p_manureSellCostSlope", "p_manureBuyCostSlope",
           "p_manurePoolPrice", "p_manureExportsToThirdCountries"]
#: items of the kept extract read from the cost and trade symbols: (symbol, item)
COST_ITEMS = (("p_manureSellCostConst", "sell_const"), ("p_manureBuyCostConst", "buy_const"),
              ("p_manureSellCostSlope", "sell_slope"), ("p_manureBuyCostSlope", "buy_slope"))
#: manuremarket/declare_manure_market.gms l. 418, 420: the autarky buffer (EUR per t, CAPRI's 2030 money), and the
#: isolated pools' in the Green Deal group
AUTARKY_BUFFER = 10.0
AUTARKY_BUFFER_ISOLATED_GREENDEAL = 50000.0
#: l. 404-414: CAPRI's isolated pools (in the Green Deal group), by the regions' code prefix (TUR: TR)
ISOLATED = ("UK", "MT", "NO", "CS", "AL", "MO", "BA", "MK", "KO", "TR", "CY")
REPO = "nuvolaTeam/capri-mod-raw"


def _folders(parquet: Path | None, download: bool, year: int = 2030):
    """The year's fertiliser distribution results (priFertDist_<CC>17<YY>defaulta): from a copy of the raw set's capri/
    folder, from the raw set (download), or none (the kept extract)."""
    pattern = f"priFertDist_*{capri_year_code(year)}defaulta"
    if parquet is not None:
        return sorted((parquet / "results" / "fert").glob(pattern))
    if not download:
        return []
    from huggingface_hub import snapshot_download
    p = snapshot_download(REPO, repo_type="dataset",
                          allow_patterns=[f"capri/results/fert/{pattern}/{s}.parquet" for s in SYMBOLS])
    return sorted((Path(p) / "capri" / "results" / "fert").glob(pattern))


def _extract(folders, year: int = 2030) -> pd.DataFrame:
    """CAPRI's records the builder uses, one row per region, FOUT and item (supply_t, dual_cal_eur_t,
    base_net_export_kt), at the simulation year."""
    SIMY = str(year)
    rows = []
    for f in folders:
        pf = pd.read_parquet(f / "p_priFertDist.parquet")
        pf = pf[(pf.d2.str.lower() == "postmode") & (pf.d3.str.upper() == "EXCR") & (pf.d6 == SIMY)]
        sup = pf.groupby(["d1", "d4"]).value.sum()
        du = pd.read_parquet(f / "p_dualValueManureCal.parquet")
        pm = pd.read_parquet(f / "p_priorMTrade.parquet")
        pm = pm[(pm.d2 == "postMode") & (pm.d4 == SIMY)]
        net = {(r, fo): float(v) for r, fo, v in zip(pm.d1, pm.d3, pm.value)}
        gross = {}
        for sym, it in (("p_manureExports", "base_export_kt"), ("p_manureImports", "base_import_kt")):
            g_ = pd.read_parquet(f / f"{sym}.parquet")
            g_ = g_[g_.d3 == SIMY]
            gross.update({(r, fo, it): float(v) for r, fo, v in zip(g_.d1, g_.d2, g_.value)})
        cst = {}
        for sym, it in COST_ITEMS:
            c_ = pd.read_parquet(f / f"{sym}.parquet")
            cst.update({(r, fo, it): float(v) for r, fo, v in zip(c_.d1, c_.d2, c_.value)})
        pp_ = pd.read_parquet(f / "p_manurePoolPrice.parquet")
        # the member state's pool price at the calibration point (one member state per file; Turkey's file names it
        # TU, its regions TR)
        pool = {fo: float(v) for fo, y_, v in zip(pp_.d2, pp_.d3, pp_.value) if y_ == "Y"}
        # the start value of the calibration's pool price, p_manurePoolPrice(rManPool, fout, "BAS")
        # (declare_manure_market.gms l. 284-285: CAL = BAS); the exports to third countries per region at "Y" (l. 142;
        # tools/build/build_manure_pool_calibration.py)
        pool_bas = {fo: float(v) for fo, y_, v in zip(pp_.d2, pp_.d3, pp_.value) if y_ == "BAS"}
        tc_ = pd.read_parquet(f / "p_manureExportsToThirdCountries.parquet")
        third = {(r, fo): float(v) for r, fo, y_, v in zip(tc_.d1, tc_.d2, tc_.d3, tc_.value) if y_ == "Y"}
        if len(set(pp_.d1)) != 1:
            raise SystemExit(f"{f.name}: p_manurePoolPrice of {sorted(set(pp_.d1))}, one member state expected")
        for r, fo, v in zip(du.d1, du.d2, du.value):
            rows.append([r, fo, "dual_cal_eur_t", float(v)])
            rows.append([r, fo, "supply_t", float(sup.get((r, FOUT_T_N[fo]), 0.0))])
            rows.append([r, fo, "base_net_export_kt", net.get((r, fo), 0.0)])
            for it in ("base_export_kt", "base_import_kt"):
                rows.append([r, fo, it, gross.get((r, fo, it), 0.0)])
            for _, it in COST_ITEMS:
                if (r, fo, it) not in cst:
                    raise SystemExit(f"{f.name}: no {it} for {r} {fo}")
                rows.append([r, fo, it, cst[(r, fo, it)]])
            if fo not in pool:
                raise SystemExit(f"{f.name}: no p_manurePoolPrice for {fo}")
            rows.append([r, fo, "pool_price_cal", pool[fo]])
            if fo not in pool_bas:
                raise SystemExit(f"{f.name}: no p_manurePoolPrice BAS for {fo}")
            rows.append([r, fo, "pool_price_bas", pool_bas[fo]])
            rows.append([r, fo, "third_country_kt", third.get((r, fo), 0.0)])
    return pd.DataFrame(rows, columns=["capri_region", "fout", "item", "value"])


# ---------------------------------------------------------------------------------------------------------------------
# The base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md)
# ---------------------------------------------------------------------------------------------------------------------
KEEP_BAS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / "manure_pool_inputs_bas.parquet"
OUT_BAS = DATA_DIR / "2017" / "environment" / "manure_pool_market_2017.csv"
#: the model's calibration value of manure at the base year (CAPRI's p_dualValueManureCal, ManureNPK_.M at the
#: calibration point, define_manure_trade_costs.gms l. 142-143), written by tools/run/base_year_manure_values.py
DUAL_BAS = DATA_DIR / "2017" / "environment" / "manure_value_cal_2017.csv"
#: CAPREG's 2017 excretion and UAAR (kept by tools/build/build_npk_balance_2030.py --year 2017)
NPK_BAS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / "npk_bas.parquet"
BAS_SYMBOLS = ["p_priFertDist", "p_priorMTrade", "p_manureExports", "p_manureImports", "p_manurePoolPrice",
               "p_manureExportsToThirdCountries", "p_dualValueManureCal"]


def _extract_bas(folders) -> pd.DataFrame:
    """The base year's records of every priFertDist_<CC>1730defaulta (the "BAS" records are the base year's own, the
    same in the 2040 baseline's files): supply_t (p_priFertDist postMode EXCR at "BAS", t), base_net_export_kt
    (p_priorMTrade postMode at "BAS"), base_export_kt, base_import_kt (p_manureExports, p_manureImports at "BAS"),
    pool_price (p_manurePoolPrice "BAS", which define_manure_trade_costs.gms l. 45-48 sets to 0.5 at "bas" and "y" in
    every run), third_country_kt (p_manureExportsToThirdCountries at "BAS"), per region and FOUT: the regions of
    CAPRI's supply models (%regions%, those p_dualValueManureCal is written for; its values are the baseline's and are
    not read), not the member states' aggregates of their regions."""
    rows = []
    for f in folders:
        pf = pd.read_parquet(f / "p_priFertDist.parquet")
        pf = pf[(pf.d2.str.lower() == "postmode") & (pf.d3.str.upper() == "EXCR") & (pf.d6 == "BAS")]
        sup = pf.groupby(["d1", "d4"]).value.sum()
        pm = pd.read_parquet(f / "p_priorMTrade.parquet")
        pm = pm[(pm.d2 == "postMode") & (pm.d4 == "BAS")]
        net = {(r, fo): float(v) for r, fo, v in zip(pm.d1, pm.d3, pm.value)}
        gross = {}
        for sym, it in (("p_manureExports", "base_export_kt"), ("p_manureImports", "base_import_kt")):
            g_ = pd.read_parquet(f / f"{sym}.parquet")
            g_ = g_[g_.d3 == "BAS"]
            gross.update({(r, fo, it): float(v) for r, fo, v in zip(g_.d1, g_.d2, g_.value)})
        pp_ = pd.read_parquet(f / "p_manurePoolPrice.parquet")
        pool = {fo: float(v) for fo, y_, v in zip(pp_.d2, pp_.d3, pp_.value) if y_ == "BAS"}
        pool_y = {fo: float(v) for fo, y_, v in zip(pp_.d2, pp_.d3, pp_.value) if y_ == "Y"}
        if pool != pool_y:
            raise SystemExit(f"{f.name}: p_manurePoolPrice differs at BAS and Y ({pool}, {pool_y})")
        tc_ = pd.read_parquet(f / "p_manureExportsToThirdCountries.parquet")
        third = {(r, fo): float(v) for r, fo, y_, v in zip(tc_.d1, tc_.d2, tc_.d3, tc_.value) if y_ == "BAS"}
        du = pd.read_parquet(f / "p_dualValueManureCal.parquet")
        for r, fo in sorted(set(zip(du.d1, du.d2))):
            rows.append([r, fo, "supply_t", float(sup.get((r, FOUT_T_N[fo]), 0.0))])
            rows.append([r, fo, "base_net_export_kt", net.get((r, fo), 0.0)])
            for it in ("base_export_kt", "base_import_kt"):
                rows.append([r, fo, it, gross.get((r, fo, it), 0.0)])
            rows.append([r, fo, "pool_price", pool[fo]])
            rows.append([r, fo, "third_country_kt", third.get((r, fo), 0.0)])
    return pd.DataFrame(rows, columns=["capri_region", "fout", "item", "value"])


FOUT_INV = {v: k for k, v in FOUT_T_N.items()}


def p_dualValueManureCal_eps(value: float) -> float:
    r"""CAPRI's calibration value of manure where its dual is zero (eps): 1000 (EUR per t).

    CAPRI's GAMS (supply/define_manure_trade_costs.gms l. 145-146):

        *   --- in case eps set to 1000
            p_dualValueManureCal(%regions%,fout)$(p_dualValueManureCal(%regions%,fout) eq eps) = 1000;
    """
    return 1000.0 if value == 0.0 else value


def p_manureSellCostConst(P: float, v: float, e: float, slope: float) -> float:
    r"""p_manureSellCostConst(regions, FOUT): the trade cost constant of the export, CAPRI's FINALIZE (EUR per t; P the
    pool price p_manurePoolPrice(MS, fout, "y"), v the calibration dual, e the export at calibration, kt).

    CAPRI's GAMS (supply/define_manure_trade_costs.gms l. 165-174, 187-195):

            p_manureSellCostConst(%regions%,FOUT) $ [autarkyMTrade(%regions%,FOUT)
                                                     or importerMTrade(%regions%,FOUT)]
                =  MAX(10,
                        SUM(R_RAGG(%regions%,MS),
                              p_manurePoolPrice(MS,fout,"y")
                            - p_dualValueManureCal(%regions%,fout)
                           )
                      );
        ...
            p_manureSellCostConst(%regions%,FOUT) $ exporterMTrade(%regions%,FOUT)
                =  SUM(R_RAGG(%regions%,MS),
                          p_manurePoolPrice(MS,fout,"y")
                        - p_dualValueManureCal(%regions%,fout)
                      )

                   - v_manureExports.l(%regions%,FOUT) * p_manureSellCostSlope(%regions%,FOUT);

    Reproduces CAPRI's 2030 constants of the priFertDist files exactly from their duals (4 December 2026)."""
    return (P - v - e * slope) if e > 0 else max(10.0, P - v)


def p_manureBuyCostConst(P: float, v: float, i: float, slope: float) -> float:
    r"""p_manureBuyCostConst(regions, FOUT): the import's, as p_manureSellCostConst.

    CAPRI's GAMS (supply/define_manure_trade_costs.gms l. 177-185, 199-206):

            p_manureBuyCostConst(%regions%,FOUT) $ [autarkyMTrade(%regions%,FOUT)
                                                    or exporterMTrade(%regions%,FOUT)]
                =  MAX(10,
                        SUM(R_RAGG(%regions%,MS),
                              p_dualValueManureCal(%regions%,fout)
                            - p_manurePoolPrice(MS,fout,"y")
                           )
                    );
        ...
            p_manureBuyCostConst(%regions%,FOUT) $ importerMTrade(%regions%,FOUT)
                =  SUM(R_RAGG(%regions%,MS),
                          p_dualValueManureCal(%regions%,fout)
                        - p_manurePoolPrice(MS,fout,"y")
                      )

                   - v_manureImports.l(%regions%,FOUT) * p_manureBuyCostSlope(%regions%,FOUT);
    """
    return (v - P - i * slope) if i > 0 else max(10.0, v - P)


def main_bas(download: bool) -> None:
    """The base year's pool terms (CAPRI's ex-post: FINALIZE on the base-year calibration, see the docstring)."""
    from capri_mod.supply.equations.define_manure_trade_costs import p_manureBuyCostSlope
    from capri_mod.csvio import read_csv
    if download:
        from huggingface_hub import snapshot_download
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p = snapshot_download(REPO, repo_type="dataset", local_dir=td, allow_patterns=[
                f"capri/results/fert/priFertDist_*1730defaulta/{s}.parquet" for s in BAS_SYMBOLS])
            ex = _extract_bas(sorted((Path(p) / "capri" / "results" / "fert").glob("priFertDist_*1730defaulta")))
        KEEP_BAS.parent.mkdir(parents=True, exist_ok=True)
        write_source(ex, KEEP_BAS, index=False)
        print(f"kept {KEEP_BAS.relative_to(ROOT)} ({len(ex)} rows)")
    src = read_source(KEEP_BAS)
    v = {(r, fo, it): float(x) for r, fo, it, x in zip(src.capri_region, src.fout, src["item"], src.value)}
    # CAPRI's manure supply at the base year, p_manureSupply(r, FOUT, "GROF") = sum LEVL x DATA(FOUT) x 0.001 (kt;
    # l. 58-62): CAPREG's EXCRET (kg per ha of UAAR) x UAAR / 1000 (at 2030 the dataOut's EXCRET gives CAPRI's
    # slopes within 9e-5)
    nb = read_source(NPK_BAS, keep_default_na=False)
    dat = {(r, row, col): float(x) for r, i, row, col, x in zip(nb.region, nb["item"], nb.row, nb.col, nb.value)
           if i == "DATA2"}
    if not DUAL_BAS.exists():
        raise SystemExit(f"{DUAL_BAS.relative_to(ROOT)} missing: run tools/run/base_year_manure_values.py (the model's "
                         "base-year calibration value of manure, CAPRI's p_dualValueManureCal)")
    du = read_csv(DUAL_BAS)
    money = _money.deflator(2017)
    dual = {(r, fo): float(x) * EUR_TO_KEUR * money for r, fo, x in zip(du.region, du.fout, du.dual_cal)}
    rows = []
    for (r, fo) in sorted(dual):
        d_ = p_dualValueManureCal_eps(dual[(r, fo)])
        s_ = v.get((r, fo, "supply_t"), 0.0)
        b = POINT_SUP_ELAS * s_ / d_
        grof = dat.get((r, "EXCRET", FOUT_T_N[fo]), 0.0) * dat.get((r, "UAAR", "LEVL"), 0.0) / 1000.0
        sl = p_manureBuyCostSlope(50.0, grof) if grof > 0 else 10.0      # l. 53-54: 10 where there is no manure
        ex_, im_ = v.get((r, fo, "base_export_kt"), 0.0), v.get((r, fo, "base_import_kt"), 0.0)
        p_cal = v[(r, fo, "pool_price")]
        cs = p_manureSellCostConst(p_cal, d_, ex_, sl)
        cb = p_manureBuyCostConst(p_cal, d_, im_, sl)
        o_e = 0.0 if ex_ > 0 else cs - p_cal
        o_i = 0.0 if im_ > 0 else cb + p_cal
        if o_e < -1e-6 or o_i < -1e-6:
            raise SystemExit(f"{r} {fo}: a negative opening cost ({o_e:.6g}, {o_i:.6g}): not CAPRI's calibration")
        buf = AUTARKY_BUFFER / EUR_TO_KEUR / money
        buf_gd = (AUTARKY_BUFFER_ISOLATED_GREENDEAL if r[:2] in ISOLATED else AUTARKY_BUFFER) / EUR_TO_KEUR / money
        per_t = KT_TO_T * EUR_TO_KEUR * money
        rows.append([r, fo, s_, d_, b, b * KT_TO_T * EUR_TO_KEUR * money, d_ / EUR_TO_KEUR / money,
                     v.get((r, fo, "base_net_export_kt"), 0.0), buf, buf_gd, ex_, im_, sl / per_t, sl / per_t,
                     max(o_e, 0.0) / EUR_TO_KEUR / money, max(o_i, 0.0) / EUR_TO_KEUR / money])
    with open(OUT_BAS, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["region", "fout", "supply_t", "dual_cal_eur_t", "slope_capri", "es_slope", "dual_cal",
                    "base_net_export_kt", "buffer", "buffer_greendeal", "base_export_kt", "base_import_kt",
                    "sell_slope", "buy_slope", "open_export", "open_import"])
        w.writerows(rows)
    print(f"{OUT_BAS.relative_to(ROOT)}: {len(rows)} records")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--parquet", type=Path, default=None)
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--year", type=int, default=2030, choices=(2017,) + SIMULATION_YEARS,
                    help="a simulation year (CAPRI's baseline of the year) or 2017 (the base year)")
    a = ap.parse_args()
    if a.year == 2017:
        return main_bas(a.download)
    year = a.year
    keep, out = keep_path(year), out_path(year)
    folders = _folders(a.parquet, a.download, year)
    if folders:
        ex = _extract(folders, year)
        keep.parent.mkdir(parents=True, exist_ok=True)
        write_source(ex, keep, index=False)
        print(f"extracted {len(ex)} rows from {len(folders)} files -> {keep}")
    src = read_source(keep)
    v = {(r, fo, it): float(x) for r, fo, it, x in zip(src.capri_region, src.fout, src["item"], src.value)}
    money = _money.deflator(year)
    rows = []
    for (r, fo, it) in sorted(k for k in v if k[2] == "dual_cal_eur_t"):
        d_ = v[(r, fo, it)]
        if not d_:
            # CAPRI aborts on a zero calibration dual (declare_manure_market.gms l. 501-505)
            raise SystemExit(f"{r} {fo}: zero calibration dual, CAPRI's slope undefined")
        s_ = v.get((r, fo, "supply_t"), 0.0)
        b = POINT_SUP_ELAS * s_ / d_
        buf = AUTARKY_BUFFER / EUR_TO_KEUR / money
        buf_gd = (AUTARKY_BUFFER_ISOLATED_GREENDEAL if r[:2] in ISOLATED else AUTARKY_BUFFER) / EUR_TO_KEUR / money
        # the opening cost of a trade direction the region does not use at the calibration point (FINALIZE): its
        # calibrated constant less (plus) the pool price at calibration the export earns (the import pays); the manure
        # value comes from the regional NLP's rows; zero where it trades so (calibrated with the model's base)
        ex_, im_ = v[(r, fo, "base_export_kt")], v[(r, fo, "base_import_kt")]
        p_cal = v[(r, fo, "pool_price_cal")]                       # p_manurePoolPrice(MS, FOUT, "Y"), EUR per t
        o_e = 0.0 if ex_ > 0 else v[(r, fo, "sell_const")] - p_cal
        o_i = 0.0 if im_ > 0 else v[(r, fo, "buy_const")] + p_cal
        if o_e < -1e-6 or o_i < -1e-6:
            raise SystemExit(f"{r} {fo}: a negative opening cost ({o_e:.6g}, {o_i:.6g}): not CAPRI's calibration")
        per_t = KT_TO_T * EUR_TO_KEUR * money                     # EUR per t per kt -> EUR 1000 (2017) per t per t
        rows.append([r, fo, s_, d_, b, b * KT_TO_T * EUR_TO_KEUR * money, d_ / EUR_TO_KEUR / money,
                     v.get((r, fo, "base_net_export_kt"), 0.0), buf, buf_gd, ex_, im_,
                     v[(r, fo, "sell_slope")] / per_t, v[(r, fo, "buy_slope")] / per_t,
                     max(o_e, 0.0) / EUR_TO_KEUR / money, max(o_i, 0.0) / EUR_TO_KEUR / money])
    if not rows:
        raise SystemExit("no records")
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["region", "fout", "supply_t", "dual_cal_eur_t", "slope_capri", "es_slope", "dual_cal",
                    "base_net_export_kt", "buffer", "buffer_greendeal", "base_export_kt", "base_import_kt",
                    "sell_slope", "buy_slope", "open_export", "open_import"])
        w.writerows(rows)
    print(f"{out}: {len(rows)} records (deflator {money:.6f})")


if __name__ == "__main__":
    main()
