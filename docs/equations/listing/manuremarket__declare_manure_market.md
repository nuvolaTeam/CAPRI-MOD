# manuremarket/declare_manure_market.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/manuremarket/declare_manure_market.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 10 quoted blocks, 8 of them equations; 10 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [99-104](#e1) | `e_mPoolExcessSupply` | `capri_mod.market.equations.manuremarket.declare_manure_market.e_mPoolExcessSupply` | the module's |
| [114-127](#e2) | `e_mPoolSurplus` | `capri_mod.market.equations.manuremarket.declare_manure_market.e_mPoolSurplus` | the module's |
| [114-127](#e3) | `e_mPoolSurplus` | `capri_mod.market.equations.manuremarket.declare_manure_market.e_mPoolSurplus_row` | the module's |
| [130-140](#e4) | `e_mPoolClear` | `capri_mod.market.equations.manuremarket.declare_manure_market.e_mPoolClear` | the module's |
| [153-157](#e5) | `e_mPoolBenefits` | `capri_mod.market.equations.manuremarket.declare_manure_market.e_mPoolBenefits` | the module's |
| [168-170](#e6) | `e_mPoolPriceCal` | `capri_mod.market.equations.manuremarket.declare_manure_market.e_mPoolPriceCal` | the module's |
| [177-184](#e7) | `e_mPoolObjeCal` | `capri_mod.market.equations.manuremarket.declare_manure_market.e_mPoolObjeCal` | the module's |
| [188-189](#e8) | `e_mPoolPriceEq` | `capri_mod.market.equations.manuremarket.declare_manure_market.e_mPoolPriceEq` | the module's |
| [193-195](#e9) | `e_mPoolCSCal` | `capri_mod.market.equations.manuremarket.declare_manure_market.e_mPoolCSCal` | the module's |
| [427-431](#e10) | `p_mTradeAddCost` | `capri_mod.market.equations.manuremarket.declare_manure_market.p_mTradeAddCost` | the module's |

<a id="e1"></a>
## e_mPoolExcessSupply (l. 99-104)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `e_mPoolExcessSupply`: e_mPoolExcessSupply(rManPool, curFout) (l. 99-104) as a row, = 0: the pool's excess supply less the sum of its regions' net exports. v_manureExports, v_manureImports: sequences over the pool's regions (CasADi or floats).

```gams
e_mPoolExcessSupply(rManPool,curFout) ..
    v_mPoolExcessSupply(rManPool,curFout)
        =E= sum(rManPool_to_ru(rManPool,ru),
                  v_manureExports(ru,curFout)
                  -v_manureImports(ru,curFout)
                  ) ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

<a id="e2"></a>
## e_mPoolSurplus (l. 114-127)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `e_mPoolSurplus`: e_mPoolSurplus(rManPool, curFout) (l. 114-127), one region's surplus as the QP's coefficients of its negative in (e, i): (Q_ee, Q_ii, Q_ei, c_e, c_i) = (1/b + cs1, 1/b + cb1, 1/b, -a/b + cs0, a/b + cb0), Q_ei entering with a minus sign; a, b the excess supply's constant and slope, cs0, cs1 and cb0, cb1 the sell and buy costs'. Floats.

```gams
e_mPoolSurplus(rManPool,curFout) ..
    v_mPoolSurplus(rManPool,curFout)
        =E= sum(rManPool_to_ru(rManPool,ru),
                p_mPoolSupConst(ru,curFout)/p_mPoolSupSlope(ru,curFout)*(v_manureExports(ru,curFout) - v_manureImports(ru,curFout))
                  - 1/(2*p_mPoolSupSlope(ru,curFout))*sqr(v_manureExports(ru,curFout) - v_manureImports(ru,curFout))
          - v_manureExports(ru,curFout)
                * (        p_manureSellCostConst(ru,curFout)
                   + 1/2 * p_manureSellCostSlope(ru,curFout) * v_manureExports(ru,curFout))
          - v_manureImports(ru,curFout)
                * (        p_manureBuyCostConst(ru,curFout)
                   + 1/2 * p_manureBuyCostSlope(ru,curFout) * v_manureImports(ru,curFout))
        );
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

<a id="e3"></a>
## e_mPoolSurplus (l. 114-127)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `e_mPoolSurplus_row`: e_mPoolSurplus(rManPool, curFout) (l. 114-127) as a row, = 0, in CAPRI's variables (the NLP form): the pool's surplus less the sum over its regions of a / b z - z^2 / (2 b) - e (cs0 + cs1 e / 2) - i (cb0 + cb1 i / 2), z = e - i. regions: (e, i, a, b, cs0, cs1, cb0, cb1) per region, e and i CasADi expressions (e_mPoolSurplus above writes the same equation as a QP's coefficients).

```gams
e_mPoolSurplus(rManPool,curFout) ..
    v_mPoolSurplus(rManPool,curFout)
        =E= sum(rManPool_to_ru(rManPool,ru),
                p_mPoolSupConst(ru,curFout)/p_mPoolSupSlope(ru,curFout)*(v_manureExports(ru,curFout) - v_manureImports(ru,curFout))
                  - 1/(2*p_mPoolSupSlope(ru,curFout))*sqr(v_manureExports(ru,curFout) - v_manureImports(ru,curFout))
          - v_manureExports(ru,curFout)
                * (        p_manureSellCostConst(ru,curFout)
                   + 1/2 * p_manureSellCostSlope(ru,curFout) * v_manureExports(ru,curFout))
          - v_manureImports(ru,curFout)
                * (        p_manureBuyCostConst(ru,curFout)
                   + 1/2 * p_manureBuyCostSlope(ru,curFout) * v_manureImports(ru,curFout))
        );
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

<a id="e4"></a>
## e_mPoolClear (l. 130-140)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `e_mPoolClear`: e_mPoolClear(rManPool, curFout) (l. 130-140) as a row, = 0: the pool's net exports to the other pools less its excess supply net of the fixed third-country exports. exports_out, exports_in: v_mPoolExports(k, l) and v_mPoolExports(l, k) over the pool's links.

```gams
e_mPoolClear(rManPool,curFout) ..
    sum(rmp1 $ ((not sameas(rmp1,rManPool))
                  $ ((p_mPoolTradeCost(rmp1,rManPool) gt 0) or (p_mPoolTradeCost(rManPool,rmp1) gt 0))),
                  v_mPoolExports(rManPool,rmp1,curFout) - v_mPoolExports(rmp1,rManPool,curFout))
        =E=
    v_mPoolExcessSupply(rManPool,curFout)
        - sum(rManPool_to_ru(rManPool,ru), p_manureExportsToThirdCountries(ru,curFout,"y"));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

<a id="e5"></a>
## e_mPoolBenefits (l. 153-157)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `e_mPoolBenefits`: e_mPoolBenefits (l. 153-157) as a row, = 0: the benefits less the pools' surplus, plus the links' trade costs and the calibration wedges' term (CAPRI's wedges, fixed, on the pools' excess supply; empty with outer_loop.manure_pool_calibration "none").

```gams
e_mPoolBenefits ..
    v_mPoolBenefits =E=  sum(rmp1, v_mPoolSurplus(rmp1,curFout))
                       - sum((rmp1,rmp2) $ (not sameas(rmp1,rmp2)),
                           v_mPoolExports(rmp1,rmp2,curFout)*p_mPoolTradeCost(rmp1,rmp2))
                       - sum(rmp1, v_mPoolExcessSupply(rmp1,curFout)*v_mPoolPriceCal(rmp1,curFout));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

<a id="e6"></a>
## e_mPoolPriceCal (l. 168-170)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `e_mPoolPriceCal`: e_mPoolPriceCal(rManPool, curFout) (l. 168-170) as a row, = 0: the pool's price less the supply models' price and its calibration wedge. CasADi or floats.

```gams
e_mPoolPriceCal(rManPool,curFout) ..
    v_mPoolPrice(rManPool,curFout)
        =E= v_mPoolPriceSupMod(rManPool,curFout) + v_mPoolPriceCal(rManPool,curFout);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

<a id="e7"></a>
## e_mPoolObjeCal (l. 177-184)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `e_mPoolObjeCal`: e_mPoolObjeCal (l. 177-184): the calibration's objective v_mPoolObjeCal, the wedges' squares plus p_mu times the complementarity gaps' squares, over CAPRI's scale (1 + 1000 / p_mu). v_mPoolPriceCal over the pools, v_mPoolCSGap over the links (CasADi or floats).

```gams
e_mPoolObjeCal ..

*   Scale the objective value to avoid large value initially
    v_mPoolObjeCal*(1 + 1000/p_mu) =E=

      sum(rManPool, sqr(v_mPoolPriceCal(rManPool,curFout)))

    + sum((rmp1,rmp2), p_mu*sqr(v_mPoolCSGap(rmp1,rmp2,curFout)));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

<a id="e8"></a>
## e_mPoolPriceEq (l. 188-189)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `e_mPoolPriceEq`: e_mPoolPriceEq(rmp1, rmp2, curFout) (l. 188-189) as a row, <= 0: no arbitrage on the link rmp1 -> rmp2, the price gap at most the trade cost. CasADi or floats.

```gams
e_mPoolPriceEq(rmp1,rmp2,curFout) ..
    v_mPoolPrice(rmp2,curFout)-v_mPoolPrice(rmp1,curFout) =L= p_mPoolTradeCost(rmp1,rmp2);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

<a id="e9"></a>
## e_mPoolCSCal (l. 193-195)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `e_mPoolCSCal`: e_mPoolCSCal(rmp1, rmp2, curFout) (l. 193-195) as a row, <= 0: the complementary slackness of the link's trade, (trade cost - price gap) x trade, at most the gap v_mPoolCSGap. CasADi or floats.

```gams
e_mPoolCSCal(rmp1,rmp2,curFout) ..
    (p_mPoolTradeCost(rmp1,rmp2) - (v_mPoolPrice(rmp2,curFout)-v_mPoolPrice(rmp1,curFout)))
    *v_mPoolExports(rmp1,rmp2,curFout) =L= v_mPoolCSGap(rmp1,rmp2,curFout);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

<a id="e10"></a>
## p_mTradeAddCost (l. 427-431)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/declare_manure_market.py`, `p_mTradeAddCost`: p_mTradeAddCost(rmp1, rmp2) (l. 427-431), the autarky buffer added to the trade cost of a link unused at the calibration point: (buf_k + buf_l) / 2 (the price gap term zero at the model's base). A float.

```gams
p_mTradeAddCost(rmp1,rmp2)
   $ [(sum(fout, (v_mPoolExports.l(rmp1,rmp2,fout) + v_mPoolExports.l(rmp2,rmp1,fout))) lt p_mTradeAutarkyTol)
      and sum(fout, v_mPoolExports.range(rmp1,rmp2,fout))]
   = max(0, smax(fout, v_mPoolPrice.l(rmp2,fout) - v_mPoolPrice.l(rmp1,fout) - p_mPoolTradeCost(rmp1,rmp2))
            + (p_mTradeAutarkyBuffer(rmp1) + p_mTradeAutarkyBuffer(rmp2))/2);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/declare_manure_market.py](#m-capri-mod-market-equations-manuremarket-declare-manure-market-py)).

## The modules' departures

The departures the modules' docstrings state for their blocks, for the entries above that state none of their own.

<a id="m-capri-mod-market-equations-manuremarket-declare-manure-market-py"></a>
### capri_mod/market/equations/manuremarket/declare_manure_market.py

Departures from CAPRI: the model's net exports and prices are the deviations from CAPRI's base trade, zero at the base, an equilibrium. CAPRI's calibration of the pool market (m_mPoolMarketCal, l. 168-204 and 300-395, the functions at the end of this module) is solved once by tools/build/build_manure_pool_calibration.py on CAPRI's data (its wedges v_mPoolPriceCal and its links' base flows equal those of CAPRI's own 2030 calibration in the dumps of its runs), and with outer_loop.manure_pool_calibration "capri" (the default since 2 December 2026, KNOWN_ISSUES K248) its wedges enter e_mPoolBenefits as CAPRI's fixed term and its base flows bound the links' trade changes from below (a link used at the calibration point can shrink to zero); until then the wedges were dropped ("none"): CAPRI's wedge shifts each link's cost against the supply models' prices by the wedges' difference (BL, DE, NL to FR at zero, IT to FR 1,262 - 848 EUR per t of N), so the model's trade into France and out of Italy was too small. The trade cost constants cs0, cb0 from the reduced costs of the regions' trade columns at their solution (CAPRI's calibrated constants, supply/define_manure_trade_costs.gms); the fixed third-country exports of e_mPoolClear drop out of the pools' balances in the deviation form; p_mTradeAddCost's price gap term (max(0, P_l - P_k - c)) zero (CAPRI's calibration leaves no link's gap above its cost); exports bounded by the manure produced.
