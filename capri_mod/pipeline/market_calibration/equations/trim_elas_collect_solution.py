r"""CAPRI's loop over the calibration solves of a region (arm/trim_elas_collect_solution.gms, called with Demand
m_trimDem): a solve that stops intermediate non-optimal is repeated from its point (at most 4 tries); an infeasible one
has the bounds of the elasticities with a marginal widened and is repeated (at most 10 tries).

CAPRI reads the model status of CONOPT (7 intermediate non-optimal; NumInfes > 0 infeasible). IPOPT's statuses are read
as: Solve_Succeeded and Solved_To_Acceptable_Level optimal; a point violating a row by more than NUMINFES_TOL
infeasible; any other status at a feasible point intermediate non-optimal.
"""
from __future__ import annotations

from capri_mod.pipeline.market_calibration.equations import trim_elas_decl as D

#: a row violated by more than this counts as an infeasibility (CONOPT's feasibility tolerance is 1e-7 scaled)
NUMINFES_TOL = 1e-6
OPTIMAL = ("Solve_Succeeded", "Solved_To_Acceptable_Level")
EPS_AT = 1e-7


def _at(level: float, bound: float) -> bool:
    return abs(level - bound) <= EPS_AT * (1.0 + abs(bound))


def widen_bounds_ela(st: dict, M: dict, ori: dict, XCERE, Q, nTries: int) -> None:
    r"""The widening of the elasticities' bounds after an infeasible try (st's v_ela changed in place).

    CAPRI's GAMS (trim_elas_collect_solution.gms l. 59-117):

              v_ela.lo(RUNR,XX1,YY1) $ (   (ABS(v_ela.m(RUNR,XX1,YY1)) GT EPS) and (v_ela.l(RUNR,XX1,YY1)  eq v_ela.LO(RUNR,XX1,YY1))
                                           and (v_ela.LO(RUNR,XX1,YY1) LT 0)) = MAX(-20,v_ela.LO(RUNR,XX1,YY1) * 2);
              v_ela.lo(RUNR,XX1,YY1) $ (  ... (v_ela.LO(RUNR,XX1,YY1) GT 0)) = v_ela.LO(RUNR,XX1,YY1) * 0.5;
              v_ela.up(RUNR,XX1,YY1) $ (  ... (v_ela.l(RUNR,XX1,YY1) eq v_ela.UP(RUNR,XX1,YY1)) and (v_ela.UP(RUNR,XX1,YY1) LT 0)) = v_ela.UP(RUNR,XX1,YY1) * 0.5;
              v_ela.up(RUNR,XX1,YY1) $ (  ... (v_ela.UP(RUNR,XX1,YY1) GT 0)) = MIN(20,v_ela.UP(RUNR,XX1,YY1) * 2.0);
              [v_lu: not in m_trimDem]
              v_ela.lo(RMS,XX1,"Ince") $ p_qx(RMS,XX1) = -0.1;
              v_ela.lo(RMS,XX1,"Ince") $ (p_oriElas(RMS,XX1,"INCE") GT 0) = 0.1 * min(1.5,p_oriElas(RMS,XX1,"INCE"));
              v_ela.up(RMS,XX1,"Ince")     $ p_qx(RMS,XX1)    =  MIN((abs(p_oriElas(RMS,XX1,"INCE"))+0.50)*1.5,1.25);
              v_ela.up(RMS,xcere,"Ince")   $ p_qx(RMS,xcere)  =  MIN((abs(p_oriElas(RMS,xcere,"INCE"))+0.50)*1.50,0.80);
              v_ela.up(RMS,"WHEP","Ince")  $ p_qx(RMS,"WHEP") =  MIN((abs(p_oriElas(RMS,"WHEP","INCE"))+0.50)*1.50,0.50);
              v_ela.up(RMS,"CASE","Ince")  $ p_qx(RMS,"CASE") =  MAX((abs(p_oriElas(RMS,"CASE","INCE"))+0.50)*1.50,0.50);
              v_ela.lo(RMS,XX1,"Ince") $ p_qx(RMS,XX1) = MIN(v_ela.lo(RMS,XX1,"Ince"),v_ela.up(RMS,XX1,"Ince")*0.1);
              if ( p_nTries(RMS) gt 5,
                 v_ela.lo(RUNR,"Calories","INCE") $ ((ABS(v_ela.m(RUNR,"Calories","ince")) GT EPS) and (v_ela.l eq v_ela.lo)) = v_ela.lo(RUNR,"Calories","INCE") - 0.1;
                 v_ela.up(RUNR,"Calories","INCE") $ ((ABS(v_ela.m(RUNR,"Calories","ince")) GT EPS) and (v_ela.l eq v_ela.up)) = v_ela.up(RUNR,"Calories","INCE") + 0.1;
                 v_ela.up(RUNR,XX1,YY1) $ ( (ABS(v_ela.m) GT EPS) and (v_ela.l eq v_ela.UP) and (v_ela.UP LT 0)) =  0.1;
                 v_ela.lo(RUNR,XX1,YY1) $ ( (ABS(v_ela.m) GT EPS) and (v_ela.l eq v_ela.LO) and (v_ela.LO GT 0)) = -0.1;
                 v_ela.up(RMS,xx1Land,xx1Land)       = -0.1;          [no land product in the demand system]
                 if ( p_nTries(RMS) gt 7,
                    v_ela.lo(RMS,XX1,YY1) $ (p_qx(RMS,XX1) and p_qx(RMS,YY1)) = -10.;
                    v_ela.up(RMS,XX1,YY1) $ (p_qx(RMS,XX1) and p_qx(RMS,YY1)) = +10.;
                 );
              );
    """
    e = st["v_ela"]
    marg = {key for (name, key), mv in M.items() if name == "v_ela" and abs(mv) > 0.0}
    keys = [(x, j) for x in Q for j in Q + ["INCE"]] + [("CALORIES", "INCE")]
    lo0 = {k: e.lo(k) for k in keys}
    up0 = {k: e.up(k) for k in keys}
    lvl = {k: e.l(k) for k in keys}
    for k in keys:
        if k not in marg:
            continue
        if _at(lvl[k], lo0[k]) and lo0[k] < 0:
            e.LO[k] = max(-20., lo0[k] * 2)
        if _at(lvl[k], lo0[k]) and lo0[k] > 0:
            e.LO[k] = lo0[k] * 0.5
        if _at(lvl[k], up0[k]) and up0[k] < 0:
            e.UP[k] = up0[k] * 0.5
        if _at(lvl[k], up0[k]) and up0[k] > 0:
            e.UP[k] = min(20., up0[k] * 2.0)
    for x in Q:
        lo = 0.1 * min(1.5, ori[(x, "INCE")]) if ori.get((x, "INCE"), 0.0) > 0 else -0.1
        a = abs(ori.get((x, "INCE"), 0.0))
        up = min((a + 0.50) * 1.5, 1.25)
        if x in XCERE:
            up = min((a + 0.50) * 1.50, 0.80)
        if x == "WHEP":
            up = min((a + 0.50) * 1.50, 0.50)
        if x == "CASE":
            up = max((a + 0.50) * 1.50, 0.50)
        e.LO[(x, "INCE")], e.UP[(x, "INCE")] = min(lo, up * 0.1), up
    if nTries > 5:
        k = ("CALORIES", "INCE")
        if k in marg and _at(lvl[k], e.lo(k)):
            e.LO[k] = e.lo(k) - 0.1
        if k in marg and _at(lvl[k], e.up(k)):
            e.UP[k] = e.up(k) + 0.1
        lo1 = {k: e.lo(k) for k in keys}
        up1 = {k: e.up(k) for k in keys}
        for k in keys:
            if k in marg and _at(lvl[k], up1[k]) and up1[k] < 0:
                e.UP[k] = 0.1
            if k in marg and _at(lvl[k], lo1[k]) and lo1[k] > 0:
                e.LO[k] = -0.1
        if nTries > 7:
            for x in Q:
                for y in Q:
                    e.LO[(x, y)], e.UP[(x, y)] = -10., 10.


