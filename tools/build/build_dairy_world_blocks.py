"""CAPRI's dairy block for the non-EU market regions.

CAPRI solves DairyNQ_, ProcMargM_ and FatsProtBal_ for every market region with dairy data, not only the
member states, and outside the EU raw milk comes from the market model's own supply function (the
normalised quadratic p_hessNQSupp, MILK row). So a non-EU region's butter, skimmed milk powder, cheese and
whey respond to dairy prices through its raw milk supply (CAPRI p_elasSupp MILK: NZL 0.72, USA 0.92) and its
dairies' choice of products (p_ElasDair: own-price elasticities around 1.5). The market used a flat 0.2-0.3
supply elasticity for each dairy product in every non-EU region (armington_params eps), so an EU supply cut
moved world dairy prices several times more than in CAPRI.

This builder takes, for every CAPRI market region outside the EU block (the EU member states of
dairy_processing.csv) that has a dairy Hessian - Norway included (trade region NO000000, KNOWN_ISSUES K56: CAPRI's
market region NO000000 with supply models; the market delivers its raw milk from its supply models instead of
the raw milk supply function, as CAPRI's RMSSUP) - from CAPRI's 2030 Green Deal reference market results and elasticities:
  quantities (PROD, PROC), fat and protein contents, producer prices, INPE, fat and protein prices,
  food use HCON, feed use FEED, extra-region trade (Imports_noIntra, Exports_noIntra) of the products,
  p_hessNQDairy (symmetric, MILK row reversed as in arm/market1.gms), p_hessNQSupp(MILK, MILK) (raw milk
  supply), p_ElasDem among the nine products,
and maps each region to the model's trade region (the market's grouping step, tools/lib/_market_regions.py: codes/model_market_regions.csv).

Outputs (the year's market folder, each name with _<year>):
  dairy_world_processing.csv   trade_region, rms, item, q_kt, proc_kt, fats_pct, prot_pct, price, hcon_kt,
                               feed_kt, net_imports_kt   (items: the nine products and MILK; rows INPE, FATS,
                               PROT carry the prices; row MILKSUP carries the raw milk supply slope h_milk)
  dairy_world_hessian.csv      rms, row, col, h
  dairy_world_demand_elas.csv  rms, row, col, elas

    python tools/build/build_dairy_world_blocks.py [--year 2030 | 2017]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, written to the baseline's year folder
(capri_data/baselines/capri_greendeal_ref/1730/market/; capri_data/2017/market/ without the year in the names until
5 December 2026); 2017, the base year, as CAPRI's ex-post mode (%BAS% = %SIM%) calibrates its market: the quantities,
contents and prices of CAPRI's base-year market solution (market_base_1717, the 2017 calibration run's dataOut, at
DATA_CAL "BAS": arm/load_cal.gms l. 170-245) and the terms of the elasticity file the base year takes
(tools/lib/_calibration.py: CAPRI's 2030 calibration, the project lead's choice (b) of 4 December 2026), written to
capri_data/2017/market/.
"""
from __future__ import annotations
import re, sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
_RES = DATA_DIR / "sources" / "raw" / "capri" / "results"
#: per year: CAPRI's market solution (its dataOut) and the year's label in it, and the rows kept from it
from _calibration import ELAS_CALIBRATION, MARKET_DUMP, elas_file  # noqa: E402  (the calibration a year takes)
DUMP = {year: ExportListing(f"{name}.txt") for year, name in MARKET_DUMP.items()}
SRC_MY = {year: _RES / name / f"dairy_world_dataout_{year}.parquet" for year, name in MARKET_DUMP.items()}


def elasticity_extract(year: int) -> Path:
    """The extract of the world dairy elasticities of the calibration a year takes (elas_2_1730defaulta's for 2017 and
    2030), named by that calibration's year: written by the run of that year only, the pipeline's one writer."""
    calibration_year = ELAS_CALIBRATION[year]
    return _RES / elas_file(calibration_year) / f"dairy_world_elasticities_{calibration_year}.parquet"
PRODUCTS = ("BUTT", "SMIP", "CHES", "FRMI", "CREM", "COCM", "WMIO", "CASE", "WHEP")
MLK = PRODUCTS + ("MILK",)
ITEMS = ("PROD", "PROC", "FATS", "PROT", "PPRI", "HCON", "FEED", "Imports_noIntra", "Exports_noIntra")


