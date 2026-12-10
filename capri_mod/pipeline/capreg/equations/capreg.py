r"""Statement blocks of CAPREG's main file (capreg.gms; CAPRI star 3.0, the base-year task) around the feed
distribution: the exogenous demand of energy maize, the base-year items the requirement call reads, and the animals'
gross value added before feed costs.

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
