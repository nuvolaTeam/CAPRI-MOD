r"""CAPREG's driver of the base-year feed distribution (feed/fedtrm.gms; CAPRI star 3.0, capreg.gms l. 2065): the bulk
feed prices (est_feed_prices.py), the member state's deliveries over its requirements, CAPRI's scalar CAPREG, then
the feed distribution feed/fedtrm_cal_pw.gms, which CAPREG shares with CAPRI's baseline and which is ported in the
model (capri_mod/feed/equations/fedtrm_prior_pw.py, fedtrm_cal_pw.py, fedtrm_mod_pw.py).

The state is the model's FedtrmState (capri_mod/feed/equations/fedtrm_prep.py).

Not ported: the restart file (l. 62-92: CAPRI loads its earlier solution mefed_<BAS><MS>.gdx where one exists; none is in
our material, so the calibration starts as CAPRI does without one), the version branches other than _pw, the storing
of the results to mefed (l. 113) and the killing of symbols.

One function per CAPRI statement block. Departures from CAPRI: none.
"""
from __future__ import annotations

from capri_mod.feed.equations import fedtrm_prep


def p_aprDistAnimReq_ALL(st) -> None:
    r"""The member state's deliveries over its requirements: 1 for every requirement, then for REQC the quantities times
    the feeds' contents over the regional units' requirements times days, herds and technology shares.

    CAPRI's GAMS (feed/fedtrm.gms l. 41-56):

          RU(TYPES) = NO;
          p_aprDistAnimReq(MS,"ALL","T",REQM,"Mean") = 1;
        *
        * --- aggregate requirements from regional data
        *
          p_aprDistAnimReq(MS,"ALL","T",REQC,"Mean")
              = SUM( (RU,MAACT,A) $ (MAP_RR(MS,RU) and p_animReq(RU,MAACT,A,REQC)),
                   p_animReq(RU,MAACT,A,REQC) * p_animProdDays(RU,MAACT,A)
                    * DATA(RU,MAACT,"LEVL","Y") * p_technFact(RU,MAACT,"LEVL",A) * 0.001);

          RU(TYPES) = YES;
        *
        * --- Total deliveries from feed divided by total requirements calculated above
        *
          p_aprDistAnimReq(MS,"ALL","T",REQC,"Mean") $ p_aprDistAnimReq(MS,"ALL","T",REQC,"Mean")
             = SUM( FEED, p_feedQuant(MS,FEED) * DATA(MS,REQC,FEED,"Y"))/p_aprDistAnimReq(MS,"ALL","T",REQC,"Mean");

    The statements are those of CAPRI's baseline preparation (baseline/fedtrm_prep.gms l. 188-196), ported in the
    model's fedtrm_prep.p_aprDistAnimReq_ALL, which this calls; the run has no farm types, so the RU(TYPES) toggles
    change nothing.

    Departures from CAPRI: none."""
    fedtrm_prep.p_aprDistAnimReq_ALL(st)


def CAPREG_flag(st) -> None:
    r"""CAPRI's scalar CAPREG set for the feed distribution (the member state's straw losses then free,
    feed/fedtrm_cal_pw.gms l. 337).

    CAPRI's GAMS (feed/fedtrm.gms l. 94-95):

          RUNR(RUNR) = NO;
          CAPREG = 1;

    Departures from CAPRI: none (RUNR is set by the distribution's own loop)."""
    st.CAPREG = True
