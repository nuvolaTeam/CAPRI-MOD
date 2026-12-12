"""CAPRI's gross phosphate (P2O5) balance (reports/calc_nbalance.gms, FNUT = PHOF), the coefficients the environmental
accounts need that capri-mod did not have yet, and CAPRI's own balance items for the comparison.

CAPRI's P balance, per region, in 1000 t P2O5 (dataOut '' . item . PHOF; 'perha' the same per ha of UAAR):
  EXCRET  = sum_MAACT LEVL x MANP x 0.001                                      (calc_nbalance.gms l. 144-146)
  MTRADE  = manure P2O5 net exports (v_manureExports - v_manureImports, ManureTradeNEW on)            (l. 175)
  MINFER  = NETF = -v_netPutQuant(PHOF), the mineral P2O5 bought                                      (l. 115)
  CRESID  = sum_MCACT LEVL x MANP(crop) x 0.001   (crop residues; for P nothing is netted out)          (l. 197-207)
  EXPPRD  = sum_MCACT LEVL x DATA(MCACT, PHOF) x 0.001, DATA(MCACT, PHOF) at that point still the retention
            (the crop's PRET in the results; the reported PHOF is the managed need, l. 45-46)                     (l. 55-59)
  RUNANI  = sum_MAACT LEVL x MANP x RunTot(N) x 0.001 (l. 71, 103-106: the N runoff share of the manure applied to its P;
            "202102al - RUNANI should happen also for P and K with the same loss factor?", l. 70)
  IMPORT  = EXCRET - MTRADE + MINFER + CRESID                                                          (l. 237-243)
  SURTOT  = IMPORT - EXPPRD                                                                             (l. 305-313)
  SURSOI  = SURTOT - RUNANI                                                                             (l. 247-262)
(the supply model's own e_SURSOIHa for PHOF has no runoff term: v_gasrunani is MANN-only; supply_model.gms l. 1322)

Sources (each run's dataOut; by default from the raw set as tools/lib/raw_set.ExportListing writes it, until 9 December
2026 the dumps in capri_sources/exports)
  --ref  res_2_1730greendeal_refdefaulta (CAPRI's Green Deal 2030 reference, the run every other 2030 coefficient
         of capri-mod comes from: tools/build/build_npk_balance_2030.py, build_capri_crop_n_coefs.py)
  --ini  res_2_1730greendeal_refpol_endotech_all_inidefaulta (the same reference with endogenous technologies at
         their initial shares, the run the N cascade and leaching checks use: tools/build/build_n_leaching.py)

Data written
  capri_data/sources/intermediate/capri_res/gd2030_ref_pbalance.parquet          region, col, row, value: the extract of --ref (the
      regional items above for PHOF, UAAR LEVL, and per elementary crop LEVL, PRET, PCRD); the input of this builder
  capri_data/sources/intermediate/capri_res/gd2030_endotech_ini_pbalance.parquet  the same for --ini, plus per elementary animal activity
      LEVL, MANP, MANN, RUNANI (kg per head, RUNANI/MANN = CAPRI's v_emiLoss(N, RunTot)); validation only
      (capri_mod/tests/test_p_balance.py)
  capri_data/baselines/capri_greendeal_ref/1730/environment/p_balance_crop_coefs_2030.csv  capri_region, model_crop, levl_kha, pret_kg_ha, pcrd_kg_ha:
      CAPRI's P2O5 retention (removal, EXPPRD) and crop residue output (CRESID) per ha of the model's crops (CAPRI crops
      pooled into model crops by area as tools/build/build_npk_balance_2030.py does: MAIZ and TWIN as CAPRI (the model's
      CORN and WINE until 4 December 2026); GRAE and
      GRAI the model's own since 7 November 2026)

The builder checks the identities above on both runs (every region with a UAAR): the sums of the crop and animal
coefficients against CAPRI's regional items, and the balance identities.

    python tools/build/build_p_balance.py [--ref res_2_1730greendeal_refdefaulta.zip] [--ini res_..._inidefaulta.csv]

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md): the same
coefficients from CAPREG's 2017 balance (DATA2 at "Y" of res_17<CC>, CAPRI's ex-post data; the regional PHOF items, UAAR,
the crops' LEVL, PRET, PCRD), kept with --download as capri_data/sources/intermediate/capri_res/capreg2017_pbalance.parquet,
checked with the same identities. Output: capri_data/2017/environment/p_balance_crop_coefs_2017.csv.

    python tools/build/build_p_balance.py --year 2017 [--download]
"""
from __future__ import annotations

