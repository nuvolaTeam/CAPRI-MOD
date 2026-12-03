"""CAPRI's dairy blocks in CasADi (docs/dev/MARKET_IPOPT_DESIGN.md sections 5-6).

CAPRI's equations are functions of capri_mod/market/equations/market_model/dairy.py, with their GAMS. Written once,
here, and evaluated from here by DairyMixin (capri_mod/market/dairy.py: dairy_block for the member
states, _dairy_solve for the non-EU dairy regions): the project lead's choice of one implementation per block (section
7, 30 October 2026). One block (a member state, or the behavioural regions of a non-EU trade region sharing its price
ratios; DairyMixin._dairy_algebra), with z the price ratios - 1 of the nine products, raw milk, fat and protein
(arm/market_model.gms; their CAPRI references are in dairy.py's docstrings):

    ProcNQ_, ProcFudge_   dproc_k = fudge(proc0_k + sum_j D_kj z_j, proc0_k) - proc0_k    (per region of the block)
    DairyNQ_, ProdFudge_  Q_sk = fudge(Q0_sk + G_sk z, Q0_sk) - fudge(Q0_sk, Q0_sk) + Q0_sk for the products,
                          Q0_sM + G_sM z for raw milk (per region s of the block; Q = sum_s Q_s)
    FatsProtBal_          sum_s sum_k (+-) f_sk (Q_sk - Q0_sk) = - sum_k f_k dproc_k (fat; protein with r)
    DairyNQ_ (MILK)       G_M z - kq z_M = mrhs     (the dairies' milk demand against the milk delivered)

kq the raw milk supply's slope on z_M (0 where the milk delivered is given: the EU's member states without the
response of audit M5; Q0 k with it; SM outside the EU), mrhs the delivered milk's change (kt). With fix = 1 the milk row
is replaced by z_M = zfix (a member state's price held at its lower bound, DairyMixin.MILK_PRICE_FLOOR). The unknowns u
= (z_FATS, z_PROT, z_MILK); the products' z are given (all nine traded since the switch-on of CAPRI's dairy block). The system is linear in u
where every product's output is above about 34 z of its region (ProdFudge_smooth: the floor's term below the double's rounding), so the
default solve's first Newton step from u = 0 with the function's Jacobian solves it (solve_block); where an output is lower the solve takes
further, damped Newton steps (KNOWN_ISSUES K231: without the floor, at the battery's milk -90% shock 19% to 38% of the products' outputs
went below 0 and the fixed point diverged). In the whole-market system the residual is the block's equations with u among the NLP's
unknowns.

ProcFudge_ applies where the change is not exactly 0 (as dairy.py before the move: if_else, a jump of about 1e-11 kt at
a zero change, to be registered or removed in the whole-market system). Floating point: CasADi's sums run in their own order, so the values
differ from dairy.py's code before the move by rounding only (capri_mod/tests/test_dairy_ad.py measures it).
"""
from __future__ import annotations

from typing import Dict, List

import numpy as np

from capri_mod.market.equations.market_model.dairy import DairyNQ_, DairyNQ_milk, FatsProtBal_, ProdFudge_smooth
from capri_mod.market.processing_ad import _fudge


def dairy_proc_parts(prm: dict, harms: Dict[str, dict], traded: Dict[str, str]) -> List[dict]:
    """The block's processing (ProcNQ_, audit M9) per region: D (items x z) the terms -h / INPE x ARM1P0 of the
    processing Hessian (harms {region: {(market code x, market code y): h}}, ProcessingMixin._proc_nq_params' Harms) for
    the products the region processes at base, its base processing, fat and protein contents."""
    mk = {c: k for k, c in traded.items()}
    ix = prm["ix"]
    n_it = len(prm["items"])
    out = []
    for part in prm.get("parts") or ():
        hr = harms.get(part["rms"])
        if not hr:
            continue
        D = np.zeros((n_it, n_it + 2))
        for (x, y), hv in hr.items():
            kx, ky = mk.get(x), mk.get(y)
            if kx is None or kx not in ix or ky is None or ky not in ix:
                continue
            i = ix[kx]
            if part["proc0"][i] <= 0:
                continue
            D[i, ix[ky]] -= float(hv)
        out.append({"D": D, "proc0": np.asarray(part["proc0"], float), "f": np.asarray(part["f"], float),
                    "r": np.asarray(part["r"], float)})
    return out


