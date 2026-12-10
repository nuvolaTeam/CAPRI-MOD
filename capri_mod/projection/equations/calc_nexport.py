r"""CAPRI's N exported with the animals' products (fert/calc_nexport.gms, star 3.0): the N in the cow milk, which the
projection layer adds to a dairy cow's N export per head when its milk yield is projected
(ProjectionModule._project_livestock), and the file's statements over the regions (DATA_CRPR_EXPT), which CAPREG's
base-year task runs before its manure call (capri_mod/pipeline/capreg/base_year_manure.py; capreg.gms l. 2059).

The builders keep their own copy (tools/build/build_livestock_n_export_2030.calc_nexport_CRPR_EXPT: the builders
carry their maths, the project lead, 21 November 2026); both are checked against CAPRI's numbers.
"""
from __future__ import annotations


def CRPR_EXPT_COMI(COMI):
    r"""The cow milk's term of a ruminant's N export per head (CRPR_EXPT), 0.0054 kg N per kg of cow milk COMI (CAPRI's
    0.0054, from FAO 2018's protein content).

    CAPRI's GAMS (fert/calc_nexport.gms l. 44):

                                    + (DATA(RS,MRUMI,"COMI",%yr%) * 0.0054) $ PACT_TO_O(MRUMI,"COMI")

    In this project's notation: N_milk = 0.0054 x COMI. Departures from CAPRI: the projection adds the term of the
    yield's change (COMI the change of milk per head) to the base N export per head (the outputs other than milk scale
    linearly with the yield)."""
    return 0.0054 * COMI


#: the items fert/calc_nexport.gms reads
ITEMS = ("COMI", "COMF", "BEEF", "YCAF", "YCAM", "ICAF", "ICAM", "YBUL", "IBUL", "YHEI", "IHEI", "YCOW", "ICOW",
         "ILAM", "YLAM", "SGMT", "SGMI", "EGGS", "POUM", "IPIG", "YPIG", "PORK")


