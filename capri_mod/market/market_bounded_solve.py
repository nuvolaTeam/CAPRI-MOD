"""CAPRI's bounded market solve on the market system (arm/simu_market.gms l. 92-150: the solve, CAPRI's start bounds and
their widening, widen_bounds.gms), in its two forms after the fixed point (market.bounded_form): simu_market_widen, the
widening after the semismooth Newton on the bounded system's MCP form ("mcp"), and capri_nlp_solve, CAPRI's NLP by IPOPT
from the fixed point's equilibrium with the least-infeasibility solve and the widening where it lies outside the bounds
("capri_nlp"). Moved out of market_chain.py (30 November 2026), whose system, solvers and bounds they use.
"""
from __future__ import annotations

import numpy as np

from capri_mod.settings import current as _settings
from capri_mod.market.market_chain import (_bounds, _fudge_modes, _ipopt, _mcp_system, _newton, _phase1,  # noqa: F401
                                           residual)


def simu_market_widen(ctx, x, lbx, ubx, sgn, tol, max_iter, slope) -> tuple:
    r"""CAPRI's GAMS (arm/simu_market.gms l. 95-145):

          while ( ((m_globMarket.NumInfes > 0) and (Abs(m_globMarket.Suminfes) GT 1.E-5)) and (p_nRepeatedSolves LE 1),
        *
        *  v_prodQuant.l(RMS,"OTHO") = v_prodQuant.l(RMS,"OTHO") * uniform(0.90,1.1);


        $batinclude 'util\title.gms' "'Solve market, year %SIMY%, step '" ORD(step):0:0 "'('" CARD(STEP):0:0 "'), try # '" p_nRepeatedSolves:0:0
        *
        *
        *       --- on try # 3 during last iteration, print solution
        *
                if ( (p_nRepeatedSolves eq 1) and (ord(Step) eq card(step)), m_globMarket.solprint = 1);
        *
                SOLVE m_globMarket USING DNLP Minimizing V_dummy;

        *       abort "stop";

                if ( ord(step) eq card(step), m_globMarket.Reslim = m_globMarket.Reslim * 1.5;);

                if ( m_globMarket.suminfes gt 1.E+6,
        $include 'arm\treat_enormous_infes.gms'
                );
        *
        $batinclude 'arm\check_square.gms' %system.fn% %system.incline%


                if ( EXECERROR > 0,
                           putclose caplog "*** --- Global market model of simulation loop Nr. ", step.pos, " could not been solved - CAPRI aborted" /;
                           putclose caplog "*** --- Probably your scenario assumptions were too drastic. Try to use less dramatic changes" /;
                           putclose caplog "*** --- If that doesn't help, contact CAPRI expert" /;
                   abort "internal error");
        *
        *          --- some error in triangular part (zero iterations): try to switch it off ...
                if (m_globMarket.iterusd eq 0,
                   m_globMarket.Optfile = 103;
                else
                   m_globMarket.Optfile = 603;
                );
        *
                if ( ((m_globMarket.solvestat eq 2) or (m_globMarket.solvestat eq 3) or (p_nRepeatedSolves > 0)),
        *        --- ressource/iteration interrupt on last try or more then one solve: use pre-steps in next try again
                     p_lstIters(XXGRPS) = 100;
                );
        *
        *          --- infeasible: widen bounds
                if ( (m_globMarket.numinfes gt 0),
        *
        $batinclude 'arm\widen_bounds.gms' FULL
                );
        *
                p_nRepeatedSolves = P_nRepeatedSolves + 1;
          );

    The project's notation: x the lifted system's unknowns at the semismooth Newton's solution of the bounded MCP
    (CAPRI's first SOLVE), lbx / ubx CAPRI's start bounds (set_start_val.gms; market_bounds.capri_start_bounds), F the
    system's equations in their own units (ctx["fF"]) and Fo = F / sc x sgn the scaled, oriented ones the MCP pairs
    with x. NumInfes / SumInfes: the unknowns at a bound whose paired equation is left unmet (Fo > 0 at a lower bound,
    < 0 at an upper one, beyond the solve's tolerance tol) and the sum of |F| over them: the MCP's solution is CAPRI's
    infeasible solve, the residual left where a bound holds. While SumInfes > 1e-5 and at most market.widen_bounds_tries
    widenings (CAPRI: p_nRepeatedSolves LE 1, two solves, so one widening between them; the default 1): the bounds of
    those unknowns widened by widen_bounds.gms FULL's rules (market_bounds.widen, the unknowns named by their unmet
    equation as CAPRI's by CONOPT's marginals), the fudge rows switched on where a widened lower bound is at or below 0
    (ProdFudge_, ProcFudge_, FeedFudge_: _fudge_modes), and the MCP solved again from x at CAPRI's slope. CAPRI's
    widening after the last solve (the loop's body ends with it) is not repeated here, but its bounds are not lost in
    CAPRI: they act on the next simulation loop's solve (unload_market.gms saves the market variables with their bounds
    after each solve, load_Market.gms restores them, set_start_val.gms runs once, in prep_market.gms). With
    market.bounds_state "carried" the bounds after this widening are kept for the next solve as CAPRI's
    (market_chain._hold_bounds, market_bounds.carried_bounds); with "per_solve" CAPRI's start bounds are recomputed at
    each solve (the form until 30 November 2026, which wrote here that the last widening acts on nothing).

    Not ported: the options and the solver's own handling (Reslim, Optfile 103/603, p_lstIters, treat_enormous_infes,
    check_square), which are CONOPT's; the release of the trade flows fixed by the widening (l. 159-185), as the trade
    flows are not unknowns of the lifted system.

    Departures from CAPRI: the infeasible cells are named by the MCP's unmet equations at their bounds, not by CONOPT's
    phase-1 marginals (register DEP-50); SumInfes is measured on the lifted system's equations in their own units.

    Returns (x, ok, message suffix)."""
    from capri_mod.market.market_bounds import widen
    st = _settings()
    x0 = ctx["x0"]
    sc = ctx["sc"]
    msg = ""
    for _try in range(int(st.get("market.widen_bounds_tries"))):
        F = np.asarray(ctx["fF"](x, slope), float).ravel()
        Fo = F / sc * sgn
        free = lbx < ubx
        btol = 1e-8 * np.maximum(1.0, np.abs(x))
        atl = free & np.isfinite(lbx) & (x - lbx <= btol)
        atu = free & np.isfinite(ubx) & (ubx - x <= btol)
        infes = (atl & (Fo > tol)) | (atu & (Fo < -tol))
        num_infes = int(infes.sum())
        sum_infes = float(np.abs(F[infes]).sum())
        if num_infes == 0 or sum_infes <= 1e-5:
            break
        lam = np.where(infes, np.abs(Fo), 0.0)
        lbx, ubx, moved = widen(ctx["mm"], ctx["lay"], x, lbx, ubx, lam, tol=1e-8, base=x0)
        lbx[ctx["empty"]], ubx[ctx["empty"]] = x0[ctx["empty"]], x0[ctx["empty"]]
        ctx["bounds"] = (lbx, ubx)
        ctx["fmv"] = _fudge_modes(ctx, lbx)
        if not moved:
            msg += f"; {num_infes} unknowns held at a bound (SumInfes {sum_infes:.2e}), no bound to widen"
            break
        fP, fJP, sgn = _mcp_system(ctx, lbx, ubx)
        n = int(x0.size)
        x, ok, it, nk = _newton(fP, fJP, np.clip(x, lbx, ubx), np.arange(n), np.ones(n), tol, max_iter, slope)
        msg += (f"; {num_infes} unknowns held at a bound (SumInfes {sum_infes:.2e}): {moved} bounds widened, "
                f"semismooth Newton {'converged' if ok else 'stalled at %.1e' % nk} in {it} steps")
        if not ok:
            return x, False, msg
    return x, True, msg


