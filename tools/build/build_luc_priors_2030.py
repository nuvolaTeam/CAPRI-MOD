r"""CAPRI's simulation priors of the land-use change estimation of the EU's supply units (supply/prep_sim_luc.gms
l. 226-412): the prior mode of each of the 36 transitions and its density (gamma, or a spike fixing the transition at
its mode), as CAPRI's 2030 simulation builds them.

Inputs, from the raw set nuvolaTeam/capri-mod-raw (a local copy of its capri/ folder with --raw, else the two files
downloaded; huggingface_hub, its own token file, never printed):
- results/simini/sim_ini_21730/DATA.parquet: per unit the transitions and the land-use classes at "BAS" (CAPREG's
  base-year matrix), the classes and ARTO at "Y";
- dat/envind/transition_matrix_EU28/p_luc_matrix.parquet: the EU default matrix of transition probabilities (on the raw
  set since 11 November 2026; the project lead's copy of 29 November 2026 has the same SHA-256);
and CAPRI's 2030 reference's initial classes and annual factor (capri_data's environment/luc_2030.csv: INIxxx, step;
CAPRI's %initialLUfile% gives the initial land use, prep_sim_luc.gms l. 170-178, so p_lucAnnualFac_sup is CUR - INI =
5).

Output: capri_data/baselines/capri_greendeal_ref/1730/environment/luc_priors_2030.csv (capri_region, lucpos, mode:
1000 ha, per year for a change; density: gamma | spike).

Checked (capri_mod/tests/test_capri.py test_luc_priors_give_capris_2030_transitions): with these priors CAPRI's
first-order system (capri_mod/market/luc.py solve_region) at CAPRI's 2030 classes gives CAPRI's 2030 transitions in
all 250 units within 3.6e-10 (29 November 2026). The mode the model took until then, CAPRI's 2030 solution itself,
gives the same posterior at any land (gamma priors at relative standard error 1; KNOWN_ISSUES K223) but for the spike
transitions with a positive mode, and exists only for a year CAPRI has solved: these priors are the form another
simulation year or the model's own baseline needs.

    python tools/build/build_luc_priors_2030.py [--raw RAW_DIR]
    python tools/build/build_luc_priors_2030.py --year 2017     (a base-year run, KNOWN_ISSUES K252: CAPREG's 2017 data
        as "BAS" and "Y", the step and initial classes of luc_2017.csv, tools/build/build_luc_2030.py --year 2017)
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
sys.path.insert(0, str(ROOT))
from capri_mod.csvio import read_csv  # noqa: E402  (exact float reads)

ENV = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment"
OUT = ENV / "luc_priors_2030.csv"
RAW_REPO = "nuvolaTeam/capri-mod-raw"
RAW_DATA = "results/simini/sim_ini_21730/DATA.parquet"
RAW_MATRIX = "dat/envind/transition_matrix_EU28/p_luc_matrix.parquet"
#: CAPRI's initial classes (iniLU_to_luClass)
INI = {"INICRP": "CROP", "INIFOR": "FORE", "INIART": "ARTIF", "INIGRS": "GRSLND", "INIWET": "WETLND", "INIRES": "RESLND"}
CLASSES = ("FORE", "ARTIF", "CROP", "WETLND", "GRSLND", "RESLND")
#: p_shFstInSec(r, "meanFromEU", "priorLUC") (prep_sim_luc.gms l. 140)
MEAN_FROM_EU = 0.1


def sets():
    """CAPRI's LUCpos, LUC (the changes), noLUC (the remaining), the initial and final class of each transition."""
    from capri_mod.data.definitions import capri_pairs, capri_set
    frm = {lp: INI.get(c, c) for lp, c in capri_pairs("luc_from_luClass")}
    return list(capri_set("LUCpos")), set(capri_set("LUC")), set(capri_set("noLUC")), frm, dict(capri_pairs("luc_to_luClass"))


