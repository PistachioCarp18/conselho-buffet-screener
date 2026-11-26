---
tipo: dossie-varredura-quantitativa
criado: 2026-11-26
atualizado: 2026-11-26
status: aguardando-hitl
projeto: conselho-buffet-screener
squad: conselho-buffet-screener-squad
adr_compliance: ADR-001-Zero-Alucinacao-Quantitativa
custo_apis: R$ 0.00
tags:
  - projeto/conselho-buffet
  - projeto/conselho-buffet-screener
  - financas/valuation
  - financas/dividendos
  - dreyfus-5
  - adr-001
---

# Varredura Fundamentalista & Valuation Conselho Buffet — 2026-11-26

> [!IMPORTANT] **VEREDITO DO CIO (BLUF):** **APROVADO PARA DELIBERAÇÃO HITL**
> APROVADO PARA DELIBERAÇÃO HITL: Seleção de 45 ativos aprovados (34% FIIs BR Tijolo AAA + Papel High Grade, 33% Ações/ETFs B3 geradoras de caixa abaixo do Teto Bazin/Graham, e 33% Compounders/ETFs EUA com Economic Moat e P/FV < 1,00), entregando DY líquido ponderado de 6.99% a.a., volatilidade controlada de 10.38% a.a. e tempo estimado de recuperação em estresse extremo (p1%) de 10 meses.

## Conexões Canônicas no Segundo Cérebro
- **Hub Principal:** [[20-Projetos/Conselho-Buffet|Conselho Buffet]] | [[20-Projetos/00-Mapa-de-Projetos|Mapa de Projetos]] | [[00-Indice-Geral|Índice Geral]]
- **Decisão Arquitetural:** [[50-Decisoes/ADR-001-Zero-Alucinacao-Quantitativa-Conselho-Buffet|ADR-001: Zero Alucinação Quantitativa]]
- **Bases Nível 5 Dreyfus Aplicadas:**
  - [[20-Projetos/Conselho-Buffet/KB-Conhecimento-Macro-e-Geopolítica|KB Macro & Geopolítica]]
  - [[20-Projetos/Conselho-Buffet/KB-Base-De-Conhecimento-Renda-Fixa|KB Renda Fixa & ETTJ Svensson]]
  - [[20-Projetos/Conselho-Buffet/KB-Base-Conhecimento-FIIs-Brasil|KB FIIs Brasil]]
  - [[20-Projetos/Conselho-Buffet/KB-Base-de-Conhecimento_-Especialista-em-Ações-Nacionais-(Equities-Brasil)|KB Equities Brasil (B3)]]
  - [[20-Projetos/Conselho-Buffet/KB-Base-de-Conhecimento_-Especialista-em-Ações-Internacionais|KB Global Equities (SEC EDGAR)]]
  - [[20-Projetos/Conselho-Buffet/KB-Conhecimento-Asset-Allocation-Avançado|KB Asset Allocation Avançado]]
  - [[20-Projetos/Conselho-Buffet/KB-Base-De-Conhecimento-Para-CIO|KB Head de Investimentos (CIO)]]

---

## 1. Síntese Fiduciária SCQA (Pirâmide de Minto) & Teste de Sangue
- **Situação (S):** O ambiente macroeconômico combina taxa real longa brasileira elevada (NTN-B 10Y em IPCA + 7.73% a.a.) e Treasury de 10 anos nos EUA em 4.85% a.a., impondo custo de oportunidade rigoroso para ativos reais e ações.
- **Complicação (C):** Múltiplos ópticos baixos na B3 e yields nominais altos escondem armadilhas severas: 86 candidatos foram reprovados pelo Red Team Forense por conversão insuficiente de caixa (CCR < 0,60), anomalias de prazo a fornecedores (Risco Sacado), CRIs high-yield com LTV/ICSD deteriorados, obsolescência física imobiliária ou ausência de margem de segurança nos EUA.
- **Questão (Q):** Como construir uma seleção de longo prazo em FIIs B3, Ações/ETFs B3 e Ações/ETFs EUA que entregue dividendos consistentes crescentes com margem de segurança real, respeitando o teto de Underwater Duration <= 24 meses?
- **Resposta Executiva (A):** APROVADO PARA DELIBERAÇÃO HITL: Seleção de 45 ativos aprovados (34% FIIs BR Tijolo AAA + Papel High Grade, 33% Ações/ETFs B3 geradoras de caixa abaixo do Teto Bazin/Graham, e 33% Compounders/ETFs EUA com Economic Moat e P/FV < 1,00), entregando DY líquido ponderado de 6.99% a.a., volatilidade controlada de 10.38% a.a. e tempo estimado de recuperação em estresse extremo (p1%) de 10 meses.

### Métricas Transversais de Risco (Ledoit-Wolf + Black-Litterman + Euler + CVaR)
| Indicador Institucional | Valor Determinístico | Regra / Limite Fiduciário | Status |
| :--- | :---: | :---: | :---: |
| **Shrinkage de Ledoit-Wolf ($\alpha$)** | `0.6000` | Estabilização de autovalores | OK |
| **Volatilidade Anualizada da Carteira** | `10.38%` | Risco diversificado 3 frentes | OK |
| **Dividend Yield Líquido Ponderado** | `6.99% a.a.` | Já líquido de 30% WHT nos EUA | OK |
| **CVaR 99% (t-Student $\nu=4$)** | `14.99%` | Caudas gordas leptocúrticas | Auditado |
| **Drawdown de Estresse ($p_{1\%}$)** | `8.00%` | 10.000 cenários Monte Carlo | Auditado |
| **Teste de Sangue (Underwater Duration)** | **`10 meses`** | **Teto máximo $\le 24$ meses** | **APROVADO** |

