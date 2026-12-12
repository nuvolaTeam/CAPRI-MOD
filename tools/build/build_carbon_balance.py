"""CAPRI's carbon balance inputs (reports/calc_cbalance.gms, approach B; capri_mod/environmental/equations/
calc_cbalance.py) and the crop residues it reads (envind/cropresidues.gms; capri_mod/environmental/equations/
cropresidues.py), for the soil carbon sequestration CO2SEQ.

Sources:
- sim_ini_21730's state (tools/build/build_simini_reference.py's extract, capri_sources/reference/simini/simini_21730):
  CAPRI's code tables after reports/def_cbalance.gms (p_shareCPFA1, p_shareAmmAcids and p_shareFattyAcids after their
  normalisation l. 265-270, 308-309, p_carbonContAA, p_carbonContFA, p_sharFAEE, p_youngAnimWeight), the century
  model's tables (p_cSeqSlope, p_dSOC, p_cInput), IPCC 2006 table 11.2 as envind/ipcc11_2.gms writes it (ipcc11_2),
  MITERRA's manure shares and runoff factors of the simulation year (p_NemiDAT: N's TypeShare and Runoff), and DATA at
  "Y": the dry matter and energy contents (DRMA, ENNE) and the crops' levels, main-output and straw yields.
- CAPRI's feed digestibility table with its default products (tools/build/build_digestibility_table.py; tools/lib/
  _capri_digest.py: p_digestPar("EU", "DCOL", ...)).
- CAPREG's 2017 carbon balance, DATA2 of capreg/res_17<CC>.gdx at "Y" (CRESID, INPGRA, INPAPP CARB in 1000 t C; UAAR
  LEVL): calc_cbalance.gms l. 215-234's base p_carbSeqBas.
- CAPRI's catch-crop areas declared under the 2015 ecological focus areas, p_ccEfa of dat/envind/ccEfa.gdx (1000 ha;
  the project lead's file of 28 November 2026, capri_sources/received/2026-11-28_ccefa), for the winter cover's
  initial share (envind/cover_crops.gms l. 325-329).
The extracts are kept (capri_data/sources/raw/capri/results/sim_ini_21730/carbon_balance_simini.parquet, capri_data/
sources/raw/capri/results/capreg/carbon_balance_2017.parquet, capri_data/sources/raw/capri/dat/envind/ccEfa.parquet)
for a build without capri_sources.

The products' composition and carbon contents and the young animals' carbon are computed here with the port's
statements (calc_cbalance.py: p_shareCPFA, p_carbonContProd, p_carbonContProd_IOYANI), the crops' residues at "Y"
with cropresidues.py (fertned.gms's yield O_HP of the year: capri_mod/supply/equations/fertned.py O_HP).

Outputs
  capri_data/2017/environment/carbon_product_shares.csv       row, item, value      p_shareCPFA (CPFA1, CPFA2 fractions;
                                                                                    WATER percent)
  capri_data/2017/environment/carbon_product_contents.csv     row, carbon           p_carbonContProd (kg C per kg DM)
  capri_data/2017/environment/carbon_young_animals.csv        ioyani, kg_c_head     p_carbonContProd(IOYANI)
  capri_data/2017/environment/carbon_century_slopes.csv       region, item, value   p_cSeqSlope (cResSlope, cManSlope)
  capri_data/2017/environment/carbon_century_options.csv      region, option, dsoc_t_c_ha, cinput_t_c_ha
                                                                                    p_dSOC, p_cInput
  capri_data/2017/environment/crop_residue_ipcc.csv           activity, par, value  p_ipcc11_2 (cropresidues.gms)
  capri_data/2017/environment/carbon_balance_capreg_2017.csv  region, item, value   CAPREG's CRESID, INPGRA, INPAPP (1000 t
                                                                                    C), UAAR (1000 ha)
  capri_data/baselines/capri_greendeal_ref/1730/environment/crop_residues_2030.csv
                                                              region, activity, crag_kg_dm_ha, crbg_kg_dm_ha,
                                                              stra_kg_ha (DATA(region, activity, STRA, "Y"))
  capri_data/baselines/capri_greendeal_ref/1730/environment/wintercov_inishare_2030.csv
                                                              region, sapm_share, ccefa_share, ini_share   CAPRI's
                                                                                    winter cover IniShare (cover_crops.gms)
  capri_data/baselines/capri_greendeal_ref/1730/environment/carbon_animals_2030.csv
                                                              region, maact, item, value   DATA(region, MAACT, LEVL |
                                                                                    IYANI, "Y")
  capri_data/baselines/capri_greendeal_ref/1730/environment/carbon_dm_energy_2030.csv
                                                              region, row, drma, enne   DATA(region, DRMA | ENNE, row, "Y")
  capri_data/baselines/capri_greendeal_ref/1730/environment/manure_n_shares_2030.csv
                                                              region, maact, item, system, value
                                                                                    p_NemiDAT(region, MAACT, "N", TypeShare |
                                                                                    Runoff, system)

    python tools/build/build_carbon_balance.py
"""
from __future__ import annotations

