r"""Statement blocks of CAPREG's main file (capreg.gms; CAPRI star 3.0, the base-year task) around the feed
distribution: the exogenous demand of energy maize, the base-year items the requirement call reads, and the animals'
gross value added before feed costs; after it, the excretion's protein correction factor for the manure call, the
regions' manure N production, and the requirement corrections CAPMOD applies (reqrel_<BAS><CC>.gdx).

DATA is CAPRI's {(region, column, row): value} at "Y" of one member state and its regions (CAPREG runs one member
state at a time); DATA_BAS the same at "BAS".

One function per CAPRI statement block. Departures from CAPRI: none.
"""
from __future__ import annotations


def p_exoDemand(DATA: dict, regions: frozenset) -> dict:
    r"""Energy maize's exogenous demand: the industrial use of fodder maize.

    CAPRI's GAMS (capreg.gms l. 1860-1861):

          option kill=p_exoDemand;
          p_exoDemand(RS,"DEMD","MAIF") = DATA(RS,"INDM","MAIF","Y");

    Returns {(region, "DEMD", "MAIF"): quantity}, zeros left out.

    Departures from CAPRI: none."""
    demand = {(region, "DEMD", "MAIF"): DATA.get((region, "INDM", "MAIF"), 0.0) for region in regions}
    return {key: quantity for key, quantity in demand.items() if quantity}


def DATA_BAS_for_requirements(DATA: dict, regions: frozenset, fibreRichFeed: tuple) -> dict:
    r"""The base-year items the requirement call reads at "BAS": the straw's and the fibre-rich feeds' production, and
    the fibre-rich feeds' energy set to their production, as CAPRI writes it.

    CAPRI's GAMS (capreg.gms l. 1893-1897):

        * --- needed for the calculation of p_minFeedShare for fibreRichFeed (FMAI,FGRA ...)
         DATA(RS,"GROF","STRA","BAS") = DATA(RS,"GROF","STRA","Y");
         DATA(RS,"GROF",fibreRichFeed,"BAS")    = DATA(RS,"GROF",fibreRichFeed,"Y");
         DATA(RS,"ENNE",fibreRichFeed,"BAS")    = DATA(RS,"GROF",fibreRichFeed,"Y");

    Returns DATA at "BAS" {(region, column, row): value} for these items, zeros left out.

    Departures from CAPRI: none (the energy item takes the production, as written in CAPRI)."""
    base = {}
    for region in regions:
        base[(region, "GROF", "STRA")] = DATA.get((region, "GROF", "STRA"), 0.0)
        for feed in fibreRichFeed:
            production = DATA.get((region, "GROF", feed), 0.0)
            base[(region, "GROF", feed)] = production
            base[(region, "ENNE", feed)] = production
    return {key: value for key, value in base.items() if value}


def DATA_MGVA_before_feed(DATA: dict, MS: str, regions: frozenset, MAACT: tuple, PACT_TO_O: frozenset,
                          PACT_TO_I: frozenset, FEED: frozenset) -> None:
    r"""The animals' gross value added including premiums but without feed costs, at the member state's unit values.

    CAPRI's GAMS (capreg.gms l. 2045-2052):

        *  --- calculate gross margin including premiums, but excluding feed costs to be used in fedtrm_mod
           DATA(RS,MAACT,"MGVA","Y") $ DATA(RS,MAACT,"LEVL","Y")
            = SUM(PACT_TO_O(MAACT,O),
                   DATA(RS,MAACT,O,"Y") * DATA("%MSLONG%","UVAG",O,"Y")   * 0.001)
             +  DATA(RS,MAACT,"PRME","Y")
             - SUM(PACT_TO_I(MAACT,I) $ (NOT FEED(I)),
                    DATA(RS,MAACT,I,"Y") * DATA("%MSLONG%","UVAG",I,"Y")   * 0.001);

    DATA changed in place.

    Departures from CAPRI: none."""
    for region in regions:
        for activity in MAACT:
            if not DATA.get((region, activity, "LEVL"), 0.0):
                continue
            output_value = sum(DATA.get((region, activity, output), 0.0) * DATA.get((MS, "UVAG", output), 0.0) * 0.001
                               for act, output in PACT_TO_O if act == activity)
            input_value = sum(DATA.get((region, activity, item), 0.0) * DATA.get((MS, "UVAG", item), 0.0) * 0.001
                              for act, item in PACT_TO_I if act == activity and item not in FEED)
            DATA[(region, activity, "MGVA")] = output_value + DATA.get((region, activity, "PRME"), 0.0) - input_value


