r"""CAPRI's estimation model of the fertiliser distribution, m_fertDist (fert/fert_mod.gms; CAPRI star 3.0), with the
supply model's equations it shares (supply/supply_model.gms), as CAPREG's base-year task solves it
(fert/ferttrm_cor_tj.gms, called by fert/ferttrm_bas.gms; plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md, R2c).

The model maximises v_hpdFert (hdpFert_) subject to (fert_mod.gms l. 784-818):
    NUT1_, NITMTOT_, potphoShDev_, IFA_, IFAReg_, e_raggFertDist, FERTBAL_, FertDistLo_, FertDistUp_, FertMinNgrp_,
    hdpFert_, scaleMultFac_, NUTNED_, NUTMIN_, FertDistExcr_, FertDistMine_, FertDistCres_, ManureNPK_,
    manExportOrAppl_, e_EXCRET, e_EXPPRD, e_ATMOSD, e_CRESID, e_MINFERT, e_MTRADEHa, e_BIOFIX, e_GASRUNANI,
    e_GASRUNMIN, e_GASRES, e_SURTOTHa, e_SURSOIHa, e_SURSOIkt, LandBalNoSlak_, e_csMTrade, e_addUpMTradeLo,
    e_addUpMTradeUp, e_fixMTrade, e_normalizeFertDist, e_logDensityNormFertDist.

CAPREG's switches at the base year (capreg/set_global_variables.gms, fert_mod.gms l. 28-43, declare_fertdist_symbols.gms
l. 302-306, ferttrm_cor_tj.gms l. 291, 404-407, 1453-1456): %BASELINE%, %ghgAbatement%, %PEST_DISAGG%, %ManureTrade%,
%envConst% and %FARM_M% off; %ManureTradeNEW% on, csAsHardConstraint on, %endoManAvFact% on with its slope 0;
p_ifaON 0, p_IFAReg 1, p_scaleMultFac 0, p_scaleWithNumberOfTerms 0, p_nitmtotON 1, p_useNormalizedFertDistInFOC 0,
p_kgDiffMin 0, p_onlyCountryWoRegions 1. So these rows are not generated: IFA_ (p_ifaON), FertDistLo_ and FertDistUp_
(p_kgDiffMin), scaleMultFac_ (p_scaleMultFac), e_normalizeFertDist (p_useNormalizedFertDistInFOC 0).

**A property of CAPRI's model kept as it is:** with e_normalizeFertDist not generated, v_normalizedFertDist is not
tied to v_fertDist. The flows' joint gamma density (e_logDensityNormFertDist, the objective's first term) is then a
function of v_normalizedFertDist alone, maximised at its mode (1, set_fert_priors.gms l. 225-237), and does not pull
the flows toward their priors' modes. The port keeps the rows; the flows' estimate is the other terms'.

Units as CAPRI's: v_fertDist in t, v_netPutQuant, v_ManureNPK, v_manExportOrAppl, the manure trade in 1000 t, the
activity levels in 1000 ha or heads, DATA per ha or head; the soil balance's terms in kg per ha.

Departures from CAPRI: the solver (IPOPT, as the feed calibration; CAPRI's CONOPT3). MAX with a variable inside
(potphoShDev_) is CasADi's fmax, non-smooth at its kink as in CAPRI's DNLP.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from capri_mod.feed.equations.fedtrm_mod_pw import INF, GamsVar, ncpcm

#: IPOPT's options of the estimation. The gradient-based scaling caps each row's and the objective's largest gradient
#: at 1 (IPOPT's default 100): from CAPRI's start without restart files (the priors), Austria's solve then reaches the
#: optimum CAPRI's CONOPT reaches (objective -44403.64; with the default IPOPT stops at -44418.58, a worse local
#: optimum of this non-convex model); Germany's improves from -197410.6 to -197239.8.
IPOPT_OPTIONS = {"ipopt.print_level": 0, "print_time": False, "ipopt.max_iter": 10000, "ipopt.tol": 1e-8,
                 "ipopt.constr_viol_tol": 1e-7, "ipopt.mu_strategy": "adaptive", "ipopt.nlp_scaling_max_gradient": 1.0}

#: the variables declared POSITIVE (supply/def_supply_model_par.gms l. 591-596, %ManureTradeNEW% on); the others free
POSITIVE = ("v_actLevl", "v_lossQuant", "v_fertDist", "v_minShareMinFertCorr", "v_manureExports", "v_manureImports")


@dataclass
class FertDistState:
    """The estimation's sets, parameters and variables for one member state (CAPRI's names). The parameters' keys
    as in capri_mod/fert/equations/ferttrm_cor_tj.py (p_emiLoss's and p_nitrBalance's labels upper-cased);
    p_technFact's as the time series file's. CACT_TO_NGRP {ngrp: crops}; LANDTYPES_TO_PACT ((land, activity), ...)."""
    MS: str
    RUNR: tuple
    NGRP: tuple
    MCACT: tuple
    MAACT: tuple
    A: tuple
    FNUT: tuple
    FOUT: tuple
    FOUT_T_N: tuple
    DISTPOS: tuple
    POTPHO: tuple
    NOPERMCACT: tuple
    PERM_NGRP: frozenset
    LANDTYPES_NO_SLAK: tuple
    LANDTYPES_TO_PACT: tuple
    CACT_TO_NGRP: dict
    DATA: dict
    p_technFact: dict
    p_nitrFact: dict
    p_nitrBalance: dict
    p_priFertDist: dict
    p_priNutAvailFact: dict
    p_priMinRate: dict
    p_priorMTrade: dict
    p_minShareMinFert: dict
    p_expMeanMannShare: dict
    p_expMeanMannShare_RALL: dict
    p_expStdeMannShare: dict
    p_nutRetShare: dict
    p_cropNutNeedMultFactMean: dict
    p_cropNutNeedMultFactSTDE: dict
    p_cropNutNeedAddFactMean: dict
    p_cropNutNeedAddFactSTDE: dict
    p_nutSurSoiKtMean: dict
    p_nutSurSoiKtSTDE: dict
    p_aggFertUseDevSTDE: dict
    p_homogApplAccuracy: float = 0.1
    p_IFAReg: float = 1.0
    p_useNormalizedFertDistInFOC: float = 0.0
    v: dict = field(default_factory=dict)

    def var(self, name: str) -> GamsVar:
        """The variable `name`'s GamsVar (declared on first use: positive or free)."""
        if name not in self.v:
            self.v[name] = GamsVar() if name in POSITIVE else GamsVar(lo0=-INF, up0=INF)
        return self.v[name]

    @property
    def RUNAGG(self) -> tuple:
        """RUNAGG: the member state (ferttrm_cor_tj.gms l. 1360-1408, R_LEVL "MS")."""
        return (self.MS,)


class FertDistModel:
    """m_fertDist on a FertDistState: a CasADi symbol per variable not fixed (HOLDFIXED 1, ferttrm_cor_tj.gms l. 1479:
    a fixed variable is its value), the rows with their sense, the objective."""

    def __init__(self, st: FertDistState):
        import casadi as ca
        self.ca, self.st = ca, st
        self.X, self.x0, self.lbx, self.ubx, self.names = [], [], [], [], []
        self.G, self.lbg, self.ubg, self.gnames, self.const_rows = [], [], [], [], []
        self._sym = {}

    def var(self, name: str, key: tuple):
        k = (name, key)
        if k in self._sym:
            return self._sym[k]
        gv = self.st.var(name)
        lo, up = gv.lo(key), gv.up(key)
        if lo == up:
            self._sym[k] = lo
            return lo
        s = self.ca.SX.sym(f"{name}[{','.join(map(str, key))}]")
        self.X.append(s)
        self.x0.append(min(max(gv.l(key), lo), up))
        self.lbx.append(lo)
        self.ubx.append(up)
        self.names.append(k)
        self._sym[k] = s
        return s

    def row(self, name, lhs, sense: str, rhs=0.0) -> None:
        """A row lhs =E= / =L= / =G= rhs; one without variables is kept aside with its residual."""
        expr = lhs - rhs
        if isinstance(expr, (int, float)) or self.ca.SX(expr).is_constant():
            self.const_rows.append((name, sense, float(expr)))
            return
        self.G.append(expr)
        self.lbg.append(-INF if sense == "L" else 0.0)
        self.ubg.append(INF if sense == "G" else 0.0)
        self.gnames.append(name)


# ----------------------------------------------------------------------------------------------------------------------
# helpers on the data
# ----------------------------------------------------------------------------------------------------------------------
def _tf(st: FertDistState, r, a, item, t) -> float:
    return st.p_technFact.get((r, a, item, t), 0.0)


def _techs(st: FertDistState, r, crops):
    """(crop, technology) with p_technFact(r, crop, "LEVL", A)."""
    return [(c, t) for c in crops for t in st.A if _tf(st, r, c, "LEVL", t)]


def _group_active(st: FertDistState, r, g) -> bool:
    """SUM((CACT_TO_NGRP(MCACT,NGRP),A) $ [p_technFact(RUNR,MCACT,"LEVL",A) and DATA(RUNR,MCACT,"levl","Y")], 1)."""
    return any(st.DATA.get((r, c, "LEVL"), 0.0) for c, _t in _techs(st, r, st.CACT_TO_NGRP.get(g, ())))


def _animals_T(st: FertDistState, r):
    """SUM(MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),1): the animals with the mean technology."""
    return [a for a in st.MAACT if _tf(st, r, a, "LEVL", "T")]


def _fnut(st: FertDistState, fout) -> str:
    return dict(st.FOUT_T_N)[fout]


def _outs(st: FertDistState, f):
    """FOUT_T_N(FOUT, f)."""
    return [o for o, n in st.FOUT_T_N if n == f]


def _emi(m: FertDistModel, r, a, gas, kind):
    """v_emiLoss(r, a, gas, kind), fixed at p_emiLoss without abatement (ferttrm_cor_tj.v_emiLoss_fx)."""
    return m.var("v_emiLoss", (r, a, gas, kind))


