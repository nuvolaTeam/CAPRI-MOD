"""CAPRI's 2030 manure trade per model region (manureTradeNew; the manure trade at CAPRI's reference).

CAPRI's 2030 Green Deal baseline (star 3.0, `res_2_1730greendeal_refdefaulta`, tools/lib/paths.BASELINE_REF: the
run the model's 2030 baseline reproduces; its calibration run `refpol_endotech_all_ini` until 9 November 2026) trades manure between regions
through its national pools (supply_model.gms e_netMTrade, e_costMTrade; manuremarket/). Its results carry per
CAPRI region the net manure N trade, MTRADE.NITF (kt N, positive = net export), and the excretion, EXCRET.NITF.

Per group of CAPRI and model regions covering the same territory (tools/lib/_model_regions.capri_groups: one-to-one,
splits, merges, Ireland's several-to-several):
  export_share        = the group's exports / its excretion (CAPRI), applied to each model region's excretion
  import_kg_n_per_ha  = the group's imports / the group's cropland (model base areas), per ha of cropland
so a split region gets its parent's share and rate, and trade between CAPRI regions of one group (Ireland: IR01 to
IR02) stays in the group as gross flows.

Replaces capri_data/baselines/capri_greendeal_ref/1730/environment/manure_trade_2030.csv, which had been written without a builder from
`res_2_1730greendeal_refdefaulta` by CAPRI code: its Romanian and Irish regions (CAPRI's older codes) were missing,
so 155 kt of CAPRI's net trade (Romania 125, Ireland 30) was not in the model's balances.

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md): CAPRI's
ex-post mode starts from its fertiliser calibration at "bas" (capmod/load_fert_baseline.gms l. 140-141), whose manure
trade is p_priorMTrade(r, "postMode", "MANN", "BAS") of priFertDist_<CC>1730defaulta (at 2030 the same record equals
the reference's MTRADE within 1e-5; the "BAS" records are the same in the 2040 baseline's files); EXCRET is CAPREG's
2017 sum of LEVL x MANN / 1000 over the animal activities (calc_nbalance.gms l. 144-146; at 2030 the reference's
EXCRET equals that sum within 5.1e-16), from tools/build/build_manure_losses.py's kept extract of CAPREG's DATA2. The
trade records are kept with --download as capri_data/sources/raw/capri/results/fert/manure_trade_bas.parquet. Output:
capri_data/2017/environment/manure_trade_2017.csv.

    python tools/build/build_manure_trade_base.py [--src capri_sources/exports/res_2_1730greendeal_refdefaulta.zip]
    python tools/build/build_manure_trade_base.py --year 2017 [--download]
"""
from __future__ import annotations
import argparse, importlib.util, re, sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _grep import grep  # noqa: E402  (grep -E in Python: any system)
from paths import data_year, reference_dataout  # noqa: E402  (the year folders, a year's reference)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
def keep_path(year: int = 2030) -> Path:
    """The kept extract of the reference's MTRADE and EXCRET at a simulation year."""
    return (DATA_DIR / "sources" / "raw" / "capri" / "results" / f"res_2_17{str(year)[-2:]}greendeal_refdefaulta"
            / f"capri_manure_trade_{year}.parquet")


KEEP = keep_path(2030)


KEEP_BAS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / "manure_trade_bas.parquet"


