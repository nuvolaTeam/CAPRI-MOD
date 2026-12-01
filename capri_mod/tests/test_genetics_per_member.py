"""CAPRI's breeding for feed efficiency genet_eff per CAPRI cattle activity (supply.genetics_per_member; DEP-9's gap
G2, register DEP-53's second stage): the spec's cost, effects and tie weights (supply/supplement_members.py
supp_members_spec), the members' manure with two options tied to it (regional_nlp/amm_members.py) and the GWP rows'
part of the animal's other option columns (regional_nlp/gwp_rows.py N2OMAN_rows)."""
from collections import defaultdict
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from capri_mod.policy.endotech import scale_genetics
from capri_mod.settings import override
from capri_mod.supply.regional_nlp.amm_members import NLPAmmMembersBlock
from capri_mod.supply.supplement_members import supp_members_spec


def _ration(cost):
    return SimpleNamespace(x0=np.array([1.0]), p0=np.array([cost]))


def _unit_row(**kw):
    """A member row per unit of ghgTechFEff as genetics_effects_members.csv's (tools/build/build_genetics_effects.py)."""
    base = dict(tech_param="ghgTechFEff", elig_share=1.0, d_milk_rel=0.0, d_ener_rel=-1.0, d_crpr_rel=-0.5,
                d_drmn_rel=0.0, d_drmx_rel=0.0, d_mann_rel=-0.6, cost_floor=1.5, cost_per_unit=30.0, relsubs0=0.1,
                relsubs1=1.2, gamma_floor=0.2, max_share=0.002, dsav=-8.0)
    base.update(kw)
    return pd.Series(base, dtype=object)


def _spec(tab_unit, fc_m, fc_a=470.0):
    """The spec of BULF's genet_eff column (5) with the members' rations at their feed costs fc_m."""
    tab = scale_genetics({"R": tab_unit}, {"ghgTechFEff": 0.1, "fixGenetToIni": 1.0})["R"]
    tab = {("BULF", "genet_eff"): {m_: tab[("BULF", m_)] for m_ in ("BULL", "BULH") if ("BULF", m_) in tab}}
    mrs = {"BULF": [(m_, _ration(c_), [(0, 0.5)]) for m_, c_ in fc_m.items()]}
    rel = {"BULL": 0.9, "BULH": 1.1}
    animal = {("BULF", "genet_eff"): pd.Series({"d_mann_rel": -0.055})}
    with override({"supply.genetics_per_member": True, "supply.lownfeed_per_member": False,
                   "supply.supplements_per_member": False}):
        return supp_members_spec(tab, {("BULF", "genet_eff"): 5}, mrs, animal_tab=animal, mann_rel={"BULF": rel},
                                 rations={"BULF": _ration(fc_a)}), rel


def test_the_cost_is_capris_max_on_the_members_own_feed_cost():
    """breeding.gms l. 335-341: costParLin = max(2 per place, 0.05 x feed cost per place x ghgTechFEff), per model
    head max(cost_floor, cost_var x fc_m / fc_a); the floor binds for a cheap ration; MaxShare 0.002 (l. 65-77); the
    energy and protein requirements -0.1 and -0.05 (l. 306, 319-320); the tie's weight d_m rel_m / d_a."""
    unit = {("BULF", "BULL"): _unit_row(cost_per_unit=30.0, d_mann_rel=-0.6),
            ("BULF", "BULH"): _unit_row(cost_per_unit=30.0, d_mann_rel=-0.62)}
    sp, rel = _spec(unit, {"BULL": 200.0, "BULH": 940.0})
    ent = sp["BULF"][0]
    assert ent["option"] == "genet_eff" and ent["col"] == 5 and set(ent["members"]) == {"BULL", "BULH"}
    e_l, e_h = ent["members"]["BULL"], ent["members"]["BULH"]
    assert e_l["c"] == pytest.approx(max(1.5, 30.0 * 0.1 * 200.0 / 470.0), rel=1e-14)        # 1.5: the floor binds
    assert e_l["c"] == pytest.approx(1.5)
    assert e_h["c"] == pytest.approx(30.0 * 0.1 * 940.0 / 470.0, rel=1e-14)                   # 6.0
    assert e_h["m1"] == pytest.approx(0.002) and e_h["d"] == {"E": pytest.approx(-0.1), "P": pytest.approx(-0.05)}
    assert e_h["dm"] == pytest.approx(-0.062) and e_h["ch4"] == 0.0
    assert e_h["w"] == pytest.approx(-0.062 * rel["BULH"] / -0.055, rel=1e-14)
    # pmpParsqr per unit of the share: max(0.2 c, c (1.2 - 0.1) - dsav x 0.1) / MaxShare
    assert e_h["gamma"] == pytest.approx(max(0.2 * 6.0, 6.0 * 1.1 + 0.8) / 0.002, rel=1e-12)


