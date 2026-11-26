"""
Coletor Determinístico EUA — Ações (NYSE/NASDAQ) & ETFs de Dividendos/Valor (ADR-001).
Fontes 100% Gratuitas:
- SEC EDGAR Official API (sec.gov/files/company_tickers.json + data.sec.gov/api/xbrl/companyfacts/CIK*.json)
- Yahoo Finance (yfinance) para preços em tempo real, histórico de dividendos 5 anos, ETFs e retornos diários.
"""
from __future__ import annotations

import concurrent.futures
import datetime as dt
import json
from pathlib import Path
import time
from typing import Any, Dict, List
import pandas as pd
import requests
import yfinance as yf

UA_SEC = "ConselhoBuffetResearch/1.0 (quant-research@conselhobuffet.org)"

US_STOCK_UNIVERSE = [
    # Dividend Growth & Income Compounders (EUA Dividendos)
    "JNJ", "PG", "KO", "PEP", "ABBV", "MRK", "AMGN", "CVX", "XOM",
    "HD", "ADP", "PAYX", "CSCO", "CMCSA", "MDT", "CL", "LMT", "NVO", "LOW", "MCD", "TROW", "UPS", "BMY",
    # Wide-Moat Compounders & Capital Appreciation (EUA Valorização)
    "MSFT", "AAPL", "GOOGL", "META", "AMZN", "NVDA", "V", "MA", "BRK-B", "UNH", "QCOM", "ADBE", "CRM", "ACN", "BKNG", "SPGI",
    # Candidatos com potenciais armadilhas / alta alavancagem / payout estressado / valuation caro para escrutínio Red Team:
    "COST", "PFE", "VZ", "INTC", "MO", "KHC", "TGT", "TXN", "BLK",
]

US_ETF_UNIVERSE = [
    "SCHD", "VIG", "VYM", "DGRO", "HDV", "VTV", "QUAL", "VOO", "MOAT", "DGRW", "AVUV", "NOBL", "JEPI"
]


def fetch_sec_cik_map() -> Dict[str, int]:
    url = "https://www.sec.gov/files/company_tickers.json"
    resp = requests.get(url, headers={"User-Agent": UA_SEC}, timeout=15)
    resp.raise_for_status()
    raw = resp.json()
    return {str(v["ticker"]).upper(): int(v["cik_str"]) for v in raw.values() if "ticker" in v}


def _latest_annual_fact(us_gaap: Dict[str, Any], tags: List[str]) -> float | None:
    for tag in tags:
        node = us_gaap.get(tag)
        if not node:
            continue
        units = node.get("units", {})
        usd_items = units.get("USD", [])
        if not usd_items:
            continue
        # Filtra 10-K / 20-F anuais (frame CYxxxx sem Q ou fp == FY)
        annual = [
            it for it in usd_items
            if it.get("form") in ("10-K", "20-F")
            and (it.get("fp") == "FY" or (str(it.get("frame", "")).startswith("CY") and "Q" not in str(it.get("frame", ""))))
        ]
        pool = annual if annual else [it for it in usd_items if it.get("form") in ("10-K", "20-F")]
        if pool:
            pool_sorted = sorted(pool, key=lambda x: (x.get("end", ""), x.get("filed", "")))
            return float(pool_sorted[-1]["val"])
    return None


