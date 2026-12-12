"""Build CAPRI's land-market data per model region (docs/LAND_USE_FLEXIBILITY.md).

For each model region: base areas (1000 ha) of CAPRI's land types ARAC (arable
crops), GRAS (grassland), FRUN (fruit, nurseries), FORE (forest), OLND (other
land), ARTIF (artificial) from the 2017 regional results (res_17*, LEVL), and
CAPRI's land-market quadratic matrix p_pmpQuadLandTypes (pmppar_17XX.gdx,
regional row, else national). CAPRI's land-type constants (p_pmpCnstLandTypes,
trustee-land variant) are not needed: the model recalibrates constants so the
base land use is optimal, as for every PMP term.

    python tools/build/build_land_market.py [--year 2017|2030|2040|2050] [--terms capri|recipe] [--raw DIR]   # DIR: a local copy of the raw set's capri/

The base year's land-type levels and matrix are read from the raw set (tools/lib/raw_set.py): CAPREG's DATA2 at "Y"
(res_17<CC>) and pmppar_17<CC>'s p_pmpQuadLandTypes; until 9 December 2026 from local listings of the same files
(capreg/res_17<CC>.txt, land_export/pmppar_17<CC>_p_pmpQuadLandTypes.csv).
"""
from __future__ import annotations
import argparse, json, re, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _grep import grep  # noqa: E402  (grep -E in Python: any system)
from paths import data_year, reference_dataout  # noqa: E402  (a year's folder and CAPRI's reference of the year)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
import sys as _sys_nc  # noqa: E402
_sys_nc.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _model_regions import national_code as _national_code  # noqa: E402  (TUR for Turkey's units, 4 November 2026)


