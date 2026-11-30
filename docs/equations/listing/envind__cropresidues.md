# envind/cropresidues.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/cropresidues.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 7 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [72-93](#e1) | `ipcc11_2` | `capri_mod.environmental.equations.cropresidues.ipcc11_2_fill` | ported |
| [95-128](#e2) | `p_ipcc11_2` | `capri_mod.environmental.equations.cropresidues.p_ipcc11_2` | ported |
| [148-152](#e3) | `EMISCALC` | `capri_mod.environmental.equations.cropresidues.EMISCALC_yildB` | ported |
| [168-172](#e4) | `EMISCALC` | `capri_mod.environmental.equations.cropresidues.EMISCALC_STRAC` | ported |
| [179-183](#e5) | `EMISCALC` | `capri_mod.environmental.equations.cropresidues.EMISCALC_crag` | ported |
| [187-191](#e6) | `EMISCALC` | `capri_mod.environmental.equations.cropresidues.EMISCALC_CRag` | ported |
| [197-202](#e7) | `EMISCALC` | `capri_mod.environmental.equations.cropresidues.EMISCALC_CRbg` | ported |

<a id="e1"></a>
## ipcc11_2 (l. 72-93)

CAPRI-MOD: `capri_mod/environmental/equations/cropresidues.py`, `ipcc11_2_fill`: ipcc11_2(row, EMISPAR) with cropresidues.gms's fills: the oilseeds as soya, sugar beet and vegetables as potatoes, the other industrial and marketable crops as OCRO, fodder maize as the fodder root crops; the permanent crops, straw and ARES deleted.

```gams
***Need to fill up data for missing activities
ipcc11_2(OILS,EMISPAR) $(not ipcc11_2(OILS,EMISPAR))=ipcc11_2("SOYA",EMISPAR);
ipcc11_2("OOIL",EMISPAR) $ (not ipcc11_2("OOIL",EMISPAR))=ipcc11_2("SOYA",EMISPAR);
* Vegetables and sugar beet as potato
ipcc11_2("SUGB",EMISPAR) $(not ipcc11_2("SUGB",EMISPAR))=ipcc11_2("POTA",EMISPAR);
ipcc11_2("TOMA",EMISPAR) $(not ipcc11_2("TOMA",EMISPAR))=ipcc11_2("POTA",EMISPAR);
ipcc11_2("OVEG",EMISPAR) $(not ipcc11_2("OVEG",EMISPAR))=ipcc11_2("POTA",EMISPAR);

* Further missing crops get values of OCRO
ipcc11_2("OIND",EMISPAR) $(not ipcc11_2("OIND",EMISPAR))=ipcc11_2("OCRO",EMISPAR);
ipcc11_2("OCRO",EMISPAR) $(not ipcc11_2("OCRO",EMISPAR))=ipcc11_2("OCRO",EMISPAR);
ipcc11_2("TEXT",EMISPAR) $(not ipcc11_2("TEXT",EMISPAR))=ipcc11_2("OCRO",EMISPAR);
ipcc11_2("TOBA",EMISPAR) $(not ipcc11_2("TOBA",EMISPAR))=ipcc11_2("OCRO",EMISPAR);
ipcc11_2("FLOW",EMISPAR) $(not ipcc11_2("FLOW",EMISPAR))=ipcc11_2("OCRO",EMISPAR);

* MAIF as ROOF
ipcc11_2("MAIF",EMISPAR) $(not ipcc11_2("MAIF",EMISPAR))=ipcc11_2("ROOF",EMISPAR);

* Delete permanent crops, straw and ares
ipcc11_2(permanentCrops,EMISPAR)=no;
ipcc11_2("STRA",EMISPAR)=no;
ipcc11_2("ARES",EMISPAR)=no;
```

In CAPRI-MOD's notation: each row's parameter that is 0 takes its source row's; the statements run in CAPRI's order, each over all parameters (a GAMS assignment over EMISPAR; "not ipcc11_2(row, p)" per parameter). Keys and labels upper case. Departures from CAPRI: none (l. 82, OCRO from itself, changes nothing).

Departures from CAPRI: none (l. 82, OCRO from itself, changes nothing).

<a id="e2"></a>
## p_ipcc11_2 (l. 95-128)

CAPRI-MOD: `capri_mod/environmental/equations/cropresidues.py`, `p_ipcc11_2`: p_ipcc11_2(MCACT, EMISPAR): the table's parameters of each crop activity, the sum over its main outputs (PACT_TO_Y), then the manual adjustments (ADJUST).

```gams
***Mapping of actvities for further calculation
p_ipcc11_2(mcact,EMISPAR)=sum(pact_to_y(mcact,cropo),ipcc11_2(cropo,EMISPAR));


***Manual adjustments based on expert knowledge (and matching German report p. 327ff)
*Rsemann C, Haenel H-D, Dmmgen U, Freibauer A, Wulf S, Eurich-Menden B, Dhler H, Schreiner C, Bauer B, Osterburg B (2015)
*Calculations of gaseous and particulate emissions from German agriculture 1990  2013 : Report on methods and data (RMD)
*Submission 2015. Braunschweig: Johann Heinrich von Thnen-Institut, 372 p, Thnen Rep 27

p_ipcc11_2("GRAE","crdm") = 0.22;
p_ipcc11_2("GRAI","crdm") = 0.22;
p_ipcc11_2("OFAR","crdm") = 0.22;
p_ipcc11_2("ROOF","crdm") = 0.22;
p_ipcc11_2("MAIF","crdm") = 0.28;
p_ipcc11_2("GSET","crdm") = 0.22;


p_ipcc11_2("GRAE","cran") = 0.0048;
p_ipcc11_2("GRAI","cran") = 0.0048;
p_ipcc11_2("GSET","cran") = 0.0048;
p_ipcc11_2("OFAR","cran") = 0.0052;
p_ipcc11_2("MAIF","cran") = 0.0038;
p_ipcc11_2("ROOF","cran") = 0.0025;
p_ipcc11_2("SUGB","cran") = 0.004;
p_ipcc11_2("POTA","cran") = 0.002;
p_ipcc11_2("TOMA","cran") = 0.0019;
p_ipcc11_2("OVEG","cran") = 0.0019;


***It is assumed that the following activities should not enter the crop residue calculation (based on their omission in official inventories)
p_ipcc11_2("FLOW","FracRenew") = 0;
p_ipcc11_2("OIND","FracRenew") = 0;
p_ipcc11_2("TEXT","FracRenew") = 0;
p_ipcc11_2("TOBA","FracRenew") = 0;
```

In CAPRI-MOD's notation: p(a, k) = sum_{o in Y(a)} t(o, k), then p(a, k) = the adjustment where listed (GSET: an activity the model does not have, kept as CAPRI's statement). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e3"></a>
## EMISCALC (l. 148-152)

CAPRI-MOD: `capri_mod/environmental/equations/cropresidues.py`, `EMISCALC_yildB`: EMISCALC(RS, MCACT, A, "yildB", %1): the main output's dry matter per ha that renews (kg DM per ha), where the crop has a yield O_HP (FERTNED on).

```gams
$iftheni.fertned1 %FERTNED% == ON
***When running CAPREG there are no values for "YILD" in NUTS2 regions, therefore we use "O_HP" instead
EMISCALC(RS,mcact,A,"yildB",%1)  $  DATA(RS,mcact,"O_HP",%1)

  = DATA(RS,mcact,"O_HP",%1)  * p_ipcc11_2(mcact,"crdm") * p_ipcc11_2(mcact,"FracRenew") * p_ipcc11_2(mcact,"FrequMow");
```

In CAPRI-MOD's notation: yildB = O_HP x crdm x FracRenew x FrequMow. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e4"></a>
## EMISCALC (l. 168-172)

CAPRI-MOD: `capri_mod/environmental/equations/cropresidues.py`, `EMISCALC_STRAC`: EMISCALC(RS, MCACT, A, "STRAC", %1): the straw's dry matter per ha (kg DM per ha) of a crop with a straw yield, 0.8 x its main-output yield (FERTNED on).

```gams
$iftheni.fertned2 %FERTNED% == ON
***When running CAPREG there are no values for "YILD" in NUTS2 regions, therefore we use "O_HP" instead
EMISCALC(RS,mcact,A,"STRAC",%1)  $ {DATA(RS,mcact,"STRA",%1)  $ DATA(RS,mcact,"O_HP",%1) }

  =DATA(RS,mcact,"O_HP",%1) * 0.8 * p_ipcc11_2(mcact,"crdm");
```

In CAPRI-MOD's notation: STRAC = O_HP x 0.8 x crdm where STRA and O_HP (the straw yield's own value is not used, only its presence). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e5"></a>
## EMISCALC (l. 179-183)

CAPRI-MOD: `capri_mod/environmental/equations/cropresidues.py`, `EMISCALC_crag`: EMISCALC(RS, MCACT, A, "crag", %1): the above-ground residues' dry matter with straw, IPCC 2006 equation 11.6's linear form (kg DM per ha), where yildB.

```gams
**Above ground dry matter
*Sould be in kgdm/ha
EMISCALC(RS,mcact,A,"crag",%1)  $ EMISCALC(RS,mcact,A,"YILDB",%1)

  =EMISCALC(RS,mcact,A,"YILDB",%1)*p_ipcc11_2(mcact,"crag_sl")+p_ipcc11_2(mcact,"crag_ic");
```

In CAPRI-MOD's notation: crag = yildB x crag_sl + crag_ic. IPCC's intercept is in t DM per ha (table 11.2), yildB here in kg: CAPRI adds the intercept as kg, as written (the slope's term is 1000 times larger). Departures from CAPRI: none (the units as CAPRI's).

Departures from CAPRI: none (the units as CAPRI's).

<a id="e6"></a>
## EMISCALC (l. 187-191)

CAPRI-MOD: `capri_mod/environmental/equations/cropresidues.py`, `EMISCALC_CRag`: EMISCALC(RS, MCACT, A, "CRag", %1): the above-ground residues net of the straw (kg DM per ha), the residues of IPCC's estimate that the straw does not account for.

```gams
*   we assume that the IPCC crop residues for cereals comprise also straw - calculate therefore residual crop above ground residues
*Should be in kgdm/ha
EMISCALC(RS,mcact,A,"CRag",%1)

    =max(0,EMISCALC(RS,mcact,A,"CRag",%1)-EMISCALC(RS,mcact,A,"STRAC",%1));
```

In CAPRI-MOD's notation: CRag = max(0, crag - STRAC) (crag and CRag are one symbol in GAMS, here two names). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e7"></a>
## EMISCALC (l. 197-202)

CAPRI-MOD: `capri_mod/environmental/equations/cropresidues.py`, `EMISCALC_CRbg`: EMISCALC(RS, MCACT, A, "CRbg", %1): the below-ground residues (kg DM per ha), the ratio RCRbgag of the above-ground biomass (main output, straw, the residues net of straw), where yildB.

```gams
*Should be in kgdm/ha
EMISCALC(RS,mcact,A,"CRbg",%1)   $ EMISCALC(RS,mcact,A,"YILDB",%1)

    =(EMISCALC(RS,mcact,A,"YILDB",%1) + EMISCALC(RS,mcact,A,"STRAC",%1) + EMISCALC(RS,mcact,A,"crag",%1))

     * p_ipcc11_2(mcact,"RCRbgag");
```

In CAPRI-MOD's notation: CRbg = (yildB + STRAC + CRag) x RCRbgag, CRag the net residues of EMISCALC_CRag (the statement reads "crag" after l. 191 has replaced it). Departures from CAPRI: none.

Departures from CAPRI: none.
