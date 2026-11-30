"""The first step of the port of CAPRI's bounds, their widening and the fudge equations (docs/dev/MARKET_BOUNDS_PLAN.md): CAPRI's bounds on the market model's variables at the start of a
market solve (arm/set_start_val.gms), for the unknowns of the whole-market system's lifted form (market_system_ad.market_system(...,
lifted=True)).

CAPRI's factors (arm/market_model.gms l. 322-326): P_lowLimitFactQuant 1e-5, p_uppLimitFactQuant 1e3,
P_lowLimitFactPrice 0.1, p_uppLimitFactPrice 10. Per unknown, with L its level at the start (the previous solve's
solution, as CAPRI's .L):

  r_c   v_marketPrice(RM, c) / PMrk: 0.1 x PMrk to 10 x PMrk (set_start_val.gms l. 527-528; the bound is on the
        calibration point's DATA PMrk, so the ratio's is 0.1 to 10); a region without a market price in CAPRI's data
        (pmrk_data false) has its price fixed (CAPRI: v_marketPrice.fx = 0, l. 525)
  sB/sW the quotas' sigmas: 0 to 1 (a sigmoid's range)
  PA    v_arm1Price(RM, c): 0.1 x L to max(1000, L) x 10 (l. 754-755, L in EUR/t); fixed where the region has no
        Armington quantity (v_arm1Price.FX = DATA arm1P where v_arm1Quant.L is 0, l. 756): the ratio held at its start
  D     v_arm1Quant(RM, c): min(1e-6, L x 1e-5) to max(1, L) x 1e3 (l. 418-419); fixed at 0 where L is 0 (l. 408)
  S     v_prodQuant(RM, c): CAPRI bounds it per behavioural region (RMS) and sums the bounds to the market region
        (l. 101-108, 148-149): here on the market region's own level, max(1e-8, min(1e-6, |L| x 1e-5)) to
        max(1, |L|) x 1e3 (the sum over CAPRI's RMS differs by the per-region minima: at most n_RMS x 1e-6 below and
        1e3 per RMS of less than 1 kt above; to be replaced by the RMS sum where the model holds the RMS levels); a
        negative level: -max(1, L) x 1e3 (l. 105-106; the young animals are not market commodities here)
  L     the lifted processing and non-EU feed cells (market_system(..., lift_use=True), layout["lift_cells"], each
        with its calibration-point level b): processing v_procQuant b x 1e-5 to max(1, b) x 1e3 (l. 34-35), fixed at
        its level where that is at most 0.1 (l. 37); feed v_feedQuant max(1e-10, min(1e-8, b x 1e-5)) to
        max(1, b) x 1e3 (l. 181-182). CAPRI bounds them per behavioural region: here per market region's cell, as S
  other the young-animal prices, the dairy blocks' unknowns, FEDE, the non-EU rents: open here (CAPRI's bounds on
        them in a later step)

capri_start_bounds(mm, lay, x0) -> (lbx, ubx) over the lifted system's unknowns (x0 = market_x0(mm, lay)).
carried_bounds(mm, lay, x_star, start, recentre) -> (lbx, ubx, how): CAPRI's bounds at a market solve of the simulation
    loop (market.bounds_state "carried"): the bounds of the previous solve, widened ones included, with the supply cells
    re-centred on the new supply (see the function).
widen(mm, lay, x, lb, ub, lam) -> (lb, ub, n): CAPRI's widen_bounds.gms FULL (the port's third step) for the unknowns at a bound
    whose multiplier (lam, IPOPT's lam_x of a least-infeasibility solve) is not zero, per variable family:
      r   v_marketPrice (l. 428-436): lower max(1e-7, 0.2 x lower, 1e-4 x PMrk), upper max((PMrk + 1) x 100,
          (upper + 1) x 5), in price ratios
      PA  v_arm1Price (l. 350-360): lower max(1e-8 x arm1P, 1e-8, 0.2 x lower), upper min((arm1P + 1) x 100,
          (upper + 1) x 5), arm1P CAPRI's calibration point (PA0)
      D   v_arm1Quant (l. 263-284): lower max(1e-12, 0.1 x lower) (with the marginal; max(1e-11, 0.1 x lower) for
          every unknown at its lower bound, l. 269-272), upper min(10 x upper, 1e8), fixed at its lower bound where
          that is at 1e-11 or below
      S   v_prodQuant (l. 47-52, 82-86): lower L - 10 x max(10, the calibration level, |L|) (negative: the market
          region's fudge row, ProdFudge_, step 4), upper 1000 x |upper|
      L   processing v_procQuant (l. 125-138): lower L - 10 x max(10, b, |L|) (negative: ProcFudge_), upper 1000 x
          upper; non-EU feed v_feedQuant (l. 192-200): lower lower - 100 x max(1, b, |L|) (FeedFudge_), upper
          min(1e6, 10 x upper)
    n the number of bounds moved.
"""
from __future__ import annotations

