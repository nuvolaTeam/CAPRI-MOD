"""CAPRI's rotational grazing (envind/grassMiti.gms, %ghgTechGraz%) and biochar (envind/biochar.gms, %ghgTechBioChar%)
per regional unit (capri_mod/supply/equations/grass_miti_biochar.py), for the regional model's two option columns.

CAPRI's settings: ghgTechCali off (the calibration of both files, l. 84-237); no agri-environment data in either file.

Sources (as tools/build/build_buffer_strip_options.py's):
- the soil carbon p_socData (dat/envind/soc_data.gdx; capri_data/sources/raw/capri/dat/envind/soc_data.parquet):
  grassland's for the grazing, crop land's for biochar;
- DATA(ru, UAAR | arbAct | GRSACT | OFAR, LEVL, Y) of sim_ini_21730 (capri_data/sources/raw/capri/results/
  sim_ini_21730/mitigation_options_simini.parquet); ARAB as policy/define_greening_limits.gms l. 105 sets it with the
  ecological set-aside;
- the ruminants' levels and manure N, LEVL x MANN of CAPRI's MRUMI (MAACT's ruminants, sets.gms l. 3100-3101;
  capri_data/baselines/capri_greendeal_ref/1730/abatement/ammonia/capri_mann_days_2030.csv), and p_Nemidat's
  TypeShare GRAZ of the member state (capri_data/baselines/capri_greendeal_ref/1730/environment/
  manure_n_shares_2030.csv).

Money: CAPRI inflates the cost parameters to the simulation year (grassMiti.gms l. 234-236, biochar.gms l. 236-238);
the model's 2017 money divides them by the same deflator (tools/lib/_money.py), so the tables hold the base values.

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above; 2017, the base year: the levels at CAPREG's 2017
results (tools/lib/_year_io.option_levels, capreg_y), the ruminants' LEVL x MANN of 2017
(capri_data/2017/abatement/ammonia/capri_mann_days_2017.csv), p_Nemidat's TypeShare GRAZ of 2017
(capri_data/2017/environment/manure_n_shares_2017.csv); the soil carbon terms over max(20, years) = 20 years at both
years; no calibration run's term in either file.

Output: rotgraz_option_<year>.csv and biochar_option_<year>.csv in the year's folder
(capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/ at 2030, capri_data/2017/abatement/mitigation/ at
2017; capri_data/2017/abatement/mitigation/rotgraz_option.csv and biochar_option.csv until 5 December 2026)
        rotgraz_option_<year>.csv
    region, max_share, ini_share, cost_lin_eur_ha, max_increase, relsubs0, relsubs1, subs0, subs1, pmp_sqr, pmp_lin,
    case, co2seq_t_ha, man_rum_tot_kg_ha, man_rum_graz_kg_ha
        biochar_option_<year>.csv
    region, max_share, ini_share, cost_lin_eur_ha, max_increase, relsubs0, relsubs1, subs0, subs1, pmp_sqr, pmp_lin,
    case, n2osyn, n2ocro, n2oapp, nh3syn, nh3app, no3lea, co2seq_t_ha, uaar_kha, arab_kha

    python tools/build/build_grazing_biochar_options.py [--check] [--year 2030 | 2017]
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]
from _sources_io import read_source  # noqa: E402
from _money import BASE_YEAR  # noqa: E402
from capri_mod.data.definitions import capri_pairs, capri_set  # noqa: E402
from capri_mod.supply.equations import grass_miti_biochar as G  # noqa: E402
from capri_mod.supply.equations.define_greening_limits import DATA_landTypesSlak_LEVL  # noqa: E402

from _year_io import mann_days, option_levels, ypath  # noqa: E402

RAW = DATA_DIR / "sources" / "raw" / "capri"


def _calibrated(k1, m0, m1):
    """The calibration's columns for an option of cost k1 per ha, initial share m0, maximum share m1."""
    mi = G.MaxIncrease_rotGraz(m1, m0) if m1 else 0.0
    r0, r1, case = G.relSubs_rotGraz(k1, 0.0, m0, mi) if m1 else (0.0, 0.0, 0)
    s0, s1 = G.Subs_rotGraz(r0, k1), G.Subs_rotGraz(r1, k1)
    g2 = G.pmpParsqr_rotGraz(s0, s1, m1, m0)
    return {"max_share": m1, "ini_share": m0, "cost_lin_eur_ha": k1, "max_increase": mi, "relsubs0": r0,
            "relsubs1": r1, "subs0": s0, "subs1": s1, "pmp_sqr": g2, "pmp_lin": G.pmpParlin_rotGraz(s0, k1, g2, m0),
            "case": case}


