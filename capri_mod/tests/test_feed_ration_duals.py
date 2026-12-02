"""The energy and protein values that calibrate the feed rations' PMP constants (KNOWN_ISSUES K243; capri_mod/feed/
ration.py Ration, supply.feed_ration_duals): CAPRI's calibration rule, every feed coefficient fixed at the base ration
but the first two marketable feeds (supply/prep_cal.gms l. 195-243; capri_mod/supply/equations/prep_cal.py p_ordFeed),
whose prices then set the requirements' duals (REQSE_M); at the model's 2030 prices it gives CAPRI's own 2030 duals
(its reference run's D_ENNE and D_CRPR per unit, capri_data/validation/greendeal_2030/capri_ref_req_duals_2030.csv)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from capri_mod.data.definitions import capri_set
from capri_mod.supply.equations.prep_cal import p_ordFeed, REQSE_M

ROOT = Path(__file__).resolve().parents[2]
FEED, FODDI = capri_set("FEED"), capri_set("FODDI")


def test_the_calibration_frees_the_first_two_marketable_feeds():
    """prep_cal.gms l. 207-230: the marketable feeds in FEED's order (FCER, FPRO, FENE, FMIL, FOTH), the first two; with
    fewer, fodder in FODDI's order up to two."""
    assert p_ordFeed(["FGRA", "FMAI", "FSTR", "FCER", "FPRO", "FENE", "FOTH"], FEED, FODDI) == ["FCER", "FPRO"]
    assert p_ordFeed(["FOTH", "FENE", "FPRO"], FEED, FODDI) == ["FPRO", "FENE"]          # FEED's order, not the list's
    assert p_ordFeed(["FSTR", "FMAI", "FCER"], FEED, FODDI) == ["FCER", "FMAI"]          # one marketable: a fodder
    assert p_ordFeed(["FSTR", "FGRA"], FEED, FODDI) == ["FGRA", "FSTR"]                  # fodder only
    assert p_ordFeed(["FCOM"], FEED, FODDI) == ["FCOM"]


def test_the_duals_price_the_free_feeds_at_cost():
    """price_f = sum_q REQSE_.M_q content_q,f for the free feeds: two feeds and two requirements, exact; one requirement,
    least squares."""
    lam = REQSE_M({"FCER": 0.12, "FPRO": 0.22}, {"E": {"FCER": 7.6, "FPRO": 6.5}, "P": {"FCER": 0.11, "FPRO": 0.39}})
    for f, e, p, c in (("FCER", 7.6, 0.11, 0.12), ("FPRO", 6.5, 0.39, 0.22)):
        assert lam["E"] * e + lam["P"] * p == pytest.approx(c, rel=1e-14)
    one = REQSE_M({"FCER": 0.12, "FPRO": 0.22}, {"E": {"FCER": 7.6, "FPRO": 6.5}})
    assert set(one) == {"E"} and one["E"] == pytest.approx((7.6 * 0.12 + 6.5 * 0.22) / (7.6 ** 2 + 6.5 ** 2), rel=1e-14)
    assert REQSE_M({}, {"E": {}}) == {}


def _toy_rec():
    cont = {"FGRA": {"ENNE": 1.2, "CRPR": 0.03, "DRMA": 0.2}, "FCER": {"ENNE": 7.0, "CRPR": 0.1, "DRMA": 0.88},
            "FPRO": {"ENNE": 6.5, "CRPR": 0.4, "DRMA": 0.89}, "FENE": {"ENNE": 6.9, "CRPR": 0.08, "DRMA": 0.9}}
    x0 = {"FGRA": 3000.0, "FCER": 1500.0, "FPRO": 400.0, "FENE": 60.0}
    E = sum(cont[f]["ENNE"] * x for f, x in x0.items())
    P = sum(cont[f]["CRPR"] * x for f, x in x0.items())
    D = sum(cont[f]["DRMA"] * x for f, x in x0.items())
    return {"ration": x0, "content": cont, "price": {"FGRA": 0.03, "FCER": 0.2, "FPRO": 0.35, "FENE": 0.1},
            "req": {"ENNE": E, "CRPR": P, "DMIN": 0.98 * D, "DMAX": 1.05 * D},
            "capri_slope": {"FGRA": 1e-6, "FCER": 5e-5, "FPRO": 1e-4, "FENE": 2e-4}}


def test_the_ration_takes_capris_rule_and_its_base_stays_optimal():
    """supply.feed_ration_duals "capri": the duals price FCER and FPRO at cost, so their constants are -SLOP x0 (CAPRI's
    CNST from v_feedInpCoeff.M = 0 of a free feed, pmp_terms/define_const_pmp_param.gms l. 126-138); every flexible
    feed's first-order condition holds at the base (p + CNST + SLOP x0 = lam . content). "nnls" keeps the fit."""
    from capri_mod.feed.ration import Ration
    from capri_mod.settings import override
    rec = _toy_rec()
    r = Ration(rec, 0.2)
    assert r.lam_source == "capri" and r.lam_feeds == ("FCER", "FPRO")
    for f in ("FCER", "FPRO"):
        j = r.feeds.index(f)
        assert r.lam["E"] * r.e[j] + r.lam["P"] * r.cp[j] == pytest.approx(r.p0[j], rel=1e-13)
        assert r.cnst[j] == pytest.approx(-r.slope[j] * r.x0[j], rel=1e-12, abs=1e-15)
    fl = np.asarray(r.flex, bool)
    shadow = r.lam["E"] * r.e + r.lam["P"] * r.cp
    assert np.allclose((r.p0 + r.cnst + r.slope * r.x0)[fl], shadow[fl], rtol=1e-12, atol=1e-15)
    with override({"supply.feed_ration_duals": "nnls"}):
        rn = Ration(rec, 0.2)
    assert rn.lam_source == "nnls" and rn.lam_feeds == () and all(v >= 0 for v in rn.lam.values())


def test_the_rule_gives_capris_2030_duals_at_the_models_2030_prices():
    """The model's rations at its 2030 bulk prices (CAPRI's 2030 unit values, projection/prices.py
    ration_bulk_price_index): the rule's energy and protein values against CAPRI's 2030 requirement duals per unit in
    every region and model animal CAPRI has (2,723 of the 2,726 rations; 2 December 2026: within 4.2e-5, Norway's and the
    United Kingdom's negative ones included)."""
    from capri_mod.feed.ration import RationModel
    from capri_mod.projection.prices import ration_bulk_price_index
    traj = ROOT / "capri_data" / "baselines" / "capri_greendeal_ref" / "1730" / "trajectories"
    pr = pd.read_csv(traj / "capri_price_ratios_2030.csv", keep_default_na=False)
    rm = RationModel(str(ROOT / "capri_data"),
                     price_scale=ration_bulk_price_index({(r.ms, r.product): float(r.real_ratio) for r in pr.itertuples()}))
    v = pd.read_csv(ROOT / "capri_data" / "validation" / "greendeal_2030" / "capri_ref_req_duals_2030.csv",
                    keep_default_na=False)
    v = v[v.member == ""]
    assert len(v) == 2723 and (v.lam_enne < 0).any() and (v.lam_crpr < 0).any()
    worst = 0.0
    for t in v.itertuples(index=False):
        r = rm.rations[(t.region, t.animal)]
        assert r.lam_source == "capri" and r.lam_feeds == ("FCER", "FPRO"), (t.region, t.animal)
        worst = max(worst, abs(r.lam["E"] / t.lam_enne - 1.0), abs(r.lam["P"] / t.lam_crpr - 1.0))
    assert worst < 1e-4
