"""The winter cover option's CAPRI form (supply.catc_option_cal "capri"; KNOWN_ISSUES K235): the table's columns *_capri
(tools/build/build_winter_cover_option.py) are CAPRI's statements of envind/cover_crops.gms at CAPRI's IniShare,
max(SAPM, EFA) (l. 349), with its ini run's costsaving0 (l. 732-744)."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
B30 = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730"


def _read(p):
    return pd.read_csv(p, float_precision="round_trip")


def test_the_capri_columns_are_capris_statements():
    """IniShare: the carbon balance's max(SAPM, EFA) (wintercov_inishare_2030.csv), which CAPRI's ini run holds (its
    v_Miti levels within 2e-6); MaxShare at least it; the curve of l. 550-700 there; pmpParLin + costsaving0, costsaving0
    the ini run's v_Miti.m / UAAR over the model's deflator."""
    import sys
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    from _money import deflator
    t = _read(B30 / "abatement" / "mitigation" / "winter_cover_option_2030.csv").set_index("region")
    ini = _read(B30 / "environment" / "wintercov_inishare_2030.csv").set_index("region")["ini_share"]
    sav = pd.read_parquet(DATA_DIR / "sources" / "intermediate" / "ghgtech" / "capri_costsavings_2030.parquet")
    sav = sav[(sav["run"] == "ini") & (sav["technology"].str.upper() == "WINTERCOV")].set_index("region")
    on = t[t["case_capri"] != "none"]
    assert len(on) >= 240
    assert np.allclose(t["ini_share_capri"], ini.reindex(t["capri_region"]).to_numpy(), rtol=0, atol=0)
    # (the ini run's levels are 1e-6 to 2e-6 off: its bounds hold the share at IniShare with a margin)
    gap = np.abs(sav["level"].reindex(t["capri_region"]).to_numpy() - t["ini_share_capri"].to_numpy())
    assert float(gap.max()) <= 2.0000001e-6
    assert (t["max_share_capri"] >= t["ini_share_capri"]).all()
    d = deflator(2030)
    cs0 = sav["marginal"].reindex(on["capri_region"]).to_numpy() / on["uaar_kha"].to_numpy() / d
    assert np.allclose(on["costsaving0_eur_ha"].to_numpy(), cs0, rtol=1e-15, atol=0)
    m0, m1, k1 = on["ini_share_capri"], on["max_share_capri"], on["cost_lin_eur_ha"]
    case1 = m0 > 0
    s0 = np.where(case1, 0.0, 0.2 * k1)
    s1 = np.where(case1, 0.8 * np.maximum(1e-4, (m1 - m0) / m1) * k1, 1.2 * k1)
    sqr = (s1 - s0) / (m1 - m0)
    assert np.allclose(on["pmp_sqr_capri"], sqr, rtol=1e-14, atol=0)
    assert np.allclose(on["pmp_lin_capri"], s0 - k1 - sqr * m0 + on["costsaving0_eur_ha"], rtol=1e-13, atol=1e-12)
    # the model's own columns are unchanged by CAPRI's (the base share CATC / UAAR of CAPRI's 2030 reference)
    assert (t["ini_share"] != t["ini_share_capri"]).sum() > 200


def test_the_base_year_has_no_ini_run_term():
    """At 2017 no CAPRI ini calibration run: costsaving0 empty, so the setting reads the model's form there."""
    t = _read(DATA_DIR / "2017" / "abatement" / "mitigation" / "winter_cover_option_2017.csv")
    assert t["costsaving0_eur_ha"].isna().all()
    on = t[t["case_capri"] != "none"]
    assert np.allclose(on["pmp_lin_capri"], on["subs0_capri"] - on["cost_lin_eur_ha"]
                       - on["pmp_sqr_capri"] * on["ini_share_capri"], rtol=1e-13, atol=1e-12)


def test_capri_form_puts_the_optimum_at_capris_initial_share():
    """CAPRI's first-order condition at its IniShare (the option's own cost terms only): costParLin + pmpParLin +
    pmpParSqr x IniShare = Subs0 + costsaving0, the ini run's marginal value carried in the linear term."""
    t = _read(B30 / "abatement" / "mitigation" / "winter_cover_option_2030.csv")
    on = t[t["case_capri"] != "none"]
    foc = on["cost_lin_eur_ha"] + on["pmp_lin_capri"] + on["pmp_sqr_capri"] * on["ini_share_capri"]
    assert np.allclose(foc, on["subs0_capri"] + on["costsaving0_eur_ha"], rtol=1e-12, atol=1e-9)
