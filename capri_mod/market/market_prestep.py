"""CAPRI's market pre-steps: the market model solved for groups of products, each with the prices and quantities of
every other product fixed, before the full solve (arm/simu_prestep.gms, arm/process_solution.gms,
arm/set_prestep_bounds.gms, arm/refix_bounds.gms; KB plans/MARKET_PRESTEP_PORT_2026-12-05.md).

CAPRI includes simu_prestep.gms before every full market solve of a simulation step (arm/simu_market.gms l. 43-47).
Each pre-solve is a square sub-model: the group's equations with the group's variables free and every other product's
fixed at its level (simu_prestep.gms l. 146-220: .FX with HOLDFIXED 1, market_model.gms l. 4381), solved and refixed
at its new levels for the next group (refix_bounds.gms): a block Gauss-Seidel by product group, "a kind of mimicking
the search behaviour of an NLP solver" (its header). The groups are CAPRI's XXGRP_XX (arm/arm_sets.gms l. 515-563,
679-680; capri_data/codes/capri/XXGRP_XX.csv, XXGRP.csv): every single product, a seed with its oil and cake, the
intermediate groups XCERE, XREST, XOILS, XFRVG, XMEAT, XMILK, the top groups XFULL, XFPRO, XANIM, land XLAND and feed
energy XFEDE; MILK with any group holding a dairy product (simu_prestep.gms l. 282-283).

Here a group's sub-model is the lifted market system's (capri_mod/market/market_system_ad.py) unknowns of its products
with their paired equations (each unknown block has the equation block of the same size and order: bal with r_c, trq
with the quotas' sigmas, PAdef with PA, Sdef and Ddef with S and D per column, Ldef with the lifted use cells, yani
with ry, dairyE / dairyW with uE / uW, feed with fede, land with dr), every other unknown held at its value, solved by
the chain's Newton (market_chain._newton) on that index set.

Departures from CAPRI:
- CAPRI's "needs another pre-step" is p_lstIters >= 60 in absolute value, a time: its CONOPT solve's seconds x 8 at
  CAPRI's reference speed (7.5 s or more), or 70 where the sub-model stayed infeasible (process_solution.gms l. 34-58).
  A time depends on the machine; here a group needs another round (60) where its Newton needed more than
  market.prestep_steps steps, 70 where it did not converge (CAPRI's infeasible case), 0 otherwise. CAPRI's -60 for a
  solve without iterations (a CONOPT failure in its triangular part, then another option file) has no counterpart: a
  group already at its solution is solved (0).
- CAPRI starts a year's first step, and a step whose previous market took more than 60 s (at its reference speed), with
  the single products (l. 64-112); here the run's first pre-stepped market solve starts with the single products and
  the later ones with the groups. The groups' exclusion after a pre-step phase under 120 s (l. 87-88) is taken as if
  it held.
- The pre-steps run before the market system's solve from a start (market.solver "chain" or "ipopt", the solver
  battery), not before the bounded check after the fixed point (its start is the fixed point's equilibrium: the fixed
  point, a Gauss-Seidel by commodity of its own, is the pre-solve there).
- CAPRI widens the bounds of an infeasible pre-solve (widen_bounds.gms PRESTEP); the Newton here has no bounds.
- Biofuels count as endogenous (p_endoBioMarket): the model's market has BIOE and BIOD as traded commodities.

Beyond CAPRI (market.prestep_retry, the project lead's "ok", 5 December 2026 23:12): where the full solve after the
pre-steps fails, the same method again from the start without them (solve_after_prestep). CAPRI's own retries after a
failed full solve are other CONOPT option files and widened bounds (arm/simu_market.gms); it never solves again without
its pre-steps. The retry acts only after CAPRI's way failed, so a solution CAPRI's way finds is never replaced (the
battery's milk -40%: unsolved after the pre-steps, solved without them; KNOWN_ISSUES K231).
"""
from __future__ import annotations

import math
import time

import numpy as np