def DATA_CRPR_EXPT(DATA: dict, RS, MAACT: tuple, MNRUMI: frozenset, CALF: frozenset, BULF: frozenset,
                   DCOW: frozenset, PACT_TO_O: frozenset, PACT_TO_I: frozenset) -> None:
    r"""The N exported in products per unit of each animal activity with a level, kg N (t N per 1000 head; the
    poultry per 1000 animals), from the activity's outputs and its bought young animals.

    CAPRI's GAMS (fert/calc_nexport.gms l. 21-98 and 100-133; the comment lines dropped):

          DATA(RS,MRUMI,"CRPR_EXPT",%yr%) $ DATA(RS,MRUMI,"LEVL",%yr%)  =
                                      DATA(RS,MRUMI,"BEEF",%yr%) * (  (0.027/0.60)    $ CALF(MRUMI)
                                                                    + (0.0285/0.54)   $ BULF(MRUMI)
                                                                    + (0.0285/0.54)   $ SAMEAS(MRUMI,"HEIL")
                                                                    + (0.0285/0.57)   $ (SAMEAS(MRUMI,"HEIH") or SAMEAS(MRUMI,"SCOW"))
                                                                    + (0.022/0.54)    $ DCOW(MRUMI)) $ PACT_TO_O(MRUMI,"BEEF")
                                    + (DATA(RS,MRUMI,"COMI",%yr%) * 0.0054) $ PACT_TO_O(MRUMI,"COMI")
                                    + (DATA(RS,MRUMI,"COMF",%yr%) * 0.0054) $ PACT_TO_O(MRUMI,"COMF")
                                    + (DATA(RS,MRUMI,"YCAF",%yr%) + DATA(RS,MRUMI,"YCAM",%yr%))/1000 * 50 * 0.030
                                    - (DATA(RS,MRUMI,"ICAF",%yr%) + DATA(RS,MRUMI,"ICAM",%yr%))/1000 * 50 * 0.030
                                    + (DATA(RS,MRUMI,"YBUL",%yr%)/1000 * 335 * 0.0285) $ PACT_TO_O(MRUMI,"YBUL")
                                    - (DATA(RS,MRUMI,"IBUL",%yr%)/1000 * 335 * 0.0285) $ PACT_TO_I(MRUMI,"IBUL")
                                    + (DATA(RS,MRUMI,"YHEI",%yr%)/1000  * 300 * 0.0245) $ PACT_TO_O(MRUMI,"YHEI")
                                    - (DATA(RS,MRUMI,"IHEI",%yr%)/1000  * 300 * 0.0245) $ PACT_TO_I(MRUMI,"IHEI")
                                    + (DATA(RS,MRUMI,"YCOW",%yr%)/1000  * 575 * 0.0220) $ PACT_TO_O(MRUMI,"YCOW")
                                    - (DATA(RS,MRUMI,"ICOW",%yr%)/1000  * 575 * 0.0220) $ PACT_TO_I(MRUMI,"ICOW")
                                    - (DATA(RS,MRUMI,"ILAM",%yr%)/1000 * 6 * 0.0245) $ PACT_TO_I(MRUMI,"ILAM")
                                    + (DATA(RS,MRUMI,"YLAM",%yr%)/1000 * 6 * 0.0245) $ PACT_TO_O(MRUMI,"YLAM")
                                    + (DATA(RS,MRUMI,"SGMT",%yr%) * 0.0245/0.60) $ PACT_TO_O(MRUMI,"SGMT")
                                    + (DATA(RS,MRUMI,"SGMI",%yr%) * 0.0053     ) $ PACT_TO_O(MRUMI,"SGMI")
                                    + 3.5 * 0.11 $ SAMEAS(MRUMI,"SHGM");
          DATA(RS,MNRUMI,"CRPR_EXPT",%yr%) $ DATA(RS,MNRUMI,"LEVL",%yr%)  =
                                      (DATA(RS,MNRUMI,"EGGS",%yr%) * 0.019) $ PACT_TO_O(MNRUMI,"EGGS")
                                    + (DATA(RS,MNRUMI,"POUM",%yr%) / 0.8 * 0.033) $ PACT_TO_O(MNRUMI,"POUM")
                                    - (DATA(RS,MNRUMI,"IPIG",%yr%)/1000 * 20 * 0.0251) $ PACT_TO_I(MNRUMI,"IPIG")
                                    + (DATA(RS,MNRUMI,"YPIG",%yr%)/1000 * 20 * 0.0251) $ PACT_TO_O(MNRUMI,"YPIG")
                                    + (DATA(RS,MNRUMI,"PORK",%yr%) * 0.0251/0.78) $ PACT_TO_O(MNRUMI,"PORK");

    DATA {(region, column, row): value} at the year, changed in place. MRUMI is MAACT less MNRUMI (sets.gms l. 3100-3112:
    MNRUMI(MAACT) $ (NOT MRUMI(MAACT)) = YES).

    Departures from CAPRI: none."""
    for region in RS:
        for activity in MAACT:
            if not DATA.get((region, activity, "LEVL"), 0.0):
                continue
            def D(row):
                return float(DATA.get((region, activity, row), 0.0) or 0.0)

            def out(row):
                return (activity, row) in PACT_TO_O

            def inp(row):
                return (activity, row) in PACT_TO_I
            if activity not in MNRUMI:
                beef_n = ((0.027 / 0.60) * (activity in CALF) + (0.0285 / 0.54) * (activity in BULF)
                          + (0.0285 / 0.54) * (activity == "HEIL")
                          + (0.0285 / 0.57) * (activity in ("HEIH", "SCOW")) + (0.022 / 0.54) * (activity in DCOW))
                value = D("BEEF") * beef_n * out("BEEF")
                value += D("COMI") * 0.0054 * out("COMI") + D("COMF") * 0.0054 * out("COMF")
                value += (D("YCAF") + D("YCAM")) / 1000 * 50 * 0.030 - (D("ICAF") + D("ICAM")) / 1000 * 50 * 0.030
                value += D("YBUL") / 1000 * 335 * 0.0285 * out("YBUL") - D("IBUL") / 1000 * 335 * 0.0285 * inp("IBUL")
                value += D("YHEI") / 1000 * 300 * 0.0245 * out("YHEI") - D("IHEI") / 1000 * 300 * 0.0245 * inp("IHEI")
                value += D("YCOW") / 1000 * 575 * 0.0220 * out("YCOW") - D("ICOW") / 1000 * 575 * 0.0220 * inp("ICOW")
                value += -D("ILAM") / 1000 * 6 * 0.0245 * inp("ILAM") + D("YLAM") / 1000 * 6 * 0.0245 * out("YLAM")
                value += D("SGMT") * 0.0245 / 0.60 * out("SGMT") + D("SGMI") * 0.0053 * out("SGMI")
                value += 3.5 * 0.11 * (activity == "SHGM")
            else:
                value = D("EGGS") * 0.019 * out("EGGS") + D("POUM") / 0.8 * 0.033 * out("POUM")
                value += -D("IPIG") / 1000 * 20 * 0.0251 * inp("IPIG") + D("YPIG") / 1000 * 20 * 0.0251 * out("YPIG")
                value += D("PORK") * 0.0251 / 0.78 * out("PORK")
            DATA[(region, activity, "CRPR_EXPT")] = value
