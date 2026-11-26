# AGENTS.md — Governança do Projeto `conselho-buffet-screener`

## 1. Identidade e Escopo do Projeto
- **Slug Canônico:** `conselho-buffet-screener`
- **Caminho Raiz:** `C:\Users\JUNIOR_2025\Projetos\conselho-buffet-screener\`
- **Squad AIOX Associado:** `C:\Users\JUNIOR_2025\Projetos\AIOX-Workspace\squads\conselho-buffet-screener-squad\` (espelhado em `./squad/`).
- **Missão:** Varredura fundamentalista determinística e valuation de longo prazo (margem de segurança estilo Morningstar / Bazin / Graham) em **3 frentes**:
  1. **FIIs Brasileiros (B3):** Tijolo e Papel (P/VP, Cap Rate Real, spread mínimo sobre NTN-B longa >= +1,5%, LTV/ICSD de CRIs e auditoria de obsolescência física).
  2. **Ações Brasileiras + ETFs Brasileiros (B3):** Lucros e dividendos recorrentes, ETTJ/Svensson (base DU/252), FCFF & Cash Conversion Ratio (`CCR >= 0,60`, veto se `< 0,60`), detecção forense de Risco Sacado via PMF, `g <= 2,0%` no Valor Terminal (veto se `g > 3%`), Preço Teto Bazin (6% real/ajustado) e Valor Intrínseco de Graham.
  3. **Ações Americanas + ETFs Americanos (NYSE/NASDAQ):** Economic Moat (amplo/estreito), Dividend Growth sustentável, desconto frente ao Fair Value (DCF/Morningstar), reconciliação US GAAP vs. IFRS, FCF Payout e tributação de **30% withholding tax** na fonte sobre dividendos para investidor brasileiro.

## 2. Guardrails Invioláveis

### 2.1. ADR-001 — Zero Alucinação Quantitativa
- **Nenhum número, cotação, múltiplo, spread, WACC, Cap Rate, CCR, PMF ou Fair Value pode ser calculado ou estimado pela LLM.**
- Todo cálculo matemático deve ser executado **estritamente por scripts Python determinísticos** dentro de `.venv` (`src/`), persistindo JSONs auditáveis com `timestamp` e `source_api` em `data/raw/` e `data/processed/`.
- A camada cognitiva dos agentes atua exclusivamente na interpretação de regimes, auditoria forense (Red Teaming), síntese MECE/SCQA e deliberação fiduciária sobre os JSONs gerados.

### 2.2. Custo Zero de APIs (Zero Paid APIs)
- É estritamente proibido acoplar APIs pagas ou que exijam cartão de crédito.
- Utilize apenas fontes públicas, governamentais e bibliotecas open-source gratuitas validadas no Gate 1 (BCB SGS, Tesouro Direto / CVM Dados Abertos, `yfinance`, SEC EDGAR XBRL API oficial com `User-Agent` institucional, FRED Graph CSV público, `brapi.dev` camada pública sem chave).

### 2.3. Isolamento Estrito e Preservação do Legado
- O diretório `C:\Users\JUNIOR_2025\Documents\Conselho_Buffet\` é **SOMENTE LEITURA** (referência histórica das KBs e motores originais). Jamais grave, edite ou mova arquivos naquele repositório.
- Todo desenvolvimento, cache, teste e artefato intermediário ocorre exclusivamente dentro de `C:\Users\JUNIOR_2025\Projetos\conselho-buffet-screener\`.

### 2.4. Caráter Analítico e Gate HITL Obrigatório
- Todo relatório e planilha gerados possuem caráter estritamente analítico e de pesquisa quantitativa, exigindo validação humana explícita (**Human-in-the-Loop**) antes de qualquer alocação patrimonial.

## 3. Vinculação com o Segundo Cérebro (Obsidian)
- **Cofre Canônico:** `G:\Meu Drive\Segundo Cérebro\`
- **Cluster Temático:** `G:\Meu Drive\Segundo Cérebro\20-Projetos\Conselho-Buffet\`
- **Decisão Arquitetural:** `[[50-Decisoes/ADR-001-Zero-Alucinacao-Quantitativa-Conselho-Buffet]]`
- **Bases Canônicas Herdadas (Nível 5 Dreyfus):**
  - `[[20-Projetos/Conselho-Buffet/KB-Conhecimento-Macro-e-Geopolítica]]`
  - `[[20-Projetos/Conselho-Buffet/KB-Base-Conhecimento-FIIs-Brasil]]`
  - `[[20-Projetos/Conselho-Buffet/KB-Base-de-Conhecimento_-Especialista-em-Ações-Nacionais-(Equities-Brasil)]]`
  - `[[20-Projetos/Conselho-Buffet/KB-Base-de-Conhecimento_-Especialista-em-Ações-Internacionais]]`
  - `[[20-Projetos/Conselho-Buffet/KB-Base-De-Conhecimento-Renda-Fixa]]`
  - `[[20-Projetos/Conselho-Buffet/KB-Conhecimento-Asset-Allocation-Avançado]]`
  - `[[20-Projetos/Conselho-Buffet/KB-Base-De-Conhecimento-Para-CIO]]`
- Ao concluir varreduras ou evoluções estruturais, sincronize via `G:\Meu Drive\Segundo Cérebro\_sistema\cerebro.py registrar-tarefa`.
