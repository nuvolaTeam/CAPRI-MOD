r"""CAPTRD's statements of captrd/aggreg_and_report.gms (CAPRI star 3.0, included by captrd.gms l. 1250): the
reporting aggregates of the results, the EU aggregates of the member states, the product groups, the activity
aggregates, the outputs and prices, as named functions.

CAPRI's GAMS statement of each block is in the docstring of the function that computes it (one function per statement
block, named after the assigned symbol). capri_mod/pipeline/captrd/aggreg_report.py (aggreg_and_report) holds the loops
over the regions, positions and years, the sets and the $-conditions, and calls them; a function computes one record's
value from the records its right-hand side reads. A zero result deletes the record, as in GAMS.
"""
from __future__ import annotations

from typing import Iterable, Tuple


def p_result_MAPR_HFCS(prci_maiz: float, coef_maiz: float) -> float:
    r"""MAPR.HFCS of a member state in an ex-ante year: isoglucose made from the maize processed (PRCI.MAIZ) at the
    coefficient of MAIZ (0.6, baseline/load_aglink2023dgAgri.gms l. 44-47).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 70-71):

           P_Result(MSincl,"MAPR","HFCS",ExAnte,Scen)
            = P_Result(MSincl,"PRCI","MAIZ",ExAnte,Scen) * p_coefHFCS("MAIZ");

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return prci_maiz * coef_maiz


def p_result_HCOS_HFCS_MS(terms: Iterable[Tuple[float, float, bool]]) -> float:
    r"""HCOS.HFCS of a member state in an ex-ante year: the isoglucose share of sweetener consumption, DG AGRI's of
    the Aglink regions CurEuropAgg the member belongs to (MS_TO_RMSAGG), summed over them.

    terms: per aggregate (DGAgri of the year, DGAgri of %lst_dgagri%, the year after %lst_dgagri%). GAMS's $ binds to
    the operand before it, the SUM over Lst_DGAgri: that term is added after %lst_dgagri%, the year's own term always.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 73-77):

           P_Result(MSincl,"HCOS","HFCS",ExAnte,Scen)
            = SUM(MS_TO_RMSAGG(MSincl,CurEuropAgg), P_Result(CurEuropAgg,"HCOS","HFCS",ExAnte,"DGAgri")
        *                    - Special case PRCI (for HFCS) has been entered as an expert support => no DG agri support on MS level
                                                  + SUM(Lst_DGAgri, P_Result(CurEuropAgg,"HCOS","HFCS",Lst_DGAgri,"DGAgri"))
                                                  $ (OrdT(exAnte) GT OrdT("%lst_dgagri%")));

    Departures from CAPRI: none in the arithmetic: the sum over the member's aggregates is CAPRI's (a member of two of
    CurEuropAgg, as EU014000 and EU27yr19, would get the sum of both shares; DG AGRI's data of the reference run hold
    no HCOS.HFCS, so the sum is zero there); the loops in the caller (aggreg_report.aggreg_and_report)."""
    return sum(own + (lst if after else 0.0) for own, lst, after in terms)


def p_result_HCOM_HFCS_MS(hcom_suga: float, hcos_hfcs: float) -> float:
    r"""HCOM.HFCS of a member state in an ex-ante year: the isoglucose consumption from the sugar consumption and the
    share, HCOM.SUGA x s / (1 - s).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 79-81):

           P_Result(MSincl,"HCOM","HFCS",ExAnte,Scen)
            = P_Result(MSincl,"HCOM","SUGA",ExAnte,Scen)
            * P_Result(MSincl,"HCOS","HFCS",ExAnte,Scen)/(1-P_Result(MSincl,"HCOS","HFCS",ExAnte,Scen));

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return hcom_suga * hcos_hfcs / (1.0 - hcos_hfcs)


