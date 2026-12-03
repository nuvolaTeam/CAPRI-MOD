# reports/calc_inc_indic.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/calc_inc_indic.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 4 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [30-31](#e1) | `DATA` | `capri_mod.coupling.equations.calc_inc_indic.DATA_TOOU_FOUT` | departure |
| [30-49](#e2) | `DATA` | `capri_mod.coupling.equations.calc_inc_indic.DATA_MGVA` | departure |
| [34-39](#e3) | `p_dataCopy` | `capri_mod.coupling.equations.calc_inc_indic.DATA_TOIN_Y` | departure |
| [41-49](#e4) | `DATA` | `capri_mod.coupling.equations.calc_inc_indic.DATA_MGVA_split` | ported |

<a id="e1"></a>
## DATA (l. 30-31)

CAPRI-MOD: `capri_mod/coupling/equations/calc_inc_indic.py`, `DATA_TOOU_FOUT`: The part of DATA(RU, MPACT, "TOOU", SIMY) of a crop that its residues' nutrients make (EUR per ha): its outputs MANN, MANP, MANK (PACT_TO_O, global/fromimpact/sets.gms l. 2253ff: SWHE.(SWHE, STRA, MANN, MANP, MANK), RAPE.(RAPE, MANN, MANP, MANK) ...) at their unit values. With the straw at zero (KNOWN_ISSUES K211) it is CAPRI's secondary revenue SREV = TOOU - MREV (reports/aggreg_res_data.gms l. 281-282).

```gams
DATA(%regions%,MPACT,"TOOU","%SIMY%")  $ p_dataCopy(%regions%,MPACT,"LEVL","%SIMY%")
  = SUM( PACT_TO_O(MPACT,O), p_dataCopy(%regions%,MPACT,O,"%SIMY%") * p_dataCopy(%regions%,"UVAG",O,"%SIMY%"))   * 0.001;
```

In CAPRI-MOD's notation: TOOU_FOUT_a = sum over FOUT of DATA(a, FOUT) x UVAG(FOUT) / 1000, DATA(a, FOUT) the crop's residues' nutrient per ha at the solution (kg N, P2O5, K2O; the residue deliveries the regional model's nutrient balance takes at the solve's yields, supply/fertilisation.py _npk_spec, RegionalResults.last_fout) and UVAG(FOUT) the member state's unit value at the simulation year (EUR per t; npk_region_2030.csv fout_uvag_eur_t, DATA_UVAG_IO_SIMY of CAPRI's base year value). Checked against CAPRI's 2030 reference (dataOut, a check only): FR24's soft wheat 41.14 x 631.55 + 16.56 x 1,353.57 + 99.35 x 570.25 = 105.05 EUR per ha, its SREV 105.05.

Departures from CAPRI: the mean technology's coefficients (the model's technology mix column carries the residues' difference T1 - T2 on the area moved; CAPRI's DATA(SIMY) weights them, sol_simy.gms l. 377-384), as DATA_TOIN_Y.

<a id="e2"></a>
## DATA (l. 30-49)

CAPRI-MOD: `capri_mod/coupling/equations/calc_inc_indic.py`, `DATA_MGVA`: DATA(RU, MPACT, "MGVA", SIMY) of an activity with a level, per ha or head (EUR): its outputs less its inputs at the solution, valued at the simulation year's unit values, plus its premiums.

```gams
    DATA(%regions%,MPACT,"TOOU","%SIMY%")  $ p_dataCopy(%regions%,MPACT,"LEVL","%SIMY%")
      = SUM( PACT_TO_O(MPACT,O), p_dataCopy(%regions%,MPACT,O,"%SIMY%") * p_dataCopy(%regions%,"UVAG",O,"%SIMY%"))   * 0.001;
    DATA(%regions%,MPACT,"TOOU","Y")   $ DATA(%regions%,MPACT,"LEVL","%SIMY%") = DATA(%regions%,MPACT,"TOOU","%SIMY%");
*
    p_dataCopy(%regions%,"UVAG",I,"%SIMY%")      = DATA(%regions%,"UVAG",I,"%SIMY%");
    p_dataCopy(%regions%,MPACT,I,"%SIMY%")       = DATA(%regions%,MPACT,I,"%SIMY%");
    DATA(%regions%,MPACT,"TOIN","%SIMY%") $ p_DataCopy(%regions%,MPACT,"LEVL","%SIMY%")
      =  SUM( PACT_TO_I(MPACT,I) $ p_DataCopy(%regions%,MPACT,I,"%SIMY%"),
             p_DataCopy(%regions%,MPACT,I,"%SIMY%") * p_DataCopy(%regions%,"UVAG",I,"%SIMY%")) * 0.001;
    DATA(%regions%,MPACT,"TOIN","Y")   $ DATA(%regions%,MPACT,"LEVL","%SIMY%") = DATA(%regions%,MPACT,"TOIN","%SIMY%");
*
    DATA(%regions%,MPACT,"GVAP","%SIMY%") $ DATA(%regions%,MPACT,"LEVL","%SIMY%")
      =  DATA(%regions%,MPACT,"TOOU","%SIMY%")   - DATA(%regions%,MPACT,"TOIN","%SIMY%");
    DATA(%regions%,MPACT,"GVAP","Y")   $ DATA(%regions%,MPACT,"LEVL","%SIMY%") = DATA(%regions%,MPACT,"GVAP","%SIMY%");
*
*   ---- modified gross value added
*
    DATA(%regions%,MPACT,"MGVA","%SIMY%") $ DATA(%regions%,MPACT,"LEVL","%SIMY%")
       =  DATA(%regions%,MPACT,"GVAP","%SIMY%") + DATA(%regions%,MPACT,"PRME","%SIMY%");
    DATA(%regions%,MPACT,"MGVA","Y")   $ DATA(%regions%,MPACT,"LEVL","%SIMY%") = DATA(%regions%,MPACT,"MGVA","%SIMY%");
```

In CAPRI-MOD's notation: MGVA_a = TOOU_a - TOIN_a + PRME_a. The model's form: the activity's linear margin r_a (supply_module._compute_net_revenues, LINEAR_netRevenue: revenue - input cost + premium per unit, at the solve's prices) less the change of its feed, the solved ration per unit at its report prices FEED_sol against the feed value per unit the margin carries FEED_lin (CAPRI's TOIN takes the solution's feed, sol_simy.gms l. 254-257), and, for a crop at the simulation year, less the change of its other inputs, CAPRI's TOIN at the year's coefficients TOIN_Y (DATA_TOIN_Y) against the base cost the margin carries TOIN_lin, and, for a crop, plus its residues' nutrients, the outputs MANN, MANP, MANK of its TOOU that its margin does not hold (TOOU_FOUT, DATA_TOOU_FOUT), and, for a fodder crop, its fodder output at CAPRI's UVAG(FODDO) (TOOU_FODDO: YILD x DATA_UVAG_FODDO, sol_simy.py) in place of the output its margin carries at its producer price (REV_lin_FODDO; KNOWN_ISSUES K213), and, for a crop with straw, its straw at CAPRI's UVAG(STRA), which its margin does not hold (TOOU_STRA: STRA x DATA_UVAG_FODDO of the straw balance's dual; KNOWN_ISSUES K211):

Departures from CAPRI: the activity's outputs, inputs and premiums are not kept item by item, so TOOU, TOIN and GVAP are not computed apart; the mitigation options' cost and revenue, which sol_simy.gms l. 1471-1473 put in the activities' TOIN and TOOU (mitiI, mitiO), are booked at the region (coupling/equations/sol_simy.py DATA_AGGT_MGVA), since the model has several of them per region only (the fertiliser options, urea substitution, the winter cover: capri_mod/income/mitigation_items.py); the region's total is the same (register DEP-54).

<a id="e3"></a>
## p_dataCopy (l. 34-39)

CAPRI-MOD: `capri_mod/coupling/equations/calc_inc_indic.py`, `DATA_TOIN_Y`: DATA(RU, MPACT, "TOIN", SIMY) of a crop at the simulation year's coefficients (EUR per ha): its directly yield-dependent inputs at the year's coefficients (capmod/define_inputs.gms) at the simulation year's UVAG, with the input-saving progress TF_I, plus its fertilisers' need at their unit value.

```gams
p_dataCopy(%regions%,"UVAG",I,"%SIMY%")      = DATA(%regions%,"UVAG",I,"%SIMY%");
p_dataCopy(%regions%,MPACT,I,"%SIMY%")       = DATA(%regions%,MPACT,I,"%SIMY%");
DATA(%regions%,MPACT,"TOIN","%SIMY%") $ p_DataCopy(%regions%,MPACT,"LEVL","%SIMY%")
  =  SUM( PACT_TO_I(MPACT,I) $ p_DataCopy(%regions%,MPACT,I,"%SIMY%"),
         p_DataCopy(%regions%,MPACT,I,"%SIMY%") * p_DataCopy(%regions%,"UVAG",I,"%SIMY%")) * 0.001;
DATA(%regions%,MPACT,"TOIN","Y")   $ DATA(%regions%,MPACT,"LEVL","%SIMY%") = DATA(%regions%,MPACT,"TOIN","%SIMY%");
```

In CAPRI-MOD's notation: TOIN_a = TF_I x sum_IY DATA_I(BAS) (1 - f + f G) UVAG_I + sum_FNUT n_FNUT UVAG_FNUT / 1000; iy_uvag the first sum before TF_I (input_coefs_2030.csv iy_uvag_eur_ha, tools/build/build_input_coefs_2030.py, in the model's money), need_kg_ha and uvag_fnut per nutrient (CAPRI's 2030 need per crop and the member state's UVAG of the nutrient, EUR per t; capri_mod/fert/npk.py). Checked against CAPRI's 2030 reference (dataOut TOIN at the solution, a check only): Denmark's soft wheat 1,761.2 against 1,764.8 EUR/ha and rapeseed 2,188.2 against 2,188.4 in CAPRI's 2030 money.

