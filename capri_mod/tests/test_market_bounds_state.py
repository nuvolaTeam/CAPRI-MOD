"""CAPRI's market bounds carried from solve to solve (market.bounds_state "carried", market_bounds.carried_bounds): set
once per run at the first solve's start levels (prep_market.gms's set_start_val.gms), then the previous solve's
(load_Market.gms / unload_market.gms), the supply regions' production bounds re-centred on the new supply
(simu_calibration_to_supply.gms l. 395-399). A small layout of two regions and one bilateral commodity, no data."""
from types import SimpleNamespace

import numpy as np
import pandas as pd

from capri_mod.market import market_bounds as MB


def _layout():
    regions, cols = ["EU_WEST", "USA"], ["SWHE"]
    lay = {"lifted": True, "regions": regions, "cols": cols, "lift_cells": [],
           "x": [("r_SWHE", 2), ("PA", 2), ("D", 2), ("S", 2), ("L", 0)]}
    sc = SimpleNamespace(regions=regions, pmrk_data=np.array([True, False]), PA0=np.array([200.0, 180.0]))
    mm = SimpleNamespace(par=SimpleNamespace(bilat={"SWHE": sc}), sv=SimpleNamespace(capri_bounds=None), EU=["EU_WEST"])
    return mm, lay


def _start(S, D, PAr):
    ix = ["EU_WEST", "USA"]
    return (pd.DataFrame({"SWHE": S}, index=ix), pd.DataFrame({"SWHE": D}, index=ix),
            pd.DataFrame({"SWHE": PAr}, index=ix))


def test_the_start_levels_take_the_blocks_of_the_first_evaluation():
    mm, lay = _layout()
    x_star = np.array([1.2, 0.9, 1.1, 1.05, 50.0, 60.0, 40.0, 70.0])
    x = MB.start_levels_x(mm, lay, x_star, _start([30.0, 65.0], [45.0, 58.0], [1.0, 0.97]))
    assert np.allclose(x, [1.2, 0.9, 1.0, 0.97, 45.0, 58.0, 30.0, 65.0])


def test_the_first_solve_sets_capris_start_bounds_at_the_start_levels_then_carries_them():
    mm, lay = _layout()
    x_star = np.array([1.2, 0.9, 1.1, 1.05, 50.0, 60.0, 40.0, 70.0])
    start = _start([30.0, 65.0], [45.0, 58.0], [1.0, 0.97])
    recentre = np.array([True, False])                    # S of EU_WEST: a supply region's product
    lb, ub, how = MB.carried_bounds(mm, lay, x_star, start, recentre)
    assert how == "set"
    lb0, ub0 = MB.capri_start_bounds(mm, lay, MB.start_levels_x(mm, lay, x_star, start))
    assert np.array_equal(lb, lb0) and np.array_equal(ub, ub0)
    # D around the start's 45 and 58 (set_start_val.gms l. 418-419), not the equilibrium's 50 and 60
    assert np.allclose(ub[4:6], [45e3, 58e3]) and np.allclose(lb[4:6], [1e-6, 1e-6])
    # the price of the region without a market price held at the equilibrium's level
    assert lb[1] == ub[1] == 0.9
    # the solve widens two bounds; they are kept
    lb[4], ub[7] = 1e-12, 9e5
    mm.sv.capri_bounds = (MB.layout_signature(lay), lb.copy(), ub.copy())
    x2 = np.array([1.3, 0.8, 1.2, 1.1, 52.0, 61.0, 20.0, 72.0])
    start2 = _start([25.0, 66.0], [50.0, 60.0], [1.2, 1.05])
    lb2, ub2, how2 = MB.carried_bounds(mm, lay, x2, start2, recentre)
    assert how2 == "carried"
    assert lb2[4] == 1e-12 and ub2[7] == 9e5               # the widened bounds carried (USA's S not re-centred)
    assert np.array_equal(ub2[4:6], ub[4:6])               # D's bounds not re-centred on the new levels
    # EU_WEST's S re-centred on the start supply 25: lower min(old, min(1e-4, 25) x 1e-5), upper max(1, 25) x 1e3
    assert lb2[6] == min(lb[6], 1e-4 * 1e-5) and ub2[6] == 25.0 * 1e3
    # the price held at the new equilibrium's level
    assert lb2[1] == ub2[1] == 0.8


def test_held_bounds_of_another_layout_are_not_reused():
    mm, lay = _layout()
    x_star = np.array([1.2, 0.9, 1.1, 1.05, 50.0, 60.0, 40.0, 70.0])
    start = _start([30.0, 65.0], [45.0, 58.0], [1.0, 0.97])
    mm.sv.capri_bounds = (("another",), np.zeros(8), np.ones(8))
    assert MB.carried_bounds(mm, lay, x_star, start, np.zeros(2, bool))[2] == "set"
