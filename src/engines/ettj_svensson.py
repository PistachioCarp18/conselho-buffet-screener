"""
Motor Determinístico ETTJ Svensson (Base DU/252), BEIR, NKPC Híbrida e Regra de Taylor Inercial.
Implementa fielmente as equações das KBs de Renda Fixa e Macroeconomia do Conselho Buffet.
"""
from __future__ import annotations

from typing import Any, Dict, List, Tuple
import numpy as np
from scipy.optimize import differential_evolution, minimize


class SvenssonETTJEngine:
    """Parametrização de Svensson (1994) padrão ANBIMA."""

    @staticmethod
    def spot_rate(
        tau: np.ndarray | float,
        beta1: float,
        beta2: float,
        beta3: float,
        beta4: float,
        lambda1: float,
        lambda2: float,
    ) -> np.ndarray:
        t = np.asarray(tau, dtype=float)
        t_safe = np.where(t < 1e-6, 1e-6, t)

        x1 = t_safe / lambda1
        x2 = t_safe / lambda2
        e1 = np.exp(-x1)
        e2 = np.exp(-x2)

        f1 = (1.0 - e1) / x1
        f2 = f1 - e1
        f3 = ((1.0 - e2) / x2) - e2

        r = beta1 + beta2 * f1 + beta3 * f2 + beta4 * f3
        return np.where(t < 1e-6, beta1 + beta2, r)

    @staticmethod
    def anbima_boxplot_filter(maturities: List[float], rates: List[float]) -> Tuple[np.ndarray, np.ndarray]:
        t = np.asarray(maturities, dtype=float)
        y = np.asarray(rates, dtype=float)
        if len(y) < 4:
            return t, y
        q1, q3 = np.percentile(y, [25, 75])
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        mask = (y >= low) & (y <= high)
        if np.sum(mask) >= 3:
            return t[mask], y[mask]
        return t, y

    @classmethod
    def fit_curve(cls, maturities: List[float], rates_pct: List[float]) -> Dict[str, Any]:
        """
        Ajusta os 6 parâmetros de Svensson (em decimal, retornando também % a.a.)
        com Evolução Diferencial + refinamento L-BFGS-B ponderado pelo inverso da duration.
        """
        t_clean, y_pct = cls.anbima_boxplot_filter(maturities, rates_pct)
        y = y_pct / 100.0

        # Peso proporcional a 1 / sqrt(duration) estabilizado para aderir toda a estrutura
        weights = 1.0 / np.clip(t_clean, 0.5, 25.0) ** 0.25
        weights = weights / np.sum(weights)

        def objective(params: np.ndarray) -> float:
            b1, b2, b3, b4, l1, l2 = params
            if abs(l1 - l2) < 0.15:
                return 1e8
            pred = cls.spot_rate(t_clean, b1, b2, b3, b4, l1, l2)
            return float(np.sum(weights * ((y - pred) ** 2)))

        bounds = [
            (0.01, 0.25),    # beta1 (nível assintótico longo)
            (-0.18, 0.18),   # beta2 (inclinação curta)
            (-0.25, 0.25),   # beta3 (corcova 1)
            (-0.25, 0.25),   # beta4 (corcova 2)
            (0.25, 4.50),    # lambda1
            (1.50, 12.00),   # lambda2
        ]

        de_res = differential_evolution(objective, bounds=bounds, seed=42, maxiter=180, tol=1e-7, polish=False)
        res = minimize(objective, de_res.x, bounds=bounds, method="L-BFGS-B")
        b1, b2, b3, b4, l1, l2 = [float(x) for x in res.x]

        rmse_bps = float(np.sqrt(np.mean((y - cls.spot_rate(t_clean, b1, b2, b3, b4, l1, l2)) ** 2)) * 10000.0)

        grid_years = [0.5, 1.0, 2.0, 3.0, 5.0, 7.0, 10.0, 15.0, 20.0]
        grid_rates = [
            round(float(cls.spot_rate(tau, b1, b2, b3, b4, l1, l2)) * 100.0, 4)
            for tau in grid_years
        ]

        y_short = grid_rates[1]   # 1Y
        y_mid = grid_rates[4]     # 5Y
        y_long = grid_rates[6]    # 10Y
        slope_10_1 = y_long - y_short
        if slope_10_1 < -0.40:
            shape = "Invertida (Bear Flattening / Aperto Monetário)"
        elif abs(slope_10_1) <= 0.40:
            shape = "Flat (Transição de Ciclo)"
        elif y_mid > max(y_short, y_long) + 0.25:
            shape = "Corcova no Ventre (Hump Estressado)"
        elif slope_10_1 > 1.25:
            shape = "Steepening Bear (Prêmio Fiscal Longo Elevado)"
        else:
            shape = "Normal Ascendente"

        return {
            "beta1": round(b1, 6),
            "beta2": round(b2, 6),
            "beta3": round(b3, 6),
            "beta4": round(b4, 6),
            "lambda1": round(l1, 4),
            "lambda2": round(l2, 4),
            "rmse_bps": round(rmse_bps, 2),
            "forma_curva": shape,
            "vertices_anos": grid_years,
            "taxas_spot_pct": dict(zip([f"{g:g}Y" for g in grid_years], grid_rates)),
        }


