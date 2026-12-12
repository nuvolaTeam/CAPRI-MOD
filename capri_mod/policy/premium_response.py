"""CAPRI's premium cut during a scenario's iterations (capmod/calculate_premiums.gms): at each step up to the
tenth, prmcut.gms on the weighted average of the last steps' activity levels (capmod/define_stepWeights.gms), the
premiums so computed used in the next step's supply solve; after the tenth step they stay.

The model keeps its premium per activity (cap_premium for crops, livestock_premium_coef for animals); this module
gives each a factor, the ported premiums at the step's levels over the same premiums at CAPRI's trend levels:

    factor(r, a) = sum over a's CAPRI activities m of s_m x PRME_it(r, m) / sum of s_m x PRME_0(r, m)

with s_m the CAPRI activity's share of the model activity's trend level (model_activities.csv: DCOW is DCOL + DCOH,
...), PRME_0 prmcut at the trend levels (CAPRI's baseline premium, the model's reference) and PRME_it prmcut at the
step's levels. A CAPRI activity's level at a step is its trend level times its model activity's level over the
model's own baseline level (DEP-48): the model's baseline is its own projection, not CAPRI's trend, and its
baseline premiums are CAPRI's at CAPRI's trend levels, so the factors are 1 at the model's baseline and the cut
responds to the scenario's change; the levels' units (the model's stalls against CAPRI's produced heads, poultry in
thousands against millions) cancel. Where the model splits an animal into CAPRI's activities itself (the dairy cows'
DCOL / DCOH, the port of CAPRI's two dairy activities; the bulls' and heifers' intensity pairs, the port of CAPRI's bull and heifer splits; the replacement heifers and calves with
supply.use_cattle_member_splits, K65), the change is the CAPRI activity's own: its stalls x_m = s_m X + sum_k E_mk z_k
(s_m its stall share, z_k the split's shift, E_mk +1 for the activity gaining the stalls, -1 for the one giving them
up; supply/livestock.py) now over the baseline's. The CAPRI activities no model activity holds (the idled
histosols; NECR is fixed), and those of a model activity without a baseline level, stay at their trend levels. Only the EU units the ported schemes
cover take factors (not Norway).
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

from capri_mod.policy import premiums as _pm
from capri_mod.policy.premium_cut import EPS
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]


def _members():
    """{model activity: [CAPRI activities]} (codes/model_activities.csv)."""
    with open(DATA_DIR / "codes" / "model_activities.csv", newline="") as f:
        return {r["code"]: [c for c in r["capri_codes"].split(";") if c] for r in csv.DictReader(f)}


def model_splits(data: dict, region: str) -> dict:
    """The model's own split of its animals into CAPRI's activities in a region: {model animal: {CAPRI activity:
    (stall share, {split key: E})}} from dairy_intensity (DCOW: DCOL share_low, DCOH the rest; key "DCOW") and
    cattle_intensity (each split's member_low / member_high stall shares, codes/model_cattle_splits.csv)."""
    from capri_mod.data.definitions import CATTLE_SPLITS
    out = {}
    di = data.get("dairy_intensity")
    if di is not None and region in di.index and "share_low" in di.columns:
        s = float(di.at[region, "share_low"])
        out["DCOW"] = {"DCOL": (s, {"DCOW": 1.0}), "DCOH": (1.0 - s, {"DCOW": -1.0})}
    for key, row in ((data.get("cattle_intensity") or {}).get(region) or {}).items():
        if key not in CATTLE_SPLITS:
            continue
        a = key.split(":")[0]
        gains, gives = CATTLE_SPLITS[key]
        d = out.setdefault(a, {})
        for m, sh, e in ((gains, "share_low", 1.0), (gives, "share_high", -1.0)):
            s0, E = d.get(m, (float(row[sh]), {}))
            d[m] = (s0, {**E, key: e})
    return out


def _stalls(split: dict, x: float, z: dict) -> dict:
    """{CAPRI activity: stalls} of a model animal's level x and its splits' shifts z."""
    return {m: s * x + sum(e * float(z.get(k, 0.0) or 0.0) for k, e in E.items()) for m, (s, E) in split.items()}


def shifts(result) -> dict:
    """{split key: shift} of a regional solution (dairy_low_shift as "DCOW", cattle_shift)."""
    out = {k: float(v) for k, v in (getattr(result, "cattle_shift", None) or {}).items()}
    dz = getattr(result, "dairy_low_shift", None)
    if dz:
        out["DCOW"] = float(dz)
    return out


def _per_activity(prme: dict) -> dict:
    out = defaultdict(float)
    for (u, a, s), v in prme.items():
        if v and v != EPS:
            out[(u, a)] += v
    return out


class PremiumResponse:
    """The premium factors of a scenario's iterations, against the model's baseline levels
    {region: {model activity: level}}, the baseline's split shifts {region: {key: z}} and the model's splits
    {region: model_splits(...)}."""

    def __init__(self, year: int, base_year: int, weights, max_step: int, base_levels: dict, base_shifts=None,
                 splits=None, base_mix=None, techn_crops=None):
        self.trend = _pm.trend_levels(year)
        self.units = _pm.eu_units(self.trend)
        self.yp = _pm.year_premiums(self.units, self.trend, year, base_year)
        self.weights = tuple(float(w) for w in weights)
        self.max_step = int(max_step)
        self.members = _members()
        units = set(self.units)
        # the RD payments' technology factors on the CAPRI activities of the model's crops with a technology mix
        # (prmcut's p_technFactMod; KNOWN_ISSUES K140): {(unit, CAPRI activity, scheme): (T1, T2)}
        self.mix_members = {a: self.members.get(a, [a]) for a in (techn_crops or ())}
        self.techn_f = {}
        if self.mix_members:
            from capri_mod.policy import cap14_premiums as _c14
            from capri_mod.policy import rd as _rd
            acts = {m for ms_ in self.mix_members.values() for m in ms_}
            self.techn_f = _rd.rd_techn_factors(self.units, _c14.data()["groups"], acts)
        self.base_mix = {r: dict(v) for r, v in (base_mix or {}).items() if r in units}
        self.base_x = {r: {a: float(x) for a, x in acts.items()} for r, acts in (base_levels or {}).items()
                       if r in units}
        # at the model's baseline: the trend levels with the baseline's technology split (its z, about 0 at the
        # calibration point, CAPRI's shares 1/2)
        self.scheme0 = self.yp.cut(self.trend, self._techn(self.trend, self._levl_T(self.trend, self.base_x,
                                                                                    self.base_mix)))
        self.prme0 = _per_activity(self.scheme0)
        self.base = {r: {a: float(x) for a, x in acts.items()} for r, acts in (base_levels or {}).items()
                     if r in units}
        self.splits = {r: v for r, v in (splits or {}).items() if v}
        self.base_stalls = {}
        for r, sp in self.splits.items():
            for a, split in sp.items():
                x0 = self.base.get(r, {}).get(a, 0.0)
                if x0 > 0:
                    self.base_stalls[(r, a)] = _stalls(split, x0, (base_shifts or {}).get(r, {}))
        self.share = {}
        for ma, ms_ in self.members.items():
            for u in units:
                tot = sum(self.trend.get((u, m), 0.0) for m in ms_)
                if tot > 0:
                    self.share[(u, ma)] = {m: self.trend.get((u, m), 0.0) / tot for m in ms_}
        self.regions = set()
        self.history = []
        self.member_change = {}
        self.mix_change = {}
        self.last_T = {}

    def _levl_T(self, lev: dict, x_now: dict, mix: dict) -> dict:
        """{(unit, CAPRI activity): (level of T1, of T2)} in CAPRI's units at the levels lev of the CAPRI activities:
        the model crop's split x_T1 = X/2 + z, x_T2 = X/2 - z (supply/techn_mix.py) over its level X, on the CAPRI
        activity's level. The share of T1 is held in [0, 1] (CAPRI's v_actLevl are positive variables; the split's
        solve can end a round-off outside, -1.2e-7 in the Swedish probe of 3 December 2026)."""
        out = {}
        for r, zz in (mix or {}).items():
            for a, z in zz.items():
                X = float((x_now.get(r) or {}).get(a, 0.0) or 0.0)
                if X <= 0:
                    continue
                s1 = min(1.0, max(0.0, 0.5 + float(z) / X))
                for m in self.mix_members.get(a, ()):
                    L = float(lev.get((r, m), 0.0) or 0.0)
                    if L > 0:
                        out[(r, m)] = (L * s1, L * (1.0 - s1))
        return out

    def _techn(self, lev: dict, levl_T: dict) -> dict:
        """{(unit, CAPRI activity, scheme): p_technFactMod} (prmcut.gms l. 92-104) at the levels lev and the
        technologies' levels levl_T; the member states' the level-weighted averages of their units' (l. 116-117)."""
        from capri_mod.data.definitions import capri_ms
        from capri_mod.policy.equations.prmcut import p_technFactMod, p_technFactMod_agg
        out = {}
        agg = defaultdict(lambda: ([], []))
        for (u, m, s), (f1, f2) in self.techn_f.items():
            L = float(lev.get((u, m), 0.0) or 0.0)
            xT = levl_T.get((u, m), (0.5 * L, 0.5 * L))
            v = p_technFactMod(xT, L, (f1, f2))
            if v:
                out[(u, m, s)] = v
            a_ = agg[(capri_ms(u), m, s)]
            a_[0].append(L)
            a_[1].append(v)
        for k, (ls, vs) in agg.items():
            v = p_technFactMod_agg(ls, vs)
            if v:
                out[k] = v
        return out

    def record(self, step: int, activity_levels: dict, step_shifts=None, mix=None):
        """The step's (1-based) model levels {region: {model activity: level}}, split shifts {region: {key: z}} and
        technology mix {region: {crop: z}} (SupplyResult.technology_mix) after its supply solve."""
        lev = dict(self.trend)
        for r, acts in activity_levels.items():
            b = self.base.get(r)
            if b is None:
                continue
            self.regions.add(r)
            for ma, x in acts.items():
                x0 = b.get(ma, 0.0)
                if x0 <= 0:
                    continue
                own = {}
                if (r, ma) in self.base_stalls:
                    now = _stalls(self.splits[r][ma], float(x), (step_shifts or {}).get(r, {}))
                    own = {m: now[m] / v for m, v in self.base_stalls[(r, ma)].items() if v > 0}
                for m in self.members.get(ma, ()):
                    if (r, m) in self.trend:
                        lev[(r, m)] = self.trend[(r, m)] * max(own.get(m, float(x) / x0), 0.0)
        self.history.append((step, lev))
        self.history = self.history[-len(self.weights):]
        # CAPRI's p_technFactShare takes the last solution's technology levels (v_actLevl.L) over the call's levels
        self.last_T = self._levl_T(lev, activity_levels, mix) if self.techn_f else {}

    def factors(self, step: int) -> dict:
        """{region: {model activity: factor}} of the recorded regions for the step after `step`, computed when `step`
        <= max_step (CAPRI's "step.pos le 10"); None afterwards (the factors of the tenth step stay).

        Also sets self.member_change {region: {(model activity, CAPRI activity): d_m}} for the model activities of
        more than one CAPRI activity: d_m = s_m (PRME_it(m) - PRME_0(m)) / sum_i s_i PRME_0(i), the CAPRI activity's
        change of the premium as a share of the model activity's base premium (sum_m d_m = factor - 1). A member's
        premium per head of its own herd x_m (stalls, x_m0 at the model's baseline) is then P0 X0 (s_m PRME_it(m) /
        sum_i s_i PRME_0(i)) / x_m0 with P0 the model activity's base premium per head: the split columns' premium
        changes with supply.cattle_member_terms (supply/livestock.py _split_premium_change)."""
        if step > self.max_step or not self.history:
            return None
        hist = list(reversed(self.history))[:len(self.weights)]
        w = self.weights[:len(hist)]
        tot = sum(w)
        keys = set().union(*(h for _, h in hist))
        lev = {k: sum(wi * h.get(k, 0.0) for wi, (_, h) in zip(w, hist)) / tot for k in keys}
        scheme = self.yp.cut(lev, self._techn(lev, self.last_T) if self.techn_f else None)
        prme = _per_activity(scheme)
        out = defaultdict(dict)
        mem = defaultdict(dict)
        for (u, ma), sh in self.share.items():
            if u not in self.regions:
                continue
            den = sum(s * self.prme0.get((u, m), 0.0) for m, s in sh.items())
            if den > 0:
                num = sum(s * prme.get((u, m), 0.0) for m, s in sh.items())
                out[u][ma] = num / den
                if len(sh) > 1:
                    # each CAPRI activity's change, as a share of the model activity's base premium
                    for m, s in sh.items():
                        mem[u][(ma, m)] = s * (prme.get((u, m), 0.0) - self.prme0.get((u, m), 0.0)) / den
        self.member_change = dict(mem)
        self.mix_change = self._mix_change(scheme, out)
        return dict(out)

    def _prme_T_diff(self, scheme: dict) -> dict:
        """{(unit, CAPRI activity): DATA(PRME, T1) - DATA(PRME, T2)} of the cut's premiums scheme {(unit, activity,
        scheme): PRME}: the activity's premium sum of T1 less T2, PRME x (p_technFact(PRME, T1) - p_technFact(PRME,
        T2)) with PRME the sum over its schemes (prmcut.gms l. 303-316, prmcut.p_technFact_PRME; a scheme without a
        technology factor counts with 0), for the recorded units' CAPRI activities of the crops with a mix."""
        from capri_mod.policy.equations.prmcut import p_technFact_PRME
        acts = {m for ms_ in self.mix_members.values() for m in ms_}
        by = defaultdict(lambda: ([], [], []))
        for (u, m, s), p in scheme.items():
            if m not in acts or u not in self.regions:
                continue
            f1, f2 = self.techn_f.get((u, m, s), (0.0, 0.0))
            b = by[(u, m)]
            b[0].append(0.0 if p == EPS else float(p))
            b[1].append(f1)
            b[2].append(f2)
        out = {}
        for k, (p, f1, f2) in by.items():
            tot = sum(p)
            if tot:
                out[k] = tot * (p_technFact_PRME(p, f1) - p_technFact_PRME(p, f2))
        return out

    def _mix_change(self, scheme: dict, factors: dict) -> dict:
        """{region: {crop: the premium of T1 less T2 at the step over the baseline's, divided by the crop's premium
        factor}}: the technology mix column's premium term prem_diff_share x the crop's premium (techn_mix.py) times
        it is CAPRI's premium difference DATA(PRME, T1) - DATA(PRME, T2) at the step (_prme_T_diff), the CAPRI
        activities by their trend shares. Only where it is not 0 at the baseline; 1 elsewhere (not listed)."""
        out = defaultdict(dict)
        if not self.techn_f:
            return {}
        d0, d1 = self._prme_T_diff(self.scheme0), self._prme_T_diff(scheme)
        for (u, a), sh in self.share.items():
            if u not in self.regions or a not in self.mix_members:
                continue
            g0 = sum(s_ * d0.get((u, m), 0.0) for m, s_ in sh.items())
            g1 = sum(s_ * d1.get((u, m), 0.0) for m, s_ in sh.items())
            F = float((factors.get(u) or {}).get(a, 1.0))
            if g0 and F:
                v = g1 / g0 / F
                if abs(v - 1.0) > 1e-12:
                    out[u][a] = v
        return dict(out)


def merge(base: dict, factors: dict) -> dict:
    """The scenario's own premium factors times the iteration's."""
    out = {r: dict(v) for r, v in (base or {}).items()}
    for r, acts in (factors or {}).items():
        d = out.setdefault(r, {})
        for a, f in acts.items():
            d[a] = d.get(a, 1.0) * f
    return out
