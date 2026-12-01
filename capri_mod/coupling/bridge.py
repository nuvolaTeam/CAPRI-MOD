"""Supply to market: the supply models' output aggregated to the market's commodities and regions (livestock products, dairy and processing yields, sugar per beet).

CAPRIModel's methods, moved unchanged from capri_mod/model.py (the refactor's split into block mixins,
docs/dev/ARCHITECTURE_REFACTOR.md); the module-level names they use are model's, given to this
module once model is loaded (capri_mod.coupling.inject); the annotations are not evaluated.
"""
from __future__ import annotations

from capri_mod.data.definitions import CROPS, MARKET_COMMODITIES, COMMODITY_CAPRI_CODE, CAPRI_MEMBERS
from capri_mod.coupling.equations.simu_calibration_to_supply import p_itemsInIters_prod


class BridgeBlock:
    def _livestock_products_by_country(self, supply_results):
        """Livestock market supply by country (1000 t): each region's animal output split into CAPRI's
        final products at the region's own product composition (livestock_output_by_product_coef) -
        dairy cows into milk and cull-cow beef, sheep and goats into meat and milk, laying hens into eggs
        and poultry meat. The herd's output is split at the base composition per head; the intensity splits'
        and the cattle genomics' change of the output (SupplyResult.output_shift, by product: the dairy
        split's milk and cull-cow beef, DEP-9's gap G5) goes to its own product (before 1 December 2026 it
        was split at the base composition too)."""
        coef = self.data.get("livestock_output_by_product_coef") if isinstance(self.data, dict) else None
        if coef is None or not supply_results:
            return None
        from collections import defaultdict as _dd
        from capri_mod.data.definitions import REGION_TO_COUNTRY
        cols = {}
        for c in coef.columns:
            a, p = c.split(".", 1)
            if p in self.LIVESTOCK_PRODUCT_MARKET:
                cols.setdefault(a, []).append((c, self.LIVESTOCK_PRODUCT_MARKET[p]))
        rows = _dd(lambda: _dd(float))
        for r, res in supply_results.items():
            go = getattr(res, "gross_output", None)
            if go is None or r not in coef.index:
                continue
            key = REGION_TO_COUNTRY.get(r, r)
            sh = getattr(res, "output_shift", None) or {}
            for a, parts in cols.items():
                g = float(go.get(a, 0.0)) if a in go.index else 0.0
                if not g == g or g == 0.0:
                    continue
                v = [(float(coef.at[r, c]) if pd.notna(coef.at[r, c]) else 0.0, m, float(sh.get(c, 0.0)))
                     for c, m in parts]
                tot = sum(x for x, _m, _d in v)
                if tot > 0:
                    # the herd's part at the base composition, the split columns' change by product
                    # (SUPBAL_split_outputs)
                    g0 = g - sum(d for _x, _m, d in v)
                    for x, m, d in v:
                        rows[key][m] += g0 * x / tot + d
        return pd.DataFrame({k: dict(v) for k, v in rows.items()}).T.fillna(0.0) if rows else None

    def _bridge_supply_to_market(
        self,
        supply_agg: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Map supply module activity gross outputs (crops/animals) to
        market module commodity definitions.

        Some activities produce multiple commodities (e.g. oilseeds → oil + meal).
        Animals produce meat, milk, eggs.
        """
        from capri_mod.data.definitions import MARKET_COMMODITIES

        market_supply = pd.DataFrame(0.0,
                                      index=supply_agg.index,
                                      columns=MARKET_COMMODITIES)

        # Direct mappings (activity -> market commodity): the crops whose CAPRI activity is the market product's CAPRI
        # code (codes/model_activities.csv, model_commodities.csv: CORN = MAIZ, WINE = TWIN, ...). Wheat, olives and
        # paddy rice are not (CAPRI's WHEA, OLIO, RICE): they are bridged below, as CAPRI's wheat, olive oil and milled rice
        direct_maps = {c: c for c in CROPS
                       if c in MARKET_COMMODITIES and COMMODITY_CAPRI_CODE.get(c) in CAPRI_MEMBERS[c]}
        # LIVESTOCK (milk is handled by the dairy block below). The meat markets
        # meat, milk and egg supply never moved with the herds: under
        # Farm-to-Fork pig supply fell ~10% while the pork price changed by
        # exactly 0.0% (CAPRI: +43%). Each product is the sum of the
        # activities producing it, from their marketed gross output.
        # The model's own animal codes (definitions.ANIMALS): SCOW suckler cows,
        # HFRS heifers, PIGF a second pig activity, SHGM / SHGF sheep and goats. An
        # earlier version of this map used HEIF/SCOW/SOWS/SHEP/GOAT, which do not
        # exist here, so beef came from bulls and calves only, pork from one pig
        # activity of two, and sheep and goat meat got nothing.
        livestock_maps = {
            "BEEF": ("BULF", "SCOW", "HFRS", "CALV"),
            "PORK": ("PIGS", "PIGF"),
            "POUL": ("BROI",),
            "EGGS": ("LAYS",),
            "SGMT": ("SHGM", "SHGF"),
        }
        # (Oil and cake supply now comes from crushing inside the market.)
        _lsc = getattr(self.ev, "ls_by_country", None)
        for mcomm, acts in livestock_maps.items():
            present = [a for a in acts if a in supply_agg.columns]
            if _lsc is not None and mcomm in _lsc.columns and mcomm in market_supply.columns:
                market_supply[mcomm] = _lsc[mcomm].reindex(market_supply.index).fillna(0.0)
            elif present and mcomm in market_supply.columns:
                market_supply[mcomm] = supply_agg[present].sum(axis=1)

        for act, mcomm in direct_maps.items():
            if act in supply_agg.columns and mcomm in market_supply.columns:
                market_supply[mcomm] = supply_agg[act]
        # wheat: CAPRI's market product is wheat (WHEA = soft + durum); durum's price follows it
        if "SWHE" in market_supply.columns:
            market_supply["SWHE"] = sum(supply_agg[a] for a in ("SWHE", "DWHE") if a in supply_agg.columns)
        # olives and paddy rice reach the market as CAPRI's olive oil and milled rice (processing_yields.csv)
        for act, mc in (("OLIV", "OLIV"), ("PARI", "PARI")):
            if act in supply_agg.columns and mc in market_supply.columns:
                market_supply[mc] = supply_agg[act] * pd.Series(
                    {r: self._processing_yield(r, act) for r in supply_agg.index}).reindex(supply_agg.index)
        # rye (RYEM) and oats (OATS) are markets of their own, as in CAPRI (arm/arm_sets.gms CERE_DEF)

        # Oilseeds: the seeds go to the seed markets; oil and cake come from crushing in the market.
        # The market commodities RAPE and SUNF are the SEEDS: they carry seed
        # world prices, and EU demand for them is calibrated to FAO seed use,
        # crushing included (CAPRI's 2030 reference: rapeseed production 22.4
        # Mt, of which 27.6 Mt processed with imports). The seed quantity used to
        # be multiplied by the OIL extraction yield (0.42) and passed to the seed
        # market, so the market saw EU rapeseed at 7.4 Mt and sunflower at 4.1
        # instead of ~19 and ~10. Percentage changes survived the constant
        # factor, which is why it went unnoticed; the EU's weight in world
        # oilseed markets did not.
        if "RAPE" in supply_agg.columns:
            market_supply["RAPE"] = supply_agg["RAPE"]
        if "SUNF" in supply_agg.columns:
            market_supply["SUNF"] = supply_agg["SUNF"]
        if "SOYA" in supply_agg.columns:
            market_supply["SOYA"] = supply_agg["SOYA"]

        # Sugar beet -> white sugar in the member state (CAPRI: MAPR(SUGA) = PRCY x PRCM(SUGB), 96% of the EU
        # harvest processed): sugar per tonne of beet harvested from CAPRI's 2030 reference, per member state
        # (tools/build/build_sugar_processing.py). Beet has no market of its own; its price follows the sugar price.
        if "SUGB" in supply_agg.columns and "SUGR" in market_supply.columns:
            market_supply["SUGR"] = supply_agg["SUGB"] * pd.Series(
                {r: self._sugar_per_beet(r) for r in supply_agg.index}).reindex(supply_agg.index)

        # Dairy: DCOW gross output -> milk tonnes via a calibrated factor, then
        # split into products with real FAO ratios. DCOW gross_output is already
        # a (per-animal, non-tonne) unit, so a single calibrated factor maps it
        # to base milk production; re-multiplying by a raw milk yield here would
        # double-convert (it inflated milk ~1.3x and all dairy products with it).
        if "DCOW" in supply_agg.columns:
            # raw milk = cow milk COMI + sheep and goat milk SGMI by CAPRI's product split of each
            # animal's output (livestock_output_by_product_coef); the old route took dairy-cow output
            # x 0.9575 and left sheep and goat milk in the sheep-meat market (that stand-in, never reached, removed
            # 23 October 2026: without the product split the run stops)
            if _lsc is None or "MILK" not in _lsc.columns:
                raise ValueError("raw milk needs CAPRI's product split of the animals' output "
                                 "(livestock_output_by_product_coef.csv)")
            milk = _lsc["MILK"].reindex(market_supply.index).fillna(0.0)
            if "MILK" in market_supply.columns:
                market_supply["MILK"] = milk
            # dairy products at CAPRI's own member-state yields of its 2030 reference (output less
            # processing, per tonne of raw milk produced: dairy_processing.csv), replacing FAO EU-average
            # ratios (cheese 0.0456 against CAPRI's 0.068). With the dairy block on, the market replaces
            # these by the block's output.
            for ck, mc in self.market_module.DAIRY_TRADED.items():     # CAPRI's dairy product -> the model's
                if mc in market_supply.columns:
                    market_supply[mc] = milk * pd.Series(
                        {r: self._dairy_yield(r, ck) for r in market_supply.index}).reindex(market_supply.index)

        # Beef: from cattle activities. Head counts must be converted to carcass
        # tonnage — previously heads were equated directly to BEEF tonnes, which
        # inflated EU beef supply ~300x and drove market non-convergence. The
        # per-head factor is calibrated so the bridge reproduces base production
        # (EU average carcass yield over the whole cattle herd, incl. cows/calves).
        # (An older meat-and-eggs block stood here. Its codes were right, but it
        # scaled each product by an arbitrary "market slot" factor (pork x
        # 0.00004116),
        # so near-zero values reached the market, which then kept its own fixed
        # base: meat prices never moved with the herds in any scenario. It also
        # silently overwrote the livestock mapping above. Removed; dairy, which
        # maps correctly, is kept as it was.)

        return self._marketed_supply(market_supply, supply_agg)

    def _marketed_supply(self, market_supply, supply_agg):
        """CAPRI's grofNEprod (CAPRI's market calibration): the market takes each supply product as the supply models' gross production times
        CAPRI's marketed over gross production at the calibration point, per country (arm/simu_calibration_to_supply.gms
        l. 219-247; market_prod_grof_2030.csv, tools/build/build_market_prod_grof_2030.py): seed use and losses follow
        production and never reach the market. Olive oil and milled rice from the olive and paddy harvest at CAPRI's
        ratio (instead of processing_yields.csv's), raw milk in proportion to cow and sheep and goat milk. A product a
        country produces where CAPRI has no marketed production at the calibration point is not marketed, as in
        CAPRI (its prod(XX, step) is defined only where prod and grof at "trd" are); the quantities so left out are
        kept in ev.unmarketed_supply."""
        from capri_mod.data.definitions import MS_OF_PREFIX
        tab = getattr(self.par, "prod_grof_cache", None)
        if tab is None:
            from pathlib import Path
            from capri_mod.data.loaders import resolve_data_file
            base = Path(getattr(self, "data_dir", None) or Path(__file__).resolve().parents[2] / "capri_data")
            t = read_input(resolve_data_file(base, "market_prod_grof_2030.csv"))
            tab = {(r["capri_ms"], r["product"]): float(r["ratio"]) for _, r in t.iterrows()}
            self.par.prod_grof_cache = tab
        out = market_supply.copy()
        raw = {"OLIV": "OLIV", "PARI": "PARI"}           # the harvest the bridge converted with processing_yields.csv
        left = {}
        for mc in out.columns:
            x = COMMODITY_CAPRI_CODE.get(mc, mc)
            if not any(k[1] == x for k in tab):
                continue                                 # not a product the supply models hand over (CAPRI's XX_SUPPLY)
            for ctry in out.index:
                ms = MS_OF_PREFIX.get(str(ctry)[:2])
                f = tab.get((ms, x), 0.0)
                gross = (float(supply_agg.at[ctry, raw[mc]]) if mc in raw and raw[mc] in supply_agg.columns
                         else float(out.at[ctry, mc]))
                if f == 0.0 and gross > 0.0:
                    left[(ctry, mc)] = gross
                out.at[ctry, mc] = p_itemsInIters_prod(gross, f)
        self.ev.unmarketed_supply = left
        return out

    def _excluded_base_supply(self, run_regions, non_eu: bool = False):
        """KNOWN_ISSUES K83: the base output of the EU's regional units not in a run on a subset of them, per country
        and market commodity (kt), through the same bridge as the supply models' output; None when the run has every
        EU unit. A unit's base gross output from the run's data as the regional model computes it at its base levels
        (crops: area x yield; animals: herd x CAPRI's output per head, livestock_output_coef). CAPRI switches whole
        countries off and keeps them in the market with their market supply functions (ProdNQ_; a country off leaves
        RMSSUP, capmod/create_sim_ini_gdx.gms l. 73); a subset here can cut through a member state, so the part outside
        the run is its units' own output (the model's departure, KNOWN_ISSUES K83)."""
        from types import SimpleNamespace
        d = self.data
        areas = d.get("areas")
        run = set(run_regions or [])
        if non_eu:
            # non_eu (CAPRI's market calibration): the units outside the run of the non-EU countries with supply models in the market (Norway),
            # whose market base is CAPRI's whole country; their base output is added to the country's row as it is (no
            # market supply function: the departure of K83 for these countries)
            from capri_mod.data.definitions import REGION_TO_COUNTRY
            mm = self.market_module
            units = [r for r in areas.index if not _is_eu(r) and r not in run
                     and mm.sup_region_of_country(REGION_TO_COUNTRY.get(r, "")) is not None
                     and any(REGION_TO_COUNTRY.get(x) == REGION_TO_COUNTRY.get(r) for x in run)] \
                if areas is not None else []
            if not units:
                return None
        else:
            units = [r for r in areas.index if _is_eu(r) and r not in run] if areas is not None else []
            self.par.excluded_units = list(units)          # the feed bulks' base (coupling/feed.py) reads them too
            if not units:
                return None
        yld, an, oc = d.get("yields"), d.get("animal_numbers"), d.get("livestock_output_coef")
        res = {}
        for r in units:
            go = {}
            for c in areas.columns:
                y = float(yld.at[r, c]) if (yld is not None and c in yld.columns and pd.notna(yld.at[r, c])) else 0.0
                go[c] = float(areas.at[r, c]) * y
            if an is not None and oc is not None and r in oc.index:
                for a in an.columns:
                    if a in oc.columns and pd.notna(oc.at[r, a]):
                        go[a] = float(an.at[r, a]) * float(oc.at[r, a])
            res[r] = SimpleNamespace(gross_output=pd.Series(go, dtype=float))
        agg = self.supply_module.aggregate_supply(res, by_country=True)
        saved = getattr(self.ev, "ls_by_country", None)
        try:
            self.ev.ls_by_country = self._livestock_products_by_country(res)
            out = self._bridge_supply_to_market(agg)
        finally:
            self.ev.ls_by_country = saved
        return out

    def _dairy_yield(self, region: str, product: str) -> float:
        """A dairy product's output less processing per tonne of raw milk (cow + sheep and goat) in the
        region's member state, CAPRI 2030 reference (dairy_processing.csv; Norway: dairy_world_processing.csv, per
        tonne of raw milk delivered); EU ratio where CAPRI has no dairy data for the member state."""
        tab = getattr(self.par, "dairy_yield_cache", None)
        if tab is None:
            from pathlib import Path
            from capri_mod.data.loaders import resolve_data_file
            base = Path(getattr(self, "data_dir", None) or Path(__file__).resolve().parents[2] / "capri_data")
            f = resolve_data_file(base, "dairy_processing.csv")
            dp = read_input(f)
            net = (dp["q_kt"].fillna(0.0) - dp["proc_kt"].fillna(0.0))
            dp = dp.assign(net=net)
            raw = dp[dp["item"].isin(["COMI", "SGMI"])].groupby("ms")["q_kt"].sum()
            tab = {}
            for k in self.market_module.DAIRY_TRADED:
                q = dp[dp["item"] == k].set_index("ms")["net"]
                tab.update({(ms, k): float(q.get(ms, 0.0)) / float(raw[ms]) for ms in raw.index if raw[ms] > 0})
                tab[("_EU", k)] = float(q.sum()) / float(raw.sum())
            # Norway's dairies (its own market region since K56: CAPRI's NO000000 block, dairy_world_processing.csv):
            # output less processing per tonne of raw milk delivered (MILK), CAPRI 2030 reference
            fw = resolve_data_file(base, "dairy_world_processing.csv")
            if fw.exists():
                wp_ = read_input(fw)
                for ms in sup_noneu():                     # the run's supply-model countries outside the EU
                    g = wp_[wp_["rms"] == ms].set_index("item")
                    if "MILK" in g.index and float(g.at["MILK", "q_kt"]) > 0:
                        for k in self.market_module.DAIRY_TRADED:
                            if k in g.index:
                                tab[(ms, k)] = float(g.at[k, "q_kt"] - (g.at[k, "proc_kt"] if pd.notna(g.at[k, "proc_kt"])
                                                                       else 0.0)) / float(g.at["MILK", "q_kt"])
            self.par.dairy_yield_cache = tab
        ms = self._CAPRI_MS.get(str(region)[:2], str(region)[:2]) + "000000"
        return tab.get((ms, product), tab[("_EU", product)])

    def _processing_yield(self, region: str, raw: str) -> float:
        """CAPRI's olive oil per tonne of olives (member state) and milled rice per tonne of paddy (EU),
        2030 reference (processing_yields.csv)."""
        tab = getattr(self.par, "proc_yield_cache", None)
        if tab is None:
            from pathlib import Path
            from capri_mod.data.loaders import resolve_data_file
            base = Path(getattr(self, "data_dir", None) or Path(__file__).resolve().parents[2] / "capri_data")
            f = resolve_data_file(base, "processing_yields.csv")
            py = read_input(f)
            tab = {(r["ms"], r["raw"]): float(r["yield"]) for _, r in py.iterrows()}
            self.par.proc_yield_cache = tab
        if raw == "PARI":
            return tab[("_EU", "PARI")]
        ms = self._CAPRI_MS.get(str(region)[:2], str(region)[:2]) + "000000"
        return tab.get((ms, raw), tab[("_EU", raw)])

    def _sugar_per_beet(self, region: str) -> float:
        """White sugar per tonne of sugar beet harvested in the region's member state (CAPRI 2030 reference:
        MAPR(SUGA) / GROF(SUGB)); member states without beet in CAPRI take the EU ratio."""
        tab = getattr(self.par, "sugar_rate_cache", None)
        if tab is None:
            sp = self.data.get("sugar_processing")
            tab = {}
            if sp is not None and len(sp):
                eu = sp[sp.index.isin(list(EU_MS_BLOCK))]                # CAPRI's EU member states
                tab = {ms: float(r["sugar_per_beet"]) for ms, r in sp.iterrows()}
                tab["_EU"] = float(eu["sugar_mapr_kt"].sum() / eu["beet_grof_kt"].sum())
            self.par.sugar_rate_cache = tab
        ms = self._CAPRI_MS.get(str(region)[:2], str(region)[:2]) + "000000"
        if ms in tab:
            return tab[ms]
        if "_EU" in tab:
            return tab["_EU"]
        raise RuntimeError("sugar_processing.csv missing: run tools/build/build_sugar_processing.py")
