"""Irrigated shares and net irrigation requirements per regional unit and crop, base year 2017, for the irrigation
water-demand indicator (capri_mod/water), by CAPRI's water database (water_database.gms sections #4-#7, ported in
capri_mod/water/equations/water_database.py).

Sources (CAPRI's water database inputs):
  the raw dataset nuvolaTeam/capri-mod-raw (with --download; the rows used are kept in
  capri_data/sources/raw/capri/dat/water/irrigation_inputs_2017.parquet, so the builder reruns without it):
    capri/dat/water/dataFSS_1990_2013   p_wdata_fss IRSH, mapvar_FSS: Eurostat FSS crop-specific irrigated shares
    capri/results/capreg/res_time_series_17<CC>   DATA1: CAPREG's areas per year (UAAR and the irrigable crops, LEVL)
    capri/results/capreg/res_17<CC>   DATA2: CAPREG's base year (the same at "Y")
    capri/results/simini/sim_ini_21730/map_tur_12   CAPRI's map of Turkey's NUTS1 units to its NUTS2 regions
  capri_data/sources/raw/capri/dat/water/irrishare_p_irriShare.parquet   p_irriShare(region, IRRI|IRR2, IRSH, year):
    the irrigable and irrigated shares of the UAA (Eurostat, FAOSTAT)
  capri_data/sources/raw/capri/dat/water/cropwat_p_cropwatReq.parquet   p_cropwatReq: CROPWAT's CPET, CNIR, YRATIO (mm)

Method: CAPRI's, step by step (the equations module's functions): the shares of the UAA as areas (l. 254-265); the FSS
crop shares (l. 288-302, 321-322); the trend estimates of the regions' irrigated areas and of the crops' over 2001-2018
(l. 348-438); the crop water rules (l. 463-504: Turkey's units take the average of their NUTS2 regions' CROPWAT
values; rice and the crops with a yield ratio at or below 0.1 fully irrigated); the HPD estimate of every NUTS2
region's crops per year (m_hpdIrrArea, l. 524-646); the FAOSTAT regions (l. 655-675); the regions' totals (l.
680-691); the base year, the average of 2016-2018 (l. 734-765). Until 3 December 2026 the builder spread the region's
irrigated area evenly over its irrigable crops (CAPRI's FSS crop data were not among the sources; register DEP-6, now
closed).

Model activities: CAPRI's (MAIZ and TWIN the model's CORN and WINE until 4 December 2026); ROOF and OFAR their own. Grassland, rye, oats, other cereals and
tobacco are not irrigable in CAPRI's water module (no WAggAct).

Output: capri_data/2017/environment/irrigation_2017.csv
    region, activity, irrigated_share, cnir_mm, irr2_share, irr2_year, irr2_level (regional | national),
    irrigated_share_uaa_total, irr2_share_uaa_total
    irrigated_share: CAPRI's IRSH at BAS; irr2_share: the region's irrigated share of the UAA at BAS; irr2_year 2017
    (BAS, the average of 2016-2018); irr2_level: regional where the unit has its own IRR2 share in the irrigation data
    of 2016-2018, national where its member state's only; *_uaa_total: the same with the FAOSTAT regions' crops at the
    share that keeps FAOSTAT's irrigated area of the UAA (register FIX-20, the water indicator's setting
    water.fao_irrigated_area "uaa_total"; equal to the first two elsewhere).

    python tools/build/build_irrigation_2017.py [--download]
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from capri_mod.csvio import read_csv, to_csv  # noqa: E402
from capri_mod.water.equations import water_database as W  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)

SRC = DATA_DIR / "sources" / "raw" / "capri" / "dat" / "water"
KEEP = SRC / "irrigation_inputs_2017.parquet"
DEST = DATA_DIR / "2017" / "environment" / "irrigation_2017.csv"
REPO = "nuvolaTeam/capri-mod-raw"
#: CAPREG's file per member state (the raw set's res_time_series_17<CC>, res_17<CC>)
COUNTRIES = ("AL", "AT", "BA", "BG", "BL", "CS", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IR",
             "IT", "KO", "LT", "LV", "MK", "MO", "MT", "NL", "NO", "PL", "PT", "RO", "SE", "SI", "SK", "TU", "UK")
#: water_database.gms l. 655: the regions without EUROSTAT irrigation data (Turkey's units: R_TUR_NUTS2)
FAO_REGIONS = ("AL000000", "BA000000", "CS000000", "MO000000")
#: l. 726-728: the base year's average over the base year and the years before and after it
BAS_YEARS = (2016, 2017, 2018)
#: model activity -> CAPRI's crop (WAggAct)
MODEL_OF = {"MAIZ": "MAIZ", "TWIN": "TWIN"}


def _extract(units, nuts0) -> pd.DataFrame:
    """The rows the builder uses, from the raw set (one member state's files at a time, deleted after reading):
    source (fss | levl | levl_bas | mapvar), region, col, year, value."""
    from huggingface_hub import hf_hub_download
    keep_reg = set(units) | set(nuts0)
    cols = set(W.WAGG_ACT) | {"UAAR"}
    rows = []
    with tempfile.TemporaryDirectory() as td:
        def get(path):
            return Path(hf_hub_download(REPO, path, repo_type="dataset", local_dir=td))
        f = pd.read_parquet(get("capri/dat/water/dataFSS_1990_2013/p_wdata_fss.parquet"))
        f = f[(f.d3 == "IRSH") & f.d4.astype(int).between(min(W.EXPOST), max(W.EXPOST))]
        rows.append(pd.DataFrame({"source": "fss", "region": f.d1, "col": f.d2, "year": f.d4.astype(int),
                                  "value": f.value.astype(float)}))
        m = pd.read_parquet(get("capri/dat/water/dataFSS_1990_2013/mapvar_FSS.parquet"))
        rows.append(pd.DataFrame({"source": "mapvar", "region": m.d1, "col": m.d2, "year": 0, "value": 1.0}))
        t = pd.read_parquet(get("capri/results/simini/sim_ini_21730/map_tur_12.parquet"))
        rows.append(pd.DataFrame({"source": "map_tur_12", "region": t.d1, "col": t.d2, "year": 0, "value": 1.0}))
        seen = {}
        for cc in COUNTRIES:
            p = get(f"capri/results/capreg/res_time_series_17{cc}/DATA1.parquet")
            d = pd.read_parquet(p)
            d = d[(d.d3 == "LEVL") & d.d2.isin(cols) & d.d1.isin(keep_reg) & d.d4.isin([str(y) for y in W.EXPOST])]
            d = pd.DataFrame({"source": "levl", "region": d.d1, "col": d.d2, "year": d.d4.astype(int),
                              "value": d.value.astype(float), "file": cc})
            rows.append(d)
            p.unlink()
            q = get(f"capri/results/capreg/res_17{cc}/DATA2.parquet")
            e = pd.read_parquet(q)
            e = e[(e.d3 == "LEVL") & e.d2.isin(cols) & e.d1.isin(keep_reg) & (e.d4 == "Y")]
            rows.append(pd.DataFrame({"source": "levl_bas", "region": e.d1, "col": e.d2, "year": 0,
                                      "value": e.value.astype(float), "file": cc}))
            q.unlink()
            seen[cc] = len(d)
    out = pd.concat(rows, ignore_index=True)
    # CAPRI merges the member states' files with execute_loadpoint (l. 125-150): a record in several files takes the
    # last file's value. The files agree wherever they overlap (checked here), so the order does not matter.
    for src in ("levl", "levl_bas"):
        s = out[out.source == src]
        dup = s.groupby(["region", "col", "year"]).value.agg(["min", "max"])
        bad = dup[(dup["max"] - dup["min"]).abs() > 1e-9 * dup["max"].abs().clip(lower=1.0)]
        if len(bad):
            raise SystemExit(f"{src}: the member states' files disagree on {len(bad)} records, e.g. {bad.head(3)}")
    out = out.drop(columns=["file"]).drop_duplicates(["source", "region", "col", "year"])
    print(f"extracted {len(out)} rows (CAPREG time series rows per member state's file: {seen})")
    return out


def _wide(df, idx_cols, years):
    """A long table (idx_cols, year, value) as a DataFrame indexed by idx_cols with one column per year."""
    w = df.pivot_table(index=idx_cols, columns="year", values="value", aggfunc="first")
    return w.reindex(columns=list(years))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="read the raw set (else the kept extract)")
    a = ap.parse_args()
    reg = read_csv(DATA_DIR / "codes" / "regional_units.csv")
    units = list(reg.region)
    ms_of = dict(zip(reg.region, reg.capri_ms))
    nuts0 = sorted(set(ms_of.values()))
    if a.download:
        ex = _extract(units, nuts0)
        write_source(ex, KEEP, index=False)
        print(f"kept {KEEP.relative_to(ROOT)}")
    ex = read_source(KEEP)
    years = list(W.EXPOST)
    allyears = years + ["BAS"]
    # --- CAPREG's areas (l. 152-168, 188-193): LEVL per year and at BAS, the UAA
    lv = ex[ex.source == "levl"]
    lb = ex[ex.source == "levl_bas"].assign(year="BAS")
    levl_all = _wide(pd.concat([lv, lb]), ["region", "col"], allyears).fillna(0.0)
    levl_all = levl_all.where(levl_all > 1e-6, 0.0)
    uaar_all = levl_all.xs("UAAR", level=1)
    crops_idx = pd.MultiIndex.from_product([units, W.WAGG_ACT])
    levl = levl_all.reindex(crops_idx).fillna(0.0)
    # --- the shares of the UAA (l. 254-265)
    sh = read_source(SRC / "irrishare_p_irriShare.parquet")
    sh = sh[sh.type == "IRSH"].astype({"year": int, "value": float})
    irsh_tab = _wide(sh.rename(columns={"item": "col"}), ["region", "col"], years).fillna(0.0)
    irri_levl, irr2_levi = W.p_irriData_irriShare(irsh_tab, uaar_all.reindex(list(dict.fromkeys(units + nuts0)))[years]
                                                   .fillna(0.0))
    # --- the FSS crop shares (l. 288-302, 321-322)
    fss = ex[ex.source == "fss"]
    fss_irsh = _wide(fss, ["region", "col"], years).fillna(0.0)
    mapvar = [(r.region, r.col) for r in ex[ex.source == "mapvar"].itertuples()]
    irsh, levi, obs = W.p_irriData_fss(fss_irsh, mapvar, levl[years], units)
    # --- the trend estimates (l. 348-429) of the regions' irrigated areas and of the crops' (not rice)
    irr2_f = irr2_levi.reindex(units)[years].fillna(0.0).copy()
    for r in units:
        irr2_f.loc[r] = W.trend_fill(irr2_f.loc[r].values)
    for (r, c) in levi.index:
        if c != "PARI":
            levi.loc[(r, c)] = W.trend_fill(levi.loc[(r, c)].values)
    levi = W.p_irriData_levi_after_trend(levi, levl[years])
    # --- the crop water requirements (l. 463-504)
    cw = read_source(SRC / "cropwat_p_cropwatReq.parquet").astype({"value": float})
    cw = cw.pivot_table(index=["region", "crop"], columns="item", values="value")
    # l. 466-468: Turkey's units (NUTS1) the simple average of their NUTS2 regions with a value (map_tur_12)
    mt = ex[ex.source == "map_tur_12"]
    cw = W.p_cropwatReq_tur(cw, {u: list(g.col) for u, g in mt.groupby("region")})
    yratio_s = cw["YRATIO"].reindex(crops_idx)
    cpet_s = cw["CPET"].reindex(crops_idx)
    yratio = pd.DataFrame({y: yratio_s for y in allyears}).fillna(0.0)
    cwrt = pd.DataFrame({y: 10.0 * cpet_s for y in allyears}).fillna(0.0)
    levi_all = levi.reindex(columns=allyears).fillna(0.0)
    irsh_all = irsh.reindex(columns=allyears).fillna(0.0)
    yratio, irsh_all, levi_all = W.p_irriData_yratio(yratio, levi_all, levl, irsh_all)
    # --- the HPD estimate per ex-post year (l. 524-646)
    uaar_u = uaar_all.reindex(units).fillna(0.0)
    uaar_m = uaar_all.reindex(nuts0).fillna(0.0)
    irr2_m = irr2_levi.reindex(nuts0).fillna(0.0)
    status = {}
    for y in years:
        nuts0_y = irr2_m[y].copy()
        for m in nuts0:
            if m in units:                  # a member state that is one NUTS2 region: its trend-filled area
                nuts0_y[m] = irr2_f.at[m, y]
        cv, rv, mv, st = W.m_hpdIrrArea(units, ms_of, levl[y], levi_all[y], irr2_f[y], nuts0_y, uaar_u[y], uaar_m[y],
                                        obs[y], yratio[y], cwrt[y])
        status[y] = st
        li, ir = W.p_irriData_after_hpd(cv, levl[y])
        levi_all[y] = li.reindex(crops_idx).fillna(0.0)
        irsh_all[y] = ir.reindex(crops_idx).fillna(0.0).where(levl[y] != 0.0, irsh_all[y])
    if any(s not in ("Solved", "SolverStatus.Solved") for s in status.values()):
        raise SystemExit(f"m_hpdIrrArea: {status}")
    # --- the FAOSTAT regions (l. 655-675); and the fix that keeps FAOSTAT's irrigated area of the UAA (register
    # FIX-20, setting water.fao_irrigated_area "uaa_total": the columns *_uaa_total)
    fao = [u for u in units if ms_of[u] == "TUR" or u in FAO_REGIONS]
    ir2 = irsh_tab.xs("IRR2", level=1)
    levi_fix, irsh_fix = levi_all.copy(), irsh_all.copy()
    for y in years:
        share = {r: float(ir2.at["TUR", y]) if ms_of[r] == "TUR" else float(ir2[y].get(r, 0.0)) for r in fao}
        share["TUR"] = float(ir2.at["TUR", y]) if "TUR" in ir2.index else 0.0
        li, ir, _ = W.p_irriData_fao(share, levl[y], irsh_all[y], fao, ms_of)
        lf, irf, _ = W.p_irriData_fao_uaa_total(share, levl[y], uaar_u[y], irsh_all[y], fao, ms_of)
        for k in li.index:
            levi_all.at[k, y], irsh_all.at[k, y] = li[k], ir[k]
            levi_fix.at[k, y], irsh_fix.at[k, y] = lf[k], irf[k]
    # --- the base year (l. 734-765)
    levi_bas, irsh_bas = W.p_irriData_bas(levi_all[list(BAS_YEARS)], levi_all["BAS"], levl["BAS"], BAS_YEARS)
    irr2_bas = levi_bas.groupby(level=0).sum()
    levi_bas_f, irsh_bas_f = W.p_irriData_bas(levi_fix[list(BAS_YEARS)], levi_fix["BAS"], levl["BAS"], BAS_YEARS)
    irr2_bas_f = levi_bas_f.groupby(level=0).sum()
    # --- the output per model activity
    obs_reg = {r for r in units if r in ir2.index and float(ir2.loc[r, list(BAS_YEARS)].abs().sum()) > 0.0}
    rows = []
    for (r, c), L in levl["BAS"].items():
        if L <= 1e-4 or pd.isna(irsh_bas.get((r, c))):
            continue
        U = float(uaar_u.at[r, "BAS"])
        rows.append({"region": r, "activity": MODEL_OF.get(c, c), "irrigated_share": float(irsh_bas[(r, c)]),
                     "cnir_mm": float(cw["CNIR"].get((r, c), np.nan)) if (r, c) in cw.index else np.nan,
                     "irr2_share": float(irr2_bas.get(r, 0.0)) / U if U > 1e-4 else np.nan,
                     "irr2_year": 2017, "irr2_level": "regional" if r in obs_reg else "national",
                     "irrigated_share_uaa_total": float(irsh_bas_f[(r, c)]),
                     "irr2_share_uaa_total": float(irr2_bas_f.get(r, 0.0)) / U if U > 1e-4 else np.nan})
    out = pd.DataFrame(rows)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    to_csv(out, DEST, index=False)
    print(f"wrote {DEST.relative_to(ROOT)}: {len(out)} rows, {out.region.nunique()} units; the HPD estimate's status "
          f"per year: {sorted(set(status.values()))}; the irrigated area at BAS, all units: "
          f"{float(irr2_bas.sum()):.1f} thousand ha (with FIX-20's FAOSTAT totals {float(irr2_bas_f.sum()):.1f})")


if __name__ == "__main__":
    main()
