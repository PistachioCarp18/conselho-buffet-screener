"""
Orquestrador Determinístico Ponta a Ponta — Workflow `full-market-sweep.yaml` (ADR-001).
Executa:
1. Coleta em tempo real nas APIs públicas gratuitas (Macro BR/US, B3 FIIs/Ações/ETFs, SEC EDGAR XBRL + US Stocks/ETFs)
2. Ajuste da ETTJ de Svensson (DU/252), BEIR, NKPC Híbrida e Regra de Taylor Inercial
3. Varredura Fundamentalista + Auditoria Forense Red Team nas 3 Frentes
4. Consolidação CIO (Ledoit-Wolf Shrinkage, Black-Litterman, Euler RRC, CVaR t-Student v=4, Teste de Sangue)
5. Persistência do JSON processado, Nota Obsidian no Segundo Cérebro, Planilha Excel (.xlsx) e Site HTML Interativo
"""
from __future__ import annotations

import copy
import datetime as dt
import json
from pathlib import Path
import sys
from typing import Any, Dict

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.collectors.macro_collector import collect_all_macro
from src.collectors.b3_collector import collect_b3_universe
from src.collectors.us_collector import collect_us_equities_and_etfs
from src.engines.ettj_svensson import analyze_macro_and_ettj
from src.engines.valuation_and_forensics import (
    screen_and_audit_fiis_br,
    screen_and_audit_b3_equities_etfs,
    screen_and_audit_us_equities_etfs,
)
from src.engines.cio_portfolio_engine import consolidate_cio_portfolio
from src.exporters.export_markdown_xlsx import build_obsidian_markdown, export_excel_workbook
from src.exporters.export_html_site import export_html_portal
from src.exporters.export_site_data import export_site_data_js

SEGUNDO_CEREBRO_DIR = Path(r"G:\Meu Drive\Segundo Cérebro\20-Projetos\Conselho-Buffet")


