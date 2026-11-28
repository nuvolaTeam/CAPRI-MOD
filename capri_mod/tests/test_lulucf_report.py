"""CAPRI's report call of calc_lulucf_carbon.gms (capri_mod/environmental/lulucf.py report_call,
capri_mod/environmental/equations/calc_lulucf_carbon_report.py; reports/sol_simy.gms l. 1684-1700), at CAPRI's own 2030
reference: its transitions, land types and classes (environment/luc_2030.csv), summed over each member state's units,
against the member state's reported GROF items of the same run (validation/greendeal_2030/capri_gd_effect.csv, ref).
CAPRI's reported CO2SOI and GLUC include the remaining cropland's and grassland's CO2SEQ (reports/calc_cbalance.gms l.
773-776, not yet ported): CAPRI's CO2SEQ is added for them here. GCO2 is not compared: CAPRI's reported GCO2 also holds
the agricultural CO2 (agg_gases.gms)."""
import csv
from collections import defaultdict
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[2]
ITEMS = ("CO2BIO", "CO2BIOfrom", "CO2BIOto", "CO2SOI", "N2OSOI", "CO2BUR", "CH4BUR", "N2OBUR", "CO2HIS", "CH4HIS",
         "GLUC")


@pytest.fixture(scope="module")
def by_ms():
    from capri_mod.data.definitions import capri_set
    from capri_mod.environmental.lulucf import r_ragg_member_states, read_inputs, report_call
    t = pd.read_csv(ROOT / "capri_data/baselines/capri_greendeal_ref/1730/environment/luc_2030.csv")
    with open(ROOT / "capri_data/codes/regional_units.csv", newline="") as fh:
        units = [r["region"] for r in csv.DictReader(fh)]
    D = {u: dict(zip(g.item, g.value)) for u, g in t.groupby("capri_region")}
    units = [u for u in units if u in D]
    rr = r_ragg_member_states(units)
    lucpos = set(capri_set("LUCpos"))
    dt, dl, ms = {}, {}, defaultdict(float)
    for u in units:
        d = D[u]
        dt.update({(u, k): d[k] for k in ("ARAC", "FRUN", "GRAS", "CROP", "GRSLND", "FORE", "ARTIF", "WETLND", "RESLND")})
        dl[u] = {k: v for k, v in d.items() if k in lucpos}
        for c in capri_set("luClass"):
            ms[(rr[u][0], c)] += d.get(c, 0.0)
    rep = report_call(units, dt, dl, ms, inputs=read_inputs())
    out = defaultdict(lambda: defaultdict(float))
    for u, r in rep.items():
        for k, v in r["GROF"].items():
            out[rr[u][0]][k] += v
    ref = pd.read_csv(ROOT / "capri_data/validation/greendeal_2030/capri_gd_effect.csv", keep_default_na=False)
    ref = ref[ref.item == "GROF"]
    capri = {(r.region, r.activity): float(r.ref) for r in ref.itertuples() if r.ref != ""}
    return out, capri, rep, dl


@pytest.mark.parametrize("item", ITEMS)
def test_report_equals_capris_reported_items(by_ms, item):
    out, capri, _, _ = by_ms
    n = 0
    for ms, e in out.items():
        if (ms, "CO2BIO") not in capri:
            continue
        seq = capri.get((ms, "CO2SEQ"), 0.0) if item in ("CO2SOI", "GLUC") else 0.0
        c = capri.get((ms, item), 0.0)
        assert abs(e[item] + seq - c) <= 1e-12 * max(1.0, abs(c)), (ms, item, e[item] + seq, c)
        n += 1
    assert n == 26


def test_per_ha_and_totals_agree(by_ms):
    """DATA(rs, lucpos, gas) per ha x the transition's area / 1000 is its total (calc_lulucf_carbon.gms l. 721-723),
    the forest correction factors applied to both."""
    _, _, rep, dl = by_ms
    n = 0
    for u in ("DK000000", "FR240000", "PT180000"):
        r = rep[u]
        for (g, lp), v in r["perUnit"].items():
            assert r["total"][(g, lp)] == pytest.approx(v * dl[u][lp] / 1000, rel=1e-12, abs=1e-15)
            n += 1
    assert n > 100
