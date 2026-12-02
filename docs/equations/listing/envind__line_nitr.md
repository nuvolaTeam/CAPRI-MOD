# envind/line_nitr.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/line_nitr.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [110-122](#e1) | `p_ghgMiti` | `capri_mod.supply.equations.line_nitr.p_ghgMiti_AComLN` | departure |
| [173-176](#e2) | `p_emisFeed` | `capri_mod.supply.equations.line_nitr.p_emisFeed_TotFAT_FEED` | ported |
| [437-443](#e3) | `p_ghgMiti` | `capri_mod.supply.equations.ghgmiti.pmpParlin_animal_capri` | ported |

<a id="e1"></a>
## p_ghgMiti (l. 110-122)

CAPRI-MOD: `capri_mod/supply/equations/line_nitr.py`, `p_ghgMiti_AComLN`: p_ghgMiti(ms_LiNi, CATACT, "AComLN", "CH4ENT", "QEmitt") in the model's form: the change of an animal's enteric CH4 factor where linseed and nitrate are fed to the same animals, rL rN min(sL, sN), rL and rN the options' relative changes of the factor (QEmitt / NOC - 1), sL and sN their shares of the herd; the caller adds it to 1 + sL rL + sN rN.

```gams
p_ghgMiti(ms_LiNi,CATACT,"AComLN","CH4ENT","QEmitt")
 $ (p_ghgMiti(ms_LiNi,CATACT,"NOC","CH4ENT","QEmitt") $ p_ghgMiti(ms_LiNi,CATACT,"AComLN","CH4ENT","MaxShare"))
 = p_ghgMiti(ms_LiNi,CATACT,"NOC","CH4ENT","QEmitt")
 * p_ghgMiti(ms_LiNi,CATACT,"LINE","CH4ENT","QEmitt")/p_ghgMiti(ms_LiNi,CATACT,"NOC","CH4ENT","QEmitt")
 * p_ghgMiti(ms_LiNi,CATACT,"Nitr","CH4ENT","QEmitt")/p_ghgMiti(ms_LiNi,CATACT,"NOC","CH4ENT","QEmitt")
 ;
p_ghgMiti(ms_LiNi,CATACT,"AComLN","CH4ENT_3k","QEmitt")
 $ (p_ghgMiti(ms_LiNi,CATACT,"NOC","CH4ENT_3k","QEmitt") $ p_ghgMiti(ms_LiNi,CATACT,"AComLN","CH4ENT","MaxShare"))
 = p_ghgMiti(ms_LiNi,CATACT,"NOC","CH4ENT_3k","QEmitt")
 * p_ghgMiti(ms_LiNi,CATACT,"LINE","CH4ENT_3k","QEmitt")/p_ghgMiti(ms_LiNi,CATACT,"NOC","CH4ENT_3k","QEmitt")
 * p_ghgMiti(ms_LiNi,CATACT,"Nitr","CH4ENT_3k","QEmitt")/p_ghgMiti(ms_LiNi,CATACT,"NOC","CH4ENT_3k","QEmitt")
 ;
```

In CAPRI-MOD's notation: f = 1 + sL rL + sN rN + rL rN min(sL, sN). Departures from CAPRI: CAPRI's AComLN is an option of its own (its factor QEmitt(NOC) x QEmitt(LINE) / QEmitt(NOC) x QEmitt(Nitr) / QEmitt(NOC), the product of the two options' relative factors, adopted with its own share); the model applies that product on the overlap of the two options' shares, without a share of its own (the A0 inventory's porting differences).

Departures from CAPRI: CAPRI's AComLN is an option of its own (its factor QEmitt(NOC) x QEmitt(LINE) / QEmitt(NOC) x QEmitt(Nitr) / QEmitt(NOC), the product of the two options' relative factors, adopted with its own share); the model applies that product on the overlap of the two options' shares, without a share of its own (the A0 inventory's porting differences).

<a id="e2"></a>
## p_emisFeed (l. 173-176)

CAPRI-MOD: `capri_mod/supply/equations/line_nitr.py`, `p_emisFeed_TotFAT_FEED`: p_emisFeed(RU, CATACT, T, FEED, TotFAT): a feed bulk's fat per unit of fresh matter, its ether extract (% of dry matter, equations/digestibility.py p_digestPar_FEED) times its dry-matter content (l. 175-176).

```gams
*      Effects of Line interact with fat content of bulk FEEDs: SupplementPerc_  limits total fat intake, including from FEED bulks
*      => we need the total fat content of feed bulks
   p_emisFeed(RU,CATACT,"T",FEED,"TotFAT") $ p_DryMatterContent(RU,FEED)
         = p_digestPar(RU,CATACT,FEED,"EE") * p_DryMatterContent(RU,FEED)  / 100;
```

In CAPRI-MOD's notation: TotFAT(f) = EE(f) / 100 x DM(f), kg of fat per kg of the feed as fed (the unit of the rations, v_feedInpCoeff). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e3"></a>
## p_ghgMiti (l. 437-443)

CAPRI-MOD: `capri_mod/supply/equations/ghgmiti.py`, `pmpParlin_animal_capri`: p_ghgMiti(RU, MAACT, tech, target, "pmpParlin"): an animal option's linear calibration term in CAPRI's form, from CAPRI's own marginal value of the share in its ini calibration run (costsaving0, v_Miti.m per head), for the feed supplements, the low-N feed and the breeding options (the same statement in the three files).

```gams
p_ghgMiti(RU,MAACT,supplTechtot,"CH4ENT","pmpParlin")
     $ (p_ghgMiti(RU,MAACT,supplTechtot,"CH4ENT","costParLin") $ p_ghgMiti(RU,MAACT,supplTechtot,"CH4ENT","MaxShare"))

  =   p_ghgMiti(RU,MAACT,supplTechtot,"CH4ENT","costsaving0")-p_ghgMiti(RU,MAACT,supplTechtot,"CH4ENT","costParLin")
    - p_ghgMiti(RU,MAACT,supplTechtot,"CH4ENT","pmpParsqr") * p_ghgMiti(RU,MAACT,supplTechtot,"CH4ENT","IniShare")
    + p_ghgMiti(RU,MAACT,supplTechtot,"CH4ENT","relSubs0")*p_ghgMiti(RU,MAACT,supplTechtot,"CH4ENT","costParLin")
;
```

Departures from CAPRI: none (the default supply.animal_option_cal "capri", 2 December 2026; "model" is DEP-30's rule, pmpParlin_fertTech_DEP30 with the model's own marginal value in place of costsaving0).
