"""Nitrogen of the environmental accounts: CAPRI's gross nitrogen balance (e_SURTOTHa) and its items, the fertiliser distribution, manure trade and substitution, the fertiliser options' side effects, winter cover, leaching and mineral N2O.

EnvironmentalModule's methods, moved unchanged from capri_mod/environmental/environmental_module.py (the refactor's split into block mixins,
docs/dev/ARCHITECTURE_REFACTOR.md); the module-level names they use are environmental_module's, given to this
module once environmental_module is loaded (capri_mod.utils.mixins.inject_names); the annotations are not evaluated.
"""
from __future__ import annotations
from capri_mod.data.inputs import sim_name as _sim_name
from capri_mod import statekit as _est   # the state objects' helpers
from capri_mod.fert.npk import endo_slope as _endo_slope
from capri_mod.fert.inner_fert_dist import SOURCES as _FERT_SOURCES   # CAPRI's nutrient sources, one definition


def _year_caches(cls) -> None:
    """The class-level caches of the simulation year's tables (CAPRI's N balance items, crop N, mineral N of the
    year) emptied when the run's simulation year differs from theirs (projection.sim_year; one year per run, but a
    process can hold runs of two years, e.g. the tests)."""
    from capri_mod.data.inputs import sim_year
    sy = sim_year()
    if getattr(cls, "_CACHE_SIMY", None) != sy:
        for n in ("_GNB_TOT", "_MIN30", "_CROP_N", "_P_APPL"):
            setattr(cls, n, None)
        cls._CACHE_SIMY = sy