def p_animExcrProtCorrFact_Y(p_technFact: dict, p_animReq: dict, v_animReq_L: dict) -> dict:
    r"""The correction factor of the animals' crude protein excretion: the calibrated crude protein requirement over
    the requirement function's, for each technology an activity has.

    CAPRI's GAMS (capreg.gms l. 2092-2093):

          p_animExcrProtCorrFact(RS,MAACT,A,"Y") $ p_technFact(RS,MAACT,"LEVL",A)
           = ((p_animReq(RS,MAACT,A,"CRPR")/v_animReq.L(RS,MAACT,A,"CRPR"))) $ v_animReq.L(RS,MAACT,A,"CRPR");

    p_technFact {(region, activity, "LEVL", A): share}, the animal activities' entries; p_animReq and v_animReq_L
    {(region, activity, A, item): value} after the feed distribution (the calibrated and the requirement functions'
    requirements). Returns {(region, activity, A): factor} at "Y", the activities with the technology (0 where the
    requirement function gives no crude protein).

    Departures from CAPRI: none."""
    factors = {}
    for (region, activity, row, technology), share in p_technFact.items():
        if row != "LEVL" or not share:
            continue
        function_value = v_animReq_L.get((region, activity, technology, "CRPR"), 0.0)
        factors[(region, activity, technology)] = (
            p_animReq.get((region, activity, technology, "CRPR"), 0.0) / function_value if function_value else 0.0)
    return factors


def DATA_GROF_MANN(DATA: dict, regions, MPACT: tuple) -> None:
    r"""The region's manure N, the production activities' manure N times their levels, in 1000 t.

    CAPRI's GAMS (capreg.gms l. 2097-2098):

          DATA(RS,"GROF","MANN","Y")
           = SUM(MPACT, DATA(RS,MPACT,"MANN","Y")*DATA(RS,MPACT,"LEVL","Y")) * 0.001;

    MPACT holds the crops as well as the animals: the sum adds the crops' MANN (the manure N applied per ha) at this
    point of the task to the animals' (excreted per head), as CAPRI writes it. DATA changed in place.

    Departures from CAPRI: none."""
    for region in regions:
        DATA[(region, "GROF", "MANN")] = sum(DATA.get((region, activity, "MANN"), 0.0)
                                             * DATA.get((region, activity, "LEVL"), 0.0) for activity in MPACT) * 0.001


def DATA_TOOU_animals(DATA: dict, MS: str, regions, MAACT: tuple, PACT_TO_O: frozenset) -> None:
    r"""The animals' output value per head at the member state's unit values, in 1000 EUR.

    CAPRI's GAMS (capreg.gms l. 2128-2130):

          DATA(RS,MAACT,"TOOU","Y") =
            SUM (PACT_TO_O(MAACT,O), DATA(RS,MAACT,O,"Y") * DATA("%MSLONG%","UVAG",O,"Y") * 0.001)
               $ DATA(RS,MAACT,"LEVL","Y");

    DATA changed in place. Departures from CAPRI: none."""
    for region in regions:
        for activity in MAACT:
            DATA[(region, activity, "TOOU")] = (sum(
                DATA.get((region, activity, output), 0.0) * DATA.get((MS, "UVAG", output), 0.0) * 0.001
                for act, output in PACT_TO_O if act == activity) if DATA.get((region, activity, "LEVL"), 0.0) else 0.0)


