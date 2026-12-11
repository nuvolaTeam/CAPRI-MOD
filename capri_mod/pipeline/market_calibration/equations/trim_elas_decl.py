r"""m_trimDem, the calibration model of the Generalised Leontief demand system (arm/trim_elas_decl.gms), for one
region (CAPRI's RUNR holds one region per solve: trim_elas.gms l. 552-554).

    Model m_trimDem "Calibration model for Generalized Leontief demand system"
                      / FitElas_,F_,G_,GI_,Xi_,DP_,DY_,Gij_,HomoG_,Addi_,CalElas_ /;
    m_trimDem.Holdfixed = 1;      (a fixed variable is its value)

Built with CasADi: a symbol per variable not fixed, each equation a function adding its rows. Variables and their
bounds: trim_elas.m_trimDem_start_and_bounds. Two simplifications that leave the solution unchanged:
  - CalElas_ is kept for "INCE" only: v_ela("Calories", YY1) of the other columns are free variables in no other row,
    so their rows only define them;
  - the elasticities with respect to the products without a quantity and to YILD are left out: they are in no row but
    CalElas_ of their column and (YILD's) FitElas_, whose minimum puts YILD's at 0, their a priori value. FitElas_'s
    scale (the sum of the weights) still counts YILD's terms, as CAPRI's.
"""
from __future__ import annotations

import math

INF = float("inf")
#: IPOPT's options (CAPRI solves with CONOPT, m_trimDem.Optfile = 1)
IPOPT_OPTIONS = {"ipopt.print_level": 0, "print_time": False, "ipopt.max_iter": 10000, "ipopt.tol": 1e-9,
                 "ipopt.constr_viol_tol": 1e-9, "ipopt.mu_strategy": "adaptive"}
#: the second solve from the first one's point (POLISH): a small barrier parameter from the start and no push of the
#: start into the bounds' interior, so the solve stays at the first one's optimum and converges it to 1e-12. Measured
#: (11 December 2026, CAPRI's start): Belgium's elasticities within 1% of CAPRI's 2,254 of 2,256 (2,122 with one solve,
#: whose largest gap is 7.9e-5), the USA's 2,447 of 2,450 (2,205); Greece's single solve stops "acceptable" at an
#: objective of 0.0509, the second reaches 0.0290 and 2,340 of 2,352 (476).
POLISH = {"ipopt.tol": 1e-12, "ipopt.constr_viol_tol": 1e-12, "ipopt.mu_init": 1e-9, "ipopt.mu_strategy": "monotone",
          "ipopt.bound_push": 1e-12, "ipopt.bound_frac": 1e-12, "ipopt.slack_bound_push": 1e-12,
          "ipopt.slack_bound_frac": 1e-12, "ipopt.bound_relax_factor": 0.0, "ipopt.obj_scaling_factor": 1e6}


class TrimDemModel:
    """The rows and variables of m_trimDem for one region."""

    def __init__(self, v: dict):
        import casadi as ca
        self.ca, self.v = ca, v
        self.X, self.x0, self.lbx, self.ubx, self.names = [], [], [], [], []
        self.G, self.lbg, self.ubg, self.gnames = [], [], [], []
        self._sym = {}

    def var(self, name: str, key: tuple):
        k = (name, key)
        if k in self._sym:
            return self._sym[k]
        gv = self.v[name]
        lo, up = gv.lo(key), gv.up(key)
        if lo == up:                                    # HOLDFIXED
            self._sym[k] = lo
            return lo
        s = self.ca.SX.sym(f"{name}[{','.join(map(str, key))}]")
        self.X.append(s)
        self.x0.append(min(max(gv.l(key), lo), up))
        self.lbx.append(lo)
        self.ubx.append(up)
        self.names.append(k)
        self._sym[k] = s
        return s

    def row(self, name, lhs, rhs=0.0) -> None:
        """An =E= row."""
        self.G.append(lhs - rhs)
        self.lbg.append(0.0)
        self.ubg.append(0.0)
        self.gnames.append(name)