def _land(m: FertDistModel, r):
    """sum(landTypesNoSlak, v_actLevl(RUNR,landTypesNoSlak,"T"))."""
    return sum(m.var("v_actLevl", (r, land, "T")) for land in m.st.LANDTYPES_NO_SLAK)


# ----------------------------------------------------------------------------------------------------------------------
# fert/fert_mod.gms's own rows
# ----------------------------------------------------------------------------------------------------------------------
def e_raggFertDist(m: FertDistModel) -> None:
    r"""The member state's flows are its units' sums.

    CAPRI's GAMS (fert/fert_mod.gms l. 180-183):

    e_raggFertDist(RUNAGG,NGRP,FNUT,distPos) $ p_priFertDist(RUNAGG,"priMode",distpos,fnut,ngrp,"y") ..
       v_fertDist(RUNAGG,NGRP,FNUT,distPos)
          =E=
       sum(MAP_RR(RUNAGG,RUNR) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y"), v_fertDist(RUNR,NGRP,FNUT,distPos) );

    RUNR are the member state's units (MAP_RR(RUNAGG, RUNR) for each)."""
    st = m.st
    for ra in st.RUNAGG:
        for g in st.NGRP:
            for f in st.FNUT:
                for d in st.DISTPOS:
                    if not st.p_priFertDist.get((ra, "priMode", d, f, g, "Y")):
                        continue
                    units = sum(m.var("v_fertDist", (r, g, f, d)) for r in st.RUNR
                                if st.p_priFertDist.get((r, "priMode", d, f, g, "Y")))
                    m.row(("e_raggFertDist", ra, g, f, d), m.var("v_fertDist", (ra, g, f, d)), "E", units)


def FERTBAL_(m: FertDistModel) -> None:
    r"""The units' mineral fertiliser purchases add up to the member state's sales.

    CAPRI's GAMS (fert/fert_mod.gms l. 195-198; RAGGisMS is set only in the baseline, l. 1413):

       FERTBAL_(RUNAGG,FNUT) ..
          SUM( MAP_RR(RUNAGG,RUNR), -v_netPutQuant(RUNR,FNUT))
              =E= %data%(RUNAGG,"NETF",FNUT,"Y") * (1. + v_p_aggFertUseDev(RUNagg,FNUT) $ RAGGisMS);
    """
    st = m.st
    for ra in st.RUNAGG:
        for f in st.FNUT:
            m.row(("FERTBAL_", ra, f), sum(-m.var("v_netPutQuant", (r, f)) for r in st.RUNR), "E",
                  st.DATA.get((ra, "NETF", f), 0.0))


def IFAReg_(m: FertDistModel) -> None:
    r"""The regional mineral rate per ha is the prior rate times a correction.

    CAPRI's GAMS (fert/fert_mod.gms l. 269-279):

       IFAReg_(RUNR,NGRP,FNUT) $ (DATA(runr,ngrp,"levl","y") and p_priMinRate(runr,"priMode",ngrp,fnut,"y")) ..
             p_priMinRate(runr,"priMode",NGRP,FNUT,"Y") * v_ifaFertDataCorrFactReg(RUNR,NGRP,FNUT)
                =E=
                v_fertDist(RUNR,NGRP,FNUT,"Mine") / %data%(RUNR,NGRP,"LEVL","Y");
    """
    st = m.st
    for r in st.RUNR:
        for g in st.NGRP:
            area = st.DATA.get((r, g, "LEVL"), 0.0)
            for f in st.FNUT:
                rate = st.p_priMinRate.get((r, "priMode", g, f, "Y"), 0.0)
                if area and rate:
                    m.row(("IFAReg_", r, g, f), rate * m.var("v_ifaFertDataCorrFactReg", (r, g, f)), "E",
                          m.var("v_fertDist", (r, g, f, "MINE")) / area)


def FertMinNgrp_(m: FertDistModel) -> None:
    r"""The member state's mineral fertiliser of a crop group is its crops'.

    CAPRI's GAMS (fert/fert_mod.gms l. 290-297):

       FertMinNgrp_(RUNAGG,NGRP,FNUT) $ (   (SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ [ p_technFact(RUNAGG,MCACT,"LEVL",A)
                                                                                 $ %data%(RUNAGG,MCACT,"levl","Y")], 1) GT 1)
                                        $   p_onlyCountryWoRegions) ..
              v_fertDist(RUNAGG,NGRP,FNUT,"Mine")/1000 =E=
                 SUM( (CACT_TO_NGRP(MCACT,NGRP)) $ %data%(RUNAGG,MCACT,"LEVL","Y"), v_fertDist(RUNAGG,MCACT,FNUT,"Mine"))/1000;

    The count runs over (crop, technology): a group of one crop with two technologies counts 2."""
    st = m.st
    for ra in st.RUNAGG:
        for g in st.NGRP:
            crops = st.CACT_TO_NGRP.get(g, ())
            if sum(1 for c, _t in _techs(st, ra, crops) if st.DATA.get((ra, c, "LEVL"), 0.0)) <= 1:
                continue
            for f in st.FNUT:
                m.row(("FertMinNgrp_", ra, g, f), m.var("v_fertDist", (ra, g, f, "MINE")) / 1000, "E",
                      sum(m.var("v_fertDist", (ra, c, f, "MINE")) for c in crops if st.DATA.get((ra, c, "LEVL"), 0.0))
                      / 1000)


def NUT1_(m: FertDistModel) -> None:
    r"""The need factor is the same for every technology.

    CAPRI's GAMS (fert/fert_mod.gms l. 331-333):

       NUT1_ (RUNR,FNUT,A)  ..
               v_cropNutNeedMultFact(RUNR,FNUT,A) =E=  v_cropNutNeedMultFact(RUNR,FNUT,"T");
    """
    st = m.st
    for r in st.RUNR:
        for f in st.FNUT:
            for t in st.A:
                m.row(("NUT1_", r, f, t), m.var("v_cropNutNeedMultFact", (r, f, t)), "E",
                      m.var("v_cropNutNeedMultFact", (r, f, "T")))


def NITMTOT_(m: FertDistModel) -> None:
    r"""The manure N of a crop group is its manure share times its net retention (at least 10% of the uptake).

    CAPRI's GAMS (fert/fert_mod.gms l. 363-384; p_nitmtotON 1, l. 43):

       NITMTOT_(RUNR,NGRP,"NITF") $ [SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ p_technFact(RUNR,MCACT,"LEVL",A), %data%(RUNR,MCACT,"levl","Y")) $ p_nitmtotON] ..
         SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ p_technFact(RUNR,MCACT,"LEVL",A),
             v_actLevl(RUNR,MCACT,A)
                 *  MAX(%data%(RUNR,MCACT,"NITF","Y") * (p_technFact(RUNR,MCACT,"NITF",A)+1.)*0.1,
                             %data%(RUNR,MCACT,"NITF","Y") * (p_technFact(RUNR,MCACT,"NITF",A)+1.)
                            -%data%(RUNR,MCACT,"MANN","Y") * (p_technFact(RUNR,MCACT,"MANN",A)+1.))
                                  *  (1.-p_emiLoss(RUNR,"NETF","N","GasRunTot"))
                                * v_manureShare(RUNR,NGRP,"T"))
             =E=
               v_fertDist(RUNR,NGRP,"NITF","Excr");
    """
    st = m.st
    D = st.DATA
    for r in st.RUNR:
        loss = st.var("v_emiLoss").l((r, "NETF", "N", "GASRUNTOT"))
        for g in st.NGRP:
            techs = _techs(st, r, st.CACT_TO_NGRP.get(g, ()))
            if not sum(D.get((r, c, "LEVL"), 0.0) for c, _t in techs):
                continue
            share = m.var("v_manureShare", (r, g, "T"))
            lhs = 0.0
            for c, t in techs:
                need = D.get((r, c, "NITF"), 0.0) * (_tf(st, r, c, "NITF", t) + 1.0)
                net = max(need * 0.1, need - D.get((r, c, "MANN"), 0.0) * (_tf(st, r, c, "MANN", t) + 1.0))
                lhs = lhs + m.var("v_actLevl", (r, c, t)) * net * (1.0 - loss) * share
            m.row(("NITMTOT_", r, g, "NITF"), lhs, "E", m.var("v_fertDist", (r, g, "NITF", "EXCR")))


def potphoShDev_(m: FertDistModel) -> None:
    r"""The manure P and K of a crop group: the N manure share plus a deviation, times the net retention.

    CAPRI's GAMS (fert/fert_mod.gms l. 389-410):

       potphoShDev_(RUNR,NGRP,potPho) $ SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ p_technFact(RUNR,MCACT,"LEVL",A), %data%(RUNR,MCACT,"levl","Y")) ..
         SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ p_technFact(RUNR,MCACT,"LEVL",A),
             v_actLevl(RUNR,MCACT,A)
                 *  MAX(%data%(RUNR,MCACT,potPho,"Y") * (p_technFact(RUNR,MCACT,potPho,A)+1.)*.1,
                             %data%(RUNR,MCACT,potPho,"Y") * (p_technFact(RUNR,MCACT,potPho,A)+1.)
                            -sum(fout_t_n(fout,potPho),%data%(RUNR,MCACT,fout,"Y") * (p_technFact(RUNR,MCACT,fout,A)+1.)
                                  * v_nutAvailFactCRes(RUNR,FOUT) )
                       )
                                * (v_manureShare(RUNR,NGRP,"T") +v_potphoShDev(RUNR,NGRP,potPho)))
             =E=
               v_fertDist(RUNR,NGRP,potPho,"Excr");
    """
    st = m.st
    D = st.DATA
    fmax = m.ca.fmax
    for r in st.RUNR:
        for g in st.NGRP:
            techs = _techs(st, r, st.CACT_TO_NGRP.get(g, ()))
            if not sum(D.get((r, c, "LEVL"), 0.0) for c, _t in techs):
                continue
            share = m.var("v_manureShare", (r, g, "T"))
            for p in st.POTPHO:
                lhs = 0.0
                for c, t in techs:
                    need = D.get((r, c, p), 0.0) * (_tf(st, r, c, p, t) + 1.0)
                    resid = sum(D.get((r, c, o), 0.0) * (_tf(st, r, c, o, t) + 1.0) * m.var("v_nutAvailFactCres", (r, o))
                                for o in _outs(st, p))
                    lhs = lhs + m.var("v_actLevl", (r, c, t)) * fmax(need * 0.1, need - resid) * (
                        share + m.var("v_potphoShDev", (r, g, p)))
                m.row(("potphoShDev_", r, g, p), lhs, "E", m.var("v_fertDist", (r, g, p, "EXCR")))