import numpy as np

from capri_mod.settings import current as _settings
from capri_mod.market.equations.set_start_val import v_marketPrice_bounds, v_procQuant_bounds

#: CAPRI's factors, arm/market_model.gms l. 322-326
LOW_QUANT, UPP_QUANT = 1e-5, 1e3
LOW_PRICE, UPP_PRICE = 0.10, 10.0


def capri_start_bounds(mm, lay, x0) -> tuple:
    """(lbx, ubx) for the lifted system's unknowns: CAPRI's bounds of set_start_val.gms (see the module's docstring)
    at the start levels x0."""
    if not lay.get("lifted"):
        raise ValueError("capri_start_bounds: the lifted system's layout is needed (market_system(..., lifted=True))")
    x0 = np.asarray(x0, float)
    lb, ub = np.full(x0.size, -np.inf), np.full(x0.size, np.inf)
    sysd = mm.par.bilat
    regions, cols = list(lay["regions"]), list(lay["cols"])
    nR, nC = len(regions), len(cols)
    bcols = _pa_cols(sysd, cols)
    o = 0
    for name, n in lay["x"]:
        sl = slice(o, o + n)
        v = x0[sl]
        if name.startswith("r_"):
            sc = sysd[name[2:]]
            has = np.asarray(sc.pmrk_data, bool) if sc.pmrk_data is not None else np.ones(n, bool)
            lb[sl], ub[sl] = v_marketPrice_bounds(has, v, LOW_PRICE, UPP_PRICE)
        elif name.startswith("sB_") or name.startswith("sW_"):
            # the quotas' sigmas: 0 to 1, the sigmoid's range; market.sigma_bounds = "free" leaves them unbounded (the
            # solver battery's variant, G3.4 point 2: the bound sits where the sigmoid saturates)
            if str(_settings().get("market.sigma_bounds")) == "free":
                lb[sl], ub[sl] = -np.inf, np.inf
            else:
                lb[sl], ub[sl] = 0.0, 1.0
        elif name == "PA":
            # column-blocks of the bilateral commodities in the system's order, regions within
            pa = np.empty(n)
            pa0 = np.empty(n)
            has_q = np.empty(n, bool)
            D0 = _block(x0, lay, "D").reshape(nC, nR).T          # S and D are stored column by column
            for k, c in enumerate(bcols):
                sc = sysd[c]
                pa0[k * nR:(k + 1) * nR] = np.asarray(sc.PA0, float)
                has_q[k * nR:(k + 1) * nR] = D0[:, cols.index(c)] > 0
            pa[:] = v * pa0                                        # EUR/t
            lo = LOW_PRICE * pa
            hi = np.maximum(1000.0, pa) * UPP_PRICE
            # CAPRI fixes v_arm1Price where the region has no Armington demand and generates no equation for the cell;
            # the lifted system keeps the cell's equation (arm1Price_ still sets it), so the cell is not fixed but
            # held within CAPRI's price range around its start (fixed, the bounded system had no solution: 102 such
            # prices moved by up to 7e-5 under wheat+5, 15 November 2026)
            lb[sl] = np.where(has_q, lo / pa0, LOW_PRICE * v)
            ub[sl] = np.where(has_q, hi / pa0, np.maximum(1000.0 / np.maximum(pa0, 1e-12), v) * UPP_PRICE)
        elif name == "D":
            lb[sl] = np.where(v > 0, np.minimum(1e-6, v * LOW_QUANT), 0.0)
            ub[sl] = np.where(v > 0, np.maximum(1.0, v) * UPP_QUANT, 0.0)
        elif name == "S":
            a = np.abs(v)
            lo = np.where(v != 0, np.maximum(1e-8, np.minimum(1e-6, a * LOW_QUANT)), 0.0)
            hi = np.where(v != 0, np.maximum(1.0, v) * UPP_QUANT, 0.0)
            lb[sl] = np.where(v < 0, -np.maximum(1.0, v) * UPP_QUANT, lo)
            ub[sl] = hi
        elif name == "L":
            kind, b = _lift_kinds(lay)
            proc = kind == "proc"
            lo_p, hi = v_procQuant_bounds(b, LOW_QUANT, UPP_QUANT)   # the feed cells: the same upper bound (l. 182)
            lo = np.where(proc, lo_p, np.maximum(1e-10, np.minimum(1e-8, b * LOW_QUANT)))
            # CAPRI fixes small processing cells (v_procQuant at most 0.1 kt, set_start_val.gms) where it generates no
            # ProcNQ_ for them; the lifted system keeps the cell's defining row, so the cell keeps its range (fixed,
            # 4 such cells moved under wheat+5, 15 November 2026)
            lb[sl], ub[sl] = lo, hi
        o += n
    return lb, ub


