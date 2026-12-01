"""CAPTRD-MOD: the EU's trade with the rest of the world (captrd/estimate_eu_trade.gms, CAPRI star 3.0, captrd.gms
l. 1256): stage 4 of CAPTRD_MOD.md section 12.5, after the reporting. The lines cited are estimate_eu_trade.gms's.

  l. 26-34     the EU of the Aglink data (%EU% = EU27yr19); the model's columns IMPT and EXPT
  l. 63-80     m_estEUTrade: per row and ex-ante year, the EU's imports and exports close to Aglink's (the squared
               relative deviations weighted by Aglink's trade, e_objeTrade_) keeping CAPTRD's net trade (e_nettrade_)
  l. 86-96     Aglink's EU trade (of %lst_dgagri% after it, where the year has none); CAPTRD's, the members' Step3
  l. 103-117   the rows with Aglink trade; the start at CAPTRD's trade; the bounds: at least the smaller of 10% of
               CAPTRD's and half of Aglink's, at most CAPTRD's (x 1 + 1e-6), zero where Aglink has neither flow
  l. 122-129   the solve; if infeasible, the lower bounds released and solved again
  l. 133-157   p_aglinkTrade: the EU's solution, split to EU, EU_WEST, EU_EAST by their members' share of CAPTRD's
               gross trade (MAP_RRT of the year), the UK's own Step3, EU014000 = EU_WEST
  l. 159       the unload to Aglink_for_capmod_%BAS%.gdx (p_AglinkUVAG, p_AglinkTrade, p_AglinkMacro): CAPMOD's
               baseline reads p_AglinkTrade (arm/data_prep.gms l. 1956-1957, arm/shift_quantities.gms l. 688-700)

Departures from CAPRI: the solve. CAPRI solves m_estEUTrade as one DNLP with CONOPT. The objective is a sum of one
term per column, row and year (its scaling by the sum of Aglink's trade is a constant) and e_nettrade_ links only the
two columns of one row and year, so the problem separates into one problem per row and year: with I = E - N it is a
convex quadratic in E on an interval, solved in closed form (solve_block). Its optimum is CONOPT's wherever CONOPT
converges. The infeasible case: CONOPT reports infeasibilities (numinfes) and CAPRI releases every lower bound and
solves again (l. 126-129); the port does the same when a block's interval is empty (with the start at CAPTRD's
trade inside the bounds, this happens only where both flows are fixed at zero and CAPTRD's net trade is not zero);
a block still infeasible after the release keeps its fixed zeros, where CONOPT returns an infeasible point the port
does not reproduce (reported in the result's "infeasible").
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, Iterable, Mapping, Set, Tuple

from capri_mod.pipeline.captrd.equations import estimate_eu_trade as EQ

COLS = ("IMPT", "EXPT")                                                     # S_ColsEst, l. 33-34
#: l. 26: the EU of the Aglink data
EU_AGLINK = "EU27yr19"
#: l. 147: the EU aggregates the solution is split to (RMEU)
RMEU = ("EU_WEST", "EU_EAST", "EU")


@dataclass
class Block:
    """One row and ex-ante year of m_estEUTrade."""
    row: str
    t: int
    aglink: Dict[str, float]                 # p_ReportTrade("EU", col, row, t, "Aglink"), col in IMPT, EXPT, NTRD
    captrd: Dict[str, float]                 # p_ReportTrade("EU", col, row, t, "CapTrd")
    lo: Dict[str, float] = field(default_factory=dict)
    up: Dict[str, float] = field(default_factory=dict)
    fixed: bool = False
    sol: Dict[str, float] = field(default_factory=dict)
    feasible: bool = True


def solve_block(b: Block, w: Dict[str, float]) -> None:
    """The block's optimum: min w_E (E - A_E)^2 + w_I (I - A_I)^2 subject to E - I = N (e_nettrade_), lo <= E, I <= up,
    or both fixed at zero; w = 4 A / (C + A + 0.001)^2 (e_objeTrade_'s terms, without the constant scaling). With
    I = E - N: E on [max(lo_E, lo_I + N), min(up_E, up_I + N)], the minimiser of the convex quadratic clipped to it;
    w_E = w_I = 0 (no Aglink flow with a nonzero objective term, only possible when fixed) keeps the start."""
    N = b.captrd["NTRD"]
    if b.fixed:
        b.sol = {"EXPT": 0.0, "IMPT": 0.0}
        b.feasible = abs(EQ.e_nettrade_(N, 0.0, 0.0)) <= 1e-9 * max(1.0, abs(N))
        return
    lo_e, hi_e = max(b.lo["EXPT"], b.lo["IMPT"] + N), min(b.up["EXPT"], b.up["IMPT"] + N)
    if lo_e > hi_e:
        b.feasible = False
        b.sol = {"EXPT": b.captrd["EXPT"], "IMPT": b.captrd["IMPT"]}
        return
    we, wi = w["EXPT"], w["IMPT"]
    if we + wi > 0.0:
        e = (we * b.aglink["EXPT"] + wi * (N + b.aglink["IMPT"])) / (we + wi)
    else:
        e = b.captrd["EXPT"]
    e = min(max(e, lo_e), hi_e)
    b.sol = {"EXPT": e, "IMPT": e - N}
    b.feasible = True


def _weight(a: float, c: float) -> float:
    """The weight of (V - A)^2 in e_objeTrade_'s term: sqr(2 / (C + A + 0.001)) x A (0 where A is zero)."""
    return (2.0 / (c + a + 1e-3)) ** 2 * a if a else 0.0


def estimate_eu_trade(p_aglinkTrd: Mapping[Tuple[str, str, str, str], float],
                      step3: Mapping[Tuple[str, str, str, int], float], *, map_rr: Iterable[Tuple[str, str]],
                      map_rrt: Iterable[Tuple[str, str, str]], nuts0: Iterable[str], exante: Iterable[int],
                      lst_dgagri: int, uk: str = "UK000000") -> dict:
    """estimate_eu_trade.gms. p_aglinkTrd: Aglink's data mapped to CAPRI (aglink.to_capri; years as labels);
    step3: the member states' Step3 {(region, col, row, year): value}. Returns {"p_aglinkTrade": {(region, col, row,
    year): value}, "blocks": [Block], "objective": V_objeTrade, "released": bool, "infeasible": [(row, year)]}."""
    exante = sorted(int(t) for t in exante)
    n0 = set(nuts0)
    members = sorted(m for a, m in map_rr if a == EU_AGLINK and m in n0)
    rrt = defaultdict(set)
    for a, m, t in map_rrt:
        rrt[(a, str(t))].add(m)
    ag = defaultdict(float)
    rows: Set[str] = set()
    for (r, c, w, y), v in p_aglinkTrd.items():
        if r == EU_AGLINK and c in COLS + ("NTRD",):
            ag[(c, w, str(y))] = v
            rows.add(w)
    rep = {}
    for w in sorted(rows):                                                 # l. 86-96
        for t in exante:
            A = {c: EQ.p_ReportTrade_Aglink(ag.get((c, w, str(t)), 0.0), ag.get((c, w, str(lst_dgagri)), 0.0))
                 for c in COLS + ("NTRD",)}
            C = {c: EQ.p_ReportTrade_Captrd([step3.get((m, c, w, t), 0.0) for m in members]) for c in COLS}
            C["NTRD"] = EQ.p_ReportTrade_NTRD_CapTrd(C["EXPT"], C["IMPT"])
            rep[(w, t)] = (A, C)
    s_rows = sorted({w for (w, t), (A, _C) in rep.items() if A["IMPT"] or A["EXPT"]})       # l. 103
    blocks = []
    for w in s_rows:                                                       # l. 107-117
        for t in exante:
            A, C = rep[(w, t)]
            b = Block(w, t, A, C)
            b.lo = {c: EQ.V_EstTrade_LO(C[c], A[c]) for c in COLS}
            b.up = {c: EQ.V_EstTrade_UP(C[c]) for c in COLS}
            b.fixed = EQ.V_EstTrade_FX(A["IMPT"], A["EXPT"])
            blocks.append(b)
    weights = {(b.row, b.t): {c: _weight(b.aglink[c], b.captrd[c]) for c in COLS} for b in blocks}
    for b in blocks:                                                       # l. 122
        solve_block(b, weights[(b.row, b.t)])
    released = any(not b.feasible for b in blocks)
    if released:                                                           # l. 126-129
        for b in blocks:
            b.lo = {c: 0.0 for c in COLS}
            solve_block(b, weights[(b.row, b.t)])
    obj = EQ.e_objeTrade_([(b.sol[c], b.aglink[c], b.captrd[c]) for b in blocks for c in COLS])
    out: Dict[Tuple[str, str, str, int], float] = {}
    for b in blocks:                                                       # l. 133-137
        for c in COLS:
            if b.sol[c]:
                out[("EU", c, b.row, b.t)] = b.sol[c]
    eu_sol = dict(out)
    for g in RMEU:                                                         # l. 147-151
        for b in blocks:
            for c in COLS:
                if b.captrd[c]:
                    num = sum(step3.get((m, c, b.row, b.t), 0.0) for m in rrt.get((g, str(b.t)), ()) if m in n0)
                    v = EQ.p_aglinkTrade_RMEU(eu_sol.get(("EU", c, b.row, b.t), 0.0), num, b.captrd[c])
                    if v:
                        out[(g, c, b.row, b.t)] = v
                    else:
                        out.pop((g, c, b.row, b.t), None)
    for b in blocks:                                                       # l. 154, 157
        for c in COLS:
            v = step3.get((uk, c, b.row, b.t), 0.0)
            if v:
                out[(uk, c, b.row, b.t)] = v
            else:
                out.pop((uk, c, b.row, b.t), None)
            v = out.get(("EU_WEST", c, b.row, b.t), 0.0)
            if v:
                out[("EU014000", c, b.row, b.t)] = v
            else:
                out.pop(("EU014000", c, b.row, b.t), None)
    return {"p_aglinkTrade": out, "blocks": blocks, "objective": obj, "released": released,
            "infeasible": [(b.row, b.t) for b in blocks if not b.feasible]}
