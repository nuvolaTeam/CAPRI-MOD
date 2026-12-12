"""CAPRI's straw balance (KNOWN_ISSUES K211): the data, the balance's right-hand side, the straw's report value."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from capri_mod.csvio import read_csv
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
STRAW = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "feed" / "straw_balance_2030.csv"


def test_the_straw_data_are_capris_2030_simulation_start():
    """tools/build/build_straw_balance_2030.py: sim_ini_21730's DATA at "Y"; p_onFarmShare(STRA) = 0.9 LOSF / GROF of
    the region (supply/pmp.gms l. 41-49); the straw per ha as the carbon report's (crop_residues_2030.csv, the same
    DATA). FR630000: GROF 138.674, LOSF 110.939 thousand t, so 0.72."""
    t = read_csv(STRAW)
    assert set(t.crop) == {"SWHE", "DWHE", "RYEM", "BARL", "OATS", "OCER"}
    assert t.onfarm_share.to_numpy() == pytest.approx((0.9 * t.losf_stra / t.grof_stra).to_numpy(), rel=1e-12)
    fr = t[t.region == "FR630000"]
    assert float(fr.onfarm_share.iloc[0]) == pytest.approx(0.9 * 110.93944 / 138.6743, rel=1e-6)
    r = read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "crop_residues_2030.csv")
    m = t.merge(r, left_on=["region", "crop"], right_on=["region", "activity"])
    assert len(m) == len(t)
    assert (m.stra_t_ha * 1000.0).to_numpy() == pytest.approx(m.stra_kg_ha.to_numpy(), rel=1e-12)


def test_the_straw_balance_rhs_is_capris():
    """SUPBAL_straw_rhs: CAPRI's 0 (the losses v_lossQuant(STRA) the slack, between 0 and infinity), the base gap only
    where the base rations feed more than the usable straw (a guard)."""
    from capri_mod.supply.equations.supply_model.markets import SUPBAL_straw_rhs
    row = np.array([0.002, -0.5, -0.4])                      # t fed per head, usable t per ha (use - output <= rhs)
    assert SUPBAL_straw_rhs(row, np.array([100.0, 10.0, 5.0]), 1.0) == pytest.approx(1e-9)       # slack 6.8: 0
    assert SUPBAL_straw_rhs(row, np.array([5000.0, 10.0, 5.0]), 1.0) == pytest.approx(3.0 + 1e-9)  # gap 3 carried


def test_the_straw_at_capris_report_value():
    """IncomeDistributionModule.crop_straw_output: the straw per ha produced u / (1 - s) at UVAG(STRA) = PSHW (1 - s),
    so the straw per ha is worth u x PSHW (reports/sol_simy.gms l. 753); nothing without the balance's dual."""
    from capri_mod.income.income_module import IncomeDistributionModule as IDM
    rec = {"crops": {"SWHE": 4.436229 * 0.28, "BARL": 4.524447 * 0.28}, "straw": True, "onfarm_share": 0.72,
           "value_eur_t": 0.0, "losses": True, "use_t_head": {}}
    m = SimpleNamespace(data=SimpleNamespace(fodder_balance={"FSTR": rec}))
    out = IDM.crop_straw_output(m, SimpleNamespace(fodder_duals={"fodder_FSTR": 24.09}))
    t, uv = out["SWHE"]
    assert t == pytest.approx(4.436229) and uv == pytest.approx(24.09 * 0.28)
    assert t * uv == pytest.approx(rec["crops"]["SWHE"] * 24.09)
    assert IDM.crop_straw_output(m, SimpleNamespace(fodder_duals={})) == {}
    # the fodder crops' output leaves the straw out (crop_fodder_output would put the cereals' revenue on it)
    from capri_mod.coupling.equations.calc_inc_indic import DATA_MGVA
    assert DATA_MGVA(100.0, 0.0, 0.0, TOOU_STRA=30.0) == pytest.approx(130.0)