#: the top groups and their intermediate groups (simu_prestep.gms l. 115-120, 490-512)
TOP_GROUPS = {"XFULL": ("XCERE", "XREST"), "XANIM": ("XMEAT", "XMILK", "XYANI"), "XFPRO": ("XOILS", "XFRVG")}


def _round(v: float) -> int:
    """GAMS's round(x): to the nearest integer, halves away from zero."""
    return int(math.floor(abs(v) + 0.5)) * (1 if v >= 0 else -1)


def _sign(v: float) -> float:
    return 0.0 if v == 0 else math.copysign(1.0, v)


def p_lstIters_solved(steps: int, converged: bool, k_steps: int) -> float:
    r"""p_lstIters(XXGRPS) after a group's pre-solve: >= 60 in absolute value, the group needs another pre-step.

    CAPRI's GAMS (arm/process_solution.gms l. 41-44):

          p_lstIters(XXGRPS) = m_globMarket.resUsd * 8 * (100/%procSpeedRelative%)
                                    $ (m_globMarket.resUsd gt 1.0*100/%procSpeedRelative%);
          if ( m_globMarket.iterusd eq 0, p_lstIters(XXGRPS) = -60);

    and, where the sub-model stayed infeasible (l. 68-73: its sum of infeasibilities above max(1e-9, min(1e-6,
    10**(round[10/15*%maxPreSteps%-step.pos]*6/9)))), 70 * sign(p_lstIters(XXGRPS)+1).

    Departures from CAPRI: the solve's Newton steps for its seconds (60 above market.prestep_steps steps, else 0); not
    converged for infeasible (70 x sign(0 + 1) = 70); no -60 (the module's docstring)."""
    if not converged:
        return 70.0
    return 60.0 if steps > k_steps else 0.0


def XXGRPS_at_start(step: int, M: int, lst: dict, XXGRP: list, singles: list, seeds: list, grp_xx: list,
                    cak: set, oil: set) -> set:
    r"""XXGRPS, the groups to pre-solve at the start of a market solve's pre-steps, and their p_lstIters (lst, changed
    in place); the groups from the run's second pre-stepped solve on, else the single products.

    CAPRI's GAMS (arm/simu_prestep.gms l. 73-125):

           XXGRPS(XXGRP)     = YES;
           p_lstIters(XXGRPS) $ (   step.pos le round[4/15 * %maxPreSteps%]) = 60 ;
           p_lstIters(XXGRPS) $ (   (ABS(p_lstIters(XXGRPS)) GE 60 )) = 70 * sign(p_lstIters(XXGRPS));
           XXGRPS(SED)   $ (ABS(p_lstIters(SED)) EQ 70) = YES;
           XXGRPS(XXGRP) $ ( (abs(p_lstIters(XXGRP)) lt 60) and  (p_timElap("%SIMY%",STEP-1,"PreStepMarket") le 120)) = NO;
           XXGRPS(XX)    $ ( (abs(p_lstIters(XX))    lt 60) and  (p_timElap("%SIMY%",STEP-1,"PreStepMarket") le 120)) = NO;
           XXGRPS("XOILS")   $ SUM(XXGRP_XX("XOILS",SED) $ (p_lstIters(SED) EQ 70),1) = NO;
           p_lstIters("XOILS") $ SUM(XXGRP_XX("XOILS",SED) $ (p_lstIters(SED) EQ 70),1) = -1;
        else
           XXGRPS(XX)       = YES;
           XXGRPS(XXBIOF)   $ (not p_endoBioMarket) = NO;
           XXGRPS(CAK)      = NO;
           XXGRPS(OIL)      = NO;
           XXGRPS("MILK")   = NO;
           XXGRPS(XXGRP)    = NO;
           p_lstIters(XXGRP)  = -1;
           p_lstIters(XXGRPS) = 60;
        );
        XXGRPS("XFULL") $ ( XXGRPS("XCERE") or XXGRPS("XREST")  )                     = NO;
        XXGRPS("XANIM") $ ( XXGRPS("XMEAT") or XXGRPS("XMILK")  )                     = NO;
        XXGRPS("XFPRO") $ ( XXGRPS("XOILS")  or XXGRPS("XFRVG")  )  = NO;
        p_hasPrestep = YES $ SUM(XXGRPS $ (ABS(p_lstIters(XXGRPS)) GE 60), 1);

    after the condition of l. 64-70 (the previous step's market within 60 s at CAPRI's reference speed and not the
    first step, or a step past round(3/15 maxPreSteps)).

    Departures from CAPRI: the condition of l. 64-70 as step > 1 and the 120 s conditions of l. 87-88 as true (the
    module's docstring); biofuels endogenous (p_endoBioMarket)."""
    R = lambda f: _round(f * M)                                            # noqa: E731
    L = lambda g: float(lst.get(g, 0.0))                                   # noqa: E731
    if step > 1:
        xxgrps = set(XXGRP)
        if step <= R(4 / 15):
            for g in xxgrps:
                lst[g] = 60.0
        for g in xxgrps:
            if abs(L(g)) >= 60:
                lst[g] = 70.0 * _sign(L(g))
        xxgrps |= {s for s in seeds if abs(L(s)) == 70}
        xxgrps -= {g for g in list(xxgrps) if abs(L(g)) < 60}
        if any(L(s) == 70 for g, s in grp_xx if g == "XOILS" and s in seeds):
            xxgrps.discard("XOILS")
            lst["XOILS"] = -1.0
    else:
        xxgrps = {c for c in singles if c not in cak and c not in oil and c != "MILK"}
        for g in XXGRP:
            lst[g] = -1.0
        for g in xxgrps:
            lst[g] = 60.0
    for top, mids in TOP_GROUPS.items():
        if any(m in xxgrps for m in mids):
            xxgrps.discard(top)
    return xxgrps


