# envind/ammo.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/ammo.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 7 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [513-515](#e1) | `FracToepHouse` | `capri_mod.environmental.equations.ammo_ch4.FracToepHouse` | ported |
| [521-527](#e2) | `FracToepStorage` | `capri_mod.environmental.equations.ammo_ch4.FracToepStorage` | ported |
| [603-615](#e3) | `p_Nemidat` | `capri_mod.environmental.equations.ammo_ch4.p_Nemidat_GRAZ` | ported |
| [707-738](#e4) | `p_Nemidat` | `capri_mod.environmental.equations.ammo_ch4.p_Nemidat_Liquid_Solid` | ported |
| [807-814](#e5) | `p_Nemidat` | `capri_mod.environmental.equations.ammo_ch4.p_Nemidat_CH4_LossHous` | ported |
| [869-874](#e6) | `p_Nemidat` | `capri_mod.environmental.equations.ammo_ch4.p_Nemidat_CH4_LossStor` | ported |
| [1144-1145](#e7) | `p_Nemidat` | `capri_mod.environmental.equations.ammo_ch4.p_Nemidat_split_activities` | ported |

<a id="e1"></a>
## FracToepHouse (l. 513-515)

CAPRI-MOD: `capri_mod/environmental/equations/ammo_ch4.py`, `FracToepHouse`: FracToepHouse(country, atModel, ht): the shares of the housing types in percent, low-emission housing at MITERRA's stable adaptation of the year, normal housing the rest (l. 514-515). Returns {(country, atModel, HT): %} with HT upper-case.

```gams
* Stable adaption
 FracToepHouse(country,atModel,'normal')= 100-ControlStrategies(country,atModel,'SA','%ScenYear%');
 FracToepHouse(country,atModel,'lowEm')= ControlStrategies(country,atModel,'SA','%ScenYear%');
```

Departures from CAPRI: none.

<a id="e2"></a>
## FracToepStorage (l. 521-527)

CAPRI-MOD: `capri_mod/environmental/equations/ammo_ch4.py`, `FracToepStorage`: FracToepStorage(country, atModel, stt): the shares of the storage covers in percent, the high and low efficiency covers at MITERRA's control strategies of the year, the uncovered storage the rest (l. 522-527). Returns {(country, atModel, STT): %} with STT upper-case.

```gams
* Covered storage
 FracToepStorage(country,atModel,'highem')= ControlStrategies(country,atModel,'CS_high','%ScenYear%');

 FracToepStorage(country,atModel,'lowem')= ControlStrategies(country,atModel,'CS_low','%ScenYear%');

 FracToepStorage(country,atModel,'normal')= 100 - FracToepStorage(country,atModel,'highem')-
                  FracToepStorage(country,atModel,'lowem');
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_Nemidat (l. 603-615)

CAPRI-MOD: `capri_mod/environmental/equations/ammo_ch4.py`, `p_Nemidat_GRAZ`: p_Nemidat(MS, AACT, "N", "TypeShare", "GRAZ"): the share of the manure dropped at grazing, the part of the year outside the housing days, less the extra time in the stable for milking, of the solid MITERRA type; poultry none (l. 604-613, %storgrazInv% off).

```gams
$else
    p_Nemidat(MS,AACT,"N","TypeShare","GRAZ") = SUM( (ms_to_country(ms,country),atGrazingExtra) $ (pact_to_atModel(AACT,atGrazingExtra) $

*                    only pick solid type (Note: Emmission factor liquid = solid here. And we do not want to add coefficients liquid + solid here.)
                                             (NOT ani_Liq(atGrazingExtra))),
*                                         Grazing season = summer
                                             (1-RCemissions(country,atGrazingExtra,'HD')/365.)
*                                             but less extra time spent in stable for milking
                                              *(1-RCemissions(country,atGrazingExtra,'Et')/100.) );

    p_Nemidat(MS,AACT,"N","TypeShare","GRAZ") $ POULTRY(AACT) = 0.;

$endif
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_Nemidat (l. 707-738)

CAPRI-MOD: `capri_mod/environmental/equations/ammo_ch4.py`, `p_Nemidat_Liquid_Solid`: p_Nemidat(MS, AACT, "N", "TypeShare", "Liquid" | "Solid"): the liquid share of the dairy cows, the other cattle and the pigs, MITERRA's animals in liquid systems over those in liquid and solid systems of the year; the solid share the rest, for every animal activity of MDACT of a member state with a MITERRA country (l. 710-737, %storgrazInv% off).

```gams
$else
*   Shares of manure systems as projected for RAINS

    p_Nemidat(MS,AACT,"N","TypeShare","Liquid") $ atModel_to_PACT('DAICOW_L',AACT)
                                              = SUM(MS_to_country(MS,country)
                                                       $ (   bNumAniRAINS(country,'DAICOW_l','%ScenYear%')
                                                           + bNumAniRAINS(country,'DAICOW_S','%ScenYear%')),
                                                               bNumAniRAINS(country,'DAICOW_l','%ScenYear%')
                                                             /(bNumAniRAINS(country,'DAICOW_l','%ScenYear%')+
                                                               bNumAniRAINS(country,'DAICOW_S','%ScenYear%'))      );



    p_Nemidat(MS,AACT,"N","TypeShare","Liquid") $ atModel_to_PACT('OCOW_L',AACT)
                                              = SUM(MS_to_country(MS,country)
                                                      $ ((  bNumAniRAINS(country,'OCOW_l','%ScenYear%')
                                                          + bNumAniRAINS(country,'OCOW_S','%ScenYear%'))),
                                                               bNumAniRAINS(country,'OCOW_l','%ScenYear%')
                                                             /(bNumAniRAINS(country,'OCOW_l','%ScenYear%')+
                                                               bNumAniRAINS(country,'OCOW_S','%ScenYear%'))      );

    p_Nemidat(MS,AACT,"N","TypeShare","Liquid") $ atModel_to_PACT('PIGS_L',AACT)
                                              = SUM(MS_to_country(MS,country)
                                                              $ (   bNumAniRAINS(country,'PIGS_l','%ScenYear%')
                                                                  + bNumAniRAINS(country,'PIGS_S','%ScenYear%')),
                                                               bNumAniRAINS(country,'PIGS_l','%ScenYear%')
                                                             /(bNumAniRAINS(country,'PIGS_l','%ScenYear%')+
                                                               bNumAniRAINS(country,'PIGS_S','%ScenYear%'))      );
*
    p_Nemidat(MS,MDACT,"N","TypeShare","Solid") $ SUM(MS_to_country(MS,country),1.)
                                                  = 1. - p_Nemidat(MS,MDACT,"N","TypeShare","Liquid");
$endif;
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_Nemidat (l. 807-814)

CAPRI-MOD: `capri_mod/environmental/equations/ammo_ch4.py`, `p_Nemidat_CH4_LossHous`: p_Nemidat(MS, AACT, "CH4", "LossHous", ManuType): the housing measures' effect on the manure's CH4, the measures' CH4 reductions weighted by their shares (l. 809-814; negative where a measure raises the CH4).

```gams
*   Correction factor for methane emissions due to abatement measures during housing (Franz Weiss)

    p_Nemidat(MS,AACT,"CH4","LossHous",ManuType) = SUM((ms_to_country(ms,country),atModel,ht) $ (pact_to_atModel(aact,atModel) $
                                                                                   manuType_to_atModel(manuType,atModel)),
*                                                               percentage abatement with stable adaptation
                                                               ReducEmHouse(country,atModel,"CH4",ht)/100.*
*                                                              Share of particular abatement measures in housing
                                                               FracToepHouse(country,atModel,ht)/100.);
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_Nemidat (l. 869-874)

CAPRI-MOD: `capri_mod/environmental/equations/ammo_ch4.py`, `p_Nemidat_CH4_LossStor`: p_Nemidat(MS, AACT, "CH4", "LossStor", ManuType): the storage covers' effect on the manure's CH4, the covers' CH4 reductions weighted by their shares (l. 870-874).

```gams
*   Correction factor for methane emissions due to abatement measures during storage (Franz Weiss)
    p_Nemidat(MS,AACT,"CH4","LossStor",ManuType) = SUM((ms_to_country(ms,country),atModel,stt) $ (pact_to_atModel(aact,atModel) $
                                                                                   manuType_to_atModel(manuType,atModel)),
                                                                  ReducEmStorage(country,atModel,"CH4",stt)/100.*
*                                                                 Shares of storage cover types
                                                                  FracToepStorage(country,atModel,stt)/100.);
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_Nemidat (l. 1144-1145)

CAPRI-MOD: `capri_mod/environmental/equations/ammo_ch4.py`, `p_Nemidat_split_activities`: p_Nemidat(MS, MACT, ...) of the high and low yield activities: the data activity's (DCOW to DCOL and DCOH, BULF, HEIF; l. 1145).

```gams
* transfers numbers for DCOW, BULF, HEIF to the respective high and low yield activities (needed in gascoeff.gms and gases.gms)
  p_Nemidat(MS,MACT,allmat,NemiFact,ALLTYPE) = sum(DACT_TO_PACT(DACT,MACT),p_Nemidat(MS,DACT,allmat,NemiFact,ALLTYPE));
```

Departures from CAPRI: none.
