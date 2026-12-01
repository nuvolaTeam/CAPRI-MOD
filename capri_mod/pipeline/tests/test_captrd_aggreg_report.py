"""CAPTRD's reporting (aggreg_and_report.gms, captrd.gms l. 1262-1318; capri_mod/pipeline/captrd/aggreg_report.py) on
CAPTRD's stored results (results_1770) of the member states, compared with its stored Step1, Step2, Step3, P_Data
and series of the member states and of the regional aggregates (EU_WEST, EU_EAST, EU, WBA, EU013000), in 2005, 2017
(ex post), 2018 (the nowcast year, ex post and ex ante) and 2030, 2040, 2050.

The stored positions are the reporting's output; the member states' records the reporting rewrites are turned back
into what the reporting read (the state before stage 4):
  - DOMM = DEMD on RowsOut (l. 293: DEMD keeps the DOMM the reporting re-aggregates, every position); DEMD dropped;
  - the product groups (OAGG) that are not estimation rows dropped (l. 203-223 write them); of the groups that are
    estimation rows (CERE, OILS, MEAS: GRPR), a market balance record kept where the data preparation has it (its
    members of ROWS_TO_G have p_data in an ex-post year) or a support, the others are the reporting's fills (l. 203-204
    fills only empty records: Denmark's and Italy's PRCM.CERE, from PARI, not a member of the estimation's CERE);
  - Step3: INHA.LEVL and the fossil fuels' records with an expert support dropped, the female breeding animals' SLGW
    put back from the series (captrd.gms l. 1303-1304, 1300-1301, 1318 come after the reporting);
and the regional aggregates' positions dropped (the reporting rebuilds them), but for BASM, BAST, DGAgri, DGAgri1 and
Expert. After the reporting the member states' INHA.LEVL and fossil fuels of Step3 are copied (captrd.gms l. 1300-1304)
and the aggregates' by copy_regagg; the series is then built (l. 1312-1313) and SLGW deleted (l. 1318).

Results on 30 November 2026 (records equal within 1e-6 relative / compared):
  member states  Step3 280,560 of 280,560, Step2 271,847 of 271,847, Step1 254,532 of 254,532, P_Data 177,852 of
                 177,852, series 385,490 of 385,490 (the reporting reproduces its own output on its input);
  aggregates     Step2 35,360 of 35,360, Step1 31,984 of 31,984, P_Data 25,078 of 25,079, Step3 35,198 of 35,920,
                 series 50,223 of 50,833.
The aggregates' other records: the EU's per caput rows of Step3 (INHA, EXPE, UVAD, CCSP; 700 records, in the series
but CCSP): no member state has INHA.LEVL in Step3 when the reporting runs, so l. 132-141 leave the aggregates' records
alone; EU_WEST's, EU_EAST's, WBA's and EU013000's are empty in CAPTRD's results as here, the EU's hold values from
before the reporting, not traced (the EU's Step2 has none). The members' fills (22 records of Step3 and the series):
OILS of EU_EAST, EU013000 and EU (LEVL, YILD, TOOU), Cyprus's OILS.LEVL of Step3 (0.1) being the reporting's fill
(l. 262-264, from OOIL) where the estimation left none, so CAPTRD's sum leaves it out; WBA's PRCM and DOMM of CERE
and OILS (and PRCM.CERE of P_Data in 2018), a member's group record the reconstruction above classes differently
from CAPTRD (Montenegro's PRCM.OILS of 0.1 is not in its DEMD).
"""
from __future__ import annotations

from collections import Counter

import pandas as pd
import pytest

from capri_mod.external_paths import REFERENCE
from capri_mod.pipeline.captrd import aggreg_report as AR
from capri_mod.pipeline.captrd import eu_supports as EU
from capri_mod.pipeline.captrd import prepare as PP
from capri_mod.pipeline.captrd import timesets as TS

