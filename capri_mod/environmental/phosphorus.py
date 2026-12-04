"""The phosphorus balance (P2O5; docs/P_BALANCE.md): CAPRI's applied ratios and runoff.

EnvironmentalModule's methods, moved unchanged from capri_mod/environmental/environmental_module.py (the refactor's split into block mixins,
docs/dev/ARCHITECTURE_REFACTOR.md); the module-level names they use are environmental_module's, given to this
module once environmental_module is loaded (capri_mod.utils.mixins.inject_names); the annotations are not evaluated.
"""
from __future__ import annotations
from capri_mod.data.inputs import sim_name as _sim_name
from capri_mod import statekit as _est   # the state objects' helpers
from capri_mod.data.definitions import capri_ms  # noqa: E402  (TUR for Turkey's units)
from capri_mod.settings import current as _settings
from capri_mod.environmental.equations.calc_nbalance import DATA_RUNANI
from capri_mod.supply.equations.set_supply_bounds import v_emiLoss_bounds


class PhosphorusBlock:
    def _p_capri_region(self, region):
        """The CAPRI region of the fertilisation block's data (InnerFertDist.capri_region, as SupplyModel._npk_spec)."""
        inner = getattr(self.par, "inner_fert", None)
        if inner is None:
            from capri_mod.fert.inner_fert_dist import InnerFertDist
            inner = self.par.inner_fert = InnerFertDist()
        return inner.capri_region(region)

    def _p_applied_ratio(self, capri_region):
        """Manure P2O5 applied in the region per unit excreted at CAPRI's 2030 reference, 1 - MTRADE / EXCRET (the
        fertilisation block's ManureNPK_ for P, SupplyModel._npk_applied_ratio: capri_mod/fert/npk.manure_applied_share,
        tools/build/build_npk_balance_2030.py)."""
        from capri_mod.environmental.nitrogen import _year_caches
        _year_caches(type(self))
        c = getattr(type(self), "_P_APPL", None)
        if c is None:
            from capri_mod.fert.npk import manure_applied_share
            c = {r: x for (r, n), x in manure_applied_share().items() if n == "P"}
            type(self)._P_APPL = c
        return c.get(capri_region, c.get(capri_ms(capri_region), 1.0))

    def _p_runtot(self, region, ms=None, wc=0.0, fert_mrun=0.0, initial=False, buff=1.0, fert_appl=None) -> Dict[str, float]:
        """CAPRI's runoff share of excreted manure N, v_emiLoss(N, RunTot) = RunHous + RunSurf, per animal through the
        loss cascade (capri_mod/supply/n_cascade.py) at the option shares ms (or CAPRI's initial shares), the winter cover
        share wc and the options on applied manure's terms (fert_mrun in the runoff factor of RUNSURFN_ and APPLN_,
        fert_appl APPLN_'s: nox.py manure_option_terms), the animal's CAPRI sub-activities weighted by their manure N
        (as _leach_animals). CAPRI applies the same share to manure P2O5 (calc_nbalance.gms l. 71, 103-106, RUNANI). RunHous
        and RunSurf are held within CAPRI's bounds of a loss share, [0, 1] (v_emiLoss.lo/up). A sub-activity without
        cascade data runs off nothing (CAPRI reports no RUNANI there). buff: the buffer strips' and the landscape features'
        factor of RUNSURFN_ and APPLN_ (nitrogen.py buff_factors; 1 without them)."""
        from capri_mod.supply import ammonia_techs as _at
        from capri_mod.supply.equations.supply_model import n_flow as _nf
        self._manure_n2o_tech(region)                 # loads CAPRI's sub-activities (ammonia_tech_model.csv)
        tm = (getattr(self.par, "amm_tm", None) or {}).get(region, {})
        out = {}
        for a_ in ANIMALS:
            subs = tm.get(a_) or []
            sh = {k[1]: v for k, v in (ms or {}).items() if len(k) == 2 and k[0] == a_}
            W = R = 0.0
            for sb in subs:
                # with the sub-activities on the members' herds (supply.amm_member_herds; ms from nox.py
                # _option_shares): the sub-activity's own shares and manure weight at the solution
                w = (ms or {}).get((a_, sb["key"], None))
                w = float(sb["w"]) * float(sb.get("mrel", 1.0) or 1.0) if w is None else float(w)
                W += w
                cd = _at.cascade_data(sb)
                if cd is None:
                    continue
                s_ = {t["tech"]: t["ini"] for t in sb["techs"]}
                if not initial:
                    s_ = {t_: (ms or {}).get((a_, sb["key"], t_), sh.get(t_, v_)) for t_, v_ in s_.items()}
                f, rsurf, eff = cd
                m_ = 1.0 - param("WINTERCOV_NO3_REDUCTION") * wc - fert_mrun
                L = _nf.losses(f, rsurf, s_, eff, m_runsurf=(m_, buff), m_appl_run=m_ * buff, fert_appl=fert_appl)
                # CAPRI bounds every loss share to [0, 1] (supply/set_supply_bounds.gms l. 240-243, v_emiLoss.lo/up:
                # supply/equations/set_supply_bounds.py v_emiLoss_bounds), so options cannot drive the runoff below
                # zero; the cascade evaluated at the solution's shares can
                R += w * (v_emiLoss_bounds(L[("N", "RunHous")]) + v_emiLoss_bounds(L[("N", "RunSurf")]))
            if W > 0:
                out[a_] = R / W
        return out

    def compute_phosphorus_balance(self, acts, yields, region: str, supply_result=None) -> Dict[str, float]:
        """CAPRI's gross phosphate balance of the region (reports/calc_nbalance.gms, FNUT = PHOF), t P2O5.

        EXCRET  sum over animals of herd x manure P2O5 per head (CAPRI's MANP totals / the model's herds at the run's
                market year: livestock_manure_p_coef.csv, at 2030 livestock_manure_p_coef_2030.csv, K179); the dairy and cattle split columns move it by their manure P2O5 per head
                relative to their animal's (dairy_intensity / cattle_intensity dmanp_rel, CAPRI's MANP of the two
                activities), as in the regional model's fertilisation block (9 November 2026: before, the
                split columns left it unchanged)
        MTRADE  EXCRET - manure P2O5 applied in the region (ManureNPK_): with the NLP form's fertilisation block the
                sum of its manure flows; without it (no supply result: the accounts at the base data) CAPRI's 2030 share applied
                (1 - MTRADE / EXCRET) plus the region's manure trade carried in the region's P/N proportion, as the
                block builds it
        MINFER  the block's P2O5 purchases (v_netPutQuant); without the block, CAPRI's NUTNED_ for P summed over the
                crop groups with the block's data (p_balance.nutned_mineral; at the base levels the base purchases)
        CRESID  sum over crops of area x (CAPRI's residue output PCRD + the change of DATA(crop, MANP) from the base
                yield to the current one, fert/fertned.gms rerun: capri_mod.fert.npk.fout_yield_change)
        EXPPRD  sum over crops of area x CAPRI's retention PRET (DATA(crop, PHOF)) x its factor of the yield
                (fert/fertned.gms rerun: need_yield_factor) (both with the grassland split column's GRAE - GRAI
                difference)
        RUNANI  sum over animals of manure P2O5 x CAPRI's N runoff share RunTot (_p_runtot)
        IMPORT, SURTOT, SURSOI  CAPRI's sums (p_balance.balance).
        Removal and residues follow the yield as the N accounts do: as CAPRI's data move with its yields (fertned.gms
        rerun after the scenario's yield shifts and each price-driven yield update; until 20 November 2026 both moved
        by yield / base yield, the rule of CAPRI's in-solve yield factors: KNOWN_ISSUES K189)."""
        from capri_mod.environmental import p_balance as _pb
        from capri_mod.fert.npk import NPKData, PERM_NGRP, fout_yield_change
        from capri_mod.supply.equations.supply_model.n_surplus import e_CRESID, e_EXCRET, e_EXPPRD
        if hasattr(acts, "to_dict"):
            acts = acts.to_dict()
        if hasattr(yields, "to_dict"):
            yields = yields.to_dict()
        cr = self._p_capri_region(region)
        if cr is None:
            raise RuntimeError(f"no CAPRI fertilisation data for {region} ({_sim_name('fert_dist_priors_{SIMY}.csv')})")
        D, C = NPKData.get(), _pb.PCropCoefs.get()
        y0 = self._cached_row("yields", region) or {}
        # CAPRI's in-solve yield factors (the technology mix, the pesticide module's; SupplyResult.insolve_yield): x (1 +
        # tf) on the removal and the residues as CAPRI's e_EXPPRD and e_CRESID; fertned's rule on the data's yields, the
        # realised yield over those factors (as the N accounts, environmental_module; until 27 November 2026 the
        # realised yield went through fertned's rule whole)
        _isf = dict(getattr(supply_result, "insolve_yield", None) or {}) if supply_result is not None else {}
        fi = {c: 1.0 + float(_isf[c]["tf"]) if c in _isf else 1.0 for c in CROPS}
        yr = {}
        for c in CROPS:
            b, y = float(y0.get(c, 0.0) or 0.0), yields.get(c)
            yr[c] = float(y) / fi[c] / b if (b > 0 and y is not None and float(y) >= 0 and fi[c] > 0) else 1.0
        x = {c: max(float(acts.get(c, 0.0) or 0.0), 0.0) for c in CROPS}
        h = {a: max(float(acts.get(a, 0.0) or 0.0), 0.0) for a in ANIMALS}
        # the split columns' manure P2O5 as manure-equivalent heads of their animal (z x dmanp_rel)
        for a_, k_ in self._split_manure_heads(region, supply_result, "dmanp_rel").items():
            if a_ in h:
                h[a_] = h[a_] + k_
        # removal and residues (EXPPRD, CRESID), CAPRI's data at the current yields (fert/fertned.gms rerun), with the
        # straw's part at the yields before the price response
        _pf = (getattr(supply_result, "yield_price_factor", None) or {}) if supply_result is not None else {}
        nfp, dres = {}, {}
        for c in CROPS:
            b_ = float(y0.get(c, 0.0) or 0.0)
            ys_ = b_ * yr[c] / float(_pf[c]) if float(_pf.get(c, 0.0) or 0.0) > 0 else None
            nfp[c] = (need_yield_factor(region, c, b_, b_ * yr[c], ys_, "P") if (yr[c] > 0 and b_ > 0)
                      else (1.0 if yr[c] > 0 else 0.0))
            d_ = fout_yield_change(region, c, b_, b_ * yr[c], ys_, "P") if b_ > 0 else None
            dres[c] = 0.0 if d_ is None else d_
        expprd = sum(e_EXPPRD(x[c], C.coef(cr, c)[0], nfp[c] * fi[c]) for c in CROPS)
        cresid = sum(e_CRESID(x[c], C.coef(cr, c)[1] + dres[c], fi[c]) for c in CROPS)
        # excretion (EXCRET)
        manp = {a: D.manure_per_head(region, "P", a) for a in ANIMALS}
        excret = sum(e_EXCRET(h[a], manp[a]) for a in ANIMALS)
        npk = getattr(supply_result, "fert_npk", None) or {}
        blk = npk.get("P") if isinstance(npk, dict) else None
        ratio = self._p_applied_ratio(cr) if bool(getattr(self.seen, "manure_trade_on", True)) else 1.0
        # the need multiplier (kappa) is calibrated at the base and fixed in simulation (CAPRI's
        # v_cropNutNeedMultFact): the regional model's block computes it once, at the run's baseline, with that
        # baseline's manure trade setting; the base manure applied here follows the first setting seen for the region
        ratio_base = _est.setdefault(self.par, "p_ratio_base", {}).setdefault(cr, ratio)
        if blk is not None:
            applied = sum(float(v) for (g, s_), v in blk["flows"].items() if s_ == "EXCR")
            minfer = float(blk["purchase"])
            src = "nlp"
        else:
            # CAPRI's NUTNED_ for P summed over the groups, with the block's own data (SupplyModel._npk_spec)
            A0 = self.data["areas"].loc[region] if region in self.data["areas"].index else {}
            H0 = self.data["animal_numbers"].loc[region] if region in self.data["animal_numbers"].index else {}
            xb = {c: max(float(A0.get(c, 0.0) or 0.0), 0.0) for c in CROPS}
            hb = {a: max(float(H0.get(a, 0.0) or 0.0), 0.0) for a in ANIMALS}
            E0 = ratio_base * sum(hb[a] * manp[a] for a in ANIMALS)
            applied = ratio * excret
            mt = ((getattr(supply_result, "manure_trade_pk", None) or {}).get("P")
                  if supply_result is not None else None)
            if mt:
                # the region's trade on CAPRI's P manure market (MANP, its own columns; until 31 October 2026 the N
                # trade, carried in the region's manure P/N proportion)
                applied += float(mt[1]) - float(mt[0])
            sh = D.crop_shares(cr)
            col = lambda k: {c: D.crop_coef(cr, "P", c, k) for c in CROPS}
            need, own, pool, mine0 = col("need_kg_ha"), col("own_kg_ha"), col("pool_kg_ha"), col("mine_kg_ha")
            # CAPRI's DATA(crop, FNUT) after fertned.gms: no need without a main-output yield (fallow, set-aside;
            # K185), as the NLP's need (fertilisation.py); NUTNED_'s grassland term is in the data's need (K190)
            from capri_mod.supply.equations.fertned import DATA_FNUT
            need = {c: DATA_FNUT(v, float(y0.get(c, 0.0) or 0.0)) for c, v in need.items()}
            own_perm = {c: own[c] * sum(v for g, v in (sh.get(c) or {}).items() if g in PERM_NGRP) for c in CROPS}
            # NUTNED_'s need factor of the yields: the additive need factor held (NUTNED_needYieldFactor; DEP-10 item 1b),
            # as the block's need (fertilisation.py); EXPPRD's removal keeps DATA(crop, PHOF)'s own factor nfp
            from capri_mod.supply.equations.supply_model.nutrients import NUTNED_needYieldFactor
            sq = {c: NUTNED_needYieldFactor(nfp[c], D.crop_coef(cr, "P", c, "add_share")) for c in CROPS}
            # the own residues and the pool at the current yields, as the block's (fertilisation.py; K189): the change of
            # DATA(crop, MANP) on the base coefficients, the pool's scaled as its base (npk_region's pool_scale)
            kp = float(D.region(cr, "P").pool_scale) if D.region(cr, "P") is not None else 1.0
            pool_y = {c: (v + kp * dres[c]) if v > 0 else v for c, v in pool.items()}
            own_perm_y = {c: own_perm[c] * ((own[c] + dres[c]) / own[c]) if own[c] > 0 else own_perm[c] for c in CROPS}
            m = _pb.nutned_mineral(D, cr, need, own, own_perm, pool, mine0, xb, x, sq, E0, applied,
                                   own_perm_y=own_perm_y, pool_y=pool_y)
            if m is None:
                raise RuntimeError(f"no CAPRI P need data for {region} ({cr})")
            minfer = max(0.0, m)
            src = "nutned"
        # runoff of manure P (RUNANI): CAPRI's N runoff share at the solution's options and winter cover
        ms = getattr(supply_result, "manure_tech_shares", None) if supply_result is not None else None
        if supply_result is not None and bool(_settings().get("supply.amm_member_herds")):
            ms = self._option_shares(supply_result)        # each sub-activity's shares and manure weight (DEP-9 G2a)
        wc = self._winter_cover_now(region, supply_result)[1]
        fmr, fap = 0.0, None
        if supply_result is not None:
            # the options on applied manure (the inhibitor on manure, fertiliser timing on manure; nox.py
            # manure_option_terms): their runoff and application terms in the cascade
            fmr, fap, _ = self.manure_option_terms(region, supply_result)
        # the buffer strips' and landscape features' factor of RUNSURFN_ and APPLN_ at the solution's shares (1 without)
        bm = self.buff_factors(region, supply_result)["man"][1] if supply_result is not None else 1.0
        rt = self._p_runtot(region, ms, wc, fmr, buff=bm, fert_appl=fap)
        runani = sum(DATA_RUNANI(h[a], manp[a], float(rt.get(a, 0.0))) for a in ANIMALS)
        b = _pb.balance(excret, excret - applied, minfer, cresid, expprd, runani)
        b["mineral_source"] = src
        return b
