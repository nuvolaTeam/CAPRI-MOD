r"""CAPREG's copy of the feeds' nutrient contents from the member state to its regions, and the member state's feed
quantities (feed/fed_cont_reg.gms; CAPRI star 3.0, capreg.gms l. 1857, called with %1 = 'Y' in the base-year task).

CAPRI's purpose (fed_cont_reg.gms l. 7): "copy nutrient content of feed from country to regions". The member state's
contents (DATA(MS, REQSC, row)) become those of every regional unit and NUTS 1 region of it; the member state's feed
quantities p_feedQuant are its gross production of each feed, and the imported residues' (RESIMP: FENI, FPRI) its
imports of the traded feed they belong to.

DATA is CAPRI's {(region, column, row): value} at "Y" for one member state and its regions (CAPREG runs one member
state at a time). %runoveryears% is off in the base-year task, so p_feedQuant has no year dimension.

One function per CAPRI statement block. Departures from CAPRI: none.
"""
from __future__ import annotations


def DATA_REQSC_to_regions(DATA: dict, MS: str, regions: frozenset, REQSC: frozenset) -> None:
    r"""The member state's feed contents become its regions' (regional units and NUTS 1), replacing theirs.

    CAPRI's GAMS (feed/fed_cont_reg.gms l. 26-27):

          DATA(RU,   REQSC,ROWS,%1)  = SUM( MAP_RR(MS,RU),     DATA(MS,REQSC,ROWS,%1));
          DATA(NUTS1,REQSC,ROWS,%1)  = SUM( MAP_RR(MS,NUTS1),  DATA(MS,REQSC,ROWS,%1));

    `regions` are the member state's regional units and NUTS 1 regions (MAP_RR(MS, RU) and MAP_RR(MS, NUTS1)). A
    content the member state does not hold is 0 in its regions, as the GAMS assignment over all rows gives.

    Departures from CAPRI: none."""
    member_state_contents = {(column, row): value for (region, column, row), value in DATA.items()
                             if region == MS and column in REQSC}
    for key in [key for key in DATA if key[0] in regions and key[1] in REQSC]:
        del DATA[key]
    for region in regions:
        for (column, row), value in member_state_contents.items():
            DATA[(region, column, row)] = value


def p_feedQuant(DATA: dict, MS: str, FEED: tuple, FEED_TO_O: frozenset, FEED_TRD: frozenset,
                RESIMP: frozenset) -> dict:
    r"""The member state's feed quantities: its gross production of each feed; of the imported residues, the imports
    of the traded feeds they belong to.

    CAPRI's GAMS (feed/fed_cont_reg.gms l. 29-31):

          p_feedQuant(MS,FEED %addtimedim% )   = DATA(MS,"GROF",FEED,%1);
        *                                      *** imports
          p_feedQuant(MS,RESIMP %addtimedim%) = SUM( FEED_TO_O(FEED_TRD,RESIMP), DATA(MS,"IMPT",FEED_TRD,%1));

    Returns {(MS, feed or imported residue): quantity}, zeros left out.

    Departures from CAPRI: none."""
    quantities = {(MS, feed): DATA.get((MS, "GROF", feed), 0.0) for feed in FEED}
    for residue in RESIMP:
        quantities[(MS, residue)] = sum(DATA.get((MS, "IMPT", traded_feed), 0.0)
                                        for traded_feed, product in FEED_TO_O
                                        if product == residue and traded_feed in FEED_TRD)
    return {key: quantity for key, quantity in quantities.items() if quantity}


def fed_cont_reg(DATA: dict, MS: str, regions: frozenset, REQSC: frozenset, FEED: tuple, FEED_TO_O: frozenset,
                 FEED_TRD: frozenset, RESIMP: frozenset) -> dict:
    """CAPREG's feed/fed_cont_reg.gms in its order: the contents copied to the regions (DATA changed in place) and the
    member state's feed quantities returned (p_feedQuant)."""
    DATA_REQSC_to_regions(DATA, MS, regions, REQSC)
    return p_feedQuant(DATA, MS, FEED, FEED_TO_O, FEED_TRD, RESIMP)
