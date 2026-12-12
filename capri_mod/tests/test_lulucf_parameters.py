"""CAPMOD's LULUCF inputs (capmod.gms l. 592, 797: lulucf_parameter_sup.gdx, lulucf_parameter_mrk.gdx; the LULUCF
plan's step L1, tools/build/build_lulucf_parameters.py): one file per symbol, one row per key, CAPRI's values."""
from pathlib import Path

import pandas as pd
import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
D = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment"
FILES = {"lulucf_crf_data_2030.csv": 4, "lulucf_biomass_jrc_2030.csv": 3, "lulucf_soc_factor_jrc_2030.csv": 3,
         "lulucf_soil_carbon_orig_2030.csv": 4, "lulucf_cn_ratio_2030.csv": 1, "lulucf_organic_soil_share_2030.csv": 2,
         "lulucf_organic_soil_ef_2030.csv": 3, "lulucf_land_climzone_jrc_2030.csv": 3}


def _read(name):
    return pd.read_csv(D / name, keep_default_na=False, float_precision="round_trip",
                       dtype={c: str for c in ("region", "cols", "item", "year", "lu_jrc", "climzone", "soil_item",
                                               "lu_class", "ipcc_emi_coef")})


@pytest.mark.parametrize("name, n_keys", sorted(FILES.items()))
def test_one_row_per_key(name, n_keys):
    t = _read(name)
    keys = [c for c in t.columns if c != "value"]
    assert len(keys) == n_keys and not t.duplicated(keys).any() and len(t) > 0


def test_capris_values():
    """Records of CAPRI's files, read with GAMS's GDX library on 28 November 2026: p_CN(BL000000) and
    p_bioMassJRC(BL000000, forest_ab30, Boreal); the EU's regional units are in the supply file."""
    cn = _read("lulucf_cn_ratio_2030.csv").set_index("region")["value"]
    assert cn["BL000000"] == pytest.approx(6.343672450394023, rel=1e-15)
    bm = _read("lulucf_biomass_jrc_2030.csv").set_index(["region", "lu_jrc", "climzone"])["value"]
    assert bm[("BL000000", "forest_ab30", "Boreal")] == 81.0
    units = set(pd.read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False).region)
    assert len(units & set(cn.index)) >= 200


def test_histosol_shares_are_capmods():
    """The organic-soil shares of the histosol table (histosol_2030.csv, tools/build/
    build_histosol.py) are CAPMOD's p_shareOrganicSoil in its supply call (lulucf_organic_soil_share_2030.csv) in
    every unit: the Western Balkans' fallback is p_peatsh_def / 100, FAO's peat share being empty there (KNOWN_ISSUES
    K217: Albania and Bosnia 0.0006)."""
    h = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "histosol_2030.csv").set_index("region")
    s = _read("lulucf_organic_soil_share_2030.csv").set_index(["region", "cols"])["value"]
    n = 0
    for reg, r in h.iterrows():
        for cls, col in (("CROP", "share_crop"), ("GRSLND", "share_grass")):
            assert r[col] == pytest.approx(float(s.get((reg, cls), 0.0)), rel=1e-12, abs=1e-15), (reg, cls)
            n += 1
    assert n == 500
    assert h.loc["AL000000", "share_crop"] == pytest.approx(0.0006) and h.loc["BA000000", "share_grass"] == pytest.approx(0.0006)