def p_result_DGAgri_REGAGG(own: float, members: Iterable[float]) -> float:
    r"""DGAgri of a regional aggregate (the market balance positions and the activity levels): its own where it has
    one, otherwise the sum of its members'.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 89-92):

           P_Result(REGAGG,MrkBalee,S_RowsEst,YearsCur,"DGAgri")
            = P_Result(REGAGG,MrkBalee,S_RowsEst,YearsCur,"DGAgri")
              + SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,MrkBalee,S_RowsEst,YearsCur,"DGAgri"))
              $ (NOT P_Result(REGAGG,MrkBalee,S_RowsEst,YearsCur,"DGAgri"));

    Departures from CAPRI: none in the arithmetic (the same rule for LEVL, l. 97-100); the loops in the caller
    (aggreg_report.aggreg_and_report)."""
    return own if own else sum(members)


def p_result_sum_REGAGG(members: Iterable[float]) -> float:
    r"""A regional aggregate's position as the sum of its member states' (REGAGG_FROM_MS): DGAgri1 (l. 94-95,
    102-103), the activity levels and the population (l. 116-119), the market balance positions (l. 125-126), the
    herds (l. 249-252).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 116-119):

           P_Result(REGAGG,S_ColsEst,"LEVL",Years,Scen)
              = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,S_ColsEst,"LEVL",Years,Scen));
           P_Result(REGAGG,"INHA","LEVL",Years,Scen)
              = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,"INHA","LEVL",Years,Scen));

    Departures from CAPRI: none in the arithmetic; the same sum for the statements of l. 94-95, 102-103, 125-126 and
    249-252; the loops in the caller (aggreg_report.aggreg_and_report)."""
    return sum(members)


def p_result_INHA_rows_REGAGG(terms: Iterable[Tuple[float, float]], inha_levl: float) -> float:
    r"""Per caput consumption of a regional aggregate (INHA of a row other than LEVL): the members' weighted by their
    population. terms: (INHA of the row, INHA.LEVL) per member; inha_levl: the aggregate's INHA.LEVL.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 132-134):

           P_Result(REGAGG,"INHA",S_RowsEst,Years,Scen)  $ ((NOT SAMEAS(S_RowsEst,"LEVL")) $ P_Result(REGAGG,"INHA","LEVL",Years,Scen))
              = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,"INHA",S_RowsEst,Years,Scen)*P_Result(MS,"INHA","LEVL",Years,Scen))
              / P_Result(REGAGG,"INHA","LEVL",Years,Scen);

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(v * w for v, w in terms) / inha_levl


def p_result_EXPE_REGAGG(terms: Iterable[Tuple[float, float]], inha_levl: float) -> float:
    r"""Per caput expenditure of a regional aggregate (EXPE): the members' weighted by their population. terms: (EXPE,
    INHA.LEVL) per member; inha_levl: the aggregate's INHA.LEVL.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 139-141):

           P_Result(REGAGG,"EXPE",S_RowsEst,Years,Scen)  $ (P_Result(REGAGG,"HCOM",S_RowsEst,Years,Scen) $ P_Result(REGAGG,"INHA","LEVL",Years,Scen))
              = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,"EXPE",S_RowsEst,Years,Scen)* P_Result(MS,"INHA","LEVL",Years,Scen))
              / P_Result(REGAGG,"INHA","LEVL",Years,Scen);

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(v * w for v, w in terms) / inha_levl


def p_result_IO_REGAGG(terms: Iterable[Tuple[float, float]], levl: float) -> float:
    r"""An input or output coefficient of an activity of a regional aggregate (PACT_TO_IO): the members' weighted by
    their activity levels. terms: (LEVL, the coefficient) per member; levl: the aggregate's LEVL.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 147-150):

           P_Result(REGAGG,MPACT,S_RowsEst,Years,Scen)  $ (PACT_TO_IO(MPACT,S_RowsEst)
              and (P_Result(REGAGG,MPACT,"LEVL",Years,Scen)GT eps))
              = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,MPACT,"LEVL",Years,Scen)*
                P_Result(MS,MPACT,S_RowsEst,Years,Scen)) / P_Result(REGAGG,MPACT,"LEVL",Years,Scen);

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(w * v for w, v in terms) / levl


def p_result_YILD_REGAGG(outputs: Iterable[float]) -> float:
    r"""YILD of an activity of a regional aggregate: the sum of its output coefficients (PACT_TO_Y).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 152-153):

           P_Result(REGAGG,MPACT,"YILD",Years,Scen)  $  P_Result(REGAGG,MPACT,"LEVL",Years,Scen)
            = SUM(PACT_TO_Y(MPACT,O), P_Result(REGAGG,MPACT,O,Years,Scen));

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(outputs)


