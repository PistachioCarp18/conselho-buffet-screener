# Conselho Buffet Screener Squad (`conselho-buffet-screener-squad`)

Squad Synkra AIOX 2.1+ (`slashPrefix: cbscreen`) especializado em **Varredura Fundamentalista e Valuation de Longo Prazo** em 3 frentes (**FIIs B3**, **Ações/ETFs B3** e **Ações/ETFs EUA**), combinando a ontologia **Nível 5 Dreyfus** do projeto **Conselho Buffet** com **cálculos determinísticos em Python (`ADR-001`)** e **APIs 100% gratuitas**.

## Arquitetura de Agentes

| Nível | Agente | Papel Operacional |
| :---: | :--- | :--- |
| **N1** | `@cio-buffet-chief` | Orquestrador SECI ("Ba"), decomposição de risco de Euler, Brier Score, Teste de Sangue e parecer SCQA (Minto). |
| **N2** | `@macro-topdown-analyst` | Regime macro Brasil/EUA, ETTJ Svensson (DU/252), BEIR, NKPC Híbrida e Regra de Taylor Inercial. |
| **N2** | `@fiis-br-specialist` | Avaliação de FIIs de Tijolo e Papel, Cap Rate Real, spread mínimo >= +1,5% sobre NTN-B longa, LTV/ICSD e obsolescência física. |
| **N2** | `@equities-etfs-br-specialist` | Avaliação de Ações e ETFs da B3 via FCFF, CCR (>= 0,60), Bazin (6%), Graham, WACC (g <= 2%) e Half-Kelly. |
| **N2** | `@equities-etfs-us-specialist` | Avaliação de Ações e ETFs dos EUA (NYSE/NASDAQ) via Economic Moat, Fair Value DCF, Dividend Growth, reconciliação GAAP/IFRS e 30% WHT. |
| **N3** | `@quant-data-worker` | Execução determinística dos coletores e motores Python (`conselho-buffet-screener/src/`) sobre APIs gratuitas. |
| **N3** | `@forensic-red-team-auditor` | Oposição forense obrigatória: detecta Risco Sacado (PMF), dividendos não recorrentes, CRIs estressados, Custom XBRL tags e *value traps*. |

## Execução

### Via CLI (Node Wrapper / Python `.venv`)
```powershell
node "C:\Users\JUNIOR_2025\Projetos\AIOX-Workspace\squads\conselho-buffet-screener-squad\scripts\run-sweep.js"
```
Ou diretamente pelo motor Python isolado:
```powershell
& "C:\Users\JUNIOR_2025\Projetos\conselho-buffet-screener\.venv\Scripts\python.exe" "C:\Users\JUNIOR_2025\Projetos\conselho-buffet-screener\src\run_full_sweep.py"
```

### Artefatos Gerados
1. **Site HTML Interativo:** `C:\Users\JUNIOR_2025\Projetos\conselho-buffet-screener\reports\index.html` (`Varredura-Conselho-Buffet-YYYY-MM-DD.html`)
2. **Dossiê Obsidian (Segundo Cérebro):** `G:\Meu Drive\Segundo Cérebro\20-Projetos\Conselho-Buffet\Varredura-Conselho-Buffet-YYYY-MM-DD.md`
3. **Planilha Consolidada Multi-Abas:** `C:\Users\JUNIOR_2025\Projetos\conselho-buffet-screener\reports\Varredura-Conselho-Buffet-YYYY-MM-DD.xlsx`
