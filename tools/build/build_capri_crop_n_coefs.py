"""CAPRI's per-crop nitrogen coefficients per region, 2030 (for the gross N balance's crop terms).

Two sources:
- CAPRI's 2030 reference results, res_2_1730greendeal_refdefaulta (dataOut; tools/lib/paths.BASELINE_REF), per region
  and crop: LEVL (1000 ha), YILD (kg/ha), NITF (CAPRI's reported N per ha, the need net of fixation: not the removal,
  KNOWN_ISSUES K191), NCRD (N from crop residues and deposition, global/fromimpact/sets.gms), MANN (the crop's N
  delivered to the soil: deposition and residues), nutNed_biofix (1000 t N fixed, fert_dist_results; it gives extensive
  grassland intensive grassland's value, K191).
- CAPRI's simulation data of the same year, which its supply model uses (K191): fert/fertned.gms rebuilds each crop's
  N, P2O5 and K2O per ha, DATA(crop, NITF | PHOF | POTF, "Y") (e_EXPPRD's removal, NUTNED_'s base) and its deliveries
  DATA(crop, MANN, "Y"), from the year's yields, the outputs' nutrient contents, the residues' contents
  (envind/def_gascoeff.gms Resid) and the fodder's losses; fert/fertpar.gms sets the fixation rates p_nitrFact(crop,
  BioFix) (the member states' grassland rates, other arable fodder's legume share). Ported as named functions
  (capri_mod/supply/equations/fertned.py, fertpar.py, def_gascoeff.py) and computed here on the year's sim_ini DATA at
  "Y" (the raw set's sim_ini_21730 for 2030, tools/lib/raw_set.reference_listing; until 12 December 2026 its local
  listing capri_sources/reference/simini/simini_21730/DATA.csv.gz, the same records; capri-mod's own sim_ini for 2040
  and 2050, tools/build/build_sim_ini_data.py; the fodder legume share at "BAS"), with CAPRI's tables read from its GAMS files (fertpar.gms: the RALL rates, p_nfixRate_gras, MAXF,
  doubleMaxf; def_gascoeff.gms: p_nutContCropOutput, Nindex; sets.gms: PACT_TO_Y, FODF, CERE).

2040 and 2050 (--year): the same on CAPRI's Green Deal reference of the year (paths.reference_dataout) and the year's
sim_ini, in the year's folder.

Output: capri_data/baselines/capri_ref/1730/environment/capri_crop_n_coefs_2030.csv
  capri_region, crop, levl, yild, nitf, ncrd, mann, biofix_t (dataOut, as before) and data_nitf (CAPRI's simulation
  DATA(crop, NITF), kg N/ha), biofix_rate (p_nitrFact(crop, BioFix)), data_mann (fertned's MANN, kg N/ha: a check on
  MANN, not used)
        capri_data/baselines/capri_ref/1730/environment/capri_crop_fertned_parts_2030.csv
  capri_region, crop, nutrient (NITF, PHOF, POTF) and fertned's arguments (PARTS_COLS), with which the model recomputes
  DATA(crop, FNUT) and MANN at its current yields as CAPRI's fertned.gms does after a yield change (KNOWN_ISSUES K189)
Checks printed: the region's removal sum(levl x data_nitf) against CAPRI's EXPPRD; data_mann against MANN.

Use (capri_mod/environmental/nitrogen.py, _capri_crop_n; capri_mod/fert/npk.py, need_yield_factor): removal
data_nitf, fixation data_nitf x biofix_rate, residues MANN less deposition, at the base yields; at other yields their
change by fertned's statements on the parts (the need and with it the removal and fixation, the residues by
DATA_FOUT_resid and DATA_FOUT_straw).

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md): CAPRI's
ex-post mode simulates on DATA at "Y" = "BAS", CAPREG's base year (capmod/load_base_data_and_trends.gms l. 653-656), so
the report's columns (LEVL, YILD, NITF, NCRD, MANN) and fertned's data are CAPREG's 2017 DATA2 at "Y" (res_17<CC>; the
same values as sim_ini_21730's DATA at "BAS", checked on Denmark's soft wheat and straw), the deposition CAPREG's
ATMOSD, the removal check CAPREG's EXPPRD; biofix_t (the report's nutNed_biofix, read by no model code) is left empty.
The rows read are kept with --download as capri_data/sources/raw/capri/results/capreg/crop_n_data_2017.parquet.
Outputs: capri_data/2017/environment/capri_crop_n_coefs_2017.csv, capri_crop_fertned_parts_2017.csv.

Usage: python tools/build/build_capri_crop_n_coefs.py [<listing>] [--year 2030 | 2040 | 2050] [--simini-data CSV.GZ] [--gams DIR]
       python tools/build/build_capri_crop_n_coefs.py --year 2017 [--download] [--gams DIR]
"""
import argparse
import csv
import gzip
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from paths import SOURCES, baseline_data, reference_dataout  # noqa: E402  (CAPRI's material, a year's folder and reference)
from _grep import lines  # noqa: E402  (a listing's lines, plain or zipped)
from _model_regions import MS_OF_PREFIX  # noqa: E402  (CAPRI's member state of a region)
import gams_sets as G  # noqa: E402
from capri_mod.supply.equations import fertned as FN, fertpar as FP, def_gascoeff as DG  # noqa: E402