import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path

import pandas as pd
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
SRC_DIR = DATA_DIR / "sources" / "intermediate" / "capri_res"
SRC_REF = SRC_DIR / "gd2030_ref_pbalance.parquet"
SRC_INI = SRC_DIR / "gd2030_endotech_ini_pbalance.parquet"
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "p_balance_crop_coefs_2030.csv"


def year_files(year: int):
    """The reference's and the ini run's kept extracts and the output of a simulation year (2030's as above)."""
    code = f"17{str(year)[-2:]}"
    return (SRC_DIR / f"gd{year}_ref_pbalance.parquet", SRC_DIR / f"gd{year}_endotech_ini_pbalance.parquet",
            DATA_DIR / "baselines" / "capri_greendeal_ref" / code / "environment" / f"p_balance_crop_coefs_{year}.csv")

ITEMS = ("EXCRET", "MTRADE", "MINFER", "NETF", "CRESID", "EXPPRD", "RUNANI", "IMPORT", "SURTOT", "SURSOI")
#: CAPRI's elementary crop activities (sets.gms MCACT), as tools/build/build_npk_balance_2030.py
CROPS = ("SWHE", "DWHE", "RYEM", "BARL", "OATS", "MAIZ", "OCER", "PARI", "RAPE", "SUNF", "SOYA", "OOIL", "OIND", "NURS",
         "FLOW", "OCRO", "NECR", "MAIF", "ROOF", "OFAR", "GRAE", "GRAI", "PULS", "POTA", "SUGB", "TEXT", "TOBA", "TOMA",
         "OVEG", "APPL", "OFRU", "CITR", "TAGR", "TABO", "TWIN", "OLIV", "FALL", "ISET", "GSET", "TSET", "VSET", "NONF")
#: CAPRI's elementary animal activities (sets.gms MAACT; BULL and BULH are the low- and high-intensity bulls, DCOW,
#: BULF, HEIF, CALV, SOWS, ... aggregates)
ANIMALS = ("DCOL", "DCOH", "BULL", "BULH", "HEIL", "HEIH", "HEIR", "CAFF", "CAFR", "CAMF", "CAMR", "SCOW", "SHGM", "SHGF",
           "PIGF", "SOWS", "HENS", "POUF")
#: model crop <- CAPRI crops (tools/build/build_npk_balance_2030.py MODEL)
MODEL = {"MAIZ": ("MAIZ",), "TWIN": ("TWIN",)}   # (GRAS = GRAE + GRAI until 7 November 2026)
#  (VSET and FALL the model's own since 7 November 2026; before SETA = FALL + VSET + ISET + GSET + TSET; ISET, GSET
#  and TSET have no area in CAPRI's 2017 and 2030 data)

def record_pattern(year: int = 2030):
    """A region's dataOut record at the simulation year: region . '' . column . row . year value."""
    return re.compile(r"^'([A-Z0-9]{8})'\.''\.'([A-Za-z0-9_]+)'\.'([A-Za-z0-9_]+)'\.'" + str(year) + r"'\s+([-\d.Ee+]+)")


RX = record_pattern(2030)


def _wanted(col: str, row: str, animals: bool) -> bool:
    if row == "PHOF" and col in ITEMS:
        return True
    if col == "UAAR" and row == "LEVL":
        return True
    if col in CROPS and row in ("LEVL", "PRET", "PCRD"):
        return True
    return animals and col in ANIMALS and row in ("LEVL", "MANP", "MANN", "RUNANI")


