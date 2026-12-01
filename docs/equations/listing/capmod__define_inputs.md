# capmod/define_inputs.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/define_inputs.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 8 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [64-66](#e1) | `TF_I` | `capri_mod.supply.equations.define_inputs.TF_I_trend` | ported |
| [66](#e2) | `TF_I` | `capri_mod.supply.equations.define_inputs.TF_I` | ported |
| [80-82](#e3) | `p_yieldGrowth` | `capri_mod.supply.equations.define_inputs.p_yieldGrowth` | ported |
| [80-82](#e4) | `p_yieldGrowth` | `capri_mod.supply.equations.fertned.O_HP_yieldGrowth` | departure |
| [107-112](#e5) | `p_dataCopy` | `capri_mod.supply.equations.define_inputs.DATA_IY_Y` | ported |
| [108-112](#e6) | `p_dataCopy` | `capri_mod.coupling.equations.calc_inc_indic.DATA_TOIN_Y` | departure |
| [131-135](#e7) | `DATA` | `capri_mod.supply.equations.greendeal.conventional_io.pest_change_factor_greendeal` | ported |
| [141-157](#e8) | `DATA` | `capri_mod.supply.equations.define_inputs.DATA_QUTS_pesTotal` | departure |

<a id="e1"></a>
## TF_I (l. 64-66)

CAPRI-MOD: `capri_mod/supply/equations/define_inputs.py`, `TF_I_trend`: TF_I(RS, IY, "T") before a scenario's change: the input-saving progress, 0.5% a year (progress: INPUT_SAVING_PROGRESS) from the base year to the simulation year.

```gams
*       --- 0.5 % input saving technical progress per year
*
        TF_I(RS,IY,"T") = 1. -0.005 * (CALYEA("Y")-CALYEA("BAS"));
```

In CAPRI-MOD's notation: TF_I = 1 - 0.005 (Y - BAS). Departures from CAPRI: none (block A5; the caller passed it to TF_I before).

Departures from CAPRI: none (block A5; the caller passed it to TF_I before).

<a id="e2"></a>
## TF_I (l. 66)

CAPRI-MOD: `capri_mod/supply/equations/define_inputs.py`, `TF_I`: TF_I(RS, IY, "T"): the factor on a yield-dependent input's coefficient for the simulation year.

```gams
TF_I(RS,IY,"T") = 1. -0.005 * (CALYEA("Y")-CALYEA("BAS"));
```

In CAPRI-MOD's notation: TF_I = 1 - 0.005 (Y - BAS) (TF_I_trend, the caller's), and where the scenario sets a change pc (a fraction here, CAPRI's percentage / 100) TF_I = (1 + pc) TF_I_trend, or (1 + pc) alone where CAPRI's code drops the trend's factor (scenAugmentsTechChange off: the Green Deal's conventional_io.gms, FIX-5; supply.greendeal_inputs_keep_tech_change keeps it, the default). Departures from CAPRI: none (FIX-5 is a setting).

Departures from CAPRI: none (FIX-5 is a setting).

<a id="e3"></a>
## p_yieldGrowth (l. 80-82)

CAPRI-MOD: `capri_mod/supply/equations/define_inputs.py`, `p_yieldGrowth`: p_yieldGrowth(RS, act): the activity's main-output yield growth from the base year to the simulation year.

```gams
p_yieldGrowth(RS,%pacts%) $ p_dataCopy(RS,%pacts%,"LEVL","BAS")
  = SUM(PACT_TO_Y(%pacts%,curRows) $ p_dataCopy(RS,%pacts%,curRows,"BAS"),
      p_dataCopy(RS,%pacts%,curRows,"Y")/p_dataCopy(RS,%pacts%,curRows,"BAS") );
...
p_yieldGrowth(RS,%pacts%) $ ((NOT p_yieldGrowth(RS,%pacts%))
                           $ p_dataCopy(RS,%pacts%,"LEVL","BAS")) = 1.0;
...
p_yieldGrowth(RS,%pacts%) $ p_dataCopy(RS,%pacts%,"LEVL","BAS")
   = MIN(1.5,MAX(0.5,p_yieldGrowth(RS,%pacts%)));
```

In CAPRI-MOD's notation: G = sum over the activity's main outputs (PACT_TO_Y) of y(Y) / y(BAS), the outputs with a base yield; 1 where that sum is 0; within 0.5-1.5. Only for an activity with a base level (else 0, CAPRI's unassigned value). yield_Y, yield_BAS: the main outputs' yields, in the same order. bounded False: the value before l. 96-102, which O_HP takes (l. 89-92). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e4"></a>
## p_yieldGrowth (l. 80-82)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `O_HP_yieldGrowth`: DATA(RS, crop, "O_HP", "Y") after a change of the crop's yield: the base's O_HP times the yield's growth.

The quote also cites [capmod.gms](capmod.md), [supply/endog_yields.gms](supply__endog_yields.md), [fert/fertned.gms](fert__fertned.md).

```gams
p_yieldGrowth(RS,%pacts%) $ p_dataCopy(RS,%pacts%,"LEVL","BAS")
  = SUM(PACT_TO_Y(%pacts%,curRows) $ p_dataCopy(RS,%pacts%,curRows,"BAS"),
      p_dataCopy(RS,%pacts%,curRows,"Y")/p_dataCopy(RS,%pacts%,curRows,"BAS") );
...
p_dataCopy(RS,%pacts%,"O_HP","BAS")  = DATA(RS,%pacts%,"O_HP","BAS");
*
DATA(RS,%pacts%,"O_HP","Y") $ p_yieldGrowth(RS,%pacts%)
     = p_dataCopy(RS,%pacts%,"O_HP","BAS") * p_yieldGrowth(RS,%pacts%);
```

Departures from CAPRI: in form: the base is the simulation year's O_HP at CAPRI's 2030 reference yield, not the base period's; the same O_HP where CAPRI's O_HP at BAS equals the main output's yield, as it does in all 7,312 region x crop rows with a base level (the docstring above).

<a id="e5"></a>
## p_dataCopy (l. 107-112)

CAPRI-MOD: `capri_mod/supply/equations/define_inputs.py`, `DATA_IY_Y`: DATA(RS, act, IY, "Y"): a directly yield-dependent input's coefficient in the simulation year.

```gams
p_dataCopy(RS,%pacts%,IY,"BAS") = DATA(RS,%pacts%,IY,"BAS");
DATA(RS,%pacts%,IY,"Y") $ p_dataCopy(RS,%pacts%,IY,"BAS")
    = ( p_dataCopy(RS,%pacts%,IY,"BAS")
         * (1-p_inputDemandFactor(%pacts%,IY) + p_inputDemandFactor(%pacts%,IY) * p_yieldGrowth(RS,%pacts%)))
                             * TF_I(RS,IY,"T");
```

In CAPRI-MOD's notation: x(Y) = x(BAS) (1 - f + f G) TF_I, f CAPRI's p_inputDemandFactor (inputs/yieldIY.gms, 1 where its table leaves it blank, l. 103), G p_yieldGrowth above, TF_I above. Unchanged (the caller keeps its value) where x(BAS) is 0: None. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e6"></a>
## p_dataCopy (l. 108-112)

CAPRI-MOD: `capri_mod/coupling/equations/calc_inc_indic.py`, `DATA_TOIN_Y`: DATA(RU, MPACT, "TOIN", SIMY) of a crop at the simulation year's coefficients (EUR per ha): its directly yield-dependent inputs at the year's coefficients (capmod/define_inputs.gms) at the simulation year's UVAG, with the input-saving progress TF_I, plus its fertilisers' need at their unit value.

```gams
p_dataCopy(RS,%pacts%,IY,"BAS") = DATA(RS,%pacts%,IY,"BAS");
DATA(RS,%pacts%,IY,"Y") $ p_dataCopy(RS,%pacts%,IY,"BAS")
    = ( p_dataCopy(RS,%pacts%,IY,"BAS")
         * (1-p_inputDemandFactor(%pacts%,IY) + p_inputDemandFactor(%pacts%,IY) * p_yieldGrowth(RS,%pacts%)))
                             * TF_I(RS,IY,"T");
```

In CAPRI-MOD's notation: TOIN_a = TF_I x sum_IY DATA_I(BAS) (1 - f + f G) UVAG_I + sum_FNUT n_FNUT UVAG_FNUT / 1000; iy_uvag the first sum before TF_I (input_coefs_2030.csv iy_uvag_eur_ha, tools/build/build_input_coefs_2030.py, in the model's money), need_kg_ha and uvag_fnut per nutrient (CAPRI's 2030 need per crop and the member state's UVAG of the nutrient, EUR per t; capri_mod/fert/npk.py). Checked against CAPRI's 2030 reference (dataOut TOIN at the solution, a check only): Denmark's soft wheat 1,761.2 against 1,764.8 EUR/ha and rapeseed 2,188.2 against 2,188.4 in CAPRI's 2030 money.

Departures from CAPRI: the year's coefficients of the mean technology (CAPRI's DATA(SIMY) weights them with the technology mix, sol_simy.gms l. 377-384; the model's mix column carries the difference T1 - T2 in its margin); WIRR (irrigation water, the water module off) not valued.

<a id="e7"></a>
## DATA (l. 131-135)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/conventional_io.py`, `pest_change_factor_greendeal`: The factor on every pesticide application of an EU region under the Green Deal's targets with the pesticide module (DATA(RU, mCact, pestoAgg, "Y") after define_inputs.gms), from the plant protection's regional change: conventional_io.gms sets the change factor from PLAP's total change (the organic target's and the remaining one), organic_io.gms sets the aggregates' percentage change to the organic target's, and define_inputs.gms applies both.

```gams
DATA(RU,mCact,pestoAgg,"Y")  $ DATA(RU,mCact,pestoAgg,"ChangeFactor")
      = DATA(RU,mCact,pestoAgg,"Y") * DATA(RU,mCact,pestoAgg,"ChangeFactor");

DATA(RU,mCact,pestoAgg,"Y")  $ DATA(RU,mCact,pestoAgg,"PercentageChange")
  = DATA(RU,mCact,pestoAgg,"Y") * (1. + DATA(RU,mCact,pestoAgg,"PercentageChange")/100);
```

Departures from CAPRI: none with organic_cut "capri" (the setting supply.pest_organic_cut, the default): as CAPRI's code runs, the organic target's cut enters twice, once in PLAP's total and once as the aggregates' percentage change, which looks unintended in CAPRI (the comment at organic_io.gms l. 67-71 guards PLAP against that double count, not the aggregates; asked of Bonn). "once": factor = 1 + pc_plap, PLAP's total alone, which holds the organic part (conventional_io.gms l. 115-126).

<a id="e8"></a>
## DATA (l. 141-157)

CAPRI-MOD: `capri_mod/supply/equations/define_inputs.py`, `DATA_QUTS_pesTotal`: DATA(RU, "QUTS", "pesTotal", "Y"): the quota on the region's total pesticide use (t), its change factor on the use at the base levels GROF.

```gams
*            -- Baseline total pesticide use

        DATA(RU,"GROF","pesTotal","Y")
          = sum((mCACT,PESTOAGG,A), Data(ru,mCACT,PESTOAGG,"y")*(1+p_technFact(ru,MCACT,pestoAgg,A))*v_actLevl.l(ru,MCACT,A))*.001;

*               ... is partly used to determine the quota level by region

        DATA(RU,"QUTS","pesTotal","Y") $ DATA(RU,"QUTS","pesTotal","AbsoluteLevel")
          = DATA(RU,"QUTS","pesTotal","AbsoluteLevel") $ (DATA(RU,"QUTS","pesTotal","AbsoluteLevel") ne eps);

        DATA(RU,"QUTS","pesTotal","Y") $ DATA(RU,"QUTS","pesTotal","AbsoluteChange")
         = DATA(RU,"GROF","pesTotal","Y")
         + DATA(RU,"QUTS","pesTotal","AbsoluteChange") $ (DATA(RU,"QUTS","pesTotal","AbsoluteChange") ne eps);


        DATA(RU,"QUTS","pesTotal","Y")  $ DATA(RU,"QUTS","pesTotal","ChangeFactor")
              = DATA(RU,"GROF","pesTotal","Y") * DATA(RU,"QUTS","pesTotal","ChangeFactor");
```

Departures from CAPRI: the change factor only (CAPRI's AbsoluteLevel, AbsoluteChange and PercentageChange forms are the same quota written otherwise; the port's scenarios give the factor).