def p_luc_matrix_adjusted(p, f, LUCPOS, OFF, DIAG, FROM):
    r"""The transition probabilities over the annual factor's horizon: the changes x f, each remaining class the
    residual within [0.6, 0.999], each initial class's row rescaled to sum to 1 (the region's matrix, l. 236-247; the
    EU default matrix the same, l. 267-280).

    CAPRI's GAMS (supply/prep_sim_luc.gms l. 236-247, 267-280):

        *     Simple rule for priors: Linearly increase annual probabilities with time horizon
           p_luc_matrix_sup(Luc,%regions%)= p_luc_matrix_sup(Luc,%regions%) * p_lucAnnualFac_sup(luc);

        *     Residual calculation for diagonal with some bounds
           p_luc_matrix_sup(noLuc,%regions%)=max(0.6, min(0.999, 1 - sum(luc_from_sameLuClass(noluc,luc), p_luc_matrix_sup(Luc,%regions%))));
        *     Sum of adjusted probabilities from some luClass (should be close to 1)
           p_luc_matrix_sup(luclass,%regions%)=sum(luc_from_LuClass(lucPos,luClass), p_luc_matrix_sup(lucPos,%regions%));

        *     Scale adjusted probabilities (for transition horizon "CUR"-"INI") such that they (really) sum up to one
           p_luc_matrix_sup(lucPos,%regions%) $ sum(luc_from_luClass(lucPos,luClass), p_luc_matrix_sup(luClass,%regions%))
                                      = p_luc_matrix_sup(lucPos,%regions%)
                                       /sum(luc_from_luClass(lucPos,LuClass), p_luc_matrix_sup(luClass,%regions%));
        *     Simple rule for priors: Linearly increase annual probabilities with time horizon
           p_luc_matrix(Luc,"default")= p_luc_matrix(Luc,"default") * p_lucAnnualFac_sup(luc);

        *     Residual calculation for diagonal with some bounds
           p_luc_matrix(noLuc,"default")=max(0.6, min(0.999, 1 - sum(luc_from_sameLuClass(noluc,luc), p_luc_matrix(Luc,"default"))));

        *     Sum of adjusted probabilities from some luClass (should be close to 1)
           p_luc_matrix(luclass,"default")=sum(luc_from_LuClass(lucPos,luClass), p_luc_matrix(Lucpos,"default"));


        *     Scale adjusted probabilities (for transition horizon "CUR"-"INI") such that they (really) sum up to one
           p_luc_matrix(lucPos,"default") $ sum(luc_from_luClass(lucPos,luClass), p_luc_matrix(luClass,"default"))
                                          = p_luc_matrix(lucPos,"default")
                                           /sum(luc_from_luClass(lucPos,LuClass), p_luc_matrix(luClass,"default"));
    """
    q = {lp: (float(p.get(lp, 0.0)) * f if lp in OFF else 0.0) for lp in LUCPOS}
    for d in DIAG:
        c = FROM[d]
        q[d] = max(0.6, min(0.999, 1 - sum(q[lp] for lp in OFF if FROM[lp] == c)))
    for c in set(FROM.values()):
        s = sum(q[lp] for lp in LUCPOS if FROM[lp] == c)
        if s:
            for lp in LUCPOS:
                if FROM[lp] == c:
                    q[lp] /= s
    return q


def p_luc_matrix_sup(lucpos_bas, classes_bas, LUCPOS, FROM):
    r"""The region's base-year transition probabilities: CAPREG's transitions at "BAS" over their initial class at
    "BAS" (data(iniLu, bas) = the class's, l. 227).

    CAPRI's GAMS (supply/prep_sim_luc.gms l. 226-233):

        $iftheni.task4 not '%task%'=='Build regional database'
           data(%regions%,iniLu,"levl","bas") = sum(iniLU_to_luClass(iniLU,LUclass),data(%REGIONS%,luClass,"levl","bas"));
        $endif.task4

        * Mok: dolloar control possible as checked before if data bas is available for main luclasses and artif
            p_luc_matrix_sup(lucpos,%regions%)$ SUM(LUC_from_LUclass(lucPos,inilu), data(%regions%,iniLu,"levl","bas")  )
                                         = data(%regions%,lucpos,"levl","bas")
                                         / SUM(LUC_from_LUclass(lucPos,inilu), data(%regions%,iniLu,"levl","bas"));
    """
    return {lp: lucpos_bas.get(lp, 0.0) / classes_bas[FROM[lp]] for lp in LUCPOS if classes_bas.get(FROM[lp])}


