"""CAPREG's base-year feed distribution for one member state, in capreg.gms's order (CAPRI star 3.0, the base-year
task, l. 1857-2065): the feed contents copied to the regions and the national feed quantities (fed_cont_reg), energy
maize's exogenous demand, the aggregation to NUTS 1 and the member state (prep_req), the base-year items of the
requirement call and the call itself (feed/req_or_man_fnc.gms req, ported in the model), the animals' gross value added
before feed, then feed/fedtrm.gms: the bulk feed prices (est_feed_prices), the deliveries over the requirements, the
scalar CAPREG and the feed distribution shared with CAPRI's baseline (the model's fedtrm_prior_pw and fedtrm_cal_pw).

The inputs (BaseYearFeedInputs) are CAPREG's base-year state at "Y" before the feed step. Until CAPREG's time series
task and its averaging (capreg/calc_aver.gms) are ported, they are read from CAPRI's files by the caller: CAPREG's
res_17 (its state at the end of the base-year task) for the items the feed step neither writes nor reads after a later
step wrote them, and, for the items it reads before writing them (traced: the straw's feed use and fodder maize's
production), their values before the step by calc_aver.gms's rules (before_feed_distribution). The technology factors
and the housing days are the time series task's (results/capreg/Capreg_tseries).

Not ported here: the steps between that the feed distribution does not read (the nutrient removal and fertiliser
needs, l. 1905-1930; the policy part, l. 1956-2040, whose premiums are res_17's; calc_nexport, l. 2057-2060), and the
steps after it (the manure call, the fertiliser distribution, the aggregation capreg/aggreg_data.gms).

The model never imports this module (capri_mod/pipeline).
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field

from capri_mod.data.definitions import capri_pairs, capri_set
from capri_mod.feed.chain import req_or_man_params
from capri_mod.feed.equations import fedtrm_cal_pw, fedtrm_prep, fedtrm_prior_pw
from capri_mod.feed.equations import req_or_man_fnc_req as requirement_call
from capri_mod.pipeline.capreg.equations import capreg, est_feed_prices, fed_cont_reg, fedtrm, prep_req


@dataclass
class BaseYearFeedInputs:
    """CAPREG's inputs of the base-year feed distribution for one member state MS (CAPRI's code: DK000000, TUR).

    DATA {(region, column, row): value} at "Y" of the member state and its regions; p_technFact {(region, activity,
    item, A): value} and p_rcEmissions {(region, MITERRA animal, HD | Et): value}, the time series task's;
    time_series_mean {(region, column, row): value}, the time series' mean over the years around the base year
    (AYEARS) of FEDM of STRA and INDM of MAIF, for before_feed_distribution. The regions: NUTS1 and NUTS2 (the member state's
    NUTS 1 regions and regional units, the member state itself where it is its own), MAP_RR the pairs (aggregate,
    member) of CAPRI's region map."""
    MS: str
    NUTS1: frozenset
    NUTS2: frozenset
    MAP_RR: frozenset
    DATA: dict
    p_technFact: dict
    p_rcEmissions: dict
    time_series_mean: dict = field(default_factory=dict)

    @property
    def regions(self) -> frozenset:
        return frozenset({self.MS} | self.NUTS1 | self.NUTS2)


