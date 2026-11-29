# pol_input/greendeal/surptot.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/pol_input/greendeal/surptot.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 1 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [36-56](#e1) | `data` | `capri_mod.supply.equations.greendeal.surptot.data_SURTOT_MAXS` | departure |
| [1867-1871](#e2) | `SURTOT_REST_` | `capri_mod.supply.equations.supply_model.n_surplus.SURTOT_REST_` | ported |

<a id="e1"></a>
## data (l. 36-56)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/surptot.py`, `data_SURTOT_MAXS`: data(srnuts2, "SURTOT", "MAXS", "Y"): the maximum N surplus per ha of an EU NUTS 2 region, its baseline surplus per ha x (1 - the reduction), every region alike (the relaxations apply from 2090 only).

```gams
  data(srnuts2,"SURTOT","MAXS","Y") $ (  SUM(R_RAGG(rall1,"EU27yr19"), R_RAGG(srnuts2,rall1))
                                        $ (p_baselineDataout(srnuts2,"perHa","SURTOT","NITF","%simy%") gt 0))

   = max(0,
*          Some selective relaxations for regions, that gave infes or zero manure price results:
*          Note: These relaxations were not needed anymore in inth July 2024 Catalyse scenarios, hence deactivated...
         p_baselineDataout(srnuts2,"perHa","SURTOT","NITF","%simy%")*.6 $ ( (sameas(srnuts2,"sk030000") or sameas(srnuts2,"sk040000"))
*                                                                           ... by requiring "gt 2090":
                                                                          $ (calyea("%simy%") gt 2090)),
         p_baselineDataout(srnuts2,"perHa","SURTOT","NITF","%simy%")*.6 $ ( (  sameas(srnuts2,"EL140000") or sameas(srnuts2,"ES120000")
                                                                            or sameas(srnuts2,"ES130000")
                                                                            or sameas(srnuts2,"EL250000") or sameas(srnuts2,"EL130000")
                                                                            )
                                                                          $ (calyea("%simy%") ge 2090)),
         p_baselineDataout(srnuts2,"perHa","SURTOT","NITF","%simy%")*.7 $ ( (  sameas(srnuts2,"EL240000") or sameas(srnuts2,"EL430000")
                                                                            )
                                                                          $ (calyea("%simy%") ge 2090)),
         p_baselineDataout(srnuts2,"perHa","SURTOT","NITF","%simy%")*.8 $ ( (sameas(srnuts2,"EL420000") or sameas(srnuts2,"EL410000"))
                                                                          $ (calyea("%simy%") ge 2090)),
         p_baselineDataout(srnuts2,"perHa","SURTOT","NITF","%simy%")*(1-%homogeneous_target%/100)
        ) * 0.001;
```

In CAPRI-MOD's notation: MAXS = s0 (1 - r). Departures from CAPRI: kg per ha (CAPRI's x 0.001, t); the baseline the model's own surplus per ha; the 2090 relaxations not applied (the simulation year 2030).

Departures from CAPRI: kg per ha (CAPRI's x 0.001, t); the baseline the model's own surplus per ha; the 2090 relaxations not applied (the simulation year 2030).

<a id="e2"></a>
## SURTOT_REST_ (l. 1867-1871)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `SURTOT_REST_`: SURTOT_REST_ with e_SURTOTHa (l. 1867-1871, 1463-1475) as the NLP's scaled row, <= b / rs: the surplus terms without the mineral N (scaled, from the regional QP's row), + the purchases / rs, + the catch crops' BioFix (scaled; 0 without catch crops).

```gams
SURTOT_REST_(RUNR) $ (p_envConst(RUNR,"all","all","SURTOT") or %data%(runr,"SURTOT","MAXS","Y"))..

v_nutSurTot(RUNR,"NITF") =L= ( p_envConst(RUNR,"all","all","SURTOT")
                             + %data%(runr,"SURTOT","MAXS","Y") $ (not p_envConst(RUNR,"all","all","SURTOT"))) *1000;
```

Departures from CAPRI: none in the restriction; e_SURTOTHa's per-ha terms are written in t over the land (supply.land).
