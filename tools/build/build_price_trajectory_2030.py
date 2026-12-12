"""CAPRI's premiums of a simulation year for the model's baseline of that year, in 2017 money (2030 by default;
--year 2040 or 2050 since 13 December 2026: the year's reference, ported premiums, sim_ini and deflator).

CAPRI's 2030 reference is in current prices. The price ratios of the year and the deflator, the median ratio of the
non-agricultural inputs' unit values (2030/2017 = 1.28 in CAPRI's 2030 reference), are written by
tools/build/build_price_ratios.py (until 12 December 2026 by this builder): capri_price_ratios_2030.csv. This builder
reads the deflator from that file.

Premiums the same way as the prices: CAPRI's 2030 PRME per activity unit over the deflator (CAP payments are
nominal and fall in 2030 in CAPRI's reference: soft wheat in Brittany EUR 288 -> 226 per ha).

The purchased feed bulks (FCER, FPRO, FENE, FMIL, FOTH; since 23 November 2026, register DEP-14) like the products:
CAPRI's supply model prices them at the member state's UVAG (sets.gms OM_OBJE l. 5135-5136, supply_model.gms LINEAR_
l. 4641-4643), and its 2030 baseline holds that UVAG at the trend's value, the base year's where CAPTRD gives none
(capmod/load_base_data_and_trends.gms l. 693): in every EU member state the 2030 UVAG equals the 2017 one, so the real
ratio is 1 / deflator (0.783); Norway's moves (its trend has the bulks' prices).

Since 13 November 2026: the 2030 PRME of the regions the premium ports cover (capri_mod/policy/premiums.py,
the EU's units and member states at CAPRI's trend levels; norway.py) replace the reference's rows; an activity the
ports give no premium has none (CAPRI's reference has none either: Greece's dairy cows, LEVL > 0 and no PRME). The
data base activities DCOW, BULF and HEIF take their members' total premium on CAPREG's 2017 level (T30 H17 /
(H30 L17), _ported_premiums). The reference's rows remain for the regions the ports do not cover. The ports'
open points against the reference: docs/KNOWN_ISSUES.md K140, K142.

Sources: capri_data/validation/greendeal_2030/capri_marginal_terms_ref_2030.csv
(tools/build/extract_capri_marginal_terms.py); the deflator of capri_price_ratios_2030.csv
(tools/build/build_price_ratios.py); CAPREG's 2017 results, regional PRME and LEVL: the raw set's
results/capreg/res_17<CC> (DATA2 at "Y"; raw_set.capreg_data2; until 12 December 2026 from local gdxdump listings
res_17<MS>.txt, the same records to the last digit).

Written (capri_data/baselines/capri_ref/17YY/trajectories/, the year's folder; 1730 for 2030):
  capri_cap_premium_<year>.csv           model region x CAPRI activity: PRME of the year in 2017 money (per unit)
  capri_livestock_premium_ratio_<year>.csv  model region x model animal: the year's/2017 premium ratio (real,
                                       2017 CAPRI activity levels as weights)
  capri_livestock_premium_<year>.csv     model region x model animal: CAPRI's premium of the year per model head (2017
                                       money; sum of LEVL 2017 x PRME of the year over the model's 2017 heads), for
                                       the animals CAPRI's 2017 data pay none (Croatia: KNOWN_ISSUES K210)

    python tools/build/build_price_trajectory_2030.py [--year YEAR]
"""
from __future__ import annotations
import argparse, importlib.util, statistics
from collections import defaultdict
from pathlib import Path

import pandas as pd

import functools as _ft
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import capreg_data2  # noqa: E402  (CAPREG's 2017 results on the raw set)
import sys as _sys_nc  # noqa: E402
_sys_nc.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _model_regions import national_code as _national_code  # noqa: E402  (TUR for Turkey's units, 4 November 2026)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)


