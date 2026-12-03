r"""CAPRI's GWP rows inside the regional NLP (supply.ghg_tax_form "capri_rows"; register DEP-11): the region's
emissions as expressions of the NLP's own variables, priced by the emission tax in the objective as CAPRI's
supply model prices v_CO2EquEmis (supply/supply_model.gms l. 4717-4724), instead of each column's emission per unit
taken at the baseline solution (supply/ghg_tax.py). Built row by row (plans/dep11/DEP11_ROWS_DESIGN_2026-11-29.md in
the knowledge base); the rows not yet here keep their per-unit coefficients (supply/abatement.py _apply_ghg_tax,
_ghg_cost), from which the rows' part is taken out.

Each row follows the environmental accounts (capri_mod/environmental) exactly, so that at any solution the row
evaluated on the solution's values equals the accounts' item; where the accounts depart from CAPRI the departure is
theirs and registered there.
"""
from __future__ import annotations


def CH4ENT_rows(ent, units, feeds, F, y, act_idx, herd_of, pv, unit_opts=None):
    r"""GWPCH4ENT_ with GWPCH4ENTaact_ for the region, t CO2-eq: per model animal a with data in ent,

        cattle (CAPRI's CATACT, the accounts' feed path):  [sum_f e_f DM_f F_f + sum_fixed e_f DM_f x0_f h_u] nitr sf
        the others (tier 1, the accounts' head path):      EMISCALC_a GWP x y_a nitr sf

    with e_f the feed's CO2-eq per t of dry matter (CAPRI's p_emisFeed: GE_f x 4.1868 x Ym / 55.65 x GWP(CH4); supply/
    ghg_tax.py _enteric_per_t_dm), F_f the flexible feed fed (t, CAPRI's v_actLevl x v_feedInpCoeff), the fixed feeds
    at their amount per head x0 on the feeding unit's herd h_u, nitr = 1 - NITRATE_CH4_REDUCTION x the ration's nitrate
    share, and the options' factor sf = 1 + sum_o s_o r_o (+ rL rN min(sL, sN) where linseed and nitrate meet,
    line_nitr.py p_ghgMiti_AComLN), s_o = z_o / y_a the option's adopting heads over the heads (CAPRI's v_Miti) and r_o
    its relative change of the enteric CH4 (ch4ent_rel; MC_GHG_Miti_Factor's QEmitt / QEmitt(NOC) - 1).

    CAPRI's GAMS (supply/supply_model.gms l. 3074-3076):

            GWPCH4ENT_(RUNR)..   v_CO2EquEmis(RUNR,"CH4ENT") =E=
        *
                   SUM( (MAACT,A) $ p_technFact(RUNR,MAACT,"LEVL",A), v_actLevl(RUNR,MAACT,A)*v_CO2EquEmisAact(RUNR,MAACT,"CH4ENT",A))*.001;

    CAPRI's GAMS (supply/supply_model.gms l. 3078-3092):

            GWPCH4ENTaact_(RUNR,MAACT,A)  ..  v_CO2EquEmisAact(RUNR,MAACT,"CH4ENT",A) =E=
        *
                    SUM( R_RAGG(RUNR,MSACT) ,
        *                  Cattle depending on endogenous feed mix
                        [  SUM(FEED $ p_maxFeedShare(RUNR,MAACT,A,FEED),
                               p_emisFeed(RUNR,MAACT,A,FEED,"CH4ENT")*v_feedInpCoeff(RUNR,MAACT,A,FEED)) $ (    CATACT(MAACT))
        *                  non cattle is calculated according to tier 1
                        +  EMISCALC(RUNR,MAACT,A,"CH4ENT","Y")                                                 $ (NOT CATACT(MAACT))]
        *                  Influence of non dairy mitigation technologies
                        * [(MC_GHG_Miti_Factor(MAACT,"CH4ENT") )                  $ (not (sameas(MAACT,"DCOL") or sameas(MAACT,"DCOH")))
        *                  Influence of Mitigation Technologies for Dairy Cattle
                         + (MC_GHG_Miti_DCow(MAACT,"CH4ENT_3k","CH4ENT") )        $ (    (sameas(MAACT,"DCOL") or sameas(MAACT,"DCOH")))]
        *                  consider a reduction of energy need and emissions by up to 7% for sheep (not element of catAct) by option genet_eff:
                        * [1+v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact","ENNE") $ PACT_TO_I(MAACT,"ILAM")]
                       );

    In this project's notation: ent {a: {"mode": "feed" or "head", "e_dm": {feed: t CO2-eq per t DM}, "head": EMISCALC x
    GWP (kg CO2-eq per head), "nitr": the nitrate factor, "opts": [(column, r, option)]}}, units the NLP's feeding units
    {key: (model animal, ration, column pairs)}, feeds [(unit, feed, ration, j, scale)] with F their amounts (t),
    herd_of(unit) the unit's herd (1000 heads), pv the parameters' constructor. With the feed supplements per CAPRI
    activity (supply.supplements_per_member, register DEP-53; unit_opts {feeding unit: [(share, r, option, column)]},
    the member's share s_{m,o}, CAPRI's v_Miti per MAACT, and its own r) each feeding unit u of a cattle animal carries
    its own factor, CAPRI's per MAACT: [sum over u's feeds] nitr sf_u, sf_u = 1 + sum_o s_{u,o} r_{u,o} (+ the overlap
    on u's shares) + the animal's other options s_o r_o, the animal's supplement columns (their heads adopting, the
    members' sum) left out of sf; its feeds at the activity's own e_f where ent has them (e_dm_m, CAPRI's 2030
    p_emisFeed per MAACT, KNOWN_ISSUES K245). Departures from CAPRI: the accounts' (environmental_module.py l. 300-326, ghg.py
    l. 108-128): the dairy cows' 3-NOP as an additive share (CAPRI's MC_GHG_Miti_DCow on CH4ENT_3k), linseed and
    nitrate's overlap on the shares' minimum (CAPRI's AComLN an option with its own share), the sheep's genet_eff
    factor; without unit_opts the members' own factors not here."""
    import casadi as ca
    total = 0
    for a, d in ent.items():
        if a not in act_idx:
            continue
        x_a = y[act_idx[a]]
        uo = {u: v for u, v in (unit_opts or {}).items() if u in units and units[u][0] == a and v}
        if uo and d["mode"] == "feed":
            total = total + _ch4ent_per_unit(a, d, uo, units, feeds, F, y, x_a, herd_of, pv)
            continue
        if d["mode"] == "feed":
            e_dm = d["e_dm"]
            base = 0
            for k, (u, f, r, j, _s) in enumerate(feeds):
                if units[u][0] != a:
                    continue
                e = float(e_dm.get(f, e_dm.get("_mean", 0.0))) * float(r.dm[j])
                if e:
                    base = base + pv(e) * F[k]
            for u, (a_u, r_u, _p) in units.items():
                if a_u != a:
                    continue
                fixed = sum(float(e_dm.get(f, e_dm.get("_mean", 0.0))) * float(r_u.dm[j]) * float(r_u.x0[j]) / 1000.0
                            for j, f in enumerate(r_u.feeds) if not r_u.flex[j])
                if fixed:
                    base = base + pv(fixed * 1000.0) * herd_of(u)                  # t FM per head x 1000 heads
        else:
            base = pv(float(d["head"])) * x_a                                   # kg per head x 1000 heads = t
        sf = 1
        sh = {}
        for col, r_o, opt in d.get("opts") or ():
            s_o = y[int(col)] / ca.fmax(x_a, 1e-9)
            sh[opt] = (s_o, float(r_o))
            sf = sf + s_o * pv(float(r_o))
        if "LINE_Tot" in sh and "Nitr_Tot" in sh:
            (sL, rL), (sN, rN) = sh["LINE_Tot"], sh["Nitr_Tot"]
            sf = sf + pv(rL * rN) * ca.fmin(sL, sN)                             # p_ghgMiti_AComLN
        total = total + base * pv(float(d.get("nitr", 1.0))) * sf
    return total


