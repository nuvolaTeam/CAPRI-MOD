# policy/rd_logic.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/rd_logic.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 25 quoted blocks, 0 of them equations; 7 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [66-68](#e1) | `p_rdBudget` | `capri_mod.policy.equations.rd_logic.p_rdBudget_SRNUTS1` | departure |
| [73-75](#e2) | `p_rdBudget` | `capri_mod.policy.equations.rd_logic.p_rdBudget_MS` | departure |
| [96-97](#e3) | `p_landPartition` | `capri_mod.policy.equations.rd_logic.p_landPartition_SRNUTS1` | ported |
| [99-100](#e4) | `DATA` | `capri_mod.policy.equations.rd_logic.DATA_LEVL_nuts1a` | departure |
| [103-104](#e5) | `p_landPartition` | `capri_mod.policy.equations.rd_logic.p_landPartition_MS` | ported |
| [108-109](#e6) | `p_landPartition` | `capri_mod.policy.equations.rd_logic.p_landPartition_share` | departure |
| [117-118](#e7) | `p_fadn` | `capri_mod.policy.equations.rd_logic.p_fadn_BL000000` | ported |
| [121-122](#e8) | `p_fadn` | `capri_mod.policy.equations.rd_logic.p_fadn_Total` | ported |
| [124](#e9) | `p_fadn` | `capri_mod.policy.equations.rd_logic.p_fadn_Tot` | ported |
| [139-147](#e10) | `p_premDataE` | `capri_mod.policy.equations.rd_logic.p_premDataE_ceilval` | ported |
| [155-159](#e11) | `loop` | `capri_mod.policy.equations.rd_logic.p_premDataE_ceilval_ae_fadn` | departure |
| [166-172](#e12) | `LOOP` | `capri_mod.policy.equations.rd_logic.p_premDataE_ceilval_ae_area` | ported |
| [178-186](#e13) | `LOOP` | `capri_mod.policy.equations.rd_logic.p_premDataE_ceilval_ae_levels` | ported |
| [208-209](#e14) | `p_premDataE` | `capri_mod.policy.equations.rd_logic.p_premDataE_DPRD_LFA` | ported |
| [225-227](#e15) | `p_premDataE` | `capri_mod.policy.equations.rd_logic.p_premDataE_DPRD_N2K` | ported |
| [229-230](#e16) | `p_premDataE` | `capri_mod.policy.equations.rd_logic.p_premDataE_DPRD_N2K_PGGRZE` | ported |
| [235-244](#e17) | `p_technFact` | `capri_mod.policy.equations.rd_logic.p_technFact_DPRD_N2K` | not stated |
| [255-256](#e18) | `p_aeLfa` | `capri_mod.policy.equations.rd_logic.p_aeLfa` | departure |
| [267-273](#e19) | `p_premDataE` | `capri_mod.policy.equations.rd_logic.p_premDataE_ae` | ported |
| [298-305](#e20) | `p_entlWght1` | `capri_mod.policy.equations.rd_logic.p_entlWght1_heavy` | ported |
| [309-313](#e21) | `p_scaleRdPpePay` | `capri_mod.policy.equations.rd_logic.p_scaleRdPpePay_sum` | ported |
| [315-316](#e22) | `p_scaleRdPpePay` | `capri_mod.policy.equations.rd_logic.p_scaleRdPpePay` | departure |
| [318-319](#e23) | `p_premDataE` | `capri_mod.policy.equations.rd_logic.p_premDataE_scaled` | ported |
| [330-334](#e24) | `p_technFact` | `capri_mod.policy.equations.rd_logic.p_technFact_psdpay_ae` | not stated |
| [392-393](#e25) | `p_technFact` | `capri_mod.policy.equations.rd_logic.p_technFact_DPRD_SeExte` | not stated |

<a id="e1"></a>
## p_rdBudget (l. 66-68)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_rdBudget_SRNUTS1`: p_rdBudget(SRNUTS1, rdYear, rdMeasure, rdSpender, rdPlanSpend) of a NUTS 1 region run without its own: the sum of its NUTS 2 regions' run (GAMS's sum with EPS terms); None where it has its own or the sum is empty.

```gams
p_rdBudget(SRNUTS1,rdYear,rdMeasure,rdSpender,rdPlanSpend)
   $ (runr(SRNUTS1) $ (NOT p_rdBudget(SRNUTS1,rdYear,rdMeasure,rdSpender,rdPlanSpend)))
     = SUM(MAP_RR(SRNUTS1,SRNUTS2) $ RUNR(SRNUTS2), p_rdBudget(SRNUTS2,rdYear,rdMeasure,rdSpender,rdPlanSpend));
```

Departures from CAPRI: the total public money only (extend_rd_baseline.py).

<a id="e2"></a>
## p_rdBudget (l. 73-75)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_rdBudget_MS`: p_rdBudget(MS, rdYear, rdMeasure, rdSpender, rdPlanSpend) of a member state run without its own: the sum of its NUTS 1 regions' run (after p_rdBudget_SRNUTS1); None where it has its own or the sum is empty.

```gams
p_rdBudget(MS,rdYear,rdMeasure,rdSpender,rdPlanSpend)
   $ (runr(MS) $ (NOT p_rdBudget(MS,rdYear,rdMeasure,rdSpender,rdPlanSpend)))
     = SUM(MAP_RR(MS,SRNUTS1) $ RUNR(SRNUTS1), p_rdBudget(SRNUTS1,rdYear,rdMeasure,rdSpender,rdPlanSpend));
```

Departures from CAPRI: the total public money only.

<a id="e3"></a>
## p_landPartition (l. 96-97)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_landPartition_SRNUTS1`: p_landPartition(srnuts1, lcAgri, lcPolT) of a NUTS 1 region run: its NUTS 2 regions' areas summed (1000 ha; the caller drops a zero).

```gams
p_landPartition(srnuts1,lcAgri,lcPolT) $ runr(srnuts1)
    = SUM(map_rr(srnuts1,srnuts2),p_landPartition(srnuts2,lcAgri,lcPolT));
```

Departures from CAPRI: none.

<a id="e4"></a>
## DATA (l. 99-100)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `DATA_LEVL_nuts1a`: DATA(nuts1a, MPACT, "LEVL", "Y") of a NUTS 1 region run: its NUTS 2 regions' levels summed (the caller drops a zero).

```gams
DATA(nuts1a,MPACT,"LEVL","Y") $ runr(nuts1a)
    = SUM(map_rr(nuts1a,srnuts2),DATA(srnuts2,MPACT,"LEVL","Y"));
```

Departures from CAPRI: a member state without levels at the call takes its NUTS 2 regions' sum too (CAPRI's DATA holds the member states' own); the regions' types (l. 88-92) not ported (no farm types).

<a id="e5"></a>
## p_landPartition (l. 103-104)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_landPartition_MS`: p_landPartition(ms, lcAgri, lcPolT) of a member state with RD money: its NUTS 2 regions' areas summed (the caller drops a zero).

```gams
p_landPartition(ms,lcAgri,lcPolT) $ rdMS(ms)
    = SUM(map_rr(ms,srnuts2),p_landPartition(srnuts2,lcAgri,lcPolT));
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_landPartition (l. 108-109)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_landPartition_share`: p_landPartition(runr, lcAgri, lcPol): a policy area's share of the land cover (LFA, N2K, ...); None where the land cover has no total.

```gams
p_landPartition(runr,lcAgri,lcPol) $ p_landPartition(runr,lcAgri,"Total")
    = p_landPartition(runr,lcAgri,lcPol)/p_landPartition(runr,lcAgri,"Total");
```

Departures from CAPRI: the shares kept apart from the areas (CAPRI overwrites the areas).

<a id="e7"></a>
## p_fadn (l. 117-118)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_fadn_BL000000`: p_fadn("BL000000", tf8, fadn_lfa, fadn_ae, fadn_unit): Belgium's and Luxembourg's FADN data summed.

```gams
p_fadn("BL000000",tf8,fadn_lfa,fadn_ae,fadn_unit) = p_fadn("BE000000",tf8,fadn_lfa,fadn_ae,fadn_unit)
                                                  + p_fadn("LU000000",tf8,fadn_lfa,fadn_ae,fadn_unit);
```

Departures from CAPRI: none (the data has no BL000000 of its own).

<a id="e8"></a>
## p_fadn (l. 121-122)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_fadn_Total`: p_fadn(rs, "Total", fadn_lfa, fadn_ae, fadn_unit): the farm types' FADN data summed (the caller drops a zero).

```gams
p_fadn(rs,"Total",fadn_lfa,fadn_ae,fadn_unit)
  = SUM(tf8 $ (NOT sameas(tf8,"Total")), p_fadn(rs,tf8,fadn_lfa,fadn_ae,fadn_unit));
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_fadn (l. 124)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_fadn_Tot`: p_fadn(rs, tf8, "Tot", fadn_ae, fadn_unit): the FADN data in and out of LFA summed (the caller drops a zero).

```gams
p_fadn(rs,tf8,"Tot",fadn_ae,fadn_unit) = SUM(fadn_lfa, p_fadn(rs,tf8,fadn_lfa,fadn_ae,fadn_unit));
```

Departures from CAPRI: none.

<a id="e10"></a>
## p_premDataE (l. 139-147)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_premDataE_ceilval`: p_premDataE(runr, rdYear, psdpay_rd, "ceilval"): the scheme's ceiling of the year (million EUR), the public money of its measures in the year's programme: each measure's spend, its plan where nothing is spent, plus EPS (so that a region without money keeps an EPS ceiling, and a higher level's declaration does not reach it). spend_plan the (spend, plan) pairs of the scheme's measures in the year's programmes; None where it has none.

```gams
p_premDataE(runr,rdYear,psdpay_rd,"ceilval")
   = SUM((RDP,rdMeasure) $ (RDP_SIMYY(RDP,rdYear) AND psDpay_RDP_rdMeasure(psdpay_rd,RDP,rdMeasure)),
           p_rdBudget(runr,rdYear,rdMeasure,"rdSpendPublic","spend")
         + p_rdBudget(runr,rdYear,rdMeasure,"rdSpendPublic","plan") $ [NOT p_rdBudget(runr,rdYear,rdMeasure,"rdSpendPublic","spend")]
         + EPS
     );
```

Departures from CAPRI: none.

<a id="e11"></a>
## loop (l. 155-159)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_premDataE_ceilval_ae_fadn`: p_premDataE(runr, rdYear, psdpay_ae, "ceilval") split by farm type: the agri-environment ceiling (every AE scheme got the whole AE money) times the scheme's farm types' share of the member state's agri-environment euros in FADN (eur, eur_Total of p_fadn(ms, tf8, "Tot", "AE", "EUR")); None where the share is zero.

```gams
loop((ms,runr,psdpay_ae,tf8) $ (map_rr(ms,runr) $ dpae_tf8(psdpay_ae,tf8)),
   p_premDataE(runr,rdYear,psdpay_ae,"ceilval") $ p_fadn(ms,"Total","Tot","AE","EUR")
       = p_premDataE(runr,rdYear,psdpay_ae,"ceilval") * p_fadn(ms,tf8,"Tot","AE","EUR")
                                                   / p_fadn(ms,"Total","Tot","AE","EUR");
);
```

Departures from CAPRI: the farm types' euros summed (CAPRI multiplies by each type's share in turn; one farm type per scheme in the data, rd_sets.csv's dpae_tf8: the same).

<a id="e12"></a>
## LOOP (l. 166-172)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_premDataE_ceilval_ae_area`: p_premDataE(runr, rdYear, psdpay_ae, "ceilval") of a member state without FADN agri-environment euros: the ceiling times the scheme's farm types' share of FADN's hectares outside LFA without agri-environment (ha; ha_Total over the farm types but the total); None where the share is zero.

```gams
LOOP(MS $ ((sum( tf8, p_fadn(ms,tf8,"Tot","AE","EUR")) eq 0) $ rdMS(MS)),

   p_premDataE(runr,rdYear,psdpay_ae,"ceilval") $ (sum(tf8,p_fadn(ms,tf8,"noLFA","NoAE","Ha")) $ map_rr(ms,runr))
      = p_premDataE(runr,rdYear,psdpay_ae,"ceilval")
          * sum(dpae_tf8(psdpay_ae,tf8), p_fadn(ms,tf8,"noLFA","noAE","HA"))
                              / sum(tf8 $ (NOT sameas(tf8,"total")), p_fadn(ms,tf8,"noLFA","noAE","HA"));
);
```

Departures from CAPRI: none.

<a id="e13"></a>
## LOOP (l. 178-186)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_premDataE_ceilval_ae_levels`: p_premDataE(runr, rdYear, psdpay_ae, "ceilval") of a member state without FADN euros or hectares: the ceiling times the scheme's farm types' share of the region's crop levels (levl; levl_Total over every farm type's premium groups); None where the share is zero.

```gams
 LOOP(MS $ ((sum( tf8, (p_fadn(ms,tf8,"Tot","AE","EUR")+p_fadn(ms,tf8,"noLFA","noAE","HA"))) eq 0) $ rdMS(MS)),

    p_premDataE(runr,rdYear,psdpay_ae,"ceilval")
           $  (SUM((psgroup,MCACT,tf8_copy) $ (psgroup_tf8(psgroup,tf8_copy) $ psg_to_a(psGroup,mcact)), DATA(runr,Mcact,"Levl","Y")) $ map_rr(ms,runr))

       = p_premDataE(runr,rdYear,psdpay_ae,"ceilval")
          *   SUM((psgroup,MCACT,dpae_tf8(psdpay_ae,tf8))   $ (psgroup_tf8(psgroup,tf8)      $ psg_to_a(psGroup,mcact)), DATA(runr,Mcact,"Levl","Y"))
           /  SUM((psgroup,MCACT,tf8_copy)                  $ (psgroup_tf8(psgroup,tf8_copy) $ psg_to_a(psGroup,mcact)), DATA(runr,Mcact,"Levl","Y"));
);
```

Departures from CAPRI: none.

<a id="e14"></a>
## p_premDataE (l. 208-209)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_premDataE_DPRD_LFA`: p_premDataE(runr, rdyear, "DPRD_LFA", lcAgri) of a region with an LFA ceiling: the LFA payment's maximum (EUR per ha) times the land cover's LFA share; None where it is zero.

```gams
p_premDataE(runr,rdyear,"DPRD_LFA",lcAgri) $ p_premDataE(runr,rdyear,"DPRD_LFA","ceilVal")
    = p_rdMax("LFA") * p_LandPartition(runr,lcAgri,"LFA");
```

Departures from CAPRI: none.

<a id="e15"></a>
## p_premDataE (l. 225-227)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_premDataE_DPRD_N2K`: p_premDataE(runr, rdyear, "DPRD_N2K", lcAgri) of a region with a Natura 2000 ceiling, the land covers but grassland: the payment's maximum times the land cover's N2K share; None where it is zero.

```gams
p_premDataE(runr,rdyear,"DPRD_N2K",lcAgri) $ (p_premDataE(runr,rdyear,"DPRD_N2K","ceilVal")
                                       $ (NOT SAMEAS(lcAgri,"PGGRAS")))
   = p_rdMax("N2K") * p_LandPartition(runr,lcAgri,"N2K");
```

Departures from CAPRI: none.

<a id="e16"></a>
## p_premDataE (l. 229-230)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_premDataE_DPRD_N2K_PGGRZE`: p_premDataE(runr, rdyear, "DPRD_N2K", "PGGRZE"): grassland's Natura 2000 payment to the grazing animals, the maximum times grassland's N2K share; None where it is zero.

```gams
p_premDataE(runr,rdyear,"DPRD_N2K","PGGRZE") $ p_premDataE(runr,rdyear,"DPRD_N2K","ceilVal")
   = p_rdMax("N2K") * p_LandPartition(runr,"PGGRAS","N2K");
```

Departures from CAPRI: none.

<a id="e17"></a>
## p_technFact (l. 235-244)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_technFact_DPRD_N2K`: p_technFact(rs, MPACT, "DPRD_N2K", T): the Natura 2000 payment's technology factor, +1 for the low-intensity variant T2 and -1 for T1, where the activity has a T2 variant and belongs to an agricultural land-cover group (the payment to T2 alone); 0 for the set-asides ISET and VSET; None (no factor) elsewhere.

```gams
* --- 2.2) asssign N2K payments only to low intensity technology variant
*
 p_technFact(rs,MPACT,"DPRD_N2K","T2") $ ( p_technFact(RS,MPACT,"LEVL","T2") $ SUM(PSG_TO_A(lcAgri,MPACT),1))
    = 1;

 p_technFact(rs,MPACT,"DPRD_N2K","T1") $ ( p_technFact(RS,MPACT,"LEVL","T2") $ SUM(PSG_TO_A(lcAgri,MPACT),1))
    = -1;

 p_technFact(rs,"ISET","DPRD_N2K",T_TACT) $ p_technFact(RS,"ISET","LEVL",T_TACT) = 0;
 p_technFact(rs,"VSET","DPRD_N2K",T_TACT) $ p_technFact(RS,"VSET","LEVL",T_TACT) = 0;
```

Departures from CAPRI: not stated in the docstring.

<a id="e18"></a>
## p_aeLfa (l. 255-256)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_aeLfa`: p_aeLfa(ms, tf8, fadn_lfa): the expected agri-environment payment per ha of a farm type in or out of LFA, FADN's agri-environment euros over the hectares with and without; None where there are no hectares or no euros.

```gams
p_aeLfa(ms,tf8,fadn_lfa) $ SUM(fadn_AE, p_fadn(ms,tf8,fadn_lfa,fadn_AE,"Ha"))
   = p_fadn(ms,tf8,fadn_lfa,"AE","EUR") / SUM(fadn_AE, p_fadn(ms,tf8,fadn_lfa,fadn_AE,"Ha"));
```

Departures from CAPRI: the caller computes it for "Tot" too (not used by the rates).

<a id="e19"></a>
## p_premDataE (l. 267-273)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_premDataE_ae`: p_premDataE(runr, rdYear, psdpay_ae, psgroup) of a farm type's premium groups: over the farm type's land covers, the LFA share times the expected payment in LFA plus the rest times the one outside (shares_LFA the land covers' LFA shares in tf8_lc's order), at most 2000 EUR per ha.

```gams
p_premDataE(runr,rdYear,psdpay_ae,psgroup) $ (p_premDataE(runr,rdyear,psdpay_ae,"ceilVal")
                                         $ map_rr(ms,runr) $ psgroup_tf8(psgroup,tf8))

    = min(2000,

        SUM(tf8_lc(tf8,lcAgri),      p_LandPartition(runr,lcAgri,"LFA")  * p_aeLfa(ms,tf8,"LFA")
                              + (1 - p_LandPartition(runr,lcAgri,"LFA")) * p_aeLfa(ms,tf8,"NoLFA")));
```

Departures from CAPRI: none.

<a id="e20"></a>
## p_entlWght1 (l. 298-305)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_entlWght1_heavy`: p_entlWght1(runr, "DCOH" | "BULH" | "HEIH", psdpay_ae): the heavy dairy cows', bulls' and heifers' agri-environment entitlement weight halved (extensification; EPS stays EPS).

```gams
p_entlWght1(runr,"DCOH",psdpay_ae) $ p_entlWght1(runr,"DCOH",psdpay_ae)
   = 0.50*p_entlWght1(runr,"DCOH",psdpay_ae);

p_entlWght1(runr,"BULH",psdpay_ae) $ p_entlWght1(runr,"BULH",psdpay_ae)
   = 0.50*p_entlWght1(runr,"BULH",psdpay_ae);

p_entlWght1(runr,"HEIH",psdpay_ae) $ p_entlWght1(runr,"HEIH",psdpay_ae)
   = 0.50*p_entlWght1(runr,"HEIH",psdpay_ae);
```

Departures from CAPRI: none.

<a id="e21"></a>
## p_scaleRdPpePay (l. 309-313)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_scaleRdPpePay_sum`: p_scaleRdPpePay(RUNR, rdYear, psdpay_rd) before its division: the scheme's payment at the levels (million EUR), over its groups with a rate and their activities with a level, the level times the entitlement weight (1 where there is none, 0 for EPS) times the rate (0 for EPS) / 1000. terms the (level, weight, rate) triples in that order, the levels nonzero.

```gams
p_scaleRdPpePay(RUNR,rdYear,psdpay_rd) $ p_premDataE(runr,rdYear,psdpay_rd,"ceilval")
   = sum( PSG_TO_A(PSGROUP,MPACT) $ p_premDataE(runr,rdYear,psdpay_rd,psgroup),
             DATA(runr,mpact,"LEVL","Y")
                * ( 1. $ (NOT p_entlWght1(runr,mPact,psdpay_rd) ) + p_entlWght1(runr,mPact,psdpay_rd))
                     * p_premDataE(runr,rdYear,psdpay_rd,psgroup)*0.001);
```

Departures from CAPRI: none.

<a id="e22"></a>
## p_scaleRdPpePay (l. 315-316)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_scaleRdPpePay`: p_scaleRdPpePay(RUNR, rdYear, psdpay_rd): the factor that makes the scheme's rates pay its ceiling at the levels, the ceiling over the payment (p_scaleRdPpePay_sum; EPS for an EPS ceiling); 0 where the payment is not above 0.

```gams
p_scaleRdPpePay(RUNR,rdYear,psdpay_rd) $ [p_scaleRdPpePay(RUNR,rdYear,psdpay_rd) GT EPS]
  =  p_premDataE(runr,rdYear,psdpay_rd,"ceilval")/p_scaleRdPpePay(RUNR,rdYear,psdpay_rd);
```

Departures from CAPRI: 0 where the payment is not above 0 (CAPRI keeps the sum, which is then 0).

<a id="e23"></a>
## p_premDataE (l. 318-319)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_premDataE_scaled`: p_premDataE(runr, rdYear, psdpay_rd, psgroup): the rate times the factor (p_scaleRdPpePay) times 1.5, at most 2000 EUR per ha (prmcut.gms then cuts the payments to the ceiling); EPS where the rate or the factor is EPS and the other nonzero, None where the product is zero (the record gone).

```gams
p_premDataE(runr,rdYear,psdpay_rd,psgroup)
  = MIN(2000,p_premDataE(runr,rdYear,psdpay_rd,psgroup) * p_scaleRdPpePay(RUNR,rdYear,psdpay_rd) * 1.5);
```

Departures from CAPRI: none.

<a id="e24"></a>
## p_technFact (l. 330-334)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_technFact_psdpay_ae`: p_technFact(rs, MPACT, psdpay_ae, T): the agri-environment payments' technology factor, +0.5 for T2 and -0.5 for T1 where the activity has a T2 variant; 0 for ISET and VSET; None elsewhere.

```gams
p_technFact(rs,MPACT,psdpay_ae,"T2") $ p_technFact(rs,MPACT,"LEVL","T2") =  0.5;
p_technFact(rs,MPACT,psdpay_ae,"T1") $ p_technFact(rs,MPACT,"LEVL","T2") = -0.5;

p_technFact(rs,"ISET",psdpay_ae,T_TACT) $ p_technFact(RS,"ISET","LEVL",T_TACT) = 0;
p_technFact(rs,"VSET",psdpay_ae,T_TACT) $ p_technFact(RS,"VSET","LEVL",T_TACT) = 0;
```

Departures from CAPRI: not stated in the docstring.

<a id="e25"></a>
## p_technFact (l. 392-393)

CAPRI-MOD: `capri_mod/policy/equations/rd_logic.py`, `p_technFact_DPRD_SeExte`: p_technFact(rserun, MPACT, "DPRD_SeExte", T): Sweden's extensification payment's technology factor, +1/3 for T2 and -1/3 for T1 where the activity has that variant (Sweden's RD regions; it replaces the agri-environment factor of p_technFact_psdpay_ae there, DPRD_SeExte being in psdpay_ae); None elsewhere.

```gams
p_technFact(rserun,MPACT,"DPRD_SeExte","T2") $ p_technFact(rserun,MPACT,"LEVL","T2") =  1/3;
p_technFact(rserun,MPACT,"DPRD_SeExte","T1") $ p_technFact(rserun,MPACT,"LEVL","T1") = -1/3;
```

Departures from CAPRI: not stated in the docstring.