import csv
import gzip
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]
from paths import REFERENCE, SOURCES  # noqa: E402  (CAPRI's material outside the repository)
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)

SIMINI = REFERENCE / "simini" / "simini_21730"
CAPREG = SOURCES / "results" / "capreg"
RAW = DATA_DIR / "sources" / "raw" / "capri" / "results"
EXTRACT_SIMINI = RAW / "sim_ini_21730" / "carbon_balance_simini.parquet"
EXTRACT_CAPREG = RAW / "capreg" / "carbon_balance_2017.parquet"
CCEFA_GDX = SOURCES / "received" / "2026-11-28_ccefa" / "ccEfa.gdx"
EXTRACT_CCEFA = DATA_DIR / "sources" / "raw" / "capri" / "dat" / "envind" / "ccEfa.parquet"
OUT_BASE = DATA_DIR / "2017" / "environment"
OUT_Y = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment"
TABLES = ("p_shareCPFA1", "p_shareAmmAcids", "p_carbonContAA", "p_sharFAEE", "p_shareFattyAcids", "p_carbonContFA",
          "p_youngAnimWeight", "p_cSeqSlope", "p_dSOC", "p_cInput", "ipcc11_2", "p_NemiDAT")
CAPREG_ITEMS = {("CRESID", "CARB"), ("INPGRA", "CARB"), ("INPAPP", "CARB"), ("UAAR", "LEVL")}


def codes(name: str) -> list:
    with open(DATA_DIR / "codes" / "capri" / f"{name}.csv", newline="") as fh:
        return [r["code"] for r in csv.DictReader(fh)]


def pairs(name: str) -> list:
    with open(DATA_DIR / "codes" / "capri" / f"{name}.csv", newline="") as fh:
        return [tuple(r.values()) for r in csv.DictReader(fh)]


def _simini_rows(name: str):
    with gzip.open(SIMINI / f"{name}.csv.gz", "rt", newline="") as fh:
        for r in csv.DictReader(fh):
            yield [r[k] for k in r if k.startswith("d")], float(r["value"])


def extracts():
    """The kept extracts, written from sim_ini's extract and CAPREG's GDX files where they are at hand: (simini rows
    (symbol, d0..d3, value), CAPREG rows (region, item, row, value)), labels upper case."""
    if (SIMINI / "p_cSeqSlope.csv.gz").exists():
        mcact = set(codes("MCACT"))
        p2y = {(a, o) for a, o in pairs("PACT_TO_Y")}
        crop_rows = {"LEVL", "STRA"} | {o for _, o in p2y}
        maact, anim_rows = set(codes("MAACT")), {"LEVL"} | set(codes("IYANI"))
        rows = []
        for s in TABLES:
            for k, v in _simini_rows(s):
                k = [x.upper() for x in k]
                if s == "p_NemiDAT":
                    if not (k[2] == "N" and k[3] in ("TYPESHARE", "RUNOFF")):
                        continue
                    k = k[:2] + k[3:]                     # region, activity, item, system (the gas is N)
                rows.append([s] + k + [""] * (4 - len(k)) + [v])
        for k, v in _simini_rows("DATA"):
            r, c, row, y = (x.upper() for x in k)
            if y == "Y" and (c in ("DRMA", "ENNE") or (c in mcact and row in crop_rows)
                             or (c in maact and row in anim_rows)):
                rows.append(["DATA", r, c, row, "", v])
        write_source(pd.DataFrame(rows, columns=["symbol", "d0", "d1", "d2", "d3", "value"]), EXTRACT_SIMINI,
                     index=False)
    if (CAPREG / "res_17AT.gdx").exists():
        from _gdx import read_symbol
        rows = []
        for f in sorted(CAPREG.glob("res_17??.gdx")):
            for r, c, row, t, v in read_symbol(f, "DATA2"):
                if t == "Y" and (c.upper(), row.upper()) in CAPREG_ITEMS:
                    rows.append((r.upper(), c.upper(), row.upper(), float(v)))
        write_source(pd.DataFrame(rows, columns=["region", "item", "row", "value"])
                     .sort_values(["region", "item"], ignore_index=True), EXTRACT_CAPREG, index=False)
    s = read_source(EXTRACT_SIMINI, keep_default_na=False, dtype={k: str for k in ("symbol", "d0", "d1", "d2", "d3")})
    c = read_source(EXTRACT_CAPREG, keep_default_na=False, dtype={"region": str, "item": str, "row": str})
    return s, c