def _pa_cols(sysd, cols) -> list:
    """The bilateral commodities in the order of the lifted system's block PA (market_system_ad.market_system: the
    blocks in the order of the bilateral systems, mm.par.bilat, not of the layout's commodities; until 30 November 2026
    taken in the layout's order here, which put a commodity's PA0 on another's cells where the two orders differ)."""
    return [c for c in sysd if c in cols]


def _lift_kinds(lay) -> tuple:
    """(kind, base level) arrays of the lifted processing and feed cells (layout["lift_cells"])."""
    lc = list(lay.get("lift_cells") or ())
    return (np.array([c[0] for c in lc], dtype=object), np.array([float(c[3]) for c in lc], float))


def _block(x, lay, name) -> np.ndarray:
    """The entries of x of the unknowns `name` (lay["x"])."""
    o = 0
    for nm, n in lay["x"]:
        if nm == name:
            return np.asarray(x, float)[o:o + n]
        o += n
    raise KeyError(name)


def violated(lay, x, lb, ub, tol=0.0) -> list:
    """The unknowns of x outside [lb - tol, ub + tol]: [(block name, index in the block, value, lb, ub)]."""
    x = np.asarray(x, float)
    out = []
    o = 0
    for nm, n in lay["x"]:
        for i in np.nonzero((x[o:o + n] < lb[o:o + n] - tol) | (x[o:o + n] > ub[o:o + n] + tol))[0]:
            out.append((nm, int(i), float(x[o + i]), float(lb[o + i]), float(ub[o + i])))
        o += n
    return out


def _at(x, b, tol):
    """x at the bound b: within tol x max(1, |b|) (IPOPT's solution lies on a bound to its tolerance)."""
    return np.isfinite(b) & (np.abs(x - b) <= tol * np.maximum(1.0, np.abs(b)))


