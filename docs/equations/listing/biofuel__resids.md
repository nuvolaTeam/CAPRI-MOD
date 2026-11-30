# biofuel/resids.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/biofuel/resids.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [45-46](#e1) | `Data` | `capri_mod.projection.equations.year_data.residues.DATA_ARES` | ported |
| [69-85](#e2) | `DATA` | `capri_mod.projection.equations.year_data.residues.DATA_NECR_LEVL_1_2` | ported |
| [87-99](#e3) | `Data` | `capri_mod.projection.equations.year_data.residues.DATA_SECG_ARES_bio` | ported |

<a id="e1"></a>
## Data (l. 45-46)

CAPRI-MOD: `capri_mod/projection/equations/year_data/residues.py`, `DATA_ARES`: The member states' crop residues (ARES): per hectare, the main yield times the residue's yield factor (zero for the activities without one), and their gross production over the main activities.

```gams
Data(MS,PACT,"ARES",SCEN) = SUM(PACT_TO_Y(PACT,O), DATA(MS,PACT,O,SCEN)) *  p_residYield(PACT);
Data(MS,"GROF","ARES",SCEN) = SUM(MPACT, DATA(MS,MPACT,"ARES",SCEN)*DATA(MS,MPACT,"LEVL",SCEN))/1000;
```

Departures from CAPRI: none.

<a id="e2"></a>
## DATA (l. 69-85)

CAPRI-MOD: `capri_mod/projection/equations/year_data/residues.py`, `DATA_NECR_LEVL_1_2`: The new energy crops' area for second-generation biofuels (LEVL_1: half the biomass the second generation needs, at the crops' yield, at most 90% of their area) and the rest of their area (LEVL_2); on "CAL" those of "Y", or of "BAS" when the simulation year is the base year (same_year).

```gams
** We assume that Second generation biofuels are propduced 50/50 by agricultural residuals and new energy crops
* That would require new energy crop area (Stored on levl_1)

   DATA(MS,"NECR","LEVL_1",SCEN) = MIN(DATA(MS,"NECR","LEVL",SCEN) *0.9, 0.5*SUM(XXBIOF,Data(MS,"SECG",XXBIOF,SCEN) /p_secgConv(XXBIOF))
                                    / (p_newEnergyCropYield(MS) + p_newEnergyCropYield("REST") $ (NOT p_newEnergyCropYield(MS))));


* the NECR area that is used by other than fuel bioenergy is stored on LEVL_2

  DATA(MS,"NECR","LEVL_2",SCEN) = DATA(MS,"NECR","LEVL",SCEN)-DATA(MS,"NECR","LEVL_1",SCEN);


  DATA(MS,"NECR","LEVL_1","CAL") = DATA(MS,"NECR","LEVL_1","Y")   $ (NOT (CALYEA("BAS") = CALYEA("Y")))
                                 + DATA(MS,"NECR","LEVL_1","BAS") $ (CALYEA("Y") = CALYEA("BAS"));

  DATA(MS,"NECR","LEVL_2","CAL") = DATA(MS,"NECR","LEVL_2","Y")   $ (NOT (CALYEA("BAS") = CALYEA("Y")))
                                 + DATA(MS,"NECR","LEVL_2","BAS") $ (CALYEA("Y") = CALYEA("BAS"));
```

Departures from CAPRI: none.

<a id="e3"></a>
## Data (l. 87-99)

CAPRI-MOD: `capri_mod/projection/equations/year_data/residues.py`, `DATA_SECG_ARES_bio`: The agricultural residues for second-generation biofuels (SECG of ARES): the biomass the second generation needs less the new energy crops' (LEVL_1 at their yield); each biofuel's part from the new energy crops (bioNECR) and from the residues (bioARES).

```gams
** and Agricultural residuals

   Data(MS,"SECG","ARES",SCEN) = SUM(XXBIOF,Data(MS,"SECG",XXBIOF,SCEN) /p_secgConv(XXBIOF))
                                     - DATA(MS,"NECR","LEVL_1",SCEN)*(p_newEnergyCropYield(MS) +
                                                                           p_newEnergyCropYield("REST") $ (NOT p_newEnergyCropYield(MS)));

   DATA(MS,"bioNECR",XXBIOF,SCEN) $ (Data(MS,"SECG","BIOE",SCEN)+Data(MS,"SECG","BIOD",SCEN))
                                  =  DATA(MS,"NECR","LEVL_1",SCEN)*(p_newEnergyCropYield(MS) +
                                                                    p_newEnergyCropYield("REST") $ (NOT p_newEnergyCropYield(MS)))
                                  * Data(MS,"SECG",XXBIOF,SCEN) /(Data(MS,"SECG","BIOE",SCEN)+Data(MS,"SECG","BIOD",SCEN));


   DATA(MS,"bioARES",XXBIOF,SCEN) =  Data(MS,"SECG",XXBIOF,SCEN)- DATA(MS,"bioNECR",XXBIOF,SCEN);
```

Departures from CAPRI: none.
