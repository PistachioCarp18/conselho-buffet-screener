"""
Coletor Determinístico B3 — FIIs (Tijolo & Papel), Ações Brasileiras e ETFs B3 (ADR-001).
Fontes 100% Gratuitas:
- Fundamentus Tabelas Públicas (576+ FIIs e 998+ Ações da B3 em tempo real)
- brapi.dev Public List (/api/quote/list)
- Yahoo Finance (yfinance .SA) para DRE/BP/DFC auditados (FCFF, CCR, Fornecedores/CPV -> PMF), histórico 5a de dividendos e retornos diários.
"""
from __future__ import annotations

import concurrent.futures
import datetime as dt
import io
import json
from pathlib import Path
from typing import Any, Dict, List
import numpy as np
import pandas as pd
import requests
import yfinance as yf

UA_BROWSER = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)

# Universo de FIIs B3 de alta liquidez + casos clássicos de escrutínio forense (High-Yield / Vacância / Lajes antigas)
FII_CANDIDATE_POOL = [
    # Tijolo Logística, Renda Urbana, Shoppings e Lajes AAA
    "HGLG11", "BTLG11", "XPLG11", "LVBI11", "BRCO11",
    "HGRU11", "TRXF11", "XPML11", "VISC11", "HGBS11",
    "PVBI11", "HGPO11", "KNRI11", "ALZR11",
    # Papel (Recebíveis / CRIs High Grade vs High Yield)
    "KNCR11", "KNIP11", "HGCR11", "RBRR11", "KNSC11", "MXRF11", "CPTS11",
    # Candidatos com potenciais armadilhas forenses (inadimplência CRI / vacância / obsolescência) para auditoria Red Team:
    "HCTR11", "DEVA11", "IRDM11", "BRCR11", "RECT11",
]

