# reports/feoga.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/feoga.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 5 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [62-64](#e1) | `DATA` | `capri_mod.coupling.equations.feoga.DATA_MPACT_psBudRows` | ported |
| [87-98](#e2) | `DATA` | `capri_mod.coupling.equations.feoga.DATA_FEOP_O` | ported |
| [100-105](#e3) | `DATA` | `capri_mod.coupling.equations.feoga.DATA_psBudCols_O` | ported |
| [111-116](#e4) | `DATA` | `capri_mod.coupling.equations.feoga.DATA_FEOP_UAAR` | ported |
| [151-159](#e5) | `DATA` | `capri_mod.coupling.equations.feoga.DATA_FEOP_O_idle` | ported |

<a id="e1"></a>
## DATA (l. 62-64)

CAPRI-MOD: `capri_mod/coupling/equations/feoga.py`, `DATA_MPACT_psBudRows`: DATA(RUNR, MPACT, psBudRows, SIMY): an activity's premium per unit paid from a budget, its premiums by payment x the budget's share of each (sequences over the payments in the same order; EUR per ha or head).

```gams
DATA(RUNR,MPACT,psBudRows,"%SIMY%") $ DATA(RUNR,MPACT,"PRME","%SIMY%")
    = sum( (PSDPAY,psBud) $ ( p_budToPsdPay(psBud,PSDPAY) $ sameas(psBudRows,psBud) $ PSDPAY_T_A(MPACT,PSDPAY)),
                                                p_premPaym(RUNR,MPACT,PSDPAY,"PRME") * p_budToPsdPay(psBud,PSDPAY));
```

In CAPRI-MOD's notation: B_a,bud = sum_s P_a,s p_bud,s.

Departures from CAPRI: none (the condition, a premium of the activity, is the caller's).

<a id="e2"></a>
## DATA (l. 87-98)

CAPRI-MOD: `capri_mod/coupling/equations/feoga.py`, `DATA_FEOP_O`: DATA(MS, "FEOP", O, SIMY) before the idle land's premiums: the premium outlays for a product, the premiums of the activities with the product as their main output (PACT_TO_Y) x their levels (sequences over those activities; EUR per ha or head x 1000 ha or heads / 1000 = EUR million).

```gams
 DATA(MS,"FEOP",O,"%SIMY%")
  = SUM(PACT_TO_Y(MPACT,O) $ DATA(MS,MPACT,"LEVL","%SIMY%"),
*
* --- premium for activity producing O as the main output
*
         ( DATA(MS,MPACT,"PRME","%SIMY%")
*
* --- add premiums paid for set-aside to the activity
*
         +  DATA(MS,MPACT,"SETR","%SIMY%") * 0.01 * DATA(MS,"OSET","PRME","%SIMY%") $ (DATA(MS,MPACT,"SETR","%SIMY%") gt eps)
         )
                                * DATA(MS,MPACT,"LEVL","%SIMY%") )/1000.;
```

In CAPRI-MOD's notation: FEOP_O = sum_a PRME_a L_a / 1000. The set-aside term is zero: the report sets SETR to zero before (reports/sol_simy.gms l. 2617, capmod/reports.gms l. 94 before l. 188), and the model has no obligatory set-aside in 2030. Departures from CAPRI: none in the statement.

Departures from CAPRI: none in the statement.

<a id="e3"></a>
## DATA (l. 100-105)

CAPRI-MOD: `capri_mod/coupling/equations/feoga.py`, `DATA_psBudCols_O`: DATA(MS, psBudCols, O, SIMY) before the idle land's premiums: a product's premium outlays from a budget (sequences over the activities with the product as their main output, B their premium per unit from the budget, DATA_MPACT_psBudRows; EUR million).

```gams
DATA(MS,psBudCols,O,"%SIMY%") $ DATA(MS,"FEOP",O,"%SIMY%")
   = SUM( (PACT_TO_Y(MPACT,O),psBudRows) $ ( (DATA(MS,MPACT,psBudRows,"%SIMY%") or DATA(MS,"OSET",psBudRows,"%SIMY%")) $ sameas(psBudCols,psBudRows)),
          ( DATA(MS,MPACT,psBudRows,"%SIMY%")
          + (DATA(MS,MPACT,"SETR","%SIMY%") * 0.01 * DATA(MS,"OSET",psBudRows,"%SIMY%"))  $ (DATA(MS,MPACT,"SETR","%SIMY%") gt eps)
          )
              * DATA(MS,MPACT,"LEVL","%SIMY%"))/1000.;
```

In CAPRI-MOD's notation: bud_O = sum_a B_a L_a / 1000 (where FEOP_O is not zero; the set-aside term zero, as in DATA_FEOP_O).

Departures from CAPRI: none: the set-aside term is zero, the report setting SETR to zero before (as in DATA_FEOP_O).

<a id="e4"></a>
## DATA (l. 111-116)

CAPRI-MOD: `capri_mod/coupling/equations/feoga.py`, `DATA_FEOP_UAAR`: DATA(MS, "FEOP", "UAAR", SIMY) (and DATA(MS, "FEOP", psBudRows, SIMY) with the budget's premiums): the idle land's premiums per 1000 ha of the crops receiving premiums, the premiums of the fallow land and the voluntary set-aside (FALL, VSET; the obligatory ISET and TSET where present) x their levels over the area of the crops with a premium and a main output (sequences over the idle land's activities, and over the crops; EUR million per 1000 ha).

```gams
 DATA(MS,"FEOP","UAAR","%SIMY%")    =  SUM( (MCACT,O) $ (DATA(MS,MCACT,"PRME","%SIMY%") $ PACT_TO_Y(MCACT,O)),
                                                                                DATA(MS,MCACT,"LEVL","%SIMY%"));


 DATA(MS,"FEOP",psBudRows,"%SIMY%") =  SUM( (MCACT,O) $ (DATA(MS,MCACT,psBudRows,"%SIMY%") $ PACT_TO_Y(MCACT,O)),
                                                                                DATA(MS,MCACT,"LEVL","%SIMY%"));
*
*  --- premiums paid to idling land in relation to areas receiving supports (above)
*
 DATA(MS,"FEOP","UAAR","%SIMY%") $ DATA(MS,"FEOP","UAAR","%SIMY%")
   = ( DATA(MS,"FALL","PRME","%SIMY%")*DATA(MS,"FALL","LEVL","%SIMY%") * 0.001
      +DATA(MS,"VSET","PRME","%SIMY%")*DATA(MS,"VSET","LEVL","%SIMY%") * 0.001
      +(  DATA(MS,"ISET","PRME","%SIMY%")*DATA(MS,"ISET","LEVL","%SIMY%") * 0.001
        + DATA(MS,"TSET","PRME","%SIMY%")*DATA(MS,"TSET","LEVL","%SIMY%") * 0.001)
          $ ((NOT SUM(MPACT $ (DATA(MS,MPACT,"SETR","%SIMY%") gt eps),1))
                        OR DATA(MS,"OSET","FLOOR","%SIMY%"))) / DATA(MS,"FEOP","UAAR","%SIMY%") ;

*
 DATA(MS,"FEOP",psBudRows,"%SIMY%") $ DATA(MS,"FEOP",psBudRows,"%SIMY%")
   = ( DATA(MS,"FALL",psBudRows,"%SIMY%")*DATA(MS,"FALL","LEVL","%SIMY%") * 0.001
      +DATA(MS,"VSET",psBudRows,"%SIMY%")*DATA(MS,"VSET","LEVL","%SIMY%") * 0.001
      +( DATA(MS,"ISET",psBudRows,"%SIMY%")*DATA(MS,"ISET","LEVL","%SIMY%") * 0.001
      +  DATA(MS,"TSET",psBudRows,"%SIMY%")*DATA(MS,"TSET","LEVL","%SIMY%") * 0.001)
          $ ((NOT SUM(MPACT $ (DATA(MS,MPACT,"SETR","%SIMY%") gt eps),1))
                        OR DATA(MS,"OSET","FLOOR","%SIMY%"))) / DATA(MS,"FEOP",psBudRows,"%SIMY%") ;
```

In CAPRI-MOD's notation: U = 0.001 sum_i PRME_i L_i / sum_c L_c, the crops c with a premium (with the budget's premium, for a budget) and a main output. Departures from CAPRI: none in the statement (the model has no ISET and TSET).

Departures from CAPRI: none in the statement (the model has no ISET and TSET).

<a id="e5"></a>
## DATA (l. 151-159)

CAPRI-MOD: `capri_mod/coupling/equations/feoga.py`, `DATA_FEOP_O_idle`: DATA(MS, "FEOP", O, SIMY) (and DATA(MS, psBudCols, O, SIMY) with the budget's FEOP_UAAR): the product's premium outlays with its crops' share of the idle land's premiums, their levels x the outlays per 1000 ha (the crops with a premium and the product as their main output; EUR million).

```gams
 DATA(MS,"FEOP",O,"%SIMY%")   =  DATA(MS,"FEOP",O,"%SIMY%")
*
                             + SUM(MCACT $ (DATA(MS,MCACT,"PRME","%SIMY%") $ PACT_TO_Y(MCACT,O)),
                                             DATA(MS,MCACT,"LEVL","%SIMY%") * DATA(MS,"FEOP","UAAR","%SIMY%"));

 DATA(MS,psBudCols,O,"%SIMY%")   =  DATA(MS,psBudCols,O,"%SIMY%")
*
                             + SUM( (MCACT,psBudRows) $ (DATA(MS,MCACT,"PRME","%SIMY%") $ SAMEAS(psbudCols,psbudRows) $ PACT_TO_Y(MCACT,O)),
                                             DATA(MS,MCACT,"LEVL","%SIMY%") * DATA(MS,"FEOP",psBudRows,"%SIMY%"));
```

In CAPRI-MOD's notation: FEOP_O + sum_c L_c U.

Departures from CAPRI: none.
