/* ==========================================================================
   Conselho Buffet Screener — Application Controller (Pure Vanilla JS)
   Zero CDN · Zero Build Step · Defensive Rendering · Interactive SVG Charts
   ========================================================================== */
(function () {
  'use strict';

  var DATA = window.SWEEP_DATA || null;

  /* ------------------------------------------------------------------------
     Formatting & Safe Escaping Helpers
     ------------------------------------------------------------------------ */
  function esc(str) {
    if (str === null || str === undefined) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function isNum(v) {
    return typeof v === 'number' && isFinite(v);
  }

  function fmtNum(v, decimals) {
    if (!isNum(v)) return '—';
    var d = typeof decimals === 'number' ? decimals : 2;
    return v.toLocaleString('pt-BR', {
      minimumFractionDigits: d,
      maximumFractionDigits: d
    });
  }

  function fmtPct(v, decimals, showPlus) {
    if (!isNum(v)) return '—';
    var prefix = showPlus && v > 0 ? '+' : '';
    return prefix + fmtNum(v, typeof decimals === 'number' ? decimals : 2) + '%';
  }

  function fmtMoney(v, currency) {
    if (!isNum(v)) return '—';
    var sym = currency === 'USD' ? 'US$ ' : 'R$ ';
    return sym + fmtNum(v, 2);
  }

  function statusClass(status) {
    var s = String(status || '').toUpperCase();
    if (s.indexOf('APROV') !== -1) return 'status-aprovado';
    if (s.indexOf('VET') !== -1) return 'status-vetado';
    return 'status-watchlist';
  }

  function byId(id) {
    return document.getElementById(id);
  }

  /* ------------------------------------------------------------------------
     Theme Toggle (prefers-color-scheme + localStorage)
     ------------------------------------------------------------------------ */
  function initTheme() {
    var btn = byId('theme-toggle');
    var icon = byId('theme-icon');
    var label = byId('theme-label');

    function apply(theme) {
      document.documentElement.setAttribute('data-theme', theme);
      if (btn) btn.setAttribute('aria-pressed', theme === 'dark' ? 'true' : 'false');
      if (icon) icon.textContent = theme === 'dark' ? '☀' : '☾';
      if (label) label.textContent = theme === 'dark' ? 'Claro' : 'Escuro';
    }

    var current = document.documentElement.getAttribute('data-theme') || 'light';
    apply(current);

    if (btn) {
      btn.addEventListener('click', function () {
        var cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
        var next = cur === 'dark' ? 'light' : 'dark';
        try {
          localStorage.setItem('cb_theme', next);
        } catch (e) {
          /* ignore storage errors */
        }
        apply(next);
      });
    }
  }

  /* ------------------------------------------------------------------------
     Shared Interactive SVG Tooltip
     ------------------------------------------------------------------------ */
  var tooltipEl = null;

  function showTooltip(evt, html) {
    if (!tooltipEl) tooltipEl = byId('chart-tooltip');
    if (!tooltipEl) return;
    tooltipEl.innerHTML = html;
    tooltipEl.hidden = false;

    var x = (evt && evt.clientX) || 0;
    var y = (evt && evt.clientY) || 0;
    if ((!x && !y) && evt && evt.target && evt.target.getBoundingClientRect) {
      var rect = evt.target.getBoundingClientRect();
      x = rect.left + rect.width / 2;
      y = rect.top;
    }

    var pad = 14;
    var tw = tooltipEl.offsetWidth || 160;
    var th = tooltipEl.offsetHeight || 50;
    var left = x + pad;
    var top = y - th - 10;

    if (left + tw > window.innerWidth - 10) {
      left = Math.max(10, x - tw - pad);
    }
    if (top < 10) {
      top = y + pad;
    }

    tooltipEl.style.left = Math.round(left) + 'px';
    tooltipEl.style.top = Math.round(top) + 'px';
  }

  function hideTooltip() {
    if (!tooltipEl) tooltipEl = byId('chart-tooltip');
    if (tooltipEl) tooltipEl.hidden = true;
  }

  /* ------------------------------------------------------------------------
     1. Hero / BLUF Section
     ------------------------------------------------------------------------ */
  function renderHero(data) {
    var macro = data.macro || {};
    var cio = data.cio || {};
    var risk = cio.risk || {};

    var headerDate = byId('header-date');
    if (headerDate) headerDate.textContent = data.run_date || '—';

    var blufDate = byId('bluf-date');
    if (blufDate) blufDate.textContent = data.run_date || '—';

    var blufPtax = byId('bluf-ptax');
    if (blufPtax) blufPtax.textContent = isNum(data.ptax) ? 'R$ ' + fmtNum(data.ptax, 4) : '—';

    var blufUtc = byId('bluf-utc');
    if (blufUtc) blufUtc.textContent = data.generated_at_utc || '—';

    var veredito = byId('cio-veredito');
    if (veredito) veredito.textContent = cio.veredito || 'EM DELIBERAÇÃO HITL';

    var kpis = [
      { label: 'Selic Meta', val: fmtPct(macro.selic, 2), sub: 'IPCA 12m: ' + fmtPct(macro.ipca_12m, 2) },
      { label: 'NTN-B 10Y Real', val: fmtPct(macro.ntnb_10y_real, 2), sub: 'Pré 10Y: ' + fmtPct(macro.pre_10y, 2) },
      { label: 'US Treasury 10Y', val: fmtPct(macro.us10y, 2), sub: 'US 2Y: ' + fmtPct(macro.us2y, 2) },
      { label: 'Volatilidade CIO', val: fmtPct(risk.vol, 1), sub: 'Ledoit-Wolf α: ' + fmtNum(risk.alpha_lw, 2) },
      { label: 'DY Líq. Carteira', val: fmtPct(risk.dy, 1), sub: 'Carrego estimado' },
      { label: 'CVaR 99% (Cauda)', val: fmtPct(risk.cvar99, 1), sub: 'Underwater: ' + (isNum(risk.underwater_m) ? risk.underwater_m + 'm' : '—') }
    ];

    var kpiGrid = byId('hero-kpis');
    if (kpiGrid) {
      kpiGrid.innerHTML = kpis.map(function (k) {
        return (
          '<div class="kpi-tile">' +
            '<span class="kpi-label">' + esc(k.label) + '</span>' +
            '<span class="kpi-value">' + esc(k.val) + '</span>' +
            '<span class="kpi-sub">' + esc(k.sub) + '</span>' +
          '</div>'
        );
      }).join('');
    }
  }

  /* ------------------------------------------------------------------------
     2. Top 7 x 7 Section
     ------------------------------------------------------------------------ */
  var activeCatId = null;
  var overviewMode = false;

  function renderAssetCard(asset, currency) {
    var rank = isNum(asset.rank) ? asset.rank : 0;
    var rankCls = rank === 1 ? ' rank-1' : (rank === 2 || rank === 3 ? ' rank-2' : '');
    var score = isNum(asset.score) ? Math.max(0, Math.min(100, asset.score)) : 0;
    var mosClass = isNum(asset.mos_pct) && asset.mos_pct < 0 ? ' val-mos-neg' : ' val-mos-pos';

    var metricsHtml = (asset.metrics || []).map(function (m) {
      return (
        '<span class="metric-chip">' +
          '<span class="metric-chip-label">' + esc(m.label) + ':</span>' +
          '<span class="metric-chip-val">' + esc(m.value) + '</span>' +
        '</span>'
      );
    }).join('');

    var flags = asset.flags || [];
    var flagsHtml = flags.length
      ? '<ul class="drawer-flags">' + flags.map(function (f) { return '<li>' + esc(f) + '</li>'; }).join('') + '</ul>'
      : '<p class="mono" style="margin:0;font-size:12px;">Sem alertas forenses relevantes registrados.</p>';

    return (
      '<article class="asset-card' + rankCls + '">' +
        '<div class="asset-row-main">' +
          '<div class="asset-identity">' +
            '<span class="rank-badge" aria-label="Posição ' + esc(rank) + '">#' + esc(rank) + '</span>' +
            '<div class="asset-title-group">' +
              '<div class="asset-ticker-line">' +
                '<span class="asset-ticker">' + esc(asset.ticker) + '</span>' +
                '<span class="status-badge ' + statusClass(asset.status) + '">' + esc(asset.status || 'WATCHLIST') + '</span>' +
              '</div>' +
              '<div class="asset-name" title="' + esc(asset.name) + '">' + esc(asset.name || '') + '</div>' +
            '</div>' +
          '</div>' +

          '<div class="score-block">' +
            '<div class="score-head">' +
              '<span>Score ADR-001</span>' +
              '<span class="score-num">' + fmtNum(asset.score, 1) + '</span>' +
            '</div>' +
            '<div class="score-track" role="progressbar" aria-valuenow="' + Math.round(score) + '" aria-valuemin="0" aria-valuemax="100" aria-label="Score ' + fmtNum(asset.score, 1) + ' de 100">' +
              '<div class="score-fill" style="width:' + score.toFixed(1) + '%"></div>' +
            '</div>' +
          '</div>' +

          '<div class="valuation-block">' +
            '<div class="val-col">' +
              '<span class="val-label">Preço</span>' +
              '<span class="val-num">' + esc(fmtMoney(asset.price, currency)) + '</span>' +
            '</div>' +
            '<div class="val-col">' +
              '<span class="val-label">Fair Value</span>' +
              '<span class="val-num">' + esc(fmtMoney(asset.fair_value, currency)) + '</span>' +
            '</div>' +
            '<div class="val-col">' +
              '<span class="val-label">MoS</span>' +
              '<span class="val-num' + mosClass + '">' + esc(fmtPct(asset.mos_pct, 1, true)) + '</span>' +
            '</div>' +
          '</div>' +
        '</div>' +

        (metricsHtml ? '<div class="asset-metrics-row">' + metricsHtml + '</div>' : '') +

        '<details class="asset-drawer">' +
          '<summary>Tese Fundamentalista &amp; Flags Forenses</summary>' +
          '<div class="drawer-body">' +
            '<p>' + esc(asset.thesis || 'Tese não informada.') + '</p>' +
            flagsHtml +
          '</div>' +
        '</details>' +
      '</article>'
    );
  }

  function renderCategoryPanel(categories) {
    var panel = byId('category-panel');
    var overview = byId('overview-panel');
    var btnOverview = byId('btn-overview-7x7');
    if (!panel || !overview) return;

    if (btnOverview) {
      btnOverview.setAttribute('aria-pressed', overviewMode ? 'true' : 'false');
    }

    if (overviewMode) {
      panel.hidden = true;
      overview.hidden = false;
      renderOverview7x7(categories, overview);
      return;
    }

    overview.hidden = true;
    panel.hidden = false;

    var cat = categories.find(function (c) { return c.id === activeCatId; }) || categories[0];
    if (!cat) {
      panel.innerHTML = '<p class="card">Nenhuma categoria disponível.</p>';
      return;
    }

    var criteriaHtml = (cat.criteria || []).map(function (cr) {
      return '<li class="criteria-pill">' + esc(cr) + '</li>';
    }).join('');

    var top7 = cat.top7 || [];
    var cardsHtml = top7.map(function (a) {
      return renderAssetCard(a, cat.currency || 'BRL');
    }).join('');

    panel.innerHTML =
      '<div class="cat-intro">' +
        '<div class="cat-intro-top">' +
          '<h3>' + esc(cat.label) + '</h3>' +
          '<span class="cat-stats">Aprovados: <strong>' + esc(cat.approved_count) + '</strong> / Varridos: <strong>' + esc(cat.screened_count) + '</strong> · Moeda: ' + esc(cat.currency || 'BRL') + '</span>' +
        '</div>' +
        '<p class="cat-desc">' + esc(cat.description || '') + '</p>' +
        (criteriaHtml ? '<ul class="criteria-list" aria-label="Critérios aplicados">' + criteriaHtml + '</ul>' : '') +
      '</div>' +
      '<div class="rank-list">' + cardsHtml + '</div>';
  }

  function renderOverview7x7(categories, container) {
    var html = '<div class="overview-grid">' + categories.map(function (cat) {
      var items = (cat.top7 || []).map(function (a) {
        return (
          '<li class="overview-item">' +
            '<span class="overview-rank">#' + esc(a.rank) + '</span>' +
            '<span class="overview-ticker">' + esc(a.ticker) + '</span>' +
            '<span class="overview-score">' + fmtNum(a.score, 1) + '</span>' +
            '<span class="status-badge ' + statusClass(a.status) + '">' + esc(a.status === 'APROVADO' ? 'APROV' : 'WATCH') + '</span>' +
          '</li>'
        );
      }).join('');

      return (
        '<article class="overview-card">' +
          '<div class="overview-card-head">' +
            '<h3>' + esc(cat.label) + '</h3>' +
            '<button type="button" class="overview-jump" data-jump-cat="' + esc(cat.id) + '">Detalhes →</button>' +
          '</div>' +
          '<ol class="overview-list">' + items + '</ol>' +
        '</article>'
      );
    }).join('') + '</div>';

    container.innerHTML = html;

    var jumpBtns = container.querySelectorAll('[data-jump-cat]');
    jumpBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var targetId = btn.getAttribute('data-jump-cat');
        overviewMode = false;
        activeCatId = targetId;
        updateTabStates();
        renderCategoryPanel(categories);
      });
    });
  }

  function updateTabStates() {
    var tabs = document.querySelectorAll('#category-tabs .chip-tab');
    tabs.forEach(function (t) {
      var isSelected = !overviewMode && t.getAttribute('data-cat-id') === activeCatId;
      t.setAttribute('aria-selected', isSelected ? 'true' : 'false');
    });
  }

  function initTop7(data) {
    var categories = data.categories || [];
    var tabsEl = byId('category-tabs');
    var btnOverview = byId('btn-overview-7x7');
    if (!tabsEl || !categories.length) return;

    activeCatId = categories[0].id;

    tabsEl.innerHTML = categories.map(function (cat, idx) {
      var count = (cat.top7 || []).length;
      return (
        '<button type="button" role="tab" class="chip-tab" data-cat-id="' + esc(cat.id) + '" aria-selected="' + (idx === 0 ? 'true' : 'false') + '">' +
          '<span>' + esc(cat.short || cat.label) + '</span>' +
          '<span class="chip-count">' + esc(count) + '</span>' +
        '</button>'
      );
    }).join('');

    tabsEl.addEventListener('click', function (evt) {
      var btn = evt.target.closest('.chip-tab');
      if (!btn) return;
      overviewMode = false;
      activeCatId = btn.getAttribute('data-cat-id');
      updateTabStates();
      renderCategoryPanel(categories);
    });

    if (btnOverview) {
      btnOverview.addEventListener('click', function () {
        overviewMode = !overviewMode;
        updateTabStates();
        renderCategoryPanel(categories);
      });
    }

    renderCategoryPanel(categories);
  }

  /* ------------------------------------------------------------------------
     3. Macro & Interactive SVG Yield Curves
     ------------------------------------------------------------------------ */
  function buildLineChartSVG(container, config) {
    if (!container) return;
    var labels = config.labels || [];
    var series = config.series || [];
    if (!labels.length || !series.length) {
      container.innerHTML = '<p class="card-sub">Dados de curva indisponíveis.</p>';
      return;
    }

    var allVals = [];
    series.forEach(function (s) {
      (s.values || []).forEach(function (v) {
        if (isNum(v)) allVals.push(v);
      });
    });

    if (!allVals.length) {
      container.innerHTML = '<p class="card-sub">Sem pontos numéricos válidos.</p>';
      return;
    }

    var minVal = Math.min.apply(null, allVals);
    var maxVal = Math.max.apply(null, allVals);
    var padY = Math.max(0.4, (maxVal - minVal) * 0.16);
    var yMin = Math.floor((minVal - padY) * 2) / 2;
    var yMax = Math.ceil((maxVal + padY) * 2) / 2;
    if (yMax <= yMin) yMax = yMin + 1;

    var W = 560;
    var H = 250;
    var M = { top: 18, right: 20, bottom: 34, left: 46 };
    var plotW = W - M.left - M.right;
    var plotH = H - M.top - M.bottom;

    function xPos(i) {
      if (labels.length === 1) return M.left + plotW / 2;
      return M.left + (i / (labels.length - 1)) * plotW;
    }

    function yPos(val) {
      return M.top + ((yMax - val) / (yMax - yMin)) * plotH;
    }

    var svg = [];
    svg.push('<svg viewBox="0 0 ' + W + ' ' + H + '" xmlns="http://www.w3.org/2000/svg" focusable="false">');

    // Horizontal gridlines (4 steps)
    var steps = 4;
    for (var g = 0; g <= steps; g++) {
      var gv = yMin + ((yMax - yMin) * g) / steps;
      var gy = yPos(gv);
      svg.push('<line x1="' + M.left + '" y1="' + gy.toFixed(1) + '" x2="' + (W - M.right) + '" y2="' + gy.toFixed(1) + '" stroke="var(--chart-grid)" stroke-width="1"/>');
      svg.push('<text x="' + (M.left - 8) + '" y="' + (gy + 4).toFixed(1) + '" text-anchor="end" font-size="11" font-family="var(--font-mono)" fill="var(--chart-axis)">' + fmtNum(gv, 1) + '%</text>');
    }

    // X-axis labels
    labels.forEach(function (lbl, i) {
      var lx = xPos(i);
      svg.push('<text x="' + lx.toFixed(1) + '" y="' + (H - 10) + '" text-anchor="middle" font-size="11" font-family="var(--font-mono)" fill="var(--chart-axis)">' + esc(lbl) + '</text>');
    });

    // Series polylines + points
    series.forEach(function (s, sIdx) {
      var pts = [];
      (s.values || []).forEach(function (v, i) {
        if (isNum(v)) {
          pts.push(xPos(i).toFixed(1) + ',' + yPos(v).toFixed(1));
        }
      });

      if (pts.length > 1) {
        svg.push('<polyline fill="none" stroke="' + s.color + '" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" points="' + pts.join(' ') + '"/>');
      }

      (s.values || []).forEach(function (v, i) {
        if (!isNum(v)) return;
        var cx = xPos(i).toFixed(1);
        var cy = yPos(v).toFixed(1);
        svg.push(
          '<circle class="chart-point-hit" tabindex="0" cx="' + cx + '" cy="' + cy + '" r="5" fill="var(--bg-surface)" stroke="' + s.color + '" stroke-width="2.5" ' +
          'data-series="' + esc(s.name) + '" data-label="' + esc(labels[i]) + '" data-val="' + esc(fmtPct(v, 2)) + '" data-sidx="' + sIdx + '" data-pidx="' + i + '"/>'
        );
      });
    });

    svg.push('</svg>');
    container.innerHTML = svg.join('');

    // Wire interactive tooltips
    var points = container.querySelectorAll('.chart-point-hit');
    points.forEach(function (pt) {
      var handler = function (evt) {
        var pidx = parseInt(pt.getAttribute('data-pidx'), 10);
        var lbl = labels[pidx] || '';
        var lines = ['<strong>Vértice ' + esc(lbl) + '</strong>'];
        series.forEach(function (s) {
          var v = s.values && s.values[pidx];
          if (isNum(v)) {
            lines.push(esc(s.name) + ': ' + esc(fmtPct(v, 2)));
          }
        });
        showTooltip(evt, lines.join('<br>'));
      };
      pt.addEventListener('mouseenter', handler);
      pt.addEventListener('mousemove', handler);
      pt.addEventListener('focus', handler);
      pt.addEventListener('mouseleave', hideTooltip);
      pt.addEventListener('blur', hideTooltip);
    });
  }

  function renderMacro(data) {
    var m = data.macro || {};
    var regimeEl = byId('macro-regime-cards');
    if (regimeEl) {
      regimeEl.innerHTML =
        '<article class="card regime-card">' +
          '<span class="regime-label">Regime Macroeconômico Atual</span>' +
          '<p class="regime-text">' + esc(m.regime || '—') + '</p>' +
        '</article>' +
        '<article class="card regime-card posture">' +
          '<span class="regime-label">Postura Estratégica Recomendada</span>' +
          '<p class="regime-text">' + esc(m.postura || '—') + '</p>' +
        '</article>';
    }

    var sv = m.svensson || {};
    buildLineChartSVG(byId('chart-svensson'), {
      labels: sv.labels || [],
      series: [
        { name: 'Nominal (Pré)', values: sv.nominal || [], color: 'var(--chart-line-1)' },
        { name: 'Real (NTN-B)', values: sv.real || [], color: 'var(--chart-line-2)' }
      ]
    });

    var us = m.us_curve || {};
    buildLineChartSVG(byId('chart-us-curve'), {
      labels: us.labels || [],
      series: [
        { name: 'US Treasury', values: us.values || [], color: 'var(--chart-line-3)' }
      ]
    });

    var beir = m.beir || {};
    var metricsEl = byId('macro-beir-taylor');
    if (metricsEl) {
      var cards = [
        {
          label: 'BEIR (Inflação Implícita)',
          val: fmtPct(beir['10Y'], 2),
          sub: '2Y: ' + fmtPct(beir['2Y'], 2) + ' · 5Y: ' + fmtPct(beir['5Y'], 2)
        },
        {
          label: 'Regra de Taylor BR',
          val: fmtPct(m.taylor_br, 2),
          sub: 'Selic Atual: ' + fmtPct(m.selic, 2) + ' · CRP: ' + fmtPct(m.crp_br, 2)
        },
        {
          label: 'Regra de Taylor EUA',
          val: fmtPct(m.taylor_us, 2),
          sub: 'EFFR Atual: ' + fmtPct(m.effr, 2)
        },
        {
          label: 'NKPC / Inflação EUA',
          val: fmtPct(m.sticky_cpi, 2),
          sub: 'Sticky CPI · Core CPI: ' + fmtPct(m.core_cpi, 2)
        }
      ];
      metricsEl.innerHTML = cards.map(function (c) {
        return (
          '<div class="macro-mini">' +
            '<span class="macro-mini-label">' + esc(c.label) + '</span>' +
            '<span class="macro-mini-val">' + esc(c.val) + '</span>' +
            '<span class="macro-mini-sub">' + esc(c.sub) + '</span>' +
          '</div>'
        );
      }).join('');
    }
  }

  /* ------------------------------------------------------------------------
     4. CIO SCQA, Blood Test, Fronts RRC SVG & Allocation Table
     ------------------------------------------------------------------------ */
  function buildFrontsBarSVG(container, fronts) {
    if (!container) return;
    if (!fronts || !fronts.length) {
      container.innerHTML = '<p class="card-sub">Dados de frentes indisponíveis.</p>';
      return;
    }

    var maxV = 10;
    fronts.forEach(function (f) {
      if (isNum(f.weight) && f.weight > maxV) maxV = f.weight;
      if (isNum(f.rrc) && f.rrc > maxV) maxV = f.rrc;
    });
    maxV = Math.ceil((maxV + 3) / 5) * 5;

    var W = 580;
    var H = 250;
    var M = { top: 18, right: 16, bottom: 48, left: 42 };
    var plotW = W - M.left - M.right;
    var plotH = H - M.top - M.bottom;
    var groupW = plotW / fronts.length;
    var barW = Math.min(24, groupW * 0.32);

    function yPos(v) {
      return M.top + ((maxV - v) / maxV) * plotH;
    }

    var svg = [];
    svg.push('<svg viewBox="0 0 ' + W + ' ' + H + '" xmlns="http://www.w3.org/2000/svg" focusable="false">');

    for (var g = 0; g <= 4; g++) {
      var gv = (maxV * g) / 4;
      var gy = yPos(gv);
      svg.push('<line x1="' + M.left + '" y1="' + gy.toFixed(1) + '" x2="' + (W - M.right) + '" y2="' + gy.toFixed(1) + '" stroke="var(--chart-grid)" stroke-width="1"/>');
      svg.push('<text x="' + (M.left - 6) + '" y="' + (gy + 4).toFixed(1) + '" text-anchor="end" font-size="11" font-family="var(--font-mono)" fill="var(--chart-axis)">' + Math.round(gv) + '%</text>');
    }

    fronts.forEach(function (f, i) {
      var cx = M.left + groupW * i + groupW / 2;
      var wVal = isNum(f.weight) ? f.weight : 0;
      var rVal = isNum(f.rrc) ? f.rrc : 0;
      var wy = yPos(wVal);
      var ry = yPos(rVal);
      var base = M.top + plotH;

      svg.push(
        '<rect class="chart-point-hit" tabindex="0" x="' + (cx - barW - 2).toFixed(1) + '" y="' + wy.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + Math.max(1, base - wy).toFixed(1) + '" rx="3" fill="var(--chart-line-1)" data-fidx="' + i + '"/>'
      );
      svg.push(
        '<rect class="chart-point-hit" tabindex="0" x="' + (cx + 2).toFixed(1) + '" y="' + ry.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + Math.max(1, base - ry).toFixed(1) + '" rx="3" fill="var(--chart-line-2)" data-fidx="' + i + '"/>'
      );

      var shortLbl = String(f.label || '').replace('Ações ', '');
      svg.push('<text x="' + cx.toFixed(1) + '" y="' + (H - 14) + '" text-anchor="middle" font-size="10.5" font-family="var(--font-sans)" fill="var(--chart-axis)">' + esc(shortLbl) + '</text>');
    });

    svg.push('</svg>');
    container.innerHTML = svg.join('');

    container.querySelectorAll('.chart-point-hit').forEach(function (bar) {
      var handler = function (evt) {
        var idx = parseInt(bar.getAttribute('data-fidx'), 10);
        var f = fronts[idx];
        if (!f) return;
        showTooltip(
          evt,
          '<strong>' + esc(f.label) + '</strong><br>Peso Capital: ' + esc(fmtPct(f.weight, 1)) + '<br>Euler RRC: ' + esc(fmtPct(f.rrc, 1))
        );
      };
      bar.addEventListener('mouseenter', handler);
      bar.addEventListener('mousemove', handler);
      bar.addEventListener('focus', handler);
      bar.addEventListener('mouseleave', hideTooltip);
      bar.addEventListener('blur', hideTooltip);
    });
  }

  function renderCIO(data) {
    var cio = data.cio || {};
    var scqa = cio.scqa || {};
    var risk = cio.risk || {};

    var scqaEl = byId('cio-scqa');
    if (scqaEl) {
      var blocks = [
        { key: 'S · Situação', text: scqa.s, cls: '' },
        { key: 'C · Complicação', text: scqa.c, cls: '' },
        { key: 'Q · Questão-Chave', text: scqa.q, cls: '' },
        { key: 'A · Resposta (BLUF)', text: scqa.a, cls: ' answer' }
      ];
      scqaEl.innerHTML = blocks.map(function (b) {
        return (
          '<article class="scqa-card' + b.cls + '">' +
            '<span class="scqa-badge">' + esc(b.key) + '</span>' +
            '<p>' + esc(b.text || '—') + '</p>' +
          '</article>'
        );
      }).join('');
    }

    var bloodEl = byId('blood-test-card');
    if (bloodEl) {
      var uw = isNum(risk.underwater_m) ? risk.underwater_m : 0;
      var limit = isNum(risk.underwater_limit_m) && risk.underwater_limit_m > 0 ? risk.underwater_limit_m : 24;
      var pct = Math.min(100, Math.max(0, (uw / limit) * 100));
      var ok = risk.blood_test_ok !== false && uw <= limit;

      bloodEl.innerHTML =
        '<div class="blood-header">' +
          '<div>' +
            '<h3 class="card-title">Teste de Sangue (Blood Test)</h3>' +
            '<p class="card-sub">Resiliência a drawdown e recuperação máxima</p>' +
          '</div>' +
          '<span class="status-badge ' + (ok ? 'status-aprovado' : 'status-vetado') + '">' + (ok ? 'APROVADO' : 'LIMITE EXCEDIDO') + '</span>' +
        '</div>' +
        '<div class="underwater-bar-wrap">' +
          '<div class="underwater-labels">' +
            '<span>Underwater Duration Projetado</span>' +
            '<strong class="mono">' + esc(uw) + 'm / ' + esc(limit) + 'm</strong>' +
          '</div>' +
          '<div class="underwater-track" role="progressbar" aria-valuenow="' + uw + '" aria-valuemin="0" aria-valuemax="' + limit + '">' +
            '<div class="underwater-fill' + (ok ? '' : ' danger') + '" style="width:' + pct.toFixed(1) + '%"></div>' +
          '</div>' +
        '</div>' +
        '<div class="blood-metrics">' +
          '<div class="blood-stat"><span class="blood-stat-label">Volatilidade Anual</span><span class="blood-stat-val">' + esc(fmtPct(risk.vol, 1)) + '</span></div>' +
          '<div class="blood-stat"><span class="blood-stat-label">CVaR 99%</span><span class="blood-stat-val">' + esc(fmtPct(risk.cvar99, 1)) + '</span></div>' +
          '<div class="blood-stat"><span class="blood-stat-label">Drawdown P1</span><span class="blood-stat-val">' + esc(fmtPct(risk.dd_p1, 1)) + '</span></div>' +
          '<div class="blood-stat"><span class="blood-stat-label">Ledoit-Wolf α</span><span class="blood-stat-val">' + esc(fmtNum(risk.alpha_lw, 2)) + '</span></div>' +
        '</div>';
    }

    buildFrontsBarSVG(byId('chart-fronts-rrc'), cio.fronts || []);

    // Allocation Filterable Table
    var alloc = cio.allocation || [];
    var catSelect = byId('alloc-category-filter');
    var searchInput = byId('alloc-search');
    var tbody = byId('alloc-tbody');
    var countLabel = byId('alloc-count-label');

    if (catSelect) {
      var seen = {};
      alloc.forEach(function (item) {
        var cid = item.category_id || item.category_label;
        if (cid && !seen[cid]) {
          seen[cid] = item.category_label || cid;
        }
      });
      var opts = '<option value="all">Todas as categorias</option>' + Object.keys(seen).map(function (k) {
        return '<option value="' + esc(k) + '">' + esc(seen[k]) + '</option>';
      }).join('');
      catSelect.innerHTML = opts;
    }

    function drawAlloc() {
      if (!tbody) return;
      var catVal = catSelect ? catSelect.value : 'all';
      var q = searchInput ? searchInput.value.trim().toLowerCase() : '';

      var filtered = alloc.filter(function (row) {
        var cid = row.category_id || row.category_label;
        var matchCat = catVal === 'all' || cid === catVal;
        var matchQ = !q || String(row.ticker || '').toLowerCase().indexOf(q) !== -1 || String(row.category_label || '').toLowerCase().indexOf(q) !== -1;
        return matchCat && matchQ;
      });

      var totalW = filtered.reduce(function (acc, r) { return acc + (isNum(r.weight) ? r.weight : 0); }, 0);
      if (countLabel) {
        countLabel.textContent = filtered.length + ' posições exibidas · Soma de peso: ' + fmtPct(totalW, 1);
      }

      if (!filtered.length) {
        tbody.innerHTML = '<tr class="empty-row"><td colspan="7">Nenhuma posição encontrada para os filtros aplicados.</td></tr>';
        return;
      }

      tbody.innerHTML = filtered.map(function (r) {
        return (
          '<tr>' +
            '<td data-label="Ticker"><strong class="mono">' + esc(r.ticker) + '</strong></td>' +
            '<td data-label="Categoria">' + esc(r.category_label || r.category_id) + '</td>' +
            '<td data-label="Moeda" class="mono">' + esc(r.currency || 'BRL') + '</td>' +
            '<td data-label="Preço" class="num">' + esc(fmtMoney(r.price, r.currency)) + '</td>' +
            '<td data-label="Peso (%)" class="num">' + esc(fmtPct(r.weight, 1)) + '</td>' +
            '<td data-label="Euler RRC (%)" class="num">' + esc(fmtPct(r.rrc, 1)) + '</td>' +
            '<td data-label="DY Líq. (%)" class="num">' + esc(fmtPct(r.dy_net, 1)) + '</td>' +
          '</tr>'
        );
      }).join('');
    }

    if (catSelect) catSelect.addEventListener('change', drawAlloc);
    if (searchInput) searchInput.addEventListener('input', drawAlloc);
    drawAlloc();
  }

  /* ------------------------------------------------------------------------
     5. Red Team Forense (Vetoed Assets)
     ------------------------------------------------------------------------ */
  function renderRedTeam(data) {
    var vetoed = data.vetoed || [];
    var catSelect = byId('vetoed-category-filter');
    var searchInput = byId('vetoed-search');
    var tbody = byId('vetoed-tbody');
    var countLabel = byId('vetoed-count-label');

    if (catSelect) {
      var cats = [];
      vetoed.forEach(function (v) {
        if (v.category && cats.indexOf(v.category) === -1) cats.push(v.category);
      });
      catSelect.innerHTML = '<option value="all">Todas as categorias</option>' + cats.map(function (c) {
        return '<option value="' + esc(c) + '">' + esc(c) + '</option>';
      }).join('');
    }

    function drawVetoed() {
      if (!tbody) return;
      var catVal = catSelect ? catSelect.value : 'all';
      var q = searchInput ? searchInput.value.trim().toLowerCase() : '';

      var filtered = vetoed.filter(function (v) {
        var matchCat = catVal === 'all' || v.category === catVal;
        var matchQ = !q ||
          String(v.ticker || '').toLowerCase().indexOf(q) !== -1 ||
          (v.reasons || []).join(' ').toLowerCase().indexOf(q) !== -1;
        return matchCat && matchQ;
      });

      if (countLabel) {
        countLabel.textContent = filtered.length + ' de ' + vetoed.length + ' ativos vetados exibidos';
      }

      if (!filtered.length) {
        tbody.innerHTML = '<tr class="empty-row"><td colspan="5">Nenhum ativo vetado encontrado com esses filtros.</td></tr>';
        return;
      }

      tbody.innerHTML = filtered.map(function (v) {
        var reasonsHtml = '<ul class="reason-list">' + (v.reasons || []).map(function (r) {
          return '<li>' + esc(r) + '</li>';
        }).join('') + '</ul>';

        return (
          '<tr>' +
            '<td data-label="Ticker"><strong class="mono">' + esc(v.ticker) + '</strong></td>' +
            '<td data-label="Categoria">' + esc(v.category || '—') + '</td>' +
            '<td data-label="Status"><span class="status-badge status-vetado">VETADO</span></td>' +
            '<td data-label="Preço Ref." class="num">' + esc(v.price || '—') + '</td>' +
            '<td data-label="Motivos Forenses" class="cell-reasons">' + reasonsHtml + '</td>' +
          '</tr>'
        );
      }).join('');
    }

    if (catSelect) catSelect.addEventListener('change', drawVetoed);
    if (searchInput) searchInput.addEventListener('input', drawVetoed);
    drawVetoed();
  }

  /* ------------------------------------------------------------------------
     6. Simulador de Aporte (PTAX + Integer Shares + Net Annual/Monthly Income)
     ------------------------------------------------------------------------ */
  function initSimulator(data) {
    var input = byId('sim-amount');
    var summaryEl = byId('sim-summary');
    var tbody = byId('sim-tbody');
    var alloc = (data.cio && data.cio.allocation) || [];
    var ptax = isNum(data.ptax) && data.ptax > 0 ? data.ptax : 5.80;

    function calculate() {
      var raw = input ? parseFloat(input.value) : 50000;
      var budget = isFinite(raw) && raw > 0 ? raw : 0;

      var totalWeight = alloc.reduce(function (acc, a) { return acc + (isNum(a.weight) ? a.weight : 0); }, 0);
      if (totalWeight <= 0) totalWeight = 100;

      var totalSpent = 0;
      var totalAnnualNet = 0;

      var rows = alloc.map(function (item) {
        var normW = (isNum(item.weight) ? item.weight : 0) / totalWeight;
        var targetBRL = budget * normW;
        var unitBRL = isNum(item.price) && item.price > 0
          ? (item.currency === 'USD' ? item.price * ptax : item.price)
          : 0;
        var qty = unitBRL > 0 ? Math.floor(targetBRL / unitBRL) : 0;
        var spent = qty * unitBRL;
        var dyNet = isNum(item.dy_net) ? item.dy_net : 0;
        var annualIncome = spent * (dyNet / 100);

        totalSpent += spent;
        totalAnnualNet += annualIncome;

        return {
          ticker: item.ticker,
          category: item.category_label || item.category_id,
          currency: item.currency || 'BRL',
          weight: item.weight,
          unitBRL: unitBRL,
          qty: qty,
          spent: spent,
          annualIncome: annualIncome
        };
      });

      var residual = Math.max(0, budget - totalSpent);
      var monthlyNet = totalAnnualNet / 12;
      var effYield = totalSpent > 0 ? (totalAnnualNet / totalSpent) * 100 : 0;

      if (summaryEl) {
        summaryEl.innerHTML =
          '<div class="sim-stat">' +
            '<span class="sim-stat-label">Capital Alocado (Cotas Inteiras)</span>' +
            '<span class="sim-stat-val">' + esc(fmtMoney(totalSpent, 'BRL')) + '</span>' +
          '</div>' +
          '<div class="sim-stat">' +
            '<span class="sim-stat-label">Caixa Residual (Troco)</span>' +
            '<span class="sim-stat-val">' + esc(fmtMoney(residual, 'BRL')) + '</span>' +
          '</div>' +
          '<div class="sim-stat">' +
            '<span class="sim-stat-label">Renda Líquida / Ano</span>' +
            '<span class="sim-stat-val accent">' + esc(fmtMoney(totalAnnualNet, 'BRL')) + '</span>' +
          '</div>' +
          '<div class="sim-stat">' +
            '<span class="sim-stat-label">Renda Líq. / Mês (DY ' + esc(fmtPct(effYield, 2)) + ')</span>' +
            '<span class="sim-stat-val accent">' + esc(fmtMoney(monthlyNet, 'BRL')) + '</span>' +
          '</div>';
      }

      if (tbody) {
        if (!rows.length) {
          tbody.innerHTML = '<tr class="empty-row"><td colspan="7">Sem posições na carteira CIO para simulação.</td></tr>';
          return;
        }
        tbody.innerHTML = rows.map(function (r) {
          return (
            '<tr>' +
              '<td data-label="Ticker"><strong class="mono">' + esc(r.ticker) + '</strong>' + (r.currency === 'USD' ? ' <span class="mono" style="font-size:11px;color:var(--text-muted);">(USD→BRL)</span>' : '') + '</td>' +
              '<td data-label="Categoria">' + esc(r.category) + '</td>' +
              '<td data-label="Peso Alvo" class="num">' + esc(fmtPct(r.weight, 1)) + '</td>' +
              '<td data-label="Preço Unit. (R$)" class="num">' + esc(fmtMoney(r.unitBRL, 'BRL')) + '</td>' +
              '<td data-label="Qtd. Inteira" class="num"><strong>' + esc(r.qty) + '</strong></td>' +
              '<td data-label="Valor Alocado (R$)" class="num">' + esc(fmtMoney(r.spent, 'BRL')) + '</td>' +
              '<td data-label="Renda Líq./Ano (R$)" class="num">' + esc(fmtMoney(r.annualIncome, 'BRL')) + '</td>' +
            '</tr>'
          );
        }).join('');
      }
    }

    if (input) {
      input.addEventListener('input', calculate);
    }

    document.querySelectorAll('.preset-btn').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var amt = btn.getAttribute('data-amount');
        if (input && amt) {
          input.value = amt;
          calculate();
        }
      });
    });

    calculate();
  }

  /* ------------------------------------------------------------------------
     7. Sources & Disclaimer
     ------------------------------------------------------------------------ */
  function renderMethodology(data) {
    var sourcesEl = byId('sources-list');
    if (sourcesEl) {
      var sources = data.sources || [];
      sourcesEl.innerHTML = sources.map(function (s) {
        return (
          '<div class="source-item">' +
            '<span class="source-name">' + esc(s.name) + '</span>' +
            '<span class="source-scope">' + esc(s.scope) + '</span>' +
          '</div>'
        );
      }).join('');
    }

    var discEl = byId('disclaimer-text');
    if (discEl) {
      discEl.textContent = data.disclaimer || 'Material exclusivamente educacional e quantitativo para deliberação humana (HITL). Não constitui recomendação de investimento.';
    }
  }

  /* ------------------------------------------------------------------------
     Bootstrap
     ------------------------------------------------------------------------ */
  function bootstrap() {
    initTheme();

    if (!DATA) {
      var main = byId('conteudo-principal');
      if (main) {
        main.innerHTML = '<div class="card"><h2>Dados da varredura não encontrados</h2><p>Verifique se <code>data/sweep.js</code> ou <code>data/sweep.sample.js</code> foi carregado corretamente.</p></div>';
      }
      return;
    }

    renderHero(DATA);
    initTop7(DATA);
    renderMacro(DATA);
    renderCIO(DATA);
    renderRedTeam(DATA);
    initSimulator(DATA);
    renderMethodology(DATA);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', bootstrap);
  } else {
    bootstrap();
  }
})();
