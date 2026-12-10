"""Mitigation in the regional model: the ammonia technologies, manure techniques and inhibitors, the winter cover (catch crops), the GHG price terms, histosol fallowing.

RegionalSupplyModel's methods, moved unchanged from capri_mod/supply/supply_module.py (the refactor's split into block mixins,
docs/dev/ARCHITECTURE_REFACTOR.md); the module-level names they use are supply_module's, given to
this module once supply_module is loaded (capri_mod.utils.mixins.inject_names); the annotations are not evaluated
(they name supply_module's types).
"""
from __future__ import annotations

from capri_mod.supply.equations.ghgmiti import (
    p_ghgMiti_pmpParsqr, p_ghgMiti_pmpParsqr_saving, p_ghgMiti_QEmitt_NITR_INH)


def till_n2o_terms(form, ghg_abatement) -> tuple:
    """(current, base): whether GASTOTNETF_'s tillage term (supply_model.gms l. 3392-3393: - sum over ConsTill and NoTill
    of othImpact N2OSYN x v_Miti) counts at the options' shares in the solve and in its base (supply.till_n2o_form,
    register DEP-52). "capri_step", CAPRI's: its Green Deal step (%ghgAbatement% on) has the term at the shares, its 2030
    reference (off) none: in a solve with the scenario's ghgAbatement on the term at the shares (no base term); without
    it the term from the initial shares, 0 at the base point as in CAPRI's reference, with its marginal kept, so the
    options' base stays their first-order point (CAPRI's reference has no options at all; the model's are choices
    calibrated with the term: without it in the baseline DE210000's NoTill moved from 0.009 to 0.049, cloud job f of
    2 December 2026); "initial_shares", the term from the initial shares in every solve (the model's form of 21
    November 2026)."""
    if str(form) == "capri_step" and ghg_abatement:
        return (True, False)
    return (True, True)


def urea_cost_money(year) -> float:
    """The factor on the urea substitution's cost and its calibrated terms (urea_subst_option.csv, the base year's
    money): 1, the real cost in every year (register FIX-17: CAPRI leaves the cost in the base year's money next to the
    simulation year's prices, a clear error), or with supply.urea_cost_as_coded CAPRI's form as coded, 1 / the year's
    money deflator (capri_mod/data/inputs.py money_deflator; the terms are linear in the cost: relSubs0, relSubs1 do not
    depend on it, envind/ammo_tech.gms l. 2840-2977)."""
    from capri_mod.settings import current as _settings
    if not bool(_settings().get("supply.urea_cost_as_coded")) or year is None:
        return 1.0
    from capri_mod.data.inputs import money_deflator
    return 1.0 / float(money_deflator(int(year)))


def _catc_share_y(cc):
    """The region's catch-crop share at the simulation year, cover_crops.csv catc_share_<SIMY> (CAPRI's winter cover
    share at its reference of that year; NaN without a value); the column missing stops the run (no share of another
    year in its place)."""
    from capri_mod.data.inputs import sim_name
    col = sim_name("catc_share_{SIMY}")
    if col not in getattr(cc, "index", ()):
        raise KeyError(f"cover_crops.csv: no column {col} (the catch-crop share at the simulation year)")
    return cc.get(col)


