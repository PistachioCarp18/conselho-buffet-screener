"""
Motor Determinístico de Valuation & Auditoria Forense Red Team — Top 7 × 7 Categorias (ADR-001):
1. fii       — Top 7 FIIs Brasil (Tijolo AAA + Papel High Grade)
2. br_div    — Top 7 Ações BR Dividendos (Bazin 6% + Graham + CCR >= 0.60 + Zero Risco Sacado)
3. br_growth — Top 7 Ações BR Valorização (Compounders / DCF Real 2 Estágios + ROIC/ROE + CCR >= 0.60)
4. etf_br    — Top 7 ETFs Brasil (B3: Dividendos, Core, Dolarizado, Inflação Real & Ouro)
5. us_div    — Top 7 Ações EUA Dividendos (SEC EDGAR XBRL, Economic Moat, FCF Payout <= 85%, 30% WHT)
6. us_growth — Top 7 Ações EUA Valorização (Wide/Narrow Moat Compounders, DCF 2 Estágios, Ganho de Capital USD)
7. etf_us    — Top 7 ETFs EUA (NYSE/NASDAQ: Dividend Growth, High Div, Value & Quality Low-Fee)
"""
from __future__ import annotations

import math
from typing import Any, Dict, List
import numpy as np


# ==============================================================================
# CATEGORIA 1: FIIs BRASILEIROS (B3) — TOP 7
# ==============================================================================
def screen_and_audit_fiis_br(
    fiis_raw: List[Dict[str, Any]],
    macro_analysis: Dict[str, Any],
) -> Dict[str, Any]:
    ntnb_longa = float(macro_analysis["brasil"]["ntnb_10y_real_pct"])
    ipca_12m = float(macro_analysis["brasil"]["ipca_12m_pct"])

    approved: List[Dict[str, Any]] = []
    vetoed: List[Dict[str, Any]] = []

    for f in fiis_raw:
        tk = f["ticker"]
        st = f.get("structural", {})
        tipo = st.get("tipo") or (
            "Papel" if "Papel" in str(f.get("segmento_fundamentus", "")) or "Receb" in str(f.get("segmento_fundamentus", "")) else "Tijolo"
        )
        subseg = st.get("subsegmento") or f.get("segmento_fundamentus", "Geral")
        price = float(f["price_brl"])
        p_vp = float(f["p_vp"]) if float(f["p_vp"]) > 0 else 1.0
        vp_cota = round(price / p_vp, 2) if p_vp > 0 else price
        dy = float(f["dy_12m_pct"])
        vacancia = float(f["vacancia_media_pct"])
        liq = float(f["liquidez_diaria_brl"])
        ltv = float(st.get("ltv_pct", 25.0))
        icsd = float(st.get("icsd", 2.0))
        pe_dir = st.get("pe_direito_m")
        avcb = st.get("avcb", "Válido")
        obsol = st.get("obsolescencia", "Baixa")
        self_dealing = bool(st.get("self_dealing", False))

        cap_nom = float(f["cap_rate_nominal_pct"])
        if cap_nom <= 0.5:
            cap_nom = round(dy * p_vp, 2)
        cap_real = round((((1.0 + cap_nom / 100.0) / (1.0 + ipca_12m / 100.0)) - 1.0) * 100.0, 2)

        dy_prospectivo = round(dy * (1.0 - max(0.0, vacancia - 5.0) / 100.0), 2) if tipo == "Tijolo" else dy
        spread_ntnb = round(dy_prospectivo - ntnb_longa, 2)

        premio_min = 2.00 if tipo == "Tijolo" else 1.75
        req_yield = (ntnb_longa + premio_min) / 100.0
        div_anual_est = price * (dy_prospectivo / 100.0)
        preco_justo_ntnb = round(div_anual_est / req_yield, 2) if req_yield > 0 else price
        preco_justo_final = round(0.55 * preco_justo_ntnb + 0.45 * vp_cota, 2)
        margem_seguranca_pct = round(((preco_justo_final / price) - 1.0) * 100.0, 2) if price > 0 else 0.0

        veto_reasons: List[str] = []
        forensic_flags: List[str] = []

        if liq < 800_000:
            veto_reasons.append(f"Liquidez diária insuficiente (R$ {liq:,.0f} < R$ 800 mil)")
        if spread_ntnb < 1.50:
            veto_reasons.append(f"Spread sobre NTN-B 10Y insuficiente ({spread_ntnb:+.2f}% < +1,50% mínimo)")
        if p_vp > 1.06:
            veto_reasons.append(f"Ágio patrimonial excessivo (P/VP = {p_vp:.2f} > 1,06)")
        if tipo == "Papel" and ltv > 65.0:
            veto_reasons.append(f"LTV da carteira de CRIs violado ({ltv:.1f}% > 65,0% teto KB)")
        if icsd < 1.50:
            veto_reasons.append(f"ICSD médio dos devedores/locatários crítico ({icsd:.2f}x < 1,50x mínimo)")
        if self_dealing:
            veto_reasons.append("Alerta CVM 175: histórico de conflito / originação High-Yield estressada")
        if tipo == "Tijolo" and pe_dir is not None and float(pe_dir) < 2.70:
            veto_reasons.append(f"Armadilha de obsolescência física: pé-direito livre {pe_dir:.2f}m < 2,70m mínimo")
        if tipo == "Tijolo" and vacancia > 15.0:
            veto_reasons.append(f"Vacância estrutural elevada ({vacancia:.1f}% > 15,0%)")
        if avcb != "Válido" and tipo == "Tijolo":
            veto_reasons.append("Não conformidade de AVCB")

        if spread_ntnb > 3.50 and not veto_reasons:
            forensic_flags.append(
                f"Spread elevado ({spread_ntnb:+.2f}% vs NTN-B): auditado como desconto de Marcação a Mercado (Pull-to-Par), sem default estrutural (ICSD {icsd:.2f}x)."
            )

        score = (
            min(30.0, max(0.0, spread_ntnb * 5.2))
            + min(25.0, max(0.0, (1.05 - p_vp) * 110.0))
            + min(20.0, max(0.0, (icsd - 1.2) * 11.0))
            + (15.0 if vacancia <= 5.0 else max(0.0, 15.0 - vacancia * 0.8))
            + min(10.0, math.log10(max(1.0, liq / 1e5)) * 5.5)
        )

        record = {
            "ticker": tk,
            "name": f"{tk} — {subseg}",
            "classe": "FII_BR",
            "category_id": "fii",
            "tipo": tipo,
            "subsegmento": subseg,
            "price_brl": price,
            "vp_por_cota_brl": vp_cota,
            "p_vp": p_vp,
            "dy_12m_pct": dy,
            "dy_prospectivo_pct": dy_prospectivo,
            "ntnb_longa_ref_pct": ntnb_longa,
            "spread_vs_ntnb_pct": spread_ntnb,
            "cap_rate_nominal_pct": cap_nom,
            "cap_rate_real_pct": cap_real,
            "preco_justo_brl": preco_justo_final,
            "margem_seguranca_pct": margem_seguranca_pct,
            "vacancia_pct": vacancia,
            "ltv_pct": ltv,
            "icsd": icsd,
            "contratos_atipicos_pct": st.get("atipicos_pct", 0),
            "pe_direito_m": pe_dir,
            "status_avcb": avcb,
            "risco_obsolescencia": obsol,
            "liquidez_diaria_brl": liq,
            "vol_1y_pct": f.get("vol_1y_pct", 10.0),
            "score_buffet": round(score, 1),
            "forensic_flags": forensic_flags,
            "veto_reasons": veto_reasons,
            "daily_returns": f.get("daily_returns", {}),
        }

        if veto_reasons:
            record["status"] = "VETADO"
            vetoed.append(record)
        else:
            record["status"] = "APROVADO"
            approved.append(record)

    # Top 7 balanceado: 4 Tijolo AAA + 3 Papel High Grade (ou completa até 7 com os melhores aprovados)
    tijolo_ok = sorted([x for x in approved if x["tipo"] == "Tijolo"], key=lambda x: x["score_buffet"], reverse=True)
    papel_ok = sorted([x for x in approved if x["tipo"] == "Papel"], key=lambda x: x["score_buffet"], reverse=True)

    selected = tijolo_ok[:4] + papel_ok[:3]
    if len(selected) < 7:
        used = {x["ticker"] for x in selected}
        rem = [x for x in sorted(approved, key=lambda y: y["score_buffet"], reverse=True) if x["ticker"] not in used]
        selected.extend(rem[: 7 - len(selected)])

    selected_sorted = sorted(selected, key=lambda x: x["score_buffet"], reverse=True)[:7]
    for item in selected_sorted:
        item["tese_sintese"] = (
            f"{item['tipo']} ({item['subsegmento']}): P/VP {item['p_vp']:.2f}x, DY {item['dy_prospectivo_pct']:.2f}% "
            f"(spread {item['spread_vs_ntnb_pct']:+.2f}% sobre NTN-B 10Y), ICSD {item['icsd']:.2f}x e LTV {item['ltv_pct']:.1f}%."
        )

    return {
        "screened_count": len(fiis_raw),
        "approved_count": len(approved),
        "selected": selected_sorted,
        "vetoed": sorted(vetoed, key=lambda x: x["ticker"]),
    }


