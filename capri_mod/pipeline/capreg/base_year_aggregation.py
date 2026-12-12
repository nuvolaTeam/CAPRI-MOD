"""CAPREG's base-year aggregation to the NUTS 1 regions and the member state after the feed, manure and fertiliser
steps, the totals after it, and the requirement corrections CAPMOD applies, for one member state in capreg.gms's order
(CAPRI star 3.0, the base-year task, l. 2124-2181): capreg/aggreg_data.gms (with supply/aggreg.gms), the animals'
output value TOOU, the utilised agricultural area and the grassland, then p_animReqCorrFac (reqrel_<BAS><CC>.gdx) and
the requirements as CAPREG leaves them.

Not yet ported: the fertiliser distribution before the aggregation (capreg.gms l. 2110, fert/ferttrm_bas.gms) and the
aggregation's fertiliser parts (supply/aggreg.gms l. 90-96, 186-238); the crops' fertiliser rows of the aggregates
are therefore their members' values as the state holds them.

The model never imports this module (capri_mod/pipeline).
"""
from __future__ import annotations

from capri_mod.data.definitions import capri_pairs, capri_set
from capri_mod.feed.equations import fedtrm_prep
from capri_mod.pipeline.capreg.base_year_feed import BaseYearFeedInputs
from capri_mod.pipeline.capreg.equations import aggreg_data, capreg


def base_year_aggregation(inputs: BaseYearFeedInputs, state: fedtrm_prep.FedtrmState) -> dict:
    """The aggregation, the totals and the requirement corrections (module docstring) on state, the feed distribution's
    result after the manure call (capri_mod/pipeline/capreg/base_year_feed.base_year_feed, then base_year_manure).
    state.DATA, state.p_animReq and the technology factors are changed in place. Returns the requirement corrections
    {(region, activity, A, item): correction}."""
    for name in ("MCACT", "TACT", "T_TACT", "IOT", "FRMBAL", "FNUT", "FOUT", "PACT", "REQSR"):
        setattr(state, name, tuple(capri_set(name)))
    # CAPRI's NUTS1 of the member state: its NUTS 1 regions, the member state itself where it is one (BG, CZ, SE, ...:
    # then the N1 pass aggregates it from its regional units and the MS pass finds no member)
    state.NUTS1_ALL = tuple(sorted(inputs.NUTS1))
    # l. 2124-2126
    aggreg_data.aggreg_data(state)
    # the aggregates' level shares, which supply/aggreg.gms writes on the feed state's p_technFact, on every row's too
    for key, share in state.p_technFact.items():
        state.capreg_p_technFact[key] = share
    regions = tuple(sorted(inputs.regions))
    # l. 2128-2135
    capreg.DATA_TOOU_animals(state.DATA, inputs.MS, regions, tuple(capri_set("MAACT")), frozenset(capri_pairs("PACT_TO_O")))
    capreg.DATA_UAAR_and_GRAS_levels(state.DATA, state.capreg_p_technFact, regions, tuple(capri_set("MCACT")),
                                     tuple(capri_set("A")))
    return requirement_corrections(state)


def requirement_corrections(state: fedtrm_prep.FedtrmState) -> dict:
    """The requirement corrections CAPMOD applies (capreg.gms l. 2147-2181; reqrel_<BAS><CC>.gdx's
    p_animReqCorrFac1), from the calibrated and the uncorrected requirements; state.p_animReq then takes the energy
    parts' correction and loses the single feeds' minimum and maximum positions, as CAPREG leaves them. Returns
    {(region, activity, A, item): correction}."""
    corrections = capreg.p_animReqCorrFac(state.p_animReq, state.v_animReq_L, frozenset(capri_set("AACT")),
                                          frozenset(capri_set("REQSR")))
    capreg.p_animReq_SUBENE(state.p_animReq, corrections, frozenset(capri_set("MAACT")), tuple(capri_set("SUBENE")))
    capreg.p_animReq_REQ_FEED_off(state.p_animReq, frozenset(capri_set("MAACT")), frozenset(capri_set("REQ_FEED")))
    return corrections
