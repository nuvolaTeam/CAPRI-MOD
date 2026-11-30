# captrd/expert_support.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/expert_support.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 90 quoted blocks, 0 of them equations; 4 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [53](#e1) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_NTRD_FRMI` | ported |
| [54](#e2) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_NTRD_FRMI_trustlevl` | ported |
| [70-71](#e3) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_uvag_suga` | ported |
| [72-73](#e4) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_uvag_trustlevl` | ported |
| [83-84](#e5) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_uvag_sugb` | ported |
| [85-86](#e6) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_uvag_trustlevl` | ported |
| [90](#e7) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance` | ported |
| [91](#e8) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance` | ported |
| [92](#e9) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance` | ported |
| [93](#e10) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance` | ported |
| [94](#e11) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance` | ported |
| [95](#e12) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance` | ported |
| [97](#e13) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance_trustLevl` | ported |
| [98](#e14) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance_trustLevl` | ported |
| [99](#e15) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance_trustLevl` | ported |
| [100](#e16) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance_trustLevl` | ported |
| [101](#e17) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance_trustLevl` | ported |
| [102](#e18) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_sugar_balance_trustLevl` | ported |
| [164-165](#e19) | `p_nutrientEU` | `capri_mod.pipeline.captrd.equations.expert_support.p_nutrientEU_mean` | departure |
| [166](#e20) | `p_nutrientEU` | `capri_mod.pipeline.captrd.equations.expert_support.p_nutrientEU_EU` | ported |
| [168-169](#e21) | `p_nutrientEU` | `capri_mod.pipeline.captrd.equations.expert_support.p_nutrientEU_mean` | departure |
| [170](#e22) | `p_nutrientEU` | `capri_mod.pipeline.captrd.equations.expert_support.p_nutrientEU_EU` | ported |
| [172-173](#e23) | `p_nutrientEU` | `capri_mod.pipeline.captrd.equations.expert_support.p_nutrientEU_increase` | ported |
| [175-189](#e24) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_INCE` | ported |
| [191-192](#e25) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_INCE_trustLevl` | ported |
| [208-217](#e26) | `P_Result` | `capri_mod.pipeline.captrd.equations.expert_support.P_Result_PRCI_MAIZ_DGAgri1` | ported |
| [222](#e27) | `p_coefHFCS` | `capri_mod.pipeline.captrd.equations.expert_support.p_coefHFCS_PROD` | ported |
| [224-235](#e28) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_PRCI_MAIZ` | departure |
| [237-248](#e29) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_PRCI_MAIZ` | departure |
| [250-251](#e30) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_PRCI_MAIZ_trustLevl` | ported |
| [258-260](#e31) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_INDM_MAIZ` | ported |
| [265-266](#e32) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_INDM_MAIZ_trustLevl` | ported |
| [310-312](#e33) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_from_Support` | ported |
| [314-316](#e34) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_UAAR_TRustlevl` | ported |
| [319-321](#e35) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_from_Support` | ported |
| [323-325](#e36) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_SLGW_TRustlevl` | ported |
| [332-334](#e37) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_from_Support` | ported |
| [336-338](#e38) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_SGMI_TRustlevl` | ported |
| [387](#e39) | `p_nrCows` | `capri_mod.pipeline.captrd.equations.expert_support.p_dairy_BASM` | ported |
| [388-393](#e40) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_dairy` | ported |
| [396](#e41) | `p_CowMilkProd` | `capri_mod.pipeline.captrd.equations.expert_support.p_dairy_BASM` | ported |
| [397-402](#e42) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_dairy` | ported |
| [406-411](#e43) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_EAAG_COMI` | ported |
| [414](#e44) | `p_milkDeliveries` | `capri_mod.pipeline.captrd.equations.expert_support.p_dairy_BASM` | ported |
| [415-420](#e45) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_dairy` | ported |
| [424](#e46) | `p_dairyCowYield` | `capri_mod.pipeline.captrd.equations.expert_support.p_dairyCowYield_PL` | ported |
| [425](#e47) | `p_dairyCowYield` | `capri_mod.pipeline.captrd.equations.expert_support.p_dairy_BASM` | ported |
| [426-430](#e48) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_dairy` | ported |
| [439-440](#e49) | `p_exTrapMinMax` | `capri_mod.pipeline.captrd.equations.expert_support.p_exTrapMinMax` | ported |
| [443-450](#e50) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_grate` | ported |
| [456-471](#e51) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_grate_yield` | ported |
| [480-486](#e52) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_grate_recent` | ported |
| [494-501](#e53) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_grate_EUSubAgg` | ported |
| [505-512](#e54) | `P_Result` | `capri_mod.pipeline.captrd.equations.expert_support.P_Result_grate_DGAgri` | ported |
| [516-520](#e55) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_grate_DGAgri` | ported |
| [523-529](#e56) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_grate_scaled` | ported |
| [533-537](#e57) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_EUSubAgg` | ported |
| [539-543](#e58) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_EUSubAgg` | ported |
| [551](#e59) | `p_maxmin` | `capri_mod.pipeline.captrd.equations.expert_support.p_maxmin_IR` | ported |
| [553](#e60) | `p_maxmin` | `capri_mod.pipeline.captrd.equations.expert_support.p_maxmin_BL4` | ported |
| [557](#e61) | `p_maxmin` | `capri_mod.pipeline.captrd.equations.expert_support.p_maxmin_EU13_comi` | ported |
| [559](#e62) | `p_maxmin` | `capri_mod.pipeline.captrd.equations.expert_support.p_maxmin_EU13_levl` | ported |
| [561](#e63) | `p_maxmin` | `capri_mod.pipeline.captrd.equations.expert_support.p_maxmin_EU14_comi` | ported |
| [563](#e64) | `p_maxmin` | `capri_mod.pipeline.captrd.equations.expert_support.p_maxmin_EU14_levl` | ported |
| [565](#e65) | `p_maxmin` | `capri_mod.pipeline.captrd.equations.expert_support.p_maxmin_DK_levl` | ported |
| [568-580](#e66) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_gpar` | ported |
| [585-597](#e67) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_extrap` | ported |
| [600-601](#e68) | `p_exTrapMinMax` | `capri_mod.pipeline.captrd.equations.expert_support.p_exTrapMinMax` | ported |
| [606-609](#e69) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_GROF_COMI` | ported |
| [618](#e70) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_expost` | ported |
| [619-621](#e71) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_expost` | ported |
| [624-630](#e72) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_EU_yield` | ported |
| [632-638](#e73) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_EU_yield` | ported |
| [641-644](#e74) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_EU_sum` | ported |
| [646-649](#e75) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_EU_sum` | ported |
| [652-655](#e76) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_EU_sum` | ported |
| [657-660](#e77) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.P_expertSupprt_EU_sum` | ported |
| [668-674](#e78) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_DOMM_PRCM_COMI` | ported |
| [679-683](#e79) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_MAPR_MILK` | ported |
| [687-707](#e80) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_dairy_Trustlevl` | ported |
| [710](#e81) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_EXPE_Trustlevl` | ported |
| [719-720](#e82) | `P_Result` | `capri_mod.pipeline.captrd.equations.expert_support.P_Result_share_COMI` | ported |
| [731-732](#e83) | `P_Result` | `capri_mod.pipeline.captrd.equations.expert_support.P_Result_share_COMI` | ported |
| [735-739](#e84) | `P_Result` | `capri_mod.pipeline.captrd.equations.expert_support.P_Result_share_COMI_MS` | ported |
| [742-744](#e85) | `P_Result` | `capri_mod.pipeline.captrd.equations.expert_support.P_Result_share_COMI_kept` | ported |
| [747-748](#e86) | `P_Result` | `capri_mod.pipeline.captrd.equations.expert_support.P_Result_share_COMI` | ported |
| [752-755](#e87) | `P_Result` | `capri_mod.pipeline.captrd.equations.expert_support.P_Result_share_COMI_kept` | ported |
| [794-808](#e88) | `P_Result` | `capri_mod.pipeline.captrd.equations.expert_support.P_Result_support_herd_floor` | ported |
| [817-823](#e89) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_TOOU` | ported |
| [826-834](#e90) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.expert_support.p_ExpertSupprt_TOOU_trustLevl` | ported |

<a id="e1"></a>
## p_ExpertSupprt (l. 53)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_NTRD_FRMI`: p_ExpertSupprt(MS, "NTRD", "FRMI", exAnte, "ABSOLUTE").

```gams
p_ExpertSupprt(MS,"NTRD","FRMI",exAnte,"ABSOLUTE")  = 0.1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e2"></a>
## p_ExpertSupprt (l. 54)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_NTRD_FRMI_trustlevl`: p_ExpertSupprt(MS, "NTRD", "FRMI", exAnte, "trustlevl").

```gams
p_ExpertSupprt(MS,"NTRD","FRMI",exAnte,"trustlevl") = 10.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e3"></a>
## p_ExpertSupprt (l. 70-71)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_uvag_suga`: p_ExpertSupprt(ms, "uvag", "suga", years, "absolute") of the EU's member states from 2009: white sugar's price.

```gams
p_ExpertSupprt(ms,"uvag","suga",years,"absolute")   $ (exAnte(years) and (calyea(years) ge calyea("2009")))
                                                   = 404.4;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e4"></a>
## p_ExpertSupprt (l. 72-73)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_uvag_trustlevl`: p_ExpertSupprt(ms, "uvag", "suga" / "sugb", years, "trustlevl") from 2009.

```gams
p_ExpertSupprt(ms,"uvag","suga",years,"trustlevl")  $ (exAnte(years) and (calyea(years) ge calyea("2009")))
                                                   = 10;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e5"></a>
## p_ExpertSupprt (l. 83-84)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_uvag_sugb`: p_ExpertSupprt(ms, "uvag", "sugb", years, "absolute") from 2009: the beet price plus the molasses' value at half its price.

```gams
p_ExpertSupprt(ms,"uvag","sugb",years,"absolute")   $ (exAnte(years) and (calyea(years) ge calyea("2009")))
                                                   = 26.29 + 75.94 * p_result(ms,"PRCY","MOLA",years,"support") * 0.5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e6"></a>
## p_ExpertSupprt (l. 85-86)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_uvag_trustlevl`: p_ExpertSupprt(ms, "uvag", "suga" / "sugb", years, "trustlevl") from 2009.

```gams
p_ExpertSupprt(ms,"uvag","sugb",years,"trustLevl")  $ (exAnte(years) and (calyea(years) ge calyea("2009")))
                                                   = 10;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e7"></a>
## p_ExpertSupprt (l. 90)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance`: p_ExpertSupprt(ms, IMPT / FEDM / LOSM / EXPT .SUGB, FEDM / LOSM .SUGA, exante, "absolute"): BASM, where the demand (production for EXPT) has one.

```gams
p_ExpertSupprt(ms,"impt","sugb",exante,"absolute") $ p_result(MS,"domm","sugb",exAnte,"BASM") = p_result(MS,"impt","sugb",exAnte,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e8"></a>
## p_ExpertSupprt (l. 91)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance`: p_ExpertSupprt(ms, IMPT / FEDM / LOSM / EXPT .SUGB, FEDM / LOSM .SUGA, exante, "absolute"): BASM, where the demand (production for EXPT) has one.

```gams
p_ExpertSupprt(ms,"fedm","sugb",exante,"absolute") $ p_result(MS,"domm","sugb",exAnte,"BASM") = p_result(MS,"fedm","sugb",exAnte,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e9"></a>
## p_ExpertSupprt (l. 92)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance`: p_ExpertSupprt(ms, IMPT / FEDM / LOSM / EXPT .SUGB, FEDM / LOSM .SUGA, exante, "absolute"): BASM, where the demand (production for EXPT) has one.

```gams
p_ExpertSupprt(ms,"losm","sugb",exante,"absolute") $ p_result(MS,"domm","sugb",exAnte,"BASM") = p_result(MS,"losm","sugb",exAnte,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e10"></a>
## p_ExpertSupprt (l. 93)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance`: p_ExpertSupprt(ms, IMPT / FEDM / LOSM / EXPT .SUGB, FEDM / LOSM .SUGA, exante, "absolute"): BASM, where the demand (production for EXPT) has one.

```gams
p_ExpertSupprt(ms,"expt","sugb",exante,"absolute") $ p_result(MS,"grof","sugb",exAnte,"BASM") = p_result(MS,"expt","sugb",exAnte,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e11"></a>
## p_ExpertSupprt (l. 94)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance`: p_ExpertSupprt(ms, IMPT / FEDM / LOSM / EXPT .SUGB, FEDM / LOSM .SUGA, exante, "absolute"): BASM, where the demand (production for EXPT) has one.

```gams
p_ExpertSupprt(ms,"fedm","suga",exante,"absolute") $ p_result(MS,"domm","suga",exAnte,"BASM") = p_result(MS,"fedm","suga",exAnte,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e12"></a>
## p_ExpertSupprt (l. 95)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance`: p_ExpertSupprt(ms, IMPT / FEDM / LOSM / EXPT .SUGB, FEDM / LOSM .SUGA, exante, "absolute"): BASM, where the demand (production for EXPT) has one.

```gams
p_ExpertSupprt(ms,"losm","suga",exante,"absolute") $ p_result(MS,"domm","suga",exAnte,"BASM") = p_result(MS,"losm","suga",exAnte,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e13"></a>
## p_ExpertSupprt (l. 97)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance_trustLevl`: p_ExpertSupprt(ms, ., "sugb" / "suga", ExAnte, "trustLevl") of the sugar balance positions.

```gams
p_ExpertSupprt(ms,"IMPT","sugb",ExAnte,"trustLevl") $ p_ExpertSupprt(ms,"IMPT","sugb",exante,"absolute") = 8;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e14"></a>
## p_ExpertSupprt (l. 98)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance_trustLevl`: p_ExpertSupprt(ms, ., "sugb" / "suga", ExAnte, "trustLevl") of the sugar balance positions.

```gams
p_ExpertSupprt(ms,"FEDM","sugb",ExAnte,"trustLevl") $ p_ExpertSupprt(ms,"FEDM","sugb",exante,"absolute") = 8;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e15"></a>
## p_ExpertSupprt (l. 99)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance_trustLevl`: p_ExpertSupprt(ms, ., "sugb" / "suga", ExAnte, "trustLevl") of the sugar balance positions.

```gams
p_ExpertSupprt(ms,"LOSM","sugb",ExAnte,"trustLevl") $ p_ExpertSupprt(ms,"LOSM","sugb",exante,"absolute") = 8;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e16"></a>
## p_ExpertSupprt (l. 100)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance_trustLevl`: p_ExpertSupprt(ms, ., "sugb" / "suga", ExAnte, "trustLevl") of the sugar balance positions.

```gams
p_ExpertSupprt(ms,"EXPT","sugb",ExAnte,"trustLevl") $ p_ExpertSupprt(ms,"EXPT","sugb",exante,"absolute") = 8;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e17"></a>
## p_ExpertSupprt (l. 101)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance_trustLevl`: p_ExpertSupprt(ms, ., "sugb" / "suga", ExAnte, "trustLevl") of the sugar balance positions.

```gams
p_ExpertSupprt(ms,"FEDM","suga",ExAnte,"trustLevl") $ p_ExpertSupprt(ms,"FEDM","suga",exante,"absolute") = 8;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e18"></a>
## p_ExpertSupprt (l. 102)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_sugar_balance_trustLevl`: p_ExpertSupprt(ms, ., "sugb" / "suga", ExAnte, "trustLevl") of the sugar balance positions.

```gams
p_ExpertSupprt(ms,"LOSM","suga",ExAnte,"trustLevl") $ p_ExpertSupprt(ms,"LOSM","suga",exante,"absolute") = 8;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e19"></a>
## p_nutrientEU (l. 164-165)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_nutrientEU_mean`: p_nutrientEU(MS, ncnc, "mean00" / "mean10"): the mean over the three years around 2000 (2010) with a value.

```gams
p_nutrientEU(MS,ncnc,"mean00")   = sum(simyy $ (abs(OrdT(simyy)-OrdT("2000")) le 1),p_nutrientEU(MS,ncnc,simyy) )
                                 / sum(simyy $ ((abs(OrdT(simyy)-OrdT("2000")) le 1) $ p_nutrientEU(MS,ncnc,simyy)),1);
```

Departures from CAPRI: GAMS divides by zero where no year has a value (UNDF), the port gives 0; the loops in the caller (expert_rules.rules).

<a id="e20"></a>
## p_nutrientEU (l. 166)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_nutrientEU_EU`: p_nutrientEU("EU", ncnc, "mean00" / "mean10"): the member states' means summed over card(ms).

```gams
p_nutrientEU("EU",ncnc,"mean00") = sum(ms,p_nutrientEU(MS,ncnc,"mean00"))/card(ms);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e21"></a>
## p_nutrientEU (l. 168-169)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_nutrientEU_mean`: p_nutrientEU(MS, ncnc, "mean00" / "mean10"): the mean over the three years around 2000 (2010) with a value.

```gams
p_nutrientEU(MS,ncnc,"mean10")   = sum(simyy $ (abs(OrdT(simyy)-OrdT("2010")) le 1),p_nutrientEU(MS,ncnc,simyy) )
                                 / sum(simyy $ ((abs(OrdT(simyy)-OrdT("2010")) le 1) $ p_nutrientEU(MS,ncnc,simyy)),1);
```

Departures from CAPRI: GAMS divides by zero where no year has a value (UNDF), the port gives 0; the loops in the caller (expert_rules.rules).

<a id="e22"></a>
## p_nutrientEU (l. 170)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_nutrientEU_EU`: p_nutrientEU("EU", ncnc, "mean00" / "mean10"): the member states' means summed over card(ms).

```gams
p_nutrientEU("EU",ncnc,"mean10") = sum(ms,p_nutrientEU(MS,ncnc,"mean10"))/card(ms);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e23"></a>
## p_nutrientEU (l. 172-173)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_nutrientEU_increase`: p_nutrientEU(rmall, ncnc, "increase"): the yearly increase from 2000 to 2010.

```gams
p_nutrientEU(rmall,ncnc,"increase") $ p_nutrientEU(rmall,ncnc,"mean00")
= (p_nutrientEU(rmall,ncnc,"mean10")-p_nutrientEU(rmall,ncnc,"mean00"))/10;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e24"></a>
## p_ExpertSupprt (l. 175-189)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_INCE`: p_ExpertSupprt(MS, NCNC, "INCE", ExAnte, "Absolute"): BASM plus the EU's yearly increase, declining linearly to half by 2050, larger below the EU mean (convergence factor 4).

```gams
  p_ExpertSupprt(MS,NCNC,"INCE",ExAnte,"Absolute") $ (  P_Result(MS,NCNC,"INCE",ExAnte,"BASM") )
*
     = P_Result(MS,NCNC,"INCE",ExAnte,"BASM")
     + p_nutrientEU("EU",NCNC,"increase") * (min(ordT("2050"),ordT(ExAnte))-ordT("BAS"))
*      Modification #1 assumes that annual increase declines to zero towards 2050. As we assume linear growth and
*      linear decline of this annual growth, the average growth may be computed as an unweighted average of the initial
*      growth and the final growth in some selected year, acknowledging the decline of growth by 100% towards 2050:
*      avgIncrease = [p_nutrientEU("EU",increase)+p_nutrientEU("EU",increase)*(1-1*(ordT(ExAnte)-ordT("BAS"))/(ordT("2050")-ordT("BAS"))]/2
*                  = p_nutrientEU("EU",increase)*[.5 + .5*(1-1*(ordT(ExAnte)-ordT("BAS"))/(ordT("2050")-ordT("BAS"))]
*                  = p_nutrientEU("EU",increase)*[1 -0.5*(ordT(ExAnte)-ordT("BAS"))/(ordT("2050")-ordT("BAS"))] =>
     * (1 -0.5*(min(ordT("2050"),ordT(ExAnte))-ordT("BAS"))/(ordT("2050")-ordT("BAS")))
*      Modification #2 assumes convergence of diets with a convergence factor of 4 => an MS with more than 25% above the EU avg
*      would not grow at all anymore
     * (1+ 4 * (p_nutrientEU("EU",NCNC,"mean10")-P_Result(MS,NCNC,"INCE",ExAnte,"BASM"))
              / p_nutrientEU("EU",NCNC,"mean10"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e25"></a>
## p_ExpertSupprt (l. 191-192)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_INCE_trustLevl`: p_ExpertSupprt(MS, NCNC, "INCE", ExAnte, "trustLevl"): 10, fat 7.

```gams
p_ExpertSupprt(MS,NCNC,"INCE",ExAnte,"trustLevl") $ p_ExpertSupprt(MS,NCNC,"INCE",ExAnte,"Absolute")
   = 10 - 3 $ sameas(NCNC,"N_FAT");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e26"></a>
## P_Result (l. 208-217)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_Result_PRCI_MAIZ_DGAgri1`: P_Result(RMall, "PRCI", "MAIZ", ExAnte, "DGAgri1"): the maize processed to isoglucose, from DG AGRI's sugar consumption, HFCS's share of sweeteners (HCOS) and its self-sufficiency (S1COM).

```gams
  P_Result(RMall,"PRCI","MAIZ",ExAnte,"DGAgri1") $ (sum(sameas(ms,RMall),1) or sum(sameas(curEuropAgg,RMall),1))
*     => sugar in HFCS units
     = P_Result(RMall,"HCOM","SUGA",ExAnte,"DGAgri1")*p_coefHFCS('SUGA')
*     => HFCS consumed
     * P_Result(RMall,"HCOS","HFCS",ExAnte,"DGAgri")/(1-P_Result(RMall,"HCOS","HFCS",ExAnte,"DGAgri"))
*     => HFCS produced follows from self sufficiency ratio in Aglink
     * P_Result(RMall,"S1COM","HFCS",ExAnte,"DGAgri")
*     => MAIZ needed
     / p_coefHFCS('MAIZ')
     ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e27"></a>
## p_coefHFCS (l. 222)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_coefHFCS_PROD`: p_coefHFCS('PROD'): the share of isoglucose allocated by maize production (the rest by sugar consumption).

```gams
p_coefHFCS('PROD') = .5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e28"></a>
## p_ExpertSupprt (l. 224-235)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_PRCI_MAIZ`: p_ExpertSupprt(MS, "PRCI", "MAIZ", ExAnte, "Absolute"): the aggregates' DGAgri1 shared by maize production and sugar consumption (BAST, else BASM).

```gams
p_ExpertSupprt(MS,"PRCI","MAIZ",ExAnte,"Absolute") $ ((  P_Result(MS,"GROF","MAIZ",ExAnte,"BAST")
                                                       or P_Result(MS,"HCOM","SUGA",ExAnte,"BAST"))
                                                     $ sum(MS_TO_RMSAGG(MS,CurEuropAgg),1))

   = SUM(MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(CurEuropAgg,"PRCI","MAIZ",ExAnte,"DGAgri1"))
   * (  p_coefHFCS('PROD')
      * P_Result(MS,"GROF","MAIZ",ExAnte,"BAST")
      / sum(MS_TO_RMSAGG(MS1,CurEuropAgg) $ MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(MS1,"GROF","MAIZ",ExAnte,"BAST"))
     + (1-p_coefHFCS('PROD'))
      * P_Result(MS,"HCOM","SUGA",ExAnte,"BAST")
      / sum(MS_TO_RMSAGG(MS1,CurEuropAgg) $ MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(MS1,"HCOM","SUGA",ExAnte,"BAST")))
    ;
```

Departures from CAPRI: GAMS divides by zero where the peers' sum is zero (UNDF), the port takes the share as 0; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e29"></a>
## p_ExpertSupprt (l. 237-248)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_PRCI_MAIZ`: p_ExpertSupprt(MS, "PRCI", "MAIZ", ExAnte, "Absolute"): the aggregates' DGAgri1 shared by maize production and sugar consumption (BAST, else BASM).

```gams
p_ExpertSupprt(MS,"PRCI","MAIZ",ExAnte,"Absolute") $ (  (not p_ExpertSupprt(MS,"PRCI","MAIZ",ExAnte,"Absolute") )
                                                     $  (  P_Result(MS,"GROF","MAIZ",ExAnte,"BASM")
                                                        or P_Result(MS,"HCOM","SUGA",ExAnte,"BASM"))
                                                     $ sum(MS_TO_RMSAGG(MS,CurEuropAgg),1))
   = SUM(MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(CurEuropAgg,"PRCI","MAIZ",ExAnte,"DGAgri1"))
   * (  p_coefHFCS('PROD')
      * P_Result(MS,"GROF","MAIZ",ExAnte,"BASM")
      / sum(MS_TO_RMSAGG(MS1,CurEuropAgg) $ MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(MS1,"GROF","MAIZ",ExAnte,"BASM"))
     + (1-p_coefHFCS('PROD'))
      * P_Result(MS,"HCOM","SUGA",ExAnte,"BASM")
      / sum(MS_TO_RMSAGG(MS1,CurEuropAgg) $ MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(MS1,"HCOM","SUGA",ExAnte,"BASM")))
    ;
```

Departures from CAPRI: GAMS divides by zero where the peers' sum is zero (UNDF), the port takes the share as 0; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e30"></a>
## p_ExpertSupprt (l. 250-251)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_PRCI_MAIZ_trustLevl`: p_ExpertSupprt(MS, "PRCI", "MAIZ", ExAnte, "trustLevl").

```gams
p_ExpertSupprt(MS,"PRCI","MAIZ",ExAnte,"trustLevl") $ p_ExpertSupprt(MS,"PRCI","MAIZ",ExAnte,"Absolute")
    = 9.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e31"></a>
## p_ExpertSupprt (l. 258-260)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_INDM_MAIZ`: p_ExpertSupprt(MS, "INDM", "MAIZ", ExAnte, "Absolute") without a support: 1.05 x PRCI.MAIZ.

```gams
p_ExpertSupprt(MS,"INDM","MAIZ",ExAnte,"Absolute") $ (  p_ExpertSupprt(MS,"PRCI","MAIZ",ExAnte,"Absolute")
                                                     $  (not P_Result(MS,"INDM","MAIZ",ExAnte,"support")))
  = 1.05* p_ExpertSupprt(MS,"PRCI","MAIZ",ExAnte,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e32"></a>
## p_ExpertSupprt (l. 265-266)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_INDM_MAIZ_trustLevl`: p_ExpertSupprt(MS, "INDM", "MAIZ", ExAnte, "trustLevl").

```gams
p_ExpertSupprt(MS,"INDM","MAIZ",ExAnte,"trustLevl") $ p_ExpertSupprt(MS,"INDM","MAIZ",ExAnte,"Absolute")
    = 5.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e33"></a>
## p_ExpertSupprt (l. 310-312)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_from_Support`: p_ExpertSupprt(MS, "UAAR" .LEVL / breedAct .SLGW / "SHGM" .SGMI, ExAnte, "Absolute") without one: the support.

```gams
p_ExpertSupprt(MS,"UAAR","LEVL",ExAnte,"Absolute")
                          $  (NOT   p_ExpertSupprt(MS,"UAAR","LEVL",ExAnte,"Absolute"))
     = P_Result(MS,"UAAR","LEVL",ExAnte,"Support") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e34"></a>
## p_ExpertSupprt (l. 314-316)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_UAAR_TRustlevl`: p_ExpertSupprt(MS, "UAAR", "LEVL", ExAnte, "TRustlevl") without one.

```gams
p_ExpertSupprt(MS,"UAAR","LEVL",ExAnte,"TRustlevl") $  (  p_ExpertSupprt(MS,"UAAR","LEVL",ExAnte,"Absolute")
                                                        $ (NOT p_ExpertSupprt(MS,"UAAR","LEVL",ExAnte,"TRustlevl")))
     = 10;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e35"></a>
## p_ExpertSupprt (l. 319-321)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_from_Support`: p_ExpertSupprt(MS, "UAAR" .LEVL / breedAct .SLGW / "SHGM" .SGMI, ExAnte, "Absolute") without one: the support.

```gams
p_ExpertSupprt(MS,breedAct,"SLGW",ExAnte,"Absolute")
                          $  (NOT   p_ExpertSupprt(MS,breedAct,"SLGW",ExAnte,"Absolute"))
    = P_Result(MS,breedAct,"SLGW",ExAnte,"Support") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e36"></a>
## p_ExpertSupprt (l. 323-325)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_SLGW_TRustlevl`: p_ExpertSupprt(MS, breedAct, "SLGW", ExAnte, "TRustlevl") without one.

```gams
p_ExpertSupprt(MS,breedAct,"SLGW",ExAnte,"TRustlevl") $  (  p_ExpertSupprt(MS,breedAct,"SLGW",ExAnte,"Absolute")
                                                        $ (NOT p_ExpertSupprt(MS,breedAct,"SLGW",ExAnte,"TRustlevl")))
    = 8;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e37"></a>
## p_ExpertSupprt (l. 332-334)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_from_Support`: p_ExpertSupprt(MS, "UAAR" .LEVL / breedAct .SLGW / "SHGM" .SGMI, ExAnte, "Absolute") without one: the support.

```gams
p_ExpertSupprt(MS,"SHGM","SGMI",ExAnte,"Absolute")
                          $  (NOT   p_ExpertSupprt(MS,"SHGM","SGMI",ExAnte,"Absolute"))
    = P_Result(MS,"SHGM","SGMI",ExAnte,"Support") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e38"></a>
## p_ExpertSupprt (l. 336-338)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_SGMI_TRustlevl`: p_ExpertSupprt(MS, "SHGM", "SGMI", ExAnte, "TRustlevl") without one.

```gams
p_ExpertSupprt(MS,"SHGM","SGMI",ExAnte,"TRustlevl") $  (  p_ExpertSupprt(MS,"SHGM","SGMI",ExAnte,"Absolute")
                                                        $ (NOT p_ExpertSupprt(MS,"SHGM","SGMI",ExAnte,"TRustlevl")))
    = 5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_rules.rules).

<a id="e39"></a>
## p_nrCows (l. 387)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_dairy_BASM`: p_nrCows / p_CowMilkProd / p_milkDeliveries / p_dairyCowYield(ms_agri, "BASM"): the mean over the years around BAS (yrbas).

```gams
p_nrCows(ms_agri,"BASM") = sum(yrbas,p_nrCows(ms_agri,yrbas))/card(yrbas);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e40"></a>
## p_ExpertSupprt (l. 388-393)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_dairy`: p_ExpertSupprt(runr, ., ., EXANTET1, "absolute") up to %lst_daitar%: the DG AGRI table's change from its BASM times BASM (dairy herds from p_nrCows; GROF, DOMM, EAAG .COMI from p_CowMilkProd; PRCM.COMI from p_milkDeliveries; the cows' yields from p_dairyCowYield).

```gams
p_ExpertSupprt(runr,DCOW,rows,EXANTET1,"absolute") $ (  P_Result(runr,DCOW,rows,"%lastSimulationYear%","BASM")
                                                     $ (sameas(rows,"LEVL") or sameas(rows,"HERD"))
                                                     $ (ORDT(ExanteT1) LE ORDT("%lst_daitar%")))

    = sum(ms_agri_TO_MS(ms_agri, Runr), p_nrCows(ms_agri,exanteT1) / p_nrCows(ms_agri,"BASM"))
    * P_Result(runr,DCOW,rows,"%lastSimulationYear%","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e41"></a>
## p_CowMilkProd (l. 396)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_dairy_BASM`: p_nrCows / p_CowMilkProd / p_milkDeliveries / p_dairyCowYield(ms_agri, "BASM"): the mean over the years around BAS (yrbas).

```gams
p_CowMilkProd(ms_agri,"BASM") = sum(yrbas,p_CowMilkProd(ms_agri,yrbas))/card(yrbas);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e42"></a>
## p_ExpertSupprt (l. 397-402)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_dairy`: p_ExpertSupprt(runr, ., ., EXANTET1, "absolute") up to %lst_daitar%: the DG AGRI table's change from its BASM times BASM (dairy herds from p_nrCows; GROF, DOMM, EAAG .COMI from p_CowMilkProd; PRCM.COMI from p_milkDeliveries; the cows' yields from p_dairyCowYield).

```gams
p_ExpertSupprt(runr,cols,"COMI",EXANTET1,"absolute") $ (  P_Result(runr,cols,"COMI","%lastSimulationYear%","BASM")
                                                     $ (sameas(cols,"GROF") or sameas(cols,"DOMM") or sameas(cols,"EAAG"))
                                                     $ (ORDT(ExanteT1) LE ORDT("%lst_daitar%")))

    = sum(ms_agri_TO_MS(ms_agri, Runr), p_CowMilkProd(ms_agri,exanteT1)/ p_CowMilkProd(ms_agri,"BASM"))
    * P_Result(runr,cols,"COMI","%lastSimulationYear%","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e43"></a>
## p_ExpertSupprt (l. 406-411)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_EAAG_COMI`: p_ExpertSupprt(runr, "EAAG", "COMI", EXANTET1, "absolute"): scaled by the price support (of %lst_daitar% where the year has none) over its BASM.

```gams
p_ExpertSupprt(runr,"EAAG","COMI",EXANTET1,"absolute") $ (  P_Result(runr,"UVAG","COMI","%lastSimulationYear%","BASM")
                                                          $  p_ExpertSupprt(runr,"EAAG","COMI",EXANTET1,"absolute"))
    = p_ExpertSupprt(runr,"EAAG","COMI",EXANTET1,"absolute")
    * ( P_Result(runr,"UVAG","COMI",ExanteT1,"support")
      + P_Result(runr,"UVAG","COMI","%lst_daitar%","support") $ (not P_Result(runr,"UVAG","COMI",ExanteT1,"support")))
    / P_Result(runr,"UVAG","COMI","%lastSimulationYear%","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e44"></a>
## p_milkDeliveries (l. 414)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_dairy_BASM`: p_nrCows / p_CowMilkProd / p_milkDeliveries / p_dairyCowYield(ms_agri, "BASM"): the mean over the years around BAS (yrbas).

```gams
p_milkDeliveries(ms_agri,"BASM") = sum(yrbas,p_milkDeliveries(ms_agri,yrbas))/card(yrbas);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e45"></a>
## p_ExpertSupprt (l. 415-420)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_dairy`: p_ExpertSupprt(runr, ., ., EXANTET1, "absolute") up to %lst_daitar%: the DG AGRI table's change from its BASM times BASM (dairy herds from p_nrCows; GROF, DOMM, EAAG .COMI from p_CowMilkProd; PRCM.COMI from p_milkDeliveries; the cows' yields from p_dairyCowYield).

```gams
p_ExpertSupprt(runr,cols,"COMI",EXANTET1,"absolute") $ (  P_Result(runr,cols,"COMI","%lastSimulationYear%","BASM")
                                                     $ (sameas(cols,"PRCM") )
                                                     $ (ORDT(ExanteT1) LE ORDT("%lst_daitar%")))

    = sum(ms_agri_TO_MS(ms_agri, Runr), p_milkDeliveries(ms_agri,exanteT1)/ p_milkDeliveries(ms_agri,"BASM"))
    * P_Result(runr,cols,"COMI","%lastSimulationYear%","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e46"></a>
## p_dairyCowYield (l. 424)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_dairyCowYield_PL`: p_dairyCowYield("PL", simyy): Poland's yield, cow milk over cows in kg.

```gams
p_dairyCowYield("PL",simyy) $ p_nrCows("PL",simyy)  = p_CowMilkProd("PL",simyy) / p_nrCows("PL",simyy) * 1000 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e47"></a>
## p_dairyCowYield (l. 425)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_dairy_BASM`: p_nrCows / p_CowMilkProd / p_milkDeliveries / p_dairyCowYield(ms_agri, "BASM"): the mean over the years around BAS (yrbas).

```gams
p_dairyCowYield(ms_agri,"BASM") = sum(yrbas,p_dairyCowYield(ms_agri,yrbas))/card(yrbas);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e48"></a>
## p_ExpertSupprt (l. 426-430)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_dairy`: p_ExpertSupprt(runr, ., ., EXANTET1, "absolute") up to %lst_daitar%: the DG AGRI table's change from its BASM times BASM (dairy herds from p_nrCows; GROF, DOMM, EAAG .COMI from p_CowMilkProd; PRCM.COMI from p_milkDeliveries; the cows' yields from p_dairyCowYield).

```gams
p_ExpertSupprt(runr,dcow,"COMI",EXANTET1,"absolute") $ ( P_Result(runr,dcow,"COMI","%lastSimulationYear%","BASM")
                                                       $ (ORDT(ExanteT1) LE ORDT("%lst_daitar%")))

    = sum(ms_agri_TO_MS(ms_agri, Runr), p_dairyCowYield(ms_agri,exanteT1)/ p_dairyCowYield(ms_agri,"BASM"))
    * P_Result(runr,dcow,"COMI","%lastSimulationYear%","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e49"></a>
## p_exTrapMinMax (l. 439-440)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_exTrapMinMax`: p_exTrapMinMax("min") and ("max"): the logistic's range. Returns (min, max).

```gams
p_exTrapMinMax("min") = 0.75;
p_exTrapMinMax("max") = 2-p_exTrapMinMax("min") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e50"></a>
## P_expertSupprt (l. 443-450)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_grate`: P_expertSupprt(RUNR, ., ., "grate", "absolute"): the yearly growth rate from 2015 to %lst_daitar% (n years).

```gams
P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"grate","absolute")
             $ ( (P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"2015","absolute") GT 1.E-4)
               $ (P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"%lst_daitar%","absolute") GT 1.E-4)
               $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%"))
               $ expertdairy_map(S_ColsEst,S_RowsEst))

    = ((P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"%lst_daitar%","absolute")
       /P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"2015","absolute"))**(1/(OrdT("%lst_daitar%") - OrdT("2015"))))-1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e51"></a>
## P_expertSupprt (l. 456-471)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_grate_yield`: P_expertSupprt(RUNR, DCOW, ., "grate", "absolute"): shifted by the distance of the region's mean cow yield from 8000 kg, up for the yields, down for the herds (not in Ireland and Malta).

```gams
  P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"grate","absolute")
         $ (  P_T_ActAgg(s_colsEst,"DCOW")
           $ (P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"%lst_daitar%","absolute") GT 1.E-4)
           $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%"))
           $ expertdairy_map(S_ColsEst,S_RowsEst))
         = P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"grate","absolute")
*            relative deviation of reference yield from regional yield...
         + ( 8000 - 0.5*sum(P_T_ActAgg(cols,"DCOW"),P_expertSupprt(RUNR,Cols,"COMI","%lst_daitar%","absolute"))) / 8000
*            ... is used to increase or decrease the expected milk yield growth...
         * (.01 $ sameas(S_RowsEst,"COMI")
*            ... or with opposite sign the expected decline of herds
           -.01 $ ( (sameas(S_RowsEst,"LEVL") or sameas(S_RowsEst,"HERD"))
*            ad hoc deactivation of downward effect to acknowledge Food Harvest 2020 or special case MT
*            Note: 8000>yld(lst_daitar)=>HERD declines faster
                  $ (not sameas(runr,"IR000000")) $ (not sameas(runr,"MT000000")) )
            );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e52"></a>
## P_expertSupprt (l. 480-486)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_grate_recent`: P_expertSupprt(RUNR, DCOW, "COMI", "grate", "absolute"): 30% from the recent yield growth (p_recentMlkYld "y").

```gams
  P_expertSupprt(RUNR,S_ColsEst,"COMI","grate","absolute")
         $ (  P_T_ActAgg(s_colsEst,"DCOW")
           $ (P_expertSupprt(RUNR,S_ColsEst,"COMI","%lst_daitar%","absolute") GT 1.E-4)
           $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))
*                    The DG agri info is outdated but it was a careful assessment rather than just a recent snap shot => wgt>0.5
         = (1-0.3)* P_expertSupprt(RUNR,S_ColsEst,"COMI","grate","absolute")
         +    0.3 * p_recentMlkYld(runr,"y") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e53"></a>
## P_expertSupprt (l. 494-501)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_grate_EUSubAgg`: P_expertSupprt(curEUSUbAgg, DCOW, ., "grate", "absolute"): the members' growth rates weighted by their BASM levels.

```gams
P_expertSupprt(curEUSUbAgg,S_ColsEst,S_RowsEst,"grate","absolute")
       $ (  P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"LEVL") or sameas(s_rowsEst,"COMI") )
         $ SUM(MS_TO_RMSAGG(ms,CurEuropAgg), P_Result(ms,S_ColsEst,"LEVL","%lastSimulationYear%","BASM"))
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))

   = SUM(MS_TO_RMSAGG(ms,CurEuropAgg), P_expertSupprt(ms,S_ColsEst,S_RowsEst,"grate","absolute")
                                       * P_Result(ms,S_ColsEst,"LEVL","%lastSimulationYear%","BASM"))
   / SUM(MS_TO_RMSAGG(ms,CurEuropAgg), P_Result(ms,S_ColsEst,"LEVL","%lastSimulationYear%","BASM"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e54"></a>
## P_Result (l. 505-512)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_Result_grate_DGAgri`: P_Result(rmall, DCOW, ., "grate", "DGAgri"): Aglink's yearly growth rate from 2015 to %lst_dgagri% (n years).

```gams
P_Result(rmall,S_ColsEst,S_RowsEst,"grate","DGAgri")
       $ (  P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"LEVL") or sameas(s_rowsEst,"COMI") )
         $ P_Result(rmall,S_ColsEst,S_RowsEst,"2015","DGAgri")
         $ (sum(sameas(ms,RMall),1) or sum(sameas(curEuSubAgg,RMall),1))
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))

       = ( P_Result(rmall,S_ColsEst,S_RowsEst,"%lst_dgagri%","DGAgri")
         / P_Result(rmall,S_ColsEst,S_RowsEst,"2015","DGAgri"))**(1/(ordt("%lst_dgagri%")-ordt("2015")))-1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e55"></a>
## P_expertSupprt (l. 516-520)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_grate_DGAgri`: P_expertSupprt(runr, DCOW, ., "grate", "absolute") with Aglink's own: Aglink's.

```gams
P_expertSupprt(runr,S_ColsEst,S_RowsEst,"grate","absolute")
        $ ( P_Result(runr,S_ColsEst,S_RowsEst,"grate","DGAgri")
          $ (P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"LEVL") or sameas(s_rowsEst,"COMI") ))
          $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))
   = P_Result(runr,S_ColsEst,S_RowsEst,"grate","DGAgri");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e56"></a>
## P_expertSupprt (l. 523-529)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_grate_scaled`: P_expertSupprt(runr, DCOW, ., "grate", "absolute"): times its EU parts' Aglink growth rate over their members' mean.

```gams
P_expertSupprt(runr,S_ColsEst,S_RowsEst,"grate","absolute")
        $ ( SUM((map_rr(ms,runr),MS_TO_RMSAGG(ms,CurEuSubAgg)),P_expertSupprt(curEUSUbAgg,S_ColsEst,S_RowsEst,"grate","absolute"))
          $ (P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"LEVL") or sameas(s_rowsEst,"COMI") ))
          $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))
   = P_expertSupprt(runr,S_ColsEst,S_RowsEst,"grate","absolute")
   * SUM((map_rr(ms,runr),MS_TO_RMSAGG(ms,CurEuSubAgg)),P_Result(CurEuSubAgg,S_ColsEst,S_RowsEst,"grate","DGAgri")
                                      / P_expertSupprt(curEUSUbAgg,S_ColsEst,S_RowsEst,"grate","absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e57"></a>
## P_expertSupprt (l. 533-537)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_EUSubAgg`: P_expertSupprt(curEUSUbAgg, DCOW .LEVL / .COMI, GROF.COMI, yearsCur, "absolute"): Aglink's.

```gams
P_expertSupprt(curEUSUbAgg,S_ColsEst,S_RowsEst,yearsCur,"absolute")
       $ (  P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"LEVL") or sameas(s_rowsEst,"COMI") )
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))

   = P_Result(curEuSubAgg,S_ColsEst,S_RowsEst,yearsCur,"DGAgri");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e58"></a>
## P_expertSupprt (l. 539-543)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_EUSubAgg`: P_expertSupprt(curEUSUbAgg, DCOW .LEVL / .COMI, GROF.COMI, yearsCur, "absolute"): Aglink's.

```gams
P_expertSupprt(curEUSUbAgg,S_ColsEst,S_RowsEst,yearsCur,"absolute")
       $ (  sameas(s_colsEst,"GROF") $ sameas(s_rowsEst,"COMI")
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))

   = P_Result(curEuSubAgg,S_ColsEst,S_RowsEst,yearsCur,"DGAgri");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e59"></a>
## p_maxmin (l. 551)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_maxmin_IR`: p_maxmin("IR000000", expertdairy_map).

```gams
p_maxmin("IR000000",cols,rows) $ expertdairy_map(cols,rows) = 0.2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e60"></a>
## p_maxmin (l. 553)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_maxmin_BL4`: p_maxmin("BL400000", expertdairy_map).

```gams
p_maxmin("BL400000",cols,rows) $ expertdairy_map(cols,rows) = -0.2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e61"></a>
## p_maxmin (l. 557)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_maxmin_EU13_comi`: p_maxmin(ms, ., "comi") of EU013000's members (Estonia 0).

```gams
p_maxmin(ms,cols,"comi") $ (expertdairy_map(cols,"comi") $ MS_TO_RMSAGG(ms,"EU013000")) = -0.1 $ (not sameas(ms,"EE000000"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e62"></a>
## p_maxmin (l. 559)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_maxmin_EU13_levl`: p_maxmin(ms, ., "levl") of EU013000's members.

```gams
p_maxmin(ms,cols,"levl") $ (expertdairy_map(cols,"levl") $ MS_TO_RMSAGG(ms,"EU013000")) = 0.1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e63"></a>
## p_maxmin (l. 561)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_maxmin_EU14_comi`: p_maxmin(ms, ., "comi") of EU014000's members.

```gams
p_maxmin(ms,cols,"comi") $ (expertdairy_map(cols,"comi") $ MS_TO_RMSAGG(ms,"EU014000")) = 0.1 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e64"></a>
## p_maxmin (l. 563)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_maxmin_EU14_levl`: p_maxmin(ms, ., "levl") of EU014000's members.

```gams
p_maxmin(ms,cols,"levl") $ (expertdairy_map(cols,"levl") $ MS_TO_RMSAGG(ms,"EU014000")) = -0.2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e65"></a>
## p_maxmin (l. 565)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_maxmin_DK_levl`: p_maxmin("DK000000", ., "levl").

```gams
p_maxmin(ms,cols,"levl") $ (expertdairy_map(cols,"levl") $ sameas(ms,"DK000000")) = 0.1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e66"></a>
## P_expertSupprt (l. 568-580)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_gpar`: P_expertSupprt(RUNR, ., ., "gpar", "absolute"): the logistic's slope matching the growth rate, its range widened for the dairy cows (0.1 lower, 0.2 wider) and narrowed by p_maxmin.

```gams
  P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"gpar","absolute")
               $ P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"grate","absolute")
       = P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"grate","absolute")
       /    (1-p_exTrapMinMax("min")+.1 $ P_T_ActAgg(s_colsEst,"DCOW")
                                    -p_maxmin(runr,S_ColsEst,S_RowsEst))
       / (1-(1-p_exTrapMinMax("min")+.1 $ P_T_ActAgg(s_colsEst,"DCOW")
                                    -p_maxmin(runr,S_ColsEst,S_RowsEst))
*           Note: Default from dairy is max-min = 1.2-.8 = .4
*                 For COMI we have effectively max-min = 1.2-.8 +.2 = .6 (to permit higher yield growth)
*                 For COMI in IR we have max-min = 1.2-.8 +.2 -.2 = .4 (smaller corridor in Ireland)
           /(p_exTrapMinMax("max")-p_exTrapMinMax("min")+.2 $ P_T_ActAgg(s_colsEst,"DCOW")
                                                        -2*p_maxmin(runr,S_ColsEst,S_RowsEst)
            ));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e67"></a>
## P_expertSupprt (l. 585-597)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_extrap`: P_expertSupprt(RUNR, ., ., ExAnteT, "absolute") after %lst_daitar%: %lst_daitar%'s times the logistic of gpar x n (n = OrdT(exAnteT) - OrdT("%lst_daitar%")), 1 without a slope.

```gams
  P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,ExAnteT,"absolute")
               $ ( P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"grate","absolute")
                 $ (OrdT(exAnteT) gt OrdT("%lst_daitar%")))
       = P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"%lst_daitar%","absolute")
       * ((  p_exTrapMinMax("min")-.1 $ P_T_ActAgg(s_colsEst,"DCOW")
                                  +p_maxmin(runr,S_ColsEst,S_RowsEst)
           +(p_exTrapMinMax("max")-p_exTrapMinMax("min")+.2 $ P_T_ActAgg(s_colsEst,"DCOW")
                                                        -2*p_maxmin(runr,S_ColsEst,S_RowsEst)
             )
           *SIGMOID(P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"gpar","absolute")*(OrdT(exAnteT)-OrdT("%lst_daitar%"))))
                    $ P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"gpar","absolute")
*                   in case that the growth rate could not be calculated: use no change
        + 1.        $ (NOT P_expertSupprt(RUNR,S_ColsEst,S_RowsEst,"gpar","absolute")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e68"></a>
## p_exTrapMinMax (l. 600-601)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_exTrapMinMax`: p_exTrapMinMax("min") and ("max"): the logistic's range. Returns (min, max).

```gams
p_exTrapMinMax("min") = 0.75;
p_exTrapMinMax("max") = 2-p_exTrapMinMax("min") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e69"></a>
## p_ExpertSupprt (l. 606-609)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_GROF_COMI`: p_ExpertSupprt(runr, "GROF", "COMI", EXANTET, "absolute") after %lst_daitar%: the cows' yields times their levels, in 1000 t.

```gams
p_ExpertSupprt(runr,"GROF","COMI",EXANTET,"absolute") $ (sum(P_T_ActAgg(s_colsEst,"DCOW"),p_ExpertSupprt(runr,s_colsEst,"COMI",EXANTET,"absolute"))
                                                       $ (OrdT(exAnteT) gt OrdT("%lst_daitar%")))
    = sum(P_T_ActAgg(s_colsEst,"DCOW"),p_ExpertSupprt(runr,s_colsEst,"COMI",EXANTET,"absolute")
                                      *p_ExpertSupprt(runr,s_colsEst,"LEVL",EXANTET,"absolute"))/1000;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e70"></a>
## p_ExpertSupprt (l. 618)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_expost`: p_ExpertSupprt(runr, GROF.COMI / DCOW .LEVL .COMI, EXpost, "absolute"): p_data (for display).

```gams
p_ExpertSupprt(runr,"GROF","COMI",EXpost,"absolute") =P_Result(runr,"GROF","COMI",exPost,"p_data");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e71"></a>
## p_ExpertSupprt (l. 619-621)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_expost`: p_ExpertSupprt(runr, GROF.COMI / DCOW .LEVL .COMI, EXpost, "absolute"): p_data (for display).

```gams
p_ExpertSupprt(runr,S_ColsEst,S_RowsEst,EXpost,"absolute")
  $ (  P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"LEVL") or sameas(s_rowsEst,"COMI") ))
  =P_Result(runr,S_ColsEst,S_RowsEst,exPost,"p_data");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e72"></a>
## P_expertSupprt (l. 624-630)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_EU_yield`: P_expertSupprt("A_EU_WEST" / "A_EU_EAST", DCOW, "COMI", yearsCur, "absolute"): the members' yields weighted by their levels.

```gams
P_expertSupprt("A_EU_WEST",S_ColsEst,S_RowsEst,yearsCur,"absolute")
       $ (  P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"COMI") )
          $ SUM(MS_TO_RMSAGG(ms,"A_EU_WEST"),   P_expertSupprt(ms,S_ColsEst,"LEVL",yearsCur,"absolute") )
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))
   = SUM(MS_TO_RMSAGG(ms,"A_EU_WEST"), P_expertSupprt(ms,S_ColsEst,S_RowsEst,yearsCur,"absolute")
                                       * P_expertSupprt(ms,S_ColsEst,"LEVL",yearsCur,"absolute") )
   / SUM(MS_TO_RMSAGG(ms,"A_EU_WEST"),   P_expertSupprt(ms,S_ColsEst,"LEVL",yearsCur,"absolute") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e73"></a>
## P_expertSupprt (l. 632-638)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_EU_yield`: P_expertSupprt("A_EU_WEST" / "A_EU_EAST", DCOW, "COMI", yearsCur, "absolute"): the members' yields weighted by their levels.

```gams
P_expertSupprt("A_EU_EAST",S_ColsEst,S_RowsEst,yearsCur,"absolute")
       $ (  P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"COMI") )
          $ SUM(MS_TO_RMSAGG(ms,"A_EU_EAST"),   P_expertSupprt(ms,S_ColsEst,"LEVL",yearsCur,"absolute") )
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))
   = SUM(MS_TO_RMSAGG(ms,"A_EU_EAST"), P_expertSupprt(ms,S_ColsEst,S_RowsEst,yearsCur,"absolute")
                                       * P_expertSupprt(ms,S_ColsEst,"LEVL",yearsCur,"absolute") )
   / SUM(MS_TO_RMSAGG(ms,"A_EU_EAST"),   P_expertSupprt(ms,S_ColsEst,"LEVL",yearsCur,"absolute") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e74"></a>
## P_expertSupprt (l. 641-644)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_EU_sum`: P_expertSupprt("A_EU_WEST" / "A_EU_EAST", DCOW .LEVL / GROF.COMI, yearsCur, "absolute"): the members' summed.

```gams
P_expertSupprt("A_EU_WEST",S_ColsEst,S_RowsEst,yearsCur,"absolute")
       $ (  P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"LEVL") )
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))
   = SUM(MS_TO_RMSAGG(ms,"A_EU_WEST"),   P_expertSupprt(ms,S_ColsEst,"LEVL",yearsCur,"absolute") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e75"></a>
## P_expertSupprt (l. 646-649)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_EU_sum`: P_expertSupprt("A_EU_WEST" / "A_EU_EAST", DCOW .LEVL / GROF.COMI, yearsCur, "absolute"): the members' summed.

```gams
P_expertSupprt("A_EU_EAST",S_ColsEst,S_RowsEst,yearsCur,"absolute")
       $ (  P_T_ActAgg(s_colsEst,"DCOW") $ (sameas(s_rowsEst,"LEVL") )
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))
   = SUM(MS_TO_RMSAGG(ms,"A_EU_EAST"),   P_expertSupprt(ms,S_ColsEst,"LEVL",yearsCur,"absolute") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e76"></a>
## P_expertSupprt (l. 652-655)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_EU_sum`: P_expertSupprt("A_EU_WEST" / "A_EU_EAST", DCOW .LEVL / GROF.COMI, yearsCur, "absolute"): the members' summed.

```gams
P_expertSupprt("A_EU_WEST",S_ColsEst,S_RowsEst,yearsCur,"absolute")
       $ (  sameas(s_colsEst,"GROF") $ (sameas(s_rowsEst,"COMI") )
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))
   = SUM(MS_TO_RMSAGG(ms,"A_EU_WEST"), P_expertSupprt(ms,S_ColsEst,S_RowsEst,yearsCur,"absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e77"></a>
## P_expertSupprt (l. 657-660)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_expertSupprt_EU_sum`: P_expertSupprt("A_EU_WEST" / "A_EU_EAST", DCOW .LEVL / GROF.COMI, yearsCur, "absolute"): the members' summed.

```gams
P_expertSupprt("A_EU_EAST",S_ColsEst,S_RowsEst,yearsCur,"absolute")
       $ (  sameas(s_colsEst,"GROF") $ (sameas(s_rowsEst,"COMI") )
         $ (OrdT("Lst_exAnte") gt ORDT("%lst_daitar%")))
   = SUM(MS_TO_RMSAGG(ms,"A_EU_EAST"), P_expertSupprt(ms,S_ColsEst,S_RowsEst,yearsCur,"absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e78"></a>
## p_ExpertSupprt (l. 668-674)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_DOMM_PRCM_COMI`: p_ExpertSupprt(ms, "DOMM" / "PRCM", "COMI", EXANTET, "absolute") after %lst_daitar%: moved with GROF.COMI.

```gams
p_ExpertSupprt(ms,s_colsEst,"COMI",EXANTET,"absolute") $ ( (sameas(s_colsEst,"DOMM") or sameas(s_colsEst,"PRCM"))
                                                         $ (P_expertSupprt(MS,S_ColsEst,"COMI","%lst_daitar%","absolute") GT 1.E-4)
                                                         $ (P_expertSupprt(MS,"GROF","COMI","%lst_daitar%","absolute") GT 1.E-4)
                                                         $ (OrdT(exAnteT) gt OrdT("%lst_daitar%")))
    = P_expertSupprt(MS,S_ColsEst,"COMI","%lst_daitar%","absolute")
    * p_ExpertSupprt(ms,"GROF","COMI",EXANTET,"absolute")
    / P_expertSupprt(MS,"GROF","COMI","%lst_daitar%","absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e79"></a>
## p_ExpertSupprt (l. 679-683)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_MAPR_MILK`: p_ExpertSupprt(ms, "MAPR", "MILK", EXANTET, "absolute"): the cow milk processed plus the sheep and goat milk's support.

```gams
  p_ExpertSupprt(ms,"MAPR","MILK",EXANTET,"absolute") $ p_ExpertSupprt(ms,"PRCM","COMI",EXANTET,"absolute")

      = p_ExpertSupprt(ms,"PRCM","COMI",EXANTET,"absolute")
*         using the standard (trend based) support for sheep and goat milk to estimate aggregate MILK processing
      + P_Result(MS,"PRCM","SGMI",ExanteT,"support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e80"></a>
## p_ExpertSupprt (l. 687-707)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_dairy_Trustlevl`: p_ExpertSupprt(runr, expertdairy_map, exanteT, "Trustlevl"): 8 (3 for EAAG, MAPR, PRCM, DOMM), x 0.99 a year after %lst_daitar% (x 1.01 for the milk production of the regions listed).

```gams
  p_ExpertSupprt(runr,Cols,Rows,exanteT,"Trustlevl") $ ( p_ExpertSupprt(runr,Cols,Rows,EXANTET,"absolute")
                                                       $ expertdairy_map(Cols,Rows))
     = (8 - 5 $ (sameas(Cols,"EAAG") or sameas(Cols,"MAPR")  or sameas(Cols,"PRCM") or sameas(Cols,"DOMM")))
*                                                           impose more stability in some countries after trial and error
     *(.99+.02 $ (sameas(cols,"grof") $ sameas(rows,"comi") $ (   map_rr("HR000000",runr)
                                                               or map_rr("IR000000",runr)
                                                               or map_rr("RO000000",runr)
                                                               or map_rr("LT000000",runr)
                                                               or map_rr("LV000000",runr)
                                                               or map_rr("HU000000",runr)
                                                               or map_rr("SI000000",runr)
                                                               or map_rr("SK000000",runr)
                                                               or map_rr("IT000000",runr)
                                                               or map_rr("MT000000",runr)
                                                               or map_rr("PT000000",runr)
                                                               or map_rr("FR000000",runr)
                                                               or map_rr("SE000000",runr)
                                                               or map_rr("FI000000",runr)
                                                               or map_rr("TUR",runr)
                                                               )
                 ))**max(0,ORDT(ExAnteT) - ORDT("%lst_daitar%"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e81"></a>
## p_ExpertSupprt (l. 710)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_EXPE_Trustlevl`: p_ExpertSupprt(runr, "EXPE", "COMI", exanteT, "Trustlevl").

```gams
p_ExpertSupprt(runr,"EXPE","COMI",exanteT,"Trustlevl") $ p_ExpertSupprt(runr,"EXPE","COMI",EXANTET,"absolute") = .1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e82"></a>
## P_Result (l. 719-720)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_Result_share_COMI`: P_Result(., "share", "COMI", ., "support1"): HCOM over GROF of raw milk (the aggregates' from DG AGRI, the member states' ex post from p_data, the non-EU's ex ante from the supports).

```gams
P_Result(CurEuropAgg,"share","COMI",yearscur,"support1") $ P_Result(CurEuropAgg,"GROF","COMI",yearscur,"dgagri")
    = P_Result(CurEuropAgg,"HCOM","COMI",yearscur,"dgagri")/P_Result(CurEuropAgg,"GROF","COMI",yearscur,"dgagri");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e83"></a>
## P_Result (l. 731-732)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_Result_share_COMI`: P_Result(., "share", "COMI", ., "support1"): HCOM over GROF of raw milk (the aggregates' from DG AGRI, the member states' ex post from p_data, the non-EU's ex ante from the supports).

```gams
P_Result(MS,"share","COMI",expostT,"support1") $ P_Result(MS,"GROF","COMI",expostT,"p_data")
    = P_Result(MS,"HCOM","COMI",expostT,"p_data")/P_Result(MS,"GROF","COMI",expostT,"p_data");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e84"></a>
## P_Result (l. 735-739)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_Result_share_COMI_MS`: P_Result(MS, "share", "COMI", exanteT, "support1"): the last ex-post share times its aggregates' change.

```gams
P_Result(MS,"share","COMI",exanteT,"support1")
    $ sum(MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(CurEuropAgg,"share","COMI",exanteT,"support1"))
    = sum(lst_expostT,P_Result(MS,"share","COMI",lst_expostT,"support1")
                    * sum(MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(CurEuropAgg,"share","COMI",exanteT,"support1")
                                                      /P_Result(CurEuropAgg,"share","COMI",lst_expostT,"support1") ));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e85"></a>
## P_Result (l. 742-744)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_Result_share_COMI_kept`: P_Result(., "share", "COMI", ., "support1"): %lst_dgagri%'s after it (EU member states); the year before's where it would rise or is missing (non-EU).

```gams
  P_Result(MS,"share","COMI",exanteT,"support1") $ ( (ordt(exanteT) gt ordT("%lst_dgagri%")) $ sum(MS_TO_RMSAGG(MS,CurEuropAgg),1))
*      = sum(exante $ (ordt(exante) eq ordT("%lst_dgagri%")), P_Result(MS,"share","COMI",exante,"support1") );
      = sum(Lst_DGAgri, P_Result(MS,"share","COMI",Lst_DGAgri,"support1") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e86"></a>
## P_Result (l. 747-748)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_Result_share_COMI`: P_Result(., "share", "COMI", ., "support1"): HCOM over GROF of raw milk (the aggregates' from DG AGRI, the member states' ex post from p_data, the non-EU's ex ante from the supports).

```gams
P_Result(MSnoEU28,"share","COMI",exanteT,"support1") $ P_Result(MSnoEU28,"GROF","COMI",exanteT,"support")
    = P_Result(MSnoEU28,"HCOM","COMI",exanteT,"support")/P_Result(MSnoEU28,"GROF","COMI",exanteT,"support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e87"></a>
## P_Result (l. 752-755)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_Result_share_COMI_kept`: P_Result(., "share", "COMI", ., "support1"): %lst_dgagri%'s after it (EU member states); the year before's where it would rise or is missing (non-EU).

```gams
P_Result(MSnoEU28,"share","COMI",simulationYear,"support1")
$ (   (P_Result(MSnoEU28,"share","COMI",simulationYear,"support1") gt P_Result(MSnoEU28,"share","COMI",simulationYear-1,"support1"))
   or (not P_Result(MSnoEU28,"share","COMI",simulationYear,"support1")))
= P_Result(MSnoEU28,"share","COMI",simulationYear-1,"support1") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.dairy).

<a id="e88"></a>
## P_Result (l. 794-808)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `P_Result_support_herd_floor`: P_Result(MS, MAact, HerdLevl, ExAnteT, "support"): at least 90% a year of BAS (and of BAST, the smaller), and at least a linear decline to 20% of them by Lst_exAnte.

```gams
P_Result(MS,MAact,HerdLevl,ExAnteT,"support")
  = max( P_Result(MS,MAact,HerdLevl,ExAnteT,"support"),
        (P_DATA(MS,mAACT,herdLevl,"BAS") *.9**(OrdT(ExanteT)-OrdT("BAS")))
         $ (not P_DATA(MS,mAACT,herdLevl,"BAST")),
        min( P_DATA(MS,mAACT,herdLevl,"BAST")*.9**(OrdT(ExanteT)-OrdT("BAST")),
             P_DATA(MS,mAACT,herdLevl,"BAS")*.9**(OrdT(ExanteT)-OrdT("BAS")))
         $ (    P_DATA(MS,mAACT,herdLevl,"BAST")),
       (P_DATA(MS,mAACT,herdLevl,"BAS") *(1-.8*(OrdT(ExanteT)-OrdT("BAS"))
                                              /(OrdT("Lst_exAnte")-OrdT("BAS"))))
         $ (not P_DATA(MS,mAACT,herdLevl,"BAST")) ,
        min( P_DATA(MS,mAACT,herdLevl,"BAST") *(1- .8*(OrdT(ExanteT)-OrdT("BAST"))
                                                     /(OrdT("Lst_exAnte")-OrdT("BAST"))),
             P_DATA(MS,mAACT,herdLevl,"BAS")  *(1-.8*(OrdT(ExanteT)-OrdT("BAS"))
                                                    /(OrdT("Lst_exAnte")-OrdT("BAS"))))
         $      P_DATA(MS,mAACT,herdLevl,"BAST"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_support.herd_floor; national_supports.supports for CS000000).

<a id="e89"></a>
## p_ExpertSupprt (l. 817-823)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_TOOU`: p_ExpertSupprt(MS, S_ColsEst, "TOOU", exAnte, "Absolute") without a trust level, where the output's price has expert information: the support.

```gams
p_ExpertSupprt(MS,S_ColsEst,"TOOU",exAnte,"Absolute")
  $ (   (NOT p_ExpertSupprt(MS,S_ColsEst,"TOOU",exAnte,"trustLevl"))
      $ SUM(PACT_TO_Y(s_ColsEst,O) $ (   p_ExpertSupprt(MS,"UVAG",O,exAnte,"PercentChange")
                                      or p_ExpertSupprt(MS,"UVAG",O,exAnte,"Absolute")
                                      or P_Result(MS,"UVAG",O,ExAnte,"Longrun1")      ),   1)
      $ P_Result(MS,S_ColsEst,"TOOU",exAnte,"Support"))
    = P_Result(MS,S_ColsEst,"TOOU",exAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_support.toou).

<a id="e90"></a>
## p_ExpertSupprt (l. 826-834)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/expert_support.py`, `p_ExpertSupprt_TOOU_trustLevl`: p_ExpertSupprt(MS, S_ColsEst, "TOOU", exAnte, "trustLevl"): half the support's ratio to BASM, at most 0.5, at least 0.5E-10.

```gams
p_ExpertSupprt(MS,S_ColsEst,"TOOU",exAnte,"trustLevl")
  $ (   (NOT p_ExpertSupprt(MS,S_ColsEst,"TOOU",exAnte,"trustLevl"))
      $ SUM(PACT_TO_Y(s_ColsEst,O) $ (   p_ExpertSupprt(MS,"UVAG",O,exAnte,"PercentChange")
                                      or p_ExpertSupprt(MS,"UVAG",O,exAnte,"Absolute")
                                      or P_Result(MS,"UVAG",O,ExAnte,"Longrun1")      ),   1)
      $ P_Result(MS,S_ColsEst,"TOOU",exAnte,"Support"))
    = 0.5*MAX(1.E-10,MIN(1,( P_Result(MS,S_ColsEst,"TOOU",exAnte,"Support")
                           /P_Result(MS,S_ColsEst,"TOOU",exAnte,"BASM"))
                          $ P_Result(MS,S_ColsEst,"TOOU",exAnte,"BASM"))) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_support.toou).
