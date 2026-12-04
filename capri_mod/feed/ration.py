"""EU ration choice — CAPRI's feed PMP, per region and animal (docs/FEED_RATION.md).

For each region and animal activity the ration per head (kg of each feed group
per year) solves

    min  sum_f (p_f + CNST_f) x_f + 1/2 SLOP_f x_f^2
    s.t. energy  e.x  >= E          protein  cp.x >= P
         DMIN <= dm.x <= DMAX       x >= 0

at the current feed prices p, as in CAPRI's supply models (REQSN_/REQSE_,
MINSHR_/MAXSHR_; feed PMP in pmp_terms/define_const_pmp_param.gms, Part I).

Calibration, so the OBSERVED base ration is exactly optimal at base prices:
  * requirements trimmed to the data (CAPRI p_trimFeed): each bound is widened
    just enough to contain the base ration;
  * SLOP_f = (1/|eps_f|) x max(p_f, 10% of the cereal price) / x_ref_f, with
    CAPRI's assumed feed elasticities (supply/pmp_elas.gms): fodder and cereals
    -10, protein-rich -5, other -1, energy-rich, milk feeds and straw -0.5.
    x_ref_f = the base feeding. (CAPRI: at least 10% of the sector's dry-matter
    share - identical for feeds with >= 10% of dry matter; REGISTERED.)
  * CNST_f from the first-order conditions at base with nutrient shadow prices
    lambda >= 0 fitted to the feed prices (non-negative least squares over the
    constraints that bind at base) - standing in for the duals of CAPRI's
    calibration step (REGISTERED).
Feeds with no assumed elasticity in CAPRI (FRMI, FPRI, FENI) have no PMP term
there; here they are held at their base quantity.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from capri_mod.params import param_table
from capri_mod.data.definitions import capri_ms
from capri_mod.tableio import read_input
from capri_mod.data.inputs import base_year as _base_year, market_year as _market_year   # K52f
from capri_mod.supply.equations.define_const_pmp_param import p_pmpFeedInpCoeff_SLOP
from capri_mod.supply.equations.prep_cal import p_ordFeed, REQSE_M
from capri_mod.data.definitions import capri_set
from capri_mod.settings import current as _settings

#: the herd table's column (2017/supply/animal_numbers.csv, CAPRI's herd codes) a model animal is looked up under in
#: _contexts, as before the renames of 4 December 2026: under the model's former names, so the sows find CAPRI's PIGS
#: and the laying hens and poultry for fattening (LAYS, BROI before), like the heifers (HFRS; CAPRI's HEIF), find no
#: column and count 0 (KNOWN_ISSUES K254: to be looked up through loaders.HERD_ALIASES, a change of results of its own)
_HERD_COL_AS_BEFORE = {"SOWS": "PIGS", "HENS": "LAYS", "POUF": "BROI"}

#: CAPRI supply/pmp_elas.gms: FODDI (incl. straw, overridden) and named feeds
FEED_ELAS = {"FGRA": -10.0, "FMAI": -10.0, "FOFA": -10.0, "FROO": -10.0, "FCOM": -10.0,
             "FSGM": -10.0, "FCER": -10.0, "FPRO": -5.0, "FOTH": -1.0, "FENE": -0.5,
             "FMIL": -0.5, "FSTR": -0.5}
#: CAPRI's FIXED feed-share rules on a DRY-MATTER basis (feed/req_or_man_fnc.gms,
#: 'Define maximum and minimum share of feed stuffs'), mapped to model animals:
#: (min, max) share of each feed's dry matter in the CURRENT total intake.
#: Ruminants: protein <= 0.3, energy-rich <= 0.1; dairy cows, fattening bulls,
#: calves: cereals >= 0.2, protein >= 0.1; heifers cereals and protein >= 0.05;
#: suckler cows cereals >= 0.05; non-ruminants: cereals >= 0.6, protein <= 0.2
#: (sows 0.3, fattening pigs 0.2: SOWS = sows and PIGF = fattening since the pig split), energy-rich
#: 0.05-0.15, no fodder; other feeds >= 0.005 (0.001 sheep, suckler cows).
#: CAPRI's data-driven rules are applied in share_rules through ctx: the maximum 'other' feed share from the
#: member state's feed balance (foth_max) and the minimum fibre-rich shares from the region's fodder energy
#: shares (fibre_share x _FIBRE_FACTOR).
_RUMI = ("DCOW", "SCOW", "BULF", "HFRS", "CALV", "SHGM", "SHGF")
_NRUMI = ("SOWS", "PIGF", "POUF", "HENS")
_FODDI = ("FGRA", "FMAI", "FOFA", "FROO", "FCOM", "FSGM", "FSTR")


_FIBRE = ("FOFA", "FGRA", "FMAI")              # CAPRI fibreRichFeed (without straw)
#: CAPRI factor x regional fodder-energy share = minimum share of each fibre feed;
#: the model's calves (raising + fattening: 0.4 / 0.2) and sheep and goats
#: (milk + fattening: 0.8 / 0.5) take the mean factor (REGISTERED)
_FIBRE_FACTOR = param_table("FIBRE_FACTOR")


def share_rules(act: str, ctx: dict | None = None) -> dict:
    """feed -> (min share, max share) of dry matter in the current total intake.

    CAPRI feed/req_or_man_fnc.gms, 'Define maximum and minimum share of feed
    stuffs'. ``ctx`` carries the data-driven inputs: 'fibre_share' (feed ->
    share of the region's fodder energy supply), 'straw' (straw produced),
    'foth_max' (member-state rule for other feeds).
    """
    ctx = ctx or {}
    r = {}
    def setr(f, lo=None, hi=None):
        a, b = r.get(f, (0.0, 1.0))
        r[f] = (a if lo is None else lo, b if hi is None else hi)
    if act in _RUMI:
        setr("FPRO", hi=0.3); setr("FENE", hi=0.1)
    if act in _NRUMI:
        # CAPRI: 0.2 for monogastrics, 0.3 for sows (SOWS, since the pig split)
        setr("FPRO", hi=0.3 if act == "SOWS" else 0.2); setr("FCER", lo=0.6); setr("FENE", lo=0.05, hi=0.15)
        for f in _FODDI:
            setr(f, hi=0.0)
    if act in ("DCOW", "BULF", "CALV"):
        setr("FCER", lo=0.20); setr("FPRO", lo=0.10)
    if act == "HFRS":
        setr("FCER", lo=0.05); setr("FPRO", lo=0.05)
    if act == "SCOW":
        setr("FCER", lo=0.05)
    setr("FOTH", lo=0.001 if act in ("SHGM", "SHGF", "SCOW") else 0.005)
    # --- data-driven rules
    fs = ctx.get("fibre_share") or {}
    if act in _FIBRE_FACTOR and fs:
        for f in _FIBRE:
            if fs.get(f, 0.0) > 0:
                setr(f, lo=_FIBRE_FACTOR[act] * fs[f])
    if act in _RUMI and ctx.get("straw"):
        setr("FSTR", lo=0.01, hi=0.05)
    if act in ("SHGM", "SHGF"):
        for f in ("FCER", "FPRO", "FENE", "FOTH", "FMIL", "FROO", "FSTR", "FCOM"):
            a, b = r.get(f, (0.0, 1.0)); r[f] = (a, min(b, 0.20))
    if act == "CALV":
        setr("FMIL", lo=0.05); setr("FCOM", lo=0.10, hi=1.0)
    elif act in ("BULF", "HFRS"):
        setr("FCOM", hi=0.01)
    elif act in ("DCOW", "SCOW"):
        setr("FCOM", hi=0.0)
    if act not in ("SHGM", "SHGF"):
        setr("FSGM", hi=0.0)
    fm = ctx.get("foth_max")
    if fm:
        setr("FOTH", hi=min(1.0, fm * (2.0 if act in _RUMI else 1.0)))
    return r


#: feed groups whose price follows the market: CAPRI's tradable bulks (FEED_TRD)
MARKET_FEEDS = ("FCER", "FPRO", "FENE", "FOTH", "FMIL")
#: CAPRI's feeds and fodders in its set order (sim_ini_21730's FEED and FODDI, capri_data/codes/capri), the order of
#: its calibration's choice of the free feeds (supply/prep_cal.gms l. 195-243; p_ordFeed)
CAPRI_FEED, CAPRI_FODDI = capri_set("FEED"), capri_set("FODDI")


def _nnls(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Small non-negative least squares (Lawson-Hanson) - no scipy dependency."""
    n = A.shape[1]
    x = np.zeros(n)
    P = np.zeros(n, dtype=bool)
    for _ in range(50):
        w = A.T @ (b - A @ x)
        if P.all() or w[~P].max(initial=-1.0) <= 1e-12:
            break
        j = int(np.argmax(np.where(P, -np.inf, w)))
        P[j] = True
        while True:
            z = np.zeros(n)
            z[P] = np.linalg.lstsq(A[:, P], b, rcond=None)[0]
            if (z[P] > 0).all():
                x = z
                break
            neg = P & (z <= 0)
            alpha = np.min(x[neg] / (x[neg] - z[neg]))
            x = x + alpha * (z - x)
            P &= x > 1e-12
    return x


