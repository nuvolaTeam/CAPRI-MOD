"""CAPRI's manure N lost in housing and storage, per model region and animal (fertDistExcr_ input).

CAPRI distributes over its crop groups (supply_model.gms fertDistExcr_, v_ManureNPK) the manure N left after the
losses in housing and storage and after net trade: in its 2030 reference, in every one of 268 regions,

    fertDist_excr = EXCRET - MTRADE - GASANI - RUNANI          (1000 t N; checked below)

GASANI (gaseous losses: NH3, N2O, NOx, N2 from housing and storage) and RUNANI (runoff) are reported per animal
(kg N per head) beside MANN (kg N excreted per head). Per CAPRI animal the loss share is (GASANI + RUNANI) / MANN,
aggregated to the model animals weighted by excreted N (LEVL x MANN), as tools/build/build_nh3_factors.py does; model
regions without regional rows take the national (CC000000) shares.

Source: CAPRI's 2030 Green Deal reference results, res_2_1730greendeal_refdefaulta (dataOut).
Output: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_housing_losses_2030.csv
        region, animal, loss_share (kg N lost per kg N excreted), source (regional / national)

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md): CAPRI's
ex-post mode runs its loss cascade on MITERRA's ScenYear 2020 factors as every simulation after 2010 does
(capmod/create_sim_ini_gdx.gms l. 176-178), so each CAPRI animal's loss per kg excreted is the reference's (checked:
(GASANI + RUNANI) / MANN of res_2_1730 and res_2_1740 equal within 4.4e-16 in all 3,952 cells); the model animal's
share takes CAPREG's 2017 weights, LEVL x MANN of DATA2 at "Y" (res_17<CC>; kept with --download as
capri_data/sources/raw/capri/results/capreg/animals_levl_mann_2017.parquet). Output:
capri_data/2017/environment/manure_housing_losses_2017.csv.

    python tools/build/build_manure_losses.py [--zip capri_sources/exports/res_2_1730greendeal_refdefaulta.zip]
                                              [--year 2030 | 2017 [--download]]
"""
from __future__ import annotations
import argparse, importlib.util, re, subprocess, sys, zipfile
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import EXPORTS  # noqa: E402  (CAPRI's material outside the repository)

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
import sys as _sys
_sys.path[:0] = [str(_ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
from _model_regions import CTRY as MS_CODE  # noqa: E402  CAPRI member-state codes (capri_member_state_codes.csv)


def _read_csv(*a, **k):
    """pandas.read_csv with floats parsed to the last digit (KNOWN_ISSUES K82)."""
    import pandas as pd
    k.setdefault("float_precision", "round_trip")
    return pd.read_csv(*a, **k)
sys.path[:0] = [str(_ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]

#: CAPRI star 3.0 animals -> model animals. The 2030 results report the split activities (dairy cows DCOL / DCOH,
#: bulls BULL / BULH, heifers HEIL / HEIH, supply/define_activities); the former aggregates (DCOW, BULF, HEIF)
#: carry no loss rows. Only rows with a loss item count (losses / excretion of the same animals).
CAPRI_TO_MODEL = {"DCOL": "DCOW", "DCOH": "DCOW", "SCOW": "SCOW", "BULL": "BULF", "BULH": "BULF",
                  "HEIL": "HFRS", "HEIH": "HFRS", "HEIR": "HFRS",
                  "CAMF": "CALV", "CAFF": "CALV", "CAMR": "CALV", "CAFR": "CALV",
                  "SOWS": "SOWS", "PIGF": "PIGF", "HENS": "HENS", "POUF": "POUF", "SHGM": "SHGM", "SHGF": "SHGF"}

def record_pattern(year: int = 2030):
    """A dataOut record of the reference at the simulation year: region . column . row . item . year value."""
    return re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.'([^']*)'\.'([A-Za-z0-9_]+)'\.'([A-Za-z0-9]+)'\.'" + str(year)
                      + r"'\s+(-?\d[\d.Ee+\-]*)")
ANIM_ITEMS = {"LEVL", "MANN", "GASANI", "RUNANI"}
REG_ITEMS = {"EXCRET", "MTRADE", "GASANI", "RUNANI"}


