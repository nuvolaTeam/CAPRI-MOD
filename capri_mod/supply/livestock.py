"""Animals in the regional model: the young-animal coefficients, columns and markets' response, the intensity and member splits of cattle, dairy and grassland (CAPRI's split activities), genetics, the fodder rows, the cake index and protein feed cost, the animals' cost per head.

RegionalSupplyModel's methods, moved unchanged from capri_mod/supply/supply_module.py (the refactor's split into block mixins,
docs/dev/ARCHITECTURE_REFACTOR.md); the module-level names they use are supply_module's, given to
this module once supply_module is loaded (capri_mod.utils.mixins.inject_names); the annotations are not evaluated
(they name supply_module's types).
"""
from __future__ import annotations

from capri_mod.projection.equations.breeding import p_ghgMiti_pmpParsqr_genet


def _rel(di, k) -> float:
    """A split table's term (a row of dairy_intensity or cattle_intensity), 0 where the column is absent or NaN."""
    v = di.get(k) if di is not None else None
    try:
        v = float(v)
    except (TypeError, ValueError):
        return 0.0
    return v if v == v else 0.0


class LivestockBlock:
    def _young_animal_coefs(self) -> dict:
        """{good: {"produce": {act: per head}, "use": {act: per head}, "value_eur_head": v}} for this
        region (capri_data/2017/supply/young_animals_2017.csv, tools/build/build_young_animals.py)."""
        rec = young_animal_table().get(self.data.region_id, {})
        fac = getattr(self.data, "young_value_factor", None) or {}
        if not fac:
            return rec
        return {g: {**r, "value_eur_head": float(r.get("value_eur_head", 0.0) or 0.0) * float(fac.get(g, 1.0))}
                for g, r in rec.items()}

    def young_animal_columns(self, cols, goods=None):
        """(goods, n, v): the net young-animal production per unit of each column of the regional QP (n, columns x
        goods: produce - use of the activities; for the cattle splits' columns z, (produce x dprod, with the member
        splits) - use x duse (dyoung for the pooled goods); for the dairy split's, DCOW's produce x dprod - use x duse
        of dairy_intensity), and the value per head v (EUR, with the market year's value
        factor) - exactly as the young-animal prices enter the objective (_apply_young_animal_prices, _cattle_columns)
        and the balances (CAPRIModel._young_animal_balance)."""
        coefs = self._young_animal_coefs()
        goods = sorted(coefs) if goods is None else list(goods)
        ct = getattr(self.data, "cattle_intensity", None) or {}
        dti = getattr(self.data, "dairy_intensity", None)
        ms = bool(getattr(type(self), "use_cattle_member_splits", False))
        n = np.zeros((len(cols), len(goods))); v = np.zeros(len(goods))
        idx = {c_: j for j, c_ in enumerate(cols)}
        for gi, g in enumerate(goods):
            rec = coefs.get(g) or {}
            v[gi] = float(rec.get("value_eur_head", 0.0) or 0.0)
            pr, us = rec.get("produce", {}) or {}, rec.get("use", {}) or {}
            for a in set(pr) | set(us):
                if a in idx:
                    n[idx[a], gi] += float(pr.get(a, 0.0) or 0.0) - float(us.get(a, 0.0) or 0.0)
            for j, lab in enumerate(cols):
                if str(lab) == "dairy_z" and dti is not None:
                    # the dairy split (DEP-9's gap G5b): the calves and the replacement cows per cow, DCOL - DCOH
                    n[j, gi] += (float(pr.get("DCOW", 0.0) or 0.0) * _rel(dti, f"dprod_{g}_rel")
                                 - float(us.get("DCOW", 0.0) or 0.0) * _rel(dti, f"duse_{g}_rel"))
                    continue
                if not str(lab).startswith("cattle_z_"):
                    continue
                key = str(lab)[len("cattle_z_"):]
                di = ct.get(key)
                if di is None:
                    continue
                a_ = key.split(":")[0]
                cu = float(us.get(a_, 0.0) or 0.0)
                if cu:
                    du = di.get(f"duse_{g}_rel") if ms else None
                    du = float(di["dyoung_rel"]) if du is None or du != du else float(du)
                    n[j, gi] -= cu * du
                cp = float(pr.get(a_, 0.0) or 0.0) if ms else 0.0
                dp = di.get(f"dprod_{g}_rel")
                if cp and dp is not None and dp == dp:
                    n[j, gi] += cp * float(dp)
        return goods, n, v

    def _yani_response(self, nlp, res, cols):
        """{"goods", "dnet"}: dnet[g', g] = the change of the region's net young-animal balance of g' (1000 head) per
        unit change of the price ratio of g, from the solved NLP's sensitivity (CapriRegionalNLP.response) - the
        Jacobian of the young-animal markets' price update, constraints included."""
        goods, n, v = self.young_animal_columns(cols[:nlp.n0])
        if not len(goods) or not np.any(n):
            return None
        dy = nlp.response(res, -n * v[None, :])
        return {"goods": goods, "dnet": n.T @ dy}

    def _apply_young_animal_prices(self):
        ratio = getattr(self.seen, "yani_price_ratio", None) or {}
        if not ratio:
            return
        for g, rec in self._young_animal_coefs().items():
            r_ = float(ratio.get(g, 1.0))
            if r_ == 1.0:
                continue
            v = float(rec.get("value_eur_head", 0.0) or 0.0)
            for a in set(rec.get("produce", {})) | set(rec.get("use", {})):
                if a in self.net_revenues.index:
                    n = float(rec.get("produce", {}).get(a, 0.0)) - float(rec.get("use", {}).get(a, 0.0))
                    self.net_revenues[a] = float(self.net_revenues[a]) + (r_ - 1.0) * v * n
                    # the young animals sold (OTHER_O) or bought (YOUNG) at their price's change (income I2)
                    if n > 0:
                        self._nr_item(a, "O", "OTHER_O", (r_ - 1.0) * v * n)
                    else:
                        self._nr_item(a, "I", "YOUNG", -(r_ - 1.0) * v * n)

    def _split_manure_factors(self, n_cols, acts, nut="N", keys=False):
        """[(column, animal, manure per head of the column / the animal's)] of the animal split and option columns for
        nutrient `nut` (N, P2O5 or K2O; CAPRI's MANN, MANP, MANK): the dairy intensity split (dairy_intensity
        dmann_rel / dmanp_rel / dmank_rel), the cattle splits (cattle_intensity[key], the same) and, for N only, the
        genetics options (genetics_effects[(animal, option)] d_mann_rel: CAPRI's breeding.gms changes MANN only).
        Until 9 November 2026 the split columns moved manure N only. keys: each entry also with the column's key in
        ghg_tax's coefficients ("dairy", None), ("cattle", split key), ("genet", (animal, option))."""
        rc = {"N": "dmann_rel", "P": "dmanp_rel", "K": "dmank_rel"}[nut]
        out = []
        j = getattr(self.ev, "dairy_col", None)
        di = getattr(self.data, "dairy_intensity", None)
        if j is not None and int(j) < n_cols and di is not None and "DCOW" in acts and rc in di.index:
            out.append((int(j), "DCOW", float(di[rc]), ("dairy", None)))
        tab = getattr(self.data, "cattle_intensity", None) or {}
        for key, j in (getattr(self.ev, "cattle_cols", None) or {}).items():
            a = key.split(":")[0]
            if int(j) < n_cols and a in acts and key in tab and rc in tab[key].index:
                out.append((int(j), a, float(tab[key][rc]), ("cattle", key)))
        if nut == "N":
            gen = getattr(self.data, "genetics_effects", None) or {}
            for (a, opt), j in (getattr(self.ev, "genet_cols", None) or {}).items():
                if int(j) < n_cols and a in acts and (a, opt) in gen:
                    out.append((int(j), a, float(gen[(a, opt)]["d_mann_rel"]), ("genet", (a, opt))))
        return out if keys else [e[:3] for e in out]

    @classmethod
    def _cake_index(cls):
        """(weights, base prices) of the protein-feed cake index: the EU's base-period feed use of each cake (CAPRI's
        FAO_agg FEDM, eu_cake_feed_bas.csv, tools/build/build_eu_cake_feed.py) and its world price."""
        def load(inp):
            fe_ = inp.csv("eu_cake_feed_bas.csv", "market").set_index("product")["feed_kt"]
            wp = inp.csv("world_prices.csv", "market").set_index("commodity")["price"]
            w, p = {}, {}
            for c in ("SOYC", "RAPC", "SUNC"):
                fe = float(fe_.get(c, 0.0))
                if fe > 0 and c in wp.index:
                    w[c], p[c] = fe, float(wp[c])
            return (w, p)
        return _inputs.current().cached("cake_index", load)

    def _protein_feed_cost_change(self, q, price_shock) -> float:
        """Cost change of q tonnes of protein-rich feed under the cake prices."""
        w, p = self._cake_index()
        ws = sum(w.values())
        if q <= 0 or ws <= 0:
            return 0.0
        return q * sum((w[c] / ws) * p[c] * float(price_shock.get(c, 0.0)) for c in w)

    def _animal_cost_per_head(self, act: str) -> float:
        """The model's input cost per head of an animal activity, as _compute_net_revenues uses it: CAPRI's
        LEVL x TOIN per model head (livestock_cost_coef) where that is on, else the per-head TOIN."""
        _cc = getattr(self.data, "livestock_cost_coef", None)
        if _cc is not None and act in _cc.index \
                and pd.notna(_cc[act]) and float(_cc[act]) > 0:
            return float(_cc[act])
        v = float(self.data.variable_costs.get(act, 0.0))
        return v if np.isfinite(v) else 0.0          # an activity the region does not have (level fixed at 0)

    def _dairy_intensity_column(self, Qa, ca, Aa, ba, start, labels, n):
        """CAPRI's two-intensity cattle activities: dairy cows (DCOL/DCOH, the port of CAPRI's two dairy activities), then fattening
        bulls (BULL/BULH) and heifers (HEIL/HEIH) (the port of CAPRI's bull and heifer splits)."""
        self.ev.split_lin = {}
        Qa, ca, Aa, ba, start = self._dairy_column_only(Qa, ca, Aa, ba, start, labels, n)
        Qa, ca, Aa, ba, start = self._cattle_columns(Qa, ca, Aa, ba, start, labels, n)
        return self._genetics_columns(Qa, ca, Aa, ba, start, labels, n)

    def _split_pending(self) -> bool:
        return (getattr(self.par, "dairy_pending", None) is not None or bool(getattr(self.par, "cattle_pending", None))
                or bool(getattr(self.par, "genet_pending", None)))

    def _split_record(self, y) -> None:
        """z of the dairy, bull and heifer splits from a solution vector."""
        _dc = getattr(self.ev, "dairy_col", None)
        self.res.last_dairy_z = float(y[_dc]) if _dc is not None and _dc < len(y) else 0.0
        self.res.last_cattle_z = {a: float(y[c]) for a, c in (getattr(self.ev, "cattle_cols", None) or {}).items() if c < len(y)}
        self.res.last_genet_z = {k: max(0.0, float(y[c])) for k, c in (getattr(self.ev, "genet_cols", None) or {}).items() if c < len(y)}

    def _split_inpo_change(self, a: str, di) -> float:
        """The Green Deal's change of the other inputs on a split column (EUR per head moved, 1000 EUR per 1000 heads):
        CAPRI changes every activity's INPO coefficient by one regional percentage (pol_input/greendeal/
        conventional_io.gms; capmod/define_inputs.gms l. 70-73)

            p_inputCoeff(RU,MPACT,"INPO") x (1 + DATA(RU,"GROF","INPO","percentageChange"))

        so the members a split moves heads between change by their own INPO: the animal's change per head
        (policy.py, ev.greendeal_animal_inpo) x dinpo_rel, the members' INPO difference over the animal's average
        (dairy_intensity.csv, cattle_intensity.csv; KNOWN_ISSUES K189's per-head terms). 0 outside the Green Deal."""
        d = (getattr(self.ev, "greendeal_animal_inpo", None) or {}).get(a, 0.0)
        if not d:
            return 0.0
        rel = di.get("dinpo_rel", 0.0) if hasattr(di, "get") else 0.0
        return float(d) * float(rel) if rel is not None and rel == rel else 0.0

    def _split_premium_change(self, a: str, gains: str, gives: str, s_gains: float, s_gives: float) -> float:
        r"""The premium cut's change on a split column (EUR per unit of level moved, 1000 EUR per 1000 levels: CAPRI's LEVL,
        a stall place until 9 December 2026) with supply.cattle_member_terms: the levels moved from CAPRI's activity `gives` to `gains` take their own premiums'
        changes, the activity's change per head of its own herd.

        CAPRI's GAMS (capmod/calculate_premiums.gms l. 91-107):

           DATA(RU,MPACT,"LEVL","Y")
                       = SUM(stepsWithWeights,
                                  p_itemsInIters(RU,"LEVL",MPACT,stepsWithWeights) * p_stepWeights(stepsWithWeights));
        ...
        $include   'policy\prmcut.gms'

        prmcut.gms per CAPRI activity at the steps' levels (premium_response.PremiumResponse.factors: d_m, the
        activity's change as a share of the model animal's base premium). In this project's notation, the member's
        premium per unit of its level x_m = s_m X0 at the base is P0 X0 (s_m PRME(m) / sum_i s_i PRME_0(i)) / x_m0,
        so its change P0 d_m / s_m (P0 d_m: ev.premium_member_change), and the split column's
        P0 d_gains / s_gains - P0 d_gives / s_gives. Departures from CAPRI: CAPRI's activities are its own columns;
        here the change per head of the member at its base share (the split's shift moves s_m within the step)."""
        pm = getattr(self.ev, "premium_member_change", None) or {}
        if not pm:
            return 0.0
        out = 0.0
        for m, sh, e in ((gains, s_gains, 1.0), (gives, s_gives, -1.0)):
            v = pm.get((a, m))
            if v and sh > 0:
                out += e * float(v) / float(sh)
        return out

    def _cattle_columns(self, Qa, ca, Aa, ba, start, labels, n):
        """One column z per split of a cattle animal into CAPRI's activities (1000 levels, CAPRI's LEVL, moved from one
        CAPRI activity to another, CATTLE_SPLIT_MEMBERS): the intensity pairs (BULF: BULL/BULH; HFRS: HEIL/HEIH, the port of CAPRI's bull and heifer splits),
        the replacement heifers (HFRS:rep, HEIR against HEIH) and the calves (CALV:male CAMF against CAMR, CALV:female
        CAFF against CAFR). As the dairy split: manure-driven rows x (MANN per level, a - b) / average; the feed
        block's requirement rows (feeding inside); bounds a = s_a X + z >= 0 and b = s_b X - (sum of the z taking from
        b) >= 0; PMP from CAPRI's own terms (q_z; splits taking from the same activity share its term q_b as their
        cross term); linear term from the base duals, plus the CHANGES under the scenario: beef revenue (beef per
        stall, a - b), the young animals bought (calves, young cattle) and sold (young cattle from raising calves,
        replacement cows from HEIR) at the young-animal price changes."""
        self.ev.cattle_cols = {}
        tab = getattr(self.data, "cattle_intensity", None)
        if not tab:
            return Qa, ca, Aa, ba, start
        cz_all = getattr(self.par, "cattle_cz", None) or {}
        pending = {}
        rows_ = [labels.index(l) for l in ("N_balance",) if l in labels]
        for extra in ("need_row", "alloc_row"):
            k = getattr(self.ev, extra, None)
            if k is not None and k < Aa.shape[0] and k not in rows_ and (extra != "alloc_row" or getattr(self.ev, "alloc_cols", 0)):
                rows_.append(k)
        ps = getattr(self.ev, "price_shock_now", None)
        pv = getattr(self.data, "livestock_product_value_by_market_coef", None)
        yr = getattr(self.seen, "yani_price_ratio", None) or {}
        ycoef = self._young_animal_coefs() if yr else {}
        members = type(self).CATTLE_SPLIT_MEMBERS
        member_splits = getattr(type(self), "use_cattle_member_splits", True)
        placed = {}                                               # animal -> [(key, column, row, animal column)]
        for key, di in tab.items():
            a = key.split(":")[0]
            if a not in self.acts or key not in members or (":" in key and not member_splits):
                continue
            r = (getattr(self.seen, "feed_rations", None) or {}).get(a)
            if r is None or not (float(di.get("q_z", 0) or 0) > 0):
                continue
            j = list(self.acts).index(a)
            col = np.zeros(Aa.shape[0])
            for i in rows_:
                col[i] = float(Aa[i, j]) * float(di["dmann_rel"])
            req = {"E": float(r.E) * float(di["denne_rel"]), "P": float(r.P) * float(di["dcrpr_rel"]),
                   "DMIN": float(r.DMIN) * float(di["ddrmn_rel"])}
            if np.isfinite(float(r.DMAX)):
                req["DMAX"] = float(r.DMAX) * float(di["ddrmx_rel"])
            if key not in cz_all:
                pending[key] = (col, req)
                continue
            Aa = np.hstack([Aa, col[:, None]])
            if not member_splits:
                # the intensity pair alone (the port of CAPRI's bull and heifer splits), rows in the order of the validated runs r86 / r87: bounds
                # low = s_low X + z >= 0, high = s_high X - z >= 0 right after the column, term q_z
                lo = np.zeros(Aa.shape[1]); lo[-1] = -1.0; lo[j] = -float(di["share_low"])
                hi = np.zeros(Aa.shape[1]); hi[-1] = 1.0; hi[j] = -float(di["share_high"])
                Aa = np.vstack([Aa, lo, hi]); ba = np.concatenate([ba, [1e-9, 1e-9]])
                labels.extend([f"cattle_z_{a}_lo", f"cattle_z_{a}_hi"])
                Qa = np.pad(Qa, ((0, 1), (0, 1))); Qa[-1, -1] = float(di["q_z"])
            else:
                Qa = np.pad(Qa, ((0, 1), (0, 1)))                # the split block is set below, per animal
                placed.setdefault(a, []).append((key, Aa.shape[1] - 1, di, j))
            dv = 0.0
            d_out, d_in = 0.0, 0.0                  # dv's output and input parts (income I3, DEP-9's E3)
            if ps is not None and pv is not None and hasattr(pv, "get"):
                bv = pv.get(f"{a}.BEEF")
                if bv is not None and pd.notna(bv):
                    g_ = float(di["dbeef_rel"]) * float(bv) * self._pt(a, "BEEF") * float(ps.get("BEEF", ps.get(a, 0.0)) or 0.0)
                    # the margin on the net put (SUPBAL_, K265), the income's output its whole value (CAPRI's TOOU)
                    dv += g_ * self._netput_share(a, "BEEF")
                    d_out = g_
            for g, rec in ycoef.items():                          # young animals bought and sold per level
                chg = float(rec.get("value_eur_head", 0.0) or 0.0) * (float(yr.get(g, 1.0)) - 1.0)
                if not chg:
                    continue
                u = float(rec.get("use", {}).get(a, 0.0) or 0.0)
                if u:
                    du = di.get(f"duse_{g}_rel")
                    du = float(di["dyoung_rel"]) if du is None or du != du else float(du)
                    # (the product in the order of the validated runs r86 / r87)
                    dv -= du * u * float(rec.get("value_eur_head", 0.0) or 0.0) * (float(yr.get(g, 1.0)) - 1.0)
                    d_in += du * u * float(rec.get("value_eur_head", 0.0) or 0.0) * (float(yr.get(g, 1.0)) - 1.0)
                p_ = float(rec.get("produce", {}).get(a, 0.0) or 0.0) if member_splits else 0.0
                dp = di.get(f"dprod_{g}_rel")
                if p_ and dp is not None and dp == dp and float(dp):
                    dv += float(dp) * p_ * chg
                    d_out += float(dp) * p_ * chg
            _tax, _dinpo = self._ghg_cost('cattle', key), self._split_inpo_change(a, di)
            _ma, _mb = members[key]
            _dprem = self._split_premium_change(a, _ma, _mb, float(di["share_low"]), float(di["share_high"]))
            ca = np.concatenate([ca, [cz_all[key] - dv - _dprem + _tax + _dinpo]])
            start = np.concatenate([start, [0.0]])
            self.ev.cattle_cols[key] = Aa.shape[1] - 1
            _sl = getattr(self.ev, "split_lin", None)
            if _sl is not None:                       # as the dairy split's (income I3)
                _sl[Aa.shape[1] - 1] = (float(dv) + float(_dprem) - float(_dinpo), float(_tax), float(d_out),
                                        float(d_in), float(_dinpo), float(_dprem))
            rx = dict(getattr(self.ev, "dairy_req_extra", None) or {})
            rx[a] = list(rx.get(a, [])) + [(Aa.shape[1] - 1, req)]
            self.ev.dairy_req_extra = rx
        # per animal: CAPRI's activities x_m = s_m X + sum_k E_mk z_k (E_mk = +1 if split k moves stalls into m,
        # -1 out of m); bounds x_m >= 0, one row per activity; PMP block in z: E' diag(q_m) E (q_m: the activity's term
        # per model stall, q_b for the activity giving up stalls, q_z - q_b for the one gaining them)
        for a, lst in placed.items():
            qm, sm = {}, {}
            for key, c_, di, j in lst:
                ma, mb = members[key]
                qb = float(di.get("q_b", 0.0) or 0.0)
                qm.setdefault(mb, qb); qm.setdefault(ma, max(float(di["q_z"]) - qb, 0.0))
                sm.setdefault(ma, float(di["share_low"])); sm.setdefault(mb, float(di["share_high"]))
            for m in sorted(sm):
                row = np.zeros(Aa.shape[1]); row[lst[0][3]] = -sm[m]
                for key, c_, di, j in lst:
                    ma, mb = members[key]
                    row[c_] -= 1.0 if m == ma else (-1.0 if m == mb else 0.0)
                Aa = np.vstack([Aa, row]); ba = np.concatenate([ba, [1e-9]])
                labels.append(f"cattle_{a}_{m}_lo")
            for key1, c1, d1, _ in lst:
                for key2, c2, d2, _ in lst:
                    v_ = 0.0
                    for m, q_ in qm.items():
                        e1 = 1.0 if m == members[key1][0] else (-1.0 if m == members[key1][1] else 0.0)
                        e2 = 1.0 if m == members[key2][0] else (-1.0 if m == members[key2][1] else 0.0)
                        v_ += e1 * e2 * q_
                    Qa[c1, c2] = v_
            # CAPRI's QUADRA_ on the members (supply.cattle_member_pmp "capri"): the block over X and the columns
            blk = self._member_pmp_block(a, lst[0][3], [(c_, members[key]) for key, c_, di, j in lst], sm)
            if blk is not None:
                idx_, H_ = blk
                Qa[np.ix_(idx_, idx_)] = H_
        self.par.cattle_pending = pending or None
        return Qa, ca, Aa, ba, start

    def _member_pmp_block(self, a, jx, splits, shares):
        r"""CAPRI's PMP quadratic of animal a's cattle activities on the model's columns (DEP-9's gap G1), or None
        (supply.cattle_member_pmp "schur", no CAPRI 2030 terms for the region, or a member without a term, a level or a
        base herd): ([jx, split columns...], the Hessian block T' diag(q') T, equations/supply_model/objective.py
        QUADRA_cattle_members). jx: the animal's column; splits [(column, (member gaining, member giving))]; shares
        {member: s_m}, the members' base shares of the animal's heads (the bound rows' x_m = s_m X + sum_k E_mk z_k).

        q'_m, the member's term per model head: CAPRI's p_pmpQuadTechn(m, T, T) of its 2030 calibration on its level L_m
        (pmp_capri_2030_cattle_members.csv, the model's 2017 money) at x_m = (x_m0 / L_m) L_m, x_m0 = s_m X0 the member's
        2030 base herd (X0 the animal's): q'_m = q_m (L_m / x_m0)^2. The block replaces the animal's own term (the
        members' harmonic, pmp_capri_2030_animals_members.csv) and the split columns' E' diag(q) E; the regional NLP's
        calibration (regional_nlp/calibration.py) takes the linear terms that keep the base its first-order point.
        Recorded per animal in ev.member_pmp ("capri" or why not)."""
        from capri_mod.settings import current as _settings
        from capri_mod.supply.equations.supply_model.objective import QUADRA_cattle_members
        rec = getattr(self.ev, "member_pmp", None)
        if rec is None:
            rec = self.ev.member_pmp = {}
        if str(_settings().get("supply.cattle_member_pmp")) != "capri":
            rec[a] = "schur (setting)"
            return None
        tab = (getattr(self.data, "cattle_member_pmp", None) or {}).get(a)
        X0 = float(self._base_levels().get(a, 0.0) or 0.0)
        mem = sorted(shares)
        if not tab or set(tab) != set(mem) or not X0 > 0 or not all(float(shares[m]) > 0 for m in mem):
            rec[a] = "schur (no CAPRI term of the simulation year, level or base herd for every member)"
            return None
        q = [float(tab[m][0]) * (float(tab[m][1]) / (float(shares[m]) * X0)) ** 2 for m in mem]
        E = [[1.0 if m == g else (-1.0 if m == v else 0.0) for _c, (g, v) in splits] for m in mem]
        rec[a] = "capri"
        return [int(jx)] + [int(c) for c, _ in splits], QUADRA_cattle_members([float(shares[m]) for m in mem], E, q)

    @classmethod
    def cattle_split_hessian(cls, tab, keys):
        """The PMP block of the cattle splits keys (the columns of _cattle_columns): E' diag(q_m) E per animal, zero
        between animals; for the young-animal markets' anticipation of the splits' response (CAPRIModel)."""
        members = cls.CATTLE_SPLIT_MEMBERS
        keys = [k for k in keys if k in members and k in (tab or {})]
        H = np.zeros((len(keys), len(keys)))
        qm = {}
        for k in keys:
            a, (ma, mb) = k.split(":")[0], members[k]
            qb = float(tab[k].get("q_b", 0.0) or 0.0)
            qm.setdefault((a, mb), qb); qm.setdefault((a, ma), max(float(tab[k]["q_z"]) - qb, 0.0))
        for i, k1 in enumerate(keys):
            for j, k2 in enumerate(keys):
                a1, a2 = k1.split(":")[0], k2.split(":")[0]
                if a1 != a2:
                    continue
                v = 0.0
                for (a, m), q in qm.items():
                    if a != a1:
                        continue
                    e1 = 1.0 if m == members[k1][0] else (-1.0 if m == members[k1][1] else 0.0)
                    e2 = 1.0 if m == members[k2][0] else (-1.0 if m == members[k2][1] else 0.0)
                    v += e1 * e2 * q
                H[i, j] = v
        return keys, H

    def _cattle_calibrate_from_duals(self, duals):
        pend = getattr(self.par, "cattle_pending", None)
        if not pend:
            return
        rd = getattr(self.ev, "last_req_duals", None) or {}
        cz = dict(getattr(self.par, "cattle_cz", None) or {})
        if duals is not None and rd:
            sgn = {"DMAX": -1.0}
            for key, (col, req) in pend.items():
                a = key.split(":")[0]
                if len(duals) >= len(col):
                    cz[key] = -(float(np.asarray(duals[:len(col)], float) @ col)
                                + sum(float(rd.get((a, lab), 0.0)) * sgn.get(lab, 1.0) * v for lab, v in req.items()))
        self.par.cattle_cz = cz
        self.par.cattle_pending = None

    def _genetics_columns(self, Qa, ca, Aa, ba, start, labels, n):
        """One column g per region, animal and option (1000 heads adopting), CAPRI's breeding options and its
        low-nitrogen feeding (lowNFeed, the port of CAPRI's feed options):
          - manure-driven rows (N balance, manure application, crop-need limit, mineral-N allocation):
            the animal's own coefficient x d_mann_rel;
          - the animal's requirement rows in the feed block: requirement x d_ener / d_crpr / d_drmn / d_drmx
            (feeding inside only);
          - 0 <= g <= eligible share x the animal's level (CAPRI MaxShare 1, IniShare 0);
          - cost (CAPRI GHG_Mit_Cost_ with breeding.gms's / low_n_feed.gms's calibration): linear term from the
            base duals plus relSubs0 x costParLin, so the option is not adopted at base (CAPRI: s = 0 optimal with a
            subsidy of relSubs0 x cost); quadratic gamma = max(floor c, c (relSubs1 - relSubs0) - (costsaving0 -
            costsaving1)) per unit of the share (floor 0.2 breeding, 0.05 low-N feed, 0.1 supplements), i.e.
            gamma / eligible heads at base per head adopting; the cost-saving drop is CAPRI's, from its ini and max
            calibration runs (column dsav);
          - milk revenue of the extra milk under the current milk price change (genet_yld)."""
        self.ev.genet_cols = {}
        tab = getattr(self.data, "genetics_effects", None)
        if not tab:
            return Qa, ca, Aa, ba, start
        cal = getattr(self.par, "genet_cz", None) or {}
        pend = {}
        rows_ = [labels.index(l) for l in ("N_balance",) if l in labels]
        for extra in ("need_row", "alloc_row"):
            k = getattr(self.ev, extra, None)
            if k is not None and k < Aa.shape[0] and k not in rows_ and (extra != "alloc_row" or getattr(self.ev, "alloc_cols", 0)):
                rows_.append(k)
        ps = getattr(self.ev, "price_shock_now", None)
        pv = getattr(self.data, "livestock_product_value_by_market_coef", None)
        base = self._base_levels()
        # the options' rows as plain dicts, once per table (Series lookups here were a visible share of each solve)
        _gm = getattr(self.par, "genet_rows_memo", None)
        if _gm is None or _gm[0] is not tab:
            _gm = (tab, {k: (v.to_dict() if hasattr(v, "to_dict") else dict(v)) for k, v in tab.items()})
            self.par.genet_rows_memo = _gm
        for (a, opt), e in _gm[1].items():
            if a not in self.acts:
                continue
            r = (getattr(self.seen, "feed_rations", None) or {}).get(a)
            L0 = float(base.get(a, 0.0) or 0.0)
            c = float(e.get("cost_eur_head", 0.0) or 0.0)
            if r is None or L0 <= 1e-6 or c <= 0 or not (float(e.get("elig_share", 0.0) or 0.0) > 0):
                continue
            j = list(self.acts).index(a)
            col = np.zeros(Aa.shape[0])
            for i in rows_:
                col[i] = float(Aa[i, j]) * float(e["d_mann_rel"])
            req = {"E": float(r.E) * float(e["d_ener_rel"]), "P": float(r.P) * float(e["d_crpr_rel"])}
            if float(e.get("d_drmn_rel", 0.0) or 0.0):
                req["DMIN"] = float(r.DMIN) * float(e["d_drmn_rel"])
            if float(e.get("d_drmx_rel", 0.0) or 0.0) and np.isfinite(float(r.DMAX)):
                req["DMAX"] = float(r.DMAX) * float(e["d_drmx_rel"])
            if (a, opt) not in cal:
                pend[(a, opt)] = (col, req)
                continue
            r0, r1 = float(e["relsubs0"]), float(e["relsubs1"])
            # pmpParsqr = max(floor x c, c (relSubs1 - relSubs0) - (costsaving0 - costsaving1)) per unit of the share
            # of the eligible heads (breeding.gms l. 447-458, floor 0.2; low_n_feed.gms 0.05; line_nitr.gms 0.1);
            # per head adopting: / (eligible heads at base). costsaving0 - costsaving1: the drop of the option's
            # marginal value between CAPRI's ini and max calibration runs (dsav, EUR per model head;
            # tools/lib/_capri_costsavings.py), taken out of the planned slope as CAPRI does (K67 F2)
            gf = (float(e["gamma_floor"]) if ("gamma_floor" in e and pd.notna(e["gamma_floor"]))
                  else param("GENET_GAMMA_FLOOR"))      # breeding.gms l. 452
            ds_ = float(e.get("dsav", 0.0) or 0.0)
            gamma = p_ghgMiti_pmpParsqr_genet(c, r1, r0, ds_ if np.isfinite(ds_) else 0.0, gf)
            el_ = max(float(e["elig_share"]), 1e-6)
            Aa = np.hstack([Aa, col[:, None]])
            lo = np.zeros(Aa.shape[1]); lo[-1] = -1.0
            hi = np.zeros(Aa.shape[1]); hi[-1] = 1.0; hi[j] = -float(e["elig_share"])
            Aa = np.vstack([Aa, lo, hi]); ba = np.concatenate([ba, [1e-9, 1e-9]])
            labels.extend([f"genet_z_{a}_{opt}_lo", f"genet_z_{a}_{opt}_hi"])
            Qa = np.pad(Qa, ((0, 1), (0, 1))); Qa[-1, -1] = gamma / (L0 * el_)
            dv = 0.0
            dmr = float(e.get("d_milk_rel", 0.0) or 0.0)
            if dmr and ps is not None and pv is not None and hasattr(pv, "get"):
                mv = pv.get(f"{a}.MILK")
                if mv is not None and pd.notna(mv):
                    # on the net put (SUPBAL_, K265)
                    dv = (dmr * float(mv) * self._netput_share(a, "MILK") * self._pt(a, "MILK")
                          * float(ps.get("MILK", ps.get(a, 0.0)) or 0.0))
            ca = np.concatenate([ca, [cal[(a, opt)] + r0 * c - dv + self._ghg_cost('genet', (a, opt))]])
            start = np.concatenate([start, [0.0]])
            self.ev.genet_cols[(a, opt)] = Aa.shape[1] - 1
            rx = dict(getattr(self.ev, "dairy_req_extra", None) or {})
            rx[a] = list(rx.get(a, [])) + [(Aa.shape[1] - 1, req)]
            self.ev.dairy_req_extra = rx
        self.par.genet_pending = pend or None
        return Qa, ca, Aa, ba, start

    def _genetics_calibrate_from_duals(self, duals):
        """c_g = - (sum_i mu_i A_ig + the animal's requirement duals x the requirement changes) at base."""
        pend = getattr(self.par, "genet_pending", None)
        if not pend:
            return
        rd = getattr(self.ev, "last_req_duals", None) or {}
        cz = dict(getattr(self.par, "genet_cz", None) or {})
        if duals is not None and rd:
            sgn = {"DMAX": -1.0}
            for (a, opt), (col, req) in pend.items():
                if len(duals) >= len(col):
                    cz[(a, opt)] = -(float(np.asarray(duals[:len(col)], float) @ col)
                                     + sum(float(rd.get((a, lab), 0.0)) * sgn.get(lab, 1.0) * v for lab, v in req.items()))
        self.par.genet_cz = cz
        self.par.genet_pending = None

    def _dairy_column_only(self, Qa, ca, Aa, ba, start, labels, n):
        """Append CAPRI's dairy split as one column z (1000 heads moved from DCOH to DCOL; DCOL =
        s0 x DCOW + z, DCOH = (1 - s0) x DCOW - z, so z = 0 is the base split), the port of CAPRI's two dairy activities:
          - rows driven by manure N (N balance, manure application, crop-need limit, mineral-N
            allocation): DCOW's own coefficient x (MANN_DCOL - MANN_DCOH) / MANN_DCOW;
          - the cows' requirement rows in the feed block (energy, protein, dry-matter
            limits): DCOW's requirement x the relative change (req_extra; feeding inside only);
          - 0 <= DCOL, DCOH; PMP (q_DCOL + q_DCOH) z^2 / 2 (CAPRI's p_pmpQuadTechn);
          - linear term from the base duals (z = 0 optimal at base), plus the revenue change under the
            current prices: milk per head (COMI_DCOL - COMI_DCOH) / COMI_DCOW and cull-cow beef per head
            (BEEF_DCOL - BEEF_DCOH) / BEEF_DCOW (dbeef_rel: 0 at 2017, where CAPRI's two activities have the same
            beef per head, CAPRI's 2030 at 2030; DEP-9's gap G5), and the young animals per cow at the
            young-animal price changes (the calves produced and the replacement cows used, dprod_<good>_rel and
            duse_<good>_rel: 0 at 2017, CAPRI's 2030 at 2030; DEP-9's gap G5b)."""
        self.ev.dairy_col = None
        self.ev.dairy_req_extra = None
        if "DCOW" not in self.acts:
            return Qa, ca, Aa, ba, start
        di = getattr(self.data, "dairy_intensity", None)
        r = (getattr(self.seen, "feed_rations", None) or {}).get("DCOW")
        if di is None or r is None or not hasattr(di, "get") or not (float(di.get("q_low", 0) or 0) > 0):
            return Qa, ca, Aa, ba, start
        jd = list(self.acts).index("DCOW")
        s0 = float(di["share_low"]); dm = float(di["dmann_rel"])
        col = np.zeros(Aa.shape[0])
        rows_ = [labels.index(l) for l in ("N_balance",) if l in labels]
        for extra in ("need_row", "alloc_row"):
            k = getattr(self.ev, extra, None)
            if k is not None and k < Aa.shape[0] and k not in rows_ and (extra != "alloc_row" or getattr(self.ev, "alloc_cols", 0)):
                rows_.append(k)
        for i in rows_:
            col[i] = float(Aa[i, jd]) * dm
        # the milk for feeding (COMF, fed to the calves as FCOM): the cows' output in its balance (SUPBAL_, _fodder_rows)
        # moves with the heads moved as CAPRI's DCOL and DCOH differ per head, (COMF_DCOL - COMF_DCOH) / COMF_DCOW
        # (dcomf_rel: 0 at 2017, CAPRI's 2030 at 2030, up to 0.14% in the EU's units; the sets plan's S5)
        from capri_mod.supply.equations.supply_model.markets import SUPBAL_fodder_split
        _fo = (getattr(self.ev, "fodder_out", None) or {}).get("FCOM") or {}
        _dcf = _rel(di, "dcomf_rel")
        if _dcf and jd in _fo and "fodder_FCOM" in labels:
            col[labels.index("fodder_FCOM")] = SUPBAL_fodder_split(float(_fo[jd]), _dcf)
        req = {"E": float(r.E) * float(di["denne_rel"]), "P": float(r.P) * float(di["dcrpr_rel"]),
               "DMIN": float(r.DMIN) * float(di["ddrmn_rel"])}
        if np.isfinite(float(r.DMAX)):
            req["DMAX"] = float(r.DMAX) * float(di["ddrmx_rel"])
        cz = getattr(self.par, "dairy_cz", None)
        if cz is None:
            self.par.dairy_pending = (col, req)
            return Qa, ca, Aa, ba, start
        self.par.dairy_pending = None
        Aa = np.hstack([Aa, col[:, None]])
        lo = np.zeros(Aa.shape[1]); lo[-1] = -1.0; lo[jd] = -s0
        hi = np.zeros(Aa.shape[1]); hi[-1] = 1.0; hi[jd] = -(1.0 - s0)
        Aa = np.vstack([Aa, lo, hi]); ba = np.concatenate([ba, [1e-9, 1e-9]])
        labels.extend(["dairy_z_lo", "dairy_z_hi"])
        Qa = np.pad(Qa, ((0, 1), (0, 1))); Qa[-1, -1] = float(di["q_low"]) + float(di["q_high"])
        # CAPRI's QUADRA_ on DCOL and DCOH (supply.cattle_member_pmp "capri"): the block over DCOW and the column
        blk = self._member_pmp_block("DCOW", jd, [(Aa.shape[1] - 1, ("DCOL", "DCOH"))], {"DCOL": s0, "DCOH": 1.0 - s0})
        if blk is not None:
            Qa[np.ix_(blk[0], blk[0])] = blk[1]
        # milk revenue of the change under the current milk price (EUR per head = 1000 EUR per 1000 heads)
        ps = getattr(self.ev, "price_shock_now", None)
        pv = getattr(self.data, "livestock_product_value_by_market_coef", None)
        dmilk = 0.0
        g_out = 0.0                               # the same at the products' whole value (CAPRI's TOOU, income I3)
        if ps is not None and pv is not None and hasattr(pv, "get"):
            mv = pv.get("DCOW.MILK")
            if mv is not None and pd.notna(mv):
                g_ = float(di["dcomi_rel"]) * float(mv) * self._pt("DCOW", "MILK") * float(ps.get("MILK", ps.get("DCOW", 0.0)) or 0.0)
                # the margin on the net put (SUPBAL_, K265), as the beef below
                dmilk, g_out = g_ * self._netput_share("DCOW", "MILK"), g_
            # cull-cow beef, (BEEF_DCOL - BEEF_DCOH) / BEEF_DCOW per head (dbeef_rel: 0 at 2017, CAPRI's 2030 at 2030;
            # DEP-9's gap G5), as the cattle splits' beef (_cattle_columns)
            bv = pv.get("DCOW.BEEF")
            db = float(di.get("dbeef_rel", 0.0) or 0.0)
            if db and bv is not None and pd.notna(bv):
                g_ = db * float(bv) * self._pt("DCOW", "BEEF") * float(ps.get("BEEF", ps.get("DCOW", 0.0)) or 0.0)
                dmilk += g_ * self._netput_share("DCOW", "BEEF")
                g_out += g_
        # the young animals per cow at the young-animal price changes (DEP-9's gap G5b): the calves produced and the
        # replacement cows used, (DCOL - DCOH) / DCOW per head (dprod_<good>_rel, duse_<good>_rel), as the cattle
        # splits' (_cattle_columns)
        yr = getattr(self.seen, "yani_price_ratio", None) or {}
        d_out, d_in = g_out, 0.0                    # dmilk's output (whole value) and input parts (income I3, DEP-9's E3)
        for g, rec in (self._young_animal_coefs() if yr else {}).items():
            chg = float(rec.get("value_eur_head", 0.0) or 0.0) * (float(yr.get(g, 1.0)) - 1.0)
            if chg:
                dmilk += (_rel(di, f"dprod_{g}_rel") * float(rec.get("produce", {}).get("DCOW", 0.0) or 0.0)
                          - _rel(di, f"duse_{g}_rel") * float(rec.get("use", {}).get("DCOW", 0.0) or 0.0)) * chg
                d_out += _rel(di, f"dprod_{g}_rel") * float(rec.get("produce", {}).get("DCOW", 0.0) or 0.0) * chg
                d_in += _rel(di, f"duse_{g}_rel") * float(rec.get("use", {}).get("DCOW", 0.0) or 0.0) * chg
        _tax, _dinpo = self._ghg_cost('dairy'), self._split_inpo_change("DCOW", di)
        _dprem = self._split_premium_change("DCOW", "DCOL", "DCOH", s0, 1.0 - s0)
        dmilk = dmilk + _dprem                    # the margin's change per head moved: milk and the premiums
        ca = np.concatenate([ca, [cz - dmilk + _tax + _dinpo]])
        start = np.concatenate([start, [0.0]])
        self.ev.dairy_col = Aa.shape[1] - 1
        # the column's explicit linear terms by CAPRI's category (income I3): the margin's change per head moved (the
        # milk revenue's change, the other inputs' change) and the emission tax, then the margin's change by CAPRI's
        # income item, TOOU, YANI (the young animals bought), RESTI (the other inputs), PRME (DEP-9's E3: capri_mod/
        # income/split_income.py adds the members' base margin difference); cz, the calibration term from the base
        # duals, holds that base difference with their PMP terms
        _sl = getattr(self.ev, "split_lin", None)
        if _sl is not None:
            _sl[self.ev.dairy_col] = (float(dmilk) - float(_dinpo), float(_tax), float(d_out),
                                      float(d_in), float(_dinpo), float(_dprem))
        self.ev.dairy_req_extra = {"DCOW": [(self.ev.dairy_col, req)]}
        return Qa, ca, Aa, ba, start

    def _dairy_calibrate_from_duals(self, duals):
        """After the first (baseline) solve without the column: c_z = - (sum_i mu_i A_iz + sum over the
        cows' requirement rows of their dual x the requirement change)."""
        self._cattle_calibrate_from_duals(duals)
        self._genetics_calibrate_from_duals(duals)
        pend = getattr(self.par, "dairy_pending", None)
        if pend is None:
            return
        col, req = pend
        rd = getattr(self.ev, "last_req_duals", None) or {}
        if duals is not None and len(duals) >= len(col) and rd:
            sgn = {"DMAX": -1.0}
            self.par.dairy_cz = -(float(np.asarray(duals[:len(col)], float) @ col)
                               + sum(float(rd.get(("DCOW", lab), 0.0)) * sgn.get(lab, 1.0) * v for lab, v in req.items()))
        self.par.dairy_pending = None

    def _fodder_rows(self):
        """CAPRI-consistent fodder balance rows (non-tradable fodder, SUPBAL_):
        sum_animals use_t_head x heads - sum_crops u_crop x area_crop <= 0, exact at base (grass: GRAE and GRAI).
        Returns [(row, base value EUR/t, rhs, label)]."""
        from capri_mod.supply.equations.supply_model.markets import SUPBAL_fodder, SUPBAL_fodder_rhs, SUPBAL_straw_rhs
        fb = getattr(self.data, "fodder_balance", None) or {}
        acts_idx = {a: i for i, a in enumerate(self.acts)}
        x0 = self._base_levels().reindex(self.acts).fillna(0.0).values
        out = []
        self.ev.fodder_out, self.ev.fodder_le = {}, set()
        for feed, rec in fb.items():
            crops = {c: u for c, u in (rec.get("crops") or {}).items() if c in acts_idx}
            # the milk for feeding (CAPRI's COMF, SGMF): produced by animals, t per head (projection/prices.py)
            producers = {a: float(t) for a, t in (rec.get("producers") or {}).items()
                         if a in acts_idx and float(t) > 0}
            if not crops and not producers:
                continue
            use, use_b = {}, {}                  # {column: t per head}: now and at the base rations
            _rs = getattr(self.seen, "ration_state", None) or {}
            _fr = getattr(self.seen, "feed_rations", None) or {}
            users = dict(rec.get("use_t_head", {}))
            if producers or rec.get("straw"):
                # the users of the milk or the straw: the animals whose base ration feeds it (CAPRI's FEDUSE_ over
                # p_maxFeedShare)
                for a, r_ in _fr.items():
                    if a in acts_idx and feed in list(r_.feeds):
                        x_ = float(r_.x0[list(r_.feeds).index(feed)])
                        if x_ > 0:
                            users.setdefault(a, x_ / 1000.0)
            for a, t in users.items():
                if a in acts_idx:
                    xr = (_rs.get(a) or {}).get("x", {})
                    use[acts_idx[a]] = float(xr[feed]) / 1000.0 if feed in xr else float(t)
                    # the BASE ration's use per head, for the base gap below (CAPRI's baseline fodder balance)
                    r_ = _fr.get(a)
                    if r_ is not None and feed in list(r_.feeds):
                        use_b[acts_idx[a]] = float(r_.x0[list(r_.feeds).index(feed)]) / 1000.0
                    else:
                        use_b[acts_idx[a]] = use[acts_idx[a]]
            if not any(v != 0 for v in use.values()):
                continue
            # CAPRI's SUPBAL_ for the fodder (supply_model/markets.py): the crops' usable fodder per ha, or the animals'
            # milk for feeding per head, on the output side
            cols = {acts_idx[c]: u for c, u in crops.items()}
            for a, t in producers.items():
                cols[acts_idx[a]] = cols.get(acts_idx[a], 0.0) + t
            if producers:
                self.ev.fodder_out[feed] = {acts_idx[a]: t for a, t in producers.items()}
            if rec.get("losses"):
                # CAPRI's losses (v_lossQuant, 0 to infinity) in FEDUSE_: use <= output
                self.ev.fodder_le.add(feed)
            row = SUPBAL_fodder(len(self.acts), use, cols)
            row_b = SUPBAL_fodder(len(self.acts), use_b, cols)
            scale = float(np.abs(row) @ np.abs(x0)) or 1.0
            # exact at base in both directions (K36): where the projected herds' fodder use and the projected fodder
            # output differ (use below output in FI1D, ITF5, ITG1...), the gap at base is carried as a constant, as
            # CAPRI's baseline holds its fodder balances. Before, rhs = max(0, gap): with use below output the band row
            # forced the fodder area down to the use, and the no-idle-land rule put the freed land on cereals
            # The gap is the BASE's: base rations x base herds (K46). It was taken with the current ration state, so
            # the balance's right-hand side moved with the rations every iteration - with feeding inside the regional
            # models (animal cells of this row replaced by the feed columns) a fodder balance that loosened or tightened
            # with the last solution's feeding; before, with the ration chosen outside the models at current prices.
            if rec.get("straw"):
                # CAPRI's straw balance (K211): the right-hand side CAPRI's (no exogenous demand of straw), the base gap
                # only where the model's base rations feed more than the usable straw
                rhs = SUPBAL_straw_rhs(row_b, x0, scale)
            else:
                rhs = SUPBAL_fodder_rhs(row_b, x0, scale)
            out.append((row, float(rec.get("value_eur_t", 0.0)), rhs, "fodder_" + feed))
        return out
