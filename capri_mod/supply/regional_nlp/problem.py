r"""The regional NLP's core problem built in its constructor: the activities, the feeding, the fodder, the land rows
(moved from capri_mod/supply/capri_regional_nlp.py as it was, 26 November 2026).
"""
from __future__ import annotations

import hashlib
import os
from collections import OrderedDict

import numpy as np

from capri_mod.settings import current as _settings   # the numerical settings
from capri_mod.supply.regional_nlp.feed_terms import _AtP, _feed_scale, calibrate_feed_terms  # noqa: E402
from capri_mod.supply.equations.set_supply_bounds import v_actLevl_bounds_cattle  # noqa: E402


class ProblemBlock:
    def _member_bounds_capri(self) -> bool:
        """CAPRI's activity bounds on each cattle activity (supply.cattle_member_bounds "capri"; set_supply_bounds.gms
        l. 27-38) where the regional NLP has the members' herd variables; "sum": on the model animal's sum of its
        members (the form until 9 December 2026, a departure)."""
        return bool(getattr(self, "mem_h", None)) and str(_settings().get("supply.cattle_member_bounds")) == "capri"

    def _lea_row(self, spec, gw, X, y, obj, act_idx):
        """CAPRI's GWPN2OLEA_ row in the NLP (supply.ghg_tax_form "capri_rows"; gwp_rows.GWPN2OLEA_rows), its inputs from
        the blocks built before it: the N bought P and the manure applied E (the fertilisation block, v_netPutQuant and
        v_ManureNPK), the mineral N's cascade at the fertiliser options (fertilisation.py _netf_eff, else the base
        cascade), the manure's cascade per sub-activity (N2OMAN_rows' terms), the crops' columns (the spec's "lea"
        crops; the pesticide module's yield factor, the legume share on OFAR's fixation), the winter cover crops' BioFix
        N (catc_n), the winter cover, the inhibitors' and the tillage options' shares. The objective takes tax x (row -
        the coefficients' part of it); self._gwp["N2OLEA"] the row (t CO2-eq), self._lea_parts its terms (t N) and L."""

        from capri_mod.supply.equations.supply_model import n_flow as _nf
        from capri_mod.supply.regional_nlp.gwp_rows import GWPN2OLEA_rows
        pv = self._pv
        if (getattr(self, "_gb_z", None) or {}).get("biochar") is not None or spec.get("biod"):
            raise NotImplementedError("GWPN2OLEA_'s row: biochar's and the landscape features' terms of LEACHN_'s second "
                                      "factor are not in it (their switches are off in CAPRI's Green Deal group and its "
                                      "carbon-tax files)")
        lea, d, fb = gw["lea"], self._man_rows_data, self.fert["N"]
        P = X[fb["off_P"]] * pv(float(fb["Pscale"]))
        L1, _ = getattr(self, "netf_L", (None, None)) or (None, None)
        if L1 is None:
            nd_ = ((spec.get("npk") or {}).get("nutrients") or {}).get("N") or {}
            nf_ = nd_.get("netf") or {}
            if not nf_:
                return obj
            L1 = _nf.netf(nf_["fr"], float(nf_["run_surf"]))
        netf = {"RunTot": L1["RunTot"], "GasRunTot": L1["GasRunTot"], "N2O": L1["N2O"]}
        F = mann = dep = res = fix = 0
        ls_ = getattr(self, "_legsh", None)
        for j, s_, dh, mn, fx in lea["crops"]:
            yj = y[int(j)]
            F, mann, dep, res = F + pv(s_) * yj, mann + pv(mn) * yj, dep + pv(dh) * yj, res + pv(mn - dh) * yj
            ft_ = pv(fx) * yj
            if ls_ is not None and int(j) == int(ls_["col"]):
                ft_ = ft_ * (1 + pv(float(ls_["oi"])) * ls_["v"])        # (1 + othImpact BioFix x v_Miti(LegSh))
            fix = fix + ft_
            pd_ = self.pest_dev(int(j), 0.0) if getattr(self, "_pest_pre", None) else None
            if pd_ is not None:
                # the pesticide module's yield factor on the residues' and the fixation's terms (l. 3881-3904)
                mann, res, fix = mann + pv(mn - dh) * pd_, res + pv(mn - dh) * pd_, fix + pv(fx) * pd_
        till = None
        if getattr(self, "_till_z", None) is not None:
            zt, _, T_ = self._till_z
            till = (sum(pv(float(t["no3slea"])) * zt[k] for k, t in enumerate(T_)),
                    sum(pv(float(t["no3mlea"])) * zt[k] for k, t in enumerate(T_)),
                    sum(float(t["no3slea"]) * float(t["m0"]) for t in T_),
                    sum(float(t["no3mlea"]) * float(t["m0"]) for t in T_))
        phi_ni = (getattr(self, "_fert_phi", None) or {}).get("NITR_INH")
        sh = {"wc": d["wc"], "s_nim": d["s_ni"], "s_ni": phi_ni[0] if phi_ni else 0.0, "till": till,
              "man_mlea": d.get("man_mlea")}
        # the crops' sums as auxiliary variables (regional_nlp/aux_vars.py: the row's products among a few variables,
        # a sparse Hessian; the same row), and the manure sums and the leaching share inside GWPN2OLEA_rows
        ax = self._aux
        crop_ = {"F": ax(F, "lea_F"), "mann": ax(mann, "lea_mann"), "dep": ax(dep, "lea_dep"), "res": ax(res, "lea_res"),
                 "fix": ax(fix, "lea_fix")}
        # (the manure applied, the mineral N's cascade and the options on applied manure's NO3MLEA sum enter the
        # leaching share in ratios: as variables, the share's own row stays sparse)
        netf_ = {k_: ax(v_, "lea_netf_" + k_) for k_, v_ in netf.items()}
        if sh.get("man_mlea") is not None:
            sh = dict(sh, man_mlea=ax(sh["man_mlea"], "lea_man_mlea"))
        row, parts, L, diag = GWPN2OLEA_rows(self._man_terms, dict(lea, wc0=d.get("wc0", 0.0)), P, netf_,
                                       ax(fb["E"], "lea_E"), crop_, getattr(self, "catc_n", None), sh, pv, aux=ax)
        self._gwp["N2OLEA"], self._lea_parts = row, (parts, L)
        # its terms (t N) and L at the solution beside it (the supply result's gwp_rows, kt: x 1000 here)
        for k_, v_ in parts.items():
            self._gwp[f"N2OLEA_{k_}"] = v_ * 1.0
        self._gwp["N2OLEA_share"] = L * 1000.0
        self._gwp["N2OLEA_F"] = diag["F"] * 1000.0
        self._gwp["N2OLEA_bhous"], self._gwp["N2OLEA_dman"] = diag["b_hous"] * 1.0, diag["d_man"] * 1.0
        tax_ = float(gw.get("tax", 0.0) or 0.0)
        if tax_ > 0:
            adj = 0
            for a, part_ in (lea.get("act") or {}).items():
                if a in act_idx and part_:
                    adj = adj + pv(1000.0 * float(part_)) * y[act_idx[a]]
            for j_, part_ in lea.get("split") or []:
                if part_:
                    adj = adj + pv(1000.0 * float(part_)) * y[int(j_)]
            obj = obj + pv(tax_ / 1000.0) * (row - adj)
        return obj

    """CapriRegionalNLP's data parameters (_pv, _lin, _pmat) and constructor."""

    # ---------------- data values as parameters (solver cache) ----------------
    def _pv(self, v):
        """Data values (scalar or vector) as parameters of the graph: their symbols, the values recorded in order."""
        import casadi as ca
        a = np.atleast_1d(np.asarray(v, float)).ravel()
        s = ca.SX.sym("p", len(a))
        self._psyms.append(s)
        self._pvals.append(a)
        return s if len(a) > 1 or np.ndim(v) > 0 else s[0]

    def _lin(self, y, pairs, scale=1.0):
        """sum_c v_c y_c / scale with the coefficients as parameters (0 without pairs)."""
        if not pairs:
            return 0
        import casadi as ca
        cols = [int(c) for c, _ in pairs]
        vals = np.array([float(v) for _, v in pairs]) / scale
        if len(cols) == 1:
            return self._pv(vals[0]) * y[cols[0]]
        return ca.dot(self._pv(vals), y[cols])

    def _pmat(self, M):
        """A sparse matrix with its nonzeros as parameters (the pattern is structure)."""
        import casadi as ca
        from scipy import sparse
        Mc = sparse.csc_matrix(M)
        Mc.eliminate_zeros()
        Mc.sort_indices()
        sp = ca.Sparsity(Mc.shape[0], Mc.shape[1], Mc.indptr.astype(int).tolist(), Mc.indices.astype(int).tolist())
        if Mc.nnz == 0:
            return ca.SX(sp)
        return ca.SX(sp, self._pv(np.asarray(Mc.data, float)))

    def __init__(self, spec):
        import casadi as ca
        from capri_mod.supply.equations.supply_model.feeding import FEDUSE_, REQSE_, REQSE_split
        from capri_mod.supply.equations.supply_model.markets import SUPBAL_fodder_use
        from capri_mod.supply.equations.supply_model.objective import OBJEQF_, QUADRA_, QUADRF_
        self.spec = spec
        self._psyms, self._pvals = [], []
        Q = np.asarray(spec["Q"], float)
        c = np.asarray(spec["c"], float).copy()
        A = np.asarray(spec["A"], float).copy()
        b = np.asarray(spec["b"], float).copy()
        labels = list(spec["labels"])
        if len(labels) != A.shape[0]:
            raise ValueError(f"{len(labels)} row labels for {A.shape[0]} rows")
        acts = list(spec["acts"])
        # a missing input (NaN, inf) stops the build: IPOPT would stop at its first iteration (Invalid_Number_Detected)
        # and the run keep its starting point as a non-optimal solve (27 October 2026: 16 regions, a NaN cost of an
        # animal the region does not have); CAPRI stops on an execution error
        for nm_, arr_ in (("Q", Q), ("c", c), ("A", A), ("b", b)):
            bad_ = ~np.isfinite(arr_)
            if bad_.any():
                ix_ = np.argwhere(bad_)[0].tolist()
                what_ = (acts[ix_[0]] if nm_ == "c" else labels[ix_[0]] if nm_ in ("A", "b") else ix_)
                raise ValueError(f"non-finite {nm_} in the regional problem ({int(bad_.sum())} entries, first {what_})")
        n0, m_A = Q.shape[0], A.shape[0]
        self.n0, self.m_A, self.acts, self.labels = n0, m_A, acts, labels
        act_idx = {a: i for i, a in enumerate(acts)}
        self.act_idx = act_idx
        xb = np.maximum(np.asarray(spec["x_base"], float)[:n0], 0.0)
        self.xb = xb
        sc = np.maximum(np.abs(xb), 1.0)
        self.sc = sc
        rats = {a: r for a, r in (spec.get("rations") or {}).items() if a in act_idx}
        # the feeding units: an animal's own ration on its herd column, or, with its CAPRI activities' rations
        # (supply.cattle_member_terms; spec["member_rations"] {animal: [(member, ration, pairs)]}), one per member on
        # the member's herd x_m = sum (column, coefficient) of pairs (s_m X + sum_k E_mk z_k, livestock.py's splits)
        mrats = {a: v for a, v in (spec.get("member_rations") or {}).items() if a in rats and v}
        units = {}
        for a, r in rats.items():
            if a in mrats:
                for m, r_m, pairs in mrats[a]:
                    units[f"{a}|{m}"] = (a, r_m, [(int(c_), float(v_)) for c_, v_ in pairs])
            else:
                units[a] = (a, r, [(act_idx[a], 1.0)])
        self.feed_units = units
        rats_u = {k: u_[1] for k, u_ in units.items()}
        fod = dict(spec.get("fodder") or {})
        prices = spec.get("prices") or {}
        fg = spec.get("feed_ghg") or {}
        rx = spec.get("req_extra") or {}

        # ---------------- variables ----------------
        z = ca.SX.sym("z", n0)                       # columns of the regional QP, scaled
        self._scp = self._pv(sc)
        y = z * self._scp
        feeds = []                                   # (feeding unit, feed, ration, j, scale)
        for a, r in rats_u.items():
            for j, f in enumerate(r.feeds):
                if r.flex[j]:
                    feeds.append((a, f, r, j, _feed_scale(r, j)))
        nf = len(feeds)
        u = ca.SX.sym("u", nf)                       # per-head feed / scale (CAPRI v_feedInpCoeff)
        fhv = u * self._pv([fe[4] for fe in feeds]) if nf else u
        fh = [fhv[k] for k in range(nf)]
        X = ca.vertcat(z, u)
        self.feeds, self.nf = feeds, nf
        self._fhv = fhv
        # the members' herds as variables h_m >= 0 (CAPRI's v_actLevl per MAACT, a variable with its lower bound 0),
        # tied to their columns by h_m = s_m X + sum_k E_mk z_k (an equality row, below): as a linear form of the
        # columns a herd can fall below 0 within the solver's row tolerance, and its QUADRF_ term x_m (CNST u + 0.5
        # SLOP u^2) then turns negative and unbounded in u (AT330000, Green Deal 2030: x_m -1e-8 with a feed absent from
        # the member's base ration, slope 2.6e6, gave -4e8 EUR); appended after the feeds (start, calibrate)
        mem_keys = [k_u for k_u, (a_, r_, p_) in units.items() if k_u != a_]
        self.mem_h = {}
        hx_mem = {}
        if mem_keys:
            self._hm = ca.SX.sym("hm", len(mem_keys))
            for i_, k_u in enumerate(mem_keys):
                s_h = max(abs(float(sum(float(v_) * float(xb[int(c_)]) for c_, v_ in units[k_u][2]))), 1.0)
                self.mem_h[k_u] = (i_, s_h)
                hx_mem[k_u] = self._hm[i_] * self._pv(s_h)
        self._hx_mem = hx_mem
        # CAPRI's feed supplements per member (supply.supplements_per_member, register DEP-53): the members' shares
        # (regional_nlp/supplement_members.py), before the rows they enter
        self._suppm_init(spec)
        # CAPRI's ammonia options and anaerobic digestion on the members' herds (supply.amm_member_herds,
        # regional_nlp/amm_members.py)
        self._amm_members_init(spec)
        # the pesticide module's applications and yield factors (supply.pest_disagg "agg5"), before the rows they enter
        self._pest_terms(spec, y)

        # ---------------- feed calibration (REQSE_ only) ----------------
        cal = {a: calibrate_feed_terms(r, fod) for a, r in rats_u.items()}
        self.feed_cal = {a: {"lam": v[1], "delta": v[2]} for a, v in cal.items()}

        # ---------------- objective ----------------
        q0 = c.copy()
        obj = 0
        feed_lin = spec.get("feed_lin")
        for a in rats:
            if feed_lin is not None and a in feed_lin:
                # CAPRI's objective form (supply.animal_cost_form "capri", register DEP-13 step 3): the herd's linear term
                # holds CAPRI's feed value per head (TOIN's FEED part); it is taken out, and QUADRF_ below alone charges
                # the feed, as CAPRI's objective (LINEAR_ has no feed, supply_model.gms l. 4752-4763)
                q0[act_idx[a]] -= float(feed_lin[a])
        for k_u, (a, r, pairs) in units.items():
            if feed_lin is not None and a in feed_lin:
                continue
            cn = cal[k_u][0]
            fl = np.asarray(r.flex, bool)
            # the herd's linear term carries the base ration's cost per head (CNST, 0.5 SLOP, tradable feeds at base
            # prices; fodder through its balance); it is taken out here and charged through QUADRF_ below, exactly as
            # the feed block's compensation, with the calibrated CNST (a member's from the columns of its herd)
            pz = np.array([0.0 if f in fod else float(r.p0[j]) for j, f in enumerate(r.feeds)])
            cost_ = float(np.sum(np.where(fl, r.x0 * (pz + cn + 0.5 * r.slope * r.x0), 0.0)))
            for c_, v_ in pairs:
                q0[c_] -= v_ * cost_
        F = []
        self._feed_np = None
        if nf:
            lin_c, half_s = np.zeros(nf), np.zeros(nf)
            p_c, ghg_c, cn_c = np.zeros(nf), np.zeros(nf), np.zeros(nf)
            for k, (a, f, r, j, s) in enumerate(feeds):
                cn = float(cal[a][0][j]) + float((spec.get("dcnst") or {}).get((a, f), 0.0))
                p = 0.0
                a_ = units[a][0]                              # the model animal of the feeding unit
                if f not in fod:
                    pv = prices.get(a_)
                    p = float(pv[j]) if pv is not None else float(r.p0[j])
                ghg = float(fg.get((a_, f), 0.0) or 0.0)      # emission tax per kg of feed, as the price
                lin_c[k] = p + ghg + cn
                half_s[k] = 0.5 * float(r.slope[j])
                p_c[k], ghg_c[k], cn_c[k] = p, ghg, cn
            # QUADRF_'s parts by CAPRI's category, for the report at the solution (objective_parts): the feeds' price
            # and emission tax (CAPRI's LINEAR_) and the PMP terms CNST + 0.5 SLOP u (v_sumOfPmpTermsFeed)
            self._feed_np = (p_c, ghg_c, cn_c, half_s.copy(), np.array([fe[4] for fe in feeds], float))
            if all(len(units[fe[0]][2]) == 1 and units[fe[0]][2][0][1] == 1.0 for fe in feeds):
                herds = y[[units[fe[0]][2][0][0] for fe in feeds]]
            else:
                hx_ = {k_u: hx_mem.get(k_u) if k_u in hx_mem else self._lin(y, pairs)
                       for k_u, (a_, r_, pairs) in units.items()}
                herds = ca.vertcat(*[hx_[fe[0]] for fe in feeds])
            Fv = FEDUSE_(herds, fhv)                           # t
            obj = obj + ca.sum1(QUADRF_(Fv, self._pv(lin_c), self._pv(half_s), fhv))
            F = [Fv[k] for k in range(nf)]
        # CAPRI's GWP rows (supply.ghg_tax_form "capri_rows"; regional_nlp/gwp_rows.py): the emission tax on the
        # region's emissions as the NLP's own expressions, t CO2-eq; the per-unit coefficients carry the rest
        self._gwp = {}
        gw = spec.get("gwp_rows")
        if gw:
            from capri_mod.supply.regional_nlp.gwp_rows import CH4ENT_rows
            hx_all = {k_u: (hx_mem[k_u] if k_u in hx_mem else self._lin(y, pairs))
                      for k_u, (a_, r_, pairs) in units.items()}
            self._gwp["CH4ENT"] = CH4ENT_rows(gw.get("ent") or {}, units, feeds, F, y, act_idx,
                                              lambda u_: hx_all[u_], self._pv, unit_opts=self.suppm_unit_opts())
            tax_ = float(gw.get("tax", 0.0) or 0.0)
            if tax_ > 0:
                obj = obj + self._pv(tax_ / 1000.0) * sum(self._gwp.values())   # EUR per t x t / 1000
        _smc = self.suppm_columns_ghg()
        if _smc:
            # the animals' supplement columns tied to the members' shares: their own PMP terms out (the members' shares
            # carry CAPRI's cost per MAACT), their emission tax part per head adopting kept
            Q = Q.copy()
            for col_, g_ in _smc.items():
                q0[col_] = g_
                Q[col_, :] = 0.0
                Q[:, col_] = 0.0
        if spec.get("dq") is not None:
            q0 = q0 + np.asarray(spec["dq"], float)            # the base calibration's linear terms (calibrate())
        Qs = 0.5 * (Q + Q.T)
        # the PMP quadratic is kept apart: its Hessian is the matrix itself, given to IPOPT directly (_derivatives)
        self._Qsx = self._pmat(Qs)
        quad = QUADRA_(self._Qsx, y)
        obj = obj + ca.dot(self._pv(q0), y)
        self.q0 = q0
        # the objective before the blocks below (the options, the ration fat limit, the fertilisation): what the blocks
        # add is their difference to the objective at the end (objective_parts)
        self._Qs_np, self._obj_base = Qs, obj

        # ---------------- rows of the regional QP ----------------
        # fodder balances: animal cells replaced by FEDUSE_ (per-head feed x herd / 1000, flexible and fixed feeds)
        extra = {}
        fod_rows = {}
        for f, ri in fod.items():
            fod_rows[ri] = f
            for a in rats:
                A[ri, act_idx[a]] = 0.0
            # the animals' milk for feeding (CAPRI's COMF, SGMF; SUPBAL_'s output side): their output per head, which
            # the line above cleared with the use
            for j_, t_ in ((spec.get("fodder_out") or {}).get(f) or {}).items():
                A[ri, int(j_)] -= float(t_)
        for k_u, (a, r, pairs) in units.items():
            for j, f in enumerate(r.feeds):
                if f in fod and not r.flex[j] and float(r.x0[j]) > 0:
                    ri = fod[f]
                    for c_, v_ in pairs:
                        A[ri, c_] += v_ * float(r.x0[j]) / 1000.0
        for k, (a, f, r, j, s) in enumerate(feeds):
            if f in fod:
                ri = fod[f]
                extra[ri] = extra.get(ri, 0) + F[k] / 1000.0
        # classify rows
        lbx = np.zeros(n0 + nf); ubx = np.full(n0 + nf, np.inf)
        # the crops' technology mix columns z (x_T1 = X/2 + z, x_T2 = X/2 - z) are bounded by their two rows alone,
        # -X/2 <= z <= X/2 (techn_mix.py): z < 0 is the shift to CAPRI's low-yield technology T2; so are the dairy and
        # cattle intensity splits' (livestock.py: low = s_low X + z >= 0, high = s_high X - z >= 0; z < 0 moves heads
        # to the high-intensity activity). Until 15 November 2026 the default lower bound 0 held every such z at or
        # above the calibration point (KNOWN_ISSUES K155)
        for k_ in list(spec.get("mix_cols") or ()) + list(spec.get("split_cols") or ()):
            if int(k_) < n0:
                lbx[int(k_)] = -np.inf
        # the manure trade columns under CAPRI's form (supply.manure_trade_form "capri"): changes of the gross exports
        # and imports from CAPRI's calibration point, down to minus that trade
        for k_, v_ in (spec.get("col_lb") or {}).items():
            if int(k_) < n0:
                lbx[int(k_)] = float(v_) / sc[int(k_)]
        bound_rows = {}                                    # row -> (col, coef)
        nnz = (A != 0).sum(axis=1)
        for i in range(m_A):
            if nnz[i] == 1 and i not in fod_rows and i not in extra:
                jx = int(np.nonzero(A[i])[0][0])
                a_ = float(A[i, jx])
                lim = float(b[i]) / (a_ * sc[jx])
                if a_ > 0:
                    ubx[jx] = min(ubx[jx], lim)
                else:
                    lbx[jx] = max(lbx[jx], lim)
                bound_rows[i] = (jx, a_)
        for jx, v_ in (spec.get("fix_cols") or {}).items():
            lbx[int(jx)] = ubx[int(jx)] = float(v_) / sc[int(jx)]
        # a column whose bounds cross by the rows' tiny tolerances (fixed levels written as two rows) is fixed
        for jx in range(n0):
            if lbx[jx] > ubx[jx]:
                mid = 0.5 * (lbx[jx] + ubx[jx]); lbx[jx] = ubx[jx] = mid
        # CAPRI's activity bounds are per cattle activity (supply.cattle_member_bounds "capri", the members' herds below):
        # the model animal's own bounds on the sum of its members (constraints.py, CAPRI's rule on the animal) dropped,
        # a column CAPRI does not have; a fixed animal stays fixed
        if self._member_bounds_capri():
            _fixed = {int(j_) for j_ in (spec.get("fix_cols") or {})}
            for a_ in sorted({units[k_u][0] for k_u in self.mem_h}):
                j_ = act_idx.get(a_)
                if j_ is not None and int(j_) not in _fixed:
                    lbx[int(j_)], ubx[int(j_)] = 0.0, np.inf
        # the supplement columns tied to the members' shares are bounded by the tie (z = sum s_m h_m >= 0, the shares
        # and herds at their bounds): their own lower bound (genet_z_*_lo) would carry, with the shares', the same
        # margin at zero, and the split between the two multipliers would be undetermined
        for jx in self.suppm_columns_ghg():
            lbx[int(jx)] = -np.inf
        # pairs of opposite rows -> one ranged row
        used = set(bound_rows)
        pairs = {}                                         # upper row -> lower row
        lab_idx = {l: i for i, l in enumerate(labels)}
        for i, l in enumerate(labels):
            if i in used:
                continue
            for partner in (l + "_lo",):
                jr = lab_idx.get(partner)
                if jr is not None and jr not in used and np.allclose(A[jr], -A[i], rtol=0, atol=1e-12):
                    pairs[i] = jr; used.add(i); used.add(jr)
                    break
        self._A, self._b = A, b
        g_rows, lbg, ubg, gmap = [], [], [], []           # gmap: (kind, rows, scale)
        drop = set(spec.get("drop_labels") or ()) | self.suppm_drop_labels()
        self.dropped = [labels[i] for i in range(m_A) if labels[i] in drop]
        keep_rows = [i for i in range(m_A)
                     if not (i in bound_rows or (i in used and i not in pairs) or labels[i] in drop)]
        # the kept rows, each scaled by its largest coefficient (x the column scale), as one parametric matrix
        rsv = {}
        for i in keep_rows:
            rs = max(float(np.max(np.abs(A[i] * sc))), 1e-12)
            if i in extra:
                rs = max(rs, 1.0)
            rsv[i] = rs
        if keep_rows:
            Ak = A[keep_rows] / np.array([rsv[i] for i in keep_rows])[:, None]
            rowsK = ca.mtimes(self._pmat(Ak), y)
            n_ex = sum(1 for i in keep_rows if i in extra)
            ex_sc = self._pv([1.0 / rsv[i] for i in keep_rows if i in extra]) if n_ex else None
        k_ex = 0
        for kk, i in enumerate(keep_rows):
            rs = rsv[i]
            ex = rowsK[kk]                                     # the row / rs
            if i in extra:
                ex = SUPBAL_fodder_use(ex, extra[i], ex_sc[k_ex])   # + the flexible feeds' FEDUSE_ / rs
                k_ex += 1
            if i in fod_rows and fod_rows[i] in (spec.get("fodder_le") or ()):
                # SUPBAL_ with CAPRI's losses (the milk for feeding: v_lossQuant between 0 and infinity in FEDUSE_):
                # use <= output, at the balance's base constant
                g_rows.append(ex); lbg.append(-np.inf); ubg.append(float(b[i]) / rs)
                gmap.append(("le", i, None, rs))
            elif i in fod_rows:
                # SUPBAL_ for non-tradable fodder: production = use (an equality at the balance's base constant)
                g_rows.append(ex); lbg.append(float(b[i]) / rs); ubg.append(float(b[i]) / rs)
                gmap.append(("eq", i, pairs.get(i), rs))
            elif i in pairs:
                jr = pairs[i]
                g_rows.append(ex); lbg.append(-float(b[jr]) / rs); ubg.append(float(b[i]) / rs)
                gmap.append(("range", i, jr, rs))
            else:
                g_rows.append(ex); lbg.append(-np.inf); ubg.append(float(b[i]) / rs)
                gmap.append(("le", i, None, rs))
        # SUPBAL_'s fodder output with the pesticide module's yield factor (l. 4586-4594): each fodder crop's output
        # coefficient x (1 + (v_yldPestFac - 1)) per technology (yield_diff, techn_mix_2030.csv)
        if getattr(self, "_pest_pre", None):
            yd_ = {int(cr["col"]): float(cr.get("yield_diff", 0.0)) for cr in spec["pest"]["crops"]}
            for pos_, gm_ in enumerate(gmap):
                i = gm_[1]
                if i not in fod_rows:
                    continue
                for j_, act_ in self._pest_pre["by_col"].items():
                    if A[i, j_] != 0.0:
                        d_ = self.pest_dev(j_, yd_.get(j_, 0.0))
                        if d_ is not None:
                            g_rows[pos_] = g_rows[pos_] + self._pv(float(A[i, j_]) / gm_[3]) * d_
        self.n_lin = len(g_rows)

        # ---------------- REQSE_ ----------------
        req_rows = []                                      # (feeding unit, nut, row in g, scale, total?)
        split_c = set(int(k_) for k_ in (spec.get("split_cols") or ())) | set(int(k_) for k_ in (spec.get("dairy_cols") or ()))
        for k_u, (a, r, pairs) in units.items():
            ks = [k for k, fe in enumerate(feeds) if fe[0] == k_u]
            fixed = ~np.asarray(r.flex, bool)
            herd = y[pairs[0][0]] if len(pairs) == 1 and pairs[0][1] == 1.0 else self._lin(y, pairs)
            exs = rx.get(a)
            if exs and isinstance(exs, tuple):
                exs = [exs]
            r_a = rats[a]
            if k_u != a:
                # a member's own ration carries its requirement: the split columns' requirement changes (req_extra of
                # the split columns, the members' difference) are left out. The options' columns (heads of the animal
                # adopting) change each member's requirement per head by the animal's relative change, d z / (R X),
                # as CAPRI's v_Miti, a share of every activity's heads, changes each MAACT's requirement by its own
                # effect x share: the row is the member's per-head supply over its requirement on the animal's herd X
                # (variable-bounded), REQSE_split(sup_m, X, 1 / X0, d z / (R X0)), well posed where the member's
                # herd x_m reaches zero (on x_m an option's change per head would grow without bound)
                # (and with the supplements per member, the animal's supplement columns: the member's own shares act on
                # its row, REQSE_supplements below)
                _smc_a = (getattr(self, "suppm", None) or {}).get("cols", {}).get(a, set())
                exs = [(c_, d_) for c_, d_ in (exs or []) if int(c_) not in split_c and int(c_) not in _smc_a]
                herd = y[act_idx[a]]
            for nut, vec in (("E", r.e), ("P", r.cp)):
                R = float(vec @ r.x0)
                if R <= 0:
                    continue
                Ra = float((r_a.e if nut == "E" else r_a.cp) @ r_a.x0)      # the animal's (the options' basis)
                # supply / requirement - 1 (coefficients as parameters)
                cf = np.array([float(vec[feeds[k][3]]) / R for k in ks])
                sup = REQSE_(ca.dot(self._pv(cf), fhv[ks]) if len(ks) > 1
                             else (self._pv(cf[0]) * fh[ks[0]] if ks else 0),
                             self._pv(float(vec[fixed] @ r.x0[fixed]) / R))
                if k_u != a:
                    sup = self.suppm_req(k_u, nut, sup)        # the member's supplements (per head)
                dz = [(int(col_), float(d_[nut])) for col_, d_ in (exs or []) if nut in d_ and float(d_[nut]) != 0.0]
                if dz:
                    # with a split column the requirement of the herd is R x herd + d x z (total form, bilinear); a
                    # member's on the animal's herd at the animal's relative change (above)
                    Xa = max(float(xb[act_idx[a]]), 1e-3)
                    Rd = R if k_u == a else Ra
                    e_ = REQSE_split(sup, herd, self._pv(1.0 / Xa), self._lin(y, dz, scale=Rd * Xa))
                    req_rows.append((k_u, nut, len(g_rows), R * Xa, True))
                else:
                    e_ = sup
                    req_rows.append((k_u, nut, len(g_rows), R, False))
                g_rows.append(e_); lbg.append(0.0); ubg.append(0.0)
        self.req_rows = req_rows

        # ---------------- feed bounds (set_supply_bounds.gms) ----------------
        for k, (a, f, r, j, s) in enumerate(feeds):
            dmx = float(r.DMAX) if np.isfinite(float(r.DMAX)) else float(r.dm @ r.x0)
            ubx[n0 + k] = 10.0 * dmx / max(float(r.dm[j]), 1e-6) / s
            if a in self.mem_h and not float(r.x0[j]) > 0:
                # a feed the member's base ration does not hold: its PMP slope is the formula's at a reference of
                # 1e-9 kg (feed/ration.py Ration), a prohibitive cost, so its use stays 0, held there by the bound: a
                # member's herd at its bound 0, relaxed by IPOPT to -1e-8 of its scale, times that slope and a free
                # use made the objective unbounded (AT330000, Green Deal 2030: -3.4e7 EUR from FROO of HEIH)
                ubx[n0 + k] = 0.0

        # ---------------- CAP greening (permGrasGreening_, ecoSetAside_, cropDivGreening_) ----------------
        self.cap_rows = {}
        cr_ = spec.get("cap_rules") or {}
        lin = lambda pairs: self._lin(y, pairs)
        for name in ("permGras", "ecoSetAside"):
            r_ = cr_.get(name)
            if r_:
                sc_ = max(float(r_.get("scale", 1.0)), 1e-6)
                self.cap_rows[name] = len(g_rows)
                g_rows.append(self._lin(y, r_["row"], scale=sc_)); lbg.append(-np.inf); ubg.append(float(r_["rhs"]) / sc_)
        cd = cr_.get("cropDiv")
        if cd:
            # Shannon index of the annual crop groups >= the base index:
            #   - sum_k X_k / T log(X_k / T) >= H0,  T = annual crop area (ANNC)
            # (+1e-6 kha rather than CAPRI's 1e-10: IPOPT relaxes bounds by 1e-8, and the log must stay defined)
            # Columns fixed at zero (activities without a level: CAPRI has no variable for them, set_supply_bounds /
            # prep_sim) are left out of the groups: they contribute nothing, and with IPOPT's fixed-variable treatment
            # (make_constraint) their trial values can fall below zero by more than the 1e-6 floor, where the log is
            # undefined (NaN in about 24 regions of the 2030 baseline, KNOWN_ISSUES K69)
            # The floor under each group's log: 1e-6 kha plus IPOPT's bound relaxation over the group's columns
            # (bound_relax_factor 1e-8 per scaled column, x 10; cd["floors"], the same in the base index H0). With 1e-6
            # alone a column of base level 166 kha at its relaxed bound (-6e-9 scaled) took a single-column group to
            # zero, the log to NaN, and IPOPT through 3000 iterations (LV000000, Green Deal 2030 cold start; K97)
            _fix0 = lambda j: lbx[int(j)] == 0.0 and ubx[int(j)] == 0.0
            fl_ = cd.get("floors") or [1e-6] * len(cd["groups"])
            Xk = [lin([(j, w) for j, w in gp if not _fix0(j)]) + float(f_) for gp, f_ in zip(cd["groups"], fl_)]
            T = sum(Xk)
            H = 0
            for x_ in Xk:
                H = H - x_ / T * ca.log(x_ / T)
            self.cap_rows["cropDiv"] = len(g_rows)
            g_rows.append(H); lbg.append(float(cd["H0"])); ubg.append(np.inf)

        lbx, ubx = list(lbx), list(ubx)
        # ---------------- the members' herds (above): h_m s_m - (s_m X + sum_k E_mk z_k) = 0, h_m >= 0 ----------------
        self.mem_off, self.mem_rows = None, []
        if self.mem_h:
            self.mem_off = int(X.shape[0])
            X = ca.vertcat(X, self._hm)
            _cb = self._member_bounds_capri()
            for k_u, (i_, s_h) in sorted(self.mem_h.items(), key=lambda kv: kv[1][0]):
                self.mem_rows.append(len(g_rows))
                g_rows.append(self._hm[i_] - self._lin(y, units[k_u][2], scale=s_h))
                lbg.append(0.0); ubg.append(0.0)
                if _cb:
                    lo_, up_ = v_actLevl_bounds_cattle(sum(float(v_) * float(xb[int(c_)]) for c_, v_ in units[k_u][2]))
                    lbx.append(lo_ / s_h); ubx.append(up_ / s_h)
                else:
                    lbx.append(0.0); ubx.append(np.inf)
        # ---------------- the feed supplements per member: shares, costs, ties (supplement_members.py) ----------------
        X, obj = self._suppm_block(spec, X, y, obj, g_rows, lbg, ubg, lbx, ubx)
        # ---------------- abatement options (ghgAbatement: v_Miti) ----------------
        self._man_rows_data = None
        X, obj = self._abatement_block(spec, X, y, obj, g_rows, lbg, ubg, lbx, ubx)
        if gw and gw.get("man") and self._man_rows_data is not None:
            # CAPRI's manure N rows (gwp_rows.N2OMAN_rows) on the options' shares: priced as the enteric row above, the
            # activities' coefficients' part of them taken back
            from capri_mod.supply.regional_nlp.gwp_rows import N2OMAN_rows
            self._man_terms = [] if gw.get("lea") else None
            n2o_, amm_, adj_ = N2OMAN_rows(self._man_rows_data, gw["man"], y, act_idx, self._pv, terms=self._man_terms)
            self._gwp["N2OMAN"], self._gwp["N2OAMM"] = n2o_, amm_
            tax_ = float(gw.get("tax", 0.0) or 0.0)
            if tax_ > 0:
                obj = obj + self._pv(tax_ / 1000.0) * (n2o_ + amm_ - adj_)
        # ---------------- the ration fat limit with linseed (SupplementPerc_) ----------------
        X, obj = self._supplement_fat_block(spec, X, y, obj, g_rows, lbg, ubg, lbx, ubx)
        # ---------------- the pesticide module (supply.pest_disagg "agg5": v_pestiPerHa, yldPestFac_) ----------------
        X, obj = self._pest_block(spec, X, y, obj, g_rows, lbg, ubg, lbx, ubx)
        # ---------------- the land-use change and its LULUCF emissions under a GLUC price (regional_nlp/luc.py) ----------------
        X, obj = self._luc_block(spec, X, y, obj, g_rows, lbg, ubg, lbx, ubx)

        # ---------------- fertilisation (NUTNED_, pools, inner model) ----------------
        self.fert = None
        if spec.get("npk"):
            X, obj = self._fert_block(spec["npk"], X, y, obj, g_rows, lbg, ubg, lbx, ubx)
        if getattr(self, "_mni_cost_pending", None) is not None:
            # no N manure pool in the fertilisation block: the options on applied manure's cost on the excreted manure N
            for s_m, S0m, slope_m, _, W_m, W_b in self._mni_cost_pending:
                obj = obj + W_m * (self._pv(S0m) * s_m + self._pv(0.5 * slope_m) * s_m * s_m)
                self._mni_base = W_b
            self._mni_cost_pending = None
        if gw and gw.get("lea") and getattr(self, "_man_terms", None) and (self.fert or {}).get("N"):
            # CAPRI's GWPN2OLEA_ (gwp_rows.GWPN2OLEA_rows) on the blocks' variables: priced as the rows above, the
            # coefficients' part of it taken back
            obj = self._lea_row(spec, gw, X, y, obj, act_idx)
        # the auxiliary variables (the leaching row's sums and share) with their defining rows
        X = self._aux_close(X, g_rows, lbg, ubg, lbx, ubx)
        if getattr(self, "_fert_tech_pending", None) is not None:
            # no N purchases in the model: the options' cost on the crops' base mineral N
            cost_, crops_ = self._fert_tech_pending
            obj = obj + self._lin(y, [(col, float(nc) / 1000.0) for col, nc in crops_]) * cost_
            self._fert_tech_base = sum(float(self.xb[int(col)]) * float(nc) / 1000.0 for col, nc in crops_)
            self._fert_tech_pending = None

        self._obj_rest, self._y = obj, y
        obj = OBJEQF_(obj, quad)
        self.X, self.obj, self.g = X, obj, ca.vertcat(*g_rows)
        self.lbg, self.ubg = np.array(lbg, float), np.array(ubg, float)
        self.lbx, self.ubx = np.array(lbx, float), np.array(ubx, float)
        self.gmap, self.bound_rows, self.pairs = gmap, bound_rows, pairs
        self.act_idx = act_idx
        # the data values: one parameter vector
        self.p = ca.vertcat(*self._psyms) if self._psyms else ca.SX.sym("p", 0)
        self.pval = np.concatenate(self._pvals) if self._pvals else np.zeros(0)
        self._psyms = self._pvals = None
        P = self.p
        self.f_y = _AtP(ca.Function("y", [X, P], [y]), self.pval)
        self.f_F = _AtP(ca.Function("F", [X, P], [ca.vertcat(*F)] if F else [ca.DM.zeros(0, 1)]), self.pval)
        self.f_obj = _AtP(ca.Function("f", [X, P], [obj]), self.pval)
        self.gwp_items = list(self._gwp)
        self.f_gwp = (_AtP(ca.Function("gwp", [X, P], [ca.vertcat(*[self._gwp[k_] for k_ in self.gwp_items])]),
                           self.pval) if self._gwp else None)
        self.f_g = _AtP(ca.Function("g", [X, P], [self.g]), self.pval)
        self._solver = None
        if getattr(self, "aux_off", None) is not None:
            # the auxiliary variables' scales at the base point (their values there, at least 1)
            self.aux_set_scales(self.start(self.xb))