def _ch4ent_per_unit(a, d, uo, units, feeds, F, y, x_a, herd_of, pv):
    """CH4ENT_rows' cattle term of animal a with the feed supplements per CAPRI activity: per feeding unit u, its feeds'
    CO2-eq (flexible F_f, fixed x0_f h_u) x nitr x sf_u; sf_u = 1 + the animal's options other than the supplements (s_o =
    z_o / y_a) + u's own supplement shares (uo[u]: (share, r, option, column)), with linseed and nitrate's overlap on
    u's shares (line_nitr.py p_ghgMiti_AComLN). A unit without supplement shares takes the animal's other options only
    (CAPRI: no mitiTech_map entry for that MAACT)."""
    import casadi as ca
    skip = {int(c_) for v in uo.values() for (_s, _r, _o, c_) in v}
    oth = []
    for col, r_o, opt in d.get("opts") or ():
        if int(col) not in skip:
            oth.append((y[int(col)] / ca.fmax(x_a, 1e-9), float(r_o), opt))
    total = 0
    for u, (a_u, r_u, _p) in units.items():
        if a_u != a:
            continue
        # the unit's own CO2-eq per t DM: a CAPRI activity's (CAPRI's p_emisFeed per MAACT in a 2030 run, KNOWN_ISSUES
        # K245; the accounts' member path, ghg.py), else the animal's
        e_dm = (d.get("e_dm_m") or {}).get(u) or d["e_dm"]
        base = 0
        for k, (u_, f, r, j, _s) in enumerate(feeds):
            if u_ != u:
                continue
            e = float(e_dm.get(f, e_dm.get("_mean", 0.0))) * float(r.dm[j])
            if e:
                base = base + pv(e) * F[k]
        fixed = sum(float(e_dm.get(f, e_dm.get("_mean", 0.0))) * float(r_u.dm[j]) * float(r_u.x0[j]) / 1000.0
                    for j, f in enumerate(r_u.feeds) if not r_u.flex[j])
        if fixed:
            base = base + pv(fixed * 1000.0) * herd_of(u)
        sf = 1
        sh = {}
        for s_o, r_o, opt in oth + [(s_, float(r_), o_) for (s_, r_, o_, _c) in uo.get(u, ())]:
            sh[opt] = (s_o, r_o)
            sf = sf + s_o * pv(r_o)
        if "LINE_Tot" in sh and "Nitr_Tot" in sh:
            (sL, rL), (sN, rN) = sh["LINE_Tot"], sh["Nitr_Tot"]
            sf = sf + pv(rL * rN) * ca.fmin(sL, sN)                             # p_ghgMiti_AComLN
        total = total + base * pv(float(d.get("nitr", 1.0))) * sf
    return total


