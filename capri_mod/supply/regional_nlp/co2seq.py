r"""The regional NLP's soil carbon of the mitigation options priced by a carbon price on GLUC: CAPRI's GWPCO2SEQ_
(supply/supply_model.gms l. 4029-4082; capri_mod/supply/equations/supply_model/lulucf.py GWPCO2SEQ_) in the objective
with the scenario's p_carbonTax(ru, "GLUC") (its lur_tax, CAPRI's %lurTax% of pol_input/agmip/agclim50_scenarios.gms
l. 608-613; the spec of capri_mod/supply/abatement.py _co2seq_spec), as CAPRI's emission tax takes it (l. 4712-4724:
the sum over ghgs includes GLUC, which GWPLUC_ makes the LULUCF gases plus CO2SEQ):

    cost += lur_tax x CO2SEQ        (kt CO2 x EUR per t = 1000 EUR, the objective's unit; the reference run's GLUC,
                                     refRun_GLUC, is a constant and left out)

The terms take the columns the option blocks keep: the winter cover's catcMiti_ level and uaaEqu (abatement.py), the
tillage shares and area, the legume share and OFAR's level, the landscape features' and buffer strips' shares
(landscape.py, buffer_strips.py) and the arable area (the crops other than grassland), rotational grazing's and
biochar's shares and areas. Terms (5)-(7), the buffer strips', grazing's and biochar's, take the last solve's shares as
CAPRI's v_miti.l (the initial shares before the first solve); with supply.co2seq_shares_in_solve (beyond CAPRI, the
project lead's decision of 28 November 2026) their own columns, so the price reaches those shares.

Departures from CAPRI (register DEP-8):
- only CO2SEQ of GLUC is in the regional model: the LULUCF gases of the land-use change (GWPCO2BIO_, GWPCO2SOI_, the
  histosols, burning; supply/equations/supply_model/lulucf.py) are the accounts' (environmental/lulucf.py, at the
  solution), as the land-use change estimation is not in the regional NLP; a GLUC price acts there through the options'
  soil carbon only.
The tax paid on GLUC is an item of the income report (capri_mod/income/emission_tax.py, CAPRI's emiTaxAgr on GLUC;
outside ProfitAgrNetTax, as CAPRI's).
"""
from __future__ import annotations


class NLPCo2seqBlock:
    """CapriRegionalNLP's CO2SEQ term (called by _abatement_block after every option block)."""

    def _co2seq_block(self, spec, y, obj):
        from capri_mod.supply.equations.supply_model.lulucf import GWPCO2SEQ_
        self.co2seq = None
        cs = spec.get("co2seq")
        if not cs:
            return obj
        pv = self._pv
        endog = bool(cs.get("endog"))
        last = cs.get("last") or {}
        A_ng = self._lin(y, [(int(j), 1.0) for j in cs.get("ng_cols") or []])
        args = {}
        ct = getattr(self, "_catc_co2", None)
        if cs.get("wc") is not None and ct is not None:
            args["winterCov"] = (pv(float(cs["wc"][0])), ct[0], ct[1], pv(float(cs["wc"][1])))
        tz = getattr(self, "_till_z", None)
        if cs.get("till") and tz is not None:
            zs, L, T_ = tz
            args["till"] = ([(zs[k], pv(float(t["m0"])), pv(float(cs["till"].get(t["name"], 0.0))))
                             for k, t in enumerate(T_)], L)
        lg = getattr(self, "_legsh", None)
        if cs.get("legsh") is not None and lg is not None:
            args["legSh"] = (pv(float(cs["legsh"])), y[int(lg["col"])], lg["v"])
        lp = getattr(self, "_lscp", None) or {}
        bd = lp.get("biod")
        if bd:
            args["biod"] = ([(bd["z"][k], pv(float(t["m0"])), pv(float(t["co2seq"])))
                             for k, t in enumerate(bd["techs"])], A_ng)
        bf = lp.get("buff")
        if bf:
            lb = last.get("buff") or {}
            sh = [bf["z"][k] if endog else pv(float(lb.get((t["tech"], t["targ"]), t["m0"])))
                  for k, t in enumerate(bf["techs"])]
            args["buff"] = ([(sh[k], pv(float(t["m0"])), pv(float(t["co2seq"]))) for k, t in enumerate(bf["techs"])],
                            A_ng)
        gb = getattr(self, "_gb_z", None) or {}
        for key, arg in (("graz", "rotGraz"), ("biochar", "bioChar")):
            if key in gb:
                z, area, sp = gb[key]
                s = z if endog else pv(float(last.get(key) if last.get(key) is not None else sp["m0"]))
                args[arg] = (s, pv(float(sp["m0"])), pv(float(sp["co2seq"])), area)
        if not args:
            return obj
        self.co2seq = GWPCO2SEQ_(**args)
        return obj + pv(float(cs["tax"])) * self.co2seq
