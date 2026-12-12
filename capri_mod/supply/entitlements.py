"""CAPRI's endogenous entitlement limit (KNOWN_ISSUES K136): the CAP 2014-2020 ceilings of the simulation year
(scen/base_scenarios/CAP_2014_2020.gms) and the limit and cut of policy/def_endCut.gms, which supply_model.gms's
sumEntl_ and overShotEntl_ put in the regional model (l. 1885-1892; objective l. 4768):

    sumEntl = sum over the crop activities (MCACT) of their levels
    overshoot >= sumEntl - Limit,  overshoot >= 0
    objective - overshoot x Cut

Limit is the sum of the region's trend levels (DATA "LEVL" "TRD" of the simulation year: crop_trend_levels), Cut the member state's ceilings of the cut
schemes (dp_bps or DPBPS_SAPS, DPYOUNG, DPFIRHA, DPNATCO: dpEndCut) x 1000 / the sum of its regions' limits, EUR per
ha: a hectare beyond the trend area earns no area payment. ms_cuts gives it in CAPRI's money of the simulation year,
region_limit in the model's (over the year's money deflator, K174).

The ceilings, as CAPRI's chain computes them (data: tools/build/build_cap14_entitlements.py):
  1. the national ceiling of Regulation 1307/2013 Annex II, each BPS year without a value taking the year before's
     (CAP_2014_2020.gms l. 133-141);
  2. less the transfer to pillar 2: in the years with a transfer (up to the simulation year) the national ceiling x
     the percentage, the other years taking the year before's amount (cap_2013_2020_transfers.gms); the transfer from
     pillar 2 is zero, since del_policy.gms has deleted the pillar-2 ceilings it is a share of;
  3. the greening share (30%) and the young-farmer, redistributive and natural-constraint shares of that ceiling;
     the BPS ceiling the rest, after the coupled support (VCS, cotton) of the member state's regions (l. 300-355);
     the coupled ceilings from the base year on take the year before's where they have none (CAP_2013_2020_vcs.gms,
     CAP_2013_2020_cscs.gms);
  4. a simulation year after the BPS years takes each scheme's ceiling of the last year that has one
     (policy/def_policy.gms l. 54-64): BPS and greening from the last BPS year, the shares' payments from the last
     year of their tables (2020). The BPS ceiling of the years after 2020 is therefore not reduced by those payments,
     as in CAPRI (checked: the 2030 ceilings of every member state equal those of CAPRI's reference dataOut).
"""
from __future__ import annotations

from collections import defaultdict

from capri_mod.data.definitions import CAPRI_MEMBERS, capri_ms
from capri_mod.policy.equations.cap_2013_2020_transfers import (
    p_cap_2013_2020_transfers_dp_rd, p_cap_2013_2020_transfers_dp_rd_fill, p_premDataE_natCeilCAP14)
from capri_mod.policy.equations.cap_2013_2020_vcs import p_premDataE_CEILVAL
from capri_mod.policy.equations.cap_2014_2020 import (
    p_2013_1307_AnnexII, p_premDataE_DPGREEN_CEILVAL, p_premDataE_dp_bps_CEILVAL, p_premDataE_share_CEILVAL)
from capri_mod.policy.equations.def_endcut import p_entlLimit_cut, p_entlLimit_Limit
from capri_mod.supply import inputs as _inputs

#: the shares' payment schemes of the national ceiling (cap14_ceiling_shares.csv)
SHARE_SCHEMES = ("DPYOUNG", "DPFIRHA", "DPNATCO")
#: CAPRI's crop activities of the idled histosols (MCACT), by the model's histosol class (HISTOSOL_CLASSES)
HISTOSOL_CODES = {"crop": "IHISCR", "grass": "IHISGR"}


def _load(inp):
    nat = inp.csv("cap14_national_ceilings.csv", "policy")
    shares = inp.csv("cap14_ceiling_shares.csv", "policy")
    transfers = inp.csv("cap14_pillar_transfers.csv", "policy")
    coupled = inp.csv("cap14_coupled_ceilings.csv", "policy")
    st = inp.csv("cap14_settings.csv", "policy", keep_default_na=False)
    settings = defaultdict(dict)
    for r in st.itertuples(index=False):
        settings[r.item][r.key] = float(r.value)
    deducted = {str(c).strip().lower() for f in ("PSDPAY_vcs", "PSDPAY_cscs")
                for c in inp.csv(f"capri/{f}.csv", "codes", keep_default_na=False).code}
    return {"nat": nat, "shares": shares, "transfers": transfers, "coupled": coupled, "deducted": deducted,
            "settings": dict(settings)}


