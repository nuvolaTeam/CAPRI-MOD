"""CAPRI's correction factors of the biomass CO2 of the land transitions from and to forest, by member state and CRF
year: COCO2's DATA2(MSact, "COCO2", "CORF", CO2BIOfrom | CO2BIOto, crfYrs), which CAPMOD loads in the simulation
(envind/prep_lulucf_carbon.gms l. 54-66, %workStep% "Run scenario"):

    execute_load "%results_in%\\coco\\coco2_output.gdx" p_coco=DATA2;
    data(MSact,"CORF","CO2BIOto",crfYrs) $ (not data(MSact,"CORF","CO2BIOto",crfYrs) ) =p_coco(MSact,"coco2","CORF","CO2BIOto",crfYrs);
    data(MSact,"CORF","CO2BIOfrom",crfYrs) $ (not data(MSact,"CORF","CO2BIOfrom",crfYrs) ) =p_coco(MSact,"coco2","CORF","CO2BIOfrom",crfYrs);

The value at the simulation year is CAPRI's average over crfLst (l. 204-205), computed by the model
(capri_mod/environmental/equations/calc_lulucf_carbon.py data_CORF_t), not here.

Source: CAPRI's COCO2 output as CSV (capri_sources/reference/coco2/17/coco2_output.csv.gz, tools/build/
build_coco2_reference.py from the project lead's listing of DATA2, 15 significant digits). crfYrs from sim_ini_21730's
set (2015-2019 and Y; COCO2 has no record at Y).

Output: capri_data/2017/environment/lulucf_corf_coco2.csv   region, row, year, value (COCO2's base-year data, read by the
2030 run as CAPMOD reads them)

    python tools/build/build_lulucf_corf.py
"""
from __future__ import annotations

import csv
import gzip
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from paths import REFERENCE  # noqa: E402  (CAPRI's material outside the repository)

SRC = REFERENCE / "coco2" / "17" / "coco2_output.csv.gz"
CRF_YRS = REFERENCE / "sets" / "simini_21730" / "crfYrs.csv"
OUT = DATA_DIR / "2017" / "environment" / "lulucf_corf_coco2.csv"
ROWS = ("CO2BIOfrom", "CO2BIOto")


def main():
    with open(CRF_YRS, newline="") as fh:
        years = {r["d0"] for r in csv.DictReader(fh)}
    out = []
    with gzip.open(SRC, "rt", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["item"] == "COCO2" and r["col"] == "CORF" and r["row"] in ROWS and r["t"] in years:
                out.append((r["region"], r["row"], r["t"], r["value"]))
    out.sort()
    with open(OUT, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(("region", "row", "year", "value"))
        w.writerows(out)
    print(f"{OUT.relative_to(ROOT)}: {len(out)} records, {len({r[0] for r in out})} regions, years "
          f"{sorted({r[2] for r in out})}")


if __name__ == "__main__":
    main()
