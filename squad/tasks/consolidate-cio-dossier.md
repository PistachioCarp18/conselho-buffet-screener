---
task: "Consolidate CIO Dossier, Risk Matrix, Obsidian Note, Excel and HTML Site"
responsavel: "@cio-buffet-chief"
responsavel_type: agent
atomic_layer: task
Entrada: |
  - macro_curves_json
  - forensic_audit_json
Saida: |
  - cio_final_dossier_bundle
Checklist:
  - "[ ] Estabilizar matriz de covariancia via Ledoit-Wolf Shrinkage e decompor risco via Teorema de Euler (MCR, ACR, RRC)"
  - "[ ] Executar Monte Carlo t-Student (v=4), CVaR 99% e Teste de Sangue (Underwater Duration <= 24 meses)"
  - "[ ] Estruturar parecer executivo na Piramide de Minto (SCQA) com Gate HITL"
  - "[ ] Exportar Site HTML Interativo, Nota Markdown no Segundo Cerebro e Planilha Excel (.xlsx)"
---

# *consolidate-cio-dossier

Consolidação fiduciária final do CIO com orçamento de risco transversal e exportação sincronizada em HTML, Markdown Obsidian e Excel.

## Usage

```text
@cio-buffet-chief
*consolidate-cio-dossier
```
