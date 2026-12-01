"""CAPTRD-MOD: CAPTRD's reporting of its results (captrd/aggreg_and_report.gms, CAPRI star 3.0, captrd.gms l. 1250)
and the reporting series (captrd.gms l. 1262-1321): stage 4 of CAPTRD_MOD.md section 12.5. The lines cited are
aggreg_and_report.gms's unless captrd.gms is named.

  l. 21-44     RowsOut and ColsOut, the rows and columns of the series; Scen, the result positions aggregated
  l. 49-60     REGAGG, the regional aggregates (the rMEU with an after-Brexit link to an EU aggregate, WBA,
               %EU_EASTBUR%) whose member states (NUTS0) are all in the run (MSINCL); REGAGG_FROM_MS
  l. 70-83     isoglucose of the member states in the ex-ante years: MAPR from PRCI.MAIZ, the consumption share HCOS
               from DG AGRI's, HCOM; PRCI added to MrkBalee
  l. 89-103    DG AGRI's positions (DGAgri, DGAgri1) of the aggregates: market balances and activity levels
  l. 116-179   the aggregates' results: activity levels and population (sums), market balances (sums), per caput
               consumption and expenditure (weighted by the population), input and output coefficients (weighted by
               the levels) and yields, prices UVAG and UVAD and the margin CCSP, revenues TOOU, the isoglucose share
  l. 199-223   the product groups (OAGG) of the aggregates and the member states: market balances where empty, the
               isoglucose self-sufficiency, prices, per caput consumption, CSSP (Scen without Support, Support1, Data)
  l. 227-283   ROut with Rest; BASM added: PROD of the estimated columns, the piglets' herd, the aggregates' herds and
               days, the activity aggregates (ActAggT): levels where empty, herds, days, revenues, production, yields
  l. 285-301   Scen without BASM and p_Data: prices, DEMD (the estimated DOMM, every position), DOMM re-aggregated from
               DOMPOS, NTRD, PROD of the outputs and secondary products, the EU's last ex-post year
  captrd.gms l. 1262-1305  REST(ROUT): labour, fossil fuels and population of Step3 (step3_copies.copy; for a regional
               aggregate MAP_RR(MS, Rest) is empty, so its labour positions are deleted)
  captrd.gms l. 1312-1313  SERIES: p_data in the ex-post years, Step3 in the ex-ante years (Rest, ColsOut, RowsOut)
  captrd.gms l. 1318  the female breeding animals' SLGW of Step3 deleted (after the series)

The result positions are dictionaries P[position][region][(col, row, year)] = value, changed in place; GAMS's semantics
kept: an assignment reads its right side on the values from before the statement, covers its whole domain where it
has no $-condition on the left (a zero deletes), and a $-condition on the left leaves the other records alone. Each
statement's arithmetic is a named function quoting its GAMS in capri_mod/pipeline/captrd/equations/aggreg_and_report.py.

The FARM_M branch (farm types) is not ported: with %FARM_M% on, l. 64-181 and 189-195 are skipped.

Departures from CAPRI: four of CAPRI's errors fixed by default, each reproduced as coded by its setting
(docs/dev/CAPRI_DEPARTURES_REGISTER.md; AsCoded): the aggregates' margin written to CSSP, not CCSP (FIX-13); the members'
isoglucose consumption from the share of their EU part alone, and left as estimated where DG AGRI gives no share, as
in the Aglink 2023 data (FIX-14); the aggregates' per caput rows aggregated with the members' population from p_data
where Step1-3 has none (FIX-15); the aggregates' labour summed from their members (FIX-16).
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple

from capri_mod.pipeline.captrd.equations import aggreg_and_report as EQ

K = Tuple[str, str, int]
Reg = Dict[str, Dict[K, float]]
P_T = Dict[str, Reg]

#: l. 29-37: the result positions aggregated (GAMS's labels; p_Data is p_data)
SCEN = ["p_Data", "Data", "Step1", "Step2", "Step3", "Support", "Support1"]


@dataclass
class Sets:
    """The sets of the reporting (capri_data/pipeline/captrd/sets; sets_captrd.gms, reports/aggreg_sets.gms)."""
    ms: List[str]                                  # MS (sets_captrd.gms l. 54-56: RMSSUP)
    msincl: List[str]                              # MSINCL, the countries of the run (captrd.gms l. 215-222)
    map_rr: Set[Tuple[str, str]]
    nuts0: Set[str]
    rmeu: List[str]
    rmeu_to_euagg_years: Set[Tuple[str, str, str]]
    euallagg: Set[str]
    eureg: Set[str]                                # EUreg of the %Aglink% version (CurEuropAgg, captrd.gms l. 654)
    s_colsest: List[str]
    s_rowsest: List[str]
    mrkbalee: List[str]
    oagg: List[str]
    r_t_oagg: Set[Tuple[str, str]]
    mpact: List[str]
    maact: List[str]
    pact: Set[str]
    pact_to_io: Set[Tuple[str, str]]
    pact_to_y: Set[Tuple[str, str]]
    actaggt: List[str]
    p_t_actagg: Set[Tuple[str, str]]               # CAPTRD's (sets_captrd.gms l. 367-374)
    dompos: List[str]
    o: List[str]
    seco: List[str]
    eu_eastbur: str = "EU013000"                   # sets_captrd.gms l. 173
    wba_in_cureuropagg: bool = False               # captrd.gms l. 655-657: only the Aglink 2019, 2020, 2022 versions


@dataclass
class Years:
    years: List[int]                               # Years (every year with records is enough)
    years_cur: List[int]                           # YearsCur
    exante: List[int]
    expostt: List[int]
    exantet: List[int]
    lst_dgagri: int
    lst_expost: int


@dataclass
class AsCoded:
    """Which of CAPRI's reporting errors to reproduce (True: as coded; docs/dev/CAPRI_DEPARTURES_REGISTER.md). The
    defaults are the settings captrd.report_ccsp_as_coded (FIX-13), captrd.hfcs_share_as_coded (FIX-14),
    captrd.regagg_per_caput_as_coded (FIX-15) and captrd.regagg_labour_as_coded (FIX-16)."""
    ccsp: bool = False
    hfcs_share: bool = False
    per_caput: bool = False
    labour: bool = False

    @classmethod
    def from_settings(cls) -> "AsCoded":
        from capri_mod.settings import current as _settings
        g = _settings().get
        return cls(bool(g("captrd.report_ccsp_as_coded")), bool(g("captrd.hfcs_share_as_coded")),
                   bool(g("captrd.regagg_per_caput_as_coded")), bool(g("captrd.regagg_labour_as_coded")))

    @classmethod
    def all(cls) -> "AsCoded":
        """CAPRI as coded throughout (the parity tests against CAPTRD's stored results)."""
        return cls(True, True, True, True)


@dataclass
class Report:
    regagg: List[str]
    regagg_from_ms: Dict[str, List[str]]
    rowsout: Set[str]
    colsout: Set[str]
    rout: List[str] = field(default_factory=list)


class PR:
    """P_Result's positions: g reads a record (0 if absent), put writes one (a zero deletes)."""

    def __init__(self, P: P_T):
        self.P = P

    def g(self, pos: str, r: str, c: str, w: str, t: int) -> float:
        return self.P.get(pos, {}).get(r, {}).get((c, w, t), 0.0)

    def put(self, pos: str, r: str, c: str, w: str, t: int, v: float) -> None:
        d = self.P.setdefault(pos, {}).setdefault(r, {})
        if v:
            d[(c, w, t)] = v
        else:
            d.pop((c, w, t), None)

    def keys(self, pos: str, r: str) -> Iterable[K]:
        return list(self.P.get(pos, {}).get(r, {}).keys())

    def years(self, pos: str, regions: Iterable[str]) -> Set[int]:
        return {t for r in regions for (_c, _w, t) in self.P.get(pos, {}).get(r, {})}

    def assign(self, new: Dict[Tuple[str, str, str, str, int], float],
               domain: Optional[Callable[[str, str, str, str, int], bool]] = None,
               scope: Iterable[Tuple[str, str]] = ()) -> None:
        """A statement's results, written after its right sides were read. domain: the assigned domain of a statement
        without a $-condition on the left, over the (position, region) pairs of scope: its records not in new are
        deleted."""
        if domain is not None:
            for pos, r in scope:
                d = self.P.get(pos, {}).get(r, {})
                for (c, w, t) in list(d):
                    if (pos, r, c, w, t) not in new and domain(pos, r, c, w, t):
                        del d[(c, w, t)]
        for (pos, r, c, w, t), v in new.items():
            self.put(pos, r, c, w, t, v)


def regagg(S: Sets) -> Tuple[List[str], Dict[str, List[str]]]:
    r"""REGAGG and REGAGG_FROM_MS (l. 49-60). GAMS's $ binds to the operand before it: `not (A eq B) $ A` is
    not ((A eq B) $ A), so an aggregate is dropped where not all its NUTS0 members are in the run or none is.

    CAPRI's GAMS (captrd/aggreg_and_report.gms l. 49-60):

            SET REGAGG(RALL) "Regional aggregates for reporting";
            REGAGG(rMEU) $ sum(RMEU_TO_EUAGG_years(RMEU,EUAllAgg,"afterBrexit"),1) = yes ;
            REGAGG("WBA") = yes ;
            REGAGG("%EU_EASTBUR%") = yes ;
            REGAGG(REGAGG) $  (not ( SUM(MAP_RR(REGAGG,MSINCL),1) eq SUM(MAP_RR(REGAGG,NUTS0),1))
                                   $ SUM(MAP_RR(REGAGG,MSINCL),1) ) = no;
            SET REGAGG_FROM_MS(RALL,RALL);
            REGAGG_FROM_MS(REGAGG,MSINCL) $ MAP_RR(REGAGG,MSINCL) = YES;

    Departures from CAPRI: none.
    """
    out = [m for m in S.rmeu if any((m, a, "afterBrexit") in S.rmeu_to_euagg_years for a in S.euallagg)]
    out += [g for g in ("WBA", S.eu_eastbur) if g not in out]
    incl = set(S.msincl)
    keep = []
    for g in out:
        n_in = sum(1 for a, m in S.map_rr if a == g and m in incl)
        n_0 = sum(1 for a, m in S.map_rr if a == g and m in S.nuts0)
        if n_in and n_in == n_0:
            keep.append(g)
    members = {g: [m for m in S.msincl if (g, m) in S.map_rr] for g in keep}
    return keep, members


def aggreg_and_report(P: P_T, S: Sets, T: Years, *, coef_hfcs_maiz: float, rest: Iterable[str] = (),
                      as_coded: Optional[AsCoded] = None) -> Report:
    """aggreg_and_report.gms on the result positions P (changed in place). rest: the regions of Rest at l. 227 besides
    the aggregates and member states (the NUTS 2 regions; empty: only these). as_coded: which of CAPRI's errors to
    reproduce (AsCoded; None: the settings). Returns the sets the series need."""
    X = as_coded if as_coded is not None else AsCoded.from_settings()
    R = PR(P)
    rowsout = set(S.s_rowsest) | set(S.oagg) | {"YILD", "PROD", "PRIC", "META"}                       # l. 21-27
    colsout = set(S.s_colsest) | {"Lst_Expost", "INHA", "DEMD"} | set(S.actaggt)                      # l. 39-44
    REGAGG, FROM = regagg(S)
    rep = Report(REGAGG, FROM, rowsout, colsout)
    mrkbalee = list(S.mrkbalee)
    _hfcs_ms(R, S, T, coef_hfcs_maiz, X.hfcs_share)
    if "PRCI" not in mrkbalee:                                                                       # l. 83
        mrkbalee.append("PRCI")
    _dgagri(R, S, T, REGAGG, FROM, mrkbalee)
    _regagg_results(R, S, T, REGAGG, FROM, mrkbalee, X)
    rout = list(REGAGG) + [m for m in S.ms if m not in REGAGG]                                         # l. 191-192
    _groups(R, S, T, rout, mrkbalee)
    rout += [r for r in rest if r not in rout]                                                       # l. 227
    rep.rout = rout
    _activities(R, S, T, rout, REGAGG, FROM)
    _final(R, S, T, rout, rowsout)
    return rep


def _scen_years(R: PR, scen: Iterable[str], regions: Iterable[str]):
    return [(s, t) for s in scen for t in sorted(R.years(s, regions))]


def _hfcs_ms(R: PR, S: Sets, T: Years, coef: float, as_coded: bool) -> None:
    """l. 70-81: MAPR, HCOS and HCOM of HFCS of the member states in the ex-ante years, every Scen.

    as_coded False (FIX-14, setting captrd.hfcs_share_as_coded): the share of the member's smallest Aglink region alone
    (its EU part, EU014000 or EU013000, not summed with EU27yr19), and where DG AGRI gives no share (the Aglink 2023
    data hold none) HCOS and HCOM.HFCS are left as the estimation has them (its HCOM.HFCS follows DG AGRI's through
    DGAgri1's supports) instead of being set to zero."""
    cur = [g for g in sorted(S.euallagg) if g in S.eureg] + (["WBA"] if S.wba_in_cureuropagg else [])
    size = {g: sum(1 for a, m in S.map_rr if a == g and m in S.nuts0) for g in cur}
    for m in S.msincl:
        aggs = [g for g in cur if (g, m) in S.map_rr]                                   # MS_TO_RMSAGG(MS, CurEuropAgg)
        if not as_coded:
            aggs = sorted(aggs, key=lambda g: (size[g], g))[:1]
        for s in SCEN:
            for t in T.exante:
                R.put(s, m, "MAPR", "HFCS", t, EQ.p_result_MAPR_HFCS(R.g(s, m, "PRCI", "MAIZ", t), coef))
                terms = [(R.g("DGAgri", g, "HCOS", "HFCS", t), R.g("DGAgri", g, "HCOS", "HFCS", T.lst_dgagri),
                          t > T.lst_dgagri) for g in aggs]
                hcos = EQ.p_result_HCOS_HFCS_MS(terms)
                if not as_coded and not hcos:
                    continue
                R.put(s, m, "HCOS", "HFCS", t, hcos)
                hcom = EQ.p_result_HCOM_HFCS_MS(R.g(s, m, "HCOM", "SUGA", t), hcos) if hcos != 1.0 else 0.0
                R.put(s, m, "HCOM", "HFCS", t, hcom)


def _dgagri(R: PR, S: Sets, T: Years, REGAGG, FROM, mrkbalee) -> None:
    """l. 89-103: DGAgri and DGAgri1 of the aggregates (market balances on S_RowsEst, LEVL on S_ColsEst), YearsCur."""
    rows, cols = set(S.s_rowsest), set(S.s_colsest)
    for pos in ("DGAgri", "DGAgri1"):
        new: Dict = {}
        for g in REGAGG:
            for t in T.years_cur:
                cand = defaultdict(list)
                for m in FROM[g]:
                    for (c, w, tt) in R.keys(pos, m):
                        if tt == t and ((c in mrkbalee and w in rows) or (c in cols and w == "LEVL")):
                            cand[(c, w)].append(R.g(pos, m, c, w, t))
                own = {(c, w) for (c, w, tt) in R.keys(pos, g) if tt == t
                       and ((c in mrkbalee and w in rows) or (c in cols and w == "LEVL"))}
                for (c, w) in set(cand) | own:
                    if pos == "DGAgri":                                                             # l. 89-92, 97-100
                        v = EQ.p_result_DGAgri_REGAGG(R.g(pos, g, c, w, t), cand.get((c, w), []))
                    else:                                                                          # l. 94-95, 102-103
                        v = EQ.p_result_sum_REGAGG(cand.get((c, w), []))
                    new[(pos, g, c, w, t)] = v
        yc = set(T.years_cur)
        R.assign(new, domain=lambda p, r, c, w, t: t in yc and ((c in mrkbalee and w in rows)
                                                                or (c in cols and w == "LEVL")),
                 scope=[(pos, g) for g in REGAGG])


def _sum_members(R: PR, pos: str, members: Iterable[str], pred) -> Dict[Tuple[str, str, int], List[float]]:
    acc = defaultdict(list)
    for m in members:
        for (c, w, t) in R.keys(pos, m):
            if pred(c, w):
                acc[(c, w, t)].append(R.g(pos, m, c, w, t))
    return acc


def _regagg_results(R: PR, S: Sets, T: Years, REGAGG, FROM, mrkbalee, X: AsCoded) -> None:
    """l. 116-179 over Scen and Years.

    X.per_caput False (FIX-15, setting captrd.regagg_per_caput_as_coded): in Step1-3 a member's population is its
    INHA.LEVL or, where the position has none (the member states' Step3 gets it only after the reporting, captrd.gms
    l. 1303-1304; Step1 and Step2 never), its p_data INHA.LEVL of the year, the population path the estimation uses:
    the aggregates' INHA.LEVL, per caput consumption and expenditure (and so UVAD and CSSP) are aggregated with it.
    X.ccsp False (FIX-13, setting captrd.report_ccsp_as_coded): the margin UVAD - UVAG written to CSSP, not CCSP."""
    cols, rows = set(S.s_colsest), set(S.s_rowsest)
    io = defaultdict(set)
    for a, w in S.pact_to_io:
        io[a].add(w)
    py = defaultdict(list)
    for a, o in sorted(S.pact_to_y):
        py[a].append(o)
    mpact = set(S.mpact)
    scope = [(s, g) for s in SCEN for g in REGAGG]
    fallback = (lambda s: s in ("Step1", "Step2", "Step3")) if not X.per_caput else (lambda s: False)

    def pop(s, m, t):
        """A member's population in position s (FIX-15: p_data's where the position has none)."""
        v = R.g(s, m, "INHA", "LEVL", t)
        return v if (v or not fallback(s)) else R.g("p_Data", m, "INHA", "LEVL", t)
    # (1) l. 116-119: activity levels and population
    new = {}
    for s in SCEN:
        for g in REGAGG:
            levl = _sum_members(R, s, FROM[g], lambda c, w: w == "LEVL" and (c in cols or c == "INHA"))
            for (c, w, t), v in levl.items():
                new[(s, g, c, w, t)] = EQ.p_result_sum_REGAGG(v)
            if fallback(s):
                for t in sorted(R.years(s, FROM[g])):
                    new[(s, g, "INHA", "LEVL", t)] = EQ.p_result_sum_REGAGG([pop(s, m, t) for m in FROM[g]])
    R.assign(new, domain=lambda p, r, c, w, t: w == "LEVL" and (c in cols or c == "INHA"), scope=scope)
    # (2) l. 125-126: market balance positions
    mb = set(mrkbalee)
    new = {}
    for s in SCEN:
        for g in REGAGG:
            for (c, w, t), v in _sum_members(R, s, FROM[g], lambda c, w: c in mb and w in rows).items():
                new[(s, g, c, w, t)] = EQ.p_result_sum_REGAGG(v)
    R.assign(new, domain=lambda p, r, c, w, t: c in mb and w in rows, scope=scope)
    for s in SCEN:
        for g in REGAGG:
            yrs = sorted(R.years(s, [g] + FROM[g]))
            new = {}
            for t in yrs:
                inha = R.g(s, g, "INHA", "LEVL", t)
                # (3) l. 132-134: per caput consumption
                if inha:
                    for w in rows - {"LEVL"}:
                        terms = [(R.g(s, m, "INHA", w, t), pop(s, m, t)) for m in FROM[g]]
                        new[(s, g, "INHA", w, t)] = EQ.p_result_INHA_rows_REGAGG(terms, inha)
                    # l. 139-141: per caput expenditure
                    for w in rows:
                        if R.g(s, g, "HCOM", w, t):
                            terms = [(R.g(s, m, "EXPE", w, t), pop(s, m, t)) for m in FROM[g]]
                            new[(s, g, "EXPE", w, t)] = EQ.p_result_EXPE_REGAGG(terms, inha)
                # (4) l. 147-150: input and output coefficients
                for a in mpact:
                    levl = R.g(s, g, a, "LEVL", t)
                    if levl > 0.0:
                        for w in io[a] & rows:
                            terms = [(R.g(s, m, a, "LEVL", t), R.g(s, m, a, w, t)) for m in FROM[g]]
                            new[(s, g, a, w, t)] = EQ.p_result_IO_REGAGG(terms, levl)
            R.assign(new)
            new = {}
            for t in yrs:
                for a in mpact:                                                                   # l. 152-153
                    if R.g(s, g, a, "LEVL", t):
                        new[(s, g, a, "YILD", t)] = EQ.p_result_YILD_REGAGG([R.g(s, g, a, o, t) for o in py[a]])
            R.assign(new)
            # (5) l. 159-166: prices, each statement on the values the one before wrote
            for col, f in (("UVAG", lambda t, w: EQ.p_result_UVAG(R.g(s, g, "EAAG", w, t), R.g(s, g, "GROF", w, t))
                            if R.g(s, g, "GROF", w, t) else None),
                           ("UVAD", lambda t, w: EQ.p_result_UVAD(R.g(s, g, "EXPE", w, t), R.g(s, g, "INHA", w, t))
                            if R.g(s, g, "INHA", w, t) else None),
                           ("CCSP" if X.ccsp else "CSSP", lambda t, w: EQ.p_result_CCSP(R.g(s, g, "UVAD", w, t), R.g(s, g, "UVAG", w, t))
                            if (R.g(s, g, "UVAG", w, t) and R.g(s, g, "UVAD", w, t)) else None)):
                new = {}
                for t in yrs:
                    for w in rows:
                        v = f(t, w)
                        if v is not None:
                            new[(s, g, col, w, t)] = v
                R.assign(new)
            # (6) l. 170-172: revenues
            new = {}
            for t in yrs:
                for a in mpact:
                    if R.g(s, g, a, "LEVL", t):
                        terms = [(R.g(s, g, a, w, t), R.g(s, g, "UVAG", w, t)) for w in sorted(io[a] & rows)]
                        new[(s, g, a, "TOOU", t)] = EQ.p_result_TOOU_REGAGG(terms)
            R.assign(new)
            # (7) l. 176-179: the isoglucose share, ex-ante years
            for t in T.exante:
                hf, su = R.g(s, g, "HCOM", "HFCS", t), R.g(s, g, "HCOM", "SUGA", t)
                if hf + su:
                    R.put(s, g, "HCOS", "HFCS", t, EQ.p_result_HCOS_HFCS_regAgg(hf, su))


def _groups(R: PR, S: Sets, T: Years, rout: List[str], mrkbalee) -> None:
    """l. 199-223: the product groups (OAGG) of ROut over Scen without Support, Support1 and Data."""
    scen = [s for s in SCEN if s not in ("Support", "Support1", "Data")]                             # l. 199-201
    grp = defaultdict(list)
    for g, w in S.r_t_oagg:
        grp[g].append(w)
    oagg = [g for g in S.oagg if g in grp]
    for s in scen:
        for r in rout:
            yrs = sorted(R.years(s, [r]))
            new = {}
            for t in yrs:                                                                          # l. 203-204
                for c in mrkbalee:
                    for g in oagg:
                        if not R.g(s, r, c, g, t):
                            new[(s, r, c, g, t)] = EQ.p_result_OAGG([R.g(s, r, c, w, t) for w in grp[g]])
            R.assign(new)
            for t in T.exante:                                                                     # l. 208-209
                if R.g(s, r, "HCOM", "HFCS", t):
                    R.put(s, r, "S1COM", "HFCS", t,
                          EQ.p_result_S1COM_HFCS(R.g(s, r, "MAPR", "HFCS", t), R.g(s, r, "HCOM", "HFCS", t)))
            new = {}
            for t in yrs:                                                                          # l. 214-215
                for g in S.oagg:
                    if R.g(s, r, "GROF", g, t):
                        new[(s, r, "UVAG", g, t)] = EQ.p_result_UVAG(R.g(s, r, "EAAG", g, t), R.g(s, r, "GROF", g, t))
            R.assign(new)
            new = {}
            for t in yrs:                                                                          # l. 217
                for g in S.oagg:
                    new[(s, r, "INHA", g, t)] = EQ.p_result_INHA_OAGG([R.g(s, r, "INHA", w, t) for w in grp.get(g, [])])
            og = set(S.oagg)
            R.assign(new, domain=lambda p, rr, c, w, t: c == "INHA" and w in og, scope=[(s, r)])
            new = {}
            for t in yrs:                                                                          # l. 219-220
                for g in S.oagg:
                    if R.g(s, r, "INHA", g, t):
                        new[(s, r, "UVAD", g, t)] = EQ.p_result_UVAD(R.g(s, r, "EXPE", g, t), R.g(s, r, "INHA", g, t))
            R.assign(new)
            new = {}
            for t in yrs:                                                                          # l. 222-223
                for g in S.oagg:
                    if R.g(s, r, "UVAD", g, t) and R.g(s, r, "UVAG", g, t):
                        new[(s, r, "CSSP", g, t)] = EQ.p_result_CSSP_OAGG(R.g(s, r, "UVAD", g, t),
                                                                          R.g(s, r, "UVAG", g, t))
            R.assign(new)


def _activities(R: PR, S: Sets, T: Years, rout: List[str], REGAGG, FROM) -> None:
    """l. 231-283 over Scen without Support, Support1, Data, with BASM."""
    scen = ["p_Data", "Step1", "Step2", "Step3", "BASM"]
    cols = set(S.s_colsest)
    for s in scen:                                                                                 # l. 233-234
        for r in rout:
            new = {}
            for t in sorted(R.years(s, [r])):
                for c in cols:
                    new[(s, r, c, "PROD", t)] = EQ.p_result_PROD_act(R.g(s, r, c, "LEVL", t), R.g(s, r, c, "YILD", t))
            R.assign(new, domain=lambda p, rr, c, w, t: w == "PROD" and c in cols, scope=[(s, r)])
    expostt, exantet = set(T.expostt), set(T.exantet)
    for s in scen:                                                                                 # l. 241-246
        for m in S.ms:
            for t in sorted(R.years(s, [m]) | R.years("p_Data", [m]) | R.years("BAST", [m])):
                if t in expostt:
                    R.put(s, m, "PIGL00", "HERD", t, EQ.p_result_PIGL00_Herd_ExpostT(
                        R.g(s, m, "GROF", "YPIG", t), R.g("p_Data", m, "PIGF", "YDAYS", t)))
                elif t in exantet:
                    R.put(s, m, "PIGL00", "HERD", t, EQ.p_result_PIGL00_Herd_exanteT(
                        R.g(s, m, "GROF", "YPIG", t), R.g("BAST", m, "PIGF", "YDAYS", t),
                        R.g("BASM", m, "PIGF", "YDAYS", t)))
    maact = set(S.maact)
    for s in scen:                                                                                 # l. 249-257
        new = {}
        for g in REGAGG:
            herd = _sum_members(R, s, FROM[g], lambda c, w: w == "HERD" and (c in maact or c == "PIGL00"))
            for (c, w, t), v in herd.items():
                new[(s, g, c, w, t)] = EQ.p_result_sum_REGAGG(v)
        R.assign(new, domain=lambda p, r, c, w, t: w == "HERD" and (c in maact or c == "PIGL00"),
                 scope=[(s, g) for g in REGAGG])
        new = {}
        for g in REGAGG:
            for t in sorted(R.years(s, [g])):
                for a in maact:
                    if R.g(s, g, a, "LEVL", t):
                        new[(s, g, a, "DAYS", t)] = EQ.p_result_Days_REGAGG(R.g(s, g, a, "HERD", t),
                                                                            R.g(s, g, a, "LEVL", t))
                if R.g(s, g, "GROF", "YPIG", t):
                    new[(s, g, "PIGF", "YDAYS", t)] = EQ.p_result_PIGF_YDays_REGAGG(R.g(s, g, "PIGL00", "HERD", t),
                                                                                    R.g(s, g, "GROF", "YPIG", t))
        R.assign(new)
    outp = set(S.pact) | set(S.actaggt)                                                            # OUTPtrd
    mem = defaultdict(list)
    for a, g in sorted(S.p_t_actagg):
        if a in outp and g in set(S.actaggt):
            mem[g].append(a)
    aggs = list(S.actaggt)
    for s in scen:                                                                                 # l. 262-283
        for r in rout:
            yrs = sorted(R.years(s, [r]))
            new = {}
            for t in yrs:
                for g in aggs:
                    if not R.g(s, r, g, "LEVL", t):
                        new[(s, r, g, "LEVL", t)] = EQ.p_result_ActAggT_LEVL(
                            [R.g(s, r, a, "LEVL", t) for a in mem[g]],
                            R.g(s, r, "GROF", "YPIG", t) if g == "PIGS" else 0.0)
            R.assign(new)
            new = {}
            for t in yrs:
                for g in aggs:
                    if R.g(s, r, g, "LEVL", t):
                        new[(s, r, g, "HERD", t)] = EQ.p_result_ActAggT_HERD(
                            [R.g(s, r, a, "HERD", t) for a in mem[g]],
                            R.g(s, r, "PIGL00", "HERD", t) if g == "PIGS" else 0.0)
            R.assign(new)
            for col, f in (("DAYS", lambda t, g, L: EQ.p_result_ActAggT_DAYS(R.g(s, r, g, "HERD", t), L)),
                           ("TOOU", lambda t, g, L: EQ.p_result_ActAggT_TOOU(
                               [(R.g(s, r, a, "LEVL", t), R.g(s, r, a, "TOOU", t)) for a in mem[g]], L))):
                new = {}
                for t in yrs:
                    for g in aggs:
                        L = R.g(s, r, g, "LEVL", t)
                        if L:
                            new[(s, r, g, col, t)] = f(t, g, L)
                R.assign(new)
            new = {}
            for t in yrs:
                for g in aggs:
                    new[(s, r, g, "PROD", t)] = EQ.p_result_ActAggT_PROD([R.g(s, r, a, "PROD", t) for a in mem[g]])
            ag = set(aggs)
            R.assign(new, domain=lambda p, rr, c, w, t: w == "PROD" and c in ag, scope=[(s, r)])
            new = {}
            for t in yrs:
                for g in aggs:
                    L = R.g(s, r, g, "LEVL", t)
                    if L:
                        new[(s, r, g, "YILD", t)] = EQ.p_result_ActAggT_YILD(R.g(s, r, g, "PROD", t), L)
            R.assign(new)


def _final(R: PR, S: Sets, T: Years, rout: List[str], rowsout: Set[str]) -> None:
    """l. 285-301 over Scen = Step1, Step2, Step3 (DEMD over every position)."""
    scen = ["Step1", "Step2", "Step3"]
    cols = set(S.s_colsest)
    for s in scen:                                                                                 # l. 290-291
        for r in rout:
            new = {}
            for t in sorted(R.years(s, [r])):
                for c in cols:
                    if R.g(s, r, c, "YILD", t):
                        new[(s, r, c, "PRIC", t)] = EQ.p_result_PRIC(R.g(s, r, c, "TOOU", t),
                                                                     R.g(s, r, c, "YILD", t))
            R.assign(new)
    for pos in list(R.P):                                                                          # l. 293
        new = {}
        for r in rout:
            for (c, w, t) in R.keys(pos, r):
                if c == "DOMM" and w in rowsout:
                    new[(pos, r, "DEMD", w, t)] = EQ.p_result_DEMD(R.g(pos, r, "DOMM", w, t))
        R.assign(new, domain=lambda p, rr, c, w, t: c == "DEMD" and w in rowsout, scope=[(pos, r) for r in rout])
    o, seco = set(S.o), set(S.seco)
    for s in scen:
        for r in rout:
            yrs = sorted(R.years(s, [r]))
            new = {}                                                                               # l. 294
            for t in yrs:
                for w in rowsout:
                    new[(s, r, "DOMM", w, t)] = EQ.p_result_DOMM([R.g(s, r, d, w, t) for d in S.dompos])
            R.assign(new, domain=lambda p, rr, c, w, t: c == "DOMM" and w in rowsout, scope=[(s, r)])
            new = {}                                                                               # l. 296
            for t in yrs:
                for w in rowsout:
                    new[(s, r, "NTRD", w, t)] = EQ.p_result_NTRD(R.g(s, r, "EXPT", w, t), R.g(s, r, "IMPT", w, t))
            R.assign(new, domain=lambda p, rr, c, w, t: c == "NTRD" and w in rowsout, scope=[(s, r)])
            new = {}                                                                               # l. 298-299
            for t in yrs:
                for w in o:
                    new[(s, r, "PROD", w, t)] = EQ.p_result_PROD_O(R.g(s, r, "GROF", w, t))
            R.assign(new, domain=lambda p, rr, c, w, t: c == "PROD" and w in o, scope=[(s, r)])
            new = {}
            for t in yrs:
                for w in seco:
                    new[(s, r, "PROD", w, t)] = EQ.p_result_PROD_O(R.g(s, r, "MAPR", w, t))
            R.assign(new, domain=lambda p, rr, c, w, t: c == "PROD" and w in seco, scope=[(s, r)])
    for t in T.years:                                                                              # l. 301
        R.put("Step3", "EU", "Lst_Expost", "META", t, EQ.p_result_Lst_Expost_meta(T.lst_expost))


def copy_regagg(P: P_T, rep: Report, T: Years, *, mpact: Iterable[str], pact: Iterable[str],
                fossil_fuels: Iterable[str], as_coded: Optional[bool] = None) -> None:
    """captrd.gms l. 1262-1305 for the regional aggregates (REST(ROUT) = YES): MAP_RR(MS, Rest) is empty for an
    aggregate, so its labour coefficients of BASM sum to zero; GROF's LABP, LABT and LABF of Step3 and its labour of
    Step1 are deleted, the activities' labour coefficients stay as aggregated and LABT = LABF + LABP; the fossil fuels
    from Expert; INHA.LEVL from p_data. The statements' arithmetic: step3_copies.copy (the same statements as
    copy_labour_biofuel_on_presult.gms, whose functions quote them); the member states' copy is that module's.

    as_coded False (FIX-16, setting captrd.regagg_labour_as_coded; None: the setting): the aggregate's labour from its
    members after their own copy: GROF's LABT, LABF and LABP of Step3 and Step1 their sums, each activity's labour
    coefficients their level-weighted means (l. 147-150's rule, p_result_IO_REGAGG), LABT = LABF + LABP; the members'
    copy must have run first."""
    from capri_mod.pipeline.captrd import step3_copies as SC
    if as_coded is None:
        from capri_mod.settings import current as _settings
        as_coded = bool(_settings().get("captrd.regagg_labour_as_coded"))
    R = PR(P)
    ilab = ("LABT", "LABF", "LABP")
    for g in rep.regagg:
        mem = rep.regagg_from_ms.get(g, [])
        for t in T.exante:
            s3 = {(c, w): v for (c, w, tt), v in P.get("Step3", {}).get(g, {}).items() if tt == t}
            ex = {(c, w): v for (c, w, tt), v in P.get("Expert", {}).get(g, {}).items() if tt == t}
            new = SC.copy(s3, lambda c, w: 0.0, mpact, pact, fossil_fuels, ex, R.g("p_Data", g, "INHA", "LEVL", t))
            d = P.setdefault("Step3", {}).setdefault(g, {})
            for (c, w), v in new.items():
                if v:
                    d[(c, w, t)] = v
                else:
                    d.pop((c, w, t), None)
            for w in ilab:                                                         # captrd.gms l. 1288-1289
                R.put("Step1", g, "GROF", w, t, 0.0)
            if as_coded:
                continue
            for pos in ("Step3", "Step1"):                                         # FIX-16
                for w in ilab:
                    R.put(pos, g, "GROF", w, t, EQ.p_result_sum_REGAGG([R.g(pos, m, "GROF", w, t) for m in mem]))
            for a in mpact:
                levl = R.g("Step3", g, a, "LEVL", t)
                if levl > 0.0:
                    for w in ("LABF", "LABP"):
                        R.put("Step3", g, a, w, t, EQ.p_result_IO_REGAGG(
                            [(R.g("Step3", m, a, "LEVL", t), R.g("Step3", m, a, w, t)) for m in mem], levl))
            from capri_mod.pipeline.captrd.equations import copy_labour_biofuel_on_presult as CL
            for a in pact:
                R.put("Step3", g, a, "LABT", t, CL.p_result_PACT_LABT_Step3(R.g("Step3", g, a, "LABF", t),
                                                                          R.g("Step3", g, a, "LABP", t)))


def series(P: P_T, regions: Iterable[str], rep: Report, T: Years) -> Dict[str, Dict[K, float]]:
    """captrd.gms l. 1312-1313: SERIES = p_data in the ex-post years, then Step3 in the ex-ante years (the second
    assignment covers its whole domain: an ex-ante year that is also ex post keeps only Step3's records)."""
    R = PR(P)
    out: Dict[str, Dict[K, float]] = {}
    expostt, exante = set(T.expostt), set(T.exante)
    for r in regions:
        d: Dict[K, float] = {}
        for pos, yrs in (("p_Data", expostt), ("Step3", exante)):
            for (c, w, t) in list(d):
                if t in yrs:
                    del d[(c, w, t)]
            for (c, w, t) in R.keys(pos, r):
                if t in yrs and c in rep.colsout and w in rep.rowsout:
                    d[(c, w, t)] = R.g(pos, r, c, w, t)
        out[r] = d
    return out


def delete_breed_slgw(P: P_T, regions: Iterable[str], breedact: Iterable[str], exante: Iterable[int]) -> None:
    """captrd.gms l. 1318: p_result(Rest, breedAct, "SLGW", exAnte, "Step3") = 0, after the series."""
    ex, b = set(exante), set(breedact)
    for r in regions:
        d = P.get("Step3", {}).get(r, {})
        for (c, w, t) in list(d):
            if c in b and w == "SLGW" and t in ex:
                del d[(c, w, t)]
