"""Check of the landscape features' 2030 tables (capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/
landscape_options_2030.csv and landscape_buffer_maxshare_2030.csv, tools/build/build_landscape_options.py) by a second
path: CAPRI's statements of envind/landscape.gms recomputed here with pandas from the raw extracts, without
capri_mod/supply/equations/landscape.py. It recomputes:
- the features' shares (l. 58-63) and, with the buffer strips, net of the strips' initial area (l. 118-127);
- the initial and maximum shares (l. 130-137, 180-187) and the 13% cap (l. 236-240);
- the effects (l. 195-205, 221-234, 251-261, 321-322);
- the cumulative reductions and the strips' cut MaxShare (l. 263-301);
- the calibration (l. 373-546; cases 1 and 3, the costs being positive with no revenue).
Two independent readings of the same statements; no CAPRI result with the landscape features on is in hand (no CAPRI
scenario file of star 3.0 switches them on, and the jul15 ini run holds them at 0).

    python tools/check/check_landscape.py [--tol 1e-12]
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

FEAT = ["flowStrip", "hedge", "fieldMarg", "smallWet", "othWood", "othGras"]


def main() -> int:
    from paths import SOURCES
    from gams_text import table
    from _sources_io import read_source
    from capri_mod.data.definitions import capri_pairs, capri_set
    ap = argparse.ArgumentParser()
    ap.add_argument("--tol", type=float, default=1e-12)
    a = ap.parse_args()
    raw = DATA_DIR / "sources" / "raw" / "capri"
    # the 2030 tables (K253)
    miti = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation"
    tab = pd.read_csv(miti / "landscape_options_2030.csv", float_precision="round_trip")
    cut = pd.read_csv(miti / "landscape_buffer_maxshare_2030.csv", float_precision="round_trip")
    ms = pd.DataFrame([(r.upper(), m.upper()) for m, r in capri_pairs("MS_RU")], columns=["region", "ms"])
    # the features' shares: the table's row of the region, the NUTS 2 data, the total, the member state's row
    t = pd.DataFrame(table(SOURCES / "gams" / "envind" / "landscape.gms", "p_featCharShares", 1),
                     columns=["reg", "fc", "v"])
    t["fc"] = t["fc"].str.lower()
    tw = t.pivot(index="reg", columns="fc", values="v")
    n2 = read_source(raw / "dat" / "envind" / "landscape_nuts2.parquet").pivot(index="region", columns="featchar",
                                                                             values="value")
    sim = read_source(raw / "results" / "sim_ini_21730" / "mitigation_options_simini.parquet")
    uaar = sim[sim["cols"] == "UAAR"].set_index("region")["value"]
    arb = sim[sim["cols"].isin({c.upper() for c in capri_set("arbAct")})].groupby("region")["value"].sum()
    regs = sorted(tab["region"].unique())
    F = pd.DataFrame(0.0, index=regs, columns=["total", "woody", "grassy", "wet", "stony"])
    msof = ms.set_index("region")["ms"]
    for c in F.columns:
        own = tw[c].reindex(regs) if c in tw else pd.Series(np.nan, index=regs)
        nut = n2[c].reindex(regs) if c in n2 else pd.Series(np.nan, index=regs)
        F[c] = own.where(own.fillna(0) != 0, nut).fillna(0.0)
    tot = F[["woody", "grassy", "wet", "stony"]].sum(axis=1)
    F["total"] = F["total"].where(F["total"] != 0, tot)
    for c in F.columns:
        nat = tw[c].reindex(msof.reindex(regs).values).to_numpy() if c in tw else np.full(len(regs), np.nan)
        F[c] = np.where(F[c] != 0, F[c], np.nan_to_num(nat))
    bt = pd.read_csv(miti / "buffer_strip_options_2030.csv", float_precision="round_trip")
    barea = (bt["ini_share"] * bt["cropyld"]).groupby(bt["region"]).sum().reindex(regs).fillna(0.0)
    gn = read_source(raw / "results" / "sim_ini_21730" / "grof_n_inputs_simini.parquet").pivot(
        index="region", columns="item", values="value").reindex(regs).fillna(0.0)
    soc = read_source(raw / "dat" / "envind" / "soc_data.parquet")
    socc = soc[soc["cols"].str.lower() == "crop"].set_index("region")["value"].reindex(regs).fillna(0.0)
    worst = 0.0
    for bf in (0, 1):
        G = F.copy()
        wg = G["woody"] + G["grassy"]
        if bf:
            w = (G["woody"] / wg).where(wg != 0, 0.0)
            g = (G["grassy"] / wg).where(wg != 0, 0.0)
            wg = np.maximum(0.0, wg - barea * 100 / 2)
            G["woody"], G["grassy"] = wg * w, wg * g
        ini = pd.DataFrame({"hedge": G["woody"] / 100 * 0.5, "othWood": G["woody"] / 100 * 0.5,
                            "fieldMarg": G["grassy"] / 100 * 0.4, "othGras": G["grassy"] / 100 * 0.4,
                            "flowStrip": G["grassy"] / 100 * 0.2, "smallWet": G["wet"] / 100 * 0.1})[FEAT]
        mx = np.maximum(0.06, ini)
        noc = 1 - ini.sum(axis=1)
        a_ = (arb.reindex(regs).fillna(0.0) / uaar.reindex(regs)).fillna(0.0)
        lea = pd.DataFrame(0.0, index=regs, columns=FEAT)
        run = lea.copy()
        lea["hedge"], run["hedge"] = 0.6 / 0.13 * a_, 0.76 / 0.13 * a_
        lea["fieldMarg"], run["fieldMarg"] = 0.6 / 0.13 * a_, 0.8 / 0.13 * a_
        lea["smallWet"] = run["smallWet"] = 0.4 / 0.1
        rt = ["hedge", "fieldMarg", "smallWet"]
        s = ini[rt].sum(axis=1)
        ini.loc[s > 0.13, rt] = ini.loc[s > 0.13, rt].mul(0.13 / s[s > 0.13], axis=0)
        if bf:
            b = bt.set_index(["region", "technology", "target"])
            wn = (gn["NMIN"] / (gn["NMIN"] + gn["NMAN"])).fillna(0.0)
            wm = (gn["NMAN"] / (gn["NMIN"] + gn["NMAN"])).fillna(0.0)
            ss = (b.xs("NO3SYN", level="target")["ini_share"] * b.xs("NO3SYN", level="target")["no3srun"]).groupby("region").sum()
            sm = (b.xs("NO3MAN", level="target")["ini_share"] * b.xs("NO3MAN", level="target")["no3mrun"]).groupby("region").sum()
            fr = ss.reindex(regs).fillna(0.0) * wn + sm.reindex(regs).fillna(0.0) * wm
            run = run.mul(1 - fr, axis=0)
            # the cumulative reductions (the strips carry no leaching effect: 0)
            a0 = np.maximum(0.1, ini.sum(axis=1) + barea / 2)
            tl = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation"
                             / "tillage_options_2030.csv", float_precision="round_trip")      # CAPRI's 2030 run (K253)
            tsl = (tl["max_share"] * tl["no3slea"]).groupby(tl["region"]).sum().reindex(regs).fillna(0.0)
            tml = (tl["max_share"] * tl["no3mlea"]).groupby(tl["region"]).sum().reindex(regs).fillna(0.0)
            bc = pd.read_csv(miti / "biochar_option_2030.csv", float_precision="round_trip").set_index("region")
            mxs = (b.xs("NO3SYN", level="target")["max_share"] * b.xs("NO3SYN", level="target")["no3srun"]).groupby("region").sum()
            mxm = (b.xs("NO3MAN", level="target")["max_share"] * b.xs("NO3MAN", level="target")["no3mrun"]).groupby("region").sum()
            rr = a0 * run["hedge"] + np.maximum(mxs.reindex(regs).fillna(0.0), mxm.reindex(regs).fillna(0.0))
            for bcf in (0, 1):
                ll = a0 * lea["hedge"] + tsl * wn + tml * wm
                if bcf:
                    ll = ll + (bc["max_share"] * bc["no3lea"]).reindex(regs).fillna(0.0)
                red = np.maximum(ll, rr)
                c = cut[cut["biochar"] == bcf].copy()
                rd = red.reindex(c["region"]).to_numpy()
                want = c["max_share"].to_numpy().copy()
                for tech, lo, hi, wd in (("Buffer10to30", 1.0, 1.2, 0.2), ("Buffer5to10", 1.2, 1.35, 0.15),
                                         ("Buffer1to5", 1.35, 1.55, 0.2)):
                    m = (c["technology"] == tech).to_numpy() & (rd > 1)
                    v = np.where(rd > hi, 0.0, np.where(rd > lo, c["max_share"].to_numpy() * (rd - lo) / wd,
                                                        c["max_share"].to_numpy()))
                    want[m] = np.maximum(c["ini_share"].to_numpy(), v)[m]
                for col, x in (("max_share_landscape", want), ("leach_red_max", ll.reindex(c["region"]).to_numpy()),
                               ("run_red_max", rr.reindex(c["region"]).to_numpy())):
                    d = np.abs(c[col].to_numpy() - x).max()
                    worst = max(worst, d)
                    print(f"buff 1, biochar {bcf}, {col}: largest difference {d:.2e}")
        T = max(20.0, 2030 - 2017)
        co2 = pd.DataFrame({"hedge": -socc * 0.32 / T * 44 / 12, "othWood": -socc * 0.32 / T * 44 / 12,
                            "fieldMarg": -socc * 0.25 / T * 44 / 12, "flowStrip": -socc * 0.25 / T * 44 / 12,
                            "othGras": -socc * 0.25 / T * 44 / 12, "smallWet": 0.0 * socc})[FEAT]
        ero = pd.DataFrame(0.0, index=regs, columns=FEAT)
        ero["hedge"], ero["fieldMarg"] = 0.90 / 0.13, 0.89 / 0.13
        mi = np.maximum(1e-4, (mx - ini) / mx)
        r1 = (0.8 * mi).where(ini > 0, 1.2)
        r0 = (0.0 * mi).where(ini > 0, 0.2)
        k1 = 100.0
        gam = ((r1 - r0) * k1 / (mx - ini)).where(mx - ini != 0, 0.0)
        lin = r0 * k1 - k1 - gam * ini
        got = tab[tab["buff"] == bf].set_index(["region", "technology"])
        for col, x in (("ini_share", ini), ("max_share", mx), ("no3lea", lea), ("no3run", run), ("co2seq_t_ha", co2),
                       ("co2ero", ero), ("pmp_sqr", gam), ("pmp_lin", lin), ("relsubs1", r1)):
            w_ = x.stack().reindex(got.index)
            d = float(np.nanmax(np.abs(got[col].to_numpy() - w_.to_numpy()) / np.maximum(1.0, np.abs(w_.to_numpy()))))
            worst = max(worst, d)
            print(f"buff {bf}, {col}: largest difference {d:.2e}")
        d = float(np.abs(got["noc_ini_share"].groupby(level=0).first().reindex(regs) - noc).max())
        worst = max(worst, d)
        print(f"buff {bf}, noc_ini_share: largest difference {d:.2e}")
    print("OK" if worst <= a.tol else f"FAILED: {worst:.2e} > {a.tol}")
    return 0 if worst <= a.tol else 1


if __name__ == "__main__":
    sys.exit(main())