def XXGRPS_after_round(ps: int, M: int, lst: dict, xxgrps: set, lst_prestep: int, XXGRP: list, singles: list,
                       grp_xx: list, present: set) -> int:
    r"""The update after a pre-step round ps: p_lstIters (lst) and XXGRPS (xxgrps) changed in place; p_lstPreStep
    returned (-1 groups left, 1 the last pre-step with the top groups, 0 done). present: the groups the model's market
    has (the others ignored).

    CAPRI's GAMS (arm/simu_prestep.gms l. 455-554):

        p_lstIters(XX)      $ ( ord(prestep) ge round[6/15*%maxPresteps%]) = 0;
        XXGRPS(XX)       $ (ABS(p_lstIters(XX)) LT 60)  = NO;
        p_lstIters(XXGRP)  $ ( (NOT SUM(XXGRP_XX(XXGRP,XX) $ ( ABS(p_lstIters(XX)) GE 60),1)) $ (p_lstIters(XXGRP) eq -1)
                                   $ (NOT (SAMEAS(XXGRP,"XFULL") or SAMEAS(XXGRP,"XFPRO") or SAMEAS(XXGRP,"XANIM")  ))) = 60;
        p_lstIters(XXGRP)  $ (   SUM(XXGRP1 $ ( (ABS(p_lstIters(XXGRP1)) GE 60) $ (Ord(PreStep) ge round[10/15*%maxPreSteps%])), 1)
                               $ ( SAMEAS(XXGRP,"XFULL") or SAMEAS(XXGRP,"XANIM") or SAMEAS(XXGRP,"XFPRO") ) )
               = 70 * ( 1 $ (p_lstIters(XXGRP) eq -1) + SIGN(p_lstIters(XXGRP)+1) $ (p_lstIters(XXGRP) ne -1) ) ;
        XXGRPS(XXGRP) = YES $ ( ABS(p_lstIters(XXGRP)) GE 60 );
        XXGRPS("XCERE") $ XXGRPS("XFULL")  = NO;
        XXGRPS("XREST") $ XXGRPS("XFULL")  = NO;
        XXGRPS("XMEAT") $ XXGRPS("XANIM")  = NO;
        XXGRPS("XMILK") $ XXGRPS("XANIM")  = NO;
        XXGRPS("XYANI") $ XXGRPS("XANIM")  = NO;
        XXGRPS("XOILS") $ XXGRPS("XFPRO")  = NO;
        XXGRPS("XFRVG") $ XXGRPS("XFPRO")  = NO;
        XXGRPS("XFULL") $ ( (XXGRPS("XCERE")  or XXGRPS("XREST")  ) $ (Ord(PreStep) lt round[7/15*%maxPresteps%]) )  = NO;
        XXGRPS("XANIM") $ ( (XXGRPS("XMEAT")  or XXGRPS("XMILK")  ) $ (Ord(PreStep) lt round[7/15*%maxPresteps%]) )  = NO;
        XXGRPS("XFPRO") $ ( (XXGRPS("XOILS")  or XXGRPS("XFRVG")  ) $ (Ord(PreStep) lt round[7/15*%maxPresteps%]) )  = NO;
        p_lstPreStep $ ( (CARD(XXGRPS) eq 0) $ (p_lstPreStep eq 1)) = 0;
        p_lstPreStep $ ( (CARD(XXGRPS) eq 0) $ (p_lstPreStep eq -1)) = 1;
        p_lstPreStep $ (CARD(XXGRPS) ne 0)  = -1;
        p_lstPreStep $ ( (card(XXGRPS) ne 0) $ (ord(preStep) ge round[10/15*%maxPresteps%]) ) = 1;
        p_lstIters(XXGRP) $ ( (CARD(XXGRPS) eq 0)
                                $ ( SAMEAS(XXGRP,"XFULL") or SAMEAS(XXGRP,"XANIM") or SAMEAS(XXGRP,"XFPRO") )
                                $ (p_lstPreStep eq 1) $ ( (ABS(p_lstIters(XXGRP)) ge 25) or (ord(prestep) gt 1))) = 70;
        if ( (preStep.pos ge round[3/15 * %maxPreSteps%]) or (p_lstPreStep eq 1), m_globMarket.bratio = 0.10);
        XXGRPS(XXGRP) $ (ABS(p_lstIters(XXGRP)) GE 60) = YES;
        XXGRPS("XFULL") $ ( (XXGRPS("XCERE")  or XXGRPS("XREST") ) $ ((Ord(PreStep) lt round[7/15*%maxPresteps%]) $ (p_lstPreStep ne 1)))  = NO;
        XXGRPS("XANIM") $ ( (XXGRPS("XMEAT")  or XXGRPS("XMILK") ) $ ((Ord(PreStep) lt round[7/15*%maxPresteps%]) $ (p_lstPreStep ne 1)))  = NO;
        XXGRPS("XFPRO") $ ( (XXGRPS("XOILS")  or XXGRPS("XFRVG") ) $ ((Ord(PreStep) lt round[7/15*%maxPresteps%]) $ (p_lstPreStep ne 1)))  = NO;
        XXGRPS("XCERE") $ XXGRPS("XFULL")  = NO;
        XXGRPS("XREST") $ XXGRPS("XFULL")  = NO;
        XXGRPS("XMEAT") $ XXGRPS("XANIM")  = NO;
        XXGRPS("XMILK") $ XXGRPS("XANIM")  = NO;
        XXGRPS("XYANI") $ XXGRPS("XANIM")  = NO;
        XXGRPS("XOILS") $ XXGRPS("XFPRO")  = NO;
        XXGRPS("XFRVG") $ XXGRPS("XFPRO")  = NO;
        XXGRPS("XFEDE") $ sum(XXGRPS $ ( p_lstIters(XXGRPS) GE 60),1) = YES;
        XXGRPS("XLAND") $ sum(XXGRPS $ ( p_lstIters(XXGRPS) GE 60),1) = YES;
        p_lstIters("XFEDE") $ XXGRPS("XFEDE") = 60;
        p_lstIters("XLAND") $ XXGRPS("XLAND") = 60;
        XXGRPS(XXBIOF)   $ (not p_endoBioMarket) = NO;

    Departures from CAPRI: none (m_globMarket.bratio, CONOPT's basis, has no counterpart)."""
    R = lambda f: _round(f * M)                                            # noqa: E731
    L = lambda g: float(lst.get(g, 0.0))                                   # noqa: E731
    if ps >= R(6 / 15):
        for c in singles:
            lst[c] = 0.0
    xxgrps.difference_update({c for c in singles if abs(L(c)) < 60})
    for g in XXGRP:
        if g not in TOP_GROUPS and L(g) == -1 and not any(
                abs(L(c)) >= 60 for gg, c in grp_xx if gg == g and c in present):
            lst[g] = 60.0
    if ps >= R(10 / 15) and any(abs(L(g)) >= 60 for g in xxgrps):
        for top in TOP_GROUPS:
            if top in present:
                lst[top] = 70.0 * (1.0 if L(top) == -1 else _sign(L(top) + 1.0))
    for g in XXGRP:                                                        # = YES $ (...): membership reset
        if abs(L(g)) >= 60:
            xxgrps.add(g)
        else:
            xxgrps.discard(g)
    for top, mids in TOP_GROUPS.items():
        if top in xxgrps:
            xxgrps.difference_update(mids)
    for top, mids in TOP_GROUPS.items():
        if any(m in xxgrps for m in mids) and ps < R(7 / 15):
            xxgrps.discard(top)
    if not xxgrps and lst_prestep == 1:
        lst_prestep = 0
    if not xxgrps and lst_prestep == -1:
        lst_prestep = 1
    if xxgrps:
        lst_prestep = -1
    if xxgrps and ps >= R(10 / 15):
        lst_prestep = 1
    if not xxgrps and lst_prestep == 1:
        for top in TOP_GROUPS:
            if top in present and (abs(L(top)) >= 25 or ps > 1):
                lst[top] = 70.0
    xxgrps.update({g for g in XXGRP if abs(L(g)) >= 60})
    for top, mids in TOP_GROUPS.items():
        if any(m in xxgrps for m in mids) and ps < R(7 / 15) and lst_prestep != 1:
            xxgrps.discard(top)
    for top, mids in TOP_GROUPS.items():
        if top in xxgrps:
            xxgrps.difference_update(mids)
    if any(L(g) >= 60 for g in xxgrps):
        for g in ("XFEDE", "XLAND"):
            if g in present:
                xxgrps.add(g)
                lst[g] = 60.0
    return lst_prestep