def p_result_UVAG(eaag: float, grof: float) -> float:
    r"""UVAG, the unit value at the farm gate: EAAG / GROF x 1000 (the regional aggregates' rows, l. 159-160; the
    product groups of the aggregates and member states, l. 214-215).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 159-160):

           P_Result(REGAGG,"UVAG",S_RowsEst,Years,Scen) $ P_Result(REGAGG,"GROF",S_RowsEst,Years,Scen)
              = P_Result(REGAGG,"EAAG",S_RowsEst,Years,Scen) / P_Result(REGAGG,"GROF",S_RowsEst,Years,Scen) * 1000.;

    Departures from CAPRI: none in the arithmetic (the same for the groups, l. 214-215); the loops in the caller
    (aggreg_report.aggreg_and_report)."""
    return eaag / grof * 1000.0


def p_result_UVAD(expe: float, inha: float) -> float:
    r"""UVAD, the consumer price: EXPE / INHA x 1000 (per caput expenditure over per caput consumption; the regional
    aggregates' rows, l. 162-163; the groups, l. 219-220).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 162-163):

           P_Result(REGAGG,"UVAD",S_RowsEst,Years,Scen)  $ P_Result(REGAGG,"INHA",S_RowsEst,Years,Scen)
              =  P_Result(REGAGG,"EXPE",S_RowsEst,Years,Scen)/P_Result(REGAGG,"INHA",S_RowsEst,Years,Scen) * 1000.;

    Departures from CAPRI: none in the arithmetic (the same for the groups, l. 219-220); the loops in the caller
    (aggreg_report.aggreg_and_report)."""
    return expe / inha * 1000.0


def p_result_CCSP(uvad: float, uvag: float) -> float:
    r"""The consumer price margin UVAD - UVAG of a regional aggregate's row. CAPRI writes it to the column "CCSP", not
    to CSSP, the column of the estimation (S_ColsEst) and of the groups (l. 222-223): the aggregates' rows get no CSSP
    and the reporting (ColsOut) has no CCSP.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 165-166):

           P_Result(REGAGG,"CCSP",S_RowsEst,Years,Scen)  $ (P_Result(REGAGG,"UVAG",S_RowsEst,Years,Scen) and P_Result(REGAGG,"UVAD",S_RowsEst,Years,Scen))
              = P_Result(REGAGG,"UVAD",S_RowsEst,Years,Scen)  - P_Result(REGAGG,"UVAG",S_RowsEst,Years,Scen);

    Departures from CAPRI: none: the column CCSP is kept as coded (CAPRI-ERROR, a typo of CSSP; KNOWN_ISSUES); the
    loops in the caller (aggreg_report.aggreg_and_report)."""
    return uvad - uvag


def p_result_TOOU_REGAGG(terms: Iterable[Tuple[float, float]]) -> float:
    r"""TOOU, the revenue of an activity of a regional aggregate: its input and output coefficients (PACT_TO_IO)
    valued at the aggregate's UVAG, x 0.001. terms: (the coefficient, UVAG of the row).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 170-172):

           P_Result(REGAGG,MPACT,"TOOU",Years,Scen)  $ P_Result(REGAGG,MPACT,"LEVL",Years,Scen)
              = SUM( S_RowsEst $ PACT_TO_IO(MPACT,S_RowsEst), P_Result(REGAGG,MPACT,S_RowsEst,Years,Scen) *
                P_Result(REGAGG,"UVAG",S_RowsEst,Years,Scen)) * 0.001;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(c * p for c, p in terms) * 0.001


def p_result_HCOS_HFCS_regAgg(hcom_hfcs: float, hcom_suga: float) -> float:
    r"""HCOS.HFCS of a regional aggregate in an ex-ante year: isoglucose over isoglucose and sugar consumption.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 176-179):

           P_Result(regAgg,"HCOS","HFCS",ExAnte,Scen)
              $(P_Result(regAgg,"HCOM","HFCS",ExAnte,Scen)+P_Result(regAgg,"HCOM","SUGA",ExAnte,Scen))
              = P_Result(regAgg,"HCOM","HFCS",ExAnte,Scen)
              /(P_Result(regAgg,"HCOM","HFCS",ExAnte,Scen)+P_Result(regAgg,"HCOM","SUGA",ExAnte,Scen))

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return hcom_hfcs / (hcom_hfcs + hcom_suga)


