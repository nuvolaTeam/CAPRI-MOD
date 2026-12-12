"""CAPREG's base-year task ported (capri_mod/pipeline/capreg): the statements after the feed distribution on small
cases, and Denmark's base year (one regional unit) against CAPREG's own 2017 results on the raw set (res_17DK,
reqrel_17DK): the feed distribution, the manure call, the aggregation and the requirement corrections, each within the
project lead's 1% (tools/check/check_capreg_manure_2017.py runs every member state)."""
import sys
from pathlib import Path

import pytest

from capri_mod.data.definitions import capri_pairs, capri_set
from capri_mod.pipeline.capreg.equations import capreg
from capri_mod.projection.equations import calc_nexport

ROOT = Path(__file__).resolve().parents[3]


def test_the_excretion_correction_is_the_calibrated_over_the_functions_crude_protein():
    """capreg.gms l. 2092-2093: per technology with a level share, CRPR calibrated / CRPR of the function; 0 where the
    function gives none."""
    shares = {("R", "DCOL", "LEVL", "T"): 1.0, ("R", "SOWS", "LEVL", "T"): 1.0, ("R", "SOWS", "YPIG", "T"): 0.2}
    calibrated = {("R", "DCOL", "T", "CRPR"): 1.2, ("R", "SOWS", "T", "CRPR"): 0.5}
    function = {("R", "DCOL", "T", "CRPR"): 1.0}
    assert capreg.p_animExcrProtCorrFact_Y(shares, calibrated, function) == {("R", "DCOL", "T"): 1.2,
                                                                            ("R", "SOWS", "T"): 0.0}


def test_the_requirement_corrections_and_the_energy_parts():
    """capreg.gms l. 2147-2181: the correction is calibrated / function - 1 where the function is not 0; the energy's
    parts take the energy's correction; the single feeds' positions go."""
    p_animReq = {("R", "DCOL", "T", "ENNE"): 110.0, ("R", "DCOL", "T", "NEM"): 50.0, ("R", "DCOL", "T", "FGRA"): 0.3}
    v_animReq_L = {("R", "DCOL", "T", "ENNE"): 100.0, ("R", "DCOL", "T", "CRPR"): 0.0}
    corrections = capreg.p_animReqCorrFac(p_animReq, v_animReq_L, frozenset({"DCOL"}), frozenset({"ENNE", "CRPR"}))
    assert corrections == {("R", "DCOL", "T", "ENNE"): pytest.approx(0.1)}
    capreg.p_animReq_SUBENE(p_animReq, corrections, frozenset({"DCOL"}), ("NEM",))
    capreg.p_animReq_REQ_FEED_off(p_animReq, frozenset({"DCOL"}), frozenset({"FGRA"}))
    assert p_animReq == {("R", "DCOL", "T", "ENNE"): 110.0, ("R", "DCOL", "T", "NEM"): pytest.approx(55.0)}


def test_the_regions_manure_total_sums_every_production_activity():
    """capreg.gms l. 2097-2098: the sum runs over MPACT, the crops' manure applied included, as CAPRI writes it."""
    DATA = {("R", "DCOL", "MANN"): 100.0, ("R", "DCOL", "LEVL"): 2.0, ("R", "SWHE", "MANN"): 40.0,
            ("R", "SWHE", "LEVL"): 5.0}
    capreg.DATA_GROF_MANN(DATA, ("R",), ("DCOL", "SWHE", "BARL"))
    assert DATA[("R", "GROF", "MANN")] == pytest.approx((200.0 + 200.0) * 0.001)


