"""MarketModule: the bilateral market solve (calibration of the bilateral system, the Newton/Anderson loop, tariff-rate quotas).

Part of capri_mod.market.market_module.MarketModule (a mixin); moved out of market_module.py on 24 October 2026
without changing the code. CAPRI references are in the methods' docstrings."""

import numpy as np
import pandas as pd
from scipy.optimize import fsolve  # noqa: F401
from dataclasses import dataclass, field
from typing import Dict, Optional, List, Tuple

from capri_mod.params import param, param_table
from capri_mod.settings import setting, current as _settings
from capri_mod.data.definitions import (
    MARKET_COMMODITIES, ALL_TRADE_REGIONS,
)
from capri_mod.data.definitions import MS_CODE
from capri_mod.market.equilibrium import MarketEquilibrium  # noqa: F401
from capri_mod.market.state import MarketStateMixin



def _trq_warn(sc, what, nrm):
    """The quotas' inner Newton (_bilateral_inner_trq) stopped at its last finite point: a warning naming the commodity
    (KNOWN_ISSUES K231)."""
    import warnings as _w
    _w.warn(f"market: {getattr(sc, 'name', '?')}'s trade system with its quotas stopped at {what} (residual {nrm:.3g}); "
            "its last finite point kept (KNOWN_ISSUES K231)", RuntimeWarning)

