"""CAPRI's low-protein feeding per CAPRI activity of the model animal (register DEP-53's second stage;
lownfeed_effects_members.csv, tools/build/build_lownfeed_effects.py)."""
from pathlib import Path

import pandas as pd
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
M = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation"   # the 2030 run's (K253)


def test_lownfeed_members_give_the_table():
    """The members' values, weighted by CAPRI's 2030 levels (the table's aggregation over the activities with the
    option, envind/low_n_feed.gms per MAACT), are the model animal's in lownfeed_effects.csv; every row of the table
    has its members; each member is one of the model animal's CAPRI activities."""
    t = pd.read_csv(M / "lownfeed_effects_2030.csv", float_precision="round_trip").set_index(["region", "animal", "option"])
    m = pd.read_csv(M / "lownfeed_effects_members_2030.csv", float_precision="round_trip")
    acts = {"DCOW": {"DCOL", "DCOH"}, "BULF": {"BULL", "BULH"}, "HFRS": {"HEIL", "HEIH", "HEIR"},
            "CALV": {"CAMF", "CAFF", "CAMR", "CAFR"}, "SCOW": {"SCOW"}, "PIGF": {"PIGF"}, "SOWS": {"SOWS"},
            "POUF": {"POUF"}, "HENS": {"HENS"}, "SHGM": {"SHGM"}, "SHGF": {"SHGF"}}
    assert all(r.member in acts[r.animal] for r in m.itertuples())
    cols = ["elig_share", "d_crpr_rel", "d_mann_rel", "cost_per_unit"]
    g = m.groupby(["region", "animal", "option"])
    agg = g.apply(lambda x: pd.Series({c: (x.levl_capri * x[c]).sum() / x.levl_capri.sum() for c in cols}),
                  include_groups=False)
    assert set(agg.index) == set(t.index)
    for c in cols:
        d = (agg[c] - t.loc[agg.index, c]).abs() / t.loc[agg.index, c].abs().clip(lower=1.0)
        assert float(d.max()) < 1e-12, (c, d.idxmax())
    assert (m.elig_share > 0).all() and (m.elig_share <= 1).all() and (m.herd_per_levl > 0).all()
    assert (m.d_crpr_rel <= 0).all() and (m.d_mann_rel <= m.d_crpr_rel + 1e-15).all()
