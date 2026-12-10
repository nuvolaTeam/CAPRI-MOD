r"""CAPRI's cattle activities as the regional NLP's columns (supply.cattle_form "members"; plans/dep9/
CAPRI_SETS_S1_S4A_2026-12-03.md in the knowledge base).

The regional NLP is built in the model's form: each cattle model animal is a column X with its split columns z (DCOW:
DCOL/DCOH; BULF: BULL/BULH; HFRS: HEIL/HEIH, HEIR; CALV: CAMF/CAMR, CAFF/CAFR; livestock.py), and the members' herds
h_m are variables tied to them by one equality row each (problem.py):

    h_m s_m - sum_c v_mc y_c = 0          (y_c = X_c sc_c over the animal's columns c; s_m the herd's scale)

DEP-9's proof (E1) has these maps square and invertible per animal (T = [s | E]). In CAPRI the members are the columns
themselves: v_actLevl(RU, MAACT, A) with its lower bound 0 (supply/set_supply_bounds.gms), and no model animal. With
"members" the solve takes CAPRI's form: the columns X and z are eliminated,

    X_C = R h,      R = -(J_mem,C)^-1      (J_mem,C the members' rows' Jacobian in the columns C, block-diagonal)

so the solver's variables are the members' herds (with the rest of the problem as it is), and the members' rows
become identities (free rows: no row index moves). R depends on the data only (the split tables, the members' base
shares, the scales): its entries are parameters of the graph, so one solver serves every build of the same structure.
The objective, the rows and their derivatives are the full form's composed with the linear map (gradient M' g,
Hessian M' H M). An eliminated column's bounds (the model animal's: CAPRI's activity bounds on the sum of its
members, regional_supply/constraints.py) become rows on its expression, appended after the problem's rows, so the
feasible set is the same. The solve returns the full layout: X and z from the herds, their bound multipliers those
rows', the members' rows' multipliers from the eliminated columns' first-order conditions, so every reader of the
solution sees the full form's primal-dual point.

Departures from CAPRI: none from the split form (an exact change of variables). CAPRI's activity bounds
(supply/set_supply_bounds.gms, per MAACT) are on each member's herd variable (supply.cattle_member_bounds "capri",
problem.py, since 9 December 2026; "sum" keeps them on the model animal's sum of its members, the form before). The
coefficients come from the model animals' data and the split tables (form A); at the 2030 baseline every member's
quantities per unit of level equal CAPRI's DATA per activity (LEVL, MANN, MANP, MANK, COMI, BEEF; the switch to CAPRI's
activity levels, section 8 of its plan in the knowledge base), so form B (each member's own DATA rows) would change no
number there. A base-year run has no members' terms (they come with the 2030 ration trajectory).
"""
from __future__ import annotations

import numpy as np

from capri_mod.settings import current as _settings

from collections import OrderedDict

#: the reduced graphs' functions per structure (the members' map is a parameter, so one per graph); kept as the
#: regional solvers' cache (solver_options._cache_max)
_MGRAPH = OrderedDict()


def member_map(J_mem_C):
    r"""R = -(J_mem,C)^-1: the eliminated columns (scaled) as linear functions of the members' herd variables, from the
    members' rows h_i + sum_c J_ic X_c = 0 (their Jacobian in the herds is the identity). Raises numpy's LinAlgError
    where the map is singular."""
    return -np.linalg.inv(np.asarray(J_mem_C, float))


