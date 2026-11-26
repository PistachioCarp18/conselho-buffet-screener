"""
FASE 3 — Smoke Tests & Testes Unitários Determinísticos (ADR-001 + Conectores Gratuitos).
"""
from __future__ import annotations

from pathlib import Path
import sys
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.collectors.macro_collector import fetch_bcb_sgs, fetch_us_treasury_and_fed
from src.collectors.us_collector import fetch_sec_cik_map
from src.engines.ettj_svensson import SvenssonETTJEngine
from src.engines.cio_portfolio_engine import ledoit_wolf_constant_corr, euler_risk_decomposition


def test_svensson_curve_fit_accuracy():
    maturities = [0.5, 1.0, 2.0, 5.0, 10.0, 15.0]
    true_rates = [6.30, 6.45, 6.60, 6.75, 6.82, 6.85]
    fitted = SvenssonETTJEngine.fit_curve(maturities, true_rates)
    assert fitted["rmse_bps"] < 15.0
    assert 5.5 < fitted["taxas_spot_pct"]["10Y"] < 7.5


def test_ledoit_wolf_and_euler_homogeneity():
    rng = np.random.default_rng(42)
    df = pd.DataFrame(rng.normal(0.0004, 0.012, size=(180, 6)), columns=[f"A{i}" for i in range(6)])
    shrunk_cov, alpha, _ = ledoit_wolf_constant_corr(df)
    assert 0.05 <= alpha <= 0.65
    eigvals = np.linalg.eigvalsh(shrunk_cov)
    assert np.all(eigvals > 0)

    w = np.ones(6) / 6.0
    vol, _, acr, rrc = euler_risk_decomposition(w, shrunk_cov)
    # Teorema de Euler: soma das contribuições absolutas = volatilidade total; soma das relativas = 1.0
    assert abs(np.sum(acr) - vol) < 1e-8
    assert abs(np.sum(rrc) - 1.0) < 1e-8


def test_live_free_api_smoke_pings():
    sgs = fetch_bcb_sgs()
    assert sgs["selic_meta"]["value"] > 0
    assert sgs["usd_brl_ptax"]["value"] > 2.0

    us_rates = fetch_us_treasury_and_fed()
    assert us_rates["us_treasury_curve"]["10Y"] > 0
    assert us_rates["fed_funds_effr"]["effr_pct"] > 0

    cik_map = fetch_sec_cik_map()
    assert cik_map.get("JNJ") == 200406
    assert "MSFT" in cik_map
