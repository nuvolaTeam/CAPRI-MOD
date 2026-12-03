r"""CAPRI's welfare report (reports/welfare.gms, star 3.0): the agricultural profit of the supply models' regions
(ProfitAgr), which the income report computes (capri_mod/income/income_module.py IncomeDistributionModule), and the
market's agents' components (block A4): the GL money metric of the consumers (CSSP, with its price path), the
processing industry's profit (ProfitProc: the processing, the residual feeds and the biofuel industry) and the feed
industry's (ProfitFeed). capri_mod/market/welfare.py (WelfareMixin) loops over the regions and goods and calls them.
"""
from __future__ import annotations

import numpy as np


def p_welfareRes_ProfitAgr(MGVA, LEVL):
    r"""p_welfareRes(RMSSUP, "ProfitAgr"): the agricultural profit, sum over the activities of their gross value added per
    unit (MGVA, the model's net revenue per ha or head) times their levels (sequences in the same order).

    CAPRI's GAMS (reports/welfare.gms l. 448-449):

           p_welfareRes(RMSSUP,"ProfitAgr",XX1,"%SIMY%")
              = SUM(PACT_TO_XX(MPACT,XX1), DATA(RMSSUP,MPACT,"MGVA","%SIMY%") * DATA(RMSSUP,MPACT,"LEVL","%SIMY%")*0.001);

    In this project's notation: ProfitAgr_XX1 = sum over the activities a with PACT_TO_XX(a, XX1) of MGVA_a L_a; the
    caller passes one product's activities (capri_mod/income/welfare_products.py: the model's activities by their CAPRI
    members' PACT_TO_XX, the technology mix's MGVA on the area moved with its crop). Departures from CAPRI: the units
    (EUR 1000 from EUR per ha or head and 1000 ha or heads; the caller's x 0.001 to million EUR); the outputs and inputs
    no activity holds: p_welfareRes_ProfitAgr_INPE."""
    return float(sum(m * l_ for m, l_ in zip(MGVA, LEVL)))


def p_welfareRes_ProfitAgr_INPE(INPE, EAAG_O, EAAG_I):
    r"""p_welfareRes(RMSSUP, "ProfitAgr", "INPE"): the profit of the outputs and inputs no activity produces or uses,
    added to the activities' assigned to INPE (EUR million).

    CAPRI's GAMS (reports/welfare.gms l. 451-456):

        *    --- add output/inputs not assigned to activities and deduct land rent from sol_simy.gms
        *        (NECR ,    ARES ,    LRES ,    SERI ,    mitiI,    RQUO ,    SERO ,    NASA ,    mitiO)
        *        of these probably only mitiI and mitiO have non-zero entries
           p_welfareRes(RMSSUP,"ProfitAgr","INPE","%SIMY%") = p_welfareRes(RMSSUP,"ProfitAgr","INPE","%SIMY%")
             + SUM( O $ (NOT SUM(PACT_TO_O(MPACT,O),1)), DATA(RMSSUP,"EAAG",O,"%SIMY%"))
             - SUM( I $ (NOT SUM(PACT_TO_I(MPACT,I),1)), DATA(RMSSUP,"EAAG",I,"%SIMY%"));

    In this project's notation: INPE += sum EAAG_O - sum EAAG_I over the items outside PACT_TO_O and PACT_TO_I.
    Departures from CAPRI: the model's are the mitigation options' revenue and cost (mitiO, mitiI), booked at the
    region (register DEP-54), where CAPRI's are the activities' (sol_simy.gms l. 1471-1473) and so in their product's
    ProfitAgr."""
    return float(INPE) + float(sum(float(v) for v in EAAG_O)) - float(sum(float(v) for v in EAAG_I))


def p_welfareRes_ProfitAgr_LAND(RENT):
    r"""p_welfareRes(RMSSUP, "ProfitAgr", "LAND"): the land rents, with CAPRI's land market (supremaMrk, as in its 2030
    reference run), a cost of the farms (EUR million).

    CAPRI's GAMS (reports/welfare.gms l. 459-460):

        $iftheni.spam36 %supremaMrk%==on
           p_welfareRes(RMSSUP,"ProfitAgr","LAND","%SIMY%") = - DATA(RMSSUP,"EAAG","RENT","%SIMY%");

    Departures from CAPRI: none.
    """
    return -float(RENT)


def p_welfareRes_PSEs_XX1(FEOP, CSEi=0.0, CSEd=0.0, Hcon=0.0, PSEd=0.0, AREP=0.0, PSEi=0.0, Prod=0.0, FSEi=0.0,
                          Feed=0.0, PrcA=0.0, Proc=0.0, FEOE=0.0, FEOS=0.0):
    r"""p_welfareRes(RMS, "PSEs", XX1): the domestic support of a market product, the budget's cost: the premiums paid
    to its outputs (FEOP over CAP_TO_TRD, a sequence), the market's support wedges times their quantities, the export
    subsidies and the intervention costs, with a minus sign (EUR million).

    CAPRI's GAMS (reports/welfare.gms l. 714-740):

        *    ---- domestic support (using XX1 to cover land subsidies)
        *
           p_welfareRes(RMS,"PSEs",XX1,"%SIMY%") =
        *
        *    --- costs of EU premium schemes
        *
             - SUM(CAP_TO_TRD(MARR,XX1), DATA(RMS,"FEOP",MARR,"%SIMY%"))
        *
        *    --- PSEs
        *
        *      do not count here emission taxes on MILK as they are re-booked in sol_market on emiTaxOth. These are considered below
        *      as a separate welfare effect after coment "gross emission tax revenues:"
            - (DATA(RMS,"CSEi",XX1,"%SIMY%") $ (not DATA(RMS,"emiTaxOth",XX1,"%SIMY%") $ sameas(XX1,"MILK"))
              +DATA(RMS,"CSEd",XX1,"%SIMY%"))                                            * DATA(RMS,"Hcon",XX1,"%SIMY%") * 0.001
            - (DATA(RMS,"PSEd",XX1,"%SIMY%")+DATA(RMS,"AREP",XX1,"%SIMY%"))              * DATA(RMS,"Prod",XX1,"%SIMY%") * 0.001
        *      do not count here emission taxes as they are re-booked in sol_market on emiTaxOth :
            - (DATA(RMS,"PSEi",XX1,"%SIMY%") $ (not DATA(RMS,"emiTaxOth",XX1,"%SIMY%"))) * DATA(RMS,"Prod",XX1,"%SIMY%") * 0.001
            - (DATA(RMS,"FSEi",XX1,"%SIMY%"))                                            * DATA(RMS,"Feed",XX1,"%SIMY%") * 0.001
            - (DATA(RMS,"PrcA",XX1,"%SIMY%"))                                            * DATA(RMS,"Proc",XX1,"%SIMY%") * 0.001
        *
        *    --- plus export subsidies
        *
            -  SUM(CAP_TO_TRD(MARR,XX1), DATA(RMS,"FEOE",MARR,"%SIMY%"))
        *
        *    --- plus costs of market interventions
        *
            -  SUM(CAP_TO_TRD(MARR,XX1), DATA(RMS,"FEOS",MARR,"%SIMY%"));

    In this project's notation: PSEs = - sum FEOP - (CSEi + CSEd) Hcon / 1000 - (PSEd + AREP + PSEi) Prod / 1000 -
    FSEi Feed / 1000 - PrcA Proc / 1000 - FEOE - FEOS (the emission tax on milk and the emission taxes, re-booked by
    CAPRI's market on emiTaxOth, are not in the wedges the caller passes). Departures from CAPRI: the model's member
    states pass FEOP alone (capri_mod/income/feoga.py): the market's support wedges, export subsidies and intervention
    are 0 for the EU member states at CAPRI's 2030 reference (Denmark's PSEs = - FEOP product by product, its total
    -882.3 = - FEOP TOOA, EUR million of 2030; ref2030_welfare.parquet, dataOut)."""
    return -(float(sum(float(v) for v in FEOP)) + (float(CSEi) + float(CSEd)) * float(Hcon) * 0.001
             + (float(PSEd) + float(AREP) + float(PSEi)) * float(Prod) * 0.001 + float(FSEi) * float(Feed) * 0.001
             + float(PrcA) * float(Proc) * 0.001 + float(FEOE) + float(FEOS))


