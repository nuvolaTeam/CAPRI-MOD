r"""CAPRI's market model's start values and bounds (arm/set_start_val.gms, star 3.0): the processing quantities' and the
market prices' bounds, the fixings of the small processing and production cells.

capri_mod/market/market_bounds.py (capri_start_bounds) calls them, on the lifted system's unknowns (arrays).
"""
from __future__ import annotations

import numpy as np


def v_procQuant_bounds(Proc, lowLimitFactQuant, uppLimitFactQuant):
    r"""(v_procQuant.LO, v_procQuant.UP)(RMS, XX): a processing quantity's bounds, its level x P_lowLimitFactQuant
    (1e-5) to max(1, level) x P_uppLimitFactQuant (1e3); arrays.

    CAPRI's GAMS (arm/set_start_val.gms l. 32-37):

         v_procQuant.L (RMS,XX)          = DATA(RMS,"Proc",XX,"CUR") $ (DATA(RMS,"Proc",XX,"CUR") GT 1.E-8);
         v_procQuant.L(RM,XX)            = SUM(RMS_TO_RM(RMS,RM), v_procQuant.L (RMS,XX));
         v_procQuant.LO(RMS,XX)          = DATA(RMS,"Proc",XX,"CUR") * P_lowLimitFactQuant;
         v_procQuant.UP(RMS,XX)    $ DATA(RMS,"Proc",XX,"CUR")      = MAX(1,DATA(RMS,"Proc",XX,"CUR")) * P_uppLimitFactQuant;
         v_procQuant.fx(RMS,XX)    $ (NOT SUM(YY, ABS(p_hessNQProc(RMS,XX,YY,"CUR")+p_hessNQProc(RMS,YY,XX,"CUR")))) = DATA(RMS,"Proc",XX,"CUR");
         v_procQuant.FX(RMS,XX)    $ (v_procQuant.L(RMS,XX) LE 0.1)       = v_procQuant.L(RMS,XX);

    Departures from CAPRI: per market region's cell (CAPRI per behavioural region); the cells at or below 0.1 kt and
    those without ProcNQ_ not fixed here (the lifted system keeps their defining row; capri_mod/market/market_bounds.py):
    with market.capri_small_cells the behavioural regions' cells at or below 0.1 kt keep their level through their
    rows of the Hessian (v_procQuant_fixed, ProcessingMixin._proc_nq_params)."""
    b = np.asarray(Proc, float)
    return b * lowLimitFactQuant, np.maximum(1.0, b) * uppLimitFactQuant


def v_procQuant_fixed(Proc, limit=0.1):
    r"""CAPRI's fixing of a behavioural region's small processing cell (v_procQuant.FX where its level, DATA(RMS,
    "Proc", XX, "CUR") above 1e-8, is at most 0.1 kt): True where fixed (numbers or arrays).

    CAPRI's GAMS (arm/set_start_val.gms l. 32-37): v_procQuant_bounds' docstring.

    In this project's notation: L = Proc where Proc > 1e-8, else 0; fixed where L <= 0.1. The model holds the cell at
    its level by leaving its rows of ProcNQ_'s Hessian out (the behavioural region's ProcFudge_ then returns the
    level, capri_mod/market/processing_ad.py proc_nq_function). Departures from CAPRI: none."""
    b = np.asarray(Proc, float)
    L = np.where(b > 1e-8, b, 0.0)
    return L <= limit


def v_marketPrice_bounds(has_PMrk, level, lowLimitFactPrice, uppLimitFactPrice):
    r"""(v_marketPrice.LO, v_marketPrice.UP)(RM, XX) as price ratios: P_lowLimitFactPrice (0.1) to P_uppLimitFactPrice
    (10) where the market region has a market price in CAPRI's data, fixed at the level otherwise; arrays.

    CAPRI's GAMS (arm/set_start_val.gms l. 525-530):

         v_marketPrice.fx(Rall,XX) = 0;
         v_marketPrice.L (RM,XX) $ DATA(RM,"PMrk",XX,"CUR")   = DATA(RM,"PMrk",XX,"CUR");
         v_marketPrice.LO(RM,XX) $ DATA(RM,"PMrk",XX,"CUR")   = DATA(RM,"PMrk",XX,"CUR") * P_lowLimitFactPrice;
         v_marketPrice.UP(RM,XX) $ DATA(RM,"PMrk",XX,"CUR")   = DATA(RM,"PMrk",XX,"CUR") * (P_uppLimitFactPrice
        $ifi "%scenarioGroup%%shocktype%%simy%"=="agClim50iiimin2030"                      -P_uppLimitFactPrice*.85 $ sameas(XX,"FPRI")
                                                                                                               );

    Departures from CAPRI: in ratios to CAPRI's price (the model's unknowns), the cells without a price fixed at their
    start level (CAPRI's at 0: no market price); the agClim50 scenario's FPRI bound not ported; the PMrk_ cells'
    ratio floored at 1e-3 instead (capri_mod/market/bilateral.py pmrk_ratios)."""
    has = np.asarray(has_PMrk, bool)
    return np.where(has, lowLimitFactPrice, level), np.where(has, uppLimitFactPrice, level)


