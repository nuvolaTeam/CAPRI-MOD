# supply/cal_pesti.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/cal_pesti.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 15 quoted blocks, 0 of them equations; 4 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [32-34](#e1) | `p_pestPar` | `capri_mod.supply.equations.cal_pesti.p_pestPar_ApplPerHa` | ported |
| [168-175](#e2) | `p_pestPar` | `capri_mod.supply.equations.cal_pesti.p_pestPar_NoDamageYld` | ported |
| [181-223](#e3) | `p_pestPar` | `capri_mod.supply.equations.cal_pesti.p_pestPar_margCostYld` | ported |
| [225-237](#e4) | `p_negMargWoPesti` | `capri_mod.supply.equations.cal_pesti.p_negMargWoPesti` | departure |
| [242-257](#e5) | `p_pestPar` | `capri_mod.supply.equations.cal_pesti.p_pestPar_priceDamagRatio` | ported |
| [268-272](#e6) | `p_pestPar` | `capri_mod.supply.equations.cal_pesti.p_pestPar_slopFudg` | ported |
| [299-319](#e7) | `v_pestPar_start_and_bounds` | `capri_mod.supply.equations.cal_pesti.v_pestPar_start_and_bounds` | departure |
| [322-371](#e8) | `loop` | `capri_mod.supply.equations.cal_pesti.m_pestiCaliPower_loop` | departure |
| [406-410](#e9) | `p_pestPar` | `capri_mod.supply.equations.cal_pesti.p_pestPar_powerDamageFac` | ported |
| [472-484](#e10) | `p_pestiEla` | `capri_mod.supply.equations.cal_pesti.p_pestPar_PowerUtility` | ported |
| [490-508](#e11) | `p_pestPar` | `capri_mod.supply.equations.cal_pesti.choose_form` | ported |
| [510-515](#e12) | `p_pestPar` | `capri_mod.supply.equations.cal_pesti.p_pestPar_NoDamageFac` | ported |
| [519-526](#e13) | `m_pestiTest_cell` | `capri_mod.supply.equations.pesti_test.m_pestiTest_cell` | departure |
| [530-531](#e14) | `p_pestiEla` | `capri_mod.supply.equations.pesti_test.p_pestiEla_testincrease` | ported |
| [556](#e15) | `pestiCaliProblems_map` | `capri_mod.supply.equations.pesti_test.pestiCaliProblems_map` | ported |

<a id="e1"></a>
## p_pestPar (l. 32-34)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `p_pestPar_ApplPerHa`: The application per ha of an aggregate on a crop's technology (kg per ha).

```gams
p_pestPar(runr,mCACT,pesModDis,A,"ApplPerHa")
   = Data(runr,mCACT,PESMODDIS,"y")*.001*(1+p_technFact(runr,MCACT,pesModDis,A))
   $ (p_technFact(runr,MCACT,"LEVL",A)*Data(runr,mCACT,"LEVL","y"))     ;
```

In CAPRI-MOD's notation: ApplPerHa = DATA(pesto, "Y") x 0.001 x (1 + technFact(pesto, A)) where the technology has a share (technFact(LEVL, A)) and the crop a level at "Y"; DATA in g per ha. technFact of an aggregate is the general inputs' +-0.25 (intens/techf.gms l. 92-93; with the module on, PACT_TO_I(PACT, pesModDis) = PACT_TO_I(PACT, "PLAP"), sets.gms l. 5365-5368).

Departures from CAPRI: none.

<a id="e2"></a>
## p_pestPar (l. 168-175)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `p_pestPar_NoDamageYld`: The crop's monetary yield after the on-farm share and without damage (EUR per ha), the value the avoided damage is measured in.

```gams
p_pestPar(RUNR,MCACT,"yild",A,"NoDamageYld")  $ p_technFact(runr,MCACT,"LEVL",A)
   = sum(pact_to_o(mCact,OMS),data(RUNR,mcact,OMS,"y")*( data(RUNR,"uvag",OMS,"y")
                                                                                   $ (not sameas(oms,"sugb"))
                                                        +p_emr(runr,a)             $ (    sameas(oms,"sugb"))
                                                        )
                                                      *(1+p_technFact(RUNR,MCACT,OMS,A))
                                                      *(1-p_onFarmShare(RUNR,OMS))*.001)
   $ (p_technFact(runr,MCACT,"LEVL",A)*Data(runr,mCACT,"LEVL","y"))     ;
```

In CAPRI-MOD's notation: sum over the crop's outputs OMS (PACT_TO_O) of DATA(OMS, "Y") x price x (1 + technFact(OMS, A)) x (1 - p_onFarmShare(OMS)) x 0.001, the price UVAG(OMS) at "Y" (sugar beet: p_emr, the expected marginal revenue of sugar beet production, sugar/adjQuot.gms), where the technology has a share and the crop a level. outputs: [(DATA_Y, price, technFact, onFarmShare)].

Departures from CAPRI: none.

<a id="e3"></a>
## p_pestPar (l. 181-223)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `p_pestPar_margCostYld`: The marginal fertiliser cost of the avoided yield loss for one nutrient (EUR per ha): the nutrient need the yield carries, net of the residues' supply, at the member state's fertiliser price; FERC their sum over the nutrients (l. 223).

```gams
  p_pestPar(RUNR,MCACT,FNUT,A,"margCostYld") $ (p_technFact(RUNR,MCACT,"LEVL",A) $ p_pestPar(RUNR,MCACT,"yild",A,"NoDamageYld"))

    =  (
*     - total nutrient need of crops in kg/ha (retention - biolog. fixation for certain crops) * nutrient factor
*
         %data%(RUNR,MCACT,FNUT,"Y")*(1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF"))*v_cropNutNeedMultFact.l(RUNR,FNUT,A)
*
*     - soil property effect
*
       * (p_nitrFact(RUNR,"ALL","DEFR") $ SAMEAS(FNUT,"NITF") + 1 $ (NOT SAMEAS(FNUT,"NITF")))
*
*     - increasing fertilizing needs as a function of the exogenous yield differential between technologies (works together with next)
*
       * SQRT([1.+p_technFact(RUNR,MCACT,"Yield",A)+.2 $ SAMEAS(MCACT,"GRAI") - .2 $ SAMEAS(MCACT,"GRAE")] $ data(RUNR,MCACT,FNUT,"Y"))
*
*     - factor describing the changes in removal of nutrients resulting from yield difference stored in TECHF
*
       *(p_technFact(RUNR,MCACT,FNUT,A)+1.)
*
*     - crop residue output of nutrients from crops in kg/ha (without atmospheric deposition),
*
       - SUM( FOUT_T_N(FOUT,FNUT),

            (p_technFact(RUNR,mCact,FOUT,A)+1.)
           *(%data%(RUNR,mCact,FOUT,"Y")-(p_nitrBalance(RUNR,"AtmDep")+p_nitrBalance(RUNR,"Mineralis")) $ sameas(fout,"mann"))

*     - considering nutrient availability and gaseous losses
*
           * v_nutAvailFactCRes.l(RUNR,FOUT)
           *(1.-v_emiLoss.l(RUNR,"NETF","N2O","GasTot") $ SAMEAS(FNUT,"NITF") ) )
*
*     - additional mineral fertiliser need to compensate for runoff losses and gaseous losses
*
       ) / (1.-v_emiLoss.l(RUNR,"NETF","N","GasRunTot") $ SAMEAS(FNUT,"NITF") )
*
*     - multiplied with mineral fertiliser price /t*.001 = /kg
*
    *  SUM(R_RAGG(RUNR,MSACT), %data%(MSACT,"UVAG",FNUT,"Y"))*.001 ;


* --- Adding up marginal fertiliser cost of higher yield for all nutients kg/ha*/t*.001=/ha:

  p_pestPar(RUNR,MCACT,"FERC",A,"margCostYld") = sum(fnut,p_pestPar(RUNR,MCACT,FNUT,A,"margCostYld"));
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_negMargWoPesti (l. 225-237)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `p_negMargWoPesti`: Whether the crop's margin of the avoided loss is negative (the marginal fertiliser cost above the yield's value): such a crop gets no price-damage ratio (CAPRI writes the cases to a check file).

```gams
  p_negMargWoPesti(RUNR,MCACT,rows,A,"margCostYld")
    $ (   p_pestPar(RUNR,MCACT,"FERC",A,"margCostYld") gt p_pestPar(RUNR,MCACT,"yild",A,"NoDamageYld"))
    = p_pestPar(RUNR,MCACT,rows,A,"margCostYld");
  p_negMargWoPesti(RUNR,MCACT,"yild",A,"NoDamageYld")
    $ (   p_pestPar(RUNR,MCACT,"FERC",A,"margCostYld") gt p_pestPar(RUNR,MCACT,"yild",A,"NoDamageYld"))
    = p_pestPar(RUNR,MCACT,"yild",A,"NoDamageYld");

  if(card(p_negMargWoPesti),
$ifi     %mode%==capreg  execute_unload "%RESULTS_OUT%\capreg\chk_neg_margin_%bas%%countries_fst2%.gdx" p_negMargWoPesti;
$ifi not %mode%==capreg  execute_unload "%RESULTS_OUT%\baseline\chk_neg_margin_%bas%%sim%%countries_fst2%.gdx" p_negMargWoPesti;

*     abort "negative priceDamagRatio in %system.fn% %system.incline%", p_negMargWoPesti;
    );
```

In CAPRI-MOD's notation: margCostYld(FERC) > NoDamageYld.

Departures from CAPRI: the check file is not written (the flag is returned).

<a id="e5"></a>
## p_pestPar (l. 242-257)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `p_pestPar_priceDamagRatio`: The ratio of the aggregate's price to the avoided maximum damage net of the marginal fertiliser cost (ha per kg), the key term of the farmer's first-order condition; huge ratios removed; the cell endogenous where a ratio remains.

```gams
  p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio")
    $ ( ((p_pestPar(RUNR,MCACT,"yild",A,"NoDamageYld")-p_pestPar(RUNR,MCACT,"FERC",A,"margCostYld"))*p_pestPar(RUNR,mCACT,pestoAgg,A,"maxdamage"))
      $ (not p_negMargWoPesti(RUNR,MCACT,"yild",A,"NoDamageYld")))
    = (data(RUNR,"uvag",pestoAgg,"y")
*     Prices are only assigned to data() for elements of set inputs I (in calc_aver)=> Use crop specific aggregate prices:
$Ifi %PESTDISAGGStage%==SelAI      + p_pestPar(RUNR,MCACT,pestoAgg,A,"uvag") $ (not data(RUNR,"uvag",pestoAgg,"y"))
      )
    / (( p_pestPar(RUNR,MCACT,"yild",A,"NoDamageYld")
       - p_pestPar(RUNR,MCACT,"FERC",A,"margCostYld")   )
    *p_pestPar(RUNR,mCACT,pestoAgg,A,"maxdamage")) ;

*     Remove huge priceDamagRatio entries as these create often unbounded calibration problems (will be treated as fixed)
  p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio") $ (p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio") gt 3000) = 0;

*     Initially we try to model endogenously all cases with a "reasonable" priceDamagRatio (this endogenous set may be reduced later)
  p_pestPar(RUNR,MCACT,pestoAgg,A,"endogenous") = 1 $ p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio");
```

In CAPRI-MOD's notation: r = UVAG(pesto) / ((NoDamageYld - margCostYld(FERC)) x maxDamage) where that denominator is non-zero and the crop's margin is not negative (p_negMargWoPesti, l. 225-232: margCostYld above NoDamageYld); r = 0 above 3,000; endogenous = 1 where r is non-zero. UVAG in EUR per kg (l. 239: "Euro/kg for pesticides"; CAPREG's DATA in g per ha x UVAG / 1000 is EUR per ha), so r in ha per kg as the slopes (l. 262-263). Returns (r, endogenous).

Departures from CAPRI: none (the selAI line not ported).

<a id="e6"></a>
## p_pestPar (l. 268-272)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `p_pestPar_slopFudg`: The linear fall-back's slope from the origin to the observed point (ApplPerHa, 1), and the cell exogenous where that slope is below the price-damage ratio (the observed point is then not an optimum of any linear form).

```gams
p_pestPar(RUNR,MCACT,pestoAgg,A,"slopFudg") $ p_pestPar(RUNR,MCACT,pestoAgg,A,"applPerHa")
   = 1/p_pestPar(RUNR,MCACT,pestoAgg,A,"applPerHa");

p_pestPar(RUNR,MCACT,pestoAgg,A,"endogenous")
   $ (p_pestPar(RUNR,MCACT,pestoAgg,A,"slopFudg") lt p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio")) = 0;
```

In CAPRI-MOD's notation: SlopFudg = 1 / ApplPerHa where ApplPerHa is non-zero; endogenous = 0 where SlopFudg < priceDamagRatio. Returns (SlopFudg, endogenous).

Departures from CAPRI: none.

<a id="e7"></a>
## v_pestPar_start_and_bounds (l. 299-319)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `v_pestPar_start_and_bounds`: The power calibration's start values and bounds of a cell's variables; the retry's start values.

```gams
v_pestPar.l(RUNR,MCACT,pestoAgg,A,"powerPriceEla")
  $ (p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa") $ p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio")) = p_pestiEla("prior") ;
v_pestPar.lo(RUNR,MCACT,pestoAgg,A,"powerPriceEla") $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"powerPriceEla") = -10000;
v_pestPar.up(RUNR,MCACT,pestoAgg,A,"powerPriceEla") $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"powerPriceEla") = 0;

v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopLin")
  $ (p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa") $ p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio")) = 1;
v_pestPar.lo(RUNR,MCACT,pestoAgg,A,"SlopLin")
  $ p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio") = p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio") + 1.e-2;
v_pestPar.up(RUNR,MCACT,pestoAgg,A,"SlopLin")
  $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopLin") = max(v_pestPar.lo(RUNR,MCACT,pestoAgg,A,"SlopLin")+1.e+2,1.e+3);

v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopExpo")   $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopLin") = 1;
v_pestPar.lo(RUNR,MCACT,pestoAgg,A,"SlopExpo")  $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopLin") = 1.e-4;
v_pestPar.up(RUNR,MCACT,pestoAgg,A,"SlopExpo")  $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopLin") = 1.e+3;

v_pestPar.l(RUNR,MCACT,pestoAgg,A,"Expon")   $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopLin") = 2;
v_pestPar.lo(RUNR,MCACT,pestoAgg,A,"Expon")  $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopLin") = 1.+1.e-1;
v_pestPar.up(RUNR,MCACT,pestoAgg,A,"Expon")  $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopLin") = 10.;

v_pestPar.lo(RUNR,MCACT,pestoAgg,A,"minRelDamage")  $ v_pestPar.l(RUNR,MCACT,pestoAgg,A,"SlopLin") = -2000;
```

Departures from CAPRI: a start below its lower bound (SlopLin's 1 under pdr + 0.01) is CAPRI's too; GAMS hands it to the solver, which moves it to the bound, as IPOPT does.

<a id="e8"></a>
## loop (l. 322-371)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `m_pestiCaliPower_loop`: CAPRI's calibration of the power form: the loop over (region, crop) solving at each pass m_pestiCaliPower for each of the region's cells, the levels carried from pass to pass, a retry from the retry's starts where a solve is not optimal, the cell of a failed retry flagged (powerInfes); then the last solve of the cells whose crop and aggregate has no flagged cell (excl_map, all technologies), minRelDamage reset to 0, from the loop's levels.

```gams
  loop((ru,mcact) $  sum((A,pestoAgg) $ ( rcmp(ru) $ p_pestPar(RU,MCACT,pestoAgg,A,"priceDamagRatio")),1),

    option kill   = RUNR;
    RUNR(ru) = YES;

    pestCur(pestoAgg) = yes;

    option kill   = pactCur;
    pactCur(mCact) $ sum(pestcur, Data(ru,mCACT,PESTcur,"y")) = yes;

    v_obje.l = 0;
    v_pestPar.l(RU,MCACT,pestcur,A,"minRelDamage")  = 0;

         m_pestiCaliPower.SOLprint = 2;
         m_pestiCaliPower.SOLVELINK = 5;
         m_pestiCaliPower.limrow = 0;
         m_pestiCaliPower.limcol = 0;
         m_pestiCaliPower.iterlim = 10000;
    SOLVE m_pestiCaliPower USING NLP MinIMIZING v_obje;
    if ( EXECERROR > 0,abort "internal error in %system.fn% in %system.incline%";);

* -- retry if infeasible or non-optimal (helped in several cases)

    if((m_pestiCaliPower.modelstat gt 2)  ,
*
      v_obje.l = 0;
      v_pestPar.l(RUNR,MCACT,pestCur,A,"minRelDamage")  = 0;
      v_pestPar.l(RUNR,MCACT,pestCur,A,"powerPriceEla")
         $ (p_pestPar(runr,mCACT,pestCur,A,"ApplPerHa") $ p_pestPar(RUNR,MCACT,pestCur,A,"priceDamagRatio")) = p_pestiEla("prior") ;
      v_pestPar.l(RUNR,PACTCUR,pestCur,A,"SlopLin")
         $ (p_pestPar(runr,pactCur,pestCur,A,"ApplPerHa") $ p_pestPar(RUNR,PACTCUR,pestCur,A,"priceDamagRatio")) = 1;
      v_pestPar.l(RUNR,PACTCUR,pestCur,A,"SlopExpo")   $ v_pestPar.l(RUNR,PACTCUR,pestCur,A,"SlopLin") = 1;
      v_pestPar.l(RUNR,PACTCUR,pestCur,A,"Expon")   $ v_pestPar.l(RUNR,PACTCUR,pestCur,A,"SlopLin") = 1.1;
      SOLVE m_pestiCaliPower USING NLP MinIMIZING v_obje;

      if (       (m_pestiCaliPower.numinfes gt 0) or (m_pestiCaliPower.ModelStat eq 4)
              or (m_pestiCaliPower.ModelStat eq 5) or (m_pestiCaliPower.ModelStat eq 6),

          p_pestPar(runr,pactCur,pestCur,A,"powerInfes") $ (   (abs(pestiOptimal_.m(runr,pactCur,pestCur,A)) gt eps)
                                                            or (abs(pestiEla_.m(runr,pactCur,pestCur,A)) gt eps)
                                                            or (abs(pestiMinDamage_.m(runr,pactCur,pestCur,A)) gt eps)
                                                            or (abs(pestiOptimal_.lo(runr,pactCur,pestCur,A)-pestiOptimal_.l(runr,pactCur,pestCur,A)) gt 1.e-10)
                                                            or (abs(pestiEla_.lo(runr,pactCur,pestCur,A)-pestiEla_.l(runr,pactCur,pestCur,A)) gt  1.e-10)
                                                            or (abs(pestiMinDamage_.lo(runr,pactCur,pestCur,A)-pestiMinDamage_.l(runr,pactCur,pestCur,A)) gt  1.e-10)
                                                            ) = 1;
         );
*   end of "if((m_pestiCaliPower.modelstat gt 2)":
    );
* end of "loop((ru,mcact,pestoAgg)":
  );



* --- Store results from power fct calibration for later evaluation

    option kill   = RUNR;
    runr(rcmp) = yes;

    pestCur(pestoAgg) = yes;

    option kill   = pactCur;
    pactCur(mCact) $ sum((runr,pestoAgg,A) $ (p_pestPar(RUNR,MCACT,pestoAgg,A,"priceDamagRatio") $ Data(runr,mCACT,pestoAgg,"y")),1) = yes;
    excl_map(runr,pactCur,pestCur) $ sum(a, p_pestPar(runr,pactCur,pestCur,A,"powerInfes")) = yes;

*   Reinitialise to avoid that huge results from single infeasible cases render the whole country infeasible (unbnd)
    v_obje.l = 0;
    v_pestPar.l(RUNR,MCACT,pestoAgg,A,"minRelDamage")  = 0;
*
                 m_pestiCaliPower.holdfixed = 0;
                 m_pestiCaliPower.Solprint  = 1;
                 m_pestiCaliPower.Solvelink = 5;
*                 m_pestiCaliPower.iterlim   = 0;

*    SOLVE m_pestiCaliPower USING NLP MinIMIZING v_obje;

                 m_pestiCaliPower.iterlim   = 10000;

    SOLVE m_pestiCaliPower USING NLP MinIMIZING v_obje;

  p_pestPar(RUNR,PACTCUR,pestoAgg,A,"powerpriceEla") = v_pestPar.l(RUNR,PACTCUR,pestoAgg,A,"powerPriceEla") ;
  p_pestPar(RUNR,PACTCUR,pestoAgg,A,"SlopLin")  = v_pestPar.l(RUNR,PACTCUR,pestoAgg,A,"SlopLin");
  p_pestPar(RUNR,PACTCUR,pestoAgg,A,"SlopExpo") = v_pestPar.l(RUNR,PACTCUR,pestoAgg,A,"SlopExpo");
  p_pestPar(RUNR,PACTCUR,pestoAgg,A,"Expon")    = v_pestPar.l(RUNR,PACTCUR,pestoAgg,A,"Expon");
  p_pestPar(RUNR,PACTCUR,pestoAgg,A,"minRelDamage") = v_pestPar.l(RUNR,PACTCUR,pestoAgg,A,"minRelDamage");
```

In CAPRI-MOD's notation: cells {key: (ApplPerHa, pdr)} with key = (region, crop, aggregate, technology), only cells with a price-damage ratio; a region has one pass per crop with a ratio (CAPRI's loop over (ru, mcact)), each pass solving all the region's cells. Returns {key: {the five items, "powerInfes", "status"}}.

Departures from CAPRI: (register DEP-59) - Each cell is its own NLP (m_pestiCaliPower over one cell), solved by IPOPT, where CAPRI solves a region's cells in one NLP at each pass, and all regions' cells in one NLP at the end, with CONOPT. The objective and the equations are separable by cell, so the joint NLP and the cells' NLPs are the same problem (docs/ DEPARTURES_FROM_CAPRI.md, "Separable NLPs"). IPOPT fails CAPRI's joint form (Austria at 2017: 229 of 645 cells within 1e-4 of CAPREG's terms, against 645 cell by cell; the bake-off of 27 November 2026); CONOPT, which solves it, needs a licence (the project lead, 27 November 2026: cell by cell with IPOPT). - Kept from CAPRI's loop for each cell: the passes over the region's crops, minRelDamage reset at each, the levels carried, the retry from the retry's starts, the flag, excl_map after the loop, the last solve from the levels. The retry and the flag follow the cell's own solve, not the region's. - CAPRI flags a cell of a failed retry where an equation's marginal is non-zero or its level is off its bound (CONOPT's infeasible solution); here where an equation's residual exceeds PESTI_CALI_ROW_TOL (IPOPT's multipliers at an infeasible end are not CONOPT's phase-1 marginals).

<a id="e9"></a>
## p_pestPar (l. 406-410)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `p_pestPar_powerDamageFac`: The power function's damage factor at the observed application.

```gams
p_pestPar(RUNR,PACTCUR,pestoAgg,A,"powerDamageFac") $ p_technFact(RUNR,PACTCUR,"LEVL",A)
  =  (1 - p_pestPar(RUNR,PACTCUR,pestoAgg,A,"SlopLin")
        * p_pestPar(runr,pactCur,pestoAgg,A,"ApplPerHa")
        + p_pestPar(RUNR,PACTCUR,pestoAgg,A,"SlopExpo")
        * p_pestPar(runr,pactCur,pestoAgg,A,"ApplPerHa")**p_pestPar(RUNR,PACTCUR,pestoAgg,A,"Expon"));
```

In CAPRI-MOD's notation: 1 - SlopLin a + SlopExpo a^Expon where the technology has a share.

Departures from CAPRI: none.

<a id="e10"></a>
## p_pestiEla (l. 472-484)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `p_pestPar_PowerUtility`: The power form's utility for a (region, crop, aggregate): the inverse of the penalties over its technologies (elasticity off the prior, remaining damage, negative damage, an infeasible calibration).

```gams
  p_pestiEla("wgt") = 1;
  p_pestiEla("negwgt") = 1000;
*
*      We kick out SUGB, as this crop was never perfectly calibrating (inspite of using p_emr):
  p_pestPar(RUNR,"SUGB",pestoAgg,A,"endogenous") = 0;
*
  p_pestPar(RUNR,MCACT,pestoAgg,A,"PowerUtility") $  ( p_pestPar(RUNR,MCACT,pestoAgg,A,"powerPriceEla")
                                                     $ p_pestPar(RUNR,MCACT,pestoAgg,A,"endogenous"))
    = 1/ sum(A1,
                sqr(  p_pestPar(RUNR,MCACT,pestoAgg,A1,"powerPriceEla") - p_pestiEla("prior"))
            +   p_pestiEla("wgt") * sqr(max(0,p_pestPar(RUNR,MCACT,pestoAgg,A1,"powerDamageFac")))
            +   p_pestiEla("negwgt") * sqr(min(0,p_pestPar(RUNR,MCACT,pestoAgg,A1,"powerDamageFac")))
            +   1e+6*p_pestPar(runr,MCACT,pestoAgg,A1,"powerInfes"));
```

Departures from CAPRI: none.

<a id="e11"></a>
## p_pestPar (l. 490-508)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `choose_form`: The form kept per cell: the power function where its utility reaches 0.05, else the linear fall-back (Expon set to 0, SlopLin its slope); the damage factors at the observed point and the current damage.

```gams
  p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon")        $ (  p_pestPar(RUNR,MCACT,pestoAgg,A,"PowerUtility") lt .05) = 0;

* --- Fall back option damage factor (for checking file)
  p_pestPar(RUNR,MCACT,pestoAgg,A,"fudgeDamageFac")      $ p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopFudg")
    =(     (1-p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopFudg")*p_pestPar(runr,mCact,pestoAgg,A,"ApplPerHa"))
      +SQRT(sqr(p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopFudg")*p_pestPar(runr,mCact,pestoAgg,A,"ApplPerHa")-1)
           +p_pestFudge))/2;
*
*     Delete the fall back option parameters if they are not needed...
  p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopFudg")  $ p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon") = 0;
*
*     ... but copy the slope to the standard slopLin if needed
  p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopLin") $ (not p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon"))
      = p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopFudg")   ;

  p_pestPar(RUNR,MCACT,pestoAgg,A,"curDamage")
    = p_pestPar(RUNR,MCACT,pestoAgg,A,"maxDamage")
    *( p_pestPar(RUNR,MCACT,pestoAgg,A,"powerDamageFac")  $ (    p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon"))
      +p_pestPar(RUNR,MCACT,pestoAgg,A,"fudgeDamageFac")  $ (not p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon")))  ;
```

Departures from CAPRI: none.

<a id="e12"></a>
## p_pestPar (l. 510-515)

CAPRI-MOD: `capri_mod/supply/equations/cal_pesti.py`, `p_pestPar_NoDamageFac`: The yield factor without damage, so that the yield factor is one at the observed applications.

```gams
p_pestPar(RUNR,MCACT,"pestotal",A,"curDamage") = sum(PESTOAGG $ pestCur(pestoAgg), p_pestPar(RUNR,MCACT,pestoAgg,A,"curDamage"));

p_pestPar(RUNR,MCACT,"yild",A,"NoDamageFac") $ p_technFact(RUNR,MCACT,"LEVL",A) = 1+p_pestPar(RUNR,MCACT,"pestotal",A,"curDamage") ;

p_pestPar(RUNR,MCACT,"yild",A,"NoDamageFac") $ ( (not p_pestPar(RUNR,MCACT,"yild",A,"NoDamageFac") )
                                               $ sum(PESTOAGG $ pestCur(pestoAgg),p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa")))=1;
```

In CAPRI-MOD's notation: NoDamageFac = 1 + sum over the aggregates of curDamage where the technology has a share; 1 where that is 0 and some aggregate is applied.

Departures from CAPRI: none.

<a id="e13"></a>
## m_pestiTest_cell (l. 519-526)

CAPRI-MOD: `capri_mod/supply/equations/pesti_test.py`, `m_pestiTest_cell`: v_pestiPerHa of a cell at the optimum of m_pestiTest: the observed application where the cell is exogenous, else the application at which the damage avoided by the last unit equals its price, within the test's bounds.

```gams
  v_pestiPerHa.fx(RUNR,MCACT,pestoAgg,A) = p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa") ;
  v_pestiPerHa.Lo(RUNR,MCACT,pestoAgg,A) $ p_pestPar(RUNR,MCACT,pestoAgg,A,"endogenous") = p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa") * .0;
  v_pestiPerHa.up(RUNR,MCACT,pestoAgg,A) $ p_pestPar(RUNR,MCACT,pestoAgg,A,"endogenous") = p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa") * 10;
  v_pestiPerHa.L(RUNR,MCACT,pestoAgg,A)  $ p_pestPar(RUNR,MCACT,pestoAgg,A,"endogenous") = 1e-1*p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa") ;

  v_yldPestFac.fx(%regions%,MCACT,A) $ SUM(pestoAgg, p_pestPar(%regions%,mCACT,pestoAgg,A,"ApplPerHa")) = 1 ;
  v_yldPestFac.lo(RUNR,MCACT,A) $ SUM(pestoAgg $ p_pestPar(RUNR,MCACT,pestoAgg,A,"ApplPerHa"),1) = .0*v_yldPestFac.l(RUNR,MCACT,A);
  v_yldPestFac.up(RUNR,MCACT,A) $ SUM(pestoAgg $ p_pestPar(RUNR,MCACT,pestoAgg,A,"ApplPerHa"),1) = 2.*v_yldPestFac.l(RUNR,MCACT,A);
    ...
  p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa2") = v_pestiPerHa.L(RUNR,MCACT,pestoAgg,A) ;
    ...
  p_pestiEla("testincrease") = 0;
  v_pestiPerHa.L(RUNR,MCACT,pestoAgg,A) = .99*p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa") ;
  v_yldPestFac.l(%regions%,MCACT,A) $ SUM(pestoAgg, p_pestPar(%regions%,mCACT,pestoAgg,A,"ApplPerHa")) = 1 ;
*

  v_pestiPerHa.Lo(RUNR,MCACT,pestoAgg,A) $ p_pestPar(RUNR,MCACT,pestoAgg,A,"endogenous") = p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa") * .0;
  v_pestiPerHa.up(RUNR,MCACT,pestoAgg,A) $ p_pestPar(RUNR,MCACT,pestoAgg,A,"endogenous") = p_pestPar(runr,mCACT,pestoAgg,A,"ApplPerHa") * 10;
  SOLVE m_pestiTest USING NLP MaxIMIZING v_obje;
```

Departures from CAPRI: (register DEP-60; the project lead, 27 November 2026)  the optimum from the first-order condition of the cell's problem, where CAPRI solves all cells of a region as one NLP (CONOPT). Why: the objective separates by cell (the yield factor is a sum over the aggregates, the cost linear) and each cell's problem is convex on its bounds (SlopExpo > 0 and Expon > 1 by the calibration's bounds; the linear form's smooth version), so this point, moved to the nearer bound where it lies outside, is the one optimum a solver reaches; it is exact and needs no solver (the project uses no CONOPT).

<a id="e14"></a>
## p_pestiEla (l. 530-531)

CAPRI-MOD: `capri_mod/supply/equations/pesti_test.py`, `p_pestiEla_testincrease`: The price increase of the test's first solve.

```gams
*      Increase the input  price such that we should get a 100% reduction at the prior elasticity (if this applies to the large change)
  p_pestiEla("testincrease") = -1/p_pestiEla("Prior");
```

In CAPRI-MOD's notation: -1 / prior (3.33 at the prior elasticity -0.3). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e15"></a>
## pestiCaliProblems_map (l. 556)

CAPRI-MOD: `capri_mod/supply/equations/pesti_test.py`, `pestiCaliProblems_map`: Whether a crop and technology is a problem case of the calibration.

```gams
pestiCaliProblems_map(runr,mCACT,A) $ (abs(v_yldPestFac.l(runr,MCACT,A)-1) gt 1e-4) = yes;
```

In CAPRI-MOD's notation: |v_yldPestFac - 1| > 1e-4 at the calibration point. Departures from CAPRI: none.

Departures from CAPRI: none.