def test_the_n_in_products_of_a_dairy_cow_and_of_the_sows():
    """fert/calc_nexport.gms on a dairy cow (beef, milk, calves out, a cow bought) and on the sows (piglets, pork)."""
    DATA = {("R", "DCOL", "LEVL"): 1.0, ("R", "DCOL", "BEEF"): 100.0, ("R", "DCOL", "COMI"): 6000.0,
            ("R", "DCOL", "YCAF"): 400.0, ("R", "DCOL", "YCAM"): 400.0, ("R", "DCOL", "ICOW"): 300.0,
            ("R", "SOWS", "LEVL"): 1.0, ("R", "SOWS", "YPIG"): 25000.0, ("R", "SOWS", "PORK"): 30.0}
    calc_nexport.DATA_CRPR_EXPT(DATA, ("R",), ("DCOL", "SOWS"), frozenset(capri_set("MNRUMI")),
                                frozenset(capri_set("CALF")), frozenset(capri_set("BULF")), frozenset(capri_set("DCOW")),
                                frozenset(capri_pairs("PACT_TO_O")), frozenset(capri_pairs("PACT_TO_I")))
    cow = 100.0 * 0.022 / 0.54 + 6000.0 * 0.0054 + 800.0 / 1000 * 50 * 0.030 - 300.0 / 1000 * 575 * 0.0220
    sows = 25000.0 / 1000 * 20 * 0.0251 + 30.0 * 0.0251 / 0.78
    assert DATA[("R", "DCOL", "CRPR_EXPT")] == pytest.approx(cow, rel=1e-14)
    assert DATA[("R", "SOWS", "CRPR_EXPT")] == pytest.approx(sows, rel=1e-14)


def test_denmarks_base_year_after_the_feed_distribution_is_capregs():
    """Denmark (one regional unit, DK000000): every compared item within 1% of CAPREG's res_17DK and reqrel_17DK, the
    manure items within 1e-4 (measured 10 December 2026 on DK and AT: CRPR_EXPT, MANP, MANK within 1e-11, MANN within
    3e-5, the corrections within 1e-4)."""
    sys.path[:0] = [str(ROOT / "tools" / "check"), str(ROOT / "tools" / "lib")]
    try:
        import check_capreg_feed_distribution_2017 as feed_check
        import check_capreg_manure_2017 as manure_check
        from raw_set import symbol
        from capri_mod.projection.equations import load_base_data_and_trends as ly
        inputs, capreg_data = feed_check.capreg_inputs("DK", ly.YearSets.from_codes(), None)
        table = symbol("results/capreg/reqrel_17DK", "p_animReqCorrFac1", None)
    except Exception as e:                                      # no access to the raw dataset
        pytest.skip(f"the raw dataset is not available: {e}")
    reqrel = {(r, a, t, i): float(v) for r, a, t, i, v in zip(table.d1, table.d2, table.d3, table.d4, table.value)}
    from capri_mod.pipeline.capreg.base_year_aggregation import base_year_aggregation
    from capri_mod.pipeline.capreg.base_year_feed import base_year_feed
    from capri_mod.pipeline.capreg.base_year_manure import base_year_manure
    state = base_year_feed(inputs, [])
    base_year_manure(inputs, state)
    corrections = base_year_aggregation(inputs, state)
    result = manure_check.compare(inputs, state, corrections, capreg_data, reqrel)
    compared = result[~result.what.str.startswith("GROF")]
    assert len(compared) > 500
    assert (compared.result != "outside 1%").all(), compared[compared.result == "outside 1%"].to_string()
    manure = compared[compared.what == "manure"]
    assert manure.rel_gap.abs().max() < 1e-4


def test_the_base_year_fertiliser_priors_are_means_over_the_years_with_an_estimate():
    """fert/ferttrm_bas.gms l. 180-197 and 208-235 (R1): the sum over AYEARS over the number of years with an entry,
    a mean of 0 no record (GAMS), only the run's regions, the distribution's accuracy 1, the mineral rates' standard
    deviation mode over accuracy and their copy to "Y"."""
    from capri_mod.pipeline.capreg.equations import ferttrm_bas as F
    ay = F.AYEARS(2017)
    assert ay == ("2016", "2017", "2018")
    pfd = {("R", "postMode", "MINE", "NITF", "BARL", "2016"): 10.0, ("R", "postMode", "MINE", "NITF", "BARL", "2018"): 14.0,
           ("R", "postMode", "MINE", "NITF", "BARL", "2015"): 99.0, ("EU", "postMode", "MINE", "NITF", "BARL", "2017"): 5.0,
           ("R", "postMode", "EXCR", "NITF", "BARL", "2016"): -1e-15, ("R", "postMode", "EXCR", "NITF", "BARL", "2017"): 1e-15}
    assert F.p_priFertDist_bas(pfd, ay, {"R"}) == {("R", "priMode", "MINE", "NITF", "BARL", "BAS"): 12.0,
                                                   ("R", "accuracy", "MINE", "NITF", "BARL", "BAS"): 1.0}
    pmr = {("R", "postMode", "BARL", "NITF", "2017"): 60.0, ("R", "accuracy", "BARL", "NITF", "2016"): 2.0,
           ("R", "accuracy", "BARL", "NITF", "2017"): 4.0, ("R", "weight", "BARL", "NITF", "2017"): 0.5}
    bas = F.p_priMinRate_bas(pmr, ay, {"R"})
    assert bas[("R", "sdev", "BARL", "NITF", "BAS")] == pytest.approx(20.0) and len(bas) == 4
    assert F.p_priMinRate_y(bas)[("R", "accuracy", "BARL", "NITF", "Y")] == pytest.approx(3.0)
    with pytest.raises(ZeroDivisionError):
        F.p_priMinRate_bas({("R", "postMode", "BARL", "NITF", "2017"): 60.0}, ay, {"R"})


