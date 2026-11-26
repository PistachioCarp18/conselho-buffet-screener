"""
Coletor Determinístico Macro Brasil & EUA (100% APIs Públicas Gratuitas - ADR-001).
Fontes:
- BCB SGS REST API (Selic Meta 432, Selic Efetiva 1178, IPCA 12m 13522, PTAX 1, CDI 4389)
- BCB Olinda OData API (Boletim Focus Expectativas Anuais)
- Tesouro Transparente CKAN CSV Oficial (PrecoTaxaTesouroDireto.csv -> NTN-B e Prefixados)
- US Department of the Treasury Official Daily Par Yield Curve CSV
- Federal Reserve Bank of New York Markets API (EFFR / Target Fed Funds)
- Bureau of Labor Statistics (BLS) Public API v1 (CPI Headline, Core CPI, Sticky Services ex-Energy)
"""
from __future__ import annotations

import concurrent.futures
import csv
import datetime as dt
import io
import json
from pathlib import Path
import time
from typing import Any, Dict, List, Tuple
import requests

UA_BROWSER = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)


def _get_json(url: str, session: requests.Session | None = None, timeout: int = 15) -> Any:
    client = session or requests
    last_err: Exception | None = None
    for attempt in range(4):
        try:
            resp = client.get(url, headers={"User-Agent": UA_BROWSER}, timeout=timeout)
            resp.raise_for_status()
            return resp.json()
        except Exception as e:
            last_err = e
            time.sleep(0.6 * (attempt + 1))
    raise RuntimeError(f"Falha ao consultar {url}: {last_err}")


def fetch_bcb_sgs() -> Dict[str, Any]:
    series_map = {
        "selic_meta": 432,
        "selic_efetiva": 1178,
        "ipca_12m": 13522,
        "usd_brl_ptax": 1,
        "cdi_anual": 4389,
    }
    out: Dict[str, Any] = {}
    with requests.Session() as sess:
        for key, code in series_map.items():
            url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados/ultimos/5?formato=json"
            rows = _get_json(url, session=sess, timeout=15)
            latest = rows[-1]
            prev = rows[-2] if len(rows) >= 2 else latest
            out[key] = {
                "sgs_code": code,
                "date": latest["data"],
                "value": float(str(latest["valor"]).replace(",", ".")),
                "prev_value": float(str(prev["valor"]).replace(",", ".")),
                "source": url,
            }
            time.sleep(0.12)
    return out


def fetch_bcb_focus() -> Dict[str, Any]:
    current_year = dt.date.today().year
    next_year = current_year + 1
    url = (
        "https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/"
        "ExpectativasMercadoAnuais?$top=120&$orderby=Data%20desc&$format=json"
    )
    payload = _get_json(url, timeout=15)
    rows = payload.get("value", [])
    summary: Dict[str, Dict[str, float]] = {}
    ref_date = rows[0]["Data"] if rows else None
    for r in rows:
        if ref_date and r.get("Data") != ref_date:
            continue
        ind = r.get("Indicador")
        yr = str(r.get("DataReferencia"))
        if ind in ("IPCA", "Selic", "PIB Total", "Câmbio") and yr in (str(current_year), str(next_year), str(next_year + 1)):
            med = r.get("Mediana")
            if med is not None:
                summary.setdefault(ind, {})[yr] = round(float(med), 4)
    return {"reference_date": ref_date, "expectations": summary, "source": url}


