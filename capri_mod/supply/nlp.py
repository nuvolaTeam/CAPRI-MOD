"""The regional model's solve in CAPRI's form (capri_regional_nlp.CapriRegionalNLP with IPOPT): the build, the starts, the warm and jump checks, the mineral-cap exemptions, the last-point fallback.

RegionalSupplyModel's methods, moved unchanged from capri_mod/supply/supply_module.py (the refactor's split into block mixins,
docs/dev/ARCHITECTURE_REFACTOR.md); the module-level names they use are supply_module's, given to
this module once supply_module is loaded (capri_mod.utils.mixins.inject_names); the annotations are not evaluated
(they name supply_module's types).
"""
from __future__ import annotations

from capri_mod.data.inputs import sim_name as _sim_name


class NLPBlock:
    def _aug_col_labels(self, n_cols):
        """One label per column of the regional problem: activities, land types, the mineral-N allocation column,
        manure exports and imports, the split and option columns, histosol fallow, the crops' technology mix."""
        lab = list(self.acts)
        n = len(lab)
        extra = {}
        lt = list(getattr(self.ev, "land_types_used", None) or [])
        if lt and n + len(lt) <= n_cols:
            for k_, t in enumerate(lt):
                extra[n + k_] = "land_" + t
            if getattr(self.ev, "alloc_cols", 0):
                extra[n + len(lt)] = "alloc_mineral_N"
        pc = getattr(self.ev, "pool_cols", None) or []
        if len(pc) == 2:
            extra[int(pc[0])] = "manure_export"; extra[int(pc[1])] = "manure_import"
        for nut_, pk_ in (getattr(self.ev, "pool_cols_pk", None) or {}).items():
            if len(pk_) == 2:
                extra[int(pk_[0])] = f"manure_export_{nut_}"; extra[int(pk_[1])] = f"manure_import_{nut_}"
        if getattr(self.ev, "dairy_col", None) is not None:
            extra[int(self.ev.dairy_col)] = "dairy_z"
        for a_, j_ in (getattr(self.ev, "cattle_cols", None) or {}).items():
            extra[int(j_)] = f"cattle_z_{a_}"
        for (a_, o_), j_ in (getattr(self.ev, "genet_cols", None) or {}).items():
            extra[int(j_)] = f"genet_z_{a_}_{o_}"
        for c_, j_ in (getattr(self.ev, "hist_cols", None) or {}).items():
            extra[int(j_)] = f"hist_{c_}"
        for a_, j_ in (getattr(self.ev, "mix_cols", None) or {}).items():
            extra[int(j_)] = f"mix_{a_}"
        if getattr(self.ev, "entl_col", None) is not None:
            extra[int(self.ev.entl_col)] = "entl_overshoot"
        out = lab + [extra.get(j, f"col{j}") for j in range(n, n_cols)]
        return out

    @staticmethod
    def _nlp_mine_fingerprint(npk):
        """The mineral-N caps of the fertilisation block (MINE regulations) as a hashable key; None without any."""
        if npk is None:
            return None
        items = sorted((nut, repr(k_), round(float(v_[0]), 9)) for nut, d_ in npk["nutrients"].items()
                       for k_, v_ in (d_.get("regs") or {}).items() if k_[1] == "MINE")
        return hash(tuple(items)) if items else None

    def _nlp_relax_spec(self, spec, kind, groups=None, wide=True):
        """The spec with a relaxation of the mineral caps. "duals": the inner model's duals widened to +-1000 (REGISTERED,
        CAPRI's own workaround is a slack). "caps": the crop groups in `groups` exempted as CAPRI exempts groups in
        minfert_redu_by_crop.gms (p_checkSmallMine: the group's cap at factor x its baseline mineral N per ha, "no
        backsliding"; factor fertiliser.exempt_cap_factor, CAPRI's 1.0 for its small groups), with the duals widened
        when `wide`. groups None: every capped group."""
        import copy as _cp
        sp_ = dict(spec, npk=_cp.deepcopy(spec["npk"]))
        if kind == "duals" or wide:
            sp_["npk"]["dual_bound"] = float(_settings().get("fertiliser.npk_dual_bound_wide"))
        if kind == "caps":
            base_ = (getattr(self.par, "nlp_base_alloc", None) or {}).get("per_ha") or {}
            f_ = float(_settings().get("fertiliser.exempt_cap_factor"))
            rg_ = sp_["npk"]["nutrients"]["N"].get("regs") or {}
            for k_ in list(rg_):
                if k_[1] == "MINE" and (groups is None or k_[0] in groups):
                    rg_[k_] = (max(float(rg_[k_][0]), f_ * float(base_.get(k_, 0.0))),) + tuple(rg_[k_][1:])
        return sp_

    @staticmethod
    def _nlp_cap_shortfall(spec, x):
        """The mineral-capped crop groups ordered by how far their N need is out of reach at the levels x (t N):
        need - own residues - (mineral efficiency x cap + manure availability x the manure flow's upper bound + residue
        availability x the residue flow's upper bound), the flows' bounds 1000 x their prior modes as CAPRI's
        (supply/prep_sim.gms). A positive value: the group cannot meet its need under its cap whatever the rest of the
        region does. Returns [(group, shortfall)], largest first."""
        d = ((spec.get("npk") or {}).get("nutrients") or {}).get("N")
        if d is None:
            return []
        x = np.asarray(x, float)
        lin = lambda pairs: float(sum(float(v) * x[int(j)] for j, v in pairs if int(j) < len(x)))
        regs = d.get("regs") or {}
        out = []
        for g_ in d["groups"]:
            k_ = (g_["g"], "MINE")
            if k_ not in regs:
                continue
            need = lin(g_["need"])
            if g_.get("perm") and g_.get("own"):
                need -= float(d["gc"]) * lin(g_["own"])
            area = lin(g_["crops"])
            sup = float(d["eff"]) * float(regs[k_][0]) * area
            m_ = g_.get("modes") or {}
            sup += float(d["g0"]) * 1000.0 * float(m_.get("EXCR", 0.0))
            sup += float(d["gc"]) * 1000.0 * float(m_.get("CRES", 0.0))
            out.append((g_["g"], need - sup))
        return sorted(out, key=lambda t: -t[1])

    def _member_rations_spec(self, A, labels) -> Optional[dict]:
        """{animal: [(member, Ration, pairs)]}: the cattle members' feeding units of the regional NLP
        (supply.cattle_member_terms; seen.feed_member_rations, feed/ration.py member_inputs_by_region), pairs the
        member's herd x_m = sum (column, coefficient) read from its bound row (livestock.py: "cattle_{animal}_{member}_lo"
        holds -x_m, the dairy split's "dairy_z_lo" -DCOL and "dairy_z_hi" -DCOH), the rations at the base member
        shares s_m = the coefficient of the animal's column (feed/ration.py member_rations). An animal keeps its own
        ration where a member of its profile has no bound row or a bound row's member no profile, or where the shares
        do not sum to 1 (the members' herds must sum to the animal's). None without the members' inputs."""
        from capri_mod.feed.ration import member_rations
        mr = getattr(self.seen, "feed_member_rations", None) or {}
        if not mr:
            return None
        lab = {l: i for i, l in enumerate(labels)}
        out = {}
        for a, inp in sorted(mr.items()):
            if a not in self.acts or not inp:
                continue
            ja = list(self.acts).index(a)
            if a == "DCOW":
                rows = {"DCOL": lab.get("dairy_z_lo"), "DCOH": lab.get("dairy_z_hi")}
            else:
                pre = f"cattle_{a}_"
                rows = {l[len(pre):-3]: i for l, i in lab.items() if l.startswith(pre) and l.endswith("_lo")}
            if set(rows) != set(inp["profile"]) or any(i is None for i in rows.values()):
                continue
            pairs = {m: [(int(c_), -float(A[i, c_])) for c_ in np.flatnonzero(np.asarray(A[i], float))]
                     for m, i in rows.items()}
            shares = {m: float(sum(v_ for c_, v_ in p_ if c_ == ja)) for m, p_ in pairs.items()}
            if abs(sum(shares.values()) - 1.0) > 1e-9 or min(shares.values()) < 0:
                continue
            rats = member_rations(inp, shares)
            if not rats:
                continue
            out[a] = [(m, rats[m], pairs[m]) for m in sorted(rats)]
        return out or None

    def _feed_in_linear_term(self, rats) -> Optional[dict]:
        """{animal: EUR per head} of the feeds in each herd's linear term (the FEED item of the input cost table:
        CAPRI's 2017 feed value per model head, TOIN's part, with the projection's price changes) for the animals whose
        feeding is in the regional NLP, with supply.animal_cost_form "capri"; None with "toin" (the NLP takes the base
        ration's cost out instead) or without the table."""
        from capri_mod.settings import current as _settings
        if str(_settings().get("supply.animal_cost_form")) != "capri":
            return None
        ic = getattr(self.data, "livestock_input_cost", None)
        if ic is None or "FEED" not in ic.columns:
            return None
        return {a: float(ic.at[a, "FEED"]) for a in rats if a in ic.index and pd.notna(ic.at[a, "FEED"])}

    def _capri_nlp_solve(self, Q, c, A, b, x_start):
        """The regional problem in CAPRI's form (capri_regional_nlp.CapriRegionalNLP), solved with IPOPT from the
        region's previous solution (CAPRI's CONOPT starts from the last solution; then without the duals, then cold from
        the caller's start). Returns the columns' solution, or None on failure (the caller's relaxations follow; on its
        last attempt, ev.nlp_accept_last, IPOPT's last point is returned and recorded in res.nlp_fallback_log, the run's
        metadata["nlp_fallback"])."""
        self.res.n_solves = int(getattr(self.res, "n_solves", 0) or 0) + 1
        _st.pop(self.ev, "nlp_n_target_cause", None)
        self.sv.wc_solved = None; self.res.cover_solved = None
        self.res.yani_dnet = None
        from capri_mod.supply.capri_regional_nlp import CapriRegionalNLP
        rats = getattr(self.seen, "feed_rations", None) or {}
        self.res.fd_model = None
        lab_row = list(getattr(self.ev, "row_labels", []) or [])
        labels = list(getattr(self.ev, "aug_labels", None) or [])
        if len(labels) != A.shape[0]:
            labels = lab_row if len(lab_row) == A.shape[0] else None
        if labels is None:
            raise RuntimeError(f"{self.data.region_id}: no row labels for the {A.shape[0]} rows of the regional problem")
        fod = {l.replace("fodder_", ""): k for k, l in enumerate(labels)
               if l.startswith("fodder_")}
        n = len(self.acts)
        xb = np.maximum(np.asarray(x_start, float), 0.0).copy()
        xb[:n] = np.maximum(self._base_levels().reindex(list(self.acts)).fillna(0.0).values, 0.0)
        _rx = getattr(self.ev, "dairy_req_extra", None)
        _rx = _rx if (_rx and max(c_ for a_ in _rx for c_, _ in _rx[a_]) < Q.shape[0]) else None
        c = np.asarray(c, float).copy()
        self.res.obj_parts = None
        _c_in = c.copy()
        npk = self._npk_spec(Q.shape[0], x_start, A, labels)
        drop = []
        if npk is not None:
            # CAPRI's fertilisation replaces the regional crop-need row (an approximation of NUTNED_) and
            # the fertiliser cost per ha: mineral N, P and K are bought at CAPRI's unit value (v_netPutQuant(FNUT))
            drop = ["crop_need"]
            oc_ = getattr(self.ev, "organic_conv", None) or {}
            for j, a in enumerate(self.acts):
                if a in CROPS:
                    # (on converted land the organic I/O change already took the fertiliser cost out: only the
                    # conventional share's is left in c)
                    c[j] -= float(self._input_cost(a, "fert", self.FERT_COST_SHARE)) * float(oc_.get(a, 1.0))
            # the technology mix columns: their fertiliser cost difference likewise (need_diff x the crop's)
            _tm = getattr(self.data, "techn_mix", None)
            for a_, k_ in (getattr(self.ev, "mix_cols", None) or {}).items():
                if k_ < len(c):
                    c[k_] -= self._mix_fert_cost(a_, _tm.loc[a_])
        abat = self._nlp_abatement_spec(labels) if npk is not None else {}
        if npk is not None:
            # capri-mod's manure-application limit and mineral-N allocation row are not CAPRI's
            drop += ["alloc_mineral_N"]
        tax_ = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        ghg_min = None
        _c_fert = c.copy()
        if tax_ > 0 and npk is not None:
            ghg_min, c = self._nlp_tax_terms(tax_, c, abat)
        # the linear terms' adjustments of the NLP form by CAPRI's category (income I3): the fertiliser cost taken out
        # (the purchases are charged in the fertilisation block) and the emission tax added, per column
        self.ev.nlp_lin_adj = {"fert": _c_in - _c_fert, "tax": np.asarray(c, float) - _c_fert}
        from capri_mod.supply.supplement_members import member_manure_rel, supp_members_spec
        _mrs = self._member_rations_spec(A, labels)
        _mrel = member_manure_rel(A, labels, self.acts, _mrs, self.ev.need_row)   # the members' manure N per head
        spec = dict(Q=Q, c=c, A=A, b=b, labels=labels, acts=list(self.acts), rations=rats, fodder=fod, x_base=xb,
                    # the animals' milk for feeding on the output side of its balances, and the balances with CAPRI's
                    # losses (use <= output; livestock.py _fodder_rows)
                    fodder_out=dict(getattr(self.ev, "fodder_out", None) or {}),
                    fodder_le=set(getattr(self.ev, "fodder_le", None) or ()),
                    prices=getattr(self.seen, "feed_prices", None), req_extra=_rx, feed_ghg=self._ghg_feed_cost(),
                    # CAPRI's GWP rows in the NLP (supply.ghg_tax_form "capri_rows"; regional_nlp/gwp_rows.py)
                    gwp_rows=self._gwp_rows_spec(rats, abat, Q.shape[0]),
                    # CAPRI's objective form (supply.animal_cost_form "capri", register DEP-13 step 3): the feeds' part
                    # of each herd's linear term, which the NLP takes out (QUADRF_ charges the feed)
                    feed_lin=self._feed_in_linear_term(rats),
                    member_rations=_mrs, mann_rel_members=_mrel,      # the members' feeding units, their manure N
                    # CAPRI's feed supplements per cattle activity (supply.supplements_per_member, register DEP-53)
                    supp_members=supp_members_spec(
                        getattr(self.data, "supplement_members", None), getattr(self.ev, "genet_cols", None), _mrs,
                        ghg_cost=lambda k_: self._ghg_cost("genet", k_), rations=rats,
                        animal_tab=getattr(self.data, "genetics_effects", None),
                        mann_rel=_mrel),
                    npk=npk, drop_labels=drop, cap_rules=self._cap_rules_spec(), ghg_min=ghg_min,
                    land_rent_rows=dict(getattr(self.ev, "land_rent_rows", None) or {}),
                    # the entitlement row's multiplier at the calibration point (K259; policy._entitlement_columns)
                    entl_cal_dual=getattr(self.ev, "entl_cal_dual", None),
                    mix_cols=sorted(int(k_) for k_ in (getattr(self.ev, "mix_cols", None) or {}).values()),
                    # the dairy and cattle intensity splits' columns: like the mix columns, bounded by their rows alone
                    split_cols=sorted([int(k_) for k_ in (getattr(self.ev, "cattle_cols", None) or {}).values()]
                                      + ([int(self.ev.dairy_col)] if getattr(self.ev, "dairy_col", None) is not None
                                         else [])),
                    # the manure trade columns' lower bounds (supply.manure_trade_form "capri": minus the gross trade
                    # at CAPRI's calibration point; a region can cut its exports or imports to zero)
                    col_lb={int(j_): float(v_) for d_ in (getattr(self.ev, "pool_lb", None) or {}).values()
                            for j_, v_ in d_.items()},
                    # CAPRI's ration fat limit with linseed (SupplementPerc_; abatement._supp_fat_spec)
                    supp_fat={a_: d_ for a_, d_ in self._supp_fat_spec().items() if d_["col"] < Q.shape[0]},
                    # CAPRI's pesticide module (supply.pest_disagg "agg5"; supply/pesticides.py)
                    pest=self._nlp_pest_spec(A, labels),
                    # CAPRI's land-use change and its LULUCF emissions in the NLP under a GLUC price (luc_nlp_spec.py)
                    luc=self._luc_spec(n), **abat)
        if npk is not None and getattr(self.ev, "alloc_cols", 0):
            spec["fix_cols"] = {n + len(getattr(self.ev, "land_types_used", [])): 0.0}
        self.res.last_feed_dm = None
        self.res.last_feed_t = None
        self.res.last_feed_price = None
        self.res.last_feed_lin = None
        self.res.nlp_ok = False
        # CAPRI's calibration: the base is a first-order point of the model it is simulated with. Once per region, at
        # the first solve (the baseline's base point and prices); the linear terms are kept by column and feed
        cols = self._aug_col_labels(Q.shape[0])
        cal = getattr(self.par, "nlp_cal", None)
        _late = ("dairy_z", "cattle_z_", "genet_z_", "hist_")
        if cal is not None and cal.get("cols") is not None and \
                any(l_.startswith(_late) for l_ in set(cols) - set(cal["cols"])):
            if os.environ.get("CAPRI_TRACE_RECAL"):
                print("RECAL", self.data.region_id, sorted(set(cols) - set(cal["cols"]))[:6], flush=True)
            # the split and histosol columns enter after the region's first solve (their linear terms come from that
            # solve's duals, at the baseline's prices): calibrate again, so that the base is a first-order point
            # of the problem with them
            cal = None
        try:
            # the scenario's policy rows are not part of the base the model is calibrated at (CAPRI calibrates in its
            # baseline)
            # (and the entitlement limit, with supply.entitlement_cal_dual "zero": at the base the crops are at their
            # trend levels, the overshoot zero and the row's multiplier zero; "capri" keeps the row, its multiplier fixed
            # at CAPRI's calibration's in the fit, as CAPRI's calibration model m_capMod holds it, K259)
            pol_rows = [l_ for l_ in ("N_balance", "mineral_N", "landscape_floor", "forest_floor", "artificial_land_floor",
                                    "winter_cover", "entitlements")
                        if l_ in labels and not (l_ == "entitlements" and spec.get("entl_cal_dual") is not None)]
            spec_sim = spec
            # (and the GLUC price's land-use change block: CAPRI calibrates in its baseline, without the price)
            spec = dict(spec_sim, drop_labels=list(drop) + pol_rows, luc=None)
            if spec.get("catc") and str(_settings().get("supply.reference_winter_cover")) == "capri":
                # CAPRI calibrates in its reference, which has no winter cover option (K188, abatement._wc_reference):
                # the catch crops at the CATC activity's input cost, so that the ecological set-aside rule's multiplier
                # at the base is CAPRI's (the cost over the catch crops' weight where the rule binds). The option's
                # cost curve is kept (lin_opt, sqr_opt) for the calibration term of the runs that choose it
                _c0 = spec["catc"]
                spec["catc"] = dict(_c0, lin=0.0, sqr=0.0, fixmiti=True, ref_form=True,
                                    lin_opt=float(_c0["lin"]), sqr_opt=float(_c0["sqr"]))
                if not self._catc_fills_rule(spec):
                    # where the base's other EFA activities meet the rule, CAPRI's calibration would leave CATC at zero
                    # and the rule slack: the catch crops are held at the base share (no N credit, the cascade at base)
                    spec["catc"] = dict(spec["catc"], lb=float(_c0["m0"]), ub=float(_c0["m0"]))
            _fp = None
            if _st.pop(self.seen, "nlp_cal_check", False) or cal is None:
                _fp = _spec_fingerprint(spec, yb_n=np.asarray(x_start, float), xb=xb[:n])
                if cal is not None and cal.get("fp") != _fp:
                    cal = None              # made on another calibration problem (a baseline checks it, see run)
            if cal is None:
                nlp0 = CapriRegionalNLP(spec)
                yb = np.asarray(x_start, float).copy()
                yb[:n] = xb[:n]
                # the entitlement overshoot at the calibration point: zero, as in CAPRI (the crops at their trend
                # levels; the row is dropped above), so that the column sits at its bound and its cost, the cut, stays
                # its own linear term. The QP's start holds the base's rounding above the trend area (PL110000 4.3e-5
                # thousand ha): above the calibration's bound tolerance (supply.nlp_cal_tol) the column counted as
                # interior, its residual, the cut, went into its linear term, and the overshoot was free (KNOWN_ISSUES
                # K177: about 199,000 thousand ha in BG01, HU32, LV, PL11, PL31, PL41 and RO05)
                _ej = getattr(self.ev, "entl_col", None)
                if _ej is not None and int(_ej) < len(yb):
                    yb[int(_ej)] = 0.0
                out = nlp0.calibrate(yb)
                if not out.get("ok") and out.get("fert_failed") and npk is not None:
                    # CAPRI's priors (its 2030 posterior per ha) admit no allocation at this model's base: CAPRI's
                    # fertiliser calibration at this base instead (blanket priors, posterior at the base's own levels),
                    # as CAPRI recalibrates whenever its baseline changes
                    if self._npk_recalibrate_priors(spec, out["fert_failed"], yb):
                        npk = self._npk_spec(Q.shape[0], x_start, A, labels)
                        spec["npk"] = npk
                        nlp0 = CapriRegionalNLP(spec)
                        out = nlp0.calibrate(yb)
                if not out.get("ok") and out.get("fert_failed") and npk is not None:
                    # CAPRI bounds the inner model's duals at +-10 to help its solver (set_fert_priors.gms: "limit the
                    # dual values to reasonable range"); groups with tiny areas can need more at the model's base
                    # (CAPRI's own workaround there is a slack on the partial derivative, v_fertDistPartialSlack).
                    # Widened for this region (REGISTERED, recorded as npk_dual_bound)
                    self.par.npk_dual_bound = float(_settings().get("fertiliser.npk_dual_bound_wide"))
                    npk = self._npk_spec(Q.shape[0], x_start, A, labels)
                    spec["npk"] = npk
                    nlp0 = CapriRegionalNLP(spec)
                    out = nlp0.calibrate(yb)
                if out.get("ok") and getattr(nlp0, "pest", None):
                    # CAPRI's check of the yield factors at the calibration point (baseline/check_cal.gms l. 36-45):
                    # a warning, the calibration goes on
                    from capri_mod.supply.equations.pesti_test import check_cal_pestiCaliProblems
                    _pcp = check_cal_pestiCaliProblems({k_: v_["y"] for k_, v_ in nlp0.pest_outputs(nlp0.cal_point).items()})
                    if _pcp:
                        import warnings as _w
                        _w.warn(f"Pesticide calibration had problem cases in {self.data.region_id} at the calibration "
                                f"point: {_pcp}", RuntimeWarning)
                    out["pest_cali_problems"] = _pcp
                if out.get("ok"):
                    cal = {"dq": {cols[j]: float(v) for j, v in enumerate(out["dq"]) if v != 0.0},
                           "dcnst": dict(out["dcnst"]), "dabat": dict(out.get("dabat") or {}),
                           "residual": out["residual"],
                           "purchase0": {k_: v_["purchase"] for k_, v_ in nlp0.fert_outputs(nlp0.cal_point).items()},
                           "base_alloc": self._npk_base_alloc(nlp0, npk, yb),
                           "obj0": float(nlp0.f_obj(nlp0.cal_point)), "cols": list(cols),
                           "pest_cali_problems": out.get("pest_cali_problems")}
                else:
                    cal = {"dq": {}, "dcnst": {}, "failed": out.get("why")}
                    import warnings as _w
                    _w.warn(f"NLP calibration failed for {self.data.region_id}: {out.get('why')}", RuntimeWarning)
                cal["fp"] = _fp
                self.par.nlp_cal = cal
                self.par.nlp_base_alloc = cal.get("base_alloc")
            # the simulation's spec: the policy rows back, in CAPRI's terms where the NLP form writes them
            spec = dict(spec_sim, npk=spec.get("npk"))
            npk = spec["npk"]
            if spec.get("amm") and not self._amm_incentive(labels):
                # K63: without a policy incentive on N (no N-surplus row, no mineral cap, no emission tax) CAPRI's
                # options stay at their calibrated shares (CONOPT starts at the calibrated point, a first-order point
                # after costsavings0); IPOPT's interior start left that point along the options' joint direction
                spec["amm"] = dict(spec["amm"], fixed=True)
            # K276: outside CAPRI's %ghgAbatement% (its 2030 reference, the baseline's solves) the fertiliser options,
            # the options on applied manure and the legume share stay at their initial share, 0, as CAPRI's reference has
            # no mitigation technologies (supply.fert_options_without_ghg_abatement; abatement._options_at_ini)
            _held = self._options_at_ini()
            if _held:
                spec["options_at_ini"] = tuple(_held)
            if spec.get("catc"):
                # the Farm-to-Fork catch-crop requirement (e_minCoverCrops) as the option's lower bound; the option
                # carries the winterCover_ row itself
                _cv = getattr(self.ev, "cover", None)
                if _cv and float(_cv.get("uaa", 0.0) or 0.0) > 0:
                    _lb = float(_cv["req"]) / float(spec["catc"]["uaa"])
                    spec["catc"] = dict(spec["catc"], lb=_lb, ub=max(float(spec["catc"]["ub"]), _lb))
                if self._wc_fixed():
                    # CAPRI's Green Deal group: the option's share fixed at 1e-6 (FixMiti), so the catch crops are the
                    # CATC activity at its input cost (no cost curve of the option, no MaxShare; winterCover_ limits
                    # them) and leave the loss cascade at its base (K170). Outside the group, CAPRI's reference form
                    # (K188: no mitigation options, so no BioFix N of the catch crops in the residue pool either,
                    # fertDistCres_ adds it only with %ghgAbatement% on, supply_model.gms l. 1073-1079)
                    _ref = not bool(getattr(self.ev, "greendeal_group", False))
                    spec["catc"] = dict(spec["catc"], lin=0.0, sqr=0.0, fixmiti=True, ref_form=_ref,
                                        ub=max(1.0, float(spec["catc"].get("lb", 0.0) or 0.0)))
                    if _ref and not self._catc_fills_rule(spec) and not getattr(self.ev, "cover", None):
                        _m0 = float(spec["catc"]["m0"])
                        spec["catc"] = dict(spec["catc"], lb=_m0, ub=_m0)        # as in the calibration (K188)
                spec["drop_labels"] = list(spec["drop_labels"]) + ["winter_cover"]
            if npk is not None:
                import copy as _cp
                npk = _cp.deepcopy(npk)
                spec["npk"] = npk
                # CAPRI's organic area target: the inner model's "f2f" and "limCres" regulations by crop group
                # (organic_minfert_redu.gms), set before the mineral fertiliser reduction, which keeps the more
                # stringent of the two (minfert_redu_by_crop.gms: min(); its limCres replaces the organic one)
                org_regs = self._npk_organic_cap(npk)
                self.ev.nlp_mine_small = set()
                if "mineral_N" in labels:
                    # CAPRI's mineral fertiliser reduction in its own terms: the inner model's regulations by crop
                    # group (minfert_redu_by_crop.gms) or e_synNMax (minfert_redu_uaa.gms); the summed row goes
                    self._npk_mineral_cap(npk)
                    spec["drop_labels"] = list(spec["drop_labels"]) + ["mineral_N"]
                for nut_, rg in org_regs.items():
                    d_ = npk["nutrients"].get(nut_)
                    if d_ is None:
                        continue
                    d_["regs"] = self._merge_organic_regs(d_.get("regs") or {}, rg,
                                                          self.ev.nlp_mine_small if nut_ == "N" else set())
                if "N_balance" in labels:
                    # the N-surplus target with the mineral N of the fertilisation block (CAPRI SURTOT_REST_ /
                    # e_SURTOTHa): the row's linear mineral parts out, the purchases in
                    npk["n_rows"] = [("N_balance", self._n_row_mineral_parts(A, labels))]
                    if getattr(self.data, "pesticides", None):
                        # the crops' residues, removal and fixation per unit, for the pesticide yield factor's terms
                        # in the surplus (e_CRESID, e_EXPPRD, e_BIOFIX; SURTOT_pestTerms)
                        npk["n_rows_pest"] = {"N_balance": self._n_row_pest_parts()}
                    # the row's constant without its mineral part (the base manure trade's displacement of mineral N,
                    # supply.manure_base_trade "capri"): the purchases carry the mineral N here (K167)
                    _nbc = getattr(self.ev, "nb_const", None)
                    _add_min = float(_nbc[1]) if _nbc else 0.0
                    npk["n_rows_rhs_add"] = {"N_balance": _add_min}
                    if spec.get("catc"):
                        # the requirement's catch-crop N was put on the row as a constant; the
                        # NLP form's catch-crop share carries it (catc_n), so the constant is taken back out
                        npk["n_rows_rhs_add"] = {"N_balance": _add_min + float(getattr(self.ev, "cover_dbf_nb", 0.0) or 0.0)}
                    spec["drop_labels"] = list(spec["drop_labels"]) + ["N_balance"]
            if cal is not None:
                spec["dq"] = np.array([cal["dq"].get(l_, 0.0) for l_ in cols])
                spec["dcnst"] = cal["dcnst"]
                spec["dabat"] = cal.get("dabat") or {}
            # a relaxation once needed under these mineral caps is kept for the rest of the scenario (CAPRI's
            # exemptions are set once, before its solves, not by iteration); without this the region switched between
            # the relaxed and the strict problem from one outer iteration to the next
            _fp = self._nlp_mine_fingerprint(npk)
            _keep = getattr(self.sv, "nlp_relax_keep", None)
            if _fp is not None and _keep is not None and _keep[0] == _fp:
                spec0 = spec
                spec = self._nlp_relax_spec(spec, _keep[1], *(_keep[2:4] if len(_keep) > 2 else ()))
                npk = spec["npk"]
            else:
                _keep = None
                spec0 = spec
            from capri_mod.supply import capri_regional_nlp as _crn
            if _crn.SOLVE_PROBE is not None:
                # the market supply Hessian's skip test (SupplyModule._solve_region), before the build: the problem, the
                # start and the warm-start state decide this solve and those after it (IPOPT and the build are
                # deterministic), so a region whose digest is the base's is not built or solved again
                _crn.SOLVE_PROBE(_crn.problem_fingerprint(
                    spec, {"x_start": np.asarray(x_start, float), "prev": getattr(self.sv, "nlp_prev", None),
                           "f_prev": getattr(self.sv, "nlp_prev_f", None), "keep": _keep},
                    {"tol": float(type(self).nlp_tol),
                     "warm_check": float(getattr(type(self), "nlp_warm_check", 0.01)),
                     "jump_check": float(getattr(type(self), "nlp_jump_check", 0.0) or 0.0),
                     "jump_gain": float(getattr(type(self), "nlp_jump_gain", 0.0) or 0.0)}))
            nlp = CapriRegionalNLP(spec)
            if os.environ.get("CAPRI_NLP_DUMP"):
                import pickle as _pk
                _pk.dump(dict(spec=spec, x_start=np.asarray(x_start, float), cols=cols, cal=cal),
                         open(os.path.join(os.environ["CAPRI_NLP_DUMP"], f"{self.data.region_id}.pkl"), "wb"))
        except Exception as _exc:
            import warnings as _w
            if os.environ.get("CAPRI_TRACE_NLP_BUILD"):            # diagnostics: the build's traceback
                import traceback as _tb
                _tb.print_exc()
            _w.warn(f"NLP build failed for {self.data.region_id}: {_exc!r}")
            return None
        # warm start: the previous solution where the problem has the same columns, else the caller's start with the
        # base ration
        prev = getattr(self.sv, "nlp_prev", None)
        gk = nlp.graph_key()
        shape = (nlp.n0, tuple(k[:2] for k in nlp.feeds), len(nlp.lbx))
        starts = []
        if prev is not None and len(prev) == 4 and prev[2] == shape:
            xw = nlp.inside_regulations(np.clip(prev[1], nlp.lbx, nlp.ubx))
            if prev[0] == gk:
                # IPOPT's warm start from the last primal-dual point: the last solution as it is (as CAPRI's CONOPT
                # restarts from its last solution), its regulated flows moved only where they lie outside their
                # support. Until 29 October 2026 the warm start took the point with every flow above 0.95 of its
                # maximum pulled back (the cold start's rule) and the last solution's multipliers: an inconsistent
                # start that stopped at the iteration cap where flows sat near their maximum, and the cold restart
                # that followed could end at another local optimum (HU230000, Green Deal 2030; KNOWN_ISSUES K79)
                xl = nlp.inside_regulations(np.clip(prev[1], nlp.lbx, nlp.ubx), only_outside=True)
                starts.append(("warm", xl, prev[3]))
            starts.append(("prev", xw, None))
        starts.append(("start", nlp.start(np.asarray(x_start, float)), None))
        res = None
        kinds = []
        _tol = float(type(self).nlp_tol)
        _tried = []
        _km = _crn.KKT_MODE
        _kb = _st.setdefault(self.sv, "kkt_base", {}) if _km else None

        self.res.solver_log = []                     # run.verbosity "solver": each IPOPT solve's log (runlog.supply_solves)

        def _nsolve(nlp_, xs_, lam=None, tol=None):
            # the market supply Hessian from the KKT conditions (market.hessian_method = "kkt"): a shock's solve of a
            # graph the base solved is the first-order step from the base's solution (CapriRegionalNLP.kkt_step);
            # else IPOPT, counted (res.kkt_ipopt) where the method asked for a step
            if _km == "apply":
                b_ = _kb.get(nlp_.graph_key())
                if b_ is not None and len(b_["pval"]) == len(nlp_.pval) and len(b_["x"]) == len(nlp_.lbx):
                    return nlp_.kkt_step(b_)
                self.res.kkt_ipopt = int(getattr(self.res, "kkt_ipopt", 0) or 0) + 1
            r_ = nlp_.solve(xs_, lam=lam, tol=tol) if tol is not None else nlp_.solve(xs_, lam=lam)
            if r_.get("log") is not None:
                self.res.solver_log.append(r_["log"])
            return r_
        for kind, xs, lam_ in starts:
            res = _nsolve(nlp, xs, lam=lam_, tol=_tol)
            if res["status"] == "KKT_Step":
                kind = "kkt"
            kinds.append(kind)
            _tried.append((kind, res["status"], float(res["f"]), int(res["iterations"] or 0)))
            if res["success"] or res["status"] in ("Solved_To_Acceptable_Level",):
                break
        _f_prev = getattr(self.sv, "nlp_prev_f", None)
        if (kinds and kinds[-1] == "warm" and _f_prev is not None
                and float(res["f"]) > _f_prev + float(getattr(type(self), "nlp_warm_check", 0.01)) * abs(_f_prev)):
            # a warm start (IPOPT from the previous primal-dual point, small barrier) can end at a worse stationary
            # point of the non-convex per-head feeding and stay there in every later iteration (Brittany, Farm-to-Fork
            # 2030: livestock at their lower bounds, objective 9% worse, "Solve_Succeeded"; KNOWN_ISSUES K75). Where
            # its objective is more than nlp_warm_check (relative) worse than the last iteration's, the region is also
            # solved from the previous point and from the standard start, and the lowest objective is kept.
            for kind, xs, lam_ in [s_ for s_ in starts if s_[0] != "warm"]:
                r_ = _nsolve(nlp, xs, lam=lam_, tol=_tol)
                _tried.append((kind, r_["status"], float(r_["f"]), int(r_["iterations"] or 0)))
                if (r_["success"] or r_["status"] in ("Solved_To_Acceptable_Level",)) and float(r_["f"]) < float(res["f"]):
                    res = r_
                    kinds.append("checked:" + kind)
        _jt = float(getattr(type(self), "nlp_jump_check", 0.0) or 0.0)
        # the jump check of this solve, None where it did not act: the largest move, the starts it solved and the one
        # kept (model metadata nlp_jump_check, the outer history's "jump_check")
        self.res.nlp_jump = None
        _y0 = getattr(self.sv, "nlp_y", None)
        if (_jt > 0 and _y0 is not None and res is not None and res.get("x") is not None
                and (res["success"] or res["status"] in ("Solved_To_Acceptable_Level",))
                and list(getattr(self.sv, "nlp_cols", None) or []) == list(cols)):
            # K79: a jump of the activity levels between outer iterations (a non-convex regional problem whose warm
            # start, or the cold restart after a failed warm start, ended at another local optimum): the region is
            # also solved from the starts not yet tried and the lowest objective is kept
            _y1 = np.asarray(nlp.outputs(res)[0], float).ravel()
            _y0 = np.asarray(_y0, float).ravel()
            if len(_y1) == len(_y0) and len(_y0):
                _sc = np.maximum(np.abs(_y0), 0.01 * float(np.max(np.abs(_y0))))
                _mv = float(np.max(np.abs(_y1 - _y0) / np.maximum(_sc, 1e-12)))
                if _mv > _jt:
                    _done = {k_[0] for k_ in _tried}
                    _f0, _n0 = float(res["f"]), len(_tried)
                    for kind, xs, lam_ in [s_ for s_ in starts if s_[0] not in _done and s_[0] != "warm"]:
                        r_ = _nsolve(nlp, xs, lam=lam_, tol=_tol)
                        _tried.append(("jump:" + kind, r_["status"], float(r_["f"]), int(r_["iterations"] or 0)))
                        # kept only where it gains more than nlp_jump_gain (relative): a lower objective by solver
                        # noise is the same optimum, and switching to it moved the levels for nothing (K79)
                        _gain = float(getattr(type(self), "nlp_jump_gain", 0.0) or 0.0)
                        if ((r_["success"] or r_["status"] in ("Solved_To_Acceptable_Level",))
                                and float(r_["f"]) < float(res["f"]) - _gain * max(1.0, abs(float(res["f"])))):
                            res = r_
                            kinds.append("jump:" + kind)
                    self.res.nlp_jump = {"move": round(_mv, 6), "f": _f0, "solved": [t_[0] for t_ in _tried[_n0:]],
                                      "kept": kinds[-1], "f_kept": float(res["f"])}
        _ok = lambda r_: r_["success"] or r_["status"] in ("Solved_To_Acceptable_Level",)
        _lab = lambda k_: ((k_[1] if k_[1] == "duals" else "caps:" + "+".join(k_[2]) + (",duals" if k_[3] else ""))
                           if k_ is not None else None)
        self.res.nlp_relaxed = _lab(_keep)
        _order = ("duals", "caps")
        # a kept exemption that no longer suffices is extended (the next group), not dropped
        _todo = (_order[_order.index(_keep[1]) + 1:] or ("caps",)) if _keep is not None else _order

        def _try(sp_):
            try:
                nlp_ = CapriRegionalNLP(sp_)
                return nlp_, _nsolve(nlp_, nlp_.start(np.asarray(x_start, float)),
                                     tol=float(_settings().get("supply.nlp_relax_try_tol")))
            except Exception:
                return None, None
        if (not _ok(res) and spec.get("npk") and not spec["npk"].get("foc_fb")
                and _crn.foc_fb_mode() == "fallback"):
            # DEP-49 as a fallback (the project lead's decision of 16 November 2026): CAPRI's e_focFertDist, an equality,
            # in every solve; where that solve fails, once more with the first-order condition's lower-bound
            # multiplier (the complementarity form), cold from the caller's start. Always on (15 November), the
            # complementarity rows kept IPOPT from a feasible point in ES41's Green Deal solves (3000 iterations,
            # constraint violation 12.6, the rows of many N and K flows), which the equality solves at once
            sp_fb = dict(spec, npk=dict(spec["npk"], foc_fb=True))
            nlp_fb, res_fb = _try(sp_fb)
            _tried.append(("foc_fb", res_fb["status"] if res_fb is not None else "build failed",
                           float(res_fb["f"]) if res_fb is not None else float("nan"),
                           int(res_fb["iterations"] or 0) if res_fb is not None else 0))
            if res_fb is not None and _ok(res_fb):
                nlp, res, spec, npk = nlp_fb, res_fb, sp_fb, sp_fb["npk"]
                gk = nlp.graph_key()
                shape = (nlp.n0, tuple(k[:2] for k in nlp.feeds), len(nlp.lbx))
                kinds.append("foc_fb")
                self.res.nlp_relaxed = "foc_fb"          # in the run's metadata nlp_relaxed beside the caps' exemptions
        if (not _ok(res) and _fp is not None and _todo and getattr(self.ev, "nlp_try_n_relax", False)
                and _km != "apply"):
            # K89: with a tiered N target in force, which constraint makes the problem infeasible: solved once without
            # the N-surplus row (CAPRI SURTOT_REST_ / e_SURTOTHa). Feasible without it: the target is the cause, not the
            # mineral caps, so no cap is exempted here and the caller tries JRC121368's relaxed target (where the caps
            # still bind there, its own solve searches the exemptions). Before, the exemption search ran first: in
            # NL320000 (Farm-to-Fork) 30 cold solves, all failing, before the relaxed target solved
            _np0 = spec0.get("npk") or {}
            if _np0.get("n_rows"):
                _, res_n = _try(dict(spec0, npk=dict(_np0, n_rows=[], n_rows_rhs_add={})))
                if res_n is not None and _ok(res_n):
                    _todo = ()
                    self.ev.nlp_n_target_cause = True
        if not _ok(res) and _fp is not None and _todo:
            # the Green Deal's mineral caps (organic target, mineRedu) as CAPRI's regulations can leave a crop group's
            # need out of reach (e.g. a permanent-crop group with a high organic target, its mineral N cut by the
            # converted share, and a manure prior near zero). CAPRI's runs hit this and exempt the groups concerned by
            # region and group (minfert_redu_by_crop.gms, p_checkSmallMine: cap at 1.0-1.2 x baseline). REGISTERED:
            # first the duals widened to +-1000; then the groups exempted one at a time, those whose need is out of
            # reach first (_nlp_cap_shortfall), at fertiliser.exempt_cap_factor x baseline, with CAPRI's duals and
            # then the widened ones; recorded as nlp_relaxed ("caps:GROUP+...")
            for kind_ in _todo:
                found = None
                if kind_ == "duals":
                    sp_ = self._nlp_relax_spec(spec0, "duals")
                    nlp_, res_ = _try(sp_)
                    if res_ is not None and _ok(res_):
                        found = (nlp_, res_, sp_, (_fp, "duals"))
                else:
                    ex_ = list(_keep[2]) if (_keep is not None and _keep[1] == "caps") else []
                    cand = [g for g, _ in self._nlp_cap_shortfall(spec0, x_start) if g not in ex_]
                    n_kept = len(ex_)
                    for g in cand:
                        ex_.append(g)
                        for wide_ in (False, True):
                            sp_ = self._nlp_relax_spec(spec0, "caps", tuple(ex_), wide_)
                            nlp_, res_ = _try(sp_)
                            if res_ is not None and _ok(res_):
                                found = (nlp_, res_, sp_, (_fp, "caps", tuple(ex_), wide_))
                                break
                        if found:
                            break
                    if found:
                        # the smallest set: a group added on the way is dropped again where the rest suffices
                        wide_ = found[3][3]
                        for g in list(ex_[n_kept:-1]):
                            trial = tuple(x for x in ex_ if x != g)
                            sp_ = self._nlp_relax_spec(spec0, "caps", trial, wide_)
                            nlp_, res_ = _try(sp_)
                            if res_ is not None and _ok(res_):
                                ex_ = list(trial)
                                found = (nlp_, res_, sp_, (_fp, "caps", trial, wide_))
                if found:
                    nlp, res, sp_, k_ = found[0], found[1], found[2], found[3]
                    npk, spec = sp_["npk"], sp_
                    gk = nlp.graph_key()
                    shape = (nlp.n0, tuple(k[:2] for k in nlp.feeds), len(nlp.lbx))
                    self.sv.nlp_relax_keep = k_
                    self.res.nlp_relaxed = _lab(k_)
                    kinds.append(self.res.nlp_relaxed)
                    break
        _nonopt = None
        if not _ok(res):
            import warnings as _w
            _w.warn(f"NLP solve {res['status']} for {self.data.region_id} after {res['iterations']} iterations",
                    RuntimeWarning)
            self.ev.nlp_failed = "nlp:" + str(res["status"])
            if not getattr(self.ev, "nlp_accept_last", False) or res.get("x") is None:
                return None
            # the caller's last attempt: CAPRI carries on with a non-optimal solve and records it (supply/simu_supply.gms,
            # p_INFES); IPOPT's last point is kept, recorded in the run's metadata (nlp_fallback) and warned about
            _nonopt = str(res["status"])
            self.res.nlp_nonoptimal = _nonopt
            _w.warn(f"{self.data.region_id}: IPOPT's last point kept ({_nonopt}, non-optimal), as CAPRI keeps a "
                    f"non-optimal solve", RuntimeWarning)
        if _km == "record" and _nonopt is None:
            _kb[gk] = nlp.kkt_record(res)
        self.sv.nlp_prev = (gk, res["x"], shape, (res["lam_x"], res["lam_g"]))
        self.sv.nlp_prev_f = float(res["f"])
        # the starts tried and the last one's IPOPT iterations (diagnostics of the outer loop, model.trace_outer)
        self.res.nlp_path = ("/".join(kinds), int(res["iterations"]))
        if os.environ.get("CAPRI_NLP_DUMP") and self.data.region_id in os.environ.get("CAPRI_NLP_TRACE", "").split(","):
            # diagnostics only: every solve of the traced regions, with the previous point, the starts tried and the
            # point kept (CAPRI_NLP_TRACE=FRH0,...; KNOWN_ISSUES K75)
            import pickle as _pk
            _fn = os.path.join(os.environ["CAPRI_NLP_DUMP"], f"{self.data.region_id}.trace.pkl")
            _rec = dict(spec=spec, prev=prev, tried=_tried, kinds=list(kinds), x=np.asarray(res["x"], float).copy(),
                        status=res["status"], f=float(res["f"]))
            with open(_fn, "ab") as _fh:
                _pk.dump(_rec, _fh)
        y, F, zA, info = nlp.outputs(res)
        # the objective at the solution by part, with what CAPRI's categories need beside it (income I3,
        # IncomeDistributionModule.producer_surplus): the columns' labels and the linear terms' adjustments
        try:
            self.res.obj_parts = dict(nlp.objective_parts(res["x"]), cols=list(cols),
                                      lin_adj=dict(getattr(self.ev, "nlp_lin_adj", None) or {}),
                                      feed_lin=dict(spec.get("feed_lin") or {}),
                                      split_lin=dict(getattr(self.ev, "split_lin", None) or {}),
                                      mix_cols=dict(getattr(self.ev, "mix_cols", None) or {}))
        except Exception as _exc:                       # a report only: the solve stands without it
            import warnings as _w
            _w.warn(f"{self.data.region_id}: the objective's parts were not recorded ({_exc!r})", RuntimeWarning)
            self.res.obj_parts = None
        # the region's value of manure per nutrient (CAPRI's PSHW, ManureNPK_.M, the pool market's point)
        self.res.manure_value = nlp.manure_values(res, nlp.pool_export_cols(self.ev))
        self.sv.nlp_y = np.asarray(y, float).ravel().copy()
        self.sv.nlp_cols = list(cols)
        # the young-animal markets' price update: this solution's response to the young-animal prices (K65)
        self.res.yani_dnet = None
        _ye = getattr(type(self), "yani_exact_response", None)
        if _ye is None:
            _ye = bool(getattr(type(self), "use_cattle_member_splits", False))
        if _ye and getattr(self.seen, "yani_price_ratio", None):
            try:
                self.res.yani_dnet = self._yani_response(nlp, res, list(cols))
            except Exception as _exc:                       # the caller falls back to the PMP terms' response
                if os.environ.get("CAPRI_TRACE_YANI"):
                    print("YANI response failed", self.data.region_id, repr(_exc), flush=True)
                self.res.yani_dnet = None
        self.res.last_npk = nlp.fert_outputs(res["x"]) if nlp.fert else None
        # the land-use change block under a GLUC price: its transitions and duals, the next solve's start
        self.sv.luc_nlp_last = nlp.luc_outputs(res["x"])
        # CAPRI's pesticide module (supply.pest_disagg "agg5"): per crop and technology the yield factor and applications
        self.res.last_pest = nlp.pest_outputs(res["x"]) if getattr(nlp, "pest", None) else None
        ab = (nlp.abatement_outputs(res["x"]) if (getattr(nlp, "abat", None) or getattr(nlp, "supp_fat", None)
                                                  or getattr(nlp, "suppm", None)) else {})
        if "catc" in ab:
            # the winter cover share chosen, for the cascade's accounts and the supply result (cover_crops)
            _c = spec["catc"]
            self.sv.wc_solved = float(ab["catc"])
            # the catch crop area, catcMiti_ (with the option a choice on the current land, K186)
            _area = float(ab.get("catc_area", self.sv.wc_solved * _c["uaa"]))
            # the catch crops' BioFix N the regional model counts (t N; fertDistCres_ and e_BIOFIX, K204): none in
            # CAPRI's reference form (K188), else on the whole area ("capri") or above the base share ("increment")
            _inc = str(_settings().get("supply.catch_crop_biofix_area")) == "increment"
            _bfn = (0.0 if _c.get("ref_form")
                    else float(_c["biofix"]) * 1000.0 * (_area - (_c["m0"] * _c["uaa"] if _inc else 0.0)))
            self.res.cover_solved = {"req": _area, "uaa": _c["uaa"], "base": _c["m0"] * _c["uaa"],
                                  "delta": _area - _c["m0"] * _c["uaa"], "biofix": _c["biofix"], "biofix_n": _bfn,
                                  "share": self.sv.wc_solved, "lb_share": float(_c.get("lb", 0.0)),
                                  "max_share": float(_c["ub"]), "endogenous": True,
                                  "cascade_share": float(_c["m0"]) if _c.get("fixmiti") else self.sv.wc_solved,
                                  "potential": float(_c.get("potential", 0.0))}
        if self.res.last_npk:
            for nut, o_ in self.res.last_npk.items():
                gs = {g_["g"]: g_ for g_ in npk["nutrients"][nut]["groups"]}
                yv = np.asarray(nlp.f_y(res["x"])).ravel()
                o_["area"] = {g: float(sum(sh * yv[j] for j, sh in gs[g]["crops"])) for g in gs}
            if "N" in self.res.last_npk:
                # the allocation the regional model solved, for the accounts' report (fert_dist)
                # with the mineral caps per ha the NLP solved with (its "f2f" regulations, relaxations included):
                # the report's mine_cap_kg_ha (K182)
                _rg = (npk["nutrients"].get("N") or {}).get("regs") or {}
                self.res.fd_model = {"capri_region": npk["capri_region"], "flows": self.res.last_npk["N"]["flows"],
                                  "area": self.res.last_npk["N"]["area"], "converged": True,
                                  "mine_caps": {g_: float(v_[0]) for (g_, s_), v_ in _rg.items() if s_ == "MINE"}}
        self.ev.last_duals = zA
        # the columns' reduced costs at the NLP solution (IPOPT's bound multipliers, per unit of the column): the
        # manure pools read the trade columns' from here, as their duals through the A rows miss the fertilisation
        # block (manure applied reaches NUTNED_ and the purchases)
        self.res.nlp_rc = -np.asarray(res["lam_x"][:nlp.n0], float) / np.asarray(nlp.sc, float)
        self.res.nlp_ok = _nonopt is None
        if _nonopt is None:
            self.ev.nlp_failed = None
        else:
            if getattr(self.res, "nlp_fallback_log", None) is None:
                self.res.nlp_fallback_log = []
            self.res.nlp_fallback_log.append(f"nlp:{_nonopt} -> IPOPT's last point kept (non-optimal, as CAPRI)")
        self.res.nlp_status = str(info.get("status"))
        self.ev.last_req_duals = info.get("req_duals") or {}
        self.ev.manure_ni_relief, self.ev.manure_ni_nh3 = {}, {}
        self.res.fert_inside_factor = {}
        self.res.fert_tech_shares = {}
        if self._techs_inside():
            # the options' shares for the accounts (relief and NH3 saved per head from CAPRI's cascade)
            sh = {}
            for (a_, key_, tech_), v_ in (ab.get("amm") or {}).items():
                sh.setdefault((a_, key_), {})[tech_] = float(v_)
            self._amm_record(sh, fert=ab.get("man_fert"), buff=ab.get("buff_man") or (1.0, 1.0), mem=ab.get("amm_mem"))
        if ab.get("fert"):
            self.res.fert_tech_shares = {k_: float(v_) for k_, v_ in ab["fert"].items()}
        self.res.till_shares = {k_: float(v_) for k_, v_ in (ab.get("till") or {}).items()}
        self.res.buff_shares = {k_: float(v_) for k_, v_ in (ab.get("buff") or {}).items()}
        self.res.biod_shares = {k_: float(v_) for k_, v_ in (ab.get("biod") or {}).items()}
        self.res.graz_biochar_shares = {k_: float(ab[k_]) for k_ in ("graz", "biochar") if ab.get(k_) is not None}
        self.res.urea_share = float(ab["urea"]) if ab.get("urea") is not None else None
        self.res.legsh_share = float(ab["legsh"]) if ab.get("legsh") is not None else None
        # the ration fat limit with linseed (SupplementPerc_): {animal: {"perc": v_supplementPerc, "slack":
        # v_supplementSlack, "share": the ration's fat share}}
        self.res.supp_fat = ({a_: {"perc": float(p_), "slack": float(s_),
                                   "share": float(nlp.supplement_fat_share(res["x"], a_))}
                              for a_, (p_, s_) in ab["supp_fat"].items()} if ab.get("supp_fat") else None)
        # the feed supplements per member (supply.supplements_per_member): {(animal, option, member): {"share", "heads",
        # "herd", "ch4", "c"}} (regional_nlp/supplement_members.py suppm_outputs)
        self.res.supp_member_shares = dict(ab["suppm"]) if ab.get("suppm") else None
        if ab.get("mni") is not None and getattr(self.ev, "nlp_nip", None):
            _sh = float(ab["mni"]); _nip = self.ev.nlp_nip
            if _sh > 1e-9:
                for a_, m_ in _nip["man_d"].items():
                    m_ = float(m_ or 0.0)
                    if m_ > 0 and a_ in self.acts:
                        self.ev.manure_ni_relief[a_] = _nip["sub"] * _nip["nman"] * _sh * m_
                        if a_ in _nip["app_nh3"]:
                            self.ev.manure_ni_nh3[a_] = _sh * _nip["app_nh3"][a_]
                self.res.fert_tech_shares = dict(getattr(self.res, "fert_tech_shares", None) or {})
                self.res.fert_tech_shares["NITR_INH_MAN"] = _sh
        if ab.get("mto") is not None and float(ab["mto"]) > 1e-9:        # fertiliser timing on manure (manure_timing.py)
            self.res.fert_tech_shares = dict(getattr(self.res, "fert_tech_shares", None) or {}, FERTTIME_MAN=float(ab["mto"]))
        acts_ = list(self.acts); dm = {}; ft = {}; fp = {}
        _fpr = getattr(self.seen, "feed_prices", None) or {}
        _fod = set(fod)                               # the fodder feeds (their balances' rows)
        # the members' feeding units (supply.cattle_member_terms): a fixed feed is each member's own amount on its herd
        _mu = {}
        for k_u, (a_u, r_u, pairs_u) in (getattr(nlp, "feed_units", None) or {}).items():
            if k_u != a_u:
                _mu.setdefault(a_u, []).append((k_u.partition("|")[2], r_u, float(sum(v_ * float(y[c_])
                                                                                     for c_, v_ in pairs_u))))
        self.res.last_member_levels = {(a_, m_): x_ for a_, lst in _mu.items() for m_, _r, x_ in lst} or None
        _fm = dict(getattr(nlp, "last_F_members", None) or {})
        for a_, lst in _mu.items():
            for m_, r_u, x_ in lst:
                for j, f in enumerate(r_u.feeds):
                    if not r_u.flex[j]:
                        _fm[(a_, m_, f)] = float(r_u.x0[j]) * x_
        self.res.last_feed_t_members = _fm or None
        for a, r in rats.items():
            if a not in acts_:
                continue
            herd = float(y[acts_.index(a)])
            pv = _fpr.get(a)
            for j, f in enumerate(r.feeds):
                amt = (F.get((a, f)) if r.flex[j] else
                       float(sum(float(r_u.x0[j]) * x_ for _m, r_u, x_ in _mu[a])) if a in _mu else
                       float(r.x0[j]) * herd)
                if amt is not None and amt > 0:
                    dm.setdefault(a, {})[f] = float(amt) * float(r.dm[j])
                    ft.setdefault(a, {})[f] = float(amt)
                    # the feed's value in the report (income, CAPRI's TOIN at the solution, calc_inc_indic.gms): a
                    # tradable feed at the solve's price, as the objective charges it (capri_regional_nlp QUADRF_);
                    # fodder at the ration's value (the reference run's fodder value)
                    fp.setdefault(a, {})[f] = float(r.p0[j] if (pv is None or f in _fod) else pv[j])
        self.res.last_feed_dm = dm
        self.res.last_feed_t = ft
        self.res.last_feed_price = fp
        self.res.last_feed_lin = dict(spec.get("feed_lin") or {})
        # CAPRI's GWP rows at the solution (supply.ghg_tax_form "capri_rows"), kt CO2-eq per row
        _fg = getattr(nlp, "f_gwp", None)
        self.res.gwp_rows = ({k_: float(v_) / 1000.0 for k_, v_ in
                              zip(nlp.gwp_items, np.asarray(_fg(res["x"]), float).ravel())} if _fg is not None else None)
        return y

    def _gwp_rows_spec(self, rats, abat=None, n_cols=None):
        """The data of CAPRI's GWP rows in the regional NLP (regional_nlp/gwp_rows.py), or None (supply.ghg_tax_form
        "baseline_coefficients", or no emission tax): {"tax": EUR per t CO2-eq, "ent": {animal: GWPCH4ENT_'s data},
        "man": the manure N rows' data or None}; "man" {"acts": the animals with the rows (abatement spec's man_rows),
        "act": {animal: the rows' part of its coefficient, t CO2-eq per unit}, "split": [(column, animal, manure N per
        head of the column / the animal's, the rows' part of the column's coefficient)] of the dairy, cattle and
        genetics columns of those animals (their manure-equivalent heads, as the accounts' and ManureNPK_'s:
        livestock.py _split_manure_factors), "k_n2o": 44/28 x GWP(N2O), "k_amm": EF4 x 44/28 x GWP(N2O)} (the options
        on applied manure's effects: their othImpact in the NLP's cascade, regional_nlp/abatement.py). n_cols: the NLP's
        columns."""
        tax = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        co = getattr(self.seen, "ghg_coef", None)
        if not self._gwp_rows_on() or tax <= 0 or not co:
            return None
        rs = getattr(self.seen, "ration_state", None) or {}
        gt = (getattr(self.data, "genetics_effects", None) or {})
        gc = getattr(self.ev, "genet_cols", None) or {}
        ent = {}
        for a in self.acts:
            e_dm = (co.get("ent_dm") or {}).get(a)
            head = (co.get("ent_head") or {}).get(a)
            if not e_dm and head is None:
                continue
            ns = float((rs.get(a) or {}).get("nitr_share", 0.0) or 0.0) if isinstance(rs.get(a), dict) else 0.0
            opts = []
            for (a_, o_), col in gc.items():
                e_ = gt.get((a_, o_)) if a_ == a else None
                r_ = None if e_ is None else e_.get("ch4ent_rel")
                if r_ is not None and np.isfinite(float(r_)):
                    opts.append((int(col), float(r_), o_))
            ent[a] = {"mode": "feed" if (e_dm and a in (rats or {})) else "head", "e_dm": dict(e_dm or {}),
                      "e_dm_m": dict((co.get("ent_dm_m") or {}).get(a) or {}),
                      "head": float(head or 0.0), "opts": opts,
                      "nitr": max(0.0, 1.0 - param("NITRATE_CH4_REDUCTION") * ns)}
        man = None
        mr = ((abat or {}).get("amm") or {}).get("man_rows") or []
        if mr:
            from capri_mod.environmental.environmental_module import EF_SOIL_N2O_INDIRECT, GWP_N2O
            from capri_mod.units import M_N2O, M_N2O_N
            man = {"acts": list(mr), "act": {a: float(((co.get("man") or {}).get("act") or {}).get(a, 0.0)) for a in mr},
                   "k_n2o": M_N2O / M_N2O_N * GWP_N2O, "k_amm": EF_SOIL_N2O_INDIRECT * M_N2O / M_N2O_N * GWP_N2O}
            cm_ = co.get("man") or {}
            man["split"] = []
            for j_, a_, f_, (kind_, key_) in (self._split_manure_factors(int(n_cols), list(self.acts), "N", keys=True)
                                               if n_cols is not None else []):
                if a_ not in mr:
                    continue
                part_ = cm_.get(kind_) if kind_ == "dairy" else (cm_.get(kind_) or {}).get(key_)
                man["split"].append((int(j_), a_, float(f_), float(part_ or 0.0), kind_, key_))
        lea = self._lea_row_spec(co, n_cols) if (man and self._lea_row_on(abat)) else None
        return {"tax": tax, "ent": ent, "man": man, "lea": lea}

    def _lea_row_on(self, abat):
        """True where the NLP takes CAPRI's GWPN2OLEA_ row (supply.ghg_tax_form "capri_rows", the manure N rows on and
        CAPRI's leaching data for the region): the purchases' and the manure trade's leaching terms then leave the
        per-unit form (abatement.py _nlp_tax_terms)."""
        from capri_mod.supply import n_leaching as _nl
        if not self._gwp_rows_on() or not ((abat or {}).get("amm") or {}).get("man_rows"):
            return False
        x = _nl.load().get(_nl.capri_region(self.data.region_id)) or {}
        return x.get("exp_imp") is not None and (x.get("leach_ini") is not None or x.get("leach_base") is not None)

    def _lea_row_spec(self, co, n_cols=None):
        """The constants of CAPRI's GWPN2OLEA_ row in the regional NLP (regional_nlp/gwp_rows.py GWPN2OLEA_rows), or None
        without CAPRI's leaching data for the region: e = EXPPRD / IMPORT of NITF, LEACHN_'s CAPRI ini run share li (else
        the base share lb), k = EF5 x 44/28 x GWP(N2O) (t N -> t CO2-eq), the inhibitors' NO3SLEA and NO3MLEA effects
        (ghgMiti.gms othImpact at the options' NMIN, as the accounts), mtrade_y = DATA(RU, MTRADE, NITF, "Y") (not in
        CAPRI's simulation start, 0), "crops": [(column, p_share_NMAN at "Y" per 1000 ha, deposition and mineralisation
        kg N/ha, MANN at "Y" kg N/ha, NITF x BioFix kg N/ha)] (leaching_row_share_nman_2030.csv, tools/build/
        build_leaching_row_2030.py; n_deposition_regional_<year>.csv; capri_crop_n_coefs_2030.csv's data_mann, data_nitf and
        biofix_rate: fertned.gms's DATA at "Y"), "act" and "split": the rows' part of the activities' and the split
        and genetics columns' coefficients (ghg_tax "lea"; [(column, part)])."""
        from capri_mod.data.definitions import CROPS
        from capri_mod.environmental.environmental_module import GWP_N2O
        from capri_mod.supply import n_leaching as _nl
        from capri_mod.supply.inputs import current as _cur
        from capri_mod.supply.n_leaching import fert_effect as _fe
        from capri_mod.supply.supply_module import fert_side_value as _fsv
        from capri_mod.units import M_N2O, M_N2O_N
        rid = self.data.region_id
        rs = _nl.capri_region(rid)
        x = _nl.load().get(rs) or {}
        if x.get("exp_imp") is None or (x.get("leach_ini") is None and x.get("leach_base") is None):
            return None
        inp = _cur()
        sh = inp.cached("leaching_row_share_nman", lambda i: {
            (r_.capri_region, r_.crop): float(r_.share_nman) for r_ in
            i.csv(_sim_name("leaching_row_share_nman_{SIMY}.csv"), "environment").itertuples(index=False)})
        cc = inp.cached("leaching_row_crop_n", lambda i: {
            (r_.capri_region, r_.crop): (float(r_.data_mann), float(r_.data_nitf) * float(r_.biofix_rate))
            for r_ in i.csv(_sim_name("capri_crop_n_coefs_{SIMY}.csv"), "environment").fillna(0.0).itertuples(index=False)})
        dep = inp.cached("leaching_row_dep", lambda i: i.csv(_sim_name("n_deposition_regional_{SIMY}.csv"), "environment").set_index(
            "region")["deposition_kg_n_per_ha"].to_dict())
        nm_ = {str(o_[0]): float(o_[1]) for o_ in (getattr(self.seen, "fert_techs_all", None) or [])}

        def eff_(tech, item):
            v = _fsv(rid, tech, item)
            return 0.0 if v is None else float(_fe(v, nm_.get(tech, 0.0)))
        dep_ha = float(dep.get(rid, 0.0) or 0.0)            # p_nitrBalance(AtmDep); Mineralis is not in the 2030 data
        crops = []
        for j, a in enumerate(self.acts):
            if a in CROPS and (rs, a) in cc:
                crops.append((j, float(sh.get((rs, a), 0.0)), dep_ha, cc[(rs, a)][0], cc[(rs, a)][1]))
        return {"e": float(x["exp_imp"]), "li": x.get("leach_ini"), "lb": x.get("leach_base"),
                "k": param("EF5_LEACHING_N2O") * M_N2O / M_N2O_N * GWP_N2O,
                "e_slea": eff_("NITR_INH", "NO3SLEA"), "e_mlea": eff_("NITR_INH_MAN", "NO3MLEA"), "mtrade_y": 0.0,
                "crops": crops, "act": {a: float(((co.get("lea") or {}).get("act") or {}).get(a, 0.0)) for a in self.acts},
                "split": [(int(j_), float(((co.get("lea") or {}).get(k_) if k_ == "dairy"
                                           else ((co.get("lea") or {}).get(k_) or {}).get(key_)) or 0.0))
                          for j_, _, _, (k_, key_) in (self._split_manure_factors(int(n_cols), list(self.acts), "N",
                                                                                   keys=True) if n_cols else [])]}

    def _nlp_solve(self, Q, c, A, b, x_start):
        """Solve the regional problem in CAPRI's form (_capri_nlp_solve, IPOPT), or None. With ev.nlp_try_n_relax set by
        the caller, a failure is marked "n_target" (ev.nlp_fb_last), and the caller retries at JRC121368's relaxed N
        target; with ev.nlp_accept_last set (the caller's last attempt), IPOPT's last point is kept, as CAPRI carries on
        with a non-optimal solve (supply/simu_supply.gms, widen_bounds.gms; p_INFES)."""
        self.res.last_npk = None
        self.res.last_pest = None                     # nor its pesticide yield factors
        self.res.nlp_rc = None
        self.res.last_feed_dm = None                  # never carry a previous solve's feed
        self.res.gwp_rows = None
        self.res.last_feed_t = None
        self.res.last_feed_t_members = None
        self.res.last_member_levels = None
        self.res.last_feed_price = None
        self.res.last_feed_lin = None
        self.res.nlp_ok = False
        self.ev.nlp_fb_last = False
        y = self._capri_nlp_solve(Q, c, A, b, x_start)
        if y is None and getattr(self.ev, "nlp_try_n_relax", False):
            self.ev.nlp_fb_last = "n_target"
        return y

    def _note_floor_failure(self):
        """Where the regional model has no solution with a landscape floor in it, say so in the run's record
        (nlp_fallback): CAPRI keeps the floor as it is (supply_model.gms e_setaLandscape; widen_bounds.gms widens
        feeding, nutrient, land-use-change and fertiliser bounds, never the floor) and carries on with the solver's last
        point. CAPRI's Green Deal runs have the land market on, which lets grassland become arable land; without it a
        floor sized on total farmland may not fit on the arable land (K84)."""
        if "landscape_floor" not in list(getattr(self.ev, "row_labels", []) or []):
            return
        if getattr(self.res, "nlp_fallback_log", None) is None:
            self.res.nlp_fallback_log = []
        msg = ("no solution with the landscape floor " + ("(land market on)" if getattr(self, "use_land_market", False)
               else "(land market off: CAPRI's Green Deal runs have it on)") + "; the solver's last point kept, as CAPRI")
        if msg not in self.res.nlp_fallback_log:
            self.res.nlp_fallback_log.append(msg)

    def _nlp_last_point(self, Q, c, A, b, x_start):
        """The caller's last attempt: CAPRI's form solved again with IPOPT's last point kept where it fails, as CAPRI
        carries on with a non-optimal solve (supply/simu_supply.gms, widen_bounds.gms; p_INFES), recorded in the run's
        metadata (nlp_fallback). Only where the NLP cannot be built at all is there nothing to keep: the run stops, as
        CAPRI aborts on an execution error."""
        self.ev.nlp_accept_last = True
        try:
            y = self._nlp_solve(Q, c, A, b, x_start)
        finally:
            self.ev.nlp_accept_last = False
        if y is None:
            raise RuntimeError(f"{self.data.region_id}: the regional model in CAPRI's form could not be built or solved "
                               f"({getattr(self.ev, 'nlp_failed', None) or 'NLP build failed'})")
        return y