class Ration:
    """One region-animal ration problem, calibrated to its base."""

    def __init__(self, rec: dict, cereal_price: float):
        self.feeds = list(rec["ration"])
        x0 = np.array([rec["ration"][f] for f in self.feeds])
        e = np.array([rec["content"][f]["ENNE"] for f in self.feeds])
        cp = np.array([rec["content"][f]["CRPR"] for f in self.feeds])
        dm = np.array([rec["content"][f]["DRMA"] for f in self.feeds])
        p0 = np.array([rec["price"][f] for f in self.feeds])
        flex = np.array([f in FEED_ELAS for f in self.feeds])
        self.x0, self.p0, self.flex = x0, p0, flex
        E0, P0, D0 = e @ x0, cp @ x0, dm @ x0
        req = rec["req"]
        # trimmed requirements (CAPRI p_trimFeed): the base ration is feasible
        self.E = min(req["ENNE"], E0)
        self.P = min(req["CRPR"], P0)
        self.DMIN = (req["DMIN"] if req["DMIN"] <= D0 else D0 * (1 - 1e-6)) if req["DMIN"] > 0 else 0.0
        self.DMAX = (req["DMAX"] if req["DMAX"] >= D0 else D0 * (1 + 1e-6)) if req["DMAX"] > 0 else np.inf
        self.e, self.cp, self.dm = e, cp, dm
        # share bounds, trimmed to the base ration (CAPRI's corrector factor):
        # a bound the observed ration violates is widened to the base share
        self.shares = []
        act = rec.get("_act")
        if act and D0 > 0:
            for f, (lo, hi) in share_rules(act, rec.get("_ctx")).items():
                if f not in self.feeds:
                    continue
                i = self.feeds.index(f)
                s0 = dm[i] * x0[i] / D0
                # widened by a tiny relative margin when trimmed to the base
                # (CAPRI's corrector widens by a tolerance): bounds pinned exactly
                # at base shares bound redundantly with the nutrient constraints
                # and made the KKT system singular (pigs: 5 active on 3 feeds)
                lo_e = lo if lo <= s0 else s0 * (1 - 1e-6)
                hi_e = hi if hi >= s0 else s0 * (1 + 1e-6)
                if lo_e > 0:
                    self.shares.append((i, "min", lo_e))
                if hi_e < 1.0:
                    self.shares.append((i, "max", hi_e))
        # feed PMP slope
        eps = np.array([abs(FEED_ELAS.get(f, 1.0)) for f in self.feeds])
        # price per kg, at least 10% of the cereal price: CAPRI supply/pmp_terms/define_const_pmp_param.gms l. 107-110,
        # MAX(0.1*DATA(MS,"UVAG","FCER","Y")/1000, DATA(MS,"UVAG",FEED,"Y")/1000). The quantity CAPRI divides by
        # (l. 111-114: max of 10% of the dry-matter requirement and the feeding) is not reconstructed here; this slope
        # is used only where CAPRI's own calibrated slope is missing (135 cells of FSTR, FCOM, FROO, FSGM and FGRA in
        # 14 regions; PROXY_AUDIT S209)
        xref = np.maximum(x0, 1e-9)
        own = p_pmpFeedInpCoeff_SLOP(p0, cereal_price, eps, xref)
        # CAPRI's OWN calibrated slope where available (pmppar p_pmpFeedInpCoeff,
        # aggregated by tools/build/build_feed_ration.py); the reconstruction of its
        # formula above is the fallback
        cs = rec.get("capri_slope", {})
        capri = np.array([float(cs.get(f, 0.0)) for f in self.feeds])
        self.slope_source = np.where(capri > 0, "capri", "formula")
        self.slope = np.where(flex, np.where(capri > 0, capri, own), 0.0)
        # nutrient shadow prices: with supply.feed_ration_duals "nnls" (the model's rule until 2 December 2026) the
        # non-negative least squares fit of the flexible feeds' prices on the contents of the rows binding at base
        tol = 1e-9
        rows, idx = [], []
        if E0 <= self.E * (1 + tol) and self.E > 0:
            rows.append(e); idx.append("E")
        if P0 <= self.P * (1 + tol) and self.P > 0:
            rows.append(cp); idx.append("P")
        if self.DMIN > 0 and D0 <= self.DMIN * (1 + tol):
            rows.append(dm); idx.append("DMIN")
        lam = np.zeros(len(rows))
        if rows and flex.any():
            A = np.array(rows).T[flex]
            lam = _nnls(A, p0[flex])
        self.lam = dict(zip(idx, lam))
        self.lam_source, self.lam_feeds = "nnls", ()
        if str(_settings().get("supply.feed_ration_duals")) == "capri":
            # CAPRI's calibration (KNOWN_ISSUES K243): all feed coefficients fixed at the base ration but the first two
            # marketable feeds (p_ordFeed, supply/prep_cal.gms l. 195-243), whose prices set the energy and protein
            # duals (REQSE_M); the rows are equalities, as the regional NLP's REQSE_ rows (the requirement the base
            # supply), so a dual of either sign holds there; no dry-matter dual (CAPRI's REQSN_, not binding at the
            # trimmed base)
            free = p_ordFeed(self.feeds, CAPRI_FEED, CAPRI_FODDI)
            cont = {q: {f: float(v[self.feeds.index(f)]) for f in free}
                    for q, v, R in (("E", e, self.E), ("P", cp, self.P)) if R > 0}
            lam_c = REQSE_M({f: float(p0[self.feeds.index(f)]) for f in free}, cont)
            if lam_c:
                self.lam, self.lam_source, self.lam_feeds = lam_c, "capri", tuple(free)
        shadow = sum(self.lam.get(k, 0.0) * v for k, v in (("E", e), ("P", cp), ("DMIN", dm)))
        # CNST from the first-order conditions at base: p + CNST + SLOP x0 = shadow
        self.cnst = np.where(flex, shadow - p0 - self.slope * x0, 0.0)