def manure_trade_rows(m: FertDistModel, cs_hard: bool = True) -> None:
    r"""The manure trade's rows (%ManureTradeNEW% on).

    CAPRI's GAMS (fert/fert_mod.gms l. 416-437; csAsHardConstraint on, l. 28):

        e_csMTrade(runr,FOUT) ..
    $ifi     %csAsHardConstraint%==on  v_manureExports(runr,FOUT) * v_manureImports(runr,FOUT) =E= 0;
        e_addUpMTradeUp(runagg,FOUT) $ [not (card(runr) eq 1)] ..
          SUM( MAP_RR(RUNAGG,RUNR), v_manureExports(runr,FOUT) - v_manureImports(runr,FOUT))
              =L= v_manureExports(runagg,FOUT) - v_manureImports(runagg,FOUT);
        e_addUpMTradeLo(runagg,FOUT) $ [not (card(runr) eq 1)] ..
          SUM( MAP_RR(RUNAGG,RUNR), v_manureExports(runr,FOUT) - v_manureImports(runr,FOUT))
              =G= v_manureExports(runagg,FOUT) - v_manureImports(runagg,FOUT);
        e_fixMTrade(rall,FOUT) $ [(p_priorMTrade(rall,"priFamily",FOUT,"y") eq spikeDens)
                                  and (runr(rall) or runagg(rall))]..
            v_manureExports(rall,FOUT) - v_manureImports(rall,FOUT)
                =E= p_priorMTrade(rall,"priMode",FOUT,"y");

    cs_hard False leaves e_csMTrade out: an equivalent form where every other row and the objective read the net
    exports only or penalise exports and imports alike (the caller then splits the net into exports or imports)."""
    st = m.st
    net = lambda r, o: m.var("v_manureExports", (r, o)) - m.var("v_manureImports", (r, o))  # noqa: E731
    for o in st.FOUT:
        if cs_hard:
            for r in st.RUNR:
                m.row(("e_csMTrade", r, o), m.var("v_manureExports", (r, o)) * m.var("v_manureImports", (r, o)), "E")
        if len(st.RUNR) != 1:
            for ra in st.RUNAGG:
                units = sum(net(r, o) for r in st.RUNR)
                m.row(("e_addUpMTradeUp", ra, o), units, "L", net(ra, o))
                m.row(("e_addUpMTradeLo", ra, o), units, "G", net(ra, o))
        for r in tuple(st.RUNR) + tuple(x for x in st.RUNAGG if x not in st.RUNR):
            if st.p_priorMTrade.get((r, "priFamily", o, "y")) == "spikeDens":
                m.row(("e_fixMTrade", r, o), net(r, o), "E", st.p_priorMTrade.get((r, "priMode", o, "y"), 0.0))


def e_logDensityNormFertDist(m: FertDistModel) -> None:
    r"""The log gamma density of each normalised flow.

    CAPRI's GAMS (fert/fert_mod.gms l. 445-449):

        e_logDensityNormFertDist(runr,ngrp,fnut,distpos) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y") ..
            v_logDensityNormFertDist(runr,ngrp,fnut,distpos)
            =E=
            (p_priFertDist(runr,"normAlpha",distpos,fnut,ngrp,"y")-1) * log(v_normalizedFertDist(runr,ngrp,fnut,distpos))
            - p_priFertDist(runr,"normBeta",distpos,fnut,ngrp,"y")*v_normalizedFertDist(runr,ngrp,fnut,distpos);
    """
    st = m.st
    for r in st.RUNR:
        for g in st.NGRP:
            for f in st.FNUT:
                for d in st.DISTPOS:
                    P = lambda s: st.p_priFertDist.get((r, s, d, f, g, "Y"), 0.0)  # noqa: E731
                    if not P("priMode"):
                        continue
                    n = m.var("v_normalizedFertDist", (r, g, f, d))
                    m.row(("e_logDensityNormFertDist", r, g, f, d), m.var("v_logDensityNormFertDist", (r, g, f, d)),
                          "E", (P("normAlpha") - 1.0) * m.ca.log(n) - P("normBeta") * n)


def e_normalizeFertDist(m: FertDistModel) -> None:
    r"""The normalised flow: the flow over its prior mode.

    CAPRI's GAMS (supply/supply_model.gms l. 1527-1530):

        e_normalizeFertDist(runr,ngrp,fnut,distpos) $ [p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"Y") and p_useNormalizedFertDistInFoc] ..
            v_normalizedFertDist(runr,ngrp,fnut,distpos)
                =E=
            v_fertDist(runr,ngrp,fnut,distpos) / p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"Y");

    Generated only with p_useNormalizedFertDistInFOC (0 in CAPRI's declaration, fert/declare_fertdist_symbols.gms
    l. 303)."""
    st = m.st
    if not st.p_useNormalizedFertDistInFOC:
        return
    for r in st.RUNR:
        for g in st.NGRP:
            for f in st.FNUT:
                for d in st.DISTPOS:
                    mode = st.p_priFertDist.get((r, "priMode", d, f, g, "Y"), 0.0)
                    if mode:
                        m.row(("e_normalizeFertDist", r, g, f, d), m.var("v_normalizedFertDist", (r, g, f, d)), "E",
                              m.var("v_fertDist", (r, g, f, d)) / mode)


# ----------------------------------------------------------------------------------------------------------------------
# supply/supply_model.gms's rows in m_fertDist (the branches of %ghgAbatement%, %PEST_DISAGG% and %ManureTrade% off)
# ----------------------------------------------------------------------------------------------------------------------
def fertDistExcr_(m: FertDistModel) -> None:
    r"""The manure distributed to the crop groups is the manure at the farm.

    CAPRI's GAMS (supply/supply_model.gms l. 870-876):

       fertDistExcr_(RUNR,FNUT)  ..
           SUM(NGRP $ SUM((CACT_TO_NGRP(MCACT,NGRP),A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,MCACT,"levl","Y")), 1),
               v_fertDist(RUNR,NGRP,FNUT,"Excr"))
             =E=
             v_ManureNPK(RUNR,FNUT) $ SUM( (MAACT) $ p_technFact(RUNR,MAACT,"LEVL","T"),1) * 1000;
    """
    st = m.st
    for r in st.RUNR:
        has_animals = bool(_animals_T(st, r))
        for f in st.FNUT:
            lhs = sum(m.var("v_fertDist", (r, g, f, "EXCR")) for g in st.NGRP if _group_active(st, r, g))
            m.row(("fertDistExcr_", r, f), lhs, "E", (m.var("v_ManureNPK", (r, f)) if has_animals else 0.0) * 1000)


def ManureNPK_(m: FertDistModel) -> None:
    r"""The manure at the farm plus the net exports is the manure output net of losses.

    CAPRI's GAMS (supply/supply_model.gms l. 927-946, %ManureTradeNEW% on):

    ManureNPK_(RUNR,FNUT) $ SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),1) ..
             v_ManureNPK(RUNR,FNUT)
            + SUM( FOUT_T_N(FOUT,FNUT), v_manureExports(runr,fout) - v_manureImports(runr,fout))
               =E= SUM( FOUT_T_N(FOUT,FNUT),v_manExportOrAppl(RUNR,FOUT));
    """
    st = m.st
    for r in st.RUNR:
        if not _animals_T(st, r):
            continue
        for f in st.FNUT:
            outs = _outs(st, f)
            m.row(("ManureNPK_", r, f),
                  m.var("v_ManureNPK", (r, f)) + sum(m.var("v_manureExports", (r, o)) - m.var("v_manureImports", (r, o))
                                                     for o in outs),
                  "E", sum(m.var("v_manExportOrAppl", (r, o)) for o in outs))


def manExportOrAppl_(m: FertDistModel) -> None:
    r"""The manure output net of the N losses at the tail.

    CAPRI's GAMS (supply/supply_model.gms l. 954-968, %ghgAbatement% off):

           manExportOrAppl_(RUNR,FOUT) $ SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),1) ..
                   v_manExportOrAppl(RUNR,FOUT)
               =E=
                   SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),
                         v_actLevl(RUNR,MAACT,"T") * %data%(RUNR,MAACT,FOUT,"Y") * (p_technFact(RUNR,MAACT,FOUT,"T")+1.)
                       * (1-v_emiLoss(RUNR,MAACT,"N","GasRunTot") $ SAMEAS(FOUT,"MANN"))
                       * 0.001)  ;
    """
    st = m.st
    for r in st.RUNR:
        animals = _animals_T(st, r)
        if not animals:
            continue
        for o in st.FOUT:
            rhs = sum(m.var("v_actLevl", (r, a, "T")) * st.DATA.get((r, a, o), 0.0) * (_tf(st, r, a, o, "T") + 1.0)
                      * (1.0 - (_emi(m, r, a, "N", "GASRUNTOT") if o == "MANN" else 0.0)) * 0.001 for a in animals)
            m.row(("manExportOrAppl_", r, o), m.var("v_manExportOrAppl", (r, o)), "E", rhs)


