"""CAPRI's fixings of the small production cells in the market model (arm/set_start_val.gms l. 140-141), with
market.capri_small_cells: a cell of a market supply function (ProdNQ_) whose production at the market's base is at most
0.1 kt (raw milk and the dairy products 0.01 kt, the young animals never) keeps its level. The equation is
capri_mod/market/equations/set_start_val.py V_prodQuant_fixed. The cells are those of the files of CAPRI's supply
functions the market reads:
- the non-EU market regions' (noneu_market_supply_nq_<year>.csv; SupplyMixin._noneu_nq_params, LandMarketMixin's land rent
  terms, FeedMixin's animal supply terms), except the supply-model products (CAPRI's XX_SUPPLY) of CAPRI's regions
  with supply models (Norway, the UK, Turkey, the Western Balkans), which CAPRI re-bounds before every market solve
  (arm/simu_calibration_to_supply.gms l. 395-399, overriding the fixing);
- the EU member states' (eu_market_supply_nq_<year>.csv): the products no supply model produces (EU_MARKET_SUPPLY: other oils
  and fish, not in CAPRI's XX_SUPPLY, so the per-loop bounds of arm/simu_calibration_to_supply.gms l. 395-410 leave
  their fixing in place) and the K83 term of the units outside a run on a subset (CAPRI's switched-off countries leave
  RMSSUP, so l. 140-141 applies to all their products).
The supply regions' per-loop rules (arm/simu_calibration_to_supply.gms l. 356-357, 374-379, 403-410; KNOWN_ISSUES K230;
the equations p_hessNQSupp_trd_zero and V_prodQuant_fx of capri_mod/market/equations/simu_calibration_to_supply.py),
on CAPRI's DATA(RMSSUP, "Prod", XX, "TRD") (rmssup_prod_trd_2030.csv): each CAPRI supply region's rows of the market
supply Hessian of a product with at most 0.10 kt at the trend set to 0 in the market products' prices (hess_trd_zero,
before the countries' Hessians are summed per market region), and in every market evaluation the supply-model
products of a supply region with at most 0.25 kt (and at most 0.25 kt at the trend) or at most 0 at the trend held at
that level (hess_fix_adjust: the region's rows less the fixed countries' rows of the Hessian)."""
from __future__ import annotations

from capri_mod.data.inputs import sim_name as _sim_name
from capri_mod.settings import current as _settings


