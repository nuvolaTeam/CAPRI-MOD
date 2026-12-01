r"""CAPTRD's statements of captrd/estimate_eu_trade.gms (CAPRI star 3.0, included by captrd.gms l. 1256): the EU's
trade with the rest of the world from DG AGRI's Aglink-COSIMO baseline, adjusted to keep the EU's net trade of CAPTRD's
results, and its split to the EU aggregates, as named functions.

CAPRI's GAMS statement of each block is in the docstring of the function that computes it (one function per statement
block, named after the assigned symbol or the equation). capri_mod/pipeline/captrd/eu_trade.py (estimate_eu_trade)
holds the loops over the rows and years, the sets and the solve, and calls them.
"""
from __future__ import annotations

from typing import Iterable, Tuple


def e_nettrade_(ntrd_captrd: float, v_expt: float, v_impt: float) -> float:
    r"""The net trade equation of a row and ex-ante year as its residual (zero when it holds): CAPTRD's net trade of
    the EU = the estimated exports - imports.

    CAPRI's GAMS (captrd/estimate_eu_trade.gms l. 63-66):

           e_nettrade_(S_RowsEst,ExAnte) ..
        
                   p_ReportTrade("EU","NTRD",s_rowsEst,exAnte,"CapTrd")
                     =E=  V_EstTrade("EU","EXPT",S_RowsEst,ExAnte)  - V_EstTrade("EU","IMPT",S_RowsEst,ExAnte);

    Departures from CAPRI: none in the equation; the solve is the caller's (eu_trade.solve_block), the problem
    separating by row and year."""
    return ntrd_captrd - (v_expt - v_impt)


def e_objeTrade_(terms: Iterable[Tuple[float, float, float]]) -> float:
    r"""The objective V_objeTrade: the squared relative deviations of the estimated trade from Aglink's, (V - A) / (C
    + A + 0.001) x 2, weighted by Aglink's trade A and divided by the sum of A. terms: (V, A, C) per column (IMPT,
    EXPT), row and year, C CAPTRD's trade; the terms with A = 0 drop out of both sums.

    CAPRI's GAMS (captrd/estimate_eu_trade.gms l. 68-76):

           e_objeTrade_ ..
        
        
                  V_objeTrade * SUM((S_ColsEst,S_RowsEst,ExAnte) , p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink"))
        
                           =E=  SUM((S_ColsEst,S_RowsEst,ExAnte) $ p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink") ,
                                SQR( (V_EstTrade("EU",S_ColsEst,S_RowsEst,ExAnte)- p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink"))
                                    /(p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"capTrd")+p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink")+1E-3)*2)
                               *p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink") );

    Departures from CAPRI: none in the arithmetic: the objective's equation multiplies V_objeTrade by the sum of A, so
    V_objeTrade is the weighted sum over that sum; the caller minimises it block by block (eu_trade.solve_block)."""
    terms = [(v, a, c) for v, a, c in terms if a]
    tot = sum(a for _v, a, _c in terms)
    return sum(((v - a) / (c + a + 1e-3) * 2.0) ** 2 * a for v, a, c in terms) / tot if tot else 0.0


def p_ReportTrade_Aglink(own: float, at_lst_dgagri: float) -> float:
    r"""Aglink's EU trade of a column (IMPT, EXPT; l. 86-88) or net trade (NTRD, l. 90-92) in an ex-ante year: the
    year's own, or that of %lst_dgagri% where the year has none (GAMS's $ binds to the SUM before it).

    CAPRI's GAMS (captrd/estimate_eu_trade.gms l. 86-88):

        p_ReportTrade("EU",s_colsEst,rows,exAnte,"Aglink") = p_aglinkTrd("%EU%",s_colsEst,rows,exAnte)
                                                           + sum(Lst_DGAgri, p_aglinkTrd("%EU%",s_colsEst,rows,Lst_DGAgri))
                                                           $ (not  p_aglinkTrd("%EU%",s_colsEst,rows,exAnte));

    Departures from CAPRI: none in the arithmetic (the same rule for NTRD, l. 90-92); the loops in the caller
    (eu_trade.estimate_eu_trade)."""
    return own + (at_lst_dgagri if not own else 0.0)