def extract(dump: Path, out: Path, animals: bool, year: int = 2030) -> int:
    """The P balance rows of a CAPRI result dump (zip with one csv, or the csv) -> out (region, col, row, value)."""
    if dump.suffix == ".zip":
        import io
        import zipfile
        z = zipfile.ZipFile(dump)                         # every member in order, as unzip -p
        lines = (line for name in z.namelist() if not name.endswith("/")
                 for line in io.TextIOWrapper(z.open(name), encoding="utf-8"))
    else:
        lines = open(dump)
    rows = []
    pattern = record_pattern(year)
    for line in lines:
        m = pattern.match(line)
        if m and _wanted(m.group(2), m.group(3), animals):
            v = float(m.group(4))
            if v != 0.0:
                rows.append((m.group(1), m.group(2), m.group(3), m.group(4)))
    write_source(pd.DataFrame(rows, columns=["region", "col", "row", "value"]), out, index=False)
    return len(rows)


def read(src: Path) -> dict:
    """{region: {(col, row): value}}"""
    d = defaultdict(dict)
    for r in source_records(src):
        d[r["region"]][(r["col"], r["row"])] = float(r["value"])
    return d


def check(d: dict, name: str, animals: bool, per_ha: bool = False) -> None:
    """CAPRI's identities on the run's own data: the items from the coefficients and the balance. per_ha: the balance
    items are kg per ha of UAAR (CAPREG's DATA2), so the totals from the coefficients are divided by UAAR."""
    worst = defaultdict(float)
    n = nr = 0
    for reg, x in d.items():
        if x.get(("UAAR", "LEVL"), 0.0) <= 0 or ("EXPPRD", "PHOF") not in x or not _has_p(x):
            continue
        n += 1
        it = lambda k: x.get((k, "PHOF"), 0.0)
        tot = 1.0 / x[("UAAR", "LEVL")] if per_ha else 1.0 / 1000.0
        calc = {
            "EXPPRD": sum(x.get((c, "LEVL"), 0.0) * x.get((c, "PRET"), 0.0) for c in CROPS) * tot,
            "CRESID": sum(x.get((c, "LEVL"), 0.0) * x.get((c, "PCRD"), 0.0) for c in CROPS) * tot,
            "IMPORT": it("EXCRET") - it("MTRADE") + it("MINFER") + it("CRESID"),
            "SURTOT": it("EXCRET") - it("MTRADE") + it("MINFER") + it("CRESID") - it("EXPPRD"),
            "SURSOI": it("EXCRET") - it("MTRADE") + it("MINFER") + it("CRESID") - it("EXPPRD") - it("RUNANI"),
            "MINFER": it("NETF") * (1000.0 * tot if per_ha else 1.0),
        }
        if animals:
            calc["EXCRET"] = sum(x.get((a, "LEVL"), 0.0) * x.get((a, "MANP"), 0.0) for a in ANIMALS) / 1000.0
            # per-activity RUNANI (MANN x RunTot) is reported for the NUTS2 regions, not for the member-state aggregates
            if any((a, "RUNANI") in x for a in ANIMALS):
                nr += 1
                calc["RUNANI"] = sum(x.get((a, "LEVL"), 0.0) * x.get((a, "MANP"), 0.0) * x.get((a, "RUNANI"), 0.0)
                                     / x[(a, "MANN")] for a in ANIMALS if x.get((a, "MANN"), 0.0) > 0) / 1000.0
        for k, v in calc.items():
            worst[k] = max(worst[k], abs(v - it(k)) / max(1.0, abs(it(k))))
    print(f"{name}: {n} regions ({nr} with per-activity RUNANI); largest deviation of CAPRI's formula from its item "
          f"(relative, at least 1 {'kg/ha' if per_ha else 'kt'}): " + ", ".join(f"{k} {v:.1e}" for k, v in sorted(worst.items())))


def _has_p(x: dict) -> bool:
    """The region holds crop P coefficients (CAPREG's NUTS1 aggregates and TUR hold crop levels without them)."""
    return any(x.get((c, k), 0.0) != 0 for c in CROPS for k in ("PRET", "PCRD"))