def p_result_OAGG(members: Iterable[float]) -> float:
    r"""A market balance position of a product group (OAGG) where it has none: the sum over the group's rows
    (R_T_OAGG), for the regional aggregates and the member states.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 203-204):

           P_Result(ROut,MrkBaleE,OAGG,Years,Scen) $ (NOT P_Result(ROut,MrkBaleE,OAGG,Years,Scen))
                = SUM(R_T_OAGG(OAGG,ROWS),  P_Result(ROut,MrkBaleE,ROWS,Years,Scen));

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(members)


def p_result_S1COM_HFCS(mapr_hfcs: float, hcom_hfcs: float) -> float:
    r"""S1COM.HFCS, the self-sufficiency of isoglucose: production over consumption.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 208-209):

           P_Result(rOut,"S1COM","HFCS",ExAnte,Scen) $ P_Result(rOut,"HCOM","HFCS",ExAnte,Scen)
            = P_Result(rOut,"MAPR","HFCS",ExAnte,Scen)/P_Result(rOut,"HCOM","HFCS",ExAnte,Scen);

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return mapr_hfcs / hcom_hfcs


def p_result_INHA_OAGG(members: Iterable[float]) -> float:
    r"""Per caput consumption of a product group: the sum over its rows.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 217):

           P_Result(ROut,"INHA" ,OAGG,Years,Scen)    = SUM(R_T_OAGG(OAGG,ROWS),  P_Result(ROut,"INHA" ,ROWS,Years,Scen));

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(members)


def p_result_CSSP_OAGG(uvad: float, uvag: float) -> float:
    r"""CSSP of a product group: UVAD - UVAG.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 222-223):

           P_Result(ROut,"CSSP",OAGG,Years,Scen) $ (P_Result(ROut,"UVAD",OAGG,Years,Scen) and P_Result(ROut,"UVAG",OAGG,Years,Scen))
               = P_Result(ROut,"UVAD",OAGG,Years,Scen) - P_Result(ROut,"UVAG",OAGG,Years,Scen);

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return uvad - uvag


def p_result_PROD_act(levl: float, yild: float) -> float:
    r"""PROD of an estimated column: LEVL x YILD x 0.001 (also for BASM).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 233-234):

           P_Result(ROut,S_ColsEst,"PROD",Years,Scen)
               = P_Result(ROut,S_ColsEst,"LEVL",Years,Scen) * P_Result(ROut,S_ColsEst,"YILD",Years,Scen) * 0.001;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return levl * yild * 0.001


def p_result_PIGL00_Herd_ExpostT(grof_ypig: float, pigf_ydays_pdata: float) -> float:
    r"""The piglets' herd in an ex-post year: the piglets produced (GROF.YPIG) x the days a piglet is kept (PIGF.YDAYS
    of p_data) / 365.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 241-242):

           P_Result(MS,"PIGL00","Herd",ExpostT,Scen)
             =   P_Result(MS,"GROF","YPIG",ExpostT,Scen)  * P_Result(MS,"PIGF","YDAYS",ExpostT,"p_data") / 365;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return grof_ypig * pigf_ydays_pdata / 365.0


