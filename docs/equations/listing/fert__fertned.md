# fert/fertned.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/fert/fertned.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 10 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [82-96](#e1) | `p_dataCopy` | `capri_mod.supply.equations.fertned.O_HP` | not stated |
| [98-99](#e2) | `DATA` | `capri_mod.supply.equations.fertned.DATA_FNUT` | ported |
| [130-140](#e3) | `p_residRel` | `capri_mod.supply.equations.fertned.p_residRel` | not stated |
| [150-151](#e4) | `p_cropNeed` | `capri_mod.supply.equations.fertned.p_cropNeed` | not stated |
| [206-207](#e5) | `p_technFact` | `capri_mod.supply.equations.fertned.p_technFact_FNUT` | departure |
| [228](#e6) | `p_residRel_LOSF` | `capri_mod.supply.equations.fertned.p_residRel_LOSF` | not stated |
| [242-249](#e7) | `DATA` | `capri_mod.supply.equations.fertned.DATA_FOUT_dep` | not stated |
| [252-271](#e8) | `DATA` | `capri_mod.supply.equations.fertned.DATA_FOUT_resid` | not stated |
| [277-286](#e9) | `DATA` | `capri_mod.supply.equations.fertned.DATA_FOUT_straw` | not stated |
| [324-335](#e10) | `p_technFact` | `capri_mod.supply.equations.fertned.p_technFact_MANN` | not stated |

<a id="e1"></a>
## p_dataCopy (l. 82-96)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `O_HP`: The crop's main-output yield fertned uses (O_HP, kg per ha of the main output) in the simulation year.

```gams
p_dataCopy(RS,%pacts%,"O_HP",%Y%) $ (not p_dataCopy(RS,%pacts%,"LEVL",%Y%)) = 0;
p_dataCopy(RS,%pacts%,"O_HP",%Y%)
   $ ( (NOT SUM( PACT_TO_Y(%pacts%,curRows), p_dataCopy(RS,%pacts%,curRows,%Y%))) $ p_dataCopy(RS,%pacts%,"LEVL",%Y%)) = 0;
p_dataCopy(MS,%pacts%,"O_HP",%Y%) $ (NOT p_dataCopy(MS,%pacts%,"O_HP",%Y%))
     = SUM( PACT_TO_Y(%pacts%,curRows), p_dataCopy(MS,%pacts%,curRows,%Y%));
p_dataCopy(RS,%pacts%,"O_HP",%Y%) $ ( (NOT p_dataCopy(RS,%pacts%,"O_HP",%Y%)) $ p_dataCopy(RS,%pacts%,"LEVL",%Y%))
       = SUM(PACT_TO_Y(%pacts%,curRows), p_dataCopy(RS,%pacts%,curRows,%Y%)
               * SUM(Map_RR(MS,RS), p_dataCopy(MS,%pacts%,"O_HP",%Y%)/p_dataCopy(MS,%pacts%,curRows,%Y%)))
                           $ SUM(Map_RR(MS,RS), p_dataCopy(MS,%pacts%,"O_HP",%Y%));
```

Departures from CAPRI: not stated in the docstring.

<a id="e2"></a>
## DATA (l. 98-99)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `DATA_FNUT`: CAPRI's DATA(RS, crop, FNUT, "Y") after fertned.gms for the crop's need (K185): the crop's nutrient need per ha, zero for a crop without a main-output yield O_HP (fallow, set-aside); kg per ha.

```gams
DATA(RS,%pacts%,FNUT,%Y%) $  p_dataCopy(RS,%pacts%,"LEVL",%Y%) = 0;
DATA(RS,%pacts%,FNUT,%Y%) $  (not p_dataCopy(RS,%pacts%,"O_HP",%Y%)) = 0;
```

Departures from CAPRI: none in the rule; the need itself is CAPRI's reported 2030 value (its yield response is the NLP's: capri_mod/fert/npk.py, yield_shares).

<a id="e3"></a>
## p_residRel (l. 130-140)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `p_residRel`: The nutrient of the crop residues over that of the residues and the main harvested product (fertned.gms, old code, CropResi_IDEAG_NG off).

```gams
p_residRel(RS,curRows,FNUT_COLS,%Y%) $ ([p_dataCopy(RS,FNUT_COLS,curRows,%Y%)+RESID(curRows,FNUT_COLS)] $ Resid(curRows,FNUT_COLS))
    = Resid(curRows,FNUT_COLS)
    /(p_dataCopy(RS,FNUT_COLS,curRows,%Y%)+Resid(curRows,FNUT_COLS));
p_residRel(RS,FODF,FNUT_COLS,%Y%) $ ([p_dataCopy(RS,FNUT_COLS,FODF,%Y%)+RESID(FODF,FNUT_COLS)] $ Resid(FODF,FNUT_COLS))
    = .5*Resid(FODF,FNUT_COLS)
    /(p_dataCopy(RS,FNUT_COLS,FODF,%Y%)+.5*Resid(FODF,FNUT_COLS));
```

Departures from CAPRI: not stated in the docstring.

<a id="e4"></a>
## p_cropNeed (l. 150-151)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `p_cropNeed`: The nutrient per t of main output, residues included (kg per t).

```gams
p_cropNeed(RS,curRows,FNUT_COLS,%Y%) $ ([p_residRel(RS,curRows,FNUT_COLS,%Y%) LT 1] $ p_dataCopy(RS,FNUT_COLS,curRows,%Y%))
     = p_dataCopy(RS,FNUT_COLS,curRows,%Y%) /(1-p_residRel(RS,curRows,FNUT_COLS,%Y%)) ;
```

In CAPRI-MOD's notation: need = c / (1 - rr), zero where c = 0 or rr >= 1.

Departures from CAPRI: not stated in the docstring.

<a id="e5"></a>
## p_technFact (l. 206-207)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `p_technFact_FNUT`: p_technFact(RS, crop, FNUT, A): a technology variant's factor on the crop's nutrient rows (removal, fixation, residues: e_EXPPRD, e_BIOFIX, e_CRESID), its yield factor's p_technFact(crop, yield, A) as 1 + tf, tf the variant's relative change of the yield (the technology mix columns', 0 for the default variant).

```gams
p_technFact(RS,%pacts%,FNUT,A) $ p_technFact(RS,%pacts%,"LEVL",A)
     = SUM(PACT_TO_Y(%pacts%,curRows), p_technFact(RS,%pacts%,curRows,A));
```

In CAPRI-MOD's notation: the rows of variant A x (1 + tf_A). Departures from CAPRI: the SRNUTS1 fill of l. 213-214 (the NUTS1 regions without the factor) is not ported (the model's units carry their own).

Departures from CAPRI: the SRNUTS1 fill of l. 213-214 (the NUTS1 regions without the factor) is not ported (the model's units carry their own).

<a id="e6"></a>
## p_residRel_LOSF (l. 228)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `p_residRel_LOSF`: The fodder outputs' residue relation with their above-ground losses (fertned.gms, CropResi_IDEAG_NG off).

```gams
$ifi %CropResi_IDEAG_NG% == off   p_residRel(RS,FODF,FNUT_COLS,%Y%) $ DATA(RS,"GROF",FODF,%Y%)    = p_residRel(RS,FODF,FNUT_COLS,%Y%) + DATA(RS,"LOSF",FODF,%Y%)/DATA(RS,"GROF",FODF,%Y%);
```

Departures from CAPRI: not stated in the docstring.

<a id="e7"></a>
## DATA (l. 242-249)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `DATA_FOUT_dep`: DATA(RS, crop, "MANN", "Y") before the residues: deposition and mineralisation, kg N per ha.

```gams
DATA(RS,%pacts%,FOUT,%Y%)  = 0;
DATA(RS,%pacts%,"MANN",%Y%) $ DATA(RS,%pacts%,"LEVL",%Y%)
  =  p_nitrBalance(RS,"AtmDep") + p_nitrBalance(RS,"Mineralis");
```

Departures from CAPRI: not stated in the docstring.

<a id="e8"></a>
## DATA (l. 252-271)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `DATA_FOUT_resid`: DATA(RS, crop, FOUT, "Y") of a crop with residues (residFnutPact): the deliveries plus the residues' share of the crop's nutrient, at most 95% of it.

```gams
DATA(RS,residFnutPact,FOUT,%Y%) $ DATA(RS,residFnutPact,"LEVL",%Y%)
       = min( DATA(RS,residFnutPact,FOUT,%Y%)
            + SUM( FOUT_T_N(FOUT,FNUT), DATA(RS,residFnutPact,FNUT,%Y%)
                                      * SUM(PACT_TO_Y(residFnutPact,curRows), p_residRel(RS,curRows,FNUT,%Y%))),
              .95*SUM( FOUT_T_N(FOUT,FNUT), DATA(RS,residFnutPact,FNUT,%Y%)))
                                      ;
```

Departures from CAPRI: not stated in the docstring.

<a id="e9"></a>
## DATA (l. 277-286)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `DATA_FOUT_straw`: DATA(RS, crop, FOUT, "Y") with the straw left on the field (CropResi_IDEAG_NG off).

```gams
$iftheni.Sa3 %CropResi_IDEAG_NG% == off
   DATA(RS,%pacts%,FOUT,%Y%) $ p_dataCopy(RS,"GROF","STRA",%Y%)
    =   DATA(RS,%pacts%,FOUT,%Y%)
          + p_dataCopy(RS,%pacts%,"STRA",%Y%) * 0.001 * p_dataCopy(RS,"LOSF","STRA",%Y%)/p_dataCopy(RS,"GROF","STRA",%Y%)
                                              * SUM( FOUT_T_NC(FOUT,FNUT_COLS), p_dataCopy(RS,FNUT_COLS,"STRA",%Y%));
$endif.Sa3
```

In CAPRI-MOD's notation: DATA(a, f) + STRA_a / 1000 x LOSF(STRA) / GROF(STRA) x c(n, STRA), STRA_a the crop's straw (kg/ha), c(n, STRA) the straw's nutrient content (kg per t).

Departures from CAPRI: not stated in the docstring.

<a id="e10"></a>
## p_technFact (l. 324-335)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `p_technFact_MANN`: p_technFact(RS, crop, "MANN", A): a technology variant's factor on the crop's N deliveries to the soil, after fertned.gms (the factor sim_ini_21730 carries, +-0.2, is the techf.gms factor of every output, before fertned runs in the simulation year).

```gams
p_technFact(RS,%pacts%,"MANN",A) $ (DATA(RS,%pacts%,"MANN",%Y%)
                                        $ DATA(RS,%pacts%,"NITF",%Y%)
                                        $ p_technFact(RS,%pacts%,"LEVL",A)
                                        $ tact(%pacts%))

    = ( (p_technFact(RS,%pacts%,"NITF",A)+1) *
            (DATA(RS,%pacts%,"MANN",%Y%) -p_nitrBalance(RS,"AtmDep")
                                         -p_nitrBalance(RS,"Mineralis"))

           + p_nitrBalance(RS,"AtmDep")
           + p_nitrBalance(RS,"Mineralis") )
                 / DATA(RS,%pacts%,"MANN",%Y%) - 1.;
```

Departures from CAPRI: not stated in the docstring.
