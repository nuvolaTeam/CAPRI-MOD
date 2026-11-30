"""CAPRI's GWP rows in the regional NLP under an emission tax (supply.ghg_tax_form "capri_rows", the default since 30
November 2026; register DEP-11; capri_mod/supply/regional_nlp/gwp_rows.py)."""
import pytest

from capri_mod.settings import current as _settings

REGION = "IR010000"


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_gwp_rows_equal_the_accounts_at_a_tax_solution():
    """At the solution of a carbon-tax run (EUR 50 per t CO2-eq, CAPRI's p_carbonTax(ru, "GGWP")) the rows the regional
    NLP prices (GWPCH4ENT_; the manure N rows GWPN2OMAN_, GWPN2OAPP_, GWPN2OGRA_ and GWPN2OAMM_'s manure term) equal
    the environmental accounts' items on the same solution (ghg_enteric; ghg_rows_n2oman + ghg_rows_n2oamm), as
    CAPRI's v_CO2EquEmis are its accounts' (supply/supply_model.gms l. 3074-3092, 4717-4724). The leaching row
    (GWPN2OLEA_) is CAPRI's as written and differs from the accounts by p_share_NMAN's factor (register DEP-11), so it
    is not compared here."""
    from capri_mod.model import CAPRIModel
    from capri_mod.scenarios.scenarios import carbon_tax_scenario
    from pathlib import Path
    assert str(_settings().get("supply.ghg_tax_form")) == "capri_rows"
    m = CAPRIModel(data_dir=str(Path(__file__).resolve().parents[2] / "capri_data"), verbose=False)
    m.run(scenario="BASELINE", regions=[REGION], max_outer_iter=2)
    m.run(custom_scenario=carbon_tax_scenario(50.0), regions=[REGION], max_outer_iter=2)
    res = m.seen.last_supply_results[REGION]
    rows = res.gwp_rows
    assert rows and "CH4ENT" in rows, rows
    ind = m.env_module.compute_indicators(res)
    ent = float(ind.ghg_enteric)
    assert ent > 0 and abs(float(rows["CH4ENT"]) - ent) <= 1e-9 * ent, (rows["CH4ENT"], ent)
    assert "N2OMAN" in rows and "N2OAMM" in rows, sorted(rows)
    man = float(ind.ghg_rows_n2oman) + float(ind.ghg_rows_n2oamm)
    got = float(rows["N2OMAN"]) + float(rows["N2OAMM"])
    assert man > 0 and abs(got - man) <= 1e-9 * man, (got, man)
