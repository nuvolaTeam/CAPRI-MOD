r"""CAPRI's animal options per CAPRI cattle activity in the regional NLP (register DEP-53; DEP-9's gap G2): the feed
supplements linseed, nitrate and 3-NOP (envind/line_nitr.gms; supply.supplements_per_member), the low-protein
feeding lowNFeed (envind/low_n_feed.gms; supply.lownfeed_per_member) and the breeding for feed efficiency genet_eff
(envind/breeding.gms; supply.genetics_per_member) as CAPRI's v_Miti per MAACT, one share per member of the model
animal (DCOL and DCOH of DCOW, BULL and BULH of BULF, HEIL, HEIH and HEIR of HFRS, the calves of CALV; genet_eff not on
the dairy cows nor HEIR, breeding.gms l. 53-57), each on the member's own herd, requirements, cost and (linseed)
ration fat limit.

The form (plans/dep53/DEP53_OPTIONS_PER_MEMBER_PLAN_2026-11-30.md section 7 in the knowledge base):
- the share variables s_{m,o}, 0 <= s <= MaxShare_m (CAPRI's v_Miti.lo, .up per MAACT), IniShare 0;
- the model animal's option column (its heads adopting, supply/livestock.py _genetics_columns) tied to the members'
  heads adopting, z_{a,o} = sum_m w_m s_{m,o} h_m (genet_heads_members; w_m 1 for the supplements, the members' manure
  N effect over the animal's for the low-N feed and genet_eff, whose columns are read by their manure N effect: supply/
  supplement_members.py), so that every reader of the column (the accounts, the income, the results) stays valid; the
  column's own cost terms (its PMP linear and quadratic terms) and its
  requirement terms on the members' rows are taken out, its upper bound z <= MaxShare_a X dropped (the members' bounds
  in its place);
- GHG_Mit_Cost_ per member: h_m [(c_m + beta_m) s + 0.5 gamma_m s^2] (equations/supply_model/mitigation.py
  GHG_Mit_Cost_herd, the cost per head adopting c_m CAPRI's costParLin x DRMA x days / 1000 x ShrOfDM of the activity);
- REQSE_ per member: the supplement's nutrients, the low-N feed's and genet_eff's relative changes of the requirement
  on the member's own row (equations/supply_model/feeding.py REQSE_supplements);
- GWPCH4ENT_ per member: the member's own factor (gwp_rows.CH4ENT_rows with unit_opts);
- SupplementPerc_ per member (feeding.py SupplementPerc_member) with its slack's penalty (mitigation.py
  GHG_Mit_Cost_supplementSlack, CAPRI's sqr(v_Miti) x v_actLevl);
- the calibration (regional_nlp/calibration.py): beta_m, CAPRI's pmpParlin (line_nitr.gms l. 437-443, low_n_feed.gms
  l. 275-281, breeding.gms l. 460-466) with CAPRI's ini-run costsaving0 (supply.animal_option_cal "capri", the default
  since 2 December 2026), or with the model's own marginal value in its place ("model", DEP-30's rule).
"""
from __future__ import annotations

import numpy as np


def genet_heads_members(z, v_Miti, v_actLevl, inv_X0, w=None):
    r"""The model animal's option column as its members' heads adopting: (z - sum_m w_m v_m h_m) / X0 = 0, with z the
    column (1000 heads adopting the option, supply/livestock.py _genetics_columns), v_m the member's share (CAPRI's
    v_Miti per MAACT), h_m the member's herd (CAPRI's v_actLevl per MAACT; the regional NLP's member herd variable), w_m
    the member's weight (1 by default: heads; the low-N feed's members' manure N effect over the animal's, so that the
    column's manure rows carry the members' effects, supply/supplement_members.py) and X0 the animal's base herd (at
    least 1e-3), the row's scale.

    CAPRI has no such row: its option variable is v_Miti per MAACT, and its heads adopting v_Miti x v_actLevl enter
    each equation per MAACT. Departures from CAPRI: none in the result; the row keeps the model animal's column, which
    the accounts, the income and the results read, equal to CAPRI's sum over the animal's activities (for the low-N
    feed its manure N effect, the sum of the members')."""
    w = [1.0] * len(v_Miti) if w is None else w
    return (z - sum(w_ * v * h for w_, v, h in zip(w, v_Miti, v_actLevl))) * inv_X0