def p_result_PIGL00_Herd_exanteT(grof_ypig: float, pigf_ydays_bast: float, pigf_ydays_basm: float) -> float:
    r"""The piglets' herd in an ex-ante year without data: as l. 241-242 with PIGF.YDAYS of BAST, or of BASM without
    BAST.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 243-246):

           P_Result(MS,"PIGL00","Herd",exanteT,Scen)
             =   P_Result(MS,"GROF","YPIG",exanteT,Scen)
             *  ( P_Result(MS,"PIGF","YDAYS",exanteT,"BAST")
                + P_Result(MS,"PIGF","YDAYS",exanteT,"BASM") $ (not P_Result(MS,"PIGF","YDAYS",exanteT,"BAST")))/ 365;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return grof_ypig * (pigf_ydays_bast + (pigf_ydays_basm if not pigf_ydays_bast else 0.0)) / 365.0


def p_result_Days_REGAGG(herd: float, levl: float) -> float:
    r"""DAYS of an animal activity of a regional aggregate: Herd / LEVL x 365.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 254-255):

           P_Result(REGAGG,MAACT,"Days",Years,Scen) $ P_Result(REGAGG,MAACT,"LEVL",Years,Scen)
             = P_Result(REGAGG,MAACT,"Herd",Years,Scen) / P_Result(REGAGG,MAACT,"LEVL",Years,Scen) *365;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return herd / levl * 365.0


def p_result_PIGF_YDays_REGAGG(pigl00_herd: float, grof_ypig: float) -> float:
    r"""PIGF.YDays of a regional aggregate: the piglets' herd / GROF.YPIG x 365.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 256-257):

           P_Result(REGAGG,"PIGF","YDays",Years,Scen) $ P_Result(REGAGG,"GROF","YPIG",Years,Scen)
             = P_Result(REGAGG,"PIGL00","Herd",Years,Scen) / P_Result(REGAGG,"GROF","YPIG",Years,Scen) *365;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return pigl00_herd / grof_ypig * 365.0


def p_result_ActAggT_LEVL(members: Iterable[float], grof_ypig: float = 0.0) -> float:
    r"""LEVL of an activity aggregate (ActAggT) where it has none: the sum over its members (P_T_ActAgg), for PIGS
    plus the piglets produced, GROF.YPIG (the caller passes 0 for the other aggregates).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 262-264):

           P_Result(ROut,ActAggT,"LEVL",Years,Scen) $ (NOT P_Result(ROut,ActAggT,"LEVL",Years,Scen))
             =  SUM(P_T_ActAgg(OUTPtrd,ActAggT),P_Result(ROut,OUTPtrd,"LEVL",Years,Scen))
             +  P_Result(Rout,"GROF","YPIG",Years,Scen) $ SAMEAS(ActAggT,"PIGS");

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(members) + grof_ypig


def p_result_ActAggT_HERD(members: Iterable[float], pigl00_herd: float = 0.0) -> float:
    r"""HERD of an activity aggregate: the sum over its members, for PIGS plus the piglets' herd.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 266-268):

           P_Result(Rout,ActAggT,"HERD",Years,Scen) $ P_Result(Rout,ActAggT,"LEVL",Years,Scen)
             =  SUM(P_T_ActAgg(OUTPtrd,ActAggT),P_Result(Rout,OUTPtrd,"HERD",Years,Scen))
             +  P_Result(Rout,"PIGL00","HERD",Years,Scen) $ SAMEAS(ActAggT,"PIGS");

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(members) + pigl00_herd


def p_result_ActAggT_DAYS(herd: float, levl: float) -> float:
    r"""DAYS of an activity aggregate: HERD / LEVL x 365.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 270-271):

           P_Result(Rout,ActAggT,"DAYS",Years,Scen) $ P_Result(Rout,ActAggT,"LEVL",Years,Scen)
             = P_Result(Rout,ActAggT,"HERD",Years,Scen)/P_Result(Rout,ActAggT,"LEVL",Years,Scen) * 365;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return herd / levl * 365.0


