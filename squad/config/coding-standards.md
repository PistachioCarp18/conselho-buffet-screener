# Coding Standards — `conselho-buffet-screener-squad`

1. **ADR-001 (Zero Alucinação Quantitativa):** Nenhum indicador financeiro, múltiplo, taxa de desconto, spread ou preço-justo pode ser calculado pela LLM. Toda matemática vive nos motores Python (`src/engines/`).
2. **Rastreabilidade JSON:** Toda chamada a API externa deve salvar payload bruto/normalizado em `data/raw/` com `fetched_at` ISO-8601 e `source`.
3. **Custo Zero:** Apenas endpoints públicos gratuitos validados no Gate 1 (sem chaves pagas ou cartões de crédito).
4. **Convenções Financeiras:** Base `DU/252` e capitalização exponencial para curvas brasileiras; retenção na fonte de `30%` sobre dividendos americanos para investidor residente no Brasil.
