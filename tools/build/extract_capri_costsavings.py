"""CAPRI's mitigation calibration runs: levels and marginals of v_Miti (costsavings_ini / _max).

CAPRI calibrates the cost functions of its breeding, low-N feed, feed supplement (linseed, nitrate,
3-NOP; line_nitr.gms), histosol fallowing, winter cover and tillage options on the marginal values of the implementation shares in two supply-only runs
(%ghgTechCali% = ini: options at their initial shares, = max: at their maximum shares), stored as
%results_in%\\envind\\costsavings_<ini|max>_<NTSLVL><BAS><SIM><miti_data_type>.gdx and loaded by
envind/breeding.gms, low_n_feed.gms, no_histosols.gms, cover_crops.gms, tillage.gms:
    costsaving0 (ini) / costsaving1 (max) = v_Miti.m / (LEVL x DAYS/365)   (per activity unit)

Input: the project lead's costsavings_ini_21730_jul15.gdx and costsavings_max_21730_jul15.gdx (2030, jul15 mitigation
data) on the raw set (results/envind/costsavings_<ini|max>_21730_jul15, tools/lib/raw_set.py; until 9 December 2026 their
gdxdumps, whose numbers have 15 significant digits). Kept: v_Miti records of the options TECHS with a level or a
marginal other than GAMS's default 0 (the records a gdxdump lists), EU regions (CAPRI 8-character codes); Eps as 0.

Output: capri_data/sources/intermediate/ghgtech/capri_costsavings_2030.parquet
        (region, activity, technology, target, run, level, marginal)

    python tools/build/extract_capri_costsavings.py [--raw DIR]   # DIR: a local copy of the raw set's capri/ folder
"""
from __future__ import annotations
import sys
import argparse, re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
PAT = re.compile(r"^'([^']*)'\.'([^']*)'\.'([^']*)'\.'([^']*)'\.(L|M)\s+(\S+?),?\s*$")


def _num(v):
    """GAMS values: Eps is zero; +Inf/-Inf/NA are not values (None)."""
    v = v.strip().rstrip(",")
    if v.upper() == "EPS":
        return 0.0
    try:
        return float(v)
    except ValueError:
        return None


TECHS = {"GENET_YLD", "GENET_EFF", "GENET_REP", "LOWNFEED", "FALLOW", "WINTERCOV", "CONSTILL", "NOTILL", "LEGSH",
         # feed supplements (envind/line_nitr.gms; the port of CAPRI's feed options): the totals carry costs and maximum shares
         "LINE_TOT", "NITR_TOT", "3NOP_TOT"}


def read(path, run):
    rec = {}
    in_v = False
    with open(path, errors="ignore") as fh:
        for line in fh:
            if line.startswith("positive Variable v_Miti") or line.startswith("Variable v_Miti"):
                in_v = True
                continue
            if in_v and (line.startswith("/;") or line.startswith("free ") or line.startswith("positive Variable")):
                break
            if not in_v:
                continue
            m = PAT.match(line)
            if not m:
                continue
            reg, act, tech, tgt, att, val = m.groups()
            if tech.upper() not in TECHS:
                continue
            k = (reg, act, tech, tgt, run)
            d = rec.setdefault(k, {"level": 0.0, "marginal": 0.0})
            x = _num(val)
            if x is not None:
                d["level" if att == "L" else "marginal"] = x
    return rec


def read_raw(run, raw=None, year: int = 2030):
    """read's records from the raw set: v_Miti of costsavings_<run>_21730_jul15 for the options TECHS, where the level
    or the marginal is not GAMS's default 0 (or is Eps), in the file's order; a +Inf, -Inf or NA level or marginal is not
    a value (kept at 0, as read leaves it)."""
    import math
    import sys as _s
    _s.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
    import pyarrow.parquet as pq
    from raw_set import raw_file
    f = raw_file(f"results/envind/costsavings_{run}_217{str(year)[-2:]}_jul15/v_Miti.parquet", raw)
    # CAPRI's labels as written (LegSh, lowNFeed, 3NOP_tot, ...): the options matched without case, as GAMS does
    techs = [x for x in pq.read_table(f, columns=["d3"]).column("d3").unique().to_pylist() if x.upper() in TECHS]
    t = pq.read_table(f, columns=["d1", "d2", "d3", "d4", "level", "marginal", "special"],
                      filters=[("d3", "in", techs)]).to_pandas()
    t = t[t.d3.str.upper().isin(TECHS)]
    sp = t.special.fillna("").astype(str)
    rec = {}
    for reg, act, tech, tgt, lv, mg, s_ in zip(t.d1, t.d2, t.d3, t.d4, t.level, t.marginal, sp):
        has_l, has_m = (lv != 0 or "level:EPS" in s_), (mg != 0 or "marginal:EPS" in s_)
        if not (has_l or has_m):
            continue
        d = rec.setdefault((reg, act, tech, tgt, run), {"level": 0.0, "marginal": 0.0})
        if has_l and math.isfinite(lv):
            d["level"] = float(lv)
        if has_m and math.isfinite(mg):
            d["marginal"] = float(mg)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2040, 2050),
                    help="the simulation year of CAPRI's mitigation calibration runs (costsavings_<run>_2<BAS><SIMY>)")
    a = ap.parse_args()
    rows = []
    for run in ("ini", "max"):
        for (reg, act, tech, tgt, r), d in read_raw(run, a.raw, a.year).items():
            rows.append((reg, act, tech, tgt, r, d["level"], d["marginal"]))
    out = pd.DataFrame(rows, columns=["region", "activity", "technology", "target", "run", "level", "marginal"])
    dest = DATA_DIR / "sources" / "intermediate" / "ghgtech" / f"capri_costsavings_{a.year}.parquet"
    import sys as _sys_sio
    _sys_sio.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
    from _sources_io import write_source
    write_source(out, dest, index=False)
    print(f"wrote {dest.name}: {len(out)} rows")
    print(out.groupby(["technology", "target", "run"]).agg(n=("level", "size"), level_med=("level", "median"),
                                                          marg_med=("marginal", "median")).to_string())


if __name__ == "__main__":
    main()