def p_result_ActAggT_TOOU(terms: Iterable[Tuple[float, float]], levl: float) -> float:
    r"""TOOU of an activity aggregate: the members' weighted by their levels. terms: (LEVL, TOOU) per member.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 274-276):

           P_Result(ROut,ActAggT,"TOOU",Years,Scen) $ P_Result(ROut,ActAggT,"LEVL",Years,Scen)
              =  SUM(P_T_ActAgg(OUTPtrd,ActAggT),P_Result(ROut,OUTPtrd,"LEVL",Years,Scen)*P_Result(ROut,OUTPtrd,"TOOU",Years,Scen))
                             / P_Result(ROut,ActAggT,"LEVL",Years,Scen);

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(w * v for w, v in terms) / levl


def p_result_ActAggT_PROD(members: Iterable[float]) -> float:
    r"""PROD of an activity aggregate: the sum over its members.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 279-280):

           P_Result(ROut,ActAggT,"PROD",Years,Scen)
              =  SUM(P_T_ActAgg(OUTPtrd,ActAggT),P_Result(ROut,OUTPtrd,"PROD",Years,Scen));

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(members)


def p_result_ActAggT_YILD(prod: float, levl: float) -> float:
    r"""YILD of an activity aggregate: PROD / LEVL x 1000.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 282-283):

           P_Result(ROut,ActAggT,"YILD",Years,Scen) $ P_Result(ROut,ActAggT,"LEVL",Years,Scen)
              = P_Result(ROut,ActAggT,"PROD",Years,Scen)/P_Result(ROut,ActAggT,"LEVL",Years,Scen) * 1000;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return prod / levl * 1000.0


def p_result_PRIC(toou: float, yild: float) -> float:
    r"""PRIC of an estimated column: TOOU / YILD x 1000.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 290-291):

           P_Result(ROut,S_ColsEst,"PRIC",Years,Scen) $ P_Result(ROut,S_ColsEst,"YILD",Years,Scen)
              = P_Result(ROut,S_ColsEst,"TOOU",Years,Scen)/P_Result(ROut,S_ColsEst,"YILD",Years,Scen) * 1000.;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return toou / yild * 1000.0


def p_result_DEMD(domm: float) -> float:
    r"""DEMD: the domestic use as estimated (DOMM before its re-aggregation), for every result position.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 293):

           P_Result(ROut,"DEMD",RowsOut,Years,respos) = P_Result(ROut,"DOMM",RowsOut,Years,respos) ;

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return domm


def p_result_DOMM(dompos: Iterable[float]) -> float:
    r"""DOMM re-aggregated from its components (DOMPOS).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 294):

           P_Result(ROut,"DOMM",RowsOut,Years,Scen) = SUM(DOMPOS, P_Result(Rout,DOMPOS,RowsOut,Years,Scen));

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return sum(dompos)


def p_result_NTRD(expt: float, impt: float) -> float:
    r"""NTRD: EXPT - IMPT.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 296):

           P_Result(ROut,"NTRD",RowsOut,Years,Scen) = P_Result(ROut,"EXPT",RowsOut,Years,Scen) - P_Result(ROut,"IMPT",RowsOut,Years,Scen);

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return expt - impt


def p_result_PROD_O(grof: float) -> float:
    r"""PROD of an output row: GROF (l. 298); of a secondary product: MAPR (l. 299).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 298-299):

           P_Result(ROut,"PROD",O,Years,Scen)    = P_Result(ROUT,"GROF",O,Years,Scen);
           P_Result(ROut,"PROD",SECO,Years,Scen) = P_Result(ROUT,"MAPR",SECO,Years,Scen);

    Departures from CAPRI: none in the arithmetic (the caller passes MAPR for SECO, l. 299); the loops in the caller
    (aggreg_report.aggreg_and_report)."""
    return grof


def p_result_Lst_Expost_meta(lst_expost: int) -> float:
    r"""The EU's Lst_Expost.meta: the last ex-post year as a calendar year (OrdT(t) = t, timesets.py).

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 301):

           P_Result("EU","Lst_Expost","meta",Years,"Step3") = 2000 + (OrdT("Lst_Expost")-OrdT("2000"));

    Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the
    caller (aggreg_report.aggreg_and_report)."""
    return 2000 + (lst_expost - 2000)
