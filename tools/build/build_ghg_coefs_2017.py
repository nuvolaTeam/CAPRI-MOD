"""CAPRI's manure and enteric methane per head, per model region (the removal of synthetic data;
docs/dev/SYNTHETIC_DATA_AUDIT.md B1-B3, B5).

The accounts used IPCC Tier 1 defaults: one manure-CH4 factor per animal for every region (dairy 16 kg, sows 4.2 kg;
CAPRI's 2017 results: dairy 42.8 kg in Germany, 10.9 in France, sows 8.9-11.5), and CO2 from 600 kg of limestone on
every arable hectare and from 30% of mineral N as urea at 0.2 kg CO2 per kg N.

CAPRI (envind/gases.gms, supply/supply_model.gms):
  CH4MAN, CH4ENT   per activity and region (kg CH4 per CAPRI unit); per model head: CAPRI total LEVL x item over the
                   region's CAPRI activities / the model's census herd (tools/build/build_livestock_output_coef.build, as
                   manure N, revenue and costs);
  CO2LIM, CO2UREA  CAPRI's liming CO2 per ha and the urea share of mineral N are the year's since 9 December 2026:
                   tools/build/build_crop_co2_coef.py (environment/crop_co2_coef_<year>.csv; KNOWN_ISSUES K275). This
                   builder wrote capri_data/2017/environment/crop_co2_coef.csv until then: the base year's liming and the
                   literature review's urea share (LitRev p_fracUseFert, the urea substitution's bound) at every year.
Outputs:
  capri_data/2017/environment/livestock_ch4man_coef.csv, livestock_ch4ent_coef.csv  (region x animal, kg CH4/head)

    python tools/build/build_ghg_coefs_2017.py [dump dir]
"""
from __future__ import annotations
import sys
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
import sys as _sys
_sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
sys.path.insert(0, str(ROOT)); sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
ENV = DATA_DIR / "2017" / "environment"


def main(dump: Path):
    import build_livestock_output_coef as L
    for item, name in (("CH4MAN", "livestock_ch4man_coef.csv"), ("CH4ENT", "livestock_ch4ent_coef.csv")):
        t = L.build(dump, item)
        t.to_csv(ENV / name)
        print(name, t.shape, "median kg/head:", t.median().round(2).to_dict())


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else SOURCES / "capreg")