def fetch_sec_company_facts(ticker: str, cik: int) -> Dict[str, Any]:
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
    time.sleep(0.16)  # Respeita rigorosamente o limite oficial SEC de 10 req/s
    try:
        resp = requests.get(url, headers={"User-Agent": UA_SEC}, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        facts = data.get("facts", {})
        taxonomies = list(facts.keys())
        custom_taxonomies = [t for t in taxonomies if t not in ("dei", "us-gaap", "ifrs-full", "srt", "invest")]
        us_gaap = facts.get("us-gaap", {})

        rev = _latest_annual_fact(us_gaap, [
            "RevenueFromContractWithCustomerExcludingAssessedTax",
            "Revenues",
            "SalesRevenueNet",
        ])
        ebit = _latest_annual_fact(us_gaap, ["OperatingIncomeLoss"])
        net_inc = _latest_annual_fact(us_gaap, ["NetIncomeLoss"])
        cogs = _latest_annual_fact(us_gaap, ["CostOfGoodsAndServicesSold", "CostOfRevenue", "CostOfGoodsSold"])
        ap = _latest_annual_fact(us_gaap, ["AccountsPayableCurrent", "AccountsPayableAndAccruedLiabilitiesCurrent"])
        ocf = _latest_annual_fact(us_gaap, ["NetCashProvidedByUsedInOperatingActivities"])
        capex = _latest_annual_fact(us_gaap, [
            "PaymentsToAcquirePropertyPlantAndEquipment",
            "PaymentsToAcquireProductiveAssets",
        ])
        divs = _latest_annual_fact(us_gaap, [
            "PaymentsOfDividendsCommonStock",
            "PaymentsOfDividends",
        ])
        lifo_res = _latest_annual_fact(us_gaap, ["InventoryLIFOReserve"])
        goodwill = _latest_annual_fact(us_gaap, ["Goodwill"])
        assets = _latest_annual_fact(us_gaap, ["Assets"])

        return {
            "ok": True,
            "cik": cik,
            "entity_name": data.get("entityName"),
            "accounting_standard": "IFRS" if ("ifrs-full" in taxonomies and "us-gaap" not in taxonomies) else "US-GAAP",
            "custom_xbrl_namespaces": custom_taxonomies,
            "lifo_reserve_usd": lifo_res,
            "revenue_usd": rev,
            "ebit_usd": ebit,
            "net_income_usd": net_inc,
            "cogs_usd": cogs,
            "accounts_payable_usd": ap,
            "ocf_usd": ocf,
            "capex_usd": abs(capex) if capex is not None else None,
            "dividends_paid_usd": abs(divs) if divs is not None else None,
            "goodwill_to_assets_pct": round((goodwill / assets) * 100.0, 2) if (goodwill and assets and assets > 0) else 0.0,
            "source": url,
        }
    except Exception as e:
        return {"ok": False, "cik": cik, "error": str(e)[:160], "source": url}


def _calc_div_metrics(tk_obj: yf.Ticker, price: float) -> Dict[str, Any]:
    try:
        divs = tk_obj.dividends
        if divs is None or divs.empty or price <= 0:
            return {"dy_12m_pct": 0.0, "dps_12m": 0.0, "div_cagr_5y_pct": 0.0, "years_paying": 0}
        divs_idx = divs.copy()
        divs_idx.index = pd.to_datetime(divs_idx.index).tz_localize(None)
        now = pd.Timestamp.utcnow().tz_localize(None)
        d_12m = float(divs_idx[divs_idx.index >= (now - pd.Timedelta(days=370))].sum())
        by_year = divs_idx.groupby(divs_idx.index.year).sum()
        # Usa anos fechados para CAGR limpo
        closed_years = [y for y in sorted(by_year.index) if y < now.year and by_year[y] > 0]
        cagr_5y = 0.0
        if len(closed_years) >= 5:
            y_end = closed_years[-1]
            y_start = closed_years[-5]
            span = max(1, y_end - y_start)
            cagr_5y = ((float(by_year[y_end]) / float(by_year[y_start])) ** (1.0 / span) - 1.0) * 100.0
        elif len(closed_years) >= 2:
            y_end, y_start = closed_years[-1], closed_years[0]
            span = max(1, y_end - y_start)
            cagr_5y = ((float(by_year[y_end]) / float(by_year[y_start])) ** (1.0 / span) - 1.0) * 100.0
        return {
            "dy_12m_pct": round((d_12m / price) * 100.0, 2),
            "dps_12m": round(d_12m, 4),
            "div_cagr_5y_pct": round(cagr_5y, 2),
            "years_paying": int(len(closed_years)),
        }
    except Exception:
        return {"dy_12m_pct": 0.0, "dps_12m": 0.0, "div_cagr_5y_pct": 0.0, "years_paying": 0}


def _fetch_yf_us_item(ticker: str, is_etf: bool = False) -> Dict[str, Any]:
    try:
        tk = yf.Ticker(ticker)
        hist = tk.history(period="1y", timeout=12)
        if hist.empty:
            return {"ticker": ticker, "ok": False, "error": "Empty price history"}
        price = float(hist["Close"].iloc[-1])
        rets = hist["Close"].pct_change().dropna()
        vol_ann = float(rets.std() * (252 ** 0.5) * 100.0) if len(rets) > 20 else 18.0
        cum = (1.0 + rets).cumprod()
        max_dd_1y = float(((cum / cum.cummax()) - 1.0).min() * 100.0) if not cum.empty else 0.0

        info = tk.info or {}
        div_m = _calc_div_metrics(tk, price)

        # Série diária compacta (últimos 250 pregões) para covariância Ledoit-Wolf
        ret_map = {
            pd.Timestamp(idx).strftime("%Y-%m-%d"): round(float(val), 6)
            for idx, val in rets.tail(250).items()
        }

        if is_etf:
            exp_ratio = info.get("netExpenseRatio")
            if exp_ratio is None:
                exp_ratio = info.get("annualReportExpenseRatio")
            # yfinance netExpenseRatio pode vir como 0.06 (=0.06%) ou 0.0006
            if exp_ratio is not None:
                exp_pct = float(exp_ratio) if float(exp_ratio) > 0.01 else float(exp_ratio) * 100.0
            else:
                exp_pct = None
            return {
                "ticker": ticker,
                "ok": True,
                "name": info.get("longName") or info.get("shortName") or ticker,
                "category": info.get("category") or "US Equity ETF",
                "price_usd": round(price, 2),
                "aum_usd_bi": round(float(info.get("totalAssets") or 0) / 1e9, 2),
                "expense_ratio_pct": round(exp_pct, 3) if exp_pct is not None else None,
                "pe_trailing": round(float(info["trailingPE"]), 2) if info.get("trailingPE") else None,
                "pb_ratio": round(float(info["priceToBook"]), 2) if info.get("priceToBook") else None,
                "beta": round(float(info.get("beta3Year") or info.get("beta") or 0.90), 2),
                "vol_1y_pct": round(vol_ann, 2),
                "max_dd_1y_pct": round(max_dd_1y, 2),
                **div_m,
                "daily_returns": ret_map,
            }

        return {
            "ticker": ticker,
            "ok": True,
            "name": info.get("longName") or info.get("shortName") or ticker,
            "sector": info.get("sector") or "Unknown",
            "industry": info.get("industry") or "Unknown",
            "price_usd": round(price, 2),
            "market_cap_usd_bi": round(float(info.get("marketCap") or 0) / 1e9, 2),
            "shares_out": float(info.get("sharesOutstanding") or 0),
            "beta": round(float(info.get("beta") or 0.85), 2),
            "pe_trailing": round(float(info["trailingPE"]), 2) if info.get("trailingPE") else None,
            "pe_forward": round(float(info["forwardPE"]), 2) if info.get("forwardPE") else None,
            "pb_ratio": round(float(info["priceToBook"]), 2) if info.get("priceToBook") else None,
            "roe_pct": round(float(info["returnOnEquity"]) * 100.0, 2) if info.get("returnOnEquity") else None,
            "revenue_growth_pct": round(float(info["revenueGrowth"]) * 100.0, 2) if info.get("revenueGrowth") is not None else 0.0,
            "earnings_growth_pct": round(float(info["earningsGrowth"]) * 100.0, 2) if info.get("earningsGrowth") is not None else 0.0,
            "operating_margin_pct": round(float(info["operatingMargins"]) * 100.0, 2) if info.get("operatingMargins") else None,
            "gross_margin_pct": round(float(info["grossMargins"]) * 100.0, 2) if info.get("grossMargins") else None,
            "total_debt_usd": float(info.get("totalDebt") or 0),
            "total_cash_usd": float(info.get("totalCash") or 0),
            "ebitda_yf_usd": float(info.get("ebitda") or 0),
            "fcf_yf_usd": float(info.get("freeCashflow") or 0),
            "ocf_yf_usd": float(info.get("operatingCashflow") or 0),
            "vol_1y_pct": round(vol_ann, 2),
            "max_dd_1y_pct": round(max_dd_1y, 2),
            **div_m,
            "daily_returns": ret_map,
        }
    except Exception as e:
        return {"ticker": ticker, "ok": False, "error": str(e)[:160]}


def collect_us_equities_and_etfs(raw_dir: Path) -> Dict[str, Any]:
    raw_dir.mkdir(parents=True, exist_ok=True)
    cik_map = fetch_sec_cik_map()

    # 1. Coleta SEC EDGAR XBRL controlada (<= 6 req/s)
    sec_facts: Dict[str, Any] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        fut_map = {
            ex.submit(fetch_sec_company_facts, tk, cik_map[tk]): tk
            for tk in US_STOCK_UNIVERSE if tk in cik_map
        }
        for f in concurrent.futures.as_completed(fut_map):
            tk = fut_map[f]
            sec_facts[tk] = f.result()

    # 2. Coleta yfinance US Stocks + ETFs
    stocks_yf: Dict[str, Any] = {}
    etfs_yf: Dict[str, Any] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        f_stocks = {ex.submit(_fetch_yf_us_item, tk, False): tk for tk in US_STOCK_UNIVERSE}
        f_etfs = {ex.submit(_fetch_yf_us_item, tk, True): tk for tk in US_ETF_UNIVERSE}
        for f in concurrent.futures.as_completed(f_stocks):
            stocks_yf[f_stocks[f]] = f.result()
        for f in concurrent.futures.as_completed(f_etfs):
            etfs_yf[f_etfs[f]] = f.result()

    merged_stocks: List[Dict[str, Any]] = []
    for tk in US_STOCK_UNIVERSE:
        yf_d = stocks_yf.get(tk, {})
        if not yf_d.get("ok"):
            continue
        yf_d["sec_edgar"] = sec_facts.get(tk, {"ok": False})
        merged_stocks.append(yf_d)

    merged_etfs = [etfs_yf[tk] for tk in US_ETF_UNIVERSE if etfs_yf.get(tk, {}).get("ok")]

    payload = {
        "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "sources": [
            "https://www.sec.gov/files/company_tickers.json",
            "https://data.sec.gov/api/xbrl/companyfacts/",
            "yfinance (NYSE/NASDAQ)",
        ],
        "stocks": merged_stocks,
        "etfs": merged_etfs,
    }

    today_str = dt.date.today().isoformat()
    out_file = raw_dir / f"us_equities_etfs_raw_{today_str}.json"
    out_file.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return payload