def data():
    """The run's CAP 2014-2020 inputs (capri_data/<base year>/policy/cap14_*.csv), read once per run."""
    return _inputs.current().cached("cap14_entitlements", _load)


def crop_trend_levels(year: int) -> dict:
    """{regional unit: {CAPRI crop activity (MCACT): trend level, 1000 ha}} of the simulation year, each region's limit
    their sum (def_endCut.gms): CAPRI's DATA "LEVL" "TRD" of its regional units (capri_mod/policy/mtr.py trend_levels,
    which holds all production activities' for the RD chain), read once per run and year."""
    def load(inp):
        from capri_mod.policy import mtr as _mtr
        mcact = set(inp.csv("capri/MCACT.csv", "codes", keep_default_na=False).code)
        levels = defaultdict(dict)
        for (region, activity), level in _mtr.trend_levels(year).items():
            if activity in mcact:
                levels[region][activity] = level
        return dict(levels)
    return _inputs.current().cached(f"cap14_crop_trend_levels_{int(year)}", load)


def _filled(values: dict, years, keep=(), fill=p_2013_1307_AnnexII) -> dict:
    """values {year: v} with each year of `years` (ascending) that has none taking the year before's, as GAMS's
    loop(y, p(y) $ (not p(y)) = p(y-1)); a present zero (a cell written EPS) is a value. The years in `keep` before
    the loop keep their values. fill: the statement's function (Annex II's, the transfers', the coupled ceilings')."""
    out = {y: v for y, v in values.items() if y in set(keep)}
    for y in years:
        v = fill(values.get(y), out.get(y - 1))
        if v is not None:
            out[y] = v
    return out


def ms_ceilings(year: int, d=None) -> dict:
    """{member state: {scheme: ceiling, million EUR}} of the simulation year: DPGREEN, the BPS ceiling (dp_bps, or
    DPBPS_SAPS in the single-area-payment member states) and the shares' schemes, CAPRI's chain (module docstring)."""
    d = data() if d is None else d
    st = d["settings"]
    bps_years = list(range(int(st["bps_years"]["first"]), int(st["bps_years"]["last"]) + 1))
    green = float(st["greening_share"]["MS"])
    saps = set(st.get("saps", {}))
    base = int(_inputs.base_year())

    # 1. Annex II, filled over the BPS years
    nat = {ms: _filled(dict(zip(g.year.astype(int), g.ceiling_meur.astype(float))), bps_years)
           for ms, g in d["nat"].groupby("ms")}

    # 2. the transfer to pillar 2 in its years (those of the table, up to the simulation year): the national ceiling
    #    x the percentage, a later year without a transfer taking the year before's amount
    tr = d["transfers"]
    t_years = sorted(y for y in set(tr.year.astype(int)) if y <= year)
    after = {}
    for ms, n in nat.items():
        rel = dict(zip(tr.year[tr.ms == ms].astype(int), tr.pct[tr.ms == ms].astype(float)))
        a = {y: p_cap_2013_2020_transfers_dp_rd(n.get(y, 0.0), rel[y]) for y in t_years if y in rel}
        a = _filled(a, range(min(t_years, default=year), year + 1), fill=p_cap_2013_2020_transfers_dp_rd_fill)
        after[ms] = {y: p_premDataE_natCeilCAP14(v, a.get(y, 0.0)) for y, v in n.items()}

    # 3. the coupled support of the member state's regions (map_rr: Luxembourg's in Belgium's), each scheme's
    #    ceiling from the base year on taking the year before's where it has none
    #    (the schemes of psdpay_vcs and psdpay_cscs: the complementary national payments in the same file are national
    #    money, not taken out, CAP_2014_2020.gms l. 178)
    cp = defaultdict(lambda: defaultdict(float))
    for (reg, _scheme), g in d["coupled"].groupby(["region", "scheme"]):
        if str(_scheme).strip().lower() not in d["deducted"]:
            continue
        v = dict(zip(g.year.astype(int), g.ceiling_meur.astype(float)))
        for y, x in _filled(v, range(base, year + 1), keep=[y for y in v if y < base], fill=p_premDataE_CEILVAL).items():
            cp[capri_ms(reg)][y] += x

    sh = defaultdict(dict)
    for r in d["shares"].itertuples(index=False):
        sh[(r.ms, r.scheme)][int(r.year)] = float(r.pct)

    out = {}
    for ms, n in after.items():
        per_year = defaultdict(dict)
        for y in bps_years:
            c = n.get(y, 0.0)
            per_year[y]["DPGREEN"] = p_premDataE_DPGREEN_CEILVAL(green, c)
            for s in SHARE_SCHEMES:
                per_year[y][s] = p_premDataE_share_CEILVAL(sh[(ms, s)].get(y, 0.0), c)
            rest = p_premDataE_dp_bps_CEILVAL(c, cp[ms].get(y, 0.0), per_year[y]["DPGREEN"],
                                              (per_year[y][s] for s in SHARE_SCHEMES))
            per_year[y]["DPBPS_SAPS" if ms in saps else "dp_bps"] = rest
        if year in per_year:
            out[ms] = {s: v for s, v in per_year[year].items() if v != 0.0}
            continue
        # 4. after the BPS years: each scheme's value of the last year that has one
        last = {}
        for y in sorted(per_year):
            for s, v in per_year[y].items():
                if v != 0.0 and y < year:
                    last[s] = v
        out[ms] = last
    return out