def test_denmarks_base_year_fertiliser_priors_are_capregs():
    """R1 on Denmark: every prior the port sets at "BAS" equals the one CAPRI stored in priFertDist_DK1730defaulta
    (tools/check/check_capreg_fert_priors_2017.py runs every member state)."""
    sys.path[:0] = [str(ROOT / "tools" / "check"), str(ROOT / "tools" / "lib")]
    try:
        import check_capreg_fert_priors_2017 as chk
        d = chk.check_country("DK")
    except Exception as e:                       # no access to the raw set (CI without the token)
        pytest.skip(f"the raw dataset is not available: {e}")
    assert len(d) > 400 and (d.result == "match").all(), d[d.result != "match"].head()      # 467 records


def test_the_residue_flows_bounds_and_the_member_states_widening():
    """fert/ferttrm_cor_tj.gms l. 803-885: a factor 100 either side of the mode; the residues' maximum the smaller of
    the residues' share and the need's share (times 1.3 for N); their minimum the smaller of half the net need and the
    larger of half the deposition and a quarter of the residues, a tenth of the maximum where it reaches it; the member
    state's residue bounds widened to its units' sums."""
    from capri_mod.fert.equations import ferttrm_cor_tj as T
    y = {("U1", "priMode", "MINE", "NITF", "G", "Y"): 10.0, ("U1", "priMode", "CRES", "NITF", "G", "Y"): 4.0,
         ("U2", "priMode", "CRES", "NITF", "G", "Y"): 6.0, ("MS", "priMode", "CRES", "NITF", "G", "Y"): 8.0}
    DATA = {("U1", "C", "LEVL"): 2.0, ("U1", "C", "MANN"): 30.0, ("U1", "C", "NITF"): 100.0,
            ("U1", "D", "MANN"): 50.0,
            ("U2", "C", "LEVL"): 1.0, ("U2", "C", "MANN"): 10.0, ("U2", "C", "NITF"): 100.0,
            ("MS", "C", "LEVL"): 3.0, ("MS", "C", "MANN"): 70.0 / 3, ("MS", "C", "NITF"): 100.0}
    out = T.p_priFertDist_bounds(y, DATA, {("U1", "ATMDEP"): 20.0}, {("U1", "C", "BIOFIX"): 0.5},
                                 ("U1", "U2", "MS"), "MS", ("U1", "U2"), ("C", "D"), {"G": ("C",)},
                                 (("MANN", "NITF"),))
    assert out[("U1", "priMin", "MINE", "NITF", "G", "Y")] == pytest.approx(0.1)
    assert out[("U1", "priMax", "MINE", "NITF", "G", "Y")] == pytest.approx(1000.0)
    # U1: min(50 x 2 x .5 + 2 x 30 x .5, 2 x max(45, 33)) x 1.3 = min(80, 90) x 1.3
    assert out[("U1", "priMax", "CRES", "NITF", "G", "Y")] == pytest.approx(104.0)
    # U1: 2 x min(100 x .5 x .5, max(20 x .5, 30 x .25))
    assert out[("U1", "priMin", "CRES", "NITF", "G", "Y")] == pytest.approx(20.0)
    # U2 (no deposition): max = min(10 x .5 + 10 x .5, 1 x max(15, 33)) x 1.3 = 13; min = min(50, max(0, 2.5)) = 2.5
    assert out[("U2", "priMax", "CRES", "NITF", "G", "Y")] == pytest.approx(13.0)
    assert out[("U2", "priMin", "CRES", "NITF", "G", "Y")] == pytest.approx(2.5)
    # the member state: its own bounds widened to the units' sums
    assert out[("MS", "priMin", "CRES", "NITF", "G", "Y")] == pytest.approx(min(22.5, 3 * min(25.0, 70.0 / 3 * .25)))
    assert out[("MS", "priMax", "CRES", "NITF", "G", "Y")] == pytest.approx(117.0)