R = REFERENCE / "captrd_results" / "1770"
need = pytest.mark.skipif(not (R / "series.csv.gz").exists(), reason="CAPTRD's results_1770 not in capri_sources")
YEARS = (2005, 2017, 2018, 2030, 2040, 2050)
EXANTE = [2018, 2020, 2025, 2030, 2035, 2040, 2045, 2050, 2060, 2070]          # the reference run's settings.csv
LST_DGAGRI = 2040
FILES = {"P_Data": "p_Data", "step1": "Step1", "step2": "Step2", "step3": "Step3", "support": "Support",
         "support1": "Support1", "BASM": "BASM", "BAST": "BAST", "DGAgri": "DGAgri", "DGAgri1": "DGAgri1",
         "Expert": "Expert", "series": "SERIES"}
FOSSIL = ("GASL", "DISL")                                                     # fossilFuels, sets_captrd.gms l. 271-272
#: the regional aggregates' positions the reporting does not rebuild (kept as stored)
KEEP_AGG = ("BASM", "BAST", "DGAgri", "DGAgri1", "Expert")


def _sets():
    rd = lambda n: pd.read_csv(PP.SETS_DIR / f"{n}.csv", keep_default_na=False, dtype=str)   # noqa: E731
    one = lambda n: rd(n).d0.tolist()                                                        # noqa: E731
    two = lambda n: set(zip(rd(n).d0, rd(n).d1))                                             # noqa: E731
    cols1, rows1 = EU.est_sets(one("s_colsest"), one("s_rowsest"))   # S_ColsEst1, S_RowsEst1 at the reporting
    m3 = rd("rmeu_to_euagg_years")
    ms = one("ms")
    S = AR.Sets(ms=ms, msincl=ms, map_rr=two("map_rr"), nuts0=set(one("nuts0")), rmeu=one("rmeu"),
                rmeu_to_euagg_years=set(zip(m3.d0, m3.d1, m3.d2)), euallagg=set(one("euallagg")),
                eureg=set(pd.read_csv(PP.SETS_DIR / "aglink2023dgAgri" / "EUreg.csv").d0),
                s_colsest=cols1, s_rowsest=rows1, mrkbalee=one("mrkbalee"), oagg=one("oagg"),
                r_t_oagg=two("r_t_oagg"), mpact=one("mpact"), maact=one("maact"), pact=set(one("pact")),
                pact_to_io=two("pact_to_io"), pact_to_y=two("pact_to_y"), actaggt=one("actaggt"),
                p_t_actagg=two("p_t_actagg_captrd"), dompos=one("dompos"), o=one("o"), seco=one("seco"))
    return S, set(one("grpr")), two("rows_to_g"), one("breedact")


def _load(regions):
    P = {}
    for f, pos in FILES.items():
        d = P.setdefault(pos, {})
        for ch in pd.read_csv(R / f"{f}.csv.gz", dtype={"region": str, "col": str, "row": str, "t": str},
                              chunksize=1_000_000, keep_default_na=False):
            ch = ch[ch.region.isin(regions) & ch.t.str.isdigit()]
            ch = ch[ch.t.astype(int).isin(YEARS)]
            for r, c, w, t, v in zip(ch.region, ch.col, ch.row, ch.t.astype(int), ch.value):
                if v:
                    d.setdefault(r, {})[(c, w, t)] = float(v)
    return P