#: the simulation years of CAPRI's Green Deal references on the raw set
SIMULATION_YEARS = (2030, 2040, 2050)


def out_paths(year: int) -> tuple:
    """The year's two outputs: capri_crop_n_coefs_<year>.csv and capri_crop_fertned_parts_<year>.csv in the year's
    environment folder."""
    environment = baseline_data(year) / "environment"
    return environment / f"capri_crop_n_coefs_{year}.csv", environment / f"capri_crop_fertned_parts_{year}.csv"


#: fertned.gms's arguments per region, crop and nutrient (NITF, PHOF, POTF): O_HP (the year's yield, kg/ha), STRA (kg/ha),
#: p_cropNeed of the main output and of straw (kg per t), MAXF and doubleMaxf (fertpar.gms), p_residRel of the main
#: output (the fodder's with LOSF / GROF), residFnutPact, the region's straw losses and production (LOSF, GROF of STRA);
#: in the order of capri_mod/supply/equations/fertned.py fertned_at_yields
PARTS_COLS = FN.FERTNED_PARTS
def deposition_path(year: int) -> Path:
    """The regions' N deposition of the year (n_deposition_regional_<year>.csv)."""
    return baseline_data(year) / "environment" / f"n_deposition_regional_{year}.csv"


def report_patterns(year: int) -> tuple:
    """The dataOut records read at the year: a crop's LEVL, YILD, NITF, NCRD, MANN; its fixation (nutNed_biofix); the
    region's removal EXPPRD of NITF."""
    y = str(year)
    return (re.compile(r"'([^']+)'\.''\.'([^']+)'\.'(LEVL|YILD|NITF|NCRD|MANN)'\.'" + y + r"'\s+([-0-9.eE+]+)"),
            re.compile(r"'([^']+)'\.'nutNed_biofix'\.'([^']+)'\.'NITF'\.'" + y + r"'\s+([-0-9.eE+]+)"),
            re.compile(r"'([^']+)'\.''\.'EXPPRD'\.'NITF'\.'" + y + r"'\s+([-0-9.eE+]+)"))
#: CAPRI's aggregates among the reported columns (SETA: "Set aside total" of ISET, GSET, TSET, NONF and VSET, sets.gms
#: l. 246, 3088; until 20 November 2026 kept, so the regions' crop land counted the set-aside twice and the removal and
#: residues of capri_mod/environmental/nitrogen.py were scaled up by its share, ES41 6.6%; K191)
AGG = {"ARAB", "CERE", "PERM", "FODD", "SETF", "OILS", "OAR1", "AGGT", "UAAR", "GROF", "INTF", "NETF", "SETA"}
FNUT = ("NITF", "PHOF", "POTF")
FOUT_T_N = {"MANN": "NITF", "MANP": "PHOF", "MANK": "POTF"}


def _gams_lines(path: Path):
    """The file's lines without GAMS comment lines ('*' in the first column) and $ontext ... $offtext blocks."""
    out, skip = [], False
    for no, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
        s = line.strip().lower()
        if s.startswith("$ontext"):
            skip = True
            continue
        if s.startswith("$offtext"):
            skip = False
            continue
        if skip or line.startswith("*"):
            continue
        out.append((no, line))
    return out


