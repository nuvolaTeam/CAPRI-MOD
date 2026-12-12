r"""The data of CAPRI's land owners' welfare in the non-EU market regions (reports/welfare.gms l. 345-400, %supremaMrk%
on): the land-use elasticities p_elasLU at the calibration point and each region's input price index, and CAPRI's
own Green Deal step's rents and land owners' surplus per land type as the check.

Inputs, from the raw set nuvolaTeam/capri-mod-raw (a local copy of its capri/ folder with --raw, else the files
downloaded; huggingface_hub, its own token file, never printed):
- results/simini/sim_ini_21730/p_elasLU.parquet: p_elasLU(RMS, luEla, luEla1, "CAL");
- results/simini/sim_ini_21730/DATA.parquet: DATA(RMS, "PPri", "Inpe", "CAL") (welfare.gms divides the rents by it);
- results/capmod/res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA/dataOut.parquet: the
  step's D_AREA and ProfitLandUse per land type (the check, not a model input).
The land types' levels and rents at the calibration point are the land market's (noneu_land_market_2030.csv land_kha,
rent: sim_ini's LEVL and D_AREA at CAL, the same numbers).

- results/arm/elas_2_1730defaulta/p_hessNQSupp.parquet: the record order of CAPRI's 2030 market supply Hessian, which
  is GAMS's label order (the universe's): the order of reports/welfare.gms's LOOP over XX1 (l. 305), the products'
  attribution of the farms' profit (since 2 December 2026, register DEP-43);
- results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet and the Green Deal step's: PROFITAGR and PPRI per
  product of the non-EU market regions (the check of the attribution, not a model input).

Outputs: capri_data/2017/market/noneu_land_elas.csv (rms, lu, lu1, elas, inpe),
capri_data/2017/market/noneu_supply_order.csv (capri_x, position: CAPRI's label order of the supply netputs),
capri_data/validation/greendeal_2030/noneu_landuse_welfare.csv (rms, lu, d_area, profit_landuse: CAPRI's Green Deal
step, CAPRI's 2030 money, EUR per ha and EUR million) and capri_data/validation/greendeal_2030/noneu_profitagr.csv
(run "ref" or "gd", rms, capri_x, ppri, profitagr: CAPRI's 2030 reference of the Green Deal group and its Green Deal
step, EUR per t (rents EUR per ha) and EUR million).
Checked (capri_mod/tests/test_noneu_land_welfare.py): CAPRI's formula on these data and the step's rents gives the
step's ProfitLandUse in all 45 regions and six land types (1 December 2026: the largest relative difference 0); the
products' attribution on the model's tables and the reference run's prices gives the reference run's PROFITAGR per
product (2 December 2026).

    python tools/build/build_noneu_land_welfare.py [--raw RAW_DIR] [--year 2030 | 2017]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, the land elasticities written to the baseline's year
folder as noneu_land_elas_2030.csv (capri_data/2017/market/noneu_land_elas.csv until 5 December 2026); 2017, the base
year: capri_data/2017/market/noneu_land_elas_2017.csv only, the 2030 calibration's p_elasLU (the project lead's choice
(b)) with the index at the base year, DATA(RMS, "PPri", "Inpe", "BAS") (1, p_infl ** 0); the land market of the year
(noneu_land_market_<year>.csv) for its regions.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
from capri_mod.csvio import read_csv  # noqa: E402  (exact float reads)

MKT = DATA_DIR / "2017" / "market"
#: the 2030 calibration's land market and supply functions (their year's folder since 5 December 2026, K253)
MKT30 = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market"
OUT_CHECK = DATA_DIR / "validation" / "greendeal_2030" / "noneu_landuse_welfare.csv"
RAW_REPO = "nuvolaTeam/capri-mod-raw"
RAW_ELAS = "results/simini/sim_ini_21730/p_elasLU.parquet"
RAW_DATA = "results/simini/sim_ini_21730/DATA.parquet"
RAW_GD = ("results/capmod/res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA/"
          "dataOut.parquet")
RAW_REF = "results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet"
RAW_HESS = "results/arm/elas_2_1730defaulta/p_hessNQSupp.parquet"
OUT_ORDER = MKT / "noneu_supply_order.csv"
OUT_AGR = DATA_DIR / "validation" / "greendeal_2030" / "noneu_profitagr.csv"


def label_order(h: pd.DataFrame) -> list:
    """The labels of CAPRI's supply Hessian in GAMS's order: GDX records are sorted by the labels' universe positions,
    so each region's row labels (d2) and each row's column labels (d3) come in that order; their merge (a topological
    order of the pairs seen, ties by first appearance) is the universe order of the labels used. Raises on a conflict."""
    import heapq
    seqs = [list(dict.fromkeys(g.d2)) for _, g in h.groupby("d1", sort=False)]
    seqs += [list(dict.fromkeys(g.d3)) for _, g in h.groupby(["d1", "d2"], sort=False)]
    first, succ, indeg = {}, {}, {}
    for s in seqs:
        for a in s:
            if a not in first:
                first[a] = len(first)
                succ[a], indeg[a] = set(), 0
        for a, b in zip(s, s[1:]):
            if b not in succ[a]:
                succ[a].add(b)
                indeg[b] += 1
    heap = [(first[n], n) for n in first if indeg[n] == 0]
    heapq.heapify(heap)
    out = []
    while heap:
        _, n = heapq.heappop(heap)
        out.append(n)
        for m in succ[n]:
            indeg[m] -= 1
            if indeg[m] == 0:
                heapq.heappush(heap, (first[m], m))
    if len(out) != len(first):
        raise ValueError("p_hessNQSupp: the record order is not one label order")
    return out
#: CAPRI's luEla (arm/arm_sets.gms l. 378-385): the land types kept (the order of the welfare's loop is
#: capri_mod/market/welfare.py LU_ELA's)
LU_ELA = ("FORE", "ARTIF", "OLND", "TCRP", "FODFAL", "FRUN")


def raw_file(raw, rel: str) -> Path:
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path)
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2017))
    a = ap.parse_args()
    from capri_mod.data.inputs import year_dir
    year = a.year
    mkt = year_dir(DATA_DIR, year) / "market"
    OUT = mkt / f"noneu_land_elas_{year}.csv"
    point = "CAL" if year == 2030 else "BAS"          # the index's point: the 2030 calibration's, or the base data
    lm = read_csv(mkt / f"noneu_land_market_{year}.csv", keep_default_na=False)
    rms_list = sorted(set(lm.rms))
    e = pd.read_parquet(raw_file(a.raw, RAW_ELAS))
    if e["special"].fillna("").ne("").any():
        raise ValueError("p_elasLU: special values")
    e = e[(e.d4 == "CAL") & e.d1.isin(rms_list) & e.d2.isin(LU_ELA) & e.d3.isin(LU_ELA)]
    d = pd.read_parquet(raw_file(a.raw, RAW_DATA), columns=["d1", "d2", "d3", "d4", "value", "special"])
    d = d[d.d1.isin(rms_list) & (d.d2 == "PPRI") & (d.d3 == "INPE") & (d.d4 == point)]
    inpe = {r_.d1: float(r_.value) for r_ in d.itertuples(index=False)}
    missing = sorted(set(rms_list) - set(inpe))
    if missing:
        raise ValueError(f"sim_ini DATA: no PPri Inpe {point} for {missing}")
    rows = [(r_.d1, r_.d2, r_.d3, repr(float(r_.value)), repr(inpe[r_.d1])) for r_ in e.itertuples(index=False)]
    out = pd.DataFrame(rows, columns=["rms", "lu", "lu1", "elas", "inpe"]).sort_values(["rms", "lu", "lu1"])
    out.to_csv(OUT, index=False, lineterminator="\n")
    if year != 2030:                                   # the check files and the label order: 2030's only
        print(f"{OUT.relative_to(ROOT)}: {out.rms.nunique()} regions, {len(out)} rows; INPE {sorted(set(inpe.values()))}")
        return
    g = pd.read_parquet(raw_file(a.raw, RAW_GD))
    g = g[g.d1.isin(rms_list) & (g.d2 == "") & g.d3.isin(LU_ELA) & g.d4.isin(["D_AREA", "ProfitLandUse"])
          & (g.d5 == "2030")]
    p = g.pivot_table(index=["d1", "d3"], columns="d4", values="value", aggfunc="first").reset_index()
    chk = pd.DataFrame({"rms": p.d1, "lu": p.d3, "d_area": [repr(float(v)) for v in p["D_AREA"]],
                        "profit_landuse": [repr(float(v)) for v in p["ProfitLandUse"]]}).sort_values(["rms", "lu"])
    OUT_CHECK.parent.mkdir(parents=True, exist_ok=True)
    chk.to_csv(OUT_CHECK, index=False, lineterminator="\n")
    # CAPRI's label order of the supply netputs (the welfare loop's order, reports/welfare.gms l. 305)
    h = pd.read_parquet(raw_file(a.raw, RAW_HESS), columns=["d1", "d2", "d3", "d4"])
    order = label_order(h[h.d4 == "CAL"])
    pd.DataFrame({"capri_x": order, "position": range(1, len(order) + 1)}).to_csv(OUT_ORDER, index=False,
                                                                                  lineterminator="\n")
    # CAPRI's PROFITAGR and PPRI per product of the regions with market supply functions, the reference and the step
    nq = read_csv(MKT30 / "noneu_market_supply_nq_2030.csv", keep_default_na=False)
    rms_nq = sorted(set(nq.rms))
    rows = []
    for run, rel in (("ref", RAW_REF), ("gd", RAW_GD)):
        g = pd.read_parquet(raw_file(a.raw, rel))
        g = g[g.d1.isin(rms_nq) & (g.d2 == "") & g.d3.isin(["PROFITAGR", "PPRI"]) & (g.d5 == "2030")]
        p = g.pivot_table(index=["d1", "d4"], columns="d3", values="value", aggfunc="first").reset_index()
        p = p[p["PROFITAGR"].notna()] if "PROFITAGR" in p else p.iloc[0:0]
        rows += [(run, t.d1, t.d4, repr(float(t.PPRI)) if t.PPRI == t.PPRI else "", repr(float(t.PROFITAGR)))
                 for t in p.itertuples(index=False)]
    agr = pd.DataFrame(rows, columns=["run", "rms", "capri_x", "ppri", "profitagr"]).sort_values(["run", "rms", "capri_x"])
    agr.to_csv(OUT_AGR, index=False, lineterminator="\n")
    print(f"{OUT.relative_to(ROOT)}: {out.rms.nunique()} regions, {len(out)} rows; "
          f"{OUT_CHECK.relative_to(ROOT)}: {len(chk)} rows; {OUT_ORDER.relative_to(ROOT)}: {len(order)} labels; "
          f"{OUT_AGR.relative_to(ROOT)}: {len(agr)} rows")


if __name__ == "__main__":
    main()