def build(d: dict, out: Path = None) -> int:
    rev = {c: mc for mc, cs in MODEL.items() for c in cs}
    rows = []
    skipped = []
    for reg in sorted(d):
        x = d[reg]
        lev = {c: x.get((c, "LEVL"), 0.0) for c in CROPS if x.get((c, "LEVL"), 0.0) > 0}
        if not lev:
            continue
        if not _has_p(x):
            skipped.append(reg)
            continue
        agg = {}
        for c, L in lev.items():
            mc = rev.get(c, c)
            a = agg.setdefault(mc, [0.0, 0.0, 0.0])
            a[0] += L
            a[1] += L * x.get((c, "PRET"), 0.0)
            a[2] += L * x.get((c, "PCRD"), 0.0)
        # (GRAE and GRAI on their own rows here too until 7 November 2026: the model's crops since)
        for mc, (L, pr, pc) in sorted(agg.items()):
            rows.append([reg, mc.lstrip("_"), f"{L:.10g}", f"{pr / L:.10g}", f"{pc / L:.10g}"])
    out = out or OUT
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["capri_region", "model_crop", "levl_kha", "pret_kg_ha", "pcrd_kg_ha"])
        w.writerows(rows)
    if skipped:
        print(f"{len(skipped)} regions with crop levels but no P coefficients left out: {' '.join(skipped)}")
    return len(rows)


SRC_17 = SRC_DIR / "capreg2017_pbalance.parquet"


def extract_2017() -> int:
    """CAPREG's 2017 P balance rows (DATA2 at "Y" of res_17<CC>, the raw set; the regional items' PHOF, UAAR LEVL,
    the crops' LEVL, PRET, PCRD) -> SRC_17 (region, col, row, value)."""
    import tempfile
    from huggingface_hub import snapshot_download
    frames = []
    with tempfile.TemporaryDirectory() as td:
        d = Path(snapshot_download("nuvolaTeam/capri-mod-raw", repo_type="dataset", local_dir=td,
                                   allow_patterns=["capri/results/capreg/res_17*/DATA2.parquet"]))
        for f in sorted((d / "capri" / "results" / "capreg").glob("res_17*")):
            t = pd.read_parquet(f / "DATA2.parquet")
            t = t[(t.d4 == "Y") & (t.special.fillna("") == "") & (t.value != 0)]
            keep = [_wanted(c, r, False) for c, r in zip(t.d2, t.d3)]
            t = t[keep]
            frames.append(pd.DataFrame({"region": t.d1.values, "col": t.d2.values, "row": t.d3.values,
                                        "value": [repr(float(v)) for v in t.value]}))
    write_source(pd.concat(frames, ignore_index=True), SRC_17, index=False)
    return sum(len(f) for f in frames)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", type=Path, help="a dump of the reference's dataOut, zip or text (default: the raw set)")
    ap.add_argument("--ini", type=Path, help="a dump of the ini run's dataOut (default: the raw set)")
    ap.add_argument("--year", type=int, default=2030, choices=(2017, 2030, 2040, 2050),
                    help="a simulation year (CAPRI's reference) or 2017 (CAPREG's base year)")
    ap.add_argument("--download", action="store_true", help="with --year 2017: read CAPREG's DATA2 from the raw set")
    a = ap.parse_args()
    from raw_set import ExportListing
    from _calibration import MARKET_DUMP
    reference_year = 2030 if a.year == 2017 else a.year
    code = f"17{str(reference_year)[-2:]}"
    a.ref = a.ref or ExportListing(f"{MARKET_DUMP[reference_year]}.txt")      # the reference's dataOut
    a.ini = a.ini or ExportListing(f"res_2_{code}greendeal_refpol_endotech_all_inidefaulta.csv")
    if a.year == 2017:
        if a.download:
            print(extract_2017(), "records ->", SRC_17.relative_to(ROOT))
        d17 = read(SRC_17)
        check(d17, "CAPREG 2017 (items per ha of UAAR)", animals=False, per_ha=True)
        out = DATA_DIR / "2017" / "environment" / "p_balance_crop_coefs_2017.csv"
        print(build(d17, out), "rows ->", out.relative_to(ROOT))
        return
    src_ref, src_ini, out = year_files(a.year)
    if a.ref.exists():
        print(extract(a.ref, src_ref, animals=False, year=a.year), "records ->", src_ref.relative_to(ROOT))
    if a.ini.exists():
        print(extract(a.ini, src_ini, animals=True, year=a.year), "records ->", src_ini.relative_to(ROOT))
    ref = read(src_ref)
    check(ref, "reference", animals=False)
    if src_ini.exists():
        check(read(src_ini), "ini", animals=True)
    out.parent.mkdir(parents=True, exist_ok=True)
    print(build(ref, out), "rows ->", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