def observed_and_mean(p_sup, p_eu, ini, f, LUCPOS, OFF, FROM):
    r"""The transitions the two matrices imply: probability x the initial class's land / the annual factor (changes per
    year).

    CAPRI's GAMS (supply/prep_sim_luc.gms l. 254-259, 283-288):

           data(%regions%,lucPos,"levl","observed")
               = p_luc_matrix_sup(LUCpos,%regions%)
                * sum(LUC_FROM_LUclass(lucPos,luClass),p_lucPrior("initialLandUse",%regions%,LUclass,"T"))
        *      Scaling factor for time horizon to return to annual LUC offdiagonal (Scaling factor = 1 on diagonal, no effect here)
                      /p_lucAnnualFac_sup(lucPos)
                    ;
           data(%regions%,LUCpos,"levl","mean") = p_luc_matrix(LUCpos,"default")
                     * sum(LUC_FROM_LUclass(LUCpos,LUclass),p_lucPrior("initialLandUse",%regions%,LUclass,"T"))
        *      Scaling factor for time horizon to return to annual LUC offdiagonal (Scaling factor = 1 on diagonal, no effect here)
                     /p_lucAnnualFac_sup(lucPos)

                      ;
    """
    fac = lambda lp: f if lp in OFF else 1.0
    return ({lp: p_sup.get(lp, 0.0) * ini[FROM[lp]] / fac(lp) for lp in LUCPOS},
            {lp: p_eu.get(lp, 0.0) * ini[FROM[lp]] / fac(lp) for lp in LUCPOS})


def observed_weighted(obs, mean, classes_bas, lucpos_y, LUCPOS, TO):
    r"""The prior transitions: 0.9 x the region's and 0.1 x the EU default's where the final class has land at "BAS"
    (otherwise the transition keeps its "Y" value), scaled so that the transitions over the horizon add up to ARTO.

    CAPRI's GAMS (supply/prep_sim_luc.gms l. 292-298, 305-311):

           data(%regions%,LUCpos,"levl","y")  $ sum(luc_to_luClass(lucPos,LUclass),data(%regions%,LUclass,"levl","bas"))
        *         wgt is assigned above in section on shares
             = (1-p_shFstInSec(%regions%,"meanFromEU","priorLUC"))
            * data(%regions%,lucPos,"levl","observed")
             + (  p_shFstInSec(%regions%,"meanFromEU","priorLUC"))
             *   data(%regions%,LUCpos,"levl","mean")
            ;
         data(%REGIONS%,LUCpos,"levl","y") $ sum(lucpos1, data(%REGIONS%,LUCpos1,"levl","y"))
                     =data(%REGIONS%,LUCpos,"levl","y")
                     * (data(%REGIONS%,"ARTO","levl","y")
                     /sum(lucpos1, data(%REGIONS%,LUCpos1,"levl","y")
        *      Scaling factor for time horizon to return to total LUC offdiagonal (Scaling factor = 1 on diagonal, no effect here)
        *      Note: Multiplication gives now LUC for CUR-INI and aggregates with total noLUC to ARTO
                                  *p_lucAnnualFac_sup(lucPos1) ) );
    """
    return {lp: ((1 - MEAN_FROM_EU) * obs[lp] + MEAN_FROM_EU * mean[lp]) if classes_bas.get(TO[lp])
            else lucpos_y.get(lp, 0.0) for lp in LUCPOS}


def lucPrior_mode(y, final_y, ini, LUCPOS, TO, FROM):
    r"""p_lucPrior(mode): the prior transition, 0 into a class without land at "Y" or from one without initial land.

    CAPRI's GAMS (supply/prep_sim_luc.gms l. 325-331):

          p_lucPrior("mode",%regions%,LUCpos,"T")                  = p_lucPrior("observed",%regions%,LUCpos,"T")
        *                                                          transitions into a luClass with zero final value are impossible
                                                                   $ ( sum(luc_to_luClass(lucPos,LUclass),
                                                                                   data(%regions%,LUclass,"levl","y"))
        *                                                          transitions from a luClass with zero initial value are impossible
                                                                     $ sum(luc_from_luClass(lucPos,LUclass),
                                                                                   p_lucPrior("initialLandUse",%regions%,LUclass,"T")));
    """
    return {lp: (y[lp] if final_y.get(TO[lp]) and ini.get(FROM[lp]) else 0.0) for lp in LUCPOS}


