"""CAPRI's calibration of its manure pool market (manuremarket/declare_manure_market.gms: m_mPoolMarketCal, l. 168-211,
solved l. 300-395) on CAPRI's data: per nutrient (MANN, MANP, MANK) the price wedges v_mPoolPriceCal that make the
calibration point's trade between the pools a spatial price equilibrium, and the links' trade v_mPoolExports there.

CAPRI's problem (capri_mod/market/equations/manuremarket/declare_manure_market.py, e_mPoolPriceCal, e_mPoolObjeCal,
e_mPoolPriceEq, e_mPoolCSCal; e_mPoolClear):
  min  (sum_k Cal_k^2 + p_mu sum_kl CSGap_kl^2) / (1 + 1000 / p_mu)
  s.t. P_k = p_manurePoolPrice(k, BAS) + Cal_k                       (the supply models' price, 0.5 EUR per t in every pool)
       sum_l (T_kl - T_lk) = ES_k - third_k                           (ES_k: the pool's regions' p_priorMTrade postMode,
                                                                        third_k: their p_manureExportsToThirdCountries "Y")
       P_l - P_k <= c_kl,  (c_kl - (P_l - P_k)) T_kl <= CSGap_kl,  T >= 0
solved with p_mu = 1, three times larger at each pass, until |sum CSGap| < 0.001 or ten passes (l. 342-386), then once
more with CSGap fixed at 0 (l. 359-368); IPOPT for CAPRI's CONOPT. The trade costs c_kl are CAPRI's p_mPoolTradeCost
(define_manure_market_structure.gms l. 273-296): (p_fixLoadCost 1 + 0.18 p_infl^(2030 - 2017) km) / the fresh manure's
mean nutrient content 7.9725% x 100, EUR per t (CAPRI's 2030 money; p_infl^13 = tools/lib/_money.py deflator(2030)),
km from capri_data/2017/environment/manure_pool_costs.csv (CAPRI's distances between the pools' centres); the links
those with a distance, as CAPRI's v_mPoolExports.fx of the others (l. 329-330).

Checked 2 December 2026 against the dumps of three CAPRI runs on this baseline (results/fert/chk_manure_trade_1730*.gdx,
v_mPoolPriceCal, identical in the three): MANN and MANP BL 509.29, DE -734.91, FR 847.79, NL -622.18 EUR per t, MANK
none; here the same to 0.01 EUR per t (knowledge base plans/k248/).

Output: capri_data/baselines/capri_ref/17<YY>/environment/manure_pool_calibration_<year>.csv (2040 and 2050 the same
calibration on the year's records, the haul cost inflated to the year), long: fout, item,
pool, to_pool, value: item price_cal_eur_t (pool rows: Cal_k, EUR per t, CAPRI's 2030 money), price_cal (the same in
the model's units, EUR 1000 of 2017 per t: / 1000 / deflator(2030)), base_flow_kt (link rows pool -> to_pool: T_kl at
the calibration point, 1000 t; the links whose trade is at least CAPRI's p_mTradeAutarkyTol, 0.001), trade_cost (link
rows: CAPRI's 2030 p_mPoolTradeCost in the model's units, EUR 1000 of 2017 per t: its loading cost is not inflated, so
in the model's money it is 1 / deflator(2030) EUR per t of fresh manure; capri_data/2017/environment/manure_pool_costs.csv
keeps 1 EUR, its value in 2017).

    python tools/build/build_manure_pool_calibration.py [--year 2030 | 2040 | 2050 | 2017]

At the base year (--year 2017; KNOWN_ISSUES K252) the same calibration on the base year's records of the same files
(p_priorMTrade postMode, p_manureExportsToThirdCountries and p_manurePoolPrice at "BAS", kept by
tools/build/build_manure_pool_market.py --year 2017), the haul cost of 2017; output
capri_data/2017/environment/manure_pool_calibration_2017.csv.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from paths import baseline_data  # noqa: E402  (a simulation year's folder)
from _sources_io import read_source  # noqa: E402
import _money  # noqa: E402
from capri_mod.market.equations.manuremarket.declare_manure_market import (  # noqa: E402
    e_mPoolCSCal, e_mPoolClear, e_mPoolObjeCal, e_mPoolPriceCal, e_mPoolPriceEq)

COSTS = DATA_DIR / "2017" / "environment" / "manure_pool_costs.csv"
#: the simulation years whose manure pool inputs tools/build/build_manure_pool_market.py extracts
SIMULATION_YEARS = (2030, 2040, 2050)


def keep_path(year: int) -> Path:
    """The year's records of CAPRI's fertiliser distribution results (tools/build/build_manure_pool_market.py)."""
    return DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / f"manure_pool_inputs_{year}.parquet"


def out_path(year: int) -> Path:
    """The simulation year's output: baselines/capri_ref/17<YY>/environment/manure_pool_calibration_<year>.csv."""
    return baseline_data(year) / "environment" / f"manure_pool_calibration_{year}.csv"