class AbatementBlock:
    def _techs_inside(self) -> bool:
        """CAPRI's ammonia technologies are decision variables of the regional model (technologies on, rations
        available)."""
        return bool(getattr(self.seen, "feed_rations", None) or {})

    def _amm_context(self):
        """(technology blocks per animal, manure N per unit, CAPRI NH3 share, substitution) or None."""
        techs = self._manure_techs()
        _mc = self._mctx()
        man_d = _mc["man_d"] if _mc else None
        env_ = getattr(self.seen, "env_for_surplus", None)
        if not techs or man_d is None or env_ is None:
            return None
        try:
            _sb = env_._substitution(self.data.region_id)
            sub = float(_sb[0]) if _sb else 0.0
            nh3 = (env_._nh3_factors().get(self.data.region_id) or {}).get("manure_share", {})
        except Exception as _exc:
            import warnings as _w
            _w.warn(f"manure technologies skipped for {self.data.region_id}: {_exc!r}")
            return None
        return techs, man_d, nh3, sub

    @staticmethod
    def _amm_scale(subs, mN, f):
        """N (t per activity unit of the sub-activity) per unit of the loss fraction: CAPRI's
        NH3 share of excreted N (its 2030 run, which embodies the base shares) over the loss
        the cascade gives at the base shares, so the accounts match at base."""
        from capri_mod.supply import ammonia_techs as _at
        if subs and all(_at.cascade_data(s) is not None for s in subs):
            # CAPRI's full cascade (n_cascade.py) gives CAPRI's losses per unit of excreted N as they are (checked
            # against its Green Deal reference run): the N per unit of the loss fraction is the manure N itself
            return mN
        L0 = sum(s["w"] * s["mrel"] * _at.loss(s, _at.initial(s)) for s in subs)
        return (mN * f / L0) if L0 > 0 else 0.0

    def _amm_incentive(self, labels) -> bool:
        """Whether the ammonia options are choices of this solve: CAPRI's %ghgTechAmmEndog% on (the run's endotech
        settings; off, set_miti_bounds.gms l. 209-211 fixes them at IniShare) and a policy incentive on N (K63)."""
        _on = getattr(self.seen, "amm_endog", None)
        if _on is None:
            from capri_mod.policy.endotech import effective as _eff
            _on = float(_eff()["ghgTechAmmEndog"]) > 0
        if not _on:
            return False
        return ("N_balance" in labels or "mineral_N" in labels
                or float(getattr(self.seen, "ghg_tax", 0.0) or 0.0) > 0)

    #: the regional NLP's options held at their initial share outside CAPRI's %ghgAbatement% (_options_at_ini): the
    #: fertiliser options (spec "fert_tech": the inhibitor on mineral N, precision farming, variable-rate application,
    #: timing on mineral N), the inhibitor on manure ("mni"), timing on applied manure ("mto") and the legume share
    #: in temporary grassland ("legsh"); the project lead's decision of 10 December 2026 (KNOWN_ISSUES K276)
    OPTIONS_AT_INI = ("fert", "mni", "mto", "legsh")

    def _options_at_ini(self) -> tuple:
        """The options this solve holds at their initial share, 0 for each of OPTIONS_AT_INI (CAPRI's IniShare of
        these options; regional_nlp/abatement.py), or () where they are choices.

        CAPRI's 2030 reference has no mitigation technologies: pol_input/greendeal/ref.gms includes
        pol_input/cap_after_2014/ref.gms and leaves %ghgAbatement% off, so its supply models have no v_Miti (the
        reference's dataOut has no mitiI, FERTTIME or mitiCost rows); the Green Deal scenarios load
        pol_input/greendeal/refpol_endotech_all_sup.gms (greendeal_scenarios.gms l. 58), whose l. 36

            $SETGLOBAL ghgAbatement ON

        makes them choices. CAPRI's Green Deal effect is that scenario against that reference
        (capri_data/validation/greendeal_2030/capri_gd_effect.csv), so the options' adoption is part of it. With
        supply.fert_options_without_ghg_abatement "initial" (the default since 10 December 2026) a solve whose
        scenario has no %ghgAbatement% (ev.ghg_abatement; the baseline's solves) holds these options at 0; "free" keeps
        them choices in every solve (the form of 30 November to 10 December 2026, under which NL410000's baseline took
        timing on applied manure to its bound, 0.899, and left CAPRI's 2030 point, K276). Called after the
        calibration, on the simulation's problem alone, so the calibration and its terms are the same either way."""
        if str(_settings().get("supply.fert_options_without_ghg_abatement")) != "initial":
            return ()
        if bool(getattr(self.ev, "ghg_abatement", False)):
            return ()
        return self.OPTIONS_AT_INI

    @staticmethod
    def _wcs_col() -> str:
        """The column of winter_cover_share.csv that CAPRI's winterCover_ row takes (supply.winter_cover_share):
        "share0", the shares as given, as CAPRI's runs have p_winterCoverShare ("capri"), or "share", the filled
        shares ("filled").

        CAPRI's code: policy/define_greening_limits.gms l. 38-67 fills p_winterCoverShare NUTS2 <- member state <- EU
        under activeGreeningMeasures("ecoSetAside") or, with %ghgAbatement% on, p_ghgTechWinterCov, which the Green
        Deal reference meets (pol_input/greendeal/refpol_endotech_all_sup.gms l. 36 and 162-163); with
        %ghgTechWinterCov% 1, reports/calc_cbalance.gms l. 601-605 (capmod.gms l. 1123, before the simulation's loop)
        includes envind/cover_crops.gms, whose l. 19 includes dat/policy/wintercovershare.gms again, and that file ends
        with p_wintercovershare(rall,pact) = p_wintercovershare0(rall,pact) (cover_crops.gms l. 18's guard "$if not
        defined p_winterCoverShare" is commented out): the simulation takes the data as given. The model's winter
        cover option is always on (no ghgTechWinterCov switch; CAPRI's Green Deal and carbon-tax references set it
        to 1), so "capri" is share0 in every run; CAPRI would keep the filled shares only with ecoSetAside active
        and the option off."""
        return "share0" if str(_settings().get("supply.winter_cover_share")) == "capri" else "share"

    def _catc_spec(self):
        """The winter cover option of this region for the NLP form ({"uaa", "m0", "lb", "ub", "k1", "lin", "sqr",
        "biofix", "row", "rhs"}), or None (switch off, outside the EU without winterCovInAllRmssup, no data). UAAR: the region's base crop area
        (CAPRI's data UAAR, fixed); lb: the Farm-to-Fork requirement's share (e_minCoverCrops), set by the caller in
        the simulation; the winterCover_ row: sum_c winter cover share_c x crop_c + m x UAAR <= UAAR + fallow floor
        (supply_model.gms l. 1979-1992), CAPRI's right-hand side; with the filled shares (supply.winter_cover_share
        "filled") at least the base point's (register DEP-25: with CAPRI's shares the base point holds the row in all
        215 EU units, 2 December 2026; with the filled ones it did not in 97)."""
        if not is_eu(self.data.region_id):
            # CAPRI's %winterCovInAllRmssup% (cover_crops.gms): outside the EU only with it on (the run's endotech
            # settings; until 4 November 2026 never, SUPPLY_NONEU_DESIGN section 4)
            _all = getattr(self.seen, "wintercov_in_all_rmssup", None)
            if _all is None:
                from capri_mod.policy.endotech import effective as _eff
                _all = float(_eff()["winterCovInAllRmssup"]) > 0
            if not _all:
                return None
        opt = _inputs.current().cached(                                   # a missing file is an error (K74)
            "winter_cover_option", lambda inp: inp.csv(_inputs.sim_name("winter_cover_option_{SIMY}.csv"),   # the run's year (K253)
                                                       "abatement/mitigation").set_index("region"))
        cc = getattr(self.data, "cover_crops", None)
        wcs = getattr(self.data, "winter_cover_share", None)
        reg = self.data.region_id
        # supply.catc_option_cal "capri" (KNOWN_ISSUES K235): CAPRI's IniShare, curve and ini-run costsaving0 where the
        # table has CAPRI's term (2030); the model's base share stays the start (m0)
        from capri_mod.settings import current as _cur_st
        capri_ = (str(_cur_st().get("supply.catc_option_cal")) == "capri" and reg in opt.index
                  and "costsaving0_eur_ha" in opt.columns and pd.notna(opt.at[reg, "costsaving0_eur_ha"]))
        _sx = "_capri" if capri_ else ""
        if reg not in opt.index or cc is None or wcs is None or str(opt.at[reg, "case" + _sx]) == "none":
            return None
        base = self._base_levels()
        uaa = float(sum(float(base.get(c, 0.0) or 0.0) for c in CROPS if c in base.index))
        if uaa <= 0:
            return None
        bf = cc.get("biofix_t_n_ha")
        bf = float(bf) if bf is not None and not pd.isna(bf) else 0.0
        m0 = float(opt.at[reg, "ini_share"])
        _wc = self._wcs_col()                         # CAPRI's p_winterCoverShare as its run has it
        row = [(j, float(wcs.at[a, _wc] or 0.0)) for j, a in enumerate(self.acts)
               if a in wcs.index and float(wcs.at[a, _wc] or 0.0) > 0]
        cov0 = sum(float(base.get(self.acts[j], 0.0) or 0.0) * s for j, s in row)
        rhs = uaa + float(getattr(self.ev, "fall_floor", 0.0) or 0.0)
        if _wc != "share0":
            rhs = max(rhs, cov0 + m0 * uaa)
        # the upper bound CAPRI's MaxShare (supply/set_miti_bounds.gms l. 30-34; K74, 29 October 2026: was
        # max(MaxShare, IniShare), the same in every unit, none has its initial share above the maximum)
        # (with "capri" the upper bound at least the base share, so that the base stays feasible; CAPRI's MaxShare is at
        # least its own IniShare; no unit has the model's base share above CAPRI's MaxShare at 2030)
        return {"uaa": uaa, "m0": m0, "lb": 0.0,
                "ub": max(float(opt.at[reg, "max_share" + _sx]), m0) if capri_ else float(opt.at[reg, "max_share"]),
                "k1": float(opt.at[reg, "cost_lin_eur_ha"]), "lin": float(opt.at[reg, "pmp_lin" + _sx]),
                "sqr": float(opt.at[reg, "pmp_sqr" + _sx]), "biofix": bf, "row": row, "rhs": rhs,
                "potential": max(0.0, uaa - cov0), "capri_cal": bool(capri_)}

    def _till_spec(self):
        """CAPRI's conservation and no tillage options of this region for the NLP form (envind/tillage.gms; the table
        tillage_options.csv, tools/build/build_tillage_options.py), or None: outside the EU (CAPRI's %TillInAllRmssup%
        off, tillage.gms l. 586-587), not among the run's active technologies, no data, no tillage crop.
        {"cols": the tillage crops' columns, "techs": [{"name", "m0", "ub", "k1", "lin", "sqr", "n2osyn"}]}: the shares
        v_Miti(cropMiti, tech, CO2SEQ) of the tillage area (the levels of the tillage crops, CAPRI's CFACTOR_ARAB, whose
        DATA(ru, crop, TILLSET, Y) is 1, l. 324), between 0 and MaxShare (1); the cost per ha of tillage area
        costParLin, pmpParLin and pmpParSqr (l. 401-402, 605-849); NoTill's othImpact on the N2O of mineral N
        (l. 579-582), counted as till_n2o_terms has it ("n2o_terms", also ev.till_n2o_terms for the accounts)."""
        self.ev.till_n2o_terms = till_n2o_terms(_settings().get("supply.till_n2o_form"),
                                                getattr(self.ev, "ghg_abatement", False))
        if not is_eu(self.data.region_id):
            return None
        act_ = active_technologies()
        from capri_mod.data.definitions import TILLAGE_CROPS
        opt = _inputs.current().cached(                                   # a missing file is an error (K74)
            "tillage_options", lambda inp: inp.csv(_inputs.sim_name("tillage_options_{SIMY}.csv"),   # the run's year (K253)
                                                   "abatement/mitigation"))
        rows = opt[opt["region"] == self.data.region_id]
        cols = [j for j, a in enumerate(self.acts) if a in TILLAGE_CROPS]
        if rows.empty or not cols:
            return None
        techs = []
        for r in rows.itertuples(index=False):
            if act_ is not None and str(r.technology).upper() not in {str(t).upper() for t in act_}:
                continue
            techs.append({"name": str(r.technology), "m0": float(r.ini_share), "ub": float(r.max_share),
                          "k1": float(r.cost_lin_eur_ha), "lin": float(r.pmp_lin), "sqr": float(r.pmp_sqr),
                          "subs0": float(r.subs0), "n2osyn": float(r.n2osyn),
                          # CAPRI's ini-run costsaving0 (None where the table has none: the base year's, K253)
                          "cs0": None if pd.isna(r.costsaving0_eur_ha) else float(r.costsaving0_eur_ha),
                          # LEACHN_'s second factor (GWPN2OLEA_ rows, supply.ghg_tax_form "capri_rows")
                          "no3slea": float(r.no3slea), "no3mlea": float(r.no3mlea)})
        return {"cols": cols, "techs": techs, "n2o_terms": tuple(self.ev.till_n2o_terms)} if techs else None

    def _buff_spec(self):
        """CAPRI's buffer strips along water courses of this region for the NLP form (envind/bufferStrips.gms; the table
        buffer_strip_options.csv, tools/build/build_buffer_strip_options.py), or None: %ghgTechBuff% off (the
        [endotech] setting ghgTechBuff, 0 in the Green Deal group), no data, no crop area. With it on CAPRI's four
        classes are active (%ghgTechActiveBuff%, set with the switch in the CAP after 2023 reference); no restriction
        to the EU (bufferStrips.gms maps every supply region with a UAA, l. 2102-2111).
        {"uaa": the region's base crop area (CAPRI's v_actLevl(uaaEqu) at the base), "techs": [{"tech", "targ", "m0",
        "ub", "k1", "lin", "sqr", "subs0", "cropyld", "no3mrun", "no3srun", "co2ero", "co2seq"}] in CAPRI's order
        (targNitr, then mitiTechBuff), "setf": the set-aside activities' columns (setfPact: VSET, FALL)}; "ub" the
        MaxShare of landscape.gms with the landscape features on (%ghgTechBiod%)."""
        from capri_mod.policy.endotech import effective as _eff
        if not float(_eff().get("ghgTechBuff", 0.0)) > 0:
            return None
        opt = _inputs.current().cached(                                   # a missing file is an error (K74)
            "buffer_strip_options",                                       # the run's year (K253)
            lambda inp: inp.csv(_inputs.sim_name("buffer_strip_options_{SIMY}.csv"), "abatement/mitigation"))
        rows = opt[opt["region"] == self.data.region_id]
        base = self._base_levels()
        uaa = float(sum(float(base.get(c, 0.0) or 0.0) for c in CROPS if c in base.index))
        if rows.empty or not uaa > 0:
            return None
        from capri_mod.supply.equations.buffer_strips import MITI_TECH_BUFF, TARG_NITR
        by = {(str(r.technology), str(r.target)): r for r in rows.itertuples(index=False)}
        # with the landscape features CAPRI's landscape.gms cuts the wider classes' MaxShare where the options' cumulative
        # reduction of runoff or leaching could pass 100% (l. 263-301; tools/build/build_landscape_options.py), counting
        # biochar's leaching effect where biochar is on
        cut = {}
        e_ = _eff()
        if float(e_.get("ghgTechBiod", 0.0)) > 0:
            lb_ = _inputs.current().cached(                               # a missing file is an error (K74)
                "landscape_buffer_maxshare",
                lambda inp: inp.csv(_inputs.sim_name("landscape_buffer_maxshare_{SIMY}.csv"), "abatement/mitigation"))
            bc_ = 1 if float(e_.get("ghgTechBioChar", 0.0)) > 0 else 0
            cut = {(str(r.technology), str(r.target)): float(r.max_share_landscape) for r in
                   lb_[(lb_["region"] == self.data.region_id) & (lb_["biochar"] == bc_)].itertuples(index=False)}
        techs = []
        for targ in TARG_NITR:
            for t in MITI_TECH_BUFF:
                r = by[(t, targ)]
                techs.append({"tech": t, "targ": targ, "m0": float(r.ini_share),
                              "ub": cut.get((t, targ), float(r.max_share)),
                              "k1": float(r.cost_lin_eur_ha), "lin": float(r.pmp_lin), "sqr": float(r.pmp_sqr),
                              "subs0": float(r.subs0), "cropyld": float(r.cropyld), "no3mrun": float(r.no3mrun),
                              "no3srun": float(r.no3srun), "co2ero": float(r.co2ero), "co2seq": float(r.co2seq_t_ha)})
        setf = [j for j, a in enumerate(self.acts) if a in ("ISET", "GSET", "TSET", "VSET", "FALL")]
        return {"uaa": uaa, "techs": techs, "setf": setf}

    def _biod_spec(self):
        """CAPRI's landscape features for biodiversity of this region for the NLP form (envind/landscape.gms; the table
        landscape_options.csv, tools/build/build_landscape_options.py, its rows for the run's %ghgTechBuff%), or None:
        %ghgTechBiod% off (the [endotech] setting ghgTechBiod, 0 in every CAPRI scenario file of star 3.0), no data, no
        crop area. No restriction to the EU (landscape.gms maps every supply region with a MaxShare, l. 348-357).
        {"uaa": the region's base crop area, "techs": [{"tech", "m0", "ub", "k1", "lin", "sqr", "subs0", "no3lea",
        "no3run", "co2ero", "co2seq"}] in CAPRI's order of mitiTechBiod, "setf": the set-aside activities' columns}."""
        from capri_mod.policy.endotech import effective as _eff
        e_ = _eff()
        if not float(e_.get("ghgTechBiod", 0.0)) > 0:
            return None
        opt = _inputs.current().cached(                                   # a missing file is an error (K74)
            "landscape_options",                                          # the run's year (K253)
            lambda inp: inp.csv(_inputs.sim_name("landscape_options_{SIMY}.csv"), "abatement/mitigation"))
        bf_ = 1 if float(e_.get("ghgTechBuff", 0.0)) > 0 else 0
        rows = opt[(opt["region"] == self.data.region_id) & (opt["buff"] == bf_)]
        base = self._base_levels()
        uaa = float(sum(float(base.get(c, 0.0) or 0.0) for c in CROPS if c in base.index))
        if rows.empty or not uaa > 0:
            return None
        from capri_mod.supply.equations.landscape import MITI_TECH_BIOD
        by = {str(r.technology): r for r in rows.itertuples(index=False)}
        techs = [{"tech": t, "m0": float(by[t].ini_share), "ub": float(by[t].max_share),
                  "k1": float(by[t].cost_lin_eur_ha), "lin": float(by[t].pmp_lin), "sqr": float(by[t].pmp_sqr),
                  "subs0": float(by[t].subs0),
                  "no3lea": float(by[t].no3lea), "no3run": float(by[t].no3run), "co2ero": float(by[t].co2ero),
                  "co2seq": float(by[t].co2seq_t_ha)} for t in MITI_TECH_BIOD if t in by and float(by[t].max_share) > 0]
        setf = [j for j, a in enumerate(self.acts) if a in ("ISET", "GSET", "TSET", "VSET", "FALL")]
        return {"uaa": uaa, "techs": techs, "setf": setf} if techs else None

    def _graz_biochar_spec(self):
        """CAPRI's rotational grazing (envind/grassMiti.gms, %ghgTechGraz%) and biochar (envind/biochar.gms,
        %ghgTechBioChar%) of this region for the NLP form (rotgraz_option.csv, biochar_option.csv;
        tools/build/build_grazing_biochar_options.py): {"graz": {...} or None, "biochar": {...} or None}, each
        {"cols": the columns of the option's area (grazing: the grassland activities, GRSACT; biochar: the crops other
        than GRAE and GRAI, supply_model.gms l. 5079-5082, 5097-5098), "m0", "ub", "k1", "lin", "sqr", "subs0"} and
        biochar's "no3lea" (LEACHN_, l. 3424). Off unless the [endotech] switches ghgTechGraz / ghgTechBioChar are on
        (0 in every CAPRI scenario file)."""
        from capri_mod.policy.endotech import effective as _eff
        e = _eff()
        out = {"graz": None, "biochar": None}
        for key, sw, name, cols in (
                ("graz", "ghgTechGraz", "rotgraz_option_{SIMY}.csv",
                 [j for j, a in enumerate(self.acts) if a in CROPS_ON_LAND["GRAS"]]),
                ("biochar", "ghgTechBioChar", "biochar_option_{SIMY}.csv",
                 [j for j, a in enumerate(self.acts) if a in CROPS and a not in CROPS_ON_LAND["GRAS"]])):
            if not float(e.get(sw, 0.0)) > 0 or not cols:
                continue
            opt = _inputs.current().cached(                               # a missing file is an error (K74)
                name.split("_{SIMY}")[0],                                 # the run's year's file (K253)
                lambda inp, n_=name: inp.csv(_inputs.sim_name(n_), "abatement/mitigation").set_index("region"))
            if self.data.region_id not in opt.index:
                continue
            r = opt.loc[self.data.region_id]
            if not float(r["max_share"]) > 0:
                continue
            out[key] = {"cols": cols, "m0": float(r["ini_share"]), "ub": float(r["max_share"]),
                        "k1": float(r["cost_lin_eur_ha"]), "lin": float(r["pmp_lin"]), "sqr": float(r["pmp_sqr"]),
                        "subs0": float(r["subs0"]), "no3lea": float(r["no3lea"]) if "no3lea" in r.index else 0.0,
                        "co2seq": float(r["co2seq_t_ha"])}
        return out

    def _co2seq_spec(self, out):
        """CAPRI's GWPCO2SEQ_ (supply_model.gms l. 4029-4082) for the NLP form where the scenario prices GLUC
        (p_carbonTax(ru, "GLUC"), the scenario's lur_tax; supply/regional_nlp/co2seq.py), or None (no GLUC price, outside
        the EU, no option). {"tax": EUR per t CO2-eq, "endog": supply.co2seq_shares_in_solve, "ng_cols", "grs_cols": the
        crops other than grassland and the grassland activities, "wc": (othImpact, CO2SEQ IniShare) of the winter
        cover, "till": {option: othImpact}, "legsh": othImpact, "last": the last solve's shares of the buffer strips,
        rotational grazing and biochar (CAPRI's v_miti.l; the initial shares before the first)}. The othImpacts as the
        carbon balance takes them (reports/calc_cbalance.gms l. 665, 684 for the winter cover and tillage, %carbstep%
        1; envind/leg_share.gms l. 80-83), the other options' in their own specs ("co2seq")."""
        tax = float(getattr(self.seen, "gluc_tax", 0.0) or 0.0)
        if not tax > 0 or not is_eu(self.data.region_id):
            return None
        if not any(k in out for k in ("catc", "till", "legsh", "biod", "buff", "graz", "biochar")):
            return None
        from capri_mod.environmental.carbon_report import CarbonRunData
        from capri_mod.environmental.equations.calc_cbalance import p_ghgMiti_othImpact_CO2SEQ
        from capri_mod.supply.equations.leg_share import othImpact_CO2SEQ_LegSh
        R = CarbonRunData.get()
        D, reg = R.D, self.data.region_id
        oi = lambda o: p_ghgMiti_othImpact_CO2SEQ(D.options.get((reg, o), (0.0, 0.0))[0],  # noqa: E731
                                                  D.CALYEA_SIM, D.CALYEA_BAS)
        sp = {"tax": tax, "endog": bool(_settings().get("supply.co2seq_shares_in_solve")),
              "ng_cols": [j for j, a in enumerate(self.acts) if a in CROPS and a not in CROPS_ON_LAND["GRAS"]],
              "grs_cols": [j for j, a in enumerate(self.acts) if a in CROPS_ON_LAND["GRAS"]],
              "last": {"buff": dict(getattr(self.res, "buff_shares", None) or {}),
                       **{k: (getattr(self.res, "graz_biochar_shares", None) or {}).get(k) for k in ("graz", "biochar")}}}
        if "catc" in out:
            sp["wc"] = (oi("WINTERCOV"), float(R.wc_ini.get(reg, 0.0)))
        if "till" in out:
            sp["till"] = {t["name"]: oi(str(t["name"]).upper()) for t in out["till"]["techs"]}
        if "legsh" in out and reg in R.legsh:
            sp["legsh"] = othImpact_CO2SEQ_LegSh(*R.legsh[reg], D.CALYEA_SIM, D.CALYEA_BAS)
        return sp

    def _urea_spec(self):
        """CAPRI's urea substitution of this region for the NLP form (envind/ammo_tech.gms; urea_subst_option.csv,
        tools/build/build_urea_subst_option.py, per member state), or None: not among the run's active technologies, no
        data for the member state. {"m1", "eff", "c1", "c2", "subs0"}: the share v of the mineral N bought that is
        switched from urea, 0 <= v <= MaxShare (the member state's urea share, l. 2354); GASTOTNETF_'s othImpact NH3SYN
        (l. 2358-2361); the cost per t of N bought, costParLin + pmpParLin (Subs0 at IniShare 0) and pmpParSqr (l. 2372,
        3041-3047, 3100-3107). CAPRI's ammonia options carry no restriction to the EU (no InAllRmssup switch in
        ammo_tech.gms): every region whose member state has data."""
        act_ = active_technologies()
        if act_ is not None and "UREASUBST" not in act_:
            return None
        opt = _inputs.current().cached(                                   # a missing file is an error (K74)
            "urea_subst_option", lambda inp: inp.csv("urea_subst_option.csv", "abatement/mitigation").set_index("ms"))
        ms = capri_ms(self.data.region_id)
        if ms not in opt.index:
            return None
        r = opt.loc[ms]
        f = urea_cost_money(getattr(self.data, "sim_year", None))
        return {"m1": float(r["max_share"]), "eff": float(r["nh3_othimpact"]),
                "c1": f * (float(r["cost_lin_eur_t"]) + float(r["pmp_lin"])), "c2": f * float(r["pmp_sqr"]),
                "subs0": f * float(r["subs0"])}

    def _legsh_spec(self):
        """CAPRI's increased legume share in temporary grassland of this region for the NLP form (envind/leg_share.gms;
        legsh_option.csv, tools/build/build_legsh_option.py), or None: not among the run's active technologies, no data
        for the region (the option has no effect there), no OFAR column. {"col", "mix", "m1", "oi", "need_share",
        "fix", "ydiff", "c1", "c2", "subs0", "fcg", "x0"}: the share v of OFAR (v_Miti(OFAR, LegSh, BioFix)), 0 <= v <=
        MaxShare; othImpact BioFix (the member state's, l. 33-47); the part of OFAR's N need in NUTNED_ it removes at
        v = 1; OFAR's fixation per 1000 ha at this solve's yields (e_BIOFIX, t N: the accounts' unit balance, as the
        N-surplus row's coefficients) and the technology mix column's factor on it (p_technFact(NITF, T1) -
        p_technFact(NITF, T2), which fertned.gms l. 205-206 sets to the main output's, techn_mix_2030.csv yield_diff);
        the cost per ha of OFAR, costParLin + pmpParLin (Subs0 at v = 0) and pmpParSqr (l. 40-42); CAPRI's
        p_fertCostGains (l. 53-73, per ha of OFAR), which the calibration adds to the linear term with
        supply.fert_option_cal = "capri" (regional_nlp/calibration.py); OFAR's base level."""
        act_ = active_technologies()
        if act_ is not None and "LEGSH" not in act_:
            return None
        if "OFAR" not in self.acts:
            return None
        opt = _inputs.current().cached(                                   # a missing file is an error (K74)
            "legsh_option", lambda inp: inp.csv(_inputs.sim_name("legsh_option_{SIMY}.csv"),   # the run's year (K253)
                                                "abatement/mitigation").set_index("region"))
        rid = self.data.region_id
        if rid not in opt.index:
            return None
        r = opt.loc[rid]
        j = self.acts.index("OFAR")
        env_ = getattr(self.seen, "env_for_surplus", None)
        if env_ is None:
            return None
        mint = dict(getattr(self.ev, "n_intensity", {}) or {})
        _mi = {k_: v_ for k_, v_ in mint.items() if k_ in ("OFAR", "__credit__")}
        fix = float(env_.unit_nitrogen_balance("OFAR", self.data.yields, rid, _mi,
                                               yields_scen=self._yields_scen_now()).get("n_fixation", 0.0) or 0.0)
        mixc = dict(getattr(self.ev, "mix_cols", None) or {})
        tm_ = getattr(self.data, "techn_mix", None)
        kz = mixc.get("OFAR")
        ydiff = float(tm_.at["OFAR", "yield_diff"]) if (kz is not None and tm_ is not None and "OFAR" in tm_.index) else 0.0
        xb = self._base_levels()
        return {"col": j, "mix": kz, "m1": float(r["max_share"]), "oi": float(r["othimpact_biofix"]),
                "need_share": float(r["need_share"]), "fix": fix, "ydiff": ydiff,
                "c1": float(r["cost_lin_eur_ha"]) + float(r["pmp_lin"]), "c2": float(r["pmp_sqr"]),
                "subs0": float(r["subs0"]), "fcg": float(r["fert_cost_gains"]),
                "x0": float(xb.get("OFAR", 0.0) or 0.0)}

    def _supp_fat_spec(self):
        """CAPRI's ration fat limit with linseed for the NLP form (SupplementPerc_, supply/supply_model.gms l. 608-633;
        capri_regional_nlp._supplement_fat_block): per cattle animal with the linseed column (LINE_Tot,
        supplement_effects.csv; supply/livestock.py _genetics_columns), {"col": the column, "shr": ShrOfDM (linseed's fat
        as a share of the dry matter), "D": the dry-matter intake per head and year, CAPRI's 2030 p_animReq(DRMA) x 365
        of the animal's activities (supplement_effects.csv dm_intake, the basis of the column's dosage and cost too;
        until 23 November 2026 breeding.gms's estimate at the run's requirements, register DEP-53), "fat": {feed: kg of
        fat per kg as fed} (supplement_fat.csv, tools/build/build_supplement_fat.py)}; {} without a linseed column."""
        gc = {a: j for (a, o), j in (getattr(self.ev, "genet_cols", None) or {}).items() if o == "LINE_Tot"}
        if not gc:
            return {}
        tab = getattr(self.data, "genetics_effects", None) or {}
        rats = getattr(self.seen, "feed_rations", None) or {}
        fat = _inputs.current().cached(                                   # a missing file is an error (K74)
            "supplement_fat", lambda inp: {k: dict(zip(g["feed"], g["tot_fat"].astype(float)))
                                           for k, g in inp.csv(_inputs.sim_name("supplement_fat_{SIMY}.csv"), "abatement/mitigation")
                                           .groupby(["region", "animal"])})
        rid = self.data.region_id
        out = {}
        for a, j in gc.items():
            e, r = tab.get((a, "LINE_Tot")), rats.get(a)
            f_ = fat.get((rid, a))
            if e is None or r is None or f_ is None:
                continue
            D = float(e.get("dm_intake", float("nan")))
            if not D > 0:
                raise ValueError(f"{rid} {a}: no dry-matter intake (dm_intake) in supplement_effects.csv for the linseed "
                                 "column (tools/build/build_supplement_effects.py)")
            out[a] = {"col": int(j), "shr": float(e["shr_of_dm"]), "D": D, "fat": f_}
        return out

    def _nlp_abatement_spec(self, labels):
        """CAPRI's abatement options for the NLP form (ghgAbatement; capri-mod: the manure techniques with feeding inside):
        the ammonia options with their loss cascade, the fertiliser options (regional shares) on the crops' mineral N,
        the nitrification inhibitor on manure. {} where off."""
        out = {}
        if not self._techs_inside():
            return out
        _cs = self._catc_spec()
        if _cs is not None:
            out["catc"] = _cs
        _ts = self._till_spec()
        if _ts is not None:
            out["till"] = _ts
        _bs = self._buff_spec()
        if _bs is not None:
            out["buff"] = _bs
        _ds = self._biod_spec()
        if _ds is not None:
            out["biod"] = _ds
        for _k, _v in self._graz_biochar_spec().items():
            if _v is not None:
                out[_k] = _v
        _us = self._urea_spec()
        if _us is not None:
            out["urea"] = _us
        _ls = self._legsh_spec()
        if _ls is not None:
            out["legsh"] = _ls
        ctx = self._amm_context()
        techs = self._tech_list()
        if ctx is not None and techs:
            subs, man_d, nh3, sub = ctx
            sc = {a: self._amm_scale(ss, float(man_d.get(a, 0.0) or 0.0), float(nh3.get(a, 0.0) or 0.0))
                  for a, ss in subs.items() if a in self.acts}
            out["amm"] = {"techs": techs, "subs": subs, "sc": sc, "wc": self._winter_cover_shares()}
            if (self._gwp_rows_on() and float(getattr(self.seen, "ghg_tax", 0.0) or 0.0) > 0
                    and str(_settings().get("environment.manure_n_form")) == "cascade"):
                # the animals whose manure N2O and indirect N2O are CAPRI's rows in the NLP (supply.ghg_tax_form
                # "capri_rows"; regional_nlp/gwp_rows.py N2OMAN_rows): every sub-activity with the cascade's data, as
                # the accounts' cascade form (environment.manure_n_form "cascade") counts them
                from capri_mod.supply import ammonia_techs as _at_r
                out["amm"]["man_rows"] = sorted(a for a, ss in subs.items() if float(sc.get(a, 0.0) or 0.0) > 0 and ss
                                                and all(_at_r.cascade_data(s_) is not None for s_ in ss))
        _tl = getattr(self.seen, "fert_techs_all", None) or []
        if _tl:
            ft = [(nm_, nmin_, a_, b_, smx_) for (nm_, nmin_, a_, b_, s0_, smx_) in _tl]
            mr = self._crop_mineral_now()
            cr = [(list(self.acts).index(c_), v_) for c_, v_ in mr.items() if c_ in self.acts and v_ > 0]
            if ft and cr:
                out["fert_tech"] = {"crops": cr, "techs": ft, "ecap": fert_efficiency_cap(self.data.region_id),
                                    "emical": dict(getattr(self.seen, "fert_techs_emical", None) or {}),
                                    "beta_capri": dict(getattr(self.seen, "fert_techs_beta", None) or {})}
        _cq = self._co2seq_spec(out)
        if _cq is not None:
            out["co2seq"] = _cq
        if self._ni_inside():
            # the options on applied manure: the inhibitor on manure (mni) and fertiliser timing on manure (mto),
            # manure_timing.py
            self._nlp_manure_options_spec(out)
        return out

    def _nlp_tax_terms(self, tax, c, abat):
        """CAPRI's emission tax (ghgTax) in the NLP form, where mineral N is the fertilisation block's purchases
        (v_netPutQuant(NITF)): the soil N2O of mineral N is taxed on the purchases, so every term of the former conic form
        that priced mineral N through a fixed substitution comes out. The activities' own coefficients (ghg_tax.py, finite
        differences of the accounts at the baseline) need no change: the baseline of the NLP form hands the accounts its
        purchases (mineral_n_alloc), which they hold fixed, so those coefficients carry no mineral N2O.
          purchases        tax x (direct + volatilised x indirect) per t N; with the nitrification inhibitor the
                           accounts' side-effect factor on its share of mineral N
          manure trade     the export and import columns lose the tax on the mineral N they were taken to move
          ammonia options  their manure N2O through the cascade and the indirect N2O of the NH3
                           they keep; not the mineral N it displaces (purchases)
          inhibitor on manure  the tax value per t of manure N treated without the mineral N it displaces
        Returns (ghg_min for the NLP spec, c)."""
        from capri_mod.environmental.environmental_module import GWP_N2O
        k = M_N2O / M_N2O_N * GWP_N2O
        # CAPRI's N2OSYN and the mineral part of N2OAMM from the region's MITERRA fractions, as the accounts take them
        # (_mineral_n2o_parts; until 31 October 2026 IPCC's EF1 and 10% x EF4 here while the accounts had moved to
        # MITERRA on 27 October, KNOWN_ISSUES K107)
        dn_, dv_ = self._mineral_n2o_parts()
        ef_d, ef_v = dn_ * k, dv_ * k
        # (with CAPRI's GWPN2OLEA_ row in the NLP the purchases' and the manure trade's leaching N2O is the row's)
        ef_l = 0.0 if self._lea_row_on(abat) else self._ef_mineral_lea()
        out = {"d": tax * ef_d / 1000.0, "v": tax * ef_v / 1000.0, "nitr": None, "l": tax * ef_l / 1000.0}
        l2 = fert_side_value(self.data.region_id, "NITR_INH", "N2OSYN")
        l3 = fert_side_value(self.data.region_id, "NITR_INH", "NH3SYN")
        if l2 is not None and l3 is not None:
            out["nitr"] = (float(l2), float(l3))
        c = np.asarray(c, float).copy()
        pc = getattr(self.ev, "pool_cols", None) or []
        if len(pc) == 2:
            g_ = tax * float(getattr(self.ev, "pool_avail", 0.0) or 0.0) * (self._ef_mineral_n2o() + ef_l) / 1000.0
            if pc[0] < len(c):
                c[pc[0]] -= g_                       # export: paid the mineral N it was taken to buy
            if pc[1] < len(c):
                c[pc[1]] += g_                       # import: credited the mineral N it was taken to save
        if abat.get("amm"):
            abat["amm"]["tax_nh3"] = tax * self._ef_nh3_n2o() / 1000.0
        nip = getattr(self.ev, "nlp_nip", None)
        if abat.get("mni") and nip is not None:
            abat["mni"]["vtax"] = float(abat["mni"]["vtax"]) - tax * float(nip["sub"]) * float(nip["nman"]) \
                * self._ef_mineral_n2o()
        return out, c

    def _cover_n_increment(self) -> float:
        """N (t) from the catch crops added by the Farm-to-Fork requirement: increment (1000 ha)
        x CAPRI's BioFix (t N per ha) x 1000."""
        cv = getattr(self.ev, "cover", None)
        return float(cv["delta"]) * float(cv["biofix"]) * 1000.0 if cv else 0.0

    def _cover_crop_requirement(self, reduction: float, organic_share) -> None:
        """CAPRI's minimum catch-crop area under the Farm-to-Fork targets (e_minCoverCrops).

        pol_input/greendeal/organic_io.gms (coverCrop 50%) and conventional_io.gms (coverCrop =
        pesticide cut / 2, on the remaining target): with o the region's organic area target and
        r the pesticide cut (shares),
            minimum CATC = [0.5 o + 0.5 max(0, r - o)] x (UAAR - sum_c crop_c x winter cover share_c)
                           + baseline CATC
        CAPRI subtracts the area under winter cover with p_winterCoverShare0, the shares as given
        (NUTS2 entries for Austria and a few German regions only), so elsewhere the requirement is on
        the whole UAAR: in CAPRI's Green Deal run (lnds8_org18_pest20) the catch crops rise by 9.5-10.5%
        of UAAR in 182 of 207 EU units. Its winterCover_ row takes the same shares in CAPRI's runs
        (supply.winter_cover_share "capri", the default since 2 December 2026: define_greening_limits.gms
        fills them NUTS2 <- member state <- EU, but with the winter cover option on the carbon balance's
        include of envind/cover_crops.gms sets them back to the data as given (abatement.py _wcs_col);
        "filled" the model's reading until then); where the requirement exceeds the land that row
        leaves at the base point it is capped there (REGISTERED, KNOWN_ISSUES K170: with the filled shares
        CAPRI's Farm-to-Fork targets exceeded it in about 100 units; until 18 November 2026 the filled
        shares were used for the requirement too, supply.cover_crop_requirement_area "filled"). Sets
        self.ev.cover: requirement and increment (1000 ha), UAAR, catch-crop N per ha and cost per ha."""
        cc = getattr(self.data, "cover_crops", None)
        wcs = getattr(self.data, "winter_cover_share", None)
        if cc is None or wcs is None or reduction <= 0:
            return
        base = self._base_levels()
        uaa = float(sum(float(base.get(c, 0.0) or 0.0) for c in CROPS if c in base.index))
        if uaa <= 0:
            return
        _wc = self._wcs_col()                         # the winterCover_ row's shares (supply.winter_cover_share)
        covered = sum(float(base.get(c, 0.0) or 0.0) * float(wcs.at[c, _wc] or 0.0)
                      for c in wcs.index if c in base.index)
        # the area the requirement applies to: CAPRI's, UAAR less the crops under winter cover by the shares as given
        # (p_winterCoverShare0; supply.cover_crop_requirement_area "capri", the default since 18 November 2026), or
        # by the filled shares ("filled", capri-mod's form until then)
        if str(_settings().get("supply.cover_crop_requirement_area")) == "capri" and "share0" in wcs.columns:
            covered_req = sum(float(base.get(c, 0.0) or 0.0) * float(wcs.at[c, "share0"] or 0.0)
                              for c in wcs.index if c in base.index)
        else:
            covered_req = covered
        targets = getattr(self.data, "organic_targets_pp", None)
        o = 0.0
        if organic_share:
            v = targets.get("uaa_pp") if (targets is not None and hasattr(targets, "get")) else None
            o = (float(v) / 100.0 * self._organic_target_scale(float(organic_share)) if v is not None and not pd.isna(v)
                 else max(0.0, float(organic_share) - self._organic_baseline()))
        f = 0.5 * o + 0.5 * max(0.0, reduction - o)
        c0 = float(_catc_share_y(cc) or 0.0) * uaa
        pot = max(0.0, uaa - covered)                  # the land the winterCover_ row leaves at the base point
        req = min(f * max(0.0, uaa - covered_req) + c0, max(pot, c0))
        bf = cc.get("biofix_t_n_ha")
        self.ev.cover = {"req": req, "delta": max(0.0, req - c0), "base": c0, "uaa": uaa, "potential": pot,
                       "req_area": max(0.0, uaa - covered_req),
                       "biofix": float(bf) if bf is not None and not pd.isna(bf) else 0.0,
                       "cost": float(cc.get(_inputs.sim_name("catc_cost_eur_ha_{SIMY}"), 0.0) or 0.0)}   # the run's year (K253)

    def _manure_techs(self):
        """CAPRI's ammonia technologies for this region: {animal: [sub-activity block]}
        (ammonia_tech_model_<SIMY>.csv of the run's year, capri_mod/supply/ammonia_techs.py)."""
        from capri_mod.supply import ammonia_techs as _at
        techs = _at.load(_inputs.current().path(_inputs.sim_name("ammonia_tech_model_{SIMY}.csv"), "abatement/ammonia")).get(self.data.region_id, {})
        # Cost basis (KNOWN_ISSUES K63): CAPRI prices the options per animal place, places = v_actLevl x DAYS / 365
        # (GHG_Mit_Cost_), and stock_factor is DAYS / 365 per unit of CAPRI's activity level. The model's animal units
        # are its own heads (capri_level_ratio = model heads per CAPRI level unit: fattening pigs ~0.5, bulls ~0.4,
        # heifers ~0.2, poultry 250-1000), while the N an option saves is per model head (manure N per head). Places
        # per model head are therefore stock_factor / ratio; before 21 October 2026 the cost used stock_factor per
        # model head, so per unit of N saved the options of those animals cost ratio x CAPRI's (fattening pigs about
        # half, poultry 250-1000 times). Copies: _at.load's table is shared.
        rat = getattr(self.data, "capri_level_ratio", None)
        if techs and rat is not None:
            out = {}
            for a, subs in techs.items():
                r_ = rat.get(a) if hasattr(rat, "get") else None
                r_ = float(r_) if r_ is not None and r_ == r_ and float(r_) > 0 else 1.0
                out[a] = [dict(s_, stock=float(s_["stock"]) / r_) for s_ in subs] if r_ != 1.0 else subs
            return out
        return techs

    def _wc_fixed(self) -> bool:
        """CAPRI's Green Deal group fixes the winter cover option's share (pol_input/greendeal/greendeal_scenarios.gms
        l. 86-105, FixMiti with only wintercov fixed; supply/set_miti_bounds.gms l. 556-566: v_Miti(CATC, WinterCov)
        = p_fixMiti = 1e-6; its Green Deal run reports SHARE CATC WinterCov 1e-6 in every unit): the catch crops are
        then the CATC activity at its input cost, steered by the requirement (e_minCoverCrops) and winterCover_ only,
        and they do not change the loss cascade (supply.greendeal_winter_cover "capri", K170). Outside the group, the
        same form where CAPRI's run has no winter cover option (_wc_reference, K188)."""
        if bool(getattr(self.ev, "greendeal_group", False)) and \
                str(_settings().get("supply.greendeal_winter_cover")) == "capri":
            return True
        return self._wc_reference()

    def _wc_reference(self) -> bool:
        """CAPRI's catch crops where its run has no mitigation options (K188). The options exist only with
        %ghgAbatement% on, which only the endogenous- and exogenous-technology policy files set
        (pol_input/greendeal/refpol_endotech_all_sup.gms l. 36, pol_input/ecampa/carbtax50_endotech_set12.gms l. 66,
        pol_input/cap_after_2023/refpol_*.gms; off by default, capmod/set_global_variables.gms l. 215). CAPRI's 2030
        reference (pol_input/greendeal/ref.gms with cap_after_2014/ref.gms) runs without them: its results report no
        WinterCov entry for CATC, and in each of the 82
        EU units with catch crops CATC's input cost equals 0.3 x the ecological set-aside rule's dual (dataOut D_OBJC =
        -D_ecoSetAside: CATC is an activity at its input cost, and the rule binds at cost / 0.3, the dual CAPRI's fallow,
        set-aside and pulses carry; PT18 49.53 EUR/ha, the rule 165). So the catch crops are the CATC activity at its
        input cost (no option cost curve) in the calibration and in every run without an emission tax; with a tax
        (CAPRI's carbon-tax file, ghgAbatement on without FixMiti) the option is chosen with its cost curve
        (supply.reference_winter_cover "capri"; "option": capri-mod's form until 20 November 2026, the option in every
        run, which left the rule's multiplier at zero at the base)."""
        if str(_settings().get("supply.reference_winter_cover")) != "capri":
            return False
        return float(getattr(self.seen, "ghg_tax", 0.0) or 0.0) <= 0.0

    @staticmethod
    def _catc_fills_rule(spec) -> bool:
        """Whether the base's catch crops fill the ecological set-aside rule (policy.py _cap_rules_spec catc_fill,
        K188): CAPRI's calibration sizes CATC to the requirement less the other EFA activities (prep_cal.gms l. 68-99)."""
        return bool(((spec.get("cap_rules") or {}).get("ecoSetAside") or {}).get("catc_fill", False))

    def _winter_cover_shares(self):
        """(base, current) winter cover share of the region, CAPRI's v_Miti(CATC, WinterCov): the catch-crop share at the
        simulation year (cover_crops.csv catc_share_<SIMY>, CAPRI's value) and, under the Farm-to-Fork catch-crop requirement, the required
        area over UAAR (self.ev.cover)."""
        cc = getattr(self.data, "cover_crops", None)
        w0 = 0.0
        if cc is not None and hasattr(cc, "get"):
            v = _catc_share_y(cc)
            w0 = float(v) if v is not None and not pd.isna(v) else 0.0
        if self._wc_fixed():
            return w0, w0                                           # the Green Deal group's fixed share (K170)
        if getattr(self.sv, "wc_solved", None) is not None:
            return w0, float(self.sv.wc_solved)                     # chosen in the NLP form
        cv = getattr(self.ev, "cover", None)
        w1 = float(cv["req"]) / float(cv["uaa"]) if cv and float(cv.get("uaa", 0.0) or 0.0) > 0 else w0
        return w0, w1

    def _apply_manure_techs(self, lam: float):
        """CAPRI's ammonia technologies, adopted under the N shadow price
        (docs/MITIGATION_IN_SUPPLY.md; CAPRI ammo_tech.gms + supply_model.gms).

        Per sub-activity, shares from CAPRI's first-order conditions (ammonia_techs.choose):
        marginal cost thresh + slope (s - ini) (CAPRI's calibrated kappa2 + gamma), marginal
        benefit lam x substitution factor x N saved per unit of share through the loss
        cascade; manure-management options share one limit (TotMit_, NH3MAN), application
        options another (NH3APP). Effects: the animal's N-row coefficient falls by sub x N
        saved; the extra cost per unit comes off its margin. At lam = 0 the base shares are
        recorded (for reporting)."""
        if self._techs_inside():
            return          # decided inside the regional model: keep its results
        from capri_mod.supply import ammonia_techs as _at
        ctx = self._amm_context()
        shares = {}
        if ctx is not None and lam and lam > 0:
            techs, man_d, nh3, sub = ctx
            for a, subs in techs.items():
                mN, f = float(man_d.get(a, 0.0) or 0.0), float(nh3.get(a, 0.0) or 0.0)
                if a not in self.acts or mN <= 0 or f <= 0:
                    continue
                sc = self._amm_scale(subs, mN, f)
                for s in subs:
                    shares[(a, s["key"])] = _at.choose(s, lam * sub, sc * s["mrel"])
        self._amm_record(shares)
        for a, c in (getattr(self.ev, "amm_cost", None) or {}).items():
            if c and a in self.net_revenues.index:
                self.net_revenues[a] = float(self.net_revenues[a]) - c
                self._nr_item(a, "I", "mitiI", c)

    def _apply_manure_inhibitor(self, lam: float):
        """CAPRI's nitrification inhibitors on applied manure (target N2OMAN, envind/ghgMiti.gms):
        manure N counts x (1 + share x NMAN) in the crop nutrient balance (NUTNED_), so the same
        crop need is met with less mineral N. NMAN as NMIN from QEmitt; restricted where
        over-fertilisation is low relative to the manure availability factor a (restMitFert):
        NMAN = 0 if x + 0.1 <= a, ((x + 0.1)/a - 1) ** 1.1 where smaller. Maximum share = 1 - the
        grazing share of manure N. Cost per tonne of manure N (GHG_Mit_Cost_: x v_ManureNPK),
        calibrated as the other options without farm-size curves (relSubs 1.2/0.2). Value per t
        of manure N: N-balance price x a x NMAN (the mineral N it replaces). Its share is separate
        from the mineral-fertiliser options (TotMitFertMan_), outside Tot_MitFert_.
        REGISTERED: the crop-need floor on mineral N keeps a x manure without the gain."""
        self.ev.manure_ni_relief, self.ev.manure_ni_nh3 = {}, {}
        if self._ni_inside():
            return                       # decided inside the regional model
        tax = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        lam = float(lam or 0.0)
        if lam <= 0 and tax <= 0:
            return
        P = self._manure_inhibitor_params()
        if P is None:
            return
        sub, nman, smax, S0, slope, app_nh3, v_tax, man_d = (P[k] for k in (
            "sub", "nman", "smax", "S0", "slope", "app_nh3", "v_tax", "man_d"))
        v = 1000.0 * lam * sub * nman + v_tax                # EUR per t of manure N
        sh = min(max((v - S0) / slope, 0.0), smax)
        if sh <= 0:
            return
        c_t = S0 * sh + 0.5 * slope * sh * sh               # EUR per t of manure N
        for a in self.acts:
            mN = float(man_d.get(a, 0.0) or 0.0)
            if mN <= 0:
                continue
            self.ev.manure_ni_relief[a] = sub * nman * sh * mN
            if a in self.net_revenues.index:
                # option cost; under the emission tax the tax saved per head at this share (the animal's own
                # coefficient is taken at no adoption) - the N value reaches the animal through the N row instead
                self.net_revenues[a] = float(self.net_revenues[a]) - (c_t - v_tax * sh) * mN / 1000.0
                self._nr_item(a, "I", "mitiI", (c_t - v_tax * sh) * mN / 1000.0)
            if a in app_nh3:
                self.ev.manure_ni_nh3[a] = sh * app_nh3[a]      # t NH3-N per activity unit

    def _ni_inside(self) -> bool:
        """Inhibitors on manure as a decision of the regional model (no N-price search)."""
        return self._techs_inside()

    def _manure_inhibitor_params(self, rows_acts=(), in_cascade=False):
        """The parameters of CAPRI's inhibitor on manure for this region (see _apply_manure_inhibitor), or None:
        sub, nman, smax, S0, slope (EUR per t of manure N), app_nh3 (t NH3-N per activity unit at full adoption),
        v_tax (EUR per t of manure N treated), man_d (t manure N per activity unit). rows_acts: the animals whose
        application N2O is the NLP's row (supply.ghg_tax_form "capri_rows"), left out of v_tax's N2OAPP part."""
        tax = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        # national entry (fert_options_jul15.csv is keyed by CAPRI codes)
        _ms = capri_ms(self.data.region_id)
        ni = next((t for t in fert_option_table().get(_ms, []) if str(t.option).upper() == "NITR_INH"), None)
        act_ = active_technologies()
        if ni is None or (act_ is not None and "NITR_INH" not in act_):
            return
        ctx = self._amm_context()
        if ctx is None:
            return
        techs, man_d, nh3, sub = ctx
        if sub <= 0:
            return
        q0, k1 = float(ni.QEmitt_noc), float(ni.costParLin)
        q = p_ghgMiti_QEmitt_NITR_INH(q0, param("NITR_INH_EMISSION_FACTOR"))   # ghgMiti.gms l. 110: also for N2OMAN
        if not (q > 0 and q0 > q and k1 > 0):
            return
        nman = (q0 / q - 1.0) ** param("P_FERT_EFF_COR")
        # CAPRI's availability of excreted manure N at the calibration point (v_nutAvailFactExcr.l(ru, "mann"),
        # npk_region_2030.csv excr_avail): the restriction (restMitFert) and p_manureShadVal take it
        from capri_mod.fert.npk import NPKData as _NPK
        from capri_mod.supply.equations.ghgmiti import othImpact_NMAN_restMitFert, p_manureShadVal
        _npk = _NPK.get()
        _t = _npk.region(_npk.capri_region(self.data.region_id) or self.data.region_id, "N")
        _av = getattr(_t, "excr_avail", None) if _t is not None else None
        _av = float(_av) if _av is not None and _av == _av else None
        x = overfert_factor(self.data.region_id)
        if x is not None and _av is not None:
            nman = othImpact_NMAN_restMitFert(nman, x, param("OVERFERT_MARKUP"), _av, param("P_FERT_EFF_COR"))
            if nman <= 0:
                return
        # maximum share: manure N not dropped on pasture (grazing shares of the ammonia data; manure_timing.py)
        base = self._base_levels()
        smax = self._manure_max_share(techs, man_d)
        if smax <= 0:
            return
        r0, r1 = param("MITI_RELSUBS0"), param("MITI_RELSUBS1")              # ghgMiti.gms l. 885-887, 904-906
        S0, slope = r0 * k1, p_ghgMiti_pmpParsqr(k1, r1, r0, smax, 0.0)
        # CAPRI's linear term in its own form (supply.fert_option_cal "capri"; envind/ghgMiti.gms l. 1061-1071):
        # pmpParlin_fertTechNoSD with NMAN and p_manureShadVal at IniShare 0, as the increment over S0
        _pf0 = SupplyModule._nitf_price_ms(_ms)
        beta_capri = None
        if _pf0 and _av is not None:
            from capri_mod.supply.equations.ghgmiti import pmpParlin_fertTechNoSD
            beta_capri = pmpParlin_fertTechNoSD(k1, r0, slope, 0.0, nman, p_manureShadVal(_pf0, _av)) - k1 * (r0 - 1.0)
        if SupplyModule.fert_slope_with_saving:
            # CAPRI's pmpParSqr of the inhibitor on manure (envind/ghgMiti.gms l. 1036-1050), as the mineral options'
            # (_fert_techs, the same switch): + nmE x p_manureShadVal x ((1 + nmE m1)^-2 - (1 + nmE m0)^-2) / (m1 - m0),
            # m0 = IniShare 0, m1 = MaxShare; nmE = NMAN (EmiCalman is commented out in CAPRI, l. 945-958);
            # p_manureShadVal = the member state's unit value of mineral N x the region's availability of excreted
            # manure N (v_nutAvailFactExcr, l. 871; npk_region_2030.csv excr_avail)
            _pf = SupplyModule._nitf_price_ms(_ms)
            if _pf and _av is not None:
                slope += p_ghgMiti_pmpParsqr_saving(nman, p_manureShadVal(_pf, _av), 0.0, smax)
        # application NH3 side effect (ghgMiti.gms l. 557-563, p_litRevFertTechs NH3APP): on
        # treated manure the application emission factor is (1 - lit) x (1 + NMAN) times
        # NOC's; base = the cascade's application loss at the ammonia options' latest shares
        from capri_mod.supply import ammonia_techs as _at
        lit = fert_side_value(self.data.region_id, "NITR_INH_MAN", "NH3APP")
        f_app = ((1.0 - lit) * (1.0 + nman) - 1.0) if lit is not None else 0.0
        last = getattr(self.sv, "amm_last", None) or {}
        app_nh3 = {}                                         # t NH3-N per activity unit at full adoption
        for a in self.acts:
            mN = float(man_d.get(a, 0.0) or 0.0)
            if mN > 0 and f_app and a in techs and float(nh3.get(a, 0.0) or 0.0) > 0:
                subs = techs[a]
                sc = self._amm_scale(subs, mN, float(nh3[a]))
                app = sum(s_["w"] * sc * s_["mrel"] * _at.app_loss(s_, last.get((a, s_["key"]), _at.initial(s_)),
                                                                    self._winter_cover_shares()[1])
                          for s_ in subs)
                app_nh3[a] = f_app * app
        v_tax = (self._manure_inhibitor_tax_value(tax, sub, nman, man_d, app_nh3, base, rows_acts, in_cascade)
                 if tax > 0 else 0.0)
        return {"sub": sub, "nman": nman, "smax": smax, "S0": S0, "slope": slope, "app_nh3": app_nh3,
                "v_tax": v_tax, "man_d": man_d, "beta_capri": beta_capri}

    def _manure_inhibitor_tax_value(self, tax, sub, nman, man_d, app_nh3, base, rows_acts=(), in_cascade=False) -> float:
        """CAPRI's emission tax on inhibitors on manure (the inhibitors on manure under the emission tax): EUR per t of manure N treated, the tax on the
        emissions it saves, as the accounts count them - (1) the mineral N it displaces (sub x NMAN per t) at the soil
        N2O factor; (2) application N2O x CAPRI's literature effect N2OAPP (EnvironmentalModule: fa x (1 - share x
        lit)), from the animals' application factor per t of excreted N; less (3) the indirect N2O of the extra
        application NH3 (NH3APP). Weighted over the region's animals by their base manure N (REGISTERED: weights and the
        ammonia cascade multiplier on application N2O held at base). The application factor: with the accounts on CAPRI's
        loss cascade (environment.manure_n_form "cascade") the cascade's L(N2O, Appl) at the initial option shares, as
        the accounts count it (until 29 November 2026 the reference shares' f_app, CAPRI's 2017 items, also in the
        cascade form); else f_app. rows_acts: the animals whose application N2O is the NLP's own row
        (supply.ghg_tax_form "capri_rows"), left out of (2). in_cascade: the regional NLP takes the options on applied
        manure in its loss cascade (manure_timing.py, since 30 November 2026): (3) is then the cascade's (the NH3 kept,
        regional_nlp/abatement.py) and left out here, and (2) takes CAPRI's othImpact 1 - (1 - lit)(1 + NMAN)."""
        from capri_mod.environmental.environmental_module import EF_SOIL_N2O_INDIRECT, GWP_N2O
        env_ = getattr(self.seen, "env_for_surplus", None)
        k = M_N2O / M_N2O_N * GWP_N2O
        v = sub * nman * self._ef_mineral_n2o()
        lit2 = fert_side_value(self.data.region_id, "NITR_INH_MAN", "N2OAPP")
        tot = n2o = nh3x = 0.0
        csh = None
        if lit2 and env_ is not None and str(_settings().get("environment.manure_n_form")) == "cascade":
            csh = env_.manure_cascade_shares(self.data.region_id, base, None, initial=True) or {}
        for a in self.acts:
            mN = float(man_d.get(a, 0.0) or 0.0); x = float(base.get(a, 0.0) or 0.0)
            if mN <= 0 or x <= 0:
                continue
            tot += mN * x
            nh3x += float(app_nh3.get(a, 0.0)) * x
            if lit2 and env_ is not None and a not in rows_acts:      # (rows_acts: in the NLP's N2OAPP row)
                try:
                    mf = env_._manure_n2o_factor(self.data.region_id, a)
                    ex = float(env_._n_excretion(self.data.region_id, a))          # kg N per head = t per 1000 heads
                except Exception:
                    mf, ex = None, 0.0
                f_app = (csh[a][("N2O", "Appl")] if csh is not None and a in csh
                         else (float(mf[1]) if mf is not None else None))
                if f_app is not None:
                    n2o += float(f_app) * ex * x
        if tot <= 0:
            return 0.0
        if in_cascade and lit2:
            from capri_mod.supply.n_leaching import fert_effect
            lit2 = fert_effect(lit2, nman)
        v += (float(lit2 or 0.0) * n2o / tot) * k
        if not in_cascade:
            v -= (nh3x / tot) * EF_SOIL_N2O_INDIRECT * k
        return tax * v

    # ------------------------------------------------------------------------------------------
    # CAPRI's emission tax (ghgTax, the retirement of the post-solve modules; capri_mod/supply/ghg_tax.py): EUR per t CO2-eq times each
    # column's emission per unit at the baseline; set by CAPRIModel (ghg_tax, ghg_coef) for EU regions
    # ------------------------------------------------------------------------------------------
    def _gwp_rows_on(self) -> bool:
        """CAPRI's GWP rows in the regional NLP (supply.ghg_tax_form "capri_rows", regional_nlp/gwp_rows.py): the rows
        there price their emissions, the per-unit coefficients carry the rest."""
        return str(_settings().get("supply.ghg_tax_form")) == "capri_rows"

    def _ghg_cost(self, kind, key=None) -> float:
        tax = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        co = getattr(self.seen, "ghg_coef", None)
        if tax <= 0 or not co:
            return 0.0
        v = co.get(kind)
        e = (co.get("ent") or {}).get(kind) if self._gwp_rows_on() else None
        if key is not None:
            v = (v or {}).get(key, 0.0)
            e = (e or {}).get(key, 0.0) if isinstance(e, dict) else None
        return tax * (float(v or 0.0) - float(e or 0.0))

    def _apply_ghg_tax(self) -> None:
        """Activities: net revenue - tax x emission per ha or head (CAPRI's objective term)."""
        # net revenues not rebuilt since the last application (same object): take that one back first
        prev = getattr(self.ev, "ghg_applied", None)
        if prev and getattr(self.ev, "ghg_nr_obj", None) is self.net_revenues:
            for a, d in prev.items():
                self.net_revenues[a] = float(self.net_revenues[a]) + d
        self.ev.ghg_applied = {}
        self.ev.ghg_nr_obj = self.net_revenues
        tax = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        co = getattr(self.seen, "ghg_coef", None)
        if tax <= 0 or not co:
            return
        rows = self._gwp_rows_on()
        ent = (co.get("ent") or {}).get("act") or {}
        fixed = co.get("fixed_ent") or {}
        for a, e in (co.get("act") or {}).items():
            if a in self.net_revenues.index:
                # with CAPRI's GWP rows the enteric CH4 is the NLP's GWPCH4ENT_ (its part of the coefficient and the
                # fixed feeds' CH4 per head out)
                d = tax * (float(e) - ((float(ent.get(a, 0.0)) + float(fixed.get(a, 0.0))) if rows else 0.0))
                self.net_revenues[a] = float(self.net_revenues[a]) - d
                self.ev.ghg_applied[a] = d

    def _ghg_feed_cost(self):
        """Flexible feeds: tax x emission per t fed, in the regional objective's EUR/kg units ({(animal, feed)})."""
        tax = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        co = getattr(self.seen, "ghg_coef", None)
        if tax <= 0 or not co or not co.get("feed") or self._gwp_rows_on():
            return None
        return {k: tax * float(e) / 1000.0 for k, e in co["feed"].items()}

    def _histosol_base_area(self, cls):
        base = self._base_levels()
        if cls == "crop":
            return float(sum(float(base.get(c, 0.0) or 0.0) for c in CROPS if c not in CROPS_ON_LAND["GRAS"]
                             and c in base.index))
        return float(sum(float(base.get(g, 0.0) or 0.0) for g in CROPS_ON_LAND["GRAS"]))

    def _histosol_columns(self, Qa, ca, Aa, ba, start, labels, n, land_cols=None):
        """CAPRI's histosol fallowing (no_histosols.gms, idleHisto_), one column per class: F = 1000 ha of
        histosol cropland (iHisCr) or grassland (iHisGr) idled. It still occupies its land (arable or
        grassland row +1); 0 <= F <= MaxShare x share x the class's land. With the land market (land_cols: the
        land types' columns) the land is the current one, as CAPRI's idleHisto_ (supply_model.gms l. 2284-2295:
        v_Miti x share x v_actLevl(CROP or GRSLND) x v_landshare(GRAS) for the grassland), CROP = ARAC + FRUN,
        the productive grassland = GRAS (KNOWN_ISSUES K158); without it, the base area. Cost CAPRI's curvature
        0.5 pmpParSqr F^2 / H per ha of histosol area H at the base area (REGISTERED: CAPRI's cost is on the share
        v_Miti of the current area); linear term
        from the base dual of the land row (F = 0 optimal at base, CAPRI's IniShare 0), so fallowing
        rises where the land rent falls - CAPRI's calibration does the same with its own rent in
        costsaving0. Its N2O (and CO2, CH4) on the idled area stop (QEmitt = 1 - p_ghgTechHisto = 0)."""
        self.ev.hist_cols = {}
        h = getattr(self.data, "histosol", None)
        if h is None or not hasattr(h, "get"):
            return Qa, ca, Aa, ba, start
        # CAPRI's rmssup_histo (no_histosols.gms l. 22-26): the EU's supply regions, all of them with %fallowInAllRmssup%
        # on (the run's endotech settings, set by CAPRIModel before a run; a model solved outside a run takes the
        # settings file's)
        if not is_eu(self.data.region_id):
            _all = getattr(self.seen, "fallow_in_all_rmssup", None)
            if _all is None:
                from capri_mod.policy.endotech import effective as _eff
                _all = float(_eff()["fallowInAllRmssup"]) > 0
            if not _all:
                return Qa, ca, Aa, ba, start
        cal = getattr(self.par, "hist_cal", None)
        pend = {}
        for cls, row_lab in self.HISTOSOL_CLASSES:
            sqr, sh, mx = h.get(f"pmp_sqr_{cls}"), float(h.get(f"share_{cls}", 0.0) or 0.0), h.get(f"maxshare_{cls}")
            if row_lab not in labels or sqr is None or pd.isna(sqr) or not (float(sqr) > 0) or sh <= 0 or mx is None or pd.isna(mx):
                continue
            H = sh * self._histosol_base_area(cls)
            if H <= 1e-6:
                continue
            col = np.zeros(Aa.shape[0]); col[labels.index(row_lab)] = 1.0
            if row_lab + "_lo" in labels:
                # the land row is an equality (CAPRI LandBalNoSlak_: the crops and the idled histosol area together
                # equal the land type): with F on the upper row alone, crops + F <= land <= crops held F at zero
                # wherever the pair is tight (arable and permanent land always) - no histosol was ever fallowed
                col[labels.index(row_lab + "_lo")] = -1.0
            if "landscape_floor" in labels:
                # idled histosols count towards the Biodiversity Strategy's set-aside and landscape target
                # (supply_model.gms e_setaLandscape_: setaFallow includes iHisCr and iHisGr)
                col[labels.index("landscape_floor")] = -1.0
            if "N_balance" in labels and self.data.n_deposition_kg_ha:
                # the idled area keeps its deposition in the N surplus (CAPRI's iHisCr / iHisGr are crops of MCACT with
                # MANN = AtmDep: e_ATMOSD, e_CRESID; K184), t N per 1000 ha idled
                from capri_mod.supply.equations.supply_model.n_surplus import SURTOT_idlHis
                col[labels.index("N_balance")] = SURTOT_idlHis(1.0, self.data.n_deposition_kg_ha)
            if cal is None or cls not in cal:
                pend[cls] = col
                continue
            Aa = np.hstack([Aa, col[:, None]])
            _lt = self.HISTOSOL_LAND.get(cls, ())
            # CAPRI's idleHisto_ as the area's bound (equations/supply_model/set_aside.py): F <= MaxShare x share x
            # current land with the land market (K158), else x the base area
            from capri_mod.supply.equations.supply_model.set_aside import idleHisto_
            _lc = [land_cols[t] for t in _lt] if (land_cols and _lt and all(t in land_cols for t in _lt)) else None
            up, b_up = idleHisto_(Aa.shape[1], _lc, mx, sh, H)
            Aa = np.vstack([Aa, up]); ba = np.concatenate([ba, [b_up]])
            labels.append(f"hist_{cls}_up")
            Qa = np.pad(Qa, ((0, 1), (0, 1))); Qa[-1, -1] = float(sqr) / H
            ca = np.concatenate([ca, [cal[cls] + self._ghg_cost('hist', cls)]])
            start = np.concatenate([start, [0.0]])
            self.ev.hist_cols[cls] = Aa.shape[1] - 1
        self.par.hist_pending = pend or None
        return Qa, ca, Aa, ba, start

    def _histosol_calibrate_from_duals(self, duals):
        pend = getattr(self.par, "hist_pending", None)
        if not pend:
            return
        cal = dict(getattr(self.par, "hist_cal", None) or {})
        if duals is not None:
            for cls, col in pend.items():
                if len(duals) >= len(col):
                    cal[cls] = -float(np.asarray(duals[:len(col)], float) @ col)
        self.par.hist_cal = cal
        self.par.hist_pending = None