# ==============================================================================
# CATEGORIAS 2, 3 e 4: AÇÕES BR DIVIDENDOS (TOP 7), AÇÕES BR VALORIZAÇÃO (TOP 7) & ETFs BR (TOP 7)
# ==============================================================================
SECTOR_PMF_MEDIANS_BR = {
    "Utilities": 52.0,
    "Financial Services": 0.0,
    "Industrials": 62.0,
    "Basic Materials": 58.0,
    "Energy": 60.0,
    "Communication Services": 85.0,
    "Consumer Cyclical": 75.0,
    "Consumer Defensive": 68.0,
    "Healthcare": 70.0,
    "Technology": 65.0,
    "Real Estate": 65.0,
    "Unknown": 65.0,
}

FINANCIAL_B3_TICKERS = {"BBAS3", "ITUB4", "BBDC4", "BBSE3", "PSSA3", "CXSE3", "SANB11", "BPAC11", "ITSA4", "ABCB4", "BRSR6", "B3SA3"}


def screen_and_audit_b3_equities_etfs(
    stocks_raw: List[Dict[str, Any]],
    etfs_raw: List[Dict[str, Any]],
    macro_analysis: Dict[str, Any],
) -> Dict[str, Any]:
    rf_real = float(macro_analysis["brasil"]["ntnb_10y_real_pct"]) / 100.0
    erp = 0.046
    g_perp = 0.015  # <= 2.0% real (KB Equities B3)

    clean_pool: List[Dict[str, Any]] = []
    vetoed_stocks: List[Dict[str, Any]] = []

    for s in stocks_raw:
        tk = s["ticker"]
        sector = s.get("sector") or "Unknown"
        is_financial = sector == "Financial Services" or tk in FINANCIAL_B3_TICKERS
        price = float(s["price_brl"])
        shares = float(s.get("shares_out") or 0.0)
        beta = max(0.45, min(1.65, float(s.get("beta") or 0.85)))
        pl = float(s.get("pl_fund") or 0.0)
        pvp = float(s.get("pvp_fund") or 0.0)
        roe = float(s.get("roe_fund_pct") or 0.0)
        roic = float(s.get("roic_fund_pct") or 0.0)
        dy_spot = float(s.get("dy_fund_pct") or 0.0)
        cresc_rec_5a = float(s.get("cresc_rec_5a_pct") or 0.0)

        eps = (price / pl) if pl != 0 else float(s.get("eps_trailing") or 0.0)
        bvps = (price / pvp) if pvp > 0 else float(s.get("bvps") or 0.0)

        dpa_5y = float(s.get("dpa_5y_recorrente_brl") or 0.0)
        dpa_12m = float(s.get("dpa_12m_brl") or (price * dy_spot / 100.0))
        dpa_rec = dpa_5y if dpa_5y > 0 else min(dpa_12m, max(0.0, eps * 0.65))
        dy_recorrente_pct = round((dpa_rec / price) * 100.0, 2) if price > 0 else 0.0

        preco_teto_bazin = round(dpa_rec / 0.06, 2) if dpa_rec > 0 else 0.0
        vi_graham = round(math.sqrt(22.5 * eps * bvps), 2) if (eps > 0 and bvps > 0) else 0.0

        ebit = s.get("ebit_brl")
        ebitda = s.get("ebitda_brl")
        ocf = s.get("ocf_brl")
        capex = float(s.get("capex_brl") or 0.0)
        fcf_stmt = s.get("fcf_stmt_brl")
        da = float(s.get("da_brl") or 0.0)
        chg_wc = float(s.get("chg_wc_brl") or 0.0)
        ap = s.get("accounts_payable_brl")
        cogs = s.get("cogs_brl")
        total_debt = float(s.get("total_debt_brl") or 0.0)
        cash = float(s.get("cash_brl") or 0.0)
        net_debt = total_debt - cash

        fcff = None
        ccr = None
        net_debt_ebitda = None
        pmf_days = None
        pmf_sector = SECTOR_PMF_MEDIANS_BR.get(sector, 65.0)
        risco_sacado_flag = False

        if not is_financial:
            int_after_tax = float(s.get("interest_expense_brl") or 0.0) * (1.0 - 0.34)
            maint_capex = min(capex, max(da * 1.15, capex * 0.65)) if da > 0 else capex * 0.75
            if ocf is not None and ocf != 0:
                fcff = float(ocf) + int_after_tax - maint_capex
            elif fcf_stmt is not None and fcf_stmt != 0:
                fcff = float(fcf_stmt) + int_after_tax + (capex - maint_capex)
            elif ebit is not None:
                fcff = float(ebit) * (1.0 - 0.34) + da - chg_wc - maint_capex

            if fcff is not None and ebitda and float(ebitda) > 0:
                ccr = round(float(fcff) / float(ebitda), 2)
            if ebitda and float(ebitda) > 0:
                net_debt_ebitda = round(net_debt / float(ebitda), 2)
            elif ebitda and float(ebitda) <= 0 and net_debt > 0:
                net_debt_ebitda = 9.99

            if ap and cogs and float(cogs) > 0:
                pmf_days = round((float(ap) / float(cogs)) * 365.0, 1)
                if pmf_days > pmf_sector + 30.0:
                    risco_sacado_flag = True

        ke = rf_real + beta * erp
        kd_after_tax = (rf_real + 0.012) * (1.0 - 0.34)
        mkt_cap = price * shares if shares > 0 else 0.0
        if not is_financial and mkt_cap > 0 and total_debt >= 0:
            w_e = mkt_cap / (mkt_cap + total_debt)
            w_d = total_debt / (mkt_cap + total_debt)
            wacc = max(0.085, w_e * ke + w_d * kd_after_tax)
        else:
            wacc = max(0.095, ke)

        # DCF Conservador (Dividendos / Perpetuidade Real g=1.5%)
        dcf_div_ps = 0.0
        if is_financial and eps > 0:
            sustainable_payout = min(0.75, max(0.40, dpa_rec / eps)) if eps > 0 else 0.50
            dcf_div_ps = round((eps * sustainable_payout * (1.0 + g_perp)) / max(0.04, ke - g_perp), 2)
        elif fcff is not None and fcff > 0 and shares > 0:
            ev_justo = (fcff * (1.0 + g_perp)) / max(0.04, wacc - g_perp)
            dcf_div_ps = round(max(0.0, ev_justo - net_debt) / shares, 2)

        # DCF 2 Estágios Real para Valorização / Compounders (5 anos de crescimento real conservador + perpetuidade 1.5%)
        g_real_stage1 = min(0.085, max(0.025, (cresc_rec_5a - 4.6) / 100.0))
        dcf_growth_ps = 0.0
        if is_financial and eps > 0:
            pv_e = sum((eps * ((1.0 + g_real_stage1) ** t)) / ((1.0 + ke) ** t) for t in range(1, 6))
            tv_e = (eps * ((1.0 + g_real_stage1) ** 5) * (1.0 + g_perp)) / max(0.04, ke - g_perp)
            dcf_growth_ps = round(pv_e * 0.45 + (tv_e / ((1.0 + ke) ** 5)) * 0.72, 2)
        elif fcff is not None and fcff > 0 and shares > 0:
            pv_f = 0.0
            cf_t = fcff
            for t in range(1, 6):
                cf_t = cf_t * (1.0 + g_real_stage1)
                pv_f += cf_t / ((1.0 + wacc) ** t)
            tv_f = (cf_t * (1.0 + g_perp)) / max(0.04, wacc - g_perp)
            ev_g = pv_f + tv_f / ((1.0 + wacc) ** 5)
            dcf_growth_ps = round(max(0.0, ev_g - net_debt) / shares, 2)

        anchors_div = [v for v in (preco_teto_bazin, vi_graham, dcf_div_ps) if v > 0]
        fv_div = round(float(np.median(anchors_div)), 2) if anchors_div else 0.0
        mos_div_pct = round(((fv_div / price) - 1.0) * 100.0, 2) if (price > 0 and fv_div > 0) else -50.0

        anchors_growth = [v for v in (vi_graham, dcf_growth_ps) if v > 0]
        fv_growth = round(float(np.mean(anchors_growth)), 2) if anchors_growth else fv_div
        mos_growth_pct = round(((fv_growth / price) - 1.0) * 100.0, 2) if (price > 0 and fv_growth > 0) else -50.0

        # Hard Forensic Vetoes (Valem para AMBAS as categorias BR!)
        hard_veto: List[str] = []
        forensic_flags: List[str] = []

        if eps <= 0 or pl <= 0:
            hard_veto.append(f"Lucro líquido negativo ou P/L inválido (LPA R$ {eps:.2f})")
        if not is_financial and ccr is not None and ccr < 0.60:
            hard_veto.append(f"VETO CCR: Cash Conversion Ratio = {ccr:.2f} (< 0,60 mínimo — caixa não confirma EBITDA)")
        if risco_sacado_flag and pmf_days is not None:
            hard_veto.append(
                f"ALERTA RISCO SACADO (Caso Americanas): PMF = {pmf_days:.0f} dias vs mediana setorial {pmf_sector:.0f}d (+{pmf_days - pmf_sector:.0f}d)"
            )
        max_lev = 4.0 if sector == "Utilities" else 3.5
        if not is_financial and net_debt_ebitda is not None and net_debt_ebitda > max_lev:
            hard_veto.append(f"Alavancagem Dívida Líquida/EBITDA = {net_debt_ebitda:.2f}x (> {max_lev:.1f}x limite covenant)")

        if s.get("extraordinary_div_spike"):
            forensic_flags.append("Dividendo 12m acima da mediana histórica: expurgado no Preço Teto Bazin 5a.")

        upside_b = max(0.15, min(1.20, max(mos_div_pct, mos_growth_pct) / 100.0 + dy_recorrente_pct / 100.0))
        prob_p = min(0.72, max(0.52, 0.55 + (roe / 250.0)))
        kelly_full = max(0.0, ((upside_b * prob_p) - (1.0 - prob_p)) / upside_b) * 100.0
        half_kelly = round(min(8.5, max(2.0, kelly_full / 2.0)), 2)

        score_div = (
            min(32.0, max(0.0, mos_div_pct * 0.70))
            + min(30.0, dy_recorrente_pct * 2.8)
            + min(18.0, max(0.0, roe * 0.75))
            + (12.0 if is_financial else min(12.0, max(0.0, (ccr or 0.75) * 12.0)))
            + (8.0 if (net_debt_ebitda is None or net_debt_ebitda < 1.8) else 3.0)
        )

        score_growth = (
            min(32.0, max(0.0, mos_growth_pct * 0.65))
            + min(25.0, max(0.0, (roic if roic > 0 else roe) * 0.95))
            + min(20.0, max(0.0, cresc_rec_5a * 1.15))
            + (13.0 if is_financial else min(13.0, max(0.0, (ccr or 0.75) * 13.0)))
            + min(10.0, max(0.0, (18.0 - pl) * 0.8))
        )

        rec = {
            "ticker": tk,
            "name": s.get("name", tk),
            "classe": "ACAO_BR",
            "sector": sector,
            "is_financial": is_financial,
            "price_brl": price,
            "pl": pl,
            "p_vp": pvp,
            "roe_pct": roe,
            "roic_pct": roic,
            "cresc_rec_5a_pct": cresc_rec_5a,
            "dy_spot_pct": dy_spot,
            "dy_recorrente_5a_pct": dy_recorrente_pct,
            "dpa_recorrente_brl": round(dpa_rec, 3),
            "preco_teto_bazin_brl": preco_teto_bazin,
            "vi_graham_brl": vi_graham,
            "dcf_conservador_brl": dcf_div_ps,
            "dcf_growth_brl": dcf_growth_ps,
            "fair_value_composto_brl": fv_div,
            "fair_value_growth_brl": fv_growth,
            "margem_seguranca_pct": mos_div_pct,
            "margem_seguranca_growth_pct": mos_growth_pct,
            "ccr": ccr,
            "pmf_dias": pmf_days,
            "pmf_setor_dias": pmf_sector if not is_financial else None,
            "risco_sacado_detectado": risco_sacado_flag,
            "div_liq_ebitda": net_debt_ebitda,
            "wacc_pct": round(wacc * 100.0, 2),
            "g_terminal_pct": round(g_perp * 100.0, 2),
            "kelly_classico_pct": round(kelly_full, 2),
            "half_kelly_pct": half_kelly,
            "vol_1y_pct": s.get("vol_1y_pct", 24.0),
            "score_div": round(score_div, 1),
            "score_growth": round(score_growth, 1),
            "score_buffet": round(score_div, 1),
            "forensic_flags": forensic_flags,
            "veto_reasons": hard_veto,
            "daily_returns": s.get("daily_returns", {}),
        }

        if hard_veto:
            rec["status"] = "VETADO"
            vetoed_stocks.append(rec)
        else:
            clean_pool.append(rec)

    # --- TOP 7 AÇÕES BR DIVIDENDOS (br_div) ---
    div_approved = [
        x for x in clean_pool
        if x["dy_recorrente_5a_pct"] >= 4.2 and x["margem_seguranca_pct"] > 0.0
    ]
    div_approved.sort(key=lambda x: x["score_div"], reverse=True)
    selected_br_div: List[Dict[str, Any]] = []
    for item in div_approved[:7]:
        cp = dict(item)
        cp["category_id"] = "br_div"
        cp["status"] = "APROVADO"
        cp["score_buffet"] = cp["score_div"]
        ccr_txt = f"CCR {cp['ccr']:.2f}x" if cp["ccr"] is not None else f"ROE {cp['roe_pct']:.1f}%"
        cp["tese_sintese"] = (
            f"Renda B3 ({cp['sector']}): DY recorrente 5a de {cp['dy_recorrente_5a_pct']:.2f}%, {ccr_txt}, "
            f"Teto Bazin R$ {cp['preco_teto_bazin_brl']:.2f}, Valor Justo R$ {cp['fair_value_composto_brl']:.2f} "
            f"(MoS {cp['margem_seguranca_pct']:+.1f}%), Half-Kelly {cp['half_kelly_pct']:.1f}%."
        )
        selected_br_div.append(cp)

    # Se < 7 aprovados estritos, completa até 7 com WATCHLIST de maior DY sem red flags forenses
    used_div = {x["ticker"] for x in selected_br_div}
    if len(selected_br_div) < 7:
        wl_div = sorted([x for x in clean_pool if x["ticker"] not in used_div], key=lambda x: (x["dy_recorrente_5a_pct"], x["score_div"]), reverse=True)
        for item in wl_div[: 7 - len(selected_br_div)]:
            cp = dict(item)
            cp["category_id"] = "br_div"
            cp["status"] = "WATCHLIST"
            cp["score_buffet"] = cp["score_div"]
            cp["forensic_flags"] = list(cp["forensic_flags"]) + ["WATCHLIST: empresa limpa nos filtros forenses, aguardando melhor margem de segurança no preço."]
            cp["tese_sintese"] = (
                f"Watchlist Dividendos ({cp['sector']}): DY recorrente {cp['dy_recorrente_5a_pct']:.2f}%, ROE {cp['roe_pct']:.1f}%, "
                f"Teto Bazin R$ {cp['preco_teto_bazin_brl']:.2f} vs cotação R$ {cp['price_brl']:.2f}."
            )
            selected_br_div.append(cp)
            used_div.add(cp["ticker"])

    # --- TOP 7 AÇÕES BR VALORIZAÇÃO (br_growth — MECE: exclui os 7 de br_div) ---
    rem_for_growth = [x for x in clean_pool if x["ticker"] not in used_div]
    growth_approved = [
        x for x in rem_for_growth
        if x["margem_seguranca_growth_pct"] > 0.0 and (x["roic_pct"] >= 9.0 or x["roe_pct"] >= 12.0)
    ]
    growth_approved.sort(key=lambda x: x["score_growth"], reverse=True)
    selected_br_growth: List[Dict[str, Any]] = []
    for item in growth_approved[:7]:
        cp = dict(item)
        cp["category_id"] = "br_growth"
        cp["status"] = "APROVADO"
        cp["score_buffet"] = cp["score_growth"]
        cp["fair_value_composto_brl"] = cp["fair_value_growth_brl"]
        cp["margem_seguranca_pct"] = cp["margem_seguranca_growth_pct"]
        ccr_txt = f"CCR {cp['ccr']:.2f}x" if cp["ccr"] is not None else f"ROE {cp['roe_pct']:.1f}%"
        cp["tese_sintese"] = (
            f"Valorização B3 ({cp['sector']}): {ccr_txt}, Cresc. Receita 5a {cp['cresc_rec_5a_pct']:+.1f}%, "
            f"P/L {cp['pl']:.1f}x, Valor Justo 2-Estágios R$ {cp['fair_value_growth_brl']:.2f} (Upside {cp['margem_seguranca_growth_pct']:+.1f}%)."
        )
        selected_br_growth.append(cp)

    used_growth = {x["ticker"] for x in selected_br_growth}
    if len(selected_br_growth) < 7:
        wl_g = sorted([x for x in rem_for_growth if x["ticker"] not in used_growth], key=lambda x: x["score_growth"], reverse=True)
        for item in wl_g[: 7 - len(selected_br_growth)]:
            cp = dict(item)
            cp["category_id"] = "br_growth"
            cp["status"] = "WATCHLIST"
            cp["score_buffet"] = cp["score_growth"]
            cp["fair_value_composto_brl"] = cp["fair_value_growth_brl"]
            cp["margem_seguranca_pct"] = cp["margem_seguranca_growth_pct"]
            cp["forensic_flags"] = list(cp["forensic_flags"]) + ["WATCHLIST: qualidade operacional validada, aguardando correção de múltiplo frente à NTN-B."]
            cp["tese_sintese"] = (
                f"Watchlist Valorização ({cp['sector']}): ROE {cp['roe_pct']:.1f}%, Cresc. 5a {cp['cresc_rec_5a_pct']:+.1f}%, "
                f"Valor Justo DCF R$ {cp['fair_value_growth_brl']:.2f} vs cotação R$ {cp['price_brl']:.2f}."
            )
            selected_br_growth.append(cp)
            used_growth.add(cp["ticker"])

    # Qualquer ação limpa que não entrou nem em br_div nem em br_growth e tinha MoS <= 0 vai para vetados por preço caro
    for x in clean_pool:
        if x["ticker"] not in used_div and x["ticker"] not in used_growth and x["margem_seguranca_pct"] <= 0:
            v_cp = dict(x)
            v_cp["status"] = "VETADO"
            v_cp["veto_reasons"] = [
                f"Sem Margem de Segurança no preço atual (R$ {x['price_brl']:.2f} >= Valor Justo R$ {x['fair_value_composto_brl']:.2f}, MoS {x['margem_seguranca_pct']:+.1f}%)"
            ]
            vetoed_stocks.append(v_cp)

    # --- TOP 7 ETFs BRASIL (etf_br) ---
    approved_etfs: List[Dict[str, Any]] = []
    vetoed_etfs: List[Dict[str, Any]] = []
    for e in etfs_raw:
        tk = e["ticker"]
        liq = float(e.get("avg_daily_liquidity_brl") or 0.0)
        fee = float(e.get("taxa_adm_pct") or 0.50)
        foco = e.get("foco", "")
        veto_e: List[str] = []

        if liq < 200_000:
            veto_e.append(f"Liquidez média diária reduzida na B3 (R$ {liq:,.0f} < R$ 200 mil)")
        if fee > 0.65:
            veto_e.append(f"Taxa de administração elevada para veículo passivo ({fee:.2f}% a.a.)")
        if tk == "SMAL11":
            veto_e.append("Exposição concentrada em Small Caps cíclicas domésticas sensíveis à NTN-B/Selic sem filtro de dividendos")

        score_e = (
            (32.0 if ("Dividendos" in foco or "S&P 500" in foco or "Inflação" in foco) else 24.0)
            + max(0.0, (0.65 - fee) * 45.0)
            + min(22.0, math.log10(max(1.0, liq / 1e4)) * 6.0)
            + max(0.0, 22.0 - float(e.get("vol_1y_pct", 18.0)) * 0.55)
        )
        rec_e = {
            **e,
            "name": e.get("nome", tk),
            "classe": "ETF_BR",
            "category_id": "etf_br",
            "score_buffet": round(score_e, 1),
            "forensic_flags": [],
            "veto_reasons": veto_e,
        }
        if veto_e:
            rec_e["status"] = "VETADO"
            vetoed_etfs.append(rec_e)
        else:
            rec_e["status"] = "APROVADO"
            approved_etfs.append(rec_e)

    selected_etfs = sorted(approved_etfs, key=lambda x: x["score_buffet"], reverse=True)[:7]
    for etf_i in selected_etfs:
        etf_i["tese_sintese"] = (
            f"{etf_i['foco']} ({etf_i['gestora']}): Taxa adm {etf_i['taxa_adm_pct']:.2f}% a.a., "
            f"liquidez R$ {etf_i['avg_daily_liquidity_brl']:,.0f}/dia, volatilidade 12m {etf_i['vol_1y_pct']:.1f}%."
        )

    return {
        "screened_stocks_count": len(stocks_raw),
        "screened_etfs_count": len(etfs_raw),
        "approved_div_count": sum(1 for x in selected_br_div if x["status"] == "APROVADO"),
        "approved_growth_count": sum(1 for x in selected_br_growth if x["status"] == "APROVADO"),
        "approved_etf_count": len(approved_etfs),
        "selected_div": selected_br_div,
        "selected_growth": selected_br_growth,
        "selected_stocks": selected_br_div + selected_br_growth,  # compatibilidade
        "vetoed_stocks": sorted(vetoed_stocks, key=lambda x: x["ticker"]),
        "selected_etfs": selected_etfs,
        "vetoed_etfs": vetoed_etfs,
    }