def ms_cuts(year: int, d=None) -> dict:
    """{member state: Cut, EUR per ha}: the member state's ceilings of the cut schemes (dpEndCut, those with a ceiling:
    PSDPAY_cutEndog) x 1000 / the sum of its regions' limits (p_entlLimit(MS, .., "cut")). The schemes share the
    limit, so their overshoots are equal and the region's objective loses overshoot x the sum of their cuts."""
    d = data() if d is None else d
    cut_schemes = {s.lower() for s in d["settings"].get("cut_scheme", {})}
    limits = defaultdict(float)
    for r, v in crop_trend_levels(year).items():
        limits[capri_ms(r)] += p_entlLimit_Limit(v.values())
    out = {}
    for ms, ceil in ms_ceilings(year, d).items():
        total = sum(v for s, v in ceil.items() if s.lower() in cut_schemes)
        if total > 0.0 and limits.get(ms, 0.0) > 0.0:
            out[ms] = p_entlLimit_cut(total, limits[ms])
    return out


def region_limit(region: str, acts, year: int):
    """CAPRI's entitlement limit of a regional unit in the model's columns: (Cut EUR/ha in the model's money, limit
    kha, columns), the columns the model activities that are CAPRI crop activities (MCACT, through their CAPRI codes).
    The limit is the sum of those activities' trend levels: CAPRI's crop activities the model does not have (ISET,
    GSET, TSET, FallGr) are held at their trend levels, which leave both sides of sumEntl_ (NECR, a model activity since
    27 November 2026, is fixed at its trend level, on both sides as before; the idled histosols,
    iHisCr and iHisGr, the caller adds as its histosol columns). None where the member state has no cut.
    The cut is CAPRI's (ms_cuts, in its money of the simulation year, the ceilings' nominal amounts as its objective
    takes them) over the year's money deflator (KNOWN_ISSUES K174): the model's objective is in base-year money, its
    premiums CAPRI's over the same deflator (K108; ES420000 2030 soft wheat: CAPRI's PRME 182.93 EUR/ha, the model's
    143.23), so that a hectare beyond the limit loses its area payment, as in CAPRI, and not 1.28 times it."""
    inp = _inputs.current()
    lev = crop_trend_levels(year).get(region)
    cut = inp.cached(f"cap14_cuts_{year}", lambda _i: ms_cuts(year)).get(capri_ms(region))
    if not lev or cut is None:
        return None
    cut = cut / _inputs.money_deflator(year, inp)
    cols, limit = [], 0.0
    for j, a in enumerate(acts):
        codes = [c for c in CAPRI_MEMBERS.get(a, (a,)) if c in lev]
        if codes:
            cols.append(j)
            limit += p_entlLimit_Limit(lev[c] for c in codes)
    return cut, limit, cols


def cal_dual(region: str, year: int):
    """The entitlement row's multiplier at the calibration point (EUR/ha, the model's money; KNOWN_ISSUES K259). CAPRI's
    calibration model m_capMod (supply/supply_model.gms l. 5447-5450, solved in supply/calibrate_supply.gms l. 135) takes
    the linear equation list, which holds the entitlement rows (supply/supply_model_e_list_linear.gms l. 80-81), and its
    activities' marginals are the PMP constants (supply/define_const_pmp_param.gms l. 61-62), so the multiplier its
    calibration took at the kink (eligible area = limit) is part of them; its reference reports it (D_sumEntl,
    cap14_entitlement_dual_<year>.csv, tools/build/build_entitlement_dual.py). None without the year's file; 0 for a
    region without a value."""
    inp = _inputs.current()

    def _load(i):
        t = i.csv(f"cap14_entitlement_dual_{int(year)}.csv", "policy", required=False, keep_default_na=False)
        return None if t is None else dict(zip(t.region, t.dual_eur_ha.astype(float)))
    tab = inp.cached(f"cap14_entitlement_dual_{int(year)}", _load)
    return None if tab is None else float(tab.get(region, 0.0))
