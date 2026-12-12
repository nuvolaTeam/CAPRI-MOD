r"""CAPRI's manure N losses by gas and stage per kg of N excreted in its 2030 reference, per model region and animal: the
baseline's manure N2O, NH3, NOx and runoff in the accounts (environment.manure_loss_base "capri": CAPRI's reference runs
with ghgAbatement off, so its losses are envind/ammo.gms's p_emiLoss, a scenario's the loss cascade; KNOWN_ISSUES K189).

CAPRI's report per animal activity (reports/calc_nbalance.gms l. 69-90, envind/gases.gms l. 640-643, 751-752), kg per
head: N2OMAN, N2OAPP, N2OGRA (N2O: MANN x p_emiLoss(N2O, Hous + Stor | Appl | Graz) x 44/28), N2OLEA (MANN x
p_emiLoss(N, RunHous) x EF5 x 44/28), NH3MAN, NH3APP, NH3GRA and NOXMAN, NOXAPP, NOXGRA (kg N: MANN x p_emiLoss(NH3 |
NOx, stage)), GASANI (MANN x p_emiLoss(N, GasTot): every gas, N2 among them, at every stage), RUNANI (MANN x
p_emiLoss(N, RunTot)). Per model animal the shares of the excreted N, the CAPRI activities aggregated with LEVL x MANN
as weights (tools/build/build_manure_losses.py's map and regions: a model region its CAPRI regions, else the member
state's regions pooled).

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut (CAPRI's
2030 Green Deal reference); with --download the animal rows are kept in
capri_data/sources/raw/capri/results/capmod/res_2_1730greendeal_ref/manure_gases.parquet, so the builder reruns without it.

Output: capri_data/baselines/capri_greendeal_ref/1730/environment/manure_gas_shares_ref_2030.csv
    region, animal, source (regional / national), and per kg of N excreted: n2o_hs, n2o_appl, n2o_graz (N2O-N in housing
    and storage, at application, at grazing), n2o_lea (N2O-N of the housing runoff), nh3_hs, nh3_appl, nh3_graz,
    nox_hs, nox_appl, nox_graz (N), gas_tot (N of every gas, GASANI / MANN), run_tot (N, RUNANI / MANN)

At the base year (--year 2017; KNOWN_ISSUES K252): each CAPRI animal's shares per kg excreted are the reference's (CAPRI's
ex-post mode runs on the same ScenYear 2020 factors, capmod/create_sim_ini_gdx.gms l. 176-178; the shares of
res_2_1730 and res_2_1740 equal within 4.4e-16 for GASANI and RUNANI, the 95th percentile of the gases' 3.2e-4), the
model animal's weights CAPREG's 2017 LEVL x MANN (tools/build/build_manure_losses.py capreg_animals_2017, its kept
extract). Output: capri_data/2017/environment/manure_gas_shares_ref_2017.csv.

    python tools/build/build_manure_gas_shares_ref_2030.py [--download] [--year 2030 | 2017 | 2040 | 2050]

2040 and 2050 as 2030, from CAPRI's reference run of the year (res_2_1740greendeal_refdefaulta's dataOut at 2040, its
extract kept as sources/raw/capri/results/capmod/res_2_1740greendeal_ref/manure_gases.parquet; likewise 1750), into
baselines/capri_greendeal_ref/1740 and 1750.
"""
from __future__ import annotations

import argparse
import importlib.util
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path[:0] = [str(ROOT / "tools" / d) for d in ("lib", "build")]
from capri_mod.csvio import read_csv, to_csv  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)
from _model_regions import CTRY as MS_CODE  # noqa: E402  CAPRI member-state codes
from build_manure_losses import CAPRI_TO_MODEL, at_base_year, capreg_animals_2017  # noqa: E402  CAPRI's animals

REPO = "nuvolaTeam/capri-mod-raw"
from paths import capri_year_code  # noqa: E402  (CAPRI's %BAS%%SIMY% of a year)


def raw_dataout(year: int = 2030) -> str:
    """The raw set's dataOut of CAPRI's reference run of a simulation year (res_2_17<YY>greendeal_refdefaulta)."""
    return f"capri/results/capmod/res_2_{capri_year_code(year)}greendeal_refdefaulta/dataOut.parquet"


def keep_path(year: int = 2030) -> Path:
    """The kept extract of the reference run's manure rows at a simulation year."""
    return (DATA_DIR / "sources" / "raw" / "capri" / "results" / "capmod" / f"res_2_{capri_year_code(year)}greendeal_ref"
            / "manure_gases.parquet")


RAW, KEEP = raw_dataout(2030), keep_path(2030)
N2O = ("N2OMAN", "N2OAPP", "N2OGRA", "N2OLEA")
NITROGEN = ("NH3MAN", "NH3APP", "NH3GRA", "NOXMAN", "NOXAPP", "NOXGRA", "GASANI", "RUNANI")
ITEMS = ("LEVL", "MANN") + N2O + NITROGEN
#: the output's columns and CAPRI's items (the N2O items over 44/28 to N2O-N)
COLS = {"n2o_hs": "N2OMAN", "n2o_appl": "N2OAPP", "n2o_graz": "N2OGRA", "n2o_lea": "N2OLEA", "nh3_hs": "NH3MAN",
        "nh3_appl": "NH3APP", "nh3_graz": "NH3GRA", "nox_hs": "NOXMAN", "nox_appl": "NOXAPP", "nox_graz": "NOXGRA",
        "gas_tot": "GASANI", "run_tot": "RUNANI"}
