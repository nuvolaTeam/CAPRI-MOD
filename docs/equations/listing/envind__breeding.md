# envind/breeding.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/breeding.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 9 quoted blocks, 0 of them equations; 7 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [72-75](#e1) | `p_ghgMiti` | `capri_mod.projection.equations.breeding.p_ghgMiti_maxShare_genet` | departure |
| [185-186](#e2) | `p_animReqCopy` | `capri_mod.projection.equations.breeding.p_animReqCopy_ENNE_nonlact` | departure |
| [190-192](#e3) | `p_animReqCopy` | `capri_mod.projection.equations.breeding.p_animReqCopy_NEA_share` | ported |
| [195-196](#e4) | `p_animReqCopy` | `capri_mod.projection.equations.breeding.p_animReqCopy_ENNE_nonlact` | departure |
| [198](#e5) | `p_animReqCopy` | `capri_mod.projection.equations.breeding.p_animReqCopy_ENNE_nonlact` | departure |
| [306-307](#e6) | `p_ghgMiti` | `capri_mod.projection.equations.breeding.p_ghgMiti_othImpact_genet` | departure |
| [335-343](#e7) | `p_ghgMiti` | `capri_mod.projection.equations.breeding.p_ghgMiti_costParLin_genet` | departure |
| [447-458](#e8) | `p_ghgMiti` | `capri_mod.projection.equations.breeding.p_ghgMiti_pmpParsqr_genet` | departure |
| [460-466](#e9) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.pmpParlin_animal_capri` | ported |

<a id="e1"></a>
## p_ghgMiti (l. 72-75)

CAPRI-MOD: `capri_mod/projection/equations/breeding.py`, `p_ghgMiti_maxShare_genet`: p_ghgMiti(RU, MAACT, techGenet, mitiTarget, "maxShare") with fixGenet_eff_to_iniValues on: the breeding option's cap (0.002, lowered to the max calibration run's level where smaller, l. 375-379: maxShare, data read) on the animal's eligible share; off, the eligible share (MaxShare 1, l. 67-70, the caller's).

```gams
p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"maxShare") $ ( sum((r_ragg(RU,rmssup_breed),
                                                             mitiTech_map(rmssup_breed,MAACT,techGenet,mitiTarget)),1)
                                                      $ DATA(RU,MAACT,"LEVL","Y") )
                                                      = 0.002;
```

Departures from CAPRI: as a share of the eligible heads (elig_share x maxShare; the model's share variable is per head).

<a id="e2"></a>
## p_animReqCopy (l. 185-186)

CAPRI-MOD: `capri_mod/projection/equations/breeding.py`, `p_animReqCopy_ENNE_nonlact`: p_animReqCopy(RU, DCOW, A, "ENNE") less the lactation's NEL: NEM + NEP + NEA = NEM (1.1 + NEA / NEM), NEP = 0.10 NEM, NEA = NEM x NEA_share (p_animReqCopy_NEA_share).

```gams
p_animReqCopy(RU,DCOW,A,"NEM")  $ p_technFact(RU,DCOW,"LEVL",A)
  =  ( p_meanLiveWgt(RU,DCOW,A)**0.75 * 0.386) * 365.;
```

In CAPRI-MOD's notation: ENNE - NEL = NEM + 0.10 NEM + NEM x NEA_share. Departures from CAPRI: NEM the fixed 600 kg cow's (the module's docstring).

Departures from CAPRI: NEM the fixed 600 kg cow's (the module's docstring).

<a id="e3"></a>
## p_animReqCopy (l. 190-192)

CAPRI-MOD: `capri_mod/projection/equations/breeding.py`, `p_animReqCopy_NEA_share`: p_animReqCopy(RU, DCOW, A, "NEA") over NEM: the activity's share of the maintenance energy, 0.17 (365 - HD) (1 - Et / 100) / 365, HD and Et the member state's housing days and the stable share of grazing time (MITERRA's p_rcEmissions, the items HD and Et of the dairy cows; 0 where CAPRI has no row).

```gams
p_animReqCopy(RU,DCOW,A,"NEA")  $ p_technFact(RU,DCOW,"LEVL",A)
  =  ( p_meanLiveWgt(RU,DCOW,A)**0.75 * 0.386)* 0.17
   * (365-p_rcEmissions(RU,"DAICOW_L","HD"))*(1-p_rcEmissions(RU,"DAICOW_L","Et")/100);
```

In CAPRI-MOD's notation: NEA / NEM = 0.17 (365 - HD)(1 - Et / 100) / 365, NEM = W^0.75 x 0.386 x 365 (l. 185-186). Departures from CAPRI: none (the share of NEM; the cow's weight in NEM).

Departures from CAPRI: none (the share of NEM; the cow's weight in NEM).

<a id="e4"></a>
## p_animReqCopy (l. 195-196)

CAPRI-MOD: `capri_mod/projection/equations/breeding.py`, `p_animReqCopy_ENNE_nonlact`: p_animReqCopy(RU, DCOW, A, "ENNE") less the lactation's NEL: NEM + NEP + NEA = NEM (1.1 + NEA / NEM), NEP = 0.10 NEM, NEA = NEM x NEA_share (p_animReqCopy_NEA_share).

```gams
p_animReqCopy(RU,DCOW,A,"NEP")  $ p_technFact(RU,DCOW,"LEVL",A)
  =  ( p_meanLiveWgt(RU,DCOW,A)**0.75 * 0.386)* 0.10 * 365.;
```

In CAPRI-MOD's notation: ENNE - NEL = NEM + 0.10 NEM + NEM x NEA_share. Departures from CAPRI: NEM the fixed 600 kg cow's (the module's docstring).

Departures from CAPRI: NEM the fixed 600 kg cow's (the module's docstring).

<a id="e5"></a>
## p_animReqCopy (l. 198)

CAPRI-MOD: `capri_mod/projection/equations/breeding.py`, `p_animReqCopy_ENNE_nonlact`: p_animReqCopy(RU, DCOW, A, "ENNE") less the lactation's NEL: NEM + NEP + NEA = NEM (1.1 + NEA / NEM), NEP = 0.10 NEM, NEA = NEM x NEA_share (p_animReqCopy_NEA_share).

```gams
p_animReqCopy(RU,DCOW,A,"ENNE") $ p_technFact(RU,DCOW,"LEVL",A) = SUM(SUBENE, p_animReqCopy(RU,DCOW,A,SUBENE));
```

In CAPRI-MOD's notation: ENNE - NEL = NEM + 0.10 NEM + NEM x NEA_share. Departures from CAPRI: NEM the fixed 600 kg cow's (the module's docstring).

Departures from CAPRI: NEM the fixed 600 kg cow's (the module's docstring).

<a id="e6"></a>
## p_ghgMiti (l. 306-307)

CAPRI-MOD: `capri_mod/projection/equations/breeding.py`, `p_ghgMiti_othImpact_genet`: p_ghgMiti(RU, MPACT, "genet_eff", "othImpact", item): a breeding option's effect at the scenario's parameter (ENNE = - p_ghgTechFEff, CRPR half of it, MANN through the uptake, l. 306-329; the yield option's the same with p_ghgTechMYld): the effect per unit of the parameter (tools/build/build_genetics_effects.py, data read) times the parameter.

```gams
p_ghgMiti(RU,MPACT,"genet_eff","othImpact","ENNE") $ p_ghgMiti(RU,MPACT,"genet_eff","rumFedEff","maxShare")
  = - p_ghgTechFEff ;
```

Departures from CAPRI: the effects linear in the parameter (CAPRI's ENNE is; CRPR and MANN follow it linearly, l. 319-329); p_mitiEffFac 1 (l. 311-314).

<a id="e7"></a>
## p_ghgMiti (l. 335-343)

CAPRI-MOD: `capri_mod/projection/equations/breeding.py`, `p_ghgMiti_costParLin_genet`: p_ghgMiti(RU, MAACT, "genet_eff", "rumFedEff", "costParLin"): the breeding programme's cost per head, 5% of the feed cost the energy saving spares (cost per unit of the parameter, data read), at least EUR 2 (cost_floor).

```gams
   p_ghgMiti(RU,MAACT,"genet_eff","rumFedEff","costParLin") $ (  SUM(RU_MS(RU,MS),DATA(MS,MAACT,"DAYS","Y"))
                                                              $ p_ghgMiti(RU,MAACT,"genet_eff","rumFedEff","maxShare"))
      = max(2,0.05* SUM(FEED,DATA(RU,MAACT,FEED,"Y")*SUM(RU_MS(RU,MS),DATA(MS,"UVAG",FEED,"Y")
                                                                   / (DATA(MS,MAACT,"DAYS","Y")/365)))*0.001
                  * (-p_ghgMiti(RU,MAACT,"genet_eff","othImpact","ENNE"))
*                   Neutralise the cost increasing effect as this should be techncical progress:
                  / p_mitiEffFac("genet_eff","%SIMY%"))

   ;
```

In CAPRI-MOD's notation: c = max(2, c_u p). Departures from CAPRI: the feed cost per unit of the parameter from the builder (in the model's money).

Departures from CAPRI: the feed cost per unit of the parameter from the builder (in the model's money).

<a id="e8"></a>
## p_ghgMiti (l. 447-458)

CAPRI-MOD: `capri_mod/projection/equations/breeding.py`, `p_ghgMiti_pmpParsqr_genet`: p_ghgMiti(RU, MAACT, techGenet, mitiTarget, "pmpParsqr") before the division by (MaxShare - IniShare): max(floor x c, c (relSubs1 - relSubs0) - (costsaving0 - costsaving1)) (floor 0.2 for breeding, GENET_GAMMA_FLOOR; low_n_feed 0.05, line_nitr 0.1; costsaving_drop the option's marginal value's drop between CAPRI's calibration runs).

```gams
   p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"pmpParsqr")
          $ (p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"costParLin") $ p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"MaxShare"))
*        Adhoc fix to avoid negative pmpParsqr. If it is binding, responsiveness will be different from planned value:
*        This lower bound is chosen higher for breeding than for other options (low_n_feed or feed additives)
*        as convergence problems might be avoided in this way (and the net cost is zero such that the bound may often be active)
    = max[.2*abs(p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"costParLin")),
          p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"costParLin")
        *(p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"relSubs1")-p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"relSubs0"))
        -(p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"costsaving0")-p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"costsaving1"))
        ]
    / (p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"MaxShare")-p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"IniShare"))
   ;
```

Departures from CAPRI: floor x c without abs (c > 0 where the option has a cost); the division by the eligible heads at base (the model's share per head adopting) the caller's.

<a id="e9"></a>
## p_ghgMiti (l. 460-466)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `pmpParlin_animal_capri`: p_ghgMiti(RU, MAACT, tech, target, "pmpParlin"): an animal option's linear calibration term in CAPRI's form, from CAPRI's own marginal value of the share in its ini calibration run (costsaving0, v_Miti.m per head), for the feed supplements, the low-N feed and the breeding options (the same statement in the three files).

```gams
p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"pmpParlin")
       $ (p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"costParLin") $ p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"MaxShare"))

 = ( p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"costsaving0")-p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"costParLin"))
   + p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"relSubs0")*p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"costParLin")
   - p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"pmpParsqr") * p_ghgMiti(RU,MAACT,techGenet,mitiTarget,"IniShare")
;
```

Departures from CAPRI: none (the default supply.animal_option_cal "capri", 2 December 2026; "model" is DEP-30's rule, pmpParlin_fertTech_DEP30 with the model's own marginal value in place of costsaving0).
