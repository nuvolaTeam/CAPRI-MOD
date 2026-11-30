# captrd/define_eu_supports.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/define_eu_supports.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 72 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [67-68](#e1) | `ordT` | `capri_mod.pipeline.captrd.equations.define_eu_supports.ordT_StartpointExtrap` | ported |
| [72-81](#e2) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_StartpointExtrap_Step3` | ported |
| [149-156](#e3) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_BAS_Extrap` | ported |
| [161-165](#e4) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_BSY_Extrap` | ported |
| [170-184](#e5) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_DGAgri1_Extrap` | ported |
| [189](#e6) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Extrap` | ported |
| [214-217](#e7) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_rmAggSup_Step2` | ported |
| [220-223](#e8) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_rmAggSup_Step2` | ported |
| [238-245](#e9) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_DGAgri1_from_rmAggSup` | ported |
| [248-255](#e10) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_DGAgri1_from_rmAggSup` | ported |
| [259-262](#e11) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_DGAgri1_HERD` | ported |
| [275-285](#e12) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Longrun1` | departure |
| [291-298](#e13) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Longrun1_DOMM` | ported |
| [303-305](#e14) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Longrun1_group` | ported |
| [307-309](#e15) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Longrun1_group` | ported |
| [314-318](#e16) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Longrun1_COMI` | departure |
| [331-332](#e17) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Extrap` | ported |
| [335-341](#e18) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_DGAgri1_Longrun1` | ported |
| [355-364](#e19) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_UAAR_DGAgri1` | ported |
| [368-371](#e20) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_rmAggSup_DGAgri1` | ported |
| [373-376](#e21) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_rmAggSup_DGAgri1` | ported |
| [400-403](#e22) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Support_DGAgri1` | ported |
| [406-409](#e23) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Support_DGAgri1` | ported |
| [473-476](#e24) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Support_DGAgri1` | ported |
| [478-481](#e25) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Support_DGAgri1` | ported |
| [485-487](#e26) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Support_DGAgri1` | ported |
| [491-493](#e27) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Support_DGAgri1` | ported |
| [497-500](#e28) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_Support_DGAgri1` | ported |
| [505-508](#e29) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_EAAG_Support` | ported |
| [518-536](#e30) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_NTRD_Support` | ported |
| [540-541](#e31) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_rmAggSup_Step2` | ported |
| [542-543](#e32) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_rmAggSup_Step2` | ported |
| [545-551](#e33) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_NTRD_DDGS_Support` | ported |
| [553-555](#e34) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_FEDM_DDGS_Support` | ported |
| [557-558](#e35) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_DOMM_DDGS_Support` | ported |
| [565](#e36) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_trade_series` | ported |
| [566](#e37) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_trade_series` | ported |
| [567-569](#e38) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_NTRD_series` | ported |
| [572-577](#e39) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_IMPT_Support` | ported |
| [580-585](#e40) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_EXPT_Support` | ported |
| [587-588](#e41) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_trade_series_reset` | ported |
| [591-593](#e42) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_IMPT_series` | ported |
| [596-598](#e43) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_EXPT_series` | ported |
| [600-601](#e44) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_trade_Support` | ported |
| [608](#e45) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_tradeEst_SUGB` | ported |
| [613-617](#e46) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_EAAG_Support` | ported |
| [624-629](#e47) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_MCACT_LEVL_Support` | departure |
| [641-646](#e48) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_GROF_young` | ported |
| [648-652](#e49) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_GROF_young_Y` | ported |
| [657-662](#e50) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_GROF_young` | ported |
| [664-668](#e51) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_GROF_young_Y` | ported |
| [673-678](#e52) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_GROF_young` | ported |
| [680-684](#e53) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_GROF_young_Y` | ported |
| [710-711](#e54) | `p_result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.p_result_MrkBalee_nonneg` | ported |
| [719-731](#e55) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_DGAgri` | ported |
| [735-749](#e56) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_rmAggSup` | ported |
| [752-761](#e57) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_trade` | ported |
| [767-770](#e58) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_groups` | ported |
| [774-785](#e59) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_MAACT` | ported |
| [791-793](#e60) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_quota` | ported |
| [798-803](#e61) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_yield` | ported |
| [809-816](#e62) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_quota` | ported |
| [829-835](#e63) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_Longrun1` | ported |
| [847-850](#e64) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_UVAG` | ported |
| [853-857](#e65) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_UVAG_agg` | ported |
| [862-864](#e66) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_TrustLevl_UVAD` | ported |
| [869-871](#e67) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_DGAgri_removed` | ported |
| [873-875](#e68) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_DGAgri_removed` | ported |
| [877-881](#e69) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_DGAgri_removed` | ported |
| [883-886](#e70) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_wVarErr` | ported |
| [891-892](#e71) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_wVarErr_trade` | ported |
| [894-895](#e72) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_eu_supports.P_Result_wVarErr_trade` | ported |

<a id="e1"></a>
## ordT (l. 67-68)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `ordT_StartpointExtrap`: ordT("StartpointExtrap"): the mean of the ordinals of Fst_exAnte and Sec_exAnte.

```gams
ordT("StartpointExtrap") = SUM(years $ (Fst_exAnte(Years) or Sec_exAnte(Years)),ordT(years))
                         / SUM(years $ (Fst_exAnte(Years) or Sec_exAnte(Years)),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e2"></a>
## P_Result (l. 72-81)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_StartpointExtrap_Step3`: P_Result(MS, ., ., "StartpointExtrap", "Step3") of a position with DGAgri1 at %lst_dgagri%: Step3's mean over Fst_exAnte and Sec_exAnte.

```gams
       P_Result(MS,S_ColsEst,S_RowsEst,"StartpointExtrap","Step3")
                 $ ( SUM(Lst_DGAgri, P_Result(MS,S_ColsEst,S_RowsEst,Lst_DGAgri,"DGAgri1")
*          -- Special case PRCI (for HFCS) has been entered as an expert support => no DG agri support on MS level
                                   + SUM(MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(CurEuropAgg,"PRCI","MAIZ",Lst_DGAgri,"DGAgri1"))
                                   $ (sameas(S_ColsEst,"PRCI") or sameas(S_ColsEst,"INDM")) $ sameas(S_RowsEst,"MAIZ"))
                   $ SUM(years $ (Fst_exAnte(Years) or Sec_exAnte(Years)),
                                       P_Result(MS,S_ColsEst,S_RowsEst,years,"Step3")))
       = SUM(years $ (Fst_exAnte(Years) or Sec_exAnte(Years)),
                                       P_Result(MS,S_ColsEst,S_RowsEst,years,"Step3"))
       / SUM(years $ (Fst_exAnte(Years) or Sec_exAnte(Years)),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e3"></a>
## P_Result (l. 149-156)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_BAS_Extrap`: P_Result(MS, ., ., "BAS", "Extrap"): Step3's yearly growth rate from the start point to %lst_dgagri%, over n = OrdT("%lst_dgagri%") - OrdT("StartpointExtrap") years.

```gams
P_Result(MS,S_ColsEst,S_RowsEst,"BAS","Extrap")
        $ (    (NOT SAMEAS(S_COlsEst,"NTRD"))
           and (P_Result(MS,S_ColsEst,S_RowsEst,"StartpointExtrap","Step3") GT 1.E-4)
           and (P_Result(MS,S_ColsEst,S_RowsEst,"%lst_dgagri%","Step3") GT 1.E-4))

=  ( ( P_Result(MS,S_ColsEst,S_RowsEst,"%lst_dgagri%","Step3")
     /P_Result(MS,S_ColsEst,S_RowsEst,"StartpointExtrap","Step3"))
    **(1/(OrdT("%lst_dgagri%") - OrdT("StartpointExtrap"))))-1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e4"></a>
## P_Result (l. 161-165)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_BSY_Extrap`: P_Result(MS, ., ., "BSY", "Extrap"): the logistic's slope matching the growth rate at %lst_dgagri%.

```gams
P_Result(MS,S_ColsEst,S_RowsEst,"BSY","Extrap")
        $ P_Result(MS,S_ColsEst,S_RowsEst,"BAS","Extrap")
= P_Result(MS,S_ColsEst,S_RowsEst,"BAS","Extrap")
/ (1-p_exTrapMinMax("min"))
/ (1-(1-p_exTrapMinMax("min"))/(p_exTrapMinMax("max")-p_exTrapMinMax("min")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e5"></a>
## P_Result (l. 170-184)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_DGAgri1_Extrap`: P_Result(MS, ., ., ExAnte, "DGAgri1") beyond %lst_dgagri%: Step3 of %lst_dgagri% times the logistic between mn and mx of BSY x n (n = OrdT(exAnte) - OrdT("%lst_dgagri%")), 1 without a slope.

```gams
       P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
*                    Note1: Checking for the last DGAgri supports covers the case that StartpointExtrap may be zero (BIOF)
*                    Note2: lst_dgAgri support at MS level may stem from the section "Disaggregate supports from DG-AGRI..."
*                           (possibly assigned in that run through the exante loop when Exante=lst_dgagri)
                 $ SUM(Lst_DGAgri, P_Result(MS,S_ColsEst,S_RowsEst,Lst_DGAgri,"DGAgri1")
*                    - Special case PRCI (for HFCS) has been entered as an expert support => no DG agri support on MS level
                                 + SUM(MS_TO_RMSAGG(MS,CurEuropAgg),P_Result(CurEuropAgg,"PRCI","MAIZ",Lst_DGAgri,"DGAgri1"))
                                 $ (sameas(S_ColsEst,"PRCI") or sameas(S_ColsEst,"INDM")) $ sameas(S_RowsEst,"MAIZ"))
       = P_Result(MS,S_ColsEst,S_RowsEst,"%lst_dgagri%","Step3")
       * ((  p_exTrapMinMax("min")
           +(p_exTrapMinMax("max")-p_exTrapMinMax("min"))
           *SIGMOID(P_Result(MS,S_ColsEst,S_RowsEst,"BSY","Extrap")*(OrdT(exAnte)-OrdT("%lst_dgagri%"))))
                    $ P_Result(MS,S_ColsEst,S_RowsEst,"BSY","Extrap")
*                   in case that the growth rate could not be calculated: use no change
        + 1.        $ (NOT P_Result(MS,S_ColsEst,S_RowsEst,"BSY","Extrap")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e6"></a>
## P_Result (l. 189)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Extrap`: P_Result(MS, S_ColsEst, S_RowsEst, ExAnte, "Extrap"): DGAgri1 (beyond %lst_dgagri%; again after the long-run merge from %lst_dgagri%).

```gams
P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Extrap") = P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e7"></a>
## P_Result (l. 214-217)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_rmAggSup_Step2`: P_Result(rmAggSup, ., ., ExAnte, "Step2"): the members' Step2 summed (of the market balances and levels with an aggregate's DGAgri1, over the members without their own; NTRD.DDGS and GROF.FPRO over all).

```gams
P_Result(rmAggSup,MrkBalee,S_RowsEst,ExAnte,"Step2")
  $ P_Result(rmAggSup,MrkBalee,S_RowsEst,Exante,"DGAgri1")
  = SUM(MS_TO_RMSAGG(MS,rmAggSup) $ (NOT P_Result(MS,MrkBalee,S_RowsEst,ExAnte,"DGAgri1")),
          P_Result(MS,MrkBalee,S_RowsEst,ExAnte,"Step2"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e8"></a>
## P_Result (l. 220-223)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_rmAggSup_Step2`: P_Result(rmAggSup, ., ., ExAnte, "Step2"): the members' Step2 summed (of the market balances and levels with an aggregate's DGAgri1, over the members without their own; NTRD.DDGS and GROF.FPRO over all).

```gams
P_Result(rmAggSup,S_ColsEst,"LEVL",ExAnte,"Step2")
  $ P_Result(rmAggSup,S_ColsEst,"LEVL",ExAnte,"DGAgri1")
  = SUM(MS_TO_RMSAGG(MS,rmAggSup) $ (NOT P_Result(MS,S_ColsEst,"LEVL",ExAnte,"DGAgri1")),
          P_Result(MS,S_ColsEst,"LEVL",ExAnte,"Step2"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e9"></a>
## P_Result (l. 238-245)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_DGAgri1_from_rmAggSup`: P_Result(MS, ., ., ExAnte, "DGAgri1") without one: the member's Step2 times its aggregates' DGAgri1 over their Step2.

```gams
    P_Result(MS,MrkBalee,S_RowsEst,ExAnte,"DGAgri1")
      $(not P_Result(MS,MrkBalee,S_RowsEst,ExAnte,"DGAgri1"))
      = P_Result(MS,MrkBalee,S_RowsEst,ExAnte,"Step2")
      * SUM(MS_TO_RMSAGG(MS,rmAggSup) $ (P_Result(rmAggSup,MrkBalee,S_RowsEst,ExAnte,"Step2") gt eps),
*           -- recalculated in scale_DGAGRi_baseline without those MS where MS level information is given:
            P_Result(rmAggSup,MrkBalee,S_RowsEst,Exante,"DGAgri1")
*           -- calculated above without those MS where MS level information is given from DGAgri
           /P_Result(rmAggSup,MrkBalee,S_RowsEst,Exante,"Step2")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e10"></a>
## P_Result (l. 248-255)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_DGAgri1_from_rmAggSup`: P_Result(MS, ., ., ExAnte, "DGAgri1") without one: the member's Step2 times its aggregates' DGAgri1 over their Step2.

```gams
    P_Result(MS,S_ColsEst,"LEVL",ExAnte,"DGAgri1")
      $(not P_Result(MS,S_ColsEst,"LEVL",ExAnte,"DGAgri1"))
      = P_Result(MS,S_ColsEst,"LEVL",ExAnte,"Step2")
      * SUM(MS_TO_RMSAGG(MS,rmAggSup) $ P_Result(rmAggSup,S_ColsEst,"LEVL",ExAnte,"Step2"),
*           -- recalculated in scale_DGAGRi_baseline without those MS where MS level information is given:
            P_Result(rmAggSup,S_ColsEst,"LEVL",Exante,"DGAgri1")
*           -- calculated above without those MS where MS level information is given from DGAgri
           /P_Result(rmAggSup,S_ColsEst,"LEVL",Exante,"Step2")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e11"></a>
## P_Result (l. 259-262)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_DGAgri1_HERD`: P_Result(MS, AACTwith365days, "HERD", ExAnte, "DGAgri1") without one: the level.

```gams
P_Result(MS,S_ColsEst,"HERD",ExAnte,"DGAgri1") $ ( (NOT P_Result(MS,S_ColsEst,"HERD",ExAnte,"DGAgri1"))
                                                  $ P_Result(MS,S_ColsEst,"LEVL",ExAnte,"DGAgri1")
                                                  $ AACTwith365days(s_COLSest))
  = P_Result(MS,S_ColsEst,"LEVL",ExAnte,"DGAgri1");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e12"></a>
## P_Result (l. 275-285)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Longrun1`: P_Result(MS, ., ., ExAnte, "Longrun1") beyond %phaseInYr% with Longrun and DGAgri1: Longrun weighted from 0 at %phaseInYr% to p_longWgt in 2050 with the exponent p_longExp, DGAgri1 the rest.

```gams
           P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Longrun1") $ (     (ORDT(ExAnte) GT ORDT("%phaseInYr%"))
                                                                 and P_Result(MS,S_ColsEst,S_RowsEst,Exante,"Longrun")
                                                                 and P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1"))
              =    P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Longrun")
*                  Weight for Longrun increases from 0 to p_longWgt as 2050 is approached
                *    ((min(ORDT("2050"),ORDT(ExAnte))-ORDT("%phaseInYr%"))/(ORDT("2050")-ORDT("%phaseInYr%")))**p_longExp*p_longWgt

                +  P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
*                  Weight for extrapolated DGAgri1 decreases from 1 to (1-p_longWgt) as 2050 is approached
                * [1-((min(ORDT("2050"),ORDT(ExAnte))-ORDT("%phaseInYr%"))/(ORDT("2050")-ORDT("%phaseInYr%")))**p_longExp*p_longWgt]
           ;
```

Departures from CAPRI: the port computes the weight once, CAPRI writes it twice; the domain condition and the loops in the caller (eu_supports.eu_supports).

<a id="e13"></a>
## P_Result (l. 291-298)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Longrun1_DOMM`: P_Result(MS, DOMM, ., ExAnte, "Longrun1") of the domestic use components without one: DOMM's Longrun1 split as DGAgri1.

```gams
P_Result(MS,DOMM,S_RowsEst,ExAnte,"Longrun1") $ (     (ORDT(ExAnte) GT ORDT("%phaseInYr%"))
                                                $ P_Result(MS,"DOMM",S_RowsEst,ExAnte,"Longrun1")
                                                $ P_Result(MS,"DOMM",S_RowsEst,ExAnte,"DGAgri1")
                                                $ P_Result(MS,DOMM,S_RowsEst,ExAnte,"DGAgri1")
                                                $ (not P_Result(MS,DOMM,S_RowsEst,ExAnte,"Longrun1")))
   = P_Result(MS,"DOMM",S_RowsEst,ExAnte,"Longrun1")
   * P_Result(MS,DOMM,S_RowsEst,ExAnte,"DGAgri1")
   / P_Result(MS,"DOMM",S_RowsEst,ExAnte,"DGAgri1");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e14"></a>
## P_Result (l. 303-305)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Longrun1_group`: P_Result(MS, "CERE" / "OILS", "LEVL" / ., ExAnte, "Longrun1") beyond %lst_dgagri%: the group's crops' (rows') Longrun1 summed.

```gams
P_Result(MS,GRPC,"LEVL",ExAnte,"Longrun1") $ (     (ORDT(ExAnte) GT ORDT("%lst_dgagri%"))
                                              and (SAMEAS(GRPC,"CERE") or  SAMEAS(GRPC,"OILS")))
   = SUM(CROPC_TO_G(cact,GRPC), P_Result(MS,cact,"LEVL",ExAnte,"Longrun1"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e15"></a>
## P_Result (l. 307-309)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Longrun1_group`: P_Result(MS, "CERE" / "OILS", "LEVL" / ., ExAnte, "Longrun1") beyond %lst_dgagri%: the group's crops' (rows') Longrun1 summed.

```gams
P_Result(MS,MrkBaleE,GRPR,ExAnte,"Longrun1") $ (     (ORDT(ExAnte) GT ORDT("%lst_dgagri%"))
                                              and (SAMEAS(GRPR,"CERE") or  SAMEAS(GRPR,"OILS")))
   = SUM(ROWS_TO_G(S_RowsEst,GRPR), P_Result(MS,MrkBaleE,S_RowsEst,ExAnte,"Longrun1"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e16"></a>
## P_Result (l. 314-318)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Longrun1_COMI`: P_Result(MS, DCOW, "COMI", ExAnte, "Longrun1") beyond %lst_dgagri%: at least the year before's Step3 (if ex ante) grown by 0.25% a year over its n years.

```gams
 P_Result(MS,DCOW,"COMI",ExAnte,"Longrun1") $ ( (ORDT(ExAnte) GT ORDT("%lst_dgagri%")) $ P_Result(MS,DCOW,"COMI",ExAnte,"Longrun1"))
    = max(sum(Before(exAnte,Years) $ (ordt(years) gt OrdT("Lst_exPostT")),P_Result(MS,DCOW,"COMI",years, "Step3")
                                                                          *(1+.0025)**(ordt(exante)-ordt(years))),
          P_Result(MS,DCOW,"COMI",ExAnte,"Longrun1"))
;
```

Departures from CAPRI: without a year before (or one ex post) the port passes 0 for its Step3, as CAPRI's empty sum; the domain condition and the loops in the caller (eu_supports.eu_supports).

<a id="e17"></a>
## P_Result (l. 331-332)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Extrap`: P_Result(MS, S_ColsEst, S_RowsEst, ExAnte, "Extrap"): DGAgri1 (beyond %lst_dgagri%; again after the long-run merge from %lst_dgagri%).

```gams
P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Extrap") $      (ORDT(ExAnte) GE ORDT("%lst_dgagri%"))
   = P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e18"></a>
## P_Result (l. 335-341)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_DGAgri1_Longrun1`: P_Result(MS, S_ColsEst, S_RowsEst, ExAnte, "DGAgri1") beyond %phaseInYr% with Longrun1: Longrun1.

```gams
           P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1") $  ( (ORDT(ExAnte) GT ORDT("%phaseInYr%"))
*                                                                Two options:
*                                                                1) Copy without condition prevents mixing of Longrun1 and DGAgri1 (possibly set = 0)
*                                                                2) Copy with condition accepts mixing and avoids loss of (extrapolated) information
*                                                                   Case 2 triggers a lower trust level in about line 932 below (no factor 1.5)
                                                                 $ P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Longrun1"))
              = P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Longrun1");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e19"></a>
## P_Result (l. 355-364)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_UAAR_DGAgri1`: P_Result(Rest, "UAAR", "LEVL", ExAnte, "DGAgri1"): within [base x 0.998^n, base], base BAST (else BASM), n = OrdT(Exante) - OrdT("BAST").

```gams
P_Result(Rest,"UAAR","LEVL",ExAnte,"DGAgri1")
  $ (    (  P_DATA(REST,"UAAR","LEVL","BAST")
          + P_DATA(REST,"UAAR","LEVL","BASM") $ (NOT P_DATA(REST,"UAAR","LEVL","BAST") ))
     and P_Result(Rest,"UAAR","LEVL",ExAnte,"DGAgri1"))
  = MAX(MIN(  P_DATA(REST,"UAAR","LEVL","BAST")
            + P_DATA(REST,"UAAR","LEVL","BASM") $ (NOT P_DATA(REST,"UAAR","LEVL","BAST") ),
              P_Result(Rest,"UAAR","LEVL",ExAnte,"DGAgri1")),
        (   P_DATA(REST,"UAAR","LEVL","BAST")
          + P_DATA(REST,"UAAR","LEVL","BASM") $ (NOT P_DATA(REST,"UAAR","LEVL","BAST") ))
        * (0.998**(OrdT(Exante)-OrdT("BAST")-OrdT("BAS") $ (NOT OrdT("BAST"))) ));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e20"></a>
## P_Result (l. 368-371)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_rmAggSup_DGAgri1`: P_Result(rmAggSup, ., ., ExAnte, "DGAgri1"): plus the DGAgri1 of its members with their own DGAgri (for display).

```gams
P_Result(rmAggSup,MrkBalee,S_RowsEst,ExAnte,"DGAgri1")
 = P_Result(rmAggSup,MrkBalee,S_RowsEst,ExAnte,"DGAgri1")
   + sum(MS_TO_RMSAGG(MS,rmAggSup) $(P_Result(MS,MrkBalee,S_RowsEst,ExAnte,"DGAgri")),
     P_Result(MS,MrkBalee,S_RowsEst,ExAnte,"DGAgri1")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e21"></a>
## P_Result (l. 373-376)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_rmAggSup_DGAgri1`: P_Result(rmAggSup, ., ., ExAnte, "DGAgri1"): plus the DGAgri1 of its members with their own DGAgri (for display).

```gams
P_Result(rmAggSup,S_ColsEst,"LEVL",ExAnte,"DGAgri1")
  = P_Result(rmAggSup,S_ColsEst,"LEVL",ExAnte,"DGAgri1")
    + sum(MS_TO_RMSAGG(MS,rmAggSup) $(P_Result(MS,S_ColsEst,"LEVL",ExAnte,"DGAgri")),
      P_Result(MS,S_ColsEst,"LEVL",ExAnte,"DGAgri1")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e22"></a>
## P_Result (l. 400-403)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Support_DGAgri1`: P_Result(MS, ., ., ExAnte, "Support") without an expert: DGAgri1 (market balances but NTRD, PRCI, LEVL, HERD, prices, TOOU, yields).

```gams
P_Result(MS,MrkBalee,S_RowsEst,ExAnte,"Support")
  $ (    (NOT (P_Result(MS,MrkBalee,S_RowsEst,ExAnte,"Expert") or SAMEAS(MrkBalee,"NTRD")))
     and P_Result(MS,MrkBalee,S_RowsEst,Exante,"DGAgri1"))
  =  P_Result(MS,MrkBalee,S_RowsEst,Exante,"DGAgri1") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e23"></a>
## P_Result (l. 406-409)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Support_DGAgri1`: P_Result(MS, ., ., ExAnte, "Support") without an expert: DGAgri1 (market balances but NTRD, PRCI, LEVL, HERD, prices, TOOU, yields).

```gams
P_Result(MS,"PRCI",S_RowsEst,ExAnte,"Support")
  $ (    (NOT P_Result(MS,"PRCI",S_RowsEst,ExAnte,"Expert"))
     and P_Result(MS,"PRCI",S_RowsEst,Exante,"DGAgri1"))
  =  P_Result(MS,"PRCI",S_RowsEst,Exante,"DGAgri1") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e24"></a>
## P_Result (l. 473-476)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Support_DGAgri1`: P_Result(MS, ., ., ExAnte, "Support") without an expert: DGAgri1 (market balances but NTRD, PRCI, LEVL, HERD, prices, TOOU, yields).

```gams
P_Result(MS,S_ColsEst,"LEVL",ExAnte,"Support")
  $ (    (NOT (P_Result(MS,S_ColsEst,"LEVL",ExAnte,"Expert")))
     and P_Result(MS,S_ColsEst,"LEVL",Exante,"DGAgri1"))
  =  P_Result(MS,S_ColsEst,"LEVL",Exante,"DGAgri1") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e25"></a>
## P_Result (l. 478-481)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Support_DGAgri1`: P_Result(MS, ., ., ExAnte, "Support") without an expert: DGAgri1 (market balances but NTRD, PRCI, LEVL, HERD, prices, TOOU, yields).

```gams
P_Result(MS,S_ColsEst,"HERD",ExAnte,"Support")
  $ (    (NOT (P_Result(MS,S_ColsEst,"HERD",ExAnte,"Expert")))
     and P_Result(MS,S_ColsEst,"HERD",Exante,"DGAgri1"))
  =  P_Result(MS,S_ColsEst,"HERD",Exante,"DGAgri1") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e26"></a>
## P_Result (l. 485-487)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Support_DGAgri1`: P_Result(MS, ., ., ExAnte, "Support") without an expert: DGAgri1 (market balances but NTRD, PRCI, LEVL, HERD, prices, TOOU, yields).

```gams
P_Result(MS,PRIC,S_RowsEst,exAnte,"Support") $ (    P_Result(MS,PRIC,S_RowsEst,exAnte,"DgAgri1")
                                                and (NOT P_Result(MS,PRIC,S_RowsEst,ExAnte,"Expert")))
  = P_Result(MS,PRIC,S_RowsEst,exAnte,"DgAgri1");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e27"></a>
## P_Result (l. 491-493)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Support_DGAgri1`: P_Result(MS, ., ., ExAnte, "Support") without an expert: DGAgri1 (market balances but NTRD, PRCI, LEVL, HERD, prices, TOOU, yields).

```gams
P_Result(MS,S_ColsEst,"TOOU",exAnte,"Support") $ (    P_Result(MS,S_ColsEst,"TOOU",exAnte,"DgAgri1")
                                                  and (NOT P_Result(MS,S_ColsEst,"TOOU",ExAnte,"Expert")))
  = P_Result(MS,S_ColsEst,"TOOU",exAnte,"DgAgri1");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e28"></a>
## P_Result (l. 497-500)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_Support_DGAgri1`: P_Result(MS, ., ., ExAnte, "Support") without an expert: DGAgri1 (market balances but NTRD, PRCI, LEVL, HERD, prices, TOOU, yields).

```gams
P_Result(MS,S_ColsEst,S_RowsEst,exAnte,"Support") $ (     P_Result(MS,S_ColsEst,S_RowsEst,exAnte,"DgAgri1")
                                                     and (NOT P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Expert"))
                                                     AND PACT_TO_Y(S_ColsEst,S_RowsEst))
  = P_Result(MS,S_ColsEst,S_RowsEst,exAnte,"DgAgri1");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e29"></a>
## P_Result (l. 505-508)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_EAAG_Support`: P_Result(MS, "EAAG", ., exAnte, "Support") with DG AGRI's price and production, or with an expert price and a quota: removed.

```gams
P_Result(MS,"EAAG",S_RowsEst,exAnte,"Support") $ (    P_Result(MS,"UVAG",S_RowsEst,exAnte,"DgAgri1")
                                                  AND P_Result(MS,"GROF",S_RowsEst,exAnte,"DgAgri1")
                                                  and (NOT P_Result(MS,"EAAG",S_RowsEst,ExAnte,"Expert")))
 = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e30"></a>
## P_Result (l. 518-536)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_NTRD_Support`: P_Result(MS, "NTRD", ., ExAnte, "Support"): production (GROF, else MAPR) less DOMM where DOMM has DGAgri1 but no component an external one, else less the components' supports.

```gams
    P_Result(MS,"NTRD",S_RowsEst,ExAnte,"Support")
*            -- Kicks out COMI, for example:
      $ (    (P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support") or P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support"))
         and (P_Result(MS,"GROF",S_RowsEst,ExAnte,"Support") or P_Result(MS,"MAPR",S_RowsEst,ExAnte,"Support")))
    =  P_Result(MS,"GROF",S_RowsEst,ExAnte,"Support")
     + P_Result(MS,"MAPR",S_RowsEst,ExAnte,"Support") $ (NOT P_Result(MS,"GROF",S_RowsEst,ExAnte,"Support"))
     - P_Result(MS,"DOMM",S_RowsEst,ExAnte,"Support")
*            -- If there are DGAgri supports for total demand but no DGAgri (or Expert) info
*               for DOMPOS define NTRD as Prd-DOMM. Otherwise the default trend supports
*               for DOMPOS may dominate the DGAgri info on DOMM indirectly via the support for NTRD
             $ (     P_Result(MS,"DOMM",S_RowsEst,ExAnte,"DGAgri1")
                and  (NOT SUM(DOMPOS,   P_Result(MS,DOMPOS,S_RowsEst,ExAnte,"DGagri1")
                                      + P_Result(MS,DOMPOS,S_RowsEst,ExAnte,"Expert")  )))
     - SUM(DOMPOS, P_Result(MS,DOMPOS,S_RowsEst,ExAnte,"Support"))
*            -- If there are no DGAgri supports for total demand or if there is more precise info
*               use the DOMPOS assigned above or already assigned in define_stats_and_supports
             $ (     (NOT  P_Result(MS,"DOMM",S_RowsEst,ExAnte,"DGAgri1"))
                or   SUM(DOMPOS,   P_Result(MS,DOMPOS,S_RowsEst,ExAnte,"DGagri1")
                                 + P_Result(MS,DOMPOS,S_RowsEst,ExAnte,"Expert")   ));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e31"></a>
## P_Result (l. 540-541)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_rmAggSup_Step2`: P_Result(rmAggSup, ., ., ExAnte, "Step2"): the members' Step2 summed (of the market balances and levels with an aggregate's DGAgri1, over the members without their own; NTRD.DDGS and GROF.FPRO over all).

```gams
P_Result(rmAggSup,"NTRD","DDGS",ExAnte,"Step2")
  = SUM(MS_TO_RMSAGG(MS,rmAggSup), p_result(MS,"NTRD","DDGS",ExAnte,"Step2"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e32"></a>
## P_Result (l. 542-543)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_rmAggSup_Step2`: P_Result(rmAggSup, ., ., ExAnte, "Step2"): the members' Step2 summed (of the market balances and levels with an aggregate's DGAgri1, over the members without their own; NTRD.DDGS and GROF.FPRO over all).

```gams
P_Result(rmAGGSup,"GROF","FPRO",ExAnte,"Step2")
  = SUM(MS_TO_RMSAGG(MS,rmAggSup), p_result(MS,"GROF","FPRO",ExAnte,"Step2"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e33"></a>
## P_Result (l. 545-551)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_NTRD_DDGS_Support`: P_Result(MS, "NTRD", "DDGS", ExAnte, "Support"): Step2's less 90% of its aggregates' net exports, spread by its share of their GROF.FPRO.

```gams
    P_Result(MS,"NTRD","DDGS",ExAnte,"Support")
      $ SUM(MS_TO_RMSAGG(MS,rmAggSup), P_Result(rmAggSup,"GROF","FPRO",ExAnte,"Step2"))
    =  P_Result(MS,"NTRD","DDGS",ExAnte,"Step2")
*        Reduce aggregated Step2 net exports of DDGS by 90%, as most of DDGS will end up in EU rather than in rest of the world
    -  0.9 * SUM(MS_TO_RMSAGG(MS,rmAggSup), P_Result(rmAggSup,"NTRD","DDGS",ExAnte,"Step2"))
*        Shares of FPRO consumption are indicative of capacity to digest DDGS
           * P_Result(MS,"GROF","FPRO",ExAnte,"Step2") / SUM(MS_TO_RMSAGG(MS,rmAggSup), P_Result(rmAggSup,"GROF","FPRO",ExAnte,"Step2"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e34"></a>
## P_Result (l. 553-555)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_FEDM_DDGS_Support`: P_Result(MS, "FEDM", "DDGS", ExAnte, "Support"): Support1's less the NTRD correction, at least 0.1.

```gams
P_Result(MS,"FEDM","DDGS",ExAnte,"Support") $ P_Result(MS,"FEDM","DDGS",ExAnte,"Support1")
  = P_Result(MS,"FEDM","DDGS",ExAnte,"Support1")
  - MIN(P_Result(MS,"FEDM","DDGS",ExAnte,"Support1")-.1,(P_Result(MS,"NTRD","DDGS",ExAnte,"Support")-P_Result(MS,"NTRD","DDGS",ExAnte,"Support1")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e35"></a>
## P_Result (l. 557-558)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_DOMM_DDGS_Support`: P_Result(MS, "DOMM", "DDGS", ExAnte, "Support"): FEDM's.

```gams
P_Result(MS,"DOMM","DDGS",ExAnte,"Support") $ P_Result(MS,"FEDM","DDGS",ExAnte,"Support")
  = P_Result(MS,"FEDM","DDGS",ExAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e36"></a>
## P_Result (l. 565)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_trade_series`: P_Result(MS, "IMPT" / "EXPT", S_RowsEst, ExAnte, "series"): the supports before the correction.

```gams
P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") = P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e37"></a>
## P_Result (l. 566)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_trade_series`: P_Result(MS, "IMPT" / "EXPT", S_RowsEst, ExAnte, "series"): the supports before the correction.

```gams
P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") = P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e38"></a>
## P_Result (l. 567-569)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_NTRD_series`: P_Result(MS, "NTRD", S_RowsEst, ExAnte, "series"): the old implied NTRD, EXPT - IMPT.

```gams
P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series")
  $ (P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") or P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series"))
  = (P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series")-P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e39"></a>
## P_Result (l. 572-577)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_IMPT_Support`: P_Result(MS, "IMPT", S_RowsEst, ExAnte, "Support"): the NTRD change relative to gross trade subtracted from the old import support.

```gams
    P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support") $ ((   P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series")
                                                        + P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series")) GT 1.E-6)
     = P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series")
*           -- Change relative to total gross trade is substracted from old import support
     * (1. -(P_Result(MS,"NTRD",S_RowsEst,ExAnte,"Support") - P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series") )
           /(P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") + P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") ) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e40"></a>
## P_Result (l. 580-585)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_EXPT_Support`: P_Result(MS, "EXPT", S_RowsEst, ExAnte, "Support"): the NTRD change relative to gross trade added to the old export support.

```gams
    P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support") $ ((   P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series")
                                                        + P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series")) GT 1.E-6)
     = P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series")
*        -- Change relative to total gross trade is added to old export support
     * (1. +(P_Result(MS,"NTRD",S_RowsEst,ExAnte,"Support") - P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series") )
           /(P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") + P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") ) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e41"></a>
## P_Result (l. 587-588)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_trade_series_reset`: P_Result(MS, "IMPT" / "EXPT", S_RowsEst, ExAnte, "series"): emptied before the estimates.

```gams
P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") = 0;
P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e42"></a>
## P_Result (l. 591-593)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_IMPT_series`: P_Result(MS, "IMPT", S_RowsEst, ExAnte, "series") with an old NTRD: at least 1E-6 BASM, increased by any negative exports.

```gams
P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series") $  P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series")
 = MAX(1.E-6*P_Result(MS,"IMPT",S_RowsEst,ExAnte,"BASM"),P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support"))
 + MAX(0.,-P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e43"></a>
## P_Result (l. 596-598)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_EXPT_series`: P_Result(MS, "EXPT", S_RowsEst, ExAnte, "series") with an old NTRD: at least 1E-6 BASM, increased by any negative imports.

```gams
P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series") $  P_Result(MS,"NTRD",S_RowsEst,ExAnte,"series")
 = MAX(1.E-6*P_Result(MS,"EXPT",S_RowsEst,ExAnte,"BASM"),P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support"))
 + MAX(0.,-P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e44"></a>
## P_Result (l. 600-601)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_trade_Support`: P_Result(MS, "IMPT" / "EXPT", S_RowsEst, ExAnte, "Support"): the estimates.

```gams
P_Result(MS,"IMPT",S_RowsEst,ExAnte,"Support") =  P_Result(MS,"IMPT",S_RowsEst,ExAnte,"series");
P_Result(MS,"EXPT",S_RowsEst,ExAnte,"Support") =  P_Result(MS,"EXPT",S_RowsEst,ExAnte,"series");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e45"></a>
## P_Result (l. 608)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_tradeEst_SUGB`: P_Result(MS, tradeEst, "SUGB", ExAnte, "support"): the sugar beet trade's expert support.

```gams
P_Result(MS,tradeEst,"SUGB",ExAnte,"support") = P_Result(MS,tradeEst,"SUGB",ExAnte,"expert") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e46"></a>
## P_Result (l. 613-617)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_EAAG_Support`: P_Result(MS, "EAAG", ., exAnte, "Support") with DG AGRI's price and production, or with an expert price and a quota: removed.

```gams
P_Result(MS,"EAAG",S_RowsEst,exAnte,"Support") $ (    P_Result(MS,"UVAG",S_RowsEst,exAnte,"Expert")
                                                  AND (   sum(PRCD(SECOD,S_RowsEst) $ S_RowsEst(SECOD),
                                                              P_RESULT(MS,"QUTS",SECOD,exAnte,"p_data"))
                                                       OR P_RESULT(MS,"QUTS",S_RowsEst,exAnte,"p_data")))
= 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e47"></a>
## P_Result (l. 624-629)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_MCACT_LEVL_Support`: P_Result(MS, MCACT, "LEVL", ExAnte, "Support"): the crop areas scaled to close 67% of their gap to UAAR.

```gams
P_Result(MS,S_ColsEst,"LEVL",ExAnte,"Support") $ (    SUM(SAMEAS(MCACT,S_ColsEst),
                                                           P_Result(MS,MCACT,"LEVL",ExAnte,"Support"))
                                                  and P_Result(MS,"UAAR","LEVL",ExAnte,"Support"))
  =  P_Result(MS,S_ColsEst,"LEVL",Exante,"Support")
  *  (0.67*P_Result(MS,"UAAR","LEVL",ExAnte,"Support")+0.33*SUM(MCACT, P_Result(MS,MCACT,"LEVL",ExAnte,"Support")))
  / SUM(MCACT, P_Result(MS,MCACT,"LEVL",ExAnte,"Support"));
```

Departures from CAPRI: the port writes 1 - 0.67 for CAPRI's 0.33 (the last digit may differ); the domain condition and the loops in the caller (eu_supports.eu_supports).

<a id="e48"></a>
## P_Result (l. 641-646)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_GROF_young`: P_Result(MS, "GROF", "IPIG" / "ICHI" / "ILAM", ExAnte, "Support") without an external one: the young animals of the breeding and fattening activities (SOWS and PIGF, HENS and POUF, SHGM and SHGF) in 1000 heads.

```gams
P_Result(MS,"GROF","IPIG",ExAnte,"Support")
  $ (    (SUM(External, P_Result(MS,"GROF","IPIG",ExAnte,External)) EQ 0.)
     and (     SUM(External, P_Result(MS,"SOWS","LEVL",ExAnte,External))
          or   SUM(External, P_Result(MS,"PIGF","LEVL",ExAnte,External))) )
  = (P_Result(MS,"SOWS","LEVL",ExAnte,"Support")*P_Result(MS,"SOWS","IPIG",ExAnte,"Support")
  +  P_Result(MS,"PIGF","LEVL",ExAnte,"Support")*P_Result(MS,"PIGF","IPIG",ExAnte,"Support"))/1000.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e49"></a>
## P_Result (l. 648-652)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_GROF_young_Y`: P_Result(MS, "GROF", "YPIG" / "YCHI" / "YLAM", ExAnte, "Support") without an external one: the IPIG / ICHI / ILAM support.

```gams
P_Result(MS,"GROF","YPIG",ExAnte,"Support")
  $ (    (SUM(External, P_Result(MS,"GROF","YPIG",ExAnte,External)) EQ 0.)
     and (     SUM(External, P_Result(MS,"SOWS","LEVL",ExAnte,External))
          or   SUM(External, P_Result(MS,"PIGF","LEVL",ExAnte,External))) )
  = P_Result(MS,"GROF","IPIG",ExAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e50"></a>
## P_Result (l. 657-662)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_GROF_young`: P_Result(MS, "GROF", "IPIG" / "ICHI" / "ILAM", ExAnte, "Support") without an external one: the young animals of the breeding and fattening activities (SOWS and PIGF, HENS and POUF, SHGM and SHGF) in 1000 heads.

```gams
P_Result(MS,"GROF","ICHI",ExAnte,"Support")
  $ (    (SUM(External, P_Result(MS,"GROF","ICHI",ExAnte,External)) EQ 0.)
     and (     SUM(External, P_Result(MS,"HENS","LEVL",ExAnte,External))
          or   SUM(External, P_Result(MS,"POUF","LEVL",ExAnte,External))) )
  = (P_Result(MS,"HENS","LEVL",ExAnte,"Support")*P_Result(MS,"HENS","ICHI",ExAnte,"Support")
  +  P_Result(MS,"POUF","LEVL",ExAnte,"Support")*P_Result(MS,"POUF","ICHI",ExAnte,"Support"))/1000.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e51"></a>
## P_Result (l. 664-668)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_GROF_young_Y`: P_Result(MS, "GROF", "YPIG" / "YCHI" / "YLAM", ExAnte, "Support") without an external one: the IPIG / ICHI / ILAM support.

```gams
P_Result(MS,"GROF","YCHI",ExAnte,"Support")
  $ (    (SUM(External, P_Result(MS,"GROF","YCHI",ExAnte,External)) EQ 0.)
     and (     SUM(External, P_Result(MS,"HENS","LEVL",ExAnte,External))
          or   SUM(External, P_Result(MS,"POUF","LEVL",ExAnte,External))) )
  = P_Result(MS,"GROF","ICHI",ExAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e52"></a>
## P_Result (l. 673-678)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_GROF_young`: P_Result(MS, "GROF", "IPIG" / "ICHI" / "ILAM", ExAnte, "Support") without an external one: the young animals of the breeding and fattening activities (SOWS and PIGF, HENS and POUF, SHGM and SHGF) in 1000 heads.

```gams
P_Result(MS,"GROF","ILAM",ExAnte,"Support")
  $ (    (SUM(External, P_Result(MS,"GROF","ILAM",ExAnte,External)) EQ 0.)
     and (     SUM(External, P_Result(MS,"SHGM","LEVL",ExAnte,External))
          or   SUM(External, P_Result(MS,"SHGF","LEVL",ExAnte,External))) )
  = (P_Result(MS,"SHGM","LEVL",ExAnte,"Support")*P_Result(MS,"SHGM","ILAM",ExAnte,"Support")
  +  P_Result(MS,"SHGF","LEVL",ExAnte,"Support")*P_Result(MS,"SHGF","ILAM",ExAnte,"Support"))/1000.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e53"></a>
## P_Result (l. 680-684)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_GROF_young_Y`: P_Result(MS, "GROF", "YPIG" / "YCHI" / "YLAM", ExAnte, "Support") without an external one: the IPIG / ICHI / ILAM support.

```gams
P_Result(MS,"GROF","YLAM",ExAnte,"Support")
  $ (    (SUM(External, P_Result(MS,"GROF","YLAM",ExAnte,External)) EQ 0.)
     and (     SUM(External, P_Result(MS,"SHGM","LEVL",ExAnte,External))
          or   SUM(External, P_Result(MS,"SHGF","LEVL",ExAnte,External))) )
  = P_Result(MS,"GROF","ILAM",ExAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e54"></a>
## p_result (l. 710-711)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `p_result_MrkBalee_nonneg`: p_result(MS, MrkBalee, s_rowsEst, exante, "Support") but NTRD: not below zero.

```gams
p_result(MS,MrkBalee,s_rowsEst,exante,"Support") $ (NOT SAMEAS(MrkBaleE,"NTRD"))
  = max(0,p_result(MS,MrkBalee,s_rowsEst,exante,"Support"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e55"></a>
## P_Result (l. 719-731)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_DGAgri`: P_Result(MS, ., ., ExAnte, "TrustLevl") of a support from the member's own DG AGRI outlook: 5, +1 for GROF, MAPR, DOMM and HCOM, +2 for the meats, -2 for SGMI.

```gams
    P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl") $ (     P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri")
                                                         and  (   P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
                                                               EQ P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Support")))
                             = 5
                             + 1  $ (SAMEAS(S_ColsEst,"GROF") OR SAMEAS(S_ColsEst,"MAPR") OR SAMEAS(S_ColsEst,"DOMM")
*                                   also for HCOM after deletion of competing support for INHA (about line 538) has been removed
                                     or SAMEAS(S_ColsEst,"HCOM") )
*                            For meats often no supplementing LEVL information from DGAgri:
                             + 2 $ R_T_OAGG("MEAS",S_RowsEst)
*                            SGMI is usually far less important than SGMT and should not dominate the results
                             - 2 $ (SAMEAS(s_rowsest,"sgmi") )
$ifi %aglinkTightLink%==on   + 2
                             ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e56"></a>
## P_Result (l. 735-749)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_rmAggSup`: P_Result(MS, ., ., ExAnte, "TrustLevl") of a support from the aggregate's outlook only: 3, +1 for GROF, MAPR and DOMM, -2 for SGMI.

```gams
    P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl") $  (    (NOT P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri"))
                                                            and P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
*                                                           avoids modification of expert trustlevels
*                                                           which might be identical to DG Agri by chance (UAAR.LEVL):
                                                            and (NOT P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Expert"))
                                                            and (   P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
                                                                 EQ P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Support")))
                             = 3
                             + 1  $ (SAMEAS(S_ColsEst,"GROF") OR SAMEAS(S_ColsEst,"MAPR") OR SAMEAS(S_ColsEst,"DOMM"))
*pw210419 Deactivate emphasis on meats as they interfere with calory targets:
*                             + 2 $ R_T_OAGG("MEAS",S_RowsEst)
*                            SGMI is usually far less important than SGMT and should not dominate the results
                             - 2 $ (SAMEAS(s_rowsest,"sgmi") )
$ifi %aglinkTightLink%==on   + 3
                             ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e57"></a>
## P_Result (l. 752-761)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_trade`: P_Result(MS, ., ., ExAnte, "TrustLevl") of IMPT, EXPT, NTRD and the levels with DGAgri1, without an expert.

```gams
    P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl") $ (   P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
                                                           $  (NOT P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Expert"))
                                                           $  (   sameas(S_ColsEst,"IMPT") or sameas(S_ColsEst,"EXPT")
                                                               or sameas(S_ColsEst,"NTRD") or sameas(S_RowsEst,"LEVL") )
                                                           )
                             = 5
$ifi %aglinkTightLink%==on   + 2
*                                    To account for DGAgri1 LEVL/HERD that was only inferred from Grof:
$ifi %aglinkTightLink%==on   - 5 $  ((NOT PACT_TO_IO(S_ColsEst,"ICOW")) $ PACT_TO_IO(S_ColsEst,"FCER") )
                             ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e58"></a>
## P_Result (l. 767-770)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_groups`: P_Result(MS, "CERE" / "OILS", "LEVL", ExAnte, "TrustLevl") with DGAgri1, without an expert.

```gams
P_Result(MS,S_ColsEst,"LEVL",ExAnte,"TrustLevl") $  (     P_Result(MS,S_ColsEst,"LEVL",ExAnte,"DGAgri1")
                                                        $ (NOT P_Result(MS,S_ColsEst,"LEVL",ExAnte,"Expert"))
                                                        $ (sameas(S_ColsEst,"CERE") or sameas(S_ColsEst,"OILS") ))
    = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e59"></a>
## P_Result (l. 774-785)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_MAACT`: P_Result(MS, MAACT, "LEVL", ExAnte, "TrustLevl") of a support from DGAgri1: 5, less 3 (+1.5 where HERD is the level) where extrapolated, less 2 for the activities not using young cows.

```gams
    P_Result(MS,MAACT,"LEVL",ExAnte,"TrustLevl") $  (     P_Result(MS,MAACT,"LEVL",ExAnte,"DGAgri1")
                                                            and (   P_Result(MS,MAACT,"LEVL",ExAnte,"DGAgri1")
                                                                 EQ P_Result(MS,MAACT,"LEVL",ExAnte,"Support")))

                             = 5 -( 3
*                    Avoid double counting of extrapolated information that was copied from LEVL to HERD above
              +1.5 $ (P_Result(MS,MAACT,"HERD",ExAnte,"DGAgri1") EQ P_Result(MS,MAACT,"LEVL",ExAnte,"DGAgri1")))
            $ (P_Result(MS,MAACT,"LEVL",ExAnte,"DGAgri1") EQ P_Result(MS,MAACT,"LEVL",ExAnte,"Extrap"))
$ifi %aglinkTightLink%==on   + 2
*                                    To account for DGAgri1 LEVL/HERD that was only inferred from Grof:
                             - 2 $  (NOT PACT_TO_IO(MAACT,"ICOW"))
            ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e60"></a>
## P_Result (l. 791-793)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_quota`: P_Result(MS, "EXPE" / "GROF", ., exAnte, "TrustLevl") with an expert price and a quota, or with a quota on a product (from 2006): a fifth.

```gams
P_Result(MS,"EXPE",S_RowsEst,exAnte,"TrustLevl") $ (    P_Result(MS,"UVAG",S_RowsEst,exAnte,"Expert")
                                                    AND P_result(MS,"QUTS",S_RowsEst,exAnte,"p_data"))
= P_Result(MS,"EXPE",S_RowsEst,exAnte,"TrustLevl") / 5.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e61"></a>
## P_Result (l. 798-803)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_yield`: P_Result(MS, ., ., exAnte, "TrustLevl") of a yield (PACT_TO_Y) from DGAgri1: 3, the milk yields 3 + 4.

```gams
    P_Result(MS,S_ColsEst,S_RowsEst,exAnte,"TrustLevl") $ (    (  P_Result(MS,S_ColsEst,S_RowsEst,exAnte,"DgAgri1")
                                                               EQ P_Result(MS,S_ColsEst,S_RowsEst,exAnte,"Support"))
                                                           and P_Result(MS,S_ColsEst,S_RowsEst,exAnte,"Support")
                                                           and PACT_TO_Y(S_ColsEst,S_RowsEst))
*              COMI is very stable => extrapolation (stored on "DGagri1" at this point) is quite reliable
        = 3. + 4 $ SAMEAS(S_RowsEst,"COMI");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e62"></a>
## P_Result (l. 809-816)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_quota`: P_Result(MS, "EXPE" / "GROF", ., exAnte, "TrustLevl") with an expert price and a quota, or with a quota on a product (from 2006): a fifth.

```gams
    P_Result(MS,"GROF",S_RowsEst,ExAnte,"TrustLevl") $ ( SUM(PRCD(SECOD,S_RowsEst) $ S_RowsEst(SECOD),
                                                                 P_RESULT(MS,"QUTS",SECOD,exAnte,"p_data"))
*                                                       Probably this should only apply to DG Agri supports:
                                                        and  (    P_Result(MS,"GROF",S_RowsEst,ExAnte,"DGAgri1")
                                                              EQ  P_Result(MS,"GROF",S_RowsEst,ExAnte,"Support"))
                                                        and  P_Result(MS,"GROF",S_RowsEst,ExAnte,"DGAgri1")
                                                        AND (calyea(exAnte) ge calyea("2006")) )
    = P_Result(MS,"GROF",S_RowsEst,ExAnte,"TrustLevl") / 5.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e63"></a>
## P_Result (l. 829-835)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_Longrun1`: P_Result(MS, ., ., ExAnte, "TrustLevl") beyond %lst_dgagri% of a DGAgri1 with Longrun1, without an expert: raised by up to 80% by 2050, at most 10.

```gams
P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl") $ (    P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
                                                       $   P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"longrun1")
                                                       $  (NOT P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Expert"))
                                                       $  (OrdT(exAnte) GT OrdT("%lst_dgagri%")))
                                                 = MIN(10.,P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl")
                                                          *(1 + .8 * ((min(ORDT("2050"),ORDT(ExAnte))-ORDT("%lst_dgagri%"))
                                                                     /(ORDT("2050")-ORDT("%lst_dgagri%"))))) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e64"></a>
## P_Result (l. 847-850)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_UVAG`: P_Result(MS, "UVAG", ., exAnte, "TrustLevl") of DG AGRI's own price.

```gams
P_Result(MS,"UVAG",S_RowsEst,exAnte,"TrustLevl") $ (    P_Result(MS,"UVAG",S_RowsEst,exAnte,"DgAgri")
                                                   and (   P_Result(MS,"UVAG",S_RowsEst,exAnte,"DgAgri1")
                                                        EQ P_Result(MS,"UVAG",S_RowsEst,exAnte,"Support")))
    = 3.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e65"></a>
## P_Result (l. 853-857)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_UVAG_agg`: P_Result(MS, "UVAG", ., exAnte, "TrustLevl") of the aggregate's price.

```gams
P_Result(MS,"UVAG",S_RowsEst,ExAnte,"TrustLevl") $  (   (NOT  P_Result(MS,"UVAG",S_RowsEst,exAnte,"DgAgri"))
                                                    and P_Result(MS,"UVAG",S_RowsEst,exAnte,"DgAgri1")
                                                    and (   P_Result(MS,"UVAG",S_RowsEst,exAnte,"DgAgri1")
                                                         EQ P_Result(MS,"UVAG",S_RowsEst,exAnte,"Support")))
    = .5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e66"></a>
## P_Result (l. 862-864)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_TrustLevl_UVAD`: P_Result(MS, "UVAD", ., exAnte, "TrustLevl") of a support from DGAgri1.

```gams
P_Result(MS,"UVAD",S_RowsEst,exAnte,"TrustLevl") $ (  P_Result(MS,"UVAD",S_RowsEst,exAnte,"DgAgri1")
                                                   EQ P_Result(MS,"UVAD",S_RowsEst,exAnte,"Support"))
    = .3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e67"></a>
## P_Result (l. 869-871)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_DGAgri_removed`: P_Result(MS, ., ., ExAnte, "DGAgri" / "DGAgri1") beyond %lst_dgagri%, and DGAgri1 where neither the member nor its EU part has DGAgri: removed.

```gams
P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri")   $  (    P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
                                                       $  (OrdT(exAnte) GT OrdT("%lst_dgagri%")))
                                                 =  0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e68"></a>
## P_Result (l. 873-875)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_DGAgri_removed`: P_Result(MS, ., ., ExAnte, "DGAgri" / "DGAgri1") beyond %lst_dgagri%, and DGAgri1 where neither the member nor its EU part has DGAgri: removed.

```gams
P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1") $  (     P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
                                                       $   (OrdT(exAnte) GT OrdT("%lst_dgagri%")))
                                                 = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e69"></a>
## P_Result (l. 877-881)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_DGAgri_removed`: P_Result(MS, ., ., ExAnte, "DGAgri" / "DGAgri1") beyond %lst_dgagri%, and DGAgri1 where neither the member nor its EU part has DGAgri: removed.

```gams
P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1") $  (     P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri1")
                                                       $   (NOT (  P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"DGAgri")
                                                                or SUM(MS_TO_RMSAGG(MS,EUparts),
                                                                   P_Result(EUparts,S_ColsEst,S_RowsEst,ExAnte,"DGAgri")))))
                                                 = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e70"></a>
## P_Result (l. 883-886)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_wVarErr`: P_Result(MS, ., ., exAnte, "wVarErr") without an expert, with a trust level: (max(0.1, |support|) x 0.05 / 3 x 10 / TrustLevl)^2.

```gams
P_Result(MS,S_ColsEst,S_RowsEst,exAnte,"wVarErr") $ (   (Not P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Expert"))
                                                    and P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl"))
  = SQR(max(.1,abs(P_Result(MS,S_ColsEst,S_RowsEst,ExAnte,"Support")))
       * 0.05 / 3 * (10/  P_Result(MS,S_ColsEst,S_RowsEst,exAnte,"TrustLevl")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e71"></a>
## P_Result (l. 891-892)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_wVarErr_trade`: P_Result(MS, "IMPT" / "EXPT", ., ExAnte, "wVarErr") with an NTRD support: the standard deviation x 5.

```gams
P_Result(MS,"IMPT",S_RowsEst,ExAnte,"wVarErr") $ P_Result(MS,"NTRD",S_RowsEst,ExAnte,"Support")
    = P_Result(MS,"IMPT",S_RowsEst,ExAnte,"wVarErr") * SQR(5);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).

<a id="e72"></a>
## P_Result (l. 894-895)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_eu_supports.py`, `P_Result_wVarErr_trade`: P_Result(MS, "IMPT" / "EXPT", ., ExAnte, "wVarErr") with an NTRD support: the standard deviation x 5.

```gams
P_Result(MS,"EXPT",S_RowsEst,ExAnte,"wVarErr") $ P_Result(MS,"NTRD",S_RowsEst,ExAnte,"Support")
    = P_Result(MS,"EXPT",S_RowsEst,ExAnte,"wVarErr") * SQR(5);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (eu_supports.eu_supports).