def fetch_tesouro_direto_curves() -> Dict[str, Any]:
    """
    Baixa o CSV oficial CKAN do Tesouro Transparente e extrai a última Data Base disponível
    para construir os vértices reais de NTN-B (Tesouro IPCA+) e Prefixados (LTN/NTN-F).
    """
    url = (
        "https://www.tesourotransparente.gov.br/ckan/dataset/"
        "df56aa42-484a-4a59-8184-7676580c81e3/resource/"
        "796d2059-14e9-44e3-80c9-2d9e30b405c1/download/PrecoTaxaTesouroDireto.csv"
    )
    resp = requests.get(url, headers={"User-Agent": UA_BROWSER}, timeout=45)
    resp.raise_for_status()
    text = resp.content.decode("latin-1", errors="replace")

    reader = csv.DictReader(io.StringIO(text), delimiter=";")
    max_base_dt: dt.date | None = None
    by_date: Dict[dt.date, List[Dict[str, Any]]] = {}

    # Apenas anos recentes (>= 2025) para performance instantânea
    for row in reader:
        db_str = (row.get("Data Base") or "").strip()
        if len(db_str) != 10 or not db_str.endswith(("2025", "2026", "2027")):
            continue
        try:
            d_base = dt.datetime.strptime(db_str, "%d/%m/%Y").date()
            d_venc = dt.datetime.strptime(row["Data Vencimento"].strip(), "%d/%m/%Y").date()
            taxa_compra = float(row["Taxa Compra Manha"].replace(",", "."))
            taxa_venda = float(row["Taxa Venda Manha"].replace(",", "."))
            pu_base = float(row["PU Base Manha"].replace(",", "."))
        except Exception:
            continue

        if max_base_dt is None or d_base > max_base_dt:
            max_base_dt = d_base

        # Mantém apenas datas próximas ao topo para não consumir RAM
        if max_base_dt and (max_base_dt - d_base).days <= 10:
            by_date.setdefault(d_base, []).append(
                {
                    "tipo": row["Tipo Titulo"].strip(),
                    "vencimento": d_venc.isoformat(),
                    "maturity_years_du252": round(max(0.10, (d_venc - d_base).days * (252.0 / 365.25) / 252.0), 4),
                    "taxa_compra_pct": taxa_compra,
                    "taxa_venda_pct": taxa_venda,
                    "taxa_mid_pct": round((taxa_compra + taxa_venda) / 2.0, 4),
                    "pu_base": pu_base,
                }
            )

    if max_base_dt is None:
        raise RuntimeError("Não foi possível extrair cotações recentes do Tesouro Transparente CSV.")

    latest_bonds = sorted(by_date[max_base_dt], key=lambda x: (x["tipo"], x["vencimento"]))
    ipca_bonds = [b for b in latest_bonds if "IPCA+" in b["tipo"] and b["taxa_mid_pct"] > 0]
    pre_bonds = [b for b in latest_bonds if "Prefixado" in b["tipo"] and b["taxa_mid_pct"] > 0]

    return {
        "base_date": max_base_dt.isoformat(),
        "total_bonds_on_date": len(latest_bonds),
        "ipca_plus_bonds": ipca_bonds,
        "prefixado_bonds": pre_bonds,
        "all_bonds": latest_bonds,
        "source": url,
    }


def fetch_us_treasury_and_fed() -> Dict[str, Any]:
    year = dt.date.today().year
    url_tsy = (
        "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/"
        f"daily-treasury-rates.csv/{year}/all?type=daily_treasury_yield_curve"
        f"&field_tdr_date_value={year}&page&_format=csv"
    )
    resp_tsy = requests.get(url_tsy, headers={"User-Agent": UA_BROWSER}, timeout=15)
    resp_tsy.raise_for_status()
    rows_tsy = list(csv.DictReader(io.StringIO(resp_tsy.text)))
    latest_tsy = rows_tsy[0] if rows_tsy else {}

    def _f(col: str) -> float | None:
        val = latest_tsy.get(col)
        try:
            return float(val) if val not in (None, "", "N/A") else None
        except Exception:
            return None

    tsy_curve = {
        "date": latest_tsy.get("Date"),
        "1M": _f("1 Mo"),
        "3M": _f("3 Mo"),
        "6M": _f("6 Mo"),
        "1Y": _f("1 Yr"),
        "2Y": _f("2 Yr"),
        "5Y": _f("5 Yr"),
        "10Y": _f("10 Yr"),
        "20Y": _f("20 Yr"),
        "30Y": _f("30 Yr"),
        "source": url_tsy,
    }

    url_effr = "https://markets.newyorkfed.org/api/rates/unsecured/effr/last/3.json"
    effr_json = _get_json(url_effr, timeout=12)
    ref_rates = effr_json.get("refRates", [{}])
    latest_effr = ref_rates[0] if ref_rates else {}

    return {
        "us_treasury_curve": tsy_curve,
        "fed_funds_effr": {
            "date": latest_effr.get("effectiveDate"),
            "effr_pct": float(latest_effr.get("percentRate", 4.0)),
            "target_low_pct": float(latest_effr.get("targetRateFrom", 3.75)),
            "target_high_pct": float(latest_effr.get("targetRateTo", 4.00)),
            "source": url_effr,
        },
    }