def fertDistCres_(m: FertDistModel) -> None:
    r"""The crop residues of the non-permanent crops distributed to their groups.

    CAPRI's GAMS (supply/supply_model.gms l. 1041-1069, %ghgAbatement% and %PEST_DISAGG% off):

       fertDistCres_(RUNR,FNUT)  ..
           SUM(NGRP $ Sum( (CACT_TO_NGRP(noPermCact,NGRP),a) $ [p_technFact(RUNR,noPermCact,"LEVL",A) and %data%(RUNR,noPermCact,"levl","Y")], 1),
                v_fertDist(RUNR,NGRP,FNUT,"Cres"))
             =E=
              SUM( (noPermCact,A) $  [p_technFact(RUNR,noPermCact,"LEVL",A) and %data%(RUNR,noPermCact,"levl","Y")],
                 SUM( FOUT_T_N(FOUT,FNUT),
                    v_actLevl(RUNR,noPermCact,A)
                      * (%data%(RUNR,noPermCact,FOUT,"Y")
                       )
                         * (p_technFact(RUNR,noPermCact,FOUT,A)+1.)))
    ;
    """
    st = m.st
    D = st.DATA
    nonperm = set(st.NOPERMCACT)
    for r in st.RUNR:
        techs = [(c, t) for c, t in _techs(st, r, st.NOPERMCACT) if D.get((r, c, "LEVL"), 0.0)]
        groups = [g for g in st.NGRP if any(c in nonperm and D.get((r, c, "LEVL"), 0.0)
                                            for c, _t in _techs(st, r, st.CACT_TO_NGRP.get(g, ())))]
        for f in st.FNUT:
            rhs = sum(m.var("v_actLevl", (r, c, t)) * D.get((r, c, o), 0.0) * (_tf(st, r, c, o, t) + 1.0)
                      for c, t in techs for o in _outs(st, f))
            m.row(("fertDistCres_", r, f), sum(m.var("v_fertDist", (r, g, f, "CRES")) for g in groups), "E", rhs)


def fertDistMine_(m: FertDistModel) -> None:
    r"""The mineral fertiliser distributed to the crop groups is the purchase.

    CAPRI's GAMS (supply/supply_model.gms l. 1085-1089):

       fertDistMine_(RUNR,FNUT) $ SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ [p_technFact(RUNR,MCACT,"LEVL",A) and %data%(RUNR,MCACT,"levl","Y")], 1) ..
           SUM(NGRP
                $ SUM((CACT_TO_NGRP(MCACT,NGRP),A) $ [p_technFact(RUNR,MCACT,"LEVL",A) and %data%(RUNR,MCACT,"levl","Y")], 1),
                    v_fertDist(RUNR,NGRP,FNUT,"Mine"))
                =E= -v_netPutQuant(RUNR,FNUT)*1000;
    """
    st = m.st
    for r in st.RUNR:
        groups = [g for g in st.NGRP if _group_active(st, r, g)]
        if not groups:
            continue
        for f in st.FNUT:
            m.row(("fertDistMine_", r, f), sum(m.var("v_fertDist", (r, g, f, "MINE")) for g in groups), "E",
                  -m.var("v_netPutQuant", (r, f)) * 1000)


def _managed_need(m: FertDistModel, r, f, c, t):
    """NUTNED_'s left-hand side of one crop and technology (l. 1096-1137)."""
    st = m.st
    D = st.DATA
    need = D.get((r, c, f), 0.0)
    biofix = st.p_nitrFact.get((r, c, "BIOFIX"), 0.0) if f == "NITF" else 0.0
    defr = st.p_nitrFact.get((r, "ALL", "DEFR"), 0.0) if f == "NITF" else 1.0
    shift = 1.0 + _tf(st, r, c, "Yield", t) + (0.2 if c == "GRAI" else 0.0) - (0.2 if c == "GRAE" else 0.0)
    yld = (shift ** 0.5) if need else 0.0
    return m.var("v_actLevl", (r, c, t)) * (need * (1.0 - biofix) * m.var("v_cropNutNeedMultFact", (r, f, t))
                                             + m.var("v_cropNutNeedAddFact", (r, f))) * defr * yld * (
        _tf(st, r, c, f, t) + 1.0)


def NUTNED_(m: FertDistModel) -> None:
    r"""The nutrient need of a crop group is covered by mineral fertiliser, manure and crop residues.

    CAPRI's GAMS (supply/supply_model.gms l. 1095-1213; %ghgAbatement% and %PEST_DISAGG% off, %endoManAvFact% on with
    p_endoManAv's slope 0, ferttrm_cor_tj.gms l. 1023-1028):

       NUTNED_(RUNR,NGRP,FNUT) $ SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ [p_technFact(RUNR,MCACT,"LEVL",A) and %data%(RUNR,MCACT,"levl","Y")], 1) ..
         SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A)
            * (%data%(RUNR,MCACT,FNUT,"Y")
               * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")
               )
                * v_cropNutNeedMultFact(RUNR,FNUT,A)
                + v_cropNutNeedAddFact(RUNR,FNUT))
               * (p_nitrFact(RUNR,"ALL","DEFR") $ SAMEAS(FNUT,"NITF") + 1 $ (NOT SAMEAS(FNUT,"NITF")))
                                 * SQRT(
                                        [1.+p_technFact(RUNR,MCACT,"Yield",A)
                                            + 0.2 $ SAMEAS(MCACT,"GRAI") - 0.2 $ SAMEAS(MCACT,"GRAE")
                                        ] $ %data%(RUNR,MCACT,FNUT,"Y")
                                       )
                                *(p_technFact(RUNR,MCACT,FNUT,A)+1.)
           ) =E=
          + v_fertDist(RUNR,NGRP,FNUT,"Mine") * (1.-v_emiLoss(RUNR,"NETF","N","GasRunTot") $ SAMEAS(FNUT,"NITF") )
          + v_fertDist(RUNR,NGRP,FNUT,"Excr")
          * (  SUM( FOUT_T_N(FOUT,FNUT),v_nutAvailFactExcr(RUNR,FOUT))
            +  ( v_ManureNPK(RUNR,FNUT) / sum(landTypesNoSlak, v_actLevl(RUNR,landTypesNoSlak,"T") * 0.001)
               - p_endoManAv(RUNR,"manPerHa",FNUT)) * p_endoManAv(RUNR,"slopeManAv",FNUT)
            )
          + (v_fertDist(RUNR,NGRP,FNUT,"Cres")
                * SUM( FOUT_T_N(FOUT,FNUT),v_nutAvailFactCRes(RUNR,FOUT))
                   * (1.-v_emiLoss(RUNR,"NETF","N2O","GasTot") $ SAMEAS(FNUT,"NITF") )) $ (NOT PERM_NGRP(NGRP))
          + SUM( (CACT_TO_NGRP(MCACT,NGRP),FOUT_T_N(FOUT,FNUT),A)
                   $ (p_technFact(RUNR,MCACT,"LEVL",A) and PERM_NGRP(NGRP)),
                        v_actLevl(RUNR,MCACT,A)
                         *( %data%(RUNR,MCACT,FOUT,"Y")
                          )
                         * (p_technFact(RUNR,MCACT,FOUT,A)+1.)
                         * (1.-v_emiLoss(RUNR,"NETF","N2O","GasTot") $ SAMEAS(FNUT,"NITF") )
                         * v_nutAvailFactCRes(RUNR,FOUT));

    The endogenous availability term is 0 (its slope 0) and is left out."""
    st = m.st
    D = st.DATA
    for r in st.RUNR:
        n_loss = _emi(m, r, "NETF", "N", "GASRUNTOT")
        n2o = _emi(m, r, "NETF", "N2O", "GASTOT")
        for g in st.NGRP:
            if not _group_active(st, r, g):
                continue
            techs = _techs(st, r, st.CACT_TO_NGRP.get(g, ()))
            for f in st.FNUT:
                outs = _outs(st, f)
                lhs = sum(_managed_need(m, r, f, c, t) for c, t in techs)
                rhs = m.var("v_fertDist", (r, g, f, "MINE")) * (1.0 - (n_loss if f == "NITF" else 0.0))
                rhs = rhs + m.var("v_fertDist", (r, g, f, "EXCR")) * sum(m.var("v_nutAvailFactExcr", (r, o)) for o in outs)
                cres_avail = sum(m.var("v_nutAvailFactCres", (r, o)) for o in outs)
                if g not in st.PERM_NGRP:
                    rhs = rhs + m.var("v_fertDist", (r, g, f, "CRES")) * cres_avail * (1.0 - (n2o if f == "NITF" else 0.0))
                else:
                    rhs = rhs + sum(m.var("v_actLevl", (r, c, t)) * D.get((r, c, o), 0.0) * (_tf(st, r, c, o, t) + 1.0)
                                    * (1.0 - (n2o if f == "NITF" else 0.0)) * m.var("v_nutAvailFactCres", (r, o))
                                    for c, t in techs for o in outs)
                m.row(("NUTNED_", r, g, f), lhs, "E", rhs)


def NUTMIN_(m: FertDistModel) -> None:
    r"""The minimum share of the N need that mineral fertiliser covers.

    CAPRI's GAMS (supply/supply_model.gms l. 1216-1238; %ghgAbatement% and %PEST_DISAGG% off):

       NUTMIN_(RUNR,NGRP,FNUT) $ ( SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ [ p_technFact(RUNR,MCACT,"LEVL",A)
                                                                       $ %data%(RUNR,MCACT,"levl","Y")], 1) $ SAMEAS(FNUT,"NITF")) ..
         SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A)
              * %data%(RUNR,MCACT,FNUT,"Y")
              * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")
              )
                 *(p_technFact(RUNR,MCACT,FNUT,A)+1.)
            *SUM( R_RAGG(RUNR,MSACT), p_minShareMinFert(MSACT,MCACT,A,FNUT) * (1.-v_minShareMinFertCorr(RUNR,NGRP,FNUT))))  =L=
             v_fertDist(RUNR,NGRP,FNUT,"Mine");
    """
    st = m.st
    D = st.DATA
    f = "NITF"
    if f not in st.FNUT:
        return
    for r in st.RUNR:
        for g in st.NGRP:
            if not _group_active(st, r, g):
                continue
            corr = m.var("v_minShareMinFertCorr", (r, g, f))
            lhs = sum(m.var("v_actLevl", (r, c, t)) * D.get((r, c, f), 0.0)
                      * (1.0 - st.p_nitrFact.get((r, c, "BIOFIX"), 0.0)) * (_tf(st, r, c, f, t) + 1.0)
                      * st.p_minShareMinFert.get((st.MS, c, t, f), 0.0) * (1.0 - corr)
                      for c, t in _techs(st, r, st.CACT_TO_NGRP.get(g, ())))
            m.row(("NUTMIN_", r, g, f), lhs, "L", m.var("v_fertDist", (r, g, f, "MINE")))


