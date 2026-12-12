"""KNOWN_ISSUES K266: the unit value at which CAPRI's supply calibration measured a young animal's price experiment,
from the two parameters it wrote of the same experiment (tools/check/supply_point_elas_check.py
yani_experiment_uvag; supply/calibrate_supply.gms l. 443-452, pricescen/reporting.gms l. 97-100). Austria's young cows
of CAPRI's 2030 calibration (the raw set's supply_elas_2_1730ATdefaulta and res_2_1730cap_after_2014_calATdefaulta,
read 8 December 2026)."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]

# CAPRI's values, Austria 2030 (AT000000): p_elasSupp and p_hessNQSupp of (YCOW, YCOW) and (YCOW, BEEF) as the
# repository keeps them (capri_data/validation/supply_calibration, tools/build/extract_capri_supply_calibration.py);
# the calibration run's dataOut (not kept): NETF of YCOW, GROF of ICOW (v_youngAnimUse), UVAG of YCOW and BEEF
NETF, USE, UVAG_YCOW, UVAG_BEEF = -18.917367245414567, 187.12303300504942, 1206.3110346107962, 4558.329644651158
CAL = DATA_DIR / "validation" / "supply_calibration"


def _capri(name):
    import pandas as pd
    d = pd.read_csv(CAL / f"{name}_2030.csv", float_precision="round_trip")
    return d[d.ms == "AT000000"].set_index(["x", "y"]).value


def _tool():
    spec = importlib.util.spec_from_file_location("supply_point_elas_check",
                                                  ROOT / "tools" / "check" / "supply_point_elas_check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_beef_column_gives_the_deflator_and_the_young_cows_their_experiments_unit_value():
    """The beef column (its price held at CAPRI's 2030 UVAG) gives p_inflationFactor = 1.2772, the 2030 deflator of
    the model's money; with it the young cows' own column gives the unit value CAPRI's experiment held, 1418.0 EUR per
    head against the 2030 UVAG of 1206.3 (x 1.1755): the model's elasticity at its calibration point (0.856, CAPRI's
    2030 UVAG) x 1.1755 is CAPRI's 1.007 (the supply models' response is linear in the price change)."""
    t = _tool()
    e, h = _capri("capri_p_elasSupp"), _capri("capri_p_hessNQSupp")
    E_OWN, H_OWN, E_BEEF, H_BEEF = e[("YCOW", "YCOW")], h[("YCOW", "YCOW")], e[("YCOW", "BEEF")], h[("YCOW", "BEEF")]
    assert E_OWN == pytest.approx(1.00652, abs=1e-5) and H_OWN == pytest.approx(0.161065, abs=1e-6)
    den = t.p_netPutElas_yani_den(NETF, USE)
    assert den == pytest.approx((NETF + 2 * USE) / 2, rel=1e-15)
    infl = H_BEEF * UVAG_BEEF / (E_BEEF * den)
    assert infl == pytest.approx(1.2772, abs=1e-4)
    u = t.yani_experiment_uvag(E_OWN, den, infl, H_OWN)
    assert u == pytest.approx(1418.04, abs=0.01)
    assert u / UVAG_YCOW == pytest.approx(1.1755, abs=1e-4)
    # the experiment's change of the net put, both ways: p_elasSupp x den x 1% = p_hessNqSupp x UVAG x 1% / infl
    assert E_OWN * den * 0.01 == pytest.approx(H_OWN * u * 0.01 / infl, rel=1e-12)
