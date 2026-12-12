"""CAPRI's voluntary-coupled-support experiment, 2030: the reference and the run without VCS.

Two CAPRI capmod runs from the project lead's installation, identical settings (META compared:
only the scenario differs; both with the new manure trade module on):

  res_2_1730cap_after_2014_refdefaultA.gdx                                      cap_after_2014\\ref
  res_2_1730cap_after_2014_without_voluntary_coupled_support_0_1_MMOndefaultA   ...\\without_voluntary_coupled_support
      (pol_input/cap_after_2014/without_voluntary_coupled_support.gms: voluntaryCoupledSupportFile
       = void.gms, BPS convergence and greening as in the reference)

Kept, year 2030 (current prices, as CAPRI stores them):
  supply rows  (region, activity, item)  item in LEVL, PRME (PROD, YILD at EU and member-state level); regions EU27yr19, member
               states and NUTS2 (CAPRI 8-character codes)
  market rows  (region, product, item)   item in UVAP, UVAG, MAPR, HCON, IMPT, EXPT; EU27yr19 and
               member states (CAPRI stores them as region.''.item.product)

Output: capri_data/validation/coupled_support_2030/capri_vcs_effect.csv
        (region, activity, item, ref, novcs, pct_change)

    python tools/build/extract_capri_vcs_pair.py REF.gdx NOVCS.csv [--lib-dir DIR]  (default: $CAPRI_GDXLIB)
"""
from __future__ import annotations

import sys
import os
import argparse, re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
SUP_ITEMS = {"LEVL", "PRME", "PROD", "YILD"}
MKT_ITEMS = {"UVAP", "UVAG", "MAPR", "HCON", "IMPT", "EXPT"}
REG = re.compile(r"^(EU27yr19|[A-Z]{2}[0-9A-Z]{6})$")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from _model_regions import EU_MS2 as _EU_FROM_DATA  # noqa: E402  (capri_data/codes/eu_market_blocks.csv)
EU_MS = set(_EU_FROM_DATA)                                  # CAPRI's EU member states, from the data


def _keep(r, q, a, i):
    if q != "" or not REG.match(r) or not (r == "EU27yr19" or r[:2] in EU_MS):
        return None
    if i in SUP_ITEMS:
        # PROD and YILD at EU and member-state level only (NUTS2 rows unused; package size)
        if i in ("PROD", "YILD") and not (r == "EU27yr19" or r.endswith("000000")):
            return None
        return (r, a, i)
    if a in MKT_ITEMS and (r == "EU27yr19" or r.endswith("000000")):
        return (r, i, a)                     # market row: item and product swapped in CAPRI
    return None


def read_gdx(path, lib, keep=None):
    """dataOut's 2030 rows of a CAPRI result file that keep (default _keep) selects: {key: level}."""
    keep = keep or _keep
    from gams.core import gdx
    h = gdx.new_gdxHandle_tp()
    ok, msg = gdx.gdxCreateD(h, lib, gdx.GMS_SSSIZE)
    if not ok:
        raise SystemExit(msg)
    gdx.gdxOpenRead(h, str(path))
    _, idx = gdx.gdxFindSymbol(h, "dataOut")
    _, nrec = gdx.gdxDataReadStrStart(h, idx)
    out = {}
    for _ in range(nrec):
        ok, k, v, _ = gdx.gdxDataReadStr(h)
        if not ok:
            break
        if k[4] != "2030":
            continue
        key = keep(k[0], k[1], k[2], k[3])
        if key:
            out[key] = float(v[gdx.GMS_VAL_LEVEL])
    gdx.gdxDataReadDone(h); gdx.gdxClose(h)
    return out


def read_raw(source, keep=None, raw=None):
    """read_gdx's records from the raw set: dataOut's 2030 rows of the CAPRI result file `source` (its folder in the
    raw set, e.g. "results/capmod/res_2_1730greendeal_refdefaulta"; tools/lib/raw_set.dataout) that keep selects;
    GAMS's Eps as 0."""
    keep = keep or _keep
    from raw_set import dataout
    t = dataout(source, filters=[("d5", "=", "2030")], raw=raw)
    out = {}
    for r, q, a, i, v in zip(t.d1, t.d2, t.d3, t.d4, t.value):
        key = keep(r, q, a, i)
        if key:
            out[key] = float(v)
    return out


def read_dump(path):
    pat = re.compile(r"^'([^']*)'\.'([^']*)'\.'([^']*)'\.'([^']*)'\.'2030'\s+([-0-9.Ee+]+)")
    out = {}
    with open(path, errors="ignore") as fh:
        for line in fh:
            m = pat.match(line)
            if m:
                key = _keep(m.group(1), m.group(2), m.group(3), m.group(4))
                if key:
                    out[key] = float(m.group(5))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ref_gdx", type=Path)
    ap.add_argument("novcs_dump", type=Path)
    ap.add_argument("--lib-dir", default=os.environ.get("CAPRI_GDXLIB", ""))  # folder of libgdxcclib64.so (README section 3)
    a = ap.parse_args()
    ref = read_gdx(a.ref_gdx, a.lib_dir)
    nov = read_dump(a.novcs_dump)
    keys = sorted(set(ref) | set(nov))
    df = pd.DataFrame([(r, act, it, ref.get((r, act, it)), nov.get((r, act, it))) for (r, act, it) in keys],
                      columns=["region", "activity", "item", "ref", "novcs"])
    df["pct_change"] = 100.0 * (df["novcs"] / df["ref"] - 1.0)
    df.loc[~(df["ref"].abs() > 1e-9), "pct_change"] = float("nan")
    dest = DATA_DIR / "validation" / "coupled_support_2030"
    dest.mkdir(parents=True, exist_ok=True)
    df.to_csv(dest / "capri_vcs_effect.csv", index=False)
    eu = df[(df.region == "EU27yr19") & (df.item == "LEVL")].set_index("activity")["pct_change"].dropna()
    print(f"wrote capri_vcs_effect.csv: {len(df)} rows ({len(ref)} ref, {len(nov)} without VCS)")
    print("EU27 levels, % change:", eu.reindex(["DCOL", "DCOH", "SCOW", "BULL", "BULH", "HEIL", "HEIH", "SHGM", "SHGF",
                                               "SOYA", "PULS", "SUGB", "DWHE", "TOMA", "GRAS"]).round(1).dropna().to_dict())


if __name__ == "__main__":
    main()