def soil_balance_rows(m: FertDistModel) -> None:
    r"""The soil nutrient balance per ha and its total (the surplus the objective penalises).

    CAPRI's GAMS (supply/supply_model.gms l. 1277-1490, %ghgAbatement% and %PEST_DISAGG% off, %ManureTradeNEW% on):

       e_SURSOIkt(RUNR,FNUT) ..
         v_nutSurSoiKt(RUNR,FNUT) =e= v_nutSurSoi(RUNR,FNUT) * sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T")) *.001;
       e_MINFERT(runr,fnut)  ..
             v_minfert(runr,fnut) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= - v_netPutQuant(runr,fnut);
       e_MTRADEHa(runr,fnut)  ..
           v_manureNetExportHa(runr,fnut) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
            + SUM( FOUT_T_N(FOUT,FNUT), v_manureExports(runr,fout) - v_manureImports(runr,fout));
       e_EXCRET(Runr,FNUT)  ..
             (v_excret(runr,FNUT) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 )
             =e=
         v_ManureNPK(RUNR,FNUT)
        + (v_manureNetExportHa(runr,fnut) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001)
        + (v_gasrunani(runr,fnut) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001);
       e_GASRUNANI(runr,FNUT)  ..
        v_gasrunani(runr,fnut) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
      + SUM( FOUT_T_N(FOUT,FNUT),
        SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),
              v_actLevl(RUNR,MAACT,"T") * %data%(RUNR,MAACT,FOUT,"Y")
                        *(p_technFact(RUNR,MAACT,FOUT,"T")+1.)
                        *(v_emiLoss(RUNR,MAACT,"N","GasRunTot") $ SAMEAS(FOUT,"MANN"))
                * 0.001));
       e_GASRUNMIN(runr,FNUT)  ..
         v_gasrunmin(runr,fnut) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
      - v_netPutQuant(RUNR,FNUT) * (0+v_emiLoss(RUNR,"NETF","N","GasRunTot") $ SAMEAS(FNUT,"NITF"));
       e_GASRES(runr,FNUT)  ..
          v_gasres(runr,fnut) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
        + SUM( FOUT_T_N(FOUT,FNUT),
           SUM( (MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A)
                      *  (%data%(RUNR,MCACT,FOUT,"Y")
                      )
                           *(p_technFact(RUNR,MCACT,FOUT,A)+1.))
                           *(0 + (v_emiLoss(RUNR,"NETF","N2O","GasTot") $ SAMEAS(FNUT,"NITF")))
                   ) * 0.001;
       e_ATMOSD(runr,FNUT)  ..
             v_atmosd(runr,FNUT) * sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
        + SUM( FOUT_T_N(FOUT,FNUT),
           SUM( (MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A),
                       v_actLevl(RUNR,MCACT,A)
                       * p_nitrBalance(RUNR,"AtmDep")))
             * 0.001;
       e_CRESID(runr,FNUT)  ..
             (v_Cresid(runr,FNUT) + v_atmosd(runr,fnut))
             * sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001
             =e= 0
             + SUM( (FOUT_T_N(FOUT,FNUT),MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A),v_actLevl(RUNR,MCACT,A)
                      *  (%data%(RUNR,MCACT,FOUT,"Y")
                         )
                      * (p_technFact(RUNR,MCACT,FOUT,A)+1.)
             )* 0.001
             ;
       e_EXPPRD(runr,FNUT)  ..
             v_expprd(runr,fnut) * sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
           + SUM( (MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A)
                      * %data%(RUNR,MCACT,FNUT,"Y") * (p_technFact(RUNR,MCACT,FNUT,A)+1.)
                ) * 0.001
           ;
       e_BIOFIX(runr,fnut)  ..
             v_biofix(runr,fnut) * sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
           + (p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","BioFix") * v_actLevl(RUNR,"catc","T")) $ SAMEAS(FNUT,"NITF")
           + SUM( (MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A)
                      * %data%(RUNR,MCACT,FNUT,"Y")
                      * (p_technFact(RUNR,MCACT,FNUT,A)+1.)
                     * (p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")
                       )
                ) * 0.001
     ;
       e_SURTOTHa(runr,fnut)  ..
           v_nutSurTot(RUNR,FNUT) =E= 0
                + v_minfert(runr,fnut) + v_excret(runr,fnut) - v_manureNetExportHa(runr,fnut) + v_biofix(runr,fnut)
                + v_atmosd(runr,fnut) + v_Cresid(runr,fnut) - v_expprd(runr,fnut);
       e_SURSOIHa(runr,fnut)  ..
           v_nutSurSoi(RUNR,FNUT) =E= 0
           + v_nutSurTot(RUNR,FNUT) - v_gasrunani(runr,fnut) - v_gasrunmin(runr,fnut) - v_gasres(runr,fnut);

    The catch crops' fixation term is left out: CATC has no level at the base year (no record in v_actLevl)."""
    st = m.st
    D = st.DATA
    V = lambda name, r, f: m.var(name, (r, f))  # noqa: E731
    for r in st.RUNR:
        L = _land(m, r) * 0.001
        animals = _animals_T(st, r)
        crops = _techs(st, r, st.MCACT)
        atm = st.p_nitrBalance.get((r, "ATMDEP"), 0.0)
        for f in st.FNUT:
            outs = _outs(st, f)
            m.row(("e_SURSOIkt", r, f), V("v_nutSurSoiKt", r, f), "E", V("v_nutSurSoi", r, f) * _land(m, r) * .001)
            m.row(("e_MINFERT", r, f), V("v_minfert", r, f) * L, "E", -V("v_netPutQuant", r, f))
            m.row(("e_MTRADEHa", r, f), V("v_manureNetExportHa", r, f) * L, "E",
                  sum(m.var("v_manureExports", (r, o)) - m.var("v_manureImports", (r, o)) for o in outs))
            m.row(("e_EXCRET", r, f), V("v_excret", r, f) * L, "E",
                  V("v_ManureNPK", r, f) + V("v_manureNetExportHa", r, f) * L + V("v_gasrunani", r, f) * L)
            m.row(("e_GASRUNANI", r, f), V("v_gasrunani", r, f) * L, "E",
                  sum(m.var("v_actLevl", (r, a, "T")) * D.get((r, a, o), 0.0) * (_tf(st, r, a, o, "T") + 1.0)
                      * (_emi(m, r, a, "N", "GASRUNTOT") if o == "MANN" else 0.0) * 0.001 for o in outs for a in animals))
            m.row(("e_GASRUNMIN", r, f), V("v_gasrunmin", r, f) * L, "E",
                  -V("v_netPutQuant", r, f) * (_emi(m, r, "NETF", "N", "GASRUNTOT") if f == "NITF" else 0.0))
            resid = sum(m.var("v_actLevl", (r, c, t)) * D.get((r, c, o), 0.0) * (_tf(st, r, c, o, t) + 1.0)
                        for o in outs for c, t in crops)
            m.row(("e_GASRES", r, f), V("v_gasres", r, f) * L, "E",
                  resid * (_emi(m, r, "NETF", "N2O", "GASTOT") if f == "NITF" else 0.0) * 0.001)
            m.row(("e_ATMOSD", r, f), V("v_atmosd", r, f) * L, "E",
                  sum(m.var("v_actLevl", (r, c, t)) * atm for _o in outs for c, t in crops) * 0.001)
            m.row(("e_CRESID", r, f), (V("v_Cresid", r, f) + V("v_atmosd", r, f)) * L, "E", resid * 0.001)
            m.row(("e_EXPPRD", r, f), V("v_expprd", r, f) * L, "E",
                  sum(m.var("v_actLevl", (r, c, t)) * D.get((r, c, f), 0.0) * (_tf(st, r, c, f, t) + 1.0)
                      for c, t in crops) * 0.001)
            m.row(("e_BIOFIX", r, f), V("v_biofix", r, f) * L, "E",
                  sum(m.var("v_actLevl", (r, c, t)) * D.get((r, c, f), 0.0) * (_tf(st, r, c, f, t) + 1.0)
                      * (st.p_nitrFact.get((r, c, "BIOFIX"), 0.0) if f == "NITF" else 0.0) for c, t in crops) * 0.001)
            m.row(("e_SURTOTHa", r, f), V("v_nutSurTot", r, f), "E",
                  V("v_minfert", r, f) + V("v_excret", r, f) - V("v_manureNetExportHa", r, f) + V("v_biofix", r, f)
                  + V("v_atmosd", r, f) + V("v_Cresid", r, f) - V("v_expprd", r, f))
            m.row(("e_SURSOIHa", r, f), V("v_nutSurSoi", r, f), "E",
                  V("v_nutSurTot", r, f) - V("v_gasrunani", r, f) - V("v_gasrunmin", r, f) - V("v_gasres", r, f))


def LandBalNoSlak_(m: FertDistModel) -> None:
    r"""The land types without a slack are their activities' levels.

    CAPRI's GAMS (supply/supply_model.gms l. 2381-2384):

        LandBalNoSlak_(RUNR,landTypesNoSlak)  ..
            SUM( (landTypes_to_pact(landTypesNoSlak,MPACT),A)  $ p_technFact(RUNR,MPACT,"LEVL",A),
                           v_actLevl(RUNR,MPACT,A)) =E= v_actLevl(RUNR,landTypesNoSlak,"T")     ;
    """
    st = m.st
    for r in st.RUNR:
        for land in st.LANDTYPES_NO_SLAK:
            acts = [a for lt, a in st.LANDTYPES_TO_PACT if lt == land]
            m.row(("LandBalNoSlak_", r, land), sum(m.var("v_actLevl", (r, a, t)) for a, t in _techs(st, r, acts)),
                  "E", m.var("v_actLevl", (r, land, "T")))