def _trade_bas(download: bool) -> dict:
    """{(CAPRI region, "MTRADE" | "EXCRET"): kt N} at the base year (see the docstring)."""
    if download:
        import tempfile
        from huggingface_hub import snapshot_download
        rows = []
        with tempfile.TemporaryDirectory() as td:
            d = Path(snapshot_download("nuvolaTeam/capri-mod-raw", repo_type="dataset", local_dir=td,
                                       allow_patterns=["capri/results/fert/priFertDist_*1730defaulta/p_priorMTrade.parquet"]))
            for f in sorted((d / "capri" / "results" / "fert").glob("priFertDist_*1730defaulta")):
                t = pd.read_parquet(f / "p_priorMTrade.parquet")
                t = t[(t.d2 == "postMode") & (t.d3 == "MANN") & (t.d4 == "BAS")]
                rows.append(pd.DataFrame({"capri_region": t.d1.values, "kt_n": t.value.astype(float).values}))
        KEEP_BAS.parent.mkdir(parents=True, exist_ok=True)
        write_source(pd.concat(rows).sort_values("capri_region"), KEEP_BAS, index=False)
        print(f"kept {KEEP_BAS.relative_to(ROOT)}")
    v = {(r.capri_region, "MTRADE"): float(r.kt_n) for r in read_source(KEEP_BAS).itertuples(index=False)}
    sys.path.insert(0, str(ROOT / "tools" / "build"))
    from build_manure_losses import capreg_animals_2017
    for code, d in capreg_animals_2017().items():
        acts = {a for (a, _i) in d}
        v[(code, "EXCRET")] = sum(d.get((a, "LEVL"), 0.0) * d.get((a, "MANN"), 0.0) for a in acts) / 1000.0
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", type=Path, help="CAPRI's reference listing of the year (default: paths.reference_dataout)")
    ap.add_argument("--year", type=int, default=2030, choices=(2017, 2030, 2040, 2050),
                    help="a simulation year (CAPRI's reference) or 2017 (the base year)")
    ap.add_argument("--download", action="store_true", help="with --year 2017: read the raw set")
    a = ap.parse_args()
    if a.year == 2017:
        return write(_trade_bas(a.download), DATA_DIR / "2017" / "environment" / "manure_trade_2017.csv",
                     "CAPRI base year (ex-post) p_priorMTrade BAS / CAPREG EXCRET ")
    src_listing, keep = a.src or reference_dataout(a.year), keep_path(a.year)
    if src_listing.exists():
        txt = grep(r"^'[A-Z0-9]{8}'\.''\.'(MTRADE|EXCRET)'\.'NITF'\.'" + str(a.year) + "'", str(src_listing))
        pat = re.compile(r"^'([A-Z0-9]{8})'\.''\.'(MTRADE|EXCRET)'\.'NITF'\.'" + str(a.year) + r"'\s+([-\d.Ee+]+)")
        rows = [m.groups() for m in map(pat.match, txt.splitlines()) if m]
        keep.parent.mkdir(parents=True, exist_ok=True)
        write_source(pd.DataFrame(rows, columns=["capri_region", "item", "kt_n"]), keep, index=False)
        print(f"extracted {len(rows)} rows -> {keep.relative_to(ROOT)}")
    src = read_source(keep)
    v = {(r.capri_region, r.item): float(r.kt_n) for r in src.itertuples()}
    write(v, data_year(a.year) / "environment" / f"manure_trade_{a.year}.csv",
          f"CAPRI {a.year} Green Deal baseline MTRADE/EXCRET ")


def write(v: dict, dest: Path, label: str) -> None:
    """The model regions' export share and import per ha from CAPRI's MTRADE and EXCRET per region, {(code, item)}."""
    spec = importlib.util.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.loaders import load_regional_base_areas  # the tables needed (load_all_data read every model input, a dependency cycle in the data pipeline; 29 Oct 2026)
    from capri_mod.data.definitions import CROPS
    A = load_regional_base_areas(str(DATA_DIR))
    regs = list(A.index)
    code_to_group, groups = mr.capri_groups(regs)
    out = {}
    for g, (codes, mregs) in groups.items():
        ex = sum(max(0.0, v.get((c, "MTRADE"), 0.0)) for c in codes)
        im = sum(max(0.0, -v.get((c, "MTRADE"), 0.0)) for c in codes)
        exc = sum(v.get((c, "EXCRET"), 0.0) for c in codes)
        crop = sum(float(A.loc[r, [c for c in A.columns if c in CROPS]].sum()) for r in mregs if r in A.index)
        sh = ex / exc if exc > 0 else 0.0
        kg = im * 1e6 / (crop * 1000.0) if crop > 0 else 0.0           # kt -> kg over 1000 ha -> kg/ha
        for r in mregs:
            out[r] = (sh, kg, "+".join(sorted(codes)))
    rows = [dict(region=r, export_share=out.get(r, (0.0, 0.0, ""))[0],
                 import_kg_n_per_ha=out.get(r, (0.0, 0.0, ""))[1],
                 source=label + out.get(r, (0, 0, "none"))[2])
            for r in regs]
    new = pd.DataFrame(rows)
    new.to_csv(dest, index=False)
    print(f"wrote {dest.relative_to(ROOT)}: {len(new)} regions")
    print(f"CAPRI EU net trade sum (regional rows): exports {sum(max(0, x) for (c, i), x in v.items() if i == 'MTRADE' and mr.regional_row(c)):.0f} kt")


if __name__ == "__main__":
    main()