class RationModel:
    """All EU region-animal rations, from feed_ration_2017.csv (capri_mod/data/nested_tables.py)."""

    def __init__(self, data_dir: str | Path = None, scale: dict = None, price_scale: dict = None,
                 factor: dict = None, slope_key: str = "capri_slope", fodder_price: dict = None):
        """scale: {(region, animal): (f_energy, f_protein, f_dry_matter)} - requirements of a projected year
        (capri_mod/projection: output per head follows the projected yield); the base ration is scaled by
        the largest factor so it stays feasible, and the ration is calibrated to it."""
        root = Path(data_dir) if data_dir else Path(__file__).resolve().parents[2] / "capri_data"
        from capri_mod.data.nested_tables import read_feed_rations
        by = _base_year()                                                     # the run's base year (K52f)
        raw = read_feed_rations(root / by / "feed" / f"feed_ration_{by}.csv")      # a missing file stops the run
        self.rations = {}
        self.recs = {}                  # the records the rations were calibrated from (member_rations)
        ctx = self._contexts(root, raw)
        scale = scale or {}
        price_scale = price_scale or {}
        for reg, acts in raw.items():
            # purchased feed bulks at a projected year's prices: {(member state, bulk): factor} (projection/prices.py)
            _ms = capri_ms(reg)
            for act, rec in acts.items():
                if slope_key != "capri_slope" and rec.get(slope_key):
                    # CAPRI's feed-PMP slopes of another calibration point (capri_slope_2030: its 2030 baseline)
                    rec = dict(rec, capri_slope=rec[slope_key])
                if price_scale:
                    rec = dict(rec, price={f: float(v) * float(price_scale.get((_ms, f), 1.0))
                                           for f, v in rec["price"].items()})
                if fodder_price:
                    # the non-tradable fodders at their balance's base value of a projected year, {(region, fodder):
                    # EUR per kg} (projection/prices.py, ration_fodder_price): CAPRI prices a fodder in the feeding
                    # problem at the dual of its balance, one per region
                    rec = dict(rec, price={f: float(fodder_price.get((reg, f), v)) for f, v in rec["price"].items()})
                pc = float(rec["price"].get("FCER", 0.0))
                if not pc > 0:                             # no stand-in (removed 23 October 2026: 0.2)
                    raise ValueError(f"{reg} {act}: no FCER price in the ration data")
                sc = scale.get((reg, act))
                fx = (factor or {}).get((reg, act))
                if fx:
                    # CAPRI's projected ration and requirements (projection: capri_ref_ration_2030.csv): each feed and
                    # requirement by its own factor; the ration is lifted uniformly where it would fall short of the
                    # energy or protein requirement (the rule of the uniform scaling below), so it stays feasible
                    req = dict(rec["req"])
                    for q in ("ENNE", "CRPR", "DMIN", "DMAX"):
                        if float(req.get(q, 0.0) or 0.0) > 0:
                            req[q] = float(req[q]) * float(fx.get("req_" + q, 1.0))
                    ration = {k: float(v) * float(fx.get(k, 1.0)) for k, v in rec["ration"].items()}
                    lift = 1.0
                    for q in ("ENNE", "CRPR"):
                        sup = sum(x * float(rec["content"][k][q]) for k, x in ration.items())
                        if float(req.get(q, 0.0) or 0.0) > 0 and sup > 0:
                            lift = max(lift, float(req[q]) / sup)
                    rec = dict(rec, req=req, ration={k: v * lift for k, v in ration.items()})
                    sc = None
                if sc:
                    fe, fp, fd = (float(x) for x in sc)
                    s_ = max(fe, fp)
                    req = dict(rec["req"])
                    req["ENNE"] = float(req.get("ENNE", 0.0)) * fe
                    req["CRPR"] = float(req.get("CRPR", 0.0)) * fp
                    if float(req.get("DMIN", 0.0) or 0.0) > 0:
                        req["DMIN"] = float(req["DMIN"]) * fd
                    if float(req.get("DMAX", 0.0) or 0.0) > 0:
                        req["DMAX"] = float(req["DMAX"]) * fd
                    rec = dict(rec, req=req, ration={k: float(v) * s_ for k, v in rec["ration"].items()})
                rec = dict(rec, _act=act, _ctx=ctx.get(reg))
                rec["_region"] = reg
                rec.setdefault("_act", act)
                self.recs[(reg, act)] = rec
                self.rations[(reg, act)] = Ration(rec, pc)

    @staticmethod
    def _contexts(root, raw) -> dict:
        """Per-region inputs of CAPRI's data-driven share rules.

        fibre_share: each fibre feed's share of the region's fodder ENERGY
        supply. CAPRI uses fodder production (GROF x ENNE); fodder is not
        traded, so regional production = regional use = herds x rations.
        foth_max: 5 x the member state's dry-matter share of other feeds in
        total feed dry matter excluding straw (CAPRI: DCOW rule applied to all).
        """
        import pandas as pd
        try:
            herds = read_input(Path(root) / _base_year() / "supply" / "animal_numbers.csv", index_col=0)
        except Exception:
            return {}
        out, ms_dm, ms_foth = {}, {}, {}
        for reg, acts in raw.items():
            en = {f: 0.0 for f in _FIBRE}
            straw = False
            for act, rec in acts.items():
                col = _HERD_COL_AS_BEFORE.get(act, act)
                h = float(herds.at[reg, col]) if reg in herds.index and col in herds.columns else 0.0
                for f, x in rec["ration"].items():
                    if f in _FIBRE:
                        en[f] += h * x * rec["content"][f]["ENNE"]
                    if f == "FSTR" and x > 0:
                        straw = True
                    dmv = h * x * rec["content"][f]["DRMA"]
                    cc = reg[:2]
                    if f != "FSTR":
                        ms_dm[cc] = ms_dm.get(cc, 0.0) + dmv
                    if f == "FOTH":
                        ms_foth[cc] = ms_foth.get(cc, 0.0) + dmv
            tot = sum(en.values())
            out[reg] = {"fibre_share": {f: v / tot for f, v in en.items()} if tot > 0 else {}, "straw": straw}
        for reg in out:
            cc = reg[:2]
            if ms_dm.get(cc, 0.0) > 0 and ms_foth.get(cc, 0.0) > 0:
                out[reg]["foth_max"] = 5.0 * ms_foth[cc] / ms_dm[cc]
        return out

    def price_vector(self, key, cereal_index: float = 1.0, protein_index: float = 1.0, bulk_ratio=None):
        """Feed prices for one ration: base prices with the market's feed bulks scaled by their price indices
        (CAPRI feedBlkPrice_ of the member state: FCER, FPRO, FENE, FOTH, FMIL; bulk_ratio {bulk: index}, else the
        cereal and protein indices given); on-farm fodder at its base price here (the model values it at its
        balance shadow price separately)."""
        r = self.rations[key]
        p = r.p0.copy()
        br = dict(bulk_ratio) if bulk_ratio is not None else {"FCER": cereal_index, "FPRO": protein_index}
        for i, f in enumerate(r.feeds):
            if f in br:
                p[i] *= float(br[f])
        return p


