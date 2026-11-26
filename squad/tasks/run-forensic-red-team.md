---
task: "Run Forensic Red Team Audit and Veto Filter"
responsavel: "@forensic-red-team-auditor"
responsavel_type: agent
atomic_layer: task
Entrada: |
  - fiis_br_candidates_json
  - equities_etfs_br_candidates_json
  - equities_etfs_us_candidates_json
Saida: |
  - forensic_audit_json
Checklist:
  - "[ ] Auditar PMF setorial (Risco Sacado), CCR < 0.60, alavancagem excessiva e dividendos extraordinarios na B3"
  - "[ ] Auditar spread < 1.5% sobre NTN-B, LTV/ICSD de CRIs e obsolescencia fisica nos FIIs"
  - "[ ] Auditar FCF Payout > 85%, Custom XBRL tags, ausencia de Moat e Price/FairValue >= 1.0 nos EUA"
  - "[ ] Segregar formalmente a Carteira Aprovada e o Registro Forense de Ativos Vetados"
---

# *run-forensic-red-team

Executa o protocolo adversarial Red Team sobre todos os ativos pré-selecionados, expurgando armadilhas de valor e riscos contábeis ocultos.

## Usage

```text
@forensic-red-team-auditor
*run-forensic-red-team
```
