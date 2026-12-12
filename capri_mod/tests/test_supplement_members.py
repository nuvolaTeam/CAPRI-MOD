"""CAPRI's feed supplements per CAPRI activity of the model animal (register DEP-53; supplement_effects_members.csv,
tools/build/build_supplement_effects.py)."""
from pathlib import Path

import pandas as pd
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
M = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation"   # the 2030 run's (K253)


def test_supplement_members_give_the_table():
    """The members' per-head values, weighted by CAPRI's LEVL x MaxShare (envind/line_nitr.gms per MAACT, the table's
    aggregation), are the model animal's in supplement_effects.csv; every row of the table has its members; the
    activities are the model animal's (DCOW: DCOL, DCOH; BULF: BULL, BULH; HFRS: HEIL, HEIH, HEIR; CALV: CAMF, CAFF,
    CAMR, CAFR; SCOW)."""
    t = pd.read_csv(M / "supplement_effects_2030.csv", float_precision="round_trip").set_index(["region", "animal", "option"])
    m = pd.read_csv(M / "supplement_effects_members_2030.csv", float_precision="round_trip")
    acts = {"DCOW": {"DCOL", "DCOH"}, "BULF": {"BULL", "BULH"}, "HFRS": {"HEIL", "HEIH", "HEIR"},
            "CALV": {"CAMF", "CAFF", "CAMR", "CAFR"}, "SCOW": {"SCOW"}}
    assert all(r.member in acts[r.animal] for r in m.itertuples())
    m["w"] = m.levl_capri * m.elig_share
    cols = ["d_ener_rel", "d_crpr_rel", "d_drmn_rel", "d_drmx_rel", "cost_per_unit", "ch4ent_rel", "shr_of_dm"]
    g = m.groupby(["region", "animal", "option"])
    agg = g.apply(lambda x: pd.Series({c: (x.w * x[c]).sum() / x.w.sum() for c in cols}), include_groups=False)
    assert set(agg.index) == set(t.index)
    for c in cols:
        d = (agg[c] - t.loc[agg.index, c]).abs() / t.loc[agg.index, c].abs().clip(lower=1.0)
        assert float(d.max()) < 1e-12, (c, d.idxmax())
    assert (m.elig_share > 0).all() and (m.elig_share <= 1).all() and (m.herd_per_levl > 0).all()
