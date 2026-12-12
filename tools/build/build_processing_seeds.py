"""CAPRI's oilseed crushing per behavioural region, for the market's processing block (arm/market_model.gms ProcMargO_,
ProcNQ_, ProcO_, procYield_).

CAPRI, per behavioural region RMS and oilseed SED with its oil OIL and cake CAK:
    margin   v_procMarg(SED) = - v_arm1Price(RM, SED) + PRCY_CAK x v_prodPrice(CAK) + PRCY_OIL x v_prodPrice(OIL)
    crush    PROC(SED) = cnst + sum_y H(SED, y) x margin_y / P_INPE            (ProcNQ_; H in processing_nq_hessian.csv)
    output   PROD(OIL) = PROC(SED) x yield(OIL), PROD(CAK) = PROC(SED) x yield(CAK)   (ProcO_)
    yields   CET in the oil/cake producer price ratio with p_rhoProc = 0.01 (arm/market1.gms l. 185), corrected to keep
             the calibration point's mass balance (procYield_)
The prices enter as changes from the calibration point: ARM1P of the seed in the region's market region (RMS_TO_RM),
PPRI of the oil and cake in the behavioural region.

Output: the year's market folder, processing_seeds_<year>.csv (below)
    rms, model_region, seed, oil, cake, proc_kt, arm1p_seed, prcy_oil, prcy_cake, ppri_oil, ppri_cake, prod_oil_kt,
    prod_cake_kt, rho_proc
from CAPRI's 2030 calibration (data_market_1730defaulta, Data_CAL, 'CAL'). A region is listed where CAPRI crushes the
seed (PROC > 0) and produces its oil or cake.

    python tools/build/build_processing_seeds.py [--year 2030 | 2017]

The year (--year, KNOWN_ISSUES K253): 2030 (the default) CAPRI's 2030 calibration point, Data_CAL 'CAL', written to
capri_data/baselines/capri_greendeal_ref/1730/market/processing_seeds_2030.csv (capri_data/2017/market/processing_seeds.csv until
4 December 2026); 2017, the base year, CAPRI's ex-post point, Data_CAL 'BAS' (arm/load_cal.gms l. 170-245: the
ex-post mode's CAL is DATA_CAL 'BAS'; data_market_1730defaulta's 'BAS' records equal the 1717 copy's), written to
capri_data/2017/market/processing_seeds_2017.csv.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
DATA = ExportListing("data_market_1730defaulta.csv")
#: the column of the calibration point by year (the ex-post mode's is the base year's, Data_CAL "BAS")
DATA_COL = {2030: "CAL", 2017: "BAS"}
CHAINS = {"RAPE": ("RAPO", "RAPC"), "SUNF": ("SUNO", "SUNC"), "SOYA": ("SOYO", "SOYC")}
RHO_PROC = 0.01                       # arm/market1.gms l. 185: p_rhoProc(RMS,SED) = 0.01
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from _model_regions import EU_MS2 as _EU_FROM_DATA  # noqa: E402  (capri_data/codes/eu_market_blocks.csv)
EU = set(_EU_FROM_DATA)                                  # CAPRI's EU member states, from the data


def num(s: str) -> float:
    s = s.rstrip(",").strip()
    return 0.0 if s.lower() in ("eps", "na", "undf", "") else float(s)


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2030, choices=sorted(DATA_COL))
    year = ap.parse_args().year
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.inputs import year_dir
    OUT = year_dir(DATA_DIR, year) / "market" / f"processing_seeds_{year}.csv"
    sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build")]
    from _market_regions import model_region  # the market's grouping step (tools/lib/_market_regions.py)
    goods = set(CHAINS) | {x for oc in CHAINS.values() for x in oc}
    pat = re.compile(r"^'([^']*)'\.'(PROC|PROD|PRCY|PPRI|ARM1P)'\.'([A-Z]+)'\.'" + DATA_COL[year] + r"'\s+(\S+)")
    v = {}
    for line in open(DATA, encoding="latin-1"):
        if not line.startswith("'"):
            continue
        m = pat.match(line)
        if m and m.group(3) in goods:
            v[(m.group(1), m.group(2), m.group(3))] = num(m.group(4))
    r2m = _read_csv(DATA_DIR / "codes" / "rms_to_rm.csv")      # CAPRI's RMS_TO_RM
    r2m = dict(zip(r2m.rms, r2m.rm))
    # CAPRI's behavioural regions (set RMS; aggregates such as EU, MER or the trade blocks also carry data rows)
    rms_set = set(_read_csv(DATA_DIR / "codes" / "rms.csv")["rms"])
    rms_all = sorted({r for (r, it, g) in v if it == "PROC" and r in rms_set})
    mreg = model_region
    rows = []
    for r in rms_all:
        for s, (o, c) in CHAINS.items():
            q = v.get((r, "PROC", s), 0.0)
            po, pc = v.get((r, "PROD", o), 0.0), v.get((r, "PROD", c), 0.0)
            if q <= 0 or (po <= 0 and pc <= 0):
                continue
            rows.append(dict(rms=r, model_region=mreg(r), seed=s, oil=o, cake=c, proc_kt=q,
                             arm1p_seed=v.get((r2m.get(r, r), "ARM1P", s), float("nan")),
                             prcy_oil=v.get((r, "PRCY", o), 0.0), prcy_cake=v.get((r, "PRCY", c), 0.0),
                             ppri_oil=v.get((r, "PPRI", o), 0.0), ppri_cake=v.get((r, "PPRI", c), 0.0),
                             prod_oil_kt=po, prod_cake_kt=pc, rho_proc=RHO_PROC))
    t = pd.DataFrame(rows)
    t.to_csv(OUT, index=False, lineterminator="\n")
    bad = t[~(t.arm1p_seed > 0)]
    print(f"wrote {OUT.relative_to(ROOT)}: {len(t)} region-seeds in {t.rms.nunique()} regions; "
          f"without a seed Armington price: {len(bad)}")
    # check: PRCY reproduces CAPRI's oil and cake output at the calibration point
    err = ((t.proc_kt * t.prcy_oil - t.prod_oil_kt).abs() / t.prod_oil_kt.where(t.prod_oil_kt > 0)).max()
    print(f"max relative error of PROC x PRCY against PROD (oil): {err:.2e}")


if __name__ == "__main__":
    main()