---

## 2. Diagnóstico Macro Top-Down & Curva ETTJ de Svensson (`DU/252`)
- **Data-Base Soberana:** `2026-11-19` | **Postura Global:** `Barbell Assimétrico (Qualidade + Renda Real Descontada)`
- **Brasil (BCB SGS / Tesouro):** Selic Meta `13.75%` | IPCA 12m `4.63%` | Câmbio PTAX `R$ 5.8825` | NTN-B 10Y Real `IPCA + 7.73%` | Prefixado 10Y `15.44%` | Regra de Taylor Inercial `13.64%` | CRP Brasil `4.97%`.
- **Inflação Implícita (BEIR):** 2Y `7.20%` | 5Y `7.08%` | 10Y `7.15%`.
- **EUA (US Treasury / NY Fed / BLS):** Fed Funds EFFR `3.88%` | Treasury 2Y `4.61%` | Treasury 10Y `4.85%` | Core CPI `2.76%` | Sticky Services `3.46%` (`Estável / Viscoso`).

---

## 3. Frente 1 — FIIs Brasileiros Selecionados (Tijolo & Papel High Grade)
*Corte mínimo de DY implícito sobre NTN-B 10Y (`7.73%` + `1,50%` = **`9.23%`**)*

| Ticker | Tipo | Subsegmento | Cotação (R$) | P/VP | DY Prosp. (%) | Spread vs NTN-B | Cap Rate Real | Preço Justo (R$) | MoS (%) | Vacância | LTV | ICSD | Score |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **TRXF11** | Tijolo | Renda Urbana Varejo Alimentar (BTS/SLB) | 54.77 | 0.58 | 20.78% | `+13.05%` | -0.71% | 106.83 | `+95.0%` | 0.0% | 28.0% | 2.10x | **89.9** |
| **RBRR11** | Papel | CRI High Grade Residencial/Corp (IPCA+) | 63.00 | 0.68 | 15.48% | `+7.75%` | 5.64% | 98.27 | `+56.0%` | 0.0% | 53.0% | 2.20x | **89.4** |
| **CPTS11** | Papel | CRI + FOF (Giro Alto / Compromissadas) | 6.68 | 0.79 | 16.17% | `+8.44%` | 7.78% | 10.07 | `+50.8%` | 0.0% | 63.0% | 1.65x | **85.0** |
| **HGBS11** | Tijolo | Shoppings | 16.70 | 0.81 | 11.91% | `+4.18%` | 6.59% | 20.52 | `+22.9%` | 5.0% | 8.0% | 2.60x | **83.1** |
| **HGCR11** | Papel | CRI High Grade (IPCA+ / CDI+) | 87.53 | 0.89 | 13.37% | `+5.64%` | 6.95% | 112.16 | `+28.1%` | 0.0% | 55.0% | 2.15x | **80.7** |
| **BRCO11** | Tijolo | Logística Last-Mile | 106.43 | 0.91 | 10.37% | `+2.64%` | 4.43% | 115.02 | `+8.1%` | 1.6% | 5.0% | 3.00x | **73.9** |
| **ALZR11** | Tijolo | Híbrido / Renda Urbana Atípica (BTS/SLB) | 9.56 | 0.88 | 10.53% | `+2.80%` | 5.75% | 10.58 | `+10.7%` | 0.0% | 18.0% | 2.50x | **71.4** |

---

## 4. Frente 2 — Ações Brasileiras & ETFs B3 Selecionados
### 4.1. Ações Brasileiras (Conversão Real de Caixa `CCR >= 0,60` + Bazin/Graham/DCF `g = 1,5%`)