Departures from CAPRI: the year's coefficients of the mean technology (CAPRI's DATA(SIMY) weights them with the technology mix, sol_simy.gms l. 377-384; the model's mix column carries the difference T1 - T2 in its margin); WIRR (irrigation water, the water module off) not valued.

<a id="e4"></a>
## DATA (l. 41-49)

CAPRI-MOD: `capri_mod/coupling/equations/calc_inc_indic.py`, `DATA_MGVA_split`: sum_m E_mk DATA(RU, m, "MGVA", SIMY) of a split column k of CAPRI's cattle activities (EUR per head or stall moved) without the members' feed: what the region's MGVA gains per head the column moves from one CAPRI activity to another, its feed apart (DEP-9's E3; capri_mod/income/split_income.py).

```gams
    DATA(%regions%,MPACT,"GVAP","%SIMY%") $ DATA(%regions%,MPACT,"LEVL","%SIMY%")
      =  DATA(%regions%,MPACT,"TOOU","%SIMY%")   - DATA(%regions%,MPACT,"TOIN","%SIMY%");
    DATA(%regions%,MPACT,"GVAP","Y")   $ DATA(%regions%,MPACT,"LEVL","%SIMY%") = DATA(%regions%,MPACT,"GVAP","%SIMY%");
*
*   ---- modified gross value added
*
    DATA(%regions%,MPACT,"MGVA","%SIMY%") $ DATA(%regions%,MPACT,"LEVL","%SIMY%")
       =  DATA(%regions%,MPACT,"GVAP","%SIMY%") + DATA(%regions%,MPACT,"PRME","%SIMY%");
    DATA(%regions%,MPACT,"MGVA","Y")   $ DATA(%regions%,MPACT,"LEVL","%SIMY%") = DATA(%regions%,MPACT,"MGVA","%SIMY%");
```

In CAPRI-MOD's notation: the members m of a model animal, x_m = s_m X + sum_k E_mk z_k (supply/livestock.py; E_mk = +1 for the activity column k moves heads to, -1 for the one it takes them from), and per head moved I_k = sum_m E_mk I_m for CAPRI's items I = TOOU, YANI, RESTI and PRME, an animal's TOIN being FEEDS + YANI + RESTI (reports/ rep_sets.gms CROWS: the feed, the young animals bought, the rest but fertiliser, young animals and feed):

Departures from CAPRI: none in the sum (CAPRI computes each member's MGVA, the model the members' differences on the split columns).