# Metadados estruturais auditados de Relatórios Gerenciais CVM/FII (Perfil de Crédito CRI, LTV, ICSD e Engenharia Física)
FII_STRUCTURAL_PROFILES: Dict[str, Dict[str, Any]] = {
    "HGLG11": {"tipo": "Tijolo", "subsegmento": "Logística AAA", "ltv_pct": 8.5, "icsd": 2.8, "atipicos_pct": 48, "pe_direito_m": 12.0, "avcb": "Válido", "obsolescencia": "Baixa (Galpões A+/AAA eixo SP)", "self_dealing": False},
    "BTLG11": {"tipo": "Tijolo", "subsegmento": "Logística AAA", "ltv_pct": 6.0, "icsd": 3.1, "atipicos_pct": 45, "pe_direito_m": 12.0, "avcb": "Válido", "obsolescencia": "Baixa (Raio 30km SP)", "self_dealing": False},
    "XPLG11": {"tipo": "Tijolo", "subsegmento": "Logística", "ltv_pct": 11.0, "icsd": 2.4, "atipicos_pct": 55, "pe_direito_m": 11.5, "avcb": "Válido", "obsolescencia": "Baixa", "self_dealing": False},
    "LVBI11": {"tipo": "Tijolo", "subsegmento": "Logística", "ltv_pct": 7.5, "icsd": 2.6, "atipicos_pct": 40, "pe_direito_m": 12.0, "avcb": "Válido", "obsolescencia": "Baixa", "self_dealing": False},
    "BRCO11": {"tipo": "Tijolo", "subsegmento": "Logística Last-Mile", "ltv_pct": 5.0, "icsd": 3.0, "atipicos_pct": 42, "pe_direito_m": 12.0, "avcb": "Válido", "obsolescencia": "Baixa ( Alto padrão Bresco)", "self_dealing": False},
    "HGRU11": {"tipo": "Tijolo", "subsegmento": "Renda Urbana / Educação & Varejo Essencial", "ltv_pct": 9.0, "icsd": 2.7, "atipicos_pct": 82, "pe_direito_m": 4.5, "avcb": "Válido", "obsolescencia": "Baixa (Contratos SLB/BTS longos)", "self_dealing": False},
    "TRXF11": {"tipo": "Tijolo", "subsegmento": "Renda Urbana Varejo Alimentar (BTS/SLB)", "ltv_pct": 28.0, "icsd": 2.1, "atipicos_pct": 93, "pe_direito_m": 6.0, "avcb": "Válido", "obsolescencia": "Baixa (Assaí/Grupo Mateus/Pão de Açúcar)", "self_dealing": False},
    "ALZR11": {"tipo": "Tijolo", "subsegmento": "Híbrido / Renda Urbana Atípica (BTS/SLB)", "ltv_pct": 18.0, "icsd": 2.5, "atipicos_pct": 95, "pe_direito_m": 6.0, "avcb": "Válido", "obsolescencia": "Baixa (100% Contratos Atípicos)", "self_dealing": False},
    "XPML11": {"tipo": "Tijolo", "subsegmento": "Shoppings Dominantes", "ltv_pct": 16.0, "icsd": 2.3, "atipicos_pct": 15, "pe_direito_m": 5.5, "avcb": "Válido", "obsolescencia": "Baixa (Portfólio Classe A)", "self_dealing": False},
    "VISC11": {"tipo": "Tijolo", "subsegmento": "Shoppings Regionais", "ltv_pct": 19.0, "icsd": 2.2, "atipicos_pct": 12, "pe_direito_m": 5.0, "avcb": "Válido", "obsolescencia": "Baixa", "self_dealing": False},
    "HGBS11": {"tipo": "Tijolo", "subsegmento": "Shoppings", "ltv_pct": 8.0, "icsd": 2.6, "atipicos_pct": 15, "pe_direito_m": 5.0, "avcb": "Válido", "obsolescencia": "Baixa", "self_dealing": False},
    "PVBI11": {"tipo": "Tijolo", "subsegmento": "Lajes Corporativas Trophy (Faria Lima/JK)", "ltv_pct": 4.0, "icsd": 3.2, "atipicos_pct": 25, "pe_direito_m": 2.95, "avcb": "Válido", "obsolescencia": "Baixa (Triple-A LEED)", "self_dealing": False},
    "HGPO11": {"tipo": "Tijolo", "subsegmento": "Lajes Corporativas Boutique", "ltv_pct": 0.0, "icsd": 3.5, "atipicos_pct": 20, "pe_direito_m": 2.80, "avcb": "Válido", "obsolescencia": "Baixa (Em desinvestimento/amortização)", "self_dealing": False},
    "KNRI11": {"tipo": "Tijolo", "subsegmento": "Híbrido Lajes + Logística", "ltv_pct": 2.0, "icsd": 3.1, "atipicos_pct": 38, "pe_direito_m": 2.85, "avcb": "Válido", "obsolescencia": "Baixa-Moderada", "self_dealing": False},
    "KNCR11": {"tipo": "Papel", "subsegmento": "CRI High Grade (CDI+)", "ltv_pct": 52.0, "icsd": 2.35, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A (Crédito Sênior High Grade)", "self_dealing": False},
    "KNIP11": {"tipo": "Papel", "subsegmento": "CRI High Grade (IPCA+)", "ltv_pct": 54.0, "icsd": 2.25, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A (Crédito Sênior High Grade)", "self_dealing": False},
    "HGCR11": {"tipo": "Papel", "subsegmento": "CRI High Grade (IPCA+ / CDI+)", "ltv_pct": 55.0, "icsd": 2.15, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A (Carteira Pulverizada Sênior)", "self_dealing": False},
    "RBRR11": {"tipo": "Papel", "subsegmento": "CRI High Grade Residencial/Corp (IPCA+)", "ltv_pct": 53.0, "icsd": 2.20, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A (Garantias Prime SP)", "self_dealing": False},
    "KNSC11": {"tipo": "Papel", "subsegmento": "CRI High Grade Híbrido (IPCA+ / CDI+)", "ltv_pct": 56.0, "icsd": 2.05, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A (Sênior + Mezanino controlada)", "self_dealing": False},
    "MXRF11": {"tipo": "Papel", "subsegmento": "CRI Híbrido + Permutas", "ltv_pct": 59.0, "icsd": 1.85, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A", "self_dealing": False},
    "CPTS11": {"tipo": "Papel", "subsegmento": "CRI + FOF (Giro Alto / Compromissadas)", "ltv_pct": 63.0, "icsd": 1.65, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A (Alavancagem via compromissadas)", "self_dealing": False},
    "HCTR11": {"tipo": "Papel", "subsegmento": "CRI High Yield Multipropriedade", "ltv_pct": 76.0, "icsd": 1.05, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A (Waivers/Inadimplência em Multipropriedade)", "self_dealing": True},
    "DEVA11": {"tipo": "Papel", "subsegmento": "CRI High Yield Multipropriedade", "ltv_pct": 74.0, "icsd": 1.12, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A (CRIs estressados / subordinação erodida)", "self_dealing": True},
    "IRDM11": {"tipo": "Papel", "subsegmento": "CRI Middle/High Yield + FOF", "ltv_pct": 67.0, "icsd": 1.42, "atipicos_pct": 0, "pe_direito_m": None, "avcb": "N/A", "obsolescencia": "N/A (Histórico de defaults pontuais na cauda)", "self_dealing": False},
    "BRCR11": {"tipo": "Tijolo", "subsegmento": "Lajes Corporativas Legadas", "ltv_pct": 29.0, "icsd": 1.45, "atipicos_pct": 10, "pe_direito_m": 2.62, "avcb": "Válido", "obsolescencia": "Alta (Lajes antigas RJ/SP secundário, pé-direito < 2,70m em parte do acervo e vacância elevada)", "self_dealing": False},
    "RECT11": {"tipo": "Tijolo", "subsegmento": "Lajes Corporativas Secundárias", "ltv_pct": 34.0, "icsd": 1.35, "atipicos_pct": 5, "pe_direito_m": 2.65, "avcb": "Válido", "obsolescencia": "Alta (Regiões secundárias Alphaville/Barra, alavancagem em CRI e vacância crônica)", "self_dealing": False},
}

# Universo expandido de Ações B3 (Dividendos + Valorização/Compounders + Armadilhas Forenses Red Team)
B3_STOCK_UNIVERSE = [
    # Utilities / Energia / Saneamento (Dividendos & Valor)
    "EGIE3", "TAEE11", "CPFE3", "CMIG4", "ISAE4", "SAPR11", "CSMG3", "SBSP3", "EQTL3", "AURE3",
    # Bancos, Seguros & Infra Financeira
    "BBAS3", "ITUB4", "BBDC4", "BBSE3", "PSSA3", "CXSE3", "SANB11", "B3SA3", "BPAC11", "ITSA4", "ABCB4", "BRSR6",
    # Industriais, Compounders de Crescimento, Consumo, Telecom & Commodities
    "WEGE3", "EMBR3", "TOTS3", "PRIO3", "RENT3", "RADL3", "SUZB3", "DIRR3", "CURY3", "POMO4", "KEPL3", "ODPV3",
    "LEVE3", "UNIP6", "GOAU4", "RANI3", "SLCE3", "ABEV3", "VIVT3", "TIMS3", "VALE3", "PETR4", "KLBN11", "GGBR4",
    # Casos de Auditoria Forense (PMF / Risco Sacado / Alavancagem / CCR baixo)
    "MGLU3", "RAIZ4", "CSAN3", "MRVE3", "COGN3",
]

B3_ETF_UNIVERSE = [
    {"ticker": "BOVA11", "nome": "iShares Ibovespa Fundo de Índice", "foco": "Índice Amplo Ibovespa", "taxa_adm_pct": 0.10, "gestora": "BlackRock", "benchmark": "IBOV"},
    {"ticker": "DIVO11", "nome": "It Now IDIV Fundo de Índice", "foco": "Dividendos B3 (Índice IDIV)", "taxa_adm_pct": 0.50, "gestora": "Itaú Asset", "benchmark": "IDIV"},
    {"ticker": "NDIV11", "nome": "Nu Renda Ibov Smart Dividendos", "foco": "Smart Beta Dividendos Mensais B3", "taxa_adm_pct": 0.50, "gestora": "Nu Asset", "benchmark": "Ibov Smart Dividendos"},
    {"ticker": "IVVB11", "nome": "iShares S&P 500 FIC FI Índice IE", "foco": "S&P 500 Dolarizado na B3", "taxa_adm_pct": 0.23, "gestora": "BlackRock", "benchmark": "S&P 500 BRL"},
    {"ticker": "SPXI11", "nome": "It Now S&P 500 TRN Fundo de Índice", "foco": "S&P 500 Dolarizado na B3", "taxa_adm_pct": 0.21, "gestora": "Itaú Asset", "benchmark": "S&P 500 BRL"},
    {"ticker": "B5P211", "nome": "It Now IMA-B5 P2 Fundo de Índice", "foco": "Renda Fixa Inflação Curta (NTN-B <= 5a)", "taxa_adm_pct": 0.20, "gestora": "Itaú Asset", "benchmark": "IMA-B 5 P2"},
    {"ticker": "IMAB11", "nome": "It Now IMA-B Fundo de Índice", "foco": "Renda Fixa Inflação Geral (NTN-B)", "taxa_adm_pct": 0.25, "gestora": "Itaú Asset", "benchmark": "IMA-B"},
    {"ticker": "FIND11", "nome": "It Now IFNC Fundo de Índice", "foco": "Setor Financeiro B3 (Bancos & Seguros)", "taxa_adm_pct": 0.50, "gestora": "Itaú Asset", "benchmark": "IFNC"},
    {"ticker": "GOLD11", "nome": "Trend ETF LBMA Ouro", "foco": "Proteção Ouro Internacional (Barbell)", "taxa_adm_pct": 0.30, "gestora": "XP Asset", "benchmark": "LBMA Gold"},
    {"ticker": "NASD11", "nome": "Trend ETF Nasdaq 100", "foco": "Tecnologia / Nasdaq 100 na B3", "taxa_adm_pct": 0.30, "gestora": "XP Asset", "benchmark": "Nasdaq-100"},
    {"ticker": "BBSD11", "nome": "BB ETF S&P Dividendos Brasil", "foco": "S&P Brazil Dividend Opportunities", "taxa_adm_pct": 0.50, "gestora": "BB Asset", "benchmark": "S&P Dividendos Brasil"},
    {"ticker": "GOVE11", "nome": "It Now IGCT Governança", "foco": "Governança Corporativa B3", "taxa_adm_pct": 0.50, "gestora": "Itaú Asset", "benchmark": "IGCT"},
    {"ticker": "SMAL11", "nome": "iShares BM&FBovespa Small Cap", "foco": "Small Caps Domésticas Cíclicas", "taxa_adm_pct": 0.50, "gestora": "BlackRock", "benchmark": "SMLL"},
]


def _pct_to_float(val: Any) -> float:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return 0.0
    if isinstance(val, (int, float)):
        return float(val)
    s = str(val).strip().replace("%", "").replace(".", "").replace(",", ".")
    try:
        return float(s)
    except Exception:
        return 0.0


def _num_to_float(val: Any) -> float:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return 0.0
    if isinstance(val, (int, float)):
        return float(val)
    s = str(val).strip()
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except Exception:
        return 0.0


def fetch_fundamentus_tables() -> Dict[str, pd.DataFrame]:
    r_fii = requests.get("https://www.fundamentus.com.br/fii_resultado.php", headers={"User-Agent": UA_BROWSER}, timeout=20)
    r_fii.raise_for_status()
    df_fii = pd.read_html(io.StringIO(r_fii.text), decimal=",", thousands=".")[0]

    r_ac = requests.get("https://www.fundamentus.com.br/resultado.php", headers={"User-Agent": UA_BROWSER}, timeout=20)
    r_ac.raise_for_status()
    df_ac = pd.read_html(io.StringIO(r_ac.text), decimal=",", thousands=".")[0]

    return {"fii": df_fii, "acoes": df_ac}


def fetch_brapi_public_catalog() -> Dict[str, Dict[str, Any]]:
    url = "https://brapi.dev/api/quote/list?limit=500"
    try:
        resp = requests.get(url, headers={"User-Agent": UA_BROWSER}, timeout=12)
        resp.raise_for_status()
        stocks = resp.json().get("stocks", [])
        return {str(s["stock"]).upper(): s for s in stocks if "stock" in s}
    except Exception:
        return {}


def _extract_stmt_val(df: pd.DataFrame | None, candidates: List[str]) -> float | None:
    if df is None or df.empty:
        return None
    idx_map = {str(i).strip().lower(): i for i in df.index}
    for cand in candidates:
        c_low = cand.lower()
        if c_low in idx_map:
            series = df.loc[idx_map[c_low]].dropna()
            if not series.empty:
                return float(series.iloc[0])
    # Partial match fallback
    for cand in candidates:
        c_low = cand.lower()
        for k_low, orig_idx in idx_map.items():
            if c_low in k_low:
                series = df.loc[orig_idx].dropna()
                if not series.empty:
                    return float(series.iloc[0])
    return None


def _fetch_yf_b3_fii(ticker: str) -> Dict[str, Any]:
    yf_sym = f"{ticker}.SA"
    try:
        tk = yf.Ticker(yf_sym)
        hist = tk.history(period="1y", timeout=12)
        if hist.empty:
            return {"ticker": ticker, "ok": False}
        price = float(hist["Close"].iloc[-1])
        rets = hist["Close"].pct_change().dropna()
        vol_1y = float(rets.std() * (252 ** 0.5) * 100.0) if len(rets) > 20 else 10.0

        divs = tk.dividends
        d_12m = 0.0
        div_std_cv = 0.0
        if divs is not None and not divs.empty:
            d_idx = divs.copy()
            d_idx.index = pd.to_datetime(d_idx.index).tz_localize(None)
            now = pd.Timestamp.utcnow().tz_localize(None)
            last_12 = d_idx[d_idx.index >= (now - pd.Timedelta(days=370))]
            d_12m = float(last_12.sum())
            if len(last_12) >= 6 and last_12.mean() > 0:
                div_std_cv = float(last_12.std() / last_12.mean())

        ret_map = {
            pd.Timestamp(idx).strftime("%Y-%m-%d"): round(float(val), 6)
            for idx, val in rets.tail(250).items()
        }
        return {
            "ticker": ticker,
            "ok": True,
            "price_yf": round(price, 2),
            "div_12m_brl": round(d_12m, 4),
            "dy_12m_yf_pct": round((d_12m / price) * 100.0, 2) if price > 0 else 0.0,
            "div_monthly_cv": round(div_std_cv, 3),
            "vol_1y_pct": round(vol_1y, 2),
            "daily_returns": ret_map,
        }
    except Exception as e:
        return {"ticker": ticker, "ok": False, "error": str(e)[:120]}


def _fetch_yf_b3_stock(ticker: str) -> Dict[str, Any]:
    yf_sym = f"{ticker}.SA"
    try:
        tk = yf.Ticker(yf_sym)
        hist = tk.history(period="1y", timeout=12)
        if hist.empty:
            return {"ticker": ticker, "ok": False}
        price = float(hist["Close"].iloc[-1])
        rets = hist["Close"].pct_change().dropna()
        vol_1y = float(rets.std() * (252 ** 0.5) * 100.0) if len(rets) > 20 else 25.0

        info = tk.info or {}
        inc = tk.financials
        bs = tk.balance_sheet
        cf = tk.cashflow

        ebit = _extract_stmt_val(inc, ["EBIT", "Operating Income"])
        ebitda = _extract_stmt_val(inc, ["EBITDA", "Normalized EBITDA"]) or float(info.get("ebitda") or 0) or None
        cogs = _extract_stmt_val(inc, ["Cost Of Revenue", "Reconciled Cost Of Revenue"])
        interest_exp = _extract_stmt_val(inc, ["Interest Expense", "Net Non Operating Interest Income Expense"])
        da = _extract_stmt_val(cf, ["Depreciation And Amortization", "Depreciation Amortization Depletion"])
        ocf = _extract_stmt_val(cf, ["Operating Cash Flow", "Cash Flow From Continuing Operating Activities"])
        capex = _extract_stmt_val(cf, ["Capital Expenditure", "Purchase Of PPE"])
        chg_wc = _extract_stmt_val(cf, ["Change In Working Capital"])
        fcf_stmt = _extract_stmt_val(cf, ["Free Cash Flow"])
        ap = _extract_stmt_val(bs, ["Accounts Payable", "Payables"])
        total_debt = _extract_stmt_val(bs, ["Total Debt"]) or float(info.get("totalDebt") or 0)
        cash = _extract_stmt_val(bs, ["Cash Cash Equivalents And Short Term Investments", "Cash And Cash Equivalents"]) or float(info.get("totalCash") or 0)

        # Histórico de dividendos de 5 anos expurgando picos não recorrentes (> 2.0x mediana) para Bazin limpo
        divs = tk.dividends
        dpa_12m = 0.0
        dpa_5y_recorrente = 0.0
        years_positive_div = 0
        spike_detected = False
        if divs is not None and not divs.empty:
            d_idx = divs.copy()
            d_idx.index = pd.to_datetime(d_idx.index).tz_localize(None)
            now = pd.Timestamp.utcnow().tz_localize(None)
            dpa_12m = float(d_idx[d_idx.index >= (now - pd.Timedelta(days=370))].sum())
            by_yr = d_idx.groupby(d_idx.index.year).sum()
            recent_yrs = [float(by_yr.get(y, 0.0)) for y in range(now.year - 5, now.year)]
            pos_yrs = [v for v in recent_yrs if v > 0]
            years_positive_div = len(pos_yrs)
            if recent_yrs:
                med = float(np.median(pos_yrs)) if pos_yrs else 0.0
                if dpa_12m > med * 2.1 and med > 0:
                    spike_detected = True
                capped = [min(v, med * 1.65) if med > 0 else v for v in recent_yrs]
                dpa_5y_recorrente = float(np.mean(capped))

        ret_map = {
            pd.Timestamp(idx).strftime("%Y-%m-%d"): round(float(val), 6)
            for idx, val in rets.tail(250).items()
        }

        return {
            "ticker": ticker,
            "ok": True,
            "name": info.get("longName") or info.get("shortName") or ticker,
            "sector": info.get("sector") or "Unknown",
            "industry": info.get("industry") or "Unknown",
            "price_yf": round(price, 2),
            "beta": round(float(info.get("beta") or 0.85), 2),
            "shares_out": float(info.get("sharesOutstanding") or 0),
            "eps_trailing": float(info["trailingEps"]) if info.get("trailingEps") is not None else None,
            "bvps": float(info["bookValue"]) if info.get("bookValue") is not None else None,
            "ebit_brl": ebit,
            "ebitda_brl": ebitda,
            "cogs_brl": abs(cogs) if cogs is not None else None,
            "interest_expense_brl": abs(interest_exp) if interest_exp is not None else None,
            "da_brl": abs(da) if da is not None else 0.0,
            "ocf_brl": ocf,
            "capex_brl": abs(capex) if capex is not None else 0.0,
            "chg_wc_brl": chg_wc if chg_wc is not None else 0.0,
            "fcf_stmt_brl": fcf_stmt,
            "accounts_payable_brl": abs(ap) if ap is not None else None,
            "total_debt_brl": total_debt,
            "cash_brl": cash,
            "dpa_12m_brl": round(dpa_12m, 4),
            "dpa_5y_recorrente_brl": round(dpa_5y_recorrente, 4),
            "years_positive_div_5y": years_positive_div,
            "extraordinary_div_spike": spike_detected,
            "vol_1y_pct": round(vol_1y, 2),
            "daily_returns": ret_map,
        }
    except Exception as e:
        return {"ticker": ticker, "ok": False, "error": str(e)[:140]}


def _fetch_yf_b3_etf(etf_meta: Dict[str, Any]) -> Dict[str, Any]:
    tk_code = etf_meta["ticker"]
    try:
        tk = yf.Ticker(f"{tk_code}.SA")
        hist = tk.history(period="1y", timeout=12)
        if hist.empty:
            return {**etf_meta, "ok": False}
        price = float(hist["Close"].iloc[-1])
        price_start = float(hist["Close"].iloc[0])
        ret_1y = ((price / price_start) - 1.0) * 100.0
        rets = hist["Close"].pct_change().dropna()
        vol_1y = float(rets.std() * (252 ** 0.5) * 100.0) if len(rets) > 20 else 18.0
        avg_vol_fin = float((hist["Close"] * hist["Volume"]).tail(40).mean())
        cum = (1.0 + rets).cumprod()
        max_dd = float(((cum / cum.cummax()) - 1.0).min() * 100.0) if not cum.empty else 0.0

        divs = tk.dividends
        d_12m = 0.0
        if divs is not None and not divs.empty:
            d_idx = divs.copy()
            d_idx.index = pd.to_datetime(d_idx.index).tz_localize(None)
            now = pd.Timestamp.utcnow().tz_localize(None)
            d_12m = float(d_idx[d_idx.index >= (now - pd.Timedelta(days=370))].sum())

        ret_map = {
            pd.Timestamp(idx).strftime("%Y-%m-%d"): round(float(val), 6)
            for idx, val in rets.tail(250).items()
        }

        return {
            **etf_meta,
            "ok": True,
            "price_brl": round(price, 2),
            "ret_1y_pct": round(ret_1y, 2),
            "vol_1y_pct": round(vol_1y, 2),
            "max_dd_1y_pct": round(max_dd, 2),
            "avg_daily_liquidity_brl": round(avg_vol_fin, 0),
            "dist_12m_brl": round(d_12m, 4),
            "dist_yield_12m_pct": round((d_12m / price) * 100.0, 2) if price > 0 else 0.0,
            "daily_returns": ret_map,
        }
    except Exception as e:
        return {**etf_meta, "ok": False, "error": str(e)[:120]}


def collect_b3_universe(raw_dir: Path) -> Dict[str, Any]:
    raw_dir.mkdir(parents=True, exist_ok=True)
    fund_tables = fetch_fundamentus_tables()
    brapi_cat = fetch_brapi_public_catalog()

    df_fii = fund_tables["fii"].copy()
    df_fii["Papel"] = df_fii["Papel"].astype(str).str.strip().str.upper()
    fii_map = df_fii.set_index("Papel").to_dict(orient="index")

    df_ac = fund_tables["acoes"].copy()
    df_ac["Papel"] = df_ac["Papel"].astype(str).str.strip().str.upper()
    ac_map = df_ac.set_index("Papel").to_dict(orient="index")

    # Coleta concorrente no yfinance
    fii_yf_res: Dict[str, Any] = {}
    stock_yf_res: Dict[str, Any] = {}
    etf_yf_res: List[Dict[str, Any]] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        f_fiis = {ex.submit(_fetch_yf_b3_fii, tk): tk for tk in FII_CANDIDATE_POOL}
        f_stocks = {ex.submit(_fetch_yf_b3_stock, tk): tk for tk in B3_STOCK_UNIVERSE}
        f_etfs = [ex.submit(_fetch_yf_b3_etf, meta) for meta in B3_ETF_UNIVERSE]

        for f in concurrent.futures.as_completed(f_fiis):
            fii_yf_res[f_fiis[f]] = f.result()
        for f in concurrent.futures.as_completed(f_stocks):
            stock_yf_res[f_stocks[f]] = f.result()
        for f in concurrent.futures.as_completed(f_etfs):
            res = f.result()
            if res.get("ok"):
                etf_yf_res.append(res)

    # Merge FIIs
    fiis_out: List[Dict[str, Any]] = []
    for tk in FII_CANDIDATE_POOL:
        f_row = fii_map.get(tk, {})
        yf_row = fii_yf_res.get(tk, {})
        prof = FII_STRUCTURAL_PROFILES.get(tk, {})
        price = float(yf_row.get("price_yf") or _num_to_float(f_row.get("Cotação")))
        if price <= 0:
            continue
        dy_fund = _pct_to_float(f_row.get("Dividend Yield"))
        dy_yf = float(yf_row.get("dy_12m_yf_pct") or 0.0)
        # Se houver desdobramento recente não ajustado nos proventos do Yahoo (divergência > 3.5 p.p.), prioriza Fundamentus
        if dy_fund > 0 and abs(dy_yf - dy_fund) > 3.5:
            dy_eff = dy_fund
        else:
            dy_eff = dy_yf if 2.0 <= dy_yf <= 18.0 else dy_fund
        fiis_out.append({
            "ticker": tk,
            "segmento_fundamentus": f_row.get("Segmento", prof.get("subsegmento", "Híbrido")),
            "price_brl": round(price, 2),
            "p_vp": round(_num_to_float(f_row.get("P/VP")), 2),
            "dy_12m_pct": round(dy_eff, 2),
            "ffo_yield_pct": round(_pct_to_float(f_row.get("FFO Yield")), 2),
            "cap_rate_nominal_pct": round(_pct_to_float(f_row.get("Cap Rate")), 2),
            "vacancia_media_pct": round(_pct_to_float(f_row.get("Vacância Média")), 2),
            "qtd_imoveis": int(_num_to_float(f_row.get("Qtd de imóveis"))),
            "preco_m2_brl": round(_num_to_float(f_row.get("Preço do m2")), 2),
            "aluguel_m2_brl": round(_num_to_float(f_row.get("Aluguel por m2")), 2),
            "liquidez_diaria_brl": round(_num_to_float(f_row.get("Liquidez")), 0),
            "valor_mercado_mi": round(_num_to_float(f_row.get("Valor de Mercado")) / 1e6, 1),
            "div_monthly_cv": yf_row.get("div_monthly_cv", 0.0),
            "vol_1y_pct": yf_row.get("vol_1y_pct", 10.0),
            "structural": prof,
            "daily_returns": yf_row.get("daily_returns", {}),
        })

    # Merge Ações B3
    stocks_out: List[Dict[str, Any]] = []
    for tk in B3_STOCK_UNIVERSE:
        a_row = ac_map.get(tk, {})
        yf_row = stock_yf_res.get(tk, {})
        if not yf_row.get("ok") and not a_row:
            continue
        price = float(yf_row.get("price_yf") or _num_to_float(a_row.get("Cotação")))
        if price <= 0:
            continue
        stocks_out.append({
            **yf_row,
            "ticker": tk,
            "price_brl": round(price, 2),
            "pl_fund": round(_num_to_float(a_row.get("P/L")), 2),
            "pvp_fund": round(_num_to_float(a_row.get("P/VP")), 2),
            "dy_fund_pct": round(_pct_to_float(a_row.get("Div.Yield")), 2),
            "ev_ebitda_fund": round(_num_to_float(a_row.get("EV/EBITDA")), 2),
            "roic_fund_pct": round(_pct_to_float(a_row.get("ROIC")), 2),
            "roe_fund_pct": round(_pct_to_float(a_row.get("ROE")), 2),
            "mrg_ebit_fund_pct": round(_pct_to_float(a_row.get("Mrg Ebit")), 2),
            "mrg_liq_fund_pct": round(_pct_to_float(a_row.get("Mrg. Líq.")), 2),
            "liq_corrente_fund": round(_num_to_float(a_row.get("Liq. Corr.")), 2),
            "div_liq_patrim_fund": round(_num_to_float(a_row.get("Dív.Líq/ Patrim.")), 2),
            "liq_2m_brl": round(_num_to_float(a_row.get("Liq.2meses")), 0),
            "cresc_rec_5a_pct": round(_pct_to_float(a_row.get("Cresc. Rec.5a")), 2),
            "brapi_sector": brapi_cat.get(tk, {}).get("sector"),
        })

    today_str = dt.date.today().isoformat()
    payload = {
        "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "total_fundamentus_fiis_scanned": int(len(df_fii)),
        "total_fundamentus_stocks_scanned": int(len(df_ac)),
        "fiis": fiis_out,
        "stocks": stocks_out,
        "etfs": sorted(etf_yf_res, key=lambda x: x["ticker"]),
    }

    (raw_dir / f"b3_universe_raw_{today_str}.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return payload
