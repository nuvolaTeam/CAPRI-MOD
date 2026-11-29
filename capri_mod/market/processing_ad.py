"""CAPRI's processing demand in CasADi: oilseed crushing (ProcMargO_, ProcNQ_, ProcFudge_, ProcO_, procYield_) and the
normalised quadratic processing of the other products (ProcNQ_, ProcFudge_)
(docs/dev/MARKET_IPOPT_DESIGN.md sections 5-6).

Written once, here; the model evaluates it from here (ProcessingMixin._crush_state, DemandMixin.demand_response),
the project lead's choice of one implementation per block (section 7, 30 October 2026). CAPRI's equations are functions
of capri_mod/market/equations/market_model/processing.py, with their GAMS. The equations, operations and
order of the sums are those of capri_mod/market/processing.py and demand.py before the move (31 October 2026); their
CAPRI references (arm/market_model.gms l. 1118-1176, 1480-1520) are in those docstrings. ProcFudge_ is CAPRI's smooth
max(q, 0): q + z log(1 + exp(-q/z)) + 1e-11, z = 0.01 min(1000, max(1e-11, PROC0)), written as NumPy's logaddexp
evaluates it (max(0, u) + log1p(exp(-|u|)), u = -q/z), so the values are the same to the last bit where the operations
are. It is applied per behavioural region, as CAPRI's ProcFudge_(RMS, XXX): per crushing entry, and since 28 November
2026 per RMS in the other products' processing too (proc_nq_function; DEP-37).

Departures from CAPRI: ProcFudge_ is always on; CAPRI's applies once widen_bounds has taken v_procQuant's lower bound to
0 or below (l. 1158), before that the bound 1e-5 x Proc holds (set_start_val.gms l. 34). An RMS whose ProcNQ_ falls
below 0 leaves CAPRI's solve at that bound with ProcNQ_ violated; after the widening ProcFudge_ takes it to about 0,
where the model is from the start. Where ProcNQ_ stays well above 0 the fudge adds 1e-11 per RMS (CAPRI's term).
"""
from __future__ import annotations

from typing import Dict, List, Tuple

from capri_mod.market.equations.market_model.processing import (ProcFudge_, ProcMargO_, ProcNQ_margin, ProcNQ_price,
                                                                ProcO_, procYield_)


def crush_columns(chains: Dict[str, Tuple[str, str]]) -> List[str]:
    """The crushing chain's commodities in the order of the crush function's ratio columns: seed, oil, cake."""
    cols = []
    for s, (o, c) in chains.items():
        cols += [s, o, c]
    return cols


def _fudge(ca, q, q0):
    """CAPRI's ProcFudge_ (equations/market_model/processing.py; processing.py _proc_fudge until 4 November 2026): q0
    a number or a CasADi expression."""
    return ProcFudge_(q, q0)


def _cet(ca, e, ro, rc):
    """CAPRI's procYield_ (equations/market_model/processing.py): oil and cake yields of one behavioural region."""
    return procYield_(e, ro, rc)


def crush_function(cp: dict, seeds: dict, Hrms: dict, chains: Dict[str, Tuple[str, str]], with_raw: bool = False):
    """CasADi Function rat[nr x 9] -> (out[n_pairs x 3], detail[n_entries x 2]) for every (region, seed) of cp
    (ProcessingMixin._crush_params, in its order):
      - rat: per region of cp (in order of first appearance) the price ratios of the chain's commodities
        (crush_columns: seed, oil, cake per seed), the seed's Armington ratio, the oil's and cake's producer ratios;
      - out: crush, oil output, cake output per pair;
      - detail: per behavioural region of the pairs with entries (in order): the crush change before ProcFudge_ and
        the own margin change (the welfare report's detail of _crush_state).
      - raw (with_raw only): per pair, the crush of ProcNQ_ alone, its entries' rows summed without ProcFudge_ (CAPRI's
        v_procQuantNeg where the lower bound is at or below 0, v_procQuant within its bounds otherwise), for the
        whole-market system's lifted processing (market_system_ad, market.bounds "capri").
    Returns (Function, regions (rows of rat), pairs, the entries' keys (region, seed, behavioural region))."""
    import casadi as ca
    cols = crush_columns(chains)
    ci = {x: j for j, x in enumerate(cols)}
    regions: List[str] = []
    for (r, _s) in cp:
        if r not in regions:
            regions.append(r)
    ri = {r: i for i, r in enumerate(regions)}
    rat = ca.SX.sym("rat", len(regions), len(cols))

    def ratio(r, x):
        return rat[ri[r], ci[x]]
    rows, det, keys, raws = [], [], [], []
    pairs = list(cp)
    for (r, s) in pairs:
        p = cp[(r, s)]
        o, c = chains[s]
        ents = seeds.get((r, s), [])
        if not ents:
            rows.append(ca.horzcat(p["q0"], p["q0"] * p["yo"], p["q0"] * p["yc"]))
            raws.append(ca.SX(p["q0"]))
            continue
        k = p["q0"] / sum(e["q0"] for e in ents)
        crush = oil = cake = 0.0
        oil0 = cake0 = 0.0
        raw = 0.0
        for e in ents:
            Hr = Hrms.get(r, {}).get(e["rms"], {})
            q = k * e["q0"]
            for y in chains:
                h = Hr.get((s, y), 0.0)
                if h == 0.0:
                    continue
                ey = next((x for x in seeds.get((r, y), []) if x["rms"] == e["rms"]), None)
                if ey is None:
                    continue
                oy, cy = chains[y]
                yo, yc = _cet(ca, ey, ratio(r, oy), ratio(r, cy))
                m = ProcMargO_(ey["a1"], ratio(r, y), ey["ppo"], ratio(r, oy), yo, ey["ppc"], ratio(r, cy), yc)
                m0 = -ey["a1"] + ey["ppo"] * ey["yo0"] + ey["ppc"] * ey["yc0"]        # ProcMargO_ at the base
                q = ProcNQ_margin(q, h, m, m0)
            yo_, yc_ = _cet(ca, e, ratio(r, o), ratio(r, c))
            dm_ = ProcMargO_(e["a1"], ratio(r, s), e["ppo"], ratio(r, o), yo_, e["ppc"], ratio(r, c), yc_) \
                - (-e["a1"] + e["ppo"] * e["yo0"] + e["ppc"] * e["yc0"])
            det.append(ca.horzcat(q - k * e["q0"], dm_))
            keys.append((r, s, e["rms"]))
            raw = raw + q
            q = _fudge(ca, q, k * e["q0"])
            crush = crush + q
            oil = oil + ProcO_(q, yo_)
            cake = cake + ProcO_(q, yc_)
            oil0 += k * e["q0"] * e["yo0"]
            cake0 += k * e["q0"] * e["yc0"]
        rows.append(ca.horzcat(crush, p["q0"] * p["yo"] * (oil / oil0 if oil0 > 0 else 1.0),
                               p["q0"] * p["yc"] * (cake / cake0 if cake0 > 0 else 1.0)))
        raws.append(raw)
    out = ca.vertcat(*rows) if rows else ca.SX(0, 3)
    detail = ca.vertcat(*det) if det else ca.SX(0, 2)
    if with_raw:
        rw = ca.vertcat(*raws) if raws else ca.SX(0, 1)
        f = ca.Function("crush", [rat], [out, detail, rw], ["rat"], ["out", "detail", "raw"])
    else:
        f = ca.Function("crush", [rat], [out, detail], ["rat"], ["out", "detail"])
    return f, regions, pairs, keys