#: define_manure_market_structure.gms l. 274, 281-282, 293: the loading cost (EUR per t fresh manure, not inflated),
#: the haul cost of 2004 (EUR per t per km) and the mean nutrient content of fresh manure (%)
FIX_LOAD_COST = 1.0
VAR_HAUL_COST = 0.18
CONTENT_PERCENT = (4.95 + 6.91 + 15.89 + 4.14) / 4.0
#: declare_manure_market.gms l. 318-322, 355-357, 377-385: the penalty's start, its factor, the passes and the stop
MU0, MU_FACTOR, MAX_PASS, CS_TOL = 1.0, 3.0, 10, 0.001
#: l. 386: wedges below 1e-10 set to 0; l. 422-423: p_mTradeAutarkyTol, a link's trade below it counts as none
CAL_ZERO, AUTARKY_TOL = 1e-10, 0.001
EUR_TO_KEUR = 1000.0


def pool_of(region: str) -> str:
    """The pool of a CAPRI region: its member state's two letters (manure_pool_costs.csv's codes)."""
    return region[:2]


def calibrate(pools, es, third, price_bas, cost):
    """CAPRI's m_mPoolMarketCal for one nutrient: (wedges {pool: Cal}, flows {(k, l): T}, IPOPT's last status).
    es, third, price_bas per pool; cost {(k, l): c_kl} over the links."""
    import casadi as ca
    links = sorted(cost)
    n, L = len(pools), len(links)
    ix = {p: i for i, p in enumerate(pools)}
    P, Cal = ca.SX.sym("v_mPoolPrice", n), ca.SX.sym("v_mPoolPriceCal", n)
    T, G = ca.SX.sym("v_mPoolExports", L), ca.SX.sym("v_mPoolCSGap", L)
    mu = ca.SX.sym("p_mu")
    g, lbg, ubg = [], [], []
    for k in pools:
        out_ = [T[t] for t, (a, b) in enumerate(links) if a == k]
        in_ = [T[t] for t, (a, b) in enumerate(links) if b == k]
        g.append(e_mPoolClear(out_, in_, float(es[k]), float(third.get(k, 0.0))))
        lbg.append(0.0); ubg.append(0.0)
    for k in pools:
        g.append(e_mPoolPriceCal(P[ix[k]], float(price_bas[k]), Cal[ix[k]]))
        lbg.append(0.0); ubg.append(0.0)
    for t, (a, b) in enumerate(links):
        g.append(e_mPoolPriceEq(P[ix[b]], P[ix[a]], cost[(a, b)]))
        g.append(e_mPoolCSCal(P[ix[b]], P[ix[a]], cost[(a, b)], T[t], G[t]))
        lbg += [-np.inf, -np.inf]; ubg += [0.0, 0.0]
    f = e_mPoolObjeCal([Cal[i] for i in range(n)], [G[t] for t in range(L)], mu)
    S = ca.nlpsol("m_mPoolMarketCal", "ipopt", {"x": ca.vertcat(P, Cal, T, G), "f": f, "g": ca.vertcat(*g), "p": mu},
                  {"ipopt.print_level": 0, "print_time": 0, "ipopt.tol": 1e-10, "ipopt.max_iter": 5000})
    lbx = np.r_[np.full(2 * n, -np.inf), np.zeros(L), np.full(L, -np.inf)]
    ubx = np.full(2 * n + 2 * L, np.inf)
    x = np.r_[[float(price_bas[k]) for k in pools], np.zeros(n + 2 * L)]
    m = MU0
    for _ in range(MAX_PASS + 1):
        x = np.asarray(S(x0=x, lbx=lbx, ubx=ubx, lbg=lbg, ubg=ubg, p=m)["x"]).ravel()
        if abs(x[2 * n + L:].sum()) < CS_TOL:
            break
        m *= MU_FACTOR
    lbx[2 * n + L:] = 0.0; ubx[2 * n + L:] = 0.0                     # the last solve with the gaps fixed at 0
    x = np.asarray(S(x0=x, lbx=lbx, ubx=ubx, lbg=lbg, ubg=ubg, p=m)["x"]).ravel()
    status = str(S.stats().get("return_status"))
    if status not in ("Solve_Succeeded", "Solved_To_Acceptable_Level"):
        raise SystemExit(f"m_mPoolMarketCal: IPOPT {status}")
    cal = {k: float(x[n + ix[k]]) for k in pools}
    cal = {k: (0.0 if abs(v) < CAL_ZERO else v) for k, v in cal.items()}
    return (cal,
            {lk: float(x[2 * n + t]) for t, lk in enumerate(links)}, status)