def test_off_keeps_one_column_per_model_animal():
    unit = {("BULF", "BULL"): _unit_row(), ("BULF", "BULH"): _unit_row()}
    tab = scale_genetics({"R": unit}, {"ghgTechFEff": 0.1, "fixGenetToIni": 1.0})["R"]
    tab = {("BULF", "genet_eff"): {"BULL": tab[("BULF", "BULL")], "BULH": tab[("BULF", "BULH")]}}
    mrs = {"BULF": [("BULL", _ration(400.0), [(0, 0.5)]), ("BULH", _ration(500.0), [(0, 0.5)])]}
    with override({"supply.genetics_per_member": False, "supply.lownfeed_per_member": False,
                   "supply.supplements_per_member": False}):
        assert supp_members_spec(tab, {("BULF", "genet_eff"): 5}, mrs,
                                 animal_tab={("BULF", "genet_eff"): pd.Series({"d_mann_rel": -0.055})},
                                 mann_rel={"BULF": {"BULL": 0.9, "BULH": 1.1}},
                                 rations={"BULF": _ration(470.0)}) is None


def test_the_members_manure_with_the_low_n_feed_and_genet_eff():
    """manExportOrAppl_ per MAACT: MANN x (1 + v_lowNFeed p) (1 + v_genet_eff p), added (the cross term left out):
    rel h (1 + d_l v_l + d_g v_g); GWPN2OLEA_'s term d with the low-N feed alone."""
    me = SimpleNamespace(_pv=lambda v: v, act_idx={"BULF": 0}, _hx_mem={"BULF|BULH": 40.0},
                         suppm={"s": [0.3, 0.002]},
                         _amm_mem={("BULF", "R|BULH"): {"u": "BULF|BULH", "rel": 1.1, "h0": 35.0, "X0": 70.0,
                                                         "lown": [(0, -0.02)], "fac": [(0, -0.02), (1, -0.062)]}})
    for name in ("_amm_heads", "amm_member_terms"):
        setattr(me, name, getattr(NLPAmmMembersBlock, name).__get__(me))
    sub = {"key": "R|BULH", "w": 0.5, "mrel": 1.1}
    full = 1.1 * 40.0 * (1.0 - 0.02 * 0.3 - 0.062 * 0.002)
    assert me._amm_heads("BULF", sub, [70.0]) == pytest.approx(full, rel=1e-14)
    x_g, x_d, x_m = me.amm_member_terms("BULF", sub)
    assert x_g == pytest.approx(44.0) and x_d == pytest.approx(44.0 * (1 - 0.006)) and x_m == pytest.approx(full)


def test_the_gwp_rows_leave_the_tied_columns_out_of_the_members_rest(monkeypatch):
    """N2OMAN_rows on a member's sub-activity: x = rel h (1 + sum_o d_o v_o) + mrel w x (the animal's option columns not
    tied to the members' manure); the tied ones (here genet_eff, column 2) are in the member's own heads; the untied
    low-N feed column (3) in term d's heads too."""
    from capri_mod.supply import ammonia_techs as _at
    from capri_mod.supply.equations.supply_model import n_flow as _nf
    from capri_mod.supply.regional_nlp.gwp_rows import N2OMAN_rows
    monkeypatch.setattr(_at, "cascade_data", lambda sub: (None, None, {}))
    monkeypatch.setattr(_nf, "losses", lambda *a, **k: defaultdict(float, {("N2O", "Hous"): 1.0}))
    sub = {"key": "R|BULH", "w": 0.5, "mrel": 1.1, "techs": []}
    y = [70.0, 0.0, 0.14, 21.0, 0.5]           # X, (unused), genet_eff z, lowNFeed z, a supplement's z
    man = {"k_n2o": 1.0, "k_amm": 1.0, "act": {},
           "split": [(2, "BULF", -0.055, 0.0, "genet", ("BULF", "genet_eff")),
                     (3, "BULF", -0.02, 0.0, "genet", ("BULF", "lowNFeed")),
                     (4, "BULF", 0.01, 0.0, "genet", ("BULF", "Nitr_Tot"))]}
    x_m, x_d0 = 44.0 * 0.99, 44.0 * 0.995
    d = {"acts": ["BULF"], "byk": {}, "am": {"subs": {"BULF": [sub]}, "sc": {"BULF": 2.0}}, "wc": 0.0, "buff": 1.0,
         "mem_terms": lambda a, s_: (44.0, x_d0, x_m), "mem_tied": {2}}
    terms = []
    n2o, _amm, _adj = N2OMAN_rows(d, man, y, {"BULF": 0}, lambda v: v, terms=terms)
    rest = -0.02 * 21.0 + 0.01 * 0.5                       # the low-N feed (not tied here) and the supplement
    assert terms[0]["x"] == pytest.approx(x_m + 0.55 * rest, rel=1e-14)
    assert terms[0]["x_d"] == pytest.approx(x_d0 + 0.55 * (-0.02 * 21.0), rel=1e-14)
    assert n2o == pytest.approx(2.0 * (x_m + 0.55 * rest), rel=1e-14)
