"""R2b of the base-year port (plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md, section 2): the fertiliser distribution's
prior bounds at the base year (capri_mod/fert/equations/ferttrm_cor_tj.p_priFertDist_bounds, fert/ferttrm_cor_tj.gms
l. 796-890) against the bounds CAPRI stored at "BAS" (results/fert/priFertDist_<CC>1730defaulta on the raw set;
fert/store_ferttrm_results.gms l. 103-109 copies the "y" priMin and priMax to the target year).

For each member state, on CAPREG's base-year data:
- DATA at "Y": the regional units' records of res_17<CC>'s DATA2, with the crops' nutrient needs recomputed as the
  retention fertned.gms writes before the estimation (capreg.gms l. 2090; res_17 holds the managed need written after
  it, l. 2431: capri_mod/pipeline/capreg/base_year_fert.DATA_FNUT_retention), aggregated to the member state and its
  NUTS 1 regions as the estimation's driver does (l. 103-183, ferttrm_cor_tj.aggregate_to_ms_and_nuts1); the crops'
  levels and deliveries (MANN, MANP, MANK) as stored (fert/ferttrm_cor_tj.gms l. 1986-1996 writes the aggregates
  only);
- p_nitrFact, p_nitrBalance and p_emiLoss: the time series task's file of the country (Capreg_tseries/<CC>_17);
- the priors at "BAS": CAPRI's stored priMode and accuracy (R1's port reproduces them,
  tools/check/check_capreg_fert_priors_2017.py), copied to "y" by supply/set_fert_priors.gms
  (capri_mod/supply/equations/set_fert_priors.p_priFertDist_y).
RUNR is the member state, its NUTS 1 regions and its regional units (l. 195-198). Within 1e-9 relative is a match;
within 1% (the project lead's tolerance) is reported apart.

    python tools/check/check_capreg_fert_bounds_2017.py [--countries DK,AT,...] [--out FILE.csv]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT)]
from raw_set import country_sources, symbol  # noqa: E402
from capri_mod.data.definitions import capri_pairs, capri_set  # noqa: E402
from capri_mod.fert.equations import ferttrm_cor_tj as T  # noqa: E402
from capri_mod.pipeline.capreg import base_year_fert as BF  # noqa: E402
from capri_mod.supply.equations.set_fert_priors import p_priFertDist_y  # noqa: E402
from capri_mod.projection.equations import load_base_data_and_trends as ly  # noqa: E402

TOL = 1e-9
PARTS = BF.fertned_parts()


def _records(folder: str, name: str, upper=()) -> dict:
    """{key tuple: value} of a symbol on the raw set; the dimensions in `upper` (0-based) upper-cased."""
    t = symbol(folder, name)
    dims = [c for c in t.columns if c.startswith("d")]
    out = {}
    for k, v in zip(t[dims].itertuples(index=False, name=None), t["value"]):
        k = tuple(str(x).upper() if i in upper else str(x) for i, x in enumerate(k))
        out[k] = float(v)
    return out


def _time_series_folder(cc: str) -> str:
    return f"results/capreg/Capreg_tseries/{'TUR' if cc == 'TU' else cc}_17"


def check_country(cc: str, year_sets: ly.YearSets) -> pd.DataFrame:
    ms = next(m for m in year_sets.MS if m[:2] == cc[:2])
    nuts1 = sorted(r for r in capri_set("SRNUTS1") if r != ms and (ms, r) in year_sets.MAP_RR)
    ru = sorted(r for r in year_sets.RU if r == ms or (ms, r) in year_sets.MAP_RR)
    members = {n1: [u for u in ru if (n1, u) in year_sets.MAP_RR] for n1 in nuts1}
    runr = sorted({ms} | set(nuts1) | set(ru))
    res = symbol(f"results/capreg/res_17{cc}", "DATA2")
    res = res[(res.d4 == "Y") & res.d1.isin(ru) & res.value.notna()]
    DATA = {(r, c, w): float(v) for r, c, w, v in zip(res.d1, res.d2, res.d3, res.value)}
    ts = _time_series_folder(cc)
    p_nitrFact = _records(ts, "p_nitrFact", upper=(2,))
    p_nitrBalance = _records(ts, "p_nitrBalance", upper=(1,))
    p_emiLoss = _records(ts, "p_emiLoss", upper=(2, 3))
    MCACT, MPACT, MAACT = capri_set("MCACT"), capri_set("MPACT"), capri_set("MAACT")
    pact_to_y: dict = {}
    for crop, output in capri_pairs("PACT_TO_Y"):
        pact_to_y.setdefault(crop, []).append(output)
    msres = symbol(f"results/capreg/res_17{cc}", "DATA2")
    msres = msres[(msres.d4 == "Y") & (msres.d1 == ms) & msres.value.notna()]
    ms_data = {(r, c, w): float(v) for r, c, w, v in zip(msres.d1, msres.d2, msres.d3, msres.value)}
    BF.DATA_FNUT_retention(DATA, ru, ms, MCACT, capri_set("FNUT"), pact_to_y, PARTS, ms_data)
    T.aggregate_to_ms_and_nuts1(DATA, p_nitrFact, p_emiLoss, ms, ru, members, MPACT, MCACT, MAACT,
                                capri_set("FNUT"), capri_set("FOUT"))
    cact_to_ngrp: dict = {}
    for crop, group in capri_pairs("CACT_TO_NGRP"):
        cact_to_ngrp.setdefault(group, []).append(crop)
    stored = _records(f"results/fert/priFertDist_{cc}1730defaulta", "p_priFertDist")
    inputs = {k: v for k, v in stored.items() if k[5] == "BAS" and k[1] in ("priMode", "accuracy")}
    y = p_priFertDist_y(inputs, DATA, runr, "priMode", "BAS", cact_to_ngrp, capri_set("PERM_NGRP"))
    port = T.p_priFertDist_bounds(y, DATA, p_nitrBalance, p_nitrFact, runr, ms, ru, MCACT, cact_to_ngrp,
                                  capri_pairs("FOUT_T_N"))
    port = {k[:5]: v for k, v in port.items() if k[0] in set(runr)}
    capri = {k[:5]: v for k, v in stored.items() if k[5] == "BAS" and k[1] in ("priMin", "priMax") and k[0] in set(runr)}
    rows = []
    for k in sorted(set(port) | set(capri)):
        p, c = port.get(k), capri.get(k)
        if p is None or c is None:
            result = "port only" if c is None else "CAPRI only"
        elif abs(p - c) <= TOL * max(1.0, abs(c)):
            result = "match"
        elif abs(p - c) <= 0.01 * abs(c):
            result = "within 1%"
        else:
            result = "differs"
        level = "member state" if k[0] == ms else ("NUTS 1" if k[0] in nuts1 else "regional unit")
        rows.append((cc, level, *k, p, c, result))
    return pd.DataFrame(rows, columns=["ms", "level", "region", "stat", "distpos", "fnut", "ngrp", "port", "capri",
                                       "result"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--countries", default="")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    ccs = [c for c in a.countries.split(",") if c] or \
        [s_.split("priFertDist_")[1][:2] for s_ in country_sources("results/fert/priFertDist_<CC>1730defaulta")]
    year_sets = ly.YearSets.from_codes()
    d = pd.concat([check_country(cc, year_sets) for cc in ccs], ignore_index=True)
    if a.out:
        d.to_csv(a.out, index=False)
    print(d.groupby(["level", "distpos", "stat", "result"]).size().unstack(fill_value=0).to_string())
    bad = d[~d.result.isin(("match", "within 1%"))]
    if len(bad):
        print("\nnot matching (first 25):\n" + bad.head(25).to_string(index=False))
    print(f"\n{len(ccs)} member states: {int((d.result == 'match').sum())} of {len(d)} bounds match, "
          f"{int((d.result == 'within 1%').sum())} within 1%")


if __name__ == "__main__":
    main()