def fetch_us_bls_inflation() -> Dict[str, Any]:
    """
    Consulta BLS Public API v1 (zero API key) para:
    - CUUR0000SA0: CPI-U All Items (Headline)
    - CUUR0000SA0L1E: Core CPI ex-Food & Energy
    - CUUR0000SASLE: Services less Energy Services (Proxy Sticky Core da NKPC)
    """
    url = "https://api.bls.gov/publicAPI/v1/timeseries/data/"
    end_year = dt.date.today().year
    start_year = end_year - 2
    payload = {
        "seriesid": ["CUUR0000SA0", "CUUR0000SA0L1E", "CUUR0000SASLE"],
        "startyear": str(start_year),
        "endyear": str(end_year),
    }
    resp = requests.post(url, json=payload, headers={"User-Agent": UA_BROWSER}, timeout=15)
    resp.raise_for_status()
    data = resp.json()

    name_map = {
        "CUUR0000SA0": "cpi_headline_yoy_pct",
        "CUUR0000SA0L1E": "cpi_core_yoy_pct",
        "CUUR0000SASLE": "cpi_sticky_services_yoy_pct",
    }
    metrics: Dict[str, Any] = {"source": url}

    def _valid_float(v: Any) -> float | None:
        try:
            return float(str(v).strip())
        except Exception:
            return None

    for s in data.get("Results", {}).get("series", []):
        sid = s.get("seriesID")
        raw_pts = [
            p for p in s.get("data", [])
            if str(p.get("period", "")).startswith("M")
            and p.get("period") != "M13"
            and _valid_float(p.get("value")) is not None
        ]
        # Indexa por (ano, mes_num) para calcular YoY exato ou sobre mês adjacente se houver lacuna '-'
        by_ym = {
            (int(p["year"]), int(str(p["period"])[1:])): float(p["value"])
            for p in raw_pts
        }
        sorted_ym = sorted(by_ym.keys(), reverse=True)
        yoy_series: List[Tuple[str, float]] = []
        for (yr, mo) in sorted_ym[:6]:
            v_cur = by_ym[(yr, mo)]
            v_prev = by_ym.get((yr - 1, mo)) or by_ym.get((yr - 1, max(1, mo - 1))) or by_ym.get((yr - 1, min(12, mo + 1)))
            if v_prev and v_prev > 0:
                yoy_series.append((f"{yr}-M{mo:02d}", round((v_cur / v_prev - 1.0) * 100.0, 2)))

        if len(yoy_series) >= 3:
            yoy_now = yoy_series[0][1]
            yoy_m1 = yoy_series[1][1]
            yoy_m2 = yoy_series[2][1]
            key = name_map.get(sid, sid)
            metrics[key] = {
                "latest_period": yoy_series[0][0],
                "yoy_pct": yoy_now,
                "prev_1m_yoy_pct": yoy_m1,
                "prev_2m_yoy_pct": yoy_m2,
                "ceding_2_cycles": bool(yoy_now < yoy_m1 and yoy_m1 <= yoy_m2),
            }
    return metrics


def collect_all_macro(raw_dir: Path) -> Dict[str, Any]:
    raw_dir.mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        f_bcb = ex.submit(fetch_bcb_sgs)
        f_focus = ex.submit(fetch_bcb_focus)
        f_td = ex.submit(fetch_tesouro_direto_curves)
        f_us_rates = ex.submit(fetch_us_treasury_and_fed)
        f_us_cpi = ex.submit(fetch_us_bls_inflation)

        bundle = {
            "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "bcb_sgs": f_bcb.result(),
            "bcb_focus": f_focus.result(),
            "tesouro_direto": f_td.result(),
            "us_rates": f_us_rates.result(),
            "us_inflation_bls": f_us_cpi.result(),
        }

    today_str = dt.date.today().isoformat()
    out_file = raw_dir / f"macro_raw_{today_str}.json"
    out_file.write_text(json.dumps(bundle, indent=2, ensure_ascii=False), encoding="utf-8")
    return bundle
