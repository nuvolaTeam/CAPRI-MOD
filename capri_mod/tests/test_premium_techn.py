"""The rural development payments' technology factors in the premium cut (KNOWN_ISSUES K140): rd_logic.gms's factors,
prmcut.gms's p_technFactMod and per-technology premium, the premium response's technology levels."""

import pytest

from capri_mod.policy.equations import prmcut as PC
from capri_mod.policy.equations import rd_logic as RL


def test_rd_logic_technology_factors():
    # Natura 2000: T2 +1, T1 -1 on the agricultural land-cover groups' activities with a T2 variant; set-asides 0
    assert (RL.p_technFact_DPRD_N2K("T1", True, True, "SWHE"), RL.p_technFact_DPRD_N2K("T2", True, True, "SWHE")) == (-1.0, 1.0)
    assert RL.p_technFact_DPRD_N2K("T2", True, False, "SWHE") is None
    assert RL.p_technFact_DPRD_N2K("T2", True, True, "VSET") == 0.0
    # agri-environment: +-0.5; Sweden's extensification +-1/3
    assert (RL.p_technFact_psdpay_ae("T1", True, "BARL"), RL.p_technFact_psdpay_ae("T2", True, "BARL")) == (-0.5, 0.5)
    assert RL.p_technFact_psdpay_ae("T2", False, "BARL") is None
    assert RL.p_technFact_DPRD_SeExte("T2", True) == pytest.approx(1 / 3)
    assert RL.p_technFact_DPRD_SeExte("T1", True) == pytest.approx(-1 / 3)


def test_rd_techn_factors_by_region():
    """rd.rd_techn_factors: equal to CAPRI's sim_ini_21730 p_technFact on SE080000, SE040000, DE210000, FR630000 and
    AT330000 for the 30 activities with a technology mix (1,732 records, checked 3 December 2026); here the rules."""
    from capri_mod.policy import rd as R
    groups = {"PGANNC": ["SWHE", "BARL"], "PGGRAS": ["GRAE"], "PGPERM": ["APPL"], "PGSILA": ["MAIF"]}
    d = {"sets": {"tf8_lc": [("1", "PGANNC"), ("5", "PGGRAS"), ("3", "PGPERM")]}, "members": {"SE000000": ["SE080000"]},
         "ae_schemes": ["DPRD_AE1", "DPRD_SeExte"]}
    tf = R.rd_techn_factors(["SE080000", "DE210000"], groups, ["SWHE", "MAIF"], d)
    assert tf[("SE080000", "SWHE", "DPRD_SeExte")] == pytest.approx((-1 / 3, 1 / 3))
    assert tf[("DE210000", "SWHE", "DPRD_SeExte")] == (-0.5, 0.5)            # outside Sweden: an AE scheme
    assert tf[("DE210000", "SWHE", "DPRD_N2K")] == (-1.0, 1.0)
    assert ("DE210000", "MAIF", "DPRD_N2K") not in tf                        # PGSILA is not an agricultural land cover
    assert tf[("DE210000", "MAIF", "DPRD_AE1")] == (-0.5, 0.5)


def test_prmcut_technology_modulation_and_premium():
    # shares 0.6 / 0.4 of T1 / T2 with factors -0.5 / +0.5: -0.1; 1/2 each: 0
    assert PC.p_technFactMod((6.0, 4.0), 10.0, (-0.5, 0.5)) == pytest.approx(-0.1)
    assert PC.p_technFactMod((5.0, 5.0), 10.0, (-0.5, 0.5)) == pytest.approx(0.0)
    assert PC.p_technFactMod((5.0, 5.0), 0.0, (-0.5, 0.5)) == 0.0
    assert PC.p_technFactMod_agg((10.0, 30.0), (-0.1, 0.1)) == pytest.approx(0.05)
    # two schemes, 100 and 50 EUR, the second with +-1/3: T2's premium 50/3 above the average of 150
    assert PC.p_technFact_PRME((100.0, 50.0), (0.0, 1 / 3)) == pytest.approx(50 / 3 / 150)
    # the cut's value under the ceiling takes (1 + p_technFactMod)
    assert PC.p_premData_CEILACV([10.0], [200.0], [-0.1]) == pytest.approx(10.0 * 200.0 * 0.9 * 0.001)


def test_premium_response_technology_levels():
    """PremiumResponse._levl_T and _techn: the model crop's split x_T1 = X/2 + z on its CAPRI activity's level, and
    p_technFactMod from the last solution's technology levels over the call's level (prmcut.gms l. 92-104)."""
    from capri_mod.policy.premium_response import PremiumResponse
    pr = object.__new__(PremiumResponse)
    pr.mix_members = {"SWHE": ["SWHE"]}
    pr.techn_f = {("SE080000", "SWHE", "DPRD_SeExte"): (-1 / 3, 1 / 3)}
    lev = {("SE080000", "SWHE"): 30.0}
    lt = pr._levl_T(lev, {"SE080000": {"SWHE": 20.0}}, {"SE080000": {"SWHE": 4.0}})
    assert lt[("SE080000", "SWHE")] == pytest.approx((30.0 * 0.7, 30.0 * 0.3))
    t = pr._techn(lev, lt)
    assert t[("SE080000", "SWHE", "DPRD_SeExte")] == pytest.approx(0.7 * -1 / 3 + 0.3 * 1 / 3)
    assert t[("SE000000", "SWHE", "DPRD_SeExte")] == pytest.approx(t[("SE080000", "SWHE", "DPRD_SeExte")])
    assert pr._techn(lev, {}) == {}                                          # CAPRI's calibration shares: 0
    # the premium of T1 less T2: sum over the schemes of PRME x (factor T1 - factor T2) (prmcut.gms l. 303-316)
    pr.regions = {"SE080000"}
    scheme = {("SE080000", "SWHE", "DPRD_SeExte"): 30.0, ("SE080000", "SWHE", "DP_BPS"): 150.0,
              ("SE080000", "BARL", "DPRD_SeExte"): 30.0}
    assert pr._prme_T_diff(scheme) == {("SE080000", "SWHE"): pytest.approx(30.0 * (-2 / 3))}
    # the mix factor: that difference at the step over the baseline's, over the crop's premium factor
    pr.techn_f[("SE080000", "SWHE", "DPRD_N2K")] = (-1.0, 1.0)
    pr.scheme0 = {**scheme, ("SE080000", "SWHE", "DPRD_N2K"): 10.0}
    pr.share = {("SE080000", "SWHE"): {"SWHE": 1.0}}
    step = {**scheme, ("SE080000", "SWHE", "DPRD_SeExte"): 27.0, ("SE080000", "SWHE", "DPRD_N2K"): 10.0}
    g0, g1 = 30.0 * (-2 / 3) + 10.0 * -2, 27.0 * (-2 / 3) + 10.0 * -2
    assert pr._mix_change(step, {"SE080000": {"SWHE": 0.98}})["SE080000"]["SWHE"] == pytest.approx(g1 / g0 / 0.98)
    assert pr._mix_change(pr.scheme0, {}) == {}                              # the baseline: 1, not listed
    # a split a round-off outside [0, X] is held at the bound (CAPRI's levels are positive)
    lt = pr._levl_T(lev, {"SE080000": {"SWHE": 20.0}}, {"SE080000": {"SWHE": -10.000001}})
    assert lt[("SE080000", "SWHE")] == (0.0, 30.0)