def DATA_UAAR_and_GRAS_levels(DATA: dict, p_technFact: dict, regions, MCACT: tuple, A: tuple) -> None:
    r"""The utilised agricultural area, the crops' levels weighted by their technologies' shares, and the grassland, the
    intensive and extensive grassland's.

    CAPRI's GAMS (capreg.gms l. 2132-2135):

          DATA(RS,"UAAR","LEVL","Y") = SUM( (MCACT,A), DATA(RS,MCACT,"LEVL","Y")*p_technFact(RS,MCACT,"LEVL",A));
        *
          DATA(RS,"GRAS","LEVL","Y") = SUM(A,    DATA(RS,"GRAI","LEVL","Y")*p_technFact(RS,"GRAI","LEVL",A)
                                              +  DATA(RS,"GRAE","LEVL","Y")*p_technFact(RS,"GRAE","LEVL",A));

    DATA changed in place. Departures from CAPRI: none."""
    for region in regions:
        DATA[(region, "UAAR", "LEVL")] = sum(DATA.get((region, crop, "LEVL"), 0.0) * p_technFact.get((region, crop, "LEVL", t), 0.0)
                                             for crop in MCACT for t in A)
        DATA[(region, "GRAS", "LEVL")] = sum(DATA.get((region, grass, "LEVL"), 0.0) * p_technFact.get((region, grass, "LEVL", t), 0.0)
                                             for grass in ("GRAI", "GRAE") for t in A)

def p_animReqCorrFac(p_animReq: dict, v_animReq_L: dict, AACT: frozenset, REQM: frozenset) -> dict:
    r"""The requirement corrections CAPMOD applies: the calibrated requirement over the requirement function's, less
    one (0.05: 5% above the function).

    CAPRI's GAMS (capreg.gms l. 2147-2148):

          p_animReqCorrFac(RS,AACT,A,REQM)
               $ v_animReq.L(RS,AACT,A,REQM) = p_animReq(RS,AACT,A,REQM)/v_animReq.L(RS,AACT,A,REQM) -1.;

    Returns {(region, activity, A, item): correction} where the requirement function's value is not 0.

    Departures from CAPRI: none."""
    return {key: p_animReq.get(key, 0.0) / value - 1.0 for key, value in v_animReq_L.items()
            if value and key[1] in AACT and key[3] in REQM}


def p_animReq_SUBENE(p_animReq: dict, corrections: dict, MAACT: frozenset, SUBENE: tuple) -> None:
    r"""The energy requirement's parts (maintenance, lactation, ...) scaled by the energy requirement's correction.

    CAPRI's GAMS (capreg.gms l. 2156):

          p_animReq(RS,MAACT,A,SUBENE)  = p_animReq(RS,MAACT,A,SUBENE)  * (p_animReqCorrFac(RS,MAACT,A,"ENNE")+1.);

    p_animReq changed in place.

    Departures from CAPRI: none."""
    for key in [key for key in p_animReq if key[1] in MAACT and key[3] in SUBENE]:
        p_animReq[key] *= corrections.get((key[0], key[1], key[2], "ENNE"), 0.0) + 1.0


def p_animReq_REQ_FEED_off(p_animReq: dict, MAACT: frozenset, REQ_FEED: frozenset) -> None:
    r"""The minimum and maximum positions of the single feeds no longer needed (with %feedversion% _pw the block before
    it, l. 2158-2176, is not compiled).

    CAPRI's GAMS (capreg.gms l. 2181):

          p_animReq(RS,MAACT,A,REQ_FEED) = 0.;

    p_animReq changed in place (the entries removed, as GAMS stores no zeros).

    Departures from CAPRI: none."""
    for key in [key for key in p_animReq if key[1] in MAACT and key[3] in REQ_FEED]:
        del p_animReq[key]
