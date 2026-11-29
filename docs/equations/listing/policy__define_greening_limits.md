# policy/define_greening_limits.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/define_greening_limits.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [101-105](#e1) | `if` | `capri_mod.supply.equations.define_greening_limits.DATA_landTypesSlak_LEVL` | ported |
| [139-140](#e2) | `p_DPGreeningLimits` | `capri_mod.supply.equations.define_greening_limits.p_DPGreeningLimits_permGras` | ported |

<a id="e1"></a>
## if (l. 101-105)

CAPRI-MOD: `capri_mod/supply/equations/define_greening_limits.py`, `DATA_landTypesSlak_LEVL`: DATA(RU, landTypesSlak, "LEVL", "BAS" | "Y") with the ecological set-aside active: a land type's level, the sum of the levels of its activities (ARAB: CAPRI's arbAct among the model's activities, supply/def_supply_model_par.gms l. 106). LEVL {activity: 1000 ha}; landTypes_to_pact: the land type's activities. Without the ecological set-aside CAPRI leaves DATA(RU, ARAB, LEVL, Y) unset (sim_ini_21730 holds no ARAB record).

```gams
if(activeGreeningMeasures("ecoSetAside"),

   DATA(RU,landTypesSlak,"LEVL","BAS") = sum(landTypes_to_pact(landTypesSlak,mPact), DATA(RU,mpact,"LEVL","BAS"));
   DATA(RU,landTypesSlak,"LEVL","Y")   = sum(landTypes_to_pact(landTypesSlak,mPact), DATA(RU,mpact,"LEVL","Y"));
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_DPGreeningLimits (l. 139-140)

CAPRI-MOD: `capri_mod/supply/equations/define_greening_limits.py`, `p_DPGreeningLimits_permGras`: p_DPGreeningLimits(RU, "permGras"): the permanent grassland limit, the base levels of GRAI and GRAE (the caller's sequence over the grassland columns).

```gams
p_DPGreeningLimits(RU,"permGras") $ activeGreeningMeasures("permGras")
  = (DATA(RU,"GRAi","LEVL","Y") + DATA(RU,"GRAE","LEVL","Y"));
```

Departures from CAPRI: none (the rule counts the idled histosol grassland too, GRSACT, the caller's row).
