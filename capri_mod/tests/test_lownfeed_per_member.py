"""CAPRI's low-protein feeding per CAPRI cattle activity (supply.lownfeed_per_member; DEP-9's gap G2, register DEP-53's
second stage): the members' manure N per head from the regional problem's manure row (supply/supplement_members.py
member_manure_rel), the spec's tie weights and costs (supp_members_spec), and the tie in the NLP
(regional_nlp/supplement_members.py genet_heads_members)."""
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from capri_mod.settings import override
from capri_mod.supply.supplement_members import member_manure_rel, supp_members_spec


def _bulls():
    """A toy problem with BULF (column 0) and its split column z (1): the members' herds BULL = 0.3 X + z, BULH =
    0.7 X - z; manure N per head BULL 0.8 and BULH 1.0857... of the animal's (sum s rel = 1), the N row A[0] = MANN_a k
    on X and MANN_a k (rel_BULL - rel_BULH) on z."""
    s = {"BULL": 0.3, "BULH": 0.7}
    rel = {"BULL": 0.8, "BULH": (1.0 - 0.3 * 0.8) / 0.7}
    k = 55.0
    A = np.array([[k, k * (rel["BULL"] - rel["BULH"])], [1.0, 0.0]])
    mrs = {"BULF": [("BULH", None, [(0, s["BULH"]), (1, -1.0)]), ("BULL", None, [(0, s["BULL"]), (1, 1.0)])]}
    return A, ["N_balance", "other"], ["BULF", "z"], mrs, rel


def test_the_members_manure_from_the_manure_row():
    """rel_m solves sum_m rel_m p_mc = A[row, c] / A[row, X] over the animal's columns: the members' manure per head
    over the animal's, sum_m s_m rel_m = 1."""
    A, labels, acts, mrs, rel = _bulls()
    out = member_manure_rel(A, labels, acts, mrs)
    assert out["BULF"]["BULL"] == pytest.approx(rel["BULL"], rel=1e-14)
    assert out["BULF"]["BULH"] == pytest.approx(rel["BULH"], rel=1e-14)
    assert 0.3 * out["BULF"]["BULL"] + 0.7 * out["BULF"]["BULH"] == pytest.approx(1.0, rel=1e-14)


def _row(**kw):
    base = dict(elig_share=0.43, d_ener_rel=0.0, d_crpr_rel=-0.0116, d_mann_rel=-0.0139, cost_eur_head=4.47,
                relsubs0=0.2, relsubs1=0.8, gamma_floor=0.05, dsav=1.1, ch4ent_rel=np.nan, shr_of_dm=np.nan,
                dm_intake=np.nan)
    base.update(kw)
    return pd.Series(base)


def test_the_tie_carries_the_members_manure_effect_and_their_own_feed_cost():
    """w_m = d_m rel_m / d_a, so that the animal's column at d_a MANN_a per unit carries sum_m d_m MANN_m s_m h_m
    (manExportOrAppl_ per MAACT); the cost per head adopting is the member's own ration cost x CAPRI's factor (the
    table's the animal's ration cost x the factor); a member outside the table (BULL here) has no share."""
    _A, _l, _a, mrs, rel = _bulls()
    ration = lambda cost: SimpleNamespace(x0=np.array([1.0]), p0=np.array([cost]))        # noqa: E731
    mrs = {"BULF": [(m, ration(c), p) for (m, _r, p), c in zip(mrs["BULF"], (500.0, 400.0))]}   # BULH 500, BULL 400
    rats = {"BULF": ration(470.0)}
    tab = {("BULF", "lowNFeed"): {"BULH": _row()}}
    animal = {("BULF", "lowNFeed"): pd.Series({"d_mann_rel": -0.0139 * 0.7 * rel["BULH"] / 0.7})}
    with override({"supply.lownfeed_per_member": True, "supply.supplements_per_member": False}):
        sp = supp_members_spec(tab, {("BULF", "lowNFeed"): 5}, mrs, animal_tab=animal,
                               mann_rel={"BULF": rel}, rations=rats)
    ent = sp["BULF"][0]
    assert ent["option"] == "lowNFeed" and ent["col"] == 5 and set(ent["members"]) == {"BULH"}
    e = ent["members"]["BULH"]
    d_a = float(animal[("BULF", "lowNFeed")]["d_mann_rel"])
    assert e["w"] == pytest.approx(-0.0139 * rel["BULH"] / d_a, rel=1e-14)
    assert e["c"] == pytest.approx(4.47 * 500.0 / 470.0, rel=1e-14)
    assert e["ch4"] == 0.0 and e["d"]["P"] == pytest.approx(-0.0116) and e["mrel"] == pytest.approx(rel["BULH"])
    with override({"supply.lownfeed_per_member": False, "supply.supplements_per_member": False}):
        assert supp_members_spec(tab, {("BULF", "lowNFeed"): 5}, mrs, animal_tab=animal,
                                 mann_rel={"BULF": rel}, rations=rats) is None


def test_the_tie_with_weights():
    """genet_heads_members: (z - sum_m w_m v_m h_m) / X0, w_m = 1 by default (the heads adopting)."""
    from capri_mod.supply.regional_nlp.supplement_members import genet_heads_members
    assert genet_heads_members(3.0, [0.5, 0.25], [4.0, 4.0], 0.5) == pytest.approx((3.0 - 3.0) * 0.5)
    assert genet_heads_members(3.0, [0.5, 0.25], [4.0, 4.0], 0.5, [2.0, 0.0]) == pytest.approx((3.0 - 4.0) * 0.5)