def ration_model_for(data, data_dir=None, pmp_source: str = "capri", pmp_capri_parts=()) -> RationModel:
    """CAPRI's rations of a run: the RationModel the model builds once per run (CAPRIModel._update_rations) and a
    SupplyModule used on its own builds at base (SupplyModule._base_rations), from the same data. (Nitrate is CAPRI's
    supplement option in the supply model, envind/line_nitr.gms, the port of CAPRI's feed options; the ration model's own nitrate ingredient
    was removed 27 October 2026.) With CAPRI's PMP terms for feed at the simulation year, the feed-PMP slopes of
    CAPRI's baseline calibration at that year (K61; the column capri_slope_<SIMY>)."""
    from capri_mod.data.inputs import at_sim_year
    d = data if isinstance(data, dict) else {}
    slope_key = (f"capri_slope_{_market_year(d)}" if at_sim_year(_market_year(d))
                 and str(pmp_source) in ("capri", "recipe") and "feed" in tuple(pmp_capri_parts or ())
                 else "capri_slope")
    return RationModel(data_dir, scale=d.get("ration_scale"), price_scale=d.get("ration_bulk_price"),
                       factor=d.get("ration_factor"), slope_key=slope_key, fodder_price=d.get("ration_fodder_price"))


def rations_by_region(rm: RationModel) -> dict:
    """{region: {animal: Ration}}: the data of each regional model's feeding block."""
    out = {}
    for (reg, act), r in rm.rations.items():
        out.setdefault(reg, {})[act] = r
    return out