def _input(P0, S, T, REGAGG, grpr, rows_to_g, breed):
    """The reporting's input rebuilt from CAPTRD's stored output (the module's docstring)."""
    P = {pos: {r: dict(d) for r, d in regs.items()} for pos, regs in P0.items() if pos != "SERIES"}
    rowsout = set(S.s_rowsest) | set(S.oagg) | {"YILD", "PROD", "PRIC", "META"}
    ms = set(S.ms)
    for regs in P.values():                                    # DOMM = DEMD (l. 293), DEMD dropped
        for r, d in regs.items():
            if r in ms or r in REGAGG:
                for (c, w, t) in [k for k in d if k[0] == "DOMM" and k[1] in rowsout]:
                    del d[(c, w, t)]
                for (c, w, t) in [k for k in d if k[0] == "DEMD"]:
                    d[("DOMM", w, t)] = d.pop((c, w, t))
    groups_only, est_groups = set(S.oagg) - set(S.s_rowsest), grpr & set(S.oagg)
    g_members = {}
    for a, g in rows_to_g:
        g_members.setdefault(g, []).append(a)
    for r in S.ms:
        pdat = P["p_Data"].get(r, {})
        for pos in ("p_Data", "Step1", "Step2", "Step3"):                # the Scen of l. 199-223
            d = P.get(pos, {}).get(r, {})
            for (c, w, t) in list(d):
                if w in groups_only:
                    del d[(c, w, t)]
                elif w in est_groups and c in S.mrkbalee:
                    prep = any(pdat.get((c, x, tt), 0.0) for x in g_members[w] for tt in T.expostt)
                    if not (prep or P["Support"].get(r, {}).get((c, w, t), 0.0)):
                        del d[(c, w, t)]
        d, ex = P["Step3"].setdefault(r, {}), P["Expert"].get(r, {})
        for (c, w, t) in list(d):
            if w in FOSSIL and c != "DOMM" and t in T.exante and ex.get((c, w, t), 0.0):
                del d[(c, w, t)]
        for (c, w, t), v in P0["SERIES"].get(r, {}).items():
            if c in breed and w == "SLGW" and t in T.exante:
                d[(c, w, t)] = v
        for t in T.exante:
            d.pop(("INHA", "LEVL", t), None)
    for pos in [p for p in P if p not in KEEP_AGG]:
        for g in REGAGG:
            P[pos].pop(g, None)
    return P


def _run(P, S, T, breed, X):
    """The reporting and what captrd.gms does after it, with X = AsCoded (which of CAPRI's errors to reproduce)."""
    rep = AR.aggreg_and_report(P, S, T, coef_hfcs_maiz=0.6, as_coded=X)
    for r in S.ms:                                            # captrd.gms l. 1300-1304 for the member states
        d = P["Step3"].setdefault(r, {})
        for (c, w, t), v in P["Expert"].get(r, {}).items():
            if w in FOSSIL and t in T.exante and v:
                d[(c, w, t)] = v
        for t in T.exante:
            v = P["p_Data"].get(r, {}).get(("INHA", "LEVL", t), 0.0)
            if v:
                d[("INHA", "LEVL", t)] = v
    AR.copy_regagg(P, rep, T, mpact=S.mpact, pact=sorted(S.pact), fossil_fuels=FOSSIL, as_coded=X.labour)
    ser = AR.series(P, rep.rout, rep, T)
    AR.delete_breed_slgw(P, rep.rout, breed, T.exante)
    return P, ser, rep


@pytest.fixture(scope="module")
def stage4():
    S, grpr, rows_to_g, breed = _sets()
    REGAGG, _ = AR.regagg(S)
    P0 = _load(set(S.ms) | set(REGAGG) | {"EU014000", "EU27yr19"})
    T0 = TS.build(1984, 2070, EXANTE, 2017, LST_DGAGRI, uaar_years_any=range(1984, 2019),
                  uaar_years_all=range(1995, 2019), expostt_extra=[2019])
    yrs = set(YEARS)
    T = AR.Years(years=sorted(yrs), years_cur=[y for y in T0.years_cur if y in yrs],
                 exante=[y for y in EXANTE if y in yrs], expostt=[y for y in T0.expostt if y in yrs],
                 exantet=[y for y in T0.exantet if y in yrs], lst_dgagri=LST_DGAGRI, lst_expost=T0.lst_expost)
    P, ser, rep = _run(_input(P0, S, T, REGAGG, grpr, rows_to_g, breed), S, T, breed, AR.AsCoded.all())
    return P, ser, rep, P0, S, (T, REGAGG, grpr, rows_to_g, breed)


