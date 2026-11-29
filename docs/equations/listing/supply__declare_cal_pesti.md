# supply/declare_cal_pesti.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/declare_cal_pesti.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 5 quoted blocks, 5 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [60-64](#e1) | `pestiOptimal_` | `capri_mod.supply.equations.cal_pesti.pestiOptimal_` | ported |
| [66-70](#e2) | `pestiEla_` | `capri_mod.supply.equations.cal_pesti.pestiEla_` | ported |
| [73-79](#e3) | `pestiMinDamage_` | `capri_mod.supply.equations.cal_pesti.pestiMinDamage_` | ported |
| [81-94](#e4) | `powerObje_` | `capri_mod.supply.equations.cal_pesti.powerObje_` | ported |
| [100-115](#e5) | `farmerObje_` | `capri_mod.supply.equations.pesti_test.farmerObje_` | ported |

<a id="e1"></a>
## pestiOptimal_ (l. 60-64)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `pestiOptimal_`: The farmer's first-order condition at the observed application (the derivative of the damage function equals the price-damage ratio), in logs.

```gams
pestiOptimal_(runr,PACTCUR,pestCur,A) $ (p_pestPar(RUNR,PACTCUR,pestCur,A,"priceDamagRatio") $ (not excl_map(runr,pactCur,pestCur)))..

    log(p_pestPar(RUNR,PACTCUR,pestCur,A,"ApplPerHa"))*(v_pestPar(RUNR,PACTCUR,pestCur,A,"Expon")-1)
       =E= log(v_pestPar(RUNR,PACTCUR,pestCur,A,"SlopLin")-p_pestPar(RUNR,PACTCUR,pestCur,A,"priceDamagRatio"))
          -log(v_pestPar(RUNR,PACTCUR,pestCur,A,"SlopExpo")*v_pestPar(RUNR,PACTCUR,pestCur,A,"Expon")) ;
```

In CAPRI-MOD's notation: log(a) (Expon - 1) - log(SlopLin - pdr) + log(SlopExpo Expon) = 0, with a = ApplPerHa, pdr = priceDamagRatio. Returns the residual (left minus right).

Departures from CAPRI: none.

<a id="e2"></a>
## pestiEla_ (l. 66-70)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `pestiEla_`: The demand's own-price elasticity implied by the power function at the observed point.

```gams
pestiEla_(runr,PACTCUR,pestCur,A) $ (p_pestPar(RUNR,PACTCUR,pestCur,A,"priceDamagRatio") $ (not excl_map(runr,pactCur,pestCur)))..

    v_pestPar(RUNR,PACTCUR,pestCur,A,"powerPriceEla")*(1 - v_pestPar(RUNR,PACTCUR,pestCur,A,"SlopLin")
                                                         / p_pestPar(RUNR,PACTCUR,pestCur,A,"priceDamagRatio"))
       =E= 1/(v_pestPar(RUNR,PACTCUR,pestCur,A,"Expon")-1) ;
```

In CAPRI-MOD's notation: powerPriceEla (1 - SlopLin / pdr) - 1 / (Expon - 1) = 0. Returns the residual.

Departures from CAPRI: none.

<a id="e3"></a>
## pestiMinDamage_ (l. 73-79)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `pestiMinDamage_`: The lowest damage factor the power function reaches (at its minimum in the application).

```gams
pestiMinDamage_(runr,PACTCUR,pestCur,A) $ (p_pestPar(RUNR,PACTCUR,pestCur,A,"priceDamagRatio") $ (not excl_map(runr,pactCur,pestCur)))..

    v_pestPar(RUNR,PACTCUR,pestCur,A,"minRelDamage")
       =E= 1 - (v_pestPar(RUNR,PACTCUR,pestCur,A,"SlopLin")
               /(v_pestPar(RUNR,PACTCUR,pestCur,A,"SlopExpo")
                *v_pestPar(RUNR,PACTCUR,pestCur,A,"Expon")   ))**(1/(v_pestPar(RUNR,PACTCUR,pestCur,A,"Expon")-1))
               *(1-1/v_pestPar(RUNR,PACTCUR,pestCur,A,"Expon"))*v_pestPar(RUNR,PACTCUR,pestCur,A,"SlopLin") ;
```

In CAPRI-MOD's notation: minRelDamage - (1 - (SlopLin / (SlopExpo Expon))^(1 / (Expon - 1)) (1 - 1 / Expon) SlopLin) = 0. Returns the residual.

Departures from CAPRI: none.

<a id="e4"></a>
## powerObje_ (l. 81-94)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `powerObje_`: A cell's term of the calibration's objective: the minimum damage close to zero, the elasticity close to the prior, a penalty on a negative minimum damage (a yield gain).

```gams
powerObje_..

    v_obje*100
       =E= sum((RUNR,PACTCUR,pestCur,A) $ (p_pestPar(RUNR,PACTCUR,pestCur,A,"priceDamagRatio") $ (not excl_map(runr,pactCur,pestCur))),

                                      sqr(v_pestPar(RUNR,PACTCUR,pestCur,A,"minRelDamage"))

                 + p_pestiEla("wgt")* sqr(v_pestPar(RUNR,PACTCUR,pestCur,A,"powerPriceEla")-p_pestiEla("prior") )


              + p_pestiEla("negwgt")* SQR(( 0+ v_pestPar(RUNR,PACTCUR,pestCur,A,"minRelDamage")
                                          - SQRT( SQR( 0-v_pestPar(RUNR,PACTCUR,pestCur,A,"minRelDamage")) + SQR(0.01))
                                           + 0.01)/2 -0)
                 ) ;
```

Departures from CAPRI: none.

<a id="e5"></a>
## farmerObje_ (l. 100-115)

CAPRI-MOD: `capri_mod/supply/equations/pesti_test.py`, `farmerObje_`: The farmer's objective of the test: the yield's value net of the marginal fertiliser cost times the yield factor, less the pesticides bought.

```gams
  farmerObje_..

      v_obje *1.e0
         =E= sum((RUNR,MCACT,A) $ (pactCur(mCact) $ p_pestPar(RUNR,MCACT,"yild",A,"NoDamageYld")),
                     (p_pestPar(RUNR,MCACT,"yild",A,"NoDamageYld")-p_pestPar(RUNR,MCACT,"FERC",A,"margCostYld"))
*                   * v_pestPar(Runr,MCACT,"yild",A,"yldPestFac")
                   * v_yldPestFac(runr,MCACT,A)

                   - sum(PESTOAGG $ pestCur(pestoAgg), ( data(runr,"uvag",pestoAgg,"y")
*     Prices are only assigned to data() for elements of set inputs I (in calc_aver)=> Use crop specific aggregate prices:
$Ifi %PESTDISAGGStage%==SelAI                          + p_pestPar(RUNR,MCACT,pestoAgg,A,"uvag") $ (not data(RUNR,"uvag",pestoAgg,"y"))
                                                       )
*                                                      "Testincrease"=-1/prior to test choke price
                                                     *(1+p_pestiEla("testincrease"))
                                                     * v_pestiPerHa(RUNR,MCACT,pestoAgg,A))
```

Departures from CAPRI: none (the selAI line not ported).
