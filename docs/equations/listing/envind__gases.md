# envind/gases.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/gases.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 14 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [317-325](#e1) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_NEG` | ported |
| [332-340](#e2) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_GENE` | ported |
| [346-352](#e3) | `p_animReq` | `capri_mod.environmental.equations.gases.p_animReq_GENE` | ported |
| [357-359](#e4) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_CH4ENT_tier2` | ported |
| [364-377](#e5) | `p_emisFeed` | `capri_mod.environmental.equations.gases.p_emisFeed_CH4ENT` | ported |
| [384-386](#e6) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_CH4ENT_tier1` | ported |
| [405-408](#e7) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_VSER` | ported |
| [420-422](#e8) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_CH4MAN_tier2` | ported |
| [431-434](#e9) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_CH4MAN_tier1` | ported |
| [437-443](#e10) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_CH4MAN_NH3_techs` | ported |
| [696-707](#e11) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_N2OLEA_run` | ported |
| [833-835](#e12) | `EMISCALC` | `capri_mod.environmental.equations.gases.EMISCALC_CO2UREA` | ported |
| [837-842](#e13) | `DATA` | `capri_mod.environmental.equations.gases.DATA_GHGS` | ported |
| [845-856](#e14) | `DATA` | `capri_mod.environmental.equations.gases.DATA_CH4ENT_fromFEED` | ported |

<a id="e1"></a>
## EMISCALC (l. 317-325)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_NEG`: EMISCALC(RU | "EU000000", MAACT, A, "NEG", "Y"): the ratio of net energy for growth to digestible energy (IPCC 2000), from the digestibility DE in percent (l. 317-325); 0 without DE.

```gams
  EMISCALC(RU,MAACT,A,"NEG",%1)  $ EMISCALC(RU,MAACT,A,"DE",%1)
               = 1.164 - (0.001 * 5.16  * EMISCALC(RU,MAACT,A,"DE",%1))
                + (1.308 * 0.00001 * (EMISCALC(RU,MAACT,A,"DE",%1)**2)) - (37.4 / EMISCALC(RU,MAACT,A,"DE",%1));
*
*         - for for EU average
*
  EMISCALC("EU000000",MAACT,A,"NEG",%1) $ EMISCALC("EU000000",MAACT,A,"DE",%1)
            = 1.164 - (0.001 * 5.16  * EMISCALC("EU000000",MAACT,A,"DE",%1))
              + (1.308 * 0.00001 * (EMISCALC("EU000000",MAACT,A,"DE",%1)**2)) - (37.4 / EMISCALC("EU000000",MAACT,A,"DE",%1));
```

Departures from CAPRI: none.

<a id="e2"></a>
## EMISCALC (l. 332-340)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_GENE`: EMISCALC(RU | "EU000000", MAACT, A, "GENE", "Y"): the ratio of net energy for maintenance, lactation and the other needs to digestible energy (IPCC 2000), from DE in percent (l. 332-340); 0 without DE.

```gams
  EMISCALC(RU,MAACT,A,"GENE",%1) $ EMISCALC(RU,MAACT,A,"DE",%1)
            = 1.123 - (0.001 * 4.092 * EMISCALC(RU,MAACT,A,"DE",%1))
               + (1.126 * 0.00001 * (EMISCALC(RU,MAACT,A,"DE",%1)**2)) - (25.4 / EMISCALC(RU,MAACT,A,"DE",%1));
*
*         - for for EU average
*
  EMISCALC("EU000000",MAACT,A,"GENE",%1) $ EMISCALC("EU000000",MAACT,A,"DE",%1)
            = 1.123 - (0.001 * 4.092 * EMISCALC("EU000000",MAACT,A,"DE",%1))
               + (1.126 * 0.00001 * (EMISCALC("EU000000",MAACT,A,"DE",%1)**2)) - (25.4 / EMISCALC("EU000000",MAACT,A,"DE",%1));
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_animReq (l. 346-352)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `p_animReq_GENE`: p_animReq(RU, MAACT, A, "GENE"): the gross energy intake, MJ per head and day, where the activity has a methane conversion factor YM (the region's or the EU's) and a share: each net energy part of the requirement functions (p_animReqSubEne) over its conversion ratio (NEG for growth, GENE for the others), over the digestibility (l. 346- 352). The caller applies the condition.

```gams
p_animReq(RU,MAACT,A,"GENE" %addtimedim%) $ ((EMISCALC(RU,MAACT,A,"YM",%1) or EMISCALC("EU000000",MAACT,A,"YM",%1)) and p_technFact(RU,MAACT,"LEVL",A))
       = SUM( SUBENE $ p_animReqSubEne(RU,MAACT,A,SUBENE %addtimedim%),
                      p_animReqSubEne(RU,MAACT,A,SUBENE %addtimedim%)
               / (  (EMISCALC(RU,MAACT,A,"NEG",%1)  + EMISCALC("EU000000",MAACT,A,"NEG",%1) $ (NOT EMISCALC(RU,MAACT,A,"NEG",%1)))   $ SAMEAS(SUBENE,"NEG")
                  + (EMISCALC(RU,MAACT,A,"GENE",%1) + EMISCALC("EU000000",MAACT,A,"GENE",%1) $ (NOT EMISCALC(RU,MAACT,A,"GENE",%1))) $ (NOT SAMEAS(SUBENE,"NEG"))  )
            )
         / ((EMISCALC(RU,MAACT,A,"DE",%1) + EMISCALC("EU000000",MAACT,A,"DE",%1) $ (NOT EMISCALC(RU,MAACT,A,"DE",%1)))/100);
```

Departures from CAPRI: none.

<a id="e4"></a>
## EMISCALC (l. 357-359)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_CH4ENT_tier2`: EMISCALC(RU, MAACT, A, "CH4ENT", "Y"), IPCC's tier 2: kg CH4 per head from enteric fermentation, YM (the region's or the EU's) times the gross energy intake times the production days over 55.65 MJ per kg CH4 (l. 357-359). The caller applies the condition (a YM and a share).

```gams
EMISCALC(RU,MAACT,A,"CH4ENT",%1)  $ ((EMISCALC(RU,MAACT,A,"YM",%1) or EMISCALC("EU000000",MAACT,A,"YM",%1)) and p_technFact(RU,MAACT,"LEVL",A))
                = (EMISCALC(RU,MAACT,A,"YM",%1) + EMISCALC("EU000000",MAACT,A,"YM",%1) $ (NOT EMISCALC(RU,MAACT,A,"YM",%1)))
                      * p_animReq(RU,MAACT,A,"GENE"%addtimedim%) * p_animProdDays(RU,MAACT,A%addtimedim%) / 55.65;
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_emisFeed (l. 364-377)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `p_emisFeed_CH4ENT`: p_emisFeed(RU, MAACT, A, FEED, "CH4ENT"): kg CH4 per kg of a feed fed (%CH4ENTfromFEED% on, capmod/ set_global_variables.gms l. 226, capreg/set_global_variables.gms l. 143), the share YM (the region's or the EU's) of the feed's gross energy, Mcal per kg dry matter (p_emisFeed(RU, MAACT, "T", FEED, "GE"), the bulk's of digestibility.gms l. 257) x 4.1868 MJ per Mcal x the feed's dry-matter content, over 55.65 MJ per kg CH4 (l. 367- 376). The caller applies the condition (a YM and a share).

```gams
$iftheni %CH4ENTfromFEED%==on
$batinclude 'util\title.gms' "'p_emisFeed definition '"

  p_emisFeed(RU,MAACT,A,FEED,"CH4ENT") $ ((EMISCALC(RU,MAACT,A,"YM",%1) or EMISCALC("EU000000",MAACT,A,"YM",%1)) and p_technFact(RU,MAACT,"LEVL",A))
*                        YM: percentage of gross feed energy lost as methane (energy)
                  = (EMISCALC(RU,MAACT,A,"YM",%1) + EMISCALC("EU000000",MAACT,A,"YM",%1) $ (NOT EMISCALC(RU,MAACT,A,"YM",%1)))
*                        dividing by energy content of methane [MJ/kg CH4] => kg CH4 lost per MJ of feed energy
                        / 55.65
*                         Gross energy per kg FEED in MCal   * MJ/MCal
                        * p_emisFeed(RU,MAACT,"T",FEED,"GE") * 4.1868
*                        GE is given per dry matter whereas our FEED quantities are in fresh matter =>
                        * p_DryMatterContent(RU,FEED)
  ;
$endif
```

Departures from CAPRI: none.

<a id="e6"></a>
## EMISCALC (l. 384-386)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_CH4ENT_tier1`: EMISCALC(RU, MAACT, A, "CH4ENT", "Y"), IPCC's tier 1 where tier 2 gave none: the fixed coefficient per head and year CH4EN (the region's or the EU's) over 365 times the production days (l. 384-386).

```gams
EMISCALC(RU,MAACT,A,"CH4ENT",%1) $ ( (NOT EMISCALC(RU,MAACT,A,"CH4ENT",%1)) and p_technFact(RU,MAACT,"LEVL",A))
     = (EMISCALC(RU,MAACT,A,"CH4EN",%1)
      + EMISCALC("EU000000",MAACT,A,"CH4EN",%1) $ (NOT EMISCALC(RU,MAACT,A,"CH4EN",%1)))/365 * p_animProdDays(RU,MAACT,A%addtimedim%);
```

Departures from CAPRI: none.

<a id="e7"></a>
## EMISCALC (l. 405-408)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_VSER`: EMISCALC(RU, MAACT, A, "VSER", "Y"): the volatile solids excreted, kg dry matter per day, from the gross energy intake, the ration's gross energy (18.45 MJ per kg where the region has none), its digestibility and ash (l. 405- 408). The caller applies the condition (a DE, the region's or the EU's, and a share).

```gams
EMISCALC(RU,MAACT,A,"VSER",%1) $ ( (EMISCALC(RU,MAACT,A,"DE",%1) or EMISCALC("EU000000",MAACT,A,"DE",%1)) and p_technFact(RU,MAACT,"LEVL",A))
       =  p_animReq(RU,MAACT,A,"GENE"%addtimedim%) * (1/(EMISCALC(RU,MAACT,A,"GE",%1) * 4.184 + 18.45 $ (NOT EMISCALC(RU,MAACT,A,"GE",%1))))
            * (1 - (EMISCALC(RU,MAACT,A,"DE",%1)  + EMISCALC("EU000000",MAACT,A,"DE",%1)  $ (NOT EMISCALC(RU,MAACT,A,"DE",%1))) / 100 + 0.04)
            * (1 - (EMISCALC(RU,MAACT,A,"ASH",%1) + EMISCALC("EU000000",MAACT,A,"ASH",%1) $ (NOT EMISCALC(RU,MAACT,A,"ASH",%1))) / 100);
```

Departures from CAPRI: none.

<a id="e8"></a>
## EMISCALC (l. 420-422)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_CH4MAN_tier2`: EMISCALC(RU, MAACT, A, "CH4MAN", "Y"), IPCC's tier 2: kg CH4 per head from manure management, the volatile solids times the maximum CH4 capacity B0 (the region's or the EU's, m3 per kg), 0.67 kg per m3, the conversion factor of the management systems MCFMS and the production days (l. 420-422). The caller applies the condition (a share).

```gams
EMISCALC(RU,MAACT,A,"CH4MAN",%1) $ p_technFact(RU,MAACT,"LEVL",A)
    = EMISCALC(RU,MAACT,A,"VSER",%1) * ( EMISCALC(RU,MAACT,A,"B0",%1) + EMISCALC("EU000000",MAACT,A,"B0",%1) $ (NOT EMISCALC(RU,MAACT,A,"B0",%1)))
        * 0.67 * EMISCALC(RU,MAACT,A,"MCFMS",%1) * p_animProdDays(RU,MAACT,A%addtimedim%);
```

Departures from CAPRI: none.

<a id="e9"></a>
## EMISCALC (l. 431-434)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_CH4MAN_tier1`: EMISCALC(RU, MAACT, A, "CH4MAN", "Y"), IPCC's tier 1 where tier 2 gave none: the member state's emission factors of the management systems by climate (its EU group's where it has none) weighted by the region's climate shares (the member state's where the region has none), per year over 365 times the production days (l. 431-434).

```gams
EMISCALC(RU,MAACT,A,"CH4MAN",%1) $ (p_technFact(RU,MAACT,"LEVL",A) and (NOT EMISCALC(RU,MAACT,A,"CH4MAN",%1)))
       = SUM( (MS,CLIMCELS) $ MAP_RR(MS,RU), (p_tier1EmFactManMgt(MS,MAACT,A,CLIMCELS) +
                   sum(EUGR_TO_MS(EUGR,MS),p_tier1EmFactManMgt(EUGR,MAACT,A,CLIMCELS)) $ (NOT p_tier1EmFactManMgt(MS,MAACT,A,CLIMCELS))) *
         (p_shareClimZone(RU,CLIMCELS) + p_shareClimZone(MS,CLIMCELS) $ (NOT sum(CLIMCELS1,p_shareClimZone(RU,CLIMCELS1)))) * 0.01)/365 * p_animProdDays(RU,MAACT,A%addtimedim%);
```

Departures from CAPRI: none.

<a id="e10"></a>
## EMISCALC (l. 437-443)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_CH4MAN_NH3_techs`: EMISCALC(RU, MAACT, A, "CH4MAN", "Y") where %ghgAbatement% is off: the ammonia abatement techniques' effect on the manure's methane, applied as a factor (MITERRA's CH4 losses in housing and storage, by the solid and liquid systems' shares; l. 437-443). With %ghgAbatement% on CAPRI applies it in the supply model instead.

```gams
$iftheni not %ghgAbatement%==on
  EMISCALC(RU,MAACT,A,"CH4MAN",%1) = EMISCALC(RU,MAACT,A,"CH4MAN",%1)
                                   * sum(MAP_RR(MS,RU),(1. - p_Nemidat(MS,MAACT,"CH4","LossHous","Solid") - p_Nemidat(MS,MAACT,"CH4","LossStor","Solid"))
                                   * p_Nemidat(MS,MAACT,"N","TypeShare","Solid")
                                   + (1. - p_Nemidat(MS,MAACT,"CH4","LossHous","Liquid") - p_Nemidat(MS,MAACT,"CH4","LossStor","Liquid"))
                                   * p_Nemidat(MS,MAACT,"N","TypeShare","Liquid"));
$endif;
```

Departures from CAPRI: none.

<a id="e11"></a>
## EMISCALC (l. 696-707)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_N2OLEA_run`: EMISCALC(RU, MCACT, A, "N2OLEA")'s runoff terms summed over the crops, t N: {"min_run": the mineral N x RunTot_NETF, "man_run": sum_a N_a x RunSurf_a} (p_share_NMAN sums to 1 over the crops); manure_terms [(N_a, RunSurf_a, GasRunTot_a)] (n_leaching.crop_n's). The housing runoff (RunHous) is the animals' (EMISCALC(MAACT, N2OLEA), gases.gms l. 751-752; the accounts' manure N2O), so the crops take the surface runoff; the supply model's NO3RUN_ takes the whole runoff (supply/equations/supply_model/air_water.py).

```gams
  EMISCALC(RU,MCACT,A,"N2OLEA",%1) $ (p_technFact(RU,MCACT,"LEVL",A) $ DATA(RU,MCACT,"LEVL",%1))  =
*
*             Most components are allocated to crops:

           (
*             Runoff from mineral fertilizer application
                             DATA(RU,MCACT,"NMIN",%1) * (v_emiLoss.l(RU,"NETF","N","RunTot") + p_emiLoss(RU,"NETF","N","RunTot") $ (not v_emiLoss.l(RU,"NETF","N","RunTot")))

*             Surface Runoff from manure application and grazing
                          + SUM( MAACT $ DATA(RU,MAACT,"LEVL",%1), DATA(RU,MAACT,"LEVL",%1) * DATA(RU,MAACT,"MANN",%1)
                          * (v_emiLoss.l(RU,MAACT,"N","RunSurf") + p_emiLoss(RU,MAACT,"N","RunSurf") $ (not v_emiLoss.l(RU,MAACT,"N","RunSurf"))))
                          * p_share_NMAN(RU,MCACT,%1)
```

In CAPRI-MOD's notation: (M the mineral N, N_a the animal's manure N)

Departures from CAPRI: none (summed over the crops before the product with EF5 x 44/28, GWPN2OLEA_).

<a id="e12"></a>
## EMISCALC (l. 833-835)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `EMISCALC_CO2UREA`: EMISCALC(RU, MCACT, A, "CO2UREA"): the CO2 from urea with the urea substitution, the base value CO2UREA (NMIN x the urea share x 44/28, supply/equations/supply_model/gwp.py GWPCO2UREA_) times max(FracUseFert - v, 0) / FracUseFert, FracUseFert the member state's urea share of mineral N (LitRev's p_fracUseFert, K93), v the share the option UreaSubst switches (v_Miti.l(RU, cropMiti, UreaSubst, NH3SYN)).

```gams
   EMISCALC(RU,MCACT,A,"CO2UREA",%1) = DATA(RU,MCACT,"NMIN",%1)  * Max(sum(map_rr(MS,RU),FracUseFert(MS,"ureum"))
$ifi %ghgTechAmmEndog%==1      - v_Miti.L(RU,"cropMiti","UreaSubst","NH3SYN")
   ,0) * 44/28;
```

In CAPRI-MOD's notation: CO2UREA' = CO2UREA x max(f - v, 0) / f = NMIN x max(f - v, 0) x 44/28. Departures from CAPRI: none (CAPRI's statement written as a factor on the base value, the same product).

Departures from CAPRI: none (CAPRI's statement written as a factor on the base value, the same product).

<a id="e13"></a>
## DATA (l. 837-842)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `DATA_GHGS`: DATA(RU, MPACT, GHGS, "Y") of an activity with a level and no value yet: its emission per unit, the technologies' EMISCALC weighted by their shares (l. 841-842).

```gams
*----------------------------------------
*   Write emissions to DATA for further processing/aggregation
*----------------------------------------

DATA(RU,MPACT,GHGS,%1) $ ((NOT DATA(RU,MPACT,GHGS,%1)) AND DATA(RU,MPACT,"LEVL",%1))
    = SUM(A $ p_technFact(RU,MPACT,"LEVL",A), EMISCALC(RU,MPACT,A,GHGS,%1) * p_technFact(RU,MPACT,"LEVL",A));
```

Departures from CAPRI: none.

<a id="e14"></a>
## DATA (l. 845-856)

CAPRI-MOD: `capri_mod/environmental/equations/gases.py`, `DATA_CH4ENT_fromFEED`: DATA(RU, MAACT, "CH4ENT", "Y") of a cattle activity with a level and a p_emisFeed (%CH4ENTfromFEED% on): its ration's methane, sum over the feeds of DATA(RU, MAACT, FEED, "Y") x p_emisFeed, the technologies weighted by their shares (l. 853-855); the tier 2 value is kept as CH4ENTstd (l. 850).

```gams
* --- CH4ENT - updated calculation   !!!problematic for calculation of values based on capmod results (there is no DRMA value=> CH4ENT ends up being 0)

$iftheni %CH4ENTfromFEED%==on
*
*              store standard result from above for comparisons
  DATA(RU,MAACT,"CH4ENTstd",%1) = DATA(RU,MAACT,"CH4ENT",%1) ;
*
*              revised calculation used information on feed intake   (ADDITIONAL CONDITIONALItY for p_emisFeed to allow for smooth calculation in 2013,2014 => QUICK FIX!)
  DATA(RU,MAACT,"CH4ENT",%1) $ (DATA(RU,MAACT,"LEVL",%1) $ CATACT(MAACT) $ SUM((FEED,A),  p_emisFeed(RU,MAACT,A,FEED,"CH4ENT")))
    = SUM(A $ p_technFact(RU,MAACT,"LEVL",A),p_technFact(RU,MAACT,"LEVL",A)
                *  SUM(FEED,DATA(RU,MAACT,FEED,%1) * p_emisFeed(RU,MAACT,A,FEED,"CH4ENT")) );
$endif
```

Departures from CAPRI: none.