def _cmp(mine, ref, regions, tol=1e-6):
    n = ok = 0
    bad = Counter()
    for r in regions:
        a, b = mine.get(r, {}), ref.get(r, {})
        for k in set(a) | set(b):
            x, y = a.get(k, 0.0), b.get(k, 0.0)
            n += 1
            if abs(x - y) <= tol * max(abs(y), 1e-6):
                ok += 1
            else:
                bad[(r, k[0], k[1])] += 1
    return n, ok, bad


@pytest.mark.slow
@need
def test_regagg_as_captrd(stage4):
    rep = stage4[2]
    assert rep.regagg == ["EU_WEST", "EU_EAST", "EU", "WBA", "EU013000"]
    n = {g: len(m) for g, m in rep.regagg_from_ms.items()}
    assert n == {"EU_WEST": 13, "EU_EAST": 13, "EU": 27, "WBA": 6, "EU013000": 13}


@pytest.mark.slow
@need
def test_member_states_reproduced(stage4):
    P, ser, _rep, P0, S, _ = stage4
    for pos in ("Step3", "Step2", "Step1", "p_Data"):
        n, ok, bad = _cmp(P[pos], P0[pos], S.ms)
        print(pos, n, ok, bad.most_common(5))
        assert ok == n
    n, ok, bad = _cmp(ser, P0["SERIES"], S.ms)
    print("series", n, ok, bad.most_common(5))
    assert ok == n


@pytest.mark.slow
@need
def test_regional_aggregates_equal_captrds(stage4):
    P, ser, rep, P0, _S, _ = stage4
    for pos in ("Step2", "Step1"):
        n, ok, bad = _cmp(P[pos], P0[pos], rep.regagg)
        print(pos, n, ok, bad.most_common(5))
        assert ok == n
    mb = set(_S.mrkbalee)
    fill = lambda c, w: (c in mb and w in ("CERE", "OILS")) or c == "OILS"        # noqa: E731  (the members' fills)
    n, ok, bad = _cmp(P["p_Data"], P0["p_Data"], rep.regagg)
    print("p_Data", n, ok, bad.most_common(5))
    assert n - ok == sum(v for (r, c, w), v in bad.items() if fill(c, w)) <= 1
    for pos, mine, ref in (("Step3", P["Step3"], P0["Step3"]), ("series", ser, P0["SERIES"])):
        n, ok, bad = _cmp(mine, ref, rep.regagg)
        eu_caput = sum(v for (r, c, w), v in bad.items() if r == "EU" and c in ("INHA", "EXPE", "UVAD", "CCSP"))
        fills = sum(v for (r, c, w), v in bad.items() if fill(c, w))
        print(pos, n, ok, "EU per caput", eu_caput, "members' fills", fills,
              [(k, v) for k, v in bad.items() if not (k[0] == "EU" and k[1] in ("INHA", "EXPE", "UVAD", "CCSP"))
               and not fill(k[1], k[2])])
        assert n - ok == eu_caput + fills and eu_caput <= 700 and fills <= 22


@pytest.fixture(scope="module")
def fixed(stage4):
    """The same input with CAPRI's errors fixed (the defaults: FIX-13 to FIX-16)."""
    _P, _ser, _rep, P0, S, (T, REGAGG, grpr, rows_to_g, breed) = stage4
    P, ser, rep = _run(_input(P0, S, T, REGAGG, grpr, rows_to_g, breed), S, T, breed, AR.AsCoded())
    return P, ser, rep, P0, S, T


