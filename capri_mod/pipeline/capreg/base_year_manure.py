"""CAPREG's base-year manure call after the feed distribution for one member state, in capreg.gms's order (CAPRI star
3.0, the base-year task, l. 2059-2098): the N in the animals' products (fert/calc_nexport.gms), the excretion's protein
correction factor from the calibrated requirements, the manure call (feed/req_or_man_fnc.gms man, ported in the model)
and the regions' manure N production. The aggregation and the requirement corrections after it:
capri_mod/pipeline/capreg/base_year_aggregation.py.

Not ported here: the ammonia loss factors (envind/ammo.gms, l. 2076) and the straw correction of the nutrient needs
(fert/fertned.gms MCACT, l. 2090), which the manure call does not read; the fertiliser distribution (l. 2110,
fert/ferttrm_bas.gms) and CAPREG's aggregation to NUTS 1 and the member state (l. 2126, capreg/aggreg_data.gms), which
come next. Until the aggregation is ported, the NUTS 1 regions' and the member state's results here are the manure
call's on prep_req's aggregates; CAPREG writes them again in the aggregation.

The model never imports this module (capri_mod/pipeline).
"""
from __future__ import annotations

from capri_mod.data.definitions import capri_pairs, capri_set
from capri_mod.feed.chain import req_or_man_params
from capri_mod.feed.equations import req_or_man_fnc as manure_call
from capri_mod.feed.equations import fedtrm_prep
from capri_mod.pipeline.capreg.base_year_feed import BaseYearFeedInputs
from capri_mod.pipeline.capreg.equations import capreg
from capri_mod.projection.equations import calc_nexport


def base_year_manure(inputs: BaseYearFeedInputs, state: fedtrm_prep.FedtrmState) -> manure_call.ManState:
    """The manure call after the feed distribution (module docstring) on state, the feed distribution's result for
    inputs.MS (capri_mod/pipeline/capreg/base_year_feed.base_year_feed). state.DATA receives CRPR_EXPT, MANN, MANP and
    MANK of the animal activities, AGGR YCOW and GROF MANN. Returns the manure call's state."""
    params = req_or_man_params()
    regions = tuple(sorted(inputs.regions))
    animals = tuple(capri_set("MAACT"))
    non_ruminants = frozenset(capri_set("MNRUMI"))
    # capreg.gms l. 2059: fert/calc_nexport.gms at "Y" (the manure call's PART III starts with it too)
    calc_nexport.DATA_CRPR_EXPT(state.DATA, regions, animals, non_ruminants, frozenset(capri_set("CALF")),
                                frozenset(capri_set("BULF")), frozenset(capri_set("DCOW")),
                                frozenset(capri_pairs("PACT_TO_O")), frozenset(capri_pairs("PACT_TO_I")))
    # l. 2092-2093
    animal_shares = {key: share for key, share in state.p_technFact.items() if key[1] in animals}
    correction = capreg.p_animExcrProtCorrFact_Y(animal_shares, state.p_animReq, state.v_animReq_L)
    # l. 2095: the manure call at "Y"
    technology = getattr(state, "capreg_p_technFact", None) or state.p_technFact
    manure = manure_call.ManState(
        DATA=state.DATA, RS=regions, MS=frozenset({inputs.MS}), R_RAGG_MS={region: inputs.MS for region in regions},
        GRSACT=tuple(capri_set("GRSACT")), RUMI=tuple(capri_set("RUMI")), p_LUUnits=params["p_LUUnits"],
        p_technFact={key: value for key, value in technology.items() if key[1] in animals},
        p_animExcrProtCorrFact=correction, p_NutContManureKgM3=params["p_NutContManureKgM3"],
        p_addExcrPerkgMilk=params["p_addExcrPerkgMilk"], p_carcassShare=params["p_carcassShare"],
        p_startWgt=params["p_startWgt"], p_reqfcnlim=params["p_reqfcnlim"],
        p_pigsReqLowWgt=params.get("p_pigsReqLowWgt", {}), p_pigsReqHighWgt=params.get("p_pigsReqHighWgt", {}))
    manure_call.req_or_man_fnc_man(manure)
    # l. 2097-2098
    capreg.DATA_GROF_MANN(state.DATA, regions, tuple(capri_set("MPACT")))
    return manure