def m_trimDem(st: dict, pt: dict, ori: dict, p_calContent: dict):
    r"""The model for one region: (TrimDemModel, objective). st: trim_elas.m_trimDem_start_and_bounds's result; pt:
    trim_elas.demand_point's; ori: the a priori elasticities (p_oriElas)."""
    m = TrimDemModel({k: st[k] for k in ("v_ela", "v_GLDemF", "v_GLDemG", "V_B", "v_GLparD", "v_GLDemGi", "v_GLDemGij")})
    Q, pos = st["Q"], st["pos"]
    qx, p, Y = pt["qx"], pt["price"], pt["valueSum"]
    share = pt["budgetShare"]

    def B(x, y):
        return m.var("V_B", (x, y) if pos[x] <= pos[y] else (y, x))

    def ela(x, j):
        return m.var("v_ela", (x, j))

    F, G = m.var("v_GLDemF", ()), m.var("v_GLDemG", ())
    Gi = {x: m.var("v_GLDemGi", (x,)) for x in Q}
    D = {x: m.var("v_GLparD", (x,)) for x in Q}
    Gij = {(x, y): m.var("v_GLDemGij", (x, y)) for x in Q for y in Q if x != y}
    F_(m, Q, p, F, D)
    G_(m, Q, p, G, B)
    Gi_(m, Q, p, Gi, B)
    Xi_(m, Q, qx, Y, Gi, G, F, D)
    DP_(m, Q, qx, p, Y, ela, Gij, Gi, G, F, D)
    Gij_(m, Q, p, Gij, B)
    DY_(m, Q, qx, Y, ela, Gi, G)
    Homog_(m, Q, ela)
    Addi_(m, Q, share, ela)
    CalElas_(m, Q, qx, p_calContent, ela)
    obj = FitElas_(m, Q, Y, ori, ela, F)
    return m, obj


def F_(m, Q, p, F, D) -> None:
    r"""* ---- definition of F as sum of Di multiplied with prices = value of constant terms (or so-called commitment)
     F_(RUNR) ..
         v_GLDemF(RUNR)  =E= SUM(XX1 $ p_qx(RUNR,XX1), p_price(RUNR,XX1) * v_GLparD(RUNR,XX1));"""
    m.row("F_", F, sum(p[x] * D[x] for x in Q))


def G_(m, Q, p, G, B) -> None:
    r"""* ---- definition of function G for the GL expenditure system
     G_(RUNR) ..
         v_GLDemG(RUNR) =E= SUM( (XX1,YY1)  $ (p_qx(RUNR,XX1) and p_qx(RUNR,YY1)),
                                      (    V_B(RUNR,XX1,YY1) $ ( XX1.pos LE YY1.pos )
                                         + V_B(RUNR,YY1,XX1) $ ( XX1.pos GT YY1.pos ) ) * SQRT(p_price(RUNR,XX1)*p_price(RUNR,YY1)) );"""
    m.row("G_", G, sum(B(x, y) * math.sqrt(p[x] * p[y]) for x in Q for y in Q))


def Gi_(m, Q, p, Gi, B) -> None:
    r"""* ---- definition of first derivatives of G called Gi for GL
     Gi_(RUNR,XX1) $ p_qx(RUNR,XX1) ..
         v_GLDemGi(RUNR,XX1) =E= SUM( YY1 $ p_qx(RUNR,YY1), (   V_B(RUNR,XX1,YY1) $ ( XX1.pos LE YY1.pos )
                                                     + V_B(RUNR,YY1,XX1) $ ( XX1.pos GT YY1.pos ) ) * SQRT(p_price(RUNR,YY1)/p_price(RUNR,XX1)));"""
    for x in Q:
        m.row(("Gi_", x), Gi[x], sum(B(x, y) * math.sqrt(p[y] / p[x]) for y in Q))


