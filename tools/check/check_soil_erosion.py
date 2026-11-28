"""Gate of CAPRI's soil erosion port (capri_mod/environmental/equations/soil_erosion.py; reports/soil_erosion.gms): at
a CAPRI result's solution (dataOut of res_2_1730greendeal_refdefaulta.gdx, CAPRI's 2030 reference, or with --options
a Green Deal result) the port's soil loss of every EU regional unit from that solution's crop levels (CAPRI's MCACT)
and catch crops (CATC), with the model's erosion factors (tools/build/build_soil_erosion_factors.py), against CAPRI's
reported: SLOS per crop (kg per ha), UAAR SLOS, GROF SLOS and EROSOI SLOS (1000 t), EROSOI CARB (1000 t C). A check
of the port against CAPRI's result, not an input.

--options: CAPRI's %ghgTechTill% at 1 (the Green Deal group): the tillage options' erosion effect at the result's
shares (dataOut CONSTILL, NOTILL of a tillage crop, as tools/check/check_calc_cbalance.py reads them).

    python tools/check/check_soil_erosion.py [--gdx res_2_1730greendeal_refdefaulta.gdx] [--tol 1e-9] [--options]
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]


def main() -> int:
    from paths import EXPORTS
    from check_calc_cbalance import dataout
    from capri_mod.data.definitions import capri_pairs, capri_set
    from capri_mod.environmental.carbon_balance import CarbonData
    from capri_mod.environmental.carbon_report import CarbonRunData
    from capri_mod.environmental.equations import soil_erosion as E
    ap = argparse.ArgumentParser()
    ap.add_argument("--gdx", default=str(EXPORTS / "res_2_1730greendeal_refdefaulta.gdx"))
    ap.add_argument("--tol", type=float, default=1e-9)
    ap.add_argument("--options", action="store_true")
    ap.add_argument("--show", type=int, default=0)
    a = ap.parse_args()
    R = CarbonRunData.get()
    D = CarbonData.load()
    out = dataout(Path(a.gdx))
    ms_of = {ru.upper(): ms.upper() for ms, ru in capri_pairs("MS_RU")}
    eu = {r.upper() for r in capri_set("SRNUTS2")}
    units = sorted(r for r in out if r in eu and r in ms_of)
    worst = defaultdict(lambda: (0.0, None))
    bad_rows = []
    n = 0
    for u in units:
        d = out[u]
        lv = {c: v for (c, it), v in d.items() if it == "LEVL" and c in D.MCACT and v > 0}
        till = None
        if a.options:
            till = {}
            for o in ("CONSTILL", "NOTILL"):
                v = [d[(c, o)] for c in D.tillset if (c, o) in d]
                till[o] = (R.till_co2ero.get((u, o), 0.0), v[0] if v else 0.0)
        er = E.soil_erosion(lv, d.get(("CATC", "LEVL"), 0.0), R.klsrp.get(u, {}), R.cc.get(ms_of[u], {}),
                            R.cm.get(u, {}), till)
        cmp = [("SLOS:" + c, er["SLOS"].get(c, 0.0), d.get((c, "SLOS"), 0.0)) for c in lv]
        cmp += [("UAAR_SLOS", er["UAAR_SLOS"], d.get(("UAAR", "SLOS"), 0.0)),
                ("GROF_SLOS", er["GROF_SLOS"], d.get(("GROF", "SLOS"), 0.0)),
                ("EROSOI_SLOS", er["EROSOI_SLOS"], d.get(("EROSOI", "SLOS"), 0.0)),
                ("EROSOI_CARB", er["EROSOI_CARB"], d.get(("EROSOI", "CARB"), 0.0))]
        for k, m, c in cmp:
            e = abs(m - c) / max(abs(c), 1.0)
            key = k.split(":")[0]
            if e > worst[key][0]:
                worst[key] = (e, (u, k, m, c))
            if e > a.tol:
                bad_rows.append((e, u, k, m, c))
            n += 1
    print(f"{len(units)} regional units, {n} values")
    bad = 0
    for k in sorted(worst):
        e, w = worst[k]
        flag = "OK " if e <= a.tol else "BAD"
        bad += e > a.tol
        print(f"{flag} {k:12s} max rel. diff {e:.2e}" + (f"  at {w[0]} {w[1]}: port {w[2]:.10g}, CAPRI {w[3]:.10g}"
                                                         if w else ""))
    for e, u, k, m, c in sorted(bad_rows, reverse=True)[:a.show]:
        print(f"    {u} {k}: port {m:.10g}, CAPRI {c:.10g} ({e:.2e})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