def group_index(lay: dict, bilat: list, commodity_capri: dict, grp_xx: list) -> dict:
    """{group: (unknowns' indices without the dairy blocks' fat and protein, the fat and protein ones, the number of
    dairy products)} of the lifted system for CAPRI's groups (XXGRP_XX pairs (group, CAPRI product)): a product's
    unknowns are its price ratios r_c, its quotas' sigmas, its Armington ratios, its supply and use per region and its
    lifted use cells; MILK's its supply and use and the dairy blocks' raw milk unknowns (the third of each region's
    three), with any group holding a dairy product; the dairy blocks' fat and protein unknowns are returned apart (CAPRI fixes their prices where a pre-solve
    holds at most one dairy product in the early pre-steps, set_prestep_bounds.gms l. 28-29); XMEAT and XANIM the
    young-animal prices ry; XFEDE fede; XLAND the land markets' dr. A group without a product of the model's market is
    left out."""
    off, o = {}, 0
    for name, n in lay["x"]:
        off[name] = (o, o + n)
        o += n
    cols, regions = list(lay["cols"]), list(lay["regions"])
    nR = len(regions)
    ci = {c: j for j, c in enumerate(cols)}
    to_model = {}
    for m, c in commodity_capri.items():
        to_model.setdefault(c, []).append(m)
    for c in cols:
        to_model.setdefault(c, [c] if c not in commodity_capri else to_model.get(c, []))
    lift = list(lay.get("lift_cells") or ())
    bpos = {c: k for k, c in enumerate(bilat)}

    def rng(name, a=None, b=None):
        if name not in off:
            return []
        lo, hi = off[name]
        return list(range(lo if a is None else lo + a, hi if b is None else lo + b))

    def of_column(c):
        out = []
        j = ci[c]
        for blk in ("S", "D"):
            if blk in off:
                out += [off[blk][0] + j * nR + i for i in range(nR)]
        if "L" in off:
            out += [off["L"][0] + k for k, cell in enumerate(lift) if cell[2] == j]
        return out

    def of_product(m):
        out = []
        if m in bpos:
            out += rng("r_" + m) + rng("sB_" + m) + rng("sW_" + m) + rng("PA", bpos[m] * nR, (bpos[m] + 1) * nR)
        if m in ci:
            out += of_column(m)
        return out

    milk_u = [k for nm in ("uE", "uW") if nm in off for k in range(off[nm][0] + 2, off[nm][1], 3)]
    fatprot_u = [k for nm in ("uE", "uW") if nm in off for k in range(*off[nm]) if (k - off[nm][0]) % 3 != 2]
    from capri_mod.data.definitions import capri_set
    mlk = {c.upper() for c in capri_set("MLK")}
    groups = {}
    members = {}
    for g, xx in grp_xx:
        members.setdefault(g, []).append(xx)
    for g, xxs in members.items():
        idx, dairy = [], 0
        for xx in xxs:
            if xx == "MILK":
                continue
            for m in to_model.get(xx, []):
                idx += of_product(m)
            if xx in mlk and to_model.get(xx):
                dairy += 1
        if g in ("XMEAT", "XANIM"):
            idx += rng("ry")
        if g == "XFEDE":
            idx += rng("fede")
        if g == "XLAND":
            idx += rng("dr")
        if dairy or "MILK" in xxs and any(x in mlk for x in xxs if x != "MILK"):
            idx += of_column("MILK") if "MILK" in ci else []
            idx += milk_u
        if not idx:
            continue
        groups[g] = (np.array(sorted(set(idx)), dtype=int), np.array(fatprot_u if dairy else [], dtype=int), dairy)
    return groups