class NitrogenBlock:
    def set_manure_trade(self, on: bool) -> None:
        """CAPRI's manure trade on or off for the run (CAPRIModel; the base trade shares count only when on)."""
        on = bool(on)
        if getattr(self.seen, "manure_trade_on", True) != on:
            _est.discard(self.par, "sub_cache")
        self.seen.manure_trade_on = on

    def _substitution(self, region):
        """(marginal availability/efficiency, manure-covered need per ha of crops at base).

        The first term is mineral N replaced per unit of manure N at the margin
        (_manure_marginal_factor, CAPRI's NUTNED_ with its endogenous availability).
        The second term is the base manure N available to crops (after export,
        plus imports) times availability/efficiency, spread per ha of base
        cropland: the part of the crops' need that manure covered at base.
        """
        cache = _est.setdefault(self.par, "sub_cache", {})
        if region in cache:
            return cache[region]
        out = None
        try:
            ratio = self._manure_marginal_factor(region)
            if ratio is not None:
                A = self.data["areas"]; H = self.data.get("animal_numbers")
                area0 = float(sum(float(A.at[region, c]) for c in A.columns if c in CROPS)) if region in A.index else 0.0
                man0 = 0.0
                if H is not None and region in H.index:
                    man0 = sum(float(H.at[region, a]) * self._n_excretion(region, a) for a in H.columns if a in ANIMALS)
                mt = self.data.get("manure_trade") if getattr(self.seen, "manure_trade_on", True) else None
                if mt is not None and region in mt.index:
                    man0 *= max(0.0, 1.0 - float(mt.at[region, "export_share"]))
                    imp_ha = float(mt.at[region, "import_kg_n_per_ha"])
                else:
                    imp_ha = 0.0
                if area0 > 0 and ratio == ratio:
                    out = (ratio, ratio * (man0 / area0 + imp_ha))
        except Exception:
            out = None
        cache[region] = out
        return out

    def base_manure_trade(self, region):
        """(base exports, base imports) of manure N in t, or (0, 0) without trade: CAPRI's 2030 reference shares
        (manure_trade_2030.csv) at the region's base herds and crop area, the same base as _substitution's. With
        supply.manure_base_trade "capri" these are levels of the region (CAPRI's v_manureExports / v_manureImports at
        the calibration point): the totals carry them as constants and a unit's balance does not (K167)."""
        if not getattr(self.seen, "manure_trade_on", True):
            return 0.0, 0.0
        mt = self.data.get("manure_trade")
        if mt is None or region not in mt.index:
            return 0.0, 0.0
        A = self.data["areas"]; H = self.data.get("animal_numbers")
        cache = _est.setdefault(self.par, "base_trade_cache", {})
        key = (region, id(A), id(H))
        if key not in cache:
            area0 = float(sum(float(A.at[region, c]) for c in A.columns if c in CROPS)) if region in A.index else 0.0
            man0 = 0.0
            if H is not None and region in H.index:
                man0 = sum(float(H.at[region, a]) * self._n_excretion(region, a) for a in H.columns if a in ANIMALS)
            cache[key] = (max(0.0, float(mt.at[region, "export_share"])) * man0,
                          float(mt.at[region, "import_kg_n_per_ha"]) * area0)
        return cache[key]

    def _gnb_row(self, region):
        """CAPRI's 2030 balance items for the CAPRI region of a model region (national where the
        region is not separate in CAPRI), from capri_gnb_components_2030.csv, or {}."""
        _year_caches(type(self))
        g = getattr(type(self), "_GNB_TOT", None)
        if g is None:
            g = _inputs.current().csv(_sim_name("capri_gnb_components_{SIMY}.csv"), "environment").pivot_table(
                index="capri_region", columns="item", values="kg_n_per_ha")
            type(self)._GNB_TOT = g
        self._capri_crop_n(region)                         # builds the region map
        r8 = getattr(type(self), "_CROP_N_MAP", {}).get(region)
        if r8 is None or r8 not in g.index:
            r8 = capri_ms(region)
        return g.loc[r8].to_dict() if r8 in g.index else {}

    def _manure_marginal_factor(self, region):
        """Mineral N replaced per unit of manure N applied, at the margin (CAPRI NUTNED_).

        NUTNED_ is an equality: crop need = mineral x (1 - losses) + manure x availability +
        residues. Manure distribution across crop groups is free, so a change in manure changes
        mineral N by availability / mineral efficiency whatever the minimum-mineral floors of
        individual groups (they bind only when manure grows). With CAPRI's endogenous availability
        (endoManAvFact, on in the Green Deal runs; fert/endoManAvail.gms) availability falls with
        manure per ha: g = g0 + b (m - m0), b = -0.0015 per kg N/ha, flattened so that g stays
        within [min(0.2, g0), max(0.999, g0)] between 0 and max(300, m0) kg/ha. The manure N
        available to crops is m g(m), whose derivative at base is g0 + b m0.
        Data: CAPRI 2030 reference, fertDist_excr / nutNed_excr_unavailable / fertDist_mine /
        nutNed_mine_loss per ha (capri_gnb_components_2030.csv); the earlier table
        (fertiliser_substitution_2030.csv) where those are missing."""
        row = self._gnb_row(region)
        g0 = eff = m0 = None
        try:
            ex = float(row.get("fertDist_excr_perha", float("nan")))
            un = float(row.get("nutNed_excr_unavailable_perha", float("nan")))
            mi = float(row.get("fertDist_mine_perha", float("nan")))
            lo = float(row.get("nutNed_mine_loss_gasRunTot_perha", float("nan")))
            if ex == ex and un == un and ex > 0:
                g0, m0 = 1.0 + un / ex, ex
            if mi == mi and lo == lo and mi > 0:
                eff = 1.0 + lo / mi
        except Exception:
            pass
        fs = self.data.get("fertiliser_substitution") if hasattr(self, "data") else None
        if fs is not None and region in fs.index:
            if g0 is None:
                g0 = float(fs.at[region, "manure_availability"])
            if eff is None:
                eff = float(fs.at[region, "mineral_efficiency"])
        if g0 is None or not eff or eff <= 0:
            return None
        if m0 is None or m0 <= 0:
            return g0 / eff
        b = _endo_slope(g0, m0, "N")        # CAPRI's slope and its two corrections, one definition (fert/npk.py)
        return max(g0 + b * m0, 0.0) / eff

    def _cached_row(self, key: str, region: str):
        """One region's row of a data table as a plain dict, cached (or None)."""
        cache = _est.setdefault(self.par, "row_cache", {})
        ck = (key, region)
        if ck not in cache:
            t = self.data.get(key) if hasattr(self, "data") else None
            cache[ck] = (t.loc[region].to_dict()
                         if t is not None and hasattr(t, "index") and region in t.index else None)
        return cache[ck]

    @classmethod
    def _mineral_y(cls):
        """{CAPRI region: {model crop: kg mineral N per ha}} of CAPRI's 2030 reference (npk_crop_coefs_2030.csv, N)."""
        _year_caches(cls)
        if getattr(cls, "_MIN30", None) is None:
            t = _inputs.current().csv(_sim_name("npk_crop_coefs_{SIMY}.csv"), "environment")
            t = t[t["nutrient"] == "N"]
            cls._MIN30 = {}
            for r in t.itertuples(index=False):
                v = float(r.mine_kg_ha)
                if v == v:
                    cls._MIN30.setdefault(r.capri_region, {})[r.model_crop] = v
        return cls._MIN30

    def _capri_crop_n(self, region):
        """{model crop: (removal, residues, fixation) kg N per ha} for this region: removal and fixation CAPRI's 2030
        simulation data (fertned.gms, fertpar.gms; K191), residues CAPRI's 2030 MANN less deposition (K163), removal and
        residues scaled so the region's totals equal CAPRI's EXPPRD and CRESID."""
        cls = type(self)
        _year_caches(cls)
        if cls._CROP_N is None:
            inp = _inputs.current()
            cls._CROP_N = {}
            cls._CROP_N_RES = {}
            cls._CROP_N_FIXN2O = {}
            t = inp.csv(_sim_name("capri_crop_n_coefs_{SIMY}.csv"), "environment")
            tot = inp.csv(_sim_name("capri_gnb_components_{SIMY}.csv"), "environment").pivot_table(
                index="capri_region", columns="item", values="kg_n_per_ha")
            # the model's regions are CAPRI's units: each its own CAPRI region (a dict that returns the key)
            cls._CROP_N_MAP = IdentityMap()
            for r8, g8 in t.groupby("capri_region"):
                d = {row.crop: row for row in g8.itertuples(index=False)}
                if "GRAE" in d or "GRAI" in d:
                    d.pop("GRAS", None)                       # aggregate of GRAE + GRAI
                lv = sum(float(x.levl) for x in d.values())
                if r8 not in tot.index or lv <= 0:
                    continue
                # Removal and fixation per crop: CAPRI's simulation data, e_EXPPRD's DATA(crop, NITF, "Y") and
                # e_BIOFIX's DATA(crop, NITF, "Y") x p_nitrFact(crop, BioFix) (supply_model.gms l. 1417-1461), as
                # fert/fertned.gms and fert/fertpar.gms set them in the simulation year (capri_mod/supply/equations
                # fertned.py, fertpar.py; computed by tools/build/build_capri_crop_n_coefs.py: data_nitf, biofix_rate;
                # the regions' removal is CAPRI's EXPPRD within 0.1% in every unit). Until 20 November 2026 the removal
                # was CAPRI's reported NITF plus the reported fixation per ha: the reported NITF is the need net of
                # fixation, with NUTNED_'s SQRT(1 +/- 0.2) split for intensive and extensive grassland, and the report
                # gives extensive grassland intensive grassland's fixation, so the two grasslands' removal and fixation
                # were not CAPRI's (DE21 intensive less extensive in the N-surplus row -80 kg N/ha against CAPRI's -46;
                # KNOWN_ISSUES K191)
                _dn = lambda x: float(x.data_nitf) if x.data_nitf == x.data_nitf else 0.0              # noqa: E731
                _bf = lambda x: float(x.biofix_rate) if x.biofix_rate == x.biofix_rate else 0.0        # noqa: E731
                sx = sum(float(x.levl) * _dn(x) for x in d.values())
                # CAPRI's e_CRESID (supply_model.gms): (v_Cresid + v_atmosd) x UAA = sum levl x DATA(crop, MANN)
                # x (techFact + 1), MANN being FOUT_T_N's output for NITF (global/fromimpact/sets.gms), and
                # e_ATMOSD the deposition per ha of every crop: a crop's own residues are its MANN - deposition.
                # (Until 16 November 2026 its NCRD, "N from crop residues and atmospheric deposition": the same
                # regional total, spread differently over the crops: DE21 rapeseed 138 against MANN 70, other
                # arable fodder 69 against 195 kg N/ha; KNOWN_ISSUES K163)
                dep = float(tot.at[r8, "ATMOSD"]) if "ATMOSD" in tot.columns else 0.0
                res_ha = lambda x: max(0.0, (float(x.mann) if x.mann == x.mann else 0.0) - dep) \
                    if (x.mann == x.mann and float(x.mann) > 0) else 0.0
                sr = sum(float(x.levl) * res_ha(x) for x in d.values())
                uaa = lv
                ke = float(tot.at[r8, "EXPPRD"]) * uaa / sx if sx > 0 and "EXPPRD" in tot.columns else 1.0
                kr = float(tot.at[r8, "CRESID"]) * uaa / sr if sr > 0 and "CRESID" in tot.columns else 0.0
                out = {}
                from capri_mod.data.definitions import CROPS as _CR
                for mc in _CR:
                    src = [d[c] for c in cls._CAPRI_CROP.get(mc, (mc,)) if c in d]
                    L = sum(float(x.levl) for x in src)
                    if L <= 0:
                        continue
                    rem = sum(float(x.levl) * _dn(x) for x in src) / L * ke
                    res = sum(float(x.levl) * res_ha(x) for x in src) / L * kr
                    fix = sum(float(x.levl) * _dn(x) * _bf(x) for x in src) / L
                    out[mc] = (rem, res, fix)
                    # CAPRI's report of the fixation's N2O (envind/gases.gms l. 600-616, EMISCALC N2OFIX) takes the
                    # reported NITF (the need net of fixation, column nitf) where e_BIOFIX takes DATA(crop, NITF): the
                    # ratio of the two bases per crop, on the accounts' fixation (fix_n2o_basis)
                    _nt = lambda x: float(x.nitf) if x.nitf == x.nitf else 0.0               # noqa: E731
                    fb = sum(float(x.levl) * _nt(x) * _bf(x) for x in src) / L
                    if fix > 0:
                        cls._CROP_N_FIXN2O.setdefault(r8, {})[mc] = fb / fix
                cls._CROP_N[r8] = out
                cls._CROP_N_RES[r8] = (kr, dep)       # residues' scale and deposition (_crop_n_at_yields)
        return cls._CROP_N.get(self._crop_n_region(region))

    def _crop_n_region(self, region):
        """The CAPRI region whose crop N coefficients a model region takes (_capri_crop_n): its own, else its member
        state's."""
        cls = type(self)
        r8 = getattr(cls, "_CROP_N_MAP", {}).get(region)
        if r8 is None or r8 not in cls._CROP_N:
            r8 = capri_ms(region)
        return r8

    def _crop_n_at_yields(self, region, crop, co, y0, y, ys=None, techn_fact=0.0):
        """(removal, residues, fixation) kg N per ha of one crop at yield y (y_scen ys before the price response;
        None: y) and technology factor techn_fact, from its base coefficients co (_capri_crop_n), as CAPRI's data move:

        - with the yields, fert/fertned.gms rerun on them (CAPRI reruns it after the scenario's yield shifts and after
          each price-driven yield update, supply/endog_yields.gms l. 139, 148): the removal DATA(crop, NITF) and with it
          the fixation DATA(crop, NITF) x p_nitrFact(crop, BioFix) by the need's factor (capri_mod.fert.npk
          need_yield_factor), the residues DATA(crop, MANN) less deposition by fertned's statements on the crop's
          arguments (capri_mod/supply/equations/fertned.py fertned_at_yields: the residue share of the new DATA(crop,
          NITF), at most 95% of it, plus the straw left, which only the scenario's shifts move), as a change on the
          base coefficient, scaled as the base's (CAPRI's CRESID);
        - with a technology variant's yield factor tf (p_technFact(crop, yield, A), the mix columns'), CAPRI's rows on
          top: e_EXPPRD and e_BIOFIX x (1 + tf) (p_technFact(crop, NITF, A), fert/fertned.gms l. 206-207:
          supply/equations/fertned.py p_technFact_FNUT), e_CRESID
          the residues x (1 + tf) (p_technFact(crop, MANN, A): the part that is not deposition or mineralisation,
          l. 326-335; mineralisation not set in CAPRI's 2030 data: fertned.py DATA_FOUT_dep).

        Until 20 November 2026 all three moved by y / y0 (KNOWN_ISSUES K189): CAPRI's rule for the in-solve yield
        factors (v_yldMit, v_yldPestFac, the technology variants), not for its data's yield updates."""
        from capri_mod.fert.npk import fout_yield_change
        rem, res, fix = float(co[0]), float(co[1]), float(co[2])
        ys_ = y if (ys is None or not ys > 0) else float(ys)
        if y0 > 0 and (y != y0 or ys_ != y0):
            nf = need_yield_factor(region, crop, y0, y, ys_, "N") if y > 0 else 0.0
            rem *= nf
            fix *= nf
            kr, dep = type(self)._CROP_N_RES[self._crop_n_region(region)]
            d = fout_yield_change(region, crop, y0, y, ys_, "N", AtmDep=dep)
            if d is None:
                raise RuntimeError(f"no fertned arguments for {crop} in {region} ({_sim_name('capri_crop_fertned_parts_{SIMY}.csv')})")
            res = res + kr * d
        from capri_mod.supply.equations.fertned import p_technFact_FNUT
        tf = p_technFact_FNUT(techn_fact)
        return rem * tf, res * tf, fix * tf

    def _base_mineral_rate(self, region, crop):
        """Base mineral N per ha of a crop: CAPRI's 2030 reference, its inner model's mineral flow per ha of the crop
        (fertDist_mine, npk_crop_coefs_2030.csv; the region's sum is CAPRI's purchases), 0 where CAPRI's reference has
        no flow; a region outside that table takes CAPRI's regional 2017 NMIN, none where CAPRI has none (fallow,
        set-aside: CAPRI's 2017 results carry no NMIN for FALL, VSET, SETA; K100). The setting that chose the 2017 NMIN
        for every region (environment.base_mineral_n "capri2017", the base until 14 November 2026) was retired on
        23 November 2026."""
        t30 = self._mineral_y()
        if region in t30:
            return float(t30[region].get(crop, 0.0))
        _regn = self._cached_row("mineral_n_regional", region)
        rate = None
        if _regn is not None and crop in _regn:
            v = _regn[crop]
            if v == v and v > 0:
                rate = float(v)
        if rate is None:
            rate = 0.0
        return rate

    def _need_weight(self, region, crop):
        """A crop's N need per ha at base yield, the key by which CAPRI distributes manure and
        pooled residues (eq. 5.10: need = retention x (1 - biological-fixation share) x
        over-fertilisation): CAPRI's removal net of fixation; the mineral rate where CAPRI has
        no coefficient."""
        cn = self._capri_crop_n(region)
        if cn and crop in cn:
            return max(float(cn[crop][0]) - float(cn[crop][2]), 0.0)
        return self._base_mineral_rate(region, crop)

    def _need_base(self, region):
        """(base crop need weight M0 = sum of base area x base mineral rate, base cropland A0).

        CAPRI spreads available manure and residue N over crops BY NEED (NUTNED_,
        fertDistExcr_); the base mineral rate is the model's crop-need weight, so a hectare
        of fallow (no need, no fertiliser) receives no manure or residue credit."""
        cache = _est.setdefault(self.par, "need_base_cache", {})
        if region in cache:
            return cache[region]
        M0 = A0 = Ma = 0.0
        A = self.data["areas"] if hasattr(self, "data") else None
        if A is not None and region in A.index:
            for c in CROPS:
                if c in A.columns:
                    a = float(A.at[region, c] or 0.0)
                    if a > 0:
                        A0 += a
                        M0 += a * self._need_weight(region, c)
                        if c not in self.OWN_RESIDUE_CROPS:
                            Ma += a * self._need_weight(region, c)
        cache[region] = (M0, A0, Ma)
        return M0, A0, Ma

    def _residue_availability(self, region):
        """(availability of residue N to crops, base ARABLE residue N per unit of arable crop need)."""
        cache = _est.setdefault(self.par, "res_av_cache", {})
        if region in cache:
            return cache[region]
        av, r0 = 0.0, 0.0
        cn = self._capri_crop_n(region) or {}
        try:
            g = getattr(type(self), "_GNB_TOT", None)
            if g is None:
                g = _inputs.current().csv(_sim_name("capri_gnb_components_{SIMY}.csv"), "environment").pivot_table(
                    index="capri_region", columns="item", values="kg_n_per_ha")
                type(self)._GNB_TOT = g
            to8 = getattr(type(self), "_CROP_N_MAP", {})
            r8 = to8.get(region)
            if r8 is None or r8 not in g.index:
                r8 = capri_ms(region)
            if r8 in g.index:
                pool = float(g.at[r8, "CRESID"]) + float(g.at[r8, "ATMOSD"])
                lost = -float(g.loc[r8].get("nutNed_cres_unavailable_perha", 0.0) or 0.0) \
                       - float(g.loc[r8].get("nutNed_cres_loss_gasRunTot_perha", 0.0) or 0.0)
                if pool > 0 and lost == lost:
                    av = min(max(1.0 - lost / pool, 0.0), 1.0)
            areas = self.data["areas"].loc[region] if region in self.data["areas"].index else None
            _, _, Ma = self._need_base(region)
            if areas is not None and Ma > 0:
                R = sum(float(areas.get(c, 0.0) or 0.0) * cn[c][1] for c in cn
                        if c not in self.OWN_RESIDUE_CROPS)
                r0 = R / Ma
        except Exception:
            av, r0 = 0.0, 0.0
        cache[region] = (av, r0)
        return av, r0

    def unit_nitrogen_balance(self, activity: str, yields, region: str,
                              n_intensity: Optional[Dict[str, float]] = None, yields_scen=None,
                              techn_fact: Optional[tuple] = None) -> Dict[str, float]:
        """compute_nitrogen_balance for ONE unit of one activity, memoised. The balance of {a: 1} reads only the
        activity's own yield (and its yield before the price response, yields_scen), its own intensity factor and the
        "__credit__" factor (+ static data, the manure trade, _loss_base_key), so those form the key; the supply models
        ask for it hundreds of thousands of times per run. techn_fact: (tf, ned) of a technology variant of the
        activity (compute_nitrogen_balance), None: the mean technology."""
        y = yields.get(activity) if hasattr(yields, "get") else None
        ys = yields_scen.get(activity) if hasattr(yields_scen, "get") else None
        mi = n_intensity or {}
        tfk = None if techn_fact is None else (float(techn_fact[0]), float(techn_fact[1]))
        key = (region, activity, None if y is None else float(y), None if ys is None else float(ys),
               mi.get(activity), mi.get("__credit__"), bool(getattr(self.seen, "manure_trade_on", True)),
               str(_settings().get("supply.manure_base_trade")), tfk, self._loss_base_key())
        memo = _est.setdefault(self.par, "unit_nb_memo", {})
        r = memo.get(key)
        if r is None:
            r = self.compute_nitrogen_balance({activity: 1.0}, yields, region, n_intensity, yields_scen=yields_scen,
                                              unit=True, techn_fact=None if tfk is None else {activity: tfk})
            memo[key] = r
        return dict(r)

    def nitrogen_balance_constants(self, region: str, yields=None, n_intensity: Optional[Dict[str, float]] = None,
                                   yields_scen=None) -> Dict[str, float]:
        """The part of the region's balance that no activity carries: with supply.manure_base_trade "capri" the base
        manure trade (CAPRI's trade variables at the calibration point; base imports - base exports in the organic
        input and manure applied, the mineral N they displace, the surplus), the balance of no activity at all; zero
        with "shares", where the units carry the trade. A region's total is the units' sum plus these (K167)."""
        if str(_settings().get("supply.manure_base_trade")) != "capri":
            return {}
        return self.compute_nitrogen_balance({}, yields if yields is not None else {}, region, n_intensity,
                                             yields_scen=yields_scen)

    def compute_nitrogen_balance(
        self,
        activities: pd.Series,
        yields: pd.Series,
        region: str,
        n_intensity: Optional[Dict[str, float]] = None,
        yields_scen=None,
        unit: bool = False,
        techn_fact: Optional[Dict[str, tuple]] = None,
    ) -> Dict[str, float]:
        """
        Compute soil nitrogen balance (OECD/Eurostat methodology).

        Crop need per ha follows the yield by CAPRI's rule (capri_mod.fert.npk.need_yield_factor); yields_scen: the
        crops' yields before the price response (the straw part of the need follows those), None: the yields.
        techn_fact: {crop: (tf, ned)} for a technology variant A of the crop (the mix columns): tf its yield factor
        p_technFact(crop, yield, A) (T1 +0.2, T2 -0.2), on the removal, residues and fixation as CAPRI's rows put it
        (_crop_n_at_yields), and ned its need over the mean technology's (NUTNED_'s SQRT(1 + tf) x (1 + tf) over the
        LEVL-weighted mean: 1 +- need_diff / 2 of techn_mix_2030.csv); None: the crops' mean technology.

        N inputs:
          - Mineral fertilizer
          - Organic manure
          - Biological N fixation (legumes)
          - Atmospheric deposition
          - Other organic inputs

        N outputs:
          - Crop N uptake (= yield × N content coefficient)
          - N in animal products

        Surplus = Inputs - Outputs (kg N / ha)
        """
        from capri_mod.supply.equations.supply_model import n_surplus as _ns   # CAPRI's terms (e_EXCRET, e_EXPPRD, ...)
        n = {}

        # --- Inputs ---
        # Mineral fertilizer (from nutrient coefficients × area)
        n_mineral = 0.0
        # CAPRI reports mineral (NMIN) and manure (NMAN) nitrogen separately per
        # activity and region; their EU totals, 9.47 and 5.89 Mt N, match the
        # real ~10.8 and ~7. Regional rates matter: a single EU-wide table gave
        # German regions EU-average fertilisation and a surplus of 14 kg N/ha
        # where Germany's is among Europe's highest.
        _reg_n = self.data.get("mineral_n_regional") if hasattr(self, "data") else None
        _sub = self._substitution(region)
        # fixed per-region data, cached as plain dicts (identical values; pandas
        # row and cell access dominated the cost of this function)
        _ybase = self._cached_row("yields", region)
        _regn = self._cached_row("mineral_n_regional", region)
        if hasattr(activities, "to_dict"):
            activities = activities.to_dict()
        if hasattr(yields, "to_dict"):
            yields = yields.to_dict()
        if hasattr(yields_scen, "to_dict"):
            yields_scen = yields_scen.to_dict()
        _ysc = yields_scen if hasattr(yields_scen, "get") else {}

        def _nyf(c_, y0_, y_):
            ys_ = _ysc.get(c_)
            return need_yield_factor(region, c_, y0_, y_, None if ys_ is None else float(ys_), "N")
        n_mineral_plain = 0.0
        n_need_manure_part = 0.0
        n_need_w = 0.0                      # crop need weight: base mineral rate x intensity x need factor of yield
        _M0, _A0, _ = self._need_base(region) if _sub is not None else (0.0, 0.0, 0.0)
        _sub_w = (_sub[1] * _A0 / _M0) if (_sub is not None and _M0 > 0) else 0.0
        # Crop factors (n_intensity[crop]) = organic share x technology factor scale the crop's
        # own mineral rate; the parts of need covered by manure and residues scale with the
        # technology factor alone ("__credit__"). Organic land uses no mineral N (CAPRI
        # organic_minfert_redu.gms) but its need is still met by manure and residues, so mineral
        # N falls by the organic share of the MINERAL rate - scaling the whole need cut it by up
        # to twice the mineral actually applied where manure covers most need.
        _fc = float((n_intensity or {}).get("__credit__", 1.0))
        for crop in CROPS:
            area = activities.get(crop, 0.0)
            _m = float((n_intensity or {}).get(crop, 1.0))
            # need follows yield by CAPRI's rule (fert/fertned.gms; need_yield_factor)
            _sq = 1.0
            if _sub is not None and area > 0 and _ybase is not None:
                _y0 = float(_ybase.get(crop, 0.0)); _y = float(yields.get(crop, _y0)) if hasattr(yields, "get") else _y0
                if _y0 > 0 and _y > 0:
                    _sq = _nyf(crop, _y0, _y)
            # a technology variant's need over the mean technology's: NUTNED_'s SQRT(1 + tf) x (1 + tf) over its
            # LEVL-weighted mean (supply_model.gms l. 1129-1137; techn_mix_2030.csv need_diff)
            _sq *= float((techn_fact or {}).get(crop, (0.0, 1.0))[1])
            rate = self._base_mineral_rate(region, crop) if area > 0 else 0.0
            n_mineral_plain += area * rate * _m
            n_mineral += area * rate * _m * _sq
            _w = self._need_weight(region, crop) if (area > 0 and _sub is not None) else 0.0
            if crop not in self.OWN_RESIDUE_CROPS:
                n_need_w += area * _w * _fc * _sq
            if _sub is not None and area > 0:
                # the manure-covered part of need, spread over crops BY NEED (CAPRI
                # fertDistExcr_): sub[1] per ha of base cropland = sub[1] x A0 / M0 per
                # unit of need; fallow carries none
                n_need_manure_part += area * _w * _fc * _sq * _sub_w

        # Organic N from manure
        n_organic = 0.0
        n_housing_loss = 0.0          # CAPRI GASANI + RUNANI: lost before application (the pool's start, ghg.py)
        _ls = self._manure_loss_shares(region)
        for animal in ANIMALS:
            # Activity levels are in 1000 head and _n_excretion returns kg N per
            # head per year (DCOW ~105, matching the literature 100-120), so the
            # product is already in the same 1000-kg-N unit as every other term
            # here (deposition is area in 1000 ha x 20 kg/ha). The previous
            # `heads * 1000 ... / 1e6` divided by a further 1000 and left manure
            # N at effectively ZERO in the balance — FR10 showed 0.0 kg N/ha of
            # organic input against a real EU average near 55.
            heads_1000 = activities.get(animal, 0.0)
            n_excr = self._n_excretion(region, animal)
            n_organic += _ns.e_EXCRET(heads_1000, n_excr)
            n_housing_loss += _ns.e_GASRUNANI(heads_1000, n_excr, float(_ls.get(animal, 0.0)))
        # MANURE TRADE (CAPRI's manExportOrAppl_): exporting regions keep
        # (1 - export share) of their manure N, importing regions receive
        # manure spread over their cropland. Shares from CAPRI's 2030 reference
        # (tools/build/build_manure_trade_base.py: 1.2 Mt N traded between regions).
        # only where the run trades manure (CAPRI's manureTradeNew; a scenario setting held for its baseline: without
        # it, as JRC121368's CAPRI, every region keeps all its manure, the manure trade at CAPRI's reference)
        _mt = self.data.get("manure_trade") if (hasattr(self, "data") and getattr(self.seen, "manure_trade_on", True)) else None
        _exp_sh, _imp_ha = 0.0, 0.0
        _trade_lvl = None
        if _mt is not None and region in getattr(_mt, "index", []):
            if str(_settings().get("supply.manure_base_trade")) == "capri":
                # CAPRI's ManureNPK_ / SURTOT: exports and imports are levels of the region (v_manureExports,
                # v_manureImports; at the calibration point CAPRI's 2030 reference trade), not shares of the current
                # herd or crop area: the totals carry them, a unit's balance (unit=True) does not (K167)
                _trade_lvl = (0.0, 0.0) if unit else self.base_manure_trade(region)
            else:
                _exp_sh = float(_mt.at[region, "export_share"])
                _imp_ha = float(_mt.at[region, "import_kg_n_per_ha"])
        n_excretion = n_organic                      # CAPRI's EXCRET (reports/calc_nbalance.gms), before the trade
        n_organic *= max(0.0, 1.0 - _exp_sh)
        if _trade_lvl is not None:
            n_organic -= _trade_lvl[0]

        # CAPRI's crop removal, crop residues and biological fixation per crop and region
        # (supply_model.gms e_EXPPRD, e_CRESID, e_BIOFIX; 2030 reference coefficients,
        # capri_crop_n_coefs_2030.csv), at the current yields as CAPRI's data move with them
        # (fert/fertned.gms rerun: _crop_n_at_yields; K189). Replaces the hard-coded N
        # contents per tonne (wheat 20 kg/t, default 10) and fixation rates, which removed
        # 40% more N than CAPRI's net removal and left out the residue input.
        _cn = self._capri_crop_n(region)
        n_residues = 0.0
        _own_need = _own_res = 0.0
        n_crop_uptake_c = n_fix_c = 0.0
        n_fix_n2o_basis = 0.0
        _fxr = (getattr(type(self), "_CROP_N_FIXN2O", None) or {}).get(self._crop_n_region(region), {}) if _cn else {}
        if _cn:
            for crop in CROPS:
                area = activities.get(crop, 0.0)
                co = _cn.get(crop)
                if area <= 0 or co is None:
                    continue
                _nf = 1.0
                _y0 = _y = 0.0
                if _ybase is not None:
                    _y0 = float(_ybase.get(crop, 0.0) or 0.0)
                    _y = float(yields.get(crop, _y0) or 0.0) if hasattr(yields, "get") else _y0
                    if _y0 > 0 and _y >= 0:
                        _nf = _nyf(crop, _y0, _y) if _y > 0 else 0.0
                _ysc_c = _ysc.get(crop)
                _tf, _ned = (techn_fact or {}).get(crop, (0.0, 1.0))
                rem_, res_, fix_ = self._crop_n_at_yields(region, crop, co, _y0, _y,
                                                          None if _ysc_c is None else float(_ysc_c), _tf)
                n_crop_uptake_c += _ns.e_EXPPRD(area, rem_, 1.0)
                n_residues += _ns.e_CRESID(area, res_, 1.0)
                if crop in self.OWN_RESIDUE_CROPS:
                    # own residues cover own need: base credit x intensity x CAPRI's need factor of the
                    # yield (x NUTNED_'s technology terms) on the need side, residues actually left on the credit side
                    _fc_ = float((n_intensity or {}).get("__credit__", 1.0))
                    _own_need += area * co[1] * _fc_ * _nf * float(_ned)
                    _own_res += _ns.e_CRESID(area, res_, 1.0)
                n_fix_c += _ns.e_BIOFIX(area, fix_, 1.0)
                n_fix_n2o_basis += _ns.e_BIOFIX(area, fix_, 1.0) * float(_fxr.get(crop, 1.0))

        # Biological N fixation: CAPRI's per crop and region (BIOFIX, _capri_crop_n)
        if not _cn and any(activities.get(c, 0.0) > 0 for c in CROPS):
            raise RuntimeError(f"no CAPRI crop N coefficients for {region} ({_sim_name('capri_crop_n_coefs_{SIMY}.csv')})")
        n_fixation = n_fix_c

        # Atmospheric deposition (~20 kg N/ha/year EU average)
        total_uaa = sum(activities.get(a, 0.0) for a in CROPS)
        # Atmospheric deposition per region from CAPRI's 2030 reference
        # (EMEP-based; median 10 kg N/ha, 1-48 by region), replacing a flat
        # 20 kg N/ha that put EU deposition at 1.8x CAPRI's.
        _dep = self.data.get("n_deposition_regional") if hasattr(self, "data") else None
        _dep_ha = 0.0
        if total_uaa > 0 and (_dep is None or region not in getattr(_dep, "index", [])):
            raise RuntimeError(f"no CAPRI deposition for {region} (n_deposition_regional_<year>.csv)")
        if _dep is not None and region in getattr(_dep, "index", []):
            _v = float(_dep.at[region, "deposition_kg_n_per_ha"])
            if _v == _v and _v >= 0:
                _dep_ha = _v
        n_deposition = _ns.e_ATMOSD(total_uaa, _dep_ha)

        n_manure_import = sum(activities.get(a, 0.0) for a in CROPS) * _imp_ha
        if _trade_lvl is not None:
            n_manure_import = _trade_lvl[1]
        # MINERAL FERTILISER FOLLOWS CROP NEED (CAPRI supply_model.gms NUTNED_):
        # mineral N covers what manure, residues and deposition leave of the
        # crops' need, each net of losses. Linearised around the base: crops
        # carry the share of their need that manure covered at base, and the
        # manure actually available displaces mineral N at
        # availability / efficiency (median 0.44 / 0.91 across CAPRI regions).
        # At base the total equals the previous mineral input exactly. When
        # herds shrink mineral N rises; when cropland shrinks it falls by the
        # crop's full need. A region total is clipped at zero; single-animal
        # unit balances are not - their negative term IS the displacement.
        # Fertiliser technologies raise the efficiency of MINERAL N (CAPRI: mineral x (1 + E)
        # covers what need leaves after manure and residues), so they shrink the mineral N
        # net of those credits: need and credits scale with the same factor ("__credit__", the
        # regional technology factor; the crops' own factors carry it on their mineral rate).
        # Scaling only the need side made a technology save mineral N it never displaced -
        # up to 2x the mineral actually applied where manure and residues cover most need.
        if _sub is not None:
            n_mineral += n_need_manure_part - _fc * _sub[0] * (n_organic + n_manure_import)
            if total_uaa > 0:
                n_mineral = max(n_mineral, 0.0)
        # (after the manure clip: a linear term, so one crop's unit balance carries its own
        # displacement, as an animal's carries its manure's)
        # CROP RESIDUES displace mineral N as manure does (CAPRI NUTNED_: residue and deposition N
        # count towards crop need at their availability, 1 - nutNed_cres_unavailable / (CRESID +
        # ATMOSD), ~0.75). Arable residues are pooled and spread over arable crops by need (at
        # base every arable crop carries the pool's credit in proportion to its need, fallow
        # none); grassland and permanent crops keep their own (CAPRI eq. 5.10). A crop mix or
        # yield that leaves more residues lowers the mineral N needed.
        if _cn and _sub is not None:
            _ar, _r0 = self._residue_availability(region)
            if _ar > 0:
                n_mineral += _ar * (_r0 * n_need_w - _fc * (n_residues - _own_res))   # arable pool
                n_mineral += _ar * (_own_need - _fc * _own_res)                       # grass, permanent
        total_inputs = n_mineral + n_organic + n_fixation + n_deposition + n_manure_import + n_residues

        # --- Outputs ---
        # Crop N uptake: CAPRI's per crop and region (_capri_crop_n)
        n_crop_uptake = n_crop_uptake_c
        # N in livestock products
        # N in livestock products: CAPRI's CRPR_EXPT per head (fert/calc_nexport.gms; livestock_n_export_coef.csv,
        # tools/build/build_livestock_n_export_coef.py) x heads. Until 23 October 2026: 25% of excreted N (no source)
        n_animal_output = self._n_animal_products(region, activities)

        # GROSS NITROGEN BALANCE outputs are crop and fodder removals only
        # (OECD/Eurostat; CAPRI's land and soil budgets, Koeble et al. 2026,
        # Table 4). Excretion already excludes the N retained in animal
        # products, so subtracting a share of it double-counted - and made every
        # animal look 25% cleaner in the nitrogen constraint. Reported only.
        total_outputs = n_crop_uptake

        # Balance
        surplus = total_inputs - total_outputs
        nue = total_outputs / max(total_inputs, 1.0)

        return {
            "n_mineral_input": n_mineral,
            "n_mineral_plain": n_mineral_plain,
            "n_organic_input": n_organic,
            "n_fixation": n_fixation,
            # the base of CAPRI's reported fixation N2O (gases.gms N2OFIX: reported NITF x BioFix x the technology), t N
            "n_fixation_n2o_basis": n_fix_n2o_basis,
            "n_crop_residues": n_residues,
            "n_deposition": n_deposition,
            "n_crop_uptake": n_crop_uptake,
            "n_animal_products": n_animal_output,
            "n_surplus": surplus,
            "n_use_efficiency": nue,
            # pools of CAPRI's fertiliser distribution (fertDistExcr_, fertDistCres_; inner model): manure N
            # applied in the region - CAPRI's v_ManureNPK: excreted, less the losses in housing and storage
            # (GASANI, RUNANI), less net exports (EXCRET - MTRADE - GASANI - RUNANI, exact in CAPRI's 2030
            # reference) - the arable residue pool, own residues of the permanent groups
            "n_manure_applied": n_organic + n_manure_import - n_housing_loss,
            "n_manure_import": n_manure_import,
            # CAPRI's EXCRET and MTRADE (the base trade's exports less imports; the trade columns' change added by the
            # environmental module): n_organic_input + n_manure_import = EXCRET - MTRADE
            "n_manure_excretion": n_excretion, "n_manure_net_export": n_excretion - n_organic - n_manure_import,
            "n_manure_housing_loss": n_housing_loss,
            "n_residue_pool": (n_residues - _own_res) if _cn else 0.0,
            "n_own_residues": _own_res if _cn else 0.0,
        }

    def fert_distribution(self, region, acts, yields, nb, nb_raw, mineral_cap=None, mode_crops=None,
                          cal_priors=None, yields_scen=None) -> Optional[list]:
        """CAPRI's inner fertiliser distribution model for one region (capri_mod.fert.inner_fert_dist): mineral N
        (the balance's), manure N applied (the balance's own manure plus imports, after endogenous trade and the
        herd adjustments) and the arable residue pool, distributed over CAPRI's crop groups; needs at CAPRI's base
        per ha x area x NUTNED_'s need factor of the yield (fert/fertned.gms's on DATA, need_yield_factor, the additive
        part held: NUTNED_needYieldFactor). With the crop-specific mineral fertiliser reduction the
        "f2f" (mineral N) and "limCres" (residues) regulations apply. Rows: region, capri_region, ngrp, area_kha,
        mine/excr/cres kg_ha, mine_cap_kg_ha, cap_scale (> 1 where the accounts' mineral N exceeds the caps'
        capacity and the caps were scaled to report an allocation), converged. mode_crops: the crop areas CAPRI's
        prior modes are fixed at (the supply model's starting point; None: the current areas)."""
        from capri_mod.fert.inner_fert_dist import InnerFertDist
        inner = getattr(self.par, "inner_fert", None)
        if inner is None:
            inner = self.par.inner_fert = InnerFertDist()
        inner.set_variant(bool(getattr(self.seen, "manure_trade_on", True)))
        if cal_priors is not None and cal_priors[0][1] == inner.variant:
            inner._pri_cal[cal_priors[0]] = cal_priors[1]       # the regional model's calibrated priors
        if inner.capri_region(region) is None:
            return None
        if hasattr(acts, "to_dict"):
            acts = acts.to_dict()
        crops = {c: float(acts.get(c, 0.0) or 0.0) for c in CROPS if float(acts.get(c, 0.0) or 0.0) > 0}
        _yb = self._cached_row("yields", region) or {}
        # NUTNED_'s need factor of the yields: DATA(crop, NITF)'s, with v_cropNutNeedAddFact's part held (register
        # DEP-10 item 1b; the regional model's block, fertilisation.py)
        from capri_mod.fert.npk import NPKData
        from capri_mod.supply.equations.supply_model.nutrients import NUTNED_needYieldFactor
        _D = NPKData.get()
        _cr = _D.capri_region(region)
        fac = {}
        for c in crops:
            y0 = float(_yb.get(c, 0.0) or 0.0)
            y = float(yields.get(c, y0) or 0.0) if hasattr(yields, "get") else y0
            ys = yields_scen.get(c) if hasattr(yields_scen, "get") else None
            fac[c] = NUTNED_needYieldFactor(need_yield_factor(region, c, y0, y, None if ys is None else float(ys), "N"),
                                            _D.crop_coef(_cr, "N", c, "add_share") if _cr is not None else 0.0) \
                if (y0 > 0 and y > 0) else 1.0
        M = float(nb.get("n_mineral_input", 0.0))
        E = float(nb_raw.get("n_manure_applied", 0.0)) + float(nb.get("n_organic_input", 0.0)) \
            - float(nb_raw.get("n_organic_input", 0.0))
        # the N the ammonia options keep in housing, storage and spreading stays in the manure (CAPRI: lower GASANI,
        # higher v_ManureNPK) - set per region by the accounts above
        E += float(getattr(self.ev, "n_kept_last", getattr(self.ev, "nh3_saved_last", 0.0)) or 0.0)
        C = float(nb_raw.get("n_residue_pool", 0.0))
        av = float(self._residue_availability(region)[0] or 0.0)
        caps, gcaps = None, {}
        if mineral_cap and mineral_cap.get("group_caps"):
            gcaps = mineral_cap["group_caps"]
            caps = {(g, "MINE"): v for g, v in gcaps.items() if v > 0}
            for g, v in (mineral_cap.get("limcres") or {}).items():
                caps[(g, "CRES")] = v
        # each crop's own need (CAPRI's DATA(crop, NITF); none without a main-output yield, K185), so that a group's need
        # follows its crops' (InnerFertDist.crop_need_weight, K241)
        from capri_mod.supply.equations.fertned import DATA_FNUT
        cneed = {c: DATA_FNUT(_D.crop_coef(_cr, "N", c, "need_kg_ha"), float(yields.get(c, _yb.get(c, 0.0)) or 0.0)
                              if hasattr(yields, "get") else float(_yb.get(c, 0.0) or 0.0)) for c in crops} if _cr else None
        out = inner.allocate(region, crops, M, E, C, av, crop_factor=fac, caps=caps, mode_crop_areas=mode_crops,
                             crop_need=cneed)
        cap_scale = 1.0
        if caps and (out is None or not out["converged"]):
            # The supply model holds mineral N at most at the caps' capacity, sum_g cap_g x area_g; the beta
            # densities' support is open (x < cap), so at the capacity itself the regulated mode does not exist,
            # and the accounts' mineral N can exceed the row's by their own adjustments (catch crops, realised
            # yields; ~0.1%). Then the caps are scaled to leave 0.2% room, and the scale is reported.
            ar_ = inner.group_areas(region, crops)
            capa = sum(v * ar_.get(g, 0.0) for (g, s_), v in caps.items() if s_ == "MINE" and not isinstance(v, tuple))
            free = [g for g in ar_ if (g, "MINE") not in caps]
            if capa > 0 and not free:
                cap_scale = max(1.0, M / (float(_settings().get("fertiliser.cap_room")) * capa))
                caps2 = {k: (v * cap_scale if (k[1] == "MINE" and not isinstance(v, tuple)) else v) for k, v in caps.items()}
                out = inner.allocate(region, crops, M, E, C, av, crop_factor=fac, caps=caps2, mode_crop_areas=mode_crops)
        if out is None and caps:
            # regulations infeasible at this solution: report the unregulated allocation, flagged
            out = inner.allocate(region, crops, M, E, C, av, crop_factor=fac, mode_crop_areas=mode_crops)
            if out is not None:
                out["converged"] = False
        if out is None:
            return None
        rows = []
        for g, A in out["area"].items():
            ph = {s_: float(out["per_ha"].get((g, s_), 0.0)) for s_ in _FERT_SOURCES}
            rows.append(dict(region=region, capri_region=out["capri_region"], ngrp=g, area_kha=float(A),
                             mine_kg_ha=ph["MINE"], excr_kg_ha=ph["EXCR"], cres_kg_ha=ph["CRES"],
                             mine_cap_kg_ha=float(gcaps.get(g, float("nan"))) if gcaps else float("nan"),
                             cap_scale=cap_scale, converged=bool(out["converged"])))
        return rows

    def fert_side_factors(self, region, shares, nmin) -> Optional[Dict[str, float]]:
        """Emission factor multipliers on mineral N from CAPRI's nitrification-inhibitor side
        effects (capri_data/2017/abatement/fert_side_effects.csv, tools/build/build_fert_side_effects.py):
        F = 1 - w + w (1 - lit) (1 + NMIN), w = the option's share of mineral N. None when the
        region has no inhibitor adoption."""
        s = float((shares or {}).get("NITR_INH", 0.0) or 0.0)
        if not s > 0:
            return None
        cls = type(self)
        if cls._FERT_SIDE is None:
            tab = _inputs.current().csv("fert_side_effects.csv", "abatement")
            cls._FERT_SIDE = {(r.region, r.technology, r.item): float(r.value) for r in tab.itertuples()}
        tab = cls._FERT_SIDE
        lit = {i: tab.get((region, "NITR_INH", i)) for i in ("N2OSYN", "NH3SYN")}
        if any(v is None for v in lit.values()):
            return None
        nm = float((nmin or {}).get("NITR_INH", 0.0) or 0.0)
        s = min(s, 1.0)
        w = (s / (1.0 + nm)) / (s / (1.0 + nm) + 1.0 - s)
        from capri_mod.supply.equations.ghgmiti import p_ghgMiti_othImpact_mitisyn       # ghgMiti.gms l. 552-555
        return {i: p_ghgMiti_othImpact_mitisyn(v, nm, w) for i, v in lit.items()}

    def urea_effect(self, region, supply_result, frac=False):
        """(share, othImpact NH3SYN) of CAPRI's urea substitution in the supply result (urea_subst_option.csv, the
        region's member state), (0, 0) without; with frac, the member state's urea share (p_fracUseFert Ureum) or None."""
        v = getattr(supply_result, "urea_share", None)
        if v is None and not frac:
            return 0.0, 0.0
        t = _inputs.current().cached(
            "urea_subst_option", lambda inp: inp.csv("urea_subst_option.csv", "abatement/mitigation").set_index("ms"))
        from capri_mod.data.definitions import capri_ms
        ms = capri_ms(region)
        if ms not in t.index:
            return None if frac else (0.0, 0.0)
        if frac:
            return float(t.at[ms, "frac_urea"])
        return float(v), float(t.at[ms, "nh3_othimpact"])

    def legsh_effect(self, region, supply_result):
        """(share, othImpact BioFix) of CAPRI's legume share in temporary grassland in the supply result
        (legsh_option.csv, the region's member state's othImpact; envind/leg_share.gms), (0, 0) without."""
        v = getattr(supply_result, "legsh_share", None)
        if v is None:
            return 0.0, 0.0
        t = _inputs.current().cached(
            "legsh_option", lambda inp: inp.csv(_sim_name("legsh_option_{SIMY}.csv"),   # the run's year (K253)
                                                "abatement/mitigation").set_index("region"))
        if region not in t.index:
            return 0.0, 0.0
        return float(v), float(t.at[region, "othimpact_biofix"])

    def till_effects(self, region, supply_result):
        """The tillage options' effects at their initial shares and at the supply result's (envind/tillage.gms;
        tillage_options.csv): {"n2o": (sum othImpact N2OSYN x share at the initial shares, now; 0 where the solve's
        till_n2o_terms leave it out, register DEP-52), "slea": (... no3slea ...), "mlea": (...)}, or None (no shares)."""
        sh = getattr(supply_result, "till_shares", None) or {}
        if not sh:
            return None
        t = _inputs.current().cached(
            "tillage_options", lambda inp: inp.csv(_sim_name("tillage_options_{SIMY}.csv"), "abatement/mitigation"))
        rows = t[t["region"] == region]
        out = {"n2o": [0.0, 0.0], "slea": [0.0, 0.0], "mlea": [0.0, 0.0]}
        _tn, _tb = getattr(supply_result, "till_n2o_terms", None) or (True, True)   # (current, base), DEP-52
        for r in rows.itertuples(index=False):
            s1 = float(sh.get(str(r.technology), r.ini_share))
            for k_, c_ in (("n2o", "n2osyn"), ("slea", "no3slea"), ("mlea", "no3mlea")):
                v = float(getattr(r, c_))
                out[k_][0] += v * float(r.ini_share) * float(_tb or k_ != "n2o")
                out[k_][1] += v * s1 * float(_tn or k_ != "n2o")
        return {k_: tuple(v) for k_, v in out.items()}

    def biochar_leaching(self, region, supply_result):
        """biochar's term of LEACHN_'s second factor at the supply result's share (othImpact no3lea x v_Miti,
        biochar_option.csv), 0 without it (%ghgTechBioChar% off)."""
        v = (getattr(supply_result, "graz_biochar_shares", None) or {}).get("biochar")
        if not v:
            return 0.0
        t = _inputs.current().cached(
            # (its own key: the carbon report caches the table as read, with the region column, carbon_report.py
            # _option_rows)
            "biochar_option:by_region",
            lambda inp: inp.csv(_inputs.sim_name("biochar_option_{SIMY}.csv"), "abatement/mitigation").set_index("region"))
        return float(t.at[region, "no3lea"]) * float(v) if region in t.index else 0.0

    def biod_terms(self, region, supply_result, col):
        """The landscape features' othImpact col ("no3run" | "no3lea"), initial shares and the result's shares
        (landscape_options.csv's rows for the run's %ghgTechBuff%); empty lists without them (%ghgTechBiod% off)."""
        sh = getattr(supply_result, "biod_shares", None) or {}
        if not sh:
            return [], [], []
        from capri_mod.policy.endotech import effective as _eff
        t = _inputs.current().cached(
            "landscape_options",                                          # the run's year (K253)
            lambda inp: inp.csv(_inputs.sim_name("landscape_options_{SIMY}.csv"), "abatement/mitigation"))
        bf_ = 1 if float(_eff().get("ghgTechBuff", 0.0)) > 0 else 0
        r_ = [r for r in t[(t["region"] == region) & (t["buff"] == bf_)].itertuples(index=False)
              if str(r.technology) in sh]
        return ([float(getattr(r, col)) for r in r_], [float(r.ini_share) for r in r_],
                [float(sh[str(r.technology)]) for r in r_])

    def biod_leaching(self, region, supply_result):
        """LEACHN_'s landscape term (sum of no3lea x v_Miti, l. 3423) at the initial and the result's shares."""
        e, s0, s1 = self.biod_terms(region, supply_result, "no3lea")
        return (sum(a * b for a, b in zip(e, s0)), sum(a * b for a, b in zip(e, s1))) if e else (0.0, 0.0)

    def buff_factors(self, region, supply_result):
        """The buffer strips' and the landscape features' runoff factors at their initial shares and at the supply
        result's (envind/bufferStrips.gms, landscape.gms; buffer_strip_options.csv, landscape_options.csv): {"man":
        (base, now), "syn": (base, now)}, RUNSURFN_'s and APPLN_'s factor (n_flow.RUNSURFN_buffFactor) and
        RUNTOTNETF_'s (RUNTOTNETF_buffFactor); (1, 1) each where the result has neither option's shares (%ghgTechBuff%
        and %ghgTechBiod% off)."""
        sh = getattr(supply_result, "buff_shares", None) or {}
        eb, b0, b1 = self.biod_terms(region, supply_result, "no3run")
        if not sh and not eb:
            return {"man": (1.0, 1.0), "syn": (1.0, 1.0)}
        from capri_mod.supply.equations.supply_model.n_flow import RUNSURFN_buffFactor, RUNTOTNETF_buffFactor
        rows = []
        if sh:
            t = _inputs.current().cached(
                "buffer_strip_options",                                   # the run's year (K253)
                lambda inp: inp.csv(_inputs.sim_name("buffer_strip_options_{SIMY}.csv"), "abatement/mitigation"))
            rows = list(t[t["region"] == region].itertuples(index=False))
        out = {}
        for key, targ, col, f in (("man", "NO3MAN", "no3mrun", RUNSURFN_buffFactor),
                                  ("syn", "NO3SYN", "no3srun", RUNTOTNETF_buffFactor)):
            r_ = [r for r in rows if str(r.target) == targ]
            e = [float(getattr(r, col)) for r in r_]
            out[key] = (f(e, [float(r.ini_share) for r in r_], eb, b0),
                        f(e, [float(sh.get((str(r.technology), targ), r.ini_share)) for r in r_], eb, b1))
        return out

    def _winter_cover_now(self, region, supply_result):
        """(base, current) winter cover share (CAPRI's v_Miti(CATC, WinterCov)): the catch-crop share at the simulation
        year (cover_crops.csv catc_share_<SIMY>) and, under the catch-crop requirement, the required area over UAAR
        (supply result's cover_crops)."""
        cc = self.data.get("cover_crops") if hasattr(self, "data") else None
        w0 = 0.0
        if cc is not None and region in getattr(cc, "index", []):
            v = cc.at[region, _sim_name("catc_share_{SIMY}")]
            w0 = float(v) if v == v else 0.0
        cv = getattr(supply_result, "cover_crops", None) or {}
        w1 = float(cv["req"]) / float(cv["uaa"]) if cv.get("req") is not None and float(cv.get("uaa", 0.0) or 0.0) > 0 else w0
        if cv.get("cascade_share") is not None:
            w1 = float(cv["cascade_share"])         # the share the loss cascade takes (fixed in the Green Deal group, K170)
        return w0, w1

    def _mineral_n2o_n(self, region):
        """(direct, indirect) N2O-N per unit of mineral N: CAPRI's from the region's MITERRA fractions
        (n_cascade.mineral_n2o_n), else IPCC's EF1 and 10% x EF4."""
        c_ = _est.setdefault(self.par, "min_n2o_cache", {})
        if region not in c_:
            from capri_mod.supply import n_cascade as _nc, n_leaching as _nl
            rs = _nl.capri_region(region)
            dn = _nc.mineral_n2o_n(_nc.load()[1].get(rs, {}), EF_SOIL_N2O_INDIRECT) if rs else None
            c_[region] = dn if dn else (EF_SOIL_N2O_DIRECT, param("FRAC_GASF") * EF_SOIL_N2O_INDIRECT)
        return c_[region]

    def leaching(self, region, acts, nb, supply_result=None):
        """CAPRI's leaching share of the soil surplus (LEACHN_) and the N leached and run off from the fields that
        carries indirect N2O (gases.gms N2OLEA allocated to crops), capri_mod/supply/n_leaching.py. Returns {share,
        components (t N), n2o_n (t N2O-N), leached (t N below the root zone)} or None without CAPRI's data."""
        from capri_mod.supply import n_cascade as _nc, n_leaching as _nl
        from capri_mod.supply.equations.supply_model import n_flow as _nf, n_surplus as _ns
        from capri_mod.supply.equations.supply_model.n2o import GWPN2OLEA_
        from capri_mod.supply.supply_module import fert_side_value as _fsv
        rs = _nl.capri_region(region)
        d = _nl.load().get(rs) if rs else None
        if not d or d.get("exp_imp") is None:
            return None
        e = float(d["exp_imp"])
        _, G, _ = _nc.load()
        g = G.get(rs, {})
        wc0, wc1 = self._winter_cover_now(region, supply_result)
        fs = getattr(supply_result, "fert_tech_shares", None) or {}
        nmin = getattr(supply_result, "fert_nmin", None) or {}
        s_ni, s_nim = float(fs.get("NITR_INH", 0.0) or 0.0), float(fs.get("NITR_INH_MAN", 0.0) or 0.0)

        def _eff(tech, item, nm):
            v = _fsv(region, tech, item)
            return 0.0 if v is None else _nl.fert_effect(v, nm)
        e_slea = _eff("NITR_INH", "NO3SLEA", nmin.get("NITR_INH", 0.0))
        e_srun = _eff("NITR_INH", "NO3SRUN", nmin.get("NITR_INH", 0.0))
        # the options on applied manure (the inhibitor on manure, fertiliser timing on manure): sum_o s_o othImpact_o
        # of NO3MRUN, the application gases and NO3MLEA (nox.py manure_option_terms)
        man_mrun, man_appl, man_mlea = self.manure_option_terms(region, supply_result)
        # mineral N: CAPRI's NETF losses (GASTOTNETF_, RUNTOTNETF_ with winter cover and the inhibitor's NO3SRUN)
        M = float(nb.get("n_mineral_input", 0.0) or 0.0)
        bf = self.buff_factors(region, supply_result)
        nf = _nf.netf(g, float(g.get("run_surf", 0.0)),
                      m_run=(1.0 - param("WINTERCOV_NO3_REDUCTION") * wc1 - s_ni * e_srun) * bf["syn"][1])
        ms = self._option_shares(supply_result)
        an1 = self._leach_animals(region, acts, ms, wc1, fert_mrun=man_mrun, buff=bf["man"][1], fert_appl=man_appl)
        an0 = self._leach_animals(region, acts, ms, wc0, initial=True, buff=bf["man"][0])
        # the manure applied as the NLP's pool (ManureNPK_ with ManureNPK_ammKept): the balance's, plus the N the options
        # keep through the cascade (ev.n_kept_last: the ammonia options and those on applied manure, _amm_record)
        man_net = float(nb.get("n_manure_applied", 0.0) or 0.0) + float(getattr(self.ev, "n_kept_last", 0.0) or 0.0)
        # CAPRI's nminInputSh_ and nmanInputSh_ (n_surplus.py): the mineral N kept and the manure applied over the N input
        nmin_kept = M * (1.0 - nf["GasRunTot"])
        den = _ns.nminInputSh_den(nmin_kept, man_net, float(nb.get("n_crop_residues", 0.0) or 0.0)
                                  + float(nb.get("n_deposition", 0.0) or 0.0), nf["N2O"],
                                  float(nb.get("n_fixation_catch_crops", 0.0) or 0.0))
        nmin_sh = _ns.nminInputSh_(nmin_kept, den)
        nman_sh = _ns.nmanInputSh_(man_net, den)

        # LEACHN_'s first factor with AMMOAGG_'s v_ammoAppLeaAgg, now and at CAPRI's initial shares (n_flow.py)
        b_now = _nf.LEACHN_B1(wc1, _nf.AMMOAGG_(an1), nmin_sh, nman_sh, s_ni * e_slea, man_mlea)
        # (at CAPRI's initial shares with the current input shares, as B2 below: CAPRI's agg is weighted by nmanSh,
        # K238)
        b_ini = _nf.LEACHN_B1(wc0, _nf.AMMOAGG_(an0), nmin_sh, nman_sh)
        L = _nl.share(rs, b_now, b_ini)
        if L is None:
            return None
        # LEACHN_'s second factor, the tillage options (envind/tillage.gms l. 563-564): at their shares against the
        # initial shares, CAPRI's ini run having them there (REGISTERED: both with the current input shares)
        tl_ = self.till_effects(region, supply_result)
        # and biochar's and the landscape features' (LEACHN_ l. 3423-3424): no3lea x share, against CAPRI's ini run,
        # which has neither (biochar's initial share 0, the features fixed at 0 there)
        bl_ = self.biochar_leaching(region, supply_result)
        dl_ = self.biod_leaching(region, supply_result)[1]
        if tl_ is not None or bl_ or dl_:
            tl_ = tl_ or {"slea": (0.0, 0.0), "mlea": (0.0, 0.0)}
            b2_now = _nf.LEACHN_B2(nmin_sh, nman_sh, tl_["slea"][1], tl_["mlea"][1], bl_, dl_)
            b2_ini = _nf.LEACHN_B2(nmin_sh, nman_sh, tl_["slea"][0], tl_["mlea"][0])
            if b2_ini > 0:
                L = max(0.0, L * b2_now / b2_ini)
        comp = _nl.crop_n(M, nf["RunTot"], nf["GasRunTot"], nf["N2O"], [(n, r_, gr) for n, r_, gr, *_ in an1],
                          -float(nb.get("n_manure_import", 0.0) or 0.0),
                          float(nb.get("n_crop_residues", 0.0) or 0.0) + float(nb.get("n_deposition", 0.0) or 0.0),
                          float(nb.get("n_fixation", 0.0) or 0.0), L, e)
        tot = sum(comp.values())
        # CAPRI's supply-model rows NO3RUN_ (the whole runoff, the housing runoff included) and NO3LEA_ (l. 3592-3609)
        from capri_mod.supply.equations.supply_model.air_water import NO3RUN_
        no3run = sum(NO3RUN_(M, nf["RunTot"], [(n, rs_ + rh_) for n, rs_, _g, _a, rh_ in an1]).values())
        no3lea = sum(v for k, v in comp.items() if k.endswith("_lea"))
        return {"share": L, "b1": b_now, "b1_ini": b_ini, "components": comp, "n_runoff_leached": tot,
                "n2o_n": GWPN2OLEA_(tot, param("EF5_LEACHING_N2O")), "no3_run": no3run, "no3_lea": no3lea}
