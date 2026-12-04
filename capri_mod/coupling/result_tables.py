r"""The run's result tables built from the regional results: land-use change, NPK, set-aside, labour, and the premium
outlays, member-state accounts and welfare by product (moved from capri_mod/model.py as they were, 26 November 2026).
"""
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Optional, Dict, List
import warnings
import time

from capri_mod.data.loaders import load_all_data
from capri_mod.supply.supply_module import SupplyModule
from capri_mod.supply import state as _sst   # the supply's state objects
from capri_mod.data.inputs import market_year as _mkt_year   # the market year, else the base year (K52f)
from capri_mod.data.inputs import at_sim_year as _at_sim_year
from capri_mod.market.market_module import MarketModule
from capri_mod.policy.policy_module import PolicyModule, PolicyScenario
from capri_mod.environmental.environmental_module import EnvironmentalModule
from capri_mod.utils.utils import (
    calibrate_supply_elasticities, ConvergenceTracker, ResultsReporter
)
from capri_mod.scenarios.scenarios import get_scenario, list_scenarios
from capri_mod.params import param, param_table
from capri_mod.settings import setting, tri_state, current as _settings
from capri_mod.data.definitions import MS_CODE, capri_ms, REGION_TO_COUNTRY, EU_MS_BLOCK, sup_noneu, is_eu as _is_eu
from capri_mod.data.definitions import PRICE_FOLLOWS_EU, PRICE_FOLLOWS_ALL, PRICE_FOLLOWS_SHARE, CAPRI_FEED_TRD
from capri_mod.market.equations.set_prices import DATA_UVAG_DWHE
from capri_mod.tableio import read_input
from capri_mod.policy.premium_response import merge as _merge_premium_factors   # the iterations' premium cut
from capri_mod import runlog as _runlog


def _where(exc) -> str:
    """The innermost frame of an exception's traceback (file:line in function), for the accounts' warnings."""
    import traceback
    tb = traceback.extract_tb(exc.__traceback__)
    return f"{tb[-1].filename.rsplit('/', 2)[-1]}:{tb[-1].lineno} in {tb[-1].name}" if tb else "?"


def _luc_table(supply_results):
    """Region x transition (1000 ha per year for changes, remaining in full) from the regional results, or None."""
    import pandas as pd
    rows = {r: (getattr(res, "luc", None) or {}).get("transitions") for r, res in (supply_results or {}).items()}
    rows = {r: v for r, v in rows.items() if v}
    return pd.DataFrame.from_dict(rows, orient="index") if rows else None


def _lulucf_table(supply_results, co2seq=None):
    """Region x CAPRI's reported LULUCF item (capri_mod/environmental/lulucf.py lulucf_results), or None; co2seq
    {region: GROF CO2SEQ, kt CO2} the carbon balance's sequestration, which CAPRI's report adds to CO2SOI and GLUC
    (reports/calc_cbalance.gms l. 773-776, envind/agg_gases.gms after it)."""
    try:
        from capri_mod.environmental.lulucf import lulucf_results
        t = lulucf_results(supply_results)
        if t is not None and co2seq:
            s = pd.Series({u: float(v) for u, v in co2seq.items()}).reindex(t.index).fillna(0.0)
            t["CO2SEQ"] = s
            for k in ("CO2SOI", "GLUC"):
                if k in t.columns:
                    t[k] = t[k] + s
        return t
    except Exception as _exc:          # the accounts must not stop a run: the table is then missing, with a warning
        import warnings as _w
        _w.warn(f"LULUCF accounts failed: {_exc!r} at {_where(_exc)}")
        return None


def _emission_levels(env_df, lulucf_df) -> dict:
    """{region: {"GGWP": kt CO2-eq, "GLUC": kt CO2-eq}} at the solution: CAPRI's GWPTOT_ (the environmental accounts'
    ghg_ggwp) and GWPLUC_ (the LULUCF accounts' GLUC with the carbon balance's CO2SEQ, _lulucf_table)."""
    out = {}
    for t, c, k in ((env_df, "ghg_ggwp", "GGWP"), (lulucf_df, "GLUC", "GLUC")):
        if t is not None and c in getattr(t, "columns", ()):
            for r, v in t[c].items():
                out.setdefault(str(r), {})[k] = float(v)
    return out


def _emission_tax_table(levels, taxes, ref):
    """CAPRI's report of the emission taxes per region and member state (capri_mod/income/emission_tax.py; EUR million),
    or None without a tax; a failure is warned and the table is None."""
    try:
        from capri_mod.income.eaa_ms import _units_by_ms
        from capri_mod.income.emission_tax import emission_tax_table
        return emission_tax_table(levels, taxes, ref, str(_settings().get("income.emission_tax_gwp")), _is_eu,
                                  _units_by_ms())
    except Exception as _exc:          # the accounts must not stop a run: the table is then missing, with a warning
        warnings.warn(f"emission tax report failed: {_exc!r} at {_where(_exc)}")
        return None


