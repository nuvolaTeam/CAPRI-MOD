r"""CAPRI's per-loop updates of the market model's bounds to the supply models' results (arm/simu_calibration_to_supply.gms,
star 3.0): the fixings of small cells. capri_mod/market/feed.py (capri_feed_fixings) calls v_feedQuant_fixed;
capri_mod/market/supply_fixings.py the supply regions' production rules (p_hessNQSupp_trd_zero, V_prodQuant_fx;
KNOWN_ISSUES K230).
"""
from __future__ import annotations

import numpy as np


def v_feedQuant_fixed(feed_cur, feed_trd):
    r"""The products of one feed bulk of a supply region (RMSSUP, CAPRI's member states and the non-EU regions with
    supply models) whose feed use CAPRI fixes at its level for the market solve; arrays over the bulk's products.

    CAPRI's GAMS (arm/simu_calibration_to_supply.gms l. 116-130):

           v_feedQuant.Fx(RMSSUP,XX) $ (  (DATA(RMSSUP,"Feed",XX,"CUR") le 0.10)
                                        $ (DATA(RMSSUP,"Feed",XX,"TRD") le 0.50))
             =  DATA(RMSSUP,"Feed",XX,"CUR");

        *
        *  --- release fix quantity if only one feed is left in compound mix
        *
           v_feedQuant.lo(RMSSUP,XX) $ ( (SUM(FEED_TO_XX(FEED_TRD,YY) $ (feed_to_xx(feed_trd,xx) $ DATA(RMSSUP,"FEED",YY,"CUR")
                                                                           $ (v_feedQuant.lo(RMSSUP,YY) ne v_feedQuant.up(RMSSUP,YY))),1) le 1)
                                         $ (DATA(RMSSUP,"Feed",XX,"CUR") gt 1.E-6))
            =  MAX(1.E-10,MIN(  v_feedQuant.LO(RMSSUP,XX),1.E-8,
                              abs(v_feedQuant.L(RMSSUP,XX)) * P_lowLimitFactQuant));

          v_feedQuant.UP(RMSSUP,XX) $ ( (v_feedQuant.lo(RMSSUP,XX) ne v_feedQuant.up(RMSSUP,XX)) $ DATA(RMSSUP,"Feed",XX,"CUR"))
              =  abs(MAX(1,v_feedQuant.L(RMSSUP,XX))) * p_uppLimitFactQuant;

    In this project's notation: feed_cur the products' feed use at the solve's start (DATA(RMSSUP, "Feed", XX, "CUR"),
    kt), feed_trd at the trend (CAPRI's "TRD": the bulk's 2030 quantities q0); fixed where feed_cur <= 0.10 and
    feed_trd <= 0.50, released (every product of the bulk with feed_cur > 1e-6) where at most one product of the bulk
    with feed use is left free. Returns the fixed products' mask. Departures from CAPRI: none in the rule; the start
    level is the market's own feed of the bulk at the start prices (CAPRI's DATA "CUR" of the supply models' results)."""
    cur = np.asarray(feed_cur, float)
    trd = np.asarray(feed_trd, float)
    fix = (cur <= 0.10) & (trd <= 0.50)
    free = (cur != 0.0) & ~fix
    if int(free.sum()) <= 1:
        fix = fix & ~(cur > 1e-6)
    return fix


def p_hessNQSupp_trd_zero(prod_trd, young):
    r"""Whether CAPRI sets a supply region's market supply Hessian row of a product to 0 before the market solve: the
    row's terms in the market products' prices (YY over XX, the young animals' prices among them), of a product whose
    production at the trend is at most 0.10 kt, the young animals' rows aside. The terms in the prices of XX1 outside
    XX (feed energy FEDE, the land rents, INPE) and in the feed bulks' prices (FEED_TRD) stay.

    CAPRI's GAMS (arm/simu_calibration_to_supply.gms l. 356-357):

          p_hessNQSupp(RMSSUP,XX,YY,"CUR") $ ( (DATA(RMSSUP,"Prod",XX,"TRD") LE 0.10) and (not xxOmYani(XX))) = 0;
          p_hessNQSupp(RMSSUP,YY,XX,"CUR") $ ( (DATA(RMSSUP,"Prod",YY,"TRD") LE 0.10) and (not xxOmYani(YY))) = 0;

    In this project's notation: prod_trd DATA(RMSSUP, "Prod", XX, "TRD") of the row's product and supply region (kt;
    0 where CAPRI has no record, as GAMS reads a missing record), young whether the product is a young animal (CAPRI's
    xxOmYani). XX and YY are aliases (arm/arm_sets.gms l. 496), so both statements set rows: the second repeats the
    first. Departures from CAPRI: none in the rule; the model's Hessian is measured per country and summed per market
    region, so the rule is applied to each country's (CAPRI's supply region's) rows before the sum."""
    return (not bool(young)) and float(prod_trd) <= 0.10


def V_prodQuant_fx(prod_cur, prod_trd, young):
    r"""The level at which CAPRI fixes a supply region's supply-model product (XX_SUPPLY, the young animals aside) for
    the market solve, None where it stays free.

    CAPRI's GAMS (arm/simu_calibration_to_supply.gms l. 374-379, 403-404, 409-410):

          DATA(RMSSUP,"Prod",XX,"CUR") $ (    (DATA(RMSSUP,"Prod",XX,"CUR") LE 0.25)
                                            $ (DATA(RMSSUP,"Prod",XX,"TRD") GT 0.25)
                                            $ (not xxOmYani(XX))
                                            ) = 0.26;

          V_prodQuant.L(RMSSUP,XX) = DATA(RMSSUP,"Prod",XX,"CUR");
        ...
          V_prodQuant.fx(RMSSUP,XX_SUPPLY)  $ (DATA(RMSSUP,"Prod",XX_SUPPLY,"CUR") LE 0.25)
             = DATA(RMSSUP,"Prod",XX_SUPPLY,"CUR");
        ...
          V_prodQuant.fx(RMSSUP,XX_SUPPLY)  $ (DATA(RMSSUP,"Prod",XX_SUPPLY,"TRD") LE 0.0)
             = DATA(RMSSUP,"Prod",XX_SUPPLY,"TRD");

    In this project's notation: prod_cur DATA(RMSSUP, "Prod", XX, "CUR"), the supply models' latest production of the
    product (kt), prod_trd its production at the trend; the start CUR' = 0.26 where CUR <= 0.25 and TRD > 0.25 (l.
    374-379), else CUR; fixed at CUR' where CUR' <= 0.25 (l. 403-404: then CUR' = CUR), at TRD where TRD <= 0 (l.
    409-410, after). CUR' is the solve's start only: ProdNQ_'s constant is set before it (l. 360-368), so a free
    product's function is unchanged by it. Departures from CAPRI: none in the rule."""
    if bool(young):
        return None
    cur, trd = float(prod_cur), float(prod_trd)
    start = 0.26 if (cur <= 0.25 and trd > 0.25) else cur
    out = cur if start <= 0.25 else None
    if trd <= 0.0:
        out = trd
    return out