KEEP_BAS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / "manure_pool_inputs_bas.parquet"
OUT_BAS = DATA_DIR / "2017" / "environment" / "manure_pool_calibration_2017.csv"


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, choices=(2017,) + SIMULATION_YEARS,
                    help="a simulation year (CAPRI's baseline of the year) or 2017 (the base year)")
    a = ap.parse_args()
    # at the base year (KNOWN_ISSUES K252): CAPRI's calibration on the base year's records (p_priorMTrade postMode,
    # the third-country exports, the pool price at "BAS"; tools/build/build_manure_pool_market.py --year 2017), the
    # haul cost not inflated (p_infl^(2017 - 2017) = 1)
    base = a.year == 2017
    src = read_source(KEEP_BAS if base else keep_path(a.year))
    infl = _money.deflator(a.year)
    out = OUT_BAS if base else out_path(a.year)
    pbas_item = "pool_price" if base else "pool_price_bas"
    km = pd.read_csv(COSTS, float_precision="round_trip")
    rows = []
    for fo in ("MANN", "MANP", "MANK"):
        s = src[src.fout == fo]
        val = lambda it: s[s["item"] == it].groupby(s.capri_region.map(pool_of)).value  # noqa: E731
        es, third, pbas = val("base_net_export_kt").sum(), val("third_country_kt").sum(), val(pbas_item).first()
        pools = sorted(es.index)
        cost = {(a, b): (FIX_LOAD_COST + VAR_HAUL_COST * infl * float(d)) / CONTENT_PERCENT * 100.0
                for a, b, d in zip(km["from"], km["to"], km.km) if a in es.index and b in es.index and d > 0}
        cal, flow, _ = calibrate(pools, es, third, pbas, cost)
        for k in pools:
            rows.append([fo, "price_cal_eur_t", k, "", cal[k]])
            rows.append([fo, "price_cal", k, "", cal[k] / EUR_TO_KEUR / infl])
        for (a, b), v in sorted(flow.items()):
            if v >= AUTARKY_TOL:
                rows.append([fo, "base_flow_kt", a, b, v])
        for (a, b), c in sorted(cost.items()):
            rows.append([fo, "trade_cost", a, b, c / EUR_TO_KEUR / infl])
        print(fo, "wedges", {k: f"{v:.2f}" for k, v in cal.items() if abs(v) > 1e-6},
              "flows", {f"{a}->{b}": f"{v:.3f}" for (a, b), v in flow.items() if v >= AUTARKY_TOL})
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["fout", "item", "pool", "to_pool", "value"])
        w.writerows(rows)
    print(f"{out}: {len(rows)} records")


if __name__ == "__main__":
    main()