def main(check: bool = False, year: int = 2030):
    MANN_DAYS = mann_days(year)
    NSHARES = ypath("environment/manure_n_shares_{SIMY}.csv", year)
    OUT = ypath("abatement/mitigation/rotgraz_option_{SIMY}.csv", year).parent
    soc = {(x.region, x.cols.lower()): float(x.value)
           for x in read_source(RAW / "dat" / "envind" / "soc_data.parquet", keep_default_na=False).itertuples(index=False)}
    sim = option_levels(year)
    lev = defaultdict(dict)
    for x in sim.itertuples(index=False):
        lev[x.region][x.cols] = float(x.value)
    arb = sorted({c.upper() for c in capri_set("arbAct")})
    grs = sorted({c.upper() for c in capri_set("GRSACT")})
    mrumi = {c.upper() for c in capri_set("MAACT")} & {c.upper() for c in capri_set("RUMI")}
    md = pd.read_csv(MANN_DAYS, float_precision="round_trip")
    md = md[md["activity"].isin(mrumi)]
    an = {k: dict(zip(g["activity"], g["value"])) for k, g in md.groupby(["region", "item"])}
    ns = pd.read_csv(NSHARES, float_precision="round_trip")
    ns = ns[(ns["item"] == "TYPESHARE") & (ns["system"] == "GRAZ")]
    graz = defaultdict(dict)
    for x in ns.itertuples(index=False):
        graz[x.region][x.maact] = float(x.value)
    ms_of = {ru.upper(): ms.upper() for ms, ru in capri_pairs("MS_RU")}
    years = int(year) - BASE_YEAR
    rg, bc = [], []
    for ru in sorted(ms_of):
        L = lev.get(ru, {})
        U = float(L.get("UAAR", 0.0))
        if not U > 0:
            continue
        area = sum(float(L.get(c, 0.0)) for c in grs) + float(L.get("OFAR", 0.0))
        LV, MN = an.get((ru, "LEVL"), {}), an.get((ru, "MANN"), {})
        tot = G.p_manRumTot(LV, MN, area)
        gz = G.p_manRumGraz(LV, MN, graz.get(ms_of[ru], {}), area)
        sh = G.shares_rotGraz(tot, gz)
        row = {"region": ru, **_calibrated(G.COST_PAR_LIN_ROTGRAZ, sh["iniShare"], sh["MaxShare"]),
               "co2seq_t_ha": G.othImpact_co2seq_rotGraz(soc.get((ru, "gras"), 0.0), years),
               "man_rum_tot_kg_ha": tot, "man_rum_graz_kg_ha": gz}
        rg.append(row)
        A = DATA_landTypesSlak_LEVL(L, arb)
        sb = G.shares_biochar()
        oi = G.othImpact_biochar(A, U)
        bc.append({"region": ru, **_calibrated(G.COST_PAR_LIN_BIOCHAR, sb["iniShare"], sb["MaxShare"]),
                   **{k: oi.get(k, 0.0) for k in ("n2osyn", "n2ocro", "n2oapp", "nh3syn", "nh3app", "no3lea")},
                   "co2seq_t_ha": G.othImpact_co2seq_biochar(soc.get((ru, "crop"), 0.0), years),
                   "uaar_kha": U, "arab_kha": A})
    out = {f"rotgraz_option_{year}.csv": pd.DataFrame(rg), f"biochar_option_{year}.csv": pd.DataFrame(bc)}
    r = out[f"rotgraz_option_{year}.csv"]
    print(f"rotational grazing: {len(r)} regions, MaxShare median {r['max_share'].median():.3f} "
          f"(0 in {int((r['max_share'] == 0).sum())}); biochar: {len(out[f'biochar_option_{year}.csv'])} regions")
    for name, t in out.items():
        if check:
            old = pd.read_csv(OUT / name, float_precision="round_trip")
            pd.testing.assert_frame_equal(old, t.astype(old.dtypes.to_dict()), check_exact=False, rtol=1e-12)
            print("unchanged:", name)
        else:
            OUT.mkdir(parents=True, exist_ok=True)
            t.to_csv(OUT / name, index=False)
            print("wrote", (OUT / name).relative_to(ROOT), len(t))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2017))
    _a = ap.parse_args()
    main(_a.check, _a.year)