def v_marketPrice_yani_bounds(level, uppLimitFactPrice):
    r"""(v_marketPrice.LO, v_marketPrice.UP)(RM, xxOmYani): a young-animal market price's bounds, -+|level + 10| x
    P_uppLimitFactPrice (10) x 10, negative prices allowed (numbers or arrays).

    CAPRI's GAMS (arm/set_start_val.gms l. 536-537):

         v_marketPrice.UP(RM,xxOmYani) $ DATA(RM,"PMrk",xxOmYani,"CUR")    =  abs(v_marketPrice.L(RM,xxOmYani)+10) * P_uppLimitFactPrice * 10;
         v_marketPrice.LO(RM,xxOmYani) $ DATA(RM,"PMrk",xxOmYani,"CUR")    = -abs(v_marketPrice.L(RM,xxOmYani)+10) * P_uppLimitFactPrice * 10;

    In this project's notation: level = v_marketPrice.L(RM, xxOmYani) at the market's start, DATA(RM, "PMrk",
    xxOmYani, "CUR") (l. 526). CAPRI's young-animal market prices are normalised to 1 at its calibration point (Data_CAL
    PMRK 1.0 for its six young-animal goods, data_market_1730defaulta.gdx) and its producer prices follow them with
    multiplicative margins (PPri_, arm/market_model.gms l. 3046-3059), so v_marketPrice is the model's price ratio and
    the bounds apply to the ratios as they are (+-1100 at the start level 1). CAPRI sets them at the market's start
    (cgemrk/ini_ref.gms l. 50, 102) and carries them through the simulation (arm/simu_prestep.gms l. 152-153).
    Departures from CAPRI: the widening of a bound that binds (cgemrk/widen_bounds.gms l. 212-218) not ported (no bound
    reached in the model's runs); the aggregates' (rmtpAgg) bounds of l. 557-558 not needed (the model clears no
    aggregate's young-animal market)."""
    up = np.abs(np.asarray(level, float) + 10.0) * uppLimitFactPrice * 10.0
    return -up, up


def V_prodQuant_fixed(Prod, MLK, xxOmYani=False):
    r"""CAPRI's fixing of a market region's small production cell (V_prodQuant.fx where DATA(RMS, "Prod", XX, "CUR")
    is at most 0.1 kt, at most 0.01 kt for raw milk and the dairy products, the young animals never): True where fixed
    (numbers or arrays).

    CAPRI's GAMS (arm/set_start_val.gms l. 140-141):

         V_prodQuant.fx(RMS,XX)  $ ( (DATA(RMS,"Prod",XX,"CUR") LE 0.1)  and (not MLK(XX)) and (not xxOmYani(XX)))  = DATA(RMS,"Prod",XX,"CUR");
         V_prodQuant.fx(RMS,XX)  $ ( (DATA(RMS,"Prod",XX,"CUR") LE 0.01) and (MLK(XX)) )                            = DATA(RMS,"Prod",XX,"CUR");

    In this project's notation: Prod = DATA(RMS, "Prod", XX, "CUR"), taken at the market's base (CAPRI's 2030
    calibration point, Data_CAL PROD at CAL, the supply function's constant); MLK and xxOmYani the set memberships
    (CAPRI's MLK, capri_data/codes/capri/MLK.csv). A fixed
    cell has no ProdNQ_ (its domain needs v_prodQuant.lo ne v_prodQuant.up, arm/market_model.gms l. 1529-1541): the
    model leaves the cell's row of the supply function out, so that the region's production of the product stays at its
    level (SupplyFixingsMixin._prodnq_rows). Departures from CAPRI: none."""
    p = np.asarray(Prod, float)
    mlk = np.asarray(MLK, bool)
    return np.where(mlk, p <= 0.01, (p <= 0.1) & ~np.asarray(xxOmYani, bool))


def v_feedQuant_fixed_start(Feed, RMSSUP=False, limit=0.5):
    r"""CAPRI's fixing at the start of a market region's small feed cell (v_feedQuant.Fx where DATA(RMS, "Feed", XX,
    "CUR") is at most 0.5 kt): True where fixed (numbers or arrays). For the supply regions (RMSSUP) the per-loop rule of
    simu_calibration_to_supply.gms l. 116-130 re-sets their feed cells before every solve
    (equations/simu_calibration_to_supply.py v_feedQuant_fixed), so this one holds for the others.

    CAPRI's GAMS (arm/set_start_val.gms l. 188-193):

         v_feedQuant.Fx(RMS,XX)    $ ( (NOT RMSSUP(RMS)) and  (NOT SUM(YY, ABS(p_hessNQFeed(RMS,XX,YY,"CUR")+p_hessNQFeed(RMS,YY,XX,"CUR"))))) = DATA(RMS,"Feed",XX,"CUR");
        *
        *  --- fix feed use from regions in supply part not mapped to any feed block
        *
         v_feedQuant.Fx(RMSSUP,XX) $ ( NOT SUM(FEED_TO_XX(FEED_TRD,XX),1)) = DATA(RMSSUP,"Feed",XX,"CUR");
         v_feedQuant.Fx(RMS,XX) $ (DATA(RMS,"Feed",XX,"CUR") le 0.5) =  DATA(RMS,"Feed",XX,"CUR");

    In this project's notation: Feed = DATA(RMS, "Feed", XX, "CUR"), taken at the market's base (CAPRI's 2030
    calibration point, Data_CAL FEED at CAL; noneu_feed_base_<year>.csv); RMSSUP the region's membership. A fixed cell has no
    FeedNQ_ (its domain needs v_feedQuant.LO ne .UP, arm/market_model.gms l. 1033-1036): the model leaves the cell's
    terms of the feed function out, so that its feed stays at its level (FeedMixin._noneu_feed_params). The other two
    statements: a non-EU cell without terms (l. 188) has none in the file, so it keeps its level in the model too; the
    supply regions' cells outside the feed blocks (l. 192) are not checked here. Departures from CAPRI: none."""
    f = np.asarray(Feed, float)
    return (f <= limit) & ~np.asarray(RMSSUP, bool)
