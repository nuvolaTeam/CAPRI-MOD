"""Atmospheric N deposition and the fertiliser substitution terms per model region, from CAPRI's 2030 reference.

Both files were supplied without a builder until 27 October 2026 (docs/dev/REGIONAL_UNITS_INVENTORY.md); on CAPRI's
regional units each region takes its own CAPRI row of capri_data/baselines/capri_greendeal_ref/1730/environment/capri_gnb_components_2030.csv
(tools/build/build_capri_gnb_components.py: res_2_1730greendeal_refdefaulta dataOut, kg N per ha), else its member
state's row.

  n_deposition_regional_<year>.csv deposition_kg_n_per_ha = ATMOSD (capri_data/2017/environment/
                                   n_deposition_regional.csv without the year until 5 December 2026, KNOWN_ISSUES K253)
  fertiliser_substitution_2030.csv mineral_efficiency  = 1 + nutNed_mine_loss_gasRunTot_perha / fertDist_mine_perha
                                   manure_availability = 1 + nutNed_excr_unavailable_perha / fertDist_excr_perha
                                   (CAPRI stores the losses as negative N; supply/supply_model.gms NUTNED_: mineral N
                                   counts net of its losses, manure at its availability)
The two other columns the supplied substitution file had (mineral_share_of_need, need_at_floor_share) were read by no
code and are not rebuilt.

    python tools/build/build_n_deposition_substitution.py [--year 2030 | 2017]

2017, the base year: both files from capri_gnb_components_2017.csv (CAPREG's 2017 results, KNOWN_ISSUES K252, K253),
to capri_data/2017/environment/ (CAPRI's deposition per ha is the same at both points: Denmark 18 kg N per ha).
"""
from __future__ import annotations

import sys
import importlib.util
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
ENV = DATA_DIR / "2017" / "environment"


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, help="2030, or 2017: the substitution terms of a base-year run "
                                                             "(from capri_gnb_components_2017.csv; KNOWN_ISSUES K252)")
    a = ap.parse_args()
    if a.year not in (2030, 2017):
        raise SystemExit(f"--year {a.year}: 2030 or 2017")
    sp = importlib.util.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(sp); sp.loader.exec_module(mr)
    gnb = (ENV.parents[1] / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "capri_gnb_components_2030.csv"
           if a.year == 2030 else ENV / "capri_gnb_components_2017.csv")
    g = pd.read_csv(gnb, float_precision="round_trip").pivot_table(
        index="capri_region", columns="item", values="kg_n_per_ha")
    dep, sub = [], []
    for reg in mr.model_regions():
        src = reg if reg in g.index else mr.national_code(reg)
        if src not in g.index:
            continue
        x = g.loc[src]
        how = (f"CAPRI 2030 reference (res_2_1730greendeal_refdefaulta dataOut), {src}" if a.year == 2030 else
               f"CAPRI base year (CAPREG 2017, priFertDist at BAS; capri_gnb_components_2017.csv), {src}")
        if pd.notna(x.get("ATMOSD")):
            dep.append({"region": reg, "deposition_kg_n_per_ha": float(x["ATMOSD"]), "source": how})
        me, ex = x.get("fertDist_mine_perha"), x.get("fertDist_excr_perha")
        if pd.notna(me) and me > 0 and pd.notna(ex) and ex > 0:
            sub.append({"region": reg,
                        "manure_availability": 1.0 + float(x.get("nutNed_excr_unavailable_perha", 0.0)) / float(ex),
                        "mineral_efficiency": 1.0 + float(x.get("nutNed_mine_loss_gasRunTot_perha", 0.0)) / float(me),
                        "source": how})
    if a.year == 2017:                 # the base year's
        pd.DataFrame(dep).to_csv(ENV / "n_deposition_regional_2017.csv", index=False)
        pd.DataFrame(sub).to_csv(ENV / "fertiliser_substitution_2017.csv", index=False)
        print(f"n_deposition_regional_2017.csv: {len(dep)} regions; fertiliser_substitution_2017.csv: {len(sub)} regions "
              f"(of {len(mr.model_regions())})")
        return
    pd.DataFrame(dep).to_csv(ENV.parents[1] / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "n_deposition_regional_2030.csv", index=False)
    pd.DataFrame(sub).to_csv(ENV.parents[1] / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "fertiliser_substitution_2030.csv", index=False)
    print(f"n_deposition_regional_2030.csv: {len(dep)} regions; fertiliser_substitution_2030.csv: {len(sub)} regions "
          f"(of {len(mr.model_regions())})")


if __name__ == "__main__":
    main()