def _profit_net_tax(welfare_supply, emission_tax):
    """welfare_supply with CAPRI's ProfitAgrNetTax (reports/welfare.gms l. 851-855: ProfitAgr - the net tax on GWPA) per
    region where the report has the region's GWPA items (EUR million); unchanged without them."""
    if welfare_supply is None or emission_tax is None or "EAAG_emiNetTaxAgr" not in emission_tax.columns:
        return welfare_supply
    from capri_mod.market.equations.welfare import p_welfareRes_EAAG_ProfitAgrNetTax
    nt = emission_tax["EAAG_emiNetTaxAgr"]
    welfare_supply = welfare_supply.copy()
    welfare_supply["ProfitAgrNetTax"] = [p_welfareRes_EAAG_ProfitAgrNetTax(p, nt[r]) if r in nt.index else np.nan
                                         for r, p in welfare_supply["ProfitAgr"].items()]
    return welfare_supply


def _lulucf_market_table(acc):
    """Market region x the LULUCF block's items under a price on the market regions' GLUC (capri_mod/market/lulucf.py
    region_accounts at the market's last land solve): the gases' totals (kt; GLUC kt CO2-eq) and the GLUC cost per ha
    of each final class (cost_<class>, EUR per ha); None without the block (no price)."""
    if not acc:
        return None
    rows = {}
    for r, a in acc.items():
        row = {g: float(v) for g, v in a["total"].items()}
        row["GLUC"] = float(sum(a["GLUC"].values()))
        row.update({f"cost_{c}": float(v) for c, v in (a.get("cost") or {}).items()})
        rows[r] = row
    return pd.DataFrame.from_dict(rows, orient="index").fillna(0.0)


def _carbon_table(supply_results, env_df, env_module, market_module, options_on):
    """Region x the carbon balance's items at the solution (capri_mod/environmental/carbon_report.py), or None."""
    try:
        from capri_mod.environmental.carbon_report import carbon_results
        fm = getattr(getattr(market_module, "ev", None), "feed_now_ms", None) if market_module is not None else None
        return carbon_results(supply_results, env_df, env_module, fm, options_on)
    except Exception as _exc:          # the accounts must not stop a run: the table is then missing, with a warning
        import warnings as _w
        _w.warn(f"carbon balance failed: {_exc!r} at {_where(_exc)}")
        return None


def _npk_table(supply_results):
    """Long table of the NLP form's fertilisation block per region: nutrient, crop group, source, t; purchases as
    group "TOTAL", source "PURCHASE". None without the NLP form."""
    import pandas as pd
    rows = []
    for r, res in (supply_results or {}).items():
        for nut, o in (getattr(res, "fert_npk", None) or {}).items():
            rows.append(dict(region=r, nutrient=nut, ngrp="TOTAL", source="PURCHASE", t=float(o["purchase"])))
            for (g, s_), v in o.get("flows", {}).items():
                rows.append(dict(region=r, nutrient=nut, ngrp=g, source=s_, t=float(v)))
    return pd.DataFrame(rows) if rows else None


def _set_aside_table(supply_results, data):
    """CAPRI's two set-aside activities, VSET and FALL, and its obligatory set-aside ISET (SETA_, scenarios with
    set-aside rates only), per region (1000 ha; premiums million EUR), VSET and FALL the model's own
    activities since 7 November 2026 (before, the model's SETA split by CAPRI's VSET share and PMP terms, K111):
    their levels and premiums per ha (tools/build/build_labour_setaside.py, set_aside_split.csv prem_vset, prem_fall,
    the simulation year's values (prem_vset_<SIMY>) at that market year). None without the data."""
    import pandas as pd
    sa = data.get("set_aside_split")
    if sa is None:
        return None
    yr = _mkt_year(data)
    vt = f"_{yr}" if _at_sim_year(yr) else ""
    _need_year_columns(sa, ("prem_vset", "prem_fall"), vt, "set_aside_split.csv")
    rows = {}
    for r, res in (supply_results or {}).items():
        x = getattr(res, "activities", None)
        if x is None or r not in sa.index or not ("VSET" in x.index or "FALL" in x.index):
            continue
        row = sa.loc[r]
        v, f_ = (float(x.get(a, 0.0)) for a in ("VSET", "FALL"))
        pv, pf = (float(row.get(k + vt, row.get(k, 0.0)) or 0.0) for k in ("prem_vset", "prem_fall"))
        rows[r] = {"SETA": v + f_, "VSET": v, "FALL": f_, "prem_VSET": v * pv / 1000.0, "prem_FALL": f_ * pf / 1000.0,
                   # CAPRI's obligatory set-aside (SETA_, 0 without a scenario's rates; not in SETA = VSET + FALL)
                   "ISET": float(getattr(res, "iset", 0.0) or 0.0)}
    return pd.DataFrame.from_dict(rows, orient="index") if rows else None