def member_inputs_by_region(rm: RationModel, data) -> dict:
    """{region: {animal: {"rec", "profile", "slop", "pc"}}}: what the cattle members' rations of a run are made from
    (member_rations, at the regional model's own base member shares): the model animal's ration record (rm.recs), the
    members' profile data["ration_members"][(region, animal)] {member: {item: rel}} (capri_mod/projection:
    supply.cattle_member_terms), CAPRI's slopes data["feed_slope_members"] {(region, member): {feed: SLOP}} and the
    cereal price; {} without the profiles. Animals with fewer than two members are left out."""
    d = data if isinstance(data, dict) else {}
    prof = d.get("ration_members")
    if not prof:
        return {}
    sl = d.get("feed_slope_members") or {}
    out = {}
    for key, mem in prof.items():
        rec = rm.recs.get(key)
        if rec is None or len(mem) < 2:
            continue
        reg, act = key
        out.setdefault(reg, {})[act] = {"rec": rec, "profile": mem, "slop": {m: sl.get((reg, m), {}) for m in mem},
                                        "pc": float(rec["price"].get("FCER", 0.0))}
    return out


def feed_prices_by_region(rm: RationModel, bulk_ratio=None) -> dict:
    """{region: {animal: feed price vector}} at the member states' feed bulk price ratios (CAPRI feedBlkPrice_;
    bulk_ratio {(member state, bulk): ratio}, None: base prices)."""
    out = {}
    for (reg, act), r in rm.rations.items():
        ms = capri_ms(reg)
        out.setdefault(reg, {})[act] = rm.price_vector((reg, act), bulk_ratio={b_: x_ for (m_, b_), x_ in
                                                                              (bulk_ratio or {}).items() if m_ == ms})
    return out



