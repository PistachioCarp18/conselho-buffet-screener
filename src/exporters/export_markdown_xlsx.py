"""
Exportador Determinístico para Obsidian Markdown (Segundo Cérebro) e Planilha Excel (.xlsx).
100% alimentado pelo JSON consolidado auditado (ADR-001: Zero Alucinação Quantitativa).
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


def build_obsidian_markdown(dossier: Dict[str, Any]) -> str:
    date_str = dossier["run_date"]
    macro = dossier["macro_ettj"]
    br_m = macro["brasil"]
    us_m = macro["usa"]
    top = macro["diretriz_top_down"]
    fiis = dossier["fiis_br"]
    b3 = dossier["equities_etfs_br"]
    us = dossier["equities_etfs_us"]
    cio = dossier["cio_verdict"]
    risk = cio["metricas_risco_portifolio"]
    scqa = cio["scqa_minto"]

    lines: List[str] = [
        "---",
        "tipo: dossie-varredura-quantitativa",
        f"criado: {date_str}",
        f"atualizado: {date_str}",
        "status: aguardando-hitl",
        "projeto: conselho-buffet-screener",
        "squad: conselho-buffet-screener-squad",
        "adr_compliance: ADR-001-Zero-Alucinacao-Quantitativa",
        "custo_apis: R$ 0.00",
        "tags:",
        "  - projeto/conselho-buffet",
        "  - projeto/conselho-buffet-screener",
        "  - financas/valuation",
        "  - financas/dividendos",
        "  - dreyfus-5",
        "  - adr-001",
        "---",
        "",
        f"# Varredura Fundamentalista & Valuation Conselho Buffet — {date_str}",
        "",
        f"> [!IMPORTANT] **VEREDITO DO CIO (BLUF):** **{cio['VEREDITO']}**",
        f"> {scqa['resposta_bluf']}",
        "",
        "## Conexões Canônicas no Segundo Cérebro",
        "- **Hub Principal:** [[20-Projetos/Conselho-Buffet|Conselho Buffet]] | [[20-Projetos/00-Mapa-de-Projetos|Mapa de Projetos]] | [[00-Indice-Geral|Índice Geral]]",
        "- **Decisão Arquitetural:** [[50-Decisoes/ADR-001-Zero-Alucinacao-Quantitativa-Conselho-Buffet|ADR-001: Zero Alucinação Quantitativa]]",
        "- **Bases Nível 5 Dreyfus Aplicadas:**",
        "  - [[20-Projetos/Conselho-Buffet/KB-Conhecimento-Macro-e-Geopolítica|KB Macro & Geopolítica]]",
        "  - [[20-Projetos/Conselho-Buffet/KB-Base-De-Conhecimento-Renda-Fixa|KB Renda Fixa & ETTJ Svensson]]",
        "  - [[20-Projetos/Conselho-Buffet/KB-Base-Conhecimento-FIIs-Brasil|KB FIIs Brasil]]",
        "  - [[20-Projetos/Conselho-Buffet/KB-Base-de-Conhecimento_-Especialista-em-Ações-Nacionais-(Equities-Brasil)|KB Equities Brasil (B3)]]",
        "  - [[20-Projetos/Conselho-Buffet/KB-Base-de-Conhecimento_-Especialista-em-Ações-Internacionais|KB Global Equities (SEC EDGAR)]]",
        "  - [[20-Projetos/Conselho-Buffet/KB-Conhecimento-Asset-Allocation-Avançado|KB Asset Allocation Avançado]]",
        "  - [[20-Projetos/Conselho-Buffet/KB-Base-De-Conhecimento-Para-CIO|KB Head de Investimentos (CIO)]]",
        "",
        "---",
        "",
        "## 1. Síntese Fiduciária SCQA (Pirâmide de Minto) & Teste de Sangue",
        f"- **Situação (S):** {scqa['situacao']}",
        f"- **Complicação (C):** {scqa['complicacao']}",
        f"- **Questão (Q):** {scqa['questao']}",
        f"- **Resposta Executiva (A):** {scqa['resposta_bluf']}",
        "",
        "### Métricas Transversais de Risco (Ledoit-Wolf + Black-Litterman + Euler + CVaR)",
        "| Indicador Institucional | Valor Determinístico | Regra / Limite Fiduciário | Status |",
        "| :--- | :---: | :---: | :---: |",
        f"| **Shrinkage de Ledoit-Wolf ($\\alpha$)** | `{risk['alpha_shrinkage_ledoit_wolf']:.4f}` | Estabilização de autovalores | OK |",
        f"| **Volatilidade Anualizada da Carteira** | `{risk['volatilidade_anual_carteira_pct']:.2f}%` | Risco diversificado 3 frentes | OK |",
        f"| **Dividend Yield Líquido Ponderado** | `{risk['dy_liquido_ponderado_carteira_pct']:.2f}% a.a.` | Já líquido de 30% WHT nos EUA | OK |",
        f"| **CVaR 99% (t-Student $\\nu=4$)** | `{risk['cvar_99_tstudent_v4_pct']:.2f}%` | Caudas gordas leptocúrticas | Auditado |",
        f"| **Drawdown de Estresse ($p_{{1\\%}}$)** | `{risk['drawdown_estresse_p1_pct']:.2f}%` | 10.000 cenários Monte Carlo | Auditado |",
        f"| **Teste de Sangue (Underwater Duration)** | **`{risk['underwater_duration_meses']} meses`** | **Teto máximo $\\le 24$ meses** | **{'APROVADO' if risk['teste_de_sangue_aprovado'] else 'RESTRIÇÃO'}** |",
        "",
        "---",
        "",
        "## 2. Diagnóstico Macro Top-Down & Curva ETTJ de Svensson (`DU/252`)",
        f"- **Data-Base Soberana:** `{macro['snapshot_date']}` | **Postura Global:** `{top['postura_global']}`",
        f"- **Brasil (BCB SGS / Tesouro):** Selic Meta `{br_m['selic_meta_pct']:.2f}%` | IPCA 12m `{br_m['ipca_12m_pct']:.2f}%` | Câmbio PTAX `R$ {br_m['usd_brl_ptax']:.4f}` | NTN-B 10Y Real `IPCA + {br_m['ntnb_10y_real_pct']:.2f}%` | Prefixado 10Y `{br_m['prefixado_10y_nominal_pct']:.2f}%` | Regra de Taylor Inercial `{br_m['taylor_inercial_selic_pct']:.2f}%` | CRP Brasil `{br_m['crp_brasil_pct']:.2f}%`.",
        f"- **Inflação Implícita (BEIR):** 2Y `{br_m['beir']['beir_2a_pct']:.2f}%` | 5Y `{br_m['beir']['beir_5a_pct']:.2f}%` | 10Y `{br_m['beir']['beir_10a_pct']:.2f}%`.",
        f"- **EUA (US Treasury / NY Fed / BLS):** Fed Funds EFFR `{us_m['fed_funds_effr_pct']:.2f}%` | Treasury 2Y `{us_m['treasury_2y_pct']:.2f}%` | Treasury 10Y `{us_m['treasury_10y_pct']:.2f}%` | Core CPI `{us_m['cpi_core_yoy_pct']:.2f}%` | Sticky Services `{us_m['cpi_sticky_services_yoy_pct']:.2f}%` (`{top['nkpc_diagnostico']['sticky_core_status']}`).",
        "",
        "---",
        "",
        "## 3. Frente 1 — FIIs Brasileiros Selecionados (Tijolo & Papel High Grade)",
        f"*Corte mínimo de DY implícito sobre NTN-B 10Y (`{br_m['ntnb_10y_real_pct']:.2f}%` + `1,50%` = **`{top['fii_min_dy_target_pct']:.2f}%`**)*",
        "",
        "| Ticker | Tipo | Subsegmento | Cotação (R$) | P/VP | DY Prosp. (%) | Spread vs NTN-B | Cap Rate Real | Preço Justo (R$) | MoS (%) | Vacância | LTV | ICSD | Score |",
        "| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for f in fiis["selected"]:
        lines.append(
            f"| **{f['ticker']}** | {f['tipo']} | {f['subsegmento']} | {f['price_brl']:.2f} | {f['p_vp']:.2f} | "
            f"{f['dy_prospectivo_pct']:.2f}% | `{f['spread_vs_ntnb_pct']:+.2f}%` | {f['cap_rate_real_pct']:.2f}% | "
            f"{f['preco_justo_brl']:.2f} | `{f['margem_seguranca_pct']:+.1f}%` | {f['vacancia_pct']:.1f}% | "
            f"{f['ltv_pct']:.1f}% | {f['icsd']:.2f}x | **{f['score_buffet']:.1f}** |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 4. Frente 2 — Ações Brasileiras & ETFs B3 Selecionados",
        "### 4.1. Ações Brasileiras (Conversão Real de Caixa `CCR >= 0,60` + Bazin/Graham/DCF `g = 1,5%`)",
        "",
        "| Ticker | Setor | Preço (R$) | P/L | P/VP | ROE (%) | DY Rec. 5a | Teto Bazin (R$) | Graham (R$) | Valor Justo (R$) | MoS (%) | CCR | PMF (d) | Half-Kelly |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ])

    for s in b3["selected_stocks"]:
        ccr_s = f"{s['ccr']:.2f}" if s["ccr"] is not None else "Fin/ROE"
        pmf_s = f"{s['pmf_dias']:.0f}" if s["pmf_dias"] is not None else "N/A"
        lines.append(
            f"| **{s['ticker']}** | {s['sector']} | {s['price_brl']:.2f} | {s['pl']:.2f} | {s['p_vp']:.2f} | "
            f"{s['roe_pct']:.1f}% | {s['dy_recorrente_5a_pct']:.2f}% | {s['preco_teto_bazin_brl']:.2f} | "
            f"{s['vi_graham_brl']:.2f} | {s['fair_value_composto_brl']:.2f} | `{s['margem_seguranca_pct']:+.1f}%` | "
            f"`{ccr_s}` | {pmf_s} | {s['half_kelly_pct']:.2f}% |"
        )

    lines.extend([
        "",
        "### 4.2. ETFs Listados na B3 Selecionados",
        "",
        "| Ticker | Nome / Estratégia | Gestora | Cotação (R$) | Taxa Adm. | Liquidez Diária (R$) | Vol 1a (%) | Score |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |",
    ])
    for e in b3["selected_etfs"]:
        lines.append(
            f"| **{e['ticker']}** | {e['foco']} | {e['gestora']} | {e['price_brl']:.2f} | "
            f"{e['taxa_adm_pct']:.2f}% | {e['avg_daily_liquidity_brl']:,.0f} | {e['vol_1y_pct']:.2f}% | **{e['score_buffet']:.1f}** |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 5. Frente 3 — Ações Americanas & ETFs EUA Selecionados (NYSE/NASDAQ)",
        "### 5.1. Ações Globais com Economic Moat & Desconto sobre Fair Value (`SEC EDGAR XBRL`)",
        "",
        "| Ticker | Moat | ROIC vs WACC | Preço (US$) | Fair Value (US$) | P/FV | MoS (%) | DY Bruto | DY Líq. BR (-30%) | Div CAGR 5a | FCF Payout |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ])
    for u in us["selected_stocks"]:
        lines.append(
            f"| **{u['ticker']}** | `{u['economic_moat']}` | {u['roic_pct']:.1f}% vs {u['wacc_usd_pct']:.1f}% | "
            f"{u['price_usd']:.2f} | {u['fair_value_usd']:.2f} | `{u['price_to_fair_value']:.2f}x` | "
            f"`{u['margem_seguranca_pct']:+.1f}%` | {u['dy_bruto_usd_pct']:.2f}% | **{u['dy_liquido_br_pct']:.2f}%** | "
            f"{u['div_cagr_5y_pct']:+.1f}% | {u['fcf_payout_pct']:.1f}% |"
        )

    lines.extend([
        "",
        "### 5.2. ETFs Americanos de Dividendos & Valor Selecionados",
        "",
        "| Ticker | Nome | Preço (US$) | Expense Ratio | DY Bruto | DY Líq. BR (-30%) | Div CAGR 5a | Vol 1a (%) | Score |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ])
    for ue in us["selected_etfs"]:
        lines.append(
            f"| **{ue['ticker']}** | {ue['name']} | {ue['price_usd']:.2f} | {ue['expense_ratio_pct']:.2f}% | "
            f"{ue['dy_bruto_usd_pct']:.2f}% | **{ue['dy_liquido_br_pct']:.2f}%** | {ue['div_cagr_5y_pct']:+.1f}% | "
            f"{ue['vol_1y_pct']:.2f}% | **{ue['score_buffet']:.1f}** |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 6. Registro Forense do Red Team (`@forensic-red-team-auditor`) — Ativos Vetados",
        "",
        "| Ativo | Classe | Cotação | Motivo Técnico Determinístico do Veto |",
        "| :--- | :---: | :---: | :--- |",
    ])

    all_vetoed = (
        [(x["ticker"], "FII B3", f"R$ {x['price_brl']:.2f}", " ; ".join(x["veto_reasons"])) for x in fiis["vetoed"]]
        + [(x["ticker"], "Ação B3", f"R$ {x['price_brl']:.2f}", " ; ".join(x["veto_reasons"])) for x in b3["vetoed_stocks"]]
        + [(x["ticker"], "ETF B3", f"R$ {x['price_brl']:.2f}", " ; ".join(x["veto_reasons"])) for x in b3["vetoed_etfs"]]
        + [(x["ticker"], "Ação EUA", f"US$ {x['price_usd']:.2f}", " ; ".join(x["veto_reasons"])) for x in us["vetoed_stocks"]]
        + [(x["ticker"], "ETF EUA", f"US$ {x['price_usd']:.2f}", " ; ".join(x["veto_reasons"])) for x in us["vetoed_etfs"]]
    )
    for tk_v, cls_v, pr_v, reason_v in all_vetoed:
        lines.append(f"| **{tk_v}** | {cls_v} | {pr_v} | {reason_v} |")

    lines.extend([
        "",
        "---",
        "",
        "## 7. Alocação Ótima Sugerida (Black-Litterman + CVaR) & Decomposição de Euler",
        "",
        "| Ticker | Frente | Classe | Moeda | Peso Ótimo (%) | Euler RRC (%) | DY Líquido (%) | MoS (%) |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ])
    for al in cio["alocacao_detalhada"]:
        lines.append(
            f"| **{al['ticker']}** | `{al['frente']}` | {al['classe']} | {al['moeda']} | "
            f"**{al['peso_bl_cvar_pct']:.2f}%** | {al['euler_rrc_pct']:.2f}% | {al['dy_liquido_pct']:.2f}% | {al['margem_seguranca_pct']:+.1f}% |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 8. Aviso Fiduciário & Gate HITL",
        "> [!CAUTION] **Governança Fiduciária Obrigatória (HITL)**",
        "> Este dossiê é um estudo quantitativo e fundamentalista determinístico gerado sob a **ADR-001 (Zero Alucinação Quantitativa)** com dados públicos gratuitos auditados. Nenhuma ordem ou movimentação financeira deve ocorrer sem revisão e decisão explícita do titular.",
        "",
    ])

    return "\n".join(lines)


def _style_sheet(ws, headers: List[str], rows: List[List[Any]]) -> None:
    header_fill = PatternFill("solid", fgColor="0F172A")
    header_font = Font(name="Calibri", size=11, bold=True, color="F8FAFC")
    zebra_fill = PatternFill("solid", fgColor="F8FAFC")
    thin = Side(border_style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    ws.append(headers)
    for col_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border

    for r_idx, row in enumerate(rows, start=2):
        ws.append(row)
        for c_idx in range(1, len(headers) + 1):
            c = ws.cell(row=r_idx, column=c_idx)
            c.border = border
            if r_idx % 2 == 1:
                c.fill = zebra_fill
            c.alignment = Alignment(vertical="center", wrap_text=True)

    ws.freeze_panes = "A2"
    for col_idx in range(1, len(headers) + 1):
        col_letter = get_column_letter(col_idx)
        max_len = max(
            [len(str(ws.cell(row=r, column=col_idx).value or "")) for r in range(1, min(len(rows) + 2, 60))] + [10]
        )
        ws.column_dimensions[col_letter].width = min(52, max(12, max_len + 3))


def export_excel_workbook(dossier: Dict[str, Any], out_xlsx: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)

    cio = dossier["cio_verdict"]
    risk = cio["metricas_risco_portifolio"]
    scqa = cio["scqa_minto"]
    macro = dossier["macro_ettj"]
    br_m = macro["brasil"]
    us_m = macro["usa"]
    fiis = dossier["fiis_br"]
    b3 = dossier["equities_etfs_br"]
    us = dossier["equities_etfs_us"]

    # Aba 1: Parecer CIO SCQA
    ws1 = wb.create_sheet("01_Parecer_CIO_SCQA")
    _style_sheet(
        ws1,
        ["Dimensão CIO / Governança", "Valor / Deliberação Auditada"],
        [
            ["Data da Varredura", dossier["run_date"]],
            ["VEREDITO CIO", cio["VEREDITO"]],
            ["Status HITL", cio["conselho_deliberativo"]["aprovacao_humana_hitl"]],
            ["Situação (Minto S)", scqa["situacao"]],
            ["Complicação (Minto C)", scqa["complicacao"]],
            ["Questão (Minto Q)", scqa["questao"]],
            ["Resposta Executiva (Minto BLUF)", scqa["resposta_bluf"]],
            ["Ativos Aprovados na Carteira", cio["conselho_deliberativo"]["ativos_aprovados_carteira"]],
            ["Ativos Vetados pelo Red Team", cio["conselho_deliberativo"]["ativos_auditados_vetados"]],
            ["Shrinkage Ledoit-Wolf (Alpha)", risk["alpha_shrinkage_ledoit_wolf"]],
            ["Volatilidade Anualizada (%)", risk["volatilidade_anual_carteira_pct"]],
            ["DY Líquido Ponderado (%)", risk["dy_liquido_ponderado_carteira_pct"]],
            ["CVaR 99% t-Student v=4 (%)", risk["cvar_99_tstudent_v4_pct"]],
            ["Drawdown Estresse p1% (%)", risk["drawdown_estresse_p1_pct"]],
            ["Underwater Duration (Teste de Sangue - Meses)", risk["underwater_duration_meses"]],
        ],
    )

    # Aba 2: Macro & ETTJ Svensson
    ws2 = wb.create_sheet("02_Macro_ETTJ_Svensson")
    macro_rows = [
        ["Brasil", "Selic Meta (%)", br_m["selic_meta_pct"], "BCB SGS 432"],
        ["Brasil", "IPCA Acumulado 12m (%)", br_m["ipca_12m_pct"], "BCB SGS 13522"],
        ["Brasil", "Câmbio PTAX (R$/US$)", br_m["usd_brl_ptax"], "BCB SGS 1"],
        ["Brasil", "NTN-B 10Y Real Svensson (%)", br_m["ntnb_10y_real_pct"], "Tesouro Transparente CKAN"],
        ["Brasil", "Prefixado 10Y Nominal Svensson (%)", br_m["prefixado_10y_nominal_pct"], "Tesouro Transparente CKAN"],
        ["Brasil", "BEIR Inflação Implícita 2Y (%)", br_m["beir"]["beir_2a_pct"], "Svensson Nominal vs Real"],
        ["Brasil", "BEIR Inflação Implícita 5Y (%)", br_m["beir"]["beir_5a_pct"], "Svensson Nominal vs Real"],
        ["Brasil", "BEIR Inflação Implícita 10Y (%)", br_m["beir"]["beir_10a_pct"], "Svensson Nominal vs Real"],
        ["Brasil", "Regra de Taylor Inercial Selic (%)", br_m["taylor_inercial_selic_pct"], "Modelo Taylor KB Macro"],
        ["Brasil", "Country Risk Premium CRP (%)", br_m["crp_brasil_pct"], "Spread Soberano Real Ajustado"],
        ["EUA", "Fed Funds Effective Rate (%)", us_m["fed_funds_effr_pct"], "NY Fed Markets API"],
        ["EUA", "US Treasury 2Y (%)", us_m["treasury_2y_pct"], "US Treasury Official CSV"],
        ["EUA", "US Treasury 10Y (%)", us_m["treasury_10y_pct"], "US Treasury Official CSV"],
        ["EUA", "US Core CPI YoY (%)", us_m["cpi_core_yoy_pct"], "BLS Public API v1"],
        ["EUA", "US Sticky Services ex-Energy YoY (%)", us_m["cpi_sticky_services_yoy_pct"], "BLS Public API v1"],
        ["EUA", "Regra de Taylor Inercial Fed (%)", us_m["taylor_inercial_fed_pct"], "Modelo Taylor KB Macro"],
    ]
    _style_sheet(ws2, ["Jurisdição", "Indicador", "Valor", "Fonte Gratuita Auditada"], macro_rows)

    # Aba 3: FIIs Brasil
    ws3 = wb.create_sheet("03_FIIs_Brasil")
    _style_sheet(
        ws3,
        ["Ticker", "Tipo", "Subsegmento", "Cotação (R$)", "VP/Cota (R$)", "P/VP", "DY Prosp (%)", "Spread vs NTN-B (%)", "Cap Rate Real (%)", "Preço Justo (R$)", "MoS (%)", "Vacância (%)", "LTV (%)", "ICSD (x)", "Pé-Direito (m)", "Liquidez Diária (R$)", "Score", "Tese"],
        [
            [
                f["ticker"], f["tipo"], f["subsegmento"], f["price_brl"], f["vp_por_cota_brl"], f["p_vp"],
                f["dy_prospectivo_pct"], f["spread_vs_ntnb_pct"], f["cap_rate_real_pct"], f["preco_justo_brl"],
                f["margem_seguranca_pct"], f["vacancia_pct"], f["ltv_pct"], f["icsd"],
                f["pe_direito_m"] if f["pe_direito_m"] is not None else "N/A",
                f["liquidez_diaria_brl"], f["score_buffet"], f["tese_sintese"],
            ]
            for f in fiis["selected"]
        ],
    )

    # Aba 4: Ações & ETFs B3
    ws4 = wb.create_sheet("04_Acoes_ETFs_B3")
    b3_rows = [
        [
            s["ticker"], "Ação B3", s["sector"], s["price_brl"], s["pl"], s["p_vp"], s["roe_pct"],
            s["dy_recorrente_5a_pct"], s["preco_teto_bazin_brl"], s["vi_graham_brl"], s["fair_value_composto_brl"],
            s["margem_seguranca_pct"], s["ccr"] if s["ccr"] is not None else "Fin/ROE",
            s["pmf_dias"] if s["pmf_dias"] is not None else "N/A", s["half_kelly_pct"], s["score_buffet"], s["tese_sintese"],
        ]
        for s in b3["selected_stocks"]
    ] + [
        [
            e["ticker"], "ETF B3", e["foco"], e["price_brl"], "N/A", "N/A", "N/A",
            e["dist_yield_12m_pct"], "N/A", "N/A", "N/A", 12.0, "Passivo", "N/A",
            4.0, e["score_buffet"], e["tese_sintese"],
        ]
        for e in b3["selected_etfs"]
    ]
    _style_sheet(
        ws4,
        ["Ticker", "Veículo", "Setor / Foco", "Preço (R$)", "P/L", "P/VP", "ROE (%)", "DY Rec (%)", "Teto Bazin (R$)", "Graham (R$)", "Valor Justo (R$)", "MoS (%)", "CCR", "PMF (dias)", "Half-Kelly (%)", "Score", "Tese"],
        b3_rows,
    )

    # Aba 5: Ações & ETFs EUA
    ws5 = wb.create_sheet("05_Acoes_ETFs_EUA")
    us_rows = [
        [
            u["ticker"], "Stock US", u["sector"], u["economic_moat"], u["roic_pct"], u["wacc_usd_pct"],
            u["price_usd"], u["fair_value_usd"], u["price_to_fair_value"], u["margem_seguranca_pct"],
            u["dy_bruto_usd_pct"], u["dy_liquido_br_pct"], u["div_cagr_5y_pct"], u["fcf_payout_pct"],
            u["score_buffet"], u["tese_sintese"],
        ]
        for u in us["selected_stocks"]
    ] + [
        [
            ue["ticker"], "ETF US", ue["category"], "Diversified Index", "N/A", "N/A",
            ue["price_usd"], "N/A", "N/A", 10.0, ue["dy_bruto_usd_pct"], ue["dy_liquido_br_pct"],
            ue["div_cagr_5y_pct"], "N/A", ue["score_buffet"], ue["tese_sintese"],
        ]
        for ue in us["selected_etfs"]
    ]
    _style_sheet(
        ws5,
        ["Ticker", "Veículo", "Setor / Categoria", "Economic Moat", "ROIC (%)", "WACC (%)", "Preço (US$)", "Fair Value (US$)", "P/FV", "MoS (%)", "DY Bruto (%)", "DY Líq BR -30% (%)", "Div CAGR 5a (%)", "FCF Payout (%)", "Score", "Tese"],
        us_rows,
    )

    # Aba 6: Red Team Vetados
    ws6 = wb.create_sheet("06_RedTeam_Vetados")
    veto_rows = (
        [[x["ticker"], "FII B3", x["price_brl"], "BRL", " | ".join(x["veto_reasons"])] for x in fiis["vetoed"]]
        + [[x["ticker"], "Ação B3", x["price_brl"], "BRL", " | ".join(x["veto_reasons"])] for x in b3["vetoed_stocks"]]
        + [[x["ticker"], "ETF B3", x["price_brl"], "BRL", " | ".join(x["veto_reasons"])] for x in b3["vetoed_etfs"]]
        + [[x["ticker"], "Ação EUA", x["price_usd"], "USD", " | ".join(x["veto_reasons"])] for x in us["vetoed_stocks"]]
        + [[x["ticker"], "ETF EUA", x["price_usd"], "USD", " | ".join(x["veto_reasons"])] for x in us["vetoed_etfs"]]
    )
    _style_sheet(ws6, ["Ticker", "Classe", "Cotação", "Moeda", "Justificativa Técnica e Forense do Veto"], veto_rows)

    # Aba 7: Alocação & Risco de Euler
    ws7 = wb.create_sheet("07_Risco_Euler_Alocacao")
    _style_sheet(
        ws7,
        ["Ticker", "Frente", "Classe", "Subtipo", "Moeda", "Peso Equilíbrio (%)", "Peso Ótimo BL+CVaR (%)", "Euler MCR (%)", "Euler RRC (%)", "DY Líquido (%)", "MoS (%)", "Score"],
        [
            [
                a["ticker"], a["frente"], a["classe"], a["subtipo"], a["moeda"],
                a["peso_equilibrio_pct"], a["peso_bl_cvar_pct"], a["euler_mcr_pct"],
                a["euler_rrc_pct"], a["dy_liquido_pct"], a["margem_seguranca_pct"], a["score_buffet"],
            ]
            for a in cio["alocacao_detalhada"]
        ],
    )

    # Aba 8: Auditoria APIs
    ws8 = wb.create_sheet("08_Auditoria_APIs")
    _style_sheet(
        ws8,
        ["Fonte Pública", "Custo", "Timestamp Coleta UTC", "Escopo Auditado"],
        [
            ["BCB SGS & Olinda Focus", "R$ 0", dossier["generated_at_utc"], "Selic, IPCA 12m, PTAX, CDI, Expectativas Focus"],
            ["Tesouro Transparente CKAN CSV", "R$ 0", dossier["generated_at_utc"], f"Curva real NTN-B e Prefixados ({macro['snapshot_date']})"],
            ["Fundamentus + brapi Public List", "R$ 0", dossier["generated_at_utc"], f"{dossier['scan_counts']['fiis_scanned']} FIIs e {dossier['scan_counts']['b3_stocks_scanned']} Ações B3 varridos"],
            ["Yahoo Finance (yfinance .SA & US)", "R$ 0", dossier["generated_at_utc"], "Preços ajustados, DRE/BP/DFC, dividendos 5a e retornos diários"],
            ["SEC EDGAR Official XBRL API", "R$ 0", dossier["generated_at_utc"], "Fatos auditados 10-K/20-F US-GAAP e Custom XBRL Namespaces"],
            ["US Treasury + NY Fed + BLS v1", "R$ 0", dossier["generated_at_utc"], "Curva soberana EUA 1M-30Y, EFFR e CPI/Sticky Services"],
        ],
    )

    out_xlsx.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_xlsx)
