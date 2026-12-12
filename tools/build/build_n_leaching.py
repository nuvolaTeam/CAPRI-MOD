"""CAPRI's leaching of the soil N surplus (supply/supply_model.gms LEACHN_, e_nitrBal_) and the indirect N2O of leached
and run-off N (supply_model.gms GWPN2OLEA_; envind/gases.gms l. 696-745), per CAPRI region.

CAPRI (capmod: ghgAbatement on, endoLeach on, leachIpcc off) solves the share of the soil surplus lost by leaching as

  v_nitrBalance(Leach) = p_Nemidat(NITF, N, Leach, Surf)
      x (1 - 0.35 x WinterCov - nminSh x sum_fert (shares + AECM) x NO3SLEA - nmanSh x sum_fert (...) x NO3MLEA
           + v_ammoAppLeaAgg)                                         (B1: options capri-mod has)
      x (1 - nminSh x tillage NO3SLEA - nmanSh x tillage NO3MLEA - buffer strips - biodiversity - biochar)   (B2)

p_Nemidat Leach = rLFrest LFsoil (endoLeach on; ammo.gms l. 673-677: tools/build/build_n_cascade.py, n_cascade_region.csv
leach); accumulation and mineralisation are 0 since MITERRA 120407 (ammo.gms l. 664-669), so p_nitrBalance(Leach) is
p_Nemidat itself. CAPRI reports LEACHI = SURSOI x v_nitrBalance.l (reports/calc_nbalance.gms l. 290), so its
realised share is LEACHI / SURSOI.

capri-mod has no tillage, buffer strips, biodiversity or biochar options: B2 is held at the level of CAPRI's Green
Deal reference with endogenous technologies (the 'ini' run): R = leach_ini / (leach_base x B1 at CAPRI's initial
shares), computed in capri_mod/supply/n_leaching.py from this file's leach_ini (REGISTERED).

Data read: capri_data/sources/intermediate/capri_res/gd2030_endotech_ini_nbalance.parquet, CAPRI's regional N balance of the run
(tools/build/extract_gd2030_nbalance.py; this builder extracted it until 29 October 2026)

Data written
  n_leaching_region_<year>.csv in the year's folder (capri_data/2017/abatement/ammonia/n_leaching_region.csv until
  5 December 2026): region, leach_base, leach_ini, exp_imp
      leach_base  p_Nemidat(NITF, N, Leach, Surf) (n_cascade_region_<year>.csv leach)
      leach_ini   LEACHI / SURSOI of the run (CAPRI's v_nitrBalance(Leach) there)
      exp_imp     EXPPRD / IMPORT of the year's N balance (capri_gnb_components_<year>.csv; the supply model's %data%)

The year (--year, KNOWN_ISSUES K253): 2030 (the default), CAPRI's Green Deal reference with endogenous technologies
('ini' run) and CAPRI's 2030 reference, as above; 2017, the base year: CAPREG's 2017 results, LEACHI / SURSOI of its
"NITF" column (res_17<CC>/DATA2 of the raw set, "Y", kept in capreg_y_2017.parquet; per ha of UAAR both, so the ratio is the share; CAPREG has no
options: the share at the data's own technology) and EXPPRD / IMPORT of capri_gnb_components_2017.csv (CAPREG's 2017
balance), on CAPRI's regional units and member states (CAPREG's NUTS1 rows left out).

    python tools/build/build_n_leaching.py [--year 2030 | 2017 | 2040 | 2050 [--raw DIR]]
"""
from __future__ import annotations

import sys
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
import sys as _sys_sio  # noqa: E402
_sys_sio.path.insert(0, str(ROOT / "tools" / "lib"))
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
SRC = DATA_DIR / "sources" / "intermediate" / "capri_res" / "gd2030_endotech_ini_nbalance.parquet"


def run_nbalance(year: int = 2030) -> Path:
    """The regional N balance of CAPRI's Green Deal reference run with endogenous technologies of a simulation year
    (tools/build/extract_gd2030_nbalance.py --year)."""
    return DATA_DIR / "sources" / "intermediate" / "capri_res" / f"gd{int(year)}_endotech_ini_nbalance.parquet"


def capreg_nbalance(raw=None):
    """{region: {LEACHI, SURSOI}}: CAPREG's 2017 results' "NITF" column (res_17<CC>/DATA2, "Y"; the kept extract
    capri_data/sources/raw/capri/results/capreg/capreg_y_2017.parquet, tools/lib/_year_io.capreg_y) on CAPRI's regions."""
    from _year_io import capreg_y
    t = capreg_y(raw)
    t = t[t["activity"].isin(["LEACHI", "SURSOI"]) & (t["item"] == "NITF")]
    d = {}
    for r in t.itertuples(index=False):
        d.setdefault(r.region, {})[r.activity] = float(r.value)
    return d


def build(year=2030, raw=None):
    from _year_io import ypath
    d = {}
    if int(year) != 2017:
        for r in source_records(run_nbalance(year)):
            d.setdefault(r["region"], {})[r["item"]] = float(r["value"])
    else:
        d = capreg_nbalance(raw)
    base = {}
    for r in csv.DictReader(open(ypath("abatement/ammonia/n_cascade_region_{SIMY}.csv", year))):
        if r["factor"] == "leach":
            base[r["region"]] = float(r["value"])
    gnb = {}
    for r in csv.DictReader(open(ypath("environment/capri_gnb_components_{SIMY}.csv", year))):
        gnb.setdefault(r["capri_region"], {})[r["item"]] = float(r["kg_n_per_ha"])
    rows = []
    for reg in sorted(set(base) | set(d)):
        x = d.get(reg, {})
        s, l_ = x.get("SURSOI", 0.0), x.get("LEACHI", 0.0)
        ini = l_ / s if s > 0 else None
        g = gnb.get(reg, {})
        e = g["EXPPRD"] / g["IMPORT"] if g.get("IMPORT", 0.0) > 0 and "EXPPRD" in g else None
        if reg not in base and ini is None:
            continue
        rows.append([reg, base.get(reg, ""), "" if ini is None else ini, "" if e is None else e])
    out = ypath("abatement/ammonia/n_leaching_region_{SIMY}.csv", year)
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["region", "leach_base", "leach_ini", "exp_imp"])
        w.writerows(rows)
    return rows


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, choices=(2017, 2030, 2040, 2050))
    ap.add_argument("--raw", default=None, help="the raw set's capri folder: re-extract CAPREG's kept rows from it")
    a = ap.parse_args()
    rows = build(a.year, a.raw)
    print(len(rows), "regions")
    for r in rows:
        if r[0] in ("DE110000", "NL220000", "PL220000", "DK000000", "FRH00000"):
            print(r)