def p_welfareRes_PSEs_INPE(FEOG):
    r"""p_welfareRes(RMSSUP, "PSEs", "INPE"): the support of the outputs outside the market's products (the fodder, the
    young animals, raw milk ...), their FEOGA outlays with a minus sign (a sequence; EUR million).

    CAPRI's GAMS (reports/welfare.gms l. 742-746):

        *    --- show CAP subsidies to products not covered by market part (fodder production, young animals etc.)
        *        on INPE
        *
           p_welfareRes(RMSSUP,"PSEs","INPE","%SIMY%") =
                  - SUM(O $ (NOT SUM(CAP_TO_TRD(O,XX),1)), DATA(RMSSUP,"FEOG",O,"%SIMY%"));

    In this project's notation: INPE = - sum FEOG over the outputs outside CAP_TO_TRD; FEOG = FEOP + FEOS + FEOE + FEOC +
    FEOI + FEOF (reports/feoga.gms l. 326-332), in the model's member states FEOP (the others 0, as in the EU at CAPRI's
    2030 reference). Departures from CAPRI: none in the statement."""
    return -float(sum(float(v) for v in FEOG))


def p_welfareRes_EAAG_PSEs(PSEs):
    r"""p_welfareRes(RMS, "EAAG", "PSEs") and p_welfareRes(RMS, "PSEs", "INCE"): the domestic support, the sum over the
    products (XX1, INPE included; EUR million).

    CAPRI's GAMS (reports/welfare.gms l. 748-749):

           p_welfareRes(RMS,"EAAG","PSEs","%SIMY%") = SUM(XX1, p_welfareRes(RMS,"PSEs",XX1,"%SIMY%"));
           p_welfareRes(RMS,"PSEs","INCE","%SIMY%") = p_welfareRes(RMS,"EAAG","PSEs","%SIMY%");

    Departures from CAPRI: none.
    """
    return float(sum(float(v) for v in PSEs))


def p_welfareRes_EAAG_ProfitAgr(MGVA, RENT):
    r"""p_welfareRes(RMSSUP, "EAAG", "ProfitAgr") and p_welfareRes(RMSSUP, "ProfitAgr", "INCE"): the farms' total
    profit, the region's income less the land rents (CAPRI's land market, supremaMrk, as in its 2030 reference run).

    CAPRI's GAMS (reports/welfare.gms l. 841-846):

           p_welfareRes(RMSSUP,"EAAG","ProfitAgr","%SIMY%")   = DATA(RMSSUP,"EAAG","MGVA","%SIMY%")
        $ifi %supremaMrk%==on                                 - DATA(RMSSUP,"EAAG","RENT","%SIMY%")
        *                                                      - DATA(RMSSUP,"EAAG","EmiNetTaxAgr","%SIMY%")
                                                              ;

           p_welfareRes(RMSSUP,"ProfitAgr","INCE","%SIMY%")   = p_welfareRes(RMSSUP,"EAAG","ProfitAgr","%SIMY%")   ;

    In this project's notation: ProfitAgr = MGVA - RENT. Departures from CAPRI: the region's activity-based income
    (sol_simy.gms l. 2586, AGGT, coupling/equations/sol_simy.py DATA_AGGT_MGVA) in place of the product-based EAAG
    MGVA, which CAPRI compares with it (sol_simy.gms l. 2600-2615: a difference above EUR 1,000 is reported) and the
    model does not compute yet (income I2); the caller's units."""
    return float(MGVA) - float(RENT)


def p_welfareRes_EAAG_ProfitAgrNetTax(ProfitAgr, EmiNetTaxAgr_GWPA):
    r"""p_welfareRes(RMSSUP, "EAAG", "ProfitAgrNetTax") and p_welfareRes(RMSSUP, "ProfitAgrNetTax", "INCE"): the farms'
    profit net of the emission tax on GWPA (its net tax DATA(RMSSUP, "EmiNetTaxAgr", "GWPA"), capri_mod/income/
    emission_tax.py; the GLUC tax is not in it), the caller's units.

    CAPRI's GAMS (reports/welfare.gms l. 851-855):

           p_welfareRes(RMSSUP,"EAAG","ProfitAgrNetTax","%SIMY%")   = p_welfareRes(RMSSUP,"EAAG","ProfitAgr","%SIMY%")
                                                                      - DATA(RMSSUP,"EmiNetTaxAgr","GWPA","%SIMY%")
                                                              ;

           p_welfareRes(RMSSUP,"ProfitAgrNetTax","INCE","%SIMY%")   = p_welfareRes(RMSSUP,"EAAG","ProfitAgrNetTax","%SIMY%")   ;

    Departures from CAPRI: none.
    """
    return float(ProfitAgr) - float(EmiNetTaxAgr_GWPA)