def widen(mm, lay, x, lb, ub, lam, tol=1e-6, base=None) -> tuple:
    """CAPRI's widening of the bounds that hold the solve (see the module's docstring): (lb, ub, n moved). lam: the
    unknowns' bound multipliers (IPOPT's lam_x: negative at a lower bound, positive at an upper one); base: the
    unknowns' calibration-point values (x0 of the calibration; default x) for S's rule."""
    x, lam = np.asarray(x, float), np.asarray(lam, float)
    lb, ub = np.array(lb, float), np.array(ub, float)
    base = x if base is None else np.asarray(base, float)
    sysd = mm.par.bilat
    regions, cols = list(lay["regions"]), list(lay["cols"])
    nR = len(regions)
    bcols = _pa_cols(sysd, cols)
    moved = 0
    o = 0
    for name, n in lay["x"]:
        sl = slice(o, o + n)
        xs, l_, u_, m_ = x[sl], lb[sl], ub[sl], lam[sl]
        free = l_ != u_
        at_lo = _at(xs, l_, tol) & free
        at_up = _at(xs, u_, tol) & free
        mk = np.abs(m_) > 0
        new_l, new_u = l_.copy(), u_.copy()
        if name.startswith("r_"):
            pd0 = np.asarray(sysd[name[2:]].Pd0, float)
            lo_lev, up_lev = l_ * pd0, u_ * pd0
            new_l = np.where(at_lo & mk, np.maximum.reduce([np.full(n, 1e-7), 0.2 * lo_lev, 1e-4 * pd0]) / pd0, l_)
            new_u = np.where(at_up & mk, np.maximum((pd0 + 1.0) * 100.0, (up_lev + 1.0) * 5.0) / pd0, u_)
        elif name == "PA":
            pa0 = np.concatenate([np.asarray(sysd[c].PA0, float) for c in bcols]) if bcols else np.zeros(0)
            lo_lev, up_lev = l_ * pa0, u_ * pa0
            new_l = np.where(at_lo & mk, np.maximum.reduce([pa0 * 1e-8, np.full(n, 1e-8), 0.2 * lo_lev]) / pa0, l_)
            new_u = np.where(at_up & mk, np.minimum((pa0 + 1.0) * 100.0, (up_lev + 1.0) * 5.0) / pa0, u_)
        elif name == "D":
            new_l = np.where(at_lo & mk, np.maximum(1e-12, 0.1 * l_), l_)
            new_l = np.where(at_lo & ~mk, np.maximum(1e-11, 0.1 * l_), new_l)
            new_u = np.where(at_up & mk, np.minimum(10.0 * u_, 1e8), u_)
            fix = at_lo & mk & (l_ <= 1e-11)
            new_l, new_u = np.where(fix, l_, new_l), np.where(fix, l_, new_u)
        elif name == "S":
            b = base[sl]
            new_l = np.where(at_lo & mk, xs - 10.0 * np.maximum.reduce([np.full(n, 10.0), np.abs(b), np.abs(xs)]),
                             l_)
            new_u = np.where(at_up & mk, np.abs(u_) * 1000.0, u_)
        elif name == "L":
            kind, b = _lift_kinds(lay)
            proc = kind == "proc"
            a = np.abs(xs)
            lo_p = xs - 10.0 * np.maximum.reduce([np.full(n, 10.0), np.abs(b), a])
            lo_f = l_ - 100.0 * np.maximum.reduce([np.ones(n), np.abs(b), a])
            new_l = np.where(at_lo & mk, np.where(proc, lo_p, lo_f), l_)
            new_u = np.where(at_up & mk, np.where(proc, 1000.0 * u_, np.minimum(1e6, 10.0 * u_)), u_)
        moved += int(np.sum(new_l != l_) + np.sum(new_u != u_))
        lb[sl], ub[sl] = new_l, new_u
        o += n
    del nR
    return lb, ub, moved



def layout_signature(lay) -> tuple:
    """The lifted layout's identity (its blocks of unknowns, regions, commodities and lifted cells): carried bounds
    are reused only on the same layout."""
    lc = tuple(repr(tuple(c[:3])) for c in (lay.get("lift_cells") or ()))
    return (tuple((str(n), int(m)) for n, m in lay["x"]), tuple(map(str, lay["regions"])), tuple(map(str, lay["cols"])),
            lc)


def start_levels_x(mm, lay, x_star, start) -> np.ndarray:
    """x_star with its blocks PA, D and S at the solve's start levels: start = (S, D, PAr), the market's first
    evaluation at the start prices (bilateral_solve._bilateral_eval: supply, Armington demand, the Armington price
    over its calibration point PA0; frames region x commodity), in the blocks' order (S and D column by column over
    lay["cols"] and lay["regions"], PA over the bilateral commodities and their regions). The prices' block stays
    x_star's (capri_start_bounds reads it only for the cells it holds at their level)."""
    S, D, PAr = start
    sysd = mm.par.bilat
    regions, cols = list(lay["regions"]), list(lay["cols"])
    bcols = _pa_cols(sysd, cols)

    def frame_block(F):
        return np.concatenate([F[c].reindex(regions).fillna(0.0).to_numpy(dtype=float) if c in F.columns
                               else np.zeros(len(regions)) for c in cols]) if cols else np.zeros(0)
    x = np.array(x_star, float)
    o = 0
    for name, n in lay["x"]:
        if name == "S":
            x[o:o + n] = frame_block(S)
        elif name == "D":
            x[o:o + n] = frame_block(D)
        elif name == "PA":
            x[o:o + n] = (np.concatenate([PAr[c].reindex(list(sysd[c].regions)).fillna(1.0).to_numpy(dtype=float)
                                          for c in bcols]) if bcols else np.zeros(0))
        o += n
    return x


def supply_cells(mm, lay, exogenous_supply) -> np.ndarray:
    """The S block's cells of CAPRI's RMSSUP x XX_SUPPLY (arm/arm_sets.gms l. 771-773: the market products of the
    supply models' activities; the regions with supply models): the market regions of the EU blocks for the products
    of the supply models' output (exogenous_supply's columns), the non-EU market regions with supply models for
    theirs (market_module._split_supply). All False without the supply models' output."""
    regions, cols = list(lay["regions"]), list(lay["cols"])
    nR = len(regions)
    m = np.zeros(len(cols) * nR, bool)
    if exogenous_supply is None:
        return m
    eu, sup = mm._split_supply(exogenous_supply)
    cells = []
    if eu is not None:
        cells += [(r, c) for r in mm.EU for c in eu.columns]
    for r, ser in sup.items():
        cells += [(r, c) for c in ser.index]
    for r, c in cells:
        if r in regions and c in cols:
            m[cols.index(c) * nR + regions.index(r)] = True
    return m