def _load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def _ported_premiums(prme_year: pd.DataFrame, year: int):
    """CAPRI's premiums per activity unit of the simulation year from the ported premium module
    (capri_mod/policy/premiums.py at CAPRI's trend levels of the year: the EU's units and member states, level-weighted
    as aggreg_ppepay.gms; norway.py: Norway's units), in place of the reference's rows for the regions they cover; and,
    for the data base activities (DCOW, BULF, HEIF, codes/capri/DACT_TO_PACT.csv) of those regions, (total premium,
    herd of the year, herd of 2017): the members' total premium at the trend levels, their herd at the trend levels and
    at the base (LEVL x DAYS / 365, the year's sim_ini DATA "TRD"/"Y" and "BAS": the raw set's sim_ini_21730 for 2030,
    capri-mod's own for 2040 and 2050, tools/lib/raw_set.sim_ini_source; until 13 December 2026 the local listing of
    sim_ini_21730, the same records)."""
    import csv as _csv
    import gzip as _gz
    sys.path.insert(0, str(ROOT))
    from raw_set import ReferenceDir, sim_ini_source
    from capri_mod.policy import norway as _nw
    from capri_mod.policy import premiums as _pm
    trend = _pm.trend_levels(year)
    prme = _pm.prme_table(year, 2017)
    for (u, a, _s), v in _nw.norway_premiums(year).items():
        prme[(u, a)] = prme.get((u, a), 0.0) + v
    ported = sorted({r for r, _ in prme} & set(prme_year.index))
    mpact = set(_read_csv(DATA_DIR / "codes" / "capri" / "MPACT.csv").code)
    out = prme_year.copy()
    for r in ported:
        for a in out.columns:
            if a in mpact:
                v = prme.get((r, a))
                out.at[r, a] = float(v) if v else float("nan")
    # the data base activities' members and their days
    d2p = _read_csv(DATA_DIR / "codes" / "capri" / "DACT_TO_PACT.csv")
    members = defaultdict(list)
    for a, m in zip(d2p.dact, d2p.pact):
        members[str(a)].append(str(m))
    aggs = [a for a in ("DCOW", "BULF", "HEIF") if a in members]
    want = {m for a in aggs for m in members[a]}
    units = {u for u, _ in trend}
    D = {}
    with _gz.open(ReferenceDir(sim_ini_source(year)) / "DATA.csv.gz", "rt") as f:
        for r in _csv.DictReader(f):
            if r["d0"] in units and r["d1"] in want and r["d2"] in ("LEVL", "DAYS", "PRME") and r["d3"] in ("BAS", "Y"):
                D[(r["d0"], r["d1"], r["d2"], r["d3"])] = float(r["value"])
    from capri_mod.data.definitions import capri_ms
    herd = {}
    for a in aggs:
        acc = defaultdict(lambda: [0.0, 0.0, 0.0])
        for u in sorted(units):
            total_year = herd_year = herd_2017 = 0.0
            for m in members[a]:
                level_year = trend.get((u, m), 0.0)
                total_year += float(prme.get((u, m), 0.0) or 0.0) * level_year
                herd_year += level_year * D.get((u, m, "DAYS", "Y"), 0.0) / 365.0
                herd_2017 += D.get((u, m, "LEVL", "BAS"), 0.0) * D.get((u, m, "DAYS", "BAS"), 0.0) / 365.0
            if herd_year or herd_2017:
                for k in {u, capri_ms(u)}:              # a member state of one unit counted once
                    x = acc[k]
                    x[0] += total_year; x[1] += herd_year; x[2] += herd_2017
        for k, (total_year, herd_year, herd_2017) in acc.items():
            if k in ported:
                herd[(k, a)] = (total_year, herd_year, herd_2017)
    return out, herd