def member_slopes(slope: dict, rel: dict, w: dict, capri_slop: dict) -> dict:
    """{member: {feed: slope}}: the feed PMP slopes of CAPRI's activities in a model animal (CAPRI's p_pmpFeedInpCoeff
    SLOP per activity, supply/pmp_terms/define_const_pmp_param.gms), on the model's scale of the animal's slope.

    slope_m = slope x SLOP_m / sum_i w_i SLOP_i rel_i^2 keeps sum_m w_m slope_m rel_m^2 = slope: at the base, where
    each member's ration is rel_m times the animal's and its herd w_m of the animal's, the members' QUADRF_ terms sum
    to the animal's, and their ratios are CAPRI's. Where a member of the animal has no CAPRI slope for the feed, each
    member takes slope / sum_i w_i rel_i^2.

    slope       {feed: the model animal's slope}
    rel         {member: {feed: the member's ration over the animal's}} (1 where a feed is missing)
    w           {member: its share of the animal's herd}
    capri_slop  {member: {feed: CAPRI's SLOP per unit of the model's herd, a positive cost slope, any one unit}}"""
    out = {m: {} for m in w}
    for f, sl in slope.items():
        w_r2 = {m: float(w[m]) * float((rel.get(m) or {}).get(f, 1.0)) ** 2 for m in w}
        have = all(float((capri_slop.get(m) or {}).get(f, 0.0) or 0.0) > 0 for m in w)
        if have:
            den = sum(w_r2[m] * float(capri_slop[m][f]) for m in w)
            for m in w:
                out[m][f] = float(sl) * float(capri_slop[m][f]) / den if den > 0 else float(sl)
        else:
            den = sum(w_r2.values())
            for m in w:
                out[m][f] = float(sl) / den if den > 0 else float(sl)
    return out