def test_a_crop_without_a_main_output_yield_or_fallow_land_has_no_retention():
    """fert/fertned.gms l. 98-99, 233: the need is 0 without a smoothed yield and on fallow land; with one it is
    fertned's (capri_mod/supply/equations/fertned.DATA_FNUT_yield)."""
    from capri_mod.pipeline.capreg import base_year_fert as BF
    from capri_mod.supply.equations import fertned as FN
    DATA = {("U", "SWHE", "LEVL"): 1.0, ("U", "SWHE", "SWHE"): 7000.0, ("U", "SWHE", "O_HP"): 7000.0,
            ("U", "SWHE", "NITF"): 999.0, ("U", "FALL", "LEVL"): 1.0, ("U", "FALL", "NITF"): 5.0,
            ("U", "VSET", "LEVL"): 1.0, ("U", "VSET", "NITF"): 4.0}
    parts = {("U", "SWHE", "NITF"): dict(o_hp=7000.0, stra=5000.0, need_main=25.0, need_stra=5.0, maxf=400.0,
                                         double_maxf=0)}
    BF.DATA_FNUT_retention(DATA, ("U",), "MS", ("SWHE", "FALL", "VSET"), ("NITF",), {"SWHE": ("SWHE",)}, parts)
    assert DATA[("U", "SWHE", "NITF")] == pytest.approx(FN.DATA_FNUT_yield(7000.0, 5000.0, [25.0], 5.0, 400.0, False))
    assert DATA[("U", "FALL", "NITF")] == 0.0 and DATA[("U", "VSET", "NITF")] == 0.0


def test_denmarks_base_year_flow_bounds_are_capregs():
    """Denmark's bounds of the distribution's flows (one regional unit) from CAPREG's base-year data and the stored
    priors' modes equal the bounds CAPRI stored at "BAS" (tools/check/check_capreg_fert_bounds_2017.py runs every
    member state)."""
    sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]
    import check_capreg_fert_bounds_2017 as C
    from capri_mod.projection.equations import load_base_data_and_trends as ly
    try:
        d = C.check_country("DK", ly.YearSets.from_codes())
    except Exception as e:                      # the raw set unreachable
        pytest.skip(f"CAPRI's files not reachable: {e}")
    assert len(d) > 200                         # Denmark: 258 bounds
    assert (d.result == "match").all(), d[d.result != "match"].head().to_string()