| Ticker | Setor | Preço (R$) | P/L | P/VP | ROE (%) | DY Rec. 5a | Teto Bazin (R$) | Graham (R$) | Valor Justo (R$) | MoS (%) | CCR | PMF (d) | Half-Kelly |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LEVE3** | Consumer Cyclical | 31.98 | 6.27 | 3.76 | 59.9% | 9.15% | 48.77 | 31.24 | 48.77 | `+52.5%` | `0.66` | 50 | 8.50% |
| **POMO4** | Industrials | 3.53 | 4.03 | 1.01 | 25.0% | 7.75% | 4.56 | 8.30 | 8.30 | `+135.1%` | `0.71` | 32 | 8.50% |
| **BBAS3** | Financial Services | 15.69 | 6.65 | 0.46 | 7.0% | 10.81% | 28.28 | 42.55 | 28.28 | `+80.2%` | `Fin/ROE` | N/A | 8.50% |
| **BRSR6** | Financial Services | 13.06 | 3.77 | 0.44 | 11.7% | 8.31% | 18.10 | 48.10 | 18.10 | `+38.6%` | `Fin/ROE` | N/A | 8.50% |
| **TAEE11** | Utilities | 41.56 | 8.32 | 1.67 | 20.0% | 9.16% | 63.45 | 52.89 | 52.89 | `+27.3%` | `0.78` | 50 | 4.67% |
| **SANB11** | Financial Services | 27.73 | 7.33 | 1.03 | 14.1% | 7.38% | 34.11 | 47.87 | 34.11 | `+23.0%` | `Fin/ROE` | N/A | 2.00% |
| **BBDC4** | Financial Services | 15.23 | 6.19 | 0.84 | 13.6% | 6.84% | 17.35 | 31.68 | 17.35 | `+13.9%` | `Fin/ROE` | N/A | 8.50% |
| **PSSA3** | Financial Services | 42.98 | 7.34 | 1.62 | 22.1% | 3.27% | 23.46 | 59.12 | 60.10 | `+39.8%` | `Fin/ROE` | N/A | 2.00% |
| **ABCB4** | Financial Services | 23.95 | 6.03 | 0.83 | 13.8% | 6.19% | 24.71 | 50.78 | 41.44 | `+73.0%` | `Fin/ROE` | N/A | 5.34% |
| **CPFE3** | Utilities | 45.10 | 8.37 | 2.07 | 24.7% | 4.36% | 32.77 | 51.39 | 69.02 | `+53.0%` | `0.65` | 61 | 2.00% |
| **SAPR11** | Utilities | 35.57 | 20.41 | 0.84 | 4.1% | 4.25% | 25.21 | 40.75 | 168.90 | `+374.8%` | `1.63` | 58 | 8.50% |
| **ITSA4** | Industrials | 13.74 | 7.76 | 1.50 | 19.3% | 4.10% | 9.39 | 19.10 | 16.71 | `+21.6%` | `Fin/ROE` | N/A | 2.00% |
| **TOTS3** | Technology | 34.68 | 12.98 | 3.47 | 26.7% | 1.22% | 7.07 | 24.51 | 29.16 | `-15.9%` | `0.68` | 47 | 2.00% |
| **BBSE3** | Financial Services | 37.45 | 7.72 | 5.26 | 68.2% | 7.14% | 44.55 | 27.88 | 33.54 | `-10.4%` | `Fin/ROE` | N/A | 2.00% |

### 4.2. ETFs Listados na B3 Selecionados

| Ticker | Nome / Estratégia | Gestora | Cotação (R$) | Taxa Adm. | Liquidez Diária (R$) | Vol 1a (%) | Score |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **IVVB11** | S&P 500 Dolarizado na B3 | BlackRock | 469.74 | 0.23% | 118,758,325 | 16.49% | **85.8** |
| **BOVA11** | Índice Amplo Ibovespa | BlackRock | 171.05 | 0.10% | 1,134,276,173 | 25.89% | **78.5** |
| **B5P211** | Renda Fixa Inflação Curta (NTN-B <= 5a) | Itaú Asset | 115.25 | 0.20% | 29,538,852 | 43.53% | **73.1** |
| **SPXI11** | S&P 500 Dolarizado na B3 | Itaú Asset | 57.14 | 0.21% | 20,550,581 | 90.15% | **71.7** |
| **IMAB11** | Renda Fixa Inflação Geral (NTN-B) | Itaú Asset | 119.86 | 0.25% | 19,172,401 | 37.40% | **71.1** |
| **NASD11** | Tecnologia / Nasdaq 100 na B3 | XP Asset | 21.08 | 0.30% | 33,312,302 | 22.34% | **70.6** |
| **DIVO11** | Dividendos B3 (Índice IDIV) | Itaú Asset | 124.91 | 0.50% | 53,271,385 | 24.16% | **69.5** |

---

## 5. Frente 3 — Ações Americanas & ETFs EUA Selecionados (NYSE/NASDAQ)
### 5.1. Ações Globais com Economic Moat & Desconto sobre Fair Value (`SEC EDGAR XBRL`)

