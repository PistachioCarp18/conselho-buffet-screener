# Design System & Especificação UX/UI — Conselho Buffet Screener (Top 7 × 7)

> **Squads Responsáveis:** `design-system-squad` · `ux-ui-design-squad` · `mobile-qa-layout-squad`  
> **Padrão Estético:** Institutional Private Banking / Equity Research Dossier  
> **Arquitetura:** HTML5 + CSS3 + Vanilla JS (zero build step, zero CDN externo, 100% estático na Vercel)

---

## 1. Direção Estética & Princípios

1. **Sobriedade Institucional (Private Banking):** Superfícies em camadas com contraste refinado, bordas finas (`1px`), hierarquia editorial clara e paleta baseada em papel alabastro quente (modo claro) e obsidiana profunda (modo escuro), com acentos em **Esmeralda Institucional** e **Ouro/Bronze Antigo**.
2. **Precisão Numérica (Tabular Research):** Todos os preços, yields, spreads, scores, margens de segurança (MoS) e percentuais utilizam fonte monoespaçada com `font-variant-numeric: tabular-nums` para alinhamento vertical rigoroso.
3. **Semântica Fiduciária Imediata:** Status do motor quantitativo ADR-001 sempre explícitos com badges de alto contraste:
   - `APROVADO` — Verde esmeralda institucional
   - `WATCHLIST` — Âmbar/ouro antigo
   - `VETADO` — Carmim sóbrio
4. **Zero Dependência Externa:** Sem Google Fonts, sem CDNs de ícones ou gráficos. Gráficos de curvas de juros (Svensson BR e US Treasury) e Alocação vs. Euler RRC são renderizados em **SVG vetorial nativo interativo** (com tooltip dinâmico em hover/foco/toque).

---

## 2. Tipografia (System Font Stack Editorial)

| Função | Stack | Uso |
| :--- | :--- | :--- |
| **Editorial / Títulos** | `'Iowan Old Style', 'Palatino Linotype', 'Book Antiqua', Georgia, serif` | H1 do dossiê, títulos de seção, veredito CIO |
| **Interface / Corpo** | `Inter, 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif` | Labels, navegação, teses, badges, controles |
| **Numérico / Dados** | `'Cascadia Code', 'JetBrains Mono', 'SFMono-Regular', Consolas, monospace` | Preços, Fair Value, MoS, Score, P/VP, DY, Curvas |

---

## 3. Tokens de Cor & Matriz de Contraste WCAG 2.1 AA

Todos os pares de texto/superfície atendem ou superam **WCAG 2.1 AA (≥ 4.5:1)** em ambos os temas (a maioria atinge **AAA ≥ 7.0:1**).

### Tema Claro (`[data-theme="light"]`)

| Token | Hex | Uso | Superfície Base | Razão de Contraste | Nível WCAG |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `--bg-canvas` | `#F7F6F2` | Fundo principal (papel editorial) | — | — | — |
| `--bg-surface` | `#FFFFFF` | Cards e painéis elevados | — | — | — |
| `--bg-surface-alt` | `#EFECE4` | Cabeçalhos de tabela, recessos | — | — | — |
| `--text-primary` | `#121820` | Títulos, tickers, valores primários | `#FFFFFF` / `#F7F6F2` / `#EFECE4` | `17.95:1` / `16.63:1` / `15.21:1` | **AAA** |
| `--text-secondary` | `#444E5B` | Descrições, teses, subtítulos | `#FFFFFF` / `#F7F6F2` / `#EFECE4` | `8.45:1` / `7.83:1` / `7.16:1` | **AAA** |
| `--text-muted` | `#596370` | Metadados, rótulos de KPI, eixos SVG | `#FFFFFF` / `#F7F6F2` / `#EFECE4` | `6.10:1` / `5.66:1` / `5.17:1` | **AA+** |
| `--accent-emerald` | `#0D5E46` | Acento principal, botão ativo, links | `#FFFFFF` / `#F7F6F2` | `7.78:1` / `7.21:1` | **AAA** |
| `--on-accent` | `#FFFFFF` | Texto sobre botão `--accent-emerald` | `#0D5E46` | `7.78:1` | **AAA** |
| `--accent-gold` | `#7D5A12` | Destaques executivos, pódio #1 | `#FFFFFF` / `#F7F6F2` | `6.29:1` / `5.83:1` | **AA+** |
| Badge `APROVADO` | `#0A4F3B` em `#E3F3EC` | Status aprovado | `#E3F3EC` | `8.00:1` | **AAA** |
| Badge `WATCHLIST` | `#6E4B07` em `#FBF1DC` | Status monitoramento | `#FBF1DC` | `6.69:1` | **AA+** |
| Badge `VETADO` | `#8F1D22` em `#FCE8E8` | Status vetado (Red Team) | `#FCE8E8` | `7.21:1` | **AAA** |

### Tema Escuro (`[data-theme="dark"]`)