def test_the_start_values_from_the_priors_and_the_soil_balance_terms():
    """fert/ferttrm_cor_tj.gms l. 1166-1300 on one region, one crop and one animal: the manure at the tail, the
    purchase at the member state's dose, the trade from the applied-or-exported manure, and the soil surplus's terms
    per ha adding up."""
    from capri_mod.fert.equations import ferttrm_cor_tj as T
    DATA = {("R", "SWHE", "LEVL"): 100.0, ("R", "SWHE", "NITF"): 150.0, ("R", "SWHE", "MANN"): 30.0,
            ("R", "DCOW", "LEVL"): 50.0, ("R", "DCOW", "MANN"): 100.0, ("R", "UAAR", "LEVL"): 100.0,
            ("MS", "NETF", "NITF"): 20000.0, ("MS", "UAAR", "LEVL"): 1000.0}
    tf = {("R", "SWHE", "LEVL", "T"): 1.0, ("R", "DCOW", "LEVL", "T"): 1.0}
    emi = {("R", "DCOW", "N", "GASRUNTOT"): 0.2, ("R", "NETF", "N", "GASRUNTOT"): 0.1}
    v = T.start_values_from_priors(
        DATA, tf, emi, {("R", "priMode", "MINE", "NITF", "WHEA", "Y"): 10.0}, {}, {("R", "NITF"): 1.25},
        {("R", "NITF"): 5.0}, {("R", "WHEA"): 0.3}, {("R", "priMode", "MANN", "y"): 1.0}, "MS", ("R",),
        ("SWHE", "DCOW"), ("DCOW",), (("ARAC", "SWHE"),), ("ARAC", "FRUN", "GRAS"), ("WHEA",), ("NITF",), ("MANN",),
        (("MANN", "NITF"),), ("MINE",), ("T",), (), ())
    assert v["v_manExportOrAppl"][("R", "MANN")] == pytest.approx(50 * 100 * 0.8 * 0.001)
    assert v["v_netPutQuant"][("R", "NITF")] == pytest.approx(-20000 / 1000 * 0.001 * 100)   # a purchase
    assert v["v_actLevl"][("R", "ARAC", "T")] == pytest.approx(100.0)
    assert v["v_ManureNPK"][("R", "NITF")] == pytest.approx(4.0)
    assert v["v_netPutQuant"][("R", "MANN")] == 1.0 and v["v_manureExports"][("R", "MANN")] == 1.0
    T.derived_start_values(v, DATA, tf, emi, {("R", "ATMDEP"): 10.0}, {}, {}, "MS", ("R",), ("R",), ("SWHE",),
                           ("DCOW",), ("WHEA",), ("NITF",), ("MANN",), (("MANN", "NITF"),), ("T",),
                           ("ARAC", "FRUN", "GRAS"))
    # applied-or-exported manure equals the manure at the tail: no trade
    assert v["v_manureExports"][("R", "MANN")] == 0.0 and v["v_manureNetExportHa"][("R", "NITF")] == 0.0
    assert v["v_gasrunani"][("R", "NITF")] == pytest.approx(50 * 100 * 0.2 / 100)
    assert v["v_excret"][("R", "NITF")] == pytest.approx(40.0 + 10.0)
    assert v["v_minfert"][("R", "NITF")] == pytest.approx(20.0)
    assert v["v_atmosd"][("R", "NITF")] == pytest.approx(10.0) and v["v_Cresid"][("R", "NITF")] == pytest.approx(20.0)
    assert v["v_expprd"][("R", "NITF")] == pytest.approx(150.0)
    tot = 20.0 + 50.0 + 10.0 + 20.0 - 150.0
    assert v["v_nutSurTot"][("R", "NITF")] == pytest.approx(tot)
    assert v["v_nutSurSoi"][("R", "NITF")] == pytest.approx(tot - 10.0 - 20.0 * 0.1)
    assert v["v_nutSurSoiKt"][("R", "NITF")] == pytest.approx((tot - 12.0) * 100 * 0.001)


def test_denmarks_fertiliser_estimation_recovers_capregs_factors():
    """m_fertDist for Denmark (one regional unit), solved from CAPRI's start without restart files: the need factors,
    the availability factors of manure and residues within 1% of CAPREG's posteriors at "BAS"
    (tools/check/check_capreg_fert_dist_2017.py; the flows of the groups no term anchors stay apart, see the plan)."""
    sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]
    import check_capreg_fert_dist_2017 as C
    from capri_mod.fert.equations import fert_mod as FM
    from capri_mod.projection.equations import load_base_data_and_trends as ly
    try:
        st, capri = C.fert_state("DK", ly.YearSets.from_codes(), "priors")
    except Exception as e:                      # the raw set unreachable
        pytest.skip(f"CAPRI's files not reachable: {e}")
    m, obj = FM.m_fertDist(st)
    out = FM.solve_m_fertDist(m, obj)
    assert out["status"] in ("Solve_Succeeded", "Solved_To_Acceptable_Level") and out["max_violation"] < 1e-6
    d = C.compare(st, capri)
    factors = d[d.variable.isin(["v_cropNutNeedMultFact", "v_cropNutNeedAddFact", "v_nutAvailFactExcr",
                                 "v_nutAvailFactCres"])]
    assert len(factors) == 12 and (factors.result == "within 1%").all(), factors.to_string()


def test_austrias_fertiliser_estimation_is_capregs():
    """m_fertDist for Austria (nine regional units, the manure trade among them), solved from CAPRI's start without
    restart files by CAPRI's loop with the port's solver rule (Uno's filter SQP, K278): every posterior CAPREG stored at
    "BAS" (the flows, the need and availability factors, the manure shares) within 1% (with grassland's level 0 at the
    estimation, envind/ammo.gms l. 645). IPOPT alone ends at another local optimum (587 of 1,345 within 1%)."""
    sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]
    import check_capreg_fert_dist_2017 as C
    from capri_mod.fert.equations import ferttrm_cor_tj as T
    from capri_mod.projection.equations import load_base_data_and_trends as ly
    pytest.importorskip("unopy")
    try:
        st, capri = C.fert_state("AT", ly.YearSets.from_codes(), "priors")
    except Exception as e:                      # the raw set unreachable
        pytest.skip(f"CAPRI's files not reachable: {e}")
    out = T.solve_loop_m_fertDist(st)
    assert out["status"] == "Solve_Succeeded" and out["max_violation"] < 1e-6 and out["Try"] == 1
    d = C.compare(st, capri)
    assert len(d) > 1300 and (d.result == "within 1%").all(), d[d.result != "within 1%"].head().to_string()