def Xi_(m, Q, qx, Y, Gi, G, F, D) -> None:
    r"""* ----- fit to given demand quantities (RHS: marshallian demands)
     Xi_(RUNR,XX1) $ p_qx(RUNR,XX1)..
         p_qx(RUNR,XX1) =E= v_GLDemGi(RUNR,XX1)/v_GLDemG(RUNR) * ( p_valueSum(RUNR) - v_GLDemF(RUNR)) + v_GLparD(RUNR,XX1);"""
    for x in Q:
        m.row(("Xi_", x), qx[x], Gi[x] / G * (Y - F) + D[x])


def DP_(m, Q, qx, p, Y, ela, Gij, Gi, G, F, D) -> None:
    r""" DP_(RUNR,XX1,YY1) $ (p_qx(RUNR,XX1) And p_qx(RUNR,YY1) AND (NOT SAMEAS(XX1,YY1) )) ..
       v_Ela(RUNR,XX1,YY1)
          =E=  ((  v_GLDemGij(RUNR,XX1,YY1)/v_GLDemG(RUNR)
                  -v_GLDemGi(RUNR,XX1)*v_GLDemGi(RUNR,YY1) / SQR(v_GLDemG(RUNR)) ) * (p_valueSum(RUNR)-v_GLDemF(RUNR))
                  -v_GLDemGi(RUNR,XX1)/v_GLDemG(RUNR)  * v_GLparD(RUNR,YY1)) * p_price(RUNR,YY1)/p_qx(RUNR,XX1);"""
    for x in Q:
        for y in Q:
            if x != y:
                m.row(("DP_", x, y), ela(x, y),
                      ((Gij[(x, y)] / G - Gi[x] * Gi[y] / G ** 2) * (Y - F) - Gi[x] / G * D[y]) * p[y] / qx[x])


def Gij_(m, Q, p, Gij, B) -> None:
    r""" Gij_(RUNR,XX1,YY1) $ (p_qx(RUNR,XX1) And p_qx(RUNR,YY1) and (NOT SAMEAS(XX1,YY1))) ..
         v_GLDemGij(RUNR,XX1,YY1) =E=   ((    V_B(RUNR,XX1,YY1) $ ( XX1.pos LE YY1.pos )
                                     + V_B(RUNR,YY1,XX1) $ ( XX1.pos GT YY1.pos ) ) * 0.5/SQRT( p_price(RUNR,YY1) * p_price(RUNR,XX1))) $ (NOT SAMEAS(XX1,YY1));"""
    for (x, y), s in Gij.items():
        m.row(("Gij_", x, y), s, B(x, y) * 0.5 / math.sqrt(p[y] * p[x]))


def DY_(m, Q, qx, Y, ela, Gi, G) -> None:
    r"""* ----- define point income elasticities
     DY_(RUNR,XX1) $ p_qx(RUNR,XX1)  ..
           v_Ela(RUNR,XX1,"Ince") =E= v_GLDemGi(RUNR,XX1) / v_GLDemG(RUNR) * p_valueSum(RUNR)/p_qx(RUNR,XX1);"""
    for x in Q:
        m.row(("DY_", x), ela(x, "INCE"), Gi[x] / G * Y / qx[x])


def Homog_(m, Q, ela) -> None:
    r"""*    --- homogeniety in prices: sum of elasiticities must be zero
     Homog_(RUNR,XX1) $ p_qx(RUNR,XX1) ..
         SUM(YY1 $ (p_qx(RUNR,YY1) or sameas(YY1,"INCE")), v_Ela(RUNR,XX1,YY1)) + 1 =E= 1;"""
    for x in Q:
        m.row(("Homog_", x), sum(ela(x, y) for y in Q) + ela(x, "INCE") + 1, 1.0)


def Addi_(m, Q, share, ela) -> None:
    r"""*    --- adding up of income elasticities weighted with budget shares (only for demand)
     Addi_(RUNR) $ SUM(XX1, P_budgetShare(RUNR,XX1)) ..
         SUM(XX1 $ P_budgetShare(RUNR,XX1), v_Ela(RUNR,XX1,"Ince") * P_budgetShare(RUNR,XX1)) =E= 1.;"""
    if sum(share.get(x, 0.0) for x in Q):
        m.row("Addi_", sum(ela(x, "INCE") * share[x] for x in Q if share.get(x, 0.0)), 1.0)


