"""CAPRI's LULUCF parameters as prepared for its supply and market models (the LULUCF plan's step L1; KNOWN_ISSUES
K189: the LULUCF block is not yet in the model).

CAPMOD prepares them in a run with lulucf_supply on (the Green Deal step: ghgAbatement on; capmod.gms l. 780-799,
envind/prep_lulucf_carbon.gms) and writes them to scratch files, which its supply and market models load:

    capmod.gms l. 797:  execute_unload "%scrdir%\\lulucf_parameter_sup.gdx",  p_dataCrf,p_biomassJRC,p_SOCfactorJRC,
                            p_soilCarbonOrig,p_CN, p_shareOrganicSoil,p_emifacOrganicSoil,p_levlClimLuJRC;
    capmod.gms l. 592:  execute_unload "%scrdir%\\lulucf_parameter_mrk.gdx",  (the same eight, the market's regions)

Source: the two scratch files of the project lead's CAPRI installation, written on 12 November 2026 by the Farm-to-Fork
attempt (received 28 November 2026, capri_sources/received/2026-11-28_lulucf; CAPMOD writes them before the
simulation, from its data). The supply file covers 316 regions (the regional units, the member states and the market
regions), the market file the 45 market regions; where both hold a record its value is the same in both (checked
here: the build stops otherwise), and the market file's values are sim_ini_21730's (checked 28 November 2026, every
record), so one file per symbol holds the union. They are the inputs of envind/calc_lulucf_carbon.gms, whose port
derives what the supply model reads (the plan's step L1b).

Output (capri_data/baselines/capri_greendeal_ref/1730/environment/), one row per record, the keys as CAPRI writes them,
the value as written (full precision):
    lulucf_crf_data_2030.csv            p_dataCrf(region, cols, item, year)           UNFCCC CRF data, adjusted (CAPRI's units)
    lulucf_biomass_jrc_2030.csv         p_bioMassJRC(region, lu_jrc, climzone)        biomass and litter stock, Mg C per ha
    lulucf_soc_factor_jrc_2030.csv      p_SOCfactorJRC(region, climzone, lu_jrc)      relative SOC stock change factors
    lulucf_soil_carbon_orig_2030.csv    p_soilCarbonOrig(region, climzone, lu_jrc, soil_item)   SOC Mg per ha, 0-30 cm;
                                                                                 and the area
    lulucf_cn_ratio_2030.csv            p_CN(region)                                   C:N ratio of the soil
    lulucf_organic_soil_share_2030.csv  p_shareOrganicSoil(region, cols)               share of organic soil in the class
    lulucf_organic_soil_ef_2030.csv     p_emifacOrganicSoil(lu_class, climzone, ipcc_emi_coef)   kg per ha
    lulucf_land_climzone_jrc_2030.csv   p_levlClimLuJRC(region, climzone, lu_jrc)      land by climate zone, year 2000
                                                                                 (regions as FAO codes and CAPRI's)

At the base year (--year 2017; KNOWN_ISSUES K252): the same records under the base year's names in
capri_data/2017/environment. CAPMOD's LULUCF parameters do not depend on the simulation year: prep_lulucf_carbon.gms
reads the seven tables without a year from CAPRI's data files, and p_dataCrf's "Y" (CAPMOD's only T, envind/
lulucf_carbon_decl.gms l. 41-42) is the average over the CRF years crfLst at any %SIMY% (prep_lulucf_carbon.gms l.
198-200, "Y" holding no CRF data of its own), so a base-year run (CAPRI's ex-post mode) has the same values.

    python tools/build/build_lulucf_parameters.py [--year 2030 | 2017]
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)

RECEIVED = SOURCES / "received" / "2026-11-28_lulucf"
#: CAPRI's symbol -> (the output file, its keys' names in the symbol's domain order; envind/lulucf_carbon_decl.gms,
#: envind/crf_data_declaration.gms)
SYMBOLS = {
    "p_dataCrf": ("lulucf_crf_data_2030.csv", ("region", "cols", "item", "year")),
    "p_bioMassJRC": ("lulucf_biomass_jrc_2030.csv", ("region", "lu_jrc", "climzone")),
    "p_SOCfactorJRC": ("lulucf_soc_factor_jrc_2030.csv", ("region", "climzone", "lu_jrc")),
    "p_soilCarbonOrig": ("lulucf_soil_carbon_orig_2030.csv", ("region", "climzone", "lu_jrc", "soil_item")),
    "p_CN": ("lulucf_cn_ratio_2030.csv", ("region",)),
    "p_shareOrganicSoil": ("lulucf_organic_soil_share_2030.csv", ("region", "cols")),
    "p_emifacOrganicSoil": ("lulucf_organic_soil_ef_2030.csv", ("lu_class", "climzone", "ipcc_emi_coef")),
    "p_levlClimLuJRC": ("lulucf_land_climzone_jrc_2030.csv", ("region", "climzone", "lu_jrc")),
}
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment"


def union(sym: str) -> pd.DataFrame:
    """The symbol's records of the two files, one row per key; stops where the two disagree."""
    from _gdx import read_symbol
    keys = list(SYMBOLS[sym][1])
    frames = [pd.DataFrame(read_symbol(RECEIVED / f"lulucf_parameter_{s}.gdx", sym), columns=keys + ["value"])
              for s in ("sup", "mrk")]
    t = pd.concat(frames, ignore_index=True)
    clash = t.groupby(keys)["value"].nunique()
    if (clash > 1).any():
        raise SystemExit(f"{sym}: the two files disagree on {int((clash > 1).sum())} keys, e.g. {clash[clash > 1].index[0]}")
    return t.drop_duplicates(keys).sort_values(keys, ignore_index=True)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, help="2030, or 2017 for a base-year run (the same values)")
    a = ap.parse_args()
    if a.year not in (2030, 2017):
        raise SystemExit(f"--year {a.year}: 2030 or 2017")
    if not RECEIVED.exists():
        raise SystemExit(f"{RECEIVED} not found: the scratch files are needed (the files under capri_data stay)")
    out = OUT if a.year == 2030 else DATA_DIR / "2017" / "environment"
    out.mkdir(parents=True, exist_ok=True)
    for sym, (name, _) in SYMBOLS.items():
        t = union(sym)
        t.to_csv(out / name.replace("_2030", f"_{a.year}"), index=False)
        print(f"{name.replace('_2030', f'_{a.year}')}: {len(t)} records")


if __name__ == "__main__":
    main()