def test_the_phase1_marginals_steer_albanias_widening_as_without_them():
    """Albania's m_fertDist is infeasible from CAPRI's start, so CAPRI's loop widens bounds from the marginals of the
    failed tries (ferttrm_cor_tj.gms l. 1592-1634). With the option phase1_marginals (beyond the port, K278) those
    marginals come from the written-out phase 1 at the point of least infeasibility: 7 variables at a bound. Albania
    then widens as with the marginals of IPOPT's end point and reaches the same optimum after 9 tries."""
    sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]
    import check_capreg_fert_dist_2017 as C
    from capri_mod.fert.equations import ferttrm_cor_tj as T
    from capri_mod.projection.equations import load_base_data_and_trends as ly
    pytest.importorskip("unopy")
    ys = ly.YearSets.from_codes()
    try:
        st, _ = C.fert_state("AL", ys, "priors")
        st2, _ = C.fert_state("AL", ys, "priors")
    except Exception as e:                      # the raw set unreachable
        pytest.skip(f"CAPRI's files not reachable: {e}")
    lines = []
    out = T.solve_loop_m_fertDist(st, phase1_marginals=True, log=lines.append)
    off = T.solve_loop_m_fertDist(st2)
    assert any("phase 1:" in s and "7 marginals" in s for s in lines), lines
    assert out["status"] == "Solve_Succeeded" and out["WidenBounds"] == off["WidenBounds"] == 2
    assert out["Try"] == off["Try"] == 9 and abs(out["objective"] - off["objective"]) < 1e-6 * abs(off["objective"])


def test_denmarks_rates_per_crop_follow_the_flows_as_capregs():
    """fert/calc_dist_per_crop.gms on Denmark's estimation, solved with CAPRI's loop: the rates per crop (NMIN, NMAN,
    NCRD, the retention rows, NMIR, P and K alike) within 1% of CAPREG's stored base year wherever their group's flows
    are; the rows outside belong to the groups no term of CAPRI's objective anchors (pulses, other arable fodder,
    rapeseed, wheat: see the plan's R2c)."""
    sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]
    import check_capreg_fert_dist_2017 as C
    from capri_mod.fert.equations import ferttrm_cor_tj as T
    from capri_mod.projection.equations import load_base_data_and_trends as ly
    try:
        st, capri = C.fert_state("DK", ly.YearSets.from_codes(), "priors")
    except Exception as e:                      # the raw set unreachable
        pytest.skip(f"CAPRI's files not reachable: {e}")
    out = T.solve_loop_m_fertDist(st)
    assert out["status"] == "Solve_Succeeded" and out["Try"] == 1
    d = C.compare_per_crop(st)
    assert len(d) > 300 and (d.result == "within 1%").sum() >= 0.94 * len(d)
    crops = {c for g in ("PULS", "OAFC", "RAPN", "WHEA") for c in st.CACT_TO_NGRP.get(g, ())}
    outside = {k.split("|")[1] for k in d[d.result != "within 1%"].key}
    assert outside <= crops, sorted(outside - crops)


