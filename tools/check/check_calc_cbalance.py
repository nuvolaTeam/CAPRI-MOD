"""Gate of CAPRI's carbon balance port (capri_mod/environmental/carbon_balance.py, equations/calc_cbalance.py and
cropresidues.py): at a CAPRI result's solution (dataOut of res_2_1730greendeal_refdefaulta.gdx, CAPRI's 2030
reference) the port's items of every EU regional unit from that solution's levels, rations per head, young animals,
manure methane and N, the member state's feed use, the straw and the manure trade, against CAPRI's reported ones:
the animals' carbon per head (CARB), EXCRET, MTRADE, CH4MAN, CO2MAN, RUNANI, INPGRA, INPAPP, CRESID, LOSF STRA, CO2SEQ
per crop, GROF CO2SEQ and the remaining cropland's and grassland's CO2SOI. The data are the model's
(tools/build/build_carbon_balance.py). A check of the port against CAPRI's result, not an input.

The reference has %ghgAbatement% off: the options' terms are off (CAPRI's switches unset), as here. --options (a
Green Deal scenario's result, refpol_endotech_all_sup: %ghgTechWinterCov%, %ghgTechTill%, %ghgTechLegSh% at 1): the
winter cover's term with CAPRI's initial share (wintercov_inishare_2030.csv) and the catch crops of the result; the
tillage options' and the legume share's with the result's shares (dataOut CONSTILL, NOTILL per tillage crop; LegSh
none reported: 0) and the initial shares of tillage_options.csv.

    python tools/check/check_calc_cbalance.py [--gdx res_2_1730greendeal_refdefaulta.gdx] [--tol 1e-9] [--region R]
        [--options]
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]

ITEMS = ("EXCRET", "MTRADE", "CH4MAN", "CO2MAN", "RUNANI", "INPGRA", "INPAPP", "CRESID")


def dataout(gdx: Path, year: str = "2030") -> dict:
    """dataOut(region, "", cols, rows, year) as {region: {(cols, rows): value}} (labels upper case)."""
    from _gdx import read_symbol
    out = defaultdict(dict)
    for r in read_symbol(gdx, "dataOut"):
        if r[1] == "" and r[4] == year:
            out[r[0].upper()][(r[2].upper(), r[3].upper())] = float(r[5])
    return out


def options_of(D, u: str, d: dict, ini: dict, till0: dict) -> dict:
    """The options' items of a Green Deal result's unit (module docstring)."""
    sh = {}
    for o in ("CONSTILL", "NOTILL"):
        v = [d[(c, o)] for c in D.tillset if (c, o) in d]
        sh[o] = v[0] if v else 0.0
    return {"wintercov": {"IniShare": ini.get(u, 0.0)},
            "till": {o: (sh[o], till0.get((u, o), 0.0)) for o in sh if (u, o) in till0}}


def items_of(D, d: dict, dms: dict) -> dict:
    """The year's items of a regional unit from CAPRI's reported solution d (its member state's dms)."""
    from capri_mod.data.definitions import capri_set
    acts = set(D.MCACT) | set(D.MAACT)
    iyani = [y.upper() for y in capri_set("IYANI")]
    L = {a: d[(a, "LEVL")] for a in acts if d.get((a, "LEVL"))}
    anim = [a for a in D.MAACT if a in L]
    return {"LEVL": L, "UAAR": d.get(("UAAR", "LEVL"), 0.0), "CATC": d.get(("CATC", "LEVL"), 0.0),
            "feed": {a: {f: d[(a, f)] for f in D.FEED if d.get((a, f))} for a in anim},
            "iyani": {a: {y: d[(a, y)] for y in iyani if d.get((a, y))} for a in anim},
            "CH4MAN": {a: d.get((a, "CH4MAN"), 0.0) for a in anim}, "MANN": {a: d.get((a, "MANN"), 0.0) for a in anim},
            "FEDM_MS": {r: v for (c, r), v in dms.items() if c == "FEDM"},
            "GROF_STRA": d.get(("GROF", "STRA"), 0.0), "FEDM_STRA": d.get(("FEDM", "STRA"), 0.0),
            "LOSF_STRA": d.get(("LOSF", "STRA"), 0.0), "MTRADE_NITF": d.get(("MTRADE", "NITF"), 0.0),
            "LEVL_luc": {k: d.get((k, "LEVL"), 0.0) for k in ("CRPCRP", "GRSGRS")}}


def main() -> int:
    from paths import EXPORTS
    from capri_mod.data.definitions import capri_pairs, capri_set
    from capri_mod.environmental.carbon_balance import CarbonData, region_balance
    ap = argparse.ArgumentParser()
    ap.add_argument("--gdx", default=str(EXPORTS / "res_2_1730greendeal_refdefaulta.gdx"))
    ap.add_argument("--tol", type=float, default=1e-9)
    ap.add_argument("--region")
    ap.add_argument("--options", action="store_true")
    a = ap.parse_args()
    D = CarbonData.load()
    from capri_mod.data.inputs import current
    ini = {r.region: float(r.ini_share) for r in current().csv("wintercov_inishare_2030.csv", "environment")
           .itertuples(index=False)}
    till0 = {(r.region, str(r.technology).upper()): float(r.ini_share)
             for r in current().csv("tillage_options_2030.csv", "abatement/mitigation").itertuples(index=False)}
    out = dataout(Path(a.gdx))
    ms_of = {ru.upper(): ms.upper() for ms, ru in capri_pairs("MS_RU")}
    eu = {r.upper() for r in capri_set("SRNUTS2")}
    units = sorted(r for r in out if r in eu and r in ms_of and (a.region is None or r == a.region))
    worst = defaultdict(lambda: (0.0, None))
    n = 0
    for u in units:
        d = out[u]
        x = items_of(D, d, out.get(ms_of[u], {}))
        if a.options:
            x.update(options_of(D, u, d, ini, till0))
        res = region_balance(D, u, ms_of[u], x)
        cmp = [("CARB:" + k, v, d.get((k, "CARB"), 0.0)) for k, v in res["CARB"].items()]
        cmp += [(k, res[k], d.get((k, "CARB"), 0.0)) for k in ITEMS]
        cmp += [("LOSF_STRA", res["LOSF_STRA"], d.get(("LOSF", "STRA"), 0.0))]
        cmp += [("CO2SEQ:" + c, v, d.get((c, "CO2SEQ"), 0.0)) for c, v in res["CO2SEQ"].items()]
        cmp += [("GROF_CO2SEQ", res["GROF_CO2SEQ"], d.get(("GROF", "CO2SEQ"), 0.0))]
        cmp += [("CO2SOI:" + k, v, d.get((k, "CO2SOI"), 0.0)) for k, v in res["CO2SOI"].items()]
        for k, m, c in cmp:
            e = abs(m - c) / max(abs(c), 1.0)
            key = k.split(":")[0]
            if e > worst[key][0]:
                worst[key] = (e, (u, k, m, c))
            n += 1
    print(f"{len(units)} regional units, {n} values")
    bad = 0
    for k in sorted(worst):
        e, w = worst[k]
        flag = "OK " if e <= a.tol else "BAD"
        bad += e > a.tol
        print(f"{flag} {k:12s} max rel. diff {e:.2e}" + (f"  at {w[0]} {w[1]}: port {w[2]:.10g}, CAPRI {w[3]:.10g}"
                                                         if w else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
