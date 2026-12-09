r"""The income's items of CAPRI's pesticide module (setting supply.pest_disagg "agg5"), income I1 and I2: with the module
CAPRI's crops take the five pesticide aggregates PESTOF, PESTOG, PESTOH, PESTOI, PESTOO as inputs and PLAP is not one
("PLAP is not element of set I if pest_disagg==on", pol_input/greendeal/organic_io.gms l. 69-71; sets.gms l. 5365-5368
removes PLAP from PACT_TO_I), and the crop's output carries the yield factor v_yldPestFac (supply_model.gms SUPBAL_
l. 4586-4594); its income report values the solution's inputs and outputs so (reports/sol_simy.gms l. 377-390, 685-687,
2549; reports/calc_inc_indic.gms l. 30-49).

The model's margins carry PLAP (register DEP-62: a constant the calibration absorbs) and the crop's output without
the yield factor; the regional NLP adds the module's two terms (supply/regional_nlp/pesticides.py: per crop and
technology x_T (-R_T (y_T - 1) + sum_i p_i a_Ti)). For the income in CAPRI's form, per crop c with module terms, per ha
of its level X_c (EUR, the model's money), at the solve's applications a_Ti (kg per ha), unit values p_i (EUR per kg)
and yield factors y_T (SupplyResult / RegionalResults last_pest):

    dR_c        = sum_T x_T R_T (y_T - 1) / X_c                         the output's change (SUPBAL_'s factor) on the net
                                                                        put, as the margin (R_T CAPRI's NoDamageYld); at
                                                                        the output's whole value, CAPRI's TOOU, dR_c / (1 -
                                                                        p_onFarmShare) (dR_out; KNOWN_ISSUES K265)
    PESTO_c,i   = sum_T x_T a_Ti / X_c  kg per ha at p_i                 the aggregates' use and cost (inputs)
    PLAP out    the PLAP the margin carries: its year coefficient in TOIN_Y (crop_inputs_2030.csv PLAP x TF_I), the
                run's changes booked on PLAP (ev.nr_items) and the technology mix's T1 - T2 on PLAP (ev.mix_parts)

so that I1's MGVA and I2's items hold CAPRI's inputs (PESTO, no PLAP) and output; the producer surplus (I3) is the
objective's, which holds the module's terms already. A crop that carries PLAP without pesticide data (no module terms)
has its PLAP taken out with no aggregate in its place, as CAPRI's: under the module PLAP is no input of any activity
(sets.gms l. 5365-5368, PACT_TO_I(PACT, pesModDis) = PACT_TO_I(PACT, "PLAP"); PACT_TO_I(PACT, "PLAP") = no) and the
aggregates' inputs are the data's (DATA(RU, MCACT, pestoAgg, "Y"), none for such a crop).
"""
from __future__ import annotations


def pesticide_terms(m) -> dict:
    """{crop: {"dR": EUR per ha, "dR_out": EUR per ha, "pesto": {aggregate: (kg per ha, EUR per kg)}, "pesto_cost": EUR per ha, "plap_y":
    EUR per ha, "plap_nr": EUR per ha, "plap_mix": EUR per ha moved}} of a regional model's last solve; {} without the
    module's terms (supply.pest_disagg "none", no solve)."""
    from capri_mod.data.inputs import money_deflator
    lp = getattr(getattr(m, "res", None), "last_pest", None) or {}
    if not lp:
        return {}
    data = getattr(m, "data", None)
    ci = getattr(data, "crop_inputs_y", None)
    sim = getattr(data, "sim_year", None)
    defl = money_deflator(int(sim)) if sim else 1.0
    tf = float(m._greendeal_tech_progress()) if hasattr(m, "_greendeal_tech_progress") else 1.0
    nri = dict(getattr(getattr(m, "ev", None), "nr_items", None) or {})
    mp = dict(getattr(getattr(m, "ev", None), "mix_parts", None) or {})
    by = {}
    for (c, _T), t in lp.items():
        by.setdefault(c, []).append(t)
    def plap(c):
        """The PLAP the crop's margin carries: its year coefficient, the run's changes, the mix's T1 - T2."""
        y_ = (float(ci.at[c, "PLAP"]) * tf / defl
              if ci is not None and c in ci.index and "PLAP" in ci.columns and ci.at[c, "PLAP"] == ci.at[c, "PLAP"]
              else 0.0)
        nr_ = sum(float(v) for side, it, v, _kg, _uv in nri.get(c, ()) if side == "I" and it == "PLAP")
        mix_ = float(((mp.get(c) or {}).get("I") or {}).get("PLAP", 0.0) or 0.0)
        return {"plap_y": y_, "plap_nr": nr_, "plap_mix": mix_}

    out = {}
    for c, ts in by.items():
        X = sum(float(t["x"]) for t in ts)
        if not X > 0:
            continue
        dR = sum(float(t["x"]) * float(t["R"]) * (float(t["y"]) - 1.0) for t in ts) / X
        pesto = {}
        for t in ts:
            for i, a in t["appl"].items():
                q, p = pesto.get(i, (0.0, float(t["price"].get(i, 0.0))))
                pesto[i] = (q + float(t["x"]) * float(a) / X, p)
        # R_T is CAPRI's NoDamageYld, on the net put (x (1 - p_onFarmShare), cal_pesti.gms l. 168-175): dR is the
        # margin's change, dR_out the output's whole value, CAPRI's TOOU (KNOWN_ISSUES K265)
        sh = float(m._netput_share(c)) if hasattr(m, "_netput_share") else 1.0
        out[c] = {"dR": dR, "dR_out": dR / sh if sh > 0 else dR, "pesto": pesto,
                  "pesto_cost": sum(q * p for q, p in pesto.values()), **plap(c)}
    # the crops with PLAP and no module terms: PLAP out, nothing in its place
    rest = set(ci.index[ci["PLAP"].fillna(0.0) != 0.0]) if ci is not None and "PLAP" in ci.columns else set()
    rest |= {c for c, its in nri.items() if any(side == "I" and it == "PLAP" for side, it, *_ in its)}
    rest |= {c for c, d_ in mp.items() if ((d_ or {}).get("I") or {}).get("PLAP")}
    for c in sorted(rest - set(out) - {c for c, _T in lp}):
        out[c] = {"dR": 0.0, "dR_out": 0.0, "pesto": {}, "pesto_cost": 0.0, **plap(c)}
    return out