def p_ReportTrade_Captrd(members: Iterable[float]) -> float:
    r"""CAPTRD's EU trade of a column: the sum of the member states' Step3 (MAP_RR of the EU, EU27yr19).

    CAPRI's GAMS (captrd/estimate_eu_trade.gms l. 94):

        p_ReportTrade("EU",s_colsEst,rows,exAnte,"Captrd") = SUM(MAP_RR("%EU%",Nuts0), p_result(Nuts0,s_colsEst,rows,exAnte,"step3"));

    Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller
    (eu_trade.estimate_eu_trade)."""
    return sum(members)


def p_ReportTrade_NTRD_CapTrd(expt: float, impt: float) -> float:
    r"""CAPTRD's EU net trade: EXPT - IMPT.

    CAPRI's GAMS (captrd/estimate_eu_trade.gms l. 96):

        p_ReportTrade("EU","NTRD",rows,exAnte,"CapTrd") = p_ReportTrade("EU","EXPT",rows,exAnte,"CapTrd") - p_ReportTrade("EU","IMPT",rows,exAnte,"CapTrd");

    Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller
    (eu_trade.estimate_eu_trade)."""
    return expt - impt


def V_EstTrade_LO(captrd: float, aglink: float) -> float:
    r"""The lower bound of an estimated trade flow: the smaller of 10% of CAPTRD's and half of Aglink's.

    CAPRI's GAMS (captrd/estimate_eu_trade.gms l. 111-113):

        V_EstTrade.LO("EU",S_ColsEst,S_RowsEst,ExAnte)
           = MIN(0.1 * p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"capTrd"),
                 0.5 * p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"Aglink"));

    Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller
    (eu_trade.estimate_eu_trade)."""
    return min(0.1 * captrd, 0.5 * aglink)


def V_EstTrade_UP(captrd: float) -> float:
    r"""The upper bound of an estimated trade flow: CAPTRD's, x (1 + 1e-6).

    CAPRI's GAMS (captrd/estimate_eu_trade.gms l. 114-115):

        V_EstTrade.UP("EU",S_ColsEst,S_RowsEst,ExAnte)
           = p_ReportTrade("EU",S_ColsEst,S_RowsEst,ExAnte,"capTrd")*(1+1.E-6);

    Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller
    (eu_trade.estimate_eu_trade)."""
    return captrd * (1 + 1.e-6)


def V_EstTrade_FX(aglink_impt: float, aglink_expt: float) -> bool:
    r"""Whether a row's trade flows of a year are fixed at zero: Aglink has neither imports nor exports for it (True:
    fixed).

    CAPRI's GAMS (captrd/estimate_eu_trade.gms l. 116-117):

        V_EstTrade.FX("EU",S_ColsEst,S_RowsEst,ExAnte) $ (NOT (p_ReportTrade("EU","IMPT",S_RowsEst,ExAnte,"Aglink")
                                                              +p_ReportTrade("EU","EXPT",S_RowsEst,ExAnte,"Aglink"))) = 0;

    Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller
    (eu_trade.estimate_eu_trade)."""
    return not (aglink_impt + aglink_expt)


def p_aglinkTrade_RMEU(solution: float, members_step3: float, captrd: float) -> float:
    r"""The estimated EU trade of a column split to an EU aggregate (RMEU: EU, EU_WEST, EU_EAST) by its members' share
    of CAPTRD's gross trade of the year (MAP_RRT); where CAPTRD's EU trade is zero the record is not assigned (the
    caller).

    CAPRI's GAMS (captrd/estimate_eu_trade.gms l. 147-151):

        p_aglinkTrade(RMEU,s_colsEst,s_rowsEst,ExAnte) $ p_ReportTrade("EU",s_colsEst,s_rowsEst,exAnte,"Captrd")
        *   ... noting that EU=EU27yr19
          = p_aglinkTrade("EU",s_colsEst,s_rowsEst,ExAnte)
          * SUM(MAP_RRT(RMEU,Nuts0,exAnte), p_result(Nuts0,s_colsEst,s_rowsEst,exAnte,"step3"))
          / p_ReportTrade("EU",s_colsEst,s_rowsEst,exAnte,"Captrd");

    Departures from CAPRI: none in the arithmetic; the loops over the rows and years in the caller
    (eu_trade.estimate_eu_trade)."""
    return solution * members_step3 / captrd