def _table(lines, header_rx, cols):
    """A GAMS TABLE's rows (label -> {column: value}) by the header's column positions; the table starts after the line
    matching header_rx and ends at ';'."""
    rows, it, pos = {}, iter(lines), None
    for no, line in it:
        if re.search(header_rx, line, re.I):
            break
    for no, line in it:
        if pos is None:
            if line.strip():
                pos = {c: line.index(c) for c in cols}
            continue
        end = line.rstrip().endswith(";")
        body = line.rstrip().rstrip(";")
        toks = list(re.finditer(r"\S+", body))
        if toks:
            lab, vals = toks[0].group(0), {}
            for t in toks[1:]:            # GAMS: a value belongs to the column whose header it overlaps
                for c, p in pos.items():
                    if t.start() < p + len(c) and t.end() > p:
                        vals[c] = float(t.group(0))
            rows[lab.upper()] = vals
        if end:
            break
    return rows


def _list(lines, header_rx):
    """A GAMS parameter list / label value ... / after the line matching header_rx."""
    out, on = {}, False
    for no, line in lines:
        if not on:
            on = bool(re.search(header_rx, line, re.I))
            continue
        s = line.strip()
        if s.startswith("/") and out:
            break
        m = re.match(r"([A-Za-z0-9_]+)\s+([-0-9.eE+]+)", s)
        if m:
            out[m.group(1).upper()] = float(m.group(2))
    return out


def capri_tables(gams: Path) -> dict:
    """CAPRI's constants of fertpar.gms and def_gascoeff.gms, and the sets fertned uses."""
    fp = _gams_lines(gams / "fert" / "fertpar.gms")
    nf = _table(fp, r"^TABLE p_nitrFact\(", ("NOM", "AtmDep", "NITRO", "BioFix"))
    rall = {k.split(".", 1)[1]: v.get("BioFix", 0.0) for k, v in nf.items() if k.startswith("RALL.")}
    nfix = _list(fp, r"^PARAMETER p_nfixRate_gras")
    maxf = {}
    for no, line in fp:
        m = re.match(r'\s*MAXF\("(\w+)"\)\s*=\s*([-0-9.]+)\s*;', line)
        if m:
            maxf[m.group(1).upper()] = float(m.group(2))
    mult = next(float(m.group(1)) for no, line in fp
                if (m := re.match(r"\s*MAXF\(FNUT\)\s*=\s*MAXF\(FNUT\)\s*\*\s*([-0-9.]+)\s*;", line)))
    maxf = {k: v * mult for k, v in maxf.items()}
    dmx = next(set(x.strip().upper() for x in m.group(1).split(",")) for no, line in fp
               if (m := re.search(r"set doubleMaxf\(PACT\)[^/]*/([^/]*)/", line, re.I)))
    dg = _gams_lines(gams / "envind" / "def_gascoeff.gms")
    cont = _table(dg, r"TABLE p_nutContCropOutput\(O,FNUT\)", FNUT)
    for no, line in dg:            # p_nutContCropOutput("TABO",FNUT) = p_nutContCropOutput("OLIV",FNUT) * 5; (l. 375-376)
        m = re.match(r'\s*p_nutContCropOutput\("(\w+)",FNUT\)\s*=\s*p_nutContCropOutput\("(\w+)",FNUT\)\s*([*/])\s*([-0-9.]+)', line)
        if m:
            f = float(m.group(4))
            cont[m.group(1).upper()] = {k: (v * f if m.group(3) == "*" else v / f) for k, v in cont[m.group(2).upper()].items()}
    nidx = _list(dg, r"^Parameter Nindex")
    gs = G.read(gams / "sets.gms", gams, {"BaseYear": "2017", "BAS": "17"})
    p2y = defaultdict(list)
    for a, o in gs.get("PACT_TO_Y"):
        p2y[a.upper()].append(o.upper())
    fodf = {x[0].upper() for x in gs.get("FODF")}
    grsact = {x[0].upper() for x in gs.get("GRSACT")}
    cere = {x[0].upper() for x in gs.get("CERE")}
    cereal_out = {o for a in cere for o in p2y.get(a, [])}
    resid = {o: {n: DG.Resid(o, cont[o].get(n, 0.0), nidx.get(o, 0.0), o in cereal_out) for n in FNUT} for o in cont}
    return dict(rall=rall, nfix=nfix, maxf=maxf, double=dmx, resid=resid, p2y=p2y, fodf=fodf, grsact=grsact)


