# policy/prmcut.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/prmcut.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 11 quoted blocks, 0 of them equations; 5 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [66-67](#e1) | `p_premPaym` | `capri_mod.policy.equations.prmcut.p_premPaym_Entl` | ported |
| [92-104](#e2) | `p_technFactShare` | `capri_mod.policy.equations.prmcut.p_technFactMod` | not stated |
| [112-117](#e3) | `p_technFactMod` | `capri_mod.policy.equations.prmcut.p_technFactMod_agg` | not stated |
| [138-140](#e4) | `p_premData` | `capri_mod.policy.equations.prmcut.p_premData_CEILACL` | departure |
| [142-144](#e5) | `p_premData` | `capri_mod.policy.equations.prmcut.p_premData_CEILACV` | departure |
| [203-211](#e6) | `p_premData` | `capri_mod.policy.equations.prmcut.p_premData_CEILCUT` | departure |
| [219-269](#e7) | `p_premPaym` | `capri_mod.policy.equations.prmcut.p_premPaym_CUTT` | departure |
| [275-281](#e8) | `p_premModifFact` | `capri_mod.policy.equations.prmcut.p_premModifFact_Y` | ported |
| [289-292](#e9) | `p_premPaym` | `capri_mod.policy.equations.prmcut.p_premPaym_PRME` | ported |
| [297-298](#e10) | `DATA` | `capri_mod.policy.equations.prmcut.DATA_PRME` | departure |
| [303-316](#e11) | `DATA` | `capri_mod.policy.equations.prmcut.p_technFact_PRME` | not stated |

<a id="e1"></a>
## p_premPaym (l. 66-67)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_premPaym_Entl`: p_premPaym(RU, PPPACT, PSDPAY, "Entl"): a unit's entitlements of a scheme, its level times the entitlement weight (the caller keeps the weights above EPS).

```gams
p_premPaym(RU,PPPACT,PSDPAY,"Entl") $ (p_entlWght(RU,PPPACT,PSDPAY) gt eps)
       = p_dataCopy(RU,PPPACT,"LEVL","Y") * p_entlWght(RU,PPPACT,PSDPAY);
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_technFactShare (l. 92-104)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_technFactMod`: p_technFactMod(RU, PPPACT, psdpayp_technFact): a premium's modulation by the activity's technology split at the solution, sum over the technologies of v_actLevl(T) / LEVL x the premium's technology factor (sequences over the technologies in the same order); 0 without a level.

```gams
p_technFactShare(RU,PPPACT,T_TACT) $ ( sum(A1, ABS(p_technFact(RU,PPPACT,"PRME",A1))) $  (p_dataCopy(RU,PPPACT,"LEVL","Y") gt eps))
        = v_actLevl.L(RU,PPPACT,T_TACT) / p_DataCopy(RU,PPPACT,"LEVL","Y");

if ( p_firstCallPrmcut,
   option kill=psdpayp_technFact;
   psdpayp_technFact(PSDPAY) $ sum( (RU,PPPACT,T_TACT),  ABS(p_technFact(RU,PPPACT,PSDPAY,T_TACT))) = yes;
);


p_technFactMod(RU,PPPACT,psdpayp_technFact) $ sum(T_TACT, ABS(p_technFact(RU,PPPACT,psdpayp_technFact,T_TACT)))
          = sum(T_TACT, p_technFactShare(RU,PPPACT,T_TACT) * p_technFact(RU,PPPACT,psdpayp_technFact,T_TACT));
option kill=p_technFactShare;
```

Departures from CAPRI: not stated in the docstring.

<a id="e3"></a>
## p_technFactMod (l. 112-117)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_technFactMod_agg`: p_technFactMod of a NUTS 1 region or a member state: the level-weighted average of its NUTS 2 regions' (sequences in the same order); 0 without a level.

```gams
p_technFactMod(NUTS1A,PPPACT,psdpayp_technFact)  $ ( (CARD(NUTS2) and (p_dataCopy(NUTS1A,PPPACT,"LEVL","Y") gt eps)) $ PSDPAY_T_R(NUTS1A,psdpayp_technFact))
    = sum(NUTS2 $ (MAP_RR(NUTS1A,NUTS2) or sameas(NUTS1A,NUTS2)), p_dataCopy(NUTS2,PPPACT,"LEVL","Y") * p_technFactMod(NUTS2,PPPACT,psdpayp_technFact))
           /p_dataCopy(NUTS1A,PPPACT,"LEVL","Y");

p_technFactMod(MSAGG,PPPACT,psdpayp_technFact) $ ((p_dataCopy(MSAGG,PPPACT,"LEVL","Y") gt eps) $ PSDPAY_T_R(MSAGG,psdPayp_technFact))
      = sum(Map_RR(MSAGG,NUTS2), p_dataCopy(NUTS2,PPPACT,"LEVL","Y") * p_technFactMod(NUTS2,PPPACT,psdpayp_technFact))
```

Departures from CAPRI: not stated in the docstring.

<a id="e4"></a>
## p_premData (l. 138-140)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_premData_CEILACL`: p_premData(R, PSDPAY, "CEILACL"): the quantity under a region's ceiling, the sum of the entitlements of its units' activities with a declared premium (the caller's sequence; an EU aggregate adds its member states' sums).

```gams
p_premData(MS,PSDPAY,"CEILACL") $ (p_premData(MS,PSDPAY,"CEILLEV") GT eps)
    =   sum((MAP_RR(MS,RU),PPPACT) $ p_premPaym(RU,PPPACT,PSDPAY,"PRMD"),
                   p_premPaym(RU,PPPACT,PSDPAY,"Entl") );
```

Departures from CAPRI: computed for every region with a ceiling (CAPRI's only where CEILLEV is above EPS; the cut uses it only there); an aggregate's from its member states' units' entitlements.

<a id="e5"></a>
## p_premData (l. 142-144)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_premData_CEILACV`: p_premData(R, PSDPAY, "CEILACV"): the value under a region's ceiling, million EUR: the sum of entitlements x PRMD x (1 + the technology factor) / 1000 (sequences in the same order).

```gams
p_premData(MS,PSDPAY,"CEILACV") $ (p_premData(MS,PSDPAY,"CEILVAL") GT eps)
    =   sum((MAP_RR(MS,RU),PPPACT) $ p_premPaym(RU,PPPACT,PSDPAY,"PRMD"),
             p_premPaym(RU,PPPACT,PSDPAY,"Entl") * p_premPaym(RU,PPPACT,PSDPAY,"PRMD") * (1.+p_technFactMod(RU,PPPACT,PSDPAY))) * 0.001;
```

Departures from CAPRI: the x 0.001 on each term (CAPRI's on the sum; the same value up to rounding); computed for every region with a ceiling.

<a id="e6"></a>
## p_premData (l. 203-211)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_premData_CEILCUT`: p_premData(RSEU, PSDPAY, "CEILCUT"): a region's cut factor, 1 / max(1, used / ceiling) over the ceilings above EPS; EPS where a ceiling is EPS; None where the region has no ceiling of the scheme.

```gams
    p_premData(RSEU,PSDPAY,"CEILCUT") = 0;

    p_premData(RSEU,PSDPAY,"CEILCUT") $ ( ((p_premData(RSEU,PSDPAY,"CEILLEV") GT eps) OR (p_premData(RSEU,PSDPAY,"CEILVAL") GT eps)) $ PSDPAY_T_R(RSEU,PSDPAY))
        = 1/MAX(1, MAX( (p_premData(RSEU,PSDPAY,"CEILACL") / p_premData(RSEU,PSDPAY,"CEILLEV")) $ (p_premData(RSEU,PSDPAY,"CEILLEV") gt eps)
                       ,(p_premData(RSEU,PSDPAY,"CEILACV") / p_premData(RSEU,PSDPAY,"CEILVAL")) $ (p_premData(RSEU,PSDPAY,"CEILVAL") gt eps)));
*

    p_premData(RSEU,PSDPAY,"CEILCUT") $ ((    (p_premData(RSEU,PSDPAY,"CEILLEV") $ (p_premData(RSEU,PSDPAY,"CEILLEV") eq eps))
                                           or (p_premData(RSEU,PSDPAY,"CEILVAL") $ (p_premData(RSEU,PSDPAY,"CEILVAL") eq eps)) ) $ PSDPAY_T_R(RSEU,PSDPAY)) = eps;
```

In CAPRI-MOD's notation: CUT = 1 / max(1, CEILACL / CEILLEV, CEILACV / CEILVAL) where a ceiling is above EPS. A region without a ceiling above EPS (none, or only negative ones: Ile-de-France's LFA ceiling is -0.00015 million EUR in CAPRI's 2030 data) keeps CAPRI's reset value 0, which l. 218-219 do not pass to p_premPaym, so its units take the cut of the level above (prmcut.gms l. 226-250); here None. Departures from CAPRI: a ceiling of 0.0 in the model's data is taken as CAPRI's absent record (GAMS stores no zeros).

Departures from CAPRI: a ceiling of 0.0 in the model's data is taken as CAPRI's absent record (GAMS stores no zeros).

<a id="e7"></a>
## p_premPaym (l. 219-269)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_premPaym_CUTT`: p_premPaym(RU, "CUTT", PSDPAY, "CEILCUT"): a unit's cut factor, its own, else that of the nearest level above it with one (NUTS 1, the member state, its EU aggregate: the caller's order, None where a level has none), else 1; EPS gives 0.

```gams
p_premPaym(RSEU,"CUTT",PSDPAY,"CEILCUT") $ PSDPAY_T_R(RSEU,PSDPAY)
 = p_premData(RSEU,PSDPAY,"CEILCUT") $ p_premData(RSEU,PSDPAY,"CEILCUT");
```

Departures from CAPRI: the nearest level's factor taken directly (CAPRI passes it down level by level, a sum over the level's parents: one parent each in the model's hierarchy, so the same value).

<a id="e8"></a>
## p_premModifFact (l. 275-281)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_premModifFact_Y`: p_premModifFact(RUNR, "Y", PPPACT, PSDPAY): a premium modification factor rescaled so that the scheme pays per unit what the weights pay: the factor x sum PRMD L w / sum PRMD L modif over the scheme's activities with a PRMD (the caller's two sums; the caller keeps the factors where PRMD L modif is above EPS and the sum is nonzero).

```gams
p_premModifFact(RUNR,"Y",PPPACT,PSDPAY) $ ( ((  p_premPaym(RUNR,PPPACT,PSDPAY,"PRMD")
                                              * p_dataCopy(RUNR,PPPACT,"LEVL","Y")*p_premModifFact(RUNR,"Y",PPPACT,PSDPAY)) gt eps) $ PSDPAY_T_A(PPPACT,PSDPAY))
  = p_premModifFact(RUNR,"Y",PPPACT,PSDPAY) *
     SUM(PPPACT1 $ p_premPaym(RUNR,PPPACT1,PSDPAY,"PRMD"),
           p_premPaym(RUNR,PPPACT1,PSDPAY,"PRMD")*p_dataCopy(RUNR,PPPACT1,"LEVL","Y")*p_entlWght(RUNR,PPPACT1,PSDPAY))
   / SUM(PPPACT1 $ p_premPaym(RUNR,PPPACT1,PSDPAY,"PRMD"),
           p_premPaym(RUNR,PPPACT1,PSDPAY,"PRMD")*p_dataCopy(RUNR,PPPACT1,"LEVL","Y")*p_premModifFact(RUNR,"Y",PPPACT1,PSDPAY));
```

In CAPRI-MOD's notation: m' = m sum_a PRMD_a L_a w_a / sum_a PRMD_a L_a m_a. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e9"></a>
## p_premPaym (l. 289-292)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_premPaym_PRME`: p_premPaym(RUNR, PPPACT, PSDPAY, "PRME"): the effective premium per unit of the activity, PRMD x the cut x the entitlement weight, or the premium modification factor where one is set (the caller keeps the activities with a level and a PRMD).

```gams
p_premPaym(RUNR,PPPACT,PSDPAY,"PRME") $ ( (p_dataCopy(RUNR,PPPACT,"LEVL","Y") $ p_premPaym(RUNR,PPPACT,PSDPAY,"PRMD")) $ PSDPAY_T_A(PPPACT,PSDPAY))
   = p_premPaym(RUNR,PPPACT,PSDPAY,"PRMD") * p_premPaym(RUNR,"CUTT",PSDPAY,"CEILCUT")
    * (  p_entlWght(RUNR,PPPACT,PSDPAY)           $ (NOT p_premModifFact(RUNR,"Y",PPPACT,PSDPAY))
       + p_premModifFact(RUNR,"Y",PPPACT,PSDPAY)  $  p_premModifFact(RUNR,"Y",PPPACT,PSDPAY));
```

In CAPRI-MOD's notation: PRME = PRMD x CUT x (m if m else w). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e10"></a>
## DATA (l. 297-298)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `DATA_PRME`: DATA(RUNR, PPPACT, "PRME", "Y"): an activity's effective premium over all schemes, the sum of its schemes'.

```gams
DATA(RUNR,PPPACT,"PRME","Y") $ p_dataCopy(RUNR,PPPACT,"LEVL","Y")
   = sum(PSDPAY_T_R(RUNR,PSDPAY), p_premPaym(RUNR,PPPACT,PSDPAY,"PRME"));
```

Departures from CAPRI: the per-technology premiums (l. 300-312, p_premiumsPerTechnology) not ported.

<a id="e11"></a>
## DATA (l. 303-316)

CAPRI-MOD: `capri_mod/policy/equations/prmcut.py`, `p_technFact_PRME`: p_technFact(RUNR, PPPACT, "PRME", T): the premium of technology T relative to the activity's average premium, sum over the activity's schemes of PRME x (1 + the scheme's factor of T) over their PRME, less 1 (sequences over the schemes in the same order); 0 without a premium.

```gams
*         taking technology specific modulation factor into account
*
       DATA(RUNR,PPPACT,"PRME",T_TACT) $ p_dataCopy(RUNR,PPPACT,"LEVL","Y")
           = sum(PSDPAY_T_R(RUNR,PSDPAY) $ PSDPAY_T_A(PPPACT,PSDPAY), p_premPaym(RUNR,PPPACT,PSDPAY,"PRME") * (1 + p_technFact(RUNR,PPPACT,PSDPAY,T_TACT)));
*
*      --- relative level of premium sum for a specific technology
*          in relation to sum for average
*
       p_technFact(RUNR,PPPACT,"PRME",T_TACT) $ DATA(RUNR,PPPACT,"PRME","Y")
          = DATA(RUNR,PPPACT,"PRME",T_TACT) / DATA(RUNR,PPPACT,"PRME","Y") - 1;
*
*      --- delete temp. misuse of data array
*
*        display p_technFactMod,p_premPaym,data,p_technFact,p_premData;
```

Departures from CAPRI: not stated in the docstring.