def _solve_group(ctx, x, idx, tol, max_iter):
    """A group's pre-solve: the chain's Newton on the group's unknowns and their paired equations (those kept by the
    system: ctx["keep"]), every other unknown held; (x, steps, converged)."""
    from capri_mod.market.market_chain import _newton
    keep = np.intersect1d(np.asarray(ctx["keep"], int), idx)
    if not keep.size:
        return x, 0, True
    xs, ok, it, _nk = _newton(ctx["fF"], ctx["fJ"], x, keep, ctx["sc"], tol, max_iter, ctx["slope"])
    return (xs if np.all(np.isfinite(xs)) else x), int(it), bool(ok)


def prestep(ctx, x0, state: dict, settings) -> tuple:
    """CAPRI's pre-steps before the full market solve from x0 (arm/simu_prestep.gms): the groups to solve at the start
    (XXGRPS_at_start), then up to %maxPreSteps% rounds (market.prestep_max; l. 222-306: LOOP(PreStep, LOOP(XXGRPS $
    (ABS(p_lstIters(XXGRPS)) GE 60), the group's sub-model solved and processed, process_solution.gms)), each followed
    by the update of XXGRPS_after_round; (x, report). state: the run's pre-step state across its market solves (CAPRI's
    p_lstIters by group and the step count), changed in place. The dairy blocks' fat and protein prices held in a
    pre-solve with at most one dairy product in the rounds up to round(6/15 maxPreSteps) (set_prestep_bounds.gms
    l. 28-29). The rounds stop where no group needs a solve (CAPRI's loop runs its remaining rounds without one)."""
    from capri_mod.data.definitions import COMMODITY_CAPRI_CODE, capri_pairs, capri_set
    M = int(settings.get("market.prestep_max"))
    k_steps = int(settings.get("market.prestep_steps"))
    tol = float(settings.get("market.chain_tol"))
    max_iter = int(settings.get("market.chain_max_iter"))
    lay, mm = ctx["lay"], ctx["mm"]
    grp_xx = list(capri_pairs("XXGRP_XX"))
    groups = group_index(lay, list(mm.par.bilat), dict(COMMODITY_CAPRI_CODE), grp_xx)
    XXGRP = [g for g in capri_set("XXGRP") if g in groups]
    singles = [c for c in capri_set("XX") if c in groups]
    order = singles + XXGRP                       # CAPRI's loop over XXGRPS: the products' labels, then the groups'
    seeds = [c for c in capri_set("SED") if c in groups]
    lst = state.setdefault("p_lstIters", {})
    state["step"] = step = int(state.get("step", 0)) + 1
    xxgrps = XXGRPS_at_start(step, M, lst, XXGRP, singles, seeds, grp_xx, set(capri_set("CAK")), set(capri_set("OIL")))
    report = {"step": step, "start": "groups" if step > 1 else "single products", "rounds": []}
    x = np.asarray(x0, float).copy()
    if not any(abs(float(lst.get(g, 0.0))) >= 60 for g in xxgrps):        # p_hasPrestep
        return x, report
    lst_prestep = -1
    for ps in range(1, M + 1):
        done = []
        for g in [g for g in order if g in xxgrps and abs(float(lst.get(g, 0.0))) >= 60]:
            idx, fp, ndairy = groups[g]
            if fp.size and not (ndairy <= 1 and ps <= _round(6 / 15 * M)):
                idx = np.union1d(idx, fp)
            x, it, ok = _solve_group(ctx, x, idx, tol, max_iter)
            lst[g] = p_lstIters_solved(it, ok, k_steps)
            done.append((g, it, ok))
        report["rounds"].append(done)
        lst_prestep = XXGRPS_after_round(ps, M, lst, xxgrps, lst_prestep, XXGRP, singles, grp_xx, set(groups))
        if not any(abs(float(lst.get(g, 0.0))) >= 60 for g in xxgrps):
            break
    return x, report