N2O_PER_N = 44.0 / 28.0                                   # CAPRI's 44/28 (gases.gms)


def _extract(year: int = 2030) -> pd.DataFrame:
    """The reference's animal rows (region code, activity, item, value) of the items above at the year."""
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download
    with tempfile.TemporaryDirectory() as td:
        p = Path(hf_hub_download(REPO, raw_dataout(year), repo_type="dataset", local_dir=td))
        t = pq.read_table(p, columns=["d1", "d2", "d3", "d4", "d5", "value", "special"],
                          filters=[("d2", "=", ""), ("d5", "=", str(year)), ("d4", "in", list(ITEMS)),
                                   ("d3", "in", sorted(CAPRI_TO_MODEL))]).to_pandas()
    if t["special"].fillna("").ne("").any():
        raise SystemExit("dataOut: special values among the manure rows")
    return pd.DataFrame({"region": t.d1.values, "act": t.d3.values, "item": t.d4.values,
                         "value": t.value.astype(float).values})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="read the raw set (else the kept extract)")
    ap.add_argument("--year", type=int, default=2030, choices=(2017, 2030, 2040, 2050),
                    help="a simulation year (CAPRI's reference run of the year) or 2017 (the base year)")
    a = ap.parse_args()
    from capri_mod.data.inputs import year_dir
    out_path = year_dir(DATA_DIR, a.year) / "environment" / f"manure_gas_shares_ref_{a.year}.csv"
    # the reference run read: the year's, the base year's from the 2030 reference at CAPREG's 2017 animals; its extract
    # read from the raw set with --download, or where not kept yet
    ref_year = 2030 if a.year == 2017 else a.year
    keep = keep_path(ref_year)
    if a.download or not keep.exists():
        write_source(_extract(ref_year), keep, index=False)
        print(f"kept {keep.relative_to(ROOT)}")
    ex = read_source(keep)
    v = defaultdict(dict)                                  # {CAPRI region: {(activity, item): value}}
    for r in ex.itertuples(index=False):
        v[r.region][(r.act, r.item)] = float(r.value)
    if a.year == 2017:
        v = at_base_year(v, capreg_animals_2017(), N2O + NITROGEN)

    def shares(codes):
        """{model animal: {column: share}} over the CAPRI regions codes, LEVL x MANN weights; animals with a loss row."""
        num, den = defaultdict(lambda: defaultdict(float)), defaultdict(float)
        for code in codes:
            d = v.get(code, {})
            for act, m in CAPRI_TO_MODEL.items():
                lev, mann = d.get((act, "LEVL"), 0.0), d.get((act, "MANN"), 0.0)
                if lev > 0 and mann > 0 and ((act, "GASANI") in d or (act, "RUNANI") in d):
                    den[m] += lev * mann
                    for col, it in COLS.items():
                        num[m][col] += lev * d.get((act, it), 0.0) / (N2O_PER_N if it in N2O else 1.0)
        return {m: {c: num[m][c] / den[m] for c in COLS} for m in num if den[m] > 0}

    areas = read_csv(DATA_DIR / "2017" / "supply" / "base_areas.csv", index_col=0)
    sp = importlib.util.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(sp); sp.loader.exec_module(mr)
    _c2g, groups = mr.capri_groups(list(areas.index))
    reg_codes = {r: sorted(c for c in cs if c in v) for cs, rs in groups.values() for r in rs}
    rows = []
    for reg in areas.index:
        own = shares(reg_codes.get(reg) or [])
        cc = MS_CODE.get(reg[:2], reg[:2])
        nat = shares([c for c in v if c.startswith(cc) and c[2:] != "000000"]) or shares([cc + "000000"])
        for an in sorted(set(nat) | set(own)):
            s = own.get(an, nat.get(an))
            rows.append(dict(region=reg, animal=an, source="regional" if an in own else "national", **s))
    out = pd.DataFrame(rows)
    # the check: every gas's stages within the region's total of gases (GASANI holds N2 too), and the total loss the
    # manure losses table's (manure_housing_losses_2030.csv, the same report's (GASANI + RUNANI) / MANN)
    stages = out[[c for c in COLS if c[:3] in ("n2o", "nh3", "nox") and c != "n2o_lea"]].sum(axis=1)
    if (stages > out["gas_tot"] + 1e-9).any():
        raise SystemExit("the gases' stages exceed GASANI")
    ml = read_csv(out_path.parent / f"manure_housing_losses_{a.year}.csv", keep_default_na=False).set_index(["region", "animal"])
    j = out.set_index(["region", "animal"]).join(ml["loss_share"], how="inner")
    dev = float(((j["gas_tot"] + j["run_tot"]) - j["loss_share"]).abs().max())
    if dev > 1e-9:
        raise SystemExit(f"gas_tot + run_tot differs from manure_housing_losses_{a.year}.csv by up to {dev}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    to_csv(out, out_path, index=False)
    print(f"wrote {out_path.relative_to(ROOT)}: {len(out)} rows, {out.region.nunique()} regions; "
          f"(gas_tot + run_tot) = manure_housing_losses_{a.year}.csv's loss share within {dev:.1e} ({len(j)} rows)")


if __name__ == "__main__":
    main()