def member_rations(inp: dict, shares: dict) -> dict:
    """{member: Ration}: the rations of CAPRI's activities in a model animal (the cattle members: DCOL/DCOH, BULL/BULH,
    HEIL/HEIH/HEIR, CAMF/CAMR/CAFF/CAFR) at the regional model's base member shares s_m (x_m / X at the base, the
    splits' shares; livestock.py), each the model animal's ration and requirements times the member's profile
    normalised to those shares, rel'_m = rel_m / sum_i s_i rel_i per item (the profile per stall-year,
    chain_ration_members_2030.csv; tools/build/build_ration_trajectory_2030.py member_rows), so that the members'
    rations on their herds sum to the animal's at the base; with the animal's feeds, contents, prices and share rules,
    and each member's feed PMP slope (member_slopes, from CAPRI's SLOP per animal produced x its stall-years per
    animal, STALL_years = DAYS / 365: per stall-year).

    inp     member_inputs_by_region's record of the animal
    shares  {member: s_m}, summing to 1"""
    rec, prof, slop = inp["rec"], inp["profile"], inp.get("slop") or {}
    mem = [m for m in sorted(shares) if m in prof]
    if len(mem) < 2 or len(mem) != len(shares):
        return {}
    items = set(rec["ration"]) | {"req_" + q for q in ("ENNE", "CRPR", "DMIN", "DMAX")}
    rel = {m: {} for m in mem}
    for k in items:
        den = sum(float(shares[m]) * float(prof[m].get(k, 1.0)) for m in mem)
        for m in mem:
            rel[m][k] = float(prof[m].get(k, 1.0)) / den if den > 0 else 1.0
    # CAPRI's term per animal produced, L_m (CNST f + 0.5 SLOP f^2) with f = u D_m / 365 per stall-year u and
    # L_m = S_m 365 / D_m: 0.5 S_m (SLOP D_m / 365) u^2 per stall (STALL_years = D_m / 365)
    cs = {m: {f: float(v) * float(prof[m].get("STALL_years", 1.0)) for f, v in (slop.get(m) or {}).items()}
          for m in mem}
    sl = member_slopes(dict(rec.get("capri_slope") or {}), rel, {m: float(shares[m]) for m in mem}, cs)
    out = {}
    for m in mem:
        req = dict(rec["req"])
        for q in ("ENNE", "CRPR", "DMIN", "DMAX"):
            if float(req.get(q, 0.0) or 0.0) > 0:
                req[q] = float(req[q]) * rel[m]["req_" + q]
        r_m = dict(rec, req=req, ration={f: float(x) * rel[m][f] for f, x in rec["ration"].items()},
                   capri_slope=sl[m], _member=m)
        out[m] = Ration(r_m, float(inp["pc"]))
    return out