def test_austrias_aggregates_and_balance_rows_after_the_estimation_are_capregs():
    """fert/ferttrm_cor_tj.gms l. 1771-2152 on CAPRI's stored posteriors of Austria's regions (no solve, so the check is
    of these statements alone): the member state's and NUTS 1 regions' factors and flows within 1% of CAPRI's stored
    aggregates, and the rows CAPREG stores after the estimation (GROF, CORF, NETF, INTF, LOSF, UVAG of manure, the
    member state's MINS), the animals' ammonia (GNH3, from the base year's emission losses of envind/ammo.gms,
    capri_mod/pipeline/capreg/base_year_ammo.py) and the units' N balance rows (reports/calc_nbalance.gms at
    capreg.gms l. 2313: EXPPRD ... SURSOI, LEACHI, per ha of UAAR as res_17 stores them) within 1% of res_17."""
    sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]
    import check_capreg_fert_dist_2017 as C
    from capri_mod.projection.equations import load_base_data_and_trends as ly
    year_sets = ly.YearSets.from_codes()
    try:
        st, capri = C.fert_state("AT", year_sets, "capri")
    except Exception as e:                      # the raw set unreachable
        pytest.skip(f"CAPRI's files not reachable: {e}")
    a = C.compare_aggregates(st, capri, year_sets)
    assert len(a) > 600 and (a.result == "within 1%").all(), a[a.result != "within 1%"].head().to_string()
    b = C.compare_balance(st, capri, year_sets)
    assert b.key.str.endswith("GNH3").sum() > 200, "no GNH3 rows compared"
    assert b.variable.str.startswith("DATA N balance").sum() > 250, "no N balance rows compared"
    assert len(b) > 500 and (b.result == "within 1%").all(), b[b.result != "within 1%"].head().to_string()


def _base_year_ammo(cc: str):
    """The port's base-year (p_Nemidat, p_emiLoss, p_nitrBalance) of a member state and res_17's DATA at "Y"."""
    sys.path[:0] = [str(ROOT / "tools" / "lib")]
    from raw_set import symbol
    from capri_mod.pipeline.capreg import base_year_ammo as BA
    ms = next(m for m in capri_set("MS") if m[:2] == cc)
    mr = set(capri_pairs("MAP_RR"))
    ru = sorted(r for r in capri_set("RU") if r == ms or (ms, r) in mr)
    rs = sorted({ms} | set(ru) | {r for r in capri_set("SRNUTS1") if (ms, r) in mr})
    try:
        res = symbol(f"results/capreg/res_17{cc}", "DATA2")
        tsd = symbol(f"results/capreg/Capreg_tseries/{cc}_17", "DATA")
    except Exception as e:                      # the raw set unreachable
        pytest.skip(f"CAPRI's files not reachable: {e}")
    res = res[(res.d4 == "Y") & res.d1.isin(rs) & res.value.notna()]
    DATA = {(r, c, w): float(v) for r, c, w, v in zip(res.d1, res.d2, res.d3, res.value)}
    tsd = tsd[(tsd.d4 == "Y") & (tsd.d3 == "LEVL") & tsd.d1.isin(rs) & tsd.value.notna()]
    restart = {(r, c, "LEVL"): float(v) for r, c, v in zip(tsd.d1, tsd.d2, tsd.value)}
    sets = (capri_set("DACT"), capri_pairs("DACT_TO_PACT"), capri_set("MACT"))
    out = BA.base_year_ammo(ms, ru, rs, BA.levels(restart, rs, *sets), BA.levels(DATA, rs, *sets))
    return out, DATA, ru


@pytest.mark.parametrize("cc", ["DK", "AT"])
def test_the_base_year_emission_losses_are_capregs(cc):
    """envind/ammo.gms's two calls of CAPREG's base-year task (capri_mod/pipeline/capreg/base_year_ammo.py): every
    animal's gaseous and runoff losses per unit of N excreted equal res_17's GASANI / MANN and RUNANI / MANN (calc_
    nbalance.gms), and the mineral N's GASMIN, RUNMIN and NH3MIN over MINFER. Denmark is one regional unit: its split
    activities' runoff holds what the first call left (the second call alone gives 10% less)."""
    (_p, e, _nb), DATA, ru = _base_year_ammo(cc)
    maact = set(capri_set("MAACT"))
    n = 0
    for (r, a, w), mann in DATA.items():
        if w != "MANN" or not mann or r not in ru or a not in maact:
            continue
        for item, typ in (("GASANI", "GASTOT"), ("RUNANI", "RUNTOT")):
            assert e.get((r, a, "N", typ), 0.0) == pytest.approx(DATA.get((r, a, item), 0.0) / mann, rel=1e-9, abs=1e-12), (r, a, item)
            n += 1
    for r in ru:
        minfer = DATA.get((r, "MINFER", "NITF"), 0.0)
        for item, (m, t) in (("GASMIN", ("N", "GASTOT")), ("RUNMIN", ("N", "RUNTOT")), ("NH3MIN", ("NH3", "GASTOT"))):
            assert minfer * e.get((r, "NETF", m, t), 0.0) == pytest.approx(DATA.get((r, item, "NITF"), 0.0), rel=1e-9), (r, item)
            n += 1
    assert n > 30


