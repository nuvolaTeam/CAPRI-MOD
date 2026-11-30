# capmod/inflation_and_trend_interpolation.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/inflation_and_trend_interpolation.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 4 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [22-23](#e1) | `p_inflationFactor` | `capri_mod.coupling.equations.inflation_and_trend_interpolation.p_inflationFactor` | ported |
| [67-72](#e2) | `DATA` | `capri_mod.coupling.equations.inflation_and_trend_interpolation.DATA_UVAG_IO_SIMY` | ported |
| [69](#e3) | `DATA` | `capri_mod.coupling.equations.inflation_and_trend_interpolation.DATA_UVAP_IO_SIMY` | ported |
| [70](#e4) | `DATA` | `capri_mod.coupling.equations.inflation_and_trend_interpolation.DATA_UVAB_IO_SIMY` | ported |

<a id="e1"></a>
## p_inflationFactor (l. 22-23)

CAPRI-MOD: `capri_mod/coupling/equations/inflation_and_trend_interpolation.py`, `p_inflationFactor`: p_inflationFactor(RS), p_inflationFactor(MS): CAPRI's inflation from the base year to the simulation year.

```gams
p_inflationFactor(RS)            = p_infl**(CALYEA("20%SIM%")-CALYEA("BAS"));
p_inflationFactor(MS)            = p_infl**(CALYEA("20%SIM%")-CALYEA("BAS"));
```

In CAPRI-MOD's notation: p_inflationFactor = p_infl ^ (SIMY - BAS), p_infl CAPRI's 1.019 (the model's money deflator, tools/lib/_money.py, is the same factor).

Departures from CAPRI: none.

<a id="e2"></a>
## DATA (l. 67-72)

CAPRI-MOD: `capri_mod/coupling/equations/inflation_and_trend_interpolation.py`, `DATA_UVAG_IO_SIMY`: DATA(MS, "UVAG", IO, SIMY) of a good outside the market part (NOT IOE): its base year unit value moved by inflation alone, so constant in the base year's money.

```gams
*      ----- price for products not covered in market part are base year price times inflation
*
       DATA(MS,"UVAP",IO,"20%SIM%") $ (NOT IOE(IO)) = DATA(MS,"UVAP",IO,"BAS") * p_inflationFactor(MS);
       DATA(MS,"UVAB",IO,"20%SIM%") $ (NOT IOE(IO)) = DATA(MS,"UVAB",IO,"BAS") * p_inflationFactor(MS);
       DATA(MS,"UVAG",IO,"20%SIM%") $ (NOT IOE(IO)) = DATA(MS,"UVAG",IO,"BAS") * p_inflationFactor(MS);
       DATA(MS,"UVAG",IO,"Y")  $ (NOT IOE(IO)) = DATA(MS,"UVAG",IO,"20%SIM%");
```

In CAPRI-MOD's notation: UVAG(SIMY) = UVAG(BAS) x p_inflationFactor, in CAPRI's money of the simulation year (divided by the money deflator for the model's 2017 money).

Departures from CAPRI: none (UVAP and UVAB of the same block: DATA_UVAP_IO_SIMY, DATA_UVAB_IO_SIMY).

<a id="e3"></a>
## DATA (l. 69)

CAPRI-MOD: `capri_mod/coupling/equations/inflation_and_trend_interpolation.py`, `DATA_UVAP_IO_SIMY`: DATA(MS, "UVAP", IO, SIMY) of a good outside the market part (NOT IOE): its base year unit value at producer prices moved by inflation alone (the mineral fertilisers' purchase price: the account at producer prices, income I2b, capri_mod/income/eaa.py).

```gams
DATA(MS,"UVAP",IO,"20%SIM%") $ (NOT IOE(IO)) = DATA(MS,"UVAP",IO,"BAS") * p_inflationFactor(MS);
```

In CAPRI-MOD's notation: UVAP(SIMY) = UVAP(BAS) x p_inflationFactor, in CAPRI's money of the simulation year (divided by the money deflator for the model's 2017 money). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e4"></a>
## DATA (l. 70)

CAPRI-MOD: `capri_mod/coupling/equations/inflation_and_trend_interpolation.py`, `DATA_UVAB_IO_SIMY`: DATA(MS, "UVAB", IO, SIMY) of a good outside the market part (NOT IOE): its base year unit value at basic prices moved by inflation alone (the account at basic prices, income I2b, capri_mod/income/eaa.py).

```gams
DATA(MS,"UVAB",IO,"20%SIM%") $ (NOT IOE(IO)) = DATA(MS,"UVAB",IO,"BAS") * p_inflationFactor(MS);
```

In CAPRI-MOD's notation: UVAB(SIMY) = UVAB(BAS) x p_inflationFactor, in CAPRI's money of the simulation year (divided by the money deflator for the model's 2017 money). Departures from CAPRI: none.

Departures from CAPRI: none.
