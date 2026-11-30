# envind/digestibility.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/digestibility.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 25 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [31-33](#e1) | `p_DryMatterContent` | `capri_mod.supply.equations.digestibility.p_DryMatterContent` | ported |
| [44-45](#e2) | `p_nfixRate_gras` | `capri_mod.supply.equations.digestibility.p_nfixRate_gras_digest` | ported |
| [49-54](#e3) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_GRAS` | ported |
| [56-58](#e4) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_OFAR` | ported |
| [60](#e5) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_FAT` | ported |
| [64-67](#e6) | `p_nutPerDryMt` | `capri_mod.supply.equations.digestibility.p_nutPerDryMt` | ported |
| [73-83](#e7) | `p_nutPerDryMt` | `capri_mod.supply.equations.digestibility.p_nutPerDryMt_bounds` | ported |
| [86-89](#e8) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_CP` | ported |
| [91-94](#e9) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_NDF_data` | ported |
| [97-100](#e10) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_NDF_min` | ported |
| [102-106](#e11) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_TDNFC` | ported |
| [108-115](#e12) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_TDCP` | ported |
| [117](#e13) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_TDFA` | ported |
| [119-121](#e14) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_TDNDF` | ported |
| [123-125](#e15) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_TDN` | ported |
| [127-132](#e16) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_DE_maintenance` | ported |
| [134-136](#e17) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_GE` | ported |
| [138-143](#e18) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_DE_GE_oils` | ported |
| [146-153](#e19) | `p_actualIntake` | `capri_mod.supply.equations.digestibility.p_actualIntake` | ported |
| [155-165](#e20) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_DIS` | ported |
| [167-170](#e21) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_DE_intake` | ported |
| [200-212](#e22) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_shFEED` | ported |
| [223-225](#e23) | `p_digestPar` | `capri_mod.supply.equations.digestibility.p_digestPar_FEED` | ported |
| [241-253](#e24) | `EMISCALC` | `capri_mod.supply.equations.digestibility.EMISCALC_DE_ASH_GE` | ported |
| [255-258](#e25) | `p_emisFeed` | `capri_mod.supply.equations.digestibility.p_emisFeed_GE` | ported |

<a id="e1"></a>
## p_DryMatterContent (l. 31-33)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_DryMatterContent`: p_DryMatterContent(RU, ROWS): the unit's dry-matter content of a product, the member state's where the unit has none (l. 31-33).

```gams
p_DryMatterContent(RU,ROWS )  = DATA(RU,"DRMA",ROWS,%1) + DATA(RU,"DRMA",ROWS,%lY%) $ (NOT DATA(RU,"DRMA",ROWS,%1));
p_DryMatterContent(RU,ROWS )  $ (NOT p_DryMatterContent(RU,ROWS ))
                             = sum(MAP_RR(MS,RU),DATA(MS,"DRMA",ROWS,%1)+DATA(MS,"DRMA",ROWS,%lY%) $ (NOT DATA(MS,"DRMA",ROWS,%1)));
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_nfixRate_gras (l. 44-45)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_nfixRate_gras_digest`: p_nfixRate_gras(MS) as digestibility.gms uses it: 0.05 where the member state has none, at most 0.75 (l. 44-45).

```gams
p_nfixRate_gras(MS) $ (NOT p_nfixRate_gras(MS)) = 0.05;
p_nfixRate_gras(MS) = min(p_nfixRate_gras(MS),0.75);
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_digestPar (l. 49-54)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_GRAS`: p_digestPar(RU, CATACT, GRAS, item): grazed grass and legume pasture for the grazing share, half silage and half hay for the rest, grass and legumes by the grass's fixation rate (l. 49-54).

```gams
p_digestPar(RU,CATACT,"GRAS",DIGSET) =
                         sum(MAP_RR(MS,RU),p_NEMIDAT(MS,CATACT,"N","TypeShare","GRAZ")
                         * ((1 - p_nfixRate_gras(MS)/0.75) * p_digestPar("EU","DCOL","GRPS",DIGSET) + p_nfixRate_gras(MS)/0.75 * p_digestPar("EU","DCOL","LGPS",DIGSET)) +
                        (1 - p_NEMIDAT(MS,CATACT,"N","TypeShare","GRAZ"))
                         * (((1 - p_nfixRate_gras(MS)/0.75) * p_digestPar("EU","DCOL","GRSI",DIGSET) + p_nfixRate_gras(MS)/0.75 * p_digestPar("EU","DCOL","LGSI",DIGSET)) * 0.5 +
                            ((1 - p_nfixRate_gras(MS)/0.75) * p_digestPar("EU","DCOL","GRHA",DIGSET) + p_nfixRate_gras(MS)/0.75 * p_digestPar("EU","DCOL","LGHA",DIGSET)) * 0.5));
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_digestPar (l. 56-58)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_OFAR`: p_digestPar(RU, CATACT, OFAR, item) where the unit has fodder legumes: the grass row for the share 1 - s, legume silage and hay half and half for s (l. 56-58); elsewhere OFAR keeps the table's value (l. 41).

```gams
p_digestPar(RU,CATACT,"OFAR",DIGSET) $ DATA(RU,"FLEG","LEVL",%1) =
                         p_digestPar(RU,CATACT,"GRAS",DIGSET) * (1 - DATA(RU,"FLEG","LEVL",%1))
                         + (0.5 * p_digestPar("EU","DCOL","LGSI",DIGSET) + 0.5 * p_digestPar("EU","DCOL","LGHA",DIGSET)) * DATA(RU,"FLEG","LEVL",%1);
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_digestPar (l. 60)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_FAT`: p_digestPar(RU, CATACT, ROWS, FAT): the ether extract less 1 where it is at least 1, the table's value otherwise (l. 60).

```gams
p_digestPar(RU,CATACT,ROWS,"FAT") $ (p_digestPar(RU,CATACT,ROWS,"EE") >= 1) = p_digestPar(RU,CATACT,ROWS,"EE") - 1;
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_nutPerDryMt (l. 64-67)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_nutPerDryMt`: p_nutPerDryMt(RU, CATACT, FIDI | CRPR, ROWS): CAPRI's own fibre or crude protein content of a product per dry matter, in percent (l. 64-67); none where the product has no dry-matter content or no content.

```gams
p_nutPerDryMt(RU,CATACT,"FIDI",ROWS) $ (p_DryMatterContent(RU,ROWS) and DATA(RU,"FIDI",ROWS,%1)) =
                                                      DATA(RU,"FIDI",ROWS,%1)/p_DryMatterContent(RU,ROWS) * 100;
p_nutPerDryMt(RU,CATACT,"CRPR",ROWS) $ (p_DryMatterContent(RU,ROWS)  and DATA(RU,"CRPR",ROWS,%1)) =
                                                      DATA(RU,"CRPR",ROWS,%1)/p_DryMatterContent(RU,ROWS) * 100;
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_nutPerDryMt (l. 73-83)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_nutPerDryMt_bounds`: CAPRI's own contents kept only where both lie within max(20%, 5 points) of the table's NDF and CP: the fibre's first, then the crude protein's with the fibre as the first statement left it (l. 73-83). Returns (FIDI, CRPR).

```gams
p_nutPerDryMt(RU,CATACT,"FIDI",ROWS) $
                                                      ((p_nutPerDryMt(RU,CATACT,"FIDI",ROWS) > p_digestPar(RU,CATACT,ROWS,"NDF") + Max(p_digestPar(RU,CATACT,ROWS,"NDF") * 0.2,5)) or
                        (p_nutPerDryMt(RU,CATACT,"FIDI",ROWS) < p_digestPar(RU,CATACT,ROWS,"NDF") - Max(p_digestPar(RU,CATACT,ROWS,"NDF") * 0.2,5)) or
                        (p_nutPerDryMt(RU,CATACT,"CRPR",ROWS) > p_digestPar(RU,CATACT,ROWS,"CP") + Max(p_digestPar(RU,CATACT,ROWS,"CP") * 0.2,5))   or
                        (p_nutPerDryMt(RU,CATACT,"CRPR",ROWS) < p_digestPar(RU,CATACT,ROWS,"CP") - Max(p_digestPar(RU,CATACT,ROWS,"CP") * 0.2,5))) = 0;

p_nutPerDryMt(RU,CATACT,"CRPR",ROWS) $
                                                      ((p_nutPerDryMt(RU,CATACT,"FIDI",ROWS) > p_digestPar(RU,CATACT,ROWS,"NDF") + Max(p_digestPar(RU,CATACT,ROWS,"NDF") * 0.2,5)) or
                        (p_nutPerDryMt(RU,CATACT,"FIDI",ROWS) < p_digestPar(RU,CATACT,ROWS,"NDF") - Max(p_digestPar(RU,CATACT,ROWS,"NDF") * 0.2,5)) or
                        (p_nutPerDryMt(RU,CATACT,"CRPR",ROWS) > p_digestPar(RU,CATACT,ROWS,"CP") + Max(p_digestPar(RU,CATACT,ROWS,"CP") * 0.2,5))   or
                        (p_nutPerDryMt(RU,CATACT,"CRPR",ROWS) < p_digestPar(RU,CATACT,ROWS,"CP") - Max(p_digestPar(RU,CATACT,ROWS,"CP") * 0.2,5))) = 0;
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_digestPar (l. 86-89)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_CP`: p_digestPar(RU, CATACT, ROWS, CP): CAPRI's crude protein per dry matter in place of the table's where it is kept (l. 86-89).

```gams
p_digestPar(RU,CATACT,ROWS,"CP")$
                                                      (p_nutPerDryMt(RU,CATACT,"CRPR",ROWS) and (p_nutPerDryMt(RU,CATACT,"CRPR",ROWS) + p_nutPerDryMt(RU,CATACT,"FIDI",ROWS)
                                                      + p_digestPar(RU,CATACT,ROWS,"FAT") + p_digestPar(RU,CATACT,ROWS,"ASH") + p_digestPar(RU,CATACT,ROWS,"NDICP") <= 100) and
                        (p_nutPerDryMt(RU,CATACT,"FIDI",ROWS) > p_digestPar(RU,CATACT,ROWS,"NDICP"))) = p_nutPerDryMt(RU,CATACT,"CRPR",ROWS);
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_digestPar (l. 91-94)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_NDF_data`: p_digestPar(RU, CATACT, ROWS, NDF): CAPRI's fibre per dry matter in place of the table's NDF where it is kept (l. 91-94).

```gams
p_digestPar(RU,CATACT,ROWS,"NDF")$
                                                      (p_nutPerDryMt(RU,CATACT,"FIDI",ROWS) and (p_nutPerDryMt(RU,CATACT,"CRPR",ROWS) + p_nutPerDryMt(RU,CATACT,"FIDI",ROWS)
                                                      + p_digestPar(RU,CATACT,ROWS,"FAT") + p_digestPar(RU,CATACT,ROWS,"ASH") + p_digestPar(RU,CATACT,ROWS,"NDICP") <= 100) and
                        (p_nutPerDryMt(RU,CATACT,"FIDI",ROWS) > p_digestPar(RU,CATACT,ROWS,"NDICP"))) = p_nutPerDryMt(RU,CATACT,"FIDI",ROWS);
```

Departures from CAPRI: none.

<a id="e10"></a>
## p_digestPar (l. 97-100)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_NDF_min`: p_digestPar(RU, CATACT, ROWS, NDF) at least NDICP + 0.1 for the products with an equation class (l. 99-100).

```gams
* guarantee that TDNFC and TDNDF don't become negative

p_digestPar(RU,CATACT,ROWS,"NDF") $ p_digestPar(RU,CATACT,ROWS,"CAT") =
                                                      MAX(p_digestPar(RU,CATACT,ROWS,"NDF"),p_digestPar(RU,CATACT,ROWS,"NDICP")+0.1);
```

Departures from CAPRI: none.

<a id="e11"></a>
## p_digestPar (l. 102-106)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_TDNFC`: p_digestPar(RU, CATACT, ROWS, TDNFC): the truly digestible non-fibre carbohydrate (NRC 2001; l. 104-106); 0 without an equation class (the table has no TDNFC).

```gams
* for calculation see NRC 2001

p_digestPar(RU,CATACT,ROWS,"TDNFC") $ p_digestPar(RU,CATACT,ROWS,"CAT") =
                                                      0.98 * (100 - p_digestPar(RU,CATACT,ROWS,"NDF") + p_digestPar(RU,CATACT,ROWS,"NDICP") - p_digestPar(RU,CATACT,ROWS,"CP")
                                                      - p_digestPar(RU,CATACT,ROWS,"EE") - p_digestPar(RU,CATACT,ROWS,"ASH")) * p_digestPar(RU,CATACT,ROWS,"PAF");
```

Departures from CAPRI: none.

<a id="e12"></a>
## p_digestPar (l. 108-115)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_TDCP`: p_digestPar(RU, CATACT, ROWS, TDCP): the truly digestible crude protein by equation class: concentrates (1), forages (2), animal products (3) (l. 108-115); 0 without CP or class.

```gams
p_digestPar(RU,CATACT,ROWS,"TDCP")$((p_digestPar(RU,CATACT,ROWS,"CAT")=1) and p_digestPar(RU,CATACT,ROWS,"CP"))  =
                       (1 - 0.4 * p_digestPar(RU,CATACT,ROWS,"ADICP")/p_digestPar(RU,CATACT,ROWS,"CP")) * p_digestPar(RU,CATACT,ROWS,"CP");

p_digestPar(RU,CATACT,ROWS,"TDCP")$((p_digestPar(RU,CATACT,ROWS,"CAT")=2) and p_digestPar(RU,CATACT,ROWS,"CP"))  =
                       p_digestPar(RU,CATACT,ROWS,"CP") * exp(-1.2 * (p_digestPar(RU,CATACT,ROWS,"ADICP")/p_digestPar(RU,CATACT,ROWS,"CP")));

p_digestPar(RU,CATACT,ROWS,"TDCP")$((p_digestPar(RU,CATACT,ROWS,"CAT")=3) and p_digestPar(RU,CATACT,ROWS,"CP")) =
                                                      p_digestPar(RU,CATACT,ROWS,"CP");
```

Departures from CAPRI: none.

<a id="e13"></a>
## p_digestPar (l. 117)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_TDFA`: p_digestPar(RU, CATACT, ROWS, TDFA): the truly digestible fat, the fat (l. 117).

```gams
p_digestPar(RU,CATACT,ROWS,"TDFA") = p_digestPar(RU,CATACT,ROWS,"FAT");
```

Departures from CAPRI: none.

<a id="e14"></a>
## p_digestPar (l. 119-121)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_TDNDF`: p_digestPar(RU, CATACT, ROWS, TDNDF): the truly digestible neutral detergent fibre (l. 119-121); 0 without NDF or class.

```gams
p_digestPar(RU,CATACT,ROWS,"TDNDF") $ (p_digestPar(RU,CATACT,ROWS,"NDF") and p_digestPar(RU,CATACT,ROWS,"CAT")) =
                       0.75 * (p_digestPar(RU,CATACT,ROWS,"NDF") - p_digestPar(RU,CATACT,ROWS,"NDICP") - p_digestPar(RU,CATACT,ROWS,"LI"))
                                                * (1 - (p_digestPar(RU,CATACT,ROWS,"LI")/(p_digestPar(RU,CATACT,ROWS,"NDF") - p_digestPar(RU,CATACT,ROWS,"NDICP")))**0.667);
```

Departures from CAPRI: none.

<a id="e15"></a>
## p_digestPar (l. 123-125)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_TDN`: p_digestPar(RU, CATACT, ROWS, TDN): the total digestible nutrients at maintenance (l. 123-125); 0 without class.

```gams
p_digestPar(RU,CATACT,ROWS,"TDN") $ p_digestPar(RU,CATACT,ROWS,"CAT")  =
                       p_digestPar(RU,CATACT,ROWS,"TDNFC") + p_digestPar(RU,CATACT,ROWS,"TDCP") + p_digestPar(RU,CATACT,ROWS,"TDFA") * 2.25
                                                + p_digestPar(RU,CATACT,ROWS,"TDNDF") - 7;
```

Departures from CAPRI: none.

<a id="e16"></a>
## p_digestPar (l. 127-132)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_DE_maintenance`: p_digestPar(RU, CATACT, ROWS, DE): the digestible energy at maintenance, Mcal per kg dry matter: plant feeds (classes 1 and 2) with the fibre's, animal products (class 3) without (l. 127-132); 0 otherwise (the table has no DE).

```gams
p_digestPar(RU,CATACT,ROWS,"DE") $ ((p_digestPar(RU,CATACT,ROWS,"CAT") <= 2) and (p_digestPar(RU,CATACT,ROWS,"CAT") > 0))  =
                       (p_digestPar(RU,CATACT,ROWS,"TDNFC") + p_digestPar(RU,CATACT,ROWS,"TDNDF"))/100 * 4.2
                                                + p_digestPar(RU,CATACT,ROWS,"TDCP")/100 * 5.6 + p_digestPar(RU,CATACT,ROWS,"TDFA")/100 * 9.4 - 0.3;

p_digestPar(RU,CATACT,ROWS,"DE") $ (p_digestPar(RU,CATACT,ROWS,"CAT") = 3)        = p_digestPar(RU,CATACT,ROWS,"TDNFC")/100 * 4.2
                                                      + p_digestPar(RU,CATACT,ROWS,"TDCP")/100 * 5.6 + p_digestPar(RU,CATACT,ROWS,"TDFA")/100 * 9.4 - 0.3;
```

Departures from CAPRI: none.

<a id="e17"></a>
## p_digestPar (l. 134-136)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_GE`: p_digestPar(RU, CATACT, ROWS, GE): the gross energy, Mcal per kg dry matter (l. 134-136); 0 without class.

```gams
p_digestPar(RU,CATACT,ROWS,"GE") $ p_digestPar(RU,CATACT,ROWS,"CAT") =
                                                      p_digestPar(RU,CATACT,ROWS,"CP")/100 * 5.6 + p_digestPar(RU,CATACT,ROWS,"FAT")/100 * 9.4
                                                      + (100 - p_digestPar(RU,CATACT,ROWS,"CP") - p_digestPar(RU,CATACT,ROWS,"FAT") - p_digestPar(RU,CATACT,ROWS,"ASH"))/100 * 4.2;
```

Departures from CAPRI: none.

<a id="e18"></a>
## p_digestPar (l. 138-143)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_DE_GE_oils`: p_digestPar(RU, CATACT, ROWS, DE | GE) of the vegetable oils: INRA 2002's 8.27 and 9.39 (l. 138-143). Returns (DE, GE).

```gams
* for vegetable oils use digestibility values from INRA 2002
p_digestPar(RU,CATACT,ROWS,"DE") $
                                                      (SAMEAS(ROWS,"RAPO") or SAMEAS(ROWS,"SUNO") or SAMEAS(ROWS,"SOYO") or SAMEAS(ROWS,"OLIO") or SAMEAS(ROWS,"OTHO")) = 8.27;

p_digestPar(RU,CATACT,ROWS,"GE") $
                                                      (SAMEAS(ROWS,"RAPO") or SAMEAS(ROWS,"SUNO") or SAMEAS(ROWS,"SOYO") or SAMEAS(ROWS,"OLIO") or SAMEAS(ROWS,"OTHO")) = 9.39;
```

Departures from CAPRI: none.

<a id="e19"></a>
## p_actualIntake (l. 146-153)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_actualIntake`: p_actualIntake(RU, CATACT): the intake above maintenance, the sum over the technologies of the energy requirement over the maintenance's, less 1 (l. 150-153); 0 where the activity has no maintenance requirement.

```gams
* calculate the discount for actual intake above maintainance level

* determine actual intake level above maintainance

p_actualIntake(RU,CATACT) $ sum(A,p_animReq(RU,CATACT,A,"NEM" %addtimedim%))  =
                     SUM(A $ (p_technFact(RU,CATACT,"LEVL",A) and p_animReq(RU,CATACT,A,"NEM" %addtimedim%)),
                     p_animReq(RU,CATACT,A,"ENNE" %addtimedim%)
                                              /p_animReq(RU,CATACT,A,"NEM" %addtimedim%)) - 1;
```

Departures from CAPRI: none.

<a id="e20"></a>
## p_digestPar (l. 155-165)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_DIS`: p_digestPar(RU, CATACT, ROWS, DIS): the discount of the digestible energy for the intake above maintenance, at most down to a TDN of 60, and 1 for the products with a TDN of 60 or less (l. 157-165, in order); 0 where the activity has no intake above maintenance.

```gams
* calculate discount factor

p_digestPar(RU,CATACT,ROWS,"DIS") $ ((p_digestPar(RU,CATACT,ROWS,"TDN") > 60) and p_actualIntake(RU,CATACT)) =
                      (p_digestPar(RU,CATACT,ROWS,"TDN") - (0.18 * p_digestPar(RU,CATACT,ROWS,"TDN") - 10.3) * p_actualIntake(RU,CATACT))
                                               / p_digestPar(RU,CATACT,ROWS,"TDN");

p_digestPar(RU,CATACT,ROWS,"DIS") $ ((p_digestPar(RU,CATACT,ROWS,"TDN") <= 60) and p_digestPar(RU,CATACT,ROWS,"CAT") and p_actualIntake(RU,CATACT)) = 1;

p_digestPar(RU,CATACT,ROWS,"DIS") $ ((p_digestPar(RU,CATACT,ROWS,"TDN") * p_digestPar(RU,CATACT,ROWS,"DIS") < 60) and p_digestPar(RU,CATACT,ROWS,"DIS") and
                     (p_digestPar(RU,CATACT,ROWS,"TDN") >= 60)) =
                      60 / p_digestPar(RU,CATACT,ROWS,"TDN");
```

Departures from CAPRI: none.

<a id="e21"></a>
## p_digestPar (l. 167-170)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_DE_intake`: p_digestPar(RU, CATACT, ROWS, DE): the digestible energy at the actual intake (l. 169-170).

```gams
* calculate digestible energy at actual intake

p_digestPar(RU,CATACT,ROWS,"DE") $ (p_digestPar(RU,CATACT,ROWS,"DE") and p_digestPar(RU,CATACT,ROWS,"DIS")) =
                      p_digestPar(RU,CATACT,ROWS,"DE") * p_digestPar(RU,CATACT,ROWS,"DIS");
```

Departures from CAPRI: none.

<a id="e22"></a>
## p_digestPar (l. 200-212)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_shFEED`: p_digestPar(RU, FEED, ROWS, shFEED): a product's share in its feed bulk, the member state's feed use (FEDM + INTF) times the unit's dry-matter content over the bulk's products' (l. 200-212); none where the bulk's sum is 0.

```gams
   p_digestPar(RU,"FEED",ROWS,"shFEED") $ sum((FEED_TO_O(FEED,ROWS1),MAP_RR(MS,RU)) $ FEED_TO_O(FEED,ROWS),
                                       (DATA(MS,"FEDM",ROWS1,%1) + DATA(MS,"FEDM",ROWS1,%lY%) $ (NOT DATA(MS,"FEDM",ROWS1,%1))
                                      + DATA(MS,"INTF",ROWS1,%1) + DATA(MS,"INTF",ROWS1,%lY%) $ (NOT DATA(MS,"INTF",ROWS1,%1)))
                                      * p_DryMatterContent(RU,ROWS1)   )
                         =sum(MAP_RR(MS,RU),
                                       (DATA(MS,"FEDM",ROWS,%1) + DATA(MS,"FEDM",ROWS,%lY%) $ (NOT DATA(MS,"FEDM",ROWS,%1))
                                      + DATA(MS,"INTF",ROWS,%1) + DATA(MS,"INTF",ROWS,%lY%) $ (NOT DATA(MS,"INTF",ROWS,%1)))
                                      * p_DryMatterContent(RU,ROWS)   )
*  Using the sum rather than the preassigned FEED ensures reasonable weights even if sum(ROWS)<>FEED
                         /sum((FEED_TO_O(FEED,ROWS1),MAP_RR(MS,RU)) $ FEED_TO_O(FEED,ROWS),
                                       (DATA(MS,"FEDM",ROWS1,%1) + DATA(MS,"FEDM",ROWS1,%lY%) $ (NOT DATA(MS,"FEDM",ROWS1,%1))
                                      + DATA(MS,"INTF",ROWS1,%1) + DATA(MS,"INTF",ROWS1,%lY%) $ (NOT DATA(MS,"INTF",ROWS1,%1)))
                                      * p_DryMatterContent(RU,ROWS1)  );
```

In CAPRI-MOD's notation: sh(row) = w(row) / sum_{row' in the bulk} w(row'). Each product is in one bulk of FEED_TO_O (capri_data/codes/capri/FEED_TO_O.csv), so the sum over the bulks containing the row is its bulk's. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e23"></a>
## p_digestPar (l. 223-225)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_digestPar_FEED`: p_digestPar(RU, CATACT, FEED, item) of a feed bulk: its products' values weighted by their shares (l. 214-232: DE, GE, ASH, EE, NDF, FAT alike).

```gams
*  ether extract is used to calulate the fat content of bulk FEED (in %ghg_abatement% file: envind\line_nitr.gms)
   p_digestPar(RU,CATACT,FEED,"EE") =
                       sum((FEED_TO_O(FEED,ROWS)), p_digestPar(RU,CATACT,ROWS,"EE") * p_digestPar(RU,"FEED",ROWS,"shFEED"));
```

In CAPRI-MOD's notation: v(FEED) = sum_{row in FEED} v(row) sh(row). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e24"></a>
## EMISCALC (l. 241-253)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `EMISCALC_DE_ASH_GE`: EMISCALC(RU, CATACT, "T", DE | ASH | GE, "Y"): the ration's digestibility in percent (at least 50), ash and gross energy, the feed bulks' values weighted by the ration's dry matter (l. 241-253). Returns (DE, ASH, GE), each 0 where the ration has no dry matter.

```gams
EMISCALC(RU,CATACT,"T","DE",%1) $ sum(FEED,DATA(RU,CATACT,FEED,%1) * p_DryMatterContent(RU,FEED) ) =
                       sum(FEED $ p_digestPar(RU,CATACT,FEED,"GE"),p_digestPar(RU,CATACT,FEED,"DE")/p_digestPar(RU,CATACT,FEED,"GE") *
                       DATA(RU,CATACT,FEED,%1) *  p_DryMatterContent(RU,FEED)) / sum(FEED,DATA(RU,CATACT,FEED,%1) *  p_DryMatterContent(RU,FEED)) * 100;
* avoid very low digestibilities which may even create negative NEG in gases.gms
EMISCALC(RU,CATACT,"T","DE",%1) $ EMISCALC(RU,CATACT,"T","DE",%1) = max(50,EMISCALC(RU,CATACT,"T","DE",%1));


EMISCALC(RU,CATACT,"T","ASH",%1) $ sum(FEED,DATA(RU,CATACT,FEED,%1) *  p_DryMatterContent(RU,FEED)) =
                       sum(FEED $ p_digestPar(RU,CATACT,FEED,"ASH"),p_digestPar(RU,CATACT,FEED,"ASH") *
                       DATA(RU,CATACT,FEED,%1) *  p_DryMatterContent(RU,FEED)) / sum(FEED,DATA(RU,CATACT,FEED,%1) *  p_DryMatterContent(RU,FEED));
EMISCALC(RU,CATACT,"T","GE",%1) $ sum(FEED,DATA(RU,CATACT,FEED,%1) *  p_DryMatterContent(RU,FEED)) =
                       sum(FEED $ p_digestPar(RU,CATACT,FEED,"GE"),p_digestPar(RU,CATACT,FEED,"GE") *
                       DATA(RU,CATACT,FEED,%1) *  p_DryMatterContent(RU,FEED)) / sum(FEED,DATA(RU,CATACT,FEED,%1) *  p_DryMatterContent(RU,FEED));
```

Departures from CAPRI: none.

<a id="e25"></a>
## p_emisFeed (l. 255-258)

CAPRI-MOD: `capri_mod/supply/equations/digestibility.py`, `p_emisFeed_GE`: p_emisFeed(RU, CATACT, "T", FEED, "GE"): the feed bulk's gross energy, Mcal per kg dry matter, for the methane of enteric fermentation from the feeds (%CH4ENTfromFEED% on: capmod/set_global_variables.gms l. 226, capreg/ set_global_variables.gms l. 143; gases.gms l. 367-376, capri_mod/environmental/equations/gases.py p_emisFeed_CH4ENT) (l. 255-258).

```gams
$iftheni.emisfeed1 %CH4ENTfromFEED%==on
*  gross energy content of bulk FEED is used in calculation of CH4ENT of cattle activities:
   p_emisFeed(RU,CATACT,"T",FEED,"GE") = p_digestPar(RU,CATACT,FEED,"GE") ;
$endif.emisfeed1
```

Departures from CAPRI: none.