class SupplyFixingsMixin:
    def _prod_fixed(self) -> frozenset:
        """The production cells CAPRI fixes, {(CAPRI region, CAPRI product)}, from the production at the market's base
        (Data_CAL PROD at CAL: noneu_market_prod_<year>.csv, tools/build/build_noneu_market_supply_nq.py, and
        eu_market_supply_base.csv, tools/build/build_eu_market_supply_nq.py); empty without market.capri_small_cells.
        The supply-model products (XX_SUPPLY, from CAPRI's MPACT, PACT_TO_O and CAP_TO_TRD, arm/arm_sets.gms l. 771-773)
        of the non-EU regions with supply models (rmssup) are left to CAPRI's per-loop rules (hess_fix_adjust, K230).
        The files' rows carry no young animals (the builders leave them out), so xxOmYani is false for each. Raw milk's
        own-price term is the dairy block's (capri_mod/market/dairy.py), which has no fixing: a fixed raw milk cell
        stops the run (none at the 2030 base: raw milk is above 0.01 kt wherever it is produced)."""
        if not bool(_settings().get("market.capri_small_cells")):
            return frozenset()
        c = getattr(self, "_prod_fixed_cache", None)
        if c is not None:
            return c
        from capri_mod.data.definitions import capri_pairs, capri_set
        from capri_mod.market.equations.set_start_val import V_prodQuant_fixed
        mlk = set(capri_set("MLK"))
        mpact = set(capri_set("MPACT"))
        o_ = {o for p, o in capri_pairs("PACT_TO_O") if p in mpact}
        xx_supply = {x for r, x in capri_pairs("CAP_TO_TRD") if r in o_}
        inp = self._inp()
        cells = [(t.rms, t.capri_x, float(t.prod_kt)) for t in inp.csv(_sim_name("noneu_market_prod_{SIMY}.csv")).itertuples(index=False)
                 if not (int(t.rmssup) and t.capri_x in xx_supply)]
        cells += [(t.ms, t.capri_x, float(t.prod_cal))
                  for t in inp.csv(_sim_name("eu_market_supply_base_{SIMY}.csv")).itertuples(index=False)]
        out = frozenset((r, x) for r, x, q in cells if bool(V_prodQuant_fixed(q, x in mlk, False)))
        milk = sorted(c for c in out if c[1] == "MILK")
        if milk:
            raise NotImplementedError(f"CAPRI fixes the raw milk supply of {milk} (arm/set_start_val.gms l. 141); the "
                                      "model's dairy block keeps its own-price term: not ported")
        self._prod_fixed_cache = out
        return out

    def _prodnq_rows(self, name: str):
        """The rows of a file of CAPRI's market supply functions (noneu_market_supply_nq_<year>.csv: CAPRI region rms;
        eu_market_supply_nq_<year>.csv: ms) less the rows of the fixed cells (_prod_fixed): CAPRI's ProdNQ_ needs a free
        production (arm/market_model.gms l. 1529-1541), so a fixed cell has no row; the columns of a fixed product in
        the other rows stay (its price is still the market's)."""
        fixed = self._prod_fixed()
        for t in self._inp().csv(name, keep_default_na=False).itertuples(index=False):
            if not fixed or (getattr(t, "rms", None) or t.ms, t.capri_x) not in fixed:
                yield t

    # -- the supply regions' per-loop rules (arm/simu_calibration_to_supply.gms l. 356-357, 374-379, 403-410; K230) --
    def _xx_supply(self) -> frozenset:
        """CAPRI's XX_SUPPLY outside the young animals (arm/arm_sets.gms l. 771-773: the market products of the supply
        models' outputs, MPACT x PACT_TO_O x CAP_TO_TRD), in CAPRI's codes."""
        c = getattr(self, "_xx_supply_cache", None)
        if c is None:
            from capri_mod.data.definitions import capri_pairs, capri_set
            mpact = set(capri_set("MPACT"))
            o_ = {o for p, o in capri_pairs("PACT_TO_O") if p in mpact}
            c = frozenset(x for r, x in capri_pairs("CAP_TO_TRD") if r in o_)
            self._xx_supply_cache = c
        return c

    def _prod_trd(self):
        """CAPRI's production at the trend of its supply regions, {(CAPRI region, model product): kt}
        (rmssup_prod_trd_2030.csv, tools/build/build_rmssup_prod_trd_2030.py: DATA(RMSSUP, "Prod", XX, "TRD") of CAPRI's
        2030 Green Deal step's market data), with {model product: CAPRI product}; None without the file or without
        market.capri_small_cells (the rules are then not applied)."""
        if not bool(_settings().get("market.capri_small_cells")):
            return None
        c = getattr(self, "_prod_trd_cache", False)
        if c is not False:
            return c
        t = self._inp().csv(_sim_name("rmssup_prod_trd_{SIMY}.csv"), required=False, keep_default_na=False)
        if t is None:
            c = None
        else:
            t = t[t["x"].astype(str) != ""]
            c = ({(str(r.rms), str(r.x)): float(r.prod_trd) for r in t.itertuples(index=False)},
                 {str(r.x): str(r.capri_x) for r in t.itertuples(index=False)})
        self._prod_trd_cache = c
        return c

    def _rms_of_country(self, cc: str) -> str:
        """CAPRI's supply region (RMSSUP) of a supply-model country: its member state (capri_ms; BE and LU in BL000000),
        or for a country outside the EU its CAPRI code (definitions.sup_noneu: GB UK000000, TR TUR, RS CS000000, ...)."""
        m = getattr(self, "_rms_of_cc", None)
        if m is None:
            from capri_mod.data import definitions as _d
            m = {c_: ms for ms, (c_, _tr) in _d.sup_noneu().items()}
            self._rms_of_cc = m
        if cc in m:
            return m[cc]
        from capri_mod.data.definitions import capri_ms
        return capri_ms(cc)

    def hess_trd_zero(self, ms_h: dict) -> dict:
        """The countries' market supply Hessians ({country: frame, rows x, columns y}) with CAPRI's rule of l. 356-357
        (p_hessNQSupp_trd_zero): a product's row (not a young animal's, YANI:..., nor a feed bulk's, FEEDBLK:...) set
        to 0 in the market products' price columns (every column but the feed bulks', FEEDBLK:...) where its CAPRI
        supply region's production at the trend is at most 0.10 kt (0 without a record, as GAMS reads it). The rule is
        CAPRI's per supply region; BE and LU share BL000000's trend (CAPRI's one region). Unchanged without the trend
        (_prod_trd None)."""
        pt = self._prod_trd()
        if pt is None:
            return ms_h
        from capri_mod.market.equations.simu_calibration_to_supply import p_hessNQSupp_trd_zero
        trd, _ = pt
        out = {}
        for cc, H in ms_h.items():
            rms = self._rms_of_country(cc)
            rows = [x for x in H.index if not str(x).startswith(("YANI:", "FEEDBLK:"))
                    and p_hessNQSupp_trd_zero(trd.get((rms, str(x)), 0.0), False)]
            if rows:
                H = H.copy()
                cols_ = [y for y in H.columns if not str(y).startswith("FEEDBLK:")]
                H.loc[rows, cols_] = 0.0
            out[cc] = H
        return out

    def hess_fix_adjust(self, H, countries: dict, cur: dict):
        """CAPRI's fixings of l. 374-379, 403-404, 409-410 (V_prodQuant_fx) for one market region whose Hessian H is the
        sum of its countries': countries {country: its frame}, cur {country: {product: the supply models' latest
        production, kt}}. A supply-model product (CAPRI's XX_SUPPLY, not a young animal) of a country whose rule fixes
        it loses that country's row from H (its supply held at its level in the solve), and where the level is CAPRI's
        trend (at most 0) the region's supply takes the trend in place of the country's production: returns (H with
        the fixed countries' rows taken out, {product: change of the region's supply}, the fixed cells as a key).
        Unchanged without the trend. CAPRI's rule is per supply region: BE and LU summed (BL000000)."""
        pt = self._prod_trd()
        if pt is None or H is None or not len(H):
            return H, {}, ()
        from capri_mod.market.equations.simu_calibration_to_supply import V_prodQuant_fx
        trd, to_capri = pt
        xxs = self._xx_supply()
        by_rms: dict = {}
        for cc in countries:
            by_rms.setdefault(self._rms_of_country(cc), []).append(cc)
        fixed, ds = [], {}
        for rms, ccs in sorted(by_rms.items()):
            for x in H.index:
                x = str(x)
                if x.startswith(("YANI:", "FEEDBLK:")) or to_capri.get(x, x) not in xxs:
                    continue
                q = sum(float((cur.get(cc) or {}).get(x, 0.0) or 0.0) for cc in ccs)
                v = V_prodQuant_fx(q, trd.get((rms, x), 0.0), False)
                if v is not None:
                    fixed.append((rms, x))
                    if v != q:
                        ds[x] = ds.get(x, 0.0) + (v - q)
        if not fixed:
            return H, {}, ()
        H = H.copy()
        for rms, x in fixed:
            for cc in by_rms[rms]:
                Hc = countries[cc]
                if x in Hc.index:
                    H.loc[x] = H.loc[x].sub(Hc.loc[x].reindex(H.columns).fillna(0.0), fill_value=0.0)
        return H, ds, tuple(fixed)

    def _fix_region_hessian(self, reg, H, exo):
        """hess_fix_adjust for market region reg (an EU block or a non-EU market region with supply models): its
        countries those of the measured Hessian's frames (supply_hessian["ms"]) in reg, their production the supply
        models' latest (exo, one row per country). A country of reg without a row in exo stops (its production would
        read as 0 and fix every cell)."""
        hs = (self.par.supply_hessian or {}).get("ms") or {}
        if self._prod_trd() is None or not hs or exo is None:
            return H, {}, ()
        from capri_mod.data.definitions import capri_ms
        bmap = self._ms_block_map()
        ccs = [cc for cc in hs if (self.sup_region_of_country(cc) == reg if reg not in self.EU else
                                   self.sup_region_of_country(cc) is None
                                   and (bmap.get(cc) or bmap.get(capri_ms(cc))) == reg)]
        miss = [cc for cc in ccs if cc not in exo.index]
        if miss:
            raise ValueError(f"market region {reg}: no supply-model row for {miss[:5]} (the per-loop fixings, K230)")
        cur = {cc: exo.loc[cc].to_dict() for cc in ccs}
        return self.hess_fix_adjust(H, {cc: hs[cc] for cc in ccs}, cur)
