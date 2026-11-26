---
task: "Screen Brazilian Equities and B3 ETFs"
responsavel: "@equities-etfs-br-specialist"
responsavel_type: agent
atomic_layer: task
Entrada: |
  - macro_curves_json
  - b3_equities_etfs_raw_json
Saida: |
  - equities_etfs_br_candidates_json
Checklist:
  - "[ ] Calcular FCFF, Cash Conversion Ratio (CCR = FCFF / EBITDA) e PMF (Fornecedores / CPV * 365)"
  - "[ ] Calcular Preco Teto Bazin (6% sobre DPA recorrente 5a), Valor Intrinseco de Graham e DCF FCFF (g <= 2%)"
  - "[ ] Calcular dimensionamento Half-Kelly (f_brasil = f* / 2)"
  - "[ ] Avaliar ETFs listados na B3 (liquidez, taxa de administracao, dividendos/valor implícitos)"
---

# *screen-equities-etfs-br

Varredura determinística de Ações e ETFs da B3 focada em conversão real de caixa, dividendos recorrentes e margem de segurança.

## Usage

```text
@equities-etfs-br-specialist
*screen-equities-etfs-br
```
