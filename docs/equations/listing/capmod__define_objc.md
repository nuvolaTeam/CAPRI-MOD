# capmod/define_objc.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/define_objc.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [39-44](#e1) | `p_linObjeCont` | `capri_mod.supply.equations.define_objc.p_linObjeCont` | ported |
| [42-44](#e2) | `p_linObjeCont` | `capri_mod.supply.equations.define_objc.p_linObjeCont_PLAP` | departure |

<a id="e1"></a>
## p_linObjeCont (l. 39-44)

CAPRI-MOD: `capri_mod/supply/equations/define_objc.py`, `p_linObjeCont`: p_linObjeCont(regions, pacts, A): the activity's variable cost in the objective's linear part, its inputs of IobjCont (the directly yield-dependent inputs IY, sets.gms l. 5059-5066: no fertilisers, feeds or young animals, which the supply model handles through its rows) at the member state's UVAP of the year, negative (1000 EUR per unit of the activity; CAPRI's DATA per unit, UVAP per t or 1000 units).

```gams
option kill=p_dataCopy;
p_dataCopy(%regions%,"UVAP",IobjCont,"Y")  = sum(RU_MS(%regions%,MS),DATA(MS,"UVAP",IobjCont,"Y"));

p_linObjeCont(%regions%,%pacts%,A) $ p_technFact(%regions%,%pacts%,"LEVL",A)
      = (-0.001)*SUM(PACT_TO_I(%pacts%,IobjCont), DATA(%regions%,%pacts%,IobjCont,"Y") * (p_technFact(%regions%,%pacts%,IobjCont,A)+1.)
                             * p_dataCopy(%regions%,"UVAP",IobjCont,"Y"));
```

In CAPRI-MOD's notation: c_A = -0.001 sum_I x_I (1 + t_I,A) UVAP_I. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e2"></a>
## p_linObjeCont (l. 42-44)

CAPRI-MOD: `capri_mod/supply/equations/define_objc.py`, `p_linObjeCont_PLAP`: The plant protection part of p_linObjeCont(regions, pacts, A) at the crop's mean technology, in the model's money: the crop's PLAP coefficient at the member state's UVAP (PLAP_UVAP, EUR per ha in CAPRI's 2030 money) changed by the Green Deal's regional percentage, (1 + pc) [TF_I] / TF_I ([TF_I] with greendeal_inputs_keep_tech_change), over the money deflator; 1 without a change.

```gams
p_linObjeCont(%regions%,%pacts%,A) $ p_technFact(%regions%,%pacts%,"LEVL",A)
      = (-0.001)*SUM(PACT_TO_I(%pacts%,IobjCont), DATA(%regions%,%pacts%,IobjCont,"Y") * (p_technFact(%regions%,%pacts%,IobjCont,A)+1.)
                             * p_dataCopy(%regions%,"UVAP",IobjCont,"Y"));
```

In CAPRI-MOD's notation: P_s = q UVAP (1 + pc) [TF_I] / TF_I / deflator. Departures from CAPRI: PLAP only, at the mean technology (the factors' T1 - T2 part the caller's), a cost per ha (CAPRI's -0.001 x, a revenue in 1000 EUR).

Departures from CAPRI: PLAP only, at the mean technology (the factors' T1 - T2 part the caller's), a cost per ha (CAPRI's -0.001 x, a revenue in 1000 EUR).
