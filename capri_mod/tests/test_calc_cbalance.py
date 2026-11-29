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


def test_run_items_of_a_unit():
    """carbon_report.unit_items: the model's animals split into CAPRI's activities by their levels at "Y", each with
    the model animal's ration per head and its own young animals; the crops in CAPRI's codes (CORN as MAIZ); the
    manure trade's net exports in 1000 t N; the residues at the run's yields equal the year's data at the year's
    yields."""
    from types import SimpleNamespace
    import pandas as pd
    from capri_mod.environmental.carbon_report import CarbonRunData, unit_items
    R = CarbonRunData.get()
    s = pd.read_parquet(DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" /
                        "carbon_balance_simini.parquet")
    y = float(s[(s.symbol == "DATA") & (s.d0 == "DK000000") & (s.d1 == "SWHE") & (s.d2 == "SWHE")].value.iloc[0])
    res = SimpleNamespace(activities={"DCOW": 100.0, "SWHE": 500.0, "CORN": 4.0}, feed_t={"DCOW": {"FGRA": 4.0e5}},
                          iset=0.0, histosol_fallow={}, manure_trade=(10.0, 4.0), cover_crops={"req": 5.0},
                          yields_y={"SWHE": y / 1000.0}, luc={"transitions": {"CRPCRP": 400.0, "GRSGRS": 90.0}})
    x = unit_items(R, "DK000000", res, 0.5, {"DCOW": 130.0}, {"GRAS": 1.0}, False)
    w = R.members("DK000000", "DCOW")
    assert set(w) == {"DCOL", "DCOH"} and sum(w.values()) == pytest.approx(1.0, rel=1e-15)
    assert x["LEVL"]["DCOL"] + x["LEVL"]["DCOH"] == pytest.approx(100.0, rel=1e-15)
    assert x["feed"]["DCOL"]["FGRA"] == pytest.approx(4000.0, rel=1e-15)          # kg per head
    assert x["iyani"]["DCOL"]["ICOW"] == R.anim[("DK000000", "DCOL")]["ICOW"]
    assert x["LEVL"]["MAIZ"] == 4.0 and x["UAAR"] == 504.0 and x["MTRADE_NITF"] == pytest.approx(0.006, rel=1e-12)
    assert x["residues"]["SWHE"] == pytest.approx(R.D.residues["DK000000"]["SWHE"], rel=1e-12)
    assert "wintercov" not in x


def test_feed_by_member_state():
    """The market's bulks per member state (CAPRI's products, the wheat market WHEA as SWHE) and the fodder bulks'
    products from the units' rations (t -> 1000 t)."""
    from types import SimpleNamespace
    from capri_mod.environmental.carbon_report import feed_by_member_state
    f = feed_by_member_state({"DK000000": SimpleNamespace(feed_t={"DCOW": {"FGRA": 2000.0, "FCER": 5.0}})},
                             {"DK000000": {"WHEA": 3.0, "BARL": 1.0}}, {"DK000000": "DK000000"})
    assert f["DK000000"] == {"SWHE": 3.0, "BARL": 1.0, "GRAS": 2.0}


def test_legume_share_sequestration():
    """envind/leg_share.gms l. 80-83: 0.4 t C per ha at the maximum potential (grassland fixation 0.05), less where the
    rate is higher, on the temporary grassland part of OFAR."""
    from capri_mod.supply.equations.leg_share import othImpact_CO2SEQ_LegSh
    assert othImpact_CO2SEQ_LegSh(0.25, 0.05, 2030, 2017) == pytest.approx(0.4 * 0.75 * 44 / 12, rel=1e-15)
    assert othImpact_CO2SEQ_LegSh(0.0, 0.1, 2030, 2017) == pytest.approx(0.4 * 0.05 / 0.1 * 44 / 12, rel=1e-15)
    assert othImpact_CO2SEQ_LegSh(0.0, 0.2, 2030, 2017) == 0.0


def test_winter_cover_initial_share_takes_the_efa_area():
    """envind/cover_crops.gms l. 325-349: the initial share is the larger of SAPM 2016's share and the EFA 2015 catch-crop
    area (dat/envind/ccEfa.gdx, 1000 ha) over the UAA at "Y"; Bulgaria's BG020000 has no SAPM cover crops, so its share
    is the EFA area's (at CAPRI's Green Deal step the winter cover term of all 220 units with one reproduced within
    1.1e-6 with it, 49 units off without)."""
    import pandas as pd
    from capri_mod.data.definitions import capri_set
    from capri_mod.data.inputs import current
    w = current().csv("wintercov_inishare_2030.csv", "environment").set_index("region")
    assert (w.ini_share == w[["sapm_share", "ccefa_share"]].max(axis=1)).all()
    efa = pd.read_parquet(DATA_DIR / "sources" / "raw" / "capri" / "dat" / "envind" / "ccEfa.parquet").set_index("region")
    s = pd.read_parquet(DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" /
                        "carbon_balance_simini.parquet")
    mc = set(capri_set("MCACT"))
    d = s[(s.symbol == "DATA") & (s.d0 == "BG020000") & (s.d2 == "LEVL") & s.d1.isin(mc)]
    assert w.at["BG020000", "sapm_share"] == 0.0
    assert w.at["BG020000", "ini_share"] == pytest.approx(float(efa.at["BG020000", "value"]) / float(d.value.sum()),
                                                          rel=1e-14)
