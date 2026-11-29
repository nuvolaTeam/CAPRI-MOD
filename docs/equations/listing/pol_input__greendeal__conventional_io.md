# pol_input/greendeal/conventional_io.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/pol_input/greendeal/conventional_io.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 4 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [118-126](#e1) | `DATA` | `capri_mod.supply.equations.greendeal.conventional_io.DATA_GROF_percentageChange` | departure |
| [128-134](#e2) | `DATA` | `capri_mod.supply.equations.greendeal.conventional_io.pest_change_factor_greendeal` | ported |
| [146-159](#e3) | `DATA` | `capri_mod.supply.equations.greendeal.conventional_io.p_yildReduction` | departure |
| [155-156](#e4) | `DATA_Yild` | `capri_mod.supply.equations.greendeal.conventional_io.DATA_Yild` | departure |

<a id="e1"></a>
## DATA (l. 118-126)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/conventional_io.py`, `DATA_GROF_percentageChange`: (DATA(RU, "GROF", "PLAP", "percentageChange"), DATA(RU, "GROF", "INPO", "percentageChange")): the regional changes of plant protection and other inputs under the pesticide target r (a share) and the organic target o_R: plant protection -o_R from the organic target (organic_io.gms l. 74), -r overall where o_R < r (the remaining target on the conventional area plus the organic part), other inputs + (r - o_R) there (otherCostChange = r).

```gams
     DATA(RU,"GROF","PLAP","percentageChange") $ region_plap(ru)
       =
*    scale back pesticide reduction target with what is already achieved by organic shift
*    because this new part only applies to the remaining (conventional) agricultural area
        (-%plapReduction% * (1 - p_organicAreaTarget(ru))
        * p_already_adjusted(ru, "pesticide", "remainingTarget") / %plapReduction%)

*    pesticide reduction on organic area, as additional to the previous term
         + (DATA(RU,"GROF","PLAP","percentageChange") $ p_already_adjusted(ru, "pesticide", "fromOrganic"));
```

In CAPRI-MOD's notation: remaining = (r - o_R) / (1 - o_R), PLAP = -r (1 - o_R) remaining / r - o_R = -r, INPO = r (1 - o_R) remaining / r = r - o_R. Departures from CAPRI: the closed forms (the same values), as shares.

Departures from CAPRI: the closed forms (the same values), as shares.

<a id="e2"></a>
## DATA (l. 128-134)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/conventional_io.py`, `pest_change_factor_greendeal`: The factor on every pesticide application of an EU region under the Green Deal's targets with the pesticide module (DATA(RU, mCact, pestoAgg, "Y") after define_inputs.gms), from the plant protection's regional change: conventional_io.gms sets the change factor from PLAP's total change (the organic target's and the remaining one), organic_io.gms sets the aggregates' percentage change to the organic target's, and define_inputs.gms applies both.

```gams
$iftheni.pes46  %pest_disagg%==on
*    Copied from pol_input\pesticides\pesti_regu50.gms:
     DATA(RU,mCact,pestoAgg,"ChangeFactor") $ region_plap(ru)= DATA(RU,"GROF","PLAP","percentageChange")/100+1;
     DATA(RU,mCact,pestoAgg,"AbsoluteChange") $ DATA(RU,mCact,pestoAgg,"ChangeFactor") =0;
*    Not needed anymore to pass on the planned changes for all pesticides:
     DATA(RU,"GROF","PLAP","percentageChange")=0;
$endif.pes46
```

Departures from CAPRI: none with organic_cut "capri" (the setting supply.pest_organic_cut, the default): as CAPRI's code runs, the organic target's cut enters twice, once in PLAP's total and once as the aggregates' percentage change, which looks unintended in CAPRI (the comment at organic_io.gms l. 67-71 guards PLAP against that double count, not the aggregates; asked of Bonn). "once": factor = 1 + pc_plap, PLAP's total alone, which holds the organic part (conventional_io.gms l. 115-126).

<a id="e3"></a>
## DATA (l. 146-159)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/conventional_io.py`, `p_yildReduction`: %yildReduction% of the pesticide target r: the loss at CAPRI's 50% reference scaled linearly (the jrc121368 rule: 10% at a 50% cut).

```gams
     DATA(RU,pesticideCrops,"Yild","percentageChange") $ ( region_plap(ru)

*    check if the PLAP reduction target is already achieved with the organic yield redcution (yield gap)
*    if already achieved then the conventional agriculture does not need to contribute to achieve the target => no further yield reduction
     $ (abs(p_already_adjusted(ru, "pesticide", "fromOrganic")) lt abs(%plapReduction%)) )

       =

*    yield reduction on conventional area (scaled to regional average)
        (-%yildReduction% * (1 - p_organicAreaTargetCrops(ru,pesticideCrops))
        * p_already_adjusted(ru, "pesticide", "remainingTarget") / %plapReduction%)

*    yield reduction on organic area (scaled to regional average)
        + (DATA(RU,pesticideCrops,"Yild","percentageChange") $ p_already_adjusted(ru, "yield", pesticideCrops));
```

Departures from CAPRI: the loss scaled with the cut (CAPRI's %yildReduction% given, scaled by remainingTarget / %plapReduction%); star 3.0's Green Deal group runs with the yield shock off (the caller's yield_loss).

<a id="e4"></a>
## DATA_Yild (l. 155-156)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/conventional_io.py`, `DATA_Yild`: DATA(RU, pesticideCrops, "Yild") under the pesticide target: the yield less the loss on the crop's conventional share.

```gams
(-%yildReduction% * (1 - p_organicAreaTargetCrops(ru,pesticideCrops))
* p_already_adjusted(ru, "pesticide", "remainingTarget") / %plapReduction%)
```

In CAPRI-MOD's notation: Y' = Y (1 - loss (1 - o_a)). Departures from CAPRI: without the remainingTarget / %plapReduction% factor (the loss scaled with the cut instead, p_yildReduction).

Departures from CAPRI: without the remainingTarget / %plapReduction% factor (the loss scaled with the cut instead, p_yildReduction).