def spike_rounds(mode, LUCPOS, TO, FROM, rounds=10):
    r"""The densities: gamma, a spike where the mode is 0, and in ten rounds the smallest transition of at most 1e-4
    (1000 ha) made a spike where its final class's and its initial class's columns keep at least three non-spike
    transitions (with it). Returns {lucpos: True for a spike}.

    CAPRI's GAMS (supply/prep_sim_luc.gms l. 337-342, 347-370):

          p_lucPrior("distributionFamily",%regions%,LUCpos,"T")    = gammaDensity;

        * -- But if mode=0 (see conditions above to exclude impossible transitions) we use a spike density (with mode = 0)

          p_lucPrior("distributionFamily",%regions%,LUCpos,"T")
              $ [not p_lucPrior("mode",%regions%,LUCpos,"T")] = spikeDensity;
          loop(simyy $ (calyea(simyy) lt calyea("1950")),

        *      Set of small "candidate" lucPos from which the smallest element might be rendered spike:
           region2spikeCandidate(%regions%,lucPos) = no;
           region2spikeCandidate(%regions%,lucPos)
                $ [ (sum(luc_to_sameLuClass(lucPos,lucPos1)
        *                 Considering only transitions with >= 3 will leave at least 2 non-spike:
                        $ (p_lucPrior("distributionFamily",%regions%,LUCpos1,"T") ne spikeDensity),1) ge 3)
                  $ (sum(luc_from_sameLuClass(lucPos,lucPos1)
                        $ (p_lucPrior("distributionFamily",%regions%,LUCpos1,"T") ne spikeDensity),1) ge 3)
                  $ (p_lucPrior("distributionFamily",%regions%,LUCpos,"T") ne spikeDensity)
        *                 A larger threshold like 1e-3 kha = 1 ha gave infeasibilities in m_estLUCfromMaxDens (in a few regions)
        *                 => threshold might need to be reduced again in case of trouble
                  $ (p_lucPrior("mode",%regions%,LUCpos,"T") le 1.e-4)
                  ] = yes;

          p_lucPrior("distributionFamily",%regions%,LUCpos,"T")
        *      Render the smallest "candidate" lucPos spike...
              $ [ (   smin(region2spikeCandidate(%regions%,lucPos1),p_lucPrior("mode",%regions%,lucPos1,"T"))
                   eq p_lucPrior("mode",%regions%,lucPos,"T")  )
        *      ... but only if the set of small "candidate" lucPos is non-empty:
                $ sum(region2spikeCandidate(%regions%,lucPos1),1)
                ] = spikeDensity;
          );
    """
    spike = {lp: not mode[lp] for lp in LUCPOS}
    for _ in range(rounds):
        ns = lambda lp, key: sum(1 for q in LUCPOS if key[q] == key[lp] and not spike[q])
        cand = [lp for lp in LUCPOS if not spike[lp] and mode[lp] <= 1e-4 and ns(lp, TO) >= 3 and ns(lp, FROM) >= 3]
        if not cand:
            continue
        mn = min(mode[lp] for lp in cand)
        for lp in LUCPOS:
            if mode[lp] == mn:
                spike[lp] = True
    return spike


