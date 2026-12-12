"""R1 of the base-year port (plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md, section 2): CAPREG's base-year priors of
the fertiliser distribution (capri_mod/pipeline/capreg/equations/ferttrm_bas.py, fert/ferttrm_bas.gms l. 70-230) from
the time series task's estimates of the years around 2017, against the priors CAPRI stored at "BAS" in the same files
(results/fert/priFertDist_<CC>1730defaulta on the raw set: the 2030 baseline's files carry the base year's records
unchanged, tools/build/build_fert_dist_priors.py).

For each member state: every record the port assigns at "BAS" against CAPRI's, and
CAPRI's records at "BAS" of the statistics the port assigns that the port has not; within 1e-9 relative is a match.

    python tools/check/check_capreg_fert_priors_2017.py [--countries DK,AT,...] [--out FILE.csv]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT)]
from raw_set import country_sources, symbol  # noqa: E402
from capri_mod.pipeline.capreg.equations import ferttrm_bas as F  # noqa: E402

BAS = 2017
TOL = 1e-9
#: (symbol, the statistics the port assigns, the stat's position, the year's)
SYMBOLS = (("p_priFertDist", ("priMode", "accuracy"), 1, 5),
           ("p_priNutAvailFact", ("priMode", "accuracy", "priMin", "priMax", "weight"), 1, 4),
           ("p_priMinRate", ("priMode", "accuracy", "sdev", "weight"), 1, 4),
           ("p_priorMTrade", ("priMode", "sdev"), 1, 3),
           ("p_manureExportsToThirdCountries", (), None, 2))


def _records(folder: str, name: str) -> dict:
    """{key tuple: value} of a symbol on the raw set (the dimension columns d1..dn, as the GDX holds them)."""
    try:
        t = symbol(folder, name)
    except (KeyError, FileNotFoundError):
        return {}
    dims = [c for c in t.columns if c.startswith("d")]
    return {tuple(str(x) for x in k): float(v) for k, v in zip(t[dims].itertuples(index=False, name=None), t["value"])}


def check_country(cc: str) -> pd.DataFrame:
    folder = f"results/fert/priFertDist_{cc}1730defaulta"
    ay = F.AYEARS(BAS)
    # CAPRI's RUNR (ferttrm_bas.gms l. 73-78): the member state, its NUTS 1 regions and its regional units: the regions
    # of the file but the EU's aggregate (EU000000; Turkey's file TU holds TUR00000 and the TR regions)
    runr = {k[0] for name, *_ in SYMBOLS for k in _records(folder, name) if not k[0].startswith("EU")}
    rows = []
    for name, stats, sp, yp in SYMBOLS:
        sym = _records(folder, name)
        if not sym:
            continue
        port = {"p_priFertDist": F.p_priFertDist_bas, "p_priNutAvailFact": F.p_priNutAvailFact_bas,
                "p_priMinRate": F.p_priMinRate_bas, "p_priorMTrade": F.p_priorMTrade_bas,
                "p_manureExportsToThirdCountries": F.p_manureExportsToThirdCountries_bas}[name](sym, ay, runr)
        # (p_priMinRate's copy to "Y", ferttrm_bas.p_priMinRate_y, is not checked: the files' "Y" records are the 2030
        # baseline's, written by CAPMOD after CAPREG)
        capri = {k: v for k, v in sym.items() if k[yp] == "BAS" and (sp is None or k[sp] in stats)}
        for k in sorted(set(port) | set(capri)):
            p, c = port.get(k), capri.get(k)
            if p is None or c is None:
                res = "port only" if c is None else "CAPRI only"
            else:
                res = "match" if abs(p - c) <= TOL * max(1.0, abs(c)) else "differs"
            rows.append((cc, name, "|".join(k), p, c, res))
    return pd.DataFrame(rows, columns=["ms", "symbol", "key", "port", "capri", "result"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--countries", default="")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    ccs = [c for c in a.countries.split(",") if c] or \
        [s_.split("priFertDist_")[1][:2] for s_ in country_sources("results/fert/priFertDist_<CC>1730defaulta")]
    d = pd.concat([check_country(cc) for cc in ccs], ignore_index=True)
    if a.out:
        d.to_csv(a.out, index=False)
    print(d.groupby(["symbol", "result"]).size().unstack(fill_value=0).to_string())
    bad = d[d.result != "match"]
    if len(bad):
        print("\nnot matching (first 20):\n" + bad.head(20).to_string(index=False))
    print(f"\n{len(ccs)} member states: {int((d.result == 'match').sum())} of {len(d)} records match")


if __name__ == "__main__":
    main()