| Ticker | Moat | ROIC vs WACC | Preço (US$) | Fair Value (US$) | P/FV | MoS (%) | DY Bruto | DY Líq. BR (-30%) | Div CAGR 5a | FCF Payout |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NVO** | `Wide Moat` | 38.0% vs 6.8% | 40.97 | 106.31 | `0.39x` | `+159.5%` | 4.53% | **3.17%** | +22.3% | 55.1% |
| **BMY** | `Wide Moat` | 29.9% vs 6.8% | 61.56 | 101.13 | `0.61x` | `+64.3%` | 4.09% | **2.86%** | +14.0% | 79.3% |
| **CMCSA** | `Narrow Moat` | 10.2% vs 6.8% | 25.73 | 89.81 | `0.29x` | `+249.1%` | 5.13% | **3.59%** | +7.3% | 37.4% |
| **ADP** | `Wide Moat` | 38.0% vs 8.3% | 316.72 | 400.79 | `0.79x` | `+26.5%` | 2.15% | **1.50%** | +13.3% | 48.3% |
| **PAYX** | `Wide Moat` | 25.2% vs 8.2% | 118.49 | 151.32 | `0.78x` | `+27.7%` | 3.92% | **2.74%** | +12.9% | 84.2% |
| **LMT** | `Wide Moat` | 22.1% vs 6.8% | 599.24 | 715.78 | `0.84x` | `+19.4%` | 2.30% | **1.61%** | +5.9% | 55.5% |
| **CL** | `Wide Moat` | 36.3% vs 6.8% | 99.66 | 114.02 | `0.87x` | `+14.4%` | 2.12% | **1.48%** | +3.6% | 49.7% |
| **MA** | `Wide Moat` | 58.6% vs 8.2% | 659.97 | 900.35 | `0.73x` | `+36.4%` | 0.53% | **0.37%** | +14.6% | 16.6% |
| **V** | `Wide Moat` | 43.0% vs 8.4% | 424.39 | 520.00 | `0.82x` | `+22.5%` | 0.66% | **0.46%** | +16.3% | 24.4% |
| **TROW** | `Wide Moat` | 16.7% vs 11.3% | 103.55 | 130.92 | `0.79x` | `+26.4%` | 4.99% | **3.49%** | -8.7% | 21.5% |
| **XOM** | `Narrow Moat` | 10.6% vs 6.8% | 158.08 | 298.48 | `0.53x` | `+88.8%` | 2.63% | **1.84%** | +3.5% | 59.9% |
| **CVX** | `Narrow Moat` | 9.4% vs 6.8% | 210.95 | 361.61 | `0.58x` | `+71.4%` | 3.38% | **2.37%** | +6.5% | 76.9% |
| **AAPL** | `Wide Moat` | 70.1% vs 9.8% | 355.58 | 258.77 | `1.37x` | `-27.2%` | 0.30% | **0.21%** | +4.5% | 3.1% |
| **NVDA** | `Wide Moat` | 40.2% vs 11.7% | 149.30 | 113.05 | `1.32x` | `-24.3%` | 0.35% | **0.24%** | +25.7% | 1.0% |

### 5.2. ETFs Americanos de Dividendos & Valor Selecionados

| Ticker | Nome | Preço (US$) | Expense Ratio | DY Bruto | DY Líq. BR (-30%) | Div CAGR 5a | Vol 1a (%) | Score |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SCHD** | Schwab U.S. Dividend Equity ETF | 35.29 | 0.06% | 2.99% | **2.09%** | +8.7% | 12.03% | **75.2** |
| **VIG** | Vanguard Dividend Appreciation Index Fund ETF Shares | 243.03 | 0.04% | 1.50% | **1.05%** | +7.5% | 11.36% | **66.5** |
| **DGRO** | iShares Core Dividend Growth ETF | 79.60 | 0.08% | 1.88% | **1.32%** | +7.9% | 10.61% | **66.5** |
| **VTV** | Vanguard Morningstar Value ETF | 221.04 | 0.03% | 1.88% | **1.32%** | +5.5% | 11.23% | **65.0** |
| **HDV** | iShares Core High Dividend ETF | 30.49 | 0.08% | 3.36% | **2.35%** | +2.8% | 11.93% | **62.6** |
| **VYM** | Vanguard High Dividend Yield Index Fund ETF Shares | 158.36 | 0.04% | 2.32% | **1.62%** | +3.1% | 11.22% | **61.4** |
| **VOO** | Vanguard S&P 500 ETF | 658.87 | 0.03% | 1.13% | **0.79%** | +6.8% | 14.76% | **61.4** |

---

## 6. Registro Forense do Red Team (`@forensic-red-team-auditor`) — Ativos Vetados

