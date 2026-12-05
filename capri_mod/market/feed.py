"""MarketModule: feed demand (the EU feed bulks per member state, the residual feeds FENI and FPRI, non-EU feed demand).

Part of capri_mod.market.market_module.MarketModule (a mixin); moved out of market_module.py on 24 October 2026
without changing the code. CAPRI references are in the methods' docstrings."""

from capri_mod.data.inputs import sim_name as _sim_name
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
from capri_mod.market.equations.market_model.processing import MaprFeed_


class FeedMixin(MarketStateMixin):
    """MarketModule methods for feed demand (the EU feed bulks per member state, the residual feeds FENI and FPRI, non-EU feed demand)."""

    #: CAPRI's feed bulk demand inside the market (arm/market_model.gms feedBlk_, l. 972-995; audit M4): each member
    #: state's bulks respond to the prices within a market solve, log-linear from the supply models' bulks at the
    #: prices they saw (the constant re-anchored every iteration, simu_calibration_to_supply.gms l. 259-275), with the
    #: elasticities measured on the supply models with the market supply Hessian (calibrate_supply.gms l. 521-560).
    #: The setting that fixed the bulks at the supply models' within a solve instead (market.feed_bulk_in_market, until
    #: 29 October 2026) was retired on 23 November 2026.
    #: CAPRI's non-EU feed demand (arm/market_model.gms FeedNQ_ and FeedBal_, l. 1018-1047; audit M3): outside the regions
    #: with supply models each behavioural region's feed is its normalised-quadratic feed function of the Arm1 prices and
    #: its feed energy price FEDE, which clears its feed energy balance against its animal output (the market supply
    #: functions, whose FEDE column moves with it). The setting that chose one constant-elasticity function per trade
    #: region and product with FEDE held instead (market.noneu_feed_nq, until 29 October 2026) was retired on
    #: 23 November 2026; p_ElasFeed remains where FeedNQ_ has no row.
    #: arm/arm_sets.gms XX_ANIM_FEED: the animal products whose output needs feed energy (CAPRI's codes)
    ANIM_FEED = ("BEEF", "PORK", "SGMT", "POUM", "EGGS", "MILK")

    def _feed_bulk_elas(self) -> dict:
        """{(member state, bulk): {product: elasticity}}: the supply models' bulk use per unit change of the product's
        price ratio (the market supply Hessian's FEEDBLK rows, per country summed to the member state) over the bulk
        at base (seen.feed_bulk_base): CAPRI's p_feedBlkElas, here in the products' prices (the bulk prices are
        functions of them, feedBlkPrice_). The young-animal and raw milk columns left out (registered). Every country
        with supply models, as CAPRI's feedBlk_ (RMSSUP): the EU's member states and the non-EU supply countries (their
        CAPRI codes: NO000000, UK000000, TUR, CS000000, ...). Until 24 November 2026 the non-EU countries were left out,
        so their bulks were fixed at their supply models' within a market solve: a cobweb on a thin market (Serbia's
        energy-rich feed, all of the Western Balkans' FENI; register DEP-54)."""
        hs = (self.par.supply_hessian or {}).get("ms") or {}
        B0 = self.seen.feed_bulk_base or {}
        ck = (id(hs), id(B0))
        c_ = getattr(self, "_fblk_elas_cache", None)
        if c_ is not None and c_[0] == ck:
            return c_[1]
        from capri_mod.data.definitions import capri_ms
        dB = {}
        for cc, h in hs.items():
            ms = capri_ms(str(cc))
            for x in h.index:
                if not str(x).startswith("FEEDBLK:"):
                    continue
                b = str(x)[8:]
                d = dB.setdefault((ms, b), {})
                for y, v in h.loc[x].items():
                    if str(y).startswith("YANI:") or y in self.NQ_PRICE_AS_SEEN or not float(v):
                        continue
                    d[y] = d.get(y, 0.0) + float(v)
        out = {k: {y: v / float(B0[k]) for y, v in d.items()} for k, d in dB.items() if float(B0.get(k, 0.0)) > 0}
        self._fblk_elas_cache = (ck, out)
        return out

    def feed_bulk_market_factor(self, prices: Dict[str, float], region: Optional[str] = None) -> Dict[tuple, float]:
        """{(member state, bulk): the bulk's change within the market solve}: exp(sum_y e_y log(r_y / r_seen_y)), r the
        region's price ratios, r_seen those its supply models saw (CAPRI's feedBlk_ with its constant at the supply
        models' bulk, audit M4); empty without the measured responses."""
        E = self._feed_bulk_elas()
        if not E:
            return {}
        sup = region is not None and region in getattr(self, "SUP", ())
        if sup:
            # a non-EU market region with supply models: its countries' bulks, against the prices its models saw
            seen = (self.seen.sup_price_seen or {}).get(region)
            ms_in = set(self.SUP_NONEU_MS.get(region, ()))
        else:
            seen = self.seen.eu_price_seen
            if isinstance(seen, pd.DataFrame):
                seen = seen.loc[region] if (region is not None and region in seen.index) else None
            ms_in = None
        out = {}
        for (ms, b), el in E.items():
            if ms_in is not None:
                if ms not in ms_in:
                    continue
            elif region is not None and self.eu_region_of_ms(ms) != region:
                continue
            ys, f = self._feedblk_factor_fn(el)
            r = np.array([float(prices.get(y, 1.0)) for y in ys])
            sv = np.array([float(seen.get(y, 1.0)) if seen is not None else 1.0 for y in ys])
            w = np.array([1.0 if (prices.get(y) is not None and ri > 0 and si > 0) else 0.0
                          for y, ri, si in zip(ys, r, sv)])
            out[(ms, b)] = float(f(r, sv, w))
        return out

    def _feedblk_factor_fn(self, el: dict):
        """(products, CasADi function) of feed_ad.feedblk_factor_function for one bulk's elasticities el (cached on el:
        _feed_bulk_elas keeps its dicts while its inputs stay)."""
        c_ = self.__dict__.setdefault("_fblk_factor_fns", {})
        hit = c_.get(id(el))
        if hit is not None and hit[0] is el:
            return hit[1], hit[2]
        from capri_mod.market.feed_ad import feedblk_factor_function
        ys = list(el)
        f = feedblk_factor_function(f"feedblk_factor_{len(c_)}", np.array([float(el[y]) for y in ys]))
        c_[id(el)] = (el, ys, f)
        return ys, f

    def _feedblk_fn(self, d: dict):
        """CasADi function of feed_ad.feedblk_function for one bulk d of _feed_bulk_params (cached on d, which the
        params' cache keeps)."""
        c_ = self.__dict__.setdefault("_fblk_fns", {})
        hit = c_.get(id(d))
        if hit is not None and hit[0] is d:
            return hit[1]
        from capri_mod.market.feed_ad import feedblk_function
        f = feedblk_function(f"feedblk_{len(c_)}", d["s"], d["rho"], d["q0"])
        c_[id(d)] = (d, f)
        return f

    @staticmethod
    def _blk_ratios(d: dict, price_ratio: Dict[str, float]) -> np.ndarray:
        """The bulk's products' price ratios (1 for a product without a model market or without a ratio)."""
        return np.array([float(price_ratio.get(c, 1.0)) if c else 1.0 for c in d["comm"]])


    def _feed_bulk_params(self) -> dict:
        """CAPRI's feed bulks of the member states (arm/market_model.gms feedBlkPrice_, feedShareEqu_;
        tools/build/build_feed_bulks.py): per (member state, bulk) the products' model commodities, 2030 feed quantities,
        value shares and the substitution elasticity; the feed share of EU use per commodity and the EU feed
        totals. {} when the files are absent."""
        cached = getattr(self, "_fbulk_cache", None)
        if cached is not None:
            return cached
        out = {}
        try:
            inp = self._inp()
            f = inp.csv(_sim_name("feed_bulks_eu_{SIMY}.csv"), keep_default_na=False)
            sh = inp.csv(_sim_name("feed_bulks_eu_share_{SIMY}.csv"))
            bulks = {}
            for (ms, b), g in f.groupby(["ms", "bulk"], sort=True):
                q0 = g["feed_kt"].astype(float).values
                v0 = q0 * g["arm1p"].astype(float).values
                comm = [c if c in self.commodities else "" for c in g["commodity"].astype(str)]
                bulks[(ms, b)] = dict(comm=comm, q0=q0, s=v0 / v0.sum(), rho=float(g["rho"].iloc[0]),
                                      prod=list(g["product"].astype(str)))
            feed0, feed0_reg = {}, {r: {} for r in self.EU}
            for (ms, b), d in bulks.items():
                reg = self.eu_region_of_ms(ms)
                for c, q in zip(d["comm"], d["q0"]):
                    if c:
                        feed0[c] = feed0.get(c, 0.0) + float(q)
                        if reg in feed0_reg:
                            feed0_reg[reg][c] = feed0_reg[reg].get(c, 0.0) + float(q)
            share = {str(r.commodity): float(r.share) for r in sh.itertuples()
                     if r.commodity in self.commodities and r.commodity in feed0}
            # per EU market region: the region's feed over its use, the EU use (file) split by CAPRI's member-state
            # use (eu_split)
            use_eu = {str(r.commodity): float(r.use_kt) for r in sh.itertuples()}
            share_reg = {}
            for reg in self.EU:
                share_reg[reg] = {}
                for c, sh_ in share.items():
                    u = use_eu.get(c, 0.0) * self.eu_split(c)[reg]
                    f = feed0_reg[reg].get(c, 0.0)
                    if u > 0 and f > 0:
                        share_reg[reg][c] = min(1.0, f / u)
            out = {"bulks": bulks, "feed0": feed0, "share": share, "feed0_reg": feed0_reg,
                   "share_reg": share_reg} if bulks else {}
            # CAPRI's 2030 total feed of each bulk, the denominator of the share its market ingredients cover in the
            # supply side's bulk price (arm/set_prices.gms l. 412; feed_bulks_grof_<year>.csv, sim_ini_21730's GROF at TRD)
            grof = {(r.ms, r.bulk): float(r.grof_kt) for r in inp.csv(_sim_name("feed_bulks_grof_{SIMY}.csv")).itertuples()} \
                if bulks else {}
            for k_, d_ in bulks.items():
                d_["grof"] = grof.get(k_)
            # Norway's bulks (CAPRI's feedBlkPrice_, feedShareEqu_ hold for every NUTS0 with supply models, RMSSUP):
            # its supply models' bulk price indices at its own market's prices, and its feed demand per product
            # following its herds, in its own market region NO000000 (KNOWN_ISSUES K56; not part of the EU's feed demand).
            # The feed share of Norway's use per commodity: CAPRI's 2030 feed over its use (HCOM + FEDM + INDM + BIOF
            # + LOSM + PRCM, feed_bulks_noneu_<year>.csv use_kt), as the EU's (feed_bulks_eu_share_<year>.csv)
            if out and inp.exists(_sim_name("feed_bulks_noneu_{SIMY}.csv")):
                pno, f0s, u0s, ms_reg = {}, {}, {}, {ms: k for k, v in self.SUP_NONEU_MS.items() for ms in v}
                tno = inp.csv(_sim_name("feed_bulks_noneu_{SIMY}.csv"), keep_default_na=False)
                for (ms, b), g in tno.groupby(["ms", "bulk"], sort=True):
                    if ms not in ms_reg:
                        continue              # a country outside the EU whose supply models are not in the run
                    q0 = g["feed_kt"].astype(float).values
                    v0 = q0 * g["arm1p"].astype(float).values
                    comm = [c if c in self.commodities else "" for c in g["commodity"].astype(str)]
                    pno[(ms, b)] = dict(comm=comm, q0=q0, s=v0 / v0.sum(), rho=float(g["rho"].iloc[0]),
                                        grof=grof.get((ms, b)), prod=list(g["product"].astype(str)))
                    rg = ms_reg.get(ms)
                    uk = g["use_kt"].astype(float).values if "use_kt" in g.columns else np.zeros(len(g))
                    for c, q, u in zip(comm, q0, uk):
                        if c and rg is not None:
                            f0s.setdefault(rg, {})[c] = f0s.setdefault(rg, {}).get(c, 0.0) + float(q)
                            u0s.setdefault(rg, {})[c] = u0s.setdefault(rg, {}).get(c, 0.0) + float(u)
                out["bulks_sup"] = pno
                out["feed0_sup"] = f0s
                out["share_sup"] = {rg: {c: min(1.0, q / u0s[rg][c]) for c, q in f0.items() if u0s[rg].get(c, 0.0) > 0}
                                    for rg, f0 in f0s.items()}
        except Exception as exc:
            raise RuntimeError(f"market: the EU feed bulk inputs could not be read ({exc!r})") from exc
        self._fbulk_cache = out
        return out

    def feed_bulk_price_ratio(self, ms: str, bulk: str, price_ratio: Dict[str, float]) -> float:
        """CAPRI's bulk price index (feedBlkPrice_) of a member state relative to the reference:
        (sum_i s_i (p_i / p_i0)^(1 - rho))^(1 / (1 - rho)), s_i the reference value shares; products without a
        model market at the reference price. 1 where the member state has no such bulk."""
        fb = self._feed_bulk_params()
        d = (fb.get("bulks") or {}).get((ms, bulk)) or (fb.get("bulks_sup") or {}).get((ms, bulk))
        if d is None:
            return 1.0
        return float(self._feedblk_fn(d)(self._blk_ratios(d, price_ratio), 1.0)[0])

    def feed_bulk_uvag_ratio(self, ms: str, bulk: str, price_ratio: Dict[str, float]) -> float:
        """CAPRI's supply-side price of a member state's feed bulk relative to its trend point (arm/set_prices.gms
        l. 394-412, the Laspeyres version; equations/set_prices.py DATA_UVAG_FEED_TRD_Y): the ingredients' Armington
        price ratios weighted by their trend point's values (ARM1P x FEDM, the bulk's value shares s), the change
        times the share of the bulk's feed its market ingredients cover (their feed over CAPRI's GROF at TRD). The
        ingredients' feed in the simulation (FOOD at Y, for CAPRI's 0.1 threshold) is the market's split of the bulk
        at these prices (feedShareEqu_, the supply models' bulk change seen.feed_bulk_index). 1 where the member state
        has no such bulk. The market's own bulk price, feedBlkPrice_ (the CES, feed_bulk_price_ratio), stays the
        market's: CAPRI's supply models read the unit value."""
        from capri_mod.market.equations.set_prices import DATA_UVAG_FEED_TRD_Y
        fb = self._feed_bulk_params()
        d = (fb.get("bulks") or {}).get((ms, bulk)) or (fb.get("bulks_sup") or {}).get((ms, bulk))
        if d is None:
            return 1.0
        if d.get("grof") is None:
            raise ValueError(f"{ms} {bulk}: no GROF at TRD in feed_bulks_grof_<year>.csv (tools/build/build_feed_bulk_grof.py)")
        rr = self._blk_ratios(d, price_ratio)
        k = float((self.seen.feed_bulk_index or {}).get((ms, bulk), 1.0))
        q_y = np.asarray(self._feedblk_fn(d)(rr, k)[1]).ravel()
        return DATA_UVAG_FEED_TRD_Y(1.0, d["s"], rr, float(np.sum(d["q0"])), float(np.sum(q_y)), float(d["grof"]))

    def eu_feed_use(self, price_ratio: Dict[str, float], region: Optional[str] = None,
                    bulk_factor: Optional[Dict[tuple, float]] = None, detail: Optional[dict] = None) -> Dict[str, float]:
        """EU feed use per model commodity (kt) from the member states' bulks at the EU price ratios (CAPRI
        feedShareEqu_): q_i = q_i0 x (B / B0) x (P_B / p_i)^rho with prices relative to the reference; B / B0 from
        the supply models (seen.feed_bulk_index, 1 before any supply result), times the bulk's response within the
        market solve (bulk_factor, feed_bulk_market_factor: CAPRI's feedBlk_, audit M4). region: only the member
        states of that EU market region (their block's prices). detail: filled with {member state: {CAPRI product:
        kt}}, the bulks' feed of each product (CAPRI's DATA(NUTS0, "FEDM", product); products without a market
        commodity included)."""
        fb = self._feed_bulk_params()
        bix = self.seen.feed_bulk_index or {}
        out = {}
        for (ms, b), d in (fb.get("bulks") or {}).items():
            if region is not None and self.eu_region_of_ms(ms) != region:
                continue
            k = float(bix.get((ms, b), 1.0)) * float((bulk_factor or {}).get((ms, b), 1.0))
            q = self._feed_fixed_q((ms, b), np.asarray(self._feedblk_fn(d)(self._blk_ratios(d, price_ratio), k)[1]).ravel())
            for c, x in zip(d["comm"], q):
                if c:
                    out[c] = out.get(c, 0.0) + float(x)
            if detail is not None:
                dm_ = detail.setdefault(ms, {})
                for p_, x in zip(d.get("prod") or (), q):
                    dm_[p_] = dm_.get(p_, 0.0) + float(x)
        return out

    def _feed_fixed_q(self, key, q):
        """The bulk's feed use q (array over its products) with CAPRI's fixed cells at their level (sv.feed_fixed, set
        by capri_feed_fixings at the solve's first evaluation; market.capri_small_cells); a NumPy array or, in the
        market system's CasADi form (use_ad.py), an SX column. Records q at the evaluation (ev.feed_q_now)."""
        fx = (self.sv.feed_fixed or {}).get(key)
        if isinstance(q, np.ndarray):
            if self.ev.feed_q_now is None:
                self.ev.feed_q_now = {}
            if fx is not None:
                q = np.where(fx[0], fx[1], q)
            self.ev.feed_q_now[key] = q.copy()
            return q
        if fx is None:
            return q
        import casadi as ca
        return ca.vertcat(*[ca.SX(float(fx[1][n])) if fx[0][n] else q[n] for n in range(int(q.shape[0]))])

    def capri_feed_fixings(self, q_start: dict) -> dict:
        """CAPRI's fixed feed cells for a market solve ({(member state, bulk): (mask, level)}): per bulk of the member
        states and of the non-EU countries with supply models, equations/simu_calibration_to_supply.v_feedQuant_fixed
        on the bulk's feed use at the solve's start (q_start, ev.feed_q_now of the first evaluation) and its 2030
        quantities q0 (CAPRI's TRD); the fixed products held at their start level for the solve."""
        from capri_mod.market.equations.simu_calibration_to_supply import v_feedQuant_fixed
        fb = self._feed_bulk_params()
        out = {}
        for part in ("bulks", "bulks_sup"):
            for key, d in (fb.get(part) or {}).items():
                q = q_start.get(key)
                if q is None:
                    continue
                m = v_feedQuant_fixed(q, d["q0"])
                if m.any():
                    out[key] = (m, np.asarray(q, float).copy())
        return out

    def sup_feed_use(self, region: str, price_ratio: Dict[str, float],
                     bulk_factor: Optional[Dict[tuple, float]] = None, detail: Optional[dict] = None) -> Dict[str, float]:
        """Feed use per model commodity (kt) of a non-EU market region with supply models (Norway, the UK, Turkey,
        the Western Balkans) from its bulks at its price ratios (CAPRI feedShareEqu_, as eu_feed_use): q_i = q_i0 x
        (B / B0) x (P_B / p_i)^rho, B / B0 from its supply models (seen.feed_bulk_index), times the bulk's response
        within the market solve (bulk_factor, feed_bulk_market_factor at the region's prices: CAPRI's feedBlk_ for
        every RMSSUP; until 24 November 2026 none, register DEP-54). detail: as eu_feed_use's."""
        fb = self._feed_bulk_params()
        bix = self.seen.feed_bulk_index or {}
        ms0 = self.SUP_NONEU_MS.get(region, ())
        out = {}
        for (ms, b), d in (fb.get("bulks_sup") or {}).items():
            if ms not in ms0:
                continue
            k = float(bix.get((ms, b), 1.0)) * float((bulk_factor or {}).get((ms, b), 1.0))
            q = self._feed_fixed_q((ms, b), np.asarray(self._feedblk_fn(d)(self._blk_ratios(d, price_ratio), k)[1]).ravel())
            for c, x in zip(d["comm"], q):
                if c:
                    out[c] = out.get(c, 0.0) + float(x)
            if detail is not None:
                dm_ = detail.setdefault(ms, {})
                for p_, x in zip(d.get("prod") or (), q):
                    dm_[p_] = dm_.get(p_, 0.0) + float(x)
        return out

    def _feed_byproduct_params(self) -> dict:
        """CAPRI's residual feeds (MaprFeed_; tools/build/build_feed_byproducts.py): per product the EU's 2030 output and
        its parent commodities' weights in the parents' food and processing use (food) or biofuel processing.
        {"products": {product: {"prod0": kt, "parts": [(commodity, use, weight)]}}, "parents": set} or {}."""
        cached = getattr(self, "_fbyp_cache", None)
        if cached is not None:
            return cached
        out = {}
        try:
            t = self._inp().csv(_sim_name("feed_byproducts_{SIMY}.csv"))
            prods = {}
            for p, g in t.groupby("product"):
                if p not in self.commodities:
                    continue
                ws = float(g["weight"].sum())                 # renormalised (the file's weights are rounded)
                prods[p] = {"prod0": float(g["prod0_kt"].iloc[0]),
                            "parts": [(str(r.commodity), str(r.use), float(r.weight) / ws) for r in g.itertuples()]}
                # per EU market region: output split by CAPRI's member-state production of the residual feed; the
                # parents' weights from the region's own food + processing (biofuel processing) use of each parent
                reg = {}
                for rg, f in self.eu_split(p, "prod_kt").items():
                    parts = []
                    for r_ in g.itertuples():
                        it = ("biof_kt",) if str(r_.use) == "biofuel" else ("hcon_kt", "proc_kt")
                        tb = self._eu_ms_balance()
                        k = (rg, str(r_.commodity))
                        vb = sum(float(tb.at[k, x]) for x in it) if k in tb.index else 0.0
                        parts.append((str(r_.commodity), str(r_.use), vb))
                    tot = sum(x for _, _, x in parts)
                    reg[rg] = {"prod0": prods[p]["prod0"] * f,
                               "parts": [(c, u, x / tot) for c, u, x in parts] if tot > 0 else prods[p]["parts"]}
                prods[p]["reg"] = reg
            if prods:
                out = {"products": prods,
                       "parents": {c for d in prods.values() for c, _, _ in d["parts"] if c in self.commodities}}
        except Exception as exc:
            raise RuntimeError(f"market: the residual feed inputs could not be read ({exc!r})") from exc
        self._fbyp_cache = out
        return out

    def eu_feed_byproduct_output(self, region: Optional[str] = None) -> Dict[str, float]:
        """EU output of the residual feeds (CAPRI MaprFeed_): prod0 x sum over the parents of weight x the
        parent's current food response (food and processing use) or biofuel feedstock use relative to the
        reference, from the last demand evaluation (1 before any). region: one EU market region (default: the
        first; with one EU region, the EU)."""
        region = region or self.EU[0]
        fp = self._feed_byproduct_params()
        fr = (self.ev.eu_food_ratio or {}).get(region, {})
        br = (self.ev.eu_biof_ratio or {}).get(region, {})
        out = {}
        for p, d in (fp.get("products") or {}).items():
            dr = (d.get("reg") or {}).get(region, d)
            x = sum(w * float((br if use == "biofuel" else fr).get(c, 1.0)) for c, use, w in dr["parts"])
            out[p] = MaprFeed_(dr["prod0"], x)                    # CAPRI's MaprFeed_ (equations/market_model)
        return out

    def _apply_feed_byproduct_supply(self, S: pd.DataFrame) -> None:
        for reg in self.EU:
            if reg not in S.index:
                continue
            for p, q in self.eu_feed_byproduct_output(reg).items():
                if p in S.columns:
                    S.at[reg, p] = max(0.0, q)

    def _noneu_feed_params(self) -> dict:
        """CAPRI's feed energy balance of the non-EU behavioural regions without supply models (audit M3;
        tools/build/build_feed_energy.py, build_noneu_feed_nq.py), per region: its trade region, the base feed per
        CAPRI product (kt) with its calories and model code, the feed function's terms in the price ratios
        ({product: {y: h_ratio}}, y a model commodity or FEDE), the base animal output (kt), the supply functions' terms
        of the animal products ({product: {y: h_ratio}}, y a model commodity, MILK or FEDE) and the feed conversion
        factors (kcal fed per kg); and the trade regions' total base feed per model commodity."""
        c = getattr(self, "_nfp_cache", None)
        if c is not None:
            return c
        inp = self._inp()
        out: dict = {"rms": {}, "totals": {}}
        for t in inp.csv(_sim_name("noneu_feed_energy_{SIMY}.csv")).itertuples(index=False):
            out["rms"][t.rms] = {"feed0": {}, "kcal": {}, "xm": {}, "terms": {}, "prod0": {}, "sterms": {}, "conv": {}}
        R = out["rms"]
        for t in inp.csv(_sim_name("noneu_feed_base_{SIMY}.csv"), keep_default_na=False).itertuples(index=False):
            d = R.get(t.rms)
            if d is None:
                continue
            d["tr"] = t.trade_region
            d["feed0"][t.capri_x] = float(t.feed_kt)
            d["kcal"][t.capri_x] = float(t.kcal_per_kg)
            d["xm"][t.capri_x] = t.x
        # CAPRI's fixing of the small feed cells at the start (at most 0.5 kt, set_start_val.gms; market.capri_small_cells,
        # equations/set_start_val.py v_feedQuant_fixed_start): no terms, so the cell keeps its level
        small = bool(_settings().get("market.capri_small_cells"))
        if small:
            from capri_mod.market.equations.set_start_val import v_feedQuant_fixed_start
        for t in inp.csv(_sim_name("noneu_feed_nq_{SIMY}.csv"), keep_default_na=False).itertuples(index=False):
            d = R.get(t.rms)
            if d is None or not t.y or (small and t.capri_x in d["feed0"]
                                        and bool(v_feedQuant_fixed_start(d["feed0"][t.capri_x]))):
                continue
            row = d["terms"].setdefault(t.capri_x, {})
            row[t.y] = row.get(t.y, 0.0) + float(t.h_ratio)
        for t in inp.csv(_sim_name("noneu_feed_conv_{SIMY}.csv")).itertuples(index=False):
            d = R.get(t.rms)
            if d is not None:
                d["conv"][t.product] = float(t.feed_conv)
                d["prod0"][t.product] = float(t.prod_kt)
        anim = set(self.ANIM_FEED)
        land = set(getattr(self, "MARKET_LAND", ()))
        for t in self._prodnq_rows(_sim_name("noneu_market_supply_nq_{SIMY}.csv")):   # less the fixed small cells
            d = R.get(t.rms)
            if d is None or t.capri_x not in anim or not t.y:
                continue
            if t.y in land:
                # the animal products' terms in the land rents (h / INPE per EUR/ha; the land market outside the EU)
                row = d.setdefault("lterms", {}).setdefault(t.capri_x, {})
                row[t.y] = row.get(t.y, 0.0) + float(t.h) / float(t.inpe)
                continue
            row = d["sterms"].setdefault(t.capri_x, {})
            row[t.y] = row.get(t.y, 0.0) + float(t.h_ratio)
        for t in inp.csv(_sim_name("noneu_feed_totals_{SIMY}.csv")).itertuples(index=False):
            out["totals"][(t.trade_region, t.x)] = float(t.feed_kt)
        self._nfp_cache = out
        return out

    def noneu_fede(self, arm_ratio: pd.DataFrame, prod_ratio: pd.DataFrame, milk_ratio: Optional[dict] = None,
                   land: Optional[dict] = None) -> dict:
        """CAPRI's FeedBal_ per non-EU behavioural region without supply models: the feed energy price (as a ratio to
        its calibration value) at which the energy of the feed used equals the energy its animal output needs,

            sum_x kcal_x feed_x(arm prices, FEDE)  =  sum_a feedConv_a prod_a(producer prices, raw milk, FEDE),

        both linear in FEDE (FeedNQ_, ProdNQ_), so solved directly. arm_ratio, prod_ratio: the trade regions' Arm1 and
        producer price ratios (regions x commodities); milk_ratio: {trade region: raw milk price ratio} of the dairy
        blocks (the latest evaluation's: the dairy block is solved after this, inside the supply response); land: the
        land markets' rent changes {CAPRI region: {land type: EUR/ha}} (noneu_land_solve), whose terms move the animal
        output.
        {region: FEDE ratio}; 1 where the balance has no FEDE response."""
        P = self._noneu_feed_params()
        mr = milk_ratio or {}
        cols = list(arm_ratio.columns)
        out = {}
        for rms, d in P["rms"].items():
            tr = d.get("tr")
            if tr is None or tr not in arm_ratio.index:
                continue
            # FeedBal_ written once in CasADi (capri_mod/market/feed_ad.py)
            f, lts = self._fedebal_fn(rms, d, cols)
            ra = arm_ratio.loc[tr].to_numpy(dtype=float)
            rp = (prod_ratio.loc[tr].reindex(cols).fillna(1.0).to_numpy(dtype=float) if tr in prod_ratio.index else ra)
            lr = (land or {}).get(rms) or {}
            star, _res = f(ra, rp, float(mr.get(tr, 1.0)), np.array([float(lr.get(u, 0.0)) for u in lts]), 1.0)
            out[rms] = float(star)
        return out

    def _fedebal_fn(self, rms, d, cols):
        """The compiled FeedBal_ of one behavioural region (feed_ad.fedebal_function), cached per region, its
        parameters and the column list: (Function, the land types of its rent terms)."""
        from capri_mod.market.feed_ad import fedebal_arrays, fedebal_function
        cache = self.__dict__.setdefault("_fedebal_cache", {})
        hit = cache.get(rms)
        if hit is None or hit[0] is not d or hit[1] != tuple(cols):
            lts = sorted({u for t in (d.get("lterms") or {}).values() for u in t})
            a = fedebal_arrays(d, cols, lts)
            hit = (d, tuple(cols), fedebal_function(f"fedebal_{rms}", a, len(cols), len(lts)), lts)
            cache[rms] = hit
        return hit[2], hit[3]

    def noneu_feed_change(self, arm_ratio: pd.DataFrame, fede: dict) -> Dict[tuple, float]:
        """{(trade region, model commodity): relative change of its feed use} from CAPRI's FeedNQ_ of its behavioural
        regions at the Arm1 price ratios and their FEDE ratios: sum of the regions' feed changes over the trade region's
        total base feed (CAPRI's, its members with supply models included, whose feed is held)."""
        P = self._noneu_feed_params()
        dF: Dict[tuple, float] = {}
        cols = list(arm_ratio.columns)
        cache = self.__dict__.setdefault("_feednq_cache", {})
        for rms, d in P["rms"].items():
            tr = d.get("tr")
            if tr is None or tr not in arm_ratio.index:
                continue
            # FeedNQ_ written once in CasADi (capri_mod/market/feed_ad.py)
            hit = cache.get(rms)
            if hit is None or hit[0] is not d or hit[1] != tuple(cols):
                from capri_mod.market.feed_ad import feednq_arrays, feednq_function
                a = feednq_arrays(d, cols)
                hit = (d, tuple(cols), feednq_function(f"feednq_{rms}", a, len(cols)) if a["rows"] else None, a["xm"])
                cache[rms] = hit
            if hit[2] is None:
                continue
            dq = np.asarray(hit[2](arm_ratio.loc[tr].to_numpy(dtype=float), float(fede.get(rms, 1.0)))).ravel()
            for xm, v in zip(hit[3], dq):
                dF[(tr, xm)] = dF.get((tr, xm), 0.0) + float(v)
        return {k: v / P["totals"][k] for k, v in dF.items() if P["totals"].get(k, 0.0) > 0}

    def _feed_demand_params(self) -> dict:
        """(region, feed commodity) -> feed share and p_ElasFeed elasticities (non-EU)."""
        cached = getattr(self, "_fdp_cache", None)
        if cached is not None:
            return cached
        out = {}
        from capri_mod.data.nested_tables import read_feed_demand
        params = read_feed_demand(self._inp().need(_sim_name("feed_demand_nonEU_{SIMY}.csv")))   # a missing file: FileNotFoundError
        try:
            for key, v in params.items():
                r, c = key.split("|")
                if r in self.regions and r not in self.EU and r != "EU27" and c in self.commodities:
                    out[(r, c)] = {"feed_share": float(v["feed_share"]),
                                   "elasticities": {k: float(x) for k, x in v["elasticities"].items() if k in self.commodities}}
        except Exception as exc:
            raise RuntimeError(f"market: the non-EU feed demand inputs could not be read ({exc!r})") from exc
        self._fdp_cache = out
        return out
