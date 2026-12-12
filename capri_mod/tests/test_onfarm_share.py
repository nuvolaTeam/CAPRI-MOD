"""KNOWN_ISSUES K265: CAPRI's net put. SUPBAL_ sells an output's production less the seed and losses its farms keep in
constant proportion (p_onFarmShare, supply/pmp.gms l. 41-49), and LINEAR_ values only that part; the model's
margins take the same share on every output value (regional_supply/net_revenues.py, policy.py, techn_mix.py,
livestock.py), the income adds the rest back (CAPRI's TOOU holds the whole production)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
SH30 = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "supply" / "onfarm_share_2030.csv"
SH17 = DATA_DIR / "2017" / "supply" / "onfarm_share_2017.csv"


def test_capris_cur_rule_and_the_net_put_share():
    """CAPRI's "CUR" at the simulation year starts from the trend where it holds a value (capmod/
    inflation_and_trend_interpolation.gms l. 153-154); SUPBAL_'s share is 1 - p_onFarmShare."""
    from capri_mod.coupling.equations.inflation_and_trend_interpolation import DATA_NET_OMS_CUR
    from capri_mod.supply.equations.supply_model.markets import SUPBAL_netPutShare
    assert DATA_NET_OMS_CUR(3.274170, None) == 3.274170          # Portugal's barley seed bought: no value at "Y"
    assert DATA_NET_OMS_CUR(None, 2.5) == 2.5
    assert DATA_NET_OMS_CUR(0.0, 2.5) == 2.5                     # GAMS stores no zero: the trend holds no value
    assert DATA_NET_OMS_CUR(float("nan"), None) == 0.0
    assert SUPBAL_netPutShare(0.25) == pytest.approx(0.75)
    assert SUPBAL_netPutShare(0.0) == 1.0


def test_the_shares_at_capris_2030_start_portugal_and_austria():
    """sim_ini_21730's DATA at "TRD": Portugal's barley (11.136986 + 2.222063 + 3.274170) / 51.192985 = 0.32492, its
    market production at the calibration point 34.560 kt = GROF x (1 - share) (eu_market_supply_base_2030.csv: CAPRI's
    PROD is the net put); Austria's barley (5.009382 + 3.482202 + 7.836346) / 575.994853 = 0.028347."""
    t = pd.read_csv(SH30).set_index(["ms", "product"]).onfarm_share
    assert t[("PT000000", "BARL")] == pytest.approx((11.136986 + 2.222063 + 3.274170) / 51.192985, rel=1e-6)
    assert t[("AT000000", "BARL")] == pytest.approx((5.009382 + 3.482202 + 7.836346) / 575.994853, rel=1e-6)
    b = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market"
                    / "eu_market_supply_base_2030.csv").set_index(["ms", "x"]).prod_cal
    assert b[("PT000000", "BARL")] == pytest.approx(51.192985 * (1.0 - t[("PT000000", "BARL")]), rel=1e-4)
    assert (t >= 0).all() and (t < 1).all()                      # no NEG_OUTPUT at 2030
    t17 = pd.read_csv(SH17).set_index(["ms", "product"]).onfarm_share
    assert t17[("SI000000", "SUNF")] > 1.0                       # CAPRI's NEG_OUTPUT at the base year


def test_the_regional_models_share_by_activity_and_market():
    """_netput_share: a crop's main output (PACT_TO_Y), 1 for a fodder crop (FODDO); an animal's output on a market by
    CAPRI's Map_prd and PACT_TO_O (raw milk: the cows' COMI, the milk sheep's and goats' SGMI; the milk for feeding
    COMF and SGMF are fodder, not net put)."""
    from types import SimpleNamespace
    from capri_mod.supply.regional_supply.regional_model import RegionalSupplyModel
    m = RegionalSupplyModel.__new__(RegionalSupplyModel)
    m.data = SimpleNamespace(onfarm_share={"BARL": 0.3, "GRAS": 0.6, "COMI": 0.02, "SGMI": 0.25, "BEEF": 0.003})
    assert m._netput_share("BARL") == pytest.approx(0.7)
    assert m._netput_share("GRAE") == 1.0 and m._netput_share("GRAI") == 1.0      # grass: its fodder balance's
    assert m._netput_share("SWHE") == 1.0                                         # no share in the data: none
    assert m._netput_share("DCOW", "MILK") == pytest.approx(0.98)
    assert m._netput_share("SHGM", "MILK") == pytest.approx(0.75)
    assert m._netput_share("DCOW", "BEEF") == pytest.approx(0.997)
    assert m._netput_share("DCOW") == pytest.approx(0.98)                        # its main output COMI
    m.data = SimpleNamespace(onfarm_share=None)
    assert m._netput_share("BARL") == 1.0


def test_the_crop_margin_on_the_net_put_and_the_income_add_back():
    """A crop's margin carries its output x (1 - share) (LINEAR_ on SUPBAL_'s net put); onfarm_values keeps the rest,
    which CAPRI's MGVA counts (TOOU_ONFARM, calc_inc_indic.py)."""
    from capri_mod.coupling.equations.calc_inc_indic import DATA_MGVA
    from types import SimpleNamespace
    from capri_mod.supply.regional_supply.regional_model import RegionalSupplyModel
    m = RegionalSupplyModel.__new__(RegionalSupplyModel)
    m.data = SimpleNamespace(onfarm_share={"BARL": 0.325})
    assert m._onfarm_value("BARL", 1000.0) == pytest.approx(325.0)
    assert m._onfarm_value("OFAR", 1000.0) == 0.0
    r_net = 1000.0 - m._onfarm_value("BARL", 1000.0) - 400.0 + 100.0
    assert DATA_MGVA(r_net, 0.0, 0.0, TOOU_ONFARM=325.0) == pytest.approx(1000.0 - 400.0 + 100.0)