def main() -> None:
    from capri_mod.environmental.equations import calc_cbalance as CB
    from capri_mod.environmental.equations import cropresidues as CR
    from capri_mod.supply.equations.fertned import O_HP
    import _capri_digest as cd
    s, capreg = extracts()
    by = {k: g for k, g in s.groupby("symbol")}
    t2 = lambda n: {(r.d0, r.d1): float(r.value) for r in by[n].itertuples()}  # noqa: E731
    t1 = lambda n: {r.d0: float(r.value) for r in by[n].itertuples()}  # noqa: E731
    dig = {r.upper(): {k.upper(): v for k, v in d.items()} for r, d in cd.table().items()}
    mapprd = [(d.upper(), r.upper()) for d, r in pairs("Map_prd")]
    share = CB.p_shareCPFA(t2("p_shareCPFA1"), dig, mapprd, [r.upper() for r in codes("ROWS")])
    cont = CB.p_carbonContProd(share, t2("p_shareAmmAcids"), t1("p_carbonContAA"), t1("p_sharFAEE"),
                               t2("p_shareFattyAcids"), t1("p_carbonContFA"))
    yani = CB.p_carbonContProd_IOYANI(t1("p_youngAnimWeight"), cont, share,
                                      [(y.upper(), m.upper()) for y, m in pairs("IYAniToProd")])
    OUT_BASE.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([(r, k, v) for r in sorted(share) for k, v in sorted(share[r].items())],
                 columns=["row", "item", "value"]).to_csv(OUT_BASE / "carbon_product_shares.csv", index=False)
    pd.DataFrame(sorted(cont.items()), columns=["row", "carbon"]).to_csv(OUT_BASE / "carbon_product_contents.csv",
                                                                         index=False)
    pd.DataFrame(sorted(yani.items()), columns=["ioyani", "kg_c_head"]).to_csv(OUT_BASE / "carbon_young_animals.csv",
                                                                               index=False)
    sl = by["p_cSeqSlope"]
    sl[["d0", "d1", "value"]].rename(columns={"d0": "region", "d1": "item"}).sort_values(["region", "item"]) \
        .to_csv(OUT_BASE / "carbon_century_slopes.csv", index=False)
    opt = defaultdict(dict)
    for n, col in (("p_dSOC", "dsoc_t_c_ha"), ("p_cInput", "cinput_t_c_ha")):
        for (r, o), v in t2(n).items():
            opt[(r, o)][col] = v
    pd.DataFrame([(r, o, d.get("dsoc_t_c_ha", 0.0), d.get("cinput_t_c_ha", 0.0)) for (r, o), d in sorted(opt.items())],
                 columns=["region", "option", "dsoc_t_c_ha", "cinput_t_c_ha"]) \
        .to_csv(OUT_BASE / "carbon_century_options.csv", index=False)
    capreg[["region", "item", "value"]].to_csv(OUT_BASE / "carbon_balance_capreg_2017.csv", index=False)
    # the crops' residues at "Y": fertned.gms's O_HP of the year (its yield, fertned.py O_HP), cropresidues.gms
    mcact = codes("MCACT")
    p2y = [(a.upper(), o.upper()) for a, o in pairs("PACT_TO_Y")]
    P = CR.p_ipcc11_2(CR.ipcc11_2_fill(t2("ipcc11_2"), codes("OILS"), codes("permanentCrops")), p2y, mcact)
    pr = defaultdict(dict)
    for (a, k), v in P.items():
        pr[a][k] = v
    # IPCC's table as CAPRI maps and adjusts it per crop activity (cropresidues.gms l. 72-128): the run computes the
    # residues at its yields of the year (capri_mod/environmental/carbon_report.py)
    pd.DataFrame(sorted((a, k, v) for (a, k), v in P.items()), columns=["activity", "par", "value"]) \
        .to_csv(OUT_BASE / "crop_residue_ipcc.csv", index=False)
    D = by["DATA"]
    Y = {(r.d0, r.d1, r.d2): float(r.value) for r in D.itertuples()}
    write_y(Y, by, pr, OUT_Y, 2030)
    print(f"carbon_product_shares {len(share)} rows, contents {len(cont)}, young animals {len(yani)}; "
          f"slopes {len(sl)}, options {len(opt)}, CAPREG {len(capreg)}")


