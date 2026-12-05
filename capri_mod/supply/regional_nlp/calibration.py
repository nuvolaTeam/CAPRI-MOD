r"""The regional NLP's calibration to the base (moved from capri_mod/supply/capri_regional_nlp.py as it was, 26 November
2026).
"""
from __future__ import annotations

import hashlib
import os
from collections import OrderedDict

import numpy as np

from capri_mod.settings import current as _settings   # the numerical settings


class CalibrationBlock:
    """CapriRegionalNLP's calibrate."""

    # ---------------- calibration to the base ----------------
    def calibrate(self, y_base, tol=None):
        """Linear terms that make the base a first-order point of this model, as CAPRI's PMP calibration does.

        1. The base point: the columns at y_base, the base rations, and the fertilisation block solved at those
           levels (its equations determine flows, purchases and the inner model's duals).
        2. The multipliers of the rows active at base and of the bounds active at base: the least-squares solution of
           the first-order conditions of every variable that is not an activity (land types, split columns, manure
           trade, feeds, the fertilisation block), with the signs of the inequalities.
        3. What remains in the first-order conditions of the feeds goes into their CNST (QUADRF_), what remains in
           those of the columns into their linear terms (the herd's own term takes the change of its feed cost).
        Returns {"dq": per column, "dcnst": {(act, feed): EUR/kg}, "residual": largest residual left on the variables
        without a linear term (the fertilisation block), "ok": bool}."""
        import casadi as ca
        from scipy.optimize import lsq_linear
        if tol is None:                                    # the setting supply.nlp_cal_tol
            from capri_mod.settings import current as _settings
            tol = float(_settings().get("supply.nlp_cal_tol"))
        nX = int(self.X.shape[0]); n0, nf = self.n0, self.nf
        xb = self.start(y_base)
        lbx, ubx = self.lbx.copy(), self.ubx.copy()
        fix = np.zeros(nX, bool); fix[:n0 + nf] = True
        if self.fert:
            xb, failed = self.fert_at(xb)
            if failed:
                return {"ok": False, "why": "fertilisation block at base: " + ", ".join(f"{k} {v}" for k, v in failed.items()),
                        "fert_failed": list(failed)}
        grad = np.asarray(ca.Function("gr", [self.X, self.p], [ca.gradient(self.obj, self.X)])(xb, self.pval)).ravel()
        J = ca.Function("J", [self.X, self.p], [ca.jacobian(self.g, self.X)])(xb, self.pval)
        J = np.asarray(ca.DM(J).full())
        g = np.asarray(self.f_g(xb)).ravel()
        fin_u, fin_l = np.isfinite(self.ubg), np.isfinite(self.lbg)
        at_u = fin_u & (np.abs(g - np.where(fin_u, self.ubg, 0.0)) <= tol * np.maximum(1.0, np.abs(np.where(fin_u, self.ubg, 0.0))))
        at_l = fin_l & (np.abs(g - np.where(fin_l, self.lbg, 0.0)) <= tol * np.maximum(1.0, np.abs(np.where(fin_l, self.lbg, 0.0))))
        act = np.where(at_u | at_l)[0]
        lo_l = np.where(at_u[act] & at_l[act], -np.inf, np.where(at_u[act], 0.0, -np.inf))
        hi_l = np.where(at_u[act] & at_l[act], np.inf, np.where(at_u[act], np.inf, 0.0))
        # variable bounds active at base (not the activities': their residual is the calibration)
        free = np.ones(nX, bool); free[:len(self.acts)] = False
        # the crops' technology mix columns are calibrated as the activities are: their residual is their linear
        # term (CAPRI's p_pmpCnst per technology), not a source of row multipliers
        for k_ in self.spec.get("mix_cols") or ():
            if k_ < nX:
                free[k_] = False
        # the dairy and cattle split columns are CAPRI's member activities (DCOL/DCOH, BULL/BULH, HEIL/HEIH ...),
        # which CAPRI calibrates as activities (p_pmpCnst per activity): their residual is their linear term, with or
        # without the members' rations. Until 29 November 2026, without them (supply.cattle_member_terms false) the
        # split columns were free variables in the fit and set the fodders' multipliers at the base (DE110000, 2030:
        # grass 12.6 EUR/t against its base value 11.2, maize 20.9 against 18.8; IR010000 grass 7.7 against 4.65)
        for k_ in self.spec.get("split_cols") or ():
            if k_ < nX:
                free[k_] = False
        # with the members' rations (supply.cattle_member_terms) the split columns are CAPRI's member activities
        # reparametrised (x_m = s_m X + sum_k E_mk z_k): calibrated as activities, their residual their linear term
        # (CAPRI's PMP terms per activity), not a source of row multipliers. As free variables they entered the fodder
        # balances through the members' herds with the weight of a column, against the feeds' 1e-3, and set the
        # fodders' multipliers at the base (DE110000, 2030: grass 32.2 EUR/t against its base value 11.2)
        for k_u, (a_u, _r_u, pairs_u) in (getattr(self, "feed_units", None) or {}).items():
            if k_u != a_u:
                for c_, _v in pairs_u:
                    if c_ < nX and c_ != self.act_idx.get(a_u):
                        free[c_] = False
        # the pesticide applications (supply.pest_disagg "agg5") are not calibrated here: their first-order conditions
        # are the pesticide calibration's (supply/cal_pesti.gms pestiOptimal_ at its margin); their residual at the base
        # is reported (pest_residual), not a source of row multipliers
        _pp = getattr(self, "pest", None)
        if _pp and _pp["n"]:
            free[_pp["off"]:_pp["off"] + _pp["n"] + _pp.get("n_lin", 0)] = False
        # the buffer strips' shares (buffer_strips.py) are calibrated as options, their residual their linear term
        # (below), not a source of row or bound multipliers: CAPRI's statements put each class's first-order condition
        # at its initial share (bufferStrips.gms l. 2327-2356), whether the share is interior, at 0 or at MaxShare
        _bf = (getattr(self, "abat", None) or {}).get("buff")
        if _bf:
            free[_bf["off"]:_bf["off"] + len(_bf["techs"])] = False
        _bd = (getattr(self, "abat", None) or {}).get("biod")          # the landscape features: the same
        if _bd:
            free[_bd["off"]:_bd["off"] + len(_bd["techs"])] = False
        for _k in ("graz", "biochar"):                      # rotational grazing and biochar: the same
            if (getattr(self, "abat", None) or {}).get(_k):
                free[self.abat[_k]["off"]] = False
        # the ammonia options' shares (supply.amm_option_cal "capri"): out of the fit, their residual their linear term
        # (below), as CAPRI's ini calibration run, whose marginals are costsavings0, holds them at their initial shares
        # (supply/set_miti_bounds.gms l. 158-174: v_Miti.up = max(2e-6, IniShare - 1e-6), .lo = .up - 1e-6), so its duals
        # carry none of their first-order conditions; "model" keeps them free, as until 30 November 2026 (KNOWN_ISSUES K235)
        _am = (getattr(self, "abat", None) or {}).get("amm")
        if _am and str(_settings().get("supply.amm_option_cal")) == "capri":
            free[_am["off"]:_am["off"] + len(_am["techs"])] = False
        fu, fl_ = np.isfinite(ubx), np.isfinite(lbx)
        vb_u = free & fu & (np.abs(xb - np.where(fu, ubx, 0.0)) <= tol * np.maximum(1.0, np.abs(np.where(fu, ubx, 0.0))))
        vb_l = free & fl_ & (np.abs(xb - np.where(fl_, lbx, 0.0)) <= tol * np.maximum(1.0, np.abs(np.where(fl_, lbx, 0.0)))) & ~vb_u
        ib = np.where(vb_u | vb_l)[0]
        # the fertilisation block first: its variables (flows, the inner model's duals, purchases) enter only its own
        # rows, so the block's multipliers follow from their first-order conditions alone (a square linear system)
        lam_fix = np.zeros(len(g))
        blk_rows, blk_vars = [], []
        for nut, fb in (self.fert or {}).items():
            r0, r1 = fb["rows"]; o, o1 = fb["off"], fb["off_P"] + 1
            Rb, Vb = np.arange(r0, r1), np.arange(o, o1)
            sol_b, *_ = np.linalg.lstsq(J[Rb][:, Vb].T, -grad[Vb], rcond=None)
            lam_fix[Rb] = sol_b
            blk_rows += list(Rb); blk_vars += list(Vb)
        if blk_rows:
            free[np.array(blk_vars)] = False
            keep_act = ~np.isin(act, np.array(blk_rows))
            act, lo_l, hi_l = act[keep_act], lo_l[keep_act], hi_l[keep_act]
        # CAPRI's land rents as given (supply/cal_land_nests.gms, prep_cal.gms: the "assumed land rent" of each
        # activity's land type), not fitted: the land balances' multipliers fixed at the rents (EUR/ha; the upper row
        # takes a positive rent, its mirrored lower row a negative one), the rest of the fit around them
        fixr = self.spec.get("land_rent_rows") or {}
        land_rows = []
        if fixr:
            for gi, (kind, i, jr, rs) in enumerate(self.gmap):
                lab = self.labels[i] if i is not None and i < len(self.labels) else None
                if lab in fixr:
                    r_ = float(fixr[lab])
                    lam_fix[gi] = r_ * rs if kind == "range" else max(r_, 0.0) * rs
                    land_rows.append(gi)
                elif lab is not None and lab.endswith("_lo") and lab[:-3] in fixr and kind == "le":
                    lam_fix[gi] = max(-float(fixr[lab[:-3]]), 0.0) * rs
                    land_rows.append(gi)
            if land_rows:
                keep_act = ~np.isin(act, np.array(land_rows))
                act, lo_l, hi_l = act[keep_act], lo_l[keep_act], hi_l[keep_act]
        self.cal_land_rows = land_rows
        # the permanent-grassland rule's multiplier at CAPRI's assumed dual (supply/prep_cal.gms l. 118-131:
        # p_dualGreening = -|arable rent - grassland rent|, in GRAE's and GRAI's linear terms), not zero
        pg = (self.spec.get("cap_rules") or {}).get("permGras") or {}
        gi_pg = self.cap_rows.get("permGras") if hasattr(self, "cap_rows") else None
        if gi_pg is not None and pg.get("cal_dual") is not None:
            lam_fix[gi_pg] = float(pg["cal_dual"]) * max(float(pg.get("scale", 1.0)), 1e-6)
            land_rows = land_rows + [gi_pg]
            keep_act = ~np.isin(act, np.array([gi_pg]))
            act, lo_l, hi_l = act[keep_act], lo_l[keep_act], hi_l[keep_act]
        # the entitlement row's multiplier at CAPRI's calibration's (K259; policy._entitlement_columns, supply.
        # entitlement_cal_dual "capri"): CAPRI's calibration model holds the row and its PMP constants are the
        # activities' marginals of that solve,
        #     MODEL m_capMod / [the linear equation list] /;                       (supply/supply_model.gms l. 5447-5450;
        #                       sumEntl_ and overShotEntl_ in that list: supply/supply_model_e_list_linear.gms l. 80-81)
        #     SOLVE m_capMod USING NLP MAXIMIZING v_obje;                          (supply/calibrate_supply.gms l. 135)
        # so the multiplier its solve took at the kink (eligible area = limit) is in the eligible crops' linear terms:
        # fixed at it here, the rest of the fit around it (the overshoot's bound takes cut - multiplier)
        mu_e = self.spec.get("entl_cal_dual")
        if mu_e is not None:
            for gi, (kind, i, jr, rs) in enumerate(self.gmap):
                if i is not None and i < len(self.labels) and self.labels[i] == "entitlements" and kind == "le":
                    lam_fix[gi] = max(float(mu_e), 0.0) * rs
                    land_rows = land_rows + [gi]
                    keep_act = ~np.isin(act, np.array([gi]))
                    act, lo_l, hi_l = act[keep_act], lo_l[keep_act], hi_l[keep_act]
        # CAPRI's limit of the ration's fat (SupplementPerc_): the fat share enters its own row only and has no cost, so
        # where it is interior at the base the row's multiplier is its first-order condition's, -grad / J (0 at a base
        # without linseed), as the fertilisation block's above; the slack at its lower bound takes the rest where that
        # has the bound's sign (else it stays in the fit, and its residual shows). Until 24 November 2026 these rows were
        # fitted with the rest: the fit, whose cost the feeds' residuals dominate (they go into CNST), stopped at its
        # tolerance with multipliers of about 1e-4 where 0 is exact (IR01's calibration residual 4.7e-4, KNOWN_ISSUES K198)
        sf_rows, nu_fix = [], {}
        for _a, d_ in sorted((getattr(self, "supp_fat", None) or {}).items()):
            r_, ip, is_ = d_.get("row"), d_["off"], d_["off"] + 1
            if r_ is None or J[r_, ip] == 0:
                continue
            if not (lbx[ip] + tol * max(1.0, abs(lbx[ip])) < xb[ip] < ubx[ip] - tol * max(1.0, abs(ubx[ip]))):
                continue                                            # the share at a bound: fitted with the rest
            lam_fix[r_] = -float(grad[ip]) / float(J[r_, ip])
            free[ip] = False
            sf_rows.append(r_)
            r_s = float(grad[is_]) + float(J[r_, is_]) * lam_fix[r_]
            if xb[is_] <= lbx[is_] + tol * max(1.0, abs(lbx[is_])) and r_s >= 0:
                nu_fix[is_] = -r_s                                  # the slack's lower bound (its multiplier <= 0)
                free[is_] = False
        if sf_rows:
            keep_act = ~np.isin(act, np.array(sf_rows))
            act, lo_l, hi_l = act[keep_act], lo_l[keep_act], hi_l[keep_act]
        # the members' herd variables h_m (supply.cattle_member_terms; problem.py): each enters its own equality row
        # h_m - x_m(columns) = 0, the feeds' terms and the fodder balances; its row's multiplier follows from its
        # first-order condition after the fit (below), so neither takes part in the fit (as a free variable its
        # condition, weight 1 against the feeds' 1e-3, moved the fodders' multipliers off their base values)
        mem_rows = list(getattr(self, "mem_rows", None) or [])
        mem_vars = [int(self.mem_off) + i_ for i_ in range(len(mem_rows))] if mem_rows else []
        if mem_rows:
            free[np.array(mem_vars)] = False
            keep_act = ~np.isin(act, np.array(mem_rows))
            act, lo_l, hi_l = act[keep_act], lo_l[keep_act], hi_l[keep_act]
        # the feed supplements per member (supply.supplements_per_member): the shares and the animals' tied columns out
        # of the fit, the ties' rows too (their multipliers from the columns' first-order conditions, below)
        tie_rows = self._suppm_cal_fix(free) + self._aux_cal_fix(free)
        if tie_rows:
            keep_act = ~np.isin(act, np.array(tie_rows))
            act, lo_l, hi_l = act[keep_act], lo_l[keep_act], hi_l[keep_act]
        grad_fit = grad + J.T @ lam_fix if (blk_rows or land_rows or sf_rows) else grad
        ib = np.array([i for i in ib if free[i]], int)
        # least squares on the free variables: grad + J' lam + nu = 0
        W = np.where(free)[0]
        wgt = np.ones(nX); wgt[n0:n0 + nf] = 1e-3                  # feeds: their residual goes into CNST
        M = np.hstack([J[act][:, W].T, np.eye(nX)[ib][:, W].T]) * wgt[W][:, None]
        rhs = -grad_fit[W] * wgt[W]
        lo = np.concatenate([lo_l, np.where(vb_u[ib], 0.0, -np.inf)])
        hi = np.concatenate([hi_l, np.where(vb_u[ib], np.inf, 0.0)])
        # rows and bounds that no free variable enters (rows on the activities alone: CAP rules, activity bounds)
        # get no multiplier from the fit: zero, as in CAPRI's calibration where only the calibration constraints'
        # duals enter the linear terms
        # (no free variable at all, e.g. a region whose columns are all fixed: nothing to fit)
        keep = (np.abs(M).max(axis=0) > 0) if M.shape[0] else np.zeros(M.shape[1], bool)
        mult = np.zeros(M.shape[1])
        if keep.any():
            Mk = M[:, keep]
            csc = np.maximum(np.abs(Mk).max(axis=0), 1e-12)
            # a small ridge term picks the least-norm multipliers where the fit leaves them undetermined: a row and a
            # bound active on the same variable with opposite signs (grassland_lo, land_GRAS - GRAS <= 0, with
            # land_GRAS at its lower bound) admit any pair (lam, -lam); unregularised the fit returned 6e13 for IE04,
            # and the activity's linear term took it (GRAS 5e10 EUR/ha, an objective gradient of 1e14 that made
            # IPOPT's scaled tolerances meaningless and its solutions depend on the path). The fit's residual is
            # unchanged where the multipliers are determined (CAPRI takes the duals of its calibration solve, unique
            # at the solver's basis)
            nk = Mk.shape[1]
            Ma = np.vstack([Mk / csc, np.sqrt(float(_settings().get("supply.nlp_cal_ridge"))) * np.eye(nk)])
            ra = np.concatenate([rhs, np.zeros(nk)])
            sol = lsq_linear(Ma, ra, bounds=(lo[keep] * csc, hi[keep] * csc),
                             max_iter=int(_settings().get("supply.nlp_cal_lsq_max_iter")))
            mult[keep] = sol.x / csc
        else:
            sol = type("S", (), {"status": 0})()
        lam = lam_fix.copy(); lam[act] = mult[:len(act)]
        self._aux_cal_mult(J, grad, lam)          # the auxiliary variables' rows (aux_vars.py), before the ties
        self._suppm_cal_ties(J, grad, lam)
        for gi_, xi_ in zip(mem_rows, mem_vars):
            # the herd variable's first-order condition: grad + sum_rows J lam = 0, solved for its own row's multiplier
            oth = float(J[:, xi_] @ lam) - float(J[gi_, xi_]) * float(lam[gi_])
            lam[gi_] = -(float(grad[xi_]) + oth) / float(J[gi_, xi_])
        nu = np.zeros(nX); nu[ib] = mult[len(act):]
        for k_, v_ in nu_fix.items():
            nu[k_] = v_
        res = grad + J.T @ lam + nu
        # feeds -> CNST; then the herds' linear terms take their ration's cost change
        dcnst = {}
        dq = np.zeros(n0)
        units = getattr(self, "feed_units", None) or {}
        for k, (a, f, r_, j, s_) in enumerate(self.feeds):
            pairs = units[a][2] if a in units else [(self.act_idx[a], 1.0)]   # the herd's columns (a member's x_m)
            herd = float(sum(v_ * float(xb[c_]) * self.sc[c_] for c_, v_ in pairs))
            if herd <= 1e-9:
                continue
            d = -res[n0 + k] / (herd * s_)
            dcnst[(a, f)] = d
            fk = float(xb[n0 + k]) * s_
            for c_, v_ in pairs:
                res[c_] += self.sc[c_] * v_ * d * fk               # d(obj)/dz_c of herd x f x d
            res[n0 + k] = 0.0
        for j in range(n0):
            rj = res[j]
            at_lb = np.isfinite(lbx[j]) and xb[j] <= lbx[j] + tol * max(1.0, abs(lbx[j]))
            if at_lb and j < len(self.acts) and rj > 0:
                continue                                          # an activity at zero with a positive reduced cost
            dq[j] = -rj / self.sc[j]
        # the options (CAPRI calibrates their cost functions to the base shares): residuals into thresh / the linear
        # cost; an option at zero with a positive reduced cost stays as it is
        dabat = {}
        from capri_mod.supply.equations.ghgmiti import pmpParlin_fertTech_DEP30
        from capri_mod.settings import current as _st_cal
        # the ammonia options: CAPRI's pmpParLin is -costParLin + revenue + Subs0 - (costParSqr + pmpParSqr) IniShare
        # (ammo_tech.gms l. 3128-3138) plus costsavings0, the marginal value of the share at its initial share in CAPRI's
        # ini run (l. 3366-3373), at every initial share: the option's linear term at IniShare is Subs0 + costsavings0,
        # so one at 0 needs a gain of Subs0 over its base value to start. With supply.amm_option_cal "capri" the same
        # with the model's own marginal value in place of costsavings0 (DEP-30's rule; KNOWN_ISSUES K235: within a few %
        # of CAPRI's costsavings0 where measured): th + dabat = Subs0 + V0, V0 = th - r / den, r the residual before the
        # share's bound. "model" is the form until 30 November 2026: the residual at the base, an option at 0 with a
        # positive reduced cost left alone (its linear term max(Subs0, V0))
        amm_capri = str(_st_cal().get("supply.amm_option_cal")) == "capri"
        am = self.abat.get("amm") if getattr(self, "abat", None) else None
        if am:
            for k, t in enumerate(am["techs"]):
                j = am["off"] + k
                at0 = xb[j] <= lbx[j] + 1e-12
                den = float(t["stock"]) * float(t["w"]) * float(xb[self.act_idx[t["act"]]]) * self.sc[self.act_idx[t["act"]]]
                if amm_capri:
                    if den > 0:
                        dabat[("amm", t["act"], t["key"], t["tech"])] = pmpParlin_fertTech_DEP30(
                            float(t["th"]), float(res[j] - nu[j]) / den, True)
                    res[j] = 0.0
                    continue
                if at0 and res[j] >= 0:
                    res[j] = 0.0; continue
                if den > 0:
                    dabat[("amm", t["act"], t["key"], t["tech"])] = -res[j] / den
                    res[j] = 0.0
        # the fertiliser options and the inhibitor on manure (IniShare 0): their linear term beta from the residual at
        # zero (equations/ghgmiti.py pmpParlin_fertTech_DEP30: CAPRI's relSubs0 x costParLin left at the base,
        # KNOWN_ISSUES K196)
        capri_cal = str(_st_cal().get("supply.fert_option_cal")) == "capri"
        fa = self.abat.get("fert") if getattr(self, "abat", None) else None
        if fa:
            for k, t in enumerate(fa["techs"]):
                j = fa["off"] + k
                if capri_cal:
                    # CAPRI's beta with the N saved at the notional price (equations/ghgmiti.py pmpParlin_fertTechNoSD,
                    # pmpParlin_fertTechSD; region_build._fert_techs' beta_out): the option leaves its initial share
                    # where the model's own value of N is above that price, as CAPRI's reference run's do
                    b_ = (fa.get("beta_capri") or {}).get(t[0])
                    if b_ is not None:
                        dabat[("fert", t[0])] = float(b_)
                    res[j] = 0.0
                    continue
                den = getattr(self, "_fert_tech_base", 0.0)
                if getattr(self, "_fert_tech_P", None) and self.fert and "N" in self.fert:
                    fbN = self.fert["N"]
                    den = float(xb[fbN["off_P"]]) * fbN["Pscale"] / 1000.0      # base N purchases, kt
                b_ = pmpParlin_fertTech_DEP30(float(t[2]), res[j] / den, True) if den > 0 else None
                if b_ is not None:
                    dabat[("fert", t[0])] = b_
                res[j] = 0.0
        cc_ = self.abat.get("catc") if getattr(self, "abat", None) else None
        if cc_:
            j = cc_["off"]
            cs_ = self.spec.get("catc") or {}
            if cc_["uaa"] > 0:
                at0 = xb[j] <= 1e-12                                # at zero (an option not used at the base)
                fixed = ubx[j] - lbx[j] <= 1e-12                    # held at the base share (K188, no fill)
                m0_ = float(xb[j])
                r_ref = float(res[j] - nu[j])                       # the residual before the share's bound
                # the option's own form (its cost curve) differs from the calibration's by uaa x ((lin_opt + sqr_opt m0)
                # - (lin + sqr m0)) in this first-order condition (K188: the calibration in CAPRI's reference form, the
                # CATC activity at its input cost, lin = sqr = 0); its calibration term from that residual
                r_opt = r_ref + cc_["uaa"] * (
                    float(cs_.get("lin_opt", cs_.get("lin", 0.0))) + float(cs_.get("sqr_opt", cs_.get("sqr", 0.0))) * m0_
                    - float(cs_.get("lin", 0.0)) - float(cs_.get("sqr", 0.0)) * m0_)
                _cr = (getattr(self, "cres_rows", None) or {}).get("N")
                if cs_.get("ref_form") and _cr is not None and getattr(self, "_catc_ncoef", 0.0):
                    # the option's form has the BioFix N the reference form leaves out: its term in the residue
                    # pool's row (tot - C) / sc at that row's multiplier
                    r_opt += float(lam[_cr[0]]) * (-float(self._catc_ncoef) / float(_cr[1]))
                if cs_.get("capri_cal"):
                    # supply.catc_option_cal "capri" (KNOWN_ISSUES K235): CAPRI's pmpParLin with its ini-run
                    # costsaving0 as the table holds it (cover_crops.gms l. 732-744), no increment
                    dabat[("catc",)] = 0.0
                elif not (at0 and r_opt >= 0):
                    dabat[("catc",)] = -r_opt / cc_["uaa"]
                if "lin_opt" in cs_ and not (at0 and r_ref >= 0):
                    # the reference form's own term: zero where the rule's multiplier takes the input cost (CAPRI's
                    # calibration point, where its catch crops fill the rule, supply/prep_cal.gms l. 68-99); zero too
                    # where the share is held (the Green Deal's catch crops then cost their input cost, as CAPRI's)
                    dabat[("catc_ref",)] = 0.0 if fixed else -r_ref / cc_["uaa"]
            res[j] = 0.0
        # the options on applied manure (the inhibitor on manure "mni", fertiliser timing on manure "mto"): the same rule
        # per option, on the manure N pool at the calibration point
        for k_ in ("mni", "mto"):
            ma = self.abat.get(k_) if getattr(self, "abat", None) else None
            if not ma:
                continue
            j = ma["off"]
            den = getattr(self, "_mni_base", 0.0)
            if capri_cal and ma.get("beta_capri") is not None:
                b_ = float(ma["beta_capri"])        # CAPRI's beta (pmpParlin_fertTechNoSD with NMAN, p_manureShadVal)
            else:
                b_ = pmpParlin_fertTech_DEP30(float(ma["S0"]), res[j] / den, True) if den and den > 0 else None
            if b_ is not None:
                dabat[(k_,)] = b_
            res[j] = 0.0
        # the tillage options: CAPRI's first-order condition at the initial share, costParLin - costsaving0 - Subs0 +
        # pmpParLin + pmpParSqr m0 = 0 (envind/tillage.gms l. 834-842), with the model's own marginal value of the
        # share in place of CAPRI's costsaving0 (DEP-30's rule): the residual per ha of tillage area left at Subs0
        tl_ = self.abat.get("till") if getattr(self, "abat", None) else None
        # (supply.till_option_cal "capri": CAPRI's pmpParLin with its ini-run costsaving0, as the table holds it, no
        # increment; K235; where the table has no ini-run record, the base year's table of K253, the rule)
        till_capri = str(_st_cal().get("supply.till_option_cal")) == "capri"
        if tl_:
            for k, t in enumerate(tl_["techs"]):
                j = tl_["off"] + k
                den = float(tl_["area0"])
                if den > 0 and (not till_capri or t.get("cs0") is None):
                    dabat[("till", t["name"])] = pmpParlin_fertTech_DEP30(float(t.get("subs0", 0.0)), res[j] / den, True)
                res[j] = 0.0
        # the buffer strips: CAPRI's first-order condition at the initial share, costParLin - costsaving0 - Subs0 +
        # pmpParLin + pmpParSqr m0 = 0 (envind/bufferStrips.gms l. 2327-2356), with the model's own marginal value of
        # the share in place of CAPRI's costsaving0 (DEP-30's rule, as the tillage options; CAPRI's jul15 ini run has
        # no buffer strips in its model): the residual per ha of UAA left at Subs0
        # (supply.buff_biod_option_cal "capri": CAPRI's pmpParLin as the tables hold it, with CAPRI's ini-run costsaving0,
        # which is 0 for both: EPS for the strips, the features fixed at 0 in the jul15 ini run; no increment; K235)
        bb_model = str(_st_cal().get("supply.buff_biod_option_cal")) == "model"
        if _bf:
            for k, t in enumerate(_bf["techs"]):
                j = _bf["off"] + k
                den = float(_bf["uaa"])
                if den > 0 and bb_model:
                    dabat[("buff", t["tech"], t["targ"])] = pmpParlin_fertTech_DEP30(float(t.get("subs0", 0.0)),
                                                                                    res[j] / den, True)
                res[j] = 0.0
        # the landscape features: CAPRI's first-order condition at the initial share (envind/landscape.gms l. 540-567),
        # with the model's own marginal value of the share in place of costsaving0 (DEP-30's rule; CAPRI's jul15 ini run
        # holds the features fixed at 0): the residual per ha of UAA left at Subs0
        if _bd:
            for k, t in enumerate(_bd["techs"]):
                j = _bd["off"] + k
                den = float(_bd["uaa"])
                if den > 0 and bb_model:
                    dabat[("biod", t["tech"])] = pmpParlin_fertTech_DEP30(float(t.get("subs0", 0.0)), res[j] / den, True)
                res[j] = 0.0
        # rotational grazing and biochar (grassMiti.gms l. 223-229, biochar.gms l. 225-231): the first-order condition
        # at the initial share per ha of the option's area, left at Subs0 (DEP-30's rule)
        for _k in ("graz", "biochar"):
            _o = (getattr(self, "abat", None) or {}).get(_k)
            if _o:
                j = _o["off"]
                if float(_o["area0"]) > 0:
                    dabat[(_k,)] = pmpParlin_fertTech_DEP30(float(_o["subs0"]), res[j] / float(_o["area0"]), True)
                res[j] = 0.0
        # the urea substitution: CAPRI's calibration has no saving of N in it (ammo_tech.gms l. 3100-3107, no
        # costsavings0 for it, l. 3366-3379), so its linear term Subs0 is kept. With supply.fert_option_cal = "capri"
        # that is all (CAPRI's form: the option leaves zero at the base where the model's own value of the N it keeps
        # is above Subs0, as CAPRI's own reference run moves it); with "model" the term is raised where the model's own
        # value would move the base off zero (an option at zero with a positive reduced cost stays as it is; DEP-30)
        ur_ = self.abat.get("urea") if getattr(self, "abat", None) else None
        if ur_:
            j = ur_["off"]
            den = 0.0
            if self.fert and "N" in self.fert:
                fbN = self.fert["N"]
                den = float(xb[fbN["off_P"]]) * fbN["Pscale"] / 1000.0          # base N purchases, kt
            b_ = pmpParlin_fertTech_DEP30(float(ur_["subs0"]), res[j] / den, False) if den > 0 and not capri_cal \
                else None
            if b_ is not None:
                dabat[("urea",)] = b_
            res[j] = 0.0
        # the legume share: CAPRI's linear term is Subs0 plus p_fertCostGains, the value of the N need it removes at the
        # member state's mineral N price (envind/leg_share.gms l. 53-73; abatement._legsh_spec "fcg"), so its
        # first-order condition at zero is Subs0 at that notional value. With supply.fert_option_cal = "capri" the
        # model adds p_fertCostGains as CAPRI does; with "model" it leaves Subs0 at zero with its own value of the N need
        # and fixation (DEP-30's rule): the residual per ha of OFAR
        lg_ = self.abat.get("legsh") if getattr(self, "abat", None) else None
        if lg_:
            j = lg_["off"]
            den = float(lg_["x0"])
            if capri_cal:
                if lg_.get("fcg") is None:
                    raise KeyError("the legume share's p_fertCostGains (legsh_option.csv fert_cost_gains) is missing")
                dabat[("legsh",)] = float(lg_["fcg"])
            elif den > 0:
                dabat[("legsh",)] = pmpParlin_fertTech_DEP30(float(lg_["subs0"]), res[j] / den, True)
            res[j] = 0.0
        # the animal options per member: beta per share, CAPRI's pmpParlin with its ini-run costsaving0 (supply.
        # animal_option_cal "capri") or the model's own marginal value ("model", DEP-30's rule; regional_nlp/
        # supplement_members.py _suppm_cal_terms)
        self._suppm_cal_terms(res, xb, dabat)
        # the pesticide applications' first-order conditions at the base (scaled variables): a check of the pesticide
        # calibration's margin against this model's, reported apart (CAPRI's check_cal.gms: v_yldPestFac = 1)
        pest_res = None
        if _pp and _pp["n"]:
            o_ = _pp["off"]
            pest_res = res[o_:o_ + _pp["n"]].copy()
            res[o_:o_ + _pp["n"] + _pp.get("n_lin", 0)] = 0.0
        rest = np.abs(res[n0 + nf:]).max() if nX > n0 + nf else 0.0
        self.cal_point = xb
        return {"ok": True, "dq": dq, "dcnst": dcnst, "dabat": dabat, "residual": float(rest), "lam": lam,
                "n_active": int(len(act)), "lsq_status": int(sol.status), "pest_residual": pest_res}
