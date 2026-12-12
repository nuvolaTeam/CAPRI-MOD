"""CAPRI's fertiliser timing on applied manure (FERTTIME, target N2OMAN; envind/ghgMiti.gms l. 126-141; the model's
supply/manure_timing.py): its data, its calibration terms, its place in the loss cascade and in the regional NLP beside
the inhibitor on manure."""
import numpy as np
import pandas as pd
import pytest
from pathlib import Path
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]


def test_the_side_effects_of_timing_on_manure_are_capris_weighting():
    """fert_side_effects.csv's FERTTIME_MAN (tools/build/build_fert_side_effects.py man_weighted, CAPRI's weighting of
    p_litRevFertTechs, ghgMiti.gms l. 557-565): NL410000's NH3APP and NO3MRUN are CAPRI's reference values
    (res_greendeal_refpol_endotech_all_ini_21730.gdx, p_ghgMiti othImpact: -0.646061 and 0.8; FERTTIME's NMAN is 0, so
    its othImpact is the weighted literature effect), and its N2OAPP CAPRI's -0.112583 since the weights are CAPRI's
    base year's (KNOWN_ISSUES K261, 5 December 2026: within 0.002 with the 2030 run's weights before)."""
    t = pd.read_csv(DATA_DIR / "2017" / "abatement" / "fert_side_effects.csv", float_precision="round_trip")
    v = t[(t.region == "NL410000") & (t.technology == "FERTTIME_MAN")].set_index("item")["value"]
    assert v["NH3APP"] == pytest.approx(-0.646061, abs=1e-6)
    assert v["NO3MRUN"] == pytest.approx(0.8, abs=1e-12)
    assert v["N2OAPP"] == pytest.approx(-0.112583, abs=1e-6)
    # every region of the file with the inhibitor on manure has timing's entries too
    ni = set(t[t.technology == "NITR_INH_MAN"].region)
    ft = set(t[t.technology == "FERTTIME_MAN"].region)
    assert ni == ft and len(ft) > 200


def test_timing_keeps_capris_subsidies_at_any_max_share():
    """CAPRI's relSubs (ghgMiti.gms l. 885-916): 0.8 / 0 where MaxShare < 1 needs the option's NMAN on N2OMAN; timing's
    is 0, so 1.2 / 0.2; its beta is costParLin (relSubs0 - 1) (l. 1061-1071 with NMAN 0), CAPRI's reference: NL41
    pmpParLin -20.435 = 25.544 x (0.2 - 1) in 2030 money."""
    from capri_mod.supply.equations.ghgmiti import p_ghgMiti_relSubs, pmpParlin_fertTechNoSD, p_ghgMiti_pmpParsqr
    assert p_ghgMiti_relSubs(0.89, False, 1.2, 0.2, 0.8, has_effect=False) == (1.2, 0.2)
    assert p_ghgMiti_relSubs(0.89, False, 1.2, 0.2, 0.8) == (0.8, 0.0)
    k1 = 25.54432245082235                                          # CAPRI's NL41 costParLin (20 x 1.019^13)
    sqr = p_ghgMiti_pmpParsqr(k1, 1.2, 0.2, 0.8926936755757825, 0.0)
    assert sqr == pytest.approx(28.614880053167624, rel=1e-12)      # CAPRI's NL41 pmpParSqr
    assert pmpParlin_fertTechNoSD(k1, 0.2, sqr, 0.0, 0.0, 1933.0) == pytest.approx(-20.43545796065788, rel=1e-12)


def test_the_manure_options_cost_on_their_joint_base():
    """GHG_Mit_Cost_ on the targFertMan base for the region's options together (l. 5070-5075): (ManureNPK / 1000) x
    (1 + sum NMAN s) x sum (c1 s + 0.5 c2 s^2); one option as GHG_Mit_Cost_targFertMan."""
    from capri_mod.supply.equations.supply_model.mitigation import (GHG_Mit_Cost_targFertMan,
                                                                     GHG_Mit_Cost_targFertMan_opts)
    assert GHG_Mit_Cost_targFertMan_opts(2500.0, [0.4], [12.0], [30.0], [0.11]) == pytest.approx(
        GHG_Mit_Cost_targFertMan(2500.0, 0.4, 12.0, 30.0, 0.11), rel=1e-12)
    v = GHG_Mit_Cost_targFertMan_opts(2500.0, [0.1, 0.8], [12.0, 4.0], [30.0, 22.4], [0.0892, 0.0])
    assert v == pytest.approx(2.5 * (1 + 0.0892 * 0.1) * (12 * 0.1 + 15 * 0.01 + 4 * 0.8 + 11.2 * 0.64), rel=1e-12)


def test_timing_raises_nl41s_manure_losses_through_application_nh3():
    """The loss cascade with timing on manure (RUNSURFN_'s and APPLN_'s terms, ammonia_techs.cascade's fert): in NL41
    (runoff from the surface 0.018 of the manure left) application NH3 rises by more than the runoff falls, so the
    total loss GasRunTot rises and the manure keeps less N (manExportOrAppl_); the runoff falls by 80%."""
    from capri_mod.supply import n_cascade as _nc
    from capri_mod.supply.equations.supply_model import n_flow as _nf
    F, G, E = _nc.load()
    f = F[("NL410000", "DCOL")]
    rs = float(G["NL410000"]["run_surf"])
    oi = {"NH3": -0.646061, "NOX": -0.10694, "N2O": -0.112583}
    L0 = _nf.losses(f, rs, {}, E.get(("NL410000", "DCOL"), {}))
    L1 = _nf.losses(f, rs, {}, E.get(("NL410000", "DCOL"), {}), m_runsurf=(1 - 0.8, 1.0), m_appl_run=1 - 0.8,
                    fert_appl=oi)
    assert L1[("N", "GasRunTot")] > L0[("N", "GasRunTot")] + 0.05
    assert L1[("NH3", "Appl")] > L0[("NH3", "Appl")] * 1.5
    assert L1[("N", "RunSurf")] == pytest.approx(0.2 * L0[("N", "RunSurf")], rel=1e-9)