def simini(path: Path, year_col: str = "Y") -> dict:
    """sim_ini_21730's DATA: {(region, row, col): value} at "Y" (year_col: "BAS", the base year's data, CAPRI's ex-post
    point; KNOWN_ISSUES K253), and the fodder legume share at "BAS"."""
    out, fleg = {}, {}
    with (path if hasattr(path, "read") else gzip.open(path, "rt", newline="")) as fh:   # a path, or an open listing
        for r in csv.DictReader(fh):
            if r["d3"] == year_col:
                out[(r["d0"].upper(), r["d1"].upper(), r["d2"].upper())] = float(r["value"])
            elif r["d3"] == "BAS" and r["d1"].upper() == "FLEG" and r["d2"].upper() == "LEVL":
                fleg[r["d0"].upper()] = float(r["value"])
    return out, fleg


def capri_data_y(region: str, crop: str, D: dict, fleg: dict, T: dict, dep: float) -> dict:
    """CAPRI's simulation DATA of a region's crop (fertned.gms, fertpar.gms; capri_mod/supply/equations), and in
    "parts" the arguments of fertned's statements per nutrient (PARTS_COLS), with which the model recomputes them at
    other yields."""
    v = lambda a, b: D.get((region, a, b), 0.0)          # noqa: E731
    prods = T["p2y"].get(crop, [])
    lev = v(crop, "LEVL")
    y = sum(v(crop, o) for o in prods)
    ohp = FN.O_HP(y, lev)
    out, rr, parts = {}, {}, {}
    resid_pact = any(T["resid"].get(o, {}).get(n, 0.0) for o in prods for n in FNUT)
    for n in FNUT:
        needs = []
        for o in prods:
            r0 = FN.p_residRel(v(n, o), T["resid"].get(o, {}).get(n, 0.0), o in T["fodf"])
            needs.append(FN.p_cropNeed(v(n, o), r0))
            rr[n] = rr.get(n, 0.0) + (FN.p_residRel_LOSF(r0, v("LOSF", o), v("GROF", o)) if o in T["fodf"] else r0)
        need_stra = FN.p_cropNeed(v(n, "STRA"), 0.0)
        out[n] = FN.DATA_FNUT_yield(ohp, v(crop, "STRA"), needs, need_stra, T["maxf"][n], crop in T["double"]) if lev > 0 else 0.0
        if lev > 0 and len(needs) == 1:       # every crop of PACT_TO_Y has one main output (sets.gms); checked in main()
            parts[n] = dict(o_hp=ohp, stra=v(crop, "STRA"), need_main=needs[0], need_stra=need_stra, maxf=T["maxf"][n],
                            double_maxf=int(crop in T["double"]), resid_rel=rr.get(n, 0.0), resid_pact=int(resid_pact),
                            losf_stra=v("LOSF", "STRA"), grof_stra=v("GROF", "STRA"))
    out["parts"] = parts
    for f, n in FOUT_T_N.items():
        x = FN.DATA_FOUT_dep(dep) if (f == "MANN" and lev > 0) else 0.0
        if resid_pact and lev > 0:
            x = FN.DATA_FOUT_resid(x, out[n], rr.get(n, 0.0))
        out[f] = FN.DATA_FOUT_straw(x, v(crop, "STRA"), v("LOSF", "STRA"), v("GROF", "STRA"), v(n, "STRA"))
    ms = MS_OF_PREFIX.get(region[:2], region[:2] + "000000")
    # the region's own DATA(r, FLEG, LEVL, BAS), 0 where CAPRI's DATA has none (fertpar.gms l. 305-306 for RS): until 30
    # November 2026 the member state's share stood in (UKN00000, FI130000, FI200000; KNOWN_ISSUES K234)
    out["biofix_rate"] = FP.p_nitrFact_BioFix(crop, T["rall"].get(crop, 0.0), T["nfix"].get(ms), fleg.get(region, 0.0),
                                              T["rall"].get("FLEG", 0.0), T["rall"].get("GRAE", 0.0), crop in T["grsact"])
    return out


