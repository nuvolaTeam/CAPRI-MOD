# pol_input/mquota_update.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/pol_input/mquota_update.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 14 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [32](#e1) | `p_MQuotaDat` | `capri_mod.pipeline.captrd.equations.mquota_update.p_MQuotaDat_BL` | ported |
| [67](#e2) | `PMquotaReg` | `capri_mod.pipeline.captrd.equations.mquota_update.PMquotaReg_QUTtot` | ported |
| [70-71](#e3) | `PMquotaReg` | `capri_mod.pipeline.captrd.equations.mquota_update.PMquotaReg_QUTtot_before2004` | ported |
| [73](#e4) | `PPQuotas` | `capri_mod.pipeline.captrd.equations.mquota_update.PPQuotas_QTot` | ported |
| [83-87](#e5) | `PPQuotas` | `capri_mod.pipeline.captrd.equations.mquota_update.PPQuotas_QDel_QDir` | ported |
| [90-91](#e6) | `PPQuotas` | `capri_mod.pipeline.captrd.equations.mquota_update.PPQuotas_Deli_DirS` | ported |
| [97-98](#e7) | `PPQuotas` | `capri_mod.pipeline.captrd.equations.mquota_update.PPQuotas_BASM` | ported |
| [102-103](#e8) | `PPQuotas` | `capri_mod.pipeline.captrd.equations.mquota_update.PPQuotas_QdelFac` | ported |
| [107-119](#e9) | `PPQuotas` | `capri_mod.pipeline.captrd.equations.mquota_update.PPQuotas_QdelFac` | ported |
| [123-124](#e10) | `PPQuotas` | `capri_mod.pipeline.captrd.equations.mquota_update.PPQuotas_QdelFac` | ported |
| [133-148](#e11) | `%3` | `capri_mod.pipeline.captrd.equations.mquota_update.p_data_QUTA_COMI` | ported |
| [151-163](#e12) | `%3` | `capri_mod.pipeline.captrd.equations.mquota_update.p_data_QUTB_COMI` | ported |
| [166-167](#e13) | `%3` | `capri_mod.pipeline.captrd.equations.mquota_update.p_data_Quotas_COMI_BASM` | ported |
| [169](#e14) | `%3` | `capri_mod.pipeline.captrd.equations.mquota_update.p_data_QUTS_COMI` | ported |

<a id="e1"></a>
## p_MQuotaDat (l. 32)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `p_MQuotaDat_BL`: p_MQuotaDat("BL000000", MQuotaInfo, simyy): Belgium and Luxembourg's quota data summed.

```gams
p_MQuotaDat("BL000000",MQuotaInfo,simyy) = p_MQuotaDat("BE000000",MQuotaInfo,simyy) + p_MQuotaDat("LU000000",MQuotaInfo,simyy) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e2"></a>
## PMquotaReg (l. 67)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `PMquotaReg_QUTtot`: PMquotaReg(MS, "QUTtot", Years): the total quota in t (the table's 1000 t x 1000).

```gams
PMquotaReg(MS,"QUTtot",%1) = PMquotaReg(MS,"QUTtot",%1) * 1000;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e3"></a>
## PMquotaReg (l. 70-71)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `PMquotaReg_QUTtot_before2004`: PMquotaReg(MS, "QUTtot", Years) before 2004: the delivery and direct-sales quotas summed.

```gams
PMquotaReg(MS,"QUTtot",%1)  $ (%2(%1) LT %2("2004"))
                      = (p_MQuotaDat(MS,"QUTdel",%1)+p_MQuotaDat(MS,"QUTdir",%1));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e4"></a>
## PPQuotas (l. 73)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `PPQuotas_QTot`: PPQuotas(MS, "QTot", Years): the total quota.

```gams
PPQuotas(MS,"QTot",%1) = PMquotaReg(MS,"QUTtot",%1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e5"></a>
## PPQuotas (l. 83-87)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `PPQuotas_QDel_QDir`: PPQuotas(MS, "QDel" / "QDir", Years): the total quota split by the delivery and direct-sales quotas' shares (where their sum is nonzero). Returns (QDel, QDir).

```gams
PPQuotas(MS,"QDel",%1) $ (p_MQuotaDat(MS,"QUTdel",%1)+p_MQuotaDat(MS,"QUTdir",%1))
                          = p_MQuotaDat(MS,"QUTDel",%1)*PPQuotas(MS,"QTot",%1)/(p_MQuotaDat(MS,"QUTdel",%1)+p_MQuotaDat(MS,"QUTdir",%1));

PPQuotas(MS,"QDir",%1) $ (p_MQuotaDat(MS,"QUTdel",%1)+p_MQuotaDat(MS,"QUTdir",%1))
                          = p_MQuotaDat(MS,"QUTDir",%1)*PPQuotas(MS,"QTot",%1)/(p_MQuotaDat(MS,"QUTdel",%1)+p_MQuotaDat(MS,"QUTdir",%1));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e6"></a>
## PPQuotas (l. 90-91)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `PPQuotas_Deli_DirS`: PPQuotas(MS, "Deli" / "DirS", Years): the observed deliveries and direct sales.

```gams
PPQuotas(MS,"Deli",%1)= p_MQuotaDat(MS,"Delivs",%1);
PPQuotas(MS,"DirS",%1)= p_MQuotaDat(MS,"DSTotl",%1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e7"></a>
## PPQuotas (l. 97-98)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `PPQuotas_BASM`: PPQuotas(MS, PSQTYPE, "BASM"): the mean over the base years with a value (where there is one).

```gams
PPQuotas(MS,PSQTYPE,"BASM") $ SUM(BASYRSM $ PPQuotas(MS,PSQTYPE,BASYRSM),1)
    = SUM(BASYRSM, PPQuotas(MS,PSQTYPE,BASYRSM))/SUM(BASYRSM $ PPQuotas(MS,PSQTYPE,BASYRSM),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e8"></a>
## PPQuotas (l. 102-103)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `PPQuotas_QdelFac`: PPQuotas(MS, "QdelFac", exAnte): the delivery quota's factor, the base delivery quota over the base deliveries; 1 for AT, DE, FR, FI, UK, SE, IT, CY, CZ, HU and PL; Malta the mean of 1 and its own.

```gams
PPQuotas(MS,"QdelFac",exAnte_temp) $  (PPQuotas(MS,"QDel","BASM")  AND PPQuotas(MS,"Deli","BASM"))
           = PPQuotas(MS,"Qdel","BASM")/PPQuotas(MS,"Deli","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e9"></a>
## PPQuotas (l. 107-119)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `PPQuotas_QdelFac`: PPQuotas(MS, "QdelFac", exAnte): the delivery quota's factor, the base delivery quota over the base deliveries; 1 for AT, DE, FR, FI, UK, SE, IT, CY, CZ, HU and PL; Malta the mean of 1 and its own.

```gams
PPQuotas(MS,"QdelFac",exAnte_temp)  $ (
              SAMEAS(MS,"AT000000") Or
              SAMEAS(MS,"DE000000") Or
              SAMEAS(MS,"FR000000") Or
              SAMEAS(MS,"FI000000") Or
              SAMEAS(MS,"UK000000") Or
              SAMEAS(MS,"SE000000") Or
              SAMEAS(MS,"IT000000") Or
              SAMEAS(MS,"CY000000") Or
              SAMEAS(MS,"CZ000000") Or
              SAMEAS(MS,"HU000000") Or
              SAMEAS(MS,"PL000000")
              ) = 1.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e10"></a>
## PPQuotas (l. 123-124)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `PPQuotas_QdelFac`: PPQuotas(MS, "QdelFac", exAnte): the delivery quota's factor, the base delivery quota over the base deliveries; 1 for AT, DE, FR, FI, UK, SE, IT, CY, CZ, HU and PL; Malta the mean of 1 and its own.

```gams
PPQuotas(MS,"QdelFac",exAnte_temp)  $ ( (SAMEAS(MS,"MT000000"))  and PPQuotas(MS,"Deli","BASM"))
             = (1+(PPQuotas(MS,"Qdel","BASM")/PPQuotas(MS,"Deli","BASM")-1.)/2);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e11"></a>
## %3 (l. 133-148)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `p_data_QUTA_COMI`: p_data(MS, "QUTA", "COMI", exAnte): the dairies' quota, the base deliveries (PRCM) at the total quota's change and, after the last ex-post year, the delivery factor; without a base quota the total quota's share of PRCM in the milk use (t / 1000).

```gams
    %3(MS,"QUTA","COMI",exAnte_temp) $ (PPQuotas(MS,"Qtot",exAnte_temp) and %3(MS,"PRCM","COMI","%4"))
*                start from BASM
              =( %3(MS,"PRCM","COMI","%4")
*                change in total official quotas relative to bas
              * (PPQuotas(MS,"Qtot",exAnte_temp)/PPQuotas(MS,"Qtot","BASM"))
*                factor for correction of over/underderivery in BAS (but no adjustment in expost period)
              * (PPQuotas(MS,"QdelFac",exAnte_temp)  $      (%2(exAnte_temp) GT %2("Lst_Expost"))
                +1.                                  $ (NOT (%2(exAnte_temp) GT %2("Lst_Expost")))))

                              $      PPQuotas(MS,"Qtot","BASM")

              +(PPQuotas(MS,"Qtot",exAnte_temp)/1000
              * %3(MS,"PRCM","COMI","%4")
              /(%3(MS,"HCOM","COMI","%4")+%3(MS,"PRCM","COMI","%4")))

                              $ (NOT PPQuotas(MS,"Qtot","BASM"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e12"></a>
## %3 (l. 151-163)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `p_data_QUTB_COMI`: p_data(MS, "QUTB", "COMI", exAnte): the direct sales' quota, the base direct sales (HCOM) at the total quota's change; without a base quota the total quota's share of HCOM in the milk use (t / 1000).

```gams
    %3(MS,"QUTB","COMI",exAnte_temp) $ (PPQuotas(MS,"Qtot",exAnte_temp) and %3(MS,"HCOM","COMI","%4"))
*                  if possible start from BASM
              = (  %3(MS,"HCOM","COMI","%4")
*                  change in total quotas relative to bas
                 * PPQuotas(MS,"Qtot",exAnte_temp)/PPQuotas(MS,"Qtot","BASM"))

                              $      PPQuotas(MS,"Qtot","BASM")
*
              + (  PPQuotas(MS,"Qtot",exAnte_temp)/1000
                 * %3(MS,"HCOM","COMI","%4")
                 /(%3(MS,"HCOM","COMI","%4")+%3(MS,"PRCM","COMI","%4")))

                              $ (NOT PPQuotas(MS,"Qtot","BASM"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e13"></a>
## %3 (l. 166-167)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `p_data_Quotas_COMI_BASM`: p_data(MS, Quotas, "COMI", "BASM"): each region's mean over the base years with a quota.

```gams
%3(MS,Quotas,"COMI","BASM")  $ SUM(BASYRSM $ %3(MS,Quotas,"COMI",BASYRSM),1)
    = SUM(BASYRSM, %3(MS,Quotas,"COMI",BASYRSM))/SUM(BASYRSM $ %3(MS,Quotas,"COMI",BASYRSM),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).

<a id="e14"></a>
## %3 (l. 169)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/mquota_update.py`, `p_data_QUTS_COMI`: p_data(MS, "QUTS", "COMI", exAnte): the quota, deliveries plus direct sales (Series).

```gams
%3(MS,"QUTS","COMI",exAnte_temp) = %3(MS,"QUTA","COMI",exAnte_temp) + %3(MS,"QUTB","COMI",exAnte_temp);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.milk_quotas).
