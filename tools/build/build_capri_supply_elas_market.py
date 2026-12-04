"""CAPRI's market supply elasticities p_elasSupp(region, product, product', "CAL") of the year's elasticity file, and their
EU medians (KNOWN_ISSUES K101, K255).

CAPRI's simulation of a year reads the elasticity file of that year, elas_2_%BAS%%SIM% (arm/trim_elas.gms l. 2184
writes it; its 2030 run elas_2_1730defaulta). Its ex-post run of the base year reads elas_2_%BAS%%BAS%, which the
baseline calibration writes as a copy of its own file (l. 2185): the copy of the installation's last calibration, the
2050 one on the project lead's installation (elas_2_1717 = elas_2_1750; KB plans/year2040/k253/K253_PLAN_2026-12-04.md
sections 7-8). Until 4 December 2026 the 2030 runs read the 2017 copy's table too (K255).

--year 2017 (the default; the base year's inputs):
    capri_data/2017/supply/capri_supply_elas_market_2017.csv   region, prod, wrt, value
        every record of the gdxdump p_elasSupp.txt of the 1717 copy (its p_elasSupp equals the raw set's
        elas_2_1750defaulta within 4.9e-15, the dump's printing), in its order; read by tools/build/
        build_supply_elas_nonEU.py --year 2017 (capri_supply_elas_market_1717.csv until 4 December 2026)
    capri_data/2017/market/supply_elas_eu_2017.csv             commodity, capri_code, elasticity, member_states
--year 2030 (the 2030 run's inputs):
    capri_data/sources/raw/capri/results/elas_2_1730defaulta/supply_elas_2030.parquet   region, prod, wrt, value
        the CAL records of the raw set's capri/results/arm/elas_2_1730defaulta/p_elasSupp.parquet (the extract kept,
        read by tools/build/build_supply_elas_nonEU.py --year 2030)
    capri_data/baselines/capri_greendeal_ref/1730/supply/capri_supply_elas_market_2030.csv   region, prod, wrt, value
        the same records, in the 2017 table's form
    capri_data/baselines/capri_greendeal_ref/1730/market/supply_elas_eu_2030.csv

capri_supply_elas_market_<year>.csv: read by capri_mod/supply/capri_pmp.py under the run's year (sim_name): the
livestock elasticities of the PMP calibration of the animals CAPRI's PMP terms do not cover.

supply_elas_eu_<year>.csv: per market commodity of the model (codes/model_commodities.csv, its CAPRI code), the median
over the model's EU member states (those of CAPRI's EU trade blocks, codes/eu_market_blocks.csv: 26, BL = Belgium and
Luxembourg) of the own-price p_elasSupp, where at least one has it; read by capri_mod/market/supply.py and
supply_system_ad.py (the EU rows' own-price anticipation) under the run's year (sim_name).

Until 29 October 2026 the EU medians were supply_elas_eu_all.json (no builder until that day): over CAPRI's EU28 (the
UK included), rounded to 3 decimals, keyed by CAPRI's code for OLIO, RICE, SUGA, TWIN (the model's OLIV, PARI, SUGR,
WINE never found them; SUGA and TWIN the model's codes too since 4 December 2026) and with INPE, the price index of the
non-agricultural good. Replaced at the project lead's decision of 29 October 2026 (the model's 27 member states and
the model's codes).

    python tools/build/build_capri_supply_elas_market.py [--year 2017|2030] [--src p_elasSupp.txt] [--raw DIR]
"""
from __future__ import annotations

import argparse
import csv
import re
import statistics
from collections import defaultdict
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from _model_regions import EU_MS  # noqa: E402  CAPRI's EU member states (codes/eu_market_blocks.csv)
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import EXPORTS  # noqa: E402  (CAPRI's material outside the repository)
from _sources_io import write_source  # noqa: E402  (capri_data/sources: Parquet)
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from capri_mod.data.inputs import year_dir  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SRC = EXPORTS / "p_elasSupp.txt"
RAW_REPO = "nuvolaTeam/capri-mod-raw"
#: the year's elasticity file on the raw set (CAPRI's elas_2_%BAS%%SIM%) and the extract kept of it
RAW_ELAS = {2030: "results/arm/elas_2_1730defaulta/p_elasSupp.parquet"}
KEEP = {2030: ROOT / "capri_data" / "sources" / "raw" / "capri" / "results" / "elas_2_1730defaulta" / "supply_elas_2030.parquet"}
REC = re.compile(r"^'([^']+)'\.'([^']+)'\.'([^']+)'\.'CAL'\s+([^,\s]+)")


def eu_member_states() -> set:
    """CAPRI's EU member states: those of its EU trade blocks (codes/eu_market_blocks.csv)."""
    return set(EU_MS)


def raw_records(year: int, raw) -> list:
    """The CAL records (region, prod, wrt, value as text) of the year's elasticity file on the raw set, in its order;
    the extract written to KEEP[year]."""
    import pandas as pd
    if raw is not None:
        path = Path(raw) / RAW_ELAS[year]
    else:
        from huggingface_hub import hf_hub_download
        path = Path(hf_hub_download(RAW_REPO, f"capri/{RAW_ELAS[year]}", repo_type="dataset"))
    d = pd.read_parquet(path, columns=["d1", "d2", "d3", "d4", "value"])
    d = d[d.d4 == "CAL"]
    ext = pd.DataFrame({"region": d.d1.values, "prod": d.d2.values, "wrt": d.d3.values, "value": d.value.values})
    write_source(ext, KEEP[year], index=False)
    return [(r, p, q, repr(float(v))) for r, p, q, v in ext.itertuples(index=False)]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2017, choices=(2017, 2030))
    ap.add_argument("--src", type=Path, default=SRC, help="the 1717 copy's p_elasSupp gdxdump (--year 2017)")
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set (its capri/ folder) in place of the download")
    a = ap.parse_args()
    if a.year == 2017:
        recs = []
        for line in open(a.src, errors="ignore"):
            m = REC.match(line)
            if m:
                recs.append((m.group(1), m.group(2), m.group(3), repr(float(m.group(4)))))
    else:
        recs = raw_records(a.year, a.raw)
    with open(year_dir(ROOT / "capri_data", a.year) / "supply" / f"capri_supply_elas_market_{a.year}.csv", "w",
              newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["region", "prod", "wrt", "value"])
        w.writerows(recs)
    eu = eu_member_states()
    own = defaultdict(dict)
    for r, p, q, v in recs:
        if p == q and r in eu:
            own[p][r] = float(v)
    with open(ROOT / "capri_data" / "codes" / "model_commodities.csv", newline="") as f:
        comm = [(r["code"], r["capri_code"]) for r in csv.DictReader(f)]
    rows = [(c, cc, repr(statistics.median(own[cc].values())), len(own[cc])) for c, cc in comm if own.get(cc)]
    out = year_dir(ROOT / "capri_data", a.year) / "market" / f"supply_elas_eu_{a.year}.csv"
    with open(out, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["commodity", "capri_code", "elasticity", "member_states"])
        w.writerows(rows)
    print(f"p_elasSupp of {a.year}: {len(recs)} records; {out.relative_to(ROOT)}: {len(rows)} commodities "
          f"(of {len(comm)}) over {len(eu)} member states")

if __name__ == "__main__":
    main()
