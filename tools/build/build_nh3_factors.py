"""Build CAPRI's ammonia emission factors per model region (replaces the proxy).

From CAPRI's 2030 reference run (dataOut, res_2_1730greendeal_refdefaulta):
  * per animal: GNH3 (kg NH3-N per head: housing + storage + application +
    grazing) over MANN (kg N excreted per head), aggregated to model animals
    weighted by excreted N (LEVL x MANN) -> share of excreted N lost as NH3-N;
  * per region: NH3MIN / MINFER -> share of mineral N lost as NH3-N.
Regions without regional rows use the national (CC000000) factors.

    python tools/build/build_nh3_factors.py [--zip capri_sources/exports/res_2_1730greendeal_refdefaulta.zip]
    python tools/build/build_nh3_factors.py --rows nh3_rows.txt     (the same rows, extracted beforehand)

The rows read are those of KEEP (until 31 October 2026 they came from nh3_rows.txt, extracted from the zip with grep;
reading the zip gives the same rows: 80,303, byte-identical).

Writes nh3_factors_capri_<year>.csv (region, animal, manure_share) and nh3_factors_capri_<year>_regions.csv (region,
mineral_share, source, capri_nh3_total_ktN) in the year's environment folder, capri_mod/data/nested_tables.py (a JSON
file until 31 October 2026; capri_data/2017/environment/nh3_factors_capri.csv without the year until 5 December 2026).

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, to
capri_data/baselines/capri_greendeal_ref/1730/environment/; 2017, the base year, to capri_data/2017/environment/: the
same factors from CAPREG's 2017 results (res_17<CC>/DATA2 of the raw set, "Y"; CAPRI's base data), the regional
totals from their "Impact" column: CAPREG's DATA2 holds the regional items per ha of UAAR in "NITF" and the totals in
"Impact" (Denmark's NH3TOT: 40.5 kg N per ha, 109.0 kt), where the 2030 dataOut holds the totals in "NITF" (76.1 kt,
its "Impact" the same); kept as capri_data/sources/raw/capri/results/capreg/nh3_rows_2017.parquet. The mineral share
NH3MIN / MINFER is the same ratio in either column.

    python tools/build/build_nh3_factors.py --year 2017 [--raw DIR]   (DIR: a local copy of the raw set's capri/ folder)
"""
from __future__ import annotations
import argparse, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import need  # noqa: E402  (CAPRI's material outside the repository)

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(_ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
from build_livestock_output_coef import CAPRI_TO_MODEL  # noqa: E402
sys.path.insert(0, str(_ROOT))
from capri_mod.data.nested_tables import write_nh3_factors  # noqa: E402
import sys as _sys_nc  # noqa: E402
_sys_nc.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _model_regions import national_code as _national_code  # noqa: E402  (TUR for Turkey's units, 4 November 2026)


def _read_csv(*a, **k):
    """pandas.read_csv with floats parsed to the last digit (KNOWN_ISSUES K82)."""
    import pandas as pd
    k.setdefault("float_precision", "round_trip")
    return pd.read_csv(*a, **k)


#: the rows used: per region (NUTS code) the activities' NH3 losses, levels and excreted N, and the mineral N applied
#: with its NH3 loss and the total
def keep_pattern(year: int = 2030):
    """The rows used at the simulation year: per region the activities' NH3 losses, levels and excreted N, and the
    mineral N applied with its NH3 loss and the total."""
    return re.compile(r"^'[A-Z]{2}[0-9A-Z]{6}'\.''\.'(?:[A-Z0-9]+'\.'(?:GNH3|LEVL|MANN)|(?:MINFER|NH3MIN|NH3TOT)'\.'NITF)'\.'"
                      + str(year) + "' ")


KEEP = keep_pattern(2030)


def _lines(zip_path: Path | None, rows: Path | None, year: int = 2030):
    """The KEEP rows: of the 2030 reference's dataOut on the raw set (tools/lib/raw_set.ExportListing, as GAMS text), of
    a zip of that text (its .csv or .txt member; until 9 December 2026 the default, capri_sources/exports, whose zip
    holds a .txt since 8 December and stopped this builder), or of an extracted rows file."""
    if rows is not None:
        yield from open(need(rows, "--rows"), errors="ignore")
        return
    keep = keep_pattern(year)
    if zip_path is None:
        from raw_set import ExportListing
        from _calibration import MARKET_DUMP
        for line in open(ExportListing(f"{MARKET_DUMP[year]}.txt"), encoding="latin-1", errors="ignore"):
            if keep.match(line):
                yield line
        return
    import io
    import zipfile
    with zipfile.ZipFile(need(zip_path, "CAPRI's 2030 reference")) as z:
        name = next(n for n in z.namelist() if n.lower().endswith((".csv", ".txt")))
        with z.open(name) as fh:
            for line in io.TextIOWrapper(fh, encoding="latin-1", errors="ignore"):
                if keep.match(line):
                    yield line


#: the base year's kept extract of CAPREG's 2017 results
KEEP_2017 = DATA_DIR / "sources" / "raw" / "capri" / "results" / "capreg" / "nh3_rows_2017.parquet"


def capreg_rows(raw) -> list:
    """(region, item0, item1, value) of CAPREG's 2017 results (res_17<CC>/DATA2, "Y"): the activities' GNH3, LEVL and
    MANN, and the regional MINFER, NH3MIN, NH3TOT totals ("Impact") under "NITF", the 2030 dataOut's column."""
    import pandas as pd
    if raw is None:
        import tempfile
        from huggingface_hub import snapshot_download
        td = tempfile.mkdtemp()
        raw = Path(snapshot_download("nuvolaTeam/capri-mod-raw", repo_type="dataset", local_dir=td,
                                     allow_patterns=["capri/results/capreg/res_17*/DATA2.parquet"])) / "capri"
    rows = []
    for f in sorted((Path(raw) / "results" / "capreg").glob("res_17*")):
        t = pd.read_parquet(f / "DATA2.parquet")
        t = t[(t.d4 == "Y") & (t.special.fillna("") == "")]
        a = t[t.d3.isin(["GNH3", "LEVL", "MANN"]) & t.d2.isin(list(CAPRI_TO_MODEL))]
        r = t[t.d2.isin(["MINFER", "NH3MIN", "NH3TOT"]) & (t.d3 == "Impact")]
        rows += [(x.d1, x.d2, x.d3, float(x.value)) for x in a.itertuples(index=False)]
        rows += [(x.d1, x.d2, "NITF", float(x.value)) for x in r.itertuples(index=False)]
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", type=Path, default=None,
                    help="CAPRI's 2030 reference (dataOut as GAMS text, one file in the zip); default: the raw set")
    ap.add_argument("--rows", type=Path, default=None, help="the KEEP rows extracted beforehand (instead of --zip)")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2040, 2050, 2017))
    ap.add_argument("--raw", type=Path, default=None, help="2017: a local copy of the raw set's capri/ folder")
    args = ap.parse_args()
    import pandas as pd
    from capri_mod.data.inputs import year_dir
    areas = _read_csv(DATA_DIR / "2017" / "supply" / "base_areas.csv", index_col=0)
    v = defaultdict(dict)
    if args.year != 2017:
        pat = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.''\.'([A-Z0-9]+)'\.'([A-Za-z0-9]+)'\.'" + str(args.year)
                         + r"'\s+(-?\d[\d.Ee+\-]*)")
        for line in _lines(args.zip, args.rows, args.year):
            m = pat.match(line)
            if m:
                v[m.group(1)][(m.group(2), m.group(3))] = float(m.group(4))
    else:
        from _sources_io import read_source, write_source
        if args.raw is not None or not KEEP_2017.exists():
            write_source(pd.DataFrame(capreg_rows(args.raw), columns=["region", "item0", "item1", "value"]), KEEP_2017,
                         index=False)
        for x in read_source(KEEP_2017).itertuples(index=False):
            v[x.region][(x.item0, x.item1)] = float(x.value)

    def factors(codes):
        """factors over one CAPRI region or a group of them (splits and merges), N-weighted"""
        codes = [codes] if isinstance(codes, str) else list(codes)
        num, den = defaultdict(float), defaultdict(float)
        mf = mn = 0.0; tot = None
        for code in codes:
            d = v.get(code, {})
            for (act, item), val in d.items():
                if item == "GNH3" and act in CAPRI_TO_MODEL:
                    lev, mann = d.get((act, "LEVL"), 0.0), d.get((act, "MANN"), 0.0)
                    if lev > 0 and mann > 0:
                        num[CAPRI_TO_MODEL[act]] += lev * val
                        den[CAPRI_TO_MODEL[act]] += lev * mann
            mf += d.get(("MINFER", "NITF"), 0.0); mn += d.get(("NH3MIN", "NITF"), 0.0)
            if d.get(("NH3TOT", "NITF")) is not None:
                tot = (tot or 0.0) + d.get(("NH3TOT", "NITF"))
        man = {a: num[a] / den[a] for a in num if den[a] > 0}
        return man, (mn / mf if mf > 0 else None), tot

    # CAPRI regions per model region through the shared groups (splits, merges, renamed regions)
    import importlib.util as _ilu
    _sp = _ilu.spec_from_file_location("_mr", _ROOT / "tools" / "lib" / "_model_regions.py")
    _mr = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_mr)
    c2g, groups = _mr.capri_groups(list(areas.index))
    reg_codes = {r: sorted(c for c in cs if c in v) for cs, rs in groups.values() for r in rs}
    out, src = {}, defaultdict(int)
    for reg in areas.index:
        c8 = reg_codes.get(reg) or None
        man, mi, tot = factors(c8) if c8 else ({}, None, None)
        nat = factors(_national_code(reg))
        if not man and not nat[0]:
            continue
        rec = {"manure_share": {**nat[0], **man}, "mineral_share": mi if mi is not None else nat[1],
               "source": "regional" if c8 and man else "national", "capri_nh3_total_ktN": tot}
        out[reg] = rec
        src[rec["source"]] += 1
    # source: CAPRI res_2_1730greendeal_refdefaulta dataOut: GNH3/MANN per animal (weighted by excreted N), NH3MIN/MINFER
    # per region; national rows where regional are missing. Units: kg NH3-N per kg N excreted (manure_share) or applied
    # as mineral fertiliser (mineral_share) (capri_data/schema/17_environment.sql)
    dest = year_dir(DATA_DIR, args.year) / "environment" / f"nh3_factors_capri_{args.year}.csv"
    write_nh3_factors(dest, out)
    print(f"wrote {dest}: {len(out)} regions ({dict(src)})")


if __name__ == "__main__":
    main()