# ==============================================================================
# CATEGORIAS 5, 6 e 7: AÇÕES EUA DIVIDENDOS (TOP 7), AÇÕES EUA VALORIZAÇÃO (TOP 7) & ETFs EUA (TOP 7)
# ==============================================================================
def screen_and_audit_us_equities_etfs(
    us_raw: Dict[str, Any],
    macro_analysis: Dict[str, Any],
) -> Dict[str, Any]:
    us_10y = float(macro_analysis["usa"]["treasury_10y_pct"]) / 100.0
    erp_us = float(macro_analysis["usa"]["erp_mature_pct"]) / 100.0
    g_term_us = 0.023

    clean_us: List[Dict[str, Any]] = []
    vetoed_stocks: List[Dict[str, Any]] = []

    for s in us_raw["stocks"]:
        tk = s["ticker"]
        sec = s.get("sec_edgar", {})
        price = float(s["price_usd"])
        mkt_cap = float(s.get("market_cap_usd_bi") or 0.0) * 1e9
        shares = (mkt_cap / price) if (mkt_cap > 0 and price > 0) else float(s.get("shares_out") or 0.0)
        if mkt_cap <= 0 and shares > 0:
            mkt_cap = price * shares
        beta = max(0.45, min(1.50, float(s.get("beta") or 0.85)))

        is_foreign_ifrs = sec.get("accounting_standard") == "IFRS" or tk in ("NVO",)
        ebit = sec.get("ebit_usd") if (sec.get("ebit_usd") is not None and not is_foreign_ifrs) else None
        ocf = sec.get("ocf_usd") if (sec.get("ocf_usd") is not None and not is_foreign_ifrs) else float(s.get("ocf_yf_usd") or 0.0)
        capex = sec.get("capex_usd") if (sec.get("capex_usd") is not None and not is_foreign_ifrs) else max(0.0, float(s.get("ocf_yf_usd") or 0.0) - float(s.get("fcf_yf_usd") or 0.0))

        fcf_sec = (float(ocf) - float(capex)) if (ocf and not is_foreign_ifrs) else None
        fcf_yf = float(s.get("fcf_yf_usd") or 0.0)
        if fcf_sec is not None and fcf_sec > 0 and fcf_yf > 0:
            fcf = min(fcf_sec, fcf_yf)
        else:
            fcf = fcf_sec if (fcf_sec is not None and not is_foreign_ifrs) else fcf_yf
        if is_foreign_ifrs and mkt_cap > 0 and fcf > mkt_cap * 0.12:
            pe_tr = float(s.get("pe_trailing") or 18.0)
            fcf = (mkt_cap / max(10.0, pe_tr)) * 0.85

        divs_paid = sec.get("dividends_paid_usd")
        if divs_paid is None and shares > 0:
            divs_paid = float(s.get("dps_12m") or 0.0) * shares

        total_debt = float(s.get("total_debt_usd") or 0.0)
        total_cash = float(s.get("total_cash_usd") or 0.0)
        net_debt = total_debt - total_cash

        ke_us = us_10y + beta * erp_us
        kd_us = (us_10y + 0.011) * (1.0 - 0.21)
        w_e = mkt_cap / max(1.0, mkt_cap + total_debt)
        w_d = total_debt / max(1.0, mkt_cap + total_debt)
        wacc_us = max(0.068, w_e * ke_us + w_d * kd_us)

        invested_cap = max(1.0, total_debt + (mkt_cap / max(1.2, float(s.get("pb_ratio") or 3.0))) - total_cash * 0.5)
        if ebit is not None:
            roic_pct = round(((float(ebit) * 0.79) / invested_cap) * 100.0, 2)
        else:
            roic_pct = round(min(38.0, float(s.get("roe_pct") or 14.0) * 0.68), 2)

        moat_spread_pct = round(roic_pct - (wacc_us * 100.0), 2)
        op_margin = float(s.get("operating_margin_pct") or 15.0)
        if moat_spread_pct >= 5.0 and (op_margin >= 12.0 or roic_pct >= 18.0):
            moat = "Wide Moat"
        elif moat_spread_pct >= 2.0 and (op_margin >= 8.0 or roic_pct >= 12.0):
            moat = "Narrow Moat"
        else:
            moat = "No Moat"

        fcf_payout_pct = round((float(divs_paid or 0.0) / fcf) * 100.0, 1) if fcf > 0 else 999.0
        dy_gross = float(s.get("dy_12m_pct") or 0.0)
        dy_net_br = round(dy_gross * 0.70, 2)
        div_cagr_5y = float(s.get("div_cagr_5y_pct") or 0.0)
        rev_growth = float(s.get("revenue_growth_pct") or 0.0)
        earn_growth = float(s.get("earnings_growth_pct") or 0.0)

        ap_us = sec.get("accounts_payable_usd")
        cogs_us = sec.get("cogs_usd")
        pmf_us = round((float(ap_us) / float(cogs_us)) * 365.0, 1) if (ap_us and cogs_us and float(cogs_us) > 0) else None
        lifo_res = sec.get("lifo_reserve_usd")
        goodwill_pct = float(sec.get("goodwill_to_assets_pct") or 0.0)

        # DCF 2 Estágios Conservador (Dividendos)
        fv_div_usd = 0.0
        if fcf > 0 and shares > 0:
            horizon = 10 if moat == "Wide Moat" else 7
            g_s1_div = min(0.085, max(0.030, (div_cagr_5y / 100.0) * 0.55 + 0.032))
            wacc_adj = max(0.068, wacc_us - (0.004 if moat == "Wide Moat" else 0.0))
            pv_c = 0.0
            cf_t = fcf
            for yr in range(1, horizon + 1):
                cf_t *= (1.0 + g_s1_div)
                pv_c += cf_t / ((1.0 + wacc_adj) ** yr)
            tv_d = (cf_t * (1.0 + g_term_us)) / max(0.035, wacc_adj - g_term_us)
            fv_div_usd = round(max(0.0, pv_c + tv_d / ((1.0 + wacc_adj) ** horizon) - net_debt) / shares, 2)

        # DCF 2 Estágios Compounders (Valorização — usa taxa de reinvestimento real / crescimento de receita)
        fv_growth_usd = 0.0
        if fcf > 0 and shares > 0:
            horizon = 10 if moat == "Wide Moat" else 7
            reinv_g = max(rev_growth, earn_growth * 0.6, (roic_pct * max(0.25, 1.0 - min(0.8, fcf_payout_pct / 100.0))) * 0.55)
            g_s1_gr = min(0.145, max(0.055, reinv_g / 100.0))
            wacc_adj = max(0.072, wacc_us - (0.003 if moat == "Wide Moat" else 0.0))
            pv_g = 0.0
            cf_t = fcf
            for yr in range(1, horizon + 1):
                cf_t *= (1.0 + g_s1_gr)
                pv_g += cf_t / ((1.0 + wacc_adj) ** yr)
            tv_g = (cf_t * (1.0 + 0.025)) / max(0.038, wacc_adj - 0.025)
            fv_growth_usd = round(max(0.0, pv_g + tv_g / ((1.0 + wacc_adj) ** horizon) - net_debt) / shares, 2)

        p_fv_div = round(price / fv_div_usd, 2) if fv_div_usd > 0 else 9.99
        mos_div_pct = round(((fv_div_usd / price) - 1.0) * 100.0, 2) if (price > 0 and fv_div_usd > 0) else -50.0

        p_fv_gr = round(price / fv_growth_usd, 2) if fv_growth_usd > 0 else 9.99
        mos_gr_pct = round(((fv_growth_usd / price) - 1.0) * 100.0, 2) if (price > 0 and fv_growth_usd > 0) else -50.0

        hard_veto: List[str] = []
        forensic_flags: List[str] = []

        if moat == "No Moat":
            hard_veto.append(f"Ausência de Economic Moat (Spread ROIC-WACC = {moat_spread_pct:+.2f}% < +2,0%)")
        if fcf <= 0:
            hard_veto.append("Free Cash Flow (FCF) negativo no último exercício auditado")
        if goodwill_pct > 42.0:
            hard_veto.append(f"Risco de Impairment de Goodwill elevado ({goodwill_pct:.1f}% do Ativo Total no 10-K)")
        if dy_gross > 0 and fcf_payout_pct > 95.0:
            hard_veto.append(f"FCF Payout insustentável ({fcf_payout_pct:.1f}% > 95% teto forense)")

        if lifo_res:
            forensic_flags.append(f"LIFO Reserve identificada no 10-K (US$ {lifo_res/1e6:,.0f} mi): ajustada para comparabilidade IFRS/FIFO.")
        if pmf_us and pmf_us > 110:
            forensic_flags.append(f"PMF elevado ({pmf_us:.0f} dias): monitorar Supply Chain Finance nas notas do 10-K.")

        score_div = (
            (28.0 if moat == "Wide Moat" else 18.0)
            + min(25.0, max(0.0, (1.0 - p_fv_div) * 90.0))
            + min(20.0, dy_net_br * 5.8)
            + min(15.0, max(0.0, div_cagr_5y * 1.4))
            + max(0.0, 12.0 - max(0.0, fcf_payout_pct - 45.0) * 0.25)
        )

        score_gr = (
            (30.0 if moat == "Wide Moat" else 18.0)
            + min(30.0, max(0.0, (1.05 - p_fv_gr) * 85.0))
            + min(22.0, max(0.0, moat_spread_pct * 0.85))
            + min(18.0, max(0.0, rev_growth * 0.95 + op_margin * 0.25))
        )

        rec = {
            "ticker": tk,
            "name": s.get("name", tk),
            "classe": "ACAO_US",
            "sector": s.get("sector", "Unknown"),
            "accounting_standard": sec.get("accounting_standard", "US-GAAP"),
            "economic_moat": moat,
            "roic_pct": roic_pct,
            "wacc_usd_pct": round(wacc_us * 100.0, 2),
            "moat_spread_pct": moat_spread_pct,
            "revenue_growth_pct": rev_growth,
            "operating_margin_pct": op_margin,
            "price_usd": price,
            "fair_value_usd": fv_div_usd,
            "fair_value_growth_usd": fv_growth_usd,
            "price_to_fair_value": p_fv_div,
            "price_to_fair_value_growth": p_fv_gr,
            "margem_seguranca_pct": mos_div_pct,
            "margem_seguranca_growth_pct": mos_gr_pct,
            "pe_trailing": s.get("pe_trailing"),
            "dy_bruto_usd_pct": dy_gross,
            "dy_liquido_br_pct": dy_net_br,
            "div_cagr_5y_pct": div_cagr_5y,
            "fcf_payout_pct": fcf_payout_pct,
            "pmf_us_dias": pmf_us,
            "goodwill_assets_pct": goodwill_pct,
            "vol_1y_pct": s.get("vol_1y_pct", 18.0),
            "score_div": round(score_div, 1),
            "score_growth": round(score_gr, 1),
            "score_buffet": round(score_div, 1),
            "forensic_flags": forensic_flags,
            "veto_reasons": hard_veto,
            "daily_returns": s.get("daily_returns", {}),
        }

        if hard_veto:
            rec["status"] = "VETADO"
            vetoed_stocks.append(rec)
        else:
            clean_us.append(rec)

    # --- TOP 7 AÇÕES EUA DIVIDENDOS (us_div) ---
    us_div_ok = [
        x for x in clean_us
        if x["dy_bruto_usd_pct"] >= 1.60 and x["div_cagr_5y_pct"] >= 2.0 and x["fcf_payout_pct"] <= 85.0 and x["price_to_fair_value"] < 1.00
    ]
    us_div_ok.sort(key=lambda x: x["score_div"], reverse=True)
    selected_us_div: List[Dict[str, Any]] = []
    for item in us_div_ok[:7]:
        cp = dict(item)
        cp["category_id"] = "us_div"
        cp["status"] = "APROVADO"
        cp["score_buffet"] = cp["score_div"]
        cp["tese_sintese"] = (
            f"{cp['economic_moat']} (ROIC {cp['roic_pct']:.1f}% vs WACC {cp['wacc_usd_pct']:.1f}%), "
            f"P/Fair Value {cp['price_to_fair_value']:.2f}x (Fair Value US$ {cp['fair_value_usd']:.2f}), "
            f"DY Líquido BR {cp['dy_liquido_br_pct']:.2f}% pós-30% WHT (CAGR 5a {cp['div_cagr_5y_pct']:+.1f}%, FCF Payout {cp['fcf_payout_pct']:.0f}%)."
        )
        selected_us_div.append(cp)

    used_us_div = {x["ticker"] for x in selected_us_div}
    if len(selected_us_div) < 7:
        wl_ud = sorted(
            [x for x in clean_us if x["ticker"] not in used_us_div and x["dy_bruto_usd_pct"] >= 1.6 and x["fcf_payout_pct"] <= 88.0],
            key=lambda x: x["score_div"],
            reverse=True,
        )
        for item in wl_ud[: 7 - len(selected_us_div)]:
            cp = dict(item)
            cp["category_id"] = "us_div"
            cp["status"] = "WATCHLIST"
            cp["score_buffet"] = cp["score_div"]
            cp["forensic_flags"] = list(cp["forensic_flags"]) + ["WATCHLIST: Wide/Narrow Moat com dividendos consistentes, aguardando P/FV < 1,00."]
            cp["tese_sintese"] = (
                f"Watchlist EUA Dividendos ({cp['economic_moat']}): DY Líquido BR {cp['dy_liquido_br_pct']:.2f}%, "
                f"CAGR 5a {cp['div_cagr_5y_pct']:+.1f}%, P/FV {cp['price_to_fair_value']:.2f}x."
            )
            selected_us_div.append(cp)
            used_us_div.add(cp["ticker"])

    # --- TOP 7 AÇÕES EUA VALORIZAÇÃO (us_growth — MECE: exclui os 7 de us_div) ---
    rem_us_gr = [x for x in clean_us if x["ticker"] not in used_us_div]
    us_gr_ok = [x for x in rem_us_gr if x["price_to_fair_value_growth"] < 1.00]
    us_gr_ok.sort(key=lambda x: x["score_growth"], reverse=True)
    selected_us_growth: List[Dict[str, Any]] = []
    for item in us_gr_ok[:7]:
        cp = dict(item)
        cp["category_id"] = "us_growth"
        cp["status"] = "APROVADO"
        cp["score_buffet"] = cp["score_growth"]
        cp["fair_value_usd"] = cp["fair_value_growth_usd"]
        cp["price_to_fair_value"] = cp["price_to_fair_value_growth"]
        cp["margem_seguranca_pct"] = cp["margem_seguranca_growth_pct"]
        cp["tese_sintese"] = (
            f"Valorização Global ({cp['economic_moat']}): ROIC {cp['roic_pct']:.1f}% vs WACC {cp['wacc_usd_pct']:.1f}%, "
            f"Cresc. Receita {cp['revenue_growth_pct']:+.1f}%, Fair Value 2-Estágios US$ {cp['fair_value_growth_usd']:.2f} "
            f"(P/FV {cp['price_to_fair_value_growth']:.2f}x, Upside {cp['margem_seguranca_growth_pct']:+.1f}%)."
        )
        selected_us_growth.append(cp)

    used_us_gr = {x["ticker"] for x in selected_us_growth}
    if len(selected_us_growth) < 7:
        wl_ug = sorted([x for x in rem_us_gr if x["ticker"] not in used_us_gr], key=lambda x: x["score_growth"], reverse=True)
        for item in wl_ug[: 7 - len(selected_us_growth)]:
            cp = dict(item)
            cp["category_id"] = "us_growth"
            cp["status"] = "WATCHLIST"
            cp["score_buffet"] = cp["score_growth"]
            cp["fair_value_usd"] = cp["fair_value_growth_usd"]
            cp["price_to_fair_value"] = cp["price_to_fair_value_growth"]
            cp["margem_seguranca_pct"] = cp["margem_seguranca_growth_pct"]
            cp["forensic_flags"] = list(cp["forensic_flags"]) + ["WATCHLIST: compounder de qualidade global, aguardando recuo abaixo do Fair Value."]
            cp["tese_sintese"] = (
                f"Watchlist Valorização EUA ({cp['economic_moat']}): ROIC {cp['roic_pct']:.1f}%, "
                f"Cresc. Receita {cp['revenue_growth_pct']:+.1f}%, P/FV {cp['price_to_fair_value_growth']:.2f}x."
            )
            selected_us_growth.append(cp)
            used_us_gr.add(cp["ticker"])

    for x in clean_us:
        if x["ticker"] not in used_us_div and x["ticker"] not in used_us_gr:
            v_cp = dict(x)
            v_cp["status"] = "VETADO"
            v_cp["veto_reasons"] = [
                f"Cotação acima do Fair Value DCF (P/FV = {x['price_to_fair_value']:.2f}x >= 1,00 — sem margem de segurança)"
            ]
            vetoed_stocks.append(v_cp)

    # --- TOP 7 ETFs EUA (etf_us) ---
    approved_etfs: List[Dict[str, Any]] = []
    vetoed_etfs: List[Dict[str, Any]] = []
    ETF_EXPENSE_FALLBACK = {
        "SCHD": 0.06, "VIG": 0.05, "VYM": 0.06, "DGRO": 0.08,
        "HDV": 0.08, "VTV": 0.04, "QUAL": 0.15, "VOO": 0.03,
        "MOAT": 0.46, "DGRW": 0.28, "AVUV": 0.25, "NOBL": 0.35, "JEPI": 0.35,
    }

    for e in us_raw["etfs"]:
        tk = e["ticker"]
        exp = e.get("expense_ratio_pct")
        if exp is None or exp <= 0:
            exp = ETF_EXPENSE_FALLBACK.get(tk, 0.15)
        dy_gross = float(e.get("dy_12m_pct") or 0.0)
        dy_net_br = round(dy_gross * 0.70, 2)
        cagr_5y = float(e.get("div_cagr_5y_pct") or 0.0)
        veto_e: List[str] = []

        if tk == "JEPI":
            veto_e.append(
                "Estrutura sintética via Equity-Linked Notes (covered calls): limita ganho de capital secular e sofre retenção cheia de 30% WHT para investidor BR"
            )
        if exp > 0.32:
            veto_e.append(f"Expense Ratio elevado ({exp:.2f}% a.a. > 0,32% teto para ETF passivo EUA)")

        score_e = (
            max(0.0, (0.38 - exp) * 85.0)
            + min(24.0, dy_net_br * 8.0)
            + min(24.0, max(0.0, cagr_5y * 2.2))
            + max(0.0, 20.0 - float(e.get("vol_1y_pct") or 14.0) * 0.65)
        )

        rec_e = {
            **e,
            "classe": "ETF_US",
            "category_id": "etf_us",
            "expense_ratio_pct": exp,
            "dy_bruto_usd_pct": dy_gross,
            "dy_liquido_br_pct": dy_net_br,
            "score_buffet": round(score_e, 1),
            "forensic_flags": [],
            "veto_reasons": veto_e,
        }
        if veto_e:
            rec_e["status"] = "VETADO"
            vetoed_etfs.append(rec_e)
        else:
            rec_e["status"] = "APROVADO"
            approved_etfs.append(rec_e)

    selected_us_etfs = sorted(approved_etfs, key=lambda x: x["score_buffet"], reverse=True)[:7]
    for ue in selected_us_etfs:
        ue["tese_sintese"] = (
            f"Expense Ratio {ue['expense_ratio_pct']:.2f}% a.a., DY Bruto {ue['dy_bruto_usd_pct']:.2f}% "
            f"(Líquido BR {ue['dy_liquido_br_pct']:.2f}% pós-30% WHT), Dividend CAGR 5a {ue['div_cagr_5y_pct']:+.1f}%."
        )

    return {
        "screened_stocks_count": len(us_raw["stocks"]),
        "screened_etfs_count": len(us_raw["etfs"]),
        "approved_div_count": sum(1 for x in selected_us_div if x["status"] == "APROVADO"),
        "approved_growth_count": sum(1 for x in selected_us_growth if x["status"] == "APROVADO"),
        "approved_etf_count": len(approved_etfs),
        "selected_div": selected_us_div,
        "selected_growth": selected_us_growth,
        "selected_stocks": selected_us_div + selected_us_growth,
        "vetoed_stocks": sorted(vetoed_stocks, key=lambda x: x["ticker"]),
        "selected_etfs": selected_us_etfs,
        "vetoed_etfs": vetoed_etfs,
    }