def before_feed_distribution(DATA: dict, inputs: "BaseYearFeedInputs") -> None:
    r"""The items the feed distribution reads that CAPREG writes again during or after it, at their values before the
    step, by CAPREG's averaging rules (capreg/calc_aver.gms, run at capreg.gms l. 1711):

        DATA(RS,COLS,ROWS,"%1") $ sum(AYEARS $ (abs(DATA(RS,COLS,ROWS,AYEARS)) gt eps),1)
          = SUM(AYEARS, DATA(RS,COLS,ROWS,AYEARS))/CARD(AYEARS);                                      (l. 88-89)
        DATA(RS,"FEDM",FODDOEAAP,"%1") = DATA(RS,"NETF",FODDOEAAP,"%1") - DATA(RS,"INDM",FODDOEAAP,"%1") $ SAMEAS(FODDOEAAP,"MAIF");
                                                                                                   (l. 238)
        DATA(RS,"FEDM",FEED,"%1")    = SUM( FEED_TO_O(FEED,ROWS),      DATA(RS,"FEDM",ROWS,"%1"));       (l. 381)
        DATA(RS,"GROF",FEED,"%1")    = DATA(RS,"INTF",FEED,"%1") + DATA(RS,"FEDM",FEED,"%1");          (l. 384)

    Which items (traced, and CAPREG's statements that write them again):
    - the straw's feed use, FEDM of STRA and FSTR: the straw product's, the years' mean (0 in the regions, which the
      time series does not hold); the distribution writes it (fedtrm_cal_pw.gms l. 767-785);
    - fodder maize's industrial and feed use, INDM and FEDM of MAIF, in the NUTS 1 regions and member states that
      CAPREG aggregates again after the step (capreg/aggreg_data.gms l. 63-65, the aggregates with more than one
      member): the industrial use the years' mean (0 where the time series has none, as in Germany's NUTS 1 regions,
      whose fodder maize is then all feed, as in CAPRI), the feed use the net production less it (l. 238);
    - the feed rows' production, GROF of FEED: their internal use plus the products' feed use (l. 381, 384); the
      distribution writes it (fedtrm_cal_pw.gms l. 839) and CAPREG aggregates it again.
    The other inputs are res_17's: no CAPREG statement writes them after the averaging. DATA changed in place.

    Departures from CAPRI: none in the values; the averaging is applied to these items only, until calc_aver.gms is
    ported (the independence plan's stage 4)."""
    feed_products = capri_pairs("FEED_TO_O")
    for region in inputs.regions:
        mean = inputs.time_series_mean
        DATA[(region, "FEDM", "STRA")] = mean.get((region, "FEDM", "STRA"), 0.0)
        if region in aggregated_again(inputs):
            DATA[(region, "INDM", "MAIF")] = mean.get((region, "INDM", "MAIF"), 0.0)
            DATA[(region, "FEDM", "MAIF")] = DATA.get((region, "NETF", "MAIF"), 0.0) - DATA[(region, "INDM", "MAIF")]
        for feed in capri_set("FEED"):
            products_feed_use = sum(DATA.get((region, "FEDM", product), 0.0)
                                    for bulk, product in feed_products if bulk == feed)
            DATA[(region, "FEDM", feed)] = products_feed_use
            DATA[(region, "GROF", feed)] = DATA.get((region, "INTF", feed), 0.0) + products_feed_use


def aggregated_again(inputs: "BaseYearFeedInputs") -> frozenset:
    """The regions CAPREG aggregates again after the feed step (capreg/aggreg_data.gms l. 39-60: the NUTS 1 regions
    from their regional units, then the member state from its NUTS 1 regions, each where it is not a regional unit
    itself and has more than one member)."""
    units = inputs.NUTS2 - {inputs.MS}
    aggregates = set()
    for region in inputs.NUTS1:
        members = {member for parent, member in inputs.MAP_RR if parent == region and member in units and member != region}
        if region not in units and len(members) > 1:
            aggregates.add(region)
    members = {member for parent, member in inputs.MAP_RR
               if parent == inputs.MS and member in inputs.NUTS1 and member != inputs.MS}
    if inputs.MS not in units and len(members) > 1:
        aggregates.add(inputs.MS)
    return frozenset(aggregates)