def _need_year_columns(t, cols, vt, name) -> None:
    """Stop where a table lacks the simulation year's columns (<col>_<SIMY>) the run's year asks for: a region without a
    value keeps the base year's (the tables' rule), a table without the year's columns would give the base year's
    everywhere."""
    miss = [c + vt for c in cols if vt and c + vt not in t.columns]
    if miss:
        raise KeyError(f"{name}: no columns {miss} for the simulation year")


def _labour_table(supply_results, data):
    """CAPRI's labour accounts per region (million hours): total LABT, family LABF, paid LABP, as CAPRI's GROF =
    sum over activities of the level x labour per unit / 1000 (tools/build/build_labour_setaside.py; the simulation
    year's coefficients (<item>_<SIMY>) at that market year; VSET and FALL their own activities since 7 November 2026). None without the data."""
    import pandas as pd
    lc = data.get("labour_coef")
    if lc is None:
        return None
    yr = _mkt_year(data)
    vt = f"_{yr}" if _at_sim_year(yr) else ""
    _need_year_columns(lc, ("labt", "labf", "labp"), vt, "labour_coef.csv")
    if not isinstance(lc.index, pd.MultiIndex):
        lc = lc.reset_index().set_index(["region", "activity"]) if "activity" in lc.columns else lc
    rows = {}
    for r, res in (supply_results or {}).items():
        x = getattr(res, "activities", None)
        if x is None:
            continue
        tot = {"LABT": 0.0, "LABF": 0.0, "LABP": 0.0}
        for a, lev in x.items():
            if (r, a) not in lc.index or not (lev == lev):
                continue
            row = lc.loc[(r, a)]
            for it in tot:
                c = row.get(it.lower() + vt)
                c = row.get(it.lower()) if c is None or c != c else c
                if c is not None and c == c:
                    tot[it] += float(lev) * float(c) / 1000.0
        rows[r] = tot
    return pd.DataFrame.from_dict(rows, orient="index") if rows else None




class ResultTablesBlock:
    """CAPRIModel's premium outlays, member-state accounts and welfare by product (_feoga, _eaa_ms,
    _welfare_products)."""

    def _feoga(self, supply_results):
        """The premium outlays per member state and product at the solution and their budgets (income I4,
        capri_mod/income/feoga.py feop_by_product; EUR million), or None where they could not be computed (warned)."""
        try:
            from capri_mod.income.feoga import feop_by_product
            t = feop_by_product(supply_results, self.supply_module, self.data)
            return t if len(t) else None
        except Exception as exc:
            warnings.warn(f"feoga: the premium outlays per product could not be computed ({exc!r})")
            return None

    def _eaa_ms(self, supply_results):
        """The member states' and the regional aggregates' accounts at producer and basic prices at the solution, with
        their product aggregates (capri_mod/income/eaa_ms.py, eaa_aggregates.py; EUR million), or None where there is
        no complete member state or they could not be computed (warned)."""
        try:
            from capri_mod.income.eaa_aggregates import accounts
            return accounts(supply_results) or None
        except Exception as exc:
            warnings.warn(f"eaa_ms: the member states' accounts at producer prices could not be computed ({exc!r})")
            return None

    def _welfare_products(self, supply_results, feop, welfare_supply, market_rows=None):
        """The farms' profit and the domestic support per member state and market product at the solution, with the
        product aggregates and the market and world regions' rows (capri_mod/income/welfare_products.py,
        eaa_aggregates.py welfare_aggregates; EUR million), or None where they could not be computed (warned).
        market_rows: the farms' profit per product of the market regions without supply models (MarketEquilibrium.
        welfare_products, reports/welfare.gms l. 289-339), added before the aggregates (CAPRI's p_welfareRes holds
        both, l. 897 sums the products of every region)."""
        try:
            from capri_mod.income.welfare_products import welfare_by_product
            rents = (welfare_supply["RENT"].to_dict() if welfare_supply is not None and "RENT" in welfare_supply
                     else None)
            from capri_mod.income.eaa_aggregates import welfare_aggregates
            t = welfare_by_product(supply_results, feop, rents)
            if market_rows is not None and len(market_rows):
                m = market_rows.reindex(columns=t.columns if len(t.columns) else market_rows.columns)
                m.index = m.index.set_names(["member_state", "product"])
                t = pd.concat([t, m])
            return welfare_aggregates(t) if len(t) else None
        except Exception as exc:
            warnings.warn(f"welfare_products: the profit and support per product could not be computed ({exc!r})")
            return None