def solve_after_prestep(ctx, method: str, st, solve_body) -> tuple:
    """CAPRI's pre-steps (prestep) from ctx["x0"], then solve_body(ctx, method) from their end (market_chain._solve);
    where that fails and market.prestep_retry holds, solve_body again from the start without the pre-steps (beyond
    CAPRI: the module's docstring), its result taken where it converges. The run's pre-step state is carried on the
    market module (mm.sv.prestep_state); ctx["prestep_report"] holds the pre-steps' rounds and the retry's outcome
    ("retry": None, or (converged, message)). (x, ok, message)."""
    mm_ = ctx["mm"]
    state = mm_.sv.prestep_state if isinstance(getattr(mm_.sv, "prestep_state", None), dict) else {}
    x_start = np.asarray(ctx["x0"], float).copy()
    held = {k: ctx.get(k) for k in ("bounds", "fmv")}        # a widening writes them into ctx: the retry's are the start's
    held = {k: (None if v is None else (tuple(a.copy() for a in v) if isinstance(v, tuple) else v.copy()))
            for k, v in held.items()}
    t_ = time.time()
    x_, rep = prestep(ctx, x_start, state, st)
    mm_.sv.prestep_state = state
    ctx["x0"], ctx["prestepped"] = x_, True
    rep["seconds"], rep["retry"] = time.time() - t_, None
    ctx["prestep_report"] = rep
    n_ = sum(len(r) for r in rep["rounds"])
    print(f"    market pre-steps (CAPRI's simu_prestep.gms): {rep['start']}, {len(rep['rounds'])} rounds, {n_} group "
          f"solves, {rep['seconds']:.1f} s", flush=True)
    x, ok, msg = solve_body(ctx, method)
    if ok or not bool(st.get("market.prestep_retry")):
        return x, ok, msg
    x_pre = ctx["x0"]
    ctx["x0"] = x_start
    for k, v in held.items():
        if v is None:
            ctx.pop(k, None)
        else:
            ctx[k] = v
    x2, ok2, msg2 = solve_body(ctx, method)
    rep["retry"] = (bool(ok2), msg2)
    print(f"    market solve again without the pre-steps (market.prestep_retry): {msg2}", flush=True)
    msg = f"{msg}; again without the pre-steps (market.prestep_retry): {msg2}"
    if ok2:
        return x2, True, msg
    ctx["x0"] = x_pre                                         # both failed: the pre-steps' start, CAPRI's way, kept
    return x, False, msg

