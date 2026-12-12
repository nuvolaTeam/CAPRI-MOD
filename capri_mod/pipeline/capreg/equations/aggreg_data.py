r"""CAPREG's aggregation from the regional units to the NUTS 1 regions and from those to the member state after the
feed and fertiliser steps (capreg/aggreg_data.gms; CAPRI star 3.0, called at capreg.gms l. 2126 with
P_weightFeedMinMaxSharesWithCorrFactorsFlag 0).

st is the base-year feed distribution's state (capri_mod/feed/equations/fedtrm_prep.FedtrmState, as
capri_mod/pipeline/capreg/base_year_feed.base_year_feed leaves it), with capreg_p_technFact (every row's technology
factors) and CAPRI's sets the statements read (MCACT, TACT, T_TACT, IOT, FRMBAL, FNUT, FOUT, PACT, REQSR, RU, MAP_RR).
supply/aggreg.gms is the model's port (capri_mod/feed/equations/aggreg.py, CAPREG_BLOCKS).

One function per CAPRI statement block. Departures from CAPRI: none in the functions; supply/aggreg.gms's fertiliser
parts (l. 90-96, 186-238) are not run until the fertiliser distribution is ported (aggreg.py's docstring), and the
statements run on "Y" only, the one year of the state (CAPRI's BYRS holds the base period's years too, which the
base-year results do not carry).
"""
from __future__ import annotations

from capri_mod.feed.equations import aggreg as supply_aggreg

#: GAMS's EPS in a comparison
EPS = 1e-300


def DATA_per_head_of_unit(st, RAGG: str) -> None:
    r"""An aggregate that is a regional unit itself (a NUTS 1 region or member state with one unit): its requirements
    and feed input coefficients per head stored in DATA from the feed distribution's results.

    CAPRI's GAMS (capreg/aggreg_data.gms l. 34-43):

        *        *** store requirements per head in data matrix
        *
                   DATA(RAGG,MAACT,REQSR,"Y") $ DATA(RAGG,MAACT,"LEVL","Y")
                     = SUM(A, p_animReq(RAGG,MAACT,A,REQSR) * v_actLevl.L(RAGG,MAACT,A)) / DATA(RAGG,MAACT,"LEVL","Y");
        *
        *        *** store feeding per head in data matrix
        *
                   DATA(RAGG,MAACT,FEED,"Y") $ DATA(RAGG,MAACT,"LEVL","Y")
                     = SUM(A, v_feedInpCoeff.L(RAGG,MAACT,A,FEED)*v_actLevl.L(RAGG,MAACT,A )) / DATA(RAGG,MAACT,"LEVL","Y");

    DATA changed in place. Departures from CAPRI: none."""
    for activity in st.MAACT:
        level = st.DATA.get((RAGG, activity, "LEVL"), 0.0)
        if not level:
            continue
        for item in st.REQSR:
            st.DATA[(RAGG, activity, item)] = sum(st.p_animReq.get((RAGG, activity, t, item), 0.0)
                                                  * st.v_actLevl_L.get((RAGG, activity, t), 0.0) for t in st.A) / level
        for feed in st.FEED:
            st.DATA[(RAGG, activity, feed)] = sum(st.v_feedInpCoeff_L.get((RAGG, activity, t, feed), 0.0)
                                                  * st.v_actLevl_L.get((RAGG, activity, t), 0.0) for t in st.A) / level