def N2OMAN_rows(d, man, y, act_idx, pv, terms=None):
    r"""GWPN2OMAN_ + GWPN2OAPP_ + GWPN2OGRA_ and GWPN2OAMM_'s manure term for the region, t CO2-eq, on CAPRI's loss
    cascade at the NLP's option shares (v_emiLoss of HOUSN_, STORN_, APPLN_, GRAZN_; n_flow.py losses): per animal a in
    d["acts"] and sub-activity b,

        N_ab = sc_a x mrel_b x w_b x (y_a + sum_k f_k y_k)  (t of manure N excreted; CAPRI's v_actLevl x MANN)
        N2O  = sum N_ab [L(N2O, Hous) + L(N2O, Stor) + L(N2O, Appl) + L(N2O, Graz)] x 44/28 x GWP
        AMM  = sum N_ab sum_stages [L(NH3, .) + L(NOx, .)] x EF4 x 44/28 x GWP

    with L the cascade at the sub-activity's shares (the options' columns sig, else their initial shares), the winter
    cover and buffer strips' factors of RUNSURFN_ and APPLN_ and the options on applied manure (the inhibitor on
    manure, fertiliser timing on manure: sum_o s_o othImpact_o NO3MRUN in the runoff factor of RUNSURFN_ and APPLN_,
    sum_o s_o othImpact_o N2OAPP, NH3APP, NOXAPP in APPLN_, l. 3283-3326; until 30 November 2026 the inhibitor's
    runoff on the surface runoff alone and its N2OAPP literature effect on L(N2O, Appl)); y_a + sum_k f_k y_k the animal's
    manure-equivalent heads, k over its dairy, cattle and genetics columns (lowNFeed's among them) with f_k their manure
    N per head over the animal's (livestock.py _split_manure_factors, as ManureNPK_ and the accounts).

    CAPRI's GAMS (supply/supply_model.gms l. 3626-3640):

            GWPN2OMAN_(RUNR)  ..
        *
                v_CO2EquEmis(RUNR,"N2OMAN") =E=
        *
                   SUM( (MAACT,A) $ ( p_technFact(RUNR,MAACT,"LEVL",A) ),  v_actLevl(RUNR,MAACT,A)

        *                    - consider a possible modification of MANN and hence EMISCALC by mitigation option lowNFeed:
                          * (  (1+v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option rumFedEff
                             * (1+v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option mlkYld
                             * (1+v_Miti(RUNR,MAACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MAACT,"genet_yld","othImpact","MANN")))
                                * %data%(RUNR,MAACT,"MANN","Y")* (p_technFact(RUNR,MAACT,"MANN","T")+1.)
                                       * (v_emiloss(RUNR,MAACT,"N2O","Hous") + v_emiloss(RUNR,MAACT,"N2O","Stor"))) * 44/28 * 0.001;


    CAPRI's GAMS (supply/supply_model.gms l. 3670-3702):

            GWPN2OAPP_(RUNR)  ..
        *
                v_CO2EquEmis(RUNR,"N2OAPP") =E=
        *
                   SUM( (MAACT,A) $ ( p_technFact(RUNR,MAACT,"LEVL",A) ),  v_actLevl(RUNR,MAACT,A)

        *                    - consider a possible modification of MANN and hence EMISCALC by mitigation option lowNFeed:
                          * (1+v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option rumFedEff
                          * (1+v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option mlkYld
                          * (1+v_Miti(RUNR,MAACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MAACT,"genet_yld","othImpact","MANN"))
                          *  %data%(RUNR,MAACT,"MANN","Y")* (p_technFact(RUNR,MAACT,"MANN","T")+1.)
                                       * v_emiloss(RUNR,MAACT,"N2O","Appl")) * 44/28 * 0.001;

        * --- (2) N2OGRA - emissions from manure excretion on grazings
        *
            GWPN2OGRA_(RUNR) ..
        *
                v_CO2EquEmis(RUNR,"N2OGRA") =E=
        *
                   SUM( (MAACT,A) $ ( p_technFact(RUNR,MAACT,"LEVL",A) ),  v_actLevl(RUNR,MAACT,A)

        *                    - consider a possible modification of MANN and hence EMISCALC by mitigation option lowNFeed:
                          * (1+v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option rumFedEff
                          * (1+v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option mlkYld
                          * (1+v_Miti(RUNR,MAACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MAACT,"genet_yld","othImpact","MANN"))
                          *  %data%(RUNR,MAACT,"MANN","Y")* (p_technFact(RUNR,MAACT,"MANN","T")+1.)
                                       * v_emiloss(RUNR,MAACT,"N2O","Graz")) * 44/28 * 0.001;
        *
        * --- (3) N2OSYN - emissions from synthetic fertilizer application

    CAPRI's GAMS (supply/supply_model.gms l. 3776-3793):

            GWPN2OAMM_(RUNR)  ..
        *
                v_CO2EquEmis(RUNR,"N2OAMM") =E=
        *
                  SUM( (MAACT,A) $ (p_technFact(RUNR,MAACT,"LEVL",A)), v_actLevl(RUNR,MAACT,A)
        *                    - consider a possible modification of MANN and hence EMISCALC by mitigation option lowNFeed:
                        * (1+v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option rumFedEff
                        * (1+v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option mlkYld
                        * (1+v_Miti(RUNR,MAACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MAACT,"genet_yld","othImpact","MANN"))
                        *   %data%(RUNR,MAACT,"MANN","Y")* (p_technFact(RUNR,MAACT,"MANN","T")+1.)
                        * (v_emiLoss(RUNR,MAACT,"NH3","Hous") + v_emiLoss(RUNR,MAACT,"NOx","Hous")
                         + v_emiLoss(RUNR,MAACT,"NH3","Stor") + v_emiLoss(RUNR,MAACT,"NOx","Stor")
                         + v_emiLoss(RUNR,MAACT,"NH3","Appl") + v_emiLoss(RUNR,MAACT,"NOx","Appl")
                         + v_emiLoss(RUNR,MAACT,"NH3","Graz") + v_emiLoss(RUNR,MAACT,"NOx","Graz")) * GHGEFS("EF4") * 44/28) * 0.001

                  - v_netPutQuant(RUNR,"NITF") * (v_emiLoss(RUNR,"NETF","NH3","GasTot") + v_emiLoss(RUNR,"NETF","NOx","GasTot")) * GHGEFS("EF4") * 44/28;

    In this project's notation: d the abatement block's data (acts, byk {(animal, sub-activity): {option: share
    symbol}}, am the ammonia spec with subs and sc, wc the winter cover share, buff the buffer factor, man_fert the
    options on applied manure's cascade terms), man the rows' spec (nlp.py _gwp_rows_spec "man": k_n2o, k_amm, act,
    split), y the NLP's columns, act_idx their
    index, pv the parameters' constructor. Returns (N2O, AMM, the rows' part of the herds', split and genetics columns'
    per-unit coefficients at y, t CO2-eq): the last is what the coefficients already price and the objective takes
    back. With the sub-activities on the members' herds (d["mem_terms"], amm_members.py) the options tied to the
    members' manure (d["mem_tied"]: the low-N feed, genet_eff) are in their manure heads and out of the animal's other
    option columns o_m (o_d: the low-N feed's among those not tied, for GWPN2OLEA_'s term d). Departures from CAPRI: the
    accounts' (environmental_module.py, the cascade form): CAPRI's MANN x (1 + v_Miti x p_ghgMiti(.., "MANN")) of
    lowNFeed, genet_eff and genet_yld as the options' columns of adopting heads x their MANN effect (the same manure N:
    heads x share = the column; per member for the tied options), the options' factors added, not multiplied (the
    cross term of two options' shares left out, as in the model's linear manure rows), CAPRI's DCOL/DCOH and cattle
    members as the split columns' manure-equivalent heads; the nitrate's extra manure N outside the rows (its per-unit
    coefficients); GWPN2OAMM_'s mineral term on the purchases."""
    from capri_mod.supply import ammonia_techs as _at
    from capri_mod.supply.equations.supply_model import n_flow as _nf
    from capri_mod.supply.n_leaching import APPL as _APPL
    from capri_mod.params import param
    am, byk = d["am"], d["byk"]
    k_wc = param("WINTERCOV_NO3_REDUCTION")
    # the options on applied manure (the inhibitor on manure, fertiliser timing on manure): their othImpact on the
    # runoff of RUNSURFN_ and APPLN_ and on APPLN_'s losses, in the cascade (ammonia_techs.cascade's fert; d["man_fert"])
    mf_ = d.get("man_fert")
    mrun_, appl_ = mf_ if mf_ is not None else (0, None)
    m_app = (1 - pv(k_wc) * d["wc"] - mrun_) * d["buff"]
    m_srf = 1 - pv(k_wc) * d["wc"] - mrun_
    n2o = amm = adj = 0
    split = list(man.get("split") or [])
    for sp_ in split:
        # the split and genetics columns' rows part of their per-unit coefficients (taken back as the herds')
        adj = adj + pv(1000.0 * float(sp_[3])) * y[sp_[0]]
    for a in d["acts"]:
        if a not in act_idx:
            continue
        # the animal's manure-equivalent heads: the herd plus its split and genetics columns x their manure N per
        # head over the animal's (as the accounts' and ManureNPK_'s); for GWPN2OLEA_ (terms) also with the splits and
        # lowNFeed only (its term d, l. 3854-3866) and with the splits only (AMMOAGG_'s activities, l. 3427-3442)
        # and the animal's option columns not tied to its members' manure (o_m; o_d the low-N feed's among them), the
        # members' sub-activities' part of the options per model animal
        x_a = x_d = x_g = y[act_idx[a]]
        o_m = o_d = 0
        tied_ = d.get("mem_tied") or ()
        for sp_ in split:
            if sp_[1] != a:
                continue
            t_ = pv(float(sp_[2])) * y[sp_[0]]
            x_a = x_a + t_
            kind_ = sp_[4] if len(sp_) > 4 else None
            if kind_ in ("dairy", "cattle"):
                x_d = x_d + t_
                x_g = x_g + t_
            elif kind_ == "genet":
                lown_ = str((sp_[5] or ("", ""))[1]) == "lowNFeed"
                if lown_:
                    x_d = x_d + t_
                if int(sp_[0]) not in tied_:
                    o_m = o_m + t_
                    if lown_:
                        o_d = o_d + t_
        for sub in am["subs"][a]:
            shs = byk.get((a, sub["key"]), {})
            sh = {tt["tech"]: shs.get(tt["tech"], tt["ini"]) for tt in sub["techs"]}
            f, rsurf, eff = _at.cascade_data(sub)
            L = _nf.losses(f, rsurf, sh, eff, m_runsurf=(m_srf, d["buff"]), m_appl_run=m_app, fert_appl=appl_)
            w_ = pv(float(am["sc"][a]) * float(sub.get("mrel", 1.0) or 1.0) * float(sub["w"]))
            x_s, x_ds, x_gs = x_a, x_d, x_g
            _mt = d.get("mem_terms")
            _mt = _mt(a, sub) if _mt is not None else None
            if _mt is not None:
                # the sub-activity on its member's herd (supply.amm_member_herds; amm_members.py): its manure heads
                # rel_m h_m (1 + sum_o d_mo v_mo) with the options tied to the member's manure (the low-N feed,
                # genet_eff), the animal's other option columns at its base weight
                x_gs, x_ds, x_ms = _mt
                mw_ = pv(float(sub.get("mrel", 1.0) or 1.0) * float(sub["w"]))
                x_s = x_ms + mw_ * o_m
                x_ds = x_ds + mw_ * o_d
                w_ = pv(float(am["sc"][a]))
            N = w_ * x_s
            if terms is not None:
                # and the cascade at the initial shares and winter cover, the buffers at their base (the accounts'
                # b_ini of LEACHN_, environmental/nitrogen.py leaching: _leach_animals(..., initial=True))
                sh0 = {tt["tech"]: float(tt["ini"]) for tt in sub["techs"]}
                wc0, bf0 = float(d.get("wc0", 0.0) or 0.0), float(d.get("buff0", 1.0) or 1.0)
                L0 = _nf.losses(f, rsurf, sh0, eff, m_runsurf=(1.0 - k_wc * wc0, bf0), m_appl_run=(1.0 - k_wc * wc0) * bf0)
                ag0 = sum(float(eff.get((o_, "no3mlea"), 0.0)) * sh0.get(o_, 0.0) for o_ in _APPL)
                terms.append({"a": a, "w": w_, "x": x_s, "x_d": x_ds, "x_g": x_gs, "L": L, "sh": sh, "eff": eff,
                              "L0": L0, "ag0": ag0})
            n2o = n2o + N * (L[("N2O", "Hous")] + L[("N2O", "Stor")] + L[("N2O", "Appl")] + L[("N2O", "Graz")])
            amm = amm + N * sum(L[(g_, st)] for g_ in ("NH3", "NOX") for st in ("Hous", "Stor", "Appl", "Graz"))
        adj = adj + pv(1000.0 * float((man.get("act") or {}).get(a, 0.0) or 0.0)) * y[act_idx[a]]
    return n2o * pv(float(man["k_n2o"])), amm * pv(float(man["k_amm"])), adj