def _within(x, lbx, ubx, tol=1e-9) -> int:
    """The number of unknowns of x outside [lbx, ubx] (each beyond tol x max(1, |bound|))."""
    lo = np.isfinite(lbx) & (x < lbx - tol * np.maximum(1.0, np.abs(lbx)))
    up = np.isfinite(ubx) & (x > ubx + tol * np.maximum(1.0, np.abs(ubx)))
    return int((lo | up).sum())


def capri_nlp_solve(ctx, tol, max_iter) -> tuple:
    r"""CAPRI's market solve with its bounds and their widening (arm/simu_market.gms l. 92-150; the loop's GAMS in
    simu_market_widen's docstring), from the fixed point's equilibrium x* (ctx's start), market.bounded_form
    "capri_nlp" (the project lead, 30 November 2026, 00:46: "Ok try"):

      1. x* solves CAPRI's equations (every equation of m_globMarket an equality); within CAPRI's start bounds it is a
         solution of CAPRI's NLP: IPOPT solves the NLP from x* (warm start, the zero Hessian: Newton's step on the
         equations within the bounds) and its solution is kept.
      2. Outside them CAPRI's first solve is infeasible, the equations' root being unique (an assumption: the market's
         supply, demand and Armington forms), so it is not solved: the least-infeasibility solve of the NLP under CAPRI's
         bounds (_phase1: min sum |F| plus a small proximity term, CONOPT's phase 1 reports the sum of infeasibilities;
         DEP-45's form) stands for CONOPT's infeasible point, and its bound multipliers name the bounds CAPRI widens
         (widen_bounds.gms FULL's rules, market_bounds.widen), with the fudge rows where a widened lower bound is at or
         below 0 (_fudge_modes).
      3. CAPRI's second solve (p_nRepeatedSolves LE 1; market.widen_bounds_tries): the equations' root at the widened
         bounds' fudge rows by Newton from x*; within the widened bounds, IPOPT's solve of the NLP from it is kept;
         outside, the second solve is infeasible too and CAPRI goes on with its infeasible point: the
         least-infeasibility solve at the widened bounds, kept.

    Departures from CAPRI: CONOPT's infeasible point (its phase 1 from its own path) stands as the least-infeasibility
    solve with the proximity term; the root's uniqueness is assumed (a second root inside the bounds would be CAPRI's
    solution there). Returns (x, ok, message)."""
    from capri_mod.market.market_bounds import widen
    st = _settings()
    x0 = ctx["x0"]
    lbx, ubx = _bounds(ctx)
    lbx, ubx = lbx.copy(), ubx.copy()
    lbx[ctx["empty"]], ubx[ctx["empty"]] = x0[ctx["empty"]], x0[ctx["empty"]]
    ctx["capri_nlp_confirm"] = True
    n_out = _within(x0, lbx, ubx)
    if n_out == 0:
        xs, ok, stat = _ipopt(ctx, x0, lbx, ubx, tol, max_iter)
        return xs, ok, f"CAPRI's NLP from the equilibrium, within CAPRI's bounds: IPOPT {stat}"
    msgs = [f"the equilibrium outside CAPRI's bounds in {n_out} unknowns (CAPRI's first solve infeasible)"]
    xr = x0
    xp = None
    for _try in range(int(st.get("market.widen_bounds_tries"))):
        # the least-infeasibility solve with the market's IPOPT form (market.ipopt_hessian; not the confirming form
        # of a solve from a root, whose zero Hessian and warm start suit a start at the solution only)
        xp, lam = _phase1(ctx, np.clip(xr, lbx, ubx), lbx, ubx, tol, max_iter, confirm=False)
        p1 = ctx.get("phase1_status", ("?", -1))
        lbx, ubx, moved = widen(ctx["mm"], ctx["lay"], xp, lbx, ubx, lam, base=x0)
        lbx[ctx["empty"]], ubx[ctx["empty"]] = x0[ctx["empty"]], x0[ctx["empty"]]
        ctx["bounds"] = (lbx, ubx)
        ctx["fmv"] = _fudge_modes(ctx, lbx)
        msgs.append(f"least infeasibility (IPOPT {p1[0]}, {p1[1]} iterations): {moved} bounds widened")
        if not moved:
            break
        xp = None
        # the second solve: the root of the equations as they now are (the fudge rows switched on where the widened
        # lower bounds reach 0) by Newton from x*, then CAPRI's NLP from it where it lies within the widened bounds
        xr, ok_n, it, nk = _newton(ctx["fF"], ctx["fJ"], x0, ctx["keep"], ctx["sc"], tol, max_iter, ctx["slope"])
        n_out = _within(xr, lbx, ubx) if ok_n else -1
        if n_out == 0:
            xs, ok, stat = _ipopt(ctx, xr, lbx, ubx, tol, max_iter)
            msgs.append(f"the root (Newton, {it} steps) within the widened bounds: IPOPT {stat}")
            return xs, ok, "; ".join(msgs)
        msgs.append(f"the root outside the widened bounds in {n_out} unknowns" if ok_n
                    else f"Newton on the widened system stalled at {nk:.1e}")
        if not ok_n:
            xr = x0
    # CAPRI's last solve infeasible: its infeasible point, as CAPRI goes on with it (the loop's own where no bound moved)
    if xp is None:
        xp, _ = _phase1(ctx, np.clip(xr, lbx, ubx), lbx, ubx, tol, max_iter, confirm=False)
        p1 = ctx.get("phase1_status", ("?", -1))
        msgs.append(f"least infeasibility at the widened bounds (IPOPT {p1[0]}, {p1[1]} iterations)")
    worst, _ = residual(ctx, xp)
    msgs.append(f"CAPRI's second solve infeasible: the least-infeasibility point kept (largest scaled residual "
                f"{worst:.1e})")
    return xp, True, "; ".join(msgs)
