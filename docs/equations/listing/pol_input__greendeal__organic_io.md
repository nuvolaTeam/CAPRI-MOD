# pol_input/greendeal/organic_io.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/pol_input/greendeal/organic_io.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [74-75](#e1) | `DATA` | `capri_mod.supply.equations.greendeal.organic_io.DATA_GROF_PLAP_percentageChange` | departure |
| [74-76](#e2) | `DATA` | `capri_mod.supply.equations.greendeal.conventional_io.pest_change_factor_greendeal` | ported |
| [111-115](#e3) | `DATA` | `capri_mod.supply.equations.greendeal.organic_io.DATA_INPO_BAS_topup` | departure |

<a id="e1"></a>
## DATA (l. 74-75)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/organic_io.py`, `DATA_GROF_PLAP_percentageChange`: DATA(RU, "GROF", "PLAP", "percentageChange") of the organic target: plant protection falls by the region's UAA target (a share; 0 without one).

```gams
DATA(RU,"GROF","PLAP","percentageChange") $ (region_plap(ru) $ p_organicAreaTarget(ru))
   =  -%plapReduction% * p_organicAreaTarget(ru);
```

In CAPRI-MOD's notation: pc = - o_R. Departures from CAPRI: as a share (CAPRI's % with %plapReduction% 100).

Departures from CAPRI: as a share (CAPRI's % with %plapReduction% 100).

<a id="e2"></a>
## DATA (l. 74-76)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/conventional_io.py`, `pest_change_factor_greendeal`: The factor on every pesticide application of an EU region under the Green Deal's targets with the pesticide module (DATA(RU, mCact, pestoAgg, "Y") after define_inputs.gms), from the plant protection's regional change: conventional_io.gms sets the change factor from PLAP's total change (the organic target's and the remaining one), organic_io.gms sets the aggregates' percentage change to the organic target's, and define_inputs.gms applies both.

```gams
   DATA(RU,"GROF","PLAP","percentageChange") $ (region_plap(ru) $ p_organicAreaTarget(ru))
      =  -%plapReduction% * p_organicAreaTarget(ru);
$ifi %pest_disagg%==on   DATA(RU,mCact,pestoAgg,"percentageChange") = DATA(RU,"GROF","PLAP","percentageChange") ;
```

Departures from CAPRI: none with organic_cut "capri" (the setting supply.pest_organic_cut, the default): as CAPRI's code runs, the organic target's cut enters twice, once in PLAP's total and once as the aggregates' percentage change, which looks unintended in CAPRI (the comment at organic_io.gms l. 67-71 guards PLAP against that double count, not the aggregates; asked of Bonn). "once": factor = 1 + pc_plap, PLAP's total alone, which holds the organic part (conventional_io.gms l. 115-126).

<a id="e3"></a>
## DATA (l. 111-115)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/organic_io.py`, `DATA_INPO_BAS_topup`: The top-up of DATA(RU, organicCrops, "INPO", "BAS"): twice the crop's organic target x its fuel cost (EFUL; the setting organic_topup_at_fuel_cost, else EFUL's INPO valuation), per ha.

```gams
DATA(RU,organicCrops,"INPO","BAS") $ region_plap(ru)
   =  DATA(RU,organicCrops,"INPO","BAS")
      +  (DATA(RU,organicCrops,"EFUL","BAS") * (%plapReduction% * p_organicAreaTargetCrops(ru,organicCrops) *2/100)) $ (DATA(RU,organicCrops,"EFUL","BAS"))
      +  (DATA(RU,organicCrops,"SERI","BAS") * (%plapReduction% * p_organicAreaTargetCrops(ru,organicCrops) *2/100)) $ (DATA(RU,organicCrops,"SERI","BAS"))
      ;
```

In CAPRI-MOD's notation: dINPO = 2 o_a EFUL. Departures from CAPRI: the SERI term (services) not added; the top-up valued at the fuel cost (CAPRI-ERROR-FIX organic_topup_at_fuel_cost; CAPRI adds the quantity to INPO, valued at INPO's price).

Departures from CAPRI: the SERI term (services) not added; the top-up valued at the fuel cost (CAPRI-ERROR-FIX organic_topup_at_fuel_cost; CAPRI adds the quantity to INPO, valued at INPO's price).
