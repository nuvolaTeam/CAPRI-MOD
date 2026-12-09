"""CAPRI's rural development (pillar 2) payments of the year: policy/extend_rd_baseline.gms and policy/rd_logic.gms,
called from scen/Premiums/rd/define_second_pillar_baseline.gms in CAP_2014_2020.gms's chain. They turn the public
money of the rural development programmes (rd_budget.gdx: planned and spent per region, year and RDP measure) into
CAPRI premium declarations: the ceilings, rates per premium group and application types of the less-favoured-area
payment (DPRD_LFA), the Natura 2000 payment (DPRD_N2K) and the agri-environment payments by farm type (DPRD_AE1-8,
Sweden's DPRD_Se*), and the entitlement weights of the animals; policy.gms (declared.py) and prmcut.gms
(premium_cut.py) then make them premiums per activity.

extend_rd_baseline.gms (the total public money only, rdSpendPublic: CAPRI's ceilings use it alone):
  1. the planned money of a year without a plan is the year before's, up to the year after the simulation year;
  2. each NUTS 2 region's weight in its member state's money per measure in 2007-2013: its share of the spend (rule 1),
     else of the spend on the measure's policy shock in 2000-2006 (rule 3), else CAPRI's key for new measures (rule
     4), the weights rescaled to sum to one by member state;
  3. the planned money not spent in 2007-2013 is spread to the years without spend: a NUTS 2 region's own, then its
     NUTS 1 region's and its member state's by the weights;
  4. every year after 2013 is a NUTS 2 region's average spend of 2007-2013.
rd_logic.gms:
  5. the regions with RD money (member states, their NUTS 1 and 2 regions); the money summed up from NUTS 2 to NUTS 1 and
     the member states where these have none of their own;
  6. the ceiling of a scheme in a year: the spend on its measures in the year's programme (psDpay_RDP_rdMeasure), the
     plan where nothing is spent, EPS without money (so that a higher level's declaration does not reach the region);
     the agri-environment money split by farm type by FADN's agri-environment euros (ae_lfa_fes.gdx), else by
     FADN's hectares outside LFA without agri-environment, else by the regions' levels;
  7. the rates per hectare: LFA 250 EUR x the region's LFA share of each land cover (clueLandPartition.gdx), Natura
     2000 500 EUR x its N2K share (grassland's to the grazing animals, PGGRZE), agri-environment by farm type FADN's
     expected payment per hectare in and out of LFA by the region's LFA share (at most 2000); per level;
  8. the agri-environment entitlement weights of the animals: their livestock units (the heavy dairy cows, bulls and
     heifers half: extensification); Natura 2000's the livestock units of all animals in the member states and units
     (RS; a NUTS 1 region's animals keep weight 1 in step 9's scaling);
  9. each region's rates of a scheme scaled to pay 1.5 times its ceiling at the levels (at most 2000 EUR); prmcut then
     cuts them to the ceiling;
 10. Sweden's expert data for 2007 to the simulation year (rd_spend_2007_2013_se.gdx, 2004-2013 kept): its LFA,
     grazing, ley and extensification measures at 300 EUR/ha replace the agri-environment payments.
The year's values are then each item's last one up to the year (def_policy.gms); the years before it are deleted
(del_policy.gms).

The technology factors of the Natura 2000 and agri-environment payments (rd_logic.gms l. 235-244, 330-334, 392-393: T2
paid more than T1): rd_techn_factors, for the premium cut's p_technFactMod during a scenario's steps
(policy/premium_response.py; KNOWN_ISSUES K140, 3 December 2026); the premium of T1 less T2 itself is
techn_mix_2030.csv's prem_diff_share (capri_mod/supply/techn_mix.py), moved with the cut. Not here: the
mitigation measures of PSDPAY_RD (no RDP measure, so no ceiling); article 68's 2010 payments (rd_logic.gms l. 413-425,
schemes dp68*, not RD). The statements: capri_mod/policy/equations/extend_rd_baseline.py and rd_logic.py.
"""
from __future__ import annotations

from collections import defaultdict

# _nz, _num, _div, _gsum: GAMS's EPS arithmetic
from capri_mod.policy.equations.extend_rd_baseline import (  # noqa: F401
    _div, _gsum, _num, _nz, p_rdBudget_plan, p_rdBudget_spend, p_rdBudget_spend_from_above, p_rdSpendingPeriod_abs,
    p_rdSpendingPeriod_ave, p_rdSpendingPeriod_nobs, p_rdSpendingPeriod_rest, p_rdSpendingPeriod_weight,
    p_rdSpendingPeriod_weight_scaled, p_rdSpendingPeriod_weight_shock, p_rdSpendingPeriod_weight_sum)