def dairy_block_function(name: str, prm: dict, parts: List[dict]):
    """CasADi Function (zt[n], u[3], kq, mrhs, fix, zfix) -> (res[3], J[3x3], z[n], q[n_it], dproc[n_it]): the block's
    equations at the products' z (zt; its fat, protein and milk entries are replaced by u), their Jacobian in u, the
    full z, the block's output (DairyNQ_ per region, the products' floored at 0 by ProdFudge_, written as
    ProdFudge_smooth says) and its processing change."""
    import casadi as ca
    n_it = len(prm["items"])
    n = n_it + 2
    iF, iP, iM = prm["iF"], prm["iP"], prm["iM"]
    zt, u = ca.SX.sym("zt", n), ca.SX.sym("u", 3)
    kq, mrhs, fix, zfix = ca.SX.sym("kq"), ca.SX.sym("mrhs"), ca.SX.sym("fix"), ca.SX.sym("zfix")
    z = ca.SX(zt)
    z[iF], z[iP], z[iM] = u[0], u[1], u[2]
    dproc = ca.SX.zeros(n_it)
    rF = rP = ca.SX(0.0)
    for p in parts:
        dr = ca.mtimes(ca.DM(p["D"]), zt)
        d = ca.SX.zeros(n_it)
        for i in np.nonzero(np.any(p["D"] != 0.0, axis=1))[0]:
            q0 = float(p["proc0"][i])
            d[int(i)] = ca.if_else(dr[int(i)] != 0, _fudge(ca, q0 + dr[int(i)], q0) - q0, 0.0)
        dproc = dproc + d
        rF = rF - ca.dot(ca.DM(p["f"]), d)
        rP = rP - ca.dot(ca.DM(p["r"]), d)
    G = np.asarray(prm["G"], float)
    # the output per region of the block (DairyNQ_), the products' floored at 0 (ProdFudge_), and its fat and protein
    q = ca.SX.zeros(n_it)
    dF = dP = ca.SX(0.0)
    sgn = -np.ones(n_it)
    sgn[iM] = 1.0                                                      # milk in, products out
    for part in prm["parts"]:
        Gs, Q0s = np.asarray(part["G"], float), np.asarray(part["Q0"], float)
        qs = DairyNQ_(ca.DM(Q0s), ca.DM(Gs), z)
        for i in range(n_it):
            if i != iM and Q0s[i] > 0 and np.any(Gs[i] != 0.0):
                # ProdFudge_ less its value at Q0 plus Q0: Q0 + G z exactly where the floor does not act
                qs[i] = (qs[i] + ProdFudge_smooth(qs[i], float(Q0s[i]))
                         - float(ProdFudge_smooth(float(Q0s[i]), float(Q0s[i]))))
        q = q + qs
        dF = dF + ca.dot(ca.DM(sgn * np.asarray(part["f"], float)), qs - ca.DM(Q0s))
        dP = dP + ca.dot(ca.DM(sgn * np.asarray(part["r"], float)), qs - ca.DM(Q0s))
    resF = FatsProtBal_(dF, rF)
    resP = FatsProtBal_(dP, rP)
    resM = (1.0 - fix) * DairyNQ_milk(ca.DM(G[iM]), z, kq, z[iM], mrhs) + fix * (z[iM] - zfix)
    res = ca.vertcat(resF, resP, resM)
    return ca.Function(name, [zt, u, kq, mrhs, fix, zfix], [res, ca.jacobian(res, u), z, q, dproc],
                       ["zt", "u", "kq", "mrhs", "fix", "zfix"], ["res", "J", "z", "q", "dproc"])


#: the block's Newton: the residual (kt of fat, protein, raw milk) at which it stops, its steps and step halvings
SOLVE_TOL, SOLVE_MAX_STEPS, SOLVE_MAX_HALVINGS = 1e-9, 100, 40


def _usable(J) -> bool:
    """A Jacobian the next Newton step can be taken with: finite and not near singular (an output floored deep below
    0 has a derivative that underflows to 0)."""
    J = np.asarray(J, float)
    return bool(np.all(np.isfinite(J))) and float(np.linalg.cond(J)) < 1e12


def solve_block(f, zt: np.ndarray, kq: float = 0.0, mrhs: float = 0.0, fix: float = 0.0, zfix: float = 0.0) -> dict:
    """The block's unknowns at the given prices: Newton steps from u = 0 until the largest residual is at most
    SOLVE_TOL, each step halved while it does not lower the largest residual or ends where the Jacobian is not usable
    (_usable). Where no output is floored the equations are linear in u and the first step solves them (the residual
    of the second evaluation is round-off). Returns {u, z, q, dproc, residual (largest absolute value of the equations
    at u), steps}."""
    args = (float(kq), float(mrhs), float(fix), float(zfix))
    u = np.zeros(3)
    out = f(zt, u, *args)
    r = np.asarray(out[0], float).ravel()
    n = 0
    while n < SOLVE_MAX_STEPS:
        try:
            du = np.linalg.solve(np.asarray(out[1], float), -r)
        except np.linalg.LinAlgError:
            du = np.linalg.lstsq(np.asarray(out[1], float), -r, rcond=None)[0]
        n += 1
        t, m0, cand = 1.0, float(np.max(np.abs(r))), None
        for _ in range(SOLVE_MAX_HALVINGS):
            c_ = f(zt, u + t * du, *args)
            rc = np.asarray(c_[0], float).ravel()
            mc = float(np.max(np.abs(rc)))
            if mc <= SOLVE_TOL or (mc < m0 and _usable(c_[1])):
                cand = c_
                break
            t *= 0.5
        if cand is None:                    # no step lowers the residual (its round-off floor): stop where it is
            break
        u, out, r = u + t * du, cand, rc
        if float(np.max(np.abs(r))) <= SOLVE_TOL:
            break
    _, _, z, q, dproc = out
    return {"u": u, "z": np.asarray(z, float).ravel(), "q": np.asarray(q, float).ravel(),
            "dproc": np.asarray(dproc, float).ravel(), "residual": float(np.max(np.abs(r))), "steps": n}