def extract(dump: Path, elas: Path, year: int):
    SRC_M = SRC_MY[year]
    pat = re.compile(r"^'([A-Z_0-9]+)'\.''\.'(" + "|".join(ITEMS) + r")'\.'([A-Z]+)'\.'" + str(year)
                     + r"'\s+([-\d.Ee+]+)")
    keep = set(MLK) | {"INPE", "FATS", "PROT"}
    rows = []
    for line in open(dump, errors="ignore"):
        if line.startswith("'"):
            m = pat.match(line)
            if m and m.group(3) in keep:
                rows.append(m.groups())
    write_source(pd.DataFrame(rows, columns=["region", "item", "product", "value"]), SRC_M, index=False)
    want = {"p_hessNQDairy", "p_ElasDem", "p_hessNQSupp"}
    cur, out = None, []
    pe = re.compile(r"^'([A-Z_0-9]+)'\.'([A-Z]+)'\.'([A-Z]+)'\.'CAL'\s+([-\d.Ee+]+)")
    for line in open(elas, errors="ignore"):
        if line.startswith("Parameter"):
            cur = line.split()[1].split("(")[0]
            continue
        if cur in want:
            m = pe.match(line)
            if m and m.group(2) in MLK and m.group(3) in MLK and (cur != "p_hessNQSupp" or m.group(2) == m.group(3) == "MILK"):
                out.append((cur,) + m.groups())
    # the elasticities' extract is the calibration's the year takes (the 2030 one for 2017 and 2030): written by the run
    # of that calibration's own year only, the pipeline's one writer of the file
    if year == ELAS_CALIBRATION[year]:
        write_source(pd.DataFrame(out, columns=["param", "rms", "row", "col", "value"]), elasticity_extract(year), index=False)
    print(f"extracted {len(rows)} market rows, {len(out)} elasticity rows")


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2030, choices=sorted(DUMP))
    year = ap.parse_args().year
    dump, elas = DUMP[year], ExportListing(f"{elas_file(year)}.csv")
    SRC_M = SRC_MY[year]
    if dump.exists() and elas.exists():
        SRC_M.parent.mkdir(parents=True, exist_ok=True)
        extract(dump, elas, year)
    sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.inputs import year_dir
    dest = year_dir(DATA_DIR, year) / "market"
    from _market_regions import model_region  # the market's grouping step (tools/lib/_market_regions.py)
    eu_block = set(_read_csv(dest / f"dairy_processing_{year}.csv")["ms"])   # build_dairy_processing.py's
    src = read_source(SRC_M)
    v = {(r.region, r.item, r.product): float(r.value) for r in src.itertuples()}
    el = read_source(elasticity_extract(year))
    hrms = set(el.loc[el.param == "p_hessNQDairy", "rms"])
    rms_all = sorted(r for r in hrms if r not in eu_block and v.get((r, "PROD", "MILK"), 0) > 0
                     and v.get((r, "PPRI", "INPE")))
    rows, hrows, erows = [], [], []
    for r in rms_all:
        tr = model_region(r)
        inpe = v[(r, "PPRI", "INPE")]
        rows += [{"trade_region": tr, "rms": r, "item": x, "price": v.get((r, "PPRI", x), 0.0)} for x in ("INPE", "FATS", "PROT")]
        hs = el[(el.param == "p_hessNQSupp") & (el.rms == r)]
        rows.append({"trade_region": tr, "rms": r, "item": "MILKSUP", "price": float(hs["value"].iloc[0]) if len(hs) else 0.0})
        for k in MLK:
            q = v.get((r, "PROD", k), 0.0)
            if not q > 0:
                continue
            rows.append({"trade_region": tr, "rms": r, "item": k, "q_kt": q,
                         "proc_kt": v.get((r, "PROC", k), 0.0) if k != "MILK" else 0.0,
                         "fats_pct": v.get((r, "FATS", k), 0.0), "prot_pct": v.get((r, "PROT", k), 0.0),
                         "price": v.get((r, "PPRI", k), 0.0), "hcon_kt": v.get((r, "HCON", k), 0.0),
                         "feed_kt": v.get((r, "FEED", k), 0.0),
                         "net_imports_kt": v.get((r, "Imports_noIntra", k), 0.0) - v.get((r, "Exports_noIntra", k), 0.0)})
        H = defaultdict(float)
        for e in el[(el.param == "p_hessNQDairy") & (el.rms == r)].itertuples():
            H[(e.row, e.col)] = e.value
        for (i, j), x in list(H.items()):
            if (j, i) not in H:
                H[(j, i)] = x
        for (i, j), x in H.items():
            if x != 0 and v.get((r, "PROD", i), 0) > 0 and v.get((r, "PROD", j), 0) > 0:
                hrows.append({"rms": r, "row": i, "col": j, "h": -x if i == "MILK" else x})
        for e in el[(el.param == "p_ElasDem") & (el.rms == r)].itertuples():
            if e.row in PRODUCTS and e.col in PRODUCTS:
                erows.append({"rms": r, "row": e.row, "col": e.col, "elas": e.value})
    out = pd.DataFrame(rows)
    out.to_csv(dest / f"dairy_world_processing_{year}.csv", index=False)
    pd.DataFrame(hrows).to_csv(dest / f"dairy_world_hessian_{year}.csv", index=False)
    pd.DataFrame(erows).to_csv(dest / f"dairy_world_demand_elas_{year}.csv", index=False)

    # checks: fat and protein balance per region; raw milk supply elasticity
    print(f"{len(rms_all)} CAPRI regions -> trade regions {sorted(out.trade_region.unique())}")
    worst = 0.0
    for r in rms_all:
        s = out[(out.rms == r) & out["item"].isin(MLK)]
        if "MILK" not in set(s["item"]):
            continue
        m = s[s["item"] == "MILK"].iloc[0]; p = s[s["item"] != "MILK"]
        for col in ("fats_pct", "prot_pct"):
            lhs, rhs = m.q_kt * m[col], float(((p.q_kt - p.proc_kt) * p[col]).sum())
            if lhs > 0:
                worst = max(worst, abs(rhs / lhs - 1))
    print(f"fat/protein balance: worst relative closure {worst:.2e}")
    ms = out[out["item"] == "MILKSUP"].set_index("rms")["price"]
    for r in ("USA", "NZL", "IND", "AUS", "BRA", "CHN"):
        if r in ms.index:
            q = float(out[(out.rms == r) & (out["item"] == "MILK")]["q_kt"].iloc[0])
            p = v[(r, "PPRI", "MILK")]; inpe = v[(r, "PPRI", "INPE")]
            print(f"  {r}: raw milk {q:9.0f} kt, supply elasticity {ms[r] * p / inpe / q:.2f}")


if __name__ == "__main__":
    main()