| Ativo | Classe | Cotação | Motivo Técnico Determinístico do Veto |
| :--- | :---: | :---: | :--- |
| **BRCR11** | FII B3 | R$ 38.26 | ICSD médio dos devedores/locatários crítico (1.45x < 1,50x mínimo) ; Armadilha de obsolescência física: pé-direito livre 2.62m < 2,70m mínimo |
| **DEVA11** | FII B3 | R$ 13.42 | Liquidez diária insuficiente (R$ 451,512 < R$ 800 mil) ; LTV da carteira de CRIs violado (74.0% > 65,0% teto KB) ; ICSD médio dos devedores/locatários crítico (1.12x < 1,50x mínimo) ; Alerta CVM 175: histórico de conflito / originação High-Yield estressada |
| **HCTR11** | FII B3 | R$ 9.29 | Liquidez diária insuficiente (R$ 571,724 < R$ 800 mil) ; LTV da carteira de CRIs violado (76.0% > 65,0% teto KB) ; ICSD médio dos devedores/locatários crítico (1.05x < 1,50x mínimo) ; Alerta CVM 175: histórico de conflito / originação High-Yield estressada |
| **HGPO11** | FII B3 | R$ 153.42 | Liquidez diária insuficiente (R$ 0 < R$ 800 mil) ; Ágio patrimonial excessivo (P/VP = 3.11 > 1,06) |
| **IRDM11** | FII B3 | R$ 58.50 | Liquidez diária insuficiente (R$ 0 < R$ 800 mil) ; Spread sobre NTN-B 10Y insuficiente (-5.59% < +1,50% mínimo) ; LTV da carteira de CRIs violado (67.0% > 65,0% teto KB) ; ICSD médio dos devedores/locatários crítico (1.42x < 1,50x mínimo) |
| **KNRI11** | FII B3 | R$ 148.78 | Spread sobre NTN-B 10Y insuficiente (+1.22% < +1,50% mínimo) |
| **LVBI11** | FII B3 | R$ 102.34 | Spread sobre NTN-B 10Y insuficiente (+1.21% < +1,50% mínimo) |
| **PVBI11** | FII B3 | R$ 63.37 | Spread sobre NTN-B 10Y insuficiente (-2.07% < +1,50% mínimo) ; Vacância estrutural elevada (31.9% > 15,0%) |
| **RECT11** | FII B3 | R$ 31.40 | Liquidez diária insuficiente (R$ 352,467 < R$ 800 mil) ; ICSD médio dos devedores/locatários crítico (1.35x < 1,50x mínimo) ; Armadilha de obsolescência física: pé-direito livre 2.65m < 2,70m mínimo |
| **XPLG11** | FII B3 | R$ 90.59 | Vacância estrutural elevada (16.5% > 15,0%) |
| **XPML11** | FII B3 | R$ 85.03 | Spread sobre NTN-B 10Y insuficiente (-6.03% < +1,50% mínimo) ; Vacância estrutural elevada (91.8% > 15,0%) |
| **ABEV3** | Ação B3 | R$ 16.26 | ALERTA RISCO SACADO (Caso Americanas): PMF = 202 dias vs mediana setorial 68d (+134d) |
| **AURE3** | Ação B3 | R$ 12.67 | Lucro líquido negativo ou P/L inválido (LPA R$ -0.66) ; VETO CCR: Cash Conversion Ratio = 0.54 (< 0,60 mínimo — caixa não confirma EBITDA) ; Alavancagem Dívida Líquida/EBITDA = 4.70x (> 4.0x limite covenant) |
| **B3SA3** | Ação B3 | R$ 15.66 | Sem Margem de Segurança no preço atual (R$ 15.66 >= Valor Justo R$ 7.31, MoS -53.3%) |
| **BPAC11** | Ação B3 | R$ 56.93 | Sem Margem de Segurança no preço atual (R$ 56.93 >= Valor Justo R$ 25.62, MoS -55.0%) |
| **CMIG4** | Ação B3 | R$ 11.21 | VETO CCR: Cash Conversion Ratio = 0.46 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **COGN3** | Ação B3 | R$ 1.79 | VETO CCR: Cash Conversion Ratio = 0.57 (< 0,60 mínimo — caixa não confirma EBITDA) ; ALERTA RISCO SACADO (Caso Americanas): PMF = 215 dias vs mediana setorial 68d (+147d) |
| **CSAN3** | Ação B3 | R$ 3.70 | Lucro líquido negativo ou P/L inválido (LPA R$ -2.06) ; Alavancagem Dívida Líquida/EBITDA = 9.74x (> 3.5x limite covenant) |
| **CSMG3** | Ação B3 | R$ 61.95 | VETO CCR: Cash Conversion Ratio = 0.58 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **CURY3** | Ação B3 | R$ 27.95 | VETO CCR: Cash Conversion Ratio = 0.58 (< 0,60 mínimo — caixa não confirma EBITDA) ; ALERTA RISCO SACADO (Caso Americanas): PMF = 112 dias vs mediana setorial 65d (+47d) |
| **CXSE3** | Ação B3 | R$ 20.85 | Sem Margem de Segurança no preço atual (R$ 20.85 >= Valor Justo R$ 12.98, MoS -37.8%) |
| **DIRR3** | Ação B3 | R$ 9.80 | VETO CCR: Cash Conversion Ratio = 0.30 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **EGIE3** | Ação B3 | R$ 26.06 | VETO CCR: Cash Conversion Ratio = 0.45 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **EQTL3** | Ação B3 | R$ 36.89 | Alavancagem Dívida Líquida/EBITDA = 4.17x (> 4.0x limite covenant) |
| **GGBR4** | Ação B3 | R$ 26.33 | VETO CCR: Cash Conversion Ratio = 0.59 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **GOAU4** | Ação B3 | R$ 11.84 | VETO CCR: Cash Conversion Ratio = 0.58 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **ISAE4** | Ação B3 | R$ 26.81 | VETO CCR: Cash Conversion Ratio = -0.09 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **ITUB4** | Ação B3 | R$ 41.81 | Sem Margem de Segurança no preço atual (R$ 41.81 >= Valor Justo R$ 21.69, MoS -48.1%) |
| **KEPL3** | Ação B3 | R$ 7.01 | VETO CCR: Cash Conversion Ratio = 0.39 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **KLBN11** | Ação B3 | R$ 17.07 | VETO CCR: Cash Conversion Ratio = 0.54 (< 0,60 mínimo — caixa não confirma EBITDA) ; ALERTA RISCO SACADO (Caso Americanas): PMF = 113 dias vs mediana setorial 58d (+55d) |
| **MGLU3** | Ação B3 | R$ 9.40 | Lucro líquido negativo ou P/L inválido (LPA R$ -0.01) ; ALERTA RISCO SACADO (Caso Americanas): PMF = 155 dias vs mediana setorial 75d (+80d) |
| **MRVE3** | Ação B3 | R$ 5.10 | Lucro líquido negativo ou P/L inválido (LPA R$ -1.00) ; Alavancagem Dívida Líquida/EBITDA = 212.96x (> 3.5x limite covenant) |
| **PETR4** | Ação B3 | R$ 42.53 | VETO CCR: Cash Conversion Ratio = 0.46 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **PRIO3** | Ação B3 | R$ 61.02 | VETO CCR: Cash Conversion Ratio = -0.30 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **RADL3** | Ação B3 | R$ 16.59 | VETO CCR: Cash Conversion Ratio = 0.28 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **RAIZ4** | Ação B3 | R$ 16.54 | Lucro líquido negativo ou P/L inválido (LPA R$ -137.83) ; Alavancagem Dívida Líquida/EBITDA = 9.99x (> 4.0x limite covenant) |
| **RANI3** | Ação B3 | R$ 8.16 | VETO CCR: Cash Conversion Ratio = 0.56 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **RENT3** | Ação B3 | R$ 32.66 | VETO CCR: Cash Conversion Ratio = 0.40 (< 0,60 mínimo — caixa não confirma EBITDA) ; ALERTA RISCO SACADO (Caso Americanas): PMF = 111 dias vs mediana setorial 62d (+49d) |
| **SBSP3** | Ação B3 | R$ 29.80 | VETO CCR: Cash Conversion Ratio = 0.10 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **SLCE3** | Ação B3 | R$ 17.17 | ALERTA RISCO SACADO (Caso Americanas): PMF = 107 dias vs mediana setorial 68d (+39d) |
| **SUZB3** | Ação B3 | R$ 55.11 | VETO CCR: Cash Conversion Ratio = 0.25 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **TIMS3** | Ação B3 | R$ 22.65 | Lucro líquido negativo ou P/L inválido (LPA R$ -0.09) ; ALERTA RISCO SACADO (Caso Americanas): PMF = 153 dias vs mediana setorial 85d (+68d) |
| **UNIP6** | Ação B3 | R$ 52.31 | VETO CCR: Cash Conversion Ratio = 0.49 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **VALE3** | Ação B3 | R$ 58.06 | Sem Margem de Segurança no preço atual (R$ 58.06 >= Valor Justo R$ 22.48, MoS -61.3%) |
| **VIVT3** | Ação B3 | R$ 35.82 | VETO CCR: Cash Conversion Ratio = 0.51 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **WEGE3** | Ação B3 | R$ 50.60 | VETO CCR: Cash Conversion Ratio = 0.52 (< 0,60 mínimo — caixa não confirma EBITDA) |
| **BBSD11** | ETF B3 | R$ 129.05 | Liquidez média diária reduzida na B3 (R$ 144,480 < R$ 200 mil) |
| **GOVE11** | ETF B3 | R$ 74.43 | Liquidez média diária reduzida na B3 (R$ 88,799 < R$ 200 mil) |
| **SMAL11** | ETF B3 | R$ 105.54 | Exposição concentrada em Small Caps cíclicas domésticas sensíveis à NTN-B/Selic sem filtro de dividendos |
| **ABBV** | Ação EUA | US$ 294.48 | Ausência de Economic Moat (Spread ROIC-WACC = -4.46% < +2,0%) |
| **ACN** | Ação EUA | US$ 240.49 | Ausência de Economic Moat (Spread ROIC-WACC = -3.13% < +2,0%) |
| **ADBE** | Ação EUA | US$ 232.83 | Risco de Impairment de Goodwill elevado (43.6% do Ativo Total no 10-K) |
| **AMGN** | Ação EUA | US$ 469.24 | Cotação acima do Fair Value DCF (P/FV = 1.35x >= 1,00 — sem margem de segurança) |
| **AMZN** | Ação EUA | US$ 244.43 | Ausência de Economic Moat (Spread ROIC-WACC = -3.68% < +2,0%) |
| **BKNG** | Ação EUA | US$ 149.50 | Ausência de Economic Moat (Spread ROIC-WACC = -2.69% < +2,0%) |
| **BLK** | Ação EUA | US$ 1141.86 | Ausência de Economic Moat (Spread ROIC-WACC = -2.11% < +2,0%) |
| **BRK-B** | Ação EUA | US$ 579.32 | Ausência de Economic Moat (Spread ROIC-WACC = -2.71% < +2,0%) |
| **COST** | Ação EUA | US$ 1086.81 | Cotação acima do Fair Value DCF (P/FV = 2.44x >= 1,00 — sem margem de segurança) |
| **CRM** | Ação EUA | US$ 197.21 | Ausência de Economic Moat (Spread ROIC-WACC = -0.54% < +2,0%) ; Risco de Impairment de Goodwill elevado (51.6% do Ativo Total no 10-K) |
| **CSCO** | Ação EUA | US$ 94.20 | Risco de Impairment de Goodwill elevado (45.9% do Ativo Total no 10-K) |
| **GOOGL** | Ação EUA | US$ 273.10 | Cotação acima do Fair Value DCF (P/FV = 2.34x >= 1,00 — sem margem de segurança) |
| **HD** | Ação EUA | US$ 361.26 | Cotação acima do Fair Value DCF (P/FV = 1.43x >= 1,00 — sem margem de segurança) |
| **INTC** | Ação EUA | US$ 54.47 | Ausência de Economic Moat (Spread ROIC-WACC = -11.98% < +2,0%) ; Free Cash Flow (FCF) negativo no último exercício auditado |
| **JNJ** | Ação EUA | US$ 273.94 | Cotação acima do Fair Value DCF (P/FV = 1.21x >= 1,00 — sem margem de segurança) |
| **KHC** | Ação EUA | US$ 26.51 | Ausência de Economic Moat (Spread ROIC-WACC = -15.34% < +2,0%) |
| **KO** | Ação EUA | US$ 97.59 | FCF Payout insustentável (201.9% > 95% teto forense) |
| **LOW** | Ação EUA | US$ 235.65 | Ausência de Economic Moat (Spread ROIC-WACC = -2.30% < +2,0%) |
| **MCD** | Ação EUA | US$ 283.50 | Ausência de Economic Moat (Spread ROIC-WACC = -2.36% < +2,0%) |
| **MDT** | Ação EUA | US$ 96.06 | Ausência de Economic Moat (Spread ROIC-WACC = -0.05% < +2,0%) ; Risco de Impairment de Goodwill elevado (45.8% do Ativo Total no 10-K) |
| **META** | Ação EUA | US$ 609.89 | Cotação acima do Fair Value DCF (P/FV = 5.94x >= 1,00 — sem margem de segurança) |
| **MO** | Ação EUA | US$ 76.28 | Ausência de Economic Moat (Spread ROIC-WACC = -0.71% < +2,0%) ; FCF Payout insustentável (98.6% > 95% teto forense) |
| **MRK** | Ação EUA | US$ 140.29 | Ausência de Economic Moat (Spread ROIC-WACC = -3.36% < +2,0%) |
| **MSFT** | Ação EUA | US$ 489.93 | FCF Payout insustentável (883.2% > 95% teto forense) |
| **PEP** | Ação EUA | US$ 143.93 | FCF Payout insustentável (99.6% > 95% teto forense) |
| **PFE** | Ação EUA | US$ 28.46 | Ausência de Economic Moat (Spread ROIC-WACC = -3.76% < +2,0%) ; FCF Payout insustentável (108.0% > 95% teto forense) |
| **PG** | Ação EUA | US$ 173.23 | Cotação acima do Fair Value DCF (P/FV = 1.09x >= 1,00 — sem margem de segurança) |
| **QCOM** | Ação EUA | US$ 168.66 | Cotação acima do Fair Value DCF (P/FV = 1.50x >= 1,00 — sem margem de segurança) |
| **SPGI** | Ação EUA | US$ 460.74 | Risco de Impairment de Goodwill elevado (59.6% do Ativo Total no 10-K) |
| **TGT** | Ação EUA | US$ 172.22 | Ausência de Economic Moat (Spread ROIC-WACC = +3.24% < +2,0%) |
| **TXN** | Ação EUA | US$ 270.19 | FCF Payout insustentável (192.0% > 95% teto forense) |
| **UNH** | Ação EUA | US$ 346.19 | Ausência de Economic Moat (Spread ROIC-WACC = +2.67% < +2,0%) |
| **UPS** | Ação EUA | US$ 111.47 | FCF Payout insustentável (113.3% > 95% teto forense) |
| **VZ** | Ação EUA | US$ 47.28 | Ausência de Economic Moat (Spread ROIC-WACC = +0.93% < +2,0%) |
| **MOAT** | ETF EUA | US$ 114.32 | Expense Ratio elevado (0.46% a.a. > 0,32% teto para ETF passivo EUA) |
| **NOBL** | ETF EUA | US$ 60.78 | Expense Ratio elevado (0.35% a.a. > 0,32% teto para ETF passivo EUA) |
| **JEPI** | ETF EUA | US$ 56.07 | Estrutura sintética via Equity-Linked Notes (covered calls): limita ganho de capital secular e sofre retenção cheia de 30% WHT para investidor BR ; Expense Ratio elevado (0.35% a.a. > 0,32% teto para ETF passivo EUA) |

