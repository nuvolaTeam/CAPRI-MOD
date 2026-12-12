"""CAPRI's LULUCF coefficients (capri_mod/environmental/equations/calc_lulucf_carbon.py, envind/calc_lulucf_carbon.gms):
the United States' derived parameters of CAPRI's run, from the inputs CAPMOD wrote (lulucf_parameter_mrk.gdx, capri_data/
baselines/capri_greendeal_ref/1730/environment/lulucf_*_2030.csv) and the region's land levels.

The land levels DATA(USA, cols, "LEVL", "Y" | "BAS") and CAPRI's results below are records of sim_ini_21730.gdx (the
market regions' call, capmod.gms l. 588), read with GAMS's GDX library on 28 November 2026; the full gate over the 45
market regions (p_sharClimLuJRC 3,012, p_soilCarbon 3,085, p_SOCfactor 1,008, p_BioHisBur 668 records, all equal to
6.4e-16 relative) is tools/check/check_calc_lulucf_carbon.py, which needs the GDX file."""
from pathlib import Path

import pandas as pd
import pytest

from capri_mod.environmental.equations.calc_lulucf_carbon import LulucfSets, calc_lulucf_carbon, p_sharClimLuJRC
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
ENV = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment"
FILES = {"p_levlClimLuJRC": "lulucf_land_climzone_jrc_2030.csv", "p_biomassJrc": "lulucf_biomass_jrc_2030.csv",
         "p_SOCfactorJRC": "lulucf_soc_factor_jrc_2030.csv", "p_soilCarbonOrig": "lulucf_soil_carbon_orig_2030.csv",
         "p_shareOrganicSoil": "lulucf_organic_soil_share_2030.csv", "p_emifacOrganicSoil": "lulucf_organic_soil_ef_2030.csv",
         "p_dataCrf": "lulucf_crf_data_2030.csv"}
# DATA(USA, cols, "LEVL", t) in sim_ini_21730: Y (the calibration's levels) and BAS
LEVL_Y = {"ARAC": 114727.57761964109, "ARTIF": 11810.264736180488, "CROP": 116220.81296094104,
          "FORE": 348306.3930525109, "FRUN": 1493.2353412999612, "GRAS": 280095.71751241555,
          "GRSLND": 282801.1816463226, "RESLND": 89153.0689251917, "WETLND": 85514.80513230388}
LEVL_BAS = {"GRSLND": 273144.92780522944}


def _csv(name, region=None):
    t = pd.read_csv(ENV / name, keep_default_na=False, float_precision="round_trip", dtype=str)
    if region and "region" in t.columns:
        t = t[t.region == region]
    return {tuple(r[:-1]): float(r[-1]) for r in t.itertuples(index=False)}


@pytest.fixture(scope="module")
def usa():
    inp = {k: _csv(f, "USA") for k, f in FILES.items()}
    inp["p_emifacOrganicSoil"] = _csv(FILES["p_emifacOrganicSoil"])
    inp.update(data_t={("USA", c): v for c, v in LEVL_Y.items()}, data_bas={("USA", c): v for c, v in LEVL_BAS.items()},
               data_CORF={})
    return calc_lulucf_carbon(inp, ["USA"], ["USA"], {"USA": ("USA",)}, LulucfSets.load())


@pytest.mark.parametrize("key, capri", [
    (("USA", "CO2BIO", "GRSLND"), 15.515271426054605),     # biomass CO2 per ha, with the land use shares
    (("USA", "CO2BIO", "CROP"), 20.907886593912497),
    (("USA", "CO2BIO", "ARTIF"), 13 * 44 / 12),             # settlement's 13 t C per ha
    (("USA", "CO2BIO", "FORFOR"), -2.118932024588177),     # forest management, UNFCCC CRF at "Y"
    (("USA", "CO2HIS", "CROP"), 0.17999187001218298),      # drained organic soils
    (("USA", "N2OHIS", "GRSLND"), 4.875438102798421e-05),
    (("USA", "N2OHIS", "INIWET"), 1.0),
    (("USA", "CO2BUR", "FORFOR"), 0.153946792674046),      # burning
])
def test_p_BioHisBur(usa, key, capri):
    assert usa["p_BioHisBur"][key] == pytest.approx(capri, rel=1e-13)


def test_soil_carbon_and_its_factor(usa):
    assert usa["p_SOCfactor"][("USA", "CROP", "CoolTempDry")] == pytest.approx(3.2243568774893188, rel=1e-13)
    assert usa["p_soilCarbon"][("USA", "WarmTempDry", "GRSLND", "SOC")] == pytest.approx(37.75770689861244, rel=1e-13)
    sh = [v for (r, cz, c, it), v in usa["p_soilCarbon"].items() if c == "GRSLND" and it == "climSh"]
    assert sum(sh) == pytest.approx(1.0, abs=1e-14)


def test_climate_shares_complete_with_all_land():
    """A class without areas takes all land's climate shares; the condition reads the shares before the statement
    (GAMS's assignment), so every climate zone of all land is filled, not only the first."""
    sets = LulucfSets.load()
    lev = {("X", "Boreal", "any_lu"): 1.0, ("X", "CoolTempWet", "any_lu"): 3.0, ("X", "Boreal", "cropland"): 2.0}
    s = p_sharClimLuJRC(lev, ["X"], sets)
    assert s[("X", "CoolTempWet", "wetland")] == pytest.approx(0.75) and s[("X", "Boreal", "wetland")] == pytest.approx(0.25)
    assert s[("X", "Boreal", "cropland_tot")] == 1.0 and ("X", "CoolTempWet", "cropland_tot") not in s
    usa = _csv(FILES["p_levlClimLuJRC"], "USA")
    assert p_sharClimLuJRC(usa, ["USA"], sets)[("USA", "CoolTempDry", "cropland_tot")] == \
        pytest.approx(0.24938334940746443, rel=1e-13)
