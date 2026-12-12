"""CAPRI's LULUCF rows of the supply model (capri_mod/supply/equations/supply_model/lulucf.py, evaluated by
capri_mod/environmental/lulucf.py unit_accounts) at CAPRI's own 2030 reference: the transitions, land types and classes
of res_2_1730greendeal_refdefaulta (environment/luc_2030.csv), summed over each member state's units, against the
member state's reported GROF items of the same run (validation/greendeal_2030/capri_gd_effect.csv, ref column).

CAPRI reports its LULUCF items from the report call of calc_lulucf_carbon.gms (reports/sol_simy.gms l. 1684-1720), not
from the supply model's rows; for these items the two agree. Its reported CO2SOI and GLUC include CO2SEQ (the
mitigation options' extra sequestration, not yet ported: CAPRI's value is added here). CO2BIO's row (bioMassPerHa_)
weights cropland's and grassland's biomass with other climate shares than the report (p_sharClimLuJRC against
p_sharClim): within 1% (Portugal 0.94%, the largest; 9 member states exact)."""
import csv
from collections import defaultdict
from pathlib import Path

import pandas as pd
import pytest
from capri_mod.paths import data_dir_of

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def by_ms():
    from capri_mod.data.definitions import capri_set
    from capri_mod.environmental.lulucf import r_ragg_member_states, read_inputs, supply_call, unit_accounts
    t = pd.read_csv(data_dir_of(ROOT) / "baselines/capri_greendeal_ref/1730/environment/luc_2030.csv")
    with open(data_dir_of(ROOT) / "codes/regional_units.csv", newline="") as fh:
        units = [r["region"] for r in csv.DictReader(fh)]
    D = {u: dict(zip(g.item, g.value)) for u, g in t.groupby("capri_region")}
    units = [u for u in units if u in D]
    rr = r_ragg_member_states(units)
    lucpos, luClass = set(capri_set("LUCpos")), capri_set("luClass")
    dt, db, ms = {}, {}, defaultdict(float)
    for u in units:
        d = D[u]
        dt.update({(u, "ARAC"): d["ARAC"], (u, "FRUN"): d["FRUN"], (u, "GRAS"): d["GRAS"], (u, "GRSLND"): d["INIGRS"]})
        db[(u, "GRSLND")] = d["INIGRS"]
        for c in luClass:
            ms[(rr[u][0], c)] += d.get(c, 0.0)
    coef = supply_call(units, data_t=dt, data_bas=db, data_MSact=ms, inputs=read_inputs())
    out = defaultdict(lambda: defaultdict(float))
    for u in units:
        d = D[u]
        a = unit_accounts(u, coef, {k: v for k, v in d.items() if k in lucpos},
                          {k: d[k] for k in ("ARAC", "FRUN", "GRAS", "CROP", "GRSLND")})
        for k, v in a["emissions"].items():
            out[rr[u][0]][k] += v
    ref = pd.read_csv(data_dir_of(ROOT) / "validation/greendeal_2030/capri_gd_effect.csv", keep_default_na=False)
    ref = ref[ref.item == "GROF"]
    capri = {(r.region, r.activity): float(r.ref) for r in ref.itertuples() if r.ref != ""}
    return out, capri


def _rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-9)


@pytest.mark.parametrize("item", ["CO2HIS", "CH4HIS", "CO2BUR", "CH4BUR", "N2OBUR", "N2OSOI"])
def test_rows_equal_capris_reported_items(by_ms, item):
    out, capri = by_ms
    n = 0
    for ms, e in out.items():
        if (ms, "CO2BIO") in capri:
            assert _rel(e[item], capri.get((ms, item), 0.0)) < 1e-12, (ms, item, e[item], capri.get((ms, item)))
            n += 1
    assert n == 26                          # the EU27 member states, Belgium and Luxembourg one (BL)


def test_soil_carbon_with_capris_co2seq(by_ms):
    out, capri = by_ms
    for ms, e in out.items():
        if (ms, "CO2SOI") in capri:
            seq = capri.get((ms, "CO2SEQ"), 0.0)
            assert _rel(e["CO2SOI"] + seq, capri[(ms, "CO2SOI")]) < 1e-12
            assert _rel(e["GLUC"] + seq - e["CO2BIO"], capri[(ms, "GLUC")] - capri[(ms, "CO2BIO")]) < 1e-12


def test_biomass_row_within_one_percent_of_the_report(by_ms):
    out, capri = by_ms
    rel = {ms: _rel(e["CO2BIO"], capri[(ms, "CO2BIO")]) for ms, e in out.items() if (ms, "CO2BIO") in capri}
    assert len(rel) == 26 and max(rel.values()) < 1e-2
    assert sum(1 for v in rel.values() if v < 1e-12) == 9           # one climate zone, or the same shares
    assert rel["DK000000"] < 1e-12 and rel["PT000000"] > 1e-3