from capri_mod.policy.equations import rd_logic as RL
from capri_mod.policy.premium_cut import EPS
from capri_mod.supply import inputs as _inputs

#: the constants and the animals of rd_logic.gms l. 259, 298-305, 369-390, assigned in rd_declarations' loops; the caps
#: and factors of its statements (2000 EUR, 1.5, 0.5) are in capri_mod/policy/equations/rd_logic.py
EXTENSIVE_ANIMALS = ("DCOH", "BULH", "HEIH")
AE_DEFAULT_RATE = 100.0       # EUR per ha where FADN has no agri-environment payment of the member state
SE_EXPERT_RATE = 300.0        # EUR per ha of Sweden's expert measures


def _load(inp):
    def csv(name, where="policy"):
        return inp.csv(name, where, keep_default_na=False)

    def one(name):
        return [str(c) for c in csv(f"capri/{name}.csv", "codes").code]

    mp = csv("capri/MAP_RR.csv", "codes")
    members = defaultdict(list)
    for r, m in zip(mp.region, mp.member):
        members[r].append(m)
    sets = csv("rd_sets.csv")
    lu = inp.csv("pipeline/captrd/dat/p_luunits.csv", "root", keep_default_na=False)
    return {
        "budget": csv("rd_budget.csv"), "years": csv("rd_programme_years.csv"),
        "scheme_measures": csv("rd_scheme_measures.csv"), "shock_measures": csv("rd_shock_measures.csv"),
        "keys": csv("rd_new_measure_keys.csv"), "land": csv("rd_land_partition.csv"), "fadn": csv("rd_fadn_ae.csv"),
        "sweden": csv("rd_sweden_expert.csv"), "settings": csv("rd_settings.csv"),
        "sets": {n: [(str(a), str(b)) for a, b in zip(g.a, g.b)] for n, g in sets.groupby("set")},
        "members": dict(members), "nuts0": one("NUTS0"), "srnuts1": set(one("SRNUTS1")),
        "srnuts2": set(one("SRNUTS2")), "srnuts2_ext": set(one("SRNUTS2_EXT")), "ms": one("MSAGG"),
        "nuts1a": set(one("NUTS1A")), "rd_schemes": one("PSDPAY_RD"), "ae_schemes": one("PSDPAY_AE"),
        "mcact": set(one("MCACT")),
        "lu": {str(a): float(v) for a, v in zip(lu.act, lu.value)}}


def data(inp=None) -> dict:
    """The RD chain's inputs (capri_data/<base year>/policy/rd_*.csv, build_rd_inputs.py; the region and scheme sets
    of codes/capri; the livestock units), read once per run."""
    inp = inp or _inputs.current()
    return inp.cached("rd_chain", _load)


# ------------------------------------------------------------------------------------------------------------------
# extend_rd_baseline.gms
# ------------------------------------------------------------------------------------------------------------------