def CalElas_(m, Q, qx, p_calContent, ela) -> None:
    r"""* ----- define elasticities for total calorie intake (the income column; see the module's docstring)
     CalElas_(RUNR,YY1)  ..
           v_Ela(RUNR,"Calories",YY1) =E=    SUM(XX1 $ p_qx(RUNR,XX1), p_calContent(XX1)*p_qx(RUNR,XX1)*v_Ela(RUNR,XX1,YY1))
                                            /SUM(XX1 $ p_qx(RUNR,XX1), p_calContent(XX1)*p_qx(RUNR,XX1));"""
    cal = sum(p_calContent.get(x, 0.0) * qx[x] for x in Q)
    m.row(("CalElas_", "INCE"), ela("CALORIES", "INCE"),
          sum(p_calContent.get(x, 0.0) * qx[x] * ela(x, "INCE") for x in Q) / cal)


def fit_weight(x: str, j: str, ori: dict) -> float:
    """FitElas_'s weight: 1 + 9 $ (SAMEAS(XX1,YY1) OR (SAMEAS(YY1,"Ince") and p_oriElas(RUNR,XX1,"INCE"))) (no land
    product in the demand system, so the -8 of the land's own never applies)."""
    return 1. + (9. if (x == j or (j == "INCE" and ori.get((x, "INCE"), 0.0))) else 0.)


def FitElas_(m, Q, Y, ori, ela, F):
    r"""*    --- average squared asolute difference as objective, own price and income elasticities receive a weight of 10
     FitElas_ ..
       v_obje =E=
         { SUM( (RUNR,XX1,YY1) $ (p_qx(RUNR,XX1) and (p_qx(RUNR,YY1) OR SAMEAS(YY1,"Ince") OR SAMEAS(YY1,"Yild"))),
             (SQR( v_ela(RUNR,XX1,YY1) - p_oriElas(RUNR,XX1,YY1)) $ (p_oriElas(RUNR,XX1,YY1)
                                                                      or(     (not (sameas(XX1,"FEDE") or xx1Land(xx1) or sameas(XX1,"INPE")))
                                                                          and (not (sameas(YY1,"FEDE") or xx1Land(yy1) or sameas(YY1,"INPE")))))
            + SQR( (v_ela(RUNR,XX1,YY1) - p_oriElas(RUNR,XX1,YY1))
                  /(abs(p_oriElas(RUNR,XX1,YY1))+0.05)) $ (p_oriElas(RUNR,XX1,YY1)
                                                           or(     (not (sameas(XX1,"FEDE") or xx1Land(xx1) or sameas(XX1,"INPE")))
                                                               and (not (sameas(YY1,"FEDE") or xx1Land(yy1) or sameas(YY1,"INPE")))))
              )
                  * (1. + 9. $ (SAMEAS(XX1,YY1) OR (SAMEAS(YY1,"Ince") and p_oriElas(RUNR,XX1,"INCE")))
                        - 8  $ (SAMEAS(XX1,YY1) $ (  xx1Land(xx1) ) ) ) )
    *     --- third term only for consumer demand ($ v_GLDemG.l): penalty for comittments exceeding .7*p_valueSum
                + 100 * SUM(RUNR, SQR[ (.7*p_valueSum(RUNR) + v_GLDemF(RUNR)+SQRT( SQR(.7*p_valueSum(RUNR) - v_GLDemF(RUNR)) + SQR(0.01)) + 0.01)/2
                                       -.7*p_valueSum(RUNR)] $ v_GLDemG.l(RUNR))
          }
         /
         SUM( (RUNR,XX1,YY1) $ (p_qx(RUNR,XX1) and (p_qx(RUNR,YY1) OR SAMEAS(YY1,"Ince") OR SAMEAS(YY1,"Yild"))),
                    (1. + 9. $ (SAMEAS(XX1,YY1) OR (SAMEAS(YY1,"Ince") and p_oriElas(RUNR,XX1,"INCE")))
                        - 8  $ (SAMEAS(XX1,YY1) $ xx1Land(xx1)) ) );

    (%crpInputInMrk% off in CAPRI's reference: no fourth term.)"""
    ca = m.ca
    num = 0.0
    for x in Q:
        for j in Q + ["INCE"]:
            o = ori.get((x, j), 0.0)
            if not (o or (x != "INPE" and j != "INPE")):
                continue
            d = ela(x, j) - o
            num += (d ** 2 + (d / (abs(o) + 0.05)) ** 2) * fit_weight(x, j, ori)
    num += 100 * ((.7 * Y + F + ca.sqrt((.7 * Y - F) ** 2 + 0.01 ** 2) + 0.01) / 2 - .7 * Y) ** 2
    scale = sum(fit_weight(x, j, ori) for x in Q for j in Q + ["INCE", "YILD"])
    return num / scale


