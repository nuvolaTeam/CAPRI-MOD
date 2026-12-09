r"""CAPREG's preparation of the requirement calculation at the base year (feed/prep_req.gms; CAPRI star 3.0,
capreg.gms l. 1891, the base-year task): the activity levels, non-food shares, input and output coefficients and
technology factors of the regional units summed to their NUTS 1 regions and those to the member state, and the
ruminants' stocking density on the fodder area.

The aggregation runs level by level, as CAPRI's loop over NTSY (l. 25-97): N1, the farm types to their NUTS 2 regions,
is skipped where the run has no farm types (CARD(types) = 0, CAPRI's default, as here); N2 sums the NUTS 2 regions to
their NUTS 1 region; N3 the NUTS 1 regions to the member state. An aggregate with a single member is left as it is
(IF CARD(RCMP) > 1, l. 60).

The state: DATA {(region, column, row): value} at "Y" and p_technFact {(region, activity, item, A): value} of one
member state and its regions (CAPREG runs one member state at a time), changed in place; the levels' members are
given as the pairs (aggregate, member) of CAPRI's MAP_RR.

One function per CAPRI statement block. Departures from CAPRI: none in the functions. Not ported: the title lines
(util/title.gms) and the killing of RCMP (l. 27).
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PrepReqState:
    """CAPRI's symbols of feed/prep_req.gms for one member state MS: DATA {(region, column, row): value} at "Y",
    p_technFact {(region, activity, item, A): value}; NUTS1 and NUTS2 the member state's NUTS 1 regions and regional
    units (CAPREG's NUTS1 and NUTS2 within RS), MAP_RR the pairs (aggregate, member) of CAPRI's region map; the sets
    PACT, ARBACT, MCACT, GRSACT, RUMI, A and the pairs PACT_TO_IO (activity, item); p_LUUnits {activity: livestock
    units per head} (CAPRI's dat/policy/livestock_units.gms)."""
    MS: str
    NUTS1: frozenset
    NUTS2: frozenset
    MAP_RR: frozenset
    DATA: dict
    p_technFact: dict
    PACT: tuple
    ARBACT: frozenset
    MCACT: tuple
    GRSACT: tuple
    RUMI: tuple
    A: tuple
    PACT_TO_IO: frozenset
    p_LUUnits: dict

    def value(self, region: str, column: str, row: str) -> float:
        """DATA(region, column, row, "Y"), 0 where CAPRI holds none."""
        return self.DATA.get((region, column, row), 0.0)


def aggregation_levels(st: PrepReqState) -> list[list[tuple[str, list[str]]]]:
    r"""The aggregates of each level of CAPRI's loop and their members (RAGG and RCMP).

    CAPRI's GAMS (feed/prep_req.gms l. 23-56):

        SET NTSY /N1*N3/;
        ...
        LOOP( NTSY$(not (SAMEAS(NTSY,"N1") and CARD(types)=0)),
              if (SAMEAS(NTSY,"N1"), RAGG(NUTS2) = YES; );
              if (SAMEAS(NTSY,"N2"), RAGG(NUTS1) = YES; );
              if (SAMEAS(NTSY,"N3"), RAGG(MS) = YES; );
            LOOP(RAGG,
                if(SAMEAS(NTSY,"N1"), RCMP(types) $ MAP_RR(RAGG,types) = YES );
                if ( SAMEAS(NTSY,"N2"), RCMP(NUTS2) $ MAP_RR(RAGG,NUTS2) = YES; );
                if ( SAMEAS(NTSY,"N3"), RCMP(NUTS1) $ MAP_RR(RAGG,NUTS1) = YES; );

    The run has no farm types, so N1 is skipped. Returns [N2's (NUTS 1 region, its regional units), N3's (member
    state, its NUTS 1 regions)], each list in the codes' order.

    Departures from CAPRI: none."""
    nuts1_level = [(region, sorted(member for member in st.NUTS2 if (region, member) in st.MAP_RR))
                   for region in sorted(st.NUTS1)]
    member_state_level = [(st.MS, sorted(member for member in st.NUTS1 if (st.MS, member) in st.MAP_RR))]
    return [nuts1_level, member_state_level]


def DATA_NONF_LEVL_of_members(st: PrepReqState, members: list[str]) -> None:
    r"""The members' non-food area: the arable activities' levels times their non-food shares.

    CAPRI's GAMS (feed/prep_req.gms l. 62):

               DATA(RCMP,"NONF","LEVL","Y") = SUM(ARBACT, DATA(RCMP,ARBACT,"LEVL","Y")*DATA(RCMP,ARBACT,"NONS","Y"));

    Departures from CAPRI: none."""
    for member in members:
        st.DATA[(member, "NONF", "LEVL")] = sum(st.value(member, activity, "LEVL") * st.value(member, activity, "NONS")
                                                for activity in st.ARBACT)


def DATA_LEVL_sum(st: PrepReqState, aggregate: str, members: list[str]) -> None:
    r"""The aggregate's activity levels: the members' sum.

    CAPRI's GAMS (feed/prep_req.gms l. 64-66):

        *          --- calculate I/O coefficients and levels for activities
        *
                   DATA(RAGG,PACT,"LEVL","Y") = SUM(RCMP, DATA(RCMP,PACT,"LEVL","Y"));

    Departures from CAPRI: none."""
    for activity in st.PACT:
        st.DATA[(aggregate, activity, "LEVL")] = sum(st.value(member, activity, "LEVL") for member in members)


def DATA_NONS_weighted(st: PrepReqState, aggregate: str, members: list[str]) -> None:
    r"""The aggregate's non-food shares of the arable activities: the members' weighted by their levels, where the
    aggregate has a level.

    CAPRI's GAMS (feed/prep_req.gms l. 68-72):

        *          --- calculate non-food shares
        *
                   DATA(RAGG,ARBACT,"NONS","Y") $ DATA(RAGG,ARBACT,"LEVL","Y")
                      = SUM(RCMP, DATA(RCMP,ARBACT,"LEVL","Y")*DATA(RCMP,ARBACT,"NONS","Y"))
                        / DATA(RAGG,ARBACT,"LEVL","Y");

    Departures from CAPRI: none."""
    for activity in st.ARBACT:
        level = st.value(aggregate, activity, "LEVL")
        if level:
            st.DATA[(aggregate, activity, "NONS")] = sum(st.value(member, activity, "LEVL")
                                                         * st.value(member, activity, "NONS")
                                                         for member in members) / level


def DATA_IO_weighted(st: PrepReqState, aggregate: str, members: list[str]) -> None:
    r"""The aggregate's input and output coefficients: the members' weighted by their levels, where the aggregate has a
    level.

    CAPRI's GAMS (feed/prep_req.gms l. 74-76):

                   DATA(RAGG,PACT,IO,"Y") $ (DATA(RAGG,PACT,"LEVL","Y") and PACT_TO_IO(PACT,IO))
                     = SUM(RCMP, DATA(RCMP,PACT,IO,"Y")*DATA(RCMP,PACT,"LEVL","Y"))
                                      /DATA(RAGG,PACT,"LEVL","Y");

    Departures from CAPRI: none."""
    for activity, item in st.PACT_TO_IO:
        level = st.value(aggregate, activity, "LEVL")
        if level:
            st.DATA[(aggregate, activity, item)] = sum(st.value(member, activity, item)
                                                       * st.value(member, activity, "LEVL")
                                                       for member in members) / level


def p_technFact_LEVL_weighted(st: PrepReqState, aggregate: str, members: list[str]) -> None:
    r"""The aggregate's technology shares of the levels: the members' weighted by their levels.

    CAPRI's GAMS (feed/prep_req.gms l. 78-80):

                   p_technFact(RAGG,PACT,"LEVL",A) =
                     (SUM(RCMP, DATA(RCMP,PACT,"LEVL","Y")*p_technFact(RCMP,PACT,"LEVL",A))
                              /DATA(RAGG,PACT,"LEVL","Y")) $ DATA(RAGG,PACT,"LEVL","Y");

    Departures from CAPRI: none."""
    for activity in st.PACT:
        level = st.value(aggregate, activity, "LEVL")
        for technology in st.A:
            share = 0.0
            if level:
                share = sum(st.value(member, activity, "LEVL")
                            * st.p_technFact.get((member, activity, "LEVL", technology), 0.0)
                            for member in members) / level
            if share:
                st.p_technFact[(aggregate, activity, "LEVL", technology)] = share
            else:
                st.p_technFact.pop((aggregate, activity, "LEVL", technology), None)


def p_technFact_IO_weighted(st: PrepReqState, aggregate: str, members: list[str]) -> None:
    r"""The aggregate's technology factors of the coefficients: the members' (one plus the factor, times the
    coefficient) weighted by their levels, over the aggregate's coefficient, minus one; where the aggregate has the
    technology, the item and a coefficient.

    CAPRI's GAMS (feed/prep_req.gms l. 82-85):

                   p_technFact(RAGG,PACT,IO,A) $ (p_technFact(RAGG,PACT,"LEVL",A) and PACT_TO_IO(PACT,IO) and DATA(RAGG,PACT,IO,"Y")) =
                      SUM(RCMP, DATA(RCMP,PACT,"LEVL","Y")
                           *(p_technFact(RCMP,PACT,IO,A)+1.)*DATA(RCMP,PACT,IO,"Y"))
                           /(DATA(RAGG,PACT,"LEVL","Y")*DATA(RAGG,PACT,IO,"Y")) - 1.;

    Departures from CAPRI: none."""
    for activity, item in st.PACT_TO_IO:
        coefficient = st.value(aggregate, activity, item)
        if not coefficient:
            continue
        level = st.value(aggregate, activity, "LEVL")
        for technology in st.A:
            if not st.p_technFact.get((aggregate, activity, "LEVL", technology), 0.0):
                continue
            factor = sum(st.value(member, activity, "LEVL")
                         * (st.p_technFact.get((member, activity, item, technology), 0.0) + 1.0)
                         * st.value(member, activity, item)
                         for member in members) / (level * coefficient) - 1.0
            if factor:
                st.p_technFact[(aggregate, activity, item, technology)] = factor
            else:
                st.p_technFact.pop((aggregate, activity, item, technology), None)


def DATA_UAAR_LEVL(st: PrepReqState, aggregate: str) -> None:
    r"""The aggregate's utilised agricultural area: the crop activities' levels times their technology shares.

    CAPRI's GAMS (feed/prep_req.gms l. 87-88):

                   DATA(RAGG,"UAAR","LEVL","Y")
                    = SUM( (MCACT,A), DATA(RAGG,MCACT,"LEVL","Y")*p_technFact(RAGG,MCACT,"LEVL",A));

    Departures from CAPRI: none."""
    st.DATA[(aggregate, "UAAR", "LEVL")] = sum(st.value(aggregate, activity, "LEVL")
                                               * st.p_technFact.get((aggregate, activity, "LEVL", technology), 0.0)
                                               for activity in st.MCACT for technology in st.A)


def aggregate_levels(st: PrepReqState) -> None:
    r"""CAPRI's loop over the levels and their aggregates (feed/prep_req.gms l. 25-97): the blocks above for each
    aggregate with more than one member (IF ( CARD(RCMP) > 1, ... ), l. 60), level after level.

    Departures from CAPRI: none."""
    for level in aggregation_levels(st):
        for aggregate, members in level:
            if len(members) > 1:
                DATA_NONF_LEVL_of_members(st, members)
                DATA_LEVL_sum(st, aggregate, members)
                DATA_NONS_weighted(st, aggregate, members)
                DATA_IO_weighted(st, aggregate, members)
                p_technFact_LEVL_weighted(st, aggregate, members)
                p_technFact_IO_weighted(st, aggregate, members)
                DATA_UAAR_LEVL(st, aggregate)


def DATA_YCOW(st: PrepReqState) -> None:
    r"""The ruminants' livestock units per hectare of fodder area, in every regional unit (the member state, its NUTS 1
    regions and regional units, CAPRI's RS after RS(NUTS1) = YES); energy maize not counted as fodder area.

    CAPRI's GAMS (feed/prep_req.gms l. 101-117):

          RS(NUTS1) = YES;
        *
        *  *** sum of livestock units for ruminats per ha of fodder area
        *
           DATA(RS,"AGGR","YCOW","Y") $
            (SUM(GRSACT, DATA(RS,GRSACT,"LEVL","Y"))
                        +DATA(RS,"OFAR","LEVL","Y")+DATA(RS,"MAIF","LEVL","Y"))
           =
              SUM(RUMI, DATA(RS,RUMI,"LEVL","Y")*p_LUUnits(RUMI))
            /(SUM(GRSACT, DATA(RS,GRSACT,"LEVL","Y"))
                           +DATA(RS,"OFAR","LEVL","Y")+DATA(RS,"MAIF","LEVL","Y")
        *                                                  correct for energy maize that should not count as fodder area
                                                      *(1-(  DATA(RS,"INDM","MAIF","Y")
                                                           /(DATA(RS,"INDM","MAIF","Y")+DATA(RS,"FEDM","MAIF","Y")))
                                                          $ (DATA(RS,"INDM","MAIF","Y")+DATA(RS,"FEDM","MAIF","Y"))));

    GAMS's $ binds tighter than the minus: the fodder maize's factor is 1 minus its industrial share, 1 where it has
    neither industrial nor feed use.

    Departures from CAPRI: none."""
    for region in sorted({st.MS} | st.NUTS1 | st.NUTS2):
        grassland_level = sum(st.value(region, activity, "LEVL") for activity in st.GRSACT)
        other_fodder_level = st.value(region, "OFAR", "LEVL")
        fodder_maize_level = st.value(region, "MAIF", "LEVL")
        if not (grassland_level + other_fodder_level + fodder_maize_level):
            continue
        industrial_use = st.value(region, "INDM", "MAIF")
        feed_use = st.value(region, "FEDM", "MAIF")
        industrial_share = industrial_use / (industrial_use + feed_use) if (industrial_use + feed_use) else 0.0
        livestock_units = sum(st.value(region, activity, "LEVL") * st.p_LUUnits.get(activity, 0.0) for activity in st.RUMI)
        st.DATA[(region, "AGGR", "YCOW")] = livestock_units / (grassland_level + other_fodder_level
                                                               + fodder_maize_level * (1.0 - industrial_share))


def prep_req(st: PrepReqState) -> PrepReqState:
    """CAPREG's feed/prep_req.gms in its order on the state (module docstring). Returns the state."""
    aggregate_levels(st)
    DATA_YCOW(st)
    return st
