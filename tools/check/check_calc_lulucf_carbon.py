"""Gate of capri_mod/environmental/equations/calc_lulucf_carbon.py: the market regions' derived LULUCF parameters
of CAPRI's run in sim_ini_21730.gdx (p_sharClimLuJRC, p_soilCarbon, p_SOCfactor, p_BioHisBur: written after capmod.gms
l. 588's call for the market model's regions) against the port's, from the inputs of lulucf_parameter_mrk.gdx
(capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_*_2030.csv, equal to the mrk file's records for these
regions: tools/build/build_lulucf_parameters.py) and the regions' land levels DATA(rs, cols, "LEVL", "Y" | "BAS") of
sim_ini (Y the calibration's levels, capmod.gms l. 573-582). A check of the port against CAPRI's result, not an input.

    python tools/check/check_calc_lulucf_carbon.py /path/to/sim_ini_21730.gdx [--tol 1e-12]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools" / "lib"))
ENV = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment"

# CAPRI's symbols in sim_ini: their key columns (the year t dropped where the port drops it)
SYMBOLS = {"p_sharClimLuJRC": 3, "p_soilCarbon": 4, "p_SOCfactor": 3, "p_BioHisBur": 3}


def _csv(name):
    t = pd.read_csv(ENV / name, keep_default_na=False, float_precision="round_trip", dtype=str)
    t["value"] = t["value"].astype(float)
    return {tuple(r[:-1]): r[-1] for r in t.itertuples(index=False)}


def inputs(gdx):
    from _gdx import read_symbol
    from capri_mod.environmental.equations.calc_lulucf_carbon import LulucfSets
    sets = LulucfSets.load()
    lc = {c.upper(): c for c in sets.luClass}
    data = read_symbol(gdx, "DATA")
    cols = set(sets.luClass) | {"GRAS", "GRSLND", "ARAC", "FRUN"} | {c for c, _ in sets.cropC_to_landAgg}
    d_t = {(r, lc.get(c.upper(), c)): v for r, c, row, y, v in data if row.upper() == "LEVL" and y == "Y" and c in cols}
    d_b = {(r, lc.get(c.upper(), c)): v for r, c, row, y, v in data if row.upper() == "LEVL" and y == "BAS" and c in cols}
    inp = {"p_levlClimLuJRC": _csv("lulucf_land_climzone_jrc_2030.csv"), "p_biomassJrc": _csv("lulucf_biomass_jrc_2030.csv"),
           "p_SOCfactorJRC": _csv("lulucf_soc_factor_jrc_2030.csv"), "p_soilCarbonOrig": _csv("lulucf_soil_carbon_orig_2030.csv"),
           "p_shareOrganicSoil": _csv("lulucf_organic_soil_share_2030.csv"),
           "p_emifacOrganicSoil": _csv("lulucf_organic_soil_ef_2030.csv"), "p_dataCrf": _csv("lulucf_crf_data_2030.csv"),
           "data_t": d_t, "data_bas": d_b, "data_CORF": {}}
    return inp, sets


def capri(gdx, RS):
    from _gdx import read_symbol
    out = {}
    for s, n in SYMBOLS.items():
        out[s] = {tuple(r[:n]): r[-1] for r in read_symbol(gdx, s) if r[0] in RS}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gdx")
    ap.add_argument("--tol", type=float, default=1e-12)
    a = ap.parse_args()
    from _gdx import read_symbol
    from capri_mod.environmental.equations.calc_lulucf_carbon import calc_lulucf_carbon
    RS = sorted({r[0] for r in read_symbol(a.gdx, "p_CN")})          # the 45 market regions of the mrk call
    inp, sets = inputs(a.gdx)
    port = calc_lulucf_carbon(inp, RS, RS, {r: (r,) for r in RS}, sets)
    ref = capri(a.gdx, set(RS))
    # CAPRI's labels without case (GAMS); sim_ini's p_soilCarbon and p_SOCfactor carry t = "Y" last
    norm = lambda k: tuple(str(x).upper() for x in k)
    bad_total = 0
    for s in SYMBOLS:
        p = {norm(k): v for k, v in port[s].items()}
        c = {norm(k): v for k, v in ref[s].items()}
        keys = set(p) | set(c)
        bad = [(k, p.get(k), c.get(k)) for k in sorted(keys)
               if abs(p.get(k, 0.0) - c.get(k, 0.0)) > a.tol * max(1.0, abs(c.get(k, 0.0)))]
        rel = max(abs(p.get(k, 0.0) - c.get(k, 0.0)) / max(1.0, abs(c.get(k, 0.0))) for k in keys)
        print(f"{s}: CAPRI {len(c)} records, port {len(p)}; {len(bad)} differ beyond {a.tol:g} (relative); "
              f"largest difference {rel:.1e}")
        for b in bad[:8]:
            print("   ", b)
        bad_total += len(bad)
    sys.exit(1 if bad_total else 0)


if __name__ == "__main__":
    main()
