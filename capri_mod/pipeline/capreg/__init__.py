"""CAPREG-MOD: CAPRI's regional database at the base year (CAPREG, CAPRI star 3.0 gams/capreg.gms, its "base year" task),
ported from the GAMS code.

The base-year task (capreg.gms from l. 1644) loads the time series task's restart point (results/capreg/Capreg_tseries,
read from the raw set until the time series task is ported), averages the years around the base year and calibrates
the feed, the fertilisers and the supply models. Ported so far: the steps before the feed distribution (equations/).

The CAPRI files that only CAPREG calls are here, under equations/, one module per file and named after it
(feed/est_feed_prices.gms -> equations/est_feed_prices.py); the files CAPREG shares with CAPMOD stay in the model
(capri_mod/feed/equations/fedtrm_cal_pw.py, the feed distribution) and are imported from it. The model never imports
this package (capri_mod/pipeline).

Checks against CAPREG's own 2017 results (res_17 on the raw set): tools/check/check_capreg_feed_steps_2017.py. Plan and
status: the knowledge base's plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md.
"""