def extend_budget(d: dict, target_year: int) -> dict:
    """The public RD money per (region, year, measure, "plan" or "spend") after extend_rd_baseline.gms (steps 1-4 of
    the module docstring), in million EUR; EPS where CAPRI's data or arithmetic gives EPS (a spend recorded as
    nothing)."""
    B = {}
    for r, y, m, ps, v, e in zip(d["budget"].region, d["budget"].year, d["budget"].measure, d["budget"].plan_spend,
                                 d["budget"].meur, d["budget"].eps):
        B[(str(r), int(y), str(m), str(ps))] = EPS if int(e) else float(v)
    rdp_years = defaultdict(list)
    for p, y in zip(d["years"].rdp, d["years"].year):
        rdp_years[str(p)].append(int(y))
    members = d["members"]
    nuts0 = d["nuts0"]
    in0 = {n: list(members.get(n, [])) for n in nuts0}
    runr = set(nuts0) | {r for n in nuts0 for r in in0[n] if r in d["srnuts1"] or r in d["srnuts2"]}
    measures = sorted({k[2] for k in B})
    years_all = sorted({k[1] for k in B})

    # 1. the plan carried forward to the year after the simulation year
    for y in range(max(2006, min(years_all) + 1), target_year + 2):
        for r in runr:
            for m in measures:
                v = p_rdBudget_plan(B.get((r, y, m, "plan")), B.get((r, y - 1, m, "plan")))
                if v is not None:
                    B[(r, y, m, "plan")] = v

    # the sums and counts per programme
    Sp, nobs = {}, {}
    for r in runr:
        for p, ys in rdp_years.items():
            for m in measures:
                for ps in ("plan", "spend"):
                    v = p_rdSpendingPeriod_abs(B.get((r, y, m, ps)) for y in ys)
                    if v is not None:
                        Sp[(r, p, m, ps)] = v
                n = p_rdSpendingPeriod_nobs(B.get((r, y, m, "spend")) for y in ys)
                if n:
                    nobs[(r, p, m)] = n

    ext = d["srnuts2_ext"]
    below = {n: [s for s in in0[n] if s in ext] for n in nuts0}
    p07, p00 = "RDP 2007-2013", "RDP 2000-2006"

    # 2. the weights. Rule 1: the member state's spend the sum of its NUTS 2 regions'; their shares
    for n in nuts0:
        for p in rdp_years:
            for m in measures:
                v = p_rdSpendingPeriod_abs(Sp.get((s, p, m, "spend")) for s in below[n])
                if v is not None:
                    Sp[(n, p, m, "spend")] = v
                else:
                    Sp.pop((n, p, m, "spend"), None)
    W = {}
    for n in nuts0:
        for m in measures:
            tot = _num(Sp.get((n, p07, m, "spend")))
            if tot > 0:
                for s in below[n]:
                    v = p_rdSpendingPeriod_weight(Sp.get((s, p07, m, "spend")), tot)
                    if v is not None:
                        W[(s, m)] = v
    # rules 3 and 4, by member state and policy shock, where a region has no weight (EPS is one)
    shock_m = defaultdict(lambda: defaultdict(set))
    for sh, p, m in zip(d["shock_measures"].shock, d["shock_measures"].rdp, d["shock_measures"].measure):
        shock_m[str(sh)][str(p)].add(str(m))
    key = {(str(r), str(sh)): float(v) for r, sh, v in zip(d["keys"].region, d["keys"].shock, d["keys"].share)}
    for n in nuts0:
        for sh, by_p in shock_m.items():
            old = by_p.get(p00, set())
            tot = _gsum(Sp.get((n, p00, m1, "spend")) for m1 in old)
            for s in below[n]:
                for m in old & set(measures):
                    if _nz(W.get((s, m))):
                        continue
                    num = _gsum(Sp.get((s, p00, m1, "spend")) for m1 in old) if _nz(tot) else None
                    v = p_rdSpendingPeriod_weight_shock(num, tot, key.get((s, sh)), f"{n} {sh}")
                    if v is not None:
                        W[(s, m)] = v
    # rescaled by member state; the member state keeps the sum before the rescaling (CAPRI's p_rdSpendingPeriod)
    Wsum = {}
    for n in nuts0:
        for m in measures:
            t = p_rdSpendingPeriod_weight_sum(W.get((s, m)) for s in below[n])
            if t is None:
                continue
            Wsum[(n, m)] = t
            if t != EPS:
                for s in below[n]:
                    if (s, m) in W:
                        W[(s, m)] = p_rdSpendingPeriod_weight_scaled(W[(s, m)], t)

    # 3. the money not spent in 2007-2013, spread over its years without spend (CAPRI writes their number "7 - nobs")
    y07 = rdp_years[p07]
    YEARS_OF_RDP = len(y07)

    def rest(r, m):
        return p_rdSpendingPeriod_rest(Sp.get((r, p07, m, "plan")), Sp.get((r, p07, m, "spend")))

    def nob(r, m):
        return nobs.get((r, p07, m), 0)

    for s in ext:
        for m in measures:
            rs = rest(s, m)
            if _nz(W.get((s, m))) and rs and nob(s, m) < YEARS_OF_RDP:
                for y in y07:
                    if _num(B.get((s, y, m, "spend"))) == 0:
                        B[(s, y, m, "spend")] = p_rdBudget_spend(rs, nob(s, m), YEARS_OF_RDP)
    n1s = sorted(r for r in d["srnuts1"] if any(r in in0[n] for n in nuts0)
                 and _num(_gsum(Sp.get((r, p07, m, "plan")) for m in measures)))
    ms_with_plan = [n for n in nuts0 if _num(_gsum(Sp.get((n, p07, m, "plan")) for m in measures))]
    for parents, own_nobs in ((n1s, False), (ms_with_plan, True)):
        for r in parents:
            sub = [s for s in members.get(r, []) if s in ext]
            for m in measures:
                if not _nz(Sp.get((r, p07, m, "spend"))):
                    v = p_rdSpendingPeriod_abs(Sp.get((s, p07, m, "spend")) for s in sub)
                    if v is not None:
                        Sp[(r, p07, m, "spend")] = v
                rs = rest(r, m)
                if not _nz(Wsum.get((r, m))):
                    v = p_rdSpendingPeriod_weight_sum(W.get((s, m)) for s in sub)
                    if v is not None:
                        Wsum[(r, m)] = v
                wr = _num(Wsum.get((r, m)))
                if not rs:
                    continue
                for s in sub:
                    ws = _num(W.get((s, m)))
                    if ws <= 0 or (nob(r, m) if own_nobs else nob(s, m)) >= YEARS_OF_RDP:
                        continue
                    for y in y07:
                        if _num(B.get((s, y, m, "spend"))) == 0:
                            B[(s, y, m, "spend")] = p_rdBudget_spend_from_above(rs, ws, wr, nob(s, m), YEARS_OF_RDP)

    # 4. after 2013: the NUTS 2 regions' average spend of 2007-2013
    s2 = [s for n in nuts0 for s in in0[n] if s in d["srnuts2"]]
    for s in s2:
        for m in measures:
            tot = p_rdSpendingPeriod_abs(B.get((s, y, m, "spend")) for y in y07)
            ave = p_rdSpendingPeriod_ave(tot, len(y07))
            for y in range(2014, target_year + 2):
                if ave is not None:
                    B[(s, y, m, "spend")] = ave
                else:
                    B.pop((s, y, m, "spend"), None)
    return B


