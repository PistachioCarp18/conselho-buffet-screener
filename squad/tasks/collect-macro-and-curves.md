---
task: "Collect Macro Indicators and Fit Svensson ETTJ Curves"
responsavel: "@macro-topdown-analyst"
responsavel_type: agent
atomic_layer: task
Entrada: |
  - bcb_sgs_series
  - tesouro_transparente_csv
  - us_treasury_and_bls_series
Saida: |
  - macro_curves_json
Checklist:
  - "[ ] Coletar Selic, IPCA 12m, PTAX e Focus via BCB SGS/Olinda"
  - "[ ] Extrair taxas reais de NTN-B e Prefixados do Tesouro Transparente e ajustar modelo de Svensson (DU/252) + BEIR"
  - "[ ] Coletar curva soberana US Treasury (1M-30Y), NY Fed EFFR e BLS CPI/Sticky Core"
  - "[ ] Emitir diretriz Top-Down e taxas livres de risco (Rf_BR, NTNB_Longa, Rf_US10Y) em JSON"
---

# *collect-macro-and-curves

Executa ingestão macroeconômica determinística Brasil + EUA e calibra a ETTJ de Svensson (base `DU/252`).

## Usage

```text
@macro-topdown-analyst
*collect-macro-and-curves
```