def DATA_aggregate_activity_information(st, RAGG: str, RCMP: tuple) -> None:
    r"""An aggregate with more than one member: the production rows, fodder maize's industrial and feed use and the
    farm balances of the nutrients and manure the sums of its members', the activities' levels their sums, the input
    and output coefficients their level-weighted means, the unit values their production-weighted means.

    CAPRI's GAMS (capreg/aggreg_data.gms l. 61-77):

                   DATA(RAGG,"GROF",ROWS,BYRS)  = SUM(RCMP,DATA(RCMP,"GROF",ROWS,BYRS));
                   DATA(RAGG,COLS,ROWS,BYRS) $ ((SAMEAS(COLS,"INDM") or SAMEAS(COLS,"FEDM")) $ SAMEAS(ROWS,"MAIF"))
                                                = SUM(RCMP,DATA(RCMP,COLS,ROWS,BYRS));
        *
                   DATA(RAGG,FRMBAL,FNUT,"Y")  = SUM(RCMP,DATA(RCMP,FRMBAL,FNUT,"Y"));
                   DATA(RAGG,FRMBAL,FOUT,"Y")  = SUM(RCMP,DATA(RCMP,FRMBAL,FOUT,"Y"));
        *
                   DATA(RAGG,PACT,"LEVL",BYRS)  = SUM(RCMP,DATA(RCMP,PACT,"LEVL",BYRS));
        *
                   DATA(RAGG,PACT,IO,BYRS) $ PACT_TO_IO(PACT,IO)
                        = (SUM(RCMP,DATA(RCMP,PACT,IO,BYRS)*DATA(RCMP,PACT,"LEVL",BYRS))/DATA(RAGG,PACT,"LEVL",BYRS))
                                                                                                $ DATA(RAGG,PACT,"LEVL",BYRS);
        *
                   DATA(RAGG,"UVAG",ROWS,"Y") =
                          (SUM(RCMP, DATA(RCMP,"UVAG",ROWS,"Y") * DATA(RCMP,"GROF",ROWS,"Y"))/DATA(RAGG,"GROF",ROWS,"Y"))
                                                                                                $ DATA(RAGG,"GROF",ROWS,"Y");

    DATA changed in place, on "Y". Departures from CAPRI: none."""
    D = st.DATA
    members = tuple(RCMP)
    production_rows = {row for (region, column, row) in D if column == "GROF" and (region == RAGG or region in members)}
    for row in production_rows:
        D[(RAGG, "GROF", row)] = sum(D.get((member, "GROF", row), 0.0) for member in members)
    for column in ("INDM", "FEDM"):
        D[(RAGG, column, "MAIF")] = sum(D.get((member, column, "MAIF"), 0.0) for member in members)
    for column in st.FRMBAL:
        for row in tuple(st.FNUT) + tuple(st.FOUT):
            D[(RAGG, column, row)] = sum(D.get((member, column, row), 0.0) for member in members)
    for activity in st.PACT:
        D[(RAGG, activity, "LEVL")] = sum(D.get((member, activity, "LEVL"), 0.0) for member in members)
    for activity, item in st.PACT_TO_IO:
        if activity not in st.PACT:
            continue
        level = D.get((RAGG, activity, "LEVL"), 0.0)
        D[(RAGG, activity, item)] = (sum(D.get((member, activity, item), 0.0) * D.get((member, activity, "LEVL"), 0.0)
                                         for member in members) / level) if level else 0.0
    valued_rows = {row for (region, column, row) in D if column == "UVAG" and (region == RAGG or region in members)}
    for row in valued_rows:
        production = D.get((RAGG, "GROF", row), 0.0)
        D[(RAGG, "UVAG", row)] = (sum(D.get((member, "UVAG", row), 0.0) * D.get((member, "GROF", row), 0.0)
                                      for member in members) / production) if production else 0.0


def members_of(st, RAGG: str, level: str) -> tuple:
    r"""The members aggregated into RAGG: its regional units at NUTS 1, its NUTS 1 regions at the member state.

    CAPRI's GAMS (capreg/aggreg_data.gms l. 47-54):

                option kill=RCMP;
        *
                if ( SAMEAS(NTS,"N1"),
                   RCMP(RU)    $ (MAP_RR(RAGG,RU))     = YES;
                else
                   RCMP(NUTS1) $ (MAP_RR(RAGG,NUTS1))  = YES;
                );

                RCMP(RAGG) = NO;

    Departures from CAPRI: none."""
    candidates = set(st.RU) if level == "N1" else set(st.NUTS1_ALL)
    return tuple(sorted(member for parent, member in st.MAP_RR
                        if parent == RAGG and member in candidates and member != RAGG))


def aggreg_data(st) -> None:
    r"""capreg/aggreg_data.gms: the NUTS 1 regions (NTS "N1"), then the member state; an aggregate that is a regional
    unit stores its per-head requirements and feed, one with more than one member takes its members' information and
    supply/aggreg.gms (CAPREG_BLOCKS).

    CAPRI's GAMS (capreg/aggreg_data.gms l. 24-89, the loops):

          LOOP( NTS,
             option kill=RAGG;
            if ( SAMEAS(NTS,"N1"),
               RAGG(NUTS1) = YES;
            else
               RAGG(MS)    = YES;
            );
            LOOP(RAGG $ RU(RAGG), [DATA_per_head_of_unit] );
            LOOP(RAGG $ (NOT RU(RAGG)),
                [members_of]
                IF ( CARD(RCMP) > 1,
                   [DATA_aggregate_activity_information]
        $batinclude 'supply\aggreg.gms' RAGG RCMP RCMP
                );
             );
          );

    st.NUTS1_ALL the member state's NUTS 1 regions (CAPRI's NUTS1 it maps to, the member state itself where it is one).
    Departures from CAPRI: none."""
    units = set(st.RU)
    for level, aggregates in (("N1", tuple(st.NUTS1_ALL)), ("MS", (st.MS,))):
        for RAGG in aggregates:
            if RAGG in units:
                DATA_per_head_of_unit(st, RAGG)
        for RAGG in aggregates:
            if RAGG in units:
                continue
            RCMP = members_of(st, RAGG, level)
            if len(RCMP) > 1:
                DATA_aggregate_activity_information(st, RAGG, RCMP)
                for block in supply_aggreg.CAPREG_BLOCKS:
                    block(st, RAGG, RCMP)