def base_year_feed(inputs: BaseYearFeedInputs, log: list | None = None) -> fedtrm_prep.FedtrmState:
    """CAPREG's base-year feed distribution for the member state (module docstring). Returns the feed distribution's
    state after the solves: DATA with the feed input coefficients, requirements and days written, v_feedInpCoeff,
    v_animReq, p_animReq and the rest of FedtrmState. log receives each solve's result."""
    log = [] if log is None else log
    params = req_or_man_params()
    member_state, regions = inputs.MS, inputs.regions
    DATA = copy.deepcopy(inputs.DATA)
    technology = copy.deepcopy(inputs.p_technFact)
    before_feed_distribution(DATA, inputs)
    # capreg.gms l. 1857: the feed contents to the regions, the national feed quantities
    p_feedQuant = fed_cont_reg.fed_cont_reg(
        DATA, member_state, frozenset(regions - {member_state}), frozenset(capri_set("REQSC")), tuple(capri_set("FEED")),
        frozenset(capri_pairs("FEED_TO_O")), frozenset(capri_set("FEED_TRD")), frozenset(capri_set("RESIMP")))
    # l. 1860-1861
    exogenous_demand = capreg.p_exoDemand(DATA, regions)
    # l. 1891
    prep_req.prep_req(prep_req.PrepReqState(
        MS=member_state, NUTS1=inputs.NUTS1, NUTS2=inputs.NUTS2, MAP_RR=inputs.MAP_RR, DATA=DATA,
        p_technFact=technology, PACT=tuple(capri_set("PACT")), ARBACT=frozenset(capri_set("arbAct")),
        MCACT=tuple(capri_set("MCACT")), GRSACT=tuple(capri_set("GRSACT")), RUMI=tuple(capri_set("RUMI")),
        A=tuple(capri_set("A")), PACT_TO_IO=frozenset(capri_pairs("PACT_TO_IO")), p_LUUnits=params["p_LUUnits"]))
    # l. 1893-1899: the requirement call
    data_bas = capreg.DATA_BAS_for_requirements(DATA, regions, tuple(requirement_call.fibreRichFeed))
    animal_activities, member_states = tuple(capri_set("AACT")), frozenset(capri_set("MS"))
    requirement_regions = (tuple(region for region in capri_set("RS") if region in regions)
                           + tuple(sorted(inputs.NUTS1 - set(capri_set("RS")))))
    requirements = requirement_call.ReqState(
        DATA=DATA, RS=requirement_regions, MS=member_states,
        R_RAGG_MS={region: aggregate for region, aggregate in capri_pairs("R_RAGG") if aggregate in member_states},
        GRSACT=tuple(capri_set("GRSACT")), RUMI=tuple(capri_set("RUMI")), AACT=animal_activities,
        p_LUUnits=params["p_LUUnits"],
        p_technFact={key: value for key, value in technology.items() if key[0] in regions and key[1] in animal_activities},
        p_rcEmissions={key: value for key, value in inputs.p_rcEmissions.items() if key[0] in regions},
        p_feedQuant=dict(p_feedQuant), p_carcassShare=params["p_carcassShare"], p_startWgt=params["p_startWgt"],
        p_reqfcnlim=params["p_reqfcnlim"], p_coeffEnergyForGrowth=params["p_coeffEnergyForGrowth"],
        p_convFactEnergyUnitsToEnne=params["p_convFactEnergyUnitsToEnne"], p_NutContFeedRef=params["p_NutContFeedRef"],
        p_pigsReqLowWgt=params["p_pigsReqLowWgt"], p_pigsReqHighWgt=params["p_pigsReqHighWgt"], DATA_BAS=data_bas,
        MAACT=tuple(capri_set("MAACT")), MCACT=tuple(capri_set("MCACT")), FEED_TO_O=frozenset(capri_pairs("FEED_TO_O")),
        PACT_TO_O=frozenset(capri_pairs("PACT_TO_O")))
    requirement_call.req_or_man_fnc_req(requirements)
    # l. 2045-2052
    capreg.DATA_MGVA_before_feed(DATA, member_state, regions, tuple(capri_set("MAACT")),
                                 frozenset(capri_pairs("PACT_TO_O")), frozenset(capri_pairs("PACT_TO_I")),
                                 frozenset(capri_set("FEED")))
    # l. 2065, feed/fedtrm.gms: the bulk feed prices first
    ingredient_prices, nutrient_contents = est_feed_prices.read_params()
    est_feed_prices.est_feed_prices(est_feed_prices.EstFeedPricesState(
        MS=member_state, RS=regions, MAP_RR=frozenset(pair for pair in inputs.MAP_RR if pair[0] == member_state),
        DATA=DATA, FEED=tuple(capri_set("FEED")), FODDI=frozenset(capri_set("FODDI")),
        FEED_TRD=frozenset(capri_set("FEED_TRD")), MAACT=tuple(capri_set("MAACT")), FOUT=frozenset(capri_set("FOUT")),
        FEED_TO_O=frozenset(capri_pairs("FEED_TO_O")), PACT_TO_O=frozenset(capri_pairs("PACT_TO_O")),
        PACT_TO_I=frozenset(capri_pairs("PACT_TO_I")), p_ingredientPrices=ingredient_prices,
        p_nutCont=nutrient_contents))
    state = distribution_state(inputs, DATA, technology, requirements, data_bas, p_feedQuant, exogenous_demand)
    # every row's technology factors after prep_req's aggregation (the distribution holds the levels' only), for the
    # manure call after it (capri_mod/pipeline/capreg/base_year_manure.py)
    state.capreg_p_technFact = technology
    fedtrm.p_aprDistAnimReq_ALL(state)
    fedtrm.CAPREG_flag(state)
    fedtrm_prior_pw.fedtrm_prior_pw(state)
    fedtrm_cal_pw.fedtrm_cal_pw(state, log)
    return state