def _listing_lines(path):
    """The reference listing's lines: the one member of the delivered zip, or a plain listing (2040, 2050)."""
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            with z.open(z.namelist()[0]) as f:
                for raw in f:
                    yield raw.decode("latin-1")
    else:
        with open(path, "rb") as f:
            for raw in f:
                yield raw.decode("latin-1")


def read(zpath: Path, year: int = 2030):
    """{CAPRI region: {(activity or item, item or "REG"): value}} of the reference's manure records at the year."""
    v = defaultdict(dict)
    PAT = record_pattern(year)
    for line in _listing_lines(zpath):
        if "GASANI" not in line and "RUNANI" not in line and "'MANN'" not in line and "'LEVL'" not in line \
                and "EXCRET" not in line and "MTRADE" not in line and "fertDist_excr" not in line:
            continue
        m = PAT.match(line)
        if not m:
            continue
        code, dim, a, b, val = m.groups()
        if dim == "" and b in ANIM_ITEMS and a in CAPRI_TO_MODEL:
            v[code][(a, b)] = float(val)
        elif dim == "" and a in REG_ITEMS and b == "NITF":
            v[code][(a, "REG")] = float(val)
        elif dim == "fertDist_excr" and a == "AGGT" and b == "NITF":
            v[code][("fertDist_excr", "REG")] = float(val)
    return v


KEEP17 = DATA_DIR / "sources" / "raw" / "capri" / "results" / "capreg" / "animals_levl_mann_2017.parquet"


def capreg_animals_2017(download: bool = False) -> dict:
    """CAPREG's 2017 LEVL and MANN of CAPRI's animal activities (DATA2 at "Y" of res_17<CC>, the raw set):
    {region: {(activity, item): value}}; with download the records are kept as KEEP17."""
    import pandas as pd
    sys.path.insert(0, str(_ROOT / "tools" / "lib"))
    from _sources_io import read_source, write_source
    if download:
        import tempfile
        from huggingface_hub import snapshot_download
        rows = []
        with tempfile.TemporaryDirectory() as td:
            d = Path(snapshot_download("nuvolaTeam/capri-mod-raw", repo_type="dataset", local_dir=td,
                                       allow_patterns=["capri/results/capreg/res_17*/DATA2.parquet"]))
            for f in sorted((d / "capri" / "results" / "capreg").glob("res_17*")):
                t = pd.read_parquet(f / "DATA2.parquet")
                t = t[t.d3.isin(["LEVL", "MANN"]) & (t.d4 == "Y") & t.d2.isin(list(CAPRI_TO_MODEL))
                      & (t.special.fillna("") == "")]
                rows.append(pd.DataFrame({"region": t.d1.values, "act": t.d2.values, "item": t.d3.values,
                                          "value": t.value.astype(float).values}))
        KEEP17.parent.mkdir(parents=True, exist_ok=True)
        write_source(pd.concat(rows).sort_values(["region", "act", "item"]), KEEP17, index=False)
        print(f"kept {KEEP17.relative_to(_ROOT)}")
    out = defaultdict(dict)
    for r in read_source(KEEP17).itertuples(index=False):
        out[r.region][(r.act, r.item)] = float(r.value)
    return out