KEEP17 = DATA_DIR / "sources" / "raw" / "capri" / "results" / "capreg" / "crop_n_data_2017.parquet"
#: CAPREG's DATA2 rows the base year's build reads (the first index: crops, nutrients, the straw's losses and
#: production, the fodder legumes, the balance's deposition and removal, the UAA)
KEEP17_ROWS = {"NITF", "PHOF", "POTF", "LOSF", "GROF", "FLEG", "ATMOSD", "EXPPRD", "UAAR"}


def capreg_2017(download: bool, products=()):
    """CAPREG's 2017 DATA2 at "Y" (res_17<CC>, the raw set), the rows the build reads: {(region, d2, d3): value}."""
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    from _sources_io import read_source, write_source
    import pandas as pd
    if download:
        import tempfile
        from huggingface_hub import snapshot_download
        frames = []
        with tempfile.TemporaryDirectory() as td:
            d = Path(snapshot_download("nuvolaTeam/capri-mod-raw", repo_type="dataset", local_dir=td,
                                       allow_patterns=["capri/results/capreg/res_17*/DATA2.parquet"]))
            for f in sorted((d / "capri" / "results" / "capreg").glob("res_17*")):
                t = pd.read_parquet(f / "DATA2.parquet")
                t = t[(t.d4 == "Y") & (t.special.fillna("") == "")]
                keep = t.d2.isin(KEEP17_ROWS) | t.d3.isin(["LEVL", "YILD", "NITF", "NCRD", "MANN", "STRA", *products])
                frames.append(t[keep][["d1", "d2", "d3", "value"]])
        KEEP17.parent.mkdir(parents=True, exist_ok=True)
        write_source(pd.concat(frames).sort_values(["d1", "d2", "d3"]), KEEP17, index=False)
        print(f"kept {KEEP17.relative_to(ROOT)}")
    t = read_source(KEEP17, dtype={"d1": str, "d2": str, "d3": str})
    return {(a.upper(), b.upper(), c.upper()): float(x) for a, b, c, x in zip(t.d1, t.d2, t.d3, t.value)}


def main_2017(gams: Path, download: bool):
    """The base year's tables (CAPRI's ex-post mode: DATA at "Y" is CAPREG's base year, capmod/load_base_data_and_
    trends.gms l. 653-656): the report's columns from CAPREG's 2017 DATA2, fertned on the same data."""
    T = capri_tables(gams)
    C = capreg_2017(download, sorted({o for os_ in T["p2y"].values() for o in os_}))
    v, exp = defaultdict(dict), {}
    for (r, a, b), x in C.items():
        if b in ("LEVL", "YILD", "NITF", "NCRD", "MANN") and a not in KEEP17_ROWS:
            v[(r, a)][b] = x
    uaar = {r: x for (r, a, b), x in C.items() if a == "UAAR" and b == "LEVL"}
    for (r, a, b), x in C.items():
        if a == "EXPPRD" and b == "NITF" and uaar.get(r):
            exp[r] = x * uaar[r] / 1000.0                        # kg per ha of UAAR -> 1000 t
    fleg = {r: x for (r, a, b), x in C.items() if a == "FLEG" and b == "LEVL"}
    dep = {r: x for (r, a, b), x in C.items() if a == "ATMOSD" and b == "NITF"}
    out = DATA_DIR / "2017" / "environment" / "capri_crop_n_coefs_2017.csv"
    write(v, exp, C, fleg, dep, T, out, out.with_name("capri_crop_fertned_parts_2017.csv"))


def main(src, simini_path, gams: Path, year: int = 2030):
    """The year's two tables from CAPRI's Green Deal reference of the year (src, its dataOut listing) and the year's
    sim_ini DATA (simini_path: a listing; default the year's sim_ini on the raw set, CAPRI's for 2030, capri-mod's own
    for 2040 and 2050: tools/lib/raw_set.sim_ini_source)."""
    from raw_set import reference_listing, sim_ini_source
    P1, P2, P3 = report_patterns(year)
    v, exp = defaultdict(dict), {}
    for line in lines(src):
        m = P3.match(line)
        if m:
            exp[m.group(1)] = float(m.group(2)); continue
        m = P1.match(line)
        if m:
            v[(m.group(1), m.group(2))][m.group(3)] = float(m.group(4)); continue
        m = P2.match(line)
        if m:
            v[(m.group(1), m.group(2))]["BIOFIX"] = float(m.group(3))
    T = capri_tables(gams)
    D, fleg = simini(simini_path if simini_path is not None
                     else reference_listing("DATA", source=sim_ini_source(year)))
    with open(deposition_path(year), newline="") as fh:
        dep = {r["region"]: float(r["deposition_kg_n_per_ha"]) for r in csv.DictReader(fh)}
    write(v, exp, D, fleg, dep, T, *out_paths(year))