def proc_nq_function(pq: dict, regions: List[str], commodities: List[str], skip: set, skip_price: set,
                     with_raw: bool = False):
    """CasADi Function (PR[nR x nC], P0[cells]) -> P[cells]: the processing of the other products (demand.py's
    PROCESSING loop: ProcNQ_ with CAPRI's Hessian on the Armington price ratios, then ProcFudge_), for the cells
    (region row, commodity column) of pq's shares that it covers, in their order. `skip`: the processed commodities
    left out (the oilseeds, crushed in their own block, and ProcessingMixin._PROC_NQ_SKIP); `skip_price`: the prices
    left out of the Hessian's terms (the oilseeds'). P0 > 0 is the caller's condition, checked per call. with_raw: a
    second output, ProcNQ_'s rows before ProcFudge_ (the whole-market system's lifted processing, market.bounds "capri").

    ProcNQ_ and ProcFudge_ are CAPRI's per behavioural region (RMS): a cell's processing is the sum over its RMS of
    ProcFudge_(k q0 + dq_RMS, k q0), q0 the RMS's base processing (DATA(RMS, "Proc", XXX, "CUR"), pq["rms_q0"]), dq_RMS
    its Hessian's change at the cell's price ratios (pq["Harms"]), k = P0 / the sum of the q0 (the model's base of the
    cell over CAPRI's). So an RMS whose ProcNQ_ falls below 0 stops at about 0, as in CAPRI, where until 28 November
    2026 the cell's sum carried it (DEP-37). The rows before the fudge (with_raw) are the cell's sum, ProcNQ_ with the
    cell's Hessian (pq["Ha"], the RMS' summed)."""
    import casadi as ca
    R = {r: i for i, r in enumerate(regions)}
    Cc = {c: j for j, c in enumerate(commodities)}
    PR = ca.SX.sym("PR", len(regions), len(commodities))
    cells, terms, ents = [], [], []

    def _dq(Hx, i, c):
        dq = 0.0
        for (x, y), hv in Hx.items():
            if x != c:
                continue
            jy = Cc.get(y)
            if jy is not None and y not in skip_price:
                dq = ProcNQ_price(dq, hv, PR[i, jy])
        return dq
    for (reg, c), _shp in pq["share"].items():
        i, j = R.get(reg), Cc.get(c)
        if i is None or j is None or c in skip:
            continue
        cells.append((i, j))
        terms.append(_dq(pq["Ha"].get(reg, {}), i, c))
        # the cell's behavioural regions (CAPRI's ProcNQ_ and ProcFudge_ per RMS): their base and their own change
        Hrms_ = pq.get("Harms") or {}
        ents.append([(q0, _dq(Hrms_.get(rms, {}), i, c)) for rms, q0 in (pq.get("rms_q0") or {}).get((reg, c), [])])
    P0 = ca.SX.sym("P0", len(cells))
    out = []
    for k in range(len(cells)):
        if ents[k]:
            # ProcFudge_ per behavioural region on its share of the cell's base (k_ = P0 / CAPRI's sum of the RMS'
            # bases: 1 where the model's base processing is CAPRI's), summed to the cell
            k_ = P0[k] / sum(q0 for q0, _ in ents[k])
            out.append(sum(_fudge(ca, k_ * q0 + dq, k_ * q0) for q0, dq in ents[k]))
        else:
            out.append(_fudge(ca, P0[k] + terms[k], P0[k]))
    P = ca.vertcat(*out) if cells else ca.SX(0, 1)
    if with_raw:
        Pr = ca.vertcat(*[P0[k] + terms[k] for k in range(len(cells))]) if cells else ca.SX(0, 1)
        f = ca.Function("proc_nq", [PR, P0], [P, Pr], ["PR", "P0"], ["P", "raw"])
    else:
        f = ca.Function("proc_nq", [PR, P0], [P], ["PR", "P0"], ["P"])
    return f, cells
