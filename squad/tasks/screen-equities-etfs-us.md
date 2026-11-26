---
task: "Screen US Equities and US Dividend Value ETFs"
responsavel: "@equities-etfs-us-specialist"
responsavel_type: agent
atomic_layer: task
Entrada: |
  - macro_curves_json
  - us_equities_etfs_raw_json
Saida: |
  - equities_etfs_us_candidates_json
Checklist:
  - "[ ] Extrair fatos auditados XBRL da SEC EDGAR (10-K/10-Q) e reconciliar US GAAP vs IFRS"
  - "[ ] Classificar Economic Moat (Wide / Narrow / None) via spread ROIC vs WACC"
  - "[ ] Calcular Fair Value DCF 2 estagios (estilo Morningstar), FCF Payout e DY Liquido BR (apos 30% WHT)"
  - "[ ] Avaliar ETFs americanos de dividendos e valor (SCHD, VIG, VYM, DGRO, NOBL, HDV, DGRW)"
---

# *screen-equities-etfs-us

Varredura determinística de Ações e ETFs americanos (NYSE/NASDAQ) com foco em Economic Moat, Dividend Growth e desconto frente ao Fair Value.

## Usage

```text
@equities-etfs-us-specialist
*screen-equities-etfs-us
```