def _read_csv(*a, **k):
    """pandas.read_csv with floats parsed to the last digit (KNOWN_ISSUES K82)."""
    import pandas as pd
    k.setdefault("float_precision", "round_trip")
    return pd.read_csv(*a, **k)

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(_ROOT))
sys.path[:0] = [str(_ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
LT = ["ARAC", "GRAS", "FRUN", "FORE", "OLND", "ARTIF"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    ap.add_argument("--year", type=int, choices=(2017, 2030, 2040, 2050), default=2017,
                    help="2017: CAPRI's base-year calibration (res_17 LEVL, pmppar_17 exports); a simulation year: its "
                         "baseline calibration of the year (LEVL of the year's reference, pmppar_217<YY> "
                         "p_pmpQuadLandTypes, capri_data/sources/intermediate/baseline_pmp/pmp_quad_landtypes_<year>.parquet)")
    ap.add_argument("--ref", type=Path, default=None,
                    help="CAPRI's reference listing of the simulation year (default: paths.reference_dataout)")
    ap.add_argument("--terms", choices=("capri", "recipe"), default="capri",
                    help="a simulation year only: 'capri' CAPRI's stored p_pmpQuadLandTypes (land_market_<year>), "
                         "'recipe' capri-mod's own estimate (tools/build/build_land_supply_recipe.py, "
                         "recipe_<year>_quad_landtypes.parquet: the port of CAPRI's land supply estimation solved to its "
                         "optimum), as CAPRI stores its terms: only where both land types have a level (cal_land_nests.gms "
                         "l. 660-664), to land_market_<year>_recipe")
    args = ap.parse_args()
    if args.terms == "recipe" and args.year == 2017:
        ap.error("--terms recipe needs a simulation year")
    simulation_year = args.year != 2017
    import pandas as pd
    areas = _read_csv(DATA_DIR / "2017" / "supply" / "base_areas.csv", index_col=0)
    # CAPRI regions -> model regions (tools/lib/_model_regions.py): on CAPRI's units, each region is its own CAPRI region
    import importlib.util as _ilu
    _sp = _ilu.spec_from_file_location("_mr", _ROOT / "tools" / "lib" / "_model_regions.py")
    _mr = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_mr)
    _c2g, _groups = _mr.capri_groups(list(areas.index))

    def to_model(c8):
        g = _c2g.get(c8)
        if g is None:
            return None
        regs_g = _groups[g][1]
        return next(iter(regs_g)) if len(regs_g) == 1 else None
    # land-type levels (CAPRI code, land type, 1000 ha) of the calibration point
    if simulation_year:
        _pat = r"^'[A-Z]{2}[0-9A-Z]{6}'\.''\.'(ARAC|GRAS|FRUN|FORE|OLND|ARTIF)'\.'LEVL'\.'" + str(args.year) + "'"
        _txt = grep(_pat, str(args.ref or reference_dataout(args.year)))
        _rx = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.''\.'(ARAC|GRAS|FRUN|FORE|OLND|ARTIF)'\.'LEVL'\.'" + str(args.year)
                         + r"'\s+(-?\d[\d.Ee+\-]*)")
        LEVROWS = [(m.group(1), m.group(2), float(m.group(3))) for m in map(_rx.match, _txt.splitlines()) if m]
    else:
        from raw_set import capreg_data2
        _d = capreg_data2(["LEVL"], args.raw)
        _d = _d[_d.activity.isin(LT) & _d.region.str.fullmatch(r"[A-Z]{2}[0-9A-Z]{6}")]
        LEVROWS = list(zip(_d.region, _d.activity, _d.value))
    lev, r8of = defaultdict(dict), {}
    for c8, t, v in LEVROWS:
        if _mr.regional_row(c8):
            reg = to_model(c8)
            if reg:
                lev[reg][t] = lev[reg].get(t, 0.0) + v
                r8of.setdefault(reg, set()).add(c8)
    Q = defaultdict(dict)
    if simulation_year and args.terms == "recipe":
        # CAPRI keeps a land-type term only where both land types have a level (cal_land_nests.gms l. 660-664):
        #   p_pmpQuadLandTypes(%regions%,landTypesMrk,landTypesMrk1) = v_pmpQuadLandTypes.l(...)
        #     $ (%data%(%regions%,landTypesMrk,"levl","y") $ %data%(%regions%,landTypesMrk1,"levl","y"));
        level = defaultdict(dict)
        for c8, t, v in LEVROWS:
            level[c8][t] = v
        for r in source_records(DATA_DIR / "sources" / "intermediate" / "baseline_pmp" / f"recipe_{args.year}_quad_landtypes.parquet"):
            a, b, c8 = r["landtype1"], r["landtype2"], r["region"]
            if a in LT and b in LT and level.get(c8, {}).get(a) and level.get(c8, {}).get(b):
                Q[c8][(a, b)] = float(r["value"])
    elif simulation_year:
        for r in source_records(DATA_DIR / "sources" / "intermediate" / "baseline_pmp" / f"pmp_quad_landtypes_{args.year}.parquet"):
            if r["landtype1"] in LT and r["landtype2"] in LT:
                Q[r["region"]][(r["landtype1"], r["landtype2"])] = float(r["value"])
    else:
        from raw_set import country_sources, symbol
        for src in country_sources("results/capreg/pmppar_17<CC>"):
            q = symbol(src, "p_pmpQuadLandTypes", args.raw)
            q = q[q.d2.isin(LT) & q.d3.isin(LT)]
            for r0, r1, r2, v in zip(q.d1, q.d2, q.d3, q.value):
                Q[r0][(r1, r2)] = float(v)
    # CAPRI DEFAULT PLACEHOLDERS are not data: some codes (e.g. PL300000, not used in
    # CAPRI simulations) carry 100 on the diagonal and -5 off it. Taken as a split
    # parent, PL300000 gave PL81/PL84 curvature 1e5 times their neighbours' (Clarabel
    # declared them unbounded). Treated as missing: those regions use the national
    # matrix scaled by their share (the registered rule for regions without a parent).
    def _placeholder(qq):
        vals = list(qq.values())
        diag = [v for (a, b), v in qq.items() if a == b]
        off = [v for (a, b), v in qq.items() if a != b]
        return bool(diag) and all(abs(v - 100.0) < 1e-9 for v in diag) and all(abs(v + 5.0) < 1e-9 for v in off)
    placeholders = sorted(c for c, qq in Q.items() if _placeholder(qq))
    for c in placeholders:
        del Q[c]
    print(f"CAPRI default placeholder matrices ignored: {placeholders}")

    # merged CAPRI regions (several codes, one model region): a combined matrix, the parents'
    # matrices weighted by their agricultural area (REGISTERED)
    _agri_lev = defaultdict(float)
    for c8, t, v in LEVROWS:
        if t in ("ARAC", "GRAS", "FRUN"):
            _agri_lev[c8] += v

    def _combine(codes):
        codes = sorted(c for c in codes if c in Q)
        if len(codes) == 1:
            return codes[0]
        if not codes:
            return None
        key = "+".join(codes)
        # The land owners of the combined CAPRI regions each respond to the same rents, so the combined land supply
        # is the SUM of their responses, dL = (Q1^-1 + Q2^-1 + ...) dr: the combined curvature is the inverse of the
        # sum of the inverses (the single parameter file). An area-weighted average of the matrices, used before, treated the
        # combination as if it were one of its parts and overstated its curvature (FI1D: about twice).
        def _mat(c):
            M = np.array([[Q[c].get((a, b), Q[c].get((b, a), 0.0)) for b in LT] for a in LT])
            return 0.5 * (M + M.T)
        Minv = sum(np.linalg.inv(_mat(c)) for c in codes)
        Mc = np.linalg.inv(Minv)
        Mc = 0.5 * (Mc + Mc.T)
        Q[key] = {(a, b): float(Mc[i, j]) for i, a in enumerate(LT) for j, b in enumerate(LT)}
        return key

    out, notpd, nodata = {}, [], []
    for reg, d in lev.items():
        r8s = sorted(r8of[reg])
        r8 = _combine(r8s) or r8s[0]
        src = r8 if r8 in Q else (_national_code(r8s[0]) if _national_code(r8s[0]) in Q else None)
        if src is None:
            nodata.append(reg); continue
        M = np.array([[Q[src].get((a, b), Q[src].get((b, a), 0.0)) for b in LT] for a in LT])
        M = 0.5 * (M + M.T)
        ev = np.linalg.eigvalsh(M)
        if ev.min() <= 0:
            notpd.append((reg, float(ev.min())))
        out[reg] = {"base_kha": {a: d.get(a, 0.0) for a in LT}, "quad": M.tolist(), "quad_source": src,
                    "min_eigenvalue": float(ev.min())}
    # REGIONS WITHOUT THEIR OWN LAND-TYPE DATA: the national matrix, scaled by the region's share of the country's
    # agricultural land (REGISTERED). On CAPRI's units (27 October 2026) every unit has its own rows; until then the NUTS
    # splits found their parent here (by the NUTS groups, or by area sums within 0.5%), Norway's four 2016 regions shared
    # NO08 + NO09 + NO0A, and Ireland's three 2016 regions took fixed shares of IE01 and IE02.
    agri = {"ARAC", "GRAS", "FRUN"}
    lev_all = defaultdict(dict)
    for c8, t, v in LEVROWS:
        lev_all[c8][t] = lev_all[c8].get(t, 0.0) + v
    model_area = {r: float(areas.loc[r].sum()) for r in areas.index}
    def own_lt(r):
        a = areas.loc[r]
        perm = sum(float(a.get(c, 0.0)) for c in ("TWIN", "OLIV", "TABO", "APPL", "OFRU", "CITR", "TAGR"))
        gras = float(a.get("GRAS", 0.0))
        return {"ARAC": model_area[r] - perm - gras, "GRAS": gras, "FRUN": perm}
    unmapped = [r for r in areas.index if r not in out and model_area[r] > 0]
    parent = {}
    split_n = nat_n = 0
    for r in unmapped:
        src = parent.get(r) or (_national_code(r) if _national_code(r) in Q else None)
        if src is None:
            continue
        base_src = lev_all.get(src, {})
        pa = sum(v for k, v in base_src.items() if k in agri)
        if pa <= 0:
            continue
        sh = model_area[r] / pa
        M = np.array([[Q[src].get((a, b), Q[src].get((b, a), 0.0)) for b in LT] for a in LT])
        M = 0.5 * (M + M.T) / max(sh, 1e-6)
        if simulation_year:
            # the part's share of its parent's land types of the year (shares from the 2017 areas, REGISTERED)
            bk = {t: sh * base_src.get(t, 0.0) for t in LT}
        else:
            bk = own_lt(r)
            for t in ("FORE", "OLND", "ARTIF"):
                bk[t] = sh * base_src.get(t, 0.0)
        out[r] = {"base_kha": bk, "quad": M.tolist(), "quad_source": src + (" (split parent)" if r in parent else " (national)"),
                  "share_of_source": sh, "min_eigenvalue": float(np.linalg.eigvalsh(M).min())}
        if r in parent: split_n += 1
        else: nat_n += 1
    print(f"split parents: {sorted(set(parent.values()))} -> {sorted(parent)}; filled {split_n} split parts, {nat_n} from national matrices")
    # the matrices in the model's 2017 money: CAPRI's terms of the year's calibration over its inflation to that year
    # (tools/lib/_money.deflator; KNOWN_ISSUES K108, 31 October 2026: the 2030 file was in CAPRI's 2030 money)
    import _money
    money = _money.deflator(args.year)
    for v_ in out.values():
        v_["quad"] = (np.asarray(v_["quad"], float) / money).tolist()
        v_["min_eigenvalue"] = float(v_["min_eigenvalue"]) / money
    sys.path.insert(0, str(_ROOT))
    from capri_mod.data import land_market_io as io
    dest = data_year(args.year) / "supply" / (f"land_market_{args.year}" + ("_recipe" if args.terms == "recipe" else ""))
    src_txt = ("CAPRI res_17 LEVL of land types; pmppar_17XX p_pmpQuadLandTypes" if args.year == 2017 else
               f"CAPRI {args.year} reference LEVL of land types (its Green Deal baseline of the year); "
               + (f"capri-mod's own land supply estimation (recipe_{args.year}_quad_landtypes.parquet)"
                  if args.terms == "recipe"
                  else f"p_pmpQuadLandTypes of the {args.year} baseline calibration (tools/build/build_pmp_2030.py)"))
    io.write(dest, out, LT)        # CSV (capri_mod/data/land_market_io.py); its source printed below (src_txt)
    print(f"wrote {dest}.csv ({src_txt}): {len(out)} regions | without CAPRI quad: {len(nodata)} | not positive definite: {len(notpd)} {notpd[:5]}")


if __name__ == "__main__":
    main()