def p_pbGL(B):
    r"""p_pbGL(RMS, XX1, YY1, "CUR"): the GL demand's B made symmetric, a missing b_ij taking b_ji (B a matrix; the
    caller's reading sets both halves of each record).

    CAPRI's GAMS (reports/welfare.gms l. 100):

           p_pbGL(RMS,XX1,YY1,"CUR")      $ (not p_pbGL(RMS,XX1,YY1,"CUR") )     = p_pbGL(RMS,YY1,XX1,"CUR");

    Departures from CAPRI: none (where both are set they are equal in the data)."""
    out = np.array(B, dtype=float, copy=True)
    m = (out == 0.0) & (out.T != 0.0)
    out[m] = out.T[m]
    return out


def PS_Y(CPRI0, PR, ARM1P0, has_market):
    r"""PS_Y(RMS, XX1): the consumer prices the GL demand saw at the simulation: CPRI0 + (PR - 1) ARM1P0 for the goods
    with a market (has_market; PR the market's price ratios of those goods, in order), floored at 5% of CPRI0
    (arrays over the region's GL goods).

    CAPRI's GAMS (reports/welfare.gms l. 107-116):

           PS_CAL(RMS,XX1)  = DATA(RMS,"Cpri",XX1,"TRD");
           PS_Y(RMS,XX1)    = PS_CAL(RMS,XX1);

        *
           LOOP ( XX1,
        *
        *      --- set price in current market to price in simulation
        *          ( all markets "after" XX are still at reference prices)
        *
               PS_Y(RMS,XX1)   = DATA(RMS,"Cpri",XX1,"%SIMY%");

    Departures from CAPRI: the simulation's consumer price as the model's GL demand computes it (gl_food_ratio, with
    its 5% floor), not DATA Cpri of the simulation (the same price where the floor does not bind); the loop over the
    goods is the caller's (_gl_money_metric)."""
    p = np.array(CPRI0, dtype=float, copy=True)
    m = np.asarray(has_market)
    p[m] = p[m] + (PR - 1.0) * ARM1P0[m]
    return np.maximum(p, 0.05 * CPRI0)


def p_welfareRes_CSSP(B, d, Y, PS_CAL, PS_Y):
    r"""p_welfareRes(RMS, "CSSP", XX1, SIMY): the equivalent variation of the step that moves good XX1 from the
    calibration price to the simulation one, EUR per head: G(PS_CAL) / G(PS_Y) (Y - d PS_Y) - (Y - d PS_CAL) with
    G(p) = sum_ij b_ij sqrt(p_i p_j) and d PS_CAL the demand's FS at the prices before the step (v_GLDemandFS, l. 120).

    CAPRI's GAMS (reports/welfare.gms l. 124-138):

               p_welfareRes(RMS,"CSSP",XX1,"%SIMY%") $ p_pbGL(RMS,XX1,XX1,"CUR")
        *
        *        --- value of function G = SUMij Bij Pi-0.5 Pj-0.5
        *
                  =    SUM( (YY1,ZZ1) $ p_pbGL(RMS,YY1,ZZ1,"CUR"),
                             p_pbGL(RMS,YY1,ZZ1,"CUR")
                                  * SQRT(PS_CAL(RMS,YY1) *  PS_CAL(RMS,ZZ1) * 1.E-6))
                     / SUM( (YY1,ZZ1) $ p_pbGL(RMS,YY1,ZZ1,"CUR"),
                             p_pbGL(RMS,YY1,ZZ1,"CUR")
                                  * SQRT(PS_Y(RMS,YY1) * PS_Y(RMS,ZZ1) * 1.E-6))
        *
                      *  (DATA(RMS,"Ince","LEVL","CUR")/DATA(RMS,"INHA","LEVL","CUR")
                            - SUM(ZZ1 $ p_pdGL(RMS,ZZ1,"CUR"), p_pdGL(RMS,ZZ1,"CUR") * PS_Y(RMS,ZZ1))/1000.)
        *
                       - (DATA(RMS,"Ince","LEVL","CUR")/DATA(RMS,"INHA","LEVL","CUR") -  v_GLDemandFS.l(RMS));

    In this project's notation: EV = G(P0) / G(P1) (Y - d P1) - (Y - d P0). Departures from CAPRI: G as sqrt(p) B
    sqrt(p) (CAPRI's x 1e-6 inside the roots cancels in the ratio); the model's units (Y per head, d in its prices);
    the caller skips a good without an own b term (the condition)."""
    G = lambda p: float(np.sqrt(p) @ B @ np.sqrt(p))
    return G(PS_CAL) / G(PS_Y) * (Y - float(d @ PS_Y)) - (Y - float(d @ PS_CAL))


def p_welfareRes_ProfitProc(q0, dq, dp):
    r"""p_welfareRes(RMS, "ProfitProc", XX, SIMY) of the processing (ProcNQ_, the goods other than oilseeds and
    biofuels): one processed good's term on the straight path, (q0 + dq / 2) dp, q0 its base processing, dq the
    processing's change (the Hessian's response to the price changes) and dp the change of its Armington price; the
    caller subtracts it (the goods are inputs) and sums over the goods.

    CAPRI's GAMS (reports/welfare.gms l. 183-187):

               p_welfareRes(RMS,"ProfitProc",XX,"%SIMY%")
                 =          SUM(  ZZ $ p_cnstNQProc(RMS,ZZ), p_cnstNQProc(RMS,ZZ)    * (PS_Y(RMS,ZZ) - PS_CAL(RMS,ZZ))) * 0.001
                    + 0.5 * SUM( (ZZ,YY) $ p_hessNQProc(RMS,ZZ,YY,"CUR"),
                                           p_hessNQProc(RMS,ZZ,YY,"CUR")
                                             * ( PS_Y(RMS,ZZ)*PS_Y(RMS,YY) -PS_CAL(RMS,ZZ)*PS_CAL(RMS,YY))) * 0.001;

    In this project's notation: dPi = - sum_x (q0_x + dq_x / 2) dp_x. Departures from CAPRI: the straight-path
    integral of the linear processing, all prices at once (CAPRI's good by good, the same value for its symmetric
    Hessian); the normalisation by the input price (l. 193) and the margin at the calibration point (l. 195-196) not
    applied (the components are changes plus CAPRI's base values, capri_mod/market/welfare.py)."""
    return (q0 + 0.5 * dq) * dp