# ------------------------------------------------------------------------------------------------------------------
# rd_logic.gms
# ------------------------------------------------------------------------------------------------------------------

def rd_declarations(levels: dict, year: int, groups: dict, d: dict = None, budget: dict = None,
                    base_weights: dict = None) -> dict:
    """The RD schemes' declarations of the year (steps 5-10 of the module docstring and def_policy.gms's fill):
    {"declarations": {(region, scheme): {"rates": {group: EUR}, "APPTYPE": "perLevl"}}, "ceilings": {(region,
    scheme): {"CEILVAL": million EUR or EPS}}, "entl_weight": {(region, activity, scheme): weight}}. The weights are
    those of the chain after rd_logic (the restart file's with rd_logic's own): they scale its rates and serve the
    base-year pass of calc_mtr_top.gms, but CAP_2014_2020.gms l. 77 kills them before the year's policy.gms, where
    every weight is 1.

    levels   {(unit, activity): level}, DATA(..., "LEVL", "Y") of the regional units at the time the chain runs (the
             NUTS 1 regions' and member states' are their sums)
    groups   {premium group: [activities]} (PSG_TO_A after the chain's redefinitions, cap14_premiums.data())
    budget   extend_budget's output (computed here when not given)
    base_weights the entitlement weights the chain starts from (sim_ini's p_EntlWght1, cap14_premiums.
             entitlement_weights()): rd_logic writes its own over them"""
    d = d or data()
    B = budget if budget is not None else extend_budget(d, year)
    members = d["members"]
    rdp_of = defaultdict(list)
    for p, y in zip(d["years"].rdp, d["years"].year):
        rdp_of[int(y)].append(str(p))
    rd_years = sorted(rdp_of)
    measures_of = defaultdict(lambda: defaultdict(set))
    for s, p, m in zip(d["scheme_measures"].scheme, d["scheme_measures"].rdp, d["scheme_measures"].measure):
        measures_of[str(s)][str(p)].add(str(m))
    sets = d["sets"]
    ae_tf8 = defaultdict(list)
    for s, t in sets.get("dpae_tf8", []):
        ae_tf8[s].append(t)
    pg_tf8 = defaultdict(list)
    for g, t in sets.get("psgroup_tf8", []):
        pg_tf8[t].append(g)
    tf8_lc = defaultdict(list)
    for t, lc in sets.get("tf8_lc", []):
        tf8_lc[t].append(lc)
    rdmax = {str(k): float(v) for i, k, v in zip(d["settings"].item, d["settings"].key, d["settings"].value)
             if i == "rd_max"}
    lu = d["lu"]
    ae = [s for s in d["ae_schemes"] if s in ae_tf8]
    rd_schemes = d["rd_schemes"]

    # 5. the regions with RD money (rd_logic.gms l. 50-61: rdMS, runr, rdYear) and their money summed up where they
    # have none (rd_logic.gms l. 66-68, 73-75)
    money = defaultdict(float)
    for (r, y, m, ps), v in B.items():
        if v:
            money[r] += 1
    rd_ms = [m for m in d["ms"] if any(money.get(r) for r in members.get(m, []) + [m])]
    runr = set(rd_ms)
    for m in rd_ms:
        runr |= {r for r in members.get(m, []) if r in d["srnuts1"] or r in d["srnuts2"]}
    B = dict(B)
    keys = {(m, ps) for (_, _, m, ps) in B}
    for y in rd_years:
        for r in sorted(runr & d["srnuts1"]):
            sub = [s for s in members.get(r, []) if s in d["srnuts2"] and s in runr]
            for m, ps in keys:
                v = RL.p_rdBudget_SRNUTS1(B.get((r, y, m, ps)), (B.get((s, y, m, ps)) for s in sub))
                if v is not None:
                    B[(r, y, m, ps)] = v
        for r in rd_ms:
            sub = [s for s in members.get(r, []) if s in d["srnuts1"] and s in runr]
            for m, ps in keys:
                v = RL.p_rdBudget_MS(B.get((r, y, m, ps)), (B.get((s, y, m, ps)) for s in sub))
                if v is not None:
                    B[(r, y, m, ps)] = v

    # the land partition summed to NUTS 1 and the member states (rd_logic.gms l. 96-97, 103-104), then the policy
    # areas' shares of each land cover (rd_logic.gms l. 108-109)
    LP = defaultdict(float)
    for r, lc, t, v in zip(d["land"].region, d["land"].land_cover, d["land"].area_type, d["land"].kha):
        LP[(str(r), str(lc), str(t))] = float(v)
    lcs = {(lc, t) for (_, lc, t) in LP}
    rd_ms_set = set(rd_ms)
    for r in sorted(runr & d["srnuts1"]) + rd_ms:
        sub = [s for s in members.get(r, []) if s in d["srnuts2"]]
        lp_sum = RL.p_landPartition_MS if r in rd_ms_set else RL.p_landPartition_SRNUTS1
        for lc, t in lcs:
            v = lp_sum(LP.get((s, lc, t), 0.0) for s in sub)
            if v:
                LP[(r, lc, t)] = v
            else:
                LP.pop((r, lc, t), None)
    share = {}
    for (r, lc, t), v in LP.items():
        if r in runr and t != "Total":
            x = RL.p_landPartition_share(v, LP.get((r, lc, "Total")))
            if x is not None:
                share[(r, lc, t)] = x

    # the levels of the regions run: the units', the NUTS 1 regions' and member states' sums
    # (rd_logic.gms l. 99-100)
    lev = defaultdict(float)
    for (u, a), v in levels.items():
        lev[(u, a)] += v
    acts = {a for _, a in levels}
    for r in sorted(runr):
        if (r in d["nuts1a"] or r in d["ms"]) and not any((r, a) in levels for a in acts):
            sub = [s for s in members.get(r, []) if s in d["srnuts2"]]
            for a in acts:
                v = RL.DATA_LEVL_nuts1a(levels.get((s, a), 0.0) for s in sub)
                if v:
                    lev[(r, a)] = v

    # FADN completed (rd_logic.gms l. 117-124): Belgium-Luxembourg (BL400000 Luxembourg's copy), the totals over the farm
    # types and over in / out of LFA
    F = defaultdict(float)
    for ms, t, lfa, aes, unit, v in zip(d["fadn"].ms, d["fadn"].farm_type, d["fadn"].lfa, d["fadn"].ae,
                                       d["fadn"].unit, d["fadn"].value):
        F[(str(ms), str(t), str(lfa), str(aes), str(unit))] = float(v)
    for k in [k for k in F if k[0] in ("BE000000", "LU000000")]:
        c = k[1:]
        if ("BL000000",) + c not in F:
            F[("BL000000",) + c] = RL.p_fadn_BL000000(F.get(("BE000000",) + c, 0.0), F.get(("LU000000",) + c, 0.0))
        if k[0] == "LU000000":
            F[("BL400000",) + c] = F[k]
    regions_f = {k[0] for k in F}
    tf8 = sorted({k[1] for k in F if k[1] != "Total"})
    for r in regions_f:
        for lfa in ("LFA", "NoLFA"):
            for aes in ("AE", "NoAE"):
                for unit in ("Ha", "EUR"):
                    v = RL.p_fadn_Total(F.get((r, t, lfa, aes, unit), 0.0) for t in tf8)
                    if v:
                        F[(r, "Total", lfa, aes, unit)] = v
        for t in tf8 + ["Total"]:
            for aes in ("AE", "NoAE"):
                for unit in ("Ha", "EUR"):
                    v = RL.p_fadn_Tot(F.get((r, t, "LFA", aes, unit), 0.0), F.get((r, t, "NoLFA", aes, unit), 0.0))
                    if v:
                        F[(r, t, "Tot", aes, unit)] = v

    def in_ms(ms):
        return [r for r in members.get(ms, []) if r in runr]

    mcact = d["mcact"]

    def crop_level(r, tfs):
        return sum(lev.get((r, a), 0.0) for t in tfs for g in pg_tf8.get(t, []) for a in groups.get(g, [])
                   if a in mcact)

    # the agri-environment payments' expected rate per ha in and out of LFA (FADN, rd_logic.gms l. 255-256; 100 EUR
    # without any, rd_logic.gms l. 258-260)
    ae_lfa = {}
    for ms in rd_ms:
        for t in tf8 + ["Total"]:
            for lfa in ("LFA", "NoLFA", "Tot"):
                v = RL.p_aeLfa(F.get((ms, t, lfa, "AE", "EUR"), 0.0), F.get((ms, t, lfa, "AE", "Ha"), 0.0),
                               F.get((ms, t, lfa, "NoAE", "Ha"), 0.0))
                if v is not None:
                    ae_lfa[(ms, t, lfa)] = v
        if not any(k[0] == ms for k in ae_lfa):
            for t in tf8 + ["Total"]:
                for lfa in ("LFA", "NoLFA", "Tot"):
                    ae_lfa[(ms, t, lfa)] = AE_DEFAULT_RATE

    # 6-7 per year: P[y] {(region, scheme, item): value}, item CEILVAL, APPTYPE or a premium group
    P = {}
    for y in rd_years:
        ceil = {}
        for r in runr:
            for s in rd_schemes:
                v = RL.p_premDataE_ceilval([(B.get((r, y, m, "spend")), B.get((r, y, m, "plan")))
                                            for p in rdp_of[y] for m in measures_of.get(s, {}).get(p, ())])
                if v is not None:
                    ceil[(r, s)] = v
        # the agri-environment money split by farm type: FADN's euros (rd_logic.gms l. 155-159), else its hectares
        # (rd_logic.gms l. 166-172), else the levels (rd_logic.gms l. 178-186)
        for ms in rd_ms:
            tot = F.get((ms, "Total", "Tot", "AE", "EUR"), 0.0)
            if tot:
                for s in ae:
                    eur = sum(F.get((ms, t, "Tot", "AE", "EUR"), 0.0) for t in ae_tf8[s])
                    for r in in_ms(ms):
                        if (r, s) in ceil:
                            ceil[(r, s)] = RL.p_premDataE_ceilval_ae_fadn(ceil[(r, s)], eur, tot)
            if sum(F.get((ms, t, "Tot", "AE", "EUR"), 0.0) for t in tf8 + ["Total"]) == 0:
                ha_any = sum(F.get((ms, t, "NoLFA", "NoAE", "Ha"), 0.0) for t in tf8 + ["Total"])
                ha_all = sum(F.get((ms, t, "NoLFA", "NoAE", "Ha"), 0.0) for t in tf8)
                if ha_any:
                    for s in d["ae_schemes"]:
                        ha = sum(F.get((ms, t, "NoLFA", "NoAE", "Ha"), 0.0) for t in ae_tf8.get(s, []))
                        for r in in_ms(ms):
                            if ceil.get((r, s)) is not None:
                                ceil[(r, s)] = RL.p_premDataE_ceilval_ae_area(ceil[(r, s)], ha, ha_all)
                if sum(F.get((ms, t, "Tot", "AE", "EUR"), 0.0) + F.get((ms, t, "NoLFA", "NoAE", "Ha"), 0.0)
                       for t in tf8 + ["Total"]) == 0:
                    for r in in_ms(ms):
                        tot_l = crop_level(r, tf8)
                        if tot_l:
                            for s in d["ae_schemes"]:
                                if ceil.get((r, s)) is not None:
                                    ceil[(r, s)] = RL.p_premDataE_ceilval_ae_levels(
                                        ceil[(r, s)], crop_level(r, ae_tf8.get(s, [])), tot_l)
        Py = {}
        for (r, s), v in ceil.items():
            if v is not None:
                Py[(r, s, "CEILVAL")] = v
        # LFA (rd_logic.gms l. 208-212) and Natura 2000 (rd_logic.gms l. 225-230, 246-247)
        for r in runr:
            if _nz(Py.get((r, "DPRD_LFA", "CEILVAL"))):
                for lc in ("PGANNC", "PGGRAS", "PGPERM"):
                    v = RL.p_premDataE_DPRD_LFA(rdmax["LFA"], share.get((r, lc, "LFA"), 0.0))
                    if v is not None:
                        Py[(r, "DPRD_LFA", lc)] = v
                Py[(r, "DPRD_LFA", "APPTYPE")] = "perLevl"
            if _nz(Py.get((r, "DPRD_N2K", "CEILVAL"))):
                for lc in ("PGANNC", "PGPERM"):
                    v = RL.p_premDataE_DPRD_N2K(rdmax["N2K"], share.get((r, lc, "N2K"), 0.0))
                    if v is not None:
                        Py[(r, "DPRD_N2K", lc)] = v
                v = RL.p_premDataE_DPRD_N2K_PGGRZE(rdmax["N2K"], share.get((r, "PGGRAS", "N2K"), 0.0))
                if v is not None:
                    Py[(r, "DPRD_N2K", "PGGRZE")] = v
                Py[(r, "DPRD_N2K", "APPTYPE")] = "perLevl"
        # agri-environment by farm type (rd_logic.gms l. 265-278)
        for ms in rd_ms:
            for s in ae:
                for t in ae_tf8[s]:
                    if not (ae_lfa.get((ms, t, "LFA")) or ae_lfa.get((ms, t, "NoLFA"))):
                        continue
                    for r in in_ms(ms):
                        if not _nz(Py.get((r, s, "CEILVAL"))):
                            continue
                        v = RL.p_premDataE_ae([share.get((r, lc, "LFA"), 0.0) for lc in tf8_lc.get(t, [])],
                                              ae_lfa.get((ms, t, "LFA"), 0.0), ae_lfa.get((ms, t, "NoLFA"), 0.0))
                        for g in pg_tf8.get(t, []):
                            if v:
                                Py[(r, s, g)] = v
        for r in runr:
            for s in d["ae_schemes"]:
                if _nz(Py.get((r, s, "CEILVAL"))):
                    Py[(r, s, "APPTYPE")] = "perLevl"
        P[y] = Py

    # 8. the entitlement weights, over the restart file's (CAPRI does not reset p_entlWght1): Natura 2000 the
    # livestock units of every animal in the supply model's regions (rd_logic.gms l. 232; RS: the member states and
    # units, not NUTS 1); agri-environment those of the animals of a group with a rate in any year (rd_logic.gms
    # l. 292-294), the heavy dairy cows, bulls and heifers half (rd_logic.gms l. 298-305)
    W1 = dict(base_weights or {})
    for r in set(d["ms"]) | d["srnuts2"]:
        for a, v in lu.items():
            if v:
                W1[(r, a, "DPRD_N2K")] = v
    for (r, s, g), v in [(k, v) for y in rd_years for k, v in P[y].items()]:
        if s in d["ae_schemes"] and g.startswith("PG") and _nz(v) and r in runr:
            for a in groups.get(g, []):
                if a in lu and lu[a]:
                    W1[(r, a, s)] = lu[a]
    for k in list(W1):
        if k[2] in d["ae_schemes"] and k[1] in EXTENSIVE_ANIMALS and k[0] in runr and _nz(W1[k]):
            W1[k] = RL.p_entlWght1_heavy(W1[k])

    # 9. the rates scaled to pay 1.5 times the ceiling at the levels (rd_logic.gms l. 309-319)
    for y in rd_years:
        Py = P[y]
        by_rs = defaultdict(dict)
        for (r, s, g), v in Py.items():
            if g not in ("CEILVAL", "APPTYPE") and s in rd_schemes:
                by_rs[(r, s)][g] = v
        for (r, s), rr in by_rs.items():
            c = Py.get((r, s, "CEILVAL"))
            f = 0.0
            if r in runr and _nz(c):
                terms = []
                for g, v in rr.items():
                    if not _nz(v):
                        continue
                    for a in groups.get(g, []):
                        lv = lev.get((r, a), 0.0)
                        if lv:
                            terms.append((lv, W1.get((r, a, s)), v))
                f = RL.p_scaleRdPpePay(c, RL.p_scaleRdPpePay_sum(terms))
            for g, v in rr.items():
                x = RL.p_premDataE_scaled(v, f)
                if x is not None:
                    Py[(r, s, g)] = x
                else:
                    Py.pop((r, s, g), None)

    # 10. Sweden's expert data from 2007 to the simulation year (rd_logic.gms l. 351-356; its years from 2014 not
    # trusted, set to zero: rd_logic.gms l. 359): the agri-environment payments and the LFA rates removed
    # (rd_logic.gms l. 362-367), the expert schemes' rates (rd_logic.gms l. 369-390), application types
    # (rd_logic.gms l. 397-400) and the copy to p_premDataE (rd_logic.gms l. 404-406)
    se_regions = {"SE000000"} | {s for s in members.get("SE000000", []) if s in d["srnuts2"]}
    se = defaultdict(dict)
    for r, yy, s, v in zip(d["sweden"].region, d["sweden"].year, d["sweden"].scheme, d["sweden"].ceiling_meur):
        if int(yy) < 2014 and float(v):
            se[(str(r), int(yy))][str(s)] = float(v)
    expert_rates = {"DPRD_LFA": ("PGGRAS", "PGSILA"), "DPRD_SeBete": ("PGGRAS",), "DPRD_SeVall": ("PGSILA",),
                    "DPRD_SeExte": ("PGFRM",)}
    for y in rd_years:
        if not 2007 <= y <= year:
            continue
        Py = P[y]
        for k in [k for k in Py if k[0] in se_regions]:
            r, s, it = k
            if s in d["ae_schemes"]:
                if it == "CEILVAL" and _nz(Py[k]):
                    Py[k] = EPS
                elif it != "CEILVAL":
                    del Py[k]
            elif s == "DPRD_LFA" and it not in ("CEILVAL", "APPTYPE") and _nz(Py[k]):
                Py[k] = EPS
        for r in se_regions:
            for s, c in se.get((r, y), {}).items():
                Py[(r, s, "CEILVAL")] = c
                Py[(r, s, "APPTYPE")] = "perLevl"
                for g in expert_rates.get(s, ()):
                    Py[(r, s, g)] = SE_EXPERT_RATE

    # def_policy.gms l. 57-62: each item its last nonzero value (EPS counts) up to the year (the rule of
    # capri_mod/policy/equations/def_policy.py's p_premDataE_last, applied in the loop over the records);
    # del_policy.gms deletes the rest
    items = {}
    for y in rd_years:
        if y <= year:
            for k, v in P[y].items():
                if _nz(v):
                    items[k] = v
    decl, ceilings = {}, {}
    for (r, s, it), v in items.items():
        x = decl.setdefault((r, s), {"rates": {}})
        if it == "CEILVAL":
            ceilings[(r, s)] = {"CEILVAL": v}
        elif it == "APPTYPE":
            x["APPTYPE"] = v
        else:
            x["rates"][it] = v
    return {"declarations": decl, "ceilings": ceilings, "entl_weight": W1}


