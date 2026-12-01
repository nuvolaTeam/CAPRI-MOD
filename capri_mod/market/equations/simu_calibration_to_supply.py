r"""CAPRI's per-loop updates of the market model's bounds to the supply models' results (arm/simu_calibration_to_supply.gms,
star 3.0): the fixings of small cells. capri_mod/market/feed.py (capri_feed_fixings) calls them.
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