# ----------------------------------------------------------------------------------------------------------------------
# the objective
# ----------------------------------------------------------------------------------------------------------------------
def hdpFert_(m: FertDistModel):
    r"""v_hpdFert, the objective (maximised).

    CAPRI's GAMS (fert/fert_mod.gms l. 484-775; p_scaleWithNumberOfTerms 0, so each "/ MAX(1, 0 x count)" is 1;
    p_scaleMultFac 0; no farm types; %ManureTrade% off; csAsHardConstraint on):

        hdpFert_.. v_hpdFert
         =E=
        sum((runr,ngrp,fnut,distpos) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y"),
            v_logDensityNormFertDist(runr,ngrp,fnut,distpos))
        - SUM( (RUNR,FOUT) $ p_priNutAvailFact(RUNR,"priMode","excr",FOUT,"Y"),
          p_priNutAvailFact(RUNR,"weight","excr",FOUT,"Y")*
                 SQR( (v_nutAvailFactExcr(RUNR,FOUT) - p_priNutAvailFact(RUNR,"priMode","excr",FOUT,"Y"))
                       /p_priNutAvailFact(RUNR,"sDev","excr",FOUT,"Y")))
        - SUM( (RUNR,FOUT) $ p_priNutAvailFact(RUNR,"priMode","cres",FOUT,"Y"),
                p_priNutAvailFact(RUNR,"weight","cres",FOUT,"Y")*
                 SQR( (v_nutAvailFactCres(RUNR,FOUT) - p_priNutAvailFact(RUNR,"priMode","cres",FOUT,"Y"))
                       /p_priNutAvailFact(RUNR,"sDev","cres",FOUT,"Y")))
        - SUM( (RUNR,FOUT) $ [p_priNutAvailFact(RUNR,"priMode","excr",FOUT,"Y") * p_priNutAvailFact(RUNR,"priMode","cres",FOUT,"Y")],
                (p_priNutAvailFact(RUNR,"weight","excr",FOUT,"Y") + p_priNutAvailFact(RUNR,"weight","cres",FOUT,"Y"))/2*
                SQR(v_nutAvailFactExcr(RUNR,FOUT) - v_nutAvailFactCres(RUNR,FOUT)*p_priNutAvailFact(RUNR,"priMode","excr",FOUT,"Y")/p_priNutAvailFact(RUNR,"priMode","cres",FOUT,"Y"))
                       /(p_priNutAvailFact(RUNR,"sDev","excr",FOUT,"Y")*p_priNutAvailFact(RUNR,"sDev","cres",FOUT,"Y")))
                   - SUM( (RUNR,FNUT) $ ( P_cropNutNeedMultFactSTDE(RUNR,FNUT) $ p_nutRetShare(RUNR,"UAAR",FNUT)),
                               p_nutRetShare(RUNR,"UAAR",FNUT)
                           *( SQR( (v_cropNutNeedMultFact(RUNR,FNUT,"T") - p_cropNutNeedMultFactMean(RUNR,FNUT))
                                   /p_cropNutNeedMultFactSTDE(RUNR,FNUT))
                            )
                        ) $ (not p_scaleMultFac)
                   - SUM( (RUNR,FNUT) $ (p_cropNutNeedAddFactSTDE(RUNR,FNUT) $ p_nutRetShare(RUNR,"UAAR",FNUT)),
                               p_nutRetShare(RUNR,"UAAR",FNUT)
                           * ( SQR( (v_cropNutNeedAddFact(RUNR,FNUT) - p_cropNutNeedAddFactMEAN(RUNR,FNUT))
                                   /p_cropNutNeedAddFactSTDE(RUNR,FNUT))
                              +SQR(-ncpcm(-(v_cropNutNeedAddFact(RUNR,FNUT) - 10), 0, 1.E-3*p_cropNutNeedAddFactStde(RUNR,FNUT))
                                   /p_cropNutNeedAddFactSTDE(RUNR,FNUT)*100)
                            )
                      )
                   - SUM( (RUNR,NGRP) $ (p_nutRetShare(RUNR,NGRP,"NITF") $ p_expStdeMannShare(NGRP)),
                           p_nutRetShare(RUNR,NGRP,"NITF")
                         * SQR( (v_manureShare(RUNR,NGRP,"T") - p_expMeanMannShare(RUNR,NGRP))/p_expStdeMannShare(NGRP)))
                   - SUM( (RUNR,NGRP,potPho) $ (p_nutRetShare(RUNR,NGRP,potPho) $ p_expStdeMannShare(NGRP)),
                           p_nutRetShare(RUNR,NGRP,potPho)
                         * SQR( v_potphoShDev(RUNR,NGRP,potPho)/(p_expStdeMannShare(NGRP))))
                   - SUM( (RUNMS,IFAPOS,FNUT) $ ( p_nutIFAposShare(RUNMS,IFAPOS,FNUT) $ p_IFAFertDat(RUNMS,IFAPOS,"CUR",FNUT)
                                                 $ p_onlyCountryWoRegions ), ... SQR( (v_ifaFertDataCorrFact(RUNMS,IFAPOS,FNUT)-1) ... ))
                   - sum((runr,ngrp,fnut) $ ( p_priMinRate(runr,"priMode",ngrp,fnut,"y") and p_ifaReg and DATA(runr,ngrp,"levl","y")),
                         p_priMinRate(runr,"weight",ngrp,fnut,"y")
                         * SQR((v_ifaFertDataCorrFactReg(runr,ngrp,FNUT)-1) * p_priMinRate(runr,"accuracy",ngrp,fnut,"y")))
                   - [SUM((RUNagg,FNUT) $ v_p_aggFertUseDev.range(RUNagg,FNUT), SQR( v_p_aggFertUseDev(RUNagg,FNUT)/p_aggFertUseDevSTDE(Runagg,FNUT)))
                     ] $ p_onlyCountryWoRegions
                   - SUM( (RUNR,RUNMS,NGRP,FNUT) $ (   p_nutRetShare(RUNR,NGRP,FNUT)),
                           p_nutRetShare(RUNR,NGRP,FNUT)
                          * SQR(
                                  ( (     (v_fertDist(RUNR,NGRP,FNUT,"MINE")+1.E-6)
                                       / SUM( CACT_TO_NGRP(MCACT,NGRP),%data%(RUNR,  MCACT,FNUT,"Y")*%data%(RUNR, MCACT,"LEVL","Y")))
                                  / (     (v_fertDist(RUNMS,NGRP,FNUT,"MINE")+1.E-6)
                                       / SUM( CACT_TO_NGRP(MCACT,NGRP),%data%(RUNMS,MCACT,FNUT,"Y")*%data%(RUNMS,MCACT,"LEVL","Y")))
                                  - 1 )
                                 *(p_homogApplAccuracy + 0.40 $ (CACT_TO_NGRP("GRAE",NGRP) or CACT_TO_NGRP("GRAI",NGRP) or CACT_TO_NGRP("OFAR",NGRP)))
                                  )
                                  * SQR(1./MAX(0.5,p_expMeanMannShare("RALL",NGRP))))
                     - SUM( (RUNR,FNUT) $ (p_nutRetShare(RUNR,"UAAR",FNUT) $ p_nutSurSoiKtSTDE(RUNR,FNUT)),
                                   p_nutRetShare(RUNR,"UAAR",FNUT)
                                *  (   SQR( (v_nutSurSoiKt(RUNR,FNUT) - p_nutSurSoiKtMean(RUNR,FNUT))
                                            /p_nutSurSoiKtSTDE(RUNR,FNUT))
                                      +SQR( ncpcm(v_nutSurSoiKt(RUNR,FNUT), 0, 1.E-3*p_nutSurSoiKtStde(RUNR,FNUT))
                                           /p_nutSurSoiKtSTDE(RUNR,FNUT)*100) ) )
                   - SUM( (RUNR,NGRP,FNUT) $ p_nutRetShare(RUNR,NGRP,FNUT),
                                 p_nutRetShare(RUNR,NGRP,FNUT)
                                 * SQR( v_minShareMinFertCorr(RUNR,NGRP,FNUT)*10))
                   - SUM( (RUNR,FOUT) $ [p_priorMTrade(runr,"priFamily",FOUT,"y") eq normDens],
                             1/(2*p_priorMTrade(runr,"var",FOUT,"y"))
                             * SQR(v_manureExports(RUNR,FOUT) - v_manureImports(RUNR,FOUT)
                                    - p_priorMTrade(runr,"priMode",FOUT,"y"))
                     )
                    + sum((runr,FOUT) $ [p_priorMTrade(runr,"priFamily",FOUT,"y") eq gammaDens],
                        - p_priorMTrade(runr,"beta",FOUT,"y")* v_manureExports(RUNR,FOUT)
                        - p_priorMTrade(runr,"beta",FOUT,"y")* v_manureImports(RUNR,FOUT)
                    )
                   - SUM( (RUNR,NGRP,FNUT) $ (   ( NOT (SAMEAS(NGRP,"GRAS") OR SAMEAS(NGRP,"OFAR") OR SAMEAS(NGRP,"MAIF")))
                                                 $ p_nutRetShare(RUNR,NGRP,FNUT)),
                                   p_nutRetShare(RUNR,NGRP,FNUT)
                                   * SQR(
                                   -ncpcm(-(v_fertDist(RUNR,NGRP,FNUT,"EXCR")/SUM(CACT_TO_NGRP(MCACT,NGRP),%data%(RUNR,MCACT,"LEVL","Y"))-150.),
                                          0, 1.E-2*p_nutRetShare(RUNR,NGRP,FNUT)) )
                              )
            ;

    The IFA term is left out: IFA_ is not generated (p_ifaON 0), so v_ifaFertDataCorrFact appears in this term alone and
    sits at 1, where the term is 0. The aggregate use's deviation v_p_aggFertUseDev likewise appears only here at the
    base year (FERTBAL_'s term needs RAGGisMS, the baseline's): kept, it sits at 0. RUNMS is the member state
    (ferttrm_bas.gms l. 73)."""
    st = m.st
    D = st.DATA
    sq = lambda x: x * x  # noqa: E731
    obj = 0.0
    m.obj_snapshots = []
    for r in st.RUNR:
        for g in st.NGRP:
            for f in st.FNUT:
                for d in st.DISTPOS:
                    if st.p_priFertDist.get((r, "priMode", d, f, g, "Y")):
                        obj = obj + m.var("v_logDensityNormFertDist", (r, g, f, d))
    m.obj_snapshots.append(("density", obj))
    NA = lambda r, s, d, o: st.p_priNutAvailFact.get((r, s, d, o, "Y"), 0.0)  # noqa: E731
    for r in st.RUNR:
        for o in st.FOUT:
            ex, cr = m.var("v_nutAvailFactExcr", (r, o)), m.var("v_nutAvailFactCres", (r, o))
            if NA(r, "priMode", "excr", o):
                obj = obj - NA(r, "weight", "excr", o) * sq((ex - NA(r, "priMode", "excr", o)) / NA(r, "sDev", "excr", o))
            if NA(r, "priMode", "cres", o):
                obj = obj - NA(r, "weight", "cres", o) * sq((cr - NA(r, "priMode", "cres", o)) / NA(r, "sDev", "cres", o))
            if NA(r, "priMode", "excr", o) * NA(r, "priMode", "cres", o):
                obj = obj - (NA(r, "weight", "excr", o) + NA(r, "weight", "cres", o)) / 2 * sq(
                    ex - cr * NA(r, "priMode", "excr", o) / NA(r, "priMode", "cres", o)) / (
                    NA(r, "sDev", "excr", o) * NA(r, "sDev", "cres", o))
    m.obj_snapshots.append(("availability", obj))
    ret = st.p_nutRetShare
    for r in st.RUNR:
        for f in st.FNUT:
            w = ret.get((r, "UAAR", f), 0.0)
            stde = st.p_cropNutNeedMultFactSTDE.get((r, f), 0.0)
            if stde and w:
                obj = obj - w * sq((m.var("v_cropNutNeedMultFact", (r, f, "T")) - st.p_cropNutNeedMultFactMean.get((r, f), 0.0))
                                   / stde)
            stde = st.p_cropNutNeedAddFactSTDE.get((r, f), 0.0)
            if stde and w:
                add = m.var("v_cropNutNeedAddFact", (r, f))
                obj = obj - w * (sq((add - st.p_cropNutNeedAddFactMean.get((r, f), 0.0)) / stde)
                                 + sq(-ncpcm(-(add - 10), 0, 1.E-3 * stde) / stde * 100))
    m.obj_snapshots.append(("need_factors", obj))
    for r in st.RUNR:
        for g in st.NGRP:
            sd = st.p_expStdeMannShare.get(g, 0.0)
            if not sd:
                continue
            if ret.get((r, g, "NITF"), 0.0):
                obj = obj - ret[(r, g, "NITF")] * sq((m.var("v_manureShare", (r, g, "T"))
                                                      - st.p_expMeanMannShare.get((r, g), 0.0)) / sd)
            for p in st.POTPHO:
                if ret.get((r, g, p), 0.0):
                    obj = obj - ret[(r, g, p)] * sq(m.var("v_potphoShDev", (r, g, p)) / sd)
    m.obj_snapshots.append(("manure_shares", obj))
    for r in st.RUNR:
        for g in st.NGRP:
            if not (st.p_IFAReg and D.get((r, g, "LEVL"), 0.0)):
                continue
            for f in st.FNUT:
                if st.p_priMinRate.get((r, "priMode", g, f, "Y"), 0.0):
                    obj = obj - st.p_priMinRate.get((r, "weight", g, f, "Y"), 0.0) * sq(
                        (m.var("v_ifaFertDataCorrFactReg", (r, g, f)) - 1) * st.p_priMinRate.get((r, "accuracy", g, f, "Y"), 0.0))
    m.obj_snapshots.append(("ifa_reg", obj))
    for ra in st.RUNAGG:
        for f in st.FNUT:
            sd = st.p_aggFertUseDevSTDE.get((ra, f), 0.0)
            gv = st.var("v_p_aggFertUseDev")
            if gv.up((ra, f)) - gv.lo((ra, f)) and sd:
                obj = obj - sq(m.var("v_p_aggFertUseDev", (ra, f)) / sd)
    m.obj_snapshots.append(("agg_use", obj))
    ms = st.MS
    for r in st.RUNR:
        for g in st.NGRP:
            crops = st.CACT_TO_NGRP.get(g, ())
            weight_grass = 0.40 if any(c in crops for c in ("GRAE", "GRAI", "OFAR")) else 0.0
            exp_rall = st.p_expMeanMannShare_RALL.get(g, 0.0)
            for f in st.FNUT:
                w = ret.get((r, g, f), 0.0)
                if not w:
                    continue
                den_r = sum(D.get((r, c, f), 0.0) * D.get((r, c, "LEVL"), 0.0) for c in crops)
                den_ms = sum(D.get((ms, c, f), 0.0) * D.get((ms, c, "LEVL"), 0.0) for c in crops)
                ratio = ((m.var("v_fertDist", (r, g, f, "MINE")) + 1.E-6) / den_r) / (
                    (m.var("v_fertDist", (ms, g, f, "MINE")) + 1.E-6) / den_ms)
                obj = obj - w * sq((ratio - 1) * (st.p_homogApplAccuracy + weight_grass)) * sq(1. / max(0.5, exp_rall))
    m.obj_snapshots.append(("homogeneity", obj))
    for r in st.RUNR:
        for f in st.FNUT:
            w, sd = ret.get((r, "UAAR", f), 0.0), st.p_nutSurSoiKtSTDE.get((r, f), 0.0)
            if w and sd:
                kt = m.var("v_nutSurSoiKt", (r, f))
                obj = obj - w * (sq((kt - st.p_nutSurSoiKtMean.get((r, f), 0.0)) / sd)
                                 + sq(ncpcm(kt, 0, 1.E-3 * sd) / sd * 100))
    m.obj_snapshots.append(("surplus", obj))
    for r in st.RUNR:
        for g in st.NGRP:
            for f in st.FNUT:
                w = ret.get((r, g, f), 0.0)
                if w:
                    obj = obj - w * sq(m.var("v_minShareMinFertCorr", (r, g, f)) * 10)
    m.obj_snapshots.append(("min_share", obj))
    for r in st.RUNR:
        for o in st.FOUT:
            fam = st.p_priorMTrade.get((r, "priFamily", o, "y"))
            ex, im = m.var("v_manureExports", (r, o)), m.var("v_manureImports", (r, o))
            if fam == "normDens":
                obj = obj - 1 / (2 * st.p_priorMTrade[(r, "var", o, "y")]) * sq(
                    ex - im - st.p_priorMTrade.get((r, "priMode", o, "y"), 0.0))
            elif fam == "gammaDens":
                beta = st.p_priorMTrade.get((r, "beta", o, "y"), 0.0)
                obj = obj - beta * ex - beta * im
    m.obj_snapshots.append(("trade", obj))
    for r in st.RUNR:
        for g in st.NGRP:
            if g in ("GRAS", "OFAR", "MAIF"):
                continue
            area = sum(D.get((r, c, "LEVL"), 0.0) for c in st.CACT_TO_NGRP.get(g, ()))
            for f in st.FNUT:
                w = ret.get((r, g, f), 0.0)
                if w:
                    obj = obj - w * sq(-ncpcm(-(m.var("v_fertDist", (r, g, f, "EXCR")) / area - 150.), 0, 1.E-2 * w))
    m.obj_snapshots.append(("dose_150", obj))
    return obj