def commitments_to_bound(m: TrimDemModel, obj, Q, pos, pt: dict, feas_tol: float = 1e-6) -> dict | None:
    r"""The commitments' total F moved to the lowest value its bounds allow, the elasticities held: CAPRI's model has a
    direction along which every elasticity and quantity stays (only FitElas_'s penalty on F above 0.7 of income moves,
    by about 1e-12 per unit), so its solvers stop wherever F started (CAPRI's F is at its lower bound, 0.1 of income, in
    65 of 80 regions, elsewhere near its start). Along that direction, with c_i = e_i,INCE q_i / Y (DY_):

        d_i(F)  = q_i - c_i (Y - F)                                   (Xi_)
        B_ij(F) = 2 G sqrt(p_i p_j) (e_ij q_i / p_j + c_i q_j) / (Y - F)   (DP_ with Gij_), i != j
        B_ii(F) = G c_i - sum_j!=i B_ij sqrt(p_j / p_i)                   (Gi_)

    The off-diagonal B keep their signs for every F, so the lowest F is the larger of F's own lower bound and the
    commitments' bounds' limits. The point is kept when every row holds within feas_tol and the objective is not
    above the solve's: the minimum of CAPRI's objective, which its solvers do not reach (beyond the port: K280).
    Returns the new objective, or None (the levels left as they were)."""
    import numpy as np
    ca = m.ca
    v = m.v
    e, B, D, F, Gi, Gij = v["v_ela"], v["V_B"], v["v_GLparD"], v["v_GLDemF"], v["v_GLDemGi"], v["v_GLDemGij"]
    G = v["v_GLDemG"].lo(())
    qx, p, Y = pt["qx"], pt["price"], pt["valueSum"]
    c = {i: e.l((i, "INCE")) * qx[i] / Y for i in Q}
    f_lo = F.lo(())
    for i in Q:
        if c[i] > 0 and D.lo((i,)) > -INF:
            f_lo = max(f_lo, Y - (qx[i] - D.lo((i,))) / c[i])
        if c[i] < 0 and D.up((i,)) < INF:
            f_lo = max(f_lo, Y - (qx[i] - D.up((i,))) / c[i])
    f_cur = F.l(())
    if not f_lo < f_cur * (1 - 1e-9):
        return None
    xf = ca.vertcat(*m.X)
    fun = ca.Function("f", [xf], [obj, ca.vertcat(*m.G)])
    x_old = [v[n].l(k) for n, k in m.names]
    f_old = float(fun(x_old)[0])
    keep = {n: dict(v[n].L) for n in v}
    F.L[()] = f_lo
    for i in Q:
        D.L[(i,)] = qx[i] - c[i] * (Y - f_lo)
        Gi.L[(i,)] = G * c[i]
    for i in Q:
        for j in Q:
            if i != j and pos[i] < pos[j]:
                t = 0.5 * ((e.l((i, j)) * qx[i] / p[j] + c[i] * qx[j]) + (e.l((j, i)) * qx[j] / p[i] + c[j] * qx[i]))
                B.L[(i, j)] = 2 * G * np.sqrt(p[i] * p[j]) * t / (Y - f_lo)
    bb = lambda i, j: B.L[(i, j) if pos[i] <= pos[j] else (j, i)]       # noqa: E731
    for i in Q:
        B.L[(i, i)] = G * c[i] - sum(bb(i, j) * np.sqrt(p[j] / p[i]) for j in Q if j != i)
        for j in Q:
            if i != j:
                Gij.L[(i, j)] = bb(i, j) * 0.5 / np.sqrt(p[i] * p[j])
    x_new = [v[n].l(k) for n, k in m.names]
    # a level at a bound in the solve (an elasticity at its cap, an off-diagonal B at 0) is outside it by the
    # solve's own tolerance after the recomputation: put back on the bound when within feas_tol of it
    for idx, ((n, k), x, lo, up) in enumerate(zip(m.names, x_new, m.lbx, m.ubx)):
        if lo - feas_tol * (1 + abs(lo)) <= x < lo:
            x_new[idx] = lo
            v[n].L[k] = lo
        elif up < x <= up + feas_tol * (1 + abs(up)):
            x_new[idx] = up
            v[n].L[k] = up
    inside = all(lo <= x <= up for x, lo, up in zip(x_new, m.lbx, m.ubx))
    f_new, g_new = fun(x_new)
    viol = float(np.max(np.abs(np.array(g_new).ravel()))) if m.G else 0.0
    m.last_move = {"inside": inside, "viol": viol, "f_old": f_old, "f_new": float(f_new), "F": f_lo}
    if inside and viol <= feas_tol and float(f_new) <= f_old:
        m.x0 = x_new
        return {"objective": float(f_new), "max_violation": viol, "F": f_lo}
    for n, L in keep.items():
        v[n].L = L
    return None