EXTRACT_CAPREG_Y = RAW / "capreg" / "carbon_data_2017.parquet"


def capreg_y_2017(download: bool) -> dict:
    """CAPREG's 2017 DATA2 at "Y" (res_17<CC>, the raw set), the rows write_y reads: {(region, column, row): value}."""
    if download:
        import tempfile
        from huggingface_hub import snapshot_download
        mcact, maact = set(codes("MCACT")), set(codes("MAACT"))
        crop_rows = {"LEVL", "STRA"} | {o.upper() for _, o in pairs("PACT_TO_Y")}
        anim_rows = {"LEVL"} | set(codes("IYANI"))
        frames = []
        with tempfile.TemporaryDirectory() as td:
            d = Path(snapshot_download("nuvolaTeam/capri-mod-raw", repo_type="dataset", local_dir=td,
                                       allow_patterns=["capri/results/capreg/res_17*/DATA2.parquet"]))
            for f in sorted((d / "capri" / "results" / "capreg").glob("res_17*")):
                t = pd.read_parquet(f / "DATA2.parquet")
                t = t[(t.d4 == "Y") & (t.special.fillna("") == "")]
                keep = (t.d2.isin(["DRMA", "ENNE"]) | (t.d2.isin(mcact) & t.d3.isin(crop_rows))
                        | (t.d2.isin(maact) & t.d3.isin(anim_rows)))
                frames.append(t[keep][["d1", "d2", "d3", "value"]])
        write_source(pd.concat(frames).sort_values(["d1", "d2", "d3"]), EXTRACT_CAPREG_Y, index=False)
        print(f"kept {EXTRACT_CAPREG_Y.relative_to(ROOT)}")
    t = read_source(EXTRACT_CAPREG_Y, keep_default_na=False, dtype={"d1": str, "d2": str, "d3": str})
    return {(a.upper(), b.upper(), c.upper()): float(v) for a, b, c, v in zip(t.d1, t.d2, t.d3, t.value)}


def main_2017(download: bool) -> None:
    """A base-year run's tables (CAPRI's ex-post mode: DATA at "Y" is CAPREG's base year, capmod/load_base_data_and_
    trends.gms l. 653-656); MITERRA's shares p_NemiDAT are ScenYear 2020's at any year after 2010 (capmod/
    create_sim_ini_gdx.gms l. 176-178), the same as the reference's."""
    from capri_mod.environmental.equations import cropresidues as CR
    s, _capreg = extracts()
    by = {k: g for k, g in s.groupby("symbol")}
    t2 = lambda n: {(r.d0, r.d1): float(r.value) for r in by[n].itertuples()}  # noqa: E731
    mcact = codes("MCACT")
    p2y = [(a.upper(), o.upper()) for a, o in pairs("PACT_TO_Y")]
    P = CR.p_ipcc11_2(CR.ipcc11_2_fill(t2("ipcc11_2"), codes("OILS"), codes("permanentCrops")), p2y, mcact)
    pr = defaultdict(dict)
    for (a, k), v in P.items():
        pr[a][k] = v
    write_y(capreg_y_2017(download), by, pr, OUT_BASE, 2017)