def test_the_second_call_keeps_the_split_activities_factors_of_the_first():
    """CAPRI does not reset p_Nemidat between the calls of envind/ammo.gms: in Denmark (one regional unit) the dairy
    cows' runoff of the base year holds the factors the first call copied to DCOL (l. 1145). Run alone, the second
    call gives about 10% less, as the first call's absence would (res_17: 0.0404 of the N excreted)."""
    from capri_mod.environmental.equations import ammo as AM
    from capri_mod.pipeline.capreg.miterra_inputs import read_miterra_inputs
    from capri_mod.pipeline.capreg import base_year_ammo as BA
    (_p, e, _nb), DATA, ru = _base_year_ammo("DK")
    capri = DATA[("DK000000", "DCOL", "RUNANI")] / DATA[("DK000000", "DCOL", "MANN")]
    assert e[("DK000000", "DCOL", "N", "RUNTOT")] == pytest.approx(capri, rel=1e-9)
    sets = (capri_set("DACT"), capri_pairs("DACT_TO_PACT"), capri_set("MACT"))
    alone = AM.ammo_call(read_miterra_inputs(), BA.ammo_sets("DK000000", ru, ["DK000000"]),
                         BA.levels(DATA, ["DK000000"], *sets), BA.CAPREG_SCEN_YEAR)[1]
    assert alone[("DK000000", "DCOL", "N", "RUNTOT")] < 0.95 * capri


@pytest.mark.parametrize("cc", ["DK", "AT"])
def test_the_crops_n_surplus_is_capregs_from_its_own_rows(cc):
    """reports/calc_nbalance.gms l. 357-364 (calc_nbalance.DATA_SURSOI_crops) on CAPREG's stored rows per crop (NMIN,
    NMAN, NCRD, NRET), the base year's losses and the time series file's p_nitrFact: every crop's N surplus to the soil
    per ha and its mean over the farmland as res_17 holds them. GRAS is no column of the report (MCACT holds GRAE and
    GRAI); res_17's GRAS row comes from a later aggregation."""
    from raw_set import symbol
    from capri_mod.environmental.equations import calc_nbalance as NB
    (_p, e, _nb), DATA, ru = _base_year_ammo(cc)
    nf = symbol(f"results/capreg/Capreg_tseries/{cc}_17", "p_nitrFact")
    p_nitrFact = {(r, c, str(i).upper()): float(v) for r, c, i, v in zip(nf.d1, nf.d2, nf.d3, nf.value)}
    mcact = set(capri_set("MCACT"))
    capri = {k: v for k, v in DATA.items() if k[0] in ru and k[2] == "SURSOI" and (k[1] in mcact or k[1] == "UAAR")}
    D = {k: v for k, v in DATA.items() if k[2] != "SURSOI"}
    NB.DATA_SURSOI_crops(D, ru, capri_set("MCACT"), e, p_nitrFact)
    assert len(capri) > 20
    for k, c in capri.items():
        assert D.get(k, 0.0) == pytest.approx(c, rel=1e-6, abs=1e-6), k


def test_austrias_stored_base_year_posteriors_are_capregs():
    """fert/store_ferttrm_results.gms "BAS" (capri_mod/fert/equations/store_ferttrm_results.py) after ferttrm_bas.gms
    l. 245 fixes the manure shares, on CAPRI's stored posteriors of Austria's units (no solve) aggregated to the member
    state and NUTS 1: every record CAPRI stored at "BAS" that the store writes (the flows' and factors' posteriors and
    bounds, the need factors' and manure shares' priors and accuracies, the rate posteriors, the manure trade) within
    1% of CAPRI's priFertDist file."""
    sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "check")]
    import check_capreg_fert_dist_2017 as C
    from capri_mod.projection.equations import load_base_data_and_trends as ly
    year_sets = ly.YearSets.from_codes()
    try:
        st, capri = C.fert_state("AT", year_sets, "capri")
    except Exception as e:                      # the raw set unreachable
        pytest.skip(f"CAPRI's files not reachable: {e}")
    d = C.compare_store(st, capri, year_sets)
    assert len(d) > 10000 and (d.result == "within 1%").all(), d[d.result != "within 1%"].head().to_string()