def m_fertDist(st: FertDistState, cs_hard: bool = True) -> tuple:
    """The model's rows and objective on st: (FertDistModel, objective expression)."""
    m = FertDistModel(st)
    for build in (NUT1_, NITMTOT_, potphoShDev_, IFAReg_, e_raggFertDist, FERTBAL_, FertMinNgrp_, NUTNED_, NUTMIN_,
                  fertDistExcr_, fertDistMine_, fertDistCres_, ManureNPK_, manExportOrAppl_, soil_balance_rows,
                  LandBalNoSlak_, e_normalizeFertDist, e_logDensityNormFertDist):
        build(m)
    manure_trade_rows(m, cs_hard=cs_hard)
    return m, hdpFert_(m)


#: The solver of m_fertDist (K278; the project lead's choice, 11 December 2026): Uno's filter SQP, an active-set method
#: as CAPRI's CONOPT, where the model has at most UNO_MAX_VARIABLES variables; IPOPT for the larger models and where
#: Uno ends infeasible. Measured on CAPREG's base year, 34 member states: 35,695 of 39,661 posteriors within 1% of
#: CAPRI's against 29,616 with IPOPT alone (plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md). Uno's iterations are
#: capped by a budget per variable, not by time, so that every machine takes the same path; its trust region starts at
#: 1e5 (its default of 10 is tiny against flows of thousands of tonnes: 7 to 40 times fewer iterations, the same end).
UNO_OPTIONS = {"preset": "filtersqp", "TR_radius": 1.0e5}
UNO_MAX_VARIABLES = 13000
UNO_ITERATION_BUDGET = 4.0e6
UNO_MAX_ITERATIONS = 600