def p_welfareRes_ProfitProc_RESIMPX(Prod, PPRI0, price_ratio, Prod0):
    r"""p_welfareRes(RMSSUP, "ProfitProc", RESIMPX, SIMY): the residual feeds' (FENI, FPRI) output value change of the
    regions with supply models, Prod x PPRI at the simulation less at the reference, million EUR (the simulation's
    PPRI the reference's times the market's price ratio).

    CAPRI's GAMS (reports/welfare.gms l. 201-204):

           p_welfareRes(RMSSUP,"ProfitProc",RESIMPX,"%SIMY%") $ DATA(RMSSUP,"Prod",RESIMPX,"TRD")
             =  p_welfareRes(RMSSUP,"ProfitProc",RESIMPX,"%SIMY%")
                 + (  ( DATA(RMSSUP,"Prod",RESIMPX,"%SIMY%") * DATA(RMSSUP,"PPRI",RESIMPX,"%SIMY%"))
                    - ( DATA(RMSSUP,"Prod",RESIMPX,"TRD")    * DATA(RMSSUP,"PPRI",RESIMPX,"TRD"))) * 0.001;

    Departures from CAPRI: / 1000 (CAPRI's x 0.001: the same value up to rounding); per model region (the EU's)."""
    return (Prod * PPRI0 * price_ratio - Prod0 * PPRI0) / 1000.0


def p_welfareRes_ProfitProc_XXBIOF(ProcMarg, FSTG, ProcMarg0, FSTG0):
    r"""p_welfareRes(RMS, "ProfitProc", XXBIOF, SIMY): the biofuel industry's profit change, its margin x its first
    generation output at the simulation less at the reference, million EUR.

    CAPRI's GAMS (reports/welfare.gms l. 211-213):

           p_welfareRes(RMS,"ProfitProc",XXBIOF,"%SIMY%") $ (DATA(RMS,"Prod",XXBIOF,"TRD") and data(RMS,"ProcMarg",XXBIOF,"%SIMY%"))
            = data(rms,"procMarg",XXBIOF,"%SIMY%") * DATA(RMS,"FSTG",XXBIOF,"%SIMY%") * 0.001
            - data(rms,"procMarg",XXBIOF,"TRD")    * DATA(RMS,"FSTG",XXBIOF,"TRD")    * 0.001;

    Departures from CAPRI: the difference divided by 1000 (CAPRI's each term x 0.001: the same value up to
    rounding)."""
    return (ProcMarg * FSTG - ProcMarg0 * FSTG0) / 1000.0


def p_welfareRes_ProfitFeed(p0, price_ratio, q0, dq):
    r"""p_welfareRes(RMS, "ProfitFeed", XX1, SIMY) of the regions without supply models with CAPRI's feed functions
    (FeedNQ_): one feed's (or the feed energy's, FEDE) term on the straight path, p0 (r - 1) (q0 + dq / 2), the
    caller subtracting the feeds' and adding the energy's.

    CAPRI's GAMS (reports/welfare.gms l. 507-514):

               p_welfareRes(RMS,"ProfitFeed",XX1,"%SIMY%") $ p_cnstNQFeed(RMS,XX1)
                 =          - SUM(  ZZ1 $ p_cnstNQFeed(RMS,ZZ1),
                                    p_cnstNQFeed(RMS,ZZ1) * ( PS_Y(RMS,ZZ1) - PS_CAL(RMS,ZZ1))) * 0.001

                      - 0.5 * SUM( (ZZ1,YY1) $ p_hessNQFeed(RMS,ZZ1,YY1,"CUR"),
                                     p_hessNQFeed(RMS,ZZ1,YY1,"CUR")
                                     * ( PS_Y(RMS,ZZ1) * PS_Y(RMS,YY1)
                                       - PS_CAL(RMS,ZZ1) * PS_CAL(RMS,YY1) ))  * 0.001;

    with the prices PS_Y (l. 497-505) the Armington prices net of FSEi over the input price, FEDE's its producer
    price. In this project's notation: dPi = - sum_x p0_x (r_x - 1)(F0_x + dF_x / 2) + p_E (phi - 1)(E0 + dE / 2).
    Departures from CAPRI: the straight-path integral (all prices at once; CAPRI's good by good, the same value for
    its symmetric Hessian); the energy's term from the energy fed (REGISTERED: it stands for CAPRI's FEDE row)."""
    return p0 * (price_ratio - 1.0) * (q0 + 0.5 * dq)


def p_welfareRes_Welfare(components):
    r"""p_welfareRes(RMAll, "Welfare", ROWS1, SIMY): the total welfare, the sum of its components per region (a
    DataFrame of the components by region; pandas' sum over the columns).

    CAPRI's GAMS (reports/welfare.gms l. 872-885):

           p_welfareRes(RMAll,"Welfare",ROWS1,"%SIMY%")
              =  p_welfareRes(RMAll,"CSSP",ROWS1,"%SIMY%")
               + p_welfareRes(RMAll,"ProfitProc",ROWS1,"%SIMY%")
               + p_welfareRes(RMAll,"ProfitDairy",ROWS1,"%SIMY%")
               + p_welfareRes(RMAll,"ProfitAgr",ROWS1,"%SIMY%")
               + p_welfareRes(RMAll,"ProfitFeed",ROWS1,"%SIMY%")
               + p_welfareRes(RMAll,"TariffRev",ROWS1,"%SIMY%")
               + p_welfareRes(RMAll,"ProfitLandUse",ROWS1,"%SIMY%")
               + p_welfareRes(RMAll,"TRQRents",ROWS1,"%SIMY%")
        *        need to include emission tax levied on agriculture in RMSSUP if this emission tax is deducted from ag income
        *       + p_welfareRes(RMAll,"EmiNetTaxAgr",ROWS1,"%SIMY%")
        *        need to include emission tax levied on processing or input supply industry if these have decreased PRIC and increased CPRI
        *       + p_welfareRes(RMAll,"EmiNetTaxOth",ROWS1,"%SIMY%")
               + p_welfareRes(RMAll,"PSES",ROWS1,"%SIMY%");

    Departures from CAPRI: the market's agents' components (CSSP, ProfitProc, ProfitDairy, ProfitAgr, ProfitFeed,
    TariffRev, TRQRents); the supply models' ProfitLandUse and PSES are coupling/reporting.py's, added in its totals."""
    return components.sum(axis=1)


