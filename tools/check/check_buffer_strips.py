"""Check of the buffer strips' 2030 table (capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/
buffer_strip_options_2030.csv, tools/build/build_buffer_strip_options.py) by a second path: CAPRI's statements of envind/bufferStrips.gms recomputed here with
pandas from the raw extracts, without capri_mod/supply/equations/buffer_strips.py. It recomputes:
- p_avMinBuffer (l. 1571-1576, 1586-1591, 1835-1866);
- the initial shares (l. 1931-1946);
- costParLin (l. 2088-2090), cropyld (l. 2048-2049) and co2seq (l. 1919-1922);
- the calibration (l. 2126-2333: cases 1 and 3 only, as bufferbel1's costParLin is positive with no revenue).
Two independent readings of the same statements; no CAPRI result with the buffer strips on is in hand (the jul15
mitigation runs do not hold them in their model).

    python tools/check/check_buffer_strips.py [--tol 1e-12]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]


def main() -> int:
    from paths import SOURCES
    from gams_text import parameter_list
    from _sources_io import read_source
    from capri_mod.data.definitions import capri_pairs, capri_set
    ap = argparse.ArgumentParser()
    ap.add_argument("--tol", type=float, default=1e-12)
    a = ap.parse_args()
    raw = DATA_DIR / "sources" / "raw" / "capri"
    tab = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation" / "buffer_strip_options_2030.csv",
                      float_precision="round_trip")
    ms = pd.DataFrame([(r.upper(), m.upper()) for m, r in capri_pairs("MS_RU")], columns=["region", "ms"])
    # the minimum widths: own, else national, else the bel12 value
    mb = pd.DataFrame(parameter_list(SOURCES / "gams" / "envind" / "bufferStrips.gms", "p_MinBuffer", 6),
                      columns=["reg", "wt", "nvz", "ft", "sl", "tech", "w"])
    mb = mb[mb["w"] != 0]
    idx = pd.MultiIndex.from_product([ms["region"], ["WATERCOURSE", "STAGWATER"], ["INNVZ", "OUTNVZ"],
                                      ["LIQUID", "SOLID", "MINERAL"], ["BEL12", "ABV12"]],
                                     names=["region", "wt", "nvz", "ft", "sl"]).to_frame(index=False)
    idx = idx.merge(ms, on="region")
    own = mb.rename(columns={"reg": "region", "w": "w_own"})[["region", "wt", "nvz", "ft", "sl", "w_own"]]
    nat = mb.rename(columns={"reg": "ms", "w": "w_nat"})[["ms", "wt", "nvz", "ft", "sl", "w_nat"]]
    idx = idx.merge(own, how="left", on=["region", "wt", "nvz", "ft", "sl"]).merge(
        nat, how="left", on=["ms", "wt", "nvz", "ft", "sl"])
    idx["w"] = idx["w_own"].fillna(idx["w_nat"])
    b12 = idx[idx["sl"] == "BEL12"][["region", "wt", "nvz", "ft", "w"]].rename(columns={"w": "w12"})
    idx = idx.merge(b12, on=["region", "wt", "nvz", "ft"])
    idx["w"] = idx["w"].fillna(idx["w12"]).fillna(0.0)
    # zones, slopes, water
    nvz = read_source(raw / "dat" / "envind" / "nvz_area.parquet")
    nvz["nvz"] = nvz["nvz"].str.upper(); nvz["landuse"] = nvz["landuse"].str.upper()
    tot = nvz.groupby("region")["value"].sum().rename("tot")
    nz = nvz.groupby(["region", "nvz"])["value"].sum().rename("nzarea").reset_index().merge(tot, on="region")
    nz["nvzFrac"] = nz["nzarea"] / nz["tot"]
    sl = read_source(raw / "dat" / "envind" / "nvz_slope_types.parquet")
    sl["nvz"] = sl["nvz"].str.upper(); sl["landuse"] = sl["landuse"].str.upper(); sl["slope"] = sl["slope"].str.upper()
    sl = sl.merge(nvz.rename(columns={"value": "area"}), on=["region", "nvz", "landuse"])
    sl["x"] = sl["value"] * sl["area"]
    sf = sl.groupby(["region", "nvz", "slope"])["x"].sum().reset_index().merge(nz[["region", "nvz", "nzarea", "nvzFrac"]],
                                                                               on=["region", "nvz"])
    sf["slopeFrac"] = sf["x"] / sf["nzarea"]
    wm = read_source(raw / "dat" / "envind" / "water_meters_per_ha.parquet")
    wm["water"] = wm["water"].str.upper()
    wm = wm.pivot_table(index="region", columns="water", values="value").reindex(ms["region"])
    srn = {c.upper() for c in capri_set("SRNUTS2")}
    insr = wm.index.isin(list(srn))
    for c, d in (("WATERCOURSE", 10.0), ("STAGWATER", 0.5)):
        col = wm[c] if c in wm else pd.Series(np.nan, index=wm.index)
        col = col.where(col.fillna(0) != 0)
        wm[c] = np.where(insr, col.fillna(d), col.fillna(0.0))
    wm["M"] = wm["WATERCOURSE"] + wm["STAGWATER"]
    wtf = wm[["WATERCOURSE", "STAGWATER"]].div(wm["M"], axis=0).stack().rename("wtf").reset_index()
    wtf.columns = ["region", "wt", "wtf"]
    # liquid and solid manure shares
    maact = {c.upper() for c in capri_set("MAACT")}
    md = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" /
                     "capri_mann_days_2030.csv", float_precision="round_trip")
    md = md[md["activity"].isin(maact)].pivot_table(index=["region", "activity"], columns="item", values="value")
    md["w"] = md["LEVL"].fillna(0) * md["MANN"].fillna(0)
    md = md.reset_index().merge(ms, on="region")
    ns = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" /
                     "manure_n_shares_2030.csv", float_precision="round_trip")
    ns = ns[ns["item"] == "TYPESHARE"].pivot_table(index=["region", "maact"], columns="system", values="value")
    ns = ns.reset_index().rename(columns={"region": "ms", "maact": "activity"})
    md = md.merge(ns, how="left", on=["ms", "activity"]).fillna({"LIQUID": 0.0, "SOLID": 0.0})
    md["wl"], md["ws"] = md["w"] * md["LIQUID"], md["w"] * md["SOLID"]
    g = md.groupby("region")[["w", "wl", "ws"]].sum()
    g = g[g["w"] != 0]
    lq = pd.DataFrame({"liq": g["wl"] / g["w"], "sol": g["ws"] / g["w"]})
    s = lq["liq"] + lq["sol"]
    lq = lq.div(s.where(s != 0, 1.0), axis=0)
    # the average minimum widths
    x = idx.merge(wtf, on=["region", "wt"]).merge(sf[["region", "nvz", "slope", "slopeFrac", "nvzFrac"]].rename(
        columns={"slope": "sl"}), on=["region", "nvz", "sl"])
    x["c"] = x["w"] * x["wtf"] * x["nvzFrac"] * x["slopeFrac"]
    x = x.merge(lq, how="left", left_on="region", right_index=True).fillna({"liq": 0.0, "sol": 0.0})
    x["cm"] = np.where(x["ft"] == "LIQUID", x["c"] * x["liq"], np.where(x["ft"] == "SOLID", x["c"] * x["sol"], 0.0))
    av_n = x[x["ft"] == "MINERAL"].groupby("region")["c"].sum()
    av_m = x.groupby("region")["cm"].sum()
    lims = {"Bufferbel1": (0, 1), "Buffer1to5": (1, 5), "Buffer5to10": (5, 10), "Buffer10to30": (10, 30)}
    t = tab.copy()
    t["av2"] = [float((av_n if r.target == "NO3SYN" else av_m).get(r.region, 0.0)) for r in t.itertuples()]
    t["lo"] = t["technology"].map(lambda k: lims[k][0]); t["up"] = t["technology"].map(lambda k: lims[k][1])
    t["ini2"] = np.clip((t["av2"] - t["lo"]) / (t["up"] - t["lo"]), 0.0, 1.0)
    t["ini2"] = np.where(t["ini2"] > 0.999, 1.0, np.where(t["ini2"] < 0.001, 0.0, t["ini2"]))
    t["M2"] = wm["M"].reindex(t["region"]).to_numpy()
    t["k2"] = t["M2"] * (t["up"] - t["lo"]) / 10000.0 * 90.0 / 2.0
    t["y2"] = t["M2"] * (t["up"] - t["lo"]) / 10000.0
    soc = read_source(raw / "dat" / "envind" / "soc_data.parquet")
    soc = soc[soc["cols"].str.lower() == "crop"].set_index("region")["value"]
    sim = read_source(raw / "results" / "sim_ini_21730" / "mitigation_options_simini.parquet")
    U = sim[sim["cols"] == "UAAR"].set_index("region")["value"]
    A = sim[sim["cols"].isin({c.upper() for c in capri_set("arbAct")})].groupby("region")["value"].sum()
    t["co2_2"] = (-soc.reindex(t["region"]).fillna(0).to_numpy() * 0.25 / 20 * 44 / 12 * t["M2"] * (t["up"] - t["lo"])
                  / 1250 * A.reindex(t["region"]).fillna(0).to_numpy() / U.reindex(t["region"]).to_numpy())
    bel1 = t[t["technology"] == "Bufferbel1"].set_index(["region", "target"])["ini2"]
    m0b = np.array([bel1[(r.region, r.target)] for r in t.itertuples()])
    mi = np.maximum(1e-4, 1.0 - t["ini2"])
    r1 = np.where(m0b > 0, 0.8 * mi, 1.2)
    r0 = np.where(m0b > 0, 0.0, 0.2)
    s0, s1 = r0 * t["k2"], r1 * t["k2"]
    d = 1.0 - t["ini2"]
    t["sq2"] = np.where(d != 0, (s1 - s0) / np.where(d != 0, d, 1.0), 0.0)
    t["lin2"] = s0 - t["k2"] - t["sq2"] * t["ini2"]
    bad = 0
    for c1, c2 in (("avmin_m", "av2"), ("ini_share", "ini2"), ("cost_lin_eur_ha", "k2"), ("cropyld", "y2"),
                   ("co2seq_t_ha", "co2_2"), ("pmp_sqr", "sq2"), ("pmp_lin", "lin2")):
        e = (t[c1] - t[c2]).abs() / t[c2].abs().clip(lower=1.0)
        w = int(e.idxmax())
        ok = float(e.max()) <= a.tol
        bad += not ok
        print(f"{'OK ' if ok else 'BAD'} {c1:16s} {len(t)} cells, max rel. diff {float(e.max()):.2e} at "
              f"{t.at[w, 'region']} {t.at[w, 'technology']} {t.at[w, 'target']}: table {t.at[w, c1]:.12g}, "
              f"check {t.at[w, c2]:.12g}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