class BilateralSolveMixin(MarketStateMixin):
    """MarketModule methods for the bilateral market solve (calibration of the bilateral system, the Newton/Anderson loop, tariff-rate quotas)."""

    #: acceleration of the bilateral market's outer steps (_solve_bilateral): "anderson" (Anderson mixing over the last
    #: MARKET_AA_MEMORY steps of the fixed-point map log r -> log new; CAPRI's group and full-system stages serve the
    #: same purpose: the cross-product links a product-by-product step sees only between steps) or None (damped steps
    #: alone). Same equations and stopping rule (every relative residual < tol): the path changes, not the equilibrium.
    market_acceleration = setting("market.acceleration")
    MARKET_AA_MEMORY = setting("market.aa_memory")

    def _bilateral_raw(self):
        """Uncalibrated bilateral systems for the market year (data['market_year'], else the base year)."""
        from capri_mod.market.bilateral import BilateralCommodity
        inp = self._inp()
        year = self._market_year()
        cached = getattr(self, "_bilat_raw_cache", None)
        if cached is not None and cached[0] == year:
            return cached[1]
        sfx = ""                                        # the EU as CAPRI's two market regions (build_bilateral_market)
        if not inp.exists(f"bilateral_flows_{year}{sfx}.csv"):
            year = int(inp.base_year)
        if not inp.exists(f"bilateral_flows_{year}{sfx}.csv"):
            self._bilat_raw_cache = (year, {})
            return {}
        fl = inp.csv(f"bilateral_flows_{year}{sfx}.csv")
        rg = inp.csv(f"bilateral_regions_{year}{sfx}.csv")
        # CAPRI's p_rhoArm1 and p_rhoArm2 per market region and commodity (the importing region's; arm/market1.gms's
        # 8 and 10 where CAPRI sets none)
        rho = {(t.commodity, t.region): (float(t.rho1), float(t.rho2))
               for t in inp.csv("armington_rho.csv", keep_default_na=False).itertuples(index=False)}
        R = list(self.regions)
        ix = {r: i for i, r in enumerate(R)}
        n = len(R)
        out = {}
        for c, g in fl.groupby("commodity"):
            if c not in self.commodities:
                continue
            X0, a, b, a0, tc = (np.zeros((n, n)) for _ in range(5))
            if "tc" not in g.columns:
                raise ValueError(f"bilateral_flows_{year}{sfx}.csv has no transport cost column tc: rerun "
                                 "tools/build/build_bilateral_market.py")
            for t in g.itertuples(index=False):
                i, j = ix.get(t.importer), ix.get(t.exporter)
                if i is None or j is None:
                    continue
                X0[i, j] += t.q_kt
                if i != j:
                    a[i, j], b[i, j], a0[i, j], tc[i, j] = t.a, t.b, t.a0, t.tc
            pm = rg[rg.commodity == c].set_index("region")["pmrk"]
            Pd0 = np.array([float(pm.get(r, np.nan)) for r in R])
            fill = float(np.nanmedian(Pd0)) if np.isfinite(Pd0).any() else 1.0
            has_p = np.isfinite(Pd0) & (Pd0 > 0)
            Pd0 = np.where(has_p, Pd0, fill)
            out[c] = BilateralCommodity(c, R, X0, a, b, a0, Pd0,
                                        np.array([rho.get((c, r), (8.0, 10.0))[0] for r in R]),
                                        np.array([rho.get((c, r), (8.0, 10.0))[1] for r in R]), tc=tc, pmrk_data=has_p)
        # CAPRI's bilateral tariff-rate quotas of every importer, per pair of policy blocks (tools/build/
        # build_bilateral_market.py build_trq; docs/dev/MARKET_TRQ_PORT.md)
        if inp.exists(f"bilateral_trq_{year}.csv"):
            tq = inp.csv(f"bilateral_trq_{year}.csv", keep_default_na=False)
            for c, g in tq.groupby("commodity"):
                sc = out.get(c)
                if sc is None:
                    continue
                qs = []
                for t in g.itertuples(index=False):
                    rows = [ix[x] for x in str(t.importer_regions).split("|") if x in ix]
                    cols = [ix[x] for x in str(t.exporter_regions).split("|") if x in ix]
                    if not rows or not cols:
                        continue
                    qs.append(dict(rows=np.array(rows), cols=np.array(cols), Q=float(t.quota_kt), Q0=float(t.quota_kt),
                                   ta_pref=float(t.ta_pref), dta=float(t.ta_mfn) - float(t.ta_pref),
                                   ts_pref=float(t.ts_pref), dts=float(t.ts_mfn) - float(t.ts_pref),
                                   importer=str(t.importer), exporter=str(t.exporter), regime=str(t.regime), glob=None))
                if qs:
                    sc.trq_quotas = qs
        # CAPRI's global quotas (TRQImports_, tarAdValW_, tarSpecW_; build_trq_global): the flows from exporters
        # without a bilateral quota and without free trade pay the global rates; the bilateral quotas' overfill enters
        # the global imports and, where the global quota has the rate, their rate is the smaller of the two (ncpcm)
        if inp.exists(f"bilateral_trq_global_{year}.csv"):
            tg = inp.csv(f"bilateral_trq_global_{year}.csv", keep_default_na=False)
            for t in tg.itertuples(index=False):
                sc = out.get(t.commodity)
                if sc is None:
                    continue
                rows = [ix[x] for x in str(t.importer_regions).split("|") if x in ix]
                if not rows:
                    continue
                gl = sc.trq_globals = sc.trq_globals or []
                bil = [k for k, q in enumerate(sc.trq_quotas or ()) if q["importer"] == str(t.importer)]
                excl = set(rows) | {ix[x] for x in str(t.free_regions).split("|") if x in ix}
                for k in bil:
                    excl |= {int(j) for j in sc.trq_quotas[k]["cols"]}
                cover = np.zeros((n, n), dtype=bool)
                cols = [j for j in range(n) if j not in excl]
                cover[np.ix_(rows, cols)] = True
                tam, tap, tsm, tsp = (float(t.ta_mfn), float(t.ta_pref), float(t.ts_mfn), float(t.ts_pref))
                g = dict(rows=np.array(rows), Q=float(t.quota_kt), Q0=float(t.quota_kt), ta_pref=tap, dta=tam - tap,
                         ts_pref=tsp, dts=tsm - tsp, cover=cover, bil=bil, importer=str(t.importer),
                         has_ta=(tam > 0 or tap > 0) and tap < tam, has_ts=(tsm > 0 or tsp > 0) and tsp < tsm)
                gl.append(g)
                for k in bil:
                    if sc.trq_quotas[k]["regime"] == "with_global":
                        sc.trq_quotas[k]["glob"] = len(gl) - 1
        # CAPRI's entry prices and flexible levies (build_border_measures): they replace the specific tariff
        if inp.exists(f"border_measures_{year}.csv"):
            bm = inp.csv(f"border_measures_{year}.csv", keep_default_na=False)
            bp = inp.csv(f"border_pairs_{year}.csv", keep_default_na=False)
            # the pairs whose own specific tariff cuts the flexible levy (CAPRI's FlexLevy_ cuts at v_tarSpec of the
            # pair, arm/market_model.gms l. 3258-3268): a preference of 0 (the EU's sugar from the LDCs) where
            # p_doubleZero has none (KNOWN_ISSUES K282); the measure's DATA TARS elsewhere
            lp = (inp.csv(f"border_levy_pairs_{year}.csv", keep_default_na=False)
                  if inp.exists(f"border_levy_pairs_{year}.csv") else None)
            for t in bm.itertuples(index=False):
                sc = out.get(t.commodity)
                if sc is None:
                    continue
                rows = [ix[x] for x in str(t.importer_regions).split("|") if x in ix]
                excl = set(rows) | {ix[x] for x in str(t.free_regions).split("|") if x in ix}
                cols = [j for j in range(n) if j not in excl]
                if not rows or not cols:
                    continue
                b = sc.border = sc.border or dict(kind=np.zeros((n, n), int), price=np.zeros((n, n)),
                                                  tars=np.zeros((n, n)), fac=np.ones((n, n)), pref=np.zeros((n, n)),
                                                  quota=np.full((n, n), -1))
                ixb = np.ix_(rows, cols)
                live = sc.X0[ixb] > 0
                b["kind"][ixb] = np.where(live, 1 if t.kind == "entry_price" else 2, b["kind"][ixb])
                b["price"][ixb], b["tars"][ixb] = float(t.price), float(t.tars)
                if t.kind == "flex_levy" and lp is not None:
                    for u in lp[(lp.importer == t.importer) & (lp.commodity == t.commodity)].itertuples(index=False):
                        cj = [ix[x] for x in str(u.exporter_regions).split("|") if x in ix and ix[x] not in excl]
                        if cj:
                            b["tars"][np.ix_(rows, cj)] = float(u.tars)
                if t.kind == "entry_price":
                    for u in bp[(bp.importer == t.importer) & (bp.commodity == t.commodity)].itertuples(index=False):
                        cj = [ix[x] for x in str(u.exporter_regions).split("|") if x in ix]
                        if not cj:
                            continue
                        b["fac"][np.ix_(rows, cj)] = float(u.entry_fac)
                        b["pref"][np.ix_(rows, cj)] = float(u.pref_trig)
                    for k, q in enumerate(sc.trq_quotas or ()):
                        if q["regime"] == "entry_price" and q["importer"] == t.importer:
                            ixq = np.ix_(q["rows"], q["cols"])
                            b["quota"][ixq] = k
                            if q["ts_pref"] > 0:                 # tarSpecIfEntryPrice_: TsPref where the quota has one
                                b["tars"][ixq] = q["ts_pref"]
        if inp.exists("policy_blocks.csv"):
            pb = inp.csv("policy_blocks.csv", keep_default_na=False)
            blk = {}
            for t in pb.itertuples(index=False):
                if t.region in ix:
                    blk.setdefault(str(t.block), []).append(ix[t.region])
            for sc in out.values():
                if not sc.border:
                    continue
                kind = sc.border["kind"]
                pairs = []
                for bi in blk.values():
                    for bj in blk.values():
                        ii, jj = np.array(bi), np.array(bj)
                        sub = kind[np.ix_(ii, jj)] > 0
                        w = sc.X0[np.ix_(ii, jj)] * sub
                        if sub.any() and w.sum() > 0 and (len(ii) > 1 or len(jj) > 1):
                            pairs.append((ii, jj, w))
                sc.border["pairs"] = pairs
        for sc in out.values():
            if sc.trq_quotas or sc.trq_globals:
                sc.trq_base()
            sc.border_base()
        self._bilat_raw_cache = (year, out)
        return out

    def _tariff_adds(self, trade_scenario) -> dict:
        """{commodity: [(importer rows, points of ad valorem tariff added)]} of a trade scenario
        {"tariff_change": {region: {commodity: points}}} (PolicyScenario.tariff_changes). A region is a market region
        of the model, or "EU" / "EU27" for the EU's external tariff (its trade blocks' rows together)."""
        tc_ = (trade_scenario or {}).get("tariff_change") or {}
        R = list(self.regions)
        out = {}
        for reg, changes in tc_.items():
            if reg in ("EU", "EU27", "EU27yr19") or reg in self.EU:
                rows = [R.index(x) for x in self.EU if x in R]
            elif reg in R:
                rows = [R.index(reg)]
            else:
                raise ValueError(f"tariff change for {reg!r}: not a market region of the model")
            for comm, pts in (changes or {}).items():
                out.setdefault(comm, []).append((rows, float(pts)))
        return out

    def _eu_rows_ix(self):
        """Row index of the EU market region (one), or the list of the EU trade blocks' rows (None: no EU)."""
        R = list(self.regions)
        rows = [R.index(r) for r in self.EU if r in R]
        if not rows:
            return None
        return rows[0] if len(rows) == 1 else rows

    def _bilateral_ratio_frame(self, value=1.0) -> pd.DataFrame:
        return pd.DataFrame(value, index=list(self.regions), columns=list(self.commodities), dtype=float)

    def _dom0(self) -> pd.DataFrame:
        d0 = getattr(self, "_dom0_cache", None)
        if d0 is None:
            d0 = self.domestic_prices(self.world_prices_base)
            self._dom0_cache = d0
        return d0

    def _bilateral_calibrate(self) -> None:
        """The bilateral market calibrated once per run at CAPRI's own 2030 market supply, every region's (the EU's and
        Norway's included), as CAPRI calibrates its market at the calibration point (CAPRI's market calibration; arm/prep_market.gms
        cal_cnst_terms, recalibrate_commitments): CAPRI's flows and demand at the calibration point. Raw milk, the one
        market product without bilateral trade, is not traded in CAPRI: each region's raw milk is cleared in its own
        dairy block (DairyNQ_, ProcMargM_, FatsProtBal_ per market region), at CAPRI's 2030 marketed milk
        (_capri_milk_point); there is no world balance and no calibration factor for it (K165: the world pool and its
        non-EU use factor bounded to [0.2, 5], register DEP-5 and DEP-31, removed 17 November 2026). The supply models do not enter the calibration; only the supply side follows them each iteration. (Until
        8 November 2026 a second form, market.demand_calibration = "supply", calibrated the demand to the supply models'
        output in every baseline iteration: register DEP-5, removed.)"""
        import copy as _copy
        raw = self._bilateral_raw()
        R = list(self.regions)
        # non-EU base production of the bilateral commodities: CAPRI's (domestic sales + exports)
        for c, sysc in raw.items():
            prod = sysc.X0.sum(axis=0)
            for i, r in enumerate(R):
                if r not in self.EU:
                    self.par.base_production.at[r, c] = float(prod[i])
        # non-EU crushing at CAPRI's cake production of the market year
        over = {}
        for (r, sd), prm in (self._crush_params() or {}).items():
            if r in self.EU:
                continue
            o, ck = self.CRUSH_CHAINS[sd]
            # the cake, or the oil where CAPRI records no cake from the crush (BGD soybeans, THAI sunflower)
            for prod_, y_ in ((ck, prm["yc"]), (o, prm["yo"])):
                if prod_ in raw and y_ > 0:
                    q = float(self.par.base_production.at[r, prod_]) / y_
                    if q > 0:
                        over[(r, sd)] = q
                    break
        self.par.crush_q0_override = over
        self._crush_cache = None
        # raw milk is the only market product without bilateral trade (its regions' dairy blocks clear it); any
        # other would have no equation that sets its price
        nobil = [c for c in self.commodities if c not in raw and c != "MILK"]
        if nobil:
            raise ValueError(f"market: products without bilateral trade other than raw milk: {nobil}")
        # CAPRI's own supply: the market's base tables as read (calibration.py _calibrate_baseline: CAPRI's 2030 flows
        # and regions), raw milk at CAPRI's marketed milk; the supply models do not enter the calibration, nor do the
        # units outside a run on a subset (K83: CAPRI's tables already hold the whole EU; their base output is added
        # back for the solve)
        exogenous_supply = None
        _x_saved = self.seen.eu_excluded_base
        self.seen.eu_excluded_base = None
        self._capri_milk_point()
        base_supply = self.par.base_production.copy()
        self._align_eu_crush_products(base_supply)
        one = self._bilateral_ratio_frame()
        dom0 = self._dom0()
        sysd = {}
        for _pass in range(2):
            S = self.supply_response(self.world_prices_base, exogenous_supply, region_ratio=one, crush_dom=dom0)
            sysd = {}
            for c, sysc in raw.items():
                sc = _copy.deepcopy(sysc)
                sc.calibrate(S[c].reindex(R).fillna(0.0).values)
                sysd[c] = sc
                for i, r in enumerate(R):
                    self.par.base_consumption.at[r, c] = float(sc.D0[i])
                if c in self.CRUSH_CHAINS:
                    if self.par.eu_aligned_use is None:
                        self.par.eu_aligned_use = {}
                    for _rg in self.EU:
                        self.par.eu_aligned_use.setdefault(_rg, {})[c] = float(sc.D0[R.index(_rg)])
            self._crush_cache = None
            self._align_eu_crush_products(base_supply)
        # the demand functions carry terms that are not 1 at the calibration point (EU feed use follows the
        # current herds, crushing, biofuels): base consumption is rescaled so that use at the reference prices
        # is exactly the closure's D0
        for _k in range(4):
            Dt = self.demand_response(dom0, self.world_prices_base)
            worst = 0.0
            for c, sc in sysd.items():
                for i, r in enumerate(R):
                    d = float(Dt.at[r, c])
                    if d > 1e-9 and sc.D0[i] > 0:
                        f = float(sc.D0[i]) / d
                        worst = max(worst, abs(f - 1.0))
                        self.par.base_consumption.at[r, c] = float(self.par.base_consumption.at[r, c]) * f
            if worst < 1e-12:
                break
        # the regions whose CAPRI exports exceed their base supply (scaled to it, BilateralCommodity.calibrate):
        # recorded for the runs' metadata and warned
        self.calibration_bound_hits = {"export_share": {
            c: list(sc.export_cap_hits) for c, sc in sysd.items() if getattr(sc, "export_cap_hits", None)}}
        _h = self.calibration_bound_hits
        if _h["export_share"]:
            import warnings as _w
            _w.warn(f"market calibration bounds reached: CAPRI's exports above the base supply for {_h['export_share']}",
                    RuntimeWarning)
        for sc in sysd.values():
            sc.trq_base()                               # each quota's sigma at the calibrated base flows
            sc.border_base()
        self.par.bilat = sysd
        self.seen.eu_excluded_base = _x_saved
        self.sv.bilat_last_r = None
        self.sv.bilat_local_el = None

    def _bilateral_eval(self, r: pd.DataFrame, exogenous_supply, trade_scenario=None):
        """Full model response at producer price ratios r: supply, demand, consumer price ratios, residuals.

        CAPRI's PMrk_: the market price of a region without production of a bilateral commodity (pmrk_cells) is its
        Armington price plus the calibrated margin; it is set here, in r itself (the caller's frame), from the
        Armington prices at r, before supply and use read the prices (a region without domestic sales has an
        Armington price independent of its own market price)."""
        sysd = self.par.bilat
        dom0 = self._dom0()
        pcache = {}
        tadd = self._tariff_adds(trade_scenario)
        for c, sc in sysd.items():
            m = sc.pmrk_cells()
            if m.any() and c in r.columns:
                rc = r[c].values.astype(float)
                _, _, PA, _ = sc.prices(rc, sc.import_prices(rc, tadd.get(c)))
                r[c] = np.where(m, sc.pmrk_ratios(PA), rc)
        PAr = r.copy()
        for c, sc in sysd.items():
            rc = r[c].values
            p = sc.import_prices(rc, tadd.get(c))
            _, _, PA, _ = sc.prices(rc, p)
            PAr[c] = PA / sc.PA0
            pcache[c] = p
        dp = dom0.reindex(index=r.index, columns=r.columns) * PAr
        world = self.world_prices_base * self._bilateral_world_index(r)
        self.ev.bilat_ratio_now = r
        # CAPRI's crushing margin (ProcMargO_, arm/market_model.gms): the seed at its Armington price (v_Arm1Price),
        # oil and cake at their producer prices (v_prodPrice); KNOWN_ISSUES K54-4
        cpd = dp
        if self.CRUSH_CHAINS:
            cpd = dp.copy()
            _oc = sorted({x for oc in self.CRUSH_CHAINS.values() for x in oc if x in r.columns})
            d0r = dom0.reindex(index=r.index, columns=_oc)
            cpd[_oc] = d0r * r[_oc]
        self.ev.crush_prices_now = cpd
        # CAPRI's FeedBal_ (audit M3): each non-EU region's feed energy price at these prices, used by its feed
        # functions (demand_response) and its market supply functions (supply_response); the dairy blocks' raw milk
        # price of the latest evaluation (the block is solved inside supply_response)
        _wl = self.ev.dairy_world_last or {}
        _wp = self._dairy_world_params() or {}
        _mr = {g: 1.0 + float(v["z"][_wp[g]["iM"]]) for g, v in _wl.items() if g in _wp and "z" in v}
        self.ev.fede_now = self.noneu_fede(PAr, r, _mr, self.land_by_type(self.ev.land_now))
        if self._noneu_land_params():
            # CAPRI's market land block: the rents that clear each non-EU region's land market at these
            # prices, simultaneous with FeedBal_ (FEDE moves the land demand, the rents the animal output): solved in
            # turn until both settle (the land solve from the latest rents)
            _wl = self.ev.dairy_world_last or {}
            _wp = self._dairy_world_params() or {}
            _mr = {g: 1.0 + float(v["z"][_wp[g]["iM"]]) for g, v in _wl.items() if g in _wp and "z" in v}
            land = self.ev.land_now
            _prev = land
            # under a price on the market regions' GLUC (lulucf_market, capri_mod/market/lulucf.py) each land solve
            # takes the GLUC cost per ha of the land types in the rents at its fixed point with the land
            # (noneu_land_gluc_solve; CAPRI: simultaneous in m_globMarket; register DEP-44)
            _gtol = float(_settings().get("market.lulucf_tol"))
            _nit = 50 if not getattr(self.seen, "gluc_tax_noneu", None) else int(_settings().get("market.lulucf_max_iter"))
            for _ in range(_nit):
                new, ggap = self.noneu_land_gluc_solve(r, _mr, self.ev.fede_now, start=land)
                gap = max((float(np.max(np.abs(v - (land or {}).get(k, 0.0)))) for k, v in new.items()), default=0.0)
                land = new
                fe = self.noneu_fede(PAr, r, _mr, self.land_by_type(land))
                fgap = max((abs(v - (self.ev.fede_now or {}).get(k, 1.0)) for k, v in fe.items()), default=0.0)
                self.ev.fede_now = fe
                ltol, ftol = 1e-10, 1e-13
                # the rents' change relative to the rent (at least EUR 1 per ha)
                _P = self._noneu_land_params()
                grel = max((float(np.max(np.abs(v - (_prev or {}).get(k, 0.0))
                                         / np.maximum(np.abs(_P[k]["rent0"][_P[k]["free"]]), 1.0)))
                            for k, v in land.items()), default=0.0)
                if self.ev.gluc_cost_now is not None:
                    # under the GLUC price the rents carry the cost's round-off: their test relative to the rent at
                    # market.lulucf_tol, as the cost's
                    gap = grel
                    # ... and the feed energy ratios, which the rents move, at their own floor (market.lulucf_fede_tol)
                    ltol, ftol = _gtol, float(_settings().get("market.lulucf_fede_tol"))
                _prev = land
                if gap < ltol and fgap < ftol and ggap < _gtol:
                    break
            else:
                if grel < _gtol and fgap < float(_settings().get("market.lulucf_fede_tol")) and ggap < _gtol:
                    # the rents and the feed energy ratios stopped at their round-off floors above the tests without a
                    # GLUC price (KNOWN_ISSUES K231: the battery's milk -90%, the ratios at 1.8e-12 against 1e-13, the
                    # rents at 4.7e-10 EUR per ha against 1e-10), within the tests the loop takes under the price (the
                    # rents relative to the rent at market.lulucf_tol, the ratios at market.lulucf_fede_tol): kept, with
                    # a warning
                    import warnings as _w
                    _w.warn(f"market: the land markets and the feed energy ratios settled at their round-off floor "
                            f"(rents {gap:.3g} EUR per ha, {grel:.3g} of the rent; feed energy {fgap:.3g}; the tests "
                            f"{ltol:.3g} and {ftol:.3g}), kept (KNOWN_ISSUES K231)", RuntimeWarning)
                else:
                    raise RuntimeError("market: the land markets, the feed energy balances and the GLUC cost per ha did "
                                       f"not settle together (last changes: rents {gap:.3g}, feed energy {fgap:.3g}, "
                                       f"GLUC cost {ggap:.3g}, worst region {getattr(self, '_gluc_worst', (None,))[0]})")
            self.ev.land_now = land
        try:
            S = self.supply_response(world, exogenous_supply, region_ratio=r, crush_dom=dp)
            D = self.demand_response(dp, world)
        finally:
            self.ev.crush_prices_now = None
        self._apply_feed_byproduct_supply(S)
        # the market-clearing residuals of the bilateral commodities; raw milk has none here: each region's dairy
        # block clears it (K165)
        F = {}
        for c, sc in sysd.items():
            F[c] = sc.residual(S[c].values, D[c].values, r[c].values, pcache[c])
        # MarketPriceAgg_'s weights for the border measures of an aggregate exporter block: this evaluation's supply
        # and use, read by the next evaluation's import prices (one evaluation behind, the same at a solution; the
        # joint system, market_system_ad, has them in place)
        for c, sc in sysd.items():
            if sc.border and any(len(jj) > 1 for _, jj, _ in (sc.border.get("pairs") or ())):
                sc.mpagg_SD = (S[c].reindex(sc.regions).fillna(0.0).to_numpy(dtype=float),
                               D[c].reindex(sc.regions).fillna(0.0).to_numpy(dtype=float))
        return S, D, PAr, F, pcache

    def _bilateral_world_index(self, r: pd.DataFrame) -> pd.Series:
        """World price index per commodity: exporters' price ratios weighted by their base exports (bilateral
        commodities). Raw milk has no world price (it is not traded; each region's dairy block prices it): its index is
        1, so its regional premium over the index is the region's raw milk price ratio itself (K165)."""
        out = pd.Series(1.0, index=self.commodities)
        sysd = self.par.bilat or {}
        for c in self.commodities:
            if c in sysd:
                sc = sysd[c]
                e = (sc.X0 * sc._off).sum(axis=0)
                if e.sum() > 0:
                    out[c] = float((e * r[c].values).sum() / e.sum())
        return out

    def _bilateral_local_el(self, r, exogenous_supply, trade_scenario):
        """Own-price response of supply and of total use per region and commodity (log-log), measured once
        per calibration by a uniform 1% price change of each commodity."""
        S0, D0, PA0, _, _ = self._bilateral_eval(r, exogenous_supply, trade_scenario)
        es = pd.DataFrame(0.0, index=r.index, columns=r.columns)
        ed = pd.DataFrame(0.0, index=r.index, columns=r.columns)
        h = 0.01
        for c in r.columns:
            r1 = r.copy()
            r1[c] = r1[c] * (1 + h)
            S1, D1, PA1, _, _ = self._bilateral_eval(r1, exogenous_supply, trade_scenario)
            with np.errstate(divide="ignore", invalid="ignore"):
                es[c] = np.where(S0[c] > 1e-6, np.log(np.maximum(S1[c], 1e-12) / S0[c]) / np.log(1 + h), 0.0)
                dpa = np.log(PA1[c] / PA0[c])
                ed[c] = np.where((D0[c] > 1e-6) & (np.abs(dpa) > 1e-9),
                                 np.log(np.maximum(D1[c], 1e-12) / D0[c]) / np.where(np.abs(dpa) > 1e-9, dpa, 1.0), 0.0)
        return es.clip(-0.5, 5.0).fillna(0.0), ed.clip(-5.0, 0.5).fillna(0.0)

    #: the trade systems' Newton keeps its Jacobian while the residual keeps falling fast (chord steps)
    TRADE_CHORD = setting("market.trade_chord")

    def _bilateral_inner(self, sc, Sk, Dk, rk, PAk, es, ed, tadd):
        """Exact solve of one commodity's trade system with supply and use log-linear around the current
        point: S_i = Sk_i (r_i / rk_i)^es_i, D_i = Dk_i (PA_i / PAk_i)^ed_i."""
        act = np.where(sc.S0 > 1e-6)[0]
        if len(act) == 0:
            return rk
        scale = np.maximum(sc.S0[act] + sc.D0[act], 1.0)

        def G(z):
            r = rk.copy()
            r[act] = np.exp(z)
            p = sc.import_prices(r, tadd)
            pre = sc.prices(r, p)                       # computed once, reused by the flows
            PA = pre[2]
            S = Sk * (r / rk) ** es
            D = Dk * (PA / PAk) ** ed
            return sc.residual(S, D, r, p, pre=pre)[act] / scale

        z = np.log(rk[act])
        if bool(_settings().get("market.exact_jacobian")) and not sc.border:
            # (a commodity under CAPRI's entry prices or flexible levies takes the default path: the exact-Jacobian system has
            # neither)
            # the exact Jacobian: the same residual and its exact Jacobian from CasADi (capri_mod/market/trade_ad.py)
            from capri_mod.market.trade_ad import trade_function, import_price_matrices
            Am, Bm = import_price_matrices(sc, tadd)
            fn = trade_function(sc, act)
            pars = [Am, Bm, Sk, Dk, rk, PAk, es, ed, scale]

            def GJ(zz):
                g_, J_ = fn(zz, *pars)
                return np.asarray(g_, float).ravel(), np.asarray(J_, float)
            g, J = GJ(z)
            for _ in range(60):
                nrm = float(np.max(np.abs(g)))
                if nrm < 1e-12:
                    break
                try:
                    dz = np.linalg.solve(J, -g)
                except np.linalg.LinAlgError:
                    dz = np.linalg.lstsq(J, -g, rcond=None)[0]
                dz = np.clip(dz, -0.5, 0.5)
                t, ok = 1.0, False
                while t > 1e-3:
                    g1, J1 = GJ(z + t * dz)
                    if float(np.max(np.abs(g1))) < nrm:
                        ok = True
                        break
                    t *= 0.5
                z = z + t * dz
                g, J = (g1, J1) if ok else GJ(z)
            out = rk.copy()
            out[act] = np.exp(z)
            return out
        g = G(z)
        J = None
        prev = None
        for _ in range(60):
            nrm = float(np.max(np.abs(g)))
            if nrm < 1e-12:
                break
            # Newton with a finite-difference Jacobian, kept while it keeps the residual falling fast (chord steps:
            # a fresh Jacobian costs one evaluation per region; same root and tolerance)
            if J is None or prev is None or nrm > 0.25 * prev or not self.TRADE_CHORD:
                m = len(z)
                J = np.empty((m, m))
                h = 1e-6
                for k in range(m):
                    zk = z.copy(); zk[k] += h
                    J[:, k] = (G(zk) - g) / h
            try:
                dz = np.linalg.solve(J, -g)
            except np.linalg.LinAlgError:
                dz = np.linalg.lstsq(J, -g, rcond=None)[0]
            dz = np.clip(dz, -0.5, 0.5)
            t = 1.0
            while t > 1e-3:
                g1 = G(z + t * dz)
                if float(np.max(np.abs(g1))) < nrm:
                    break
                t *= 0.5
            prev = nrm
            z = z + t * dz
            g = G(z)
        out = rk.copy()
        out[act] = np.exp(z)
        return out

    def _bilateral_inner_trq(self, sc, Sk, Dk, rk, PAk, es, ed, tadd):
        """One commodity's trade system solved together with its tariff-rate quotas (MARKET_IPOPT_DESIGN §7.1 step 2;
        the only form of the default solve since the setting market.trq_joint was retired on 23 November 2026), as
        CAPRI's m_globMarket holds trqSigmoidFunc_ and TRQImports_ with the prices: the unknowns are
        the supplying regions' log price ratios and, for each quota with a volume, u = the sigmoid's argument
        (sigma = 1 / (1 + exp(-u))); the equations are the market balances (supply and use log-linear around the current
        point, as _bilateral_inner) and u = clip(slope (fill / Q - 0.97)), fill from the flows' full Armington response
        at the trial prices, the quotas' rates, their entry prices and levy caps at the trial sigmas. The same equation
        as sigma = Sigmoid(...) with the same root, written in u because the sigmoid (slope 200) is nearly a step in
        sigma and linear in u. Sets the quotas' sigmas and offsets at the solution; returns the price ratios."""
        act = np.where(sc.S0 > 1e-6)[0]
        bil, glo = sc.trq_active()
        if len(act) == 0 or not (bil or glo):
            return self._bilateral_inner(sc, Sk, Dk, rk, PAk, es, ed, tadd)
        scale = np.maximum(sc.S0[act] + sc.D0[act], 1.0)
        sB0 = np.array(sc.trq_sigma, float)
        sW0 = np.array(sc.trq_sigmaW if sc.trq_sigmaW is not None else np.zeros(0), float)
        nz, nb, clip = len(act), len(bil), float(sc.TRQ_ARG_CLIP)
        slope = float(sc.TRQ_SLOPE)

        def sig_of(u):
            sB, sW = sB0.copy(), sW0.copy()
            s_ = 1.0 / (1.0 + np.exp(-u))
            sB[bil] = s_[:nb]
            sW[glo] = s_[nb:]
            return sB, sW

        def G(x):
            r = rk.copy()
            r[act] = np.exp(x[:nz])
            p = sc.import_prices(r, tadd, sig=sig_of(x[nz:]))
            pre = sc.prices(r, p)
            S = Sk * (r / rk) ** es
            D = Dk * (pre[2] / PAk) ** ed
            X, _ = sc.flows(D, r, p, pre=pre)
            return np.concatenate([(S - X.sum(axis=0))[act] / scale,
                                   (x[nz:] - sc.trq_arguments(X, (bil, glo))) / slope])

        s0 = np.clip(np.concatenate([sB0[bil], sW0[glo]]), 0.0, 1.0)
        with np.errstate(divide="ignore"):
            u0 = np.clip(np.log(s0) - np.log1p(-s0), -clip, clip)
        x = np.concatenate([np.log(rk[act]), u0])
        # step limits (log price 0.5, the sigmoid's argument its whole range): the step is scaled as a whole, so its
        # direction stays Newton's (a cap per component turns it, and the line search then finds no descent)
        cap = np.concatenate([np.full(nz, 0.5), np.full(len(u0), 2.0 * clip)])
        g = G(x)
        J = None
        prev = None
        for _ in range(60):
            nrm = float(np.max(np.abs(g)))
            if nrm < 1e-12:
                break
            if J is None or prev is None or nrm > 0.25 * prev or not self.TRADE_CHORD:
                m = len(x)
                J = np.empty((m, m))
                h = 1e-6
                for k in range(m):
                    xk = x.copy(); xk[k] += h
                    J[:, k] = (G(xk) - g) / h
            if not np.isfinite(J).all():
                # a non-finite entry of the finite-difference Jacobian (a trial point outside the functions' domain,
                # KNOWN_ISSUES K231): the last point is kept, with a warning, as the outer loop's divergence test keeps
                # its last finite point; the outer loop goes on from it
                _trq_warn(sc, "a non-finite Jacobian", nrm)
                break
            try:
                dx = np.linalg.solve(J, -g)
            except np.linalg.LinAlgError:
                try:
                    dx = np.linalg.lstsq(J, -g, rcond=None)[0]
                except np.linalg.LinAlgError:
                    _trq_warn(sc, "the least-squares step's SVD did not converge", nrm)
                    break
            dx = dx * min(1.0, float(np.min(cap / np.maximum(np.abs(dx), 1e-300))))
            t = 1.0
            while t > 1e-3:
                x1 = x + t * dx
                x1[nz:] = np.clip(x1[nz:], -clip, clip)
                g1 = G(x1)
                if float(np.max(np.abs(g1))) < nrm:
                    break
                t *= 0.5
            if not np.isfinite(g1).all():
                # the line search ended at a point with a non-finite residual (K231): the last finite point is kept
                _trq_warn(sc, "a non-finite residual on the Newton step", nrm)
                break
            prev = nrm
            x = x1
            g = g1
        out = rk.copy()
        out[act] = np.exp(x[:nz])
        sc.trq_sigma, sc.trq_sigmaW = sig_of(x[nz:])
        sc.trq_set_offsets(out)
        return out

    #: scenario change of the EU's tariff-rate quota volumes, {commodity: change in 1000 t} (PolicyScenario.
    #: trq_volume_changes, set by CAPRIModel.run; empty in a baseline run)
    trq_volume_changes: dict = {}

    def _apply_trq_volumes(self, sysd) -> None:
        """Set each of the EU's tariff-rate quotas (importer policy block EU) to its base volume plus the scenario's
        change: a commodity's change (1000 t) is spread over its quotas (one per exporter block, CAPRI's bilateral
        TrqNT) in proportion to their base volumes. The base sigma, at which the base tariffs are CAPRI's, stays at
        the base quotas (Q0)."""
        ch = dict(getattr(self, "trq_volume_changes", None) or {})
        for c, sc in (sysd or {}).items():
            qs = [q for q in (getattr(sc, "trq_quotas", None) or ()) if q["importer"] == "EU"]
            if not qs:
                continue
            tot = sum(q["Q0"] for q in qs)
            d = float(ch.get(c, 0.0))
            for q in qs:
                q["Q"] = q["Q0"] * max(0.0, 1.0 + d / tot) if (tot > 0 and d) else q["Q0"]

    def trq_commodities(self) -> list:
        """Commodities with a bilateral tariff-rate quota in CAPRI's data for the market year (any importer)."""
        return sorted(c for c, sc in (self._bilateral_raw() or {}).items() if getattr(sc, "trq_row", None) is not None)

    def _solve_bilateral(self, exogenous_supply, trade_scenario=None, tol=None, max_outer=None, verbose=False):
        """The market's equations (CAPRI's m_globMarket as ported) solved by a fixed point, not CAPRI's method: CAPRI
        solves m_globMarket as one system with CONOPT (arm/simu_market.gms); here, successive linearisation by
        commodity - the full model response (supply module output anticipated, crushing, dairy blocks, feed and
        biofuel demand) is re-evaluated each step, and each commodity's trade system solved exactly with supply and use
        log-linear in its own price around that point (the other prices held), the step damped and Anderson-
        accelerated. At convergence every balance holds, so the solution is the system's (the whole-market system, market_chain.py, checks it);
        the path, not the equilibrium, is the fixed point's."""
        _st = _settings()                                   # market.* : tolerance, rounds, damping, step clip
        if tol is None:
            tol = float(_st.get("market.tol"))
        if max_outer is None:
            max_outer = int(_st.get("market.max_iter"))
        _sclip = tuple(_st.get("market.step_clip"))
        if not self.par.market_calibrated:
            # CAPRI's form (arm/prep_market.gms l. 635-749): the behavioural functions calibrated once per run at
            # CAPRI's own 2030 market data, not at the supply models' output; then the market is solved, the baseline
            # included (no return at the reference prices): only the supply side follows the supply models
            self._bilateral_calibrate()
            self._apply_trq_volumes(self.par.bilat)
            self.par.market_calibrated = True
        sysd = self.par.bilat
        self._apply_trq_volumes(sysd)
        R = list(self.regions)
        tadd = self._tariff_adds(trade_scenario)
        r = self._bilateral_ratio_frame()
        last = self.sv.bilat_last_r
        if last is not None:
            r = last.reindex(index=r.index, columns=r.columns).fillna(1.0)
        # CAPRI's fixings of small cells are set from each solve's start (simu_calibration_to_supply.gms): none before
        # the first evaluation
        self.sv.feed_fixed = None
        self.ev.feed_q_now = {}
        if self.sv.bilat_local_el is None:
            self.sv.bilat_local_el = self._bilateral_local_el(self._bilateral_ratio_frame(), exogenous_supply, trade_scenario)
        es, ed = self.sv.bilat_local_el

        def size(c):
            if c in sysd:
                return np.maximum(sysd[c].S0 + sysd[c].D0, 1.0)
            return np.array([max(float(self.par.base_production[c].sum()), 1.0)])

        if str(_st.get("market.solver")) in ("chain", "ipopt") and last is not None:
            # the market as one system in CAPRI's form (capri_mod/market/market_chain.py); the fixed point below then
            # starts at its solution, which it confirms in its first evaluation (and continues from if it does not)
            from capri_mod.market.market_chain import chain_market_solve
            r_ = chain_market_solve(self, r, exogenous_supply, trade_scenario, str(_st.get("market.solver")))
            if r_ is not None:
                r = r_
        prev = np.inf
        damp = 1.0
        converged = False
        from capri_mod import runlog as _runlog
        _rl_s = _runlog.current()
        aa = getattr(self, "market_acceleration", None) == "anderson"
        aa_z, aa_g = [], []                                  # history: log r and log new (the map's value)
        start_levels = None
        for it in range(max_outer):
            S, D, PAr, F, pc = self._bilateral_eval(r, exogenous_supply, trade_scenario)
            if it == 0:
                # the levels at the solve's start prices (CAPRI's .L before its market solve; market.bounds_state)
                start_levels = (S.copy(), D.copy(), PAr.copy())
                if bool(_st.get("market.capri_small_cells")):
                    # CAPRI's fixed feed cells, at their start levels for the solve (feed.capri_feed_fixings); the
                    # first evaluation's feed is that level already
                    self.sv.feed_fixed = self.capri_feed_fixings(dict(self.ev.feed_q_now or {}))
            errs = {c: float(np.max(np.abs(F[c] / size(c)))) for c in F}
            err = max(errs.values())
            self._bilat_errs = errs
            _wc = max(errs, key=errs.get)
            _wi = int(np.argmax(np.abs(F[_wc] / size(_wc))))
            _wr = R[_wi] if (_wc in sysd and _wi < len(R)) else "world"
            self._bilat_worst = (_wc, _wr, float(np.asarray(F[_wc]).ravel()[_wi]),
                                 float(S.at[_wr, _wc]) if _wr in S.index else float(S[_wc].sum()),
                                 float(D.at[_wr, _wc]) if _wr in D.index else float(D[_wc].sum()))
            if getattr(self, "_debug_trace", None) is not None:
                self._debug_trace.append((it, err, max(errs, key=errs.get), damp))
            # EU tariff-rate quotas: solved with the prices (_bilateral_inner_trq), CAPRI's trqSigmoidFunc_ residual
            # at this step's flows is the convergence measure (the sequential form, the quotas one step behind the
            # prices, was the Newton-Krylov solve's alone, removed 3 December 2026)
            trq_moved = 0.0
            for c, sc in sysd.items():
                if sc.trq_row is None:
                    continue
                X, _ = sc.flows(D[c].values, r[c].values, pc[c])
                trq_moved = max(trq_moved, sc.trq_equation_gap(X))
            if verbose:
                print(f"  bilateral market iter {it}: max rel residual {err:.2e}, quota rates moved {trq_moved:.2e}")
            if _rl_s.at("solver"):
                # run.verbosity "solver": the market solve's iteration log, as the solver's in GAMS's log
                if it == 0:
                    _rl_s.solver(f"--- Executing the market solve (fixed point, tolerance {tol:g})")
                    _rl_s.solver("   Iter  Max rel residual  Product  Region            Quota moved  Damping")
                _rl_s.solver(f"  {it:5d}  {err:16.6e}  {_wc:<7}  {str(_wr):<16}  {trq_moved:11.3e}  {damp:7.3f}")
            if err < tol and trq_moved < tol:
                converged = True
                break
            prev_err = prev                                  # the previous step's residual (Anderson restart test)
            if err > prev * _st.get("market.damping_increase_threshold"):
                damp = max(_st.get("market.damping_min"), damp * _st.get("market.damping_down"))
            elif damp < 1.0 and err < prev * _st.get("market.damping_recover_threshold"):
                # the step came back under control: lengthen it again (a damping halved once stayed halved for the
                # rest of the solve, and the dairy products then crept to the tolerance in 40+ steps)
                damp = min(1.0, damp * _st.get("market.damping_up"))
            prev = err
            new = r.copy()
            for c in r.columns:
                if c in sysd:
                    rk = r[c].values
                    inner = (self._bilateral_inner_trq if sysd[c].trq_row is not None
                             else self._bilateral_inner)
                    new[c] = inner(sysd[c], S[c].values, D[c].values, rk, PAr[c].values * sysd[c].PA0,
                                   es[c].values, ed[c].values, tadd.get(c))
                # raw milk (the one product without bilateral trade): its price is each region's dairy block's
                # (K165), not an unknown of this solve; its column is left as it is
            if aa:
                z = np.log(r.to_numpy(dtype=float)).ravel()
                g = np.log(np.maximum(new.to_numpy(dtype=float), 1e-300)).ravel()
                if err > prev_err * 0.999 or not np.all(np.isfinite(g)):
                    aa_z, aa_g = [], []                      # the residual did not fall: restart from a damped step
                aa_z.append(z); aa_g.append(g)
                aa_z, aa_g = aa_z[-(self.MARKET_AA_MEMORY + 1):], aa_g[-(self.MARKET_AA_MEMORY + 1):]
                f = g - z
                if len(aa_z) > 1:
                    F = np.column_stack([(aa_g[i + 1] - aa_z[i + 1]) - (aa_g[i] - aa_z[i]) for i in range(len(aa_z) - 1)])
                    Gd = np.column_stack([aa_g[i + 1] - aa_g[i] for i in range(len(aa_z) - 1)])
                    gam = np.linalg.lstsq(F, f, rcond=None)[0]
                    zn = g - Gd @ gam
                else:
                    zn = z + damp * f
                step = np.clip(zn - z, np.log(_sclip[0]), np.log(_sclip[1]))
                r = pd.DataFrame(np.exp(z + step).reshape(r.shape), index=r.index, columns=r.columns)
            else:
                r = r * (new / r).clip(lower=_sclip[0], upper=_sclip[1]) ** damp
        if converged and str(_st.get("market.bounds")) == "capri" and str(_st.get("market.solver")) not in (
                "chain", "ipopt"):
            # CAPRI's bounds (G3.4, the project lead's decision of 16 November 2026): the fixed point's equilibrium
            # handed to the semismooth Newton on the bounded system's MCP form (market_chain "ssn"), which keeps it
            # where no bound binds and imposes the bounds where one does (CAPRI: CONOPT with widen_bounds.gms; a solver
            # departure, docs/dev/MARKET_BOUNDS_PLAN.md); the outputs evaluated at its prices
            from capri_mod.market.market_chain import chain_market_solve
            # the system reads the fixed point's equilibrium as its start (market_system_ad: sv.bilat_last_r), set
            # here for the run's first solve too
            self.sv.bilat_last_r = r.copy()
            r_ = chain_market_solve(self, r, exogenous_supply, trade_scenario, "ssn", from_equilibrium=True,
                                    start_levels=start_levels)
            if r_ is None:
                converged = False
            else:
                r = r_
                S, D, PAr, F, pc = self._bilateral_eval(r, exogenous_supply, trade_scenario)
                err = max(float(np.max(np.abs(F[c] / size(c)))) for c in F)
        self.sv.bilat_last_r = r.copy()
        self._bilat_err = err
        return r, S, D, PAr, pc, converged, it + 1

    def _solve_bilateral_equilibrium(self, exogenous_supply, trade_scenario, verbose=False, max_outer=60) -> MarketEquilibrium:
        r, S, D, PAr, pc, converged, iters = self._solve_bilateral(exogenous_supply, trade_scenario, verbose=verbose,
                                                                    max_outer=max_outer)
        if not converged:
            # never silent: the market's balances are not met (largest relative residual and its product)
            import warnings as _w
            errs = getattr(self, "_bilat_errs", {}) or {}
            worst = max(errs, key=errs.get) if errs else "-"
            _wd = getattr(self, "_bilat_worst", None)
            _wtxt = (f"; in {_wd[1]}: excess {_wd[2]:.4g} kt, supply {_wd[3]:.4g} kt, use {_wd[4]:.4g} kt"
                     if _wd and _wd[0] == worst else "")
            _w.warn(f"bilateral market did not converge in {iters} steps: largest relative residual "
                    f"{float(getattr(self, '_bilat_err', float('nan'))):.2e} ({worst}{_wtxt})", RuntimeWarning)
        sysd = self.par.bilat
        # CAPRI's welfare report (market/welfare.py) at the solution, at the prices the market's functions saw
        welfare = self._capri_welfare(r, PAr, S, D, pc)
        # and its farms' profit per product of the regions without supply models (reporting only)
        try:
            welfare_xx1 = self._welfare_agr_xx1(r)
        except Exception as _exc:                                   # a report: never stops the solve
            import warnings
            warnings.warn(f"welfare: the farms' profit per product of the non-EU regions could not be computed "
                          f"({_exc!r})")
            welfare_xx1 = None
        # RAW MILK: not traded (CAPRI); every region's raw milk price is its dairy block's (fat and protein values of
        # the products less margins, ProcMargM_ of MILK), set into the price frame here; no world price (K165)
        widx = self._bilateral_world_index(r)
        _dl = self.ev.dairy_last
        if self._dairy_params() and _dl is not None and "MILK" in r.columns and all(x in r.index for x in self.EU):
            r = r.copy()
            for _rg in self.EU:
                r.at[_rg, "MILK"] = float((_dl.get("milk_price_ratio_reg") or {}).get(_rg, _dl["price_ratio"]["MILK"]))
        # Norway's raw milk: its dairy block's price (raw milk is not traded; CAPRI ProcMargM_ per RMS)
        _wl = self.ev.dairy_world_last or {}
        for _rg in self.SUP:
            if _rg in (self.ev.sup_milk_now or {}) and _rg in _wl and "MILK" in r.columns:
                r = r.copy()
                r.at[_rg, "MILK"] = float(_wl[_rg]["price_ratio"]["MILK"])
        # the other regions with a dairy block: raw milk is cleared inside the block (ProdNQ_ MILK against
        # DairyNQ_, audit M11), so its price is the block's
        for _rg in (self.ev.world_milk_now or {}):
            if _rg in _wl and _rg in r.index and "MILK" in r.columns:
                r = r.copy()
                r.at[_rg, "MILK"] = float(_wl[_rg]["price_ratio"]["MILK"])
        #: producer price ratios (to base) of the non-EU market regions with supply models: the prices their
        #: supply models see (CAPRIModel; K56)
        self.sup_price_ratio = r.loc[[x for x in self.SUP if x in r.index]].copy()
        world = self.world_prices_base * widx
        dom0 = self._dom0()
        reported = dom0.reindex(index=r.index, columns=r.columns) * r
        wedge = dom0.reindex(index=r.index, columns=r.columns) * widx
        # the EU price farmers see: premium over the world index (model.py: signal = world ratio x premium), per EU
        # market region (eu_premium_reg) and the production-weighted EU average (eu_premium)
        self.eu_premium_reg = pd.DataFrame({_rg: (r.loc[_rg] / widx).reindex(self.commodities).fillna(1.0)
                                            for _rg in self.EU}).T
        _w = S.loc[list(self.EU)].reindex(columns=self.commodities).fillna(0.0)
        _ws = _w.sum(axis=0)
        _avg = (self.eu_premium_reg * _w).sum(axis=0) / _ws.where(_ws > 0, 1.0)
        self.eu_premium = _avg.where(_ws > 0, self.eu_premium_reg.mean(axis=0))
        self.ev.bilat_ratio_now = r
        idx = pd.MultiIndex.from_product([self.regions, self.regions], names=["exporter", "importer"])
        flows = pd.DataFrame(0.0, index=idx, columns=self.commodities)
        for c, sc in sysd.items():
            X, _ = sc.flows(D[c].values, r[c].values, pc[c])
            for i, imp in enumerate(self.regions):
                for j, exp in enumerate(self.regions):
                    if i != j and X[i, j] > 0:
                        flows.at[(exp, imp), c] = X[i, j]
        biof = None
        if self._biofuel_params() and all(x in reported.index for x in self.EU):
            _pr = {_rg: {c: float(PAr.at[_rg, c]) for c in self._biofuel_params()["share"] if c in PAr.columns}
                   for _rg in self.EU}
            biof = self.biofuel_feedstock_use(_pr)
            # biofuel markets: output, use and prices of every region (BIOF_M); first-generation output and the
            # processing margin (producer price over feedstock cost) of every EU member state
            st = self.ev.biof_state if self.biofuel_endogenous() else None
            biof["endogenous"] = st is not None
            if "DDGS" in S.columns:
                biof["ddgs"] = {"production": {r_: float(S.at[r_, "DDGS"]) for r_ in S.index},
                                "use": {r_: float(D.at[r_, "DDGS"]) for r_ in D.index},
                                "price_ratio": {r_: float(x_) for r_, x_ in r["DDGS"].items()}}
            bm = self._biofuel_market_params()
            if bm:
                biof["markets"] = {fuel: {"production": {r: float(S.at[r, fuel]) for r in S.index},
                                          "use": {r: float(D.at[r, fuel]) for r in D.index},
                                          "price_ratio": {r: float(r_) for r, r_ in r[fuel].items()}}
                                   for fuel in self.BIOFUELS if fuel in S.columns}
                if st is not None:
                    biof["member_states"] = {
                        f"{ms}|{fuel}": {"first_generation": float(st["X"].get((ms, fuel), d["x0_kt"])),
                                         "first_generation0": float(d["x0_kt"]),
                                         "margin": (float(d["ppri"]) * float(r.at[d["region"], fuel]) / st["mub"][(ms, fuel)]
                                                    if (ms, fuel) in st["mub"] else None),
                                         "margin0": float(d["pr0"]) or None}
                        for (ms, fuel), d in bm["rows"].items() if d["region"] in self.EU}
        S, D, reported, wedge, flows, world = self._with_eu_aggregate(S, D, reported, wedge, flows, world, dom0)
        if biof is not None:
            for k in ("markets",):
                for fuel, v in (biof.get(k) or {}).items():
                    for it in ("production", "use"):
                        v[it]["EU27"] = sum(v[it].get(x, 0.0) for x in self.EU)
                    v["price_ratio"]["EU27"] = float(reported.at["EU27", fuel] / dom0.loc[list(self.EU), fuel].mean()) \
                        if fuel in reported.columns else 1.0
        return MarketEquilibrium(
            dairy=self.ev.dairy_last if self._dairy_params() else None,
            luc=(self.noneu_luc(self.ev.land_now) if self.luc_market else None),
            biofuel=biof, world_prices=world, domestic_prices=reported, wedge_prices=wedge,
            production=S, consumption=D, trade_flows=flows, net_exports=S.subtract(D, fill_value=0),
            welfare=welfare, welfare_products=welfare_xx1,
            excess_demand=(D.drop(index="EU27", errors="ignore").sum()
                                            - S.drop(index="EU27", errors="ignore").sum()),
            converged=converged, iterations=iters)

    def _with_eu_aggregate(self, S, D, reported, wedge, flows, world, dom0):
        """Two EU market regions: an EU27 reporting row (CAPRI's EU27yr19 aggregate) appended to production, use,
        prices and flows - quantities summed, prices the production-weighted average of the blocks' (use-weighted
        where the EU produces none). The market's own regions are unchanged; the row is for reporting and for the
        callers that read the EU as a whole."""
        eu = list(self.EU)
        S = S.copy(); D = D.copy(); reported = reported.copy(); wedge = wedge.copy()
        S.loc["EU27"] = S.loc[eu].sum(axis=0)
        D.loc["EU27"] = D.loc[eu].sum(axis=0)
        w = S.loc[eu].where(S.loc[eu].sum(axis=0) > 0, D.loc[eu], axis=1).reindex(columns=reported.columns).fillna(0.0)
        ws = w.sum(axis=0)
        for fr in (reported, wedge):
            avg = (fr.loc[eu] * w).sum(axis=0) / ws.where(ws > 0, 1.0)
            fr.loc["EU27"] = avg.where(ws > 0, fr.loc[eu].mean(axis=0))
        # flows: extra-EU flows of the aggregate (intra-EU flows between the blocks are not EU trade)
        fl = flows.copy()
        add = {}
        for (exp, imp), row in flows.iterrows():
            e_eu, i_eu = exp in eu, imp in eu
            if e_eu and i_eu:
                continue
            if e_eu or i_eu:
                key = ("EU27" if e_eu else exp, "EU27" if i_eu else imp)
                add[key] = add.get(key, 0.0) + row
        if add:
            extra = pd.DataFrame(add).T
            extra.index = pd.MultiIndex.from_tuples(extra.index, names=fl.index.names)
            fl = pd.concat([fl, extra])
        return S, D, reported, wedge, fl, world
