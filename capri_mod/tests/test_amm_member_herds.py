"""CAPRI's ammonia options and anaerobic digestion on each cattle activity's own herd (DEP-9's gap G2a;
supply.amm_member_herds): the sub-activities' herds and manure heads in the regional NLP
(regional_nlp/amm_members.py) and their weights in the record (amm_record.py _sub_weights)."""
from types import SimpleNamespace

import pytest

from capri_mod.supply.amm_record import _sub_weights
from capri_mod.supply.regional_nlp.amm_members import NLPAmmMembersBlock


def _nlp(h, s_lown=0.0):
    """A toy NLP with the dairy cow's two members: DCOL's herd variable h (base 30 of X0 = 100), its manure N per head
    0.8 of the animal's, the low-N feed's share s_lown with a manure effect d = -0.1; DCOH without a herd variable."""
    me = SimpleNamespace(_pv=lambda v: v, act_idx={"DCOW": 0}, _hx_mem={"DCOW|DCOL": h},
                         suppm={"s": [s_lown]},
                         _amm_mem={("DCOW", "R|DCOL"): {"u": "DCOW|DCOL", "rel": 0.8, "h0": 30.0, "X0": 100.0,
                                                         "lown": [(0, -0.1)], "fac": [(0, -0.1)]}})
    for name in ("_amm_herd", "_amm_heads", "amm_member_terms"):
        setattr(me, name, getattr(NLPAmmMembersBlock, name).__get__(me))
    return me


SUB_L = {"key": "R|DCOL", "w": 0.25, "mrel": 0.9, "stock": 1.0}
SUB_H = {"key": "R|DCOH", "w": 0.75, "mrel": 1.0333, "stock": 1.0}


def test_the_herd_is_the_members_scaled_to_capris_base():
    """GHG_Mit_Cost_'s v_actLevl(MAACT): w X0 h_m / h_m0, the form of before (w X) at the base herds, proportional to
    the member's herd; a sub-activity without a herd variable keeps w X."""
    y = [100.0]
    assert _nlp(30.0)._amm_herd("DCOW", SUB_L, y) == pytest.approx(0.25 * 100.0)
    assert _nlp(36.0)._amm_herd("DCOW", SUB_L, y) == pytest.approx(0.25 * 100.0 * 36.0 / 30.0)
    assert _nlp(36.0)._amm_herd("DCOW", SUB_H, [120.0]) == pytest.approx(0.75 * 120.0)


def test_the_manure_heads_follow_the_member_and_its_low_n_feed():
    """manExportOrAppl_'s MANN(MAACT) x v_actLevl(MAACT) x (1 + v_Miti(lowNFeed) othImpact): rel_m h_m (1 + d_m v_m),
    plus the animal's other option columns at the sub-activity's base weight where given (the GWP rows)."""
    me = _nlp(36.0, s_lown=0.5)
    assert me._amm_heads("DCOW", SUB_L, [100.0]) == pytest.approx(0.8 * 36.0 * (1.0 - 0.1 * 0.5))
    assert me._amm_heads("DCOW", SUB_L, [100.0], rest=2.0) == pytest.approx(0.8 * 36.0 * 0.95 + 0.25 * 0.9 * 2.0)
    x_g, x_d, x_m = me.amm_member_terms("DCOW", SUB_L)
    assert (x_g, x_d, x_m) == (pytest.approx(0.8 * 36.0), pytest.approx(0.8 * 36.0 * 0.95), pytest.approx(0.8 * 36.0 * 0.95))
    assert me.amm_member_terms("DCOW", SUB_H) is None
    assert me._amm_heads("DCOW", SUB_H, [100.0]) == pytest.approx(0.75 * 1.0333 * 100.0)


def test_the_outputs_at_the_solution():
    """amm_member_outputs: the herd w_s X0 h_m / h_m0 and the manure heads rel_m h_m (1 + d_m v_m) at the solution, as
    numbers (no new parameter symbols once the problem is built: the G2a gate's first run on 1 December 2026 stopped
    there with the low-N feed's share in the heads)."""
    import numpy as np
    me = _nlp(36.0, s_lown=0.5)

    def no_symbols(v):
        raise AssertionError("a parameter symbol after the build")
    me._pv = no_symbols
    me._value_at = lambda e_, x_: e_
    me.f_y = lambda x_: np.array([120.0])
    me._amm_spec = {"subs": {"DCOW": [SUB_L, SUB_H]}}
    me.amm_member_outputs = NLPAmmMembersBlock.amm_member_outputs.__get__(me)
    out = me.amm_member_outputs(None)
    assert set(out) == {("DCOW", "R|DCOL")}
    assert out[("DCOW", "R|DCOL")] == pytest.approx({"herd": 0.25 * 100.0 * 36.0 / 30.0,
                                                     "heads": 0.8 * 36.0 * (1.0 - 0.1 * 0.5), "X": 120.0})


def test_the_records_weights():
    """_sub_weights: the base share w and w x mrel, or on the member's herd at the solution herd / X and heads / X."""
    assert _sub_weights(SUB_L) == (0.25, pytest.approx(0.25 * 0.9))
    assert _sub_weights(SUB_L, {"herd": 30.0, "heads": 27.0, "X": 120.0}) == (pytest.approx(0.25),
                                                                             pytest.approx(0.225))
    assert _sub_weights(SUB_L, {"herd": 30.0, "heads": 27.0, "X": 0.0}) == (0.25, pytest.approx(0.225))