def p_welfareRes_rmAgg(WelfPos_rmsAgg):
    r"""p_welfareRes(rmAgg, WelfPos, ROWS1, SIMY): a market region's welfare position (ProfitAgr, PSEs) per row, the sum
    over its member states (RMS_TO_RM: A_EU_WEST, A_EU_EAST).

    CAPRI's GAMS (reports/welfare.gms l. 861-868):

        *  --- aggregation to regional aggregates
        *      NOTE: OAGG and INCE will be aggegated from components below

           p_welfareRes(rmAgg,"EAAG",WelfPos_ROWS,"%SIMY%")
              = SUM(RMS_TO_RM(rmsAgg,rmAgg), p_welfareRes(rmsAgg,"EAAG",WelfPos_ROWS,"%SIMY%"));

           p_welfareRes(rmAgg,WelfPos,ROWS1,"%SIMY%")
             = SUM(RMS_TO_RM(rmsAgg,rmAgg), p_welfareRes(rmsAgg,WelfPos,ROWS1,"%SIMY%"));

    Departures from CAPRI: none (computed where all the region's member states are in the run:
    capri_mod/income/eaa_aggregates.py)."""
    return float(sum(float(v) for v in WelfPos_rmsAgg))


def p_welfareRes_OAGG(WelfPos_XX):
    r"""p_welfareRes(RMAll, WelfPos, OAGG, SIMY): a product aggregate's welfare position, the sum over its market
    products (R_T_OAGG(OAGG, XX)).

    CAPRI's GAMS (reports/welfare.gms l. 897):

           p_welfareRes(RMAll,WelfPos,OAGG,"%SIMY%")        = SUM(R_T_OAGG(OAGG,XX),  p_welfareRes(RMAll,WelfPos,XX,"%SIMY%"));

    Departures from CAPRI: none."""
    return float(sum(float(v) for v in WelfPos_XX))


def p_welfareRes_RW(WelfPos_RM):
    r"""p_welfareRes(RW, WelfPos, Rows, SIMY): a world region's welfare position (EU, EU27yr19: A_EU_WEST and A_EU_EAST),
    the sum over its market regions (RW_TO_RM).

    CAPRI's GAMS (reports/welfare.gms l. 901-902):

           p_welfareRes(RW,WelfPos,Rows,"%SIMY%")           = SUM(RW_TO_RM(RW,RM), p_welfareRes(RM,WelfPos,Rows,"%SIMY%"));
           p_welfareRes(RW,WelfPos,"INCE","%SIMY%")         = SUM(RW_TO_RM(RW,RM), p_welfareRes(RM,WelfPos,"INCE","%SIMY%"));

    Departures from CAPRI: none (computed where all the region's market regions are)."""
    return float(sum(float(v) for v in WelfPos_RM))


def p_hessLU(elasLU, LEVL_TRD, D_AREA_TRD, INPE):
    r"""p_hessLU(RMS, luEla, luEla1, "CUR"): the Hessian of the normalised quadratic land owner revenue function that
    approximates CAPRI's MNL land supply at the calibration point, recovered from the land-use elasticities.

    CAPRI's GAMS (reports/welfare.gms l. 349-352):

        *       --- recover hessian from elasticities
        *
                   p_hessLU(RMS,luEla,luEla1,"Cur") $ (DATA(RMS,luEla,"LEVL","TRD") $ DATA(RMS,luEla1,"D_AREA","TRD"))
                   = p_elasLU(RMS,luEla,luEla1,"Cal") * DATA(RMS,luEla,"LEVL","TRD") / (DATA(RMS,luEla1,"D_AREA","TRD") /  DATA(RMS,"PPri","Inpe","TRD"));

    In this project's notation: H_ab = e_ab L_a / (r_b / INPE), L the land at the trend point (1000 ha), r the rent (EUR
    per ha), e CAPRI's p_elasLU at "Cal", INPE the region's input price index; only where L_a, r_b and e_ab are not 0
    (GAMS stores no zeros). Departures from CAPRI: none."""
    return elasLU * LEVL_TRD / (D_AREA_TRD / INPE)


def p_cnstLU(LEVL_TRD, H_row, D_AREA_TRD, INPE):
    r"""p_cnstLU(RMS, luEla): the constant of the land owners' normalised quadratic land supply, so that it gives the
    trend point's land at the trend point's rents.

    CAPRI's GAMS (reports/welfare.gms l. 354-360):

        *       --- recompute the constants
        *
                   p_cnstLU(RMS,luEla)
                   = DATA(RMS,luEla,"LEVL","TRD")
                      - SUM( luEla1 $ DATA(RMS,luEla1,"D_AREA","TRD"),
                                         p_hessLU(RMS,luEla,luEla1,"CUR")
                                     *   DATA(RMS,luEla1,"D_AREA","TRD")) / DATA(RMS,"PPri","Inpe","TRD");

    In this project's notation: c_a = L_a - sum_b H_ab r_b / INPE (H_row: {b: H_ab}, D_AREA_TRD: {b: r_b}).
    Departures from CAPRI: none."""
    return LEVL_TRD - sum(h * D_AREA_TRD[b] for b, h in H_row.items()) / INPE


