# envind/ghgMiti.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/ghgMiti.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 11 quoted blocks, 0 of them equations; 6 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [110-111](#e1) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.p_ghgMiti_QEmitt_NITR_INH` | ported |
| [117-121](#e2) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.p_ghgMiti_maxShare_N2OMAN` | departure |
| [531-543](#e3) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.othImpact_NMAN_restMitFert` | ported |
| [552-555](#e4) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.p_ghgMiti_othImpact_mitisyn` | departure |
| [870-877](#e5) | `p_manureShadVal` | `capri_mod.supply.equations.ghgmiti.p_manureShadVal` | ported |
| [885-898](#e6) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.p_ghgMiti_relSubs` | departure |
| [933-942](#e7) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.p_ghgMiti_othImpact_EmiCalmin` | departure |
| [1011-1027](#e8) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.p_ghgMiti_pmpParsqr` | departure |
| [1029-1045](#e9) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.p_ghgMiti_pmpParsqr_saving` | departure |
| [1047-1071](#e10) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.pmpParlin_fertTechNoSD` | ported |
| [1073-1086](#e11) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.pmpParlin_fertTechSD` | ported |

<a id="e1"></a>
## p_ghgMiti (l. 110-111)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `p_ghgMiti_QEmitt_NITR_INH`: p_ghgMiti(RALL, "cropMiti", "Nitr_Inh", "N2OSYN", "qemitt"): the nitrification inhibitor's emission factor, 0.9 x that of no option (factor: NITR_INH_EMISSION_FACTOR); the inhibitor on manure (N2OMAN) the same (l. 115).

```gams
p_ghgMiti(RALL,"cropMiti","Nitr_Inh","N2OSYN","qemitt") $ p_ghgMiti(RALL,"cropMiti","Nitr_Inh","N2OSYN","qemitt")
 = p_ghgMiti(RALL,"cropMiti","noc","N2OSYN","qemitt") * 0.9;
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_ghgMiti (l. 117-121)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `p_ghgMiti_maxShare_N2OMAN`: p_ghgMiti(RALL, "cropMiti", "Nitr_Inh", "N2OMAN", "maxShare"): the inhibitor on manure's maximum share, 1 less the share of the manure N dropped on pasture (grazed and total: the animals' base manure N, grazed and all; 0 without manure).

```gams
p_ghgMiti(RALL,"cropMiti","Nitr_Inh","N2OMAN","maxShare")
       $ sum((MAACT,R_RAGG(Rall,NUTS0)),data(RALL,MAACT,"LEVL","BAS") * data(RALL,MAACT,"MANN","BAS"))
     = 1
     - sum((MAACT,R_RAGG(Rall,NUTS0)),p_Nemidat(NUTS0,MAACT,"N","TypeShare","GRAZ") * data(RALL,MAACT,"LEVL","BAS") * data(RALL,MAACT,"MANN","BAS"))
     / sum((MAACT,R_RAGG(Rall,NUTS0)),data(RALL,MAACT,"LEVL","BAS") * data(RALL,MAACT,"MANN","BAS"));
```

Departures from CAPRI: the grazing shares the ammonia data's (the caller's sums).

<a id="e3"></a>
## p_ghgMiti (l. 531-543)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `othImpact_NMAN_restMitFert`: p_ghgMiti(ru, cropMiti, Nitr_Inh, othImpact, NMAN) after the over-fertilisation restriction (restMitFert on, as in CAPRI's Green Deal runs): the inhibitor on manure cannot bring the manure N's contribution above the crops' need.

```gams
p_ghgMiti(ru,"cropMiti","Nitr_Inh","othImpact","NMAN")
$ ((v_cropNutNeedMultFact.l(ru,"NITF","T") + p_OverFertMarkUp) <= v_nutAvailFactExcr.l(ru,"mann")) = 0;

p_ghgMiti(ru,"cropMiti","Nitr_Inh","othImpact","NMAN")
$ ( v_nutAvailFactExcr.l(ru,"mann")
  $ (  (v_cropNutNeedMultFact.l(ru,"NITF","T") + p_OverFertMarkUp) > v_nutAvailFactExcr.l(ru,"mann"))
  $ (  (v_cropNutNeedMultFact.l(ru,"NITF","T") + p_OverFertMarkUp)
```

Departures from CAPRI: none. (Until 21 November 2026 the model took a as its marginal manure substitution, (availability + slope x manure per ha) / mineral efficiency, instead of CAPRI's v_nutAvailFactExcr.)

<a id="e4"></a>
## p_ghgMiti (l. 552-555)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `p_ghgMiti_othImpact_mitisyn`: The emission factor's multiplier on mineral N from an option's side effect on an emission (p_ghgMiti(rs, "cropMiti", allTechFert, "othImpact", mitisyn) = -[(1 - lit)(1 + NMIN) - 1]) at the option's share of the mineral N (share, w): 1 - w + w (1 - lit)(1 + NMIN).

```gams
p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact",mitisyn)
    $ (p_ghgMiti(rs,"CropMiti","NOC","N2OSYN","QEmitt") and p_ghgMiti(rs,"CropMiti",allTechFert,"N2OSYN","QEmitt")
       and p_litRevFertTechs(rs,allTechFert,"mineral","mineral",mitisyn))
    =    [(1-p_litRevFertTechs(rs,allTechFert,"mineral","mineral",mitisyn)) * (p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","NMIN")+1) -1] *(-1);
```

In CAPRI-MOD's notation: F = 1 - w + w (1 - lit)(1 + NMIN) = 1 - w othImpact. Departures from CAPRI: the multiplier of the accounts (capri_mod/environmental/nitrogen.py fert_side_factors), not the side effect itself; the manure's side effects (l. 557-565) the regional NLP's (abatement.py).

Departures from CAPRI: the multiplier of the accounts (capri_mod/environmental/nitrogen.py fert_side_factors), not the side effect itself; the manure's side effects (l. 557-565) the regional NLP's (abatement.py).

<a id="e5"></a>
## p_manureShadVal (l. 870-877)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `p_manureShadVal`: p_manureShadVal(rs): the value of a t of excreted manure N, the member state's unit value of mineral N in the simulation year x the region's availability of excreted manure N; the price of the N the inhibitor on manure saves in CAPRI's calibration of its cost function (pmpParsqr, pmpParlin, l. 1029-1071).

```gams
$iftheni %ghgTechCali% == ini
  p_manureShadVal(rs) = sum(map_rr(nuts0,rs),data(NUTS0,"UVAG","NITF","Y") * v_nutAvailFactExcr.l(rs,"mann"));
$else
  p_manureShadVal(rs) = sum(map_rr(nuts0,rs),data(NUTS0,"UVAG","NITF","Y") * v_nutAvailFactExcr.l(rs,"mann"));
$endif
```

In CAPRI-MOD's notation: psv = p_m a, p_m the member state's UVAG of NITF (npk_region_2030.csv uvag_eur_t, the model's money), a as in othImpact_NMAN_restMitFert. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e6"></a>
## p_ghgMiti (l. 885-898)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `p_ghgMiti_relSubs`: (p_ghgMiti(rs, pact, fertTechNoSD, targFert, "relSubs1"), ..."relSubs0"): the subsidies (relative to costParLin) the late and the early adopters need: 1.2 and 0.2 (MITI_RELSUBS1, MITI_RELSUBS0), 0.8 and 0 where the option is partly adopted already (maxShare below 1; not the nitrification inhibitor: MITI_RELSUBS1_ADOPTED).

```gams
  p_ghgMiti(rs,pact,fertTechNoSD,targFert,"relSubs1")
          $ (  (p_ghgMiti(rs,pact,fertTechNoSD,targFert,"costParLin") gt 0) and mitiTech_map(rs,pact,fertTechNoSD,targFert))
          = (1.2 * %sensFac%)
            ;

*     -- if the overfertilisation factor is already at a sufficiently low level so that the maxshare is below 1, we
*        assume only 80% of cost for full adoption (case 1) because the technology is already adopted
  p_ghgMiti(rs,pact,fertTechNoSD,targFert,"relSubs1")
          $ (  (p_ghgMiti(rs,pact,fertTechNoSD,targFert,"costParLin") gt 0) and mitiTech_map(rs,pact,fertTechNoSD,targFert)
             and (p_ghgMiti(rs,pact,fertTechNoSD,targFert,"maxShare") < 1)
             and (not sameas(fertTechNoSD,"nitr_inh"))
             and ((p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMIN") and sameas(targFert,"n2osyn"))
             or  (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMAN") and sameas(targFert,"n2oman"))))
          = (0.8  * %sensFac%);
```

Departures from CAPRI: %sensFac% 1.

<a id="e7"></a>
## p_ghgMiti (l. 933-942)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `p_ghgMiti_othImpact_EmiCalmin`: p_ghgMiti(rs, "cropMiti", allTechFert, "othImpact", "EmiCalmin"): a fertiliser option's effect on the mineral N losses, the base losses of NETF (NH3, NOx, N2O gastot, runoff: p_emiloss) x the option's side effects (NH3SYN, NOXSYN, N2OSYN, NO3SRUN: othImpact, None as 0), raised to p_fertEffCor with its sign; 0 where it is 0.

```gams
p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","EmiCalmin") $ mitiTech_map(rs,"cropMiti",allTechFert,"N2OSYN")
       = p_emiloss(rs,"netf","nh3","gastot") * p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","NH3SYN")
       + p_emiloss(rs,"netf","nox","gastot") * p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","NOXSYN")
       + p_emiloss(rs,"netf","n2o","gastot") * p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","N2OSYN")
       + p_emiloss(rs,"netf","n","runtot") * p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","NO3SRUN");

p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","EmiCalmin") $ (p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","EmiCalmin")>0)
       = p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","EmiCalmin")**p_fertEffCor;
p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","EmiCalmin") $ (p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","EmiCalmin")<0)
       = abs(p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","EmiCalmin"))**p_fertEffCor * (-1);
```

Departures from CAPRI: the losses the N loss cascade's (capri_mod/supply/n_cascade.py, its region's).

<a id="e8"></a>
## p_ghgMiti (l. 1011-1027)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `p_ghgMiti_pmpParsqr`: p_ghgMiti(rs, pact, fertTechNoSD, "N2OSYN", "pmpParsqr"), its cost part: costParLin (relSubs1 - relSubs0) / (MaxShare - IniShare); the inhibitor on manure (N2OMAN, l. 1029-1045) the same. The fertiliser saving's part is p_ghgMiti_pmpParsqr_saving, added by the caller (supply.fert_slope_with_saving).

```gams
p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","pmpParsqr")
        $ (p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","costParLin") and mitiTech_map(rs,pact,fertTechNoSD,"N2OSYN")
          and (p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Maxshare") - p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Inishare"))
          and [(1 + (p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","EmiCalmin"))
               * p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Inishare"))**(-2)]
          and [(1 + (p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","EmiCalmin"))
               * p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Maxshare"))**(-2)])
  =    [ (p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","EmiCalmin"))
          * sum(map_rr(ms,rs),data(ms,"UVAG","NITF","Y"))
       * ((1 + (p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","EmiCalmin"))
          * p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Maxshare"))**(-2)
       -  (1 + (p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","EmiCalmin"))
          * p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Inishare"))**(-2))
       +  p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","costParLin")
       * (p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","relSubs1")-p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","relSubs0"))]
       / (p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Maxshare") - p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Inishare"))
;
```

In CAPRI-MOD's notation: g = [s + k (r1 - r0)] / (m1 - m0) with s the saving term. Departures from CAPRI: the two terms each divided by (m1 - m0) (the same value up to rounding).

Departures from CAPRI: the two terms each divided by (m1 - m0) (the same value up to rounding).

<a id="e9"></a>
## p_ghgMiti (l. 1029-1045)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `p_ghgMiti_pmpParsqr_saving`: The fertiliser saving's part of p_ghgMiti(..., "pmpParsqr"): nmE x value x ((1 + nmE m1)^-2 - (1 + nmE m0)^-2) / (m1 - m0), the N saved valued at its price (mineral N: the member state's unit value of NITF; manure N: p_manureShadVal), nmE = NMIN + EmiCalmin (NMAN for manure, EmiCalman commented out in CAPRI); 0 where it is not defined (m1 <= m0, or 1 + nmE m <= 0, CAPRI's conditions).

```gams
p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","pmpParsqr")
        $ (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","costParLin") and mitiTech_map(rs,"cropMiti",fertTechNoSD,"N2OMAN")
          and (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Maxshare") - p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Inishare"))
          and [(1 + (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMAN") + p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","EmiCalman"))
           * p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Inishare"))**(-2)]
          and [(1 + (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMAN") + p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","EmiCalman"))
           * p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Maxshare"))**(-2)])
  =    [ (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMAN") + p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","EmiCalman"))
          * p_manureShadVal(rs)
       * ((1 + (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMAN") + p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","EmiCalman"))
           * p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Maxshare"))**(-2)
       -  (1 + (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMAN") + p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","EmiCalman"))
           * p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Inishare"))**(-2))
       +  p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","costParLin")
       * (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","relSubs1")-p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","relSubs0"))]
       / (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Maxshare") - p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Inishare"))
;
```

Departures from CAPRI: divided by (m1 - m0) on its own (p_ghgMiti_pmpParsqr's departure).

<a id="e10"></a>
## p_ghgMiti (l. 1047-1071)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `pmpParlin_fertTechNoSD`: CAPRI's linear calibration term beta (pmpParlin) of a fertiliser option without farm-size curves, the mineral N options (N2OSYN) and, with NMAN and p_manureShadVal, the inhibitor on manure (N2OMAN): the 'alternative approach' CAPRI's runs use, so that the option's first-order condition at its initial share is CAPRI's relSubs0 x costParLin with the N it saves valued at the notional price p_fert (supply.fert_option_cal "capri"; DEP-30's form values it at the regional model's own marginal value of N, pmpParlin_fertTech_DEP30).

```gams
*    -- beta = [costParLin*(relsubs0-1)-gamm*m0+p_fert*nmin_impact*(1+nmin_impact*m0)**(-2)]
  p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","pmpParlin")
          $ (p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","costParLin") and mitiTech_map(rs,pact,fertTechNoSD,"N2OSYN")
            and (1 + (p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","EmiCalmin"))
            * p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Inishare"))**(-2))
    = p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","costParLin") * [p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","relSubs0")-1]
      - p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","pmpParsqr") * p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Inishare")
      + (p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","EmiCalmin"))
            * sum(map_rr(ms,rs),data(ms,"UVAG","NITF","Y"))
      * (1 + (p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechNoSD,"othImpact","EmiCalmin"))
            * p_ghgMiti(rs,pact,fertTechNoSD,"N2OSYN","Inishare"))**(-2)
  ;


  p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","pmpParlin")
          $ (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","costParLin") and mitiTech_map(rs,"cropMiti",fertTechNoSD,"N2OMAN")
            and (1 + (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMAN") + p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","EmiCalman"))
             * p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Inishare"))**(-2))
    = p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","costParLin") * [p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","relSubs0")-1]
      - p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","pmpParsqr") * p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Inishare")
      + (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMAN") + p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","EmiCalman"))
             * p_manureShadVal(rs)
      * (1 + (p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","NMAN") + p_ghgMiti(rs,"cropMiti",fertTechNoSD,"othImpact","EmiCalman"))
             * p_ghgMiti(rs,"cropMiti",fertTechNoSD,"N2OMAN","Inishare"))**(-2)
  ;
```

In CAPRI-MOD's notation: costParLin c, relSubs0 r0, pmpParsqr g (the option's curvature, with or without the saving term, supply.fert_slope_with_saving), IniShare m0, nmE = NMIN + EmiCalmin (NMAN for the inhibitor on manure, EmiCalman commented out in CAPRI), p_fert the member state's unit value of NITF at "Y" (p_manureShadVal for manure): beta = c (r0 - 1) - g m0 + nmE p (1 + nmE m0)^-2. Where 1 + nmE m0 <= 0, where CAPRI's power is not defined (its $ condition leaves the parameter unassigned), 0 here. CAPRI's later corrections (l. 1093-1118: costParLin + nmE p, pmpParlin - nmE p) leave the sum costParLin + pmpParlin, the option's linear cost, as here. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e11"></a>
## p_ghgMiti (l. 1073-1086)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `pmpParlin_fertTechSD`: CAPRI's beta (pmpParlin) of a fertiliser option with farm-size dependent costs (VRT_SRUC, VRT_KTBL), the same condition with its data curvature: beta = c (r0 - 1) - (costParsqr + pmpParsqr) m0 + revenue + nmE p (1 + nmE m0)^-2.

```gams
*    -- for the farm size dependent technologies we only need to determine beta. costParSqr (and also gamma wherever existing) are kept as they are.
*    -- beta = [costParLin*(relsubs0-1)-costParSqr*m0-gamma*m0+revenue+p_fert*nmin_impact*(1+nmin_impact*m0)**(-2)]
  p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","pmpParlin")
          $ (p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","costParLin") and mitiTech_map(rs,pact,fertTechSD,"N2OSYN")
            and (1 + (p_ghgMiti(rs,pact,fertTechSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechSD,"othImpact","EmiCalmin"))
             * p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","Inishare"))**(-2))
    = p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","costParLin") * [p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","relSubs0")-1]
      - (p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","costParsqr") + p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","pmpParsqr")) * p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","Inishare")
      +  p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","revenue")
      + (p_ghgMiti(rs,pact,fertTechSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechSD,"othImpact","EmiCalmin"))
      * sum(map_rr(ms,rs),data(ms,"UVAG","NITF","Y"))
      * (1 + (p_ghgMiti(rs,pact,fertTechSD,"othImpact","NMIN") + p_ghgMiti(rs,pact,fertTechSD,"othImpact","EmiCalmin"))
       * p_ghgMiti(rs,pact,fertTechSD,"N2OSYN","Inishare"))**(-2)
  ;
```

Departures from CAPRI: none.
