"""Which of CAPRI's baseline calibrations the market's behavioural terms of a year are taken from.

CAPRI's baseline calibration for a simulation year writes its market terms (the elasticity file elas_2_%BAS%%SIM%: the
GL demand's b terms and commitments, the NQ Hessians of supply, processing, feed and dairy, p_elasSupp) and writes the
same symbols again as elas_2_%BAS%%BAS% (arm/trim_elas.gms l. 2184-2185; the market data file likewise,
arm/define_land_params.gms l. 1424, 1442). The "1717" files of an installation are therefore the copies of its last
baseline calibration; CAPRI's ex-post simulation of the base year (%SIM% = %BAS%) reads them and recalibrates the
constant terms and the GL commitments at its point, DATA_CAL "BAS" (arm/load_cal.gms l. 170-245, arm/prep_market.gms
l. 635, 749). On the project lead's installation the copies are the 2050 calibration's (KNOWN_ISSUES K255; KB
plans/year2040/k253/K253_PLAN_2026-12-04.md section 8).

The project lead's choice (b), 4 December 2026 22:22: the base year's market terms come from CAPRI's 2030 calibration,
the model's baseline year, as CAPRI's ex-post gives them on an installation whose last calibration was 2030; not from
the "1717" copy, whose year depends on the installation's history (the 2050 terms gave the base year's GL food demand
own-price elasticities of median -1.03 at the 2017 point, the 2030 terms -0.65, KB section 10). The point stays the
year's own (DATA_CAL "BAS" for the base year).
"""

#: the simulation year whose baseline calibration's terms (elas_2_17<YY>) a year's inputs take
ELAS_CALIBRATION = {2017: 2030, 2030: 2030, 2040: 2040, 2050: 2050}


def elas_file(year: int) -> str:
    """The name of CAPRI's elasticity file whose terms the inputs of `year` take (elas_2_1730defaulta for 2017 and
    2030)."""
    return f"elas_2_17{str(ELAS_CALIBRATION[int(year)])[-2:]}defaulta"


def data_market_file(year: int) -> str:
    """The name of CAPRI's market data file whose calibration point a year's inputs take: data_market_17<YY>defaulta of
    the calibration the year takes (ELAS_CALIBRATION: data_market_1730defaulta for 2017, at its "BAS" column, and for
    2030; data_market_1740defaulta for 2040)."""
    return f"data_market_17{str(ELAS_CALIBRATION[int(year)])[-2:]}defaulta"


#: the column of CAPRI's market calibration data (Data_CAL of data_market_1730defaulta) holding a year's calibration
#: point: 2030's own "CAL"; the base year's "BAS", the point of CAPRI's ex-post mode (arm/load_cal.gms l. 170-245; the
#: file's 91,002 "BAS" records equal those of the "1717" copy)
DATA_COL = {2017: "BAS", 2030: "CAL", 2040: "CAL", 2050: "CAL"}

#: CAPRI's market solution of a year, its dataOut as exported (the year's label in it is the year): 2030 CAPRI's Green
#: Deal reference (markmarket_greendeal_1730et_base_1717.txt); the base year CAPRI's ex-post market solution, the
#: 2017 calibration run's dataOut (market_base_1717.txt), whose quantities equal Data_CAL "BAS" to the solver's
#: tolerance (e.g. DK PROC RAPE 557.0749214 against 557.0749218) and whose PPRI INPE is 1 (p_infl**0)
MARKET_DUMP = {2017: "market_base_1717", 2030: "markmarket_greendeal_1730et_base_1717",
               2040: "markmarket_greendeal_1740et_base_1717", 2050: "markmarket_greendeal_1750et_base_1717"}