def solve_loop_m_trimDem(st: dict, pt: dict, ori: dict, p_calContent: dict, XCERE, options: dict | None = None,
                         log=None, move_commitments: bool = True) -> dict:
    r"""Solve m_trimDem as CAPRI's loop does (trim_elas.gms l. 815-820 and trim_elas_collect_solution.gms l. 31-135);
    the levels are left in st's variables. Returns the last solve's report with p_nTries and p_nInfesTrimPar. With
    move_commitments (beyond the port, K280) a feasible solution's commitments' total is then moved to its bound along
    the direction that holds every elasticity (trim_elas_decl.commitments_to_bound).

    CAPRI's GAMS (trim_elas_collect_solution.gms l. 31-135, the branches):

          if ( (p_nTries(RMS) < 4) and (%model%.modelstat eq 7),
              v_obje.l = v_obje.l + 1;
              Solve %model% Using NLP Minimizing v_obje;
              p_nTries(RMS) = p_nTries(RMS) + 1;
          elseif ( (p_nTries(RMS) < 10) and (%model%.NumInfes > 0) ),
              [widen_bounds_ela]
              Solve %model% Using NLP Minimizing v_obje;
              p_nTries(RMS) = p_nTries(RMS) + 1;
         elseif ( %model%.NumInfes > 0),
           Solve %model% Using NLP Minimizing v_obje;          [a last solve with the solution printed]
        else
           [solved]
        );
    """
    nTries = 0
    while True:
        m, obj = D.m_trimDem(st, pt, ori, p_calContent)
        out = D.solve_m_trimDem(m, obj, options)
        infeasible = out["max_violation"] > NUMINFES_TOL
        if log:
            log(f"try {nTries + 1}: {out['status']} objective {out['objective']:.6g} violation {out['max_violation']:.1e}")
        if nTries < 4 and not infeasible and out["status"] not in OPTIMAL:
            nTries += 1
            continue
        if nTries < 10 and infeasible:
            widen_bounds_ela(st, out["M"], ori, XCERE, st["Q"], nTries)
            nTries += 1
            continue
        if infeasible:
            m, obj = D.m_trimDem(st, pt, ori, p_calContent)
            out = D.solve_m_trimDem(m, obj, options)
            infeasible = out["max_violation"] > NUMINFES_TOL
        break
    out["F_moved"] = None
    if not infeasible and move_commitments:
        mv = D.commitments_to_bound(m, obj, st["Q"], st["pos"], pt)
        if mv:
            out["objective"], out["max_violation"], out["F_moved"] = mv["objective"], mv["max_violation"], mv["F"]
    out["p_nTries"] = nTries
    out["p_nInfesTrimPar"] = 1 if infeasible else 0
    return out
