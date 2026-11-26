# Tech Stack — `conselho-buffet-screener-squad`

- **Orquestração Multi-Agente:** Synkra AIOX 2.1+ (`conselho-buffet-screener-squad`, prefixo `/cbscreen`).
- **Motor Quantitativo:** Python 3.11+ isolado em `C:\Users\JUNIOR_2025\Projetos\conselho-buffet-screener\.venv` (`numpy`, `scipy`, `pandas`, `yfinance`, `openpyxl`, `beautifulsoup4`, `lxml`, `requests`).
- **Fontes de Dados Gratuitas (R$ 0):**
  - **Brasil:** BCB SGS REST API, BCB Olinda (Focus), Tesouro Transparente CKAN CSV, CVM Dados Abertos, Fundamentus Tabelas Públicas, `brapi.dev/api/quote/list`, `yfinance` (`.SA`).
  - **EUA:** SEC EDGAR Official XBRL API (`data.sec.gov`), US Treasury Official Daily Yield Curve CSV, NY Fed Markets API (`EFFR`), BLS Public API v1 (`CPI` / `Sticky Core`), `yfinance`.
- **Camada de Entrega:** Site HTML Interativo autocontido + Markdown Obsidian (Segundo Cérebro) + Excel `.xlsx` multi-abas.
