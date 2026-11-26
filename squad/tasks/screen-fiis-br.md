---
task: "Screen Brazilian FIIs (Brick and Paper)"
responsavel: "@fiis-br-specialist"
responsavel_type: agent
atomic_layer: task
Entrada: |
  - macro_curves_json
  - b3_fiis_raw_json
Saida: |
  - fiis_br_candidates_json
Checklist:
  - "[ ] Cruzar dados Fundamentus, CVM INF_MENSAL e historico yfinance (.SA)"
  - "[ ] Calcular Cap Rate Real, P/VP, Preco Justo Implicito e Spread de DY sobre a NTN-B longa"
  - "[ ] Aplicar pre-filtro de liquidez, vacancia, LTV/ICSD de CRIs e risco de obsolescencia fisica"
  - "[ ] Persistir candidatos pre-selecionados e pre-vetados em fiis_br_candidates_json"
---

# *screen-fiis-br

Triagem fundamentalista determinística de Fundos Imobiliários de Tijolo e Papel na B3.

## Usage

```text
@fiis-br-specialist
*screen-fiis-br
```