class NLPMemberColumnsBlock:
    """CapriRegionalNLP's reduction to the members' columns (supply.cattle_form "members")."""

    def _member_form_on(self) -> bool:
        return str(_settings().get("supply.cattle_form")) == "members" and bool(getattr(self, "mem_h", None))

    def member_reduction(self):
        r"""The reduction's data, or None (form "splits", no members, or a region the reduction does not fit; the
        reason in self.member_reduction_skip): {"C": eliminated columns, "rows": the members' rows, "hm": the herd
        variables' indices, "keep": the remaining variables, "R": the map's numeric values (rows C, columns hm)}."""
        if not self._member_form_on():
            return None
        red = getattr(self, "_mred", None)
        if red is not None:
            return red or None
        import casadi as ca
        self.member_reduction_skip = None
        rows = [int(r_) for r_ in (getattr(self, "mem_rows", None) or [])]
        hm = [int(self.mem_off) + i_ for i_, _ in sorted(self.mem_h.values(), key=lambda t: t[0])]
        units = getattr(self, "feed_units", None) or {}
        C = sorted({int(c_) for k_u in self.mem_h for c_, _ in units[k_u][2]})
        if len(C) != len(rows) or not rows:
            self.member_reduction_skip = f"{len(rows)} member rows against {len(C)} columns"
            self._mred = False
            return None
        lbx, ubx = np.asarray(self.lbx, float), np.asarray(self.ubx, float)
        # an eliminated column's bounds (the model animal's CAPRI activity bounds, constraints.py, on the sum of its
        # members) become rows on its expression in the herds: the same feasible set, its multiplier the bound's
        bnd = [c_ for c_ in C if np.isfinite(lbx[c_]) or np.isfinite(ubx[c_])]
        Xs = self.X
        gm = ca.vertcat(*[self.g[r_] for r_ in rows])
        fJ = ca.Function("jm", [Xs, self.p], [ca.jacobian(gm, Xs[C]), ca.jacobian(gm, Xs[hm])])
        Jc, Jh = (np.asarray(ca.DM(v).full(), float) for v in fJ(np.zeros(Xs.shape[0]), self.pval))
        if not np.allclose(Jh, np.eye(len(hm)), atol=1e-12):
            self.member_reduction_skip = "the members' rows are not h_m - (...) in the herds"
            self._mred = False
            return None
        try:
            R = member_map(Jc)
        except np.linalg.LinAlgError:
            self.member_reduction_skip = "the members' map is singular"
            self._mred = False
            return None
        keep = np.array([k for k in range(int(Xs.shape[0])) if k not in set(C)], int)
        self._mred = {"C": C, "rows": rows, "hm": hm, "keep": keep, "R": R, "bnd": bnd,
                      "bnd_lb": lbx[bnd], "bnd_ub": ubx[bnd]}
        return self._mred

    def _member_key(self):
        red = self.member_reduction()
        return (self.graph_key(), "members", tuple(red["C"]), tuple(red["rows"]), tuple(red["hm"]), tuple(red["bnd"]))

    def _member_graph(self, heavy=False):
        """The reduced problem's functions: always the full vector as a function of (V, P2) and the eliminated
        columns' first-order terms (cached per graph, module-level); with heavy, also the reduced problem's symbols,
        objective, rows (the members' rows as 0) and the derivatives composed with the map (for the solver's build)."""
        import casadi as ca
        key = self._member_key()
        g_ = _MGRAPH.get(key)
        if g_ is not None and (not heavy or "obj" in g_):
            return g_
        red = self.member_reduction()
        C, hm, keep, rows = red["C"], red["hm"], red["keep"], red["rows"]
        Xs = self.X
        nX = int(Xs.shape[0])
        Pr = ca.SX.sym("memR", len(C) * len(hm))
        Rs = ca.reshape(Pr, len(C), len(hm))
        V = ca.vertcat(*[Xs[int(k)] for k in keep])
        XC = ca.mtimes(Rs, ca.vertcat(*[Xs[k] for k in hm]))
        Xc_syms = ca.vertcat(*[Xs[c_] for c_ in C])
        Xfull = ca.substitute(Xs, Xc_syms, XC)
        P2 = ca.vertcat(self.p, Pr)
        g_ = {"fX": ca.Function("xfull", [V, P2], [Xfull]),
              "fkkt": ca.Function("kkt_c", [Xs, self.p], [ca.gradient(self.obj, Xc_syms), ca.jacobian(self.g, Xc_syms)]),
              "nX": nX}
        if heavy:
            obj = ca.substitute(self.obj, Xc_syms, XC)
            g = ca.substitute(self.g, Xc_syms, XC)
            for r_ in rows:
                g[r_] = 0
            # the eliminated columns' bounds as rows, after the problem's (no row index moves)
            ib = [C.index(c_) for c_ in red["bnd"]]
            if ib:
                g = ca.vertcat(g, XC[ib])
            D = self._derivatives()
            lf = ca.SX.sym("lam_f")
            ng = int(self.g.shape[0])
            lg = ca.SX.sym("lam_g", ng + len(ib))
            Mj = ca.jacobian(Xfull, V)                               # the linear map dX/dV
            _f, gx = D["grad_f"](Xfull, self.p)
            Hu = D["hess_lag"](Xfull, self.p, lf, lg[:ng])            # the bound rows are linear in V
            Hfull = Hu + Hu.T - ca.diag(ca.diag(Hu))
            grad = ca.mtimes(Mj.T, gx)
            H = ca.mtimes([Mj.T, Hfull, Mj])
            g_.update({"V": V, "P2": P2, "obj": obj, "g": g,
                       "grad_f": ca.Function("nlp_grad_f", [V, P2], [obj, grad], ["x", "p"], ["f", "grad_f_x"]),
                       "hess_lag": ca.Function("nlp_hess_l", [V, P2, lf, lg], [ca.triu(H)],
                                               ["x", "p", "lam_f", "lam_g"], ["triu_hess_gamma_x_x"])})
        _MGRAPH[key] = g_
        from capri_mod.supply.regional_nlp.solver_options import _cache_max
        while len(_MGRAPH) > _cache_max():
            _MGRAPH.popitem(last=False)
        return g_

    def member_pval(self):
        """The reduced graph's parameter values: the problem's, then the map R by columns."""
        red = self.member_reduction()
        return np.concatenate([np.asarray(self.pval, float), np.asarray(red["R"], float).ravel(order="F")])

    def member_full_point(self, xr, lam_xr, lam_g):
        """The full form's primal-dual point from the reduced solve: x (X and z from the herds), lam_x (0 on the
        eliminated columns), lam_g (the members' rows' multipliers from the eliminated columns' first-order
        conditions, grad_C + J_C' lam = 0)."""
        red, mg = self.member_reduction(), self._member_graph()
        x = np.asarray(mg["fX"](np.asarray(xr, float), self.member_pval()), float).ravel()
        lx = np.zeros(mg["nX"])
        lx[red["keep"]] = np.asarray(lam_xr, float).ravel()
        lg_all = np.asarray(lam_g, float).ravel()
        ng = len(lg_all) - len(red["bnd"])
        lg = lg_all[:ng].copy()
        nu = np.zeros(len(red["C"]))
        for k_, c_ in enumerate(red["bnd"]):
            lx[c_] = lg_all[ng + k_]                                 # the bound rows' multipliers: the bounds'
            nu[red["C"].index(c_)] = lg_all[ng + k_]
        rows = red["rows"]
        lg[rows] = 0.0
        gc, Jc = mg["fkkt"](x, self.pval)
        gc = np.asarray(ca_full(gc), float).ravel()
        Jc = np.asarray(ca_full(Jc), float)
        rhs = -(gc + Jc.T @ lg + nu)
        lg[rows] = np.linalg.solve(Jc[rows].T, rhs)
        return x, lx, lg


def ca_full(v):
    import casadi as ca
    return ca.DM(v).full()