class NLPSupplementMembersBlock:
    """CapriRegionalNLP's feed supplements per member (supply.supplements_per_member)."""

    def _suppm_init(self, spec):
        """Before the rows: the members' share variables as symbols, self.suppm = {"vars": [{"a", "o", "m", "u", "col",
        and the member's data (supply/supplement_members.py supp_members_spec)}], "s": the shares, "cols": {animal: its
        supplement columns}, "off": the shares' place in X (set by _suppm_block), "ties": [(row in g, column, [share
        indices])], "fat": [the members' fat rows]}, or None (no spec["supp_members"], no member herds)."""
        import casadi as ca
        self.suppm = None
        sm = spec.get("supp_members") or {}
        mh = getattr(self, "mem_h", None) or {}
        if not sm or not mh:
            return
        vars_ = []
        for a in sorted(sm):
            for ent in sorted(sm[a], key=lambda e: e["option"]):
                for m in sorted(ent["members"]):
                    e = ent["members"][m]
                    if e["unit"] in mh:
                        vars_.append(dict(e, a=a, o=ent["option"], m=m, u=e["unit"], col=int(ent["col"]),
                                          ghg=float(ent.get("ghg", 0.0) or 0.0)))
        if not vars_:
            return
        cols = {}
        for v in vars_:
            cols.setdefault(v["a"], set()).add(v["col"])
        self.suppm = {"vars": vars_, "s": ca.SX.sym("suppm", len(vars_)), "cols": cols, "off": None, "ties": [],
                      "fat": []}

    def suppm_drop_labels(self):
        """The upper rows of the animals' supplement columns (z <= MaxShare_a X, livestock.py genet_z_*_hi): the members'
        bounds take their place."""
        sm = getattr(self, "suppm", None)
        return {f"genet_z_{v['a']}_{v['o']}_hi" for v in sm["vars"]} if sm else set()

    def suppm_columns_ghg(self):
        """{column: its emission tax part per head adopting (EUR; abatement._ghg_cost("genet"), the per-unit
        coefficients' items the GWP rows do not carry)} of the animals' supplement columns tied to the members' shares."""
        sm = getattr(self, "suppm", None)
        return {int(v["col"]): float(v["ghg"]) for v in sm["vars"]} if sm else {}

    def suppm_manure_tied_cols(self):
        """The animals' option columns tied to the members' manure N (the low-N feed and genet_eff, supply/
        supplement_members.py MANURE_TIED): their effect is in the members' sub-activities' manure heads
        (amm_members.py), so gwp_rows.N2OMAN_rows leaves them out of those sub-activities' share of the animal's other
        option columns."""
        from capri_mod.supply.supplement_members import MANURE_TIED
        sm = getattr(self, "suppm", None)
        return {int(v["col"]) for v in sm["vars"] if v["o"] in MANURE_TIED} if sm else set()

    def suppm_unit_opts(self):
        """{feeding unit: [(share, CH4ENT's relative change, option, column)]} for gwp_rows.CH4ENT_rows, or None."""
        sm = getattr(self, "suppm", None)
        if not sm:
            return None
        out = {}
        for k, v in enumerate(sm["vars"]):
            if float(v["ch4"]) != 0.0:                 # (the low-N feed: no enteric CH4 effect)
                out.setdefault(v["u"], []).append((sm["s"][k], float(v["ch4"]), v["o"], v["col"]))
        return out

    def suppm_req(self, unit, nut, sup):
        """REQSE_'s row of a member's nutrient with the member's supplement terms (REQSE_supplements), sup unchanged
        where the member has none."""
        from capri_mod.supply.equations.supply_model.feeding import REQSE_supplements
        sm = getattr(self, "suppm", None)
        if not sm:
            return sup
        ts = [(float(v["d"].get(nut, 0.0)), sm["s"][k]) for k, v in enumerate(sm["vars"])
              if v["u"] == unit and float(v["d"].get(nut, 0.0)) != 0.0]
        if not ts:
            return sup
        return REQSE_supplements(sup, [self._pv(d) for d, _ in ts], [s_ for _, s_ in ts])

    def _suppm_block(self, spec, X, y, obj, g_rows, lbg, ubg, lbx, ubx):
        """The shares appended to X (bounds 0, MaxShare), their cost (GHG_Mit_Cost_herd on the member's herd variable,
        with the calibration's beta, spec["dabat"][("suppm", animal, option, member)]) and the ties of the animals'
        columns (genet_heads_members)."""
        import casadi as ca
        from capri_mod.supply.equations.supply_model.mitigation import GHG_Mit_Cost_herd
        sm = getattr(self, "suppm", None)
        if not sm:
            return X, obj
        hx = self._hx_mem
        da = spec.get("dabat") or {}
        s = sm["s"]
        sm["off"] = int(X.shape[0])
        X = ca.vertcat(X, s)
        for k, v in enumerate(sm["vars"]):
            lbx.append(0.0); ubx.append(float(v["m1"]))
            beta = float(da.get(("suppm", v["a"], v["o"], v["m"]), 0.0))
            obj = obj + GHG_Mit_Cost_herd(1.0, hx[v["u"]], self._pv(float(v["c"]) + beta),
                                          self._pv(0.5 * float(v["gamma"])), s[k])
        grp = {}
        for k, v in enumerate(sm["vars"]):
            grp.setdefault((v["a"], v["o"], v["col"]), []).append(k)
        for (a, _o, col), ks in sorted(grp.items()):
            X0 = max(float(self.xb[self.act_idx[a]]), 1e-3)
            sm["ties"].append((len(g_rows), col, ks))
            g_rows.append(genet_heads_members(y[col], [s[k] for k in ks], [hx[sm["vars"][k]["u"]] for k in ks],
                                              self._pv(1.0 / X0),
                                              [self._pv(float(sm["vars"][k].get("w", 1.0))) for k in ks]))
            lbg.append(0.0); ubg.append(0.0)
        return X, obj

    def _suppm_fat_block(self, spec, X, obj, g_rows, lbg, ubg, lbx, ubx):
        """SupplementPerc_ per member with linseed (SupplementPerc_member, its percentage and slack, the slack's penalty
        GHG_Mit_Cost_supplementSlack on s^2 h_m), recorded in self.supp_fat under the feeding unit ("animal|member")
        with the share's place in X (s_idx)."""
        import casadi as ca
        from capri_mod.supply.equations.supply_model.feeding import SupplementPerc_member
        from capri_mod.supply.equations.supply_model.mitigation import GHG_Mit_Cost_supplementSlack
        sm = getattr(self, "suppm", None)
        sf = spec.get("supp_fat") or {}
        if not sm or not sf:
            return X, obj
        hx = self._hx_mem
        new = []
        nx0 = int(X.shape[0])
        for k, v in enumerate(sm["vars"]):
            D = float(v.get("D", 0.0) or 0.0)
            if v["o"] != "LINE_Tot" or v["a"] not in sf or not D > 0:
                continue
            fat_ = sf[v["a"]].get("fat") or {}
            r_u = self.feed_units[v["u"]][1]
            ks = [kk for kk, fe in enumerate(self.feeds) if fe[0] == v["u"]]
            fixed = ~np.asarray(r_u.flex, bool)
            fat_fix = float(sum(float(r_u.x0[j]) * float(fat_.get(f, 0.0)) for j, f in enumerate(r_u.feeds) if fixed[j]))
            cf = [float(fat_.get(self.feeds[kk][1], 0.0)) for kk in ks]
            fat_h = (ca.dot(self._pv(cf), self._fhv[ks]) if len(ks) > 1
                     else (self._pv(cf[0]) * self._fhv[ks[0]] if ks else 0)) + self._pv(fat_fix)
            sh = float(v["shr"])
            ps = ca.SX.sym("suppFat_" + v["u"].replace("|", "_"), 2)      # v_supplementPerc, v_supplementSlack
            row_ = len(g_rows)
            g_rows.append(SupplementPerc_member(fat_h, self._pv(1.0 / D), self._pv(sh), sm["s"][k], ps[0], ps[1]))
            lbg.append(0.0); ubg.append(0.0)
            obj = obj + GHG_Mit_Cost_supplementSlack(sm["s"][k] * sm["s"][k] * hx[v["u"]], self._pv(D), ps[1])
            o = nx0 + 2 * len(new)
            new.append(ps)
            lbx += [0.0, 0.0]; ubx += [0.05, np.inf]
            self.supp_fat[v["u"]] = {"off": o, "D": D, "shr": sh, "ks": ks, "cf": cf, "fat_fix": fat_fix, "row": row_,
                                     "s_idx": int(sm["off"]) + k}
            sm["fat"].append(v["u"])
        if new:
            X = ca.vertcat(X, *new)
        return X, obj

    def suppm_fat_animals(self):
        """The animals whose ration fat limit is per member (linseed per member): their per-animal row is not built."""
        sm = getattr(self, "suppm", None)
        return {v["a"] for v in sm["vars"] if v["o"] == "LINE_Tot"} if sm else set()

    def suppm_outputs(self, x):
        """{(animal, option, member): {"share": CAPRI's v_Miti, "heads": the heads adopting (the share x the member's
        herd, 1000 heads), "herd": the member's herd (1000 heads), "ch4": the member's relative change of enteric CH4,
        "c": its cost per head adopting (EUR; a supplement's costParLin x DRMA x days / 1000 x ShrOfDM, the low-N feed's
        feed cost x its factor, genet_eff's max(floor, 0.05 x feed cost x ghgTechFEff)), "mrel": its manure N per head
        over the animal's (1 for the supplements)}} at x, or None."""
        sm = getattr(self, "suppm", None)
        if not sm or sm["off"] is None:
            return None
        o = int(sm["off"])
        out = {}
        for k, v in enumerate(sm["vars"]):
            i_, s_h = self.mem_h[v["u"]]
            s_ = float(x[o + k])
            h_ = float(x[int(self.mem_off) + i_]) * float(s_h)
            out[(v["a"], v["o"], v["m"])] = {"share": s_, "heads": s_ * h_, "herd": h_, "ch4": float(v["ch4"]),
                                             "c": float(v["c"]), "mrel": float(v.get("mrel", 1.0))}
        return out

    # ---------------- the calibration (regional_nlp/calibration.py) ----------------
    def _suppm_cal_fix(self, free):
        """Before the fit: the shares and the tied columns out of the fit (their residuals are the calibration's terms
        and the ties' multipliers), the ties' rows returned (taken out of the fitted rows)."""
        sm = getattr(self, "suppm", None)
        if not sm or sm["off"] is None:
            return []
        o = int(sm["off"])
        free[o:o + len(sm["vars"])] = False
        for _r, col, _ks in sm["ties"]:
            free[int(col)] = False
        return [r_ for r_, _c, _k in sm["ties"]]

    def _suppm_cal_ties(self, J, grad, lam):
        """After the fit: each tie's multiplier from its column's first-order condition (the column has no other cost
        than its emission tax part and no bound active above 0), grad + J' lam = 0 solved for the tie's row."""
        sm = getattr(self, "suppm", None)
        if not sm or sm["off"] is None:
            return
        for r_, col, _ks in sm["ties"]:
            j = int(col)
            oth = float(J[:, j] @ lam) - float(J[r_, j]) * float(lam[r_])
            lam[r_] = -(float(grad[j]) + oth) / float(J[r_, j])

    def _suppm_cal_terms(self, res, xb, dabat):
        """The shares' linear terms beta (CAPRI's pmpParlin, envind/line_nitr.gms l. 437-443, low_n_feed.gms l. 275-281,
        breeding.gms l. 460-466, IniShare 0: costsaving0 - costParLin + relSubs0 costParLin), dabat[("suppm", animal,
        option, member)]. supply.animal_option_cal "capri" (the default since 2 December 2026, the project lead's OK;
        register DEP-30): CAPRI's own costsaving0, its ini-run marginal value of the share per model head of the member
        (the member tables' costsaving0, equations/ghgmiti.py pmpParlin_animal_capri); a member without CAPRI's record
        keeps the rule below. "model" (DEP-30's rule): the model's own marginal value in place of costsaving0
        (equations/ghgmiti.py pmpParlin_fertTech_DEP30): beta = relSubs0 c - res / h0, res the share's first-order
        residual at 0 (kEUR per unit of the share) and h0 the member's base herd (1000 heads), so that the first-order
        condition at 0 is relSubs0 c per head."""
        from capri_mod.settings import current as _settings_now
        from capri_mod.supply.equations.ghgmiti import pmpParlin_animal_capri, pmpParlin_fertTech_DEP30
        sm = getattr(self, "suppm", None)
        if not sm or sm["off"] is None:
            return
        capri = str(_settings_now().get("supply.animal_option_cal")) == "capri"
        o = int(sm["off"])
        for k, v in enumerate(sm["vars"]):
            j = o + k
            i_, s_h = self.mem_h[v["u"]]
            h0 = float(xb[int(self.mem_off) + i_]) * float(s_h)
            if capri and v.get("cs0") is not None:
                dabat[("suppm", v["a"], v["o"], v["m"])] = pmpParlin_animal_capri(
                    float(v["cs0"]), float(v["c"]), float(v["r0"]))
            elif h0 > 1e-9:
                dabat[("suppm", v["a"], v["o"], v["m"])] = pmpParlin_fertTech_DEP30(
                    float(v["r0"]) * float(v["c"]), float(res[j]) / h0, True)
            res[j] = 0.0