def solve_m_trimDem(m: TrimDemModel, obj, options: dict | None = None, polish: bool = True,
                    feas_tol: float = 1e-6) -> dict:
    """IPOPT on the model from its levels, then (polish) a second IPOPT solve with POLISH from the first one's point,
    kept when it is feasible and its objective not above the first's; the levels written back to the variables.
    Returns the solver's status, the objective, the largest row violation and the variables' marginals at a bound
    {(name, key): .M} (.M = -lam_x)."""
    out = _ipopt(m, obj, options)
    if polish and out["max_violation"] <= feas_tol:
        keep = (list(m.x0), {k: dict(m.v[k].L) for k in m.v})
        out2 = _ipopt(m, obj, {**(options or {}), **POLISH})
        if out2["max_violation"] <= feas_tol and out2["objective"] <= out["objective"]:
            return out2
        m.x0 = keep[0]
        for k, L in keep[1].items():
            m.v[k].L = L
    return out


def _ipopt(m: TrimDemModel, obj, options: dict | None) -> dict:
    import numpy as np
    ca = m.ca
    x = ca.vertcat(*m.X)
    g = ca.vertcat(*m.G)
    solver = ca.nlpsol("m_trimDem", "ipopt", {"x": x, "f": obj, "g": g}, {**IPOPT_OPTIONS, **(options or {})})
    res = solver(x0=m.x0, lbx=m.lbx, ubx=m.ubx, lbg=m.lbg, ubg=m.ubg)
    xs = res["x"].full().ravel()
    gv = res["g"].full().ravel()
    viol = float(np.max(np.abs(gv))) if len(gv) else 0.0
    lam = res["lam_x"].full().ravel()
    M = {}
    for (name, key), val, lm, lo, up in zip(m.names, xs, lam, m.lbx, m.ubx):
        m.v[name].L[key] = float(val)
        at = (up < INF and abs(val - up) <= 1e-7 * (1 + abs(up))) or (lo > -INF and abs(val - lo) <= 1e-7 * (1 + abs(lo)))
        if at and lm:
            M[(name, key)] = -float(lm)
    m.x0 = [float(v) for v in xs]
    return {"status": solver.stats()["return_status"], "objective": float(res["f"]), "max_violation": viol, "M": M}
