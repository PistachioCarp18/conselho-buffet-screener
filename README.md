# Conselho Buffet Screener (`conselho-buffet-screener`)

Motor quantitativo determinístico e Squad Synkra AIOX 2.1+ (`conselho-buffet-screener-squad`) para **Varredura Fundamentalista e Valuation de Longo Prazo** em 3 frentes (**FIIs B3**, **Ações & ETFs B3**, **Ações & ETFs EUA**), regido pela **ADR-001 (Zero Alucinação Quantitativa)** e alimentado exclusivamente por **APIs públicas gratuitas (R$ 0)**.

## Como Executar

```powershell
Set-Location "C:\Users\JUNIOR_2025\Projetos\conselho-buffet-screener"
.\.venv\Scripts\python.exe src\run_full_sweep.py
```

Ou via CLI do Squad AIOX:
```powershell
node "C:\Users\JUNIOR_2025\Projetos\AIOX-Workspace\squads\conselho-buffet-screener-squad\scripts\run-sweep.js"
```

## Testes Automatizados (`pytest`)
```powershell
.\.venv\Scripts\python.exe -m pytest --rootdir="C:\Users\JUNIOR_2025\Projetos\conselho-buffet-screener" tests\test_screener_pipeline.py -v
```

## Saídas Geradas (`reports/`)
- **`reports/index.html`** (`Varredura-Conselho-Buffet-YYYY-MM-DD.html`): Portal Web Interativo Institucional (SCQA, Curva Svensson SVG, 3 Frentes, Red Team Forense e Simulador de Aporte & Renda Passiva).
- **`reports/Varredura-Conselho-Buffet-YYYY-MM-DD.xlsx`**: Planilha consolidada com 8 abas formatadas.
- **`reports/Varredura-Conselho-Buffet-YYYY-MM-DD.md`** (e espelho automático em `G:\Meu Drive\Segundo Cérebro\20-Projetos\Conselho-Buffet\`): Dossiê Markdown compatível com Obsidian.
