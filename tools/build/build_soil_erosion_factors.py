"""CAPRI's soil erosion factors (the RUSLE soil loss of reports/soil_erosion.gms, data of reports/def_cbalance.gms):

- capri_data/2017/environment/soil_erosion_klsrp.csv (region, crop, klsr, klsrp): p_klsrp(RALL, COLS, klsrpdim) of
  dat/envind/KLSRP_factors_NUTS2_crop.gdx (def_cbalance.gms l. 1517; R x K x LS and the support practices P per NUTS 2
  region and crop, JRC's 1 km grid averaged), with CAPRI's idled histosols IHISCR / IHISGR (l. 1577-1578);
- capri_data/2017/environment/soil_erosion_cc_factors.csv (country, crop, cc): TABLE p_CcFactorsData(COLS, RALL)
  (l. 1520-1566) with CAPRI's corrections for GRAE, MAIF and the idled histosols (l. 1570-1576);
- capri_data/2017/environment/soil_erosion_cm_factors.csv (region, ctillage, ccover, cresidues, csummercover): TABLE
  p_CmFactorsData(RALL, Cmfactors) (l. 1587-) and p_Cmsummercover (l. 1820-), the management factors.

The gdx is the project lead's file of 28 November 2026 (capri_sources/received/2026-11-28_dep8), extracted to
capri_data/sources/raw/capri/dat/envind/klsrp_factors_nuts2_crop.parquet, which the builder reads; the tables and
statements come from CAPRI's GAMS source (capri_sources/gams/reports/def_cbalance.gms, star 3.0).

CAPRI's GAMS (reports/def_cbalance.gms l. 1570-1578):

            p_CcFactorsData("GRAE",NUTS0)=0.05;
        *     MAIF which although harvested earlier, if straw is left on the ground can be assimilated to MAIZ
            p_CcFactorsData("MAIF",NUTS0)=0.38;
        *   mblz: To take into account the area of fallowed or rewetted histosols (IHISCR and IHISGR):
        *   As rewetted histotols are expected to be long-term, we assume there is a permanent vegetation cover and no draining, so very low erosion
        *   with p_ccfactor similar to that of permanent grassland and p_klsrp similar to the lowest crops and grassland values as organic soils should be in the flat areas
             p_CcFactorsData(idlHisAct,NUTS0)=0.05;
             p_klsrp(RALL,"IHISCR",klsrpdim)= smin(arbact,p_klsrp(RALL,arbact,klsrpdim));
             p_klsrp(RALL,"IHISGR",klsrpdim)= min(p_klsrp(RALL,"GRAI",klsrpdim),p_klsrp(RALL,"GRAE",klsrpdim));

Usage: python3 tools/build/build_soil_erosion_factors.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT)] + [str(ROOT / "tools" / _d) for _d in ("lib", "build")]
from paths import SOURCES  # noqa: E402
from gams_text import read_text, table  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402

GMS = SOURCES / "gams" / "reports" / "def_cbalance.gms"
KLSRP_GDX = SOURCES / "received" / "2026-11-28_dep8" / "KLSRP_factors_NUTS2_crop.gdx"
EXTRACT = DATA_DIR / "sources" / "raw" / "capri" / "dat" / "envind" / "klsrp_factors_nuts2_crop.parquet"
OUT = DATA_DIR / "2017" / "environment"
#: CAPRI's idled histosols (idlHisAct)
IDL_HIS = ("IHISCR", "IHISGR")


def klsrp_rows(rec) -> list:
    """(region, crop, klsr, klsrp) of p_klsrp with CAPRI's idled histosols (def_cbalance.gms l. 1577-1578): IHISGR
    the smaller of GRAI's and GRAE's (a missing record 0, as GAMS's min); IHISCR the smallest over arbAct
    (MCACT not GRSACT, sets.gms l. 2234-2238, 2946), which holds IHISCR itself, unset at that point: 0, so no record
    (GAMS stores no zeros), in every region."""
    d = {}
    for r, c, k, v in rec:
        d.setdefault((r, c), {})[k.upper()] = float(v)
    for r in sorted({r for r, _c in d}):
        for k in ("KLSR", "KLSRP"):
            v = min(d.get((r, "GRAI"), {}).get(k, 0.0), d.get((r, "GRAE"), {}).get(k, 0.0))
            if v:
                d.setdefault((r, "IHISGR"), {})[k] = v
    return [(r, c, v.get("KLSR"), v.get("KLSRP")) for (r, c), v in sorted(d.items())]


def cc_rows() -> list:
    """(country, crop, cc): p_CcFactorsData with CAPRI's corrections (l. 1570-1576): GRAE 0.05, MAIF 0.38 and the
    idled histosols 0.05 in every member state (NUTS0)."""
    t = {(c, r): v for c, r, v in table(GMS, "p_CcFactorsData", 1)}
    nuts0 = sorted({r for _c, r in t})
    for r in nuts0:
        t[("GRAE", r)] = 0.05
        t[("MAIF", r)] = 0.38
        for h in IDL_HIS:
            t[(h, r)] = 0.05
    return [(r, c, v) for (c, r), v in sorted(t.items(), key=lambda kv: (kv[0][1], kv[0][0]))]


def cm_rows() -> list:
    """(region, ctillage, ccover, cresidues, csummercover): p_CmFactorsData and p_Cmsummercover (0.2 in every NUTS 2
    region, the statements' values where set; l. 1820-)."""
    t = {}
    for r, k, v in table(GMS, "p_CmFactorsData", 1):
        t.setdefault(r, {})[k.upper()] = v
    text = read_text(GMS)
    sc = {m.group(1).upper(): float(m.group(2))
          for m in re.finditer(r'^\s*p_Cmsummercover\("([A-Za-z0-9]+)"\)\s*=\s*([0-9.]+)\s*;', text, flags=re.M | re.I)}
    m = re.search(r"^\s*p_Cmsummercover\(srnuts2\)\s*=\s*([0-9.]+)\s*;", text, flags=re.M | re.I)
    default = float(m.group(1)) if m else None
    regs = sorted(set(t) | set(sc))
    return [(r, t.get(r, {}).get("CTILLAGE"), t.get(r, {}).get("CCOVER"), t.get(r, {}).get("CRESIDUES"),
             sc.get(r, default)) for r in regs]


def main():
    if KLSRP_GDX.exists():
        from _gdx import read_symbol
        rec = sorted((str(r), str(c), str(k), float(v)) for r, c, k, v in read_symbol(KLSRP_GDX, "p_KLSRP"))
        write_source(pd.DataFrame(rec, columns=["region", "crop", "dim", "value"]), EXTRACT, index=False)
    rec = [(x.region, x.crop, x.dim, float(x.value))
           for x in read_source(EXTRACT, keep_default_na=False).itertuples(index=False)]
    OUT.mkdir(parents=True, exist_ok=True)
    k = pd.DataFrame(klsrp_rows(rec), columns=["region", "crop", "klsr", "klsrp"])
    k.to_csv(OUT / "soil_erosion_klsrp.csv", index=False)
    c = pd.DataFrame(cc_rows(), columns=["country", "crop", "cc"])
    c.to_csv(OUT / "soil_erosion_cc_factors.csv", index=False)
    m = pd.DataFrame(cm_rows(), columns=["region", "ctillage", "ccover", "cresidues", "csummercover"])
    m.to_csv(OUT / "soil_erosion_cm_factors.csv", index=False)
    print(f"wrote soil_erosion_klsrp.csv ({len(k)} rows, {k.region.nunique()} regions), soil_erosion_cc_factors.csv "
          f"({len(c)} rows), soil_erosion_cm_factors.csv ({len(m)} rows)")


if __name__ == "__main__":
    main()