def at_base_year(v: dict, w17: dict, items) -> dict:
    """The reference's per-head items of each CAPRI animal rescaled to CAPREG's 2017 excretion, with CAPREG's 2017
    level and excretion: the loss per kg excreted is the reference's (ScenYear 2020 factors at any year after 2010),
    the weights LEVL x MANN the base year's."""
    out = defaultdict(dict)
    for code, d in v.items():
        e = w17.get(code, {})
        for k, val in d.items():
            if k[1] not in items and k[0] not in CAPRI_TO_MODEL:
                out[code][k] = val                                      # the region's own rows (identity check)
        for act in CAPRI_TO_MODEL:
            m30, lev, m17 = d.get((act, "MANN"), 0.0), e.get((act, "LEVL"), 0.0), e.get((act, "MANN"), 0.0)
            if m30 <= 0 or lev <= 0 or m17 <= 0:
                continue
            out[code][(act, "LEVL")], out[code][(act, "MANN")] = lev, m17
            for it in items:
                if (act, it) in d:
                    out[code][(act, it)] = d[(act, it)] / m30 * m17
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", type=Path, help="CAPRI's reference listing (default: the year's, paths.reference_dataout; "
                                             "2017 rebases the 2030 reference's)")
    ap.add_argument("--year", type=int, default=2030, help="a simulation year (CAPRI's reference) or 2017 (the base year)")
    ap.add_argument("--download", action="store_true", help="with --year 2017: read CAPREG's 2017 data from the raw set")
    args = ap.parse_args()
    if args.year not in (2030, 2040, 2050, 2017):
        raise SystemExit(f"--year {args.year}: a simulation year (2030, 2040, 2050) or 2017")
    import pandas as pd
    from paths import data_year, reference_dataout
    reference_year = 2030 if args.year == 2017 else args.year
    v = read(args.zip or reference_dataout(reference_year), reference_year)
    if args.year == 2017:
        v = at_base_year(v, capreg_animals_2017(args.download), ("GASANI", "RUNANI"))
    # CAPRI's identity, and the per-animal losses adding up to the regional ones
    bad = []
    for code, d in v.items():
        if ("EXCRET", "REG") in d and ("fertDist_excr", "REG") in d and d[("EXCRET", "REG")] > 1:
            net = d[("EXCRET", "REG")] - d.get(("MTRADE", "REG"), 0) - d.get(("GASANI", "REG"), 0) - d.get(("RUNANI", "REG"), 0)
            if abs(net - d[("fertDist_excr", "REG")]) > 1e-6 * max(1.0, d[("EXCRET", "REG")]):
                bad.append(code)
            la = sum(d.get((a, "LEVL"), 0) * (d.get((a, "GASANI"), 0) + d.get((a, "RUNANI"), 0)) for a in CAPRI_TO_MODEL) / 1000
            lr = d.get(("GASANI", "REG"), 0) + d.get(("RUNANI", "REG"), 0)
            if lr > 0.1 and code[2:] != "000000" and abs(la / lr - 1) > 0.02:
                bad.append(code + " (animals)")
    print("identity checked:", "all hold" if not bad else f"fails in {bad[:10]}",
          "(at 2017 the animals' sum against the reference's regional losses is not an identity)" if args.year == 2017 else "")

    def shares(codes):
        num, den = defaultdict(float), defaultdict(float)
        for code in codes:
            d = v.get(code, {})
            for a, m in CAPRI_TO_MODEL.items():
                lev, mann = d.get((a, "LEVL"), 0.0), d.get((a, "MANN"), 0.0)
                if lev > 0 and mann > 0 and ((a, "GASANI") in d or (a, "RUNANI") in d):
                    num[m] += lev * (d.get((a, "GASANI"), 0.0) + d.get((a, "RUNANI"), 0.0))
                    den[m] += lev * mann
        return {m: num[m] / den[m] for m in num if den[m] > 0}

    areas = _read_csv(DATA_DIR / "2017" / "supply" / "base_areas.csv", index_col=0)
    sp = importlib.util.spec_from_file_location("_mr", _ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(sp); sp.loader.exec_module(mr)
    _c2g, groups = mr.capri_groups(list(areas.index))
    reg_codes = {r: sorted(c for c in cs if c in v) for cs, rs in groups.values() for r in rs}
    rows, src = [], defaultdict(int)
    for reg in areas.index:
        own = shares(reg_codes.get(reg) or [])
        # CAPRI's national rows carry no animal detail: the country's regions pooled (CAPRI codes BL / IR for BE+LU / IE)
        cc = MS_CODE.get(reg[:2], reg[:2])
        nat = shares([c for c in v if c.startswith(cc) and c[2:] != "000000"]) or shares([cc + "000000"])
        for a in sorted(set(nat) | set(own)):
            s = own.get(a, nat.get(a))
            kind = "regional" if a in own else "national"
            rows.append(dict(region=reg, animal=a, loss_share=s, source=kind))
            src[kind] += 1
    dest = data_year(args.year) / "environment" / f"manure_housing_losses_{args.year}.csv"
    pd.DataFrame(rows).to_csv(dest, index=False)
    print(f"wrote {dest}: {len(rows)} rows, {len({r['region'] for r in rows})} regions ({dict(src)})")


if __name__ == "__main__":
    main()
