// Gerado deterministicamente por src/exporters/export_site_data.py (ADR-001)
window.SWEEP_DATA = {
  "run_date": "2026-11-26",
  "generated_at_utc": "2026-11-26T19:42:27Z",
  "ptax": 5.8825,
  "macro": {
    "selic": 13.75,
    "ipca_12m": 4.63,
    "ntnb_10y_real": 7.73,
    "pre_10y": 15.44,
    "beir": {
      "2Y": 7.2,
      "5Y": 7.08,
      "10Y": 7.15
    },
    "us10y": 4.85,
    "us2y": 4.61,
    "effr": 3.88,
    "core_cpi": 2.76,
    "sticky_cpi": 3.46,
    "crp_br": 4.97,
    "taylor_br": 13.64,
    "taylor_us": 4.16,
    "svensson": {
      "labels": [
        "0.5Y",
        "1Y",
        "2Y",
        "3Y",
        "5Y",
        "7Y",
        "10Y",
        "15Y",
        "20Y"
      ],
      "nominal": [
        14.0824,
        14.4762,
        14.9874,
        15.2666,
        15.4889,
        15.5229,
        15.4352,
        15.0599,
        14.4815
      ],
      "real": [
        2.6404,
        5.6605,
        7.2637,
        7.6736,
        7.8494,
        7.8245,
        7.7328,
        7.6291,
        7.6135
      ]
    },
    "us_curve": {
      "labels": [
        "1M",
        "3M",
        "6M",
        "1Y",
        "2Y",
        "5Y",
        "10Y",
        "20Y",
        "30Y"
      ],
      "values": [
        4.27,
        4.34,
        4.44,
        4.56,
        4.61,
        4.65,
        4.85,
        5.28,
        5.24
      ]
    },
    "regime": "Juro Real Estruturalmente Elevado (Higher for Longer)",
    "postura": "Barbell Assimétrico (Qualidade + Renda Real Descontada)"
  },
  "cio": {
    "veredito": "APROVADO PARA DELIBERAÇÃO HITL",
    "scqa": {
      "s": "O ambiente macroeconômico combina taxa real longa brasileira elevada (NTN-B 10Y em IPCA + 7.73% a.a.) e Treasury de 10 anos nos EUA em 4.85% a.a., impondo custo de oportunidade rigoroso para ativos reais e ações.",
      "c": "Múltiplos ópticos baixos na B3 e yields nominais altos escondem armadilhas severas: 86 candidatos foram reprovados pelo Red Team Forense por conversão insuficiente de caixa (CCR < 0,60), anomalias de prazo a fornecedores (Risco Sacado), CRIs high-yield com LTV/ICSD deteriorados, obsolescência física imobiliária ou ausência de margem de segurança nos EUA.",
      "q": "Como construir uma seleção de longo prazo em FIIs B3, Ações/ETFs B3 e Ações/ETFs EUA que entregue dividendos consistentes crescentes com margem de segurança real, respeitando o teto de Underwater Duration <= 24 meses?",
      "a": "APROVADO PARA DELIBERAÇÃO HITL: Seleção de 45 ativos aprovados (34% FIIs BR Tijolo AAA + Papel High Grade, 33% Ações/ETFs B3 geradoras de caixa abaixo do Teto Bazin/Graham, e 33% Compounders/ETFs EUA com Economic Moat e P/FV < 1,00), entregando DY líquido ponderado de 6.99% a.a., volatilidade controlada de 10.38% a.a. e tempo estimado de recuperação em estresse extremo (p1%) de 10 meses."
    },
    "risk": {
      "vol": 10.38,
      "dy": 6.99,
      "cvar99": 14.99,
      "dd_p1": 8.0,
      "underwater_m": 10,
      "underwater_limit_m": 24,
      "alpha_lw": 0.6,
      "blood_test_ok": true
    },
    "fronts": [
      {
        "label": "FIIs Brasil (Tijolo + Papel)",
        "weight": 25.0,
        "rrc": 18.04
      },
      {
        "label": "Ações & ETFs Brasil (B3)",
        "weight": 37.0,
        "rrc": 48.21
      },
      {
        "label": "Ações & ETFs EUA (USD)",
        "weight": 38.0,
        "rrc": 33.78
      }
    ],
    "allocation": [
      {
        "ticker": "TRXF11",
        "category_id": "fii",
        "category_label": "FIIs Brasil",
        "currency": "BRL",
        "weight": 7.5,
        "rrc": 6.57,
        "dy_net": 20.78,
        "price": 54.77
      },
      {
        "ticker": "RBRR11",
        "category_id": "fii",
        "category_label": "FIIs Brasil",
        "currency": "BRL",
        "weight": 4.45,
        "rrc": 3.39,
        "dy_net": 15.48,
        "price": 63.0
      },
      {
        "ticker": "CPTS11",
        "category_id": "fii",
        "category_label": "FIIs Brasil",
        "currency": "BRL",
        "weight": 6.94,
        "rrc": 4.67,
        "dy_net": 16.17,
        "price": 6.68
      },
      {
        "ticker": "HGBS11",
        "category_id": "fii",
        "category_label": "FIIs Brasil",
        "currency": "BRL",
        "weight": 1.66,
        "rrc": 0.89,
        "dy_net": 11.91,
        "price": 16.7
      },
      {
        "ticker": "HGCR11",
        "category_id": "fii",
        "category_label": "FIIs Brasil",
        "currency": "BRL",
        "weight": 2.85,
        "rrc": 1.68,
        "dy_net": 13.37,
        "price": 87.53
      },
      {
        "ticker": "BRCO11",
        "category_id": "fii",
        "category_label": "FIIs Brasil",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 0.44,
        "dy_net": 10.37,
        "price": 106.43
      },
      {
        "ticker": "ALZR11",
        "category_id": "fii",
        "category_label": "FIIs Brasil",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 0.4,
        "dy_net": 10.53,
        "price": 9.56
      },
      {
        "ticker": "LEVE3",
        "category_id": "br_div",
        "category_label": "Ações BR Dividendos",
        "currency": "BRL",
        "weight": 1.32,
        "rrc": 1.73,
        "dy_net": 9.15,
        "price": 31.98
      },
      {
        "ticker": "POMO4",
        "category_id": "br_div",
        "category_label": "Ações BR Dividendos",
        "currency": "BRL",
        "weight": 1.33,
        "rrc": 2.25,
        "dy_net": 7.75,
        "price": 3.53
      },
      {
        "ticker": "BBAS3",
        "category_id": "br_div",
        "category_label": "Ações BR Dividendos",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.6,
        "dy_net": 10.81,
        "price": 15.69
      },
      {
        "ticker": "BRSR6",
        "category_id": "br_div",
        "category_label": "Ações BR Dividendos",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.43,
        "dy_net": 8.31,
        "price": 13.06
      },
      {
        "ticker": "TAEE11",
        "category_id": "br_div",
        "category_label": "Ações BR Dividendos",
        "currency": "BRL",
        "weight": 1.46,
        "rrc": 1.64,
        "dy_net": 9.16,
        "price": 41.56
      },
      {
        "ticker": "SANB11",
        "category_id": "br_div",
        "category_label": "Ações BR Dividendos",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.06,
        "dy_net": 7.38,
        "price": 27.73
      },
      {
        "ticker": "BBDC4",
        "category_id": "br_div",
        "category_label": "Ações BR Dividendos",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.45,
        "dy_net": 6.84,
        "price": 15.23
      },
      {
        "ticker": "PSSA3",
        "category_id": "br_growth",
        "category_label": "Ações BR Valorização",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 0.86,
        "dy_net": 3.27,
        "price": 42.98
      },
      {
        "ticker": "ABCB4",
        "category_id": "br_growth",
        "category_label": "Ações BR Valorização",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.2,
        "dy_net": 6.19,
        "price": 23.95
      },
      {
        "ticker": "CPFE3",
        "category_id": "br_growth",
        "category_label": "Ações BR Valorização",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.09,
        "dy_net": 4.36,
        "price": 45.1
      },
      {
        "ticker": "SAPR11",
        "category_id": "br_growth",
        "category_label": "Ações BR Valorização",
        "currency": "BRL",
        "weight": 7.5,
        "rrc": 18.1,
        "dy_net": 4.25,
        "price": 35.57
      },
      {
        "ticker": "ITSA4",
        "category_id": "br_growth",
        "category_label": "Ações BR Valorização",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.14,
        "dy_net": 4.1,
        "price": 13.74
      },
      {
        "ticker": "IVVB11",
        "category_id": "etf_br",
        "category_label": "ETFs Brasil (B3)",
        "currency": "BRL",
        "weight": 7.5,
        "rrc": 3.4,
        "dy_net": 5.0,
        "price": 469.74
      },
      {
        "ticker": "BOVA11",
        "category_id": "etf_br",
        "category_label": "ETFs Brasil (B3)",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 0.97,
        "dy_net": 5.0,
        "price": 171.05
      },
      {
        "ticker": "B5P211",
        "category_id": "etf_br",
        "category_label": "ETFs Brasil (B3)",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.14,
        "dy_net": 5.0,
        "price": 115.25
      },
      {
        "ticker": "SPXI11",
        "category_id": "etf_br",
        "category_label": "ETFs Brasil (B3)",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.95,
        "dy_net": 5.0,
        "price": 57.14
      },
      {
        "ticker": "IMAB11",
        "category_id": "etf_br",
        "category_label": "ETFs Brasil (B3)",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 1.05,
        "dy_net": 5.0,
        "price": 119.86
      },
      {
        "ticker": "NASD11",
        "category_id": "etf_br",
        "category_label": "ETFs Brasil (B3)",
        "currency": "BRL",
        "weight": 7.5,
        "rrc": 5.24,
        "dy_net": 5.0,
        "price": 21.08
      },
      {
        "ticker": "DIVO11",
        "category_id": "etf_br",
        "category_label": "ETFs Brasil (B3)",
        "currency": "BRL",
        "weight": 0.8,
        "rrc": 0.91,
        "dy_net": 5.0,
        "price": 124.91
      },
      {
        "ticker": "NVO",
        "category_id": "us_div",
        "category_label": "Ações EUA Dividendos",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 1.26,
        "dy_net": 3.17,
        "price": 40.97
      },
      {
        "ticker": "BMY",
        "category_id": "us_div",
        "category_label": "Ações EUA Dividendos",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 0.76,
        "dy_net": 2.86,
        "price": 61.56
      },
      {
        "ticker": "CMCSA",
        "category_id": "us_div",
        "category_label": "Ações EUA Dividendos",
        "currency": "USD",
        "weight": 7.5,
        "rrc": 11.91,
        "dy_net": 3.59,
        "price": 25.73
      },
      {
        "ticker": "ADP",
        "category_id": "us_div",
        "category_label": "Ações EUA Dividendos",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 0.74,
        "dy_net": 1.5,
        "price": 316.72
      },
      {
        "ticker": "PAYX",
        "category_id": "us_div",
        "category_label": "Ações EUA Dividendos",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 0.83,
        "dy_net": 2.74,
        "price": 118.49
      },
      {
        "ticker": "LMT",
        "category_id": "us_div",
        "category_label": "Ações EUA Dividendos",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 0.75,
        "dy_net": 1.61,
        "price": 599.24
      },
      {
        "ticker": "CL",
        "category_id": "us_div",
        "category_label": "Ações EUA Dividendos",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 0.68,
        "dy_net": 1.48,
        "price": 99.66
      },
      {
        "ticker": "MA",
        "category_id": "us_growth",
        "category_label": "Ações EUA Valorização",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 0.65,
        "dy_net": 0.37,
        "price": 659.97
      },
      {
        "ticker": "V",
        "category_id": "us_growth",
        "category_label": "Ações EUA Valorização",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 0.64,
        "dy_net": 0.46,
        "price": 424.39
      },
      {
        "ticker": "TROW",
        "category_id": "us_growth",
        "category_label": "Ações EUA Valorização",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 0.76,
        "dy_net": 3.49,
        "price": 103.55
      },
      {
        "ticker": "XOM",
        "category_id": "us_growth",
        "category_label": "Ações EUA Valorização",
        "currency": "USD",
        "weight": 4.51,
        "rrc": 3.96,
        "dy_net": 1.84,
        "price": 158.08
      },
      {
        "ticker": "CVX",
        "category_id": "us_growth",
        "category_label": "Ações EUA Valorização",
        "currency": "USD",
        "weight": 4.47,
        "rrc": 3.72,
        "dy_net": 2.37,
        "price": 210.95
      },
      {
        "ticker": "SCHD",
        "category_id": "etf_us",
        "category_label": "ETFs EUA",
        "currency": "USD",
        "weight": 1.66,
        "rrc": 0.88,
        "dy_net": 2.09,
        "price": 35.29
      },
      {
        "ticker": "VIG",
        "category_id": "etf_us",
        "category_label": "ETFs EUA",
        "currency": "USD",
        "weight": 1.37,
        "rrc": 0.66,
        "dy_net": 1.05,
        "price": 243.03
      },
      {
        "ticker": "DGRO",
        "category_id": "etf_us",
        "category_label": "ETFs EUA",
        "currency": "USD",
        "weight": 2.75,
        "rrc": 1.31,
        "dy_net": 1.32,
        "price": 79.6
      },
      {
        "ticker": "VTV",
        "category_id": "etf_us",
        "category_label": "ETFs EUA",
        "currency": "USD",
        "weight": 1.83,
        "rrc": 0.87,
        "dy_net": 1.32,
        "price": 221.04
      },
      {
        "ticker": "HDV",
        "category_id": "etf_us",
        "category_label": "ETFs EUA",
        "currency": "USD",
        "weight": 4.48,
        "rrc": 2.28,
        "dy_net": 2.35,
        "price": 30.49
      },
      {
        "ticker": "VYM",
        "category_id": "etf_us",
        "category_label": "ETFs EUA",
        "currency": "USD",
        "weight": 1.43,
        "rrc": 0.68,
        "dy_net": 1.62,
        "price": 158.36
      },
      {
        "ticker": "VOO",
        "category_id": "etf_us",
        "category_label": "ETFs EUA",
        "currency": "USD",
        "weight": 0.8,
        "rrc": 0.44,
        "dy_net": 0.79,
        "price": 658.87
      }
    ]
  },
  "categories": [
    {
      "id": "fii",
      "label": "FIIs Brasil",
      "short": "FIIs",
      "currency": "BRL",
      "description": "Top 7 Fundos Imobiliários (Tijolo AAA + Papel High Grade) com spread mínimo >= +1,50% sobre a NTN-B 10Y, P/VP descontado, LTV <= 65%, ICSD >= 1,5x e filtro físico de obsolescência.",
      "criteria": [
        "DY Implícito >= NTN-B 10Y (7,73%) + 1,50% = 9,23%",
        "P/VP <= 1,06 (deságio frente ao custo de reposição / VP)",
        "LTV <= 65% em CRIs e ICSD >= 1,50x",
        "Pé-direito livre >= 2,70m, AVCB válido e vacância <= 15%"
      ],
      "approved_count": 15,
      "screened_count": 26,
      "top7": [
        {
          "rank": 1,
          "ticker": "TRXF11",
          "name": "Renda Urbana Varejo Alimentar (BTS/SLB)",
          "status": "APROVADO",
          "score": 89.9,
          "price": 54.77,
          "fair_value": 106.83,
          "mos_pct": 95.05,
          "metrics": [
            {
              "label": "Tipo",
              "value": "Tijolo"
            },
            {
              "label": "P/VP",
              "value": "0,58"
            },
            {
              "label": "DY Prosp.",
              "value": "20,78%"
            },
            {
              "label": "Spread NTN-B",
              "value": "+13,05%"
            },
            {
              "label": "Cap Real",
              "value": "-0,71%"
            },
            {
              "label": "LTV / ICSD",
              "value": "28% / 2,10x"
            }
          ],
          "thesis": "Tijolo (Renda Urbana Varejo Alimentar (BTS/SLB)): P/VP 0.58x, DY 20.78% (spread +13.05% sobre NTN-B 10Y), ICSD 2.10x e LTV 28.0%.",
          "flags": [
            "Spread elevado (+13.05% vs NTN-B): auditado como desconto de Marcação a Mercado (Pull-to-Par), sem default estrutural (ICSD 2.10x)."
          ]
        },
        {
          "rank": 2,
          "ticker": "RBRR11",
          "name": "CRI High Grade Residencial/Corp (IPCA+)",
          "status": "APROVADO",
          "score": 89.4,
          "price": 63.0,
          "fair_value": 98.27,
          "mos_pct": 55.98,
          "metrics": [
            {
              "label": "Tipo",
              "value": "Papel"
            },
            {
              "label": "P/VP",
              "value": "0,68"
            },
            {
              "label": "DY Prosp.",
              "value": "15,48%"
            },
            {
              "label": "Spread NTN-B",
              "value": "+7,75%"
            },
            {
              "label": "Cap Real",
              "value": "5,64%"
            },
            {
              "label": "LTV / ICSD",
              "value": "53% / 2,20x"
            }
          ],
          "thesis": "Papel (CRI High Grade Residencial/Corp (IPCA+)): P/VP 0.68x, DY 15.48% (spread +7.75% sobre NTN-B 10Y), ICSD 2.20x e LTV 53.0%.",
          "flags": [
            "Spread elevado (+7.75% vs NTN-B): auditado como desconto de Marcação a Mercado (Pull-to-Par), sem default estrutural (ICSD 2.20x)."
          ]
        },
        {
          "rank": 3,
          "ticker": "CPTS11",
          "name": "CRI + FOF (Giro Alto / Compromissadas)",
          "status": "APROVADO",
          "score": 85.0,
          "price": 6.68,
          "fair_value": 10.07,
          "mos_pct": 50.75,
          "metrics": [
            {
              "label": "Tipo",
              "value": "Papel"
            },
            {
              "label": "P/VP",
              "value": "0,79"
            },
            {
              "label": "DY Prosp.",
              "value": "16,17%"
            },
            {
              "label": "Spread NTN-B",
              "value": "+8,44%"
            },
            {
              "label": "Cap Real",
              "value": "7,78%"
            },
            {
              "label": "LTV / ICSD",
              "value": "63% / 1,65x"
            }
          ],
          "thesis": "Papel (CRI + FOF (Giro Alto / Compromissadas)): P/VP 0.79x, DY 16.17% (spread +8.44% sobre NTN-B 10Y), ICSD 1.65x e LTV 63.0%.",
          "flags": [
            "Spread elevado (+8.44% vs NTN-B): auditado como desconto de Marcação a Mercado (Pull-to-Par), sem default estrutural (ICSD 1.65x)."
          ]
        },
        {
          "rank": 4,
          "ticker": "HGBS11",
          "name": "Shoppings",
          "status": "APROVADO",
          "score": 83.1,
          "price": 16.7,
          "fair_value": 20.52,
          "mos_pct": 22.87,
          "metrics": [
            {
              "label": "Tipo",
              "value": "Tijolo"
            },
            {
              "label": "P/VP",
              "value": "0,81"
            },
            {
              "label": "DY Prosp.",
              "value": "11,91%"
            },
            {
              "label": "Spread NTN-B",
              "value": "+4,18%"
            },
            {
              "label": "Cap Real",
              "value": "6,59%"
            },
            {
              "label": "LTV / ICSD",
              "value": "8% / 2,60x"
            }
          ],
          "thesis": "Tijolo (Shoppings): P/VP 0.81x, DY 11.91% (spread +4.18% sobre NTN-B 10Y), ICSD 2.60x e LTV 8.0%.",
          "flags": [
            "Spread elevado (+4.18% vs NTN-B): auditado como desconto de Marcação a Mercado (Pull-to-Par), sem default estrutural (ICSD 2.60x)."
          ]
        },
        {
          "rank": 5,
          "ticker": "HGCR11",
          "name": "CRI High Grade (IPCA+ / CDI+)",
          "status": "APROVADO",
          "score": 80.7,
          "price": 87.53,
          "fair_value": 112.16,
          "mos_pct": 28.14,
          "metrics": [
            {
              "label": "Tipo",
              "value": "Papel"
            },
            {
              "label": "P/VP",
              "value": "0,89"
            },
            {
              "label": "DY Prosp.",
              "value": "13,37%"
            },
            {
              "label": "Spread NTN-B",
              "value": "+5,64%"
            },
            {
              "label": "Cap Real",
              "value": "6,95%"
            },
            {
              "label": "LTV / ICSD",
              "value": "55% / 2,15x"
            }
          ],
          "thesis": "Papel (CRI High Grade (IPCA+ / CDI+)): P/VP 0.89x, DY 13.37% (spread +5.64% sobre NTN-B 10Y), ICSD 2.15x e LTV 55.0%.",
          "flags": [
            "Spread elevado (+5.64% vs NTN-B): auditado como desconto de Marcação a Mercado (Pull-to-Par), sem default estrutural (ICSD 2.15x)."
          ]
        },
        {
          "rank": 6,
          "ticker": "BRCO11",
          "name": "Logística Last-Mile",
          "status": "APROVADO",
          "score": 73.9,
          "price": 106.43,
          "fair_value": 115.02,
          "mos_pct": 8.07,
          "metrics": [
            {
              "label": "Tipo",
              "value": "Tijolo"
            },
            {
              "label": "P/VP",
              "value": "0,91"
            },
            {
              "label": "DY Prosp.",
              "value": "10,37%"
            },
            {
              "label": "Spread NTN-B",
              "value": "+2,64%"
            },
            {
              "label": "Cap Real",
              "value": "4,43%"
            },
            {
              "label": "LTV / ICSD",
              "value": "5% / 3,00x"
            }
          ],
          "thesis": "Tijolo (Logística Last-Mile): P/VP 0.91x, DY 10.37% (spread +2.64% sobre NTN-B 10Y), ICSD 3.00x e LTV 5.0%.",
          "flags": []
        },
        {
          "rank": 7,
          "ticker": "ALZR11",
          "name": "Híbrido / Renda Urbana Atípica (BTS/SLB)",
          "status": "APROVADO",
          "score": 71.4,
          "price": 9.56,
          "fair_value": 10.58,
          "mos_pct": 10.67,
          "metrics": [
            {
              "label": "Tipo",
              "value": "Tijolo"
            },
            {
              "label": "P/VP",
              "value": "0,88"
            },
            {
              "label": "DY Prosp.",
              "value": "10,53%"
            },
            {
              "label": "Spread NTN-B",
              "value": "+2,80%"
            },
            {
              "label": "Cap Real",
              "value": "5,75%"
            },
            {
              "label": "LTV / ICSD",
              "value": "18% / 2,50x"
            }
          ],
          "thesis": "Tijolo (Híbrido / Renda Urbana Atípica (BTS/SLB)): P/VP 0.88x, DY 10.53% (spread +2.80% sobre NTN-B 10Y), ICSD 2.50x e LTV 18.0%.",
          "flags": []
        }
      ]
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
        "Dimensionamento conservador via Half-Kelly (f*/2)"
      ],
      "approved_count": 7,
      "screened_count": 49,
      "top7": [
        {
          "rank": 1,
          "ticker": "LEVE3",
          "name": "MAHLE Metal Leve S.A. (Consumer Cyclical)",
          "status": "APROVADO",
          "score": 91.5,
          "price": 31.98,
          "fair_value": 48.77,
          "mos_pct": 52.5,
          "metrics": [
            {
              "label": "DY Rec. 5a",
              "value": "9,15%"
            },
            {
              "label": "Teto Bazin",
              "value": "R$ 48,77"
            },
            {
              "label": "Graham",
              "value": "R$ 31,24"
            },
            {
              "label": "P/L",
              "value": "6,27x"
            },
            {
              "label": "ROE",
              "value": "59,9%"
            },
            {
              "label": "CCR / PMF",
              "value": "0,66x / 50d"
            }
          ],
          "thesis": "Renda B3 (Consumer Cyclical): DY recorrente 5a de 9.15%, CCR 0.66x, Teto Bazin R$ 48.77, Valor Justo R$ 48.77 (MoS +52.5%), Half-Kelly 8.5%.",
          "flags": []
        },
        {
          "rank": 2,
          "ticker": "POMO4",
          "name": "Marcopolo S.A. (Industrials)",
          "status": "APROVADO",
          "score": 88.2,
          "price": 3.53,
          "fair_value": 8.3,
          "mos_pct": 135.13,
          "metrics": [
            {
              "label": "DY Rec. 5a",
              "value": "7,75%"
            },
            {
              "label": "Teto Bazin",
              "value": "R$ 4,56"
            },
            {
              "label": "Graham",
              "value": "R$ 8,30"
            },
            {
              "label": "P/L",
              "value": "4,03x"
            },
            {
              "label": "ROE",
              "value": "25,0%"
            },
            {
              "label": "CCR / PMF",
              "value": "0,71x / 32d"
            }
          ],
          "thesis": "Renda B3 (Industrials): DY recorrente 5a de 7.75%, CCR 0.71x, Teto Bazin R$ 4.56, Valor Justo R$ 8.30 (MoS +135.1%), Half-Kelly 8.5%.",
          "flags": [
            "Dividendo 12m acima da mediana histórica: expurgado no Preço Teto Bazin 5a."
          ]
        },
        {
          "rank": 3,
          "ticker": "BBAS3",
          "name": "Banco do Brasil S.A. (Financial Services)",
          "status": "APROVADO",
          "score": 87.2,
          "price": 15.69,
          "fair_value": 28.28,
          "mos_pct": 80.24,
          "metrics": [
            {
              "label": "DY Rec. 5a",
              "value": "10,81%"
            },
            {
              "label": "Teto Bazin",
              "value": "R$ 28,28"
            },
            {
              "label": "Graham",
              "value": "R$ 42,55"
            },
            {
              "label": "P/L",
              "value": "6,65x"
            },
            {
              "label": "ROE",
              "value": "7,0%"
            },
            {
              "label": "CCR / PMF",
              "value": "Fin/ROE"
            }
          ],
          "thesis": "Renda B3 (Financial Services): DY recorrente 5a de 10.81%, ROE 7.0%, Teto Bazin R$ 28.28, Valor Justo R$ 28.28 (MoS +80.2%), Half-Kelly 8.5%.",
          "flags": []
        },
        {
          "rank": 4,
          "ticker": "BRSR6",
          "name": "Banco do Estado do Rio Grande do Sul S.A. (Financial Services)",
          "status": "APROVADO",
          "score": 79.1,
          "price": 13.06,
          "fair_value": 18.1,
          "mos_pct": 38.59,
          "metrics": [
            {
              "label": "DY Rec. 5a",
              "value": "8,31%"
            },
            {
              "label": "Teto Bazin",
              "value": "R$ 18,10"
            },
            {
              "label": "Graham",
              "value": "R$ 48,10"
            },
            {
              "label": "P/L",
              "value": "3,77x"
            },
            {
              "label": "ROE",
              "value": "11,7%"
            },
            {
              "label": "CCR / PMF",
              "value": "Fin/ROE"
            }
          ],
          "thesis": "Renda B3 (Financial Services): DY recorrente 5a de 8.31%, ROE 11.7%, Teto Bazin R$ 18.10, Valor Justo R$ 18.10 (MoS +38.6%), Half-Kelly 8.5%.",
          "flags": []
        },
        {
          "rank": 5,
          "ticker": "TAEE11",
          "name": "Transmissora Aliança de Energia Elétrica S.A. (Utilities)",
          "status": "APROVADO",
          "score": 72.1,
          "price": 41.56,
          "fair_value": 52.89,
          "mos_pct": 27.26,
          "metrics": [
            {
              "label": "DY Rec. 5a",
              "value": "9,16%"
            },
            {
              "label": "Teto Bazin",
              "value": "R$ 63,45"
            },
            {
              "label": "Graham",
              "value": "R$ 52,89"
            },
            {
              "label": "P/L",
              "value": "8,32x"
            },
            {
              "label": "ROE",
              "value": "20,0%"
            },
            {
              "label": "CCR / PMF",
              "value": "0,78x / 50d"
            }
          ],
          "thesis": "Renda B3 (Utilities): DY recorrente 5a de 9.16%, CCR 0.78x, Teto Bazin R$ 63.45, Valor Justo R$ 52.89 (MoS +27.3%), Half-Kelly 4.7%.",
          "flags": []
        },
        {
          "rank": 6,
          "ticker": "SANB11",
          "name": "Banco Santander (Brasil) S.A. (Financial Services)",
          "status": "APROVADO",
          "score": 67.3,
          "price": 27.73,
          "fair_value": 34.11,
          "mos_pct": 23.01,
          "metrics": [
            {
              "label": "DY Rec. 5a",
              "value": "7,38%"
            },
            {
              "label": "Teto Bazin",
              "value": "R$ 34,11"
            },
            {
              "label": "Graham",
              "value": "R$ 47,87"
            },
            {
              "label": "P/L",
              "value": "7,33x"
            },
            {
              "label": "ROE",
              "value": "14,1%"
            },
            {
              "label": "CCR / PMF",
              "value": "Fin/ROE"
            }
          ],
          "thesis": "Renda B3 (Financial Services): DY recorrente 5a de 7.38%, ROE 14.1%, Teto Bazin R$ 34.11, Valor Justo R$ 34.11 (MoS +23.0%), Half-Kelly 2.0%.",
          "flags": []
        },
        {
          "rank": 7,
          "ticker": "BBDC4",
          "name": "Banco Bradesco S.A. (Financial Services)",
          "status": "APROVADO",
          "score": 59.1,
          "price": 15.23,
          "fair_value": 17.35,
          "mos_pct": 13.92,
          "metrics": [
            {
              "label": "DY Rec. 5a",
              "value": "6,84%"
            },
            {
              "label": "Teto Bazin",
              "value": "R$ 17,35"
            },
            {
              "label": "Graham",
              "value": "R$ 31,68"
            },
            {
              "label": "P/L",
              "value": "6,19x"
            },
            {
              "label": "ROE",
              "value": "13,6%"
            },
            {
              "label": "CCR / PMF",
              "value": "Fin/ROE"
            }
          ],
          "thesis": "Renda B3 (Financial Services): DY recorrente 5a de 6.84%, ROE 13.6%, Teto Bazin R$ 17.35, Valor Justo R$ 17.35 (MoS +13.9%), Half-Kelly 8.5%.",
          "flags": []
        }
      ]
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
        "DCF Real 2 Estágios ancorado na NTN-B 10Y (perpetuidade g = 1,5%)"
      ],
      "approved_count": 5,
      "screened_count": 49,
      "top7": [
        {
          "rank": 1,
          "ticker": "PSSA3",
          "name": "Porto Seguro S.A. (Financial Services)",
          "status": "APROVADO",
          "score": 87.4,
          "price": 42.98,
          "fair_value": 60.1,
          "mos_pct": 39.83,
          "metrics": [
            {
              "label": "Cresc. 5a",
              "value": "+13,0%"
            },
            {
              "label": "ROIC / ROE",
              "value": "78,8% / 22,1%"
            },
            {
              "label": "P/L",
              "value": "7,34x"
            },
            {
              "label": "P/VP",
              "value": "1,62x"
            },
            {
              "label": "DCF 2-Est.",
              "value": "R$ 61,08"
            },
            {
              "label": "CCR",
              "value": "Fin/ROE"
            }
          ],
          "thesis": "Valorização B3 (Financial Services): ROE 22.1%, Cresc. Receita 5a +13.0%, P/L 7.3x, Valor Justo 2-Estágios R$ 60.10 (Upside +39.8%).",
          "flags": [
            "Dividendo 12m acima da mediana histórica: expurgado no Preço Teto Bazin 5a."
          ]
        },
        {
          "rank": 2,
          "ticker": "ABCB4",
          "name": "Banco ABC Brasil S.A. (Financial Services)",
          "status": "APROVADO",
          "score": 72.9,
          "price": 23.95,
          "fair_value": 41.44,
          "mos_pct": 73.03,
          "metrics": [
            {
              "label": "Cresc. 5a",
              "value": "+4,5%"
            },
            {
              "label": "ROIC / ROE",
              "value": "0,0% / 13,8%"
            },
            {
              "label": "P/L",
              "value": "6,03x"
            },
            {
              "label": "P/VP",
              "value": "0,83x"
            },
            {
              "label": "DCF 2-Est.",
              "value": "R$ 32,10"
            },
            {
              "label": "CCR",
              "value": "Fin/ROE"
            }
          ],
          "thesis": "Valorização B3 (Financial Services): ROE 13.8%, Cresc. Receita 5a +4.5%, P/L 6.0x, Valor Justo 2-Estágios R$ 41.44 (Upside +73.0%).",
          "flags": [
            "Dividendo 12m acima da mediana histórica: expurgado no Preço Teto Bazin 5a."
          ]
        },
        {
          "rank": 3,
          "ticker": "CPFE3",
          "name": "CPFL Energia S.A. (Utilities)",
          "status": "APROVADO",
          "score": 66.8,
          "price": 45.1,
          "fair_value": 69.02,
          "mos_pct": 53.04,
          "metrics": [
            {
              "label": "Cresc. 5a",
              "value": "+3,8%"
            },
            {
              "label": "ROIC / ROE",
              "value": "15,1% / 24,7%"
            },
            {
              "label": "P/L",
              "value": "8,37x"
            },
            {
              "label": "P/VP",
              "value": "2,07x"
            },
            {
              "label": "DCF 2-Est.",
              "value": "R$ 86,65"
            },
            {
              "label": "CCR",
              "value": "0,65x"
            }
          ],
          "thesis": "Valorização B3 (Utilities): CCR 0.65x, Cresc. Receita 5a +3.8%, P/L 8.4x, Valor Justo 2-Estágios R$ 69.02 (Upside +53.0%).",
          "flags": []
        },
        {
          "rank": 4,
          "ticker": "SAPR11",
          "name": "Companhia de Saneamento do Paraná - SANEPAR (Utilities)",
          "status": "APROVADO",
          "score": 65.6,
          "price": 35.57,
          "fair_value": 168.9,
          "mos_pct": 374.84,
          "metrics": [
            {
              "label": "Cresc. 5a",
              "value": "+8,3%"
            },
            {
              "label": "ROIC / ROE",
              "value": "11,7% / 4,1%"
            },
            {
              "label": "P/L",
              "value": "20,41x"
            },
            {
              "label": "P/VP",
              "value": "0,84x"
            },
            {
              "label": "DCF 2-Est.",
              "value": "R$ 297,05"
            },
            {
              "label": "CCR",
              "value": "1,63x"
            }
          ],
          "thesis": "Valorização B3 (Utilities): CCR 1.63x, Cresc. Receita 5a +8.3%, P/L 20.4x, Valor Justo 2-Estágios R$ 168.90 (Upside +374.8%).",
          "flags": []
        },
        {
          "rank": 5,
          "ticker": "ITSA4",
          "name": "Itaúsa S.A. (Industrials)",
          "status": "APROVADO",
          "score": 36.6,
          "price": 13.74,
          "fair_value": 16.71,
          "mos_pct": 21.62,
          "metrics": [
            {
              "label": "Cresc. 5a",
              "value": "+0,9%"
            },
            {
              "label": "ROIC / ROE",
              "value": "0,4% / 19,3%"
            },
            {
              "label": "P/L",
              "value": "7,76x"
            },
            {
              "label": "P/VP",
              "value": "1,50x"
            },
            {
              "label": "DCF 2-Est.",
              "value": "R$ 14,31"
            },
            {
              "label": "CCR",
              "value": "Fin/ROE"
            }
          ],
          "thesis": "Valorização B3 (Industrials): ROE 19.3%, Cresc. Receita 5a +0.9%, P/L 7.8x, Valor Justo 2-Estágios R$ 16.71 (Upside +21.6%).",
          "flags": [
            "Dividendo 12m acima da mediana histórica: expurgado no Preço Teto Bazin 5a."
          ]
        },
        {
          "rank": 6,
          "ticker": "TOTS3",
          "name": "TOTVS S.A. (Technology)",
          "status": "WATCHLIST",
          "score": 54.8,
          "price": 34.68,
          "fair_value": 29.16,
          "mos_pct": -15.92,
          "metrics": [
            {
              "label": "Cresc. 5a",
              "value": "+16,3%"
            },
            {
              "label": "ROIC / ROE",
              "value": "24,4% / 26,7%"
            },
            {
              "label": "P/L",
              "value": "12,98x"
            },
            {
              "label": "P/VP",
              "value": "3,47x"
            },
            {
              "label": "DCF 2-Est.",
              "value": "R$ 33,82"
            },
            {
              "label": "CCR",
              "value": "0,68x"
            }
          ],
          "thesis": "Watchlist Valorização (Technology): ROE 26.7%, Cresc. 5a +16.3%, Valor Justo DCF R$ 29.16 vs cotação R$ 34.68.",
          "flags": [
            "WATCHLIST: qualidade operacional validada, aguardando correção de múltiplo frente à NTN-B."
          ]
        },
        {
          "rank": 7,
          "ticker": "BBSE3",
          "name": "BB Seguridade Participações S.A. (Financial Services)",
          "status": "WATCHLIST",
          "score": 46.2,
          "price": 37.45,
          "fair_value": 33.54,
          "mos_pct": -10.44,
          "metrics": [
            {
              "label": "Cresc. 5a",
              "value": "0,0%"
            },
            {
              "label": "ROIC / ROE",
              "value": "0,0% / 68,2%"
            },
            {
              "label": "P/L",
              "value": "7,72x"
            },
            {
              "label": "P/VP",
              "value": "5,26x"
            },
            {
              "label": "DCF 2-Est.",
              "value": "R$ 39,20"
            },
            {
              "label": "CCR",
              "value": "Fin/ROE"
            }
          ],
          "thesis": "Watchlist Valorização (Financial Services): ROE 68.2%, Cresc. 5a +0.0%, Valor Justo DCF R$ 33.54 vs cotação R$ 37.45.",
          "flags": [
            "WATCHLIST: qualidade operacional validada, aguardando correção de múltiplo frente à NTN-B."
          ]
        }
      ]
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
        "Veto a veículos cíclicos domésticos alavancados em juros (SMAL11)"
      ],
      "approved_count": 10,
      "screened_count": 13,
      "top7": [
        {
          "rank": 1,
          "ticker": "IVVB11",
          "name": "S&P 500 Dolarizado na B3",
          "status": "APROVADO",
          "score": 85.8,
          "price": 469.74,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Gestora",
              "value": "BlackRock"
            },
            {
              "label": "Taxa Adm.",
              "value": "0,23%"
            },
            {
              "label": "Liquidez/Dia",
              "value": "R$ 118.8M"
            },
            {
              "label": "Retorno 12m",
              "value": "+14,9%"
            },
            {
              "label": "Vol 12m",
              "value": "16,5%"
            }
          ],
          "thesis": "S&P 500 Dolarizado na B3 (BlackRock): Taxa adm 0.23% a.a., liquidez R$ 118,758,325/dia, volatilidade 12m 16.5%.",
          "flags": []
        },
        {
          "rank": 2,
          "ticker": "BOVA11",
          "name": "Índice Amplo Ibovespa",
          "status": "APROVADO",
          "score": 78.5,
          "price": 171.05,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Gestora",
              "value": "BlackRock"
            },
            {
              "label": "Taxa Adm.",
              "value": "0,10%"
            },
            {
              "label": "Liquidez/Dia",
              "value": "R$ 1134.3M"
            },
            {
              "label": "Retorno 12m",
              "value": "+9,8%"
            },
            {
              "label": "Vol 12m",
              "value": "25,9%"
            }
          ],
          "thesis": "Índice Amplo Ibovespa (BlackRock): Taxa adm 0.10% a.a., liquidez R$ 1,134,276,173/dia, volatilidade 12m 25.9%.",
          "flags": []
        },
        {
          "rank": 3,
          "ticker": "B5P211",
          "name": "Renda Fixa Inflação Curta (NTN-B <= 5a)",
          "status": "APROVADO",
          "score": 73.1,
          "price": 115.25,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Gestora",
              "value": "Itaú Asset"
            },
            {
              "label": "Taxa Adm.",
              "value": "0,20%"
            },
            {
              "label": "Liquidez/Dia",
              "value": "R$ 29.5M"
            },
            {
              "label": "Retorno 12m",
              "value": "+61,8%"
            },
            {
              "label": "Vol 12m",
              "value": "43,5%"
            }
          ],
          "thesis": "Renda Fixa Inflação Curta (NTN-B <= 5a) (Itaú Asset): Taxa adm 0.20% a.a., liquidez R$ 29,538,852/dia, volatilidade 12m 43.5%.",
          "flags": []
        },
        {
          "rank": 4,
          "ticker": "SPXI11",
          "name": "S&P 500 Dolarizado na B3",
          "status": "APROVADO",
          "score": 71.7,
          "price": 57.14,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Gestora",
              "value": "Itaú Asset"
            },
            {
              "label": "Taxa Adm.",
              "value": "0,21%"
            },
            {
              "label": "Liquidez/Dia",
              "value": "R$ 20.6M"
            },
            {
              "label": "Retorno 12m",
              "value": "-85,6%"
            },
            {
              "label": "Vol 12m",
              "value": "90,2%"
            }
          ],
          "thesis": "S&P 500 Dolarizado na B3 (Itaú Asset): Taxa adm 0.21% a.a., liquidez R$ 20,550,581/dia, volatilidade 12m 90.2%.",
          "flags": []
        },
        {
          "rank": 5,
          "ticker": "IMAB11",
          "name": "Renda Fixa Inflação Geral (NTN-B)",
          "status": "APROVADO",
          "score": 71.1,
          "price": 119.86,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Gestora",
              "value": "Itaú Asset"
            },
            {
              "label": "Taxa Adm.",
              "value": "0,25%"
            },
            {
              "label": "Liquidez/Dia",
              "value": "R$ 19.2M"
            },
            {
              "label": "Retorno 12m",
              "value": "+50,8%"
            },
            {
              "label": "Vol 12m",
              "value": "37,4%"
            }
          ],
          "thesis": "Renda Fixa Inflação Geral (NTN-B) (Itaú Asset): Taxa adm 0.25% a.a., liquidez R$ 19,172,401/dia, volatilidade 12m 37.4%.",
          "flags": []
        },
        {
          "rank": 6,
          "ticker": "NASD11",
          "name": "Tecnologia / Nasdaq 100 na B3",
          "status": "APROVADO",
          "score": 70.6,
          "price": 21.08,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Gestora",
              "value": "XP Asset"
            },
            {
              "label": "Taxa Adm.",
              "value": "0,30%"
            },
            {
              "label": "Liquidez/Dia",
              "value": "R$ 33.3M"
            },
            {
              "label": "Retorno 12m",
              "value": "+12,3%"
            },
            {
              "label": "Vol 12m",
              "value": "22,3%"
            }
          ],
          "thesis": "Tecnologia / Nasdaq 100 na B3 (XP Asset): Taxa adm 0.30% a.a., liquidez R$ 33,312,302/dia, volatilidade 12m 22.3%.",
          "flags": []
        },
        {
          "rank": 7,
          "ticker": "DIVO11",
          "name": "Dividendos B3 (Índice IDIV)",
          "status": "APROVADO",
          "score": 69.5,
          "price": 124.91,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Gestora",
              "value": "Itaú Asset"
            },
            {
              "label": "Taxa Adm.",
              "value": "0,50%"
            },
            {
              "label": "Liquidez/Dia",
              "value": "R$ 53.3M"
            },
            {
              "label": "Retorno 12m",
              "value": "+9,1%"
            },
            {
              "label": "Vol 12m",
              "value": "24,2%"
            }
          ],
          "thesis": "Dividendos B3 (Índice IDIV) (Itaú Asset): Taxa adm 0.50% a.a., liquidez R$ 53,271,385/dia, volatilidade 12m 24.2%.",
          "flags": []
        }
      ]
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
        "Dividend Yield ajustado para residente BR (-30% Withholding Tax)"
      ],
      "approved_count": 7,
      "screened_count": 48,
      "top7": [
        {
          "rank": 1,
          "ticker": "NVO",
          "name": "Novo Nordisk A/S (Healthcare)",
          "status": "APROVADO",
          "score": 95.9,
          "price": 40.97,
          "fair_value": 106.31,
          "mos_pct": 159.48,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,39x"
            },
            {
              "label": "DY Líq BR",
              "value": "3,17%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+22,3%"
            },
            {
              "label": "FCF Payout",
              "value": "55,1%"
            },
            {
              "label": "ROIC / WACC",
              "value": "38,0% / 6,8%"
            }
          ],
          "thesis": "Wide Moat (ROIC 38.0% vs WACC 6.8%), P/Fair Value 0.39x (Fair Value US$ 106.31), DY Líquido BR 3.17% pós-30% WHT (CAGR 5a +22.3%, FCF Payout 55%).",
          "flags": []
        },
        {
          "rank": 2,
          "ticker": "BMY",
          "name": "Bristol-Myers Squibb Company (Healthcare)",
          "status": "APROVADO",
          "score": 88.0,
          "price": 61.56,
          "fair_value": 101.13,
          "mos_pct": 64.28,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,61x"
            },
            {
              "label": "DY Líq BR",
              "value": "2,86%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+14,0%"
            },
            {
              "label": "FCF Payout",
              "value": "79,3%"
            },
            {
              "label": "ROIC / WACC",
              "value": "29,9% / 6,8%"
            }
          ],
          "thesis": "Wide Moat (ROIC 29.9% vs WACC 6.8%), P/Fair Value 0.61x (Fair Value US$ 101.13), DY Líquido BR 2.86% pós-30% WHT (CAGR 5a +14.0%, FCF Payout 79%).",
          "flags": []
        },
        {
          "rank": 3,
          "ticker": "CMCSA",
          "name": "Comcast Corporation (Communication Services)",
          "status": "APROVADO",
          "score": 85.2,
          "price": 25.73,
          "fair_value": 89.81,
          "mos_pct": 249.05,
          "metrics": [
            {
              "label": "Moat",
              "value": "Narrow Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,29x"
            },
            {
              "label": "DY Líq BR",
              "value": "3,59%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+7,3%"
            },
            {
              "label": "FCF Payout",
              "value": "37,4%"
            },
            {
              "label": "ROIC / WACC",
              "value": "10,2% / 6,8%"
            }
          ],
          "thesis": "Narrow Moat (ROIC 10.2% vs WACC 6.8%), P/Fair Value 0.29x (Fair Value US$ 89.81), DY Líquido BR 3.59% pós-30% WHT (CAGR 5a +7.3%, FCF Payout 37%).",
          "flags": []
        },
        {
          "rank": 4,
          "ticker": "ADP",
          "name": "Automatic Data Processing, Inc. (Technology)",
          "status": "APROVADO",
          "score": 81.8,
          "price": 316.72,
          "fair_value": 400.79,
          "mos_pct": 26.54,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,79x"
            },
            {
              "label": "DY Líq BR",
              "value": "1,50%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+13,3%"
            },
            {
              "label": "FCF Payout",
              "value": "48,3%"
            },
            {
              "label": "ROIC / WACC",
              "value": "38,0% / 8,3%"
            }
          ],
          "thesis": "Wide Moat (ROIC 38.0% vs WACC 8.3%), P/Fair Value 0.79x (Fair Value US$ 400.79), DY Líquido BR 1.50% pós-30% WHT (CAGR 5a +13.3%, FCF Payout 48%).",
          "flags": []
        },
        {
          "rank": 5,
          "ticker": "PAYX",
          "name": "Paychex, Inc. (Technology)",
          "status": "APROVADO",
          "score": 80.9,
          "price": 118.49,
          "fair_value": 151.32,
          "mos_pct": 27.71,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,78x"
            },
            {
              "label": "DY Líq BR",
              "value": "2,74%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+12,9%"
            },
            {
              "label": "FCF Payout",
              "value": "84,2%"
            },
            {
              "label": "ROIC / WACC",
              "value": "25,2% / 8,2%"
            }
          ],
          "thesis": "Wide Moat (ROIC 25.2% vs WACC 8.2%), P/Fair Value 0.78x (Fair Value US$ 151.32), DY Líquido BR 2.74% pós-30% WHT (CAGR 5a +12.9%, FCF Payout 84%).",
          "flags": []
        },
        {
          "rank": 6,
          "ticker": "LMT",
          "name": "Lockheed Martin Corporation (Industrials)",
          "status": "APROVADO",
          "score": 69.4,
          "price": 599.24,
          "fair_value": 715.78,
          "mos_pct": 19.45,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,84x"
            },
            {
              "label": "DY Líq BR",
              "value": "1,61%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+5,9%"
            },
            {
              "label": "FCF Payout",
              "value": "55,5%"
            },
            {
              "label": "ROIC / WACC",
              "value": "22,1% / 6,8%"
            }
          ],
          "thesis": "Wide Moat (ROIC 22.1% vs WACC 6.8%), P/Fair Value 0.84x (Fair Value US$ 715.78), DY Líquido BR 1.61% pós-30% WHT (CAGR 5a +5.9%, FCF Payout 56%).",
          "flags": []
        },
        {
          "rank": 7,
          "ticker": "CL",
          "name": "Colgate-Palmolive Company (Consumer Defensive)",
          "status": "APROVADO",
          "score": 64.1,
          "price": 99.66,
          "fair_value": 114.02,
          "mos_pct": 14.41,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,87x"
            },
            {
              "label": "DY Líq BR",
              "value": "1,48%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+3,6%"
            },
            {
              "label": "FCF Payout",
              "value": "49,7%"
            },
            {
              "label": "ROIC / WACC",
              "value": "36,3% / 6,8%"
            }
          ],
          "thesis": "Wide Moat (ROIC 36.3% vs WACC 6.8%), P/Fair Value 0.87x (Fair Value US$ 114.02), DY Líquido BR 1.48% pós-30% WHT (CAGR 5a +3.6%, FCF Payout 50%).",
          "flags": []
        }
      ]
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
        "Goodwill <= 42% dos Ativos Totais (blindagem contra impairment)"
      ],
      "approved_count": 5,
      "screened_count": 48,
      "top7": [
        {
          "rank": 1,
          "ticker": "MA",
          "name": "Mastercard Incorporated (Financial Services)",
          "status": "APROVADO",
          "score": 97.2,
          "price": 659.97,
          "fair_value": 900.35,
          "mos_pct": 36.42,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,73x"
            },
            {
              "label": "ROIC / WACC",
              "value": "58,6% / 8,2%"
            },
            {
              "label": "Cresc. Rec.",
              "value": "+14,0%"
            },
            {
              "label": "Mrg. Oper.",
              "value": "60,1%"
            },
            {
              "label": "DY Líq BR",
              "value": "0,37%"
            }
          ],
          "thesis": "Valorização Global (Wide Moat): ROIC 58.6% vs WACC 8.2%, Cresc. Receita +14.0%, Fair Value 2-Estágios US$ 900.35 (P/FV 0.73x, Upside +36.4%).",
          "flags": []
        },
        {
          "rank": 2,
          "ticker": "V",
          "name": "Visa Inc. (Financial Services)",
          "status": "APROVADO",
          "score": 89.6,
          "price": 424.39,
          "fair_value": 520.0,
          "mos_pct": 22.53,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,82x"
            },
            {
              "label": "ROIC / WACC",
              "value": "43,0% / 8,4%"
            },
            {
              "label": "Cresc. Rec.",
              "value": "+13,2%"
            },
            {
              "label": "Mrg. Oper.",
              "value": "66,3%"
            },
            {
              "label": "DY Líq BR",
              "value": "0,46%"
            }
          ],
          "thesis": "Valorização Global (Wide Moat): ROIC 43.0% vs WACC 8.4%, Cresc. Receita +13.2%, Fair Value 2-Estágios US$ 520.00 (P/FV 0.82x, Upside +22.5%).",
          "flags": []
        },
        {
          "rank": 3,
          "ticker": "TROW",
          "name": "T. Rowe Price Group, Inc. (Financial Services)",
          "status": "APROVADO",
          "score": 70.9,
          "price": 103.55,
          "fair_value": 130.92,
          "mos_pct": 26.43,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,79x"
            },
            {
              "label": "ROIC / WACC",
              "value": "16,7% / 11,3%"
            },
            {
              "label": "Cresc. Rec.",
              "value": "+5,9%"
            },
            {
              "label": "Mrg. Oper.",
              "value": "34,2%"
            },
            {
              "label": "DY Líq BR",
              "value": "3,49%"
            }
          ],
          "thesis": "Valorização Global (Wide Moat): ROIC 16.7% vs WACC 11.3%, Cresc. Receita +5.9%, Fair Value 2-Estágios US$ 130.92 (P/FV 0.79x, Upside +26.4%).",
          "flags": []
        },
        {
          "rank": 4,
          "ticker": "XOM",
          "name": "ExxonMobil Holdings Corporation (Energy)",
          "status": "APROVADO",
          "score": 69.2,
          "price": 158.08,
          "fair_value": 298.48,
          "mos_pct": 88.82,
          "metrics": [
            {
              "label": "Moat",
              "value": "Narrow Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,53x"
            },
            {
              "label": "ROIC / WACC",
              "value": "10,6% / 6,8%"
            },
            {
              "label": "Cresc. Rec.",
              "value": "+32,6%"
            },
            {
              "label": "Mrg. Oper.",
              "value": "12,9%"
            },
            {
              "label": "DY Líq BR",
              "value": "1,84%"
            }
          ],
          "thesis": "Valorização Global (Narrow Moat): ROIC 10.6% vs WACC 6.8%, Cresc. Receita +32.6%, Fair Value 2-Estágios US$ 298.48 (P/FV 0.53x, Upside +88.8%).",
          "flags": []
        },
        {
          "rank": 5,
          "ticker": "CVX",
          "name": "Chevron Corporation (Energy)",
          "status": "APROVADO",
          "score": 68.2,
          "price": 210.95,
          "fair_value": 361.61,
          "mos_pct": 71.42,
          "metrics": [
            {
              "label": "Moat",
              "value": "Narrow Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "0,58x"
            },
            {
              "label": "ROIC / WACC",
              "value": "9,4% / 6,8%"
            },
            {
              "label": "Cresc. Rec.",
              "value": "+34,8%"
            },
            {
              "label": "Mrg. Oper.",
              "value": "15,1%"
            },
            {
              "label": "DY Líq BR",
              "value": "2,37%"
            }
          ],
          "thesis": "Valorização Global (Narrow Moat): ROIC 9.4% vs WACC 6.8%, Cresc. Receita +34.8%, Fair Value 2-Estágios US$ 361.61 (P/FV 0.58x, Upside +71.4%).",
          "flags": []
        },
        {
          "rank": 6,
          "ticker": "AAPL",
          "name": "Apple Inc. (Technology)",
          "status": "WATCHLIST",
          "score": 70.0,
          "price": 355.58,
          "fair_value": 258.77,
          "mos_pct": -27.23,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "1,37x"
            },
            {
              "label": "ROIC / WACC",
              "value": "70,1% / 9,8%"
            },
            {
              "label": "Cresc. Rec.",
              "value": "+11,7%"
            },
            {
              "label": "Mrg. Oper.",
              "value": "33,0%"
            },
            {
              "label": "DY Líq BR",
              "value": "0,21%"
            }
          ],
          "thesis": "Watchlist Valorização EUA (Wide Moat): ROIC 70.1%, Cresc. Receita +11.7%, P/FV 1.37x.",
          "flags": [
            "PMF elevado (122 dias): monitorar Supply Chain Finance nas notas do 10-K.",
            "WATCHLIST: compounder de qualidade global, aguardando recuo abaixo do Fair Value."
          ]
        },
        {
          "rank": 7,
          "ticker": "NVDA",
          "name": "NVIDIA Corporation (Technology)",
          "status": "WATCHLIST",
          "score": 70.0,
          "price": 149.3,
          "fair_value": 113.05,
          "mos_pct": -24.28,
          "metrics": [
            {
              "label": "Moat",
              "value": "Wide Moat"
            },
            {
              "label": "P/Fair Value",
              "value": "1,32x"
            },
            {
              "label": "ROIC / WACC",
              "value": "40,2% / 11,7%"
            },
            {
              "label": "Cresc. Rec.",
              "value": "+103,2%"
            },
            {
              "label": "Mrg. Oper.",
              "value": "66,1%"
            },
            {
              "label": "DY Líq BR",
              "value": "0,24%"
            }
          ],
          "thesis": "Watchlist Valorização EUA (Wide Moat): ROIC 40.2%, Cresc. Receita +103.2%, P/FV 1.32x.",
          "flags": [
            "PMF elevado (570 dias): monitorar Supply Chain Finance nas notas do 10-K.",
            "WATCHLIST: compounder de qualidade global, aguardando recuo abaixo do Fair Value."
          ]
        }
      ]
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
        "Consistência de CAGR de dividendos 5a e baixa volatilidade"
      ],
      "approved_count": 10,
      "screened_count": 13,
      "top7": [
        {
          "rank": 1,
          "ticker": "SCHD",
          "name": "Schwab U.S. Dividend Equity ETF",
          "status": "APROVADO",
          "score": 75.2,
          "price": 35.29,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Expense Ratio",
              "value": "0,06%"
            },
            {
              "label": "DY Bruto US",
              "value": "2,99%"
            },
            {
              "label": "DY Líq BR",
              "value": "2,09%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+8,7%"
            },
            {
              "label": "Vol 12m",
              "value": "12,0%"
            }
          ],
          "thesis": "Expense Ratio 0.06% a.a., DY Bruto 2.99% (Líquido BR 2.09% pós-30% WHT), Dividend CAGR 5a +8.7%.",
          "flags": []
        },
        {
          "rank": 2,
          "ticker": "VIG",
          "name": "Vanguard Dividend Appreciation Index Fund ETF Shares",
          "status": "APROVADO",
          "score": 66.5,
          "price": 243.03,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Expense Ratio",
              "value": "0,04%"
            },
            {
              "label": "DY Bruto US",
              "value": "1,50%"
            },
            {
              "label": "DY Líq BR",
              "value": "1,05%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+7,5%"
            },
            {
              "label": "Vol 12m",
              "value": "11,4%"
            }
          ],
          "thesis": "Expense Ratio 0.04% a.a., DY Bruto 1.50% (Líquido BR 1.05% pós-30% WHT), Dividend CAGR 5a +7.5%.",
          "flags": []
        },
        {
          "rank": 3,
          "ticker": "DGRO",
          "name": "iShares Core Dividend Growth ETF",
          "status": "APROVADO",
          "score": 66.5,
          "price": 79.6,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Expense Ratio",
              "value": "0,08%"
            },
            {
              "label": "DY Bruto US",
              "value": "1,88%"
            },
            {
              "label": "DY Líq BR",
              "value": "1,32%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+7,9%"
            },
            {
              "label": "Vol 12m",
              "value": "10,6%"
            }
          ],
          "thesis": "Expense Ratio 0.08% a.a., DY Bruto 1.88% (Líquido BR 1.32% pós-30% WHT), Dividend CAGR 5a +7.9%.",
          "flags": []
        },
        {
          "rank": 4,
          "ticker": "VTV",
          "name": "Vanguard Morningstar Value ETF",
          "status": "APROVADO",
          "score": 65.0,
          "price": 221.04,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Expense Ratio",
              "value": "0,03%"
            },
            {
              "label": "DY Bruto US",
              "value": "1,88%"
            },
            {
              "label": "DY Líq BR",
              "value": "1,32%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+5,5%"
            },
            {
              "label": "Vol 12m",
              "value": "11,2%"
            }
          ],
          "thesis": "Expense Ratio 0.03% a.a., DY Bruto 1.88% (Líquido BR 1.32% pós-30% WHT), Dividend CAGR 5a +5.5%.",
          "flags": []
        },
        {
          "rank": 5,
          "ticker": "HDV",
          "name": "iShares Core High Dividend ETF",
          "status": "APROVADO",
          "score": 62.6,
          "price": 30.49,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Expense Ratio",
              "value": "0,08%"
            },
            {
              "label": "DY Bruto US",
              "value": "3,36%"
            },
            {
              "label": "DY Líq BR",
              "value": "2,35%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+2,8%"
            },
            {
              "label": "Vol 12m",
              "value": "11,9%"
            }
          ],
          "thesis": "Expense Ratio 0.08% a.a., DY Bruto 3.36% (Líquido BR 2.35% pós-30% WHT), Dividend CAGR 5a +2.8%.",
          "flags": []
        },
        {
          "rank": 6,
          "ticker": "VYM",
          "name": "Vanguard High Dividend Yield Index Fund ETF Shares",
          "status": "APROVADO",
          "score": 61.4,
          "price": 158.36,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Expense Ratio",
              "value": "0,04%"
            },
            {
              "label": "DY Bruto US",
              "value": "2,32%"
            },
            {
              "label": "DY Líq BR",
              "value": "1,62%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+3,1%"
            },
            {
              "label": "Vol 12m",
              "value": "11,2%"
            }
          ],
          "thesis": "Expense Ratio 0.04% a.a., DY Bruto 2.32% (Líquido BR 1.62% pós-30% WHT), Dividend CAGR 5a +3.1%.",
          "flags": []
        },
        {
          "rank": 7,
          "ticker": "VOO",
          "name": "Vanguard S&P 500 ETF",
          "status": "APROVADO",
          "score": 61.4,
          "price": 658.87,
          "fair_value": null,
          "mos_pct": null,
          "metrics": [
            {
              "label": "Expense Ratio",
              "value": "0,03%"
            },
            {
              "label": "DY Bruto US",
              "value": "1,13%"
            },
            {
              "label": "DY Líq BR",
              "value": "0,79%"
            },
            {
              "label": "Div CAGR 5a",
              "value": "+6,8%"
            },
            {
              "label": "Vol 12m",
              "value": "14,8%"
            }
          ],
          "thesis": "Expense Ratio 0.03% a.a., DY Bruto 1.13% (Líquido BR 0.79% pós-30% WHT), Dividend CAGR 5a +6.8%.",
          "flags": []
        }
      ]
    }
  ],
  "vetoed": [
    {
      "ticker": "BRCR11",
      "category": "FII Brasil",
      "price": "R$ 38,26",
      "reasons": [
        "ICSD médio dos devedores/locatários crítico (1.45x < 1,50x mínimo)",
        "Armadilha de obsolescência física: pé-direito livre 2.62m < 2,70m mínimo"
      ]
    },
    {
      "ticker": "DEVA11",
      "category": "FII Brasil",
      "price": "R$ 13,42",
      "reasons": [
        "Liquidez diária insuficiente (R$ 451,512 < R$ 800 mil)",
        "LTV da carteira de CRIs violado (74.0% > 65,0% teto KB)",
        "ICSD médio dos devedores/locatários crítico (1.12x < 1,50x mínimo)",
        "Alerta CVM 175: histórico de conflito / originação High-Yield estressada"
      ]
    },
    {
      "ticker": "HCTR11",
      "category": "FII Brasil",
      "price": "R$ 9,29",
      "reasons": [
        "Liquidez diária insuficiente (R$ 571,724 < R$ 800 mil)",
        "LTV da carteira de CRIs violado (76.0% > 65,0% teto KB)",
        "ICSD médio dos devedores/locatários crítico (1.05x < 1,50x mínimo)",
        "Alerta CVM 175: histórico de conflito / originação High-Yield estressada"
      ]
    },
    {
      "ticker": "HGPO11",
      "category": "FII Brasil",
      "price": "R$ 153,42",
      "reasons": [
        "Liquidez diária insuficiente (R$ 0 < R$ 800 mil)",
        "Ágio patrimonial excessivo (P/VP = 3.11 > 1,06)"
      ]
    },
    {
      "ticker": "IRDM11",
      "category": "FII Brasil",
      "price": "R$ 58,50",
      "reasons": [
        "Liquidez diária insuficiente (R$ 0 < R$ 800 mil)",
        "Spread sobre NTN-B 10Y insuficiente (-5.59% < +1,50% mínimo)",
        "LTV da carteira de CRIs violado (67.0% > 65,0% teto KB)",
        "ICSD médio dos devedores/locatários crítico (1.42x < 1,50x mínimo)"
      ]
    },
    {
      "ticker": "KNRI11",
      "category": "FII Brasil",
      "price": "R$ 148,78",
      "reasons": [
        "Spread sobre NTN-B 10Y insuficiente (+1.22% < +1,50% mínimo)"
      ]
    },
    {
      "ticker": "LVBI11",
      "category": "FII Brasil",
      "price": "R$ 102,34",
      "reasons": [
        "Spread sobre NTN-B 10Y insuficiente (+1.21% < +1,50% mínimo)"
      ]
    },
    {
      "ticker": "PVBI11",
      "category": "FII Brasil",
      "price": "R$ 63,37",
      "reasons": [
        "Spread sobre NTN-B 10Y insuficiente (-2.07% < +1,50% mínimo)",
        "Vacância estrutural elevada (31.9% > 15,0%)"
      ]
    },
    {
      "ticker": "RECT11",
      "category": "FII Brasil",
      "price": "R$ 31,40",
      "reasons": [
        "Liquidez diária insuficiente (R$ 352,467 < R$ 800 mil)",
        "ICSD médio dos devedores/locatários crítico (1.35x < 1,50x mínimo)",
        "Armadilha de obsolescência física: pé-direito livre 2.65m < 2,70m mínimo"
      ]
    },
    {
      "ticker": "XPLG11",
      "category": "FII Brasil",
      "price": "R$ 90,59",
      "reasons": [
        "Vacância estrutural elevada (16.5% > 15,0%)"
      ]
    },
    {
      "ticker": "XPML11",
      "category": "FII Brasil",
      "price": "R$ 85,03",
      "reasons": [
        "Spread sobre NTN-B 10Y insuficiente (-6.03% < +1,50% mínimo)",
        "Vacância estrutural elevada (91.8% > 15,0%)"
      ]
    },
    {
      "ticker": "ABEV3",
      "category": "Ação Brasil",
      "price": "R$ 16,26",
      "reasons": [
        "ALERTA RISCO SACADO (Caso Americanas): PMF = 202 dias vs mediana setorial 68d (+134d)"
      ]
    },
    {
      "ticker": "AURE3",
      "category": "Ação Brasil",
      "price": "R$ 12,67",
      "reasons": [
        "Lucro líquido negativo ou P/L inválido (LPA R$ -0.66)",
        "VETO CCR: Cash Conversion Ratio = 0.54 (< 0,60 mínimo — caixa não confirma EBITDA)",
        "Alavancagem Dívida Líquida/EBITDA = 4.70x (> 4.0x limite covenant)"
      ]
    },
    {
      "ticker": "B3SA3",
      "category": "Ação Brasil",
      "price": "R$ 15,66",
      "reasons": [
        "Sem Margem de Segurança no preço atual (R$ 15.66 >= Valor Justo R$ 7.31, MoS -53.3%)"
      ]
    },
    {
      "ticker": "BPAC11",
      "category": "Ação Brasil",
      "price": "R$ 56,93",
      "reasons": [
        "Sem Margem de Segurança no preço atual (R$ 56.93 >= Valor Justo R$ 25.62, MoS -55.0%)"
      ]
    },
    {
      "ticker": "CMIG4",
      "category": "Ação Brasil",
      "price": "R$ 11,21",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.46 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "COGN3",
      "category": "Ação Brasil",
      "price": "R$ 1,79",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.57 (< 0,60 mínimo — caixa não confirma EBITDA)",
        "ALERTA RISCO SACADO (Caso Americanas): PMF = 215 dias vs mediana setorial 68d (+147d)"
      ]
    },
    {
      "ticker": "CSAN3",
      "category": "Ação Brasil",
      "price": "R$ 3,70",
      "reasons": [
        "Lucro líquido negativo ou P/L inválido (LPA R$ -2.06)",
        "Alavancagem Dívida Líquida/EBITDA = 9.74x (> 3.5x limite covenant)"
      ]
    },
    {
      "ticker": "CSMG3",
      "category": "Ação Brasil",
      "price": "R$ 61,95",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.58 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "CURY3",
      "category": "Ação Brasil",
      "price": "R$ 27,95",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.58 (< 0,60 mínimo — caixa não confirma EBITDA)",
        "ALERTA RISCO SACADO (Caso Americanas): PMF = 112 dias vs mediana setorial 65d (+47d)"
      ]
    },
    {
      "ticker": "CXSE3",
      "category": "Ação Brasil",
      "price": "R$ 20,85",
      "reasons": [
        "Sem Margem de Segurança no preço atual (R$ 20.85 >= Valor Justo R$ 12.98, MoS -37.8%)"
      ]
    },
    {
      "ticker": "DIRR3",
      "category": "Ação Brasil",
      "price": "R$ 9,80",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.30 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "EGIE3",
      "category": "Ação Brasil",
      "price": "R$ 26,06",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.45 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "EQTL3",
      "category": "Ação Brasil",
      "price": "R$ 36,89",
      "reasons": [
        "Alavancagem Dívida Líquida/EBITDA = 4.17x (> 4.0x limite covenant)"
      ]
    },
    {
      "ticker": "GGBR4",
      "category": "Ação Brasil",
      "price": "R$ 26,33",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.59 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "GOAU4",
      "category": "Ação Brasil",
      "price": "R$ 11,84",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.58 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "ISAE4",
      "category": "Ação Brasil",
      "price": "R$ 26,81",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = -0.09 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "ITUB4",
      "category": "Ação Brasil",
      "price": "R$ 41,81",
      "reasons": [
        "Sem Margem de Segurança no preço atual (R$ 41.81 >= Valor Justo R$ 21.69, MoS -48.1%)"
      ]
    },
    {
      "ticker": "KEPL3",
      "category": "Ação Brasil",
      "price": "R$ 7,01",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.39 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "KLBN11",
      "category": "Ação Brasil",
      "price": "R$ 17,07",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.54 (< 0,60 mínimo — caixa não confirma EBITDA)",
        "ALERTA RISCO SACADO (Caso Americanas): PMF = 113 dias vs mediana setorial 58d (+55d)"
      ]
    },
    {
      "ticker": "MGLU3",
      "category": "Ação Brasil",
      "price": "R$ 9,40",
      "reasons": [
        "Lucro líquido negativo ou P/L inválido (LPA R$ -0.01)",
        "ALERTA RISCO SACADO (Caso Americanas): PMF = 155 dias vs mediana setorial 75d (+80d)"
      ]
    },
    {
      "ticker": "MRVE3",
      "category": "Ação Brasil",
      "price": "R$ 5,10",
      "reasons": [
        "Lucro líquido negativo ou P/L inválido (LPA R$ -1.00)",
        "Alavancagem Dívida Líquida/EBITDA = 212.96x (> 3.5x limite covenant)"
      ]
    },
    {
      "ticker": "PETR4",
      "category": "Ação Brasil",
      "price": "R$ 42,53",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.46 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "PRIO3",
      "category": "Ação Brasil",
      "price": "R$ 61,02",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = -0.30 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "RADL3",
      "category": "Ação Brasil",
      "price": "R$ 16,59",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.28 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "RAIZ4",
      "category": "Ação Brasil",
      "price": "R$ 16,54",
      "reasons": [
        "Lucro líquido negativo ou P/L inválido (LPA R$ -137.83)",
        "Alavancagem Dívida Líquida/EBITDA = 9.99x (> 4.0x limite covenant)"
      ]
    },
    {
      "ticker": "RANI3",
      "category": "Ação Brasil",
      "price": "R$ 8,16",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.56 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "RENT3",
      "category": "Ação Brasil",
      "price": "R$ 32,66",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.40 (< 0,60 mínimo — caixa não confirma EBITDA)",
        "ALERTA RISCO SACADO (Caso Americanas): PMF = 111 dias vs mediana setorial 62d (+49d)"
      ]
    },
    {
      "ticker": "SBSP3",
      "category": "Ação Brasil",
      "price": "R$ 29,80",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.10 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "SLCE3",
      "category": "Ação Brasil",
      "price": "R$ 17,17",
      "reasons": [
        "ALERTA RISCO SACADO (Caso Americanas): PMF = 107 dias vs mediana setorial 68d (+39d)"
      ]
    },
    {
      "ticker": "SUZB3",
      "category": "Ação Brasil",
      "price": "R$ 55,11",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.25 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "TIMS3",
      "category": "Ação Brasil",
      "price": "R$ 22,65",
      "reasons": [
        "Lucro líquido negativo ou P/L inválido (LPA R$ -0.09)",
        "ALERTA RISCO SACADO (Caso Americanas): PMF = 153 dias vs mediana setorial 85d (+68d)"
      ]
    },
    {
      "ticker": "UNIP6",
      "category": "Ação Brasil",
      "price": "R$ 52,31",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.49 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "VALE3",
      "category": "Ação Brasil",
      "price": "R$ 58,06",
      "reasons": [
        "Sem Margem de Segurança no preço atual (R$ 58.06 >= Valor Justo R$ 22.48, MoS -61.3%)"
      ]
    },
    {
      "ticker": "VIVT3",
      "category": "Ação Brasil",
      "price": "R$ 35,82",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.51 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "WEGE3",
      "category": "Ação Brasil",
      "price": "R$ 50,60",
      "reasons": [
        "VETO CCR: Cash Conversion Ratio = 0.52 (< 0,60 mínimo — caixa não confirma EBITDA)"
      ]
    },
    {
      "ticker": "BBSD11",
      "category": "ETF Brasil",
      "price": "R$ 129,05",
      "reasons": [
        "Liquidez média diária reduzida na B3 (R$ 144,480 < R$ 200 mil)"
      ]
    },
    {
      "ticker": "GOVE11",
      "category": "ETF Brasil",
      "price": "R$ 74,43",
      "reasons": [
        "Liquidez média diária reduzida na B3 (R$ 88,799 < R$ 200 mil)"
      ]
    },
    {
      "ticker": "SMAL11",
      "category": "ETF Brasil",
      "price": "R$ 105,54",
      "reasons": [
        "Exposição concentrada em Small Caps cíclicas domésticas sensíveis à NTN-B/Selic sem filtro de dividendos"
      ]
    },
    {
      "ticker": "ABBV",
      "category": "Ação EUA",
      "price": "US$ 294,48",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -4.46% < +2,0%)"
      ]
    },
    {
      "ticker": "ACN",
      "category": "Ação EUA",
      "price": "US$ 240,49",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -3.13% < +2,0%)"
      ]
    },
    {
      "ticker": "ADBE",
      "category": "Ação EUA",
      "price": "US$ 232,83",
      "reasons": [
        "Risco de Impairment de Goodwill elevado (43.6% do Ativo Total no 10-K)"
      ]
    },
    {
      "ticker": "AMGN",
      "category": "Ação EUA",
      "price": "US$ 469,24",
      "reasons": [
        "Cotação acima do Fair Value DCF (P/FV = 1.35x >= 1,00 — sem margem de segurança)"
      ]
    },
    {
      "ticker": "AMZN",
      "category": "Ação EUA",
      "price": "US$ 244,43",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -3.68% < +2,0%)"
      ]
    },
    {
      "ticker": "BKNG",
      "category": "Ação EUA",
      "price": "US$ 149,50",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -2.69% < +2,0%)"
      ]
    },
    {
      "ticker": "BLK",
      "category": "Ação EUA",
      "price": "US$ 1141,86",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -2.11% < +2,0%)"
      ]
    },
    {
      "ticker": "BRK-B",
      "category": "Ação EUA",
      "price": "US$ 579,32",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -2.71% < +2,0%)"
      ]
    },
    {
      "ticker": "COST",
      "category": "Ação EUA",
      "price": "US$ 1086,81",
      "reasons": [
        "Cotação acima do Fair Value DCF (P/FV = 2.44x >= 1,00 — sem margem de segurança)"
      ]
    },
    {
      "ticker": "CRM",
      "category": "Ação EUA",
      "price": "US$ 197,21",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -0.54% < +2,0%)",
        "Risco de Impairment de Goodwill elevado (51.6% do Ativo Total no 10-K)"
      ]
    },
    {
      "ticker": "CSCO",
      "category": "Ação EUA",
      "price": "US$ 94,20",
      "reasons": [
        "Risco de Impairment de Goodwill elevado (45.9% do Ativo Total no 10-K)"
      ]
    },
    {
      "ticker": "GOOGL",
      "category": "Ação EUA",
      "price": "US$ 273,10",
      "reasons": [
        "Cotação acima do Fair Value DCF (P/FV = 2.34x >= 1,00 — sem margem de segurança)"
      ]
    },
    {
      "ticker": "HD",
      "category": "Ação EUA",
      "price": "US$ 361,26",
      "reasons": [
        "Cotação acima do Fair Value DCF (P/FV = 1.43x >= 1,00 — sem margem de segurança)"
      ]
    },
    {
      "ticker": "INTC",
      "category": "Ação EUA",
      "price": "US$ 54,47",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -11.98% < +2,0%)",
        "Free Cash Flow (FCF) negativo no último exercício auditado"
      ]
    },
    {
      "ticker": "JNJ",
      "category": "Ação EUA",
      "price": "US$ 273,94",
      "reasons": [
        "Cotação acima do Fair Value DCF (P/FV = 1.21x >= 1,00 — sem margem de segurança)"
      ]
    },
    {
      "ticker": "KHC",
      "category": "Ação EUA",
      "price": "US$ 26,51",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -15.34% < +2,0%)"
      ]
    },
    {
      "ticker": "KO",
      "category": "Ação EUA",
      "price": "US$ 97,59",
      "reasons": [
        "FCF Payout insustentável (201.9% > 95% teto forense)"
      ]
    },
    {
      "ticker": "LOW",
      "category": "Ação EUA",
      "price": "US$ 235,65",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -2.30% < +2,0%)"
      ]
    },
    {
      "ticker": "MCD",
      "category": "Ação EUA",
      "price": "US$ 283,50",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -2.36% < +2,0%)"
      ]
    },
    {
      "ticker": "MDT",
      "category": "Ação EUA",
      "price": "US$ 96,06",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -0.05% < +2,0%)",
        "Risco de Impairment de Goodwill elevado (45.8% do Ativo Total no 10-K)"
      ]
    },
    {
      "ticker": "META",
      "category": "Ação EUA",
      "price": "US$ 609,89",
      "reasons": [
        "Cotação acima do Fair Value DCF (P/FV = 5.94x >= 1,00 — sem margem de segurança)"
      ]
    },
    {
      "ticker": "MO",
      "category": "Ação EUA",
      "price": "US$ 76,28",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -0.71% < +2,0%)",
        "FCF Payout insustentável (98.6% > 95% teto forense)"
      ]
    },
    {
      "ticker": "MRK",
      "category": "Ação EUA",
      "price": "US$ 140,29",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -3.36% < +2,0%)"
      ]
    },
    {
      "ticker": "MSFT",
      "category": "Ação EUA",
      "price": "US$ 489,93",
      "reasons": [
        "FCF Payout insustentável (883.2% > 95% teto forense)"
      ]
    },
    {
      "ticker": "PEP",
      "category": "Ação EUA",
      "price": "US$ 143,93",
      "reasons": [
        "FCF Payout insustentável (99.6% > 95% teto forense)"
      ]
    },
    {
      "ticker": "PFE",
      "category": "Ação EUA",
      "price": "US$ 28,46",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = -3.76% < +2,0%)",
        "FCF Payout insustentável (108.0% > 95% teto forense)"
      ]
    },
    {
      "ticker": "PG",
      "category": "Ação EUA",
      "price": "US$ 173,23",
      "reasons": [
        "Cotação acima do Fair Value DCF (P/FV = 1.09x >= 1,00 — sem margem de segurança)"
      ]
    },
    {
      "ticker": "QCOM",
      "category": "Ação EUA",
      "price": "US$ 168,66",
      "reasons": [
        "Cotação acima do Fair Value DCF (P/FV = 1.50x >= 1,00 — sem margem de segurança)"
      ]
    },
    {
      "ticker": "SPGI",
      "category": "Ação EUA",
      "price": "US$ 460,74",
      "reasons": [
        "Risco de Impairment de Goodwill elevado (59.6% do Ativo Total no 10-K)"
      ]
    },
    {
      "ticker": "TGT",
      "category": "Ação EUA",
      "price": "US$ 172,22",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = +3.24% < +2,0%)"
      ]
    },
    {
      "ticker": "TXN",
      "category": "Ação EUA",
      "price": "US$ 270,19",
      "reasons": [
        "FCF Payout insustentável (192.0% > 95% teto forense)"
      ]
    },
    {
      "ticker": "UNH",
      "category": "Ação EUA",
      "price": "US$ 346,19",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = +2.67% < +2,0%)"
      ]
    },
    {
      "ticker": "UPS",
      "category": "Ação EUA",
      "price": "US$ 111,47",
      "reasons": [
        "FCF Payout insustentável (113.3% > 95% teto forense)"
      ]
    },
    {
      "ticker": "VZ",
      "category": "Ação EUA",
      "price": "US$ 47,28",
      "reasons": [
        "Ausência de Economic Moat (Spread ROIC-WACC = +0.93% < +2,0%)"
      ]
    },
    {
      "ticker": "MOAT",
      "category": "ETF EUA",
      "price": "US$ 114,32",
      "reasons": [
        "Expense Ratio elevado (0.46% a.a. > 0,32% teto para ETF passivo EUA)"
      ]
    },
    {
      "ticker": "NOBL",
      "category": "ETF EUA",
      "price": "US$ 60,78",
      "reasons": [
        "Expense Ratio elevado (0.35% a.a. > 0,32% teto para ETF passivo EUA)"
      ]
    },
    {
      "ticker": "JEPI",
      "category": "ETF EUA",
      "price": "US$ 56,07",
      "reasons": [
        "Estrutura sintética via Equity-Linked Notes (covered calls): limita ganho de capital secular e sofre retenção cheia de 30% WHT para investidor BR",
        "Expense Ratio elevado (0.35% a.a. > 0,32% teto para ETF passivo EUA)"
      ]
    }
  ],
  "sources": [
    {
      "name": "BCB SGS & Olinda Focus",
      "scope": "Selic, IPCA 12m, PTAX, CDI e Expectativas Focus (R$ 0)"
    },
    {
      "name": "Tesouro Transparente CKAN CSV",
      "scope": "Curva real NTN-B e Prefixados para Svensson DU/252 (2026-11-19)"
    },
    {
      "name": "Fundamentus + brapi Public List",
      "scope": "576 FIIs e 998 Ações B3 varridos"
    },
    {
      "name": "SEC EDGAR Official XBRL API",
      "scope": "48 empresas EUA auditadas via 10-K/20-F XBRL"
    },
    {
      "name": "US Treasury + NY Fed + BLS API v1",
      "scope": "Curva soberana 1M–30Y, EFFR e CPI/Sticky Services"
    },
    {
      "name": "Yahoo Finance (yfinance .SA & US)",
      "scope": "Preços ajustados, dividendos 5 anos, ETFs e retornos diários"
    }
  ],
  "disclaimer": "Estudo analítico e quantitativo gerado deterministicamente em Python sob a ADR-001 (Zero Alucinação Quantitativa) com dados públicos gratuitos. Não constitui recomendação de compra ou venda de valores mobiliários. Toda decisão patrimonial exige aprovação humana explícita (Gate HITL)."
};