def p_welfareRes_ProfitLanduse(lu_order, LEVL_TRD, D_AREA_TRD, D_AREA_SIM, INPE, H, c):
    r"""p_welfareRes(RMS, luEla, "ProfitLanduse", SIMY): the land owners' surplus per land type of a market region
    without supply models (%supremaMrk% on), EUR million in CAPRI's money: the change from shifting the rents one
    land type after the other, in CAPRI's order of luEla, from the trend point to the simulation, on the normalised
    quadratic revenue function, plus the type's rent income at the trend point.

    CAPRI's GAMS (reports/welfare.gms l. 363-398):

        *       --- the change in land owner surplus from shifting one rent after another from trend to simulation values.
        *           Then add absolute revenue in the calibration point to the result, to obtain absolute revenue per land type in the sceanrio
        *
        *           -- Get normalized rent in calibration point
        *
           p_rentCal(RMS,luEla) = (DATA(RMS,luEla,"D_AREA","TRD") / DATA(RMS,"PPri","Inpe","TRD")) ;
        *
        *  --- Set simulation point price to the same as the calibration point price
        *
           p_rentCur(RMS,luEla) = p_rentCal(RMS,luEla) ;
        *
        *  --- Revenue change, one land use after the other:
        *
           LOOP ( luEla,
        *
        *      --- set rent in land market to rent in simulation
        *          ( all markets "after" luEla are still at reference prices)
        *
               p_rentCur(RMS,luEla) = DATA(RMS,luEla,"D_AREA","%SIMY%")  /DATA(RMS,"PPri","Inpe","TRD");

        *
        *      --- Compute change in land owner surplus
        *
               p_welfareRes(RMS,luEla,"ProfitLanduse","%SIMY%")
                   =        SUM(  luEla1 $ p_cnstLU(RMS,luEla1), p_cnstLU(RMS,luEla1)    * (p_rentCur(RMS,luEla1) - p_rentCal(RMS,luEla1))) * 0.001
                    + 0.5 * SUM( (luEla1,luEla2) $ p_hessLU(RMS,luEla1,luEla2,"CUR"),
                                     p_hessLU(RMS,luEla1,luEla2,"CUR")
                                     * ( p_rentCur  (RMS,luEla1)*p_rentCur  (RMS,luEla2) -p_rentCal(RMS,luEla1)*p_rentCal(RMS,luEla2))) * 0.001;

               p_rentCal(RMS,luEla) = p_rentCur(RMS,luEla);
           );
        *
        *  --- Undo normalization and add sum of rents in the calibration point
        *
           p_welfareRes(RMS,luEla,"ProfitLanduse","%SIMY%")= p_welfareRes(RMS,luEla,"ProfitLanduse","%SIMY%")* DATA(RMS,"PPri","Inpe","TRD")
                                                           + (DATA(RMS,luEla,"LEVL","TRD") *  DATA(RMS,luEla,"D_AREA","TRD")* 0.001) $ p_hessLU(RMS,luEla,luEla,"CUR");

    In this project's notation, with rho = r / INPE: for the k-th type of the order, rho_1..k at the simulation, the
    rest at the trend point, W_k = [sum_a c_a (rho_a' - rho_a) + 1/2 sum_ab H_ab (rho_a' rho_b' - rho_a rho_b)] x 0.001
    x INPE + L_k r_k x 0.001 (the last term where H_kk exists); lu_order the region's types in luEla's order, H {(a, b):
    H_ab}, c {a: c_a}. Departures from CAPRI: none (checked on CAPRI's Green Deal step: its ProfitLandUse in all 45
    regions from its own data, capri_mod/tests/test_noneu_land_welfare.py)."""
    cal = {a: D_AREA_TRD[a] / INPE for a in lu_order}
    cur = dict(cal)
    W = {}
    for k in lu_order:
        cur[k] = D_AREA_SIM[k] / INPE
        W[k] = (sum(c[a] * (cur[a] - cal[a]) for a in c) * 0.001
                + 0.5 * sum(h * (cur[a] * cur[b] - cal[a] * cal[b]) for (a, b), h in H.items()) * 0.001)
        cal[k] = cur[k]
    return {k: W[k] * INPE + (LEVL_TRD[k] * D_AREA_TRD[k] * 0.001 if (k, k) in H else 0.0) for k in lu_order}



