"""The EU's trade with the rest of the world (estimate_eu_trade.gms; capri_mod/pipeline/captrd/eu_trade.py) on the
Aglink stage's p_aglinkTrd (test_captrd_aglink.py's run) and CAPTRD's stored Step3 of the member states (results_1770)
in the reference run's ex-ante years.

CAPTRD's own result of this stage, p_AglinkTrade in Aglink_for_capmod_<BAS>.gdx, is not among the files in hand, so
the checks are the model's own: every block keeps CAPTRD's net trade (e_nettrade_), its solution is the block's
optimum within the bounds (no feasible step lowers e_objeTrade_'s terms), and the split to EU_WEST and EU_EAST adds
up to the EU's solution where their members of the year make up EU27yr19.

Results on 30 November 2026: 430 blocks (43 rows with Aglink trade, 10 ex-ante years), none infeasible, so no lower
bound released (l. 126-129); e_objeTrade_ 1.016 at the optimum; 666 split records checked.
"""
from __future__ import annotations

import pandas as pd
import pytest

from capri_mod.pipeline.captrd import eu_trade as ET
from capri_mod.pipeline.captrd import prepare as PP
from capri_mod.pipeline.tests.test_captrd_aglink import dgagri, need, _STAGE, R  # noqa: F401

EXANTE = [2018, 2020, 2025, 2030, 2035, 2040, 2045, 2050, 2060, 2070]          # the reference run's settings.csv
LST_DGAGRI = 2040


@pytest.fixture(scope="module")
def trade(dgagri):  # noqa: F811
    rd = lambda n: pd.read_csv(PP.SETS_DIR / f"{n}.csv", keep_default_na=False, dtype=str)   # noqa: E731
    ms = set(rd("ms").d0)
    s3 = {}
    for ch in pd.read_csv(R / "step3.csv.gz", dtype={"region": str, "col": str, "row": str, "t": str},
                          chunksize=1_000_000, keep_default_na=False):
        ch = ch[ch.region.isin(ms) & ch.col.isin(ET.COLS) & ch.t.str.isdigit()]
        for r, c, w, t, v in zip(ch.region, ch.col, ch.row, ch.t.astype(int), ch.value):
            if v and t in EXANTE:
                s3[(r, c, w, t)] = float(v)
    m3 = rd("map_rrt")
    res = ET.estimate_eu_trade(_STAGE["p_aglinkTrd"], s3, map_rr=set(zip(rd("map_rr").d0, rd("map_rr").d1)),
                               map_rrt=set(zip(m3.d0, m3.d1, m3.d2)), nuts0=set(rd("nuts0").d0), exante=EXANTE,
                               lst_dgagri=LST_DGAGRI)
    return res, m3


def _f(b, w, e):
    """The block's objective terms at E = e (I = e - N)."""
    i = e - b.captrd["NTRD"]
    return w["EXPT"] * (e - b.aglink["EXPT"]) ** 2 + w["IMPT"] * (i - b.aglink["IMPT"]) ** 2


@pytest.mark.slow
@need
def test_eu_trade_keeps_net_trade_at_the_optimum(trade):
    res, _m3 = trade
    blocks = res["blocks"]
    print(len(blocks), "blocks,", len({b.row for b in blocks}), "rows; released:", res["released"],
          "infeasible:", res["infeasible"][:10], "objective:", res["objective"])
    at = {c: sum(1 for b in blocks if not b.fixed and abs(b.sol[c] - b.up[c]) <= 1e-9 * max(1.0, b.up[c]))
          for c in ET.COLS}
    lo = {c: sum(1 for b in blocks if not b.fixed and abs(b.sol[c] - b.lo[c]) <= 1e-9 * max(1.0, abs(b.lo[c])))
          for c in ET.COLS}
    print("at the upper bound (CAPTRD's trade):", at, "at the lower bound:", lo, "fixed:", sum(b.fixed for b in blocks))
    assert blocks and not res["infeasible"]
    for b in blocks:
        res_n = ET.EQ.e_nettrade_(b.captrd["NTRD"], b.sol["EXPT"], b.sol["IMPT"])
        assert abs(res_n) <= 1e-9 * max(1.0, abs(b.captrd["NTRD"]))
        for c in ET.COLS:
            assert b.lo[c] - 1e-9 <= b.sol[c] <= b.up[c] + 1e-9 or b.fixed
        if b.fixed:
            continue
        w = {c: ET._weight(b.aglink[c], b.captrd[c]) for c in ET.COLS}
        N = b.captrd["NTRD"]
        lo, hi = max(b.lo["EXPT"], b.lo["IMPT"] + N), min(b.up["EXPT"], b.up["IMPT"] + N)
        e, f0 = b.sol["EXPT"], _f(b, w, b.sol["EXPT"])
        for d in (1e-6, 1e-3, 1.0):
            for x in (e - d * max(1.0, abs(e)), e + d * max(1.0, abs(e))):
                if lo <= x <= hi:
                    assert _f(b, w, x) >= f0 - 1e-12 * max(1.0, f0)


@pytest.mark.slow
@need
def test_eu_trade_split_adds_up(trade):
    res, m3 = trade
    out = res["p_aglinkTrade"]
    rd = lambda n: pd.read_csv(PP.SETS_DIR / f"{n}.csv", keep_default_na=False, dtype=str)   # noqa: E731
    n0 = set(rd("nuts0").d0)
    mr = rd("map_rr")
    eu27 = set(mr[mr.d0 == ET.EU_AGLINK].d1) & n0
    mem = lambda g, t: set(m3[(m3.d0 == g) & (m3.d2 == str(t))].d1) & n0     # noqa: E731
    n = 0
    for b in res["blocks"]:
        if mem("EU_WEST", b.t) | mem("EU_EAST", b.t) != eu27:
            continue
        for c in ET.COLS:
            if b.captrd[c]:
                tot = out.get(("EU_WEST", c, b.row, b.t), 0.0) + out.get(("EU_EAST", c, b.row, b.t), 0.0)
                assert tot == pytest.approx(b.sol[c], rel=1e-9, abs=1e-9)
                n += 1
    print(n, "split records checked")
    assert n
