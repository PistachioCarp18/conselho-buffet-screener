"""
Exportador do Contrato `window.SWEEP_DATA` (Top 7 × 7 Categorias) para o Site Estático (`site/data/sweep.js`).
100% determinístico a partir do dossiê consolidado Python (ADR-001).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List


def _fmt_br(val: float, dec: int = 2) -> str:
    return f"{val:.{dec}f}".replace(".", ",")


def _fmt_pct(val: float, dec: int = 2, sign: bool = False) -> str:
    prefix = "+" if (sign and val > 0) else ""
    return f"{prefix}{val:.{dec}f}%".replace(".", ",")


def build_site_sweep_payload(dossier: Dict[str, Any]) -> Dict[str, Any]:
    macro = dossier["macro_ettj"]
    br = macro["brasil"]
    us = macro["usa"]
    top = macro["diretriz_top_down"]
    cio = dossier["cio_verdict"]
    risk = cio["metricas_risco_portifolio"]
    scqa = cio["scqa_minto"]

    fiis = dossier["fiis_br"]
    b3 = dossier["equities_etfs_br"]
    us_d = dossier["equities_etfs_us"]

    sv_nom = br["svensson_nominal"]["taxas_spot_pct"]
    sv_real = br["svensson_real_ntnb"]["taxas_spot_pct"]
    sv_labels = list(sv_nom.keys())

    us_curve_raw = dossier.get("raw_us_curve", {})
    us_labels = list(us_curve_raw.keys())
    us_vals = [float(us_curve_raw[k]) for k in us_labels]

    # Constrói exatamente as 7 categorias Top 7 nesta ordem:
    # fii, br_div, br_growth, etf_br, us_div, us_growth, etf_us
    categories: List[Dict[str, Any]] = [
        {
            "id": "fii",
            "label": "FIIs Brasil",
            "short": "FIIs",
            "currency": "BRL",
            "description": "Top 7 Fundos Imobiliários (Tijolo AAA + Papel High Grade) com spread mínimo >= +1,50% sobre a NTN-B 10Y, P/VP descontado, LTV <= 65%, ICSD >= 1,5x e filtro físico de obsolescência.",
            "criteria": [
                f"DY Implícito >= NTN-B 10Y ({_fmt_pct(br['ntnb_10y_real_pct'])}) + 1,50% = {_fmt_pct(top['fii_min_dy_target_pct'])}",
                "P/VP <= 1,06 (deságio frente ao custo de reposição / VP)",
                "LTV <= 65% em CRIs e ICSD >= 1,50x",
                "Pé-direito livre >= 2,70m, AVCB válido e vacância <= 15%",
            ],
            "approved_count": fiis["approved_count"],
            "screened_count": fiis["screened_count"],
            "top7": [
                {
                    "rank": idx + 1,
                    "ticker": f["ticker"],
                    "name": f["subsegmento"],
                    "status": f["status"],
                    "score": f["score_buffet"],
                    "price": f["price_brl"],
                    "fair_value": f["preco_justo_brl"],
                    "mos_pct": f["margem_seguranca_pct"],
                    "metrics": [
                        {"label": "Tipo", "value": f["tipo"]},
                        {"label": "P/VP", "value": _fmt_br(f["p_vp"])},
                        {"label": "DY Prosp.", "value": _fmt_pct(f["dy_prospectivo_pct"])},
                        {"label": "Spread NTN-B", "value": _fmt_pct(f["spread_vs_ntnb_pct"], sign=True)},
                        {"label": "Cap Real", "value": _fmt_pct(f["cap_rate_real_pct"])},
                        {"label": "LTV / ICSD", "value": f"{_fmt_br(f['ltv_pct'], 0)}% / {_fmt_br(f['icsd'])}x"},
                    ],
                    "thesis": f["tese_sintese"],
                    "flags": f.get("forensic_flags", []),
                }
                for idx, f in enumerate(fiis["selected"][:7])
            ],
        },
        {
            "id": "br_div",
            "label": "Ações BR Dividendos",
            "short": "BR Div",
            "currency": "BRL",
            "description": "Top 7 pagadoras de dividendos recorrentes da B3 abaixo do Preço Teto Bazin/Graham/DCF Real (g <= 2%), aprovadas em conversão real de caixa (CCR >= 0,60) e livres de Risco Sacado (PMF).",
            "criteria": [
                "Cash Conversion Ratio (CCR = FCFF/EBITDA) >= 0,60 (ou Fin/ROE)",
                "Zero anomalia de Risco Sacado (PMF <= mediana setorial + 30d)",
                "Preço < Valor Justo Composto (Bazin 6% / Graham / DCF Real g=1,5%)",
                "Dimensionamento conservador via Half-Kelly (f*/2)",
            ],
            "approved_count": b3["approved_div_count"],
            "screened_count": b3["screened_stocks_count"],
            "top7": [
                {
                    "rank": idx + 1,
                    "ticker": s["ticker"],
                    "name": f"{s['name']} ({s['sector']})",
                    "status": s["status"],
                    "score": s["score_buffet"],
                    "price": s["price_brl"],
                    "fair_value": s["fair_value_composto_brl"],
                    "mos_pct": s["margem_seguranca_pct"],
                    "metrics": [
                        {"label": "DY Rec. 5a", "value": _fmt_pct(s["dy_recorrente_5a_pct"])},
                        {"label": "Teto Bazin", "value": f"R$ {_fmt_br(s['preco_teto_bazin_brl'])}"},
                        {"label": "Graham", "value": f"R$ {_fmt_br(s['vi_graham_brl'])}"},
                        {"label": "P/L", "value": f"{_fmt_br(s['pl'])}x"},
                        {"label": "ROE", "value": _fmt_pct(s["roe_pct"], 1)},
                        {"label": "CCR / PMF", "value": f"{_fmt_br(s['ccr'])}x / {s['pmf_dias']:.0f}d" if s["ccr"] is not None and s["pmf_dias"] is not None else "Fin/ROE"},
                    ],
                    "thesis": s["tese_sintese"],
                    "flags": s.get("forensic_flags", []),
                }
                for idx, s in enumerate(b3["selected_div"][:7])
            ],
        },
        {
            "id": "br_growth",
            "label": "Ações BR Valorização",
            "short": "BR Valor",
            "currency": "BRL",
            "description": "Top 7 compounders e ações de valorização descontadas da B3 (MECE — sem sobreposição com BR Dividendos), selecionadas por ROIC/ROE, crescimento real de receita e upside DCF 2 estágios.",
            "criteria": [
                "Exclusão mútua (MECE) frente às 7 ações de BR Dividendos",
                "ROIC >= 9% ou ROE >= 12% com crescimento operacional consistente",
                "Conversão real de caixa (CCR >= 0,60) e zero Risco Sacado",
                "DCF Real 2 Estágios ancorado na NTN-B 10Y (perpetuidade g = 1,5%)",
            ],
            "approved_count": b3["approved_growth_count"],
            "screened_count": b3["screened_stocks_count"],
            "top7": [
                {
                    "rank": idx + 1,
                    "ticker": s["ticker"],
                    "name": f"{s['name']} ({s['sector']})",
                    "status": s["status"],
                    "score": s["score_buffet"],
                    "price": s["price_brl"],
                    "fair_value": s["fair_value_growth_brl"],
                    "mos_pct": s["margem_seguranca_growth_pct"],
                    "metrics": [
                        {"label": "Cresc. 5a", "value": _fmt_pct(s["cresc_rec_5a_pct"], 1, sign=True)},
                        {"label": "ROIC / ROE", "value": f"{_fmt_br(s['roic_pct'],1)}% / {_fmt_br(s['roe_pct'],1)}%"},
                        {"label": "P/L", "value": f"{_fmt_br(s['pl'])}x"},
                        {"label": "P/VP", "value": f"{_fmt_br(s['p_vp'])}x"},
                        {"label": "DCF 2-Est.", "value": f"R$ {_fmt_br(s['dcf_growth_brl'])}"},
                        {"label": "CCR", "value": f"{_fmt_br(s['ccr'])}x" if s["ccr"] is not None else "Fin/ROE"},
                    ],
                    "thesis": s["tese_sintese"],
                    "flags": s.get("forensic_flags", []),
                }
                for idx, s in enumerate(b3["selected_growth"][:7])
            ],
        },
        {
            "id": "etf_br",
            "label": "ETFs Brasil (B3)",
            "short": "ETFs BR",
            "currency": "BRL",
            "description": "Top 7 ETFs listados na B3 combinando dividendos (IDIV/Smart Beta), exposição dolarizada, proteção inflacionária real (IMA-B) e reserva de valor (Ouro), filtrados por liquidez e taxa baixa.",
            "criteria": [
                "Liquidez média diária na B3 >= R$ 200 mil",
                "Taxa de administração passiva competitiva (<= 0,65% a.a.)",
                "Veto a veículos cíclicos domésticos alavancados em juros (SMAL11)",
            ],
            "approved_count": b3["approved_etf_count"],
            "screened_count": b3["screened_etfs_count"],
            "top7": [
                {
                    "rank": idx + 1,
                    "ticker": e["ticker"],
                    "name": e["foco"],
                    "status": e["status"],
                    "score": e["score_buffet"],
                    "price": e["price_brl"],
                    "fair_value": None,
                    "mos_pct": None,
                    "metrics": [
                        {"label": "Gestora", "value": e["gestora"]},
                        {"label": "Taxa Adm.", "value": _fmt_pct(e["taxa_adm_pct"])},
                        {"label": "Liquidez/Dia", "value": f"R$ {e['avg_daily_liquidity_brl']/1e6:.1f}M" if e["avg_daily_liquidity_brl"] >= 1e6 else f"R$ {e['avg_daily_liquidity_brl']/1e3:.0f}k"},
                        {"label": "Retorno 12m", "value": _fmt_pct(e["ret_1y_pct"], 1, sign=True)},
                        {"label": "Vol 12m", "value": _fmt_pct(e["vol_1y_pct"], 1)},
                    ],
                    "thesis": e["tese_sintese"],
                    "flags": e.get("forensic_flags", []),
                }
                for idx, e in enumerate(b3["selected_etfs"][:7])
            ],
        },
        {
            "id": "us_div",
            "label": "Ações EUA Dividendos",
            "short": "EUA Div",
            "currency": "USD",
            "description": "Top 7 pagadoras de dividendos crescentes (NYSE/NASDAQ) com Economic Moat auditado via SEC EDGAR 10-K XBRL, FCF Payout <= 85%, desconto frente ao Fair Value e yield já líquido de 30% WHT.",
            "criteria": [
                "Wide ou Narrow Economic Moat (Spread ROIC - WACC >= +2,0%)",
                "Price / Fair Value < 1,00 (DCF 2 estágios estilo Morningstar)",
                "FCF Payout <= 85% e Dividend CAGR 5a >= +2,0%",
                "Dividend Yield ajustado para residente BR (-30% Withholding Tax)",
            ],
            "approved_count": us_d["approved_div_count"],
            "screened_count": us_d["screened_stocks_count"],
            "top7": [
                {
                    "rank": idx + 1,
                    "ticker": u["ticker"],
                    "name": f"{u['name']} ({u['sector']})",
                    "status": u["status"],
                    "score": u["score_buffet"],
                    "price": u["price_usd"],
                    "fair_value": u["fair_value_usd"],
                    "mos_pct": u["margem_seguranca_pct"],
                    "metrics": [
                        {"label": "Moat", "value": u["economic_moat"]},
                        {"label": "P/Fair Value", "value": f"{_fmt_br(u['price_to_fair_value'])}x"},
                        {"label": "DY Líq BR", "value": _fmt_pct(u["dy_liquido_br_pct"])},
                        {"label": "Div CAGR 5a", "value": _fmt_pct(u["div_cagr_5y_pct"], 1, sign=True)},
                        {"label": "FCF Payout", "value": _fmt_pct(u["fcf_payout_pct"], 1)},
                        {"label": "ROIC / WACC", "value": f"{_fmt_br(u['roic_pct'],1)}% / {_fmt_br(u['wacc_usd_pct'],1)}%"},
                    ],
                    "thesis": u["tese_sintese"],
                    "flags": u.get("forensic_flags", []),
                }
                for idx, u in enumerate(us_d["selected_div"][:7])
            ],
        },
        {
            "id": "us_growth",
            "label": "Ações EUA Valorização",
            "short": "EUA Valor",
            "currency": "USD",
            "description": "Top 7 compounders globais de valorização em dólar (MECE — sem sobreposição com EUA Dividendos), focadas em ROIC elevado, reinvestimento eficiente de capital sem fricção de 30% WHT e upside DCF.",
            "criteria": [
                "Exclusão mútua (MECE) frente às 7 ações de EUA Dividendos",
                "Wide/Narrow Moat com alto spread ROIC - WACC e FCF positivo (10-K SEC)",
                "DCF 2 Estágios de Reinvestimento (g terminal <= 2,5%)",
                "Goodwill <= 42% dos Ativos Totais (blindagem contra impairment)",
            ],
            "approved_count": us_d["approved_growth_count"],
            "screened_count": us_d["screened_stocks_count"],
            "top7": [
                {
                    "rank": idx + 1,
                    "ticker": u["ticker"],
                    "name": f"{u['name']} ({u['sector']})",
                    "status": u["status"],
                    "score": u["score_buffet"],
                    "price": u["price_usd"],
                    "fair_value": u["fair_value_growth_usd"],
                    "mos_pct": u["margem_seguranca_growth_pct"],
                    "metrics": [
                        {"label": "Moat", "value": u["economic_moat"]},
                        {"label": "P/Fair Value", "value": f"{_fmt_br(u['price_to_fair_value_growth'])}x"},
                        {"label": "ROIC / WACC", "value": f"{_fmt_br(u['roic_pct'],1)}% / {_fmt_br(u['wacc_usd_pct'],1)}%"},
                        {"label": "Cresc. Rec.", "value": _fmt_pct(u["revenue_growth_pct"], 1, sign=True)},
                        {"label": "Mrg. Oper.", "value": _fmt_pct(u["operating_margin_pct"], 1)},
                        {"label": "DY Líq BR", "value": _fmt_pct(u["dy_liquido_br_pct"])},
                    ],
                    "thesis": u["tese_sintese"],
                    "flags": u.get("forensic_flags", []),
                }
                for idx, u in enumerate(us_d["selected_growth"][:7])
            ],
        },
        {
            "id": "etf_us",
            "label": "ETFs EUA (NYSE/NASDAQ)",
            "short": "ETFs EUA",
            "currency": "USD",
            "description": "Top 7 ETFs americanos de baixíssimo custo estrutural (Dividend Growth, High Dividend, Value e Quality), líquidos de 30% WHT e livres de estruturas sintéticas de opções (JEPI vetado).",
            "criteria": [
                "Expense Ratio <= 0,32% a.a. (custo mínimo institucional)",
                "Veto a ETFs sintéticos de covered calls / ELNs (30% WHT cheio)",
                "Consistência de CAGR de dividendos 5a e baixa volatilidade",
            ],
            "approved_count": us_d["approved_etf_count"],
            "screened_count": us_d["screened_etfs_count"],
            "top7": [
                {
                    "rank": idx + 1,
                    "ticker": ue["ticker"],
                    "name": ue["name"],
                    "status": ue["status"],
                    "score": ue["score_buffet"],
                    "price": ue["price_usd"],
                    "fair_value": None,
                    "mos_pct": None,
                    "metrics": [
                        {"label": "Expense Ratio", "value": _fmt_pct(ue["expense_ratio_pct"])},
                        {"label": "DY Bruto US", "value": _fmt_pct(ue["dy_bruto_usd_pct"])},
                        {"label": "DY Líq BR", "value": _fmt_pct(ue["dy_liquido_br_pct"])},
                        {"label": "Div CAGR 5a", "value": _fmt_pct(ue["div_cagr_5y_pct"], 1, sign=True)},
                        {"label": "Vol 12m", "value": _fmt_pct(ue["vol_1y_pct"], 1)},
                    ],
                    "thesis": ue["tese_sintese"],
                    "flags": ue.get("forensic_flags", []),
                }
                for idx, ue in enumerate(us_d["selected_etfs"][:7])
            ],
        },
    ]

    # Lista unificada de Vetados pelo Red Team
    vetoed_list = (
        [{"ticker": x["ticker"], "category": "FII Brasil", "price": f"R$ {_fmt_br(x['price_brl'])}", "reasons": x["veto_reasons"]} for x in fiis["vetoed"]]
        + [{"ticker": x["ticker"], "category": "Ação Brasil", "price": f"R$ {_fmt_br(x['price_brl'])}", "reasons": x["veto_reasons"]} for x in b3["vetoed_stocks"]]
        + [{"ticker": x["ticker"], "category": "ETF Brasil", "price": f"R$ {_fmt_br(x['price_brl'])}", "reasons": x["veto_reasons"]} for x in b3["vetoed_etfs"]]
        + [{"ticker": x["ticker"], "category": "Ação EUA", "price": f"US$ {_fmt_br(x['price_usd'])}", "reasons": x["veto_reasons"]} for x in us_d["vetoed_stocks"]]
        + [{"ticker": x["ticker"], "category": "ETF EUA", "price": f"US$ {_fmt_br(x['price_usd'])}", "reasons": x["veto_reasons"]} for x in us_d["vetoed_etfs"]]
    )

    ef = risk["orcamento_risco_euler_frentes"]
    fronts = [
        {"label": "FIIs Brasil (Tijolo + Papel)", "weight": ef["Frente_1_FIIs_BR_Peso_Pct"], "rrc": ef["Frente_1_FIIs_BR_Euler_RRC_Pct"]},
        {"label": "Ações & ETFs Brasil (B3)", "weight": ef["Frente_2_B3_Equities_ETFs_Peso_Pct"], "rrc": ef["Frente_2_B3_Equities_ETFs_Euler_RRC_Pct"]},
        {"label": "Ações & ETFs EUA (USD)", "weight": ef["Frente_3_US_Equities_ETFs_Peso_Pct"], "rrc": ef["Frente_3_US_Equities_ETFs_Euler_RRC_Pct"]},
    ]

    allocation = [
        {
            "ticker": a["ticker"],
            "category_id": a.get("category_id", "fii"),
            "category_label": a.get("category_label", a["classe"]),
            "currency": a["moeda"],
            "weight": a["peso_bl_cvar_pct"],
            "rrc": a["euler_rrc_pct"],
            "dy_net": a["dy_liquido_pct"],
            "price": a.get("price", 0.0),
        }
        for a in cio["alocacao_detalhada"]
    ]

    return {
        "run_date": dossier["run_date"],
        "generated_at_utc": dossier["generated_at_utc"],
        "ptax": br["usd_brl_ptax"],
        "macro": {
            "selic": br["selic_meta_pct"],
            "ipca_12m": br["ipca_12m_pct"],
            "ntnb_10y_real": br["ntnb_10y_real_pct"],
            "pre_10y": br["prefixado_10y_nominal_pct"],
            "beir": {"2Y": br["beir"]["beir_2a_pct"], "5Y": br["beir"]["beir_5a_pct"], "10Y": br["beir"]["beir_10a_pct"]},
            "us10y": us["treasury_10y_pct"],
            "us2y": us["treasury_2y_pct"],
            "effr": us["fed_funds_effr_pct"],
            "core_cpi": us["cpi_core_yoy_pct"],
            "sticky_cpi": us["cpi_sticky_services_yoy_pct"],
            "crp_br": br["crp_brasil_pct"],
            "taylor_br": br["taylor_inercial_selic_pct"],
            "taylor_us": us["taylor_inercial_fed_pct"],
            "svensson": {
                "labels": sv_labels,
                "nominal": [float(sv_nom[k]) for k in sv_labels],
                "real": [float(sv_real[k]) for k in sv_labels],
            },
            "us_curve": {"labels": us_labels, "values": us_vals},
            "regime": top["regime_macro"],
            "postura": top["postura_global"],
        },
        "cio": {
            "veredito": cio["VEREDITO"],
            "scqa": {
                "s": scqa["situacao"],
                "c": scqa["complicacao"],
                "q": scqa["questao"],
                "a": scqa["resposta_bluf"],
            },
            "risk": {
                "vol": risk["volatilidade_anual_carteira_pct"],
                "dy": risk["dy_liquido_ponderado_carteira_pct"],
                "cvar99": risk["cvar_99_tstudent_v4_pct"],
                "dd_p1": risk["drawdown_estresse_p1_pct"],
                "underwater_m": risk["underwater_duration_meses"],
                "underwater_limit_m": 24,
                "alpha_lw": risk["alpha_shrinkage_ledoit_wolf"],
                "blood_test_ok": risk["teste_de_sangue_aprovado"],
            },
            "fronts": fronts,
            "allocation": allocation,
        },
        "categories": categories,
        "vetoed": vetoed_list,
        "sources": [
            {"name": "BCB SGS & Olinda Focus", "scope": "Selic, IPCA 12m, PTAX, CDI e Expectativas Focus (R$ 0)"},
            {"name": "Tesouro Transparente CKAN CSV", "scope": f"Curva real NTN-B e Prefixados para Svensson DU/252 ({macro['snapshot_date']})"},
            {"name": "Fundamentus + brapi Public List", "scope": f"{dossier['scan_counts']['fiis_scanned']} FIIs e {dossier['scan_counts']['b3_stocks_scanned']} Ações B3 varridos"},
            {"name": "SEC EDGAR Official XBRL API", "scope": f"{dossier['scan_counts']['us_stocks_audited_sec']} empresas EUA auditadas via 10-K/20-F XBRL"},
            {"name": "US Treasury + NY Fed + BLS API v1", "scope": "Curva soberana 1M–30Y, EFFR e CPI/Sticky Services"},
            {"name": "Yahoo Finance (yfinance .SA & US)", "scope": "Preços ajustados, dividendos 5 anos, ETFs e retornos diários"},
        ],
        "disclaimer": (
            "Estudo analítico e quantitativo gerado deterministicamente em Python sob a ADR-001 (Zero Alucinação Quantitativa) "
            "com dados públicos gratuitos. Não constitui recomendação de compra ou venda de valores mobiliários. "
            "Toda decisão patrimonial exige aprovação humana explícita (Gate HITL)."
        ),
    }


def export_site_data_js(dossier: Dict[str, Any], out_js: Path) -> Dict[str, Any]:
    payload = build_site_sweep_payload(dossier)
    out_js.parent.mkdir(parents=True, exist_ok=True)
    js_text = "// Gerado deterministicamente por src/exporters/export_site_data.py (ADR-001)\nwindow.SWEEP_DATA = " + json.dumps(payload, indent=2, ensure_ascii=False) + ";\n"
    out_js.write_text(js_text, encoding="utf-8")
    return payload