def unit_priors(r, D, V, EUM, S):
    """The unit's (mode, spike) per transition. D: sim_ini's items {(unit, item, year): value}; V: luc_2030's
    {unit: {item: value}}; EUM: the EU default matrix {lucpos: probability}; S: sets()."""
    LUCPOS, OFF, DIAG, FROM, TO = S
    g = lambda k, y: float(D.get((r, k, y), 0.0))
    v = V[r]
    f = float(v["step"])
    code = {c: k for k, c in INI.items()}
    arto = g("ARTO", "Y")
    ini = {c: float(v.get(code[c], 0.0)) for c in CLASSES}
    s = sum(ini.values())
    ini = {c: x * arto / s for c, x in ini.items()}                                  # l. 195-197
    bas = {c: g(c, "BAS") for c in CLASSES}
    p_sup = p_luc_matrix_adjusted(p_luc_matrix_sup({lp: g(lp, "BAS") for lp in LUCPOS}, bas, LUCPOS, FROM), f,
                                  LUCPOS, OFF, DIAG, FROM)
    p_eu = p_luc_matrix_adjusted(EUM, f, LUCPOS, OFF, DIAG, FROM)
    obs, mean = observed_and_mean(p_sup, p_eu, ini, f, LUCPOS, OFF, FROM)
    y = observed_weighted(obs, mean, bas, {lp: g(lp, "Y") for lp in LUCPOS}, LUCPOS, TO)
    tot = sum(y[lp] * (f if lp in OFF else 1.0) for lp in LUCPOS)
    y = {lp: x * arto / tot for lp, x in y.items()}
    mode = lucPrior_mode(y, {c: g(c, "Y") for c in CLASSES}, ini, LUCPOS, TO, FROM)
    return mode, spike_rounds(mode, LUCPOS, TO, FROM)


def raw_file(raw, rel):
    """A file of the raw set's capri/ folder: the local copy's, else downloaded."""
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path)
    ap.add_argument("--year", type=int, default=2030, help="2030 (CAPRI's reference) or 2017 (CAPREG's base year)")
    a = ap.parse_args()
    if a.year not in (2030, 2017):
        raise SystemExit(f"--year {a.year}: 2030 or 2017")
    S = sets()
    LUCPOS = S[0]
    env = ENV if a.year == 2030 else DATA_DIR / "2017" / "environment"
    out_path = OUT if a.year == 2030 else env / "luc_priors_2017.csv"
    V = {r: dict(zip(g_["item"], g_["value"])) for r, g_ in read_csv(env / f"luc_{a.year}.csv").groupby("capri_region")}
    units = [u for u in read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False).region
             if u in V]
    need = set(LUCPOS) | set(CLASSES) | {"ARTO"}
    if a.year == 2017:
        # CAPREG's base year: "BAS" and "Y" are the same data in CAPRI's ex-post mode (capmod/load_base_data_and_
        # trends.gms l. 653-656); the rows kept by build_capri_crop_n_coefs.py --year 2017
        from _sources_io import read_source
        t = read_source(DATA_DIR / "sources" / "raw" / "capri" / "results" / "capreg" / "crop_n_data_2017.parquet",
                        dtype={"d1": str, "d2": str, "d3": str})
        t = t[t.d1.isin(units) & t.d2.isin(need) & (t.d3 == "LEVL")]
        D = {(r_.d1, r_.d2, y): float(r_.value) for r_ in t.itertuples(index=False) for y in ("BAS", "Y")}
    else:
        t = pd.read_parquet(raw_file(a.raw, RAW_DATA), columns=["d1", "d2", "d3", "d4", "value", "special"])
        t = t[t.d1.isin(units) & t.d2.isin(need) & (t.d3 == "LEVL") & t.d4.isin(["BAS", "Y"])]
        if t["special"].fillna("").ne("").any():
            raise ValueError("sim_ini DATA: special values among the land items")
        D = {(r_.d1, r_.d2, r_.d4): float(r_.value) for r_ in t.itertuples(index=False)}
    m = pd.read_parquet(raw_file(a.raw, RAW_MATRIX))
    if m["special"].fillna("").ne("").any():
        raise ValueError("p_luc_matrix: special values")
    EUM = {r_.d1: float(r_.value) for r_ in m[m.d2 == "default"].itertuples(index=False)}
    rows = []
    for r in units:
        if (r, "ARTO", "Y") not in D:
            continue
        mode, spike = unit_priors(r, D, V, EUM, S)
        rows += [(r, lp, repr(float(mode[lp])), "spike" if spike[lp] else "gamma") for lp in LUCPOS]
    out = pd.DataFrame(rows, columns=["capri_region", "lucpos", "mode", "density"])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(out_path, index=False, lineterminator="\n")
    print(f"{out_path.relative_to(ROOT)}: {out.capri_region.nunique()} units, {len(out)} rows, "
          f"{int((out.density == 'spike').sum())} spikes")


if __name__ == "__main__":
    main()