def main() -> None:
    from paths import SIMULATION_YEARS, data_year
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, choices=[int(y) for y in SIMULATION_YEARS])
    year = ap.parse_args().year
    val = DATA_DIR / "validation" / f"greendeal_{year}"
    out = data_year(year) / "trajectories"
    terms = _read_csv(val / f"capri_marginal_terms_ref_{year}.csv")

    # --- CAPREG's 2017 results: regional PRME and LEVL
    prme17, levl17 = defaultdict(dict), defaultdict(dict)
    for row in capreg_data2(("PRME", "LEVL")).itertuples():
        (prme17 if row.item == "PRME" else levl17)[row.region][row.activity] = float(row.value)

    # --- the deflator per member state, from the year's price ratios (tools/build/build_price_ratios.py), by the two
    # letters of its national row as there (TU for Turkey's "TUR")
    ratios = _read_csv(out / f"capri_price_ratios_{year}.csv")
    deflator_of_ms = ratios.groupby("ms")["deflator"].first().to_dict()

    def deflator(region):
        """The deflator of a model region's or CAPRI region's member state, None without one."""
        return deflator_of_ms.get(_national_code(region)[:2])

    # --- premiums: the year's PRME per unit (CAPRI regions and national rows) in 2017 money
    prme_year = terms[terms["item"] == "PRME"].pivot_table(index="region", columns="activity", values="value")
    # the EU's and Norway's from the ported premium module at CAPRI's trend levels; the regions the ports
    # do not cover (the UK, the Western Balkans, Turkey) keep CAPRI's reference
    prme_year, herd = _ported_premiums(prme_year, year)
    sys_path = str(ROOT)
    import sys; sys.path.insert(0, sys_path)
    from capri_mod.data.loaders import load_cap_premium, load_regional_animal_numbers  # the tables needed (load_all_data read every model input, a dependency cycle in the data pipeline; 29 Oct 2026)
    cap = load_cap_premium(str(DATA_DIR)); herds = load_regional_animal_numbers(str(DATA_DIR))
    mr = _load(ROOT / "tools" / "lib" / "_model_regions.py")
    loc = _load(ROOT / "tools" / "build" / "build_livestock_output_coef.py")
    c2m = loc.CAPRI_TO_MODEL
    import importlib.util as _ilu_
    _sp_ = _ilu_.spec_from_file_location("_mr_", ROOT / "tools" / "lib" / "_model_regions.py")
    _mr_ = _ilu_.module_from_spec(_sp_); _sp_.loader.exec_module(_mr_)
    to_c8 = _mr_.region_to_capri()          # correspondence + NUTS splits and merges (tools/lib/_model_regions.py)
    # cap_premium columns that use the model's code: CAPRI's code from codes/model_activities.csv, crops mapped to one
    # CAPRI activity (none since 4 December 2026, when the model took CAPRI's MAIZ and TWIN; CORN -> MAIZ, WINE -> TWIN
    # before; K145: until 13 November 2026 only CORN, so WINE's 2030 premium was left empty and the model kept the 2017
    # premium)
    _ma = _read_csv(DATA_DIR / "codes" / "model_activities.csv")
    COLMAP = {str(c): str(k) for c, k, kind in zip(_ma.code, _ma.capri_codes, _ma.kind)
              if kind == "crop" and ";" not in str(k) and str(k) != str(c)}

    def source(reg):
        """CAPRI region with premiums of the year for a model region, else its national row."""
        c8 = to_c8.get(reg)
        if c8 in prme_year.index:
            return c8
        n = mr.national_code(reg)
        return n if n in prme_year.index else None

    # the model's crops without a base-year premium column (NECR, which CAPREG does not have in 2017: no level, no
    # premium; KNOWN_ISSUES K216, until 28 November 2026 left out, so its 2030 premium too) take a column of their own
    from capri_mod.data.definitions import CROPS as _CROPS
    cols = list(cap.columns) + [c for c in _CROPS if c not in cap.columns and COLMAP.get(c, c) in prme_year.columns]
    capn = pd.DataFrame(index=cap.index, columns=cols, dtype=float)
    for reg in cap.index:
        src = source(reg)
        if src is None or (deflator(src) is None and deflator(reg) is None):
            continue
        df_ = deflator(reg) if deflator(reg) is not None else deflator(src)
        for col in cols:
            a = COLMAP.get(col, col)
            v = prme_year.at[src, a] if a in prme_year.columns else float("nan")
            if pd.notna(v):
                capn.at[reg, col] = float(v) / df_
    capn.to_csv(out / f"capri_cap_premium_{year}.csv")

    lsk = pd.DataFrame(index=herds.index, columns=sorted(set(c2m.values())), dtype=float)
    # CAPRI's 2030 premium per model head itself (2017 money): sum over the members of L17 x PRME30 over the model's 2017
    # head count, what the 2017 coefficient (LEVL17 x PRME17 / heads, build_livestock_premium_coef.py) x the ratio
    # gives wherever the 2017 premium is not zero; used where it is (Croatia, whose animals CAPRI's 2017 data pay none:
    # KNOWN_ISSUES K210)
    premium_per_head = pd.DataFrame(index=herds.index, columns=sorted(set(c2m.values())), dtype=float)
    for reg in herds.index:
        src = source(reg)
        df_ = deflator(reg)
        if src is None or df_ is None:
            continue
        lv = levl17.get(src, {}); p7 = prme17.get(src, {})
        num, den = defaultdict(float), defaultdict(float)
        for ca, ma in c2m.items():
            L = lv.get(ca, 0.0); a17 = p7.get(ca, 0.0)
            premium_year = (float(prme_year.at[src, ca]) if ca in prme_year.columns and pd.notna(prme_year.at[src, ca])
                            else None)
            if (src, ca) in herd:
                # a data base activity of the ports' regions (DCOW, BULF, HEIF): its members' premium per head of
                # their herd, on CAPREG's 2017 level of the activity (CAPRI's level of BULF moves with the members'
                # herd, LEVL x DAYS / 365; claude/p2_integration_design.md): T30 H17 / (H30 L17)
                total_year, herd_year, herd_2017 = herd[(src, ca)]
                premium_year = total_year * herd_2017 / (herd_year * L) if (herd_year > 0 and L > 0) else None
            if L > 0 and premium_year is not None:
                num[ma] += L * premium_year / df_; den[ma] += L * a17
        for ma in num:
            if den[ma] > 1e-9:
                lsk.at[reg, ma] = num[ma] / den[ma]
            h17 = float(herds.at[reg, ma]) if ma in herds.columns and pd.notna(herds.at[reg, ma]) else 0.0
            if h17 > 0 and num[ma] > 0:
                premium_per_head.at[reg, ma] = num[ma] / h17
    lsk.to_csv(out / f"capri_livestock_premium_ratio_{year}.csv")
    premium_per_head.to_csv(out / f"capri_livestock_premium_{year}.csv")
    print(f"deflator median {statistics.median(deflator_of_ms.values()):.4f} (range "
          f"{min(deflator_of_ms.values()):.4f}-{max(deflator_of_ms.values()):.4f}); cap premiums "
          f"{int(capn.notna().sum().sum())} cells; livestock premium ratios {int(lsk.notna().sum().sum())} cells")


if __name__ == "__main__":
    main()
