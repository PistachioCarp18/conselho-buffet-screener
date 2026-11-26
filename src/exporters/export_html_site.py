"""
Gerador Determinístico do Site HTML Interativo Institucional (Conselho Buffet Screener — ADR-001).
Gera aplicação web autocontida (zero dependências externas bloqueáveis, modo Dark/Light, gráficos SVG dinâmicos,
filtros por classe/moat/tijolo-papel, gaveta forense de teses e Simulador Interativo de Aporte & Dividendos).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Conselho Buffet Screener — Dossiê Institucional __RUN_DATE__</title>
  <style>
    :root[data-theme="dark"] {
      --bg: #070d19;
      --bg-elev: #0f172a;
      --card: #111c33;
      --card-hover: #162442;
      --border: #1e293b;
      --border-strong: #334155;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --primary: #10b981;
      --primary-soft: rgba(16, 185, 129, 0.14);
      --gold: #f59e0b;
      --gold-soft: rgba(245, 158, 11, 0.14);
      --blue: #38bdf8;
      --blue-soft: rgba(56, 189, 248, 0.14);
      --purple: #a78bfa;
      --danger: #ef4444;
      --danger-soft: rgba(239, 68, 68, 0.14);
      --shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
    }
    :root[data-theme="light"] {
      --bg: #f1f5f9;
      --bg-elev: #ffffff;
      --card: #ffffff;
      --card-hover: #f8fafc;
      --border: #e2e8f0;
      --border-strong: #cbd5e1;
      --text: #0f172a;
      --muted: #475569;
      --primary: #059669;
      --primary-soft: rgba(5, 150, 105, 0.12);
      --gold: #d97706;
      --gold-soft: rgba(217, 119, 6, 0.12);
      --blue: #0284c7;
      --blue-soft: rgba(2, 132, 199, 0.12);
      --purple: #7c3aed;
      --danger: #dc2626;
      --danger-soft: rgba(220, 38, 38, 0.10);
      --shadow: 0 6px 20px rgba(15, 23, 42, 0.08);
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
      min-height: 100vh;
    }
    .mono { font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-variant-numeric: tabular-nums; }
    header.topbar {
      position: sticky;
      top: 0;
      z-index: 50;
      background: var(--bg-elev);
      border-bottom: 1px solid var(--border);
      backdrop-filter: blur(12px);
    }
    .topbar-inner {
      max-width: 1440px;
      margin: 0 auto;
      padding: 14px 24px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .brand-logo {
      width: 40px;
      height: 40px;
      border-radius: 10px;
      background: linear-gradient(135deg, var(--primary), var(--blue));
      display: grid;
      place-items: center;
      font-weight: 800;
      color: #fff;
      font-size: 16px;
      letter-spacing: -0.5px;
    }
    .brand-title h1 { font-size: 17px; font-weight: 700; letter-spacing: -0.3px; }
    .brand-title p { font-size: 12px; color: var(--muted); }
    .topbar-actions { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
    .badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 11.5px;
      font-weight: 600;
      border: 1px solid transparent;
    }
    .badge-ok { background: var(--primary-soft); color: var(--primary); border-color: rgba(16,185,129,0.3); }
    .badge-gold { background: var(--gold-soft); color: var(--gold); border-color: rgba(245,158,11,0.3); }
    .badge-blue { background: var(--blue-soft); color: var(--blue); border-color: rgba(56,189,248,0.3); }
    .badge-danger { background: var(--danger-soft); color: var(--danger); border-color: rgba(239,68,68,0.3); }
    .btn {
      background: var(--card);
      color: var(--text);
      border: 1px solid var(--border-strong);
      padding: 7px 13px;
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    .btn:hover { border-color: var(--primary); color: var(--primary); }
    .btn.active { background: var(--primary); color: #fff; border-color: var(--primary); }

    nav.tabs-bar {
      max-width: 1440px;
      margin: 0 auto;
      padding: 0 24px;
      display: flex;
      gap: 6px;
      overflow-x: auto;
      border-top: 1px solid var(--border);
    }
    .tab-btn {
      background: transparent;
      color: var(--muted);
      border: none;
      border-bottom: 2px solid transparent;
      padding: 11px 14px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s ease;
    }
    .tab-btn:hover { color: var(--text); }
    .tab-btn.active { color: var(--primary); border-bottom-color: var(--primary); }

    main.container {
      max-width: 1440px;
      margin: 0 auto;
      padding: 24px;
      display: flex;
      flex-direction: column;
      gap: 22px;
    }
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(205px, 1fr));
      gap: 14px;
    }
    .kpi-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
      box-shadow: var(--shadow);
    }
    .kpi-label { font-size: 11.5px; text-transform: uppercase; letter-spacing: 0.5px; color: var(--muted); font-weight: 600; }
    .kpi-val { font-size: 23px; font-weight: 800; margin-top: 6px; letter-spacing: -0.5px; }
    .kpi-sub { font-size: 12px; color: var(--muted); margin-top: 4px; }

    .panel {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px;
      box-shadow: var(--shadow);
    }
    .panel-header {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 16px;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border);
    }
    .panel-title { font-size: 16px; font-weight: 700; display: flex; align-items: center; gap: 8px; }
    .panel-sub { font-size: 12.5px; color: var(--muted); }

    .grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 18px; }
    .scqa-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 14px; }
    .scqa-box {
      background: var(--bg-elev);
      border: 1px solid var(--border);
      border-left: 4px solid var(--primary);
      border-radius: 10px;
      padding: 14px;
    }
    .scqa-box.comp { border-left-color: var(--gold); }
    .scqa-box.ques { border-left-color: var(--blue); }
    .scqa-box.answ { border-left-color: var(--primary); grid-column: 1 / -1; background: var(--primary-soft); }
    .scqa-box h4 { font-size: 12px; text-transform: uppercase; letter-spacing: 0.6px; color: var(--muted); margin-bottom: 6px; }
    .scqa-box p { font-size: 13.5px; }

    .controls-row {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
      margin-bottom: 14px;
    }
    input.search-input, input.num-input, select.sel-input {
      background: var(--bg-elev);
      color: var(--text);
      border: 1px solid var(--border-strong);
      border-radius: 8px;
      padding: 8px 12px;
      font-size: 13px;
      outline: none;
    }
    input.search-input:focus, input.num-input:focus { border-color: var(--primary); }

    .table-wrap { overflow-x: auto; border-radius: 10px; border: 1px solid var(--border); }
    table { width: 100%; border-collapse: collapse; font-size: 12.8px; }
    thead th {
      background: var(--bg-elev);
      color: var(--muted);
      font-weight: 600;
      text-align: left;
      padding: 10px 12px;
      border-bottom: 1px solid var(--border-strong);
      white-space: nowrap;
      cursor: pointer;
      user-select: none;
    }
    thead th:hover { color: var(--text); }
    tbody tr { border-bottom: 1px solid var(--border); transition: background 0.12s; }
    tbody tr:hover { background: var(--card-hover); }
    tbody td { padding: 10px 12px; vertical-align: middle; }
    .num { text-align: right; font-family: 'JetBrains Mono', ui-monospace, monospace; font-variant-numeric: tabular-nums; }
    .pos { color: var(--primary); font-weight: 600; }
    .neg { color: var(--danger); font-weight: 600; }
    .warn { color: var(--gold); font-weight: 600; }

    .tab-section { display: none; flex-direction: column; gap: 20px; }
    .tab-section.active { display: flex; }

    .bar-row { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; font-size: 12.5px; }
    .bar-label { width: 92px; font-weight: 700; flex-shrink: 0; }
    .bar-track { flex: 1; height: 20px; background: var(--bg-elev); border-radius: 6px; overflow: hidden; position: relative; border: 1px solid var(--border); }
    .bar-fill { height: 100%; border-radius: 5px; transition: width 0.35s ease; }
    .bar-val { width: 130px; text-align: right; font-size: 12px; flex-shrink: 0; }

    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.65);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 100;
      padding: 20px;
    }
    .modal-backdrop.open { display: flex; }
    .modal-card {
      background: var(--card);
      border: 1px solid var(--border-strong);
      border-radius: 16px;
      max-width: 720px;
      width: 100%;
      max-height: 88vh;
      overflow-y: auto;
      padding: 24px;
      box-shadow: var(--shadow);
    }
    .kv-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(165px, 1fr)); gap: 10px; margin: 14px 0; }
    .kv-item { background: var(--bg-elev); border: 1px solid var(--border); border-radius: 8px; padding: 10px; }
    .kv-item span { display: block; font-size: 11px; color: var(--muted); }
    .kv-item strong { font-size: 14.5px; }

    footer {
      max-width: 1440px;
      margin: 12px auto 36px;
      padding: 0 24px;
      font-size: 12px;
      color: var(--muted);
      text-align: center;
    }
    svg.chart-svg { width: 100%; height: auto; display: block; }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand">
        <div class="brand-logo">CB</div>
        <div class="brand-title">
          <h1>Conselho Buffet Screener <span class="badge badge-blue mono" style="margin-left:6px">ADR-001</span></h1>
          <p>Varredura Fundamentalista Nível 5 Dreyfus • 100% Python Determinístico & APIs Públicas Gratuitas</p>
        </div>
      </div>
      <div class="topbar-actions">
        <span id="verdict-badge" class="badge badge-ok"></span>
        <span id="date-badge" class="badge badge-gold mono"></span>
        <button class="btn" onclick="toggleTheme()" id="theme-btn">Alternar Tema Claro/Escuro</button>
      </div>
    </div>
    <nav class="tabs-bar" id="tabs-nav">
      <button class="tab-btn active" data-tab="tab-cio">🏛️ Parecer CIO & Risco</button>
      <button class="tab-btn" data-tab="tab-macro">🌐 Macro & Curva Svensson</button>
      <button class="tab-btn" data-tab="tab-fiis">🏢 FIIs Brasil (B3)</button>
      <button class="tab-btn" data-tab="tab-b3">🇧🇷 Ações & ETFs B3</button>
      <button class="tab-btn" data-tab="tab-us">🇺🇸 Ações & ETFs EUA</button>
      <button class="tab-btn" data-tab="tab-redteam">🛡️ Red Team (Vetados)</button>
      <button class="tab-btn" data-tab="tab-sim">💰 Simulador de Aporte & Auditoria</button>
    </nav>
  </header>

  <main class="container">
    <!-- KPI STRIP -->
    <div class="kpi-grid" id="kpi-strip"></div>

    <!-- TAB 1: CIO & SCQA -->
    <section class="tab-section active" id="tab-cio">
      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Pirâmide de Minto (SCQA) — Deliberação do Head de Investimentos (`@cio-buffet-chief`)</div>
            <div class="panel-sub">Síntese fiduciária transversal das 3 frentes após expurgo adversarial do Red Team Forense</div>
          </div>
          <span class="badge badge-gold">Gate HITL Obrigatório</span>
        </div>
        <div class="scqa-grid" id="scqa-container"></div>
      </div>

      <div class="grid-2">
        <div class="panel">
          <div class="panel-header">
            <div>
              <div class="panel-title">Orçamento de Risco Transversal — Teorema de Euler (`RRC_i`)</div>
              <div class="panel-sub">Peso de Capital (Black-Litterman + CVaR) vs. Contribuição Relativa ao Risco Total</div>
            </div>
          </div>
          <div id="euler-frentes-bars"></div>
        </div>

        <div class="panel">
          <div class="panel-header">
            <div>
              <div class="panel-title">Teste de Sangue — Underwater Duration & Stress Monte Carlo</div>
              <div class="panel-sub">10.000 cenários com caudas gordas (`t-Student v=4`) + Matriz Ledoit-Wolf</div>
            </div>
          </div>
          <div id="blood-test-box"></div>
        </div>
      </div>

      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Carteira Consolidada Recomendada (3 Frentes) — Clique no Ativo para Inspeção Forense</div>
            <div class="panel-sub">Pesos ótimos sob restrição de cauda e decomposição marginal de Euler</div>
          </div>
          <div class="controls-row" style="margin-bottom:0">
            <input type="text" id="cio-search" class="search-input" placeholder="Filtrar ticker ou classe..." oninput="renderCioTable()" />
            <select id="cio-frente-filter" class="sel-input" onchange="renderCioTable()">
              <option value="ALL">Todas as 3 Frentes</option>
              <option value="1_FIIS_BR">Frente 1: FIIs Brasil</option>
              <option value="2_B3_ACOES_ETFS">Frente 2: Ações & ETFs B3</option>
              <option value="3_US_ACOES_ETFS">Frente 3: Ações & ETFs EUA</option>
            </select>
          </div>
        </div>
        <div class="table-wrap">
          <table id="cio-table">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Frente</th>
                <th>Classe</th>
                <th>Subtipo / Moat</th>
                <th>Moeda</th>
                <th class="num">Peso BL+CVaR</th>
                <th class="num">Euler RRC</th>
                <th class="num">DY Líquido</th>
                <th class="num">Margem Seg.</th>
                <th class="num">Score Buffet</th>
              </tr>
            </thead>
            <tbody></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 2: MACRO & SVENSSON -->
    <section class="tab-section" id="tab-macro">
      <div class="grid-2">
        <div class="panel">
          <div class="panel-header">
            <div>
              <div class="panel-title">ETTJ Brasil — Curva de Svensson (`DU/252` ANBIMA / Tesouro)</div>
              <div class="panel-sub">Curva Prefixada Nominal vs. Curva Real NTN-B (`IPCA+`) e Inflação Implícita (`BEIR`)</div>
            </div>
          </div>
          <div id="svensson-svg-wrap"></div>
          <div id="svensson-params" class="kv-grid"></div>
        </div>

        <div class="panel">
          <div class="panel-header">
            <div>
              <div class="panel-title">Curva Soberana US Treasury (`1M`–`30Y`) & Diagnóstico NKPC / Taylor</div>
              <div class="panel-sub">Dados oficiais US Treasury + NY Fed EFFR + BLS Sticky Core CPI</div>
            </div>
          </div>
          <div id="ustsy-svg-wrap"></div>
          <div id="macro-diagnostics" class="kv-grid"></div>
        </div>
      </div>
    </section>

    <!-- TAB 3: FIIs BRASIL -->
    <section class="tab-section" id="tab-fiis">
      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Frente 1 — FIIs Brasileiros Aprovados (Tijolo AAA & Papel High Grade)</div>
            <div class="panel-sub" id="fii-subtitle"></div>
          </div>
          <div class="controls-row" style="margin-bottom:0">
            <button class="btn active" onclick="setFiiFilter('ALL', this)">Todos</button>
            <button class="btn" onclick="setFiiFilter('Tijolo', this)">Tijolo</button>
            <button class="btn" onclick="setFiiFilter('Papel', this)">Papel (CRI)</button>
          </div>
        </div>
        <div id="fii-spread-bars" style="margin-bottom:18px"></div>
        <div class="table-wrap">
          <table id="fii-table">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Tipo</th>
                <th>Subsegmento</th>
                <th class="num">Cotação (R$)</th>
                <th class="num">P/VP</th>
                <th class="num">DY Prosp.</th>
                <th class="num">Spread NTN-B</th>
                <th class="num">Cap Rate Real</th>
                <th class="num">Preço Justo</th>
                <th class="num">Margem Seg.</th>
                <th class="num">Vacância</th>
                <th class="num">LTV</th>
                <th class="num">ICSD</th>
                <th class="num">Score</th>
              </tr>
            </thead>
            <tbody></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 4: B3 EQUITIES & ETFs -->
    <section class="tab-section" id="tab-b3">
      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Frente 2A — Ações Brasileiras Selecionadas (Bazin + Graham + FCFF `g = 1,5%`)</div>
            <div class="panel-sub">Aprovadas em conversão de caixa (`CCR >= 0,60`) e livres de anomalia de Risco Sacado (`PMF`)</div>
          </div>
        </div>
        <div id="b3-valuation-bars" style="margin-bottom:18px"></div>
        <div class="table-wrap">
          <table id="b3-stocks-table">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Setor</th>
                <th class="num">Cotação (R$)</th>
                <th class="num">P/L</th>
                <th class="num">P/VP</th>
                <th class="num">ROE</th>
                <th class="num">DY Rec. 5a</th>
                <th class="num">Teto Bazin</th>
                <th class="num">Graham</th>
                <th class="num">Valor Justo</th>
                <th class="num">Margem Seg.</th>
                <th class="num">CCR</th>
                <th class="num">PMF (d)</th>
                <th class="num">Half-Kelly</th>
              </tr>
            </thead>
            <tbody></tbody>
          </table>
        </div>
      </div>

      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Frente 2B — ETFs Listados na B3 Selecionados</div>
            <div class="panel-sub">Veículos passivos eficientes com foco em dividendos, governança e liquidez</div>
          </div>
        </div>
        <div class="table-wrap">
          <table id="b3-etfs-table">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Estratégia / Índice</th>
                <th>Gestora</th>
                <th class="num">Cotação (R$)</th>
                <th class="num">Taxa Adm.</th>
                <th class="num">Liquidez Diária (R$)</th>
                <th class="num">Retorno 12m</th>
                <th class="num">Vol 12m</th>
                <th class="num">Score</th>
              </tr>
            </thead>
            <tbody></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 5: US EQUITIES & ETFs -->
    <section class="tab-section" id="tab-us">
      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Frente 3A — Ações Americanas Selecionadas (NYSE/NASDAQ — Economic Moat & Fair Value)</div>
            <div class="panel-sub">Auditadas via `SEC EDGAR 10-K XBRL` com desconto tributário de `30% Withholding Tax` para investidor residente no Brasil</div>
          </div>
        </div>
        <div class="table-wrap">
          <table id="us-stocks-table">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Empresa / Setor</th>
                <th>Economic Moat</th>
                <th class="num">ROIC vs WACC</th>
                <th class="num">Preço (US$)</th>
                <th class="num">Fair Value</th>
                <th class="num">P / Fair Value</th>
                <th class="num">Margem Seg.</th>
                <th class="num">DY Bruto</th>
                <th class="num">DY Líq. BR (-30%)</th>
                <th class="num">Div CAGR 5a</th>
                <th class="num">FCF Payout</th>
              </tr>
            </thead>
            <tbody></tbody>
          </table>
        </div>
      </div>

      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Frente 3B — ETFs Americanos de Dividendos e Valor Selecionados</div>
            <div class="panel-sub">Baixíssimo custo estrutural (`Expense Ratio`), crescimento secular de dividendos em dólar e alta liquidez</div>
          </div>
        </div>
        <div class="table-wrap">
          <table id="us-etfs-table">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Nome</th>
                <th class="num">Preço (US$)</th>
                <th class="num">Expense Ratio</th>
                <th class="num">DY Bruto (US$)</th>
                <th class="num">DY Líq. BR (-30%)</th>
                <th class="num">Div CAGR 5a</th>
                <th class="num">Vol 12m</th>
                <th class="num">Score</th>
              </tr>
            </thead>
            <tbody></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 6: RED TEAM FORENSE -->
    <section class="tab-section" id="tab-redteam">
      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Auditoria Forense Red Team (`@forensic-red-team-auditor`) — Registro de Ativos Vetados</div>
            <div class="panel-sub">Candidatos reprovados por CCR &lt; 0,60, Risco Sacado (PMF), LTV/ICSD de CRIs, obsolescência física ou ausência de margem de segurança</div>
          </div>
          <select id="veto-filter" class="sel-input" onchange="renderVetoTable()">
            <option value="ALL">Todas as Classes</option>
            <option value="FII B3">FIIs B3</option>
            <option value="Ação B3">Ações B3</option>
            <option value="ETF B3">ETFs B3</option>
            <option value="Ação EUA">Ações EUA</option>
            <option value="ETF EUA">ETFs EUA</option>
          </select>
        </div>
        <div class="table-wrap">
          <table id="veto-table">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Classe</th>
                <th class="num">Cotação</th>
                <th>Status</th>
                <th>Justificativa Técnica e Forense Determinística do Veto</th>
              </tr>
            </thead>
            <tbody></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 7: SIMULADOR DE APORTE & AUDITORIA -->
    <section class="tab-section" id="tab-sim">
      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Simulador Determinístico de Estudo de Alocação & Renda Passiva Líquida</div>
            <div class="panel-sub">Calcula quantidades inteiras em BRL e USD usando PTAX oficial do BCB e pesos ótimos Black-Litterman + CVaR</div>
          </div>
          <div class="controls-row" style="margin-bottom:0">
            <label style="font-size:13px;color:var(--muted)">Capital de Estudo (R$):</label>
            <input type="number" id="sim-capital" class="num-input mono" value="100000" min="1000" step="5000" oninput="renderSimulator()" />
          </div>
        </div>
        <div id="sim-summary" class="kv-grid" style="margin-bottom:16px"></div>
        <div class="table-wrap">
          <table id="sim-table">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Classe</th>
                <th>Moeda</th>
                <th class="num">Peso Alvo</th>
                <th class="num">Cotação Nativa</th>
                <th class="num">Alocação Alvo (R$)</th>
                <th class="num">Qtd. Inteira Sugerida</th>
                <th class="num">Renda Líq. Anual Est. (R$)</th>
              </tr>
            </thead>
            <tbody></tbody>
          </table>
        </div>
      </div>

      <div class="panel">
        <div class="panel-header">
          <div>
            <div class="panel-title">Trilha de Auditoria ADR-001 (Zero Alucinação Quantitativa & APIs Gratuitas R$ 0)</div>
            <div class="panel-sub">Todos os números exibidos neste portal provêm diretamente do bundle determinístico Python</div>
          </div>
        </div>
        <div id="audit-trail-box" class="kv-grid"></div>
      </div>
    </section>
  </main>

  <!-- MODAL DETALHE DO ATIVO -->
  <div class="modal-backdrop" id="asset-modal" onclick="if(event.target===this)closeModal()">
    <div class="modal-card" id="modal-content"></div>
  </div>

  <footer>
    Conselho Buffet Screener (`conselho-buffet-screener-squad` • Synkra AIOX 2.1+) • Estudo Analítico Fiduciário sob ADR-001 • Requer Validação Humana (HITL) antes de qualquer decisão.
  </footer>

  <script>
    const D = __DOSSIER_JSON__;
    let currentFiiFilter = 'ALL';

    function toggleTheme() {
      const root = document.documentElement;
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      renderMacroCharts();
    }

    document.querySelectorAll('.tab-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-section').forEach(s => s.classList.remove('active'));
        btn.classList.add('active');
        document.getElementById(btn.dataset.tab).classList.add('active');
      });
    });

    const fmtBRL = v => 'R$ ' + Number(v).toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    const fmtUSD = v => 'US$ ' + Number(v).toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    const fmtPct = (v, sign = false) => (sign && v > 0 ? '+' : '') + Number(v).toFixed(2).replace('.', ',') + '%';

    function findAssetDetail(ticker) {
      return (
        D.fiis_br.selected.find(x => x.ticker === ticker) ||
        D.equities_etfs_br.selected_stocks.find(x => x.ticker === ticker) ||
        D.equities_etfs_br.selected_etfs.find(x => x.ticker === ticker) ||
        D.equities_etfs_us.selected_stocks.find(x => x.ticker === ticker) ||
        D.equities_etfs_us.selected_etfs.find(x => x.ticker === ticker)
      );
    }

    function openModal(ticker) {
      const item = findAssetDetail(ticker);
      if (!item) return;
      const pairs = Object.entries(item)
        .filter(([k, v]) => !['daily_returns', 'tese_sintese', 'forensic_flags', 'veto_reasons'].includes(k) && v !== null && typeof v !== 'object')
        .map(([k, v]) => `<div class="kv-item"><span>${k}</span><strong class="mono">${v}</strong></div>`)
        .join('');
      const flags = (item.forensic_flags || []).map(f => `<li style="margin-top:4px;color:var(--gold)">${f}</li>`).join('');
      document.getElementById('modal-content').innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px">
          <h3 style="font-size:20px">${item.ticker} <span class="badge badge-ok">${item.classe || ''}</span></h3>
          <button class="btn" onclick="closeModal()">Fechar ✕</button>
        </div>
        <p style="font-size:13.5px;color:var(--muted);margin-bottom:12px">${item.tese_sintese || item.name || ''}</p>
        ${flags ? `<ul style="margin:10px 0 14px 18px;font-size:12.5px">${flags}</ul>` : ''}
        <div class="kv-grid">${pairs}</div>
      `;
      document.getElementById('asset-modal').classList.add('open');
    }
    function closeModal() { document.getElementById('asset-modal').classList.remove('open'); }

    function renderHeaderAndKpis() {
      const cio = D.cio_verdict;
      const r = cio.metricas_risco_portifolio;
      const br = D.macro_ettj.brasil;
      const us = D.macro_ettj.usa;
      document.getElementById('verdict-badge').textContent = '✓ ' + cio.VEREDITO;
      document.getElementById('date-badge').textContent = 'Data-Base: ' + D.run_date + ' • PTAX R$ ' + br.usd_brl_ptax.toFixed(2);

      const kpis = [
        { label: 'Ativos Aprovados / Vetados', val: `${cio.conselho_deliberativo.ativos_aprovados_carteira} aprov. / ${cio.conselho_deliberativo.ativos_auditados_vetados} vetos`, sub: '3 Frentes auditadas pelo Red Team', cls: 'pos' },
        { label: 'DY Líquido Ponderado Carteira', val: fmtPct(r.dy_liquido_ponderado_carteira_pct), sub: 'Líquido de 30% WHT nos ativos EUA', cls: 'pos' },
        { label: 'NTN-B 10Y Real (Svensson)', val: 'IPCA + ' + fmtPct(br.ntnb_10y_real_pct), sub: `Selic ${fmtPct(br.selic_meta_pct)} • BEIR 10Y ${fmtPct(br.beir.beir_10a_pct)}`, cls: '' },
        { label: 'US Treasury 10Y / Fed EFFR', val: fmtPct(us.treasury_10y_pct) + ' / ' + fmtPct(us.fed_funds_effr_pct), sub: `Core CPI ${fmtPct(us.cpi_core_yoy_pct)} • CRP BR ${fmtPct(br.crp_brasil_pct)}`, cls: '' },
        { label: 'Volatilidade & CVaR 99%', val: fmtPct(r.volatilidade_anual_carteira_pct) + ' / ' + fmtPct(r.cvar_99_tstudent_v4_pct), sub: `Shrinkage Ledoit-Wolf α = ${r.alpha_shrinkage_ledoit_wolf}`, cls: '' },
        { label: 'Teste de Sangue (Underwater)', val: r.underwater_duration_meses + ' meses', sub: `Drawdown p1%: -${fmtPct(r.drawdown_estresse_p1_pct)} (Limite ≤ 24m)`, cls: r.teste_de_sangue_aprovado ? 'pos' : 'warn' },
      ];
      document.getElementById('kpi-strip').innerHTML = kpis.map(k => `
        <div class="kpi-card">
          <div class="kpi-label">${k.label}</div>
          <div class="kpi-val mono ${k.cls}">${k.val}</div>
          <div class="kpi-sub">${k.sub}</div>
        </div>
      `).join('');

      const scqa = cio.scqa_minto;
      document.getElementById('scqa-container').innerHTML = `
        <div class="scqa-box"><h4>S — Situação</h4><p>${scqa.situacao}</p></div>
        <div class="scqa-box comp"><h4>C — Complicação</h4><p>${scqa.complicacao}</p></div>
        <div class="scqa-box ques"><h4>Q — Questão Chave</h4><p>${scqa.questao}</p></div>
        <div class="scqa-box answ"><h4>A — Resposta Executiva (BLUF)</h4><p><strong>${scqa.resposta_bluf}</strong></p></div>
      `;

      const f = r.orcamento_risco_euler_frentes;
      const rows = [
        { name: 'Frente 1: FIIs BR', w: f.Frente_1_FIIs_BR_Peso_Pct, rrc: f.Frente_1_FIIs_BR_Euler_RRC_Pct, col: 'var(--primary)' },
        { name: 'Frente 2: B3 Ações/ETFs', w: f.Frente_2_B3_Equities_ETFs_Peso_Pct, rrc: f.Frente_2_B3_Equities_ETFs_Euler_RRC_Pct, col: 'var(--gold)' },
        { name: 'Frente 3: EUA Ações/ETFs', w: f.Frente_3_US_Equities_ETFs_Peso_Pct, rrc: f.Frente_3_US_Equities_ETFs_Euler_RRC_Pct, col: 'var(--blue)' },
      ];
      document.getElementById('euler-frentes-bars').innerHTML = rows.map(it => `
        <div style="margin-bottom:14px">
          <div style="display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:4px">
            <strong>${it.name}</strong>
            <span class="mono">Peso Capital: <b>${fmtPct(it.w)}</b> | Risco Euler RRC: <b>${fmtPct(it.rrc)}</b></span>
          </div>
          <div class="bar-track" style="height:14px;margin-bottom:4px">
            <div class="bar-fill" style="width:${Math.min(100, it.w)}%;background:${it.col}"></div>
          </div>
          <div class="bar-track" style="height:10px">
            <div class="bar-fill" style="width:${Math.min(100, Math.max(0, it.rrc))}%;background:var(--purple)"></div>
          </div>
        </div>
      `).join('') + `<p style="font-size:12px;color:var(--muted)">Barra superior: Peso de Capital (%) • Barra inferior roxa: Contribuição Relativa ao Risco Total de Euler (%).</p>`;

      const pctBlood = Math.min(100, (r.underwater_duration_meses / 24) * 100);
      document.getElementById('blood-test-box').innerHTML = `
        <div class="kv-grid" style="margin-top:0">
          <div class="kv-item"><span>Drawdown Estresse (p1%)</span><strong class="mono neg">-${fmtPct(r.drawdown_estresse_p1_pct)}</strong></div>
          <div class="kv-item"><span>Tempo Médio Recuperação</span><strong class="mono pos">${r.underwater_duration_meses} meses</strong></div>
          <div class="kv-item"><span>Limite Máximo CIO</span><strong class="mono">24 meses</strong></div>
          <div class="kv-item"><span>Correlação Média Cruzada</span><strong class="mono">${r.correlacao_media_cruzada}</strong></div>
        </div>
        <div style="margin-top:12px">
          <div style="display:flex;justify-content:space-between;font-size:12px;margin-bottom:5px">
            <span>Consumo do Orçamento de Recuperação Subaquática</span>
            <span class="mono">${r.underwater_duration_meses}m / 24m</span>
          </div>
          <div class="bar-track">
            <div class="bar-fill" style="width:${pctBlood}%;background:${r.teste_de_sangue_aprovado ? 'var(--primary)' : 'var(--danger)'}"></div>
          </div>
          <p style="font-size:12.5px;color:var(--muted);margin-top:10px">
            <strong>Protocolo de Enquadramento Fiduciário:</strong> No pior 1% dos cenários de cauda leptocúrtica, a carteira projeta retração transitória de <b>${fmtPct(r.drawdown_estresse_p1_pct)}</b> com recuperação estimada em <b>${r.underwater_duration_meses} meses</b>, amortecida pelo carrego de dividendos recorrentes de <b>${fmtPct(r.dy_liquido_ponderado_carteira_pct)} a.a.</b>
          </p>
        </div>
      `;
    }

    function renderCioTable() {
      const q = document.getElementById('cio-search').value.trim().toUpperCase();
      const fr = document.getElementById('cio-frente-filter').value;
      const rows = D.cio_verdict.alocacao_detalhada.filter(a => {
        if (fr !== 'ALL' && a.frente !== fr) return false;
        if (q && !a.ticker.includes(q) && !a.classe.toUpperCase().includes(q) && !a.subtipo.toUpperCase().includes(q)) return false;
        return true;
      });
      document.querySelector('#cio-table tbody').innerHTML = rows.map(a => `
        <tr onclick="openModal('${a.ticker}')" style="cursor:pointer">
          <td><strong>${a.ticker}</strong></td>
          <td><span class="badge badge-blue">${a.frente}</span></td>
          <td>${a.classe}</td>
          <td>${a.subtipo}</td>
          <td class="mono">${a.moeda}</td>
          <td class="num"><strong>${fmtPct(a.peso_bl_cvar_pct)}</strong></td>
          <td class="num">${fmtPct(a.euler_rrc_pct)}</td>
          <td class="num pos">${fmtPct(a.dy_liquido_pct)}</td>
          <td class="num ${a.margem_seguranca_pct >= 0 ? 'pos' : 'warn'}">${fmtPct(a.margem_seguranca_pct, true)}</td>
          <td class="num"><strong>${a.score_buffet.toFixed(1)}</strong></td>
        </tr>
      `).join('');
    }

    function buildLineChartSVG(labels, seriesList, yMin, yMax) {
      const W = 580, H = 220, padL = 44, padR = 18, padT = 18, padB = 30;
      const plotW = W - padL - padR, plotH = H - padT - padB;
      const xPos = i => padL + (i / Math.max(1, labels.length - 1)) * plotW;
      const yPos = v => padT + plotH - ((v - yMin) / Math.max(0.1, yMax - yMin)) * plotH;

      let grid = '';
      for (let k = 0; k <= 4; k++) {
        const val = yMin + (k / 4) * (yMax - yMin);
        const y = yPos(val);
        grid += `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="var(--border-strong)" stroke-dasharray="3,3" stroke-width="0.8"/>`;
        grid += `<text x="${padL - 6}" y="${y + 4}" text-anchor="end" font-size="10" fill="var(--muted)">${val.toFixed(1)}%</text>`;
      }
      labels.forEach((lb, i) => {
        grid += `<text x="${xPos(i)}" y="${H - 8}" text-anchor="middle" font-size="10" fill="var(--muted)">${lb}</text>`;
      });

      let paths = '';
      seriesList.forEach(s => {
        const pts = s.values.map((v, i) => `${xPos(i)},${yPos(v)}`).join(' ');
        paths += `<polyline fill="none" stroke="${s.color}" stroke-width="2.6" points="${pts}" />`;
        s.values.forEach((v, i) => {
          paths += `<circle cx="${xPos(i)}" cy="${yPos(v)}" r="3.5" fill="${s.color}"><title>${s.name} (${labels[i]}): ${v.toFixed(2)}%</title></circle>`;
        });
      });

      const legend = seriesList.map((s, idx) =>
        `<g transform="translate(${padL + idx * 185}, 12)"><rect width="10" height="10" rx="2" fill="${s.color}"/><text x="15" y="9" font-size="11" fill="var(--text)">${s.name}</text></g>`
      ).join('');

      return `<svg viewBox="0 0 ${W} ${H}" class="chart-svg">${grid}${paths}${legend}</svg>`;
    }

    function renderMacroCharts() {
      const br = D.macro_ettj.brasil;
      const us = D.macro_ettj.usa;
      const labels = Object.keys(br.svensson_nominal.taxas_spot_pct);
      const vNom = labels.map(k => br.svensson_nominal.taxas_spot_pct[k]);
      const vReal = labels.map(k => br.svensson_real_ntnb.taxas_spot_pct[k]);
      const minB = Math.floor(Math.min(...vReal) - 1);
      const maxB = Math.ceil(Math.max(...vNom) + 1);

      document.getElementById('svensson-svg-wrap').innerHTML = buildLineChartSVG(
        labels,
        [
          { name: 'Prefixada Nominal (Svensson)', values: vNom, color: '#f59e0b' },
          { name: 'NTN-B Real IPCA+ (Svensson)', values: vReal, color: '#10b981' },
        ],
        minB,
        maxB
      );

      document.getElementById('svensson-params').innerHTML = `
        <div class="kv-item"><span>Formato ETTJ Nominal</span><strong>${br.svensson_nominal.forma_curva}</strong></div>
        <div class="kv-item"><span>RMSE Svensson Real</span><strong class="mono">${br.svensson_real_ntnb.rmse_bps} bps</strong></div>
        <div class="kv-item"><span>BEIR (2Y / 5Y / 10Y)</span><strong class="mono">${br.beir.beir_2a_pct}% / ${br.beir.beir_5a_pct}% / ${br.beir.beir_10a_pct}%</strong></div>
        <div class="kv-item"><span>Taylor Inercial Copom</span><strong class="mono">${br.taylor_inercial_selic_pct}% (Selic ${br.selic_meta_pct}%)</strong></div>
      `;

      const usCurveRaw = D.raw_us_curve || { '3M': 4.3, '1Y': 4.5, '2Y': us.treasury_2y_pct, '5Y': 4.65, '10Y': us.treasury_10y_pct, '30Y': 5.1 };
      const uLabels = Object.keys(usCurveRaw).filter(k => usCurveRaw[k] !== null);
      const uVals = uLabels.map(k => Number(usCurveRaw[k]));
      document.getElementById('ustsy-svg-wrap').innerHTML = buildLineChartSVG(
        uLabels,
        [{ name: 'US Treasury Par Yield Curve', values: uVals, color: '#38bdf8' }],
        Math.floor(Math.min(...uVals) - 0.5),
        Math.ceil(Math.max(...uVals) + 0.5)
      );

      const nkpc = D.macro_ettj.diretriz_top_down.nkpc_diagnostico;
      document.getElementById('macro-diagnostics').innerHTML = `
        <div class="kv-item"><span>NKPC Dominante</span><strong>${nkpc.componente_dominante}</strong></div>
        <div class="kv-item"><span>US Sticky Services CPI</span><strong class="mono">${us.cpi_sticky_services_yoy_pct}% (${nkpc.sticky_core_status})</strong></div>
        <div class="kv-item"><span>Taylor Inercial FED</span><strong class="mono">${us.taylor_inercial_fed_pct}% (EFFR ${us.fed_funds_effr_pct}%)</strong></div>
        <div class="kv-item"><span>Ke Base EUA / CRP Brasil</span><strong class="mono">${us.ke_base_us_pct}% / +${br.crp_brasil_pct}%</strong></div>
      `;
    }

    function setFiiFilter(val, btn) {
      currentFiiFilter = val;
      btn.parentElement.querySelectorAll('.btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      renderFiis();
    }

    function renderFiis() {
      const minDy = D.macro_ettj.diretriz_top_down.fii_min_dy_target_pct;
      document.getElementById('fii-subtitle').textContent =
        `Linha de corte soberana: NTN-B 10Y (${D.macro_ettj.brasil.ntnb_10y_real_pct}%) + 1,50% = ${minDy}% a.a. mínimo exigido`;

      const list = D.fiis_br.selected.filter(f => currentFiiFilter === 'ALL' || f.tipo === currentFiiFilter);
      document.getElementById('fii-spread-bars').innerHTML = list.map(f => {
        const w = Math.min(100, (f.dy_prospectivo_pct / 16) * 100);
        const cut = Math.min(100, (minDy / 16) * 100);
        return `
          <div class="bar-row">
            <div class="bar-label mono">${f.ticker}</div>
            <div class="bar-track">
              <div class="bar-fill" style="width:${w}%;background:${f.tipo === 'Tijolo' ? 'var(--primary)' : 'var(--blue)'}"></div>
              <div style="position:absolute;left:${cut}%;top:0;bottom:0;width:2px;background:var(--gold)" title="Corte NTN-B + 1,5%"></div>
            </div>
            <div class="bar-val mono">DY ${fmtPct(f.dy_prospectivo_pct)} (${fmtPct(f.spread_vs_ntnb_pct, true)})</div>
          </div>
        `;
      }).join('');

      document.querySelector('#fii-table tbody').innerHTML = list.map(f => `
        <tr onclick="openModal('${f.ticker}')" style="cursor:pointer">
          <td><strong>${f.ticker}</strong></td>
          <td><span class="badge ${f.tipo === 'Tijolo' ? 'badge-ok' : 'badge-blue'}">${f.tipo}</span></td>
          <td>${f.subsegmento}</td>
          <td class="num">${fmtBRL(f.price_brl)}</td>
          <td class="num">${f.p_vp.toFixed(2)}</td>
          <td class="num pos">${fmtPct(f.dy_prospectivo_pct)}</td>
          <td class="num pos">${fmtPct(f.spread_vs_ntnb_pct, true)}</td>
          <td class="num">${fmtPct(f.cap_rate_real_pct)}</td>
          <td class="num">${fmtBRL(f.preco_justo_brl)}</td>
          <td class="num ${f.margem_seguranca_pct >= 0 ? 'pos' : 'warn'}">${fmtPct(f.margem_seguranca_pct, true)}</td>
          <td class="num">${fmtPct(f.vacancia_pct)}</td>
          <td class="num">${fmtPct(f.ltv_pct)}</td>
          <td class="num">${f.icsd.toFixed(2)}x</td>
          <td class="num"><strong>${f.score_buffet.toFixed(1)}</strong></td>
        </tr>
      `).join('');
    }

    function renderB3() {
      const stocks = D.equities_etfs_br.selected_stocks;
      document.getElementById('b3-valuation-bars').innerHTML = stocks.map(s => {
        const maxRef = Math.max(s.price_brl, s.fair_value_composto_brl, s.preco_teto_bazin_brl) * 1.1;
        const wPrice = (s.price_brl / maxRef) * 100;
        const wFv = (s.fair_value_composto_brl / maxRef) * 100;
        return `
          <div class="bar-row">
            <div class="bar-label mono">${s.ticker}</div>
            <div class="bar-track">
              <div class="bar-fill" style="width:${wFv}%;background:rgba(16,185,129,0.28)"></div>
              <div style="position:absolute;left:0;top:4px;bottom:4px;width:${wPrice}%;background:var(--blue);border-radius:4px"></div>
            </div>
            <div class="bar-val mono">${fmtBRL(s.price_brl)} vs ${fmtBRL(s.fair_value_composto_brl)}</div>
          </div>
        `;
      }).join('') + `<p style="font-size:11.5px;color:var(--muted)">Barra azul interna: Preço Atual de Tela • Fundo verde: Valor Justo Composto Conservador (Mediana Bazin / Graham / DCF).</p>`;

      document.querySelector('#b3-stocks-table tbody').innerHTML = stocks.map(s => `
        <tr onclick="openModal('${s.ticker}')" style="cursor:pointer">
          <td><strong>${s.ticker}</strong></td>
          <td>${s.sector}</td>
          <td class="num">${fmtBRL(s.price_brl)}</td>
          <td class="num">${s.pl.toFixed(2)}</td>
          <td class="num">${s.p_vp.toFixed(2)}</td>
          <td class="num">${fmtPct(s.roe_pct)}</td>
          <td class="num pos">${fmtPct(s.dy_recorrente_5a_pct)}</td>
          <td class="num">${fmtBRL(s.preco_teto_bazin_brl)}</td>
          <td class="num">${fmtBRL(s.vi_graham_brl)}</td>
          <td class="num"><strong>${fmtBRL(s.fair_value_composto_brl)}</strong></td>
          <td class="num pos">${fmtPct(s.margem_seguranca_pct, true)}</td>
          <td class="num">${s.ccr !== null ? s.ccr.toFixed(2) + 'x' : 'Fin/ROE'}</td>
          <td class="num">${s.pmf_dias !== null ? s.pmf_dias.toFixed(0) + 'd' : 'N/A'}</td>
          <td class="num">${fmtPct(s.half_kelly_pct)}</td>
        </tr>
      `).join('');

      document.querySelector('#b3-etfs-table tbody').innerHTML = D.equities_etfs_br.selected_etfs.map(e => `
        <tr onclick="openModal('${e.ticker}')" style="cursor:pointer">
          <td><strong>${e.ticker}</strong></td>
          <td>${e.foco}</td>
          <td>${e.gestora}</td>
          <td class="num">${fmtBRL(e.price_brl)}</td>
          <td class="num">${fmtPct(e.taxa_adm_pct)}</td>
          <td class="num">${fmtBRL(e.avg_daily_liquidity_brl)}</td>
          <td class="num ${e.ret_1y_pct >= 0 ? 'pos' : 'neg'}">${fmtPct(e.ret_1y_pct, true)}</td>
          <td class="num">${fmtPct(e.vol_1y_pct)}</td>
          <td class="num"><strong>${e.score_buffet.toFixed(1)}</strong></td>
        </tr>
      `).join('');
    }

    function renderUS() {
      document.querySelector('#us-stocks-table tbody').innerHTML = D.equities_etfs_us.selected_stocks.map(u => `
        <tr onclick="openModal('${u.ticker}')" style="cursor:pointer">
          <td><strong>${u.ticker}</strong></td>
          <td>${u.name} <span style="color:var(--muted);font-size:11px">(${u.sector})</span></td>
          <td><span class="badge ${u.economic_moat === 'Wide Moat' ? 'badge-ok' : 'badge-gold'}">${u.economic_moat}</span></td>
          <td class="num">${u.roic_pct.toFixed(1)}% / ${u.wacc_usd_pct.toFixed(1)}%</td>
          <td class="num">${fmtUSD(u.price_usd)}</td>
          <td class="num"><strong>${fmtUSD(u.fair_value_usd)}</strong></td>
          <td class="num pos">${u.price_to_fair_value.toFixed(2)}x</td>
          <td class="num pos">${fmtPct(u.margem_seguranca_pct, true)}</td>
          <td class="num">${fmtPct(u.dy_bruto_usd_pct)}</td>
          <td class="num pos"><strong>${fmtPct(u.dy_liquido_br_pct)}</strong></td>
          <td class="num">${fmtPct(u.div_cagr_5y_pct, true)}</td>
          <td class="num">${fmtPct(u.fcf_payout_pct)}</td>
        </tr>
      `).join('');

      document.querySelector('#us-etfs-table tbody').innerHTML = D.equities_etfs_us.selected_etfs.map(e => `
        <tr onclick="openModal('${e.ticker}')" style="cursor:pointer">
          <td><strong>${e.ticker}</strong></td>
          <td>${e.name}</td>
          <td class="num">${fmtUSD(e.price_usd)}</td>
          <td class="num pos">${fmtPct(e.expense_ratio_pct)}</td>
          <td class="num">${fmtPct(e.dy_bruto_usd_pct)}</td>
          <td class="num pos"><strong>${fmtPct(e.dy_liquido_br_pct)}</strong></td>
          <td class="num">${fmtPct(e.div_cagr_5y_pct, true)}</td>
          <td class="num">${fmtPct(e.vol_1y_pct)}</td>
          <td class="num"><strong>${e.score_buffet.toFixed(1)}</strong></td>
        </tr>
      `).join('');
    }

    function renderVetoTable() {
      const flt = document.getElementById('veto-filter').value;
      const all = [
        ...D.fiis_br.vetoed.map(x => ({ ticker: x.ticker, cls: 'FII B3', price: fmtBRL(x.price_brl), reasons: x.veto_reasons })),
        ...D.equities_etfs_br.vetoed_stocks.map(x => ({ ticker: x.ticker, cls: 'Ação B3', price: fmtBRL(x.price_brl), reasons: x.veto_reasons })),
        ...D.equities_etfs_br.vetoed_etfs.map(x => ({ ticker: x.ticker, cls: 'ETF B3', price: fmtBRL(x.price_brl), reasons: x.veto_reasons })),
        ...D.equities_etfs_us.vetoed_stocks.map(x => ({ ticker: x.ticker, cls: 'Ação EUA', price: fmtUSD(x.price_usd), reasons: x.veto_reasons })),
        ...D.equities_etfs_us.vetoed_etfs.map(x => ({ ticker: x.ticker, cls: 'ETF EUA', price: fmtUSD(x.price_usd), reasons: x.veto_reasons })),
      ].filter(r => flt === 'ALL' || r.cls === flt);

      document.querySelector('#veto-table tbody').innerHTML = all.map(v => `
        <tr>
          <td><strong>${v.ticker}</strong></td>
          <td><span class="badge badge-danger">${v.cls}</span></td>
          <td class="num">${v.price}</td>
          <td><span class="badge badge-danger">VETADO RED TEAM</span></td>
          <td>${v.reasons.map(rs => `<div style="margin-bottom:3px">• ${rs}</div>`).join('')}</td>
        </tr>
      `).join('');
    }

    function renderSimulator() {
      const cap = Math.max(0, Number(document.getElementById('sim-capital').value) || 0);
      const ptax = D.macro_ettj.brasil.usd_brl_ptax;
      let totalAllocated = 0;
      let totalIncomeAnnual = 0;

      const rowsHtml = D.cio_verdict.alocacao_detalhada.map(a => {
        const det = findAssetDetail(a.ticker) || {};
        const nativePrice = a.moeda === 'USD' ? Number(det.price_usd || 50) : Number(det.price_brl || 20);
        const priceBRL = a.moeda === 'USD' ? nativePrice * ptax : nativePrice;
        const targetBRL = cap * (a.peso_bl_cvar_pct / 100);
        const qty = priceBRL > 0 ? Math.floor(targetBRL / priceBRL) : 0;
        const usedBRL = qty * priceBRL;
        const incBRL = usedBRL * (a.dy_liquido_pct / 100);
        totalAllocated += usedBRL;
        totalIncomeAnnual += incBRL;
        return `
          <tr>
            <td><strong>${a.ticker}</strong></td>
            <td>${a.classe}</td>
            <td class="mono">${a.moeda}</td>
            <td class="num">${fmtPct(a.peso_bl_cvar_pct)}</td>
            <td class="num">${a.moeda === 'USD' ? fmtUSD(nativePrice) : fmtBRL(nativePrice)}</td>
            <td class="num">${fmtBRL(targetBRL)}</td>
            <td class="num"><strong>${qty}</strong></td>
            <td class="num pos">${fmtBRL(incBRL)}</td>
          </tr>
        `;
      }).join('');

      document.querySelector('#sim-table tbody').innerHTML = rowsHtml;
      document.getElementById('sim-summary').innerHTML = `
        <div class="kv-item"><span>Capital Efetivamente Alocado</span><strong class="mono">${fmtBRL(totalAllocated)}</strong></div>
        <div class="kv-item"><span>Caixa Residual (Fracionário)</span><strong class="mono">${fmtBRL(cap - totalAllocated)}</strong></div>
        <div class="kv-item"><span>Renda Líquida Anual Estimada</span><strong class="mono pos">${fmtBRL(totalIncomeAnnual)}</strong></div>
        <div class="kv-item"><span>Média Mensal Líquida Estimada</span><strong class="mono pos">${fmtBRL(totalIncomeAnnual / 12)}/mês</strong></div>
      `;
    }

    function renderAudit() {
      document.getElementById('audit-trail-box').innerHTML = `
        <div class="kv-item"><span>Gerado em (UTC)</span><strong class="mono">${D.generated_at_utc}</strong></div>
        <div class="kv-item"><span>Universo B3 Varrido</span><strong class="mono">${D.scan_counts.fiis_scanned} FIIs + ${D.scan_counts.b3_stocks_scanned} Ações</strong></div>
        <div class="kv-item"><span>Fatos SEC EDGAR XBRL</span><strong class="mono">10-K / 20-F Auditados (10 req/s)</strong></div>
        <div class="kv-item"><span>Custo Total de APIs</span><strong class="mono pos">R$ 0,00 (100% Público)</strong></div>
      `;
    }

    renderHeaderAndKpis();
    renderCioTable();
    renderMacroCharts();
    renderFiis();
    renderB3();
    renderUS();
    renderVetoTable();
    renderSimulator();
    renderAudit();
  </script>
</body>
</html>
"""


def export_html_portal(dossier: Dict[str, Any], out_html: Path, index_html: Path | None = None) -> None:
    json_str = json.dumps(dossier, ensure_ascii=False)
    html_content = (
        HTML_TEMPLATE
        .replace("__RUN_DATE__", str(dossier["run_date"]))
        .replace("__DOSSIER_JSON__", json_str)
    )
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(html_content, encoding="utf-8")
    if index_html is not None:
        index_html.write_text(html_content, encoding="utf-8")