def p_welfareRes_ProfitAgr_landRows(L0, rent0, d_rent, rows, rho, H_land, prod_land, P0, rho_prod, sign=1.0):
    r"""The land rows of the farms' profit of a non-EU CAPRI region with a land market (%supremaMrk% on): the land
    types' netputs TCRP, FODFAL, FRUN of CAPRI's market supply function (ProdNQ_) in the profit's integral, with what
    their columns add to the products' rows, EUR million.

    CAPRI's GAMS (reports/welfare.gms l. 296-328):
        *
        *  --- turn sign of Hessian for land and feed energy - netputs
        *
          p_hessNQSupp(RMS,"LAND",YY1,"CUR")      = -p_hessNQSupp(RMS,"LAND",YY1,"CUR");
          p_cnstNQSupp(RMS,"LAND")                = -p_cnstNQSupp(RMS,"LAND");
        *
          p_hessNQSupp(RMS,"FEDE",YY1,"CUR")      = -p_hessNQSupp(RMS,"FEDE",YY1,"CUR");
          p_cnstNQSupp(RMS,"FEDE")                = -p_cnstNQSupp(RMS,"FEDE");


        *
           LOOP ( XX1,
        *
        *      --- set price in current market to price in simulation
        *          ( all markets "after" XX are still at reference prices)
        *
               PS_Y(RMS,XX1)   = (   DATA(RMS,"PPRI",XX1,"%SIMY%")
                                  + (DATA(RMS,"PSEd",XX1,"%SIMY%")
                                  +  DATA(RMS,"PSEI",XX1,"%SIMY%")
                                  +  DATA(RMS,"AREP",XX1,"%SIMY%")*(1-DATA(RMS,"DECP",XX1,"%SIMY%")))$ SAMEAS(XX1,"MILK")
                                  -  DATA(RMS,"PSEd",XX1,"%SIMY%") $ SAMEAS(XX1,"LAND")
                                 ) / DATA(RMS,"PPri","Inpe","TRD");
        *
               p_welfareRes(RMS,"ProfitAgr",XX1,"%SIMY%")
                   =        SUM(  ZZ1 $ p_cnstNQSupp(RMS,ZZ1),
                                   p_cnstNQSupp(RMS,ZZ1) * (PS_Y(RMS,ZZ1)  - PS_CAL(RMS,ZZ1))) * 0.001

                    + 0.5 * SUM( (ZZ1,YY1) $ p_hessNQSupp(RMS,ZZ1,YY1,"CUR"),
                                      p_hessNQSupp(RMS,ZZ1,YY1,"CUR")
                                    * ( PS_Y  (RMS,ZZ1)*PS_Y  (RMS,YY1)
                                       -PS_CAL(RMS,ZZ1)*PS_CAL(RMS,YY1))) * 0.001;
               PS_CAL(RMS,XX1) = PS_Y(RMS,XX1);
           );

    The turn of the land rows' sign that the market's calibration made (arm/market1.gms l. 593:
    p_hessNQSupp(RMS,xx1Land,YY1,BASCAL) = -p_hessNQSupp(RMS,xx1Land,YY1,BASCAL) with %supremaMrk%) is not turned
    back here: l. 297-303 turn back LAND and FEDE only. The land rows enter as the market has them, the land a positive
    quantity, so a higher rent raises the farms' profit (checked on CAPRI's Green Deal step: its PROFITAGR of TCRP,
    FODFAL and FRUN reproduced exactly in BRA and USA with the rows as the market has them; turned back, BRA's TCRP
    would be -29,921.5 against CAPRI's -29,749.5).

    In this project's notation: the loop's sum over the products telescopes, so the region's total is F(p1) - F(p0),
    F(p) = sum_z c_z p_z + 1/2 sum_zy H_zy p_z p_y (the order matters only for the attribution to the products); per
    row z with P the prices in money (P = p x INPE), g = H / INPE and c from the base quantity q0,
        R_z = q0_z dP_z + 1/2 sum_y g_zy (P0_z dP_y - P0_y dP_z + dP_z dP_y).
    The model's products' part is the line integral of their rows, L_z = (q0_z + dq_z / 2) dP_z (capri_mod/market/
    welfare.py _welfare_agr_feed, and the raw milk's in _welfare_dairy); R_z - L_z = 1/2 sum_y g_zy (P0_z dP_y - P0_y
    dP_z), which cancels over the products' symmetric block but not against the land rows, whose sign is turned. So
    this function returns, x 0.001,
        sign x sum_l R_l + 1/2 sum_z sum_l g_zl (P0_z dP_l - P0_l dP_z),
    l the free land types (L0 the base land, 1000 ha; rent0, d_rent EUR/ha), y over the land row's columns: the products,
    raw milk and FEDE through rows ({l: {y: h_ratio = g_ly P0_y}}, rho {y: the price ratio}) and the land types through
    H_land ({(l, k): g_lk}); z the products in prod_land ({z: {l: g_zl}}, P0 {z: base price}, rho_prod {z: ratio}).
    sign 1: CAPRI's code; -1: the land rows turned back (the farms pay the rents' change).

    The FEDE row (ProfitFeed's FEDE in the model) enters prod_land with its land columns, the row turned as l. 301-302
    turn it (g_Fl = -g_lF; capri_mod/market/welfare.py _welfare_agr_land; since 2 December 2026: at CAPRI's Green Deal
    prices 0.18, 0.64 and 4.0 EUR million in BRA, USA and CHN, knowledge base plans/dep43/gate_agr.py).

    Departures from CAPRI: none in the total; the attribution to the products and land types is
    p_welfareRes_ProfitAgr_XX1's (CAPRI's loop on its own, since 2 December 2026; the model's ProfitAgr total is
    this sum and the products' integrals).
    """
    out = 0.0
    for l, q0 in L0.items():
        dl = d_rent.get(l, 0.0)
        p0l = rent0[l]
        R = q0 * dl
        R += 0.5 * sum(h * ((p0l + dl) * (rho.get(y, 1.0) - 1.0) - dl) for y, h in rows.get(l, {}).items())
        R += 0.5 * sum(g * (p0l * d_rent.get(k, 0.0) - rent0[k] * dl + dl * d_rent.get(k, 0.0))
                       for (a, k), g in H_land.items() if a == l)
        out += sign * R
    for z, t in prod_land.items():
        if z not in P0:
            continue
        dz = P0[z] * (rho_prod.get(z, 1.0) - 1.0)
        out += 0.5 * sum(g * (P0[z] * d_rent.get(l, 0.0) - rent0[l] * dz) for l, g in t.items() if l in rent0)
    return out * 0.001


def p_cnstNQSupp(Prod_CUR, H_row, PS_CUR):
    r"""p_cnstNQSupp(RMS, XX1): the constant of a market region's normalised quadratic supply function (ProdNQ_), so
    that the function gives the calibration point's quantity at its prices.

    CAPRI's GAMS (arm/cal_cnst_terms.gms l. 30-44):

         p_cnstNQSupp(RMS,XX1) = 0;
         p_cnstNQSupp(RMS,XX1) $ ( SUM(YY1, ABS(p_hessNQSupp(RMS,XX1,YY1,"CUR"))) $ DATA(RMS,"Prod",XX1,"CUR"))
            = DATA(RMS,"Prod",XX1,"CUR")
                   - SUM( YY1 $ (DATA(RMS,"PPri",YY1,"CUR") and (not sameas(YY1,"Inpe")) $ data(RMS,"PROD",YY1,"CUR")),
                                p_hessNQSupp(RMS,XX1,YY1,"CUR")
                                 * (DATA(RMS,"PPri",YY1,"CUR")
                                    + (DATA(RMS,"PSEd",YY1,"CUR")
                                    +  DATA(RMS,"PSEi",YY1,"CUR")
                                    +  DATA(RMS,"AREP",YY1,"CUR")*(1-DATA(RMS,"DECP",YY1,"CUR"))) $ SAMEAS(YY1,"MILK")
                                    -  DATA(RMS,"PSEd",YY1,"CUR")                                 $ SAMEAS(YY1,"LAND")))
                           /DATA(RMS,"PPri","Inpe","CUR")

                   -  SUM( feed_trd $ p_hessNQSupp(RMS,XX1,feed_trd,"Cur"),
                                   p_hessNQSupp(RMS,XX1,feed_trd,"CUR")
                                 * v_feedBlkPrice.l(RMS,feed_trd)/DATA(RMS,"PPri","Inpe","CUR"));

    In this project's notation: c_x = q_x - sum_y H_xy P_y, with q_x DATA(RMS, "Prod", x, "CUR") (1000 t; the land
    types' land, 1000 ha), H_row {y: p_hessNQSupp(RMS, x, y)} and PS_CUR {y: P_y} the normalised producer prices
    ((PPri + the raw milk's support - the land's PSEd) / INPE) of the netputs y with a price and a quantity, the only
    ones the sum runs over (the caller passes no others). Departures from CAPRI: the feed bulks' term is left out:
    CAPRI's 2030 Hessian carries no feed_trd column for any market region (tools/build/
    build_noneu_market_supply_nq.py), so the term is 0."""
    return float(Prod_CUR) - sum(float(h) * float(PS_CUR[y]) for y, h in H_row.items() if y in PS_CUR)