def rd_techn_factors(units, groups: dict, techn_acts, d: dict = None) -> dict:
    """{(unit, CAPRI activity, scheme): (factor T1, factor T2)}: the rural development payments' technology factors
    (rd_logic.gms l. 235-244, 330-334, 392-393; capri_mod/policy/equations/rd_logic.py): Natura 2000 +-1 on the
    activities of the agricultural land-cover groups (lcAgri: the land-cover groups of tf8_lc, PSG_TO_A from groups),
    the agri-environment schemes (PSDPAY_AE) +-0.5, Sweden's extensification DPRD_SeExte +-1/3 in Sweden's RD regions
    (the member state and its regions: rserun), each where the activity has the variants. techn_acts: the CAPRI
    activities with a T1 / T2 variant whose split moves (the model's technology mix columns, supply.crop_technologies;
    an activity without one keeps CAPRI's calibration shares 1/2, at which every factor's p_technFactMod is 0, the
    factors being symmetric). For prmcut's p_technFactMod (premium_cut.premiums' techn)."""
    from capri_mod.data.definitions import capri_ms
    d = d or data()
    lc = {b for a, b in d["sets"].get("tf8_lc", ())}
    in_lc = {a for g in lc for a in (groups.get(g) or ())}
    techn_acts = set(techn_acts)
    se = {"SE000000"} | set(d["members"].get("SE000000", []))
    out = {}
    for u in units:
        for a in techn_acts:
            f = (RL.p_technFact_DPRD_N2K("T1", True, a in in_lc, a), RL.p_technFact_DPRD_N2K("T2", True, a in in_lc, a))
            if f[0] is not None:
                out[(u, a, "DPRD_N2K")] = f
            for s in d["ae_schemes"]:
                if s == "DPRD_SeExte" and (u in se or capri_ms(u) == "SE000000"):
                    f = (RL.p_technFact_DPRD_SeExte("T1", True), RL.p_technFact_DPRD_SeExte("T2", True))
                else:
                    f = (RL.p_technFact_psdpay_ae("T1", True, a), RL.p_technFact_psdpay_ae("T2", True, a))
                if f[0] is not None:
                    out[(u, a, s)] = f
    return out