def uno_max_iterations(n_variables: int) -> int:
    """Uno's iteration cap for a model of n_variables: min(UNO_MAX_ITERATIONS, UNO_ITERATION_BUDGET / n_variables)."""
    return int(min(UNO_MAX_ITERATIONS, UNO_ITERATION_BUDGET / max(n_variables, 1)))


def solve_m_fertDist_uno(m: FertDistModel, obj, options: dict | None = None) -> dict:
    """Maximise obj subject to m's rows with Uno (unopy) from m.x0; the levels written to the state's variables.
    Returns Uno's status, the objective, the largest row violation, and no marginals (the solve loop reads them only
    after an infeasible try, which then falls back to IPOPT). Uno's own status is reported as it is: a feasible end
    point counts as the solve's result whatever the status (Austria ends with "Algorithmic error" at CAPRI's optimum,
    objective -44403.64, every posterior within 1%)."""
    import numpy as np
    import unopy
    ca = m.ca
    x = ca.vertcat(*m.X)
    g = ca.vertcat(*m.G) if m.G else ca.SX(0, 1)
    n, n_rows = x.numel(), g.numel()
    lam, sigma = ca.SX.sym("lam", n_rows), ca.SX.sym("sigma")
    f_fun = ca.Function("f", [x], [obj])
    grad_fun = ca.Function("grad_f", [x], [ca.gradient(obj, x)])
    g_fun = ca.Function("g", [x], [g])
    jac = ca.jacobian(g, x)
    jac_rows, jac_cols = jac.sparsity().get_triplet()
    jac_fun = ca.Function("jac_g", [x], [jac])
    hess = ca.tril(ca.hessian(sigma * obj + ca.dot(lam, g), x)[0])
    hess_rows, hess_cols = hess.sparsity().get_triplet()
    hess_fun = ca.Function("hess_l", [x, sigma, lam], [hess])
    model = unopy.Model(unopy.PROBLEM_NONLINEAR, n, list(m.lbx), list(m.ubx), unopy.ZERO_BASED_INDEXING)
    model.set_objective(unopy.MAXIMIZE, lambda z: float(f_fun(z)),
                        lambda z, out: out.__setitem__(slice(None), np.array(grad_fun(z)).ravel()))
    model.set_constraints(n_rows, lambda z, out: out.__setitem__(slice(None), np.array(g_fun(z)).ravel()),
                          list(m.lbg), list(m.ubg), len(jac_rows), list(jac_rows), list(jac_cols),
                          lambda z, out: out.__setitem__(slice(None), np.array(jac_fun(z).nonzeros())))
    model.set_lagrangian_hessian(len(hess_rows), unopy.LOWER_TRIANGLE, list(hess_rows), list(hess_cols),
                                 lambda z, s_, l_, out: out.__setitem__(slice(None),
                                                                        np.array(hess_fun(z, s_, l_).nonzeros())))
    model.set_lagrangian_sign_convention(unopy.MULTIPLIER_POSITIVE)
    model.set_initial_primal_iterate(list(m.x0))
    settings = {**UNO_OPTIONS, "max_iterations": uno_max_iterations(n), **(options or {})}
    solver = unopy.UnoSolver()
    solver.set_preset(settings.pop("preset"))
    for key, value in settings.items():
        solver.set_option(key, value)
    res = solver.optimize(model)
    xs = [float(v) for v in res.primal_solution]
    for (name, key), val in zip(m.names, xs):
        m.st.var(name).L[key] = val
    gv = np.array(g_fun(xs)).ravel() if n_rows else np.zeros(0)
    viol = float(max(0.0, np.max(np.maximum(np.array(m.lbg) - gv, gv - np.array(m.ubg))))) if n_rows else 0.0
    return {"status": f"uno:{res.optimization_status}", "objective": float(f_fun(xs)), "max_violation": viol,
            "M": {}, "iterations": res.number_iterations,
            "constant_rows": [r for r in m.const_rows if abs(r[2]) > 1e-6 and not (
                (r[1] == "L" and r[2] <= 0) or (r[1] == "G" and r[2] >= 0))]}


def solve_m_fertDist(m: FertDistModel, obj, options: dict | None = None) -> dict:
    """Maximise obj subject to m's rows with IPOPT; the levels written to the state's variables. Returns IPOPT's
    status, the objective and the largest row violation."""
    ca = m.ca
    x = ca.vertcat(*m.X)
    g = ca.vertcat(*m.G) if m.G else ca.SX(0, 1)
    solver = ca.nlpsol("m_fertDist", "ipopt", {"x": x, "f": -obj, "g": g}, {**IPOPT_OPTIONS, **(options or {})})
    res = solver(x0=m.x0, lbx=m.lbx, ubx=m.ubx, lbg=m.lbg, ubg=m.ubg)
    xs = [float(v) for v in res["x"].full().ravel()]
    for (name, key), val in zip(m.names, xs):
        m.st.var(name).L[key] = val
    gv = [float(v) for v in res["g"].full().ravel()] if m.G else []
    viol = max([max(lo - v, v - up, 0.0) for v, lo, up in zip(gv, m.lbg, m.ubg)] + [0.0])
    # GAMS's .M of a variable at a bound, as CAPRI's solve loop reads it for a maximisation (ferttrm_cor_tj.gms
    # l. 1618-1620: "For Upper bound hit, the .M is negative. For Lower bound hit, the .M is positive"). IPOPT minimises
    # -obj, its bound multiplier is positive at an upper bound and negative at a lower one, hence .M = -lam_x. CONOPT
    # reports 0 off the bounds; an interior point method leaves small values there, so only a variable at its bound
    # (within 1e-7 relative) carries a marginal.
    M = {}
    for (name, key), val, lam, lo, up in zip(m.names, xs, res["lam_x"].full().ravel(), m.lbx, m.ubx):
        at_up = up < INF and abs(val - up) <= 1e-7 * (1.0 + abs(up))
        at_lo = lo > -INF and abs(val - lo) <= 1e-7 * (1.0 + abs(lo))
        if (at_up and lam > 0) or (at_lo and lam < 0):
            M[(name, key)] = -float(lam)
    return {"status": solver.stats()["return_status"], "objective": -float(res["f"]), "max_violation": viol, "M": M,
            "constant_rows": [r for r in m.const_rows if abs(r[2]) > 1e-6 and not (
                (r[1] == "L" and r[2] <= 0) or (r[1] == "G" and r[2] >= 0))]}


def _bound_marginals(m: FertDistModel, xs, lam_x) -> dict:
    """GAMS's .M of the variables at a bound from IPOPT's bound multipliers of a minimisation: .M = -lam_x, positive
    at a lower bound and negative at an upper one (CAPRI's reading, ferttrm_cor_tj.gms l. 1618-1620); only a variable
    at its bound (within 1e-7 relative) carries one, as CONOPT reports 0 off the bounds."""
    M = {}
    for (name, key), val, lam, lo, up in zip(m.names, xs, lam_x, m.lbx, m.ubx):
        at_up = up < INF and abs(val - up) <= 1e-7 * (1.0 + abs(up))
        at_lo = lo > -INF and abs(val - lo) <= 1e-7 * (1.0 + abs(lo))
        if (at_up and lam > 0) or (at_lo and lam < 0):
            M[(name, key)] = -float(lam)
    return M


def solve_m_fertDist_phase1(m: FertDistModel, options: dict | None = None) -> dict:
    """CONOPT's phase 1 of an infeasible m_fertDist, written out: from m.x0, minimise the rows' total violation within
    the variables' bounds (each row g(x) gets an excess p >= 0 and a shortfall n >= 0, lbg <= g(x) - p + n <= ubg,
    minimising the sum of p + n). CAPRI's solve loop widens the bounds of the variables whose marginals are non-zero
    after an infeasible try (ferttrm_cor_tj.gms l. 1592-1634); CONOPT reports, for an infeasible model, the marginals of
    this problem at its end point (the point of least infeasibility it reached from the start). IPOPT's own end point
    of an infeasible solve is its restoration phase's, whose marginals change with the last digits of the inputs
    (Romania, plans/BASE_YEAR_CALIBRATIONS_PORT_2026-12-09.md). Returns the least total violation, the largest row
    violation, the marginals of the variables at a bound {(name, key): .M} and the point {(name, key): level}; the
    state's levels are not changed."""
    import numpy as np
    ca = m.ca
    x = ca.vertcat(*m.X)
    g = ca.vertcat(*m.G) if m.G else ca.SX(0, 1)
    n_rows = g.numel()
    excess, shortfall = ca.SX.sym("excess", n_rows), ca.SX.sym("shortfall", n_rows)
    z = ca.vertcat(x, excess, shortfall)
    g0 = np.array(ca.Function("g0", [x], [g])(m.x0)).ravel() if n_rows else np.zeros(0)
    lbg, ubg = np.array(m.lbg), np.array(m.ubg)
    z0 = list(m.x0) + list(np.maximum(g0 - ubg, 0.0)) + list(np.maximum(lbg - g0, 0.0))
    solver = ca.nlpsol("m_fertDist_phase1", "ipopt", {"x": z, "f": ca.sum1(excess) + ca.sum1(shortfall),
                                                      "g": g - excess + shortfall},
                       {**IPOPT_OPTIONS, **(options or {})})
    n_x = len(m.X)
    res = solver(x0=z0, lbx=list(m.lbx) + [0.0] * (2 * n_rows), ubx=list(m.ubx) + [INF] * (2 * n_rows),
                 lbg=m.lbg, ubg=m.ubg)
    zs = res["x"].full().ravel()
    xs = [float(v) for v in zs[:n_x]]
    gv = np.array(ca.Function("g", [x], [g])(xs)).ravel() if n_rows else np.zeros(0)
    viol = float(max(np.max(np.maximum(lbg - gv, gv - ubg), initial=0.0), 0.0))
    return {"status": solver.stats()["return_status"], "infeasibility": float(res["f"]), "max_violation": viol,
            "M": _bound_marginals(m, xs, res["lam_x"].full().ravel()[:n_x]),
            "point": {nk: v for nk, v in zip(m.names, xs)}}
