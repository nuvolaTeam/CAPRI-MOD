"""CAPRI inputs of the remaining mitigation options (feed additives, genetics, soil), to CSV.

  trends_1730 (results\\baseline, DATA2)    -> dairy milk yields COMI per region (the genetics
                                               options benchmark against DK, FI, PT, SE;
                                               envind/breeding.gms l. 101). Only these
                                               records are kept (552 of 252,425).
  fedcof.gms (dat\\feed)                     -> p_nutCont (nutrient contents of feedstuffs;
                                               line_nitr.gms uses the OOIL row)

Both from the raw set (results/baseline/trends_1730's DATA2; dat/feed/fedcof's p_nutCont, the GAMS table as
tools/build/publish_capri_gms_tables.py reads it); until 9 December 2026 from the dumps trends_1730.csv and fedcof.gms
in an uploads folder (the argument, still accepted: the same records).

The milk yields are CAPRI's 2030 trends (trends_1730: base 2017, simulation 2030), written as trends_milk_yield_2030.csv
in capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation (KNOWN_ISSUES K253; trends_milk_yield_1730.csv in
capri_data/2017/abatement/mitigation until 5 December 2026), a builder's input (build_genetics_effects.py).

Usage: python tools/build/build_mitigation_inputs.py [<uploads folder with trends_1730.csv and fedcof.gms>]
"""
import csv, importlib.util, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))         # tools/lib/paths.py
OUT = DATA_DIR / "2017" / "abatement" / "mitigation"


def _mod(name):
    from paths import tool_file as _tool_file      # tools/lib/paths.py: a tool by name, in whichever tools/ folder
    spec = importlib.util.spec_from_file_location(name, _tool_file(name))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def write(name, header, rows, folder=None):
    with open((folder or OUT) / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return len(rows)


def main(up: Path | None = None, year: int = 2030):
    OUT.mkdir(parents=True, exist_ok=True)
    rep = {}
    # 1) dairy milk yields from the baseline trends (COMI of the dairy activities, year Y)
    rows = []
    if up is None:
        from raw_set import symbol
        trends = f"results/baseline/trends_17{str(year)[-2:]}"
        d = symbol(trends, "DATA2")
        d = d[d.d2.str.fullmatch("DCO[LHW]") & (d.d3 == "COMI") & (d.d4 == "Y")]
        if (d.special.fillna("") != "").any():
            raise SystemExit(f"{trends} DATA2: a dairy COMI that is not a number")
        rows = [[r, a, float(v)] for r, a, v in zip(d.d1, d.d2, d.value)]
    else:
        pat = re.compile(r"^'([^']+)'\.'(DCO[LHW])'\.'COMI'\.'Y'\s+([-+0-9.eE]+)")
        with open(up / f"trends_17{str(year)[-2:]}.csv", encoding="latin-1") as f:
            for line in f:
                m = pat.match(line)
                if m:
                    rows.append([m.group(1), m.group(2), float(m.group(3))])
    from _year_io import ypath
    milk_yield_file = ypath("abatement/mitigation/trends_milk_yield_{SIMY}.csv", year)
    milk_yield_file.parent.mkdir(parents=True, exist_ok=True)
    rep[milk_yield_file.stem] = write(milk_yield_file.stem, ["region", "activity", "milk_yield_kg"], rows,
                                      milk_yield_file.parent)
    if year != 2030:                    # the feeds' nutrient contents, of no simulation year: written by the 2030 run
        return rep
    # (tillageCover, ccEfa and the winter-cover shares p_winterCoverShare0 were written here until 29 October 2026: read
    # by no code, the project lead's decision that the extractors write only what is read, KNOWN_ISSUES K102)
    # 4) nutrient contents of feedstuffs (positional table)
    if up is None:
        from raw_set import records
        nut = [[f, n, v] for f, n, v in records("dat/feed/fedcof", "p_nutCont")]
    else:
        ct = _mod("build_ammonia_cost_tables")
        lines = [l.rstrip("\r\n") for l in open(up / "fedcof.gms", encoding="latin-1")]
        nut = [[rk[0], col, v] for rk, col, v in ct.parse_table(lines, "p_nutCont")]
    rep["p_nutCont"] = write("p_nutCont", ["feed", "nutrient", "value"], nut)
    return rep


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("up", nargs="?", type=Path, help="a folder of CAPRI's listings (default: the raw set)")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2040, 2050),
                    help="the simulation year of CAPRI's baseline trends (trends_2<BAS><SIMY>)")
    args = ap.parse_args()
    for k, n in main(args.up, args.year).items():
        print(f"{k:26s} {n:6d} values")
