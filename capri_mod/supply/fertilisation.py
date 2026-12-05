"""Fertilisation and nitrogen in the regional model: CAPRI's NPK block (NUTNED_, the purchases, the organic and mineral caps, the fertiliser options), the emission factors of mineral N, the N balance price and tiered surplus target with JRC121368's relaxation, the nitrate terms.

RegionalSupplyModel's methods, moved unchanged from capri_mod/supply/supply_module.py (the refactor's split into block mixins,
docs/dev/ARCHITECTURE_REFACTOR.md); the module-level names they use are supply_module's, given to
this module once supply_module is loaded (capri_mod.utils.mixins.inject_names); the annotations are not evaluated
(they name supply_module's types).
"""
from __future__ import annotations

from capri_mod.data.inputs import sim_name as _sim_name
from capri_mod.supply.equations.greendeal.minfert_redu_by_crop import p_priFertDistRegu_limCres
from capri_mod.supply.equations.set_fert_priors import (
    p_priFertDistRegu_beta1, p_priFertDistRegu_beta2, v_fertDistPartialSlack_bound)


class FertilisationBlock:
    def _mctx(self):
        """CAPRI's crop nutrient balance terms for this solve: {"man_d": manure N per activity unit, "nmin": crops'
        base mineral N per ha, "ybase": base yields}, from the N target's row when the scenario has one, else from
        the context SupplyModule sets for every EU solve (CAPRI's NUTNED_ and manure market are in every run,
        the manure and ammonia accounts in every EU solve); None when neither is there."""
        srow = getattr(self.ev, "surplus_row", None)
        if srow is not None and len(srow) > 6:
            man_d = srow[6] if srow[6] is not None and hasattr(srow[6], "get") else None
            if man_d is not None:
                return {"man_d": man_d, "nmin": srow[2], "ybase": srow[4]}
        ctx = getattr(self.seen, "manure_ctx", None)
        return ctx if ctx and ctx.get("man_d") is not None else None

    def _ef_mineral_n2o(self) -> float:
        """T CO2-eq per t of mineral N in the accounts' soil N2O: CAPRI's N2OSYN + the mineral part of N2OAMM, from the
        region's MITERRA loss fractions (n_cascade.mineral_n2o_n; K74, the supply audit's finding S12 (ARCHITECTURE_REFACTOR.md section 5.2), 27 October 2026: before, IPCC's EF1 + 10% x
        EF4 everywhere); IPCC's factors where CAPRI's fractions are missing (Norway: no cascade built, registered)."""
        c_ = getattr(self.par, "ef_min_n2o_cache", None)
        if c_ is None:
            from capri_mod.environmental.environmental_module import GWP_N2O
            c_ = self.par.ef_min_n2o_cache = sum(self._mineral_n2o_parts()) * M_N2O / M_N2O_N * GWP_N2O
        return c_

    def _mineral_n2o_parts(self):
        """(direct, indirect) soil N2O-N per unit of mineral N, the two parts of _ef_mineral_n2o: CAPRI's
        emiLoss(NETF, N2O, GasTot) and (emiLoss(NETF, NH3) + emiLoss(NETF, NOx)) x EF4 (supply_model.gms N2OSYN and
        N2OAMM, l. 3708 and 3793) from the region's MITERRA fractions; IPCC's EF1 and 10% x EF4 where they are
        missing."""
        p_ = getattr(self.par, "min_n2o_parts_cache", None)
        if p_ is None:
            from capri_mod.environmental.environmental_module import EF_SOIL_N2O_DIRECT, EF_SOIL_N2O_INDIRECT
            from capri_mod.supply import n_cascade as _nc, n_leaching as _nl
            rs = _nl.capri_region(self.data.region_id)
            dn = _nc.mineral_n2o_n(_nc.load()[1].get(rs, {}), EF_SOIL_N2O_INDIRECT) if rs else None
            p_ = (float(dn[0]), float(dn[1])) if dn else (EF_SOIL_N2O_DIRECT, 0.10 * EF_SOIL_N2O_INDIRECT)
            self.par.min_n2o_parts_cache = p_
        return p_

    def _netf_spec(self):
        """The data of CAPRI's mineral N losses as functions of the options (supply_model.gms GASTOTNETF_, RUNTOTNETF_,
        GASRUNTOTNETF_, l. 3335-3394), for NUTNED_ (l. 1143, 1196, 1211): the region's MITERRA fractions (fr: netf_NH3,
        netf_NOX, netf_N2O, n_cascade_region.csv), its surface runoff share, winter cover's runoff reduction
        (WINTERCOV_NO3_REDUCTION) and, per mineral-N option, the literature review's effects on NH3SYN, NOXSYN, N2OSYN
        and NO3SRUN (fert_side_effects.csv; CAPRI's othImpact is 1 - (1 - lit)(1 + NMIN), ghgMiti.gms l. 552-563).
        None without the region's fractions (the efficiency then stays at the base, as before 14 November 2026)."""
        from capri_mod.supply import n_cascade as _nc, n_leaching as _nl
        rs = _nl.capri_region(self.data.region_id)
        g = _nc.load()[1].get(rs, {}) if rs else {}
        fr_keys = ("netf_NH3", "netf_NOX", "netf_N2O")
        if not all(k in g for k in fr_keys) or "run_surf" not in g:
            return None
        lit = {}
        for (reg_, tech, item), v in fert_side_table().items():
            if reg_ == self.data.region_id and item in ("NH3SYN", "NOXSYN", "N2OSYN", "NO3SRUN"):
                lit.setdefault(tech, {})[item] = float(v)
        return {"fr": {k: float(g[k]) for k in fr_keys}, "run_surf": float(g["run_surf"]),
                "wc_red": float(param("WINTERCOV_NO3_REDUCTION")), "lit": lit}

    def _ef_mineral_lea(self) -> float:
        """t CO2-eq per t of mineral N bought in the indirect N2O of its runoff and leaching (CAPRI GWPN2OLEA_ a and c,
        capri_mod/supply/n_leaching.py): (RunTot_NETF + (1 - GasRunTot_NETF - EXPPRD/IMPORT) x L) x EF5 x 44/28, at the
        leaching share of CAPRI's Green Deal reference (REGISTERED: the options' effect on the share is in the accounts,
        not in this coefficient); 0 without CAPRI's data."""
        c_ = getattr(self.par, "ef_lea_cache", None)
        if c_ is None:
            from capri_mod.supply import n_cascade as _nc, n_leaching as _nl
            from capri_mod.supply.equations.supply_model import n_flow as _nf
            from capri_mod.supply.equations.supply_model.n2o import GWPN2OLEA_
            from capri_mod.environmental.environmental_module import GWP_N2O
            rs = _nl.capri_region(self.data.region_id)
            d = _nl.load().get(rs) if rs else None
            g = _nc.load()[1].get(rs, {}) if rs else {}
            c_ = 0.0
            if d and d.get("exp_imp") is not None:
                L = d.get("leach_ini") if d.get("leach_ini") is not None else (d.get("leach_base") or 0.0)
                nf = _nf.netf(g, float(g.get("run_surf", 0.0)))
                c_ = GWPN2OLEA_(max(0.0, nf["RunTot"] + (1.0 - nf["GasRunTot"] - float(d["exp_imp"])) * float(L)),
                                param("EF5_LEACHING_N2O")) * M_N2O / M_N2O_N * GWP_N2O
            self.par.ef_lea_cache = c_
        return c_

    @staticmethod
    def _ef_nh3_n2o() -> float:
        """t CO2-eq per t of NH3-N volatilised from manure (the accounts' N2O_IND, CAPRI N2OAMM)."""
        from capri_mod.environmental.environmental_module import EF_SOIL_N2O_INDIRECT, GWP_N2O
        return EF_SOIL_N2O_INDIRECT * M_N2O / M_N2O_N * GWP_N2O

    def _need_yf(self, a, y0, yc, nut: str = "N") -> float:
        """The crop's nutrient need per ha at yield yc relative to its base yield y0, CAPRI's rule
        (capri_mod.fert.npk.need_yield_factor: the main-output part linear in the yield, the straw part with the
        scenario's yields before the price response)."""
        from capri_mod.fert.npk import need_yield_factor
        pf = float((getattr(self.ev, "yield_price_factor", None) or {}).get(a, 1.0))
        ys = float(yc) / pf if pf > 0 else None
        return need_yield_factor(self.data.region_id, a, float(y0), float(yc), ys, nut)

    def _yields_scen_now(self):
        """The crops' current yields without this solve's price response (the scenario's shifted yields), for the
        environmental accounts' need factors; None without a price response."""
        pf = getattr(self.ev, "yield_price_factor", None) or {}
        if not pf or not hasattr(self.data.yields, "get"):
            return None
        return {a: float(self.data.yields.get(a)) / f for a, f in pf.items()
                if f > 0 and self.data.yields.get(a) is not None}

    def _crop_mineral_now(self) -> dict:
        """Crops' mineral N per ha at this solve (kg N/ha): base rate x fertiliser intensity x CAPRI's need factor
        of the yield (`_need_yf`), the same terms the N row uses (`ev.mineral_row`), for the fertiliser options without
        an N row."""
        ctx = self._mctx() or {}
        ybase = ctx.get("ybase")
        mint = getattr(self.ev, "n_intensity", {}) or {}
        ycur = self.data.yields
        out = {}
        for a, v in (ctx.get("nmin") or {}).items():
            if a not in CROPS or a not in self.acts or not float(v or 0.0) > 0:
                continue
            _y0 = float(ybase.get(a, 0.0)) if (ybase is not None and hasattr(ybase, "get")) else 0.0
            _yc = float(ycur.get(a, _y0)) if hasattr(ycur, "get") else _y0
            _r = self._need_yf(a, _y0, _yc) if (_y0 > 0 and _yc > 0) else 1.0
            r_ = self._crop_mineral_rate(a) * float(mint.get(a, 1.0)) * _r
            if r_ > 0:
                out[a] = r_
        return out

    def _fert_tax_terms(self, ft) -> dict:
        """CAPRI's emission tax on mineral N and the fertiliser options (the fertiliser options under the emission tax), in the regional model's 1000 EUR:
        "m" per t of mineral N (the accounts' soil N2O, direct + volatilised x indirect, and the indirect N2O of its
        runoff and leaching, _ef_mineral_lea); "h" per unit of adopted area
        (1000 ha) per kg N/ha of need, by option. The accounts (EnvironmentalModule.fert_side_factors) count an option
        with CAPRI's literature side effects (p_litRevFertTechs: nitrification inhibitors) at (1 - lit) x (1 + NMIN)
        of the plain factor per kg of N under it, i.e. its N saving does not lower its N2O and the literature effect
        does: "h" gives back the saving's first-order tax (ef x NMIN) and charges - (ef_dir x lit_N2O + ef_vol x
        lit_NH3). Options without side-effect data lower N2O with the mineral N they save, through "m". REGISTERED:
        linearised at no adoption."""
        from capri_mod.environmental.environmental_module import (EF_SOIL_N2O_DIRECT, EF_SOIL_N2O_INDIRECT,
                                                                  GWP_N2O)
        tax = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        k = M_N2O / M_N2O_N * GWP_N2O
        ef_d, ef_v = EF_SOIL_N2O_DIRECT * k, 0.10 * EF_SOIL_N2O_INDIRECT * k
        h = []
        for (nm_, nmin_, a_, b_, smx_) in ft:
            l2 = fert_side_value(self.data.region_id, str(nm_).upper(), "N2OSYN")
            l3 = fert_side_value(self.data.region_id, str(nm_).upper(), "NH3SYN")
            if l2 is None or l3 is None:
                h.append(0.0)
            else:
                h.append(tax * ((ef_d + ef_v) * float(nmin_) - (ef_d * float(l2) + ef_v * float(l3))) / 1000.0)
        return {"m": tax * (ef_d + ef_v + self._ef_mineral_lea()) / 1000.0, "h": h}

    def _tech_list(self):
        """Ammonia technologies for the regional model (CAPRI v_Miti): one entry per sub-activity
        and option. The loss cascade couples the two groups (N reaching the field); the N saved
        per unit of share is linearised at the shares of the previous solve (successive
        linearisation across outer iterations; at convergence CAPRI's relation holds)."""
        from capri_mod.supply import ammonia_techs as _at
        ctx = self._amm_context()
        if ctx is None:
            return []
        techs, man_d, nh3, sub = ctx
        wc0, wc1 = self._winter_cover_shares()
        last = getattr(self.sv, "amm_last", None) or {}
        # CAPRI's emission tax on the options (ghgTax; its v_CO2EquEmis follows v_Miti): per unit of M (share x
        # sub-activity unit), the manure N2O change through the loss cascade (the accounts' finite difference,
        # ghg_tax.ghg_coefficients "mtech", per head) less the indirect N2O of the NH3 kept and the soil N2O of the
        # mineral N it displaces (sub x N kept); kt CO2-eq per unit -> x tax = 1000 EUR, the objective's unit
        tax = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        mtc = ((getattr(self.seen, "ghg_coef", None) or {}).get("mtech") or {}) if tax > 0 else {}
        # of it, the manure N rows' and GWPN2OLEA_'s parts (ghg_tax "man", "lea"): where the NLP holds CAPRI's rows
        # for the animal (supply.ghg_tax_form "capri_rows") it takes ghg - ghg_man - ghg_lea (regional_nlp/abatement.py)
        mtm, mtl = ((((getattr(self.seen, "ghg_coef", None) or {}).get(k_) or {}).get("mtech") or {}) if tax > 0 else {}
                    for k_ in ("man", "lea"))
        ef_n, ef_m = (self._ef_nh3_n2o(), self._ef_mineral_n2o()) if tax > 0 else (0.0, 0.0)
        out = []
        for a, subs in techs.items():
            mN, f = float(man_d.get(a, 0.0) or 0.0), float(nh3.get(a, 0.0) or 0.0)
            if a not in self.acts or mN <= 0 or f <= 0:
                continue
            sc = self._amm_scale(subs, mN, f)
            for s in subs:
                sh = last.get((a, s["key"])) or _at.initial(s)
                d = _at.marginal(s, sh, wc1)
                npl = sc * s["mrel"]
                # N saved per unit of the sub-activity at the linearisation point, relative to the base shares (exact
                # cascade): with it the regional model's relief is the TANGENT of CAPRI's cascade at that point,
                # rel0 + ret x (share - share there), so at a converged point the N saved is CAPRI's exactly (before,
                # ret x (share - base share) left out the cross term of the two option groups: the NLP check,
                # tools/nlp_check, found CAPRI's N balance violated by 8-365 t N in the five regions checked)
                rel0 = npl * (_at.loss(s, _at.initial(s), wc0) - _at.loss(s, sh, wc1))
                first = True
                for t in s["techs"]:
                    if t["slope"] is None or t["max"] <= 0:
                        continue
                    ret = max(0.0, -npl * d[t["tech"]])
                    # manure N2O through the cascade (the accounts' slope at the base shares, like every emission
                    # coefficient of the tax); the N kept is priced on its own (gn per t N kept) with the cascade's
                    # tangent, as the N row (K8: it was ret x (share - base share), K1's error)
                    g = tax * float(mtc.get((a, t["tech"]), 0.0) or 0.0) if tax > 0 else 0.0
                    gm, gl = (tax * float(m_.get((a, t["tech"]), 0.0) or 0.0) if tax > 0 else 0.0 for m_ in (mtm, mtl))
                    gn = tax * (ef_n + sub * ef_m) / 1000.0 if tax > 0 else 0.0
                    out.append(dict(act=a, tech=t["tech"], key=s["key"], grp=(a, s["key"], t["group"]),
                                    w=s["w"], s0=t["ini"], smax=t["max"], slope=t["slope"], th=t["th"],
                                    ret=ret, sub=sub, stock=s["stock"], ghg=g, ghg_man=gm, ghg_n=gn, ghg_lea=gl,
                                    s_lin=float(sh.get(t["tech"], t["ini"])), rel0=(rel0 if first else 0.0)))
                    first = False
        return out

    def _npk_spec(self, n_cols, x_start, A=None, labels=None):
        """CAPRI's crop nutrient balance of this region for the NLP form (capri_regional_nlp, block "fertilisation";
        data capri_mod/fert/npk.py): per nutrient (N, P, K) the crop groups with their need, permanent crops' own
        residues and the inner model's priors, the manure applied and the arable residue pool as linear functions of
        the columns, CAPRI's efficiencies, availability (endogenous for N: fert/endoManAvail.gms) and unit value.
        Need per ha: CAPRI's 2030 need (NITF/PHOF/POTF) x CAPRI's need factor of the yield (_need_yf, per nutrient)
        x kappa, kappa the region's need
        factor that closes NUTNED_ at base with the base mineral use (CAPRI's v_cropNutNeedMultFact, calibrated in
        the base and fixed in simulation; here one per region and nutrient). None outside CAPRI's EU data."""
        from capri_mod.fert.npk import NPKData, NUTRIENTS, PERM_NGRP, endo_slope, fout_at_yields, need_multiplier
        from capri_mod.fert.inner_fert_dist import FERT_POST_ACCURACY
        # the crops' residues' nutrients of this block (none where it is not built: outside CAPRI's EU data)
        self.res.last_fout, self.res.last_fout_mix = {}, {}
        env_ = getattr(self.seen, "env_for_surplus", None)
        if env_ is None:
            return None
        from capri_mod.fert.inner_fert_dist import InnerFertDist
        inner = getattr(env_.par, "inner_fert", None)
        if inner is None:
            inner = env_.par.inner_fert = InnerFertDist()
        rid = self.data.region_id
        cr = inner.capri_region(rid)
        if cr is None:
            return None
        D = NPKData.get()
        acts = list(self.acts); n = len(acts)
        xb = np.maximum(self._base_levels().reindex(acts).fillna(0.0).values.astype(float), 0.0)
        yb = env_._cached_row("yields", rid) or {}
        ycur = self.data.yields
        sqn = {nut_: {} for nut_ in NUTRIENTS}      # CAPRI's need factor of the yield, per nutrient (_need_yf)
        for a in acts:
            if a in CROPS:
                y0 = float(yb.get(a, 0.0) or 0.0); yc = float(ycur.get(a, y0) or 0.0) if hasattr(ycur, "get") else y0
                for nut_ in NUTRIENTS:
                    sqn[nut_][a] = self._need_yf(a, y0, yc, nut_) if (y0 > 0 and yc > 0) else 1.0
        shares = D.crop_shares(cr)
        # manure N applied per unit of each column: the environmental accounts' own (excreted less housing and storage
        # losses; with supply.manure_base_trade "shares" also net of the base trade shares, imports per ha of crops; with
        # "capri" the base trade is the region's constant E_const below), as the inner model reads it
        mint = dict(getattr(self.ev, "n_intensity", {}) or {})
        _eN = lambda: np.array([float(env_.unit_nitrogen_balance(a, ycur, rid, {k_: v_ for k_, v_ in mint.items() if k_ in (
            a, "__credit__")}, yields_scen=self._yields_scen_now()).get("n_manure_applied", 0.0)) for a in acts])
        eN = _eN()
        pool = [int(p_) for p_ in (getattr(self.ev, "pool_cols", None) or []) if int(p_) < n_cols]
        lt = list(getattr(self.ev, "land_types_used", None) or [])
        land_cols = [n + lt.index(t) for t in ("ARAC", "GRAS", "FRUN") if t in lt and n + lt.index(t) < n_cols] \
            if len(lt) and n + len(lt) <= n_cols else []
        crop_cols = [j for j, a in enumerate(acts) if a in CROPS]
        land0 = float(sum(xb[j] for j in crop_cols)) if not land_cols else \
            float(sum(np.asarray(x_start, float)[j] for j in land_cols))
        kap = _st.setdefault(self.par, "npk_kappa", {})
        out = {"capri_region": cr, "nutrients": {}, "land_cols": land_cols, "crop_cols": crop_cols}
        # the split columns (GRAE and GRAI are the model's own activities since 7 November 2026; before, the
        # grassland split column moved area from GRAI to GRAE and changed the GRAS groups' need): the animal
        # split and option columns change their animal's manure in the proportion of their manure per head to the
        # animal's (the tables' dmann_rel / dmanp_rel / dmank_rel, d_mann_rel for N only), which reaches
        # ManureNPK_. Until 29 October 2026 the factor was read off the manure-application row or the N row, which
        # exist only with an N target: without one the split columns left the manure in NUTNED_ unchanged (K105).
        man_split = {nut_: self._split_manure_factors(n_cols, acts, nut_) for nut_ in NUTRIENTS}
        mixc = dict(getattr(self.ev, "mix_cols", None) or {})
        tm_ = getattr(self.data, "techn_mix", None)
        for nut in NUTRIENTS:
            sq = sqn[nut]
            R = D.region(cr, nut); P = D.priors(cr, nut)
            if R is None or P is None:
                continue
            eff = float(R.mine_eff) if R.mine_eff == R.mine_eff else 1.0
            g0 = float(R.excr_avail) if R.excr_avail == R.excr_avail else 0.0
            gc = float(R.cres_avail) if R.cres_avail == R.cres_avail else 0.0
            need = np.zeros(n); own = np.zeros(n); poolc = np.zeros(n); mine0 = np.zeros(n)
            sqned = np.ones(n)     # NUTNED_'s need factor of the yields: DATA(crop, FNUT)'s, the additive part held
            addsh = np.zeros(n)    # the additive part's share of the need at CAPRI's 2030 solution (add_share)
            from capri_mod.supply.equations.fertned import DATA_FNUT
            from capri_mod.supply.equations.supply_model.nutrients import NUTNED_needYieldFactor
            _yld = self.data.yields
            for j, a in enumerate(acts):
                if a not in CROPS:
                    continue
                # CAPRI's DATA(crop, FNUT) after fertned.gms: no need without a main-output yield (fallow, set-aside;
                # K185). The data's need per ha already carries NUTNED_'s grassland term, SQRT(1 + 0.2 $ GRAI - 0.2 $
                # GRAE) (CAPRI's reported 2030 need per crop; K190: until 20 November 2026 applied a second time, K160)
                O_HP = float(_yld.get(a, 0.0) or 0.0) if hasattr(_yld, "get") else 0.0
                need[j] = DATA_FNUT(D.crop_coef(cr, nut, a, "need_kg_ha"), O_HP)
                # the need's yield factor in NUTNED_: v_cropNutNeedAddFact does not move with DATA(crop, FNUT) (DEP-10
                # item 1b; until 23 November 2026 the whole need moved, sq alone)
                addsh[j] = float(D.crop_coef(cr, nut, a, "add_share") or 0.0)
                sqned[j] = NUTNED_needYieldFactor(sq.get(a, 1.0), addsh[j])
                own[j] = D.crop_coef(cr, nut, a, "own_kg_ha")
                poolc[j] = D.crop_coef(cr, nut, a, "pool_kg_ha")
                mine0[j] = float(env_._base_mineral_rate(rid, a)) if nut == "N" else D.crop_coef(cr, nut, a, "mine_kg_ha")
            # the deliveries DATA(crop, MANN | MANP | MANK) at this solve's yields: fert/fertned.gms rerun on them, as
            # CAPRI after the scenario's yield shifts and each price-driven yield update (capri_mod.fert.npk
            # fout_at_yields), a change on the base coefficients (the pool's scaled as the base's, npk_region's
            # pool_scale); the base ones calibrate the need multiplier below. Until 20 November 2026 the residue pool
            # and the permanent crops' own residues did not move with the yields (KNOWN_ISSUES K189)
            own_y, poolc_y = own.copy(), poolc.copy()
            _ys_now = self._yields_scen_now() or {}
            _kpool = float(R.pool_scale) if R.pool_scale == R.pool_scale else 1.0
            _dep = float(self.data.n_deposition_kg_ha or 0.0) if nut == "N" else 0.0
            # the crops' (DATA(NITF), DATA(MANN)) at this solve's yields where they moved: the residues' technology
            # factor p_technFact(MANN, A) is fertned's at the moved MANN (K189; N only)
            fout_y, _cres_y = {}, {}
            for j, a in enumerate(acts):
                if a not in CROPS or not (own[j] > 0 or poolc[j] > 0):
                    continue
                y0_ = float(yb.get(a, 0.0) or 0.0)
                yc_ = float(_yld.get(a, y0_) or 0.0) if hasattr(_yld, "get") else y0_
                ys_ = _ys_now.get(a)
                if not y0_ > 0 or (yc_ == y0_ and (ys_ is None or float(ys_) == y0_)):
                    continue
                fy_ = fout_at_yields(rid, a, y0_, yc_, ys_, nut, AtmDep=_dep)
                d_ = None if fy_ is None else fy_[1][1] - fy_[0][1]
                if fy_ is not None and nut == "N":
                    fout_y[j] = fy_[1]
                    _cres_y[a] = (y0_, yc_, ys_)
                if d_:
                    if own[j] > 0:
                        own_y[j] = own[j] + d_
                    if poolc[j] > 0:
                        poolc_y[j] = poolc[j] + _kpool * d_
            # the region's base manure trade: with supply.manure_base_trade "capri" a level of the region (CAPRI's
            # ManureNPK_ with v_manureExports / v_manureImports at the calibration point), base imports - base
            # exports in t, and the columns' manure their full manure; with "shares" carried by the columns (K167)
            _lvl = str(_settings().get("supply.manure_base_trade")) == "capri"
            E_const = 0.0
            if nut == "N":
                man = eN.copy()
                if _lvl:
                    E_const = float(env_.nitrogen_balance_constants(rid, ycur).get("n_manure_applied", 0.0) or 0.0)
            else:
                # manure P2O5 / K2O per head (CAPRI's totals / the model's herds at the market year, K179), applied in
                # the region in the proportion CAPRI's 2030 reference applies it (net of the base net exports, ManureNPK_)
                man = np.array([D.manure_per_head(rid, nut, a) if a in ANIMALS else 0.0 for a in acts])
                # with manure trade off nothing leaves the region: all manure P / K applied, as for N
                if bool(getattr(getattr(getattr(self.seen, "env_for_surplus", None), "seen", None), "manure_trade_on", True)):
                    if _lvl:
                        E_const = (self._npk_applied_ratio(cr, nut) - 1.0) * float(man @ xb)
                    else:
                        man = man * self._npk_applied_ratio(cr, nut)
            # kappa: NUTNED_ summed over the groups at base (all flows interior), the need net of the permanent
            # crops' own residues scaled together (REGISTERED: CAPRI's multiplier is on the need alone; with the model's
            # base levels and CAPRI's 2030 coefficients, scaling the need alone left the permanent groups' own residues
            # above their need in some regions, where NUTNED_ has no solution with positive flows):
            #   kappa x (need0 - gc x own0) = eff x M0 + g0 x E0 + gc x C0
            key = (cr, nut)
            if key not in kap:
                # (E0 the pool at CAPRI's reference losses, also where a scenario's solve comes first: env's at_reference)
                need0 = float(need @ xb); M0 = float(mine0 @ xb); E0 = float((env_.at_reference(_eN) if nut == "N" else man) @ xb) + E_const
                C0 = float(poolc @ xb); O0 = float(own @ xb)
                perm_g = [(sum(float(shares.get(acts[j], {}).get(g_, 0.0)) * need[j] * xb[j] for j in crop_cols),
                           sum(float(shares.get(acts[j], {}).get(g_, 0.0)) * own[j] * xb[j] for j in crop_cols))
                          for g_ in PERM_NGRP]
                kap[key], kap[(key, "own_scaled")] = need_multiplier(eff * M0 + g0 * E0 + gc * C0, need0, O0, gc, perm_g)
                kap[(key, "base")] = dict(need0=need0, M0=M0, E0=E0, C0=C0, O0=O0, land0=land0)
            k = kap[key]
            k_own = k if kap.get((key, "own_scaled"), True) else 1.0
            base = kap[(key, "base")]
            m0E = 1000.0 * base["E0"] / base["land0"] / 1000.0 if base["land0"] > 0 else 0.0   # kg/ha (t / kha)
            groups = []
            for gname, row in P.iterrows():
                crops = [(j, float(shares.get(acts[j], {}).get(gname, 0.0))) for j in crop_cols
                         if float(shares.get(acts[j], {}).get(gname, 0.0)) > 0]
                Aref = sum(sh * xb[j] for j, sh in crops)
                if Aref <= 1e-6:
                    continue
                perm = gname in PERM_NGRP
                modes = {}
                acc = {}
                ov = (getattr(self.par, "npk_prior_override", None) or {}).get(nut)
                for s_, colname in (("MINE", "mine_kg_ha"), ("EXCR", "excr_kg_ha"), ("CRES", "cres_kg_ha")):
                    v_ = float(row[colname]) if row[colname] == row[colname] else 0.0
                    if ov is not None:
                        v_ = float(ov.get((gname, s_), 0.0)) / Aref        # the region's own calibrated posterior
                    if v_ > 0 and not (s_ == "CRES" and perm):
                        modes[s_] = v_ * Aref                               # t
                        acc[s_] = float(row["accuracy"]) if ov is None else FERT_POST_ACCURACY
                if not modes:
                    continue
                needl = [(j, sh * k * need[j] * sqned[j]) for j, sh in crops if need[j] > 0]
                # the part of each need column that follows DATA(crop, FNUT), as DATA's factor over NUTNED_'s (the
                # legume share's term acts on DATA x (1 - BioFix) alone, l. 1100-1112: capri_regional_nlp's NUTNED_legSh)
                need_yf = {j: (sq.get(acts[j], 1.0) / sqned[j] if sqned[j] > 0 else 1.0) for j, sh in crops if need[j] > 0}
                # the share of each need column that is DATA(crop, FNUT)'s term, (1 - addShare) x needYieldFact over
                # NUTNED_needYieldFactor: the part the in-solve factors multiply (v_yldPestFac, l. 1101-1107), not
                # v_cropNutNeedAddFact
                need_data = {j: ((1.0 - addsh[j]) * sq.get(acts[j], 1.0) / sqned[j] if sqned[j] > 0 else 0.0)
                             for j, sh in crops if need[j] > 0}
                # the technology mix columns: z ha moved from T2 to T1 need need_diff x the crop's need per ha
                # (NUTNED_: SQRT(1 + y)(1 + y) per technology); in the group's need only, no area
                for j, sh in crops:
                    kz = mixc.get(acts[j])
                    if kz is not None and need[j] > 0 and kz < n_cols:
                        needl.append((kz, sh * k * need[j] * sqned[j] * float(tm_.at[acts[j], "need_diff"])))
                        need_yf[kz] = need_yf[j]
                ownl = [(j, sh * k_own * own_y[j]) for j, sh in crops if perm and own[j] > 0]
                # the permanent crops' own residues per technology, DATA(MANN) x (1 + p_technFact(MANN, A)) (NUTNED_,
                # supply_model.gms l. 1206-1220): z ha moved from T2 to T1 leave res_diff x the crop's own residues
                # per ha more (K181)
                for j, sh in (crops if perm else ()):
                    kz = mixc.get(acts[j])
                    if kz is not None and own[j] > 0 and kz < n_cols:
                        ownl.append((kz, sh * k_own * own_y[j] * self._mix_res_diff(tm_, acts[j], nut, fout_y.get(j), _dep)))
                groups.append({"g": gname, "perm": perm, "acc": acc, "modes": modes, "crops": crops,
                               "need": needl, "own": ownl, "Aref": Aref, "need_yf": need_yf, "need_data": need_data})
            # the crops' residues' nutrients at this solve's yields, DATA(crop, MANN | MANP | MANK) per ha (the pool's
            # unscaled, the permanent crops' own), with the member state's unit value of the output: the crops' TOOU in
            # the income (calc_inc_indic.py DATA_TOOU_FOUT; KNOWN_ISSUES K212); the mix column's T1 - T2 per ha moved
            _fo = {"N": "MANN", "P": "MANP", "K": "MANK"}[nut]
            _fuv = float(getattr(R, "fout_uvag_eur_t", float("nan")))
            if _fuv == _fuv:
                for j, a in enumerate(acts):
                    q_ = float(own_y[j]) + (float(poolc_y[j]) / _kpool if _kpool else 0.0)
                    if a in CROPS and q_ != 0.0:
                        self.res.last_fout.setdefault(a, {})[_fo] = (q_, _fuv)
                        if mixc.get(a) is not None and tm_ is not None and a in tm_.index:
                            rd = self._mix_res_diff(tm_, a, nut, fout_y.get(j), _dep)
                            if rd != 0.0:
                                self.res.last_fout_mix.setdefault(a, {})[_fo] = q_ * rd
            if not groups:
                continue
            # CAPRI's Green Deal group (set_fert_priors.gms l. 773-782, v_fertDistPartialSlack): in its listed regions
            # a flow with a prior mode below partial_slack_tiny_t (5e-3 t) has a slack within +-its mode, a listed
            # (region, group) pair's flows within +-(mode + partial_slack_listed_add_t, 0.1 t), every nutrient and source
            ps_ = {}
            _lst = getattr(self.data, "fert_partial_slack", None)
            if getattr(self.ev, "fert_partial_slack", False) and _lst is not None:
                _tiny = float(_settings().get("fertiliser.partial_slack_tiny_t"))
                _add = float(_settings().get("fertiliser.partial_slack_listed_add_t"))
                for g_ in groups:
                    for s_, m_ in g_["modes"].items():
                        b_ = v_fertDistPartialSlack_bound(m_, g_["g"] in _lst, _add, _tiny)
                        if b_ is not None:
                            ps_[(g_["g"], s_)] = b_
            Ecols = [(j, float(man[j])) for j in range(n) if man[j] != 0.0]
            # the split columns move their animal's manure of this nutrient (CAPRI's MANN, MANP, MANK per activity;
            # P and K since 9 November 2026)
            Ecols += [(j, float(man[acts.index(a_)]) * r_) for j, a_, r_ in man_split[nut]
                      if man[acts.index(a_)] * r_ != 0.0]
            if pool and nut == "N" and len(pool) == 2:
                Ecols += [(pool[0], -1.0), (pool[1], 1.0)]
            elif nut != "N":
                # CAPRI trades MANP and MANK as products of their own (supply_model.gms ManureNPK_, e_netMTrade by
                # FOUT): the P or K columns of the region's own pool, 1 t P2O5 / K2O each (until 31 October 2026 the
                # N columns carried P and K in the region's manure proportions, DEP-10)
                pk_ = [int(j_) for j_ in ((getattr(self.ev, "pool_cols_pk", None) or {}).get(nut) or []) if int(j_) < n_cols]
                if len(pk_) == 2:
                    Ecols += [(pk_[0], -1.0), (pk_[1], 1.0)]
            # the arable residue pool (fertDistCres_, supply_model.gms l. 1041-1077): every crop and technology,
            # v_actLevl(c, A) x DATA(c, MANN) x (1 + p_technFact(c, MANN, A)): the crop's column at the mean technology,
            # its mix column z (ha moved from T2 to T1) res_diff x the crop's residues per ha (K181; MANP, MANK for
            # P2O5, K2O)
            Ccols = [(j, float(poolc_y[j])) for j in range(n) if poolc[j] > 0]
            for j in range(n):
                kz = mixc.get(acts[j])
                if kz is not None and poolc[j] > 0 and kz < n_cols:
                    rd = self._mix_res_diff(tm_, acts[j], nut, fout_y.get(j), _dep)
                    if rd != 0.0:
                        Ccols.append((kz, float(poolc_y[j]) * rd))
            if nut == "N" and self.data.n_deposition_kg_ha:
                # the idled histosols (CAPRI's iHisCr, iHisGr: annual crops of the group idlHis, MANN = AtmDep) bring
                # their deposition into the pool (K184), t N per 1000 ha idled
                from capri_mod.supply.equations.supply_model.nutrients import fertDistCres_idlHis
                for j_ in (getattr(self.ev, "hist_cols", None) or {}).values():
                    if int(j_) < n_cols:
                        Ccols.append((int(j_), float(fertDistCres_idlHis(1.0, self.data.n_deposition_kg_ha))))
            # the pool's coefficients this solve uses, per column (t per unit; the crops' at the solve's yields, K189)
            self.res.last_npk_cres = dict(getattr(self.res, "last_npk_cres", None) or {})
            self.res.last_npk_cres[nut] = list(Ccols)
            if nut == "N":
                # the crops' yields the N factors above were taken at (base, current, scenario), where they moved
                self.res.last_npk_cres_yields = dict(_cres_y)
            out["nutrients"][nut] = {
                "groups": groups, "E": Ecols, "C": Ccols,
                "E_const": E_const,
                "eff": eff, "g0": g0, "gc": gc, "slope": endo_slope(g0, m0E, nut), "m0E": m0E,
                "price": float(R.uvag_eur_t) if R.uvag_eur_t == R.uvag_eur_t else 0.0, "kappa": k,
                "own_scaled": bool(kap.get((key, "own_scaled"), True)),
                "M0": base["M0"], "partial_slack": ps_}
            if nut == "N":
                out["nutrients"][nut]["netf"] = self._netf_spec()
        out["dual_bound"] = float(getattr(self.par, "npk_dual_bound", 10.0) or 10.0)
        return out if out["nutrients"] else None

    #: the crop residues' technology factor of each nutrient (p_technFact MANN, MANP, MANK; techn_mix_2030.csv)
    MIX_RES_DIFF = {"N": "mann_diff", "P": "manp_diff", "K": "mank_diff"}

    @classmethod
    def _mix_res_diff(cls, tm, activity: str, nut: str, fout_y=None, AtmDep: float = 0.0) -> float:
        """The crop residues' technology factor T1 - T2 of a nutrient (CAPRI's p_technFact MANN, MANP or MANK;
        tools/build/build_techn_mix_2030.py): the residues per unit of the mix column over the crop's per ha.

        For N at moved yields (fout_y: the crop's (DATA(NITF), DATA(MANN)) at the solve's yields, fertned.gms rerun),
        fertned.gms's statement at the moved MANN (l. 324-335, p_technFact_MANN: tf (M - d) / M, run in the simulation
        year, %Y% = "Y", after each yield change): the deposition's part of the deliveries does not move with the
        variant's yield, so its share changes with M. The statement is linear in tf, so the difference of the two
        variants' factors is the statement on the difference of their yield factors (yield_diff); at the base yields
        it gives the table's mann_diff (5,228 region x crop rows, within 5e-16). Until 23 November 2026 the base
        mann_diff at every yield (KNOWN_ISSUES K189). P2O5 and K2O keep the yield factor (l. 314-318)."""
        if nut == "N" and fout_y is not None and fout_y[0] and fout_y[1]:
            from capri_mod.supply.equations.fertned import p_technFact_MANN
            v = p_technFact_MANN(float(tm.at[activity, "yield_diff"]), float(fout_y[1]), AtmDep)
            if v is not None:
                return float(v)
        return float(tm.at[activity, cls.MIX_RES_DIFF[nut]])

    @staticmethod
    def _npk_base_alloc(nlp0, npk, yb):
        """The fertilisation block's N allocation at the calibration point, per ha of each group (kg/ha), with the
        base purchases and land: the baseline allocation the Green Deal caps are taken from."""
        if not npk or "N" not in (npk.get("nutrients") or {}) or not nlp0.fert:
            return None
        fo = nlp0.fert_outputs(nlp0.cal_point)
        o = fo["N"]
        yb = np.asarray(yb, float)
        per_ha_nut = {}
        for nut, d_ in npk["nutrients"].items():
            if nut not in fo:
                continue
            ar = {g_["g"]: float(sum(sh * yb[j] for j, sh in g_["crops"])) for g_ in d_["groups"]}
            per_ha_nut[nut] = {(g, s_): v / ar[g] for (g, s_), v in fo[nut]["flows"].items() if ar.get(g, 0.0) > 0}
        area = {g_["g"]: float(sum(sh * yb[j] for j, sh in g_["crops"])) for g_ in npk["nutrients"]["N"]["groups"]}
        per_ha = per_ha_nut["N"]
        lc = npk.get("land_cols") or npk.get("crop_cols") or []
        return {"per_ha": per_ha, "per_ha_nut": per_ha_nut, "area": area, "capri_region": npk.get("capri_region"),
                "purchase": o["purchase"], "land": float(sum(yb[j] for j in lc))}

    def _npk_organic_cap(self, npk):
        """CAPRI's organic area target on the fertilisation block (pol_input/greendeal/organic_area.gms ->
        organic_minfert_redu.gms, 'region_and_crop'): each crop group's mineral N per ha at most its baseline
        allocation x (1 - the group's organic conversion), as CAPRI's "f2f" regulation (beta density, mode 0.75 x max,
        accuracy 0.25); groups below 10 kg/ha at baseline capped at the baseline; "limCres" on residues for every
        nutrient at 1.2 x the baseline per ha (mode at the baseline, accuracy 10). The group's conversion is its crops'
        (capri-mod's organic targets per member state and crop class, the shares the I/O changes use), weighted by base
        area. Returns {nutrient: {(group, source): (max kg/ha, beta1, beta2)}} or {} without an organic target."""
        conv = getattr(self.ev, "organic_conv", None) or {}
        base = getattr(self.par, "nlp_base_alloc", None)
        if not conv or base is None:
            return {}
        from capri_mod.fert.inner_fert_dist import beta_regulation
        acts = list(self.acts)
        xb = np.maximum(self._base_levels().reindex(acts).fillna(0.0).values.astype(float), 0.0)
        b1, b2 = beta_regulation(param("FERT_REGU_ACCURACY"), param("FERT_REGU_MODE_SHARE"))
        out = {}
        dN = (npk.get("nutrients") or {}).get("N")
        if dN is not None:
            regs = {}
            for g_ in dN["groups"]:
                g = g_["g"]
                v = float(base["per_ha"].get((g, "MINE"), 0.0))
                if v <= 0:
                    continue
                gt = getattr(self.ev, "organic_group_target", None) or {}
                if g in gt:                       # CAPRI's target of the group (p_organicAreaTargetCrops(ru, ngrp))
                    share_conv = float(gt[g])
                else:                             # no CAPRI target for the region: its crops' conversion
                    w = sum(sh * xb[j] for j, sh in g_["crops"])
                    share_conv = 1.0 - (sum(sh * xb[j] * float(conv.get(acts[j], 1.0)) for j, sh in g_["crops"]) / w
                                        if w > 0 else 1.0)
                mx = v if v < param("ORGANIC_SMALL_MINE_KG_HA") else v * (1.0 - max(share_conv, 0.0))
                regs[(g, "MINE")] = (mx, b1, b2)
            out["N"] = regs
        f = param("ORGANIC_LIMCRES_FACTOR")
        for nut, per in (base.get("per_ha_nut") or {}).items():
            if nut not in (npk.get("nutrients") or {}):
                continue
            r_ = out.setdefault(nut, {})
            for (g, s_), v in per.items():
                if s_ == "CRES" and v > 0:
                    c1 = p_priFertDistRegu_beta1(1.0 / f, 10.0)          # organic_minfert_redu.gms l. 115-116
                    r_[(g, "CRES")] = (p_priFertDistRegu_limCres(v, f), c1, p_priFertDistRegu_beta2(10.0, c1))
        return out

    @staticmethod
    def _merge_organic_regs(cur: dict, org: dict, small: set) -> dict:
        """The organic target's regulations ({(group, source): (max per ha, beta1, beta2)}) merged into those of the
        mineral reduction (cur), as CAPRI's files in their order (greendeal_scenarios.gms: organic_minfert_redu.gms,
        then minfert_redu_by_crop.gms): a regulation only the organic target sets is kept; for a mineral flow both
        set, the more stringent (min, minfert_redu_by_crop.gms l. 243-246), except for CAPRI's small groups
        (p_checkSmallMine, `small`), whose cap the mineral reduction sets at factor x baseline, replacing the organic
        one (l. 233-235; the supply audit's finding S2, ARCHITECTURE_REFACTOR.md section 5.2); the residue regulation (limCres) is the mineral reduction's."""
        out = dict(cur)
        for k_, v_ in org.items():
            if k_ not in out:
                out[k_] = v_
            elif k_[1] == "MINE" and v_[0] < out[k_][0] and k_[0] not in small:
                out[k_] = v_
        return out

    def _npk_mineral_cap(self, npk):
        """The Green Deal's mineral N reduction (self.ev.mineral_cap) on the fertilisation block: "crp" - CAPRI's "f2f"
        regulation on each capped group's mineral flow (max per ha = the base allocation per ha x (1 - r), CAPRI's
        exemptions; beta density mode 0.75 x max, accuracy 0.25) and "limCres" on residues; "uaa" - purchases <=
        base mineral N per ha of land x (1 - r) x current land. The base allocation is this model's own (the
        fertilisation block at the calibration point), as CAPRI takes its baseline's."""
        mc = getattr(self.ev, "mineral_cap", None) or {}
        d = (npk.get("nutrients") or {}).get("N")
        base = getattr(self.par, "nlp_base_alloc", None)
        if not mc or d is None or base is None:
            return
        r = float(mc.get("reduction", 0.0) or 0.0)
        if mc.get("kind") == "crp":
            from capri_mod.fert.inner_fert_dist import beta_regulation
            env_ = getattr(self.seen, "env_for_surplus", None)
            inner = getattr(env_.par, "inner_fert", None) if env_ is not None else None
            if inner is None:
                return
            caps = inner.mineral_caps(self.data.region_id, base, r)
            # CAPRI's small groups (p_checkSmallMine): their cap replaces the organic target's (the supply audit's finding S2)
            self.ev.nlp_mine_small = inner.small_mine_groups(self.data.region_id, base)
            lim = inner.limcres_caps(self.data.region_id, base)
            b1, b2 = beta_regulation(param("FERT_REGU_ACCURACY"), param("FERT_REGU_MODE_SHARE"))
            regs = {(g, "MINE"): (float(v), b1, b2) for g, v in caps.items() if v > 0}
            for g, (mx, racc, msh) in lim.items():
                c1 = p_priFertDistRegu_beta1(float(msh), float(racc))
                regs[(g, "CRES")] = (float(mx), c1, p_priFertDistRegu_beta2(float(racc), c1))
            d["regs"] = regs
            # limCres for every nutrient (minfert_redu_by_crop.gms sets it over FNUT)
            for nut_, per_ in (base.get("per_ha_nut") or {}).items():
                d_ = (npk.get("nutrients") or {}).get(nut_)
                if nut_ == "N" or d_ is None:
                    continue
                rg_ = dict(d_.get("regs") or {})
                for g, (mx, racc, msh) in inner.limcres_caps(self.data.region_id, dict(base, per_ha=per_),
                                                               nutrient=nut_).items():
                    c1 = p_priFertDistRegu_beta1(float(msh), float(racc))
                    rg_[(g, "CRES")] = (float(mx), c1, p_priFertDistRegu_beta2(float(racc), c1))
                d_["regs"] = rg_
        else:
            land0 = float(base.get("land", 0.0) or 0.0)
            if land0 > 0:
                d["synNMax"] = (1.0 - r) * float(base["purchase"]) / land0

    def _n_row_mineral_parts(self, A, labels):
        """The mineral-N parts of the N_balance row's coefficients (t mineral N per unit of each column), from the
        environmental accounts' own unit balances (n_mineral_input) as the row is built from them: activities their
        unit balance's, manure exports and imports -/+ the substitution factor, the dairy, cattle and option columns
        their animal's in proportion to their manure coefficient, the technology mix columns their T1 - T2."""
        env_ = getattr(self.seen, "env_for_surplus", None)
        i_nb = labels.index("N_balance")
        mp = np.zeros(A.shape[1])
        if env_ is None:
            return mp
        rid = self.data.region_id
        ycur = self.data.yields
        mint = dict(getattr(self.ev, "n_intensity", {}) or {})
        acts = list(self.acts)
        unit = {}
        for j, a in enumerate(acts):
            mi = {k_: v_ for k_, v_ in mint.items() if k_ in (a, "__credit__")}
            unit[a] = float(env_.unit_nitrogen_balance(a, ycur, rid, mi, yields_scen=self._yields_scen_now())
                            .get("n_mineral_input", 0.0))
            mp[j] = unit[a]
        pc = getattr(self.ev, "pool_cols", None) or []
        if len(pc) == 2:
            sub = float(getattr(self.ev, "pool_avail", 0.0) or 0.0)
            if pc[0] < A.shape[1]:
                mp[pc[0]] = sub                 # export: the row has -(1 - sub): -1 organic, +sub mineral
            if pc[1] < A.shape[1]:
                mp[pc[1]] = -sub
        cols = self._aug_col_labels(A.shape[1])
        for j, lab in enumerate(cols):
            a = None
            if lab == "dairy_z":
                a = "DCOW"
            elif lab.startswith("cattle_z_"):
                a = lab[len("cattle_z_"):].split(":")[0]
            elif lab.startswith("genet_z_"):
                a = lab[len("genet_z_"):].split("_")[0]
            elif lab.startswith("mix_"):
                # the technology mix: its own mineral part, the unit balances' T1 - T2 (techn_mix._mix_n_terms)
                mp[j] = float((getattr(self.ev, "mix_n_min", None) or {}).get(lab[len("mix_"):], 0.0))
                continue
            if a in acts:
                ja = acts.index(a)
                if A[i_nb, ja] != 0:
                    mp[j] = unit[a] * float(A[i_nb, j]) / float(A[i_nb, ja])
        return mp

    def _npk_recalibrate_priors(self, spec, nuts, yb) -> bool:
        """CAPRI's fertiliser calibration (fert/ferttrm_years.gms, as capri_mod.fert.inner_fert_dist.calibrate) for
        the nutrients whose block has no solution at the base: blanket priors per crop group - the group's need at
        base (net of the permanent crops' own residues, at least 10% of the need) split equally over its sources
        (mineral, manure, and residues for arable groups), half of grassland's mineral prior moved to manure, accuracy
        2 (residues 5) - and their posterior at the base's levels, which becomes the region's simulation prior
        (accuracy 1). Returns whether every nutrient got one."""
        from capri_mod.supply.capri_regional_nlp import CapriRegionalNLP
        from capri_mod.fert.inner_fert_dist import (FERT_CAL_PRIOR_ACCURACY, FERT_CAL_CRES_ACCURACY,
                                                    FERT_CAL_MIN_NEED_SHARE, FERT_CAL_GRAS_MINE_TO_EXCR)
        import copy as _cp
        sp = dict(spec)
        npk = _cp.deepcopy(spec["npk"])
        yb = np.asarray(yb, float)
        for nut in nuts:
            d = npk["nutrients"][nut]
            for g_ in d["groups"]:
                nd = sum(v * yb[j] for j, v in g_["need"])
                ow = sum(v * yb[j] for j, v in g_["own"]) * float(d["gc"]) if g_["perm"] else 0.0
                R = max(FERT_CAL_MIN_NEED_SHARE * nd, nd - ow)
                k = 2.0 if g_["perm"] else 3.0
                m = R / k
                modes = {"MINE": m, "EXCR": m}
                if not g_["perm"]:
                    modes["CRES"] = m
                if g_["g"] == "GRAS":
                    modes["EXCR"] += FERT_CAL_GRAS_MINE_TO_EXCR * modes["MINE"]
                    modes["MINE"] *= 1.0 - FERT_CAL_GRAS_MINE_TO_EXCR
                g_["modes"] = {s_: max(v, 1e-6) for s_, v in modes.items()}
                g_["acc"] = {"MINE": FERT_CAL_PRIOR_ACCURACY, "EXCR": FERT_CAL_PRIOR_ACCURACY,
                             "CRES": FERT_CAL_CRES_ACCURACY}
        sp["npk"] = npk
        tmp = CapriRegionalNLP(sp)
        x, failed = tmp.fert_at(tmp.start(yb))
        ok = True
        ov = dict(getattr(self.par, "npk_prior_override", None) or {})
        out = tmp.fert_outputs(x)
        for nut in nuts:
            if nut in failed:
                ok = False
                continue
            ov[nut] = dict(out[nut]["flows"])
        self.par.npk_prior_override = ov
        self.par.npk_prior_recalibrated = sorted(set(getattr(self.par, "npk_prior_recalibrated", []) or []) | set(ov))
        return ok

    def _pk_manure_vectors(self, nut):
        """Manure P2O5 or K2O per unit of each column (t per 1000 head): (excreted, applied in the region), the latter
        in the proportion CAPRI's 2030 reference applies it (net of its base net exports, _npk_applied_ratio; all of it
        with manure trade off). None outside CAPRI's EU data."""
        from capri_mod.fert.npk import NPKData
        from capri_mod.fert.inner_fert_dist import InnerFertDist
        env_ = getattr(self.seen, "env_for_surplus", None)
        if env_ is None:
            return None
        inner = getattr(env_.par, "inner_fert", None)
        if inner is None:
            inner = env_.par.inner_fert = InnerFertDist()
        rid = self.data.region_id
        cr = inner.capri_region(rid)
        if cr is None:
            return None
        D = NPKData.get()
        exc = np.array([D.manure_per_head(rid, nut, a) if a in ANIMALS else 0.0 for a in self.acts])
        ratio = self._npk_applied_ratio(cr, nut) if bool(getattr(env_.seen, "manure_trade_on", True)) else 1.0
        return exc, exc * ratio

    def _npk_applied_ratio(self, cr, nut):
        """CAPRI 2030: manure P/K applied in the region (net of net exports) per unit excreted (fertDistExcr_ /
        EXCRET): capri_mod/fert/npk.manure_applied_share (tools/build/build_npk_balance_2030.py)."""
        from capri_mod.fert.npk import manure_applied_share
        c = manure_applied_share()
        # every unit of the model has CAPRI's regional value (K74, 29 October 2026: the national value and the 1.0
        # without a source, the fallbacks before, were reached by none)
        if (cr, nut) not in c:
            raise KeyError(f"{cr}: no CAPRI manure {nut} excretion in {_sim_name('manure_npk_applied_share_{SIMY}.csv')}")
        return c[(cr, nut)]

    def _crop_mineral_rate(self, a: str) -> float:
        """The crop's base mineral N application (kg N/ha; the environmental module's rate): the part of its
        balance coefficient that CAPRI's fertiliser technologies act on. Its unit coefficient also carries its
        share of the manure- and residue-covered need, which the animals' manure and the residues displace; at the
        base those cancel over the region. (Until the port of CAPRI's inner fertiliser model the technologies scaled the whole unit coefficient,
        which saved on the manure-covered need as well: ~40% more mineral N saved in the rows than in the accounts,
        Upper Bavaria wheat 108 against 77 kg N/ha.)"""
        env_ = getattr(self.seen, "env_for_surplus", None)
        if env_ is None:
            return 0.0
        try:
            return float(env_._base_mineral_rate(self.data.region_id, a))
        except Exception:
            return 0.0

    def tiered_surplus_target(self, surplus_per_ha: float) -> float:
        """CAPRI's tiered gross-nitrogen-balance target (JRC121368).

        25% cut on the first 50 kg N/ha of surplus, 50% on 50-100, 75% on
        100-150, 100% above 150. Returns the TARGET surplus per hectare.
        """
        target = 0.0
        for lo, hi, cut in ((0.0, 50.0, 0.25), (50.0, 100.0, 0.50),
                            (100.0, 150.0, 0.75), (150.0, 1e9, 1.0)):
            target += max(0.0, min(surplus_per_ha, hi) - lo) * (1.0 - cut)
        return target

    def _nitrate_extra(self) -> dict:
        """Extra N excretion from nitrate in the ration, t N per activity unit
        (1000 heads): 0.28 kg N per kg nitrate per head."""
        rs = getattr(self.seen, "ration_state", None) or {}
        return {a: param("NITR_N_EXCR") * float(v.get("nitr_kg", 0.0))
                for a, v in rs.items() if isinstance(v, dict) and float(v.get("nitr_kg", 0.0)) > 0}

    def _nitrate_row_term(self, a) -> float:
        """Extra manure N enters the balance like any manure: (1 - substitution)."""
        ex = self._nitrate_extra().get(a, 0.0)
        if ex <= 0:
            return 0.0
        env_ = getattr(self.seen, "env_for_surplus", None)
        try:
            sub = float(env_._substitution(self.data.region_id)[0]) if env_ is not None else 0.0
        except Exception:
            sub = 0.0
        return (1.0 - sub) * ex

    def _apply_balance_price(self, lam: float):
        """Fertiliser response to the nitrogen-balance price, as CAPRI models it.

        CAPRI's supply model has NO nitrogen yield response: crop yields are
        exogenous shifts (capmod/shift_yields.gms). It meets a nitrogen target
        partly through FERTILISER-EFFICIENCY TECHNOLOGIES - precision farming,
        variable-rate application, nitrification inhibitors, timing - which let
        the same crop need be met with less purchased fertiliser: in its crop
        nutrient balance mineral N counts x (1 + SUM_tech share x NMIN).
        JRC121368 states the GNB target was met 'with nitrogen mitigation
        technologies made available to farmers'.

        Shares follow CAPRI's first-order conditions per tonne of crop N need (the basis of
        CAPRI's cost of these options): marginal cost S0 + slope (s - s0) (CAPRI's calibration,
        _fert_techs) against the value lam x NMIN / (1 + E)^2 of the mineral N saved, with the
        options' shares summing to at most 1 (TotMit_) and CAPRI's Tot_MitFert_ cap on E.
        Mineral N per ha then falls by (1 + E0) / (1 + E) for every fertilised crop. YIELDS DO
        NOT CHANGE; each crop bears the extra cost in proportion to its N need.

        (This replaced a Mitscherlich intensity response that cut fertiliser
        THROUGH yield loss - not CAPRI's mechanism - under which crops carried too
        much of the adjustment: cereals 1.28x, oilseeds 1.42x CAPRI, herds too
        little.)
        """
        # keep factors already set this solve (organic land: no mineral N)
        self.ev.n_intensity = getattr(self.ev, "n_intensity", {}) or {}
        if self._techs_inside():
            # decided inside the regional model: keep its results (a reset here, after
            # the last solve, erased the reported shares; the inhibitor on manure is inside too,
            # _apply_manure_inhibitor returns at once)
            self._apply_manure_inhibitor(lam)
            return None
        self.res.fert_tech_shares = {}
        self._apply_manure_techs(lam)
        self._apply_manure_inhibitor(lam)
        srow = getattr(self.ev, "surplus_row", None)
        _mc = getattr(self.ev, "mineral_cap", None) or {}
        techs = srow[5] if (srow is not None and len(srow) > 5) else (_mc.get("techs") or [])
        if not lam or lam <= 0 or not techs:
            return None
        nmin_ha = srow[2] if (srow is not None and len(srow) > 2) else (_mc.get("nmin") or {})
        base = self._base_levels()
        crops = [c for c in CROPS if c in self.acts and float(nmin_ha.get(c, 0.0)) > 0]
        if not crops:
            return None
        e0 = sum(nm * s0 for _, nm, _, _, s0, _ in techs)
        lam_t = 1000.0 * float(lam)          # EUR per t N (lam: kEUR/t)

        # CAPRI's choice per tonne of crop N need: min sum_t [S0 (s - s0) + 0.5 slope (s - s0)^2]
        # + lam / (1 + E), E = sum s NMIN, 0 <= s <= smax, sum s <= 1 (TotMit_), and Tot_MitFert_
        # E <= cap. First-order conditions: s_t = s0 + (lam NMIN_t / (1 + E)^2 - S0_t - mu_cap
        # NMIN_t - mu) / slope_t; E solved as a fixed point (the right side falls in E).
        def _at(E, mu_cap):
            def sh(mu):
                return {nm_: min(max(s0_ + (lam_t * nm / (1.0 + E) ** 2 - S0_ - mu_cap * nm - mu) / sl_, 0.0), smx)
                        for nm_, nm, S0_, sl_, s0_, smx in techs}
            o = sh(0.0)
            if sum(o.values()) > 1.0:
                lo, hi = 0.0, lam_t + max(t_[3] for t_ in techs)
                for _ in range(60):
                    mid = 0.5 * (lo + hi)
                    lo, hi = (mid, hi) if sum(sh(mid).values()) > 1.0 else (lo, mid)
                o = sh(hi)
            return o

        def _solve(mu_cap):
            lo, hi = 0.0, sum(nm * smx for _, nm, _, _, _, smx in techs)
            for _ in range(60):                           # E = g(E), g decreasing
                mid = 0.5 * (lo + hi)
                g = sum(v * nm for (nm_, nm, *_r), v in zip(techs, _at(mid, mu_cap).values()))
                lo, hi = (mid, hi) if g > mid else (lo, mid)
            return _at(hi, mu_cap)

        sh = _solve(0.0)
        cap = fert_efficiency_cap(self.data.region_id)
        E = sum(sh[nm_] * nm for nm_, nm, *_r in techs)
        if cap is not None and E > cap + 1e-12:
            lo, hi = 0.0, lam_t * max(1.0, max(nm for _, nm, *_r in techs))
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                o = _solve(mid)
                lo, hi = (mid, hi) if sum(o[nm_] * nm for nm_, nm, *_r in techs) > cap else (lo, mid)
            sh = _solve(hi)
        e = sum(sh[nm_] * nm for nm_, nm, *_r in techs)
        f = (1.0 + e0) / (1.0 + e)
        if f >= 1.0 - 1e-9:
            return None
        # extra cost per t of need (EUR), charged per ha in proportion to each crop's need
        c_t = sum(S0_ * (sh[nm_] - s0_) + 0.5 * sl_ * (sh[nm_] - s0_) ** 2 for nm_, nm, S0_, sl_, s0_, smx in techs)
        nc = self.data.nutrient_coefs.copy()
        for c in crops:
            if c in nc.index and "N" in nc.columns:
                nc.at[c, "N"] = float(nc.at[c, "N"]) * f
            self.ev.n_intensity[c] = self.ev.n_intensity.get(c, 1.0) * f
            if c in self.net_revenues.index:
                need_t_ha = self._crop_mineral_rate(c) * (1.0 + e0) / 1000.0
                self.net_revenues[c] = float(self.net_revenues[c]) - c_t * need_t_ha
                self._nr_item(c, "I", "mitiI", c_t * need_t_ha)
        # the same factor on the manure and residue credits (environmental module, "__credit__")
        self.ev.n_intensity["__credit__"] = self.ev.n_intensity.get("__credit__", 1.0) * f
        shares = {k: (v,) for k, v in sh.items()}
        self.data.nutrient_coefs = nc
        self.res.fert_tech_shares.update({k: v[0] for k, v in shares.items()})
        return self.ev.n_intensity

    def _fert_params_raw(self):
        """(manure availability, mineral N price kEUR/t) without the allocation switch."""
        return self._fert_alloc_params(always=True)

    def _fert_alloc_params(self, always=False):
        """(manure availability, mineral N price kEUR/t N) for this region, from
        CAPRI's reference allocation and its 2017 national UVAG of NITF; (None, None) where the switch
        use_fert_allocation is off, unless always. (2 November 2026, docs/dev/REFACTOR_BEHAVIOUR_CHANGES.md 3: the
        switch was set on the instance around the call and set back as an instance attribute, which then hid any
        later change of the class setting.)"""
        if not (always or getattr(self, "use_fert_allocation", False)):
            return None, None
        reg = getattr(getattr(self, "data", None), "region_id", None)
        c = _inputs.current().cache.setdefault("fert_alloc", {})
        if not c:
            inp = _inputs.current()
            fs = inp.csv(_sim_name("fertiliser_substitution_{SIMY}.csv"), "environment").set_index("region")
            c["av"] = fs["manure_availability"].to_dict()
            fp = inp.csv("mineral_n_price.csv", "supply").set_index("country")
            c["pf"] = (fp["eur_per_t_n"] / 1000.0).to_dict()
        a = c["av"].get(reg)
        from capri_mod.data.definitions import country_of
        p = c["pf"].get(country_of(reg)) if reg else None
        a = float(a) if a is not None and a == a else None
        return a, (float(p) if p is not None else None)

    def _relax_n_target(self, Qa, ca, Aa, ba, ya0):
        """JRC121368 (sect. 4.3.4, p. 23): regions where the tiered nitrogen target "generated
        infeasibilities in the model" had their reduction "set at the EU average (36%)". The
        report names no regions and the model takes the nine highest baseline surpluses up front
        (the parameter JRC_CAPPED_N_REGIONS); this applies the same rule to any OTHER region whose
        target proves infeasible in the land-market problem - in the model these are Dutch regions
        that IMPORT manure in CAPRI's 2030 reference (52-123 kg N/ha, held fixed without the
        manure market). The target per hectare becomes the region's base surplus x (1 - 36%); with
        the target per current hectare (e_SURTOTHa) its land terms move with it. Records
        balance_shortfall (kg N/ha relaxed) and n_target_relaxed. Returns (y, ok, Aa, ba)."""
        labels = list(getattr(self.ev, "row_labels", []))
        srow = getattr(self.ev, "surplus_row", None)
        if "N_balance" not in labels or srow is None or len(srow) < 8 or srow[7] is None:
            return None, False, Aa, ba
        T = float(srow[1]); T2 = float(srow[7]) * (1.0 - param("JRC_CAPPED_CUT"))
        if not T2 > T + 1e-9:
            return None, False, Aa, ba
        k = labels.index("N_balance")
        A2, b2 = Aa.copy(), ba.copy()
        base_area = float(sum(v for a_, v in self._base_levels().items() if a_ in CROPS))
        nl = getattr(self.ev, "nrow_land", None)
        if nl:
            cols, L0sum, tgt = nl
            for c_ in cols:
                A2[k, c_] *= T2 / tgt
            b2[k] += (T2 - T) * (base_area - L0sum)
        else:
            b2[k] += (T2 - T) * base_area
        self.ev.last_duals = None
        y = self._nlp_solve(Qa, ca, A2, b2, ya0)
        if y is None:
            return None, False, Aa, ba
        self.balance_shortfall = T2 - T
        self.res.n_target_relaxed = True
        self.sv.n_relax_sticky = self._n_relax_key()
        return y, True, A2, b2

    def _n_relax_key(self):
        """The scenario's N target for this region (tiered target, base surplus): identifies the setting the
        JRC121368 relaxation belongs to; None without an N target."""
        srow = getattr(self.ev, "surplus_row", None)
        if srow is None or len(srow) < 8 or srow[7] is None:
            return None
        return (round(float(srow[1]), 9), round(float(srow[7]), 9))
