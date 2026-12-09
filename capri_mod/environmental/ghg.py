"""Greenhouse gases of the environmental accounts: manure N excretion and its loss shares, enteric and manure CH4, manure N2O (CAPRI's factors, the ammonia technologies' cascade, anaerobic digestion), CO2 coefficients (CAPRI's gases.gms and envind files).

EnvironmentalModule's methods, moved unchanged from capri_mod/environmental/environmental_module.py (the refactor's split into block mixins,
docs/dev/ARCHITECTURE_REFACTOR.md); the module-level names they use are environmental_module's, given to this
module once environmental_module is loaded (capri_mod.utils.mixins.inject_names); the annotations are not evaluated.
"""
from __future__ import annotations
from capri_mod.data.inputs import sim_name as _sim_name
from capri_mod import statekit as _est
from capri_mod.params import param
from capri_mod.units import M_N2O, M_N2O_N   # the state objects' helpers


class GHGBlock:
    def _manure_loss_shares(self, region: str) -> dict:
        """CAPRI's manure N lost before it is applied, per kg excreted, by animal (v_emiLoss(N, GasRunTot): every gas at
        grazing, in housing and storage and at application, and the runoff; its report's (GASANI + RUNANI) / MANN,
        reports/calc_nbalance.gms l. 69-71). The starting point of the accounts' and the regional models' manure pool,
        to which the N the options keep through the cascade is added (ev.n_kept_last, ManureNPK_ammKept: the cascade's
        change from CAPRI's initial shares to the solution):
          the baseline   the 2030 reference's (GASANI + RUNANI) / MANN (manure_housing_losses_2030.csv; CAPRI's
                         reference has ghgAbatement off, its losses envind/ammo.gms's p_emiLoss);
          a scenario     with environment.manure_loss_base "capri" (the default), the loss cascade at CAPRI's initial
                         shares (_manure_loss_shares_ini; CAPRI's scenario runs have ghgAbatement on, their report
                         v_emiLoss.l), so that with the N kept the pool is the cascade's at the solution, as CAPRI's
                         step; the animals without the cascade's data keep the reference's. With "reference", the
                         reference's in both (the form until 3 December 2026; KNOWN_ISSUES K189 item 7).
        Raises where the data is missing."""
        c = _est.setdefault(self.par, "mloss_cache", {})
        if region not in c:
            t = self.data.get("manure_housing_losses") if hasattr(self, "data") else None
            if t is None:
                raise RuntimeError(f"no CAPRI manure housing losses ({_sim_name('manure_housing_losses_{SIMY}.csv')})")
            if region not in t.index:
                c[region] = {}
            else:
                r = t.loc[[region]]
                c[region] = dict(zip(r["animal"], r["loss_share"].astype(float)))
        if not self._loss_base_key():
            return c[region]
        ini = self._manure_loss_shares_ini(region)
        return {a: float(ini.get(a, g)) for a, g in c[region].items()}

    def _loss_base_key(self) -> bool:
        """True where the manure pool starts from the loss cascade at CAPRI's initial shares: a scenario run
        (set_scenario_losses) with environment.manure_loss_base "capri" (_manure_loss_shares)."""
        from capri_mod.settings import current as _settings
        return bool(getattr(self.seen, "scenario_losses", False)) \
            and str(_settings().get("environment.manure_loss_base")) == "capri"

    def set_scenario_losses(self, on: bool, accounts: bool = False) -> None:
        """The run is a scenario (True) or the baseline (False): the manure pool's starting point (_manure_loss_shares;
        CAPRIModel's scenario runner). accounts: the accounts' module, whose baseline also takes the manure gases at
        CAPRI's reference losses (_gases_at_reference); the supply side's module keeps the cascade's."""
        self.seen.scenario_losses = bool(on)
        self.seen.gases_ref = bool(accounts) and not on

    def _gases_at_reference(self) -> bool:
        """True in the accounts' baseline with environment.manure_loss_base "capri" and manure_n_form "cascade": the
        manure gases and runoff per kg excreted at CAPRI's 2030 reference (_reference_gas_losses) in place of the loss
        cascade at the initial shares (nox.py _cascade_animals). CAPRI's reference has ghgAbatement off, its losses
        p_emiLoss, its scenario runs the cascade (KNOWN_ISSUES K189), so the baseline-to-scenario change includes the
        change from the one to the other, as CAPRI's reported change does (the project lead, 3 December 2026: "as
        capri")."""
        from capri_mod.settings import current as _settings
        st = _settings()
        return bool(getattr(self.seen, "gases_ref", False)) \
            and str(st.get("environment.manure_loss_base")) == "capri" \
            and str(st.get("environment.manure_n_form")) == "cascade"

    def _reference_gas_losses(self, region: str) -> dict:
        """{animal: {(gas, stage): N per kg of N excreted, ("N", RunHous | RunSurf | RunTot | GasRunTot): ...}} of
        CAPRI's 2030 reference (manure_gas_shares_ref_2030.csv; tools/build/build_manure_gas_shares_ref_2030.py), in the
        loss cascade's keys (n_flow.py losses): housing and storage in "Hous" ("Stor" 0, CAPRI's report holds their sum),
        N2 the gases' total less the three gases, in "Stor"; RunHous from the housing runoff's N2O (gases.gms l. 751-752:
        MANN x RunHous x EF5 x 44/28), RunSurf = RunTot - RunHous. Raises where the table is missing."""
        c = _est.setdefault(self.par, "mgas_ref_cache", {})
        if region not in c:
            t = self.data.get("manure_gas_shares_ref") if hasattr(self, "data") else None
            if t is None:
                raise RuntimeError(f"no CAPRI reference manure gas shares ({_sim_name('manure_gas_shares_ref_{SIMY}.csv')})")
            ef5 = param("EF5_LEACHING_N2O")
            out = {}
            rows = t.loc[[region]] if region in t.index else t.iloc[0:0]
            for r in rows.itertuples():
                L = {}
                for g, p_ in (("N2O", "n2o"), ("NH3", "nh3"), ("NOX", "nox")):
                    L[(g, "Hous")] = float(getattr(r, p_ + "_hs"))
                    L[(g, "Stor")] = 0.0
                    L[(g, "Appl")] = float(getattr(r, p_ + "_appl"))
                    L[(g, "Graz")] = float(getattr(r, p_ + "_graz"))
                n2 = float(r.gas_tot) - sum(v for v in L.values())
                L.update({("N2", "Hous"): 0.0, ("N2", "Stor"): n2, ("N2", "Appl"): 0.0, ("N2", "Graz"): 0.0})
                run_h = float(r.n2o_lea) / ef5 if ef5 > 0 else 0.0
                L[("N", "RunHous")] = run_h
                L[("N", "RunTot")] = float(r.run_tot)
                L[("N", "RunSurf")] = float(r.run_tot) - run_h
                L[("N", "GasRunTot")] = float(r.gas_tot) + float(r.run_tot)
                out[str(r.animal)] = L
            c[region] = out
        return c[region]

    def at_reference(self, f):
        """f() with the manure pool at CAPRI's reference losses, the baseline's starting point (_manure_loss_shares):
        the regional models' need factor (fertilisation.py kappa) is calibrated at the baseline, also where a
        scenario's solve calibrates it first."""
        if not getattr(self.seen, "scenario_losses", False):
            return f()
        self.seen.scenario_losses = False
        try:
            return f()
        finally:
            self.seen.scenario_losses = True

    def _manure_loss_shares_ini(self, region: str) -> dict:
        """{animal: L(N, GasRunTot)} of CAPRI's loss cascade at its initial shares (n_flow.py GASRUNTOTN_; the ammonia
        options at IniShare, the base winter cover share, no option on applied manure, the buffer strips' and landscape
        features' factor 1), the sub-activities weighted by their manure N (_cascade_animals); the starting point of
        a scenario's manure pool (_manure_loss_shares). The cascade with CAPRI's shares reproduces the per-head losses of
        its endogenous-technology ini run (res_2_1730greendeal_refpol_endotech_all_ini, test_n_cascade_reproduces_capri).
        Departures from CAPRI: with the buffer strips or the landscape features on (off in the Green Deal group), the
        kept N's base point takes their factor at the initial shares, this one 1 (to port with them)."""
        c = _est.setdefault(self.par, "mloss_ini_cache", {})
        if region not in c:
            from capri_mod.environmental.environmental_module import ANIMALS
            wc0, _ = self._winter_cover_now(region, None)
            out = {}
            for a_, _x, _n, items in self._cascade_animals(region, {a: 1.0 for a in ANIMALS}, self._option_shares(None),
                                                            wc0, initial=True, fert_mrun=0.0, buff=1.0, fert_appl=None,
                                                            reference=False):
                W = sum(w for w, *_ in items)
                if W > 0:
                    out[a_] = sum(w * L[("N", "GasRunTot")] for w, L, *_ in items) / W
            c[region] = out
        return c[region]

    def _split_manure_heads(self, region, supply_result, rel="dmann_rel") -> dict:
        """{animal: manure-equivalent heads} of the dairy and cattle split columns of the region's solution: z levels
        (CAPRI's LEVL; stall places until 9 December 2026) moved to the low-intensity activity carry `rel` (dmann_rel, dmanp_rel or dmank_rel: CAPRI's MANN,
        MANP or MANK per level, low - high, over the animal's average; dairy_intensity, cattle_intensity) of a head's
        manure each, as the regional model's manure rows (RegionalSupplyModel._split_manure_factors). Moved from
        environmental_module.py on 3 December 2026, unchanged."""
        out = {}
        if supply_result is None or not hasattr(self, "data"):
            return out
        _dz = float(getattr(supply_result, "dairy_low_shift", 0.0) or 0.0)
        _dtab = self.data.get("dairy_intensity")
        if _dz and _dtab is not None and region in _dtab.index and rel in _dtab.columns:
            out["DCOW"] = _dz * float(_dtab.at[region, rel])
        # the bull and heifer splits and the calves' the same way, every split of the animal (key "BULF",
        # "HFRS:rep", "CALV:male", ...)
        _ctab = (self.data.get("cattle_intensity") or {}).get(region)
        for _k, _z in (getattr(supply_result, "cattle_shift", None) or {}).items():
            _a = _k.split(":")[0]
            if _z and _ctab and _k in _ctab and rel in _ctab[_k].index:
                out[_a] = float(out.get(_a, 0.0)) + float(_z) * float(_ctab[_k][rel])
        return {a: v for a, v in out.items() if v}

    def _residue_regio(self, region: str) -> float:
        """The share of the crops' residues returned to the soil in the region's member state, CAPRI's 1 - N2OREGIO(CRBU)
        - N2OREGIO(CRFU) - N2OREGIO(CRFE) (supply_model/n2o.py N2OREGIO_factor; crop_residue_use_2030.csv,
        tools/build/build_crop_residue_use_2030.py). Raises where the data or the member state is missing (KNOWN_ISSUES
        K189)."""
        from capri_mod.data.definitions import capri_ms
        from capri_mod.supply.equations.supply_model.n2o import N2OREGIO_factor
        t = self.data.get("crop_residue_use") if hasattr(self, "data") else None
        if t is None:
            raise RuntimeError(f"no CAPRI crop residue use shares ({_sim_name('crop_residue_use_{SIMY}.csv')})")
        ms = capri_ms(region)
        if ms not in t.index:
            raise RuntimeError(f"{_sim_name('crop_residue_use_{SIMY}.csv')}: no row for {ms} ({region})")
        r = t.loc[ms]
        return N2OREGIO_factor(float(r["crbu"]), float(r["crfu"]), float(r["crfe"]))

    def _n_excretion(self, region: str, animal: str) -> float:
        cache = _est.setdefault(self.par, "nexc_cache", {})
        k = (region, animal)
        if k not in cache:
            cache[k] = self._n_excretion_uncached(region, animal)
        return cache[k]

    def _n_excretion_uncached(self, region: str, animal: str) -> float:
        """Manure N per head (kg), consistent with this model's herd units.

        First choice: CAPRI's regional manure N TOTAL for the activity divided
        by this model's herd (data["livestock_manure_n_coef"]: the base year's,
        livestock_manure_n_coef.csv, built the same way as revenue per head; at
        the 2030 market year CAPRI's 2030 one, livestock_manure_n_coef_2030.csv,
        which the projection puts there, KNOWN_ISSUES K179). The previous source gave manure per CAPRI
        UNIT (animals fattened per year, 1,000 birds ...), while herds here are
        census stock, so EU totals were off by animal: bulls 0.17, heifers 0.10,
        calves 0.35, broilers 0.08, pigs 1.28, sheep and goats 1.49 of CAPRI's
        - near-cancelling in the EU total (0.93), but in the nitrogen constraint
        it put the burden on pigs and barely touched beef and poultry.
        """
        mc = self.data.get("livestock_manure_n_coef") if hasattr(self, "data") else None
        if mc is not None and region in mc.index and animal in mc.columns:
            import pandas as pd
            v = mc.at[region, animal]
            if pd.notna(v) and v > 0:
                return float(v)
        if mc is None:
            raise RuntimeError("livestock_manure_n_coef.csv is missing (tools/build/build_shg_split.py --reproduce)")
        return 0.0          # CAPRI has no such animal in the region (no herd)

    def _n_animal_products(self, region: str, activities) -> float:
        """N exported in animal products, t N (1000 head x kg N per head): CAPRI's CRPR_EXPT per model head."""
        tab = self.data.get("livestock_n_export_coef") if hasattr(self, "data") else None
        if tab is None:
            raise RuntimeError("livestock_n_export_coef.csv is missing (python tools/build/build_livestock_n_export_coef.py)")
        if region not in tab.index:
            return 0.0
        row = tab.loc[region]
        return float(sum(float(activities.get(a, 0.0)) * float(row[a]) for a in ANIMALS
                         if a in row.index and pd.notna(row[a])))

    def _ch4_per_head(self, kind: str, region: str, animal: str) -> float:
        """CAPRI's manure ("man") or enteric ("ent") CH4 per model head, kg (CH4MAN / CH4ENT: CAPRI total over the
        region's activities / the census herd; tools/build/build_ghg_coefs_2017.py; 2030 by CAPRI's reference factors).
        An animal CAPRI gives no such emission (poultry: no enteric CH4) has none."""
        tab = self.data.get("livestock_ch4%s_coef" % kind) if hasattr(self, "data") else None
        if tab is None:
            raise RuntimeError(f"livestock_ch4{kind}_coef.csv is missing (python tools/build/build_ghg_coefs_2017.py)")
        if region not in tab.index or animal not in tab.columns:
            return 0.0
        v = tab.at[region, animal]
        return float(v) if pd.notna(v) else 0.0

    def _co2_coefs(self, region: str):
        """(CO2 from liming, kg/ha of crop activity; urea share of mineral N), CAPRI's of the run's year
        (crop_co2_coef_<SIMY>.csv, tools/build/build_crop_co2_coef.py: DATA(RU, UAAR, CO2LIM) and FracUseFert of
        CAPRI's run of the year; until 9 December 2026 the base year's liming and the literature's share at every year,
        KNOWN_ISSUES K275)."""
        tab = self.data.get("crop_co2_coef") if hasattr(self, "data") else None
        if tab is None:
            raise RuntimeError("crop_co2_coef_<SIMY>.csv is missing (python tools/build/build_crop_co2_coef.py --year Y)")
        if region not in tab.index:
            return 0.0, 0.0
        return float(tab.at[region, "co2lim_kg_ha"]), float(tab.at[region, "urea_share"])

    def compute_ghg(
        self,
        activities: pd.Series,   # activity levels (1000 ha / 1000 heads)
        region: str,
    ) -> Dict[str, float]:
        """
        Compute GHG emissions (kt CO2-eq) for a region (the grassland activities GRAE and GRAI each with its own
        fertiliser rate since 7 November 2026; before, the grassland split's shift as an argument).

        Uses IPCC Tier 1 emission factors with EU-specific adjustments.
        """
        from capri_mod.supply.equations.supply_model import methane as _ch4m   # CAPRI's GWPCH4ENT_, GWPCH4MAN_
        from capri_mod.supply.equations.supply_model.n2o import GWPN2OMAN_
        ghg = {g: 0.0 for g in GHG_TYPES}

        # 1. Enteric fermentation (CH4); nitrate in the ration: -10% per point of DM
        _ns = getattr(self.ev, "nitrate_share_now", None) or {}
        for animal in ANIMALS:
            heads = activities.get(animal, 0.0) * 1000  # convert 1000→heads
            _sf = float(((getattr(self.ev, "supp_ch4", None) or {}).get(region) or {}).get(animal, 1.0))
            _nf   = max(0.0, 1.0 - param("NITRATE_CH4_REDUCTION") * float(_ns.get(animal, 0.0)))
            ef    = _ch4m.GWPCH4ENTaact_(self._ch4_per_head("ent", region, animal), _nf, _sf)
            ch4   = _ch4m.GWPCH4ENT_(heads, ef)   # kt CH4
            # CATTLE FROM THE FEED MIX (CAPRI GWPCH4ENT_, supply/supply_model.gms l. 3051-3069, with p_emisFeed of
            # envind/gases.gms l. 367-376): sum over feeds of
            # DM (t) x 1000 x GE (Mcal/kg DM) x 4.1868 x Ym / 55.65, in kt (/1e6)
            _fd = (getattr(self.ev, "feed_dm_now", None) or {}).get(animal)
            _fac = self._enteric_factors().get(animal) if _fd else None
            if _fd and _fac:
                _ctry = MS_CODE.get(str(getattr(self.ev, "region_now", ""))[:2],
                                                                        str(getattr(self.ev, "region_now", ""))[:2]) + "000000"
                _ge = self.enteric_ge(_fac, str(region), _ctry)
                _smm = ((getattr(self.ev, "supp_ch4_members", None) or {}).get(region) or {}).get(animal)
                _mfd = (getattr(self.ev, "member_feed_dm_now", None) or {}).get(animal) if _smm else None
                if _ge and _mfd:
                    # the feed supplements per CAPRI activity (supply.supplements_per_member, register DEP-53): each
                    # member's feed at its own factor (GWPCH4ENTaact_ per MAACT), at its own GE in a 2030 run (K245)
                    ch4 = 0.0
                    for m_, fd_ in _mfd.items():
                        _gm = self.enteric_ge_member(_fac, str(region), m_, _ge)
                        ch4 += _ch4m.GWPCH4ENTaact_feed(
                            sum(float(dm_t) * 1000.0 * float(_gm.get(f, _gm.get("_mean", 0.0))) for f, dm_t in fd_.items()),
                            _fac["ym"], _nf, _smm.get(m_, _smm["_other"]))
                elif _ge:
                    _kg = sum(float(dm_t) * 1000.0 * float(_ge.get(f, _ge.get("_mean", 0.0))) for f, dm_t in _fd.items())
                    ch4 = _ch4m.GWPCH4ENTaact_feed(_kg, _fac["ym"], _nf, _sf)
            ghg["CH4_ENT"] += ch4 * GWP_CH4   # kt CO2-eq

        # 2. Manure management (CH4 + N2O)
        for animal in ANIMALS:
            heads  = activities.get(animal, 0.0) * 1000
            n_excr = self._n_excretion(region, animal) * heads / 1e6  # kt N

            # CH4 from manure
            ef_ch4 = self._ch4_per_head("man", region, animal)
            ghg["CH4_MAN"] += _ch4m.GWPCH4MAN_(heads, ef_ch4) * GWP_CH4

            # N2O from manure: CAPRI's shares of manure N lost as N2O-N by stage - housing and
            # storage, application, grazing, leaching (gases.gms N2OMAN, N2OAPP, N2OGRA, N2OLEA;
            # tools/build/build_manure_n2o.py); the technologies' effects are applied in the accounts.
            # Indirect N2O from volatilised NH3 is its own item (N2O_IND). Without CAPRI's factors
            # for the region and animal: none (no herd; tests check every herd has them).
            _mf = self._manure_n2o_factor(region, animal)
            n2o_n = GWPN2OMAN_(n_excr, _mf) if _mf is not None else n_excr * 0.0    # kt N2O-N
            n2o   = n2o_n * M_N2O / M_N2O_N    # kt N2O
            ghg["N2O_MAN"] += n2o * GWP_N2O

        # 2b. Rice (CH4): CAPRI's GWPCH4RIC_ (supply_model.gms l. 3161-3169) at its IPCC default of 200 kg CH4 per ha
        # (envind/gases.gms l. 453), the rice option (COMB2_RICE) not a column of the model: its factor at NOC's share 1
        ghg["CH4_RIC"] += _ch4m.GWPCH4RIC_(float(activities.get("PARI", 0.0) or 0.0), param("EF_CH4_RICE"),
                                           1.0) * GWP_CH4

        # 3. Agricultural soils (N2O): CAPRI's N2OSYN (GWPN2OSYN_) on the N balance's mineral N, written by
        # compute_indicators (environmental_module.py) with the region's MITERRA loss fractions; this method's own soil N2O
        # (IPCC's EF1 and EF4 x FRAC_GASF on the crops' base mineral rates), which compute_indicators replaced, removed
        # 3 December 2026 (KNOWN_ISSUES K189: dead in the indicators' path); N2O_SOIL stays 0 here

        # 4. Liming (CO2): CAPRI's coefficient per ha of every crop activity, grassland and fallow included
        # (gases.gms (16): the region's UAAR CO2LIM, kg CO2/ha; tools/build/build_ghg_coefs_2017.py)
        lim = self._co2_coefs(region)[0]
        from capri_mod.supply.equations.supply_model.gwp import GWPCO2LIM_
        ghg["CO2_LIME"] = GWPCO2LIM_(sum(activities.get(c, 0.0) for c in CROPS), lim)     # 1000 ha x kg/ha -> kt CO2

        # 5. Urea (CO2): CAPRI's CO2UREA (GWPCO2UREA_, gases.gms (17) with the urea substitution) on the balance's
        # mineral N, written by compute_indicators; this method's own (on the base mineral rates) removed 3 December 2026
        # (K189); CO2_UREA stays 0 here

        return ghg

    def _enteric_factors(self) -> dict:
        """{animal: {"ym": Ym, "ge": {key: {feed: GE Mcal/kg DM, ...}}, "ge_m": {region: {member: {feed: GE}}}}}: the
        cattle's gross energy per kg of dry matter of each feed group (CAPRI's p_emisFeed(r, act, "T", FEED, "GE"),
        envind/gases.gms l. 367-376). In a run at the simulation year (the run's market year) CAPRI's own values of
        that year per region, model animal and CAPRI activity (enteric_feed_factors_<SIMY>.csv; at 2030
        capri_data/baselines/capri_greendeal_ref/1730/environment/enteric_feed_factors_2030.csv,
        tools/build/build_enteric_feed_factors_2030.py; KNOWN_ISSUES K245), the key the
        region, a feed without CAPRI's GE counting no CH4 as in CAPRI (no "_mean"); else the base year's table per
        country (capri_data/2017/environment/enteric_feed_factors.csv, tools/build/build_enteric_feed_factors.py), the
        key the member state, a feed without a row at the table's mean ("_mean"). environment.milk_products_ge
        "similar_products" takes the 2030 table's FMIL GE with the model's default products for CAPRI's milk products
        without a composition (KNOWN_ISSUES K247); "capri" CAPRI's own."""
        cls = type(self)
        yr = getattr(_inputs.current(), "market_year", None)
        key = f"y{int(yr)}" if _inputs.at_sim_year(yr) else "base"   # the simulation year's table, else the base year's
        from capri_mod.settings import current as _settings_now
        col = ("ge_similar_products_mcal_per_kg_dm" if str(_settings_now().get("environment.milk_products_ge"))
               == "similar_products" else "ge_mcal_per_kg_dm")             # K247: FMIL with the default products
        key = f"{key}:{col}" if key != "base" else key
        if cls._ENT_CACHE is None or not isinstance(cls._ENT_CACHE, dict) or "_by_year" not in cls._ENT_CACHE:
            cls._ENT_CACHE = {"_by_year": {}}
        byy = cls._ENT_CACHE["_by_year"]
        if key not in byy:
            out = {}
            if key != "base":
                for r in _inputs.current().rows(_sim_name("enteric_feed_factors_{SIMY}.csv"), "environment"):
                    d = out.setdefault(r["animal"], {"ym": float(r["ym"]), "ge": {}, "ge_m": {}})
                    if r["member"]:
                        d["ge_m"].setdefault(r["region"], {}).setdefault(r["member"], {})[r["feed"]] = float(r[col])
                    else:
                        d["ge"].setdefault(r["region"], {})[r["feed"]] = float(r[col])
            else:
                for r in _inputs.current().rows("enteric_feed_factors.csv", "environment"):
                    if not r["ym"]:
                        continue
                    d = out.setdefault(r["animal"], {"ym": float(r["ym"]), "ge": {}})
                    d["ge"].setdefault(r["country"], {})[r["feed"]] = float(r["ge_mcal_per_kg_dm"])
                for d in out.values():
                    for g in d["ge"].values():
                        g["_mean"] = sum(g.values()) / len(g)
            byy[key] = out
        return byy[key]

    @staticmethod
    def enteric_ge(fac, region, country):
        """The gross energy table of a region's animal (_enteric_factors' entry fac): the region's own (2030 runs), else
        its member state's (the base year's table), else the EU's; None without one."""
        if not fac:
            return None
        g = fac["ge"]
        return g.get(region) or g.get(country) or g.get("EU")

    @staticmethod
    def enteric_ge_member(fac, region, member, animal_ge):
        """A CAPRI activity's own gross energy table in a 2030 run (CAPRI's p_emisFeed per MAACT), else its animal's."""
        return (((fac or {}).get("ge_m") or {}).get(region) or {}).get(member) or animal_ge

    def _manure_n2o_factor(self, region, animal):
        """(f_man, f_app, f_gra, f_lea), t N2O-N per t of manure N (capri_data/2017/environment/
        manure_n2o_factors.csv), or None."""
        tab = getattr(self.par, "mn2o_cache", None)
        if tab is None:
            t_ = _inputs.current().csv("manure_n2o_factors.csv", "environment")
            tab = {(r.region, r.animal): (float(r.f_man), float(r.f_app), float(r.f_gra), float(r.f_lea))
                   for r in t_.itertuples()}
            self.par.mn2o_cache = tab
        return tab.get((region, animal))

    def _manure_n2o_tech(self, region):
        """{animal: {technology: (r_hou, r_app)}} (manure_n2o_tech_<SIMY>.csv) and base shares {animal:
        {technology: share}} (ammonia_tech_model_<SIMY>.csv ini, weighted as the supply model reports)."""
        cache = _est.setdefault(self.par, "mn2o_tech_cache", {})
        if region not in cache:
            inp = _inputs.current()
            if not hasattr(self.par, "mn2o_tech_tab"):
                self.par.mn2o_tech_tab = inp.csv(_sim_name("manure_n2o_tech_{SIMY}.csv"), "environment")
                from capri_mod.supply import ammonia_techs as _at
                self.par.amm_tm = _at.load(inp.path(_sim_name("ammonia_tech_model_{SIMY}.csv"), "abatement/ammonia"))
            t = self.par.mn2o_tech_tab[self.par.mn2o_tech_tab["region"] == region]
            eff = {}
            for r in t.itertuples():
                eff.setdefault(r.animal, {})[r.technology] = (float(r.r_hou), float(r.r_app))
            s0 = {}
            for a, subs in (self.par.amm_tm.get(region) or {}).items():
                for sb in subs:
                    for tt in sb["techs"]:
                        s0.setdefault(a, {})[tt["tech"]] = s0.get(a, {}).get(tt["tech"], 0.0) + sb["w"] * tt["ini"]
            cache[region] = (eff, s0)
        return cache[region]

    def _manure_n2o_cascade(self, region, animal, sh, s0):
        """(housing, application) multipliers of manure N2O from the N left after NH3 losses at
        shares sh against the base shares s0, over the animal's CAPRI sub-activities weighted by
        their manure N (ammonia_tech_model.csv; capri_mod/supply/ammonia_techs.stage_n)."""
        from capri_mod.supply import ammonia_techs as _at
        subs = (getattr(self.par, "amm_tm", None) or {}).get(region, {}).get(animal) or []
        if not subs:
            return 1.0, 1.0
        full1 = {t: sh.get(t, s0.get(t, 0.0)) for t in set(s0) | set(sh)}
        H1 = F1 = H0 = F0 = 0.0
        for sb in subs:
            w = float(sb["w"]) * float(sb.get("mrel", 1.0) or 1.0)
            h1, f1 = _at.stage_n(sb, full1)
            h0, f0 = _at.stage_n(sb, {t["tech"]: t["ini"] for t in sb["techs"]})
            H1 += w * h1; F1 += w * f1; H0 += w * h0; F0 += w * f0
        return (H1 / H0 if H0 > 0 else 1.0), (F1 / F0 if F0 > 0 else 1.0)

    def _ad_ch4_factor(self, region, animal, ms, s0):
        """Manure CH4 at the AD share against the base share (ratio), over the animal's sub-activities weighted by
        their manure N; None without AD for the animal. With the sub-activities on the members' herds
        (supply.amm_member_herds; ms from nox.py _option_shares, DEP-9's gap G2a) each sub-activity at its own share
        and initial share (CAPRI's v_Miti per MAACT) and its manure weight at the solution."""
        from capri_mod.settings import current as _cur
        subs = [sb for sb in ((getattr(self.par, "amm_tm", None) or {}).get(region, {}).get(animal) or []) if sb.get("ad")]
        if not subs:
            return None
        s1 = float(ms.get((animal, "AD_AnCh"), s0.get("AD_AnCh", 0.0)) or 0.0)
        b0 = float(s0.get("AD_AnCh", 0.0) or 0.0)
        per_sub = bool(_cur().get("supply.amm_member_herds"))
        F1 = F0 = W = 0.0
        for sb in subs:
            w = float(sb["w"]) * float(sb.get("mrel", 1.0) or 1.0)
            if per_sub and (animal, sb["key"], None) in ms:
                w = float(ms[(animal, sb["key"], None)])
                b0 = next((float(t["ini"]) for t in sb["techs"] if t["tech"] == "AD_AnCh"), b0)
                s1 = float(ms.get((animal, sb["key"], "AD_AnCh"), b0) or 0.0)
            lg, r = sb["ad"]
            act = sb["key"].partition("|")[2]
            k = 0.0 if (self.ad_dairy_ch4 == "capri" and act in CAPMOD_MEMBERS["DCOW"]) else (1.0 - r) / lg
            F1 += w * (1.0 - s1 * k); F0 += w * (1.0 - b0 * k); W += w
        return F1 / F0 if F0 > 0 else 1.0

    def _manure_n2o_full(self, region, animal, sh, s0, wc=(0.0, 0.0)):
        """(housing and storage, application) multipliers of manure N2O at option shares sh against the base shares
        s0 through CAPRI's full cascade (ammonia_techs.n2o), the animal's sub-activities weighted by their manure N;
        None where a sub-activity has no cascade data."""
        from capri_mod.supply import ammonia_techs as _at
        subs = (getattr(self.par, "amm_tm", None) or {}).get(region, {}).get(animal) or []
        if not subs or any(_at.cascade_data(sb) is None for sb in subs):
            return None
        full1 = {t: sh.get(t, s0.get(t, 0.0)) for t in set(s0) | set(sh)}
        H1 = A1 = H0 = A0 = 0.0
        for sb in subs:
            w = float(sb["w"]) * float(sb.get("mrel", 1.0) or 1.0)
            h1, a1 = _at.n2o(sb, full1, wc[1])
            h0, a0 = _at.n2o(sb, {t["tech"]: t["ini"] for t in sb["techs"]}, wc[0])
            H1 += w * h1; A1 += w * a1; H0 += w * h0; A0 += w * a0
        return (H1 / H0 if H0 > 0 else 1.0), (A1 / A0 if A0 > 0 else 1.0)