def write(v, exp, D, fleg, dep, T, OUT, OUT_PARTS):
    """The two tables from the report's columns v ({(region, crop): {item: value}}), the regions' removal exp (1000 t),
    the simulation DATA D, the fodder legume shares, the deposition (kg N per ha) and CAPRI's tables T."""
    rows, rem, mann_dev, missing, parts = [], defaultdict(float), [], 0, []
    for (r, c), d in sorted(v.items()):
        if c in AGG or not d.get("LEVL") or "NITF" not in d:
            continue
        cd = capri_data_y(r.upper(), c.upper(), D, fleg, T, dep.get(r, 0.0)) if c != "GRAS" else None
        if cd is not None and not D.get((r.upper(), c.upper(), "LEVL")):
            missing += 1
        if cd is not None:
            rem[r] += d["LEVL"] * cd["NITF"] / 1000.0
            if r in dep and d.get("MANN") and d["LEVL"] > 0.5:
                mann_dev.append(abs(cd["MANN"] / d["MANN"] - 1.0))
        rows.append([r, c, d.get("LEVL"), d.get("YILD", ""), d.get("NITF"), d.get("NCRD", ""), d.get("MANN", ""),
                     d.get("BIOFIX", ""), "" if cd is None else cd["NITF"], "" if cd is None else cd["biofix_rate"],
                     "" if cd is None else cd["MANN"]])
        if cd is not None:
            for n, p in cd["parts"].items():
                parts.append([r, c, n] + [p[k] for k in PARTS_COLS])
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["capri_region", "crop", "levl", "yild", "nitf", "ncrd", "mann", "biofix_t", "data_nitf", "biofix_rate",
                    "data_mann"])
        w.writerows(rows)
    multi = sorted(a for a, o in T["p2y"].items() if len(o) > 1)
    if multi:
        raise ValueError(f"crops with several main outputs in PACT_TO_Y, not written to {OUT_PARTS.name}: {multi}")
    with open(OUT_PARTS, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["capri_region", "crop", "nutrient"] + list(PARTS_COLS))
        w.writerows(parts)
    print(len(parts), "rows ->", OUT_PARTS.name)
    ratios = sorted(rem[r] / exp[r] for r in rem if exp.get(r))
    within = lambda t: sum(abs(x - 1.0) < t for x in ratios)        # noqa: E731
    print(len(rows), "rows,", len({r[0] for r in rows}), "regions ->", OUT.name, f"({missing} crop rows without CAPRI's "
          f"simulation level)")
    print(f"removal sum(levl x data_nitf) / CAPRI's EXPPRD over {len(ratios)} regions: median "
          f"{ratios[len(ratios) // 2]:.5f}, within 0.1% {within(1e-3)}, within 1% {within(1e-2)}, min {ratios[0]:.4f}")
    mann_dev.sort()
    print(f"data_mann / MANN over {len(mann_dev)} crop rows: within 0.5% {sum(x < 5e-3 for x in mann_dev)}, "
          f"within 2% {sum(x < 2e-2 for x in mann_dev)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src", nargs="?", type=Path, default=None, help="the year's reference listing (default: "
                    "paths.reference_dataout)")
    ap.add_argument("--simini-data", type=Path, default=None, help="a sim_ini DATA listing (CSV.GZ; default: the "
                    "year's sim_ini on the raw set)")
    ap.add_argument("--gams", type=Path, default=SOURCES / "gams")
    ap.add_argument("--year", type=int, default=2030, choices=(2017,) + SIMULATION_YEARS,
                    help="a simulation year (CAPRI's reference of the year) or 2017 (the base year)")
    ap.add_argument("--download", action="store_true", help="with --year 2017: read CAPREG's 2017 DATA2 from the raw set")
    a = ap.parse_args()
    if a.year == 2017:
        main_2017(a.gams, a.download)
    else:
        main(a.src or reference_dataout(a.year), a.simini_data, a.gams, a.year)