def distribution_state(inputs: BaseYearFeedInputs, DATA: dict, technology: dict, requirements, data_bas: dict,
                       p_feedQuant: dict, exogenous_demand: dict) -> fedtrm_prep.FedtrmState:
    """The feed distribution's state (the model's FedtrmState) from the base-year data: the member state and every
    region it maps to, the levels of the technologies v_actLevl = LEVL x the technology share, the technology shares
    of the levels, the requirement call's requirements, days, feed shares and nutrient densities, the national feed
    quantities and the exogenous demand. DATA is shared, not copied."""
    member_state = inputs.MS
    map_rr = capri_pairs("MAP_RR")
    regions = {member_state} | {member for aggregate, member in map_rr if aggregate == member_state}
    level_shares = {key: value for key, value in technology.items() if key[0] in regions and key[2] == "LEVL"}
    technology_levels = {}
    for region in regions:
        for activity in capri_set("MPACT"):
            for technology_code in capri_set("A"):
                level = DATA.get((region, activity, "LEVL"), 0.0) * level_shares.get((region, activity, "LEVL", technology_code), 0.0)
                if level:
                    technology_levels[(region, activity, technology_code)] = level
    levels = {key: value for key, value in DATA.items() if key[2] == "LEVL"}
    regional_units = set(capri_set("RU"))
    state = fedtrm_prep.FedtrmState(
        MS=member_state, RU=tuple(sorted(region for region in regions if region in regional_units)),
        SRNUTS1=tuple(sorted(region for region in regions if region in set(capri_set("SRNUTS1")))),
        MAP_RR=frozenset((aggregate, member) for aggregate, member in map_rr if aggregate in regions and member in regions),
        DATA=DATA, DATA_TRD=dict(levels), DATA_BAS={**data_bas, **levels}, v_actLevl_L=technology_levels,
        p_technFact=level_shares,
        p_animReq={key: value for key, value in requirements.p_animReq.items() if key[0] in regions},
        p_animProdDays={key: value for key, value in requirements.p_animProdDays.items() if key[0] in regions},
        p_minFeedShare={key: value for key, value in requirements.p_minFeedShare.items() if key[0] in regions},
        p_maxFeedShare={key: value for key, value in requirements.p_maxFeedShare.items() if key[0] in regions})
    state.SRNUTS2 = tuple(sorted(region for region in regions if region in set(capri_set("SRNUTS2"))))
    state.p_NutContFeed = {(key[0], key[1], key[2], key[3], key[4], key[5].upper()): value
                           for key, value in requirements.p_NutContFeed.items() if key[0] in regions}
    state.p_exoDemand = exogenous_demand
    state.p_feedQuant = dict(p_feedQuant)
    return state
