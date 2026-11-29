# scen/base_scenarios/CAP_2014_2020.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/scen/base_scenarios/CAP_2014_2020.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 5 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [135-141](#e1) | `loop` | `capri_mod.policy.equations.cap_2014_2020.p_2013_1307_AnnexII` | ported |
| [309-311](#e2) | `p_premDataE` | `capri_mod.policy.equations.cap_2014_2020.p_premDataE_DPGREEN_CEILVAL` | ported |
| [313-315](#e3) | `p_premDataE` | `capri_mod.policy.equations.cap_2014_2020.p_premDataE_share_CEILVAL` | ported |
| [336-343](#e4) | `p_premDataE` | `capri_mod.policy.equations.cap_2014_2020.p_premDataE_dp_bps_CEILVAL` | departure |
| [357-358](#e5) | `p_premDataE` | `capri_mod.policy.equations.cap_2014_2020.p_premDataE_AppType` | departure |

<a id="e1"></a>
## loop (l. 135-141)

CAPRI-MOD: `capri_mod/policy/equations/cap_2014_2020.py`, `p_2013_1307_AnnexII`: p_2013_1307_AnnexII(RALL, SIMYY) of a BPS year: its value, the year before's where it has none (None where neither has one; a value written 0 is one); the national ceiling natCeilCap14 is the filled Annex (l. 140-141).

```gams
loop(bpsyears,
    p_2013_1307_AnnexII(RALL,SIMYY) $ [sameas(bpsyears,simyy) and (not p_2013_1307_AnnexII(RALL,SIMYY))]
    = p_2013_1307_AnnexII(RALL,SIMYY-1);
);

 p_premDataE(MS,SIMYY,"NATCeilCAP14","CEILVAL") $ p_2013_1307_AnnexII(MS,SIMYY)
    = p_2013_1307_AnnexII(MS,SIMYY);
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_premDataE (l. 309-311)

CAPRI-MOD: `capri_mod/policy/equations/cap_2014_2020.py`, `p_premDataE_DPGREEN_CEILVAL`: p_premDataE(MS, BPSYEARS, "DPGREEN", "CEILVAL"): the greening ceiling, the greening share (0.3) of the national ceiling after the transfer.

```gams
p_premDataE(MS,BPSYEARS,"DPGREEN","CEILVAL") = p_dpGreeningShareCAP14(MS) * p_premDataE(MS,BPSYEARS,"natCeilCap14","CEILVAL");
p_premDataE(MS,BPSYEARS,"DPGREEN","PGSAPS") $(  p_premDataE(MS,BPSYEARS,"DPGREEN","CEILVAL")) = 1000;
p_premDataE(MS,BPSYEARS,"DPGREEN","AppType") $(  p_premDataE(MS,BPSYEARS,"DPGREEN","CEILVAL")) = perLevl;
```

Departures from CAPRI: none (the rate and type: p_premDataE_AppType and the settings).

<a id="e3"></a>
## p_premDataE (l. 313-315)

CAPRI-MOD: `capri_mod/policy/equations/cap_2014_2020.py`, `p_premDataE_share_CEILVAL`: p_premDataE(MS, BPSYEARS, scheme, "CEILVAL") of DPYOUNG, DPFIRHA and DPNATCO: the scheme's percentage of the national ceiling (p_BPSYF, p_BPSRED, p_BPSNATCO).

```gams
p_premDataE(MS,BPSYEARS,"DPYOUNG","CEILVAL") = p_BPSYF(MS,BPSYEARS)/100 * p_premDataE(MS,BPSYEARS,"natCeilCap14","CEILVAL");
p_premDataE(MS,BPSYEARS,"DPYOUNG","PGSAPS") = 1000;
p_premDataE(MS,BPSYEARS,"DPYOUNG","AppType")  $( p_premDataE(MS,BPSYEARS,"DPYOUNG","ceilval")) = perLevl;
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_premDataE (l. 336-343)

CAPRI-MOD: `capri_mod/policy/equations/cap_2014_2020.py`, `p_premDataE_dp_bps_CEILVAL`: p_premDataE(MS, BPSYEARS, "dp_bps" or "dpbps_SAPS", "CEILVAL"): the BPS ceiling (the SAPS one in the member states with the SAPS), the national ceiling less the coupled support of its regions (VCS, cotton: coupled, their sum), greening and the three shares' schemes (shares, their ceilings).

```gams
p_premDataE(MS,BPSYEARS,"dp_bps","CEILVAL") $(not DPCAP14_SAPS(MS))
  = p_premDataE(MS,BPSYEARS,"natCeilCap14","CEILVAL")
   - SUM((rs,psdpay_vcs)  $ map_rr(ms,rs), p_premDataE(rs,BPSYEARS,psdpay_vcs,"ceilval"))
   - SUM((rs,psdpay_cscs) $ map_rr(ms,rs), p_premDataE(rs,BPSYEARS,psdpay_cscs,"ceilval"))
  - p_premDataE(MS,BPSYEARS,"DPGREEN","CEILVAL")
  - p_premDataE(MS,BPSYEARS,"DPYOUNG","CEILVAL")
  - p_premDataE(MS,BPSYEARS,"DPFIRHA","CEILVAL")
  - p_premDataE(MS,BPSYEARS,"DPNATCO","CEILVAL");
```

Departures from CAPRI: the three shares' ceilings summed before they are subtracted (the same value up to rounding).

<a id="e5"></a>
## p_premDataE (l. 357-358)

CAPRI-MOD: `capri_mod/policy/equations/cap_2014_2020.py`, `p_premDataE_AppType`: p_premDataE(MS, BPSYEARS, scheme, "AppType") of the area schemes (DPGREEN, DPYOUNG, DPFIRHA, DPNATCO, dpbps_SAPS): per level where the member state has a ceiling of the scheme; None otherwise.

```gams
p_premDataE(MS,BPSYEARS,"dpbps_SAPS","PGSAPS") $(DPCAP14_SAPS(MS)) = 1000;
p_premDataE(MS,BPSYEARS,"dpbps_SAPS","apptype")$(DPCAP14_SAPS(MS)) = perLevl;
```

Departures from CAPRI: a ceiling above 0 (CAPRI's nonzero; a negative ceiling, not in the data, gets no type here); dpbps_SAPS per level where its ceiling is above 0 (CAPRI's in every SAPS member state).