def _strip_daily_returns(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {k: _strip_daily_returns(v) for k, v in obj.items() if k != "daily_returns"}
    if isinstance(obj, list):
        return [_strip_daily_returns(v) for v in obj]
    return obj


def main() -> Dict[str, Any]:
    raw_dir = PROJECT_ROOT / "data" / "raw"
    proc_dir = PROJECT_ROOT / "data" / "processed"
    rep_dir = PROJECT_ROOT / "reports"
    proc_dir.mkdir(parents=True, exist_ok=True)
    rep_dir.mkdir(parents=True, exist_ok=True)

    use_cache = "--use-cache" in sys.argv
    run_date = dt.date.today().isoformat()
    macro_cache = raw_dir / f"macro_raw_{run_date}.json"
    b3_cache = raw_dir / f"b3_universe_raw_{run_date}.json"
    us_cache = raw_dir / f"us_equities_etfs_raw_{run_date}.json"

    print(f"[1/5] Coletando Macro Brasil & EUA (BCB, Tesouro, US Treasury, NY Fed, BLS)...")
    if use_cache and macro_cache.exists():
        macro_raw = json.loads(macro_cache.read_text(encoding="utf-8"))
    else:
        try:
            macro_raw = collect_all_macro(raw_dir)
        except Exception as e:
            if macro_cache.exists():
                print(f"      -> Aviso: BCB/Macro oscilou ({str(e)[:90]}); usando snapshot vivo de hoje ({macro_cache.name}).")
                macro_raw = json.loads(macro_cache.read_text(encoding="utf-8"))
            else:
                raise
    macro_ettj = analyze_macro_and_ettj(macro_raw)
    print(f"      -> NTN-B 10Y Real: IPCA + {macro_ettj['brasil']['ntnb_10y_real_pct']}% | US 10Y: {macro_ettj['usa']['treasury_10y_pct']}%")

    print("[2/5] Coletando Universo B3 (Fundamentus 576+ FIIs & 998+ Acoes + brapi + yfinance .SA)...")
    b3_raw = json.loads(b3_cache.read_text(encoding="utf-8")) if (use_cache and b3_cache.exists()) else collect_b3_universe(raw_dir)

    print("[3/5] Coletando Universo EUA (SEC EDGAR Official XBRL 10-K + yfinance Stocks & ETFs)...")
    us_raw = json.loads(us_cache.read_text(encoding="utf-8")) if (use_cache and us_cache.exists()) else collect_us_equities_and_etfs(raw_dir)

    print("[4/5] Executando Valuation Deterministico & Auditoria Forense Red Team nas 3 Frentes...")
    fiis_res = screen_and_audit_fiis_br(b3_raw["fiis"], macro_ettj)
    b3_res = screen_and_audit_b3_equities_etfs(b3_raw["stocks"], b3_raw["etfs"], macro_ettj)
    us_res = screen_and_audit_us_equities_etfs(us_raw, macro_ettj)

    cio_verdict = consolidate_cio_portfolio(macro_ettj, fiis_res, b3_res, us_res)

    us_curve_clean = {
        k: v for k, v in macro_raw["us_rates"]["us_treasury_curve"].items()
        if k not in ("date", "source") and v is not None
    }

    full_dossier: Dict[str, Any] = {
        "run_date": run_date,
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scan_counts": {
            "fiis_scanned": b3_raw["total_fundamentus_fiis_scanned"],
            "b3_stocks_scanned": b3_raw["total_fundamentus_stocks_scanned"],
            "us_stocks_audited_sec": len(us_raw["stocks"]),
            "us_etfs_audited": len(us_raw["etfs"]),
        },
        "raw_us_curve": us_curve_clean,
        "macro_ettj": macro_ettj,
        "fiis_br": _strip_daily_returns(copy.deepcopy(fiis_res)),
        "equities_etfs_br": _strip_daily_returns(copy.deepcopy(b3_res)),
        "equities_etfs_us": _strip_daily_returns(copy.deepcopy(us_res)),
        "cio_verdict": cio_verdict,
    }

    proc_json = proc_dir / f"full_sweep_consolidated_{run_date}.json"
    proc_json.write_text(json.dumps(full_dossier, indent=2, ensure_ascii=False), encoding="utf-8")

    print("[5/5] Exportando Markdown Obsidian, Planilha Excel (.xlsx) e Site HTML Interativo...")
    md_text = build_obsidian_markdown(full_dossier)

    local_md = rep_dir / f"Varredura-Conselho-Buffet-{run_date}.md"
    local_md.write_text(md_text, encoding="utf-8")

    vault_md = SEGUNDO_CEREBRO_DIR / f"Varredura-Conselho-Buffet-{run_date}.md"
    if SEGUNDO_CEREBRO_DIR.exists():
        vault_md.write_text(md_text, encoding="utf-8")

    local_xlsx = rep_dir / f"Varredura-Conselho-Buffet-{run_date}.xlsx"
    export_excel_workbook(full_dossier, local_xlsx)
    if SEGUNDO_CEREBRO_DIR.exists():
        export_excel_workbook(full_dossier, SEGUNDO_CEREBRO_DIR / f"Varredura-Conselho-Buffet-{run_date}.xlsx")

    local_html = rep_dir / f"Varredura-Conselho-Buffet-{run_date}.html"
    index_html = rep_dir / "index.html"
    export_html_portal(full_dossier, local_html, index_html=index_html)

    site_data_js = PROJECT_ROOT / "site" / "data" / "sweep.js"
    export_site_data_js(full_dossier, site_data_js)

    print("=================================================================")
    print(f"VEREDITO CIO: {cio_verdict['VEREDITO']}")
    print(f"- Top 7 FIIs BR: {len(fiis_res['selected'])} ({fiis_res['approved_count']} aprov.)")
    print(f"- Top 7 Acoes BR Div: {len(b3_res['selected_div'])} ({b3_res['approved_div_count']} aprov.) | Valor: {len(b3_res['selected_growth'])} ({b3_res['approved_growth_count']} aprov.) | ETFs BR: {len(b3_res['selected_etfs'])}")
    print(f"- Top 7 Acoes EUA Div: {len(us_res['selected_div'])} ({us_res['approved_div_count']} aprov.) | Valor: {len(us_res['selected_growth'])} ({us_res['approved_growth_count']} aprov.) | ETFs EUA: {len(us_res['selected_etfs'])}")
    print(f"- Site Data JS: {site_data_js}")
    print(f"- Excel XLSX:   {local_xlsx}")
    print(f"- Obsidian MD:  {vault_md}")
    print("=================================================================")
    return full_dossier


if __name__ == "__main__":
    main()