def carried_bounds(mm, lay, x_star, start, recentre) -> tuple:
    r"""CAPRI's bounds at a market solve of the simulation loop (market.bounds_state "carried"): (lbx, ubx, how).

    CAPRI's GAMS (arm/simu_calibration_to_supply.gms l. 395-399):

          V_prodQuant.LO(RMSSUP,XX_SUPPLY)
             = MIN(V_prodQuant.LO(RMSSUP,XX_SUPPLY),MIN(1.E-4,ABS(V_prodQuant.L(RMSSUP,XX_SUPPLY))) * P_lowLimitFactQuant);

          V_prodQuant.UP(RMSSUP,XX_SUPPLY) $ DATA(RMSSUP,"Prod",XX_SUPPLY,"CUR")
            = ABS(MAX(1,V_prodQuant.L(RMSSUP,XX_SUPPLY))) * p_uppLimitFactQuant;

    CAPRI sets its start bounds once, in prep_market.gms (set_start_val.gms, l. 401 and 744), around the simulation
    start's levels; every loop's simu_market.gms restores the market variables with their bounds (load_Market.gms,
    execute_load of market_model.gdx, which unload_market.gms wrote after the previous solve, widened bounds
    included), then re-centres the supply regions' production bounds on the supply models' new output (the statements
    above, V_prodQuant.L being DATA(RMSSUP, "Prod", XX, "CUR") of the new supply results) and the feed bounds of the
    supply regions (l. 106-146; the model's lifted feed cells are the non-EU regions', so they do not apply).

    In this project's notation: x_star the fixed point's equilibrium in the lifted unknowns, start the first
    evaluation's levels at the solve's start prices (start_levels_x), recentre the S cells of RMSSUP x XX_SUPPLY
    (supply_cells), the held bounds mm.sv.capri_bounds = (signature, lb, ub) of the previous solve. Without held
    bounds on this layout: capri_start_bounds around the start levels ("set": CAPRI's prep_market at the run's first
    market solve, whose start is the baseline's solution or CAPRI's calibration point); else the held bounds with the
    supply cells re-centred on L, the start supply (the supply models' output at the start prices): lower min(lower,
    min(1e-4, |L|) x 1e-5), upper |max(1, L)| x 1e3 where L is not 0 ("carried").

    Departures from CAPRI: the market regions' supply as one cell where CAPRI bounds each RMS and sums (as
    capri_start_bounds); the fixing of production at most 0.25 kt (l. 403-404) and of production without a trend
    value (l. 409-410) not ported (KNOWN_ISSUES K230: CAPRI's production at the trend is not in the model's material;
    the cell keeps its equation, held within its bounds, as capri_start_bounds' fixed cells); the prices' cells without a market price held at the equilibrium's level at each solve (the register's
    capri_start_bounds departure: CAPRI fixes them at 0, they are not in its model)."""
    x_ref = start_levels_x(mm, lay, x_star, start)
    sig = layout_signature(lay)
    fresh = capri_start_bounds(mm, lay, x_ref)
    held = getattr(mm.sv, "capri_bounds", None)
    if held is None or held[0] != sig:
        return fresh[0], fresh[1], "set"
    lb, ub = np.array(held[1], float), np.array(held[2], float)
    o = 0
    for name, n in lay["x"]:
        sl = slice(o, o + n)
        if name.startswith("r_"):
            # the cells held at their level (no market price in CAPRI's data): at this equilibrium's level
            hold = fresh[0][sl] == fresh[1][sl]
            lb[sl] = np.where(hold, fresh[0][sl], lb[sl])
            ub[sl] = np.where(hold, fresh[1][sl], ub[sl])
        elif name == "S":
            L = x_ref[sl]
            m = np.asarray(recentre, bool)
            lb[sl] = np.where(m, np.minimum(lb[sl], np.minimum(1e-4, np.abs(L)) * LOW_QUANT), lb[sl])
            ub[sl] = np.where(m & (L != 0), np.abs(np.maximum(1.0, L)) * UPP_QUANT, ub[sl])
        o += n
    return lb, ub, "carried"