def GWPN2OLEA_rows(terms, lea, P, netf, E, crop, catc_n, sh, pv, aux=None):
    r"""GWPN2OLEA_ for the region, t CO2-eq, as CAPRI writes it in its supply model (not as its accounts, envind/
    gases.gms; the project lead, 30 November 2026: "keep capri"; Bonn question 10), with LEACHN_'s leaching share:

        (a) P RT_NETF                                       mineral N's runoff
        (b) F sum_ab w_ab x_a RT_ab                          manure's surface and housing runoff
        (c) P (1 - GRT_NETF - e) L                           mineral N's leaching
        (d) F [sum_ab w_ab x_da (1 - GRT_ab - e) - 1000 MTRADE_Y (1 - e)] L      manure's leaching
        (e) sum_c x_c dep (1 - N2O_NETF - e) L               deposition and mineralisation
        (f) sum_c x_c NITF_c BioFix_c (1 + legsh) (1 - e) L  fixation
        (g) sum_c x_c (MANN_c - dep) (1 - N2O_NETF - e) L    the main crops' residues
        (h) BioFix_CATC x_CATC (1 - e) L                     the winter cover crops' fixation and residues
        x EF5 x 44/28 x GWP(N2O)

    F = sum_c x_c p_share_NMAN(c, "Y"); RT = RunSurf + RunHous and GRT = GasRunTot of the loss cascade (the manure's at
    the sub-activities' option shares, terms from N2OMAN_rows; the mineral N's NETF at the fertiliser options', netf);
    x_a the animal's manure-equivalent heads with all its splits and genetics options (CAPRI's MANN x the lowNFeed,
    genet_eff and genet_yld factors), x_da with the splits and lowNFeed only (term d's factor); e = EXPPRD / IMPORT of
    NITF at "Y"; MTRADE_Y = DATA(RU, "MTRADE", "NITF", "Y"), not in CAPRI's simulation start (0). L = v_nitrBalance(Leach)
    in the accounts' form of LEACHN_ (n_flow.LEACHN_, LEACHN_B1, LEACHN_B2: CAPRI's ini run's share x B1 / B1_ini x
    B2 / B2_ini; registered there), B1 with AMMOAGG_'s v_ammoAppLeaAgg on the splits' heads (x_g) and v_nminInputSh,
    v_nmanInputSh of nminInputSh_ and nmanInputSh_ (n_surplus.py) on P, the manure applied E (v_ManureNPK) and the
    crops' MANN at "Y".

    CAPRI's GAMS (supply/supply_model.gms l. 3819-3915):

                GWPN2OLEA_(RUNR)  ..
        *
                v_CO2EquEmis(RUNR,"N2OLEA") =E=

        *         --- a) Runoff from mineral fertilizer application

                    - v_netPutQuant(RUNR,"NITF") * v_emiLoss(RUNR,"NETF","N","RunTot")

                    * GHGEFS("EF5") * 44/28

        *         --- b) Surface runoff from manure application, grazing and housing (note that runTot = runSurf + runHous and compare with gases.gms)

                    + SUM ((MCACT,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,MCACT,"LEVL","Y") ), v_actLevl(RUNR,MCACT,A)
                          * p_share_NMAN(RUNR,MCACT,"Y")
                          * SUM( (MAACT,A1) $ (p_technFact(RUNR,MAACT,"LEVL",A1) $ %data%(RUNR,MAACT,"LEVL","Y")),
                                               v_actLevl(RUNR,MAACT,A1) * %data%(RUNR,MAACT,"MANN","Y")
        *                    - consider a possible modification of MANN by mitigation option lowNFeed:
                          * (1+v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option rumFedEff
                          * (1+v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact","MANN"))
        *                    - consider a possible modification by mitigation option mlkYld
                          * (1+v_Miti(RUNR,MAACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MAACT,"genet_yld","othImpact","MANN"))
                          * v_emiLoss(RUNR,MAACT,"N","RunTot")))

                    * GHGEFS("EF5") * 44/28 * 0.001

        *         --- c) Leaching from mineral fertilizer application
        *
                    - (v_netPutQuant(RUNR,"NITF")

                         * (1 - v_emiLoss(RUNR,"NETF","N","GasRunTot") - %data%(RUNR,"EXPPRD","NITF","Y") / %data%(RUNR,"IMPORT","NITF","Y"))
                         * v_nitrBalance(RUNR,"Leach") ) $ %data%(RUNR,"IMPORT","NITF","Y")

                    * GHGEFS("EF5") * 44/28

        *         --- d) Leaching from manure application and grazing

                    + SUM ((MCACT,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,MCACT,"LEVL","Y") ), v_actLevl(RUNR,MCACT,A)
                          * p_share_NMAN(RUNR,MCACT,"Y")
                          * [SUM( (MAACT,A1) $ (p_technFact(RUNR,MAACT,"LEVL",A1) $ %data%(RUNR,"IMPORT","NITF","Y")),
                                         v_actLevl(RUNR,MAACT,A1) * %data%(RUNR,MAACT,"MANN","Y")
        *                    - consider a possible modification of MANN by mitigation option lowNFeed:
                                         * (1+v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","MANN"))
                                         * (1 - v_emiLoss(RUNR,MAACT,"N","GasRunTot") - %data%(RUNR,"EXPPRD","NITF","Y") / %data%(RUNR,"IMPORT","NITF","Y")))
                          - (%data%(RUNR,"MTRADE","NITF","Y") * 1000 * (1 - %data%(RUNR,"EXPPRD","NITF","Y") / %data%(RUNR,"IMPORT","NITF","Y"))) $ %data%(RUNR,"IMPORT","NITF","Y")]
                          * v_nitrBalance(RUNR,"Leach"))

                    * GHGEFS("EF5") * 44/28 * 0.001

        *         --- e) Leaching from atmospheric deposition and mineralisation
        *

                    + SUM ((MCACT,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,"IMPORT","NITF","Y")), v_actLevl(RUNR,MCACT,A)

                          * (p_nitrBalance(RUNR,"AtmDep") + p_nitrBalance(RUNR,"Mineralis"))
                          * (1 - v_emiLoss(RUNR,"NETF","N2O","GasTot")
                               - %data%(RUNR,"EXPPRD","NITF","Y") / %data%(RUNR,"IMPORT","NITF","Y"))
                          * v_nitrBalance(RUNR,"Leach"))

                    * GHGEFS("EF5") * 44/28  * 0.001


        *         --- f) Leaching from biological fixation

                    + SUM ((MCACT,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,"IMPORT","NITF","Y")), v_actLevl(RUNR,MCACT,A)
                          * (%data%(RUNR,MCACT,"NITF","Y") * p_nitrFact(RUNR,MCACT,"BioFix")
        *         --- mitigation effect on yield considered
                          * v_yldMit(RUNR,MCACT)
        $iftheni.Pes15 %PEST_DISAGG%==ON
                          * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
        $endif.Pes15
                          * sum(R_RAGG(RUNR,MSACT),1. + (p_ghgMiti(MSACT,MCACT,"LegSh","othImpact","BioFix") * v_Miti(RUNR,MCACT,"LegSh","BioFix")) $ SAMEAS(MCACT,"OFAR")))
                          * (1 - %data%(RUNR,"EXPPRD","NITF","Y") / %data%(RUNR,"IMPORT","NITF","Y")) * v_nitrBalance(RUNR,"Leach"))

                    * GHGEFS("EF5") * 44/28 * 0.001

        *         --- g) Leaching from crop residues from main crops

                    + SUM ((MCACT,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,"IMPORT","NITF","Y")), v_actLevl(RUNR,MCACT,A)
                          * (%data%(RUNR,MCACT,"MANN","Y") - p_nitrBalance(RUNR,"AtmDep") - p_nitrBalance(RUNR,"Mineralis"))
        *         --- mitigation effect on yield considered
                          * v_yldMit(RUNR,MCACT)
        $iftheni.Pes16 %PEST_DISAGG%==ON
                          * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
        $endif.Pes16
                          * (1 - v_emiLoss(RUNR,"NETF","N2O","GasTot")
                               - %data%(RUNR,"EXPPRD","NITF","Y") / %data%(RUNR,"IMPORT","NITF","Y")) * v_nitrBalance(RUNR,"Leach"))

                    * GHGEFS("EF5") * 44/28 * 0.001


        *         --- h) Leaching from biological fixation and crop residues from winter cover crops

                   + (p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","BioFix") * v_actLevl(RUNR,"CATC","T")

                          * (1 - %data%(RUNR,"EXPPRD","NITF","Y") / %data%(RUNR,"IMPORT","NITF","Y")) * v_nitrBalance(RUNR,"Leach")) $ %data%(RUNR,"IMPORT","NITF","Y")


    In this project's notation: terms the cascade's per sub-activity data (N2OMAN_rows), lea the row's spec (nlp.py
    _gwp_rows_spec "lea": e, li and b-values of LEACHN_, k = EF5 x 44/28 x GWP, the fertiliser options' leaching effects,
    mtrade_y), P the N bought (t), netf the mineral N's cascade (RunTot, GasRunTot, N2O; dict of the N losses), E the
    manure applied (t N), crop the crops' sums over the NLP's columns (F, mann, dep, res, fix: t N or shares), catc_n
    the winter cover crops' BioFix N (t; None without the option), sh the shares (wc, s_ni and s_nim the inhibitor on
    mineral N and manure, man_mlea the options on applied manure's sum_o s_o othImpact_o NO3MLEA, else s_nim x e_mlea,
    till: the tillage options' no3slea and no3mlea sums now and at the initial shares, or None),
    pv the parameters' constructor, aux(expr, name) the NLP's auxiliary variable of an expression (regional_nlp/
    aux_vars.py: the manure sums, AMMOAGG_'s sums and L as variables, as CAPRI's v_nitrBalance(Leach) is one; the
    same row, a sparse Hessian; None: the expressions themselves). Returns (the row in t
    CO2-eq, {term: t N}, L, {F, b_hous, d_man}: F, term b's housing runoff and term d's manure N before F and L). Departures from CAPRI: LEACHN_'s (the accounts' form); v_yldMit is 1 (the model has no
    mitigation option's yield effect); the pesticide yield factor on the crops' terms as the crop sums carry it."""
    from capri_mod.supply.equations.supply_model import n_flow as _nf
    from capri_mod.supply.equations.supply_model.n_surplus import nminInputSh_den
    from capri_mod.supply.n_leaching import APPL
    e = pv(float(lea["e"]))
    RTn, GRn, N2On = netf["RunTot"], netf["GasRunTot"], netf["N2O"]
    man_b = man_d = agg_n = agg_w = agg0_n = agg0_w = man_h = 0
    for t in terms:
        L_, w_ = t["L"], t["w"]
        man_b = man_b + w_ * t["x"] * (L_[("N", "RunSurf")] + L_[("N", "RunHous")])
        man_h = man_h + w_ * t["x"] * L_[("N", "RunHous")]
        man_d = man_d + w_ * t["x_d"] * (1 - L_[("N", "GasRunTot")] - e)
        # AMMOAGG_: the application options' no3mlea x share, weighted by the manure N net of the cascade's losses
        ag_ = sum(pv(float(t["eff"].get((o_, "no3mlea"), 0.0))) * t["sh"].get(o_, 0.0) for o_ in APPL)
        wn_ = w_ * t["x_g"] * (1 - L_[("N", "GasRunTot")])
        agg_n, agg_w = agg_n + wn_ * ag_, agg_w + wn_
        # and at the initial shares and winter cover (B1_ini, the accounts' b_ini): numbers but for the heads
        L0_, ag0_ = t["L0"], float(t["ag0"])
        wn0_ = w_ * t["x_g"] * pv(1.0 - float(L0_[("N", "GasRunTot")]))
        agg0_n, agg0_w = agg0_n + wn0_ * pv(ag0_), agg0_w + wn0_
    if aux is not None and terms:
        man_b, man_h, man_d = aux(man_b, "lea_man_b"), aux(man_h, "lea_man_h"), aux(man_d, "lea_man_d")
        agg_n, agg_w = aux(agg_n, "lea_agg_n"), aux(agg_w, "lea_agg_w")
        agg0_n, agg0_w = aux(agg0_n, "lea_agg0_n"), aux(agg0_w, "lea_agg0_w")
    agg = agg_n / agg_w if terms else 0
    agg0 = agg0_n / agg0_w if terms else 0
    nmin_kept = P * (1 - GRn)
    den = nminInputSh_den(nmin_kept, E, crop["mann"], N2On, catc_n if catc_n is not None else 0)
    nmin_sh, nman_sh = nmin_kept / den, E / den
    # the options on applied manure's NO3MLEA term (LEACHN_ l. 3409-3412): sum_o s_o othImpact_o NO3MLEA
    b1 = _nf.LEACHN_B1(sh["wc"], agg, nmin_sh, nman_sh, sh["s_ni"] * pv(float(lea["e_slea"])),
                       sh["man_mlea"] if sh.get("man_mlea") is not None else sh["s_nim"] * pv(float(lea["e_mlea"])))
    # (at CAPRI's initial shares with the current input shares, as the accounts: agg weighted by nmanSh, K238)
    b1_ini = _nf.LEACHN_B1(pv(float(lea["wc0"])), agg0, nmin_sh, nman_sh)
    L = (pv(float(lea["li"])) * b1 / b1_ini) if lea.get("li") is not None else pv(float(lea["lb"])) * b1
    if sh.get("till") is not None:
        # LEACHN_'s second factor with the tillage options, at their shares over their initial shares (the accounts')
        ts_, tm_, ts0_, tm0_ = sh["till"]
        L = L * _nf.LEACHN_B2(nmin_sh, nman_sh, ts_, tm_) / _nf.LEACHN_B2(nmin_sh, nman_sh, pv(ts0_), pv(tm0_))
    if aux is not None:
        L = aux(L, "lea_L")                                  # CAPRI's v_nitrBalance(RUNR, "Leach")
    F = crop["F"]
    parts = {"a": P * RTn,
             "b": F * man_b,
             "c": P * (1 - GRn - e) * L,
             "d": F * (man_d - pv(1000.0 * float(lea.get("mtrade_y", 0.0) or 0.0)) * (1 - e)) * L,
             "e": crop["dep"] * (1 - N2On - e) * L,
             "f": crop["fix"] * (1 - e) * L,
             "g": crop["res"] * (1 - N2On - e) * L,
             "h": (catc_n * (1 - e) * L) if catc_n is not None else 0}
    tot = sum(parts.values())
    # (and, for the checks, F, term b's housing runoff and term d's manure N before F and L, t N)
    diag = {"F": F, "b_hous": F * man_h, "d_man": man_d}
    return tot * pv(float(lea["k"])), parts, L, diag
