"""CAPRI's carbon balance and soil carbon sequestration (capri_mod/environmental/equations/calc_cbalance.py,
cropresidues.py, capri_mod/environmental/carbon_balance.py; reports/calc_cbalance.gms approach B). The full check
against CAPRI's 2030 reference, every EU regional unit, is tools/check/check_calc_cbalance.py (it needs CAPRI's
result file); here the statements and the data on their own."""
from pathlib import Path

import pytest

from capri_mod.environmental.equations import calc_cbalance as CB
from capri_mod.environmental.equations import cropresidues as CR

DATA_DIR = Path(__file__).resolve().parents[2] / "capri_data"


def test_co2seq_denmark_at_capris_2030_reference():
    """DATA(DK000000, MCACT, "CO2SEQ", "2030") of CAPRI's 2030 reference (res_2_1730greendeal_refdefaulta dataOut:
    38.46238212858922 kg CO2 per ha for every crop) from its reported CRESID, INPGRA, INPAPP and UAAR (dataOut: CATC 0,
    so CRESID is the residues' carbon), CAPREG's base and the century slopes (the model's data)."""
    from capri_mod.environmental.carbon_balance import CarbonData
    D = CarbonData.load()
    cap = D.capreg["DK000000"]
    UAAR = 2659.478201770143
    bas = CB.p_carbSeqBas({k: cap[k] for k in ("CRESID", "INPGRA", "INPAPP")}, cap["UAAR"], UAAR)
    R = 5148.9992524092395 * 1000.0                                 # t C: CRESID (1000 t C) x 1000
    v = CB.DATA_MCACT_CO2SEQ({"X": 1.0}, {}, {"X": R / 0.4}, bas, D.slopes[("DK000000", "CRESSLOPE")],
                             D.slopes[("DK000000", "CMANSLOPE")], 442.8046786617637, 5195.895425434451, UAAR,
                             D.CALYEA_SIM, D.CALYEA_BAS)
    assert v == pytest.approx(38.46238212858922, rel=1e-13)


def test_crop_residues_from_the_years_yield():
    """crop_residues_2030.csv's DK soft wheat: cropresidues.gms's statements at sim_ini_21730's "Y" yield (the kept
    extract) and IPCC's table as filled and mapped (O_HP = the year's yield, fertned.gms)."""
    import pandas as pd
    from capri_mod.data.definitions import capri_pairs, capri_set
    from capri_mod.data.inputs import current
    s = pd.read_parquet(DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" /
                        "carbon_balance_simini.parquet")
    t = {(r.d0, r.d1): float(r.value) for r in s[s.symbol == "ipcc11_2"].itertuples()}
    P = CR.p_ipcc11_2(CR.ipcc11_2_fill(t, capri_set("OILS"), capri_set("permanentCrops")),
                      [(a.upper(), o.upper()) for a, o in capri_pairs("PACT_TO_Y")], capri_set("MCACT"))
    d = s[(s.symbol == "DATA") & (s.d0 == "DK000000") & (s.d1 == "SWHE")]
    Y = {r.d2: float(r.value) for r in d.itertuples()}
    r = CR.crop_residues(Y["SWHE"], Y["STRA"], {k: v for (a, k), v in P.items() if a == "SWHE"})
    f = current().csv("crop_residues_2030.csv", "environment")
    row = f[(f.region == "DK000000") & (f.activity == "SWHE")].iloc[0]
    assert r["CRag"] == pytest.approx(float(row.crag_kg_dm_ha), rel=1e-15)
    assert r["CRbg"] == pytest.approx(float(row.crbg_kg_dm_ha), rel=1e-15)
    # CAPRI's statements: STRAC = 0.8 O_HP crdm, crag = yildB slope + intercept (the intercept as written, in kg)
    assert r["STRAC"] == pytest.approx(0.8 * r["yildB"], rel=1e-15)
    assert r["CRag"] == pytest.approx(r["yildB"] * 1.29 + 0.75 - r["STRAC"], rel=1e-15)


def test_ipcc_fills_and_deletions():
    """cropresidues.gms l. 72-93: the oilseeds take soya's values where they have none, the permanent crops (OCRO
    among them) are deleted, so OCRO's activity carries no residues while OIND took OCRO's values first."""
    raw = {("SOYA", "CRDM"): 0.91, ("SOYA", "CRAG_SL"): 0.93, ("OCRO", "CRDM"): 0.88, ("RAPE", "CRDM"): 0.5}
    f = CR.ipcc11_2_fill(raw, ["RAPE", "SUNF"], ["OCRO"])
    assert f[("RAPE", "CRDM")] == 0.5 and f[("RAPE", "CRAG_SL")] == 0.93 and f[("SUNF", "CRDM")] == 0.91
    assert ("OCRO", "CRDM") not in f and f[("OIND", "CRDM")] == 0.88


def test_shares_take_the_default_products():
    """calc_cbalance.gms l. 43-52: a product without composition takes its default product's (Map_prd), so sugar
    (SUGA, no row of the digestibility table) takes molasses' (the rows passed include every ROWS element)."""
    dig = {"MOLA": {"NDF": 0.1, "CP": 8.5, "EE": 0.2, "ASH": 11.4}}
    s = CB.p_shareCPFA({}, dig, [("MOLA", "MOLA"), ("MOLA", "SUGA")], ["SUGA", "MOLA"])
    assert s["SUGA"] == s["MOLA"]
    assert sum(s["MOLA"][k] for k in CB.CPFA1) == pytest.approx(1.0, rel=1e-15)
    assert s["MOLA"]["NSC"] == pytest.approx((100.0 - 0.1 - 8.5 - 0.2 - 11.4) / 100.0, rel=1e-15)


def test_young_animal_carbon_uses_the_water_share():
    """calc_cbalance.gms l. 75: weight x the meat's carbon content x its water share / 100, as written."""
    c = CB.p_carbonContProd_IOYANI({"ICOW": 575.0}, {"BEEF": 0.5}, {"BEEF": {"WATER": 51.62}}, [("ICOW", "BEEF")])
    assert c["ICOW"] == pytest.approx(575.0 * 0.5 * 0.5162, rel=1e-15)


def test_options_terms():
    """The winter cover's, the tillage options' and the legume share's terms of CO2SEQ (l. 706-727, 766-768) and the
    options' sequestration per ha (l. 665, 684)."""
    assert CB.p_ghgMiti_othImpact_CO2SEQ(0.3, 2030, 2017) == pytest.approx(-0.3 * 44 / 12, rel=1e-15)
    assert CB.p_ghgMiti_othImpact_CO2SEQ(0.3, 2050, 2017) == pytest.approx(-0.3 * 20 / 33 * 44 / 12, rel=1e-15)
    assert CB.DATA_MCACT_CO2SEQ_WinterCov(-1.1, 50.0, 0.01, 2000.0, 1500.0) == \
        pytest.approx(-1.1 * (50.0 - 20.0) / 1500.0 * 1000.0, rel=1e-15)
    assert CB.DATA_MCACT_CO2SEQ_Till({"CONSTILL": (-0.4, 0.3, 0.1), "NOTILL": (-0.9, 0.05, 0.05)}) == \
        pytest.approx(-0.4 * 0.2 * 1000.0, rel=1e-15)
    assert CB.DATA_OFAR_CO2SEQ_LegSh(-1.2, 0.5) == pytest.approx(600.0, rel=1e-15)