def analyze_macro_and_ettj(macro_raw: Dict[str, Any]) -> Dict[str, Any]:
    sgs = macro_raw["bcb_sgs"]
    focus = macro_raw["bcb_focus"]["expectations"]
    td = macro_raw["tesouro_direto"]
    us_rates = macro_raw["us_rates"]
    us_bls = macro_raw["us_inflation_bls"]

    selic_meta = float(sgs["selic_meta"]["value"])
    ipca_12m = float(sgs["ipca_12m"]["value"])
    usd_brl = float(sgs["usd_brl_ptax"]["value"])

    # 1. Ajuste Svensson Curva Nominal Prefixada (ancorada com Selic no curtíssimo prazo t=0.08a)
    pre_mat = [0.08] + [float(b["maturity_years_du252"]) for b in td["prefixado_bonds"]]
    pre_rates = [selic_meta] + [float(b["taxa_mid_pct"]) for b in td["prefixado_bonds"]]
    svensson_nominal = SvenssonETTJEngine.fit_curve(pre_mat, pre_rates)

    # 2. Ajuste Svensson Curva Real NTN-B (Tesouro IPCA+)
    ipca_mat = [float(b["maturity_years_du252"]) for b in td["ipca_plus_bonds"]]
    ipca_rates = [float(b["taxa_mid_pct"]) for b in td["ipca_plus_bonds"]]
    svensson_real = SvenssonETTJEngine.fit_curve(ipca_mat, ipca_rates)

    # 3. Extração BEIR = [(1 + y_pre) / (1 + y_ntnb)] - 1
    beir: Dict[str, float] = {}
    for k, label in [("2Y", "beir_2a_pct"), ("5Y", "beir_5a_pct"), ("10Y", "beir_10a_pct")]:
        y_nom = svensson_nominal["taxas_spot_pct"][k] / 100.0
        y_real = svensson_real["taxas_spot_pct"][k] / 100.0
        beir[label] = round(((1.0 + y_nom) / (1.0 + y_real) - 1.0) * 100.0, 2)

    ntnb_10y_real = float(svensson_real["taxas_spot_pct"]["10Y"])
    pre_10y_nom = float(svensson_nominal["taxas_spot_pct"]["10Y"])

    # 4. US Rates & Inflation
    us_10y = float(us_rates["us_treasury_curve"].get("10Y") or 4.50)
    us_2y = float(us_rates["us_treasury_curve"].get("2Y") or 4.30)
    fed_effr = float(us_rates["fed_funds_effr"]["effr_pct"])

    sticky_us = us_bls.get("cpi_sticky_services_yoy_pct", {})
    core_us = us_bls.get("cpi_core_yoy_pct", {})
    headline_us = us_bls.get("cpi_headline_yoy_pct", {})
    us_sticky_yoy = float(sticky_us.get("yoy_pct", 3.5))
    us_sticky_ceding = bool(sticky_us.get("ceding_2_cycles", False))

    # 5. Regra de Taylor Inercial (Brasil e EUA)
    # i_t = rho * i_{t-1} + (1 - rho) * [r* + pi_t + alpha*(pi_t - pi*) + beta*y_t]
    rho_br, r_star_br, pi_target_br = 0.75, min(6.0, max(4.5, ntnb_10y_real - 1.0)), 3.0
    taylor_unsmoothed_br = r_star_br + ipca_12m + 1.5 * (ipca_12m - pi_target_br) + 0.5 * 0.5
    taylor_inertial_br = round(rho_br * selic_meta + (1.0 - rho_br) * taylor_unsmoothed_br, 2)

    us_core_yoy = float(core_us.get("yoy_pct", 3.0))
    rho_us, r_star_us, pi_target_us = 0.80, 1.25, 2.0
    taylor_unsmoothed_us = r_star_us + us_core_yoy + 1.5 * (us_core_yoy - pi_target_us) + 0.5 * 0.3
    taylor_inertial_us = round(rho_us * fed_effr + (1.0 - rho_us) * taylor_unsmoothed_us, 2)

    # 6. NKPC Híbrida & Country Risk Premium (CRP)
    next_yr = str(int(macro_raw["fetched_at"][:4]) + 1)
    focus_ipca_next = float(focus.get("IPCA", {}).get(next_yr, 4.0))
    nkpc_dominance = (
        "γ_b (Inercial / Indexado Dominante)"
        if (beir["beir_5a_pct"] > 4.5 or focus_ipca_next > 3.8)
        else "γ_f (Expectacional Ancorado)"
    )
    sticky_status = "Cedendo (2+ ciclos)" if us_sticky_ceding else ("Acelerando" if us_sticky_yoy > 4.0 else "Estável / Viscoso")

    # CRP Brasil derivado do diferencial soberano real (NTN-B 10Y vs TIPS implícito US ~2.1%) ajustado por razão vol equity/bond (~1.25x)
    us_real_10y_proxy = max(1.5, us_10y - 2.35)
    sovereign_real_spread = max(2.2, ntnb_10y_real - us_real_10y_proxy)
    crp_brasil_pct = round(min(6.0, max(3.2, sovereign_real_spread * 0.95)), 2)

    # Custo de Capital Base (CAPM Geograficamente Ajustado)
    erp_mature_pct = 4.60  # Referência Damodaran S&P 500 implied ERP
    ke_base_us_pct = round(us_10y + 1.0 * erp_mature_pct, 2)
    ke_base_br_nominal_pct = round(pre_10y_nom + 1.0 * erp_mature_pct, 2)
    ke_base_br_usd_built_pct = round(us_10y + 1.0 * erp_mature_pct + crp_brasil_pct, 2)

    postura = "Barbell Assimétrico (Qualidade + Renda Real Descontada)" if (ntnb_10y_real >= 6.0 or us_10y >= 4.25) else "Risk-On Seletivo"

    return {
        "snapshot_date": td["base_date"],
        "brasil": {
            "selic_meta_pct": selic_meta,
            "ipca_12m_pct": ipca_12m,
            "usd_brl_ptax": usd_brl,
            "focus_ipca_next_yr_pct": focus_ipca_next,
            "ntnb_10y_real_pct": round(ntnb_10y_real, 2),
            "prefixado_10y_nominal_pct": round(pre_10y_nom, 2),
            "taylor_inercial_selic_pct": taylor_inertial_br,
            "crp_brasil_pct": crp_brasil_pct,
            "ke_base_br_nominal_pct": ke_base_br_nominal_pct,
            "ke_base_br_global_capm_pct": ke_base_br_usd_built_pct,
            "svensson_nominal": svensson_nominal,
            "svensson_real_ntnb": svensson_real,
            "beir": beir,
        },
        "usa": {
            "fed_funds_effr_pct": fed_effr,
            "treasury_2y_pct": us_2y,
            "treasury_10y_pct": us_10y,
            "slope_10y_2y_bps": round((us_10y - us_2y) * 100.0, 1),
            "cpi_headline_yoy_pct": headline_us.get("yoy_pct"),
            "cpi_core_yoy_pct": us_core_yoy,
            "cpi_sticky_services_yoy_pct": us_sticky_yoy,
            "sticky_core_ceding_2_cycles": us_sticky_ceding,
            "taylor_inercial_fed_pct": taylor_inertial_us,
            "erp_mature_pct": erp_mature_pct,
            "ke_base_us_pct": ke_base_us_pct,
        },
        "diretriz_top_down": {
            "regime_macro": "Juro Real Estruturalmente Elevado (Higher for Longer)" if ntnb_10y_real >= 6.0 else "Normalização Monetária",
            "fase_kondratiev": "Transição Inverno de Dívida -> Primavera Tecnológica/Energética (Greenflation)",
            "nkpc_diagnostico": {
                "componente_dominante": nkpc_dominance,
                "sticky_core_status": sticky_status,
                "custo_sacrificio": "Alto" if ntnb_10y_real >= 6.2 else "Moderado",
            },
            "postura_global": postura,
            "fii_min_dy_target_pct": round(ntnb_10y_real + 1.50, 2),
            "fii_distress_alert_dy_pct": round(ntnb_10y_real + 3.50, 2),
            "instrucoes_mesas": (
                f"Com NTN-B 10Y real em IPCA + {ntnb_10y_real:.2f}% e US 10Y em {us_10y:.2f}%, "
                f"exigir DY implícito >= {ntnb_10y_real + 1.50:.2f}% nos FIIs com deságio sobre reposição; "
                "nas Ações B3, vetar CCR < 0,60, Risco Sacado (PMF anômalo) e alavancagem cíclica, priorizando geradoras de caixa com Preço < Teto Bazin/Graham; "
                "nos EUA, exigir Wide/Narrow Moat com Price/FairValue < 1,00 e FCF Payout sustentável líquido de 30% de WHT."
            ),
        },
    }