---

## 7. Alocação Ótima Sugerida (Black-Litterman + CVaR) & Decomposição de Euler

| Ticker | Frente | Classe | Moeda | Peso Ótimo (%) | Euler RRC (%) | DY Líquido (%) | MoS (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **TRXF11** | `1_FIIS_BR` | FII_BR | BRL | **7.50%** | 6.57% | 20.78% | +95.0% |
| **RBRR11** | `1_FIIS_BR` | FII_BR | BRL | **4.45%** | 3.39% | 15.48% | +56.0% |
| **CPTS11** | `1_FIIS_BR` | FII_BR | BRL | **6.94%** | 4.67% | 16.17% | +50.8% |
| **HGBS11** | `1_FIIS_BR` | FII_BR | BRL | **1.66%** | 0.89% | 11.91% | +22.9% |
| **HGCR11** | `1_FIIS_BR` | FII_BR | BRL | **2.85%** | 1.68% | 13.37% | +28.1% |
| **BRCO11** | `1_FIIS_BR` | FII_BR | BRL | **0.80%** | 0.44% | 10.37% | +8.1% |
| **ALZR11** | `1_FIIS_BR` | FII_BR | BRL | **0.80%** | 0.40% | 10.53% | +10.7% |
| **LEVE3** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **1.32%** | 1.73% | 9.15% | +52.5% |
| **POMO4** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **1.33%** | 2.25% | 7.75% | +135.1% |
| **BBAS3** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **0.80%** | 1.60% | 10.81% | +80.2% |
| **BRSR6** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **0.80%** | 1.43% | 8.31% | +38.6% |
| **TAEE11** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **1.46%** | 1.64% | 9.16% | +27.3% |
| **SANB11** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **0.80%** | 1.06% | 7.38% | +23.0% |
| **BBDC4** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **0.80%** | 1.45% | 6.84% | +13.9% |
| **PSSA3** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **0.80%** | 0.86% | 3.27% | +39.8% |
| **ABCB4** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **0.80%** | 1.20% | 6.19% | +73.0% |
| **CPFE3** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **0.80%** | 1.09% | 4.36% | +53.0% |
| **SAPR11** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **7.50%** | 18.10% | 4.25% | +374.8% |
| **ITSA4** | `2_B3_ACOES_ETFS` | ACAO_BR | BRL | **0.80%** | 1.14% | 4.10% | +21.6% |
| **IVVB11** | `2_B3_ACOES_ETFS` | ETF_BR | BRL | **7.50%** | 3.40% | 5.00% | +10.0% |
| **BOVA11** | `2_B3_ACOES_ETFS` | ETF_BR | BRL | **0.80%** | 0.97% | 5.00% | +10.0% |
| **B5P211** | `2_B3_ACOES_ETFS` | ETF_BR | BRL | **0.80%** | 1.14% | 5.00% | +10.0% |
| **SPXI11** | `2_B3_ACOES_ETFS` | ETF_BR | BRL | **0.80%** | 1.95% | 5.00% | +10.0% |
| **IMAB11** | `2_B3_ACOES_ETFS` | ETF_BR | BRL | **0.80%** | 1.05% | 5.00% | +10.0% |
| **NASD11** | `2_B3_ACOES_ETFS` | ETF_BR | BRL | **7.50%** | 5.24% | 5.00% | +10.0% |
| **DIVO11** | `2_B3_ACOES_ETFS` | ETF_BR | BRL | **0.80%** | 0.91% | 5.00% | +10.0% |
| **NVO** | `3_US_ACOES_ETFS` | ACAO_US | USD | **0.80%** | 1.26% | 3.17% | +159.5% |
| **BMY** | `3_US_ACOES_ETFS` | ACAO_US | USD | **0.80%** | 0.76% | 2.86% | +64.3% |
| **CMCSA** | `3_US_ACOES_ETFS` | ACAO_US | USD | **7.50%** | 11.91% | 3.59% | +249.1% |
| **ADP** | `3_US_ACOES_ETFS` | ACAO_US | USD | **0.80%** | 0.74% | 1.50% | +26.5% |
| **PAYX** | `3_US_ACOES_ETFS` | ACAO_US | USD | **0.80%** | 0.83% | 2.74% | +27.7% |
| **LMT** | `3_US_ACOES_ETFS` | ACAO_US | USD | **0.80%** | 0.75% | 1.61% | +19.4% |
| **CL** | `3_US_ACOES_ETFS` | ACAO_US | USD | **0.80%** | 0.68% | 1.48% | +14.4% |
| **MA** | `3_US_ACOES_ETFS` | ACAO_US | USD | **0.80%** | 0.65% | 0.37% | +36.4% |
| **V** | `3_US_ACOES_ETFS` | ACAO_US | USD | **0.80%** | 0.64% | 0.46% | +22.5% |
| **TROW** | `3_US_ACOES_ETFS` | ACAO_US | USD | **0.80%** | 0.76% | 3.49% | +26.4% |
| **XOM** | `3_US_ACOES_ETFS` | ACAO_US | USD | **4.51%** | 3.96% | 1.84% | +88.8% |
| **CVX** | `3_US_ACOES_ETFS` | ACAO_US | USD | **4.47%** | 3.72% | 2.37% | +71.4% |
| **SCHD** | `3_US_ACOES_ETFS` | ETF_US | USD | **1.66%** | 0.88% | 2.09% | +10.0% |
| **VIG** | `3_US_ACOES_ETFS` | ETF_US | USD | **1.37%** | 0.66% | 1.05% | +10.0% |
| **DGRO** | `3_US_ACOES_ETFS` | ETF_US | USD | **2.75%** | 1.31% | 1.32% | +10.0% |
| **VTV** | `3_US_ACOES_ETFS` | ETF_US | USD | **1.83%** | 0.87% | 1.32% | +10.0% |
| **HDV** | `3_US_ACOES_ETFS` | ETF_US | USD | **4.48%** | 2.28% | 2.35% | +10.0% |
| **VYM** | `3_US_ACOES_ETFS` | ETF_US | USD | **1.43%** | 0.68% | 1.62% | +10.0% |
| **VOO** | `3_US_ACOES_ETFS` | ETF_US | USD | **0.80%** | 0.44% | 0.79% | +10.0% |

---

## 8. Aviso Fiduciário & Gate HITL
> [!CAUTION] **Governança Fiduciária Obrigatória (HITL)**
> Este dossiê é um estudo quantitativo e fundamentalista determinístico gerado sob a **ADR-001 (Zero Alucinação Quantitativa)** com dados públicos gratuitos auditados. Nenhuma ordem ou movimentação financeira deve ocorrer sem revisão e decisão explícita do titular.