| Token | Hex | Uso | Superfície Base | Razão de Contraste | Nível WCAG |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `--bg-canvas` | `#0B1016` | Fundo principal (obsidiana) | — | — | — |
| `--bg-surface` | `#121923` | Cards e painéis elevados | — | — | — |
| `--bg-surface-alt` | `#1A2330` | Cabeçalhos de tabela, recessos | — | — | — |
| `--text-primary` | `#F1F3F6` | Títulos, tickers, valores primários | `#0B1016` / `#121923` / `#1A2330` | `17.07:1` / `15.65:1` / `13.93:1` | **AAA** |
| `--text-secondary` | `#B8C3D1` | Descrições, teses, subtítulos | `#121923` / `#1A2330` | `9.77:1` / `8.70:1` | **AAA** |
| `--text-muted` | `#8E9DB0` | Metadados, rótulos de KPI, eixos SVG | `#121923` / `#1A2330` | `6.31:1` / `5.62:1` | **AA+** |
| `--accent-emerald` | `#3ED19D` | Acento principal, botão ativo, links | `#121923` / `#0B1016` | `8.99:1` / `9.74:1` | **AAA** |
| `--on-accent` | `#071A13` | Texto sobre botão `--accent-emerald` | `#3ED19D` | `9.33:1` | **AAA** |
| `--accent-gold` | `#E2B857` | Destaques executivos, pódio #1 | `#121923` / `#0B1016` | `9.32:1` / `10.10:1` | **AAA** |
| Badge `APROVADO` | `#5CE0B1` em `#0E2E24` | Status aprovado | `#0E2E24` | `8.75:1` | **AAA** |
| Badge `WATCHLIST` | `#F0C66B` em `#2E240E` | Status monitoramento | `#2E240E` | `9.01:1` | **AAA** |
| Badge `VETADO` | `#FF8F96` em `#331419` | Status vetado (Red Team) | `#331419` | `6.97:1` | **AA+** |

---

## 4. Arquitetura de Informação (7 Seções)

1. **Header Fixo & Navegação Rápida:** Marca do dossiê, âncoras de seção, badge de data-base, botão de alternância de tema (`Light`/`Dark` com `prefers-color-scheme` + `localStorage`).
2. **Hero / BLUF Executivo:** Veredito CIO em destaque, data-base e PTAX, grade responsiva de 6 KPIs-chave (Selic, NTN-B 10Y Real, US 10Y, Volatilidade, DY Líquido, CVaR 99%), banner fiduciário HITL.
3. **Top 7 por Categoria (Foco Principal):**
   - Barra de chips rolável com `scroll-snap-type: x mandatory` contendo as 7 categorias (`FIIs`, `BR Dividendos`, `BR Valorização`, `ETFs BR`, `EUA Dividendos`, `EUA Valorização`, `ETFs EUA`) + modo **"Visão Geral 7×7 (49 ativos)"**.
   - Painel da categoria: descrição, chips de critérios determinísticos aplicados, contagem aprovados/varridos, e ranking 1–7 com barra visual de Score, Preço vs. Fair Value + MoS%, pílulas de métricas, badge de status e **gaveta expansível (`<details>` / accordion acessível)** com a tese fundamentalista e flags forenses.
4. **Macro & Curvas de Juros:**
   - Dois gráficos SVG vetoriais interativos (hover/focus tooltip): **Curva Svensson BR (Nominal vs. Real `DU/252`)** e **US Treasury (`1M–30Y`)**.
   - Cards de Regime Macro, Postura Estratégica, BEIR (`2Y`, `5Y`, `10Y`) e Regra de Taylor / NKPC (BR vs. EUA).
5. **Risco & Alocação CIO:**
   - Pirâmide de Minto (**SCQA** — Situação, Complicação, Questão, Resposta) em 4 cartões estruturados.
   - **Teste de Sangue (Blood Test):** barra visual comparando *Underwater Duration* projetado vs. limite de 24 meses + Ledoit-Wolf shrinkage alpha.
   - Gráfico SVG comparativo **Peso (%) vs. Euler RRC (%)** por frente de alocação.
   - Tabela filtrável da carteira consolidada (filtro por categoria e busca por ticker).
6. **Red Team Forense (Ativos Vetados):**
   - Busca em tempo real por ticker e filtro por categoria, listando cada ativo vetado com preço e motivos forenses objetivos.
7. **Simulador de Aporte & Metodologia:**
   - Input de valor em `R$` (com atalhos rápidos: `R$ 10 mil`, `R$ 50 mil`, `R$ 100 mil`, `R$ 250 mil`), distribuição proporcional conforme alocação CIO, conversão automática pela PTAX para ativos em USD, cálculo de quantidades inteiras, troco/saldo residual e estimativa de **renda líquida anual e mensal**.
   - Rodapé com Metodologia ADR-001, tabela de Fontes Gratuitas (`R$ 0`) e Disclaimer Fiduciário completo.

---

## 5. Checklist Mobile QA (`mobile-qa-layout-squad`)

- **Viewport 320px–430px:** Zero `overflow-x` em `html` e `body`; containers fluidos com `min-width: 0` em filhos de grid/flex.
- **Alvos de Toque:** Todos os botões, chips de categoria, filtros, accordions e toggle de tema possuem `min-height: 44px` e `min-width: 44px`.
- **Tabelas Responsivas:** Em viewports `< 768px`, as tabelas de Carteira CIO, Red Team e Simulador de Aporte transformam-se em **cards empilhados legíveis** com rótulos via `data-label` (sem rolagem horizontal forçada).
- **Barra de Chips:** `overflow-x: auto`, `-webkit-overflow-scrolling: touch`, `scroll-snap-type: x mandatory`, padding lateral para indicar continuidade.
- **Acessibilidade:** `aria-selected`, `aria-expanded`, `aria-live="polite"` para atualizações de filtro/simulador, `:focus-visible` com anel de alto contraste de `2px`, suporte a `prefers-reduced-motion`.