def p_welfareRes_ProfitAgr_XX1(order, cnst, hess, PS_CAL, PS_Y, INPE, Prod_TRD, PPri_TRD, XX):
    r"""p_welfareRes(RMS, "ProfitAgr", XX1, SIMY): the farms' profit of a market region without supply models per
    netput, EUR million in CAPRI's money: the change of the normalised quadratic profit function from shifting the
    netputs' prices one after the other, in CAPRI's label order, from the calibration point to the simulation, plus
    the netput's value at the trend point (+ for the products, - for the land types and FEDE, %supremaMrk% on).

    CAPRI's GAMS (reports/welfare.gms l. 289-339):

           PS_CAL(RMS,XX1)   = (  DATA(RMS,"PPri",XX1,"TRD")
                               + (DATA(RMS,"PSEd",XX1,"CAL")
                               +  DATA(RMS,"PSEI",XX1,"CAL")
                               +  DATA(RMS,"AREP",XX1,"CAL")*(1-DATA(RMS,"DECP",XX1,"CAL"))) $ SAMEAS(XX1,"MILK")
                               -  DATA(RMS,"PSEd",XX1,"CAL")  $ SAMEAS(XX1,"LAND")
                               ) /DATA(RMS,"PPri","Inpe","TRD");
           PS_Y(RMS,XX1)     = PS_CAL(RMS,XX1);
        *
        *  --- turn sign of Hessian for land and feed energy - netputs
        *
          p_hessNQSupp(RMS,"LAND",YY1,"CUR")      = -p_hessNQSupp(RMS,"LAND",YY1,"CUR");
          p_cnstNQSupp(RMS,"LAND")                = -p_cnstNQSupp(RMS,"LAND");
        *
          p_hessNQSupp(RMS,"FEDE",YY1,"CUR")      = -p_hessNQSupp(RMS,"FEDE",YY1,"CUR");
          p_cnstNQSupp(RMS,"FEDE")                = -p_cnstNQSupp(RMS,"FEDE");


        *
           LOOP ( XX1,
        *
        *      --- set price in current market to price in simulation
        *          ( all markets "after" XX are still at reference prices)
        *
               PS_Y(RMS,XX1)   = (   DATA(RMS,"PPRI",XX1,"%SIMY%")
                                  + (DATA(RMS,"PSEd",XX1,"%SIMY%")
                                  +  DATA(RMS,"PSEI",XX1,"%SIMY%")
                                  +  DATA(RMS,"AREP",XX1,"%SIMY%")*(1-DATA(RMS,"DECP",XX1,"%SIMY%")))$ SAMEAS(XX1,"MILK")
                                  -  DATA(RMS,"PSEd",XX1,"%SIMY%") $ SAMEAS(XX1,"LAND")
                                 ) / DATA(RMS,"PPri","Inpe","TRD");
        *
               p_welfareRes(RMS,"ProfitAgr",XX1,"%SIMY%")
                   =        SUM(  ZZ1 $ p_cnstNQSupp(RMS,ZZ1),
                                   p_cnstNQSupp(RMS,ZZ1) * (PS_Y(RMS,ZZ1)  - PS_CAL(RMS,ZZ1))) * 0.001

                    + 0.5 * SUM( (ZZ1,YY1) $ p_hessNQSupp(RMS,ZZ1,YY1,"CUR"),
                                      p_hessNQSupp(RMS,ZZ1,YY1,"CUR")
                                    * ( PS_Y  (RMS,ZZ1)*PS_Y  (RMS,YY1)
                                       -PS_CAL(RMS,ZZ1)*PS_CAL(RMS,YY1))) * 0.001;
               PS_CAL(RMS,XX1) = PS_Y(RMS,XX1);
           );
        *
        *  ---- undo normalisation and add baseline profit
        *       (for XX1 to also cover the contribution from land to profit change)
        *
           p_welfareRes(RMS,"ProfitAgr",XX1,"%SIMY%")
                                          = p_welfareRes(RMS,"ProfitAgr",XX1,"%SIMY%") * DATA(RMS,"PPri","Inpe","TRD")
                                          + DATA(RMS,"Prod",XX1,"TRD")*DATA(RMS,"PPri",XX1,"TRD") *
        *                                    baseline profit = 50 % of baseline revenues usually
        $ifi not %supremaMrk%==on            0.5 * 0.001 $ p_hessNQSupp(RMS,XX1,XX1,"CUR");
        *                                    but under suprema use 100 % of baseline revenues as we are deducting land rents
        $ifi     %supremaMrk%==on           (0.001 $ XX(XX1) - 0.001 $ (not XX(XX1))) $ p_hessNQSupp(RMS,XX1,XX1,"CUR") ;

    In this project's notation, with p the normalised prices: for the k-th netput of the order, p_1..k at the
    simulation and the rest at the calibration point,
        W_k = [sum_z c_z (p'_z - p_z) + 1/2 sum_zy H_zy (p'_z p'_y - p_z p_y)] x 0.001,
    and the result W_k x INPE + q_k P_k x 0.001 (x -1 where k is not a product), the last term only where H_kk
    exists. order: the netputs to attribute, in CAPRI's order (capri_data/2017/market/noneu_supply_order.csv); cnst
    {z: c_z} and hess {(z, y): H_zy} after l. 297-303's turns (the LAND and FEDE rows and constants with a minus
    sign); PS_CAL, PS_Y {z: p_z} (every label of cnst and hess); Prod_TRD, PPri_TRD {k: q_k, P_k} (TRD: CAPRI's
    market data at the calibration point); XX the products (the set XX: raw milk one, the land types and FEDE not).
    The netputs outside order keep PS_CAL: only the last of CAPRI's order, FEDE, may be left out so (its own diagonal
    is not in the model's tables), which changes nothing before it. Departures from CAPRI: none for the netputs
    attributed (checked on CAPRI's 2030 reference of the Green Deal group, capri_mod/tests/test_noneu_land_welfare.py)."""
    cal = {z: float(v) for z, v in PS_CAL.items()}
    W = {}
    for k in order:
        cur = dict(cal)
        cur[k] = float(PS_Y[k])
        W[k] = (sum(float(c) * (cur[z] - cal[z]) for z, c in cnst.items() if z in cal) * 0.001
                + 0.5 * sum(float(h) * (cur[a] * cur[b] - cal[a] * cal[b]) for (a, b), h in hess.items()
                            if a in cal and b in cal) * 0.001)
        cal = cur
    return {k: W[k] * float(INPE) + ((float(Prod_TRD.get(k, 0.0)) * float(PPri_TRD.get(k, 0.0))
                                       * (0.001 if k in XX else -0.001)) if (k, k) in hess else 0.0)
            for k in order}
