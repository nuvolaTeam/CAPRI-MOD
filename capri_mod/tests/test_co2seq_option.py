"""CAPRI's GWPCO2SEQ_ (supply/supply_model.gms l. 4029-4082; capri_mod/supply/equations/supply_model/lulucf.py) and its
use in the regional NLP under a carbon price on GLUC (capri_mod/supply/regional_nlp/co2seq.py): the terms by hand, the
same quantity as the carbon balance report's per-hectare terms (reports/calc_cbalance.gms l. 706-764) times their
areas, and numbers or CasADi columns alike."""
from __future__ import annotations

import pytest

from capri_mod.environmental.equations import calc_cbalance as CB
from capri_mod.supply.equations.supply_model.lulucf import GWPCO2SEQ_


def test_terms_by_hand():
    # (1) winter cover: -1.1 t/ha x (60 - 2000 x 0.02) = -22 kt
    assert GWPCO2SEQ_(winterCov=(-1.1, 60.0, 2000.0, 0.02)) == pytest.approx(-22.0)
    # (2) tillage: [(0.3 - 0.1) x -0.4 + (0.05 - 0.05) x -0.9] x 500 = -40
    assert GWPCO2SEQ_(till=([(0.3, 0.1, -0.4), (0.05, 0.05, -0.9)], 500.0)) == pytest.approx(-40.0)
    # (3) the legume share: - 2.0 x 30 x 0.25 = -15 (CAPRI's othImpact positive, subtracted)
    assert GWPCO2SEQ_(legSh=(2.0, 30.0, 0.25)) == pytest.approx(-15.0)
    # (4) landscape features, (5) buffer strips halved, (6) grazing, (7) biochar
    assert GWPCO2SEQ_(biod=([(0.03, 0.01, -5.0)], 800.0)) == pytest.approx(-80.0)
    assert GWPCO2SEQ_(buff=([(1.0, 0.5, -2.0), (0.6, 0.5, -2.0)], 800.0)) == pytest.approx(-(0.5 + 0.1) * 2.0 * 400.0)
    assert GWPCO2SEQ_(rotGraz=(0.2, 0.1, -0.5, 300.0)) == pytest.approx(-15.0)
    assert GWPCO2SEQ_(bioChar=(0.02, 0.0, -3.0, 800.0)) == pytest.approx(-48.0)
    assert GWPCO2SEQ_() == 0.0


def test_the_report_terms_times_their_areas():
    """The report spreads each option's term over the crops it names (kg CO2 per ha); times those crops' area (1000 ha)
    and over 1000 it is GWPCO2SEQ_'s term (kt)."""
    ng, grs, tillset = 800.0, 300.0, 500.0
    till = {"CONSTILL": (-0.4, 0.3, 0.1), "NOTILL": (-0.9, 0.08, 0.05)}
    assert CB.DATA_MCACT_CO2SEQ_Till(till) * tillset / 1000.0 == pytest.approx(
        GWPCO2SEQ_(till=([(s, s0, o) for o, s, s0 in till.values()], tillset)))
    biod = {"hedge": (-5.0, 0.03, 0.01), "smallWet": (0.0, 0.02, 0.01)}
    assert CB.DATA_MCACT_CO2SEQ_Biod(biod) * ng / 1000.0 == pytest.approx(
        GWPCO2SEQ_(biod=([(s, s0, o) for o, s, s0 in biod.values()], ng)))
    buff = {("Buffer1to5", "NO3SYN"): (-2.0, 1.0, 0.5), ("Buffer1to5", "NO3MAN"): (-2.0, 0.8, 0.5)}
    assert CB.DATA_MCACT_CO2SEQ_Buff(buff) * ng / 1000.0 == pytest.approx(
        GWPCO2SEQ_(buff=([(s, s0, o) for o, s, s0 in buff.values()], ng)))
    assert CB.DATA_GRSACT_CO2SEQ_Graz(-0.5, 0.2, 0.1) * grs / 1000.0 == pytest.approx(
        GWPCO2SEQ_(rotGraz=(0.2, 0.1, -0.5, grs)))
    assert CB.DATA_MCACT_CO2SEQ_BioChar(-3.0, 0.02, 0.0) * ng / 1000.0 == pytest.approx(
        GWPCO2SEQ_(bioChar=(0.02, 0.0, -3.0, ng)))
    # the winter cover's: per ha of the crops other than grassland, on the UAAR (the NLP's uaaEqu at the base point)
    assert CB.DATA_MCACT_CO2SEQ_WinterCov(-1.1, 60.0, 0.02, 2000.0, ng) * ng / 1000.0 == pytest.approx(
        GWPCO2SEQ_(winterCov=(-1.1, 60.0, 2000.0, 0.02)))


def test_columns_and_their_gradient():
    """With CasADi columns the term is the objective's: d CO2SEQ / d share = othImpact x area (CAPRI's term (4) on a
    feature's share), and a share held as a number (v_miti.l) gives no gradient."""
    ca = pytest.importorskip("casadi")
    w, b = ca.SX.sym("w"), ca.SX.sym("b")
    e = GWPCO2SEQ_(biod=([(w, 0.01, -5.0)], 800.0), buff=([(0.7, 0.5, -2.0)], 800.0))
    g = ca.Function("g", [w, b], [ca.gradient(e, w), ca.gradient(e, b)])
    dw, db = (float(v) for v in g(0.02, 0.6))
    assert dw == pytest.approx(-5.0 * 800.0) and db == 0.0
    e2 = GWPCO2SEQ_(buff=([(b, 0.5, -2.0)], 800.0))
    assert float(ca.Function("g2", [b], [ca.gradient(e2, b)])(0.6)) == pytest.approx(-2.0 * 800.0 / 2.0)


def test_the_biochar_table_is_cached_once_per_shape():
    """The nitrogen accounts' copy of biochar_option.csv indexed by region and the carbon report's, with the region
    column, are two cache entries: the carbon report read the indexed one when the accounts ran first and stopped
    (KeyError 'region'; the scenario's carbon balance missing with biochar on, 29 November 2026)."""
    from types import SimpleNamespace
    from capri_mod.data.inputs import current
    from capri_mod.environmental.carbon_report import _option_rows
    from capri_mod.environmental.nitrogen import NitrogenBlock
    r = "DK000000"
    NitrogenBlock.biochar_leaching(None, r, SimpleNamespace(graz_biochar_shares={"biochar": 0.1}))
    rows = _option_rows("biochar_option_{SIMY}.csv", r)
    assert rows and rows[0].region == r
    assert "region" in current().cached("biochar_option", lambda inp: None).columns