@pytest.mark.slow
@need
def test_fixes_of_the_reporting(fixed):
    """FIX-13: the aggregates' margin in CSSP, none in CCSP; FIX-15: their population in Step3 the members' p_data and
    their per caput rows the members' population-weighted means; FIX-16: their GROF labour the members' sum. The member
    states' records are the as-coded run's (the fixes act on the aggregates only, FIX-14 where DG AGRI has a share)."""
    P, ser, rep, P0, S, T = fixed
    n_cssp = n_caput = n_lab = 0
    for g in rep.regagg:
        mem = rep.regagg_from_ms[g]
        for pos in ("p_Data", "Step3"):
            d = P[pos].get(g, {})
            assert not any(c == "CCSP" for (c, w, t) in d)
            for (c, w, t), v in d.items():
                if c == "CSSP" and w in set(S.s_rowsest):
                    assert v == pytest.approx(d.get(("UVAD", w, t), 0.0) - d.get(("UVAG", w, t), 0.0), rel=1e-12)
                    n_cssp += 1
        for t in T.exante:
            pops = [P["p_Data"].get(m, {}).get(("INHA", "LEVL", t), 0.0) for m in mem]
            assert P["Step3"][g][("INHA", "LEVL", t)] == pytest.approx(sum(pops), rel=1e-12)
            for w in ("POTA", "BEEF", "COMI"):
                if P["Step3"][g].get(("INHA", w, t)):
                    mean = sum(P["Step3"].get(m, {}).get(("INHA", w, t), 0.0) * p for m, p in zip(mem, pops)) / sum(pops)
                    assert P["Step3"][g][("INHA", w, t)] == pytest.approx(mean, rel=1e-9)
                    n_caput += 1
            for w in ("LABT", "LABF", "LABP"):
                tot = sum(P["Step3"].get(m, {}).get(("GROF", w, t), 0.0) for m in mem)
                assert P["Step3"][g].get(("GROF", w, t), 0.0) == pytest.approx(tot, rel=1e-12)
                n_lab += tot != 0.0
    print("CSSP", n_cssp, "per caput", n_caput, "labour", n_lab)
    assert n_cssp and n_caput and n_lab
    n, ok, bad = _cmp({m: P["Step3"].get(m, {}) for m in S.ms}, {m: stage_ms for m, stage_ms in P0["Step3"].items()},
                      S.ms)
    assert ok == n


def test_isoglucose_share_fixed():
    """FIX-14 on one member: without DG AGRI's HCOS the estimation's HCOM.HFCS stays (as coded: deleted); with one,
    the share of the member's smallest Aglink region alone (as coded: the sum over its regions)."""
    S = AR.Sets(ms=["DK000000"], msincl=["DK000000"], map_rr={("EU014000", "DK000000"), ("EU27yr19", "DK000000")},
                nuts0={"DK000000"}, rmeu=[], rmeu_to_euagg_years=set(), euallagg={"EU014000", "EU27yr19"},
                eureg={"EU014000", "EU27yr19"}, s_colsest=[], s_rowsest=[], mrkbalee=[], oagg=[], r_t_oagg=set(),
                mpact=[], maact=[], pact=set(), pact_to_io=set(), pact_to_y=set(), actaggt=[], p_t_actagg=set(),
                dompos=[], o=[], seco=[])
    T = AR.Years(years=[2030], years_cur=[2030], exante=[2030], expostt=[], exantet=[2030], lst_dgagri=2040,
                 lst_expost=2018)

    def run(dg, as_coded):
        P = {"Step3": {"DK000000": {("HCOM", "HFCS", 2030): 0.212, ("HCOM", "SUGA", 2030): 200.0}}, "DGAgri": dg}
        AR._hfcs_ms(AR.PR(P), S, T, 0.6, as_coded)
        return P["Step3"]["DK000000"].get(("HCOM", "HFCS", 2030), 0.0)
    assert run({}, False) == 0.212 and run({}, True) == 0.0
    dg = {"EU014000": {("HCOS", "HFCS", 2030): 0.02}, "EU27yr19": {("HCOS", "HFCS", 2030): 0.04}}
    assert run(dg, False) == pytest.approx(200.0 * 0.02 / 0.98)
    assert run(dg, True) == pytest.approx(200.0 * 0.06 / 0.94)