def test_the_nlp_block_holds_both_manure_options():
    """The regional NLP's options on applied manure (regional_nlp/abatement.py): one column each beside the other, the
    inhibitor's first (its former place); TotMit_(N2OMAN) over the two (<= 1); each bounded by its MaxShare; their
    cost waits for the fertilisation block's manure N pool, both on its base; the cascade's terms sum_o s_o othImpact_o."""
    import casadi as ca
    from capri_mod.supply.capri_regional_nlp import CapriRegionalNLP
    nlp = CapriRegionalNLP.__new__(CapriRegionalNLP)
    nlp._pv = lambda v: ca.DM(float(v)) if np.ndim(v) == 0 else ca.DM(np.asarray(v, float))
    nlp.xb = np.array([50.0])
    X0 = ca.SX.sym("x", 1)
    mni = {"w": [(0, 80.0)], "nman": 0.0892, "smax": 0.89, "S0": 17.2, "slope": 160.0, "vtax": 0.0,
           "oi": {"N2O": 0.218, "NH3": -0.37, "NOX": 0.22, "mrun": 0.38, "mlea": 0.27}}
    mto = {"w": [(0, 80.0)], "nman": 0.0, "smax": 0.89, "S0": 4.0, "slope": 22.4, "vtax": 0.0, "beta_capri": 0.0,
           "oi": {"N2O": -0.113, "NH3": -0.646, "NOX": -0.107, "mrun": 0.8, "mlea": 0.666}}
    g, lbg, ubg, lbx, ubx = [], [], [], [], []
    X, obj = nlp._abatement_block({"mni": mni, "mto": mto, "npk": {"nutrients": {"N": {}}}}, X0, X0, 0, g, lbg, ubg,
                                  lbx, ubx)
    assert int(X.shape[0]) == 3 and ubx[-2:] == [0.89, 0.89]
    assert nlp.abat["mni"]["off"] == 1 and nlp.abat["mto"]["off"] == 2
    assert len(nlp._mni_cost_pending) == 2 and ubg[-1] == 1.0
    tot = ca.Function("t", [X], [g[-1]])
    assert float(tot([50.0, 0.3, 0.5])) == pytest.approx(0.8)
    mrun, appl = nlp._man_fert
    f = ca.Function("f", [X], [mrun, appl["NH3"]])
    a, b = f([50.0, 0.3, 0.5])
    assert float(a) == pytest.approx(0.3 * 0.38 + 0.5 * 0.8) and float(b) == pytest.approx(0.3 * -0.37 + 0.5 * -0.646)
    # NUTNED_'s factor: the inhibitor's NMAN alone (timing's is 0)
    assert float(ca.Function("m", [X], [nlp.man_eff])([50.0, 0.3, 0.5])) == pytest.approx(0.0892 * 0.3)


def test_options_stay_at_their_initial_share_without_ghg_abatement():
    """K276: outside CAPRI's %ghgAbatement% (its 2030 reference has no mitigation technologies, pol_input/greendeal/
    ref.gms; the Green Deal scenarios turn them on, refpol_endotech_all_sup.gms l. 36) the options on applied manure, the
    fertiliser options and the legume share are held at their initial share, 0 (supply.fert_options_without_ghg_
    abatement "initial"); with the scenario's %ghgAbatement%, or with "free", they are choices up to their MaxShare."""
    import casadi as ca
    from types import SimpleNamespace
    from capri_mod import settings as _S
    from capri_mod.supply.abatement import AbatementBlock
    from capri_mod.supply.capri_regional_nlp import CapriRegionalNLP

    class _Block(AbatementBlock):
        def __init__(self, abat):
            self.ev = SimpleNamespace(ghg_abatement=abat)

    assert _Block(False)._options_at_ini() == ("fert", "mni", "mto", "legsh")
    assert _Block(True)._options_at_ini() == ()
    with _S.override({"supply.fert_options_without_ghg_abatement": "free"}):
        assert _Block(False)._options_at_ini() == ()
    mto = {"w": [(0, 80.0)], "nman": 0.0, "smax": 0.89, "S0": 4.0, "slope": 22.4, "vtax": 0.0, "beta_capri": 0.0,
           "oi": {"N2O": -0.113, "NH3": -0.646, "NOX": -0.107, "mrun": 0.8, "mlea": 0.666}}
    ls = {"col": 0, "mix": None, "m1": 1.0, "oi": 0.11, "need_share": 0.062, "fix": 103.0, "ydiff": 0.4,
          "c1": 1.34, "c2": 20.1, "subs0": 1.34, "x0": 50.0}
    for held, ub in ((("mto", "legsh"), [0.0, 0.0]), ((), [0.89, 1.0])):
        nlp = CapriRegionalNLP.__new__(CapriRegionalNLP)
        nlp._pv = lambda v: ca.DM(float(v)) if np.ndim(v) == 0 else ca.DM(np.asarray(v, float))
        nlp.xb = np.array([50.0])
        X0 = ca.SX.sym("x", 1)
        g, lbg, ubg, lbx, ubx = [], [], [], [], []
        nlp._abatement_block({"mto": mto, "legsh": ls, "npk": {"nutrients": {"N": {}}}, "options_at_ini": held},
                             X0, X0, 0, g, lbg, ubg, lbx, ubx)
        assert lbx == [0.0, 0.0] and ubx == ub