def write_y(Y: dict, by: dict, pr: dict, out_dir: Path, year: int) -> None:
    """The tables of the simulation data (DATA at "Y": Y, {(region, column, row): value}) in out_dir, named _<year>:
    crop_residues, carbon_animals, carbon_dm_energy, manure_n_shares (p_NemiDAT), wintercov_inishare."""
    from capri_mod.environmental.equations import cropresidues as CR
    from capri_mod.supply.equations.fertned import O_HP
    mcact = codes("MCACT")
    p2y = [(a.upper(), o.upper()) for a, o in pairs("PACT_TO_Y")]
    units = sorted({r for r, c, _ in Y if c in set(mcact)})
    res = []
    for u in units:
        for a in mcact:
            lev = Y.get((u, a, "LEVL"), 0.0)
            y = sum(Y.get((u, a, o), 0.0) for p_, o in p2y if p_ == a)
            oh = O_HP(y, lev)
            if not oh:
                continue
            r_ = CR.crop_residues(oh, Y.get((u, a, "STRA"), 0.0), pr.get(a, {}))
            if r_["CRag"] or r_["CRbg"] or Y.get((u, a, "STRA"), 0.0):
                res.append((u, a, r_["CRag"], r_["CRbg"], Y.get((u, a, "STRA"), 0.0)))
    out_dir.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(res, columns=["region", "activity", "crag_kg_dm_ha", "crbg_kg_dm_ha", "stra_kg_ha"]) \
        .to_csv(out_dir / f"crop_residues_{year}.csv", index=False)
    # the animal activities' levels and young animals bought per head at "Y" (the members' weights within the model's
    # animals and their young-animal carbon, carbon_balance.py unit_inputs)
    maact = set(codes("MAACT"))
    an = sorted((r, c, row, v) for (r, c, row), v in Y.items() if c in maact and v)
    pd.DataFrame(an, columns=["region", "maact", "item", "value"]).to_csv(out_dir / f"carbon_animals_{year}.csv",
                                                                          index=False)
    de = defaultdict(dict)
    for (r, c, row), v in Y.items():
        if c in ("DRMA", "ENNE"):
            de[(r, row)][c.lower()] = v
    pd.DataFrame([(r, row, d.get("drma", 0.0), d.get("enne", 0.0)) for (r, row), d in sorted(de.items())],
                 columns=["region", "row", "drma", "enne"]).to_csv(out_dir / f"carbon_dm_energy_{year}.csv", index=False)
    n = by["p_NemiDAT"]
    nem = pd.DataFrame({"region": n.d0, "maact": n.d1, "item": n.d2, "system": n.d3, "value": n.value.astype(float)})
    nem = nem[nem.value != 0].sort_values(["region", "maact", "item", "system"])
    nem.to_csv(out_dir / f"manure_n_shares_{year}.csv", index=False)
    # the winter cover option's initial share as CAPRI computes it (envind/cover_crops.gms l. 309-349): the larger of
    # SAPM 2016's cover-crop share per arable ha (dat/envind/tillageCover.gdx, its extract) on the crops other than
    # grassland at "Y" and the EFA 2015 catch-crop area (dat/envind/ccEfa.gdx, its extract) over the UAA at "Y"
    from capri_mod.supply.equations import cover_crops as CC
    if CCEFA_GDX.exists():
        from _gdx import read_symbol
        write_source(pd.DataFrame(sorted((r[0], float(r[1])) for r in read_symbol(CCEFA_GDX, "p_ccEfa")),
                                  columns=["region", "value"]), EXTRACT_CCEFA, index=False)
    ccefa = {r.region: float(r.value) for r in read_source(EXTRACT_CCEFA, keep_default_na=False).itertuples()}
    tc = read_source(DATA_DIR / "sources" / "raw" / "capri" / "dat" / "envind" / "tillageCover.parquet",
                     keep_default_na=False)
    sapm = {r.region: float(r.value) for r in tc.itertuples() if r.item == "CoverCrop"}
    srn2 = set(codes("SRNUTS2"))
    wc = []
    for u in sorted(units):
        if u not in srn2:
            continue
        ua = sum(Y.get((u, a, "LEVL"), 0.0) for a in mcact)
        ng = sum(Y.get((u, a, "LEVL"), 0.0) for a in mcact if a not in ("GRAE", "GRAI"))
        sh = CC.p_catchCropShSAPM(sapm.get(u, 0.0), ng, ua)
        ef = CC.p_ccEfa(ccefa.get(u, 0.0), ua)
        wc.append((u, sh, ef, CC.IniShare_WinterCov(sh, ef)))
    pd.DataFrame(wc, columns=["region", "sapm_share", "ccefa_share", "ini_share"]).to_csv(
        out_dir / f"wintercov_inishare_{year}.csv", index=False)
    print(f"{year}: residues {len(res)} (units {len(units)}), dm/energy {len(de)}, manure shares {len(nem)}, "
          f"animals {len(an)}, winter cover {len(wc)}")


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, help="2030 (sim_ini_21730's Y) or 2017 (CAPREG's base year)")
    ap.add_argument("--download", action="store_true", help="with --year 2017: read CAPREG's 2017 DATA2 from the raw set")
    a = ap.parse_args()
    if a.year == 2017:
        main_2017(a.download)
    elif a.year == 2030:
        main()
    else:
        raise SystemExit(f"--year {a.year}: 2030 or 2017")
