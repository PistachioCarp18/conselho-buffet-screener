/* Conselho Buffet Screener — Sample Fallback Dataset (Top 7 x 7)
 * Carregado apenas quando `data/sweep.js` não definiu `window.SWEEP_DATA`.
 */
(function () {
  if (typeof window === 'undefined' || window.SWEEP_DATA) return;

  window.SWEEP_DATA = {
    run_date: '2026-11-26',
    generated_at_utc: '2026-11-26T18:30:00Z',
    ptax: 5.8825,
    macro: {
      selic: 13.75,
      ipca_12m: 4.63,
      ntnb_10y_real: 7.73,
      pre_10y: 15.44,
      beir: { '2Y': 7.20, '5Y': 7.08, '10Y': 7.15 },
      us10y: 4.85,
      us2y: 4.61,
      effr: 3.88,
      core_cpi: 2.76,
      sticky_cpi: 3.46,
      crp_br: 4.97,
      taylor_br: 13.64,
      taylor_us: 3.90,
      svensson: {
        labels: ['0.5Y', '1Y', '2Y', '3Y', '5Y', '7Y', '10Y', '15Y', '20Y'],
        nominal: [14.12, 14.58, 14.95, 15.14, 15.32, 15.40, 15.44, 15.38, 15.29],
        real: [8.18, 7.96, 7.82, 7.77, 7.75, 7.74, 7.73, 7.68, 7.62]
      },
      us_curve: {
        labels: ['1M', '3M', '6M', '1Y', '2Y', '5Y', '10Y', '20Y', '30Y'],
        values: [4.28, 4.35, 4.44, 4.52, 4.61, 4.74, 4.85, 5.06, 5.01]
      },
      regime: 'Juro Real Restritivo Global + Prêmio Fiscal Brasil Elevado',
      postura: 'Barbell de Qualidade: Renda Real Isenta (FIIs & Dividendos B3) + Compounders Dolarizados com Margem de Segurança'
    },
    cio: {
      veredito: 'APROVADO PARA DELIBERAÇÃO HITL',
      scqa: {
        s: 'Juro real doméstico (NTN-B 10Y em 7,73% a.a.) e Treasuries longas (US 10Y em 4,85%) impõem custo de oportunidade historicamente elevado, comprimindo múltiplos de ativos geradores de caixa na B3 e nos EUA.',
        c: 'A dispersão fundamentalista ampliou: empresas alavancadas e fundos com vacância estrutural apresentam risco de armadilha de valor (value trap), exigindo triagem forense determinística (Beneish M-Score, Altman Z, FCF Yield).',
        q: 'Como estruturar uma carteira multi-ativos 7×7 que capture carrego real isento acima da NTN-B, preserve poder de compra em dólar e respeite o orçamento de risco institucional (Underwater ≤ 24m)?',
        a: 'Concentrar capital nas 7 frentes aprovadas pelo motor ADR-001, com alocação orientada a Euler Risk Contribution (RRC), priorizando FIIs descontados com spread > NTN-B + 1,5%, ações BR de alto ROIC/DY e compounders/ETFs EUA.'
      },
      risk: {
        vol: 12.6,
        dy: 7.5,
        cvar99: 28.4,
        dd_p1: 8.0,
        underwater_m: 10,
        underwater_limit_m: 24,
        alpha_lw: 0.42,
        blood_test_ok: true
      },
      fronts: [
        { label: 'FIIs Brasil', weight: 20.0, rrc: 14.5 },
        { label: 'Ações BR Div', weight: 18.0, rrc: 19.2 },
        { label: 'Ações BR Val', weight: 12.0, rrc: 15.8 },
        { label: 'ETFs BR', weight: 8.0, rrc: 7.4 },
        { label: 'Ações EUA Div', weight: 15.0, rrc: 14.1 },
        { label: 'Ações EUA Val', weight: 15.0, rrc: 17.5 },
        { label: 'ETFs EUA', weight: 12.0, rrc: 11.5 }
      ],
      allocation: [
        { ticker: 'TRXF11', category_id: 'fii', category_label: 'FIIs Brasil', currency: 'BRL', weight: 5.5, rrc: 3.9, dy_net: 12.8, price: 96.40 },
        { ticker: 'BTLG11', category_id: 'fii', category_label: 'FIIs Brasil', currency: 'BRL', weight: 5.0, rrc: 3.5, dy_net: 9.8, price: 95.10 },
        { ticker: 'KNCR11', category_id: 'fii', category_label: 'FIIs Brasil', currency: 'BRL', weight: 5.0, rrc: 3.1, dy_net: 13.4, price: 101.80 },
        { ticker: 'HGLG11', category_id: 'fii', category_label: 'FIIs Brasil', currency: 'BRL', weight: 4.5, rrc: 4.0, dy_net: 9.2, price: 152.30 },
        { ticker: 'BBSE3', category_id: 'br_div', category_label: 'Ações BR Dividendos', currency: 'BRL', weight: 6.5, rrc: 6.4, dy_net: 10.6, price: 34.80 },
        { ticker: 'ITUB4', category_id: 'br_div', category_label: 'Ações BR Dividendos', currency: 'BRL', weight: 6.0, rrc: 6.6, dy_net: 7.8, price: 33.90 },
        { ticker: 'EGIE3', category_id: 'br_div', category_label: 'Ações BR Dividendos', currency: 'BRL', weight: 5.5, rrc: 6.2, dy_net: 8.1, price: 41.20 },
        { ticker: 'WEGE3', category_id: 'br_growth', category_label: 'Ações BR Valorização', currency: 'BRL', weight: 6.5, rrc: 8.4, dy_net: 1.6, price: 51.40 },
        { ticker: 'PRIO3', category_id: 'br_growth', category_label: 'Ações BR Valorização', currency: 'BRL', weight: 5.5, rrc: 7.4, dy_net: 2.1, price: 42.70 },
        { ticker: 'DIVO11', category_id: 'etf_br', category_label: 'ETFs Brasil (B3)', currency: 'BRL', weight: 4.5, rrc: 4.1, dy_net: 0.0, price: 91.50 },
        { ticker: 'IVVB11', category_id: 'etf_br', category_label: 'ETFs Brasil (B3)', currency: 'BRL', weight: 3.5, rrc: 3.3, dy_net: 0.0, price: 368.00 },
        { ticker: 'JNJ', category_id: 'us_div', category_label: 'Ações EUA Dividendos', currency: 'USD', weight: 5.5, rrc: 4.9, dy_net: 2.2, price: 154.20 },
        { ticker: 'PG', category_id: 'us_div', category_label: 'Ações EUA Dividendos', currency: 'USD', weight: 5.0, rrc: 4.6, dy_net: 1.7, price: 168.50 },
        { ticker: 'ABBV', category_id: 'us_div', category_label: 'Ações EUA Dividendos', currency: 'USD', weight: 4.5, rrc: 4.6, dy_net: 2.6, price: 176.90 },
        { ticker: 'MSFT', category_id: 'us_growth', category_label: 'Ações EUA Valorização', currency: 'USD', weight: 5.5, rrc: 6.1, dy_net: 0.5, price: 421.30 },
        { ticker: 'GOOGL', category_id: 'us_growth', category_label: 'Ações EUA Valorização', currency: 'USD', weight: 5.0, rrc: 5.9, dy_net: 0.4, price: 174.80 },
        { ticker: 'BRK.B', category_id: 'us_growth', category_label: 'Ações EUA Valorização', currency: 'USD', weight: 4.5, rrc: 5.5, dy_net: 0.0, price: 462.10 },
        { ticker: 'SCHD', category_id: 'etf_us', category_label: 'ETFs EUA (NYSE/NASDAQ)', currency: 'USD', weight: 6.5, rrc: 5.8, dy_net: 2.5, price: 84.60 },
        { ticker: 'VOO', category_id: 'etf_us', category_label: 'ETFs EUA (NYSE/NASDAQ)', currency: 'USD', weight: 5.5, rrc: 5.7, dy_net: 0.9, price: 548.20 }
      ]
    },
    categories: [
      {
        id: 'fii',
        label: 'FIIs Brasil',
        short: 'FIIs',
        currency: 'BRL',
        description: 'Fundos Imobiliários listados na B3 com foco em renda real isenta de IR, contratos atípicos/logísticos AAA e recebíveis high grade.',
        criteria: ['Spread DY >= NTN-B 10Y + 1,5%', 'P/VP <= 1,05', 'Vacância Física <= 8%', 'Liquidez >= R$ 1,5M/dia'],
        approved_count: 7,
        screened_count: 26,
        top7: [
          { rank: 1, ticker: 'TRXF11', name: 'TRX Real Estate', status: 'APROVADO', score: 91.4, price: 96.40, fair_value: 118.20, mos_pct: 22.6, metrics: [{ label: 'P/VP', value: '0,92' }, { label: 'DY 12m', value: '12,8%' }, { label: 'Vacância', value: '0,0%' }], thesis: 'Portfólio de varejo alimentar essencial com contratos atípicos de longo prazo e reciclagem recorrente gerando ganho de capital.', flags: ['Alavancagem via securitização monitorada (LTV < 35%)'] },
          { rank: 2, ticker: 'KNCR11', name: 'Kinea Rendimentos', status: 'APROVADO', score: 89.2, price: 101.80, fair_value: 112.50, mos_pct: 10.5, metrics: [{ label: 'P/VP', value: '1,00' }, { label: 'DY 12m', value: '13,4%' }, { label: 'Indexador', value: 'CDI+' }], thesis: 'Maior fundo de papel CDI high grade do mercado, atuando como âncora defensiva em ciclo de Selic restritiva.', flags: ['Sensível a ciclo acelerado de cortes na Selic'] },
          { rank: 3, ticker: 'BTLG11', name: 'BTG Pactual Logística', status: 'APROVADO', score: 88.6, price: 95.10, fair_value: 114.00, mos_pct: 19.9, metrics: [{ label: 'P/VP', value: '0,91' }, { label: 'DY 12m', value: '9,8%' }, { label: 'Vacância', value: '1,8%' }], thesis: 'Galpões logísticos last-mile no raio 30km de São Paulo com alta liquidez e gestão ativa disciplinada.', flags: ['Nenhuma bandeira vermelha forense'] },
          { rank: 4, ticker: 'HGLG11', name: 'Pátria Logística', status: 'APROVADO', score: 86.9, price: 152.30, fair_value: 178.40, mos_pct: 17.1, metrics: [{ label: 'P/VP', value: '0,95' }, { label: 'DY 12m', value: '9,2%' }, { label: 'Vacância', value: '4,2%' }], thesis: 'Benchmark institucional de logística com inquilinos de primeira linha e histórico sólido de revisões positivas.', flags: ['Vacância pontual em ativo MG em fase de locação'] },
          { rank: 5, ticker: 'KNIP11', name: 'Kinea Índices de Preços', status: 'APROVADO', score: 85.4, price: 89.50, fair_value: 101.20, mos_pct: 13.1, metrics: [{ label: 'P/VP', value: '0,94' }, { label: 'DY 12m', value: '11,1%' }, { label: 'Indexador', value: 'IPCA+' }], thesis: 'Carteira de CRIs IPCA+ com garantias reais robustas e proteção direta contra inflação implícita (BEIR > 7%).', flags: ['Exclusivo para investidor qualificado'] },
          { rank: 6, ticker: 'XPML11', name: 'XP Malls', status: 'APROVADO', score: 84.1, price: 102.60, fair_value: 119.80, mos_pct: 16.8, metrics: [{ label: 'P/VP', value: '0,89' }, { label: 'DY 12m', value: '10,4%' }, { label: 'Vacância', value: '3,9%' }], thesis: 'Exposição a shoppings dominantes de alta renda com crescimento consistente de NOI e vendas/m².', flags: ['Monitorar obrigações por aquisições parceladas'] },
          { rank: 7, ticker: 'LVBI11', name: 'VBI Logístico', status: 'WATCHLIST', score: 80.5, price: 98.40, fair_value: 111.00, mos_pct: 12.8, metrics: [{ label: 'P/VP', value: '0,86' }, { label: 'DY 12m', value: '9,6%' }, { label: 'Vacância', value: '5,4%' }], thesis: 'Desconto atrativo sobre valor patrimonial com ativos de boa especificação técnica em regiões metropolitanas.', flags: ['Watchlist: acompanhar renovações contratuais 2027'] }
        ]
      },
      {
        id: 'br_div',
        label: 'Ações BR Dividendos',
        short: 'BR Div',
        currency: 'BRL',
        description: 'Empresas brasileiras maduras com forte geração de FCF, payout disciplinado e valuation com margem de segurança.',
        criteria: ['DY >= 6,5%', 'ROE >= 15%', 'Dív.Líq/EBITDA <= 2,5x', 'FCF Yield > 8%'],
        approved_count: 6,
        screened_count: 34,
        top7: [
          { rank: 1, ticker: 'BBSE3', name: 'BB Seguridade', status: 'APROVADO', score: 92.1, price: 34.80, fair_value: 44.50, mos_pct: 27.9, metrics: [{ label: 'DY', value: '10,6%' }, { label: 'P/L', value: '8,4x' }, { label: 'ROE', value: '72,4%' }], thesis: 'Modelo asset-light com distribuição cativa via rede Banco do Brasil e benefício direto de Selic elevada no resultado financeiro.', flags: ['Concentração de contrato de distribuição (2033)'] },
          { rank: 2, ticker: 'ITUB4', name: 'Itaú Unibanco', status: 'APROVADO', score: 90.3, price: 33.90, fair_value: 42.10, mos_pct: 24.2, metrics: [{ label: 'DY', value: '7,8%' }, { label: 'P/L', value: '8,1x' }, { label: 'ROE', value: '22,1%' }], thesis: 'Qualidade de crédito superior no setor bancário latino-americano, Basileia folgada e dividendos extraordinários recorrentes.', flags: ['Ciclo de inadimplência PF sob vigilância macro'] },
          { rank: 3, ticker: 'EGIE3', name: 'Engie Brasil Energia', status: 'APROVADO', score: 88.0, price: 41.20, fair_value: 49.80, mos_pct: 20.9, metrics: [{ label: 'DY', value: '8,1%' }, { label: 'EV/EBITDA', value: '7,2x' }, { label: 'ROE', value: '28,5%' }], thesis: 'Alocação de capital exemplar em geração renovável e transmissão, com contratos de longo prazo reajustados pela inflação.', flags: ['Capex de expansão em renováveis no curto prazo'] },
          { rank: 4, ticker: 'TAEE11', name: 'Taesa', status: 'APROVADO', score: 85.8, price: 33.40, fair_value: 38.90, mos_pct: 16.5, metrics: [{ label: 'DY', value: '9,4%' }, { label: 'P/L', value: '9,2x' }, { label: 'Dív/EBITDA', value: '3,4x' }], thesis: 'Receita Anual Permitida (RAP) previsível e indexada à inflação com margens EBITDA acima de 80%.', flags: ['Alavancagem regulatória acima de 3,0x exige disciplina de payout'] },
          { rank: 5, ticker: 'BBAS3', name: 'Banco do Brasil', status: 'APROVADO', score: 85.2, price: 25.10, fair_value: 33.40, mos_pct: 33.1, metrics: [{ label: 'DY', value: '10,8%' }, { label: 'P/L', value: '4,1x' }, { label: 'P/VP', value: '0,78' }], thesis: 'Múltiplo profundamente descontado com liderança no crédito agrícola e retorno sobre patrimônio superior a 20%.', flags: ['Risco de governança estatal e PDD agro'] },
          { rank: 6, ticker: 'CMIG4', name: 'Cemig', status: 'APROVADO', score: 83.1, price: 11.20, fair_value: 13.60, mos_pct: 21.4, metrics: [{ label: 'DY', value: '11,2%' }, { label: 'P/L', value: '6,3x' }, { label: 'ROE', value: '19,8%' }], thesis: 'Forte desalavancagem recente e melhora operacional em distribuição e comercialização de energia.', flags: ['Risco político/federalização em monitoramento'] },
          { rank: 7, ticker: 'VALE3', name: 'Vale S.A.', status: 'WATCHLIST', score: 79.4, price: 58.90, fair_value: 71.20, mos_pct: 20.9, metrics: [{ label: 'DY', value: '8,9%' }, { label: 'EV/EBITDA', value: '4,4x' }, { label: 'FCF Yield', value: '11,2%' }], thesis: 'Produtora de minério de ferro de baixo custo com caixa em dólar e recompra consistente de ações.', flags: ['Watchlist: sensibilidade à demanda imobiliária chinesa'] }
        ]
      },
      {
        id: 'br_growth',
        label: 'Ações BR Valorização',
        short: 'BR Val',
        currency: 'BRL',
        description: 'Compounders brasileiras com fossos competitivos (moats), alta taxa de reinvestimento (ROIC > WACC) e expansão de lucros.',
        criteria: ['ROIC >= 18%', 'CAGR Lucro 5a >= 12%', 'Margem Bruta estável', 'Beneish M < -1,78'],
        approved_count: 5,
        screened_count: 28,
        top7: [
          { rank: 1, ticker: 'WEGE3', name: 'WEG S.A.', status: 'APROVADO', score: 93.0, price: 51.40, fair_value: 61.80, mos_pct: 20.2, metrics: [{ label: 'ROIC', value: '36,4%' }, { label: 'CAGR 5a', value: '24,1%' }, { label: 'Dív/EBITDA', value: '-0,4x' }], thesis: 'Líder global em equipamentos eletroeletrônicos, caixa líquido, receita majoritariamente dolarizada e ROIC excepcional.', flags: ['Múltiplo P/L elevado exige manutenção de crescimento'] },
          { rank: 2, ticker: 'PRIO3', name: 'PRIO S.A.', status: 'APROVADO', score: 88.9, price: 42.70, fair_value: 57.40, mos_pct: 34.4, metrics: [{ label: 'EV/EBITDA', value: '4,8x' }, { label: 'Lifting Cost', value: '$7,6' }, { label: 'ROIC', value: '26,2%' }], thesis: 'Operadora independente de petróleo com menor lifting cost da América Latina e forte opcionalidade em Wahoo/Peregrino.', flags: ['Dependência de licenciamento ambiental IBAMA'] },
          { rank: 3, ticker: 'TOTS3', name: 'TOTVS', status: 'APROVADO', score: 86.4, price: 30.80, fair_value: 38.20, mos_pct: 24.0, metrics: [{ label: 'ARR Growth', value: '18,2%' }, { label: 'ROIC', value: '21,5%' }, { label: 'Churn', value: '1,2%' }], thesis: 'Liderança absoluta em ERP para PMEs brasileiras com receita recorrente resiliente e expansão em Techfin/RD Station.', flags: ['Nenhuma bandeira vermelha forense'] },
          { rank: 4, ticker: 'RADL3', name: 'Raia Drogasil', status: 'APROVADO', score: 84.7, price: 24.90, fair_value: 30.10, mos_pct: 20.9, metrics: [{ label: 'ROIC', value: '19,4%' }, { label: 'SSS', value: '+8,9%' }, { label: 'Dív/EBITDA', value: '1,1x' }], thesis: 'Escala incomparável no varejo farmacêutico com demografia favorável e digitalização rentável.', flags: ['Pressão competitiva pontual em HPC'] },
          { rank: 5, ticker: 'RENT3', name: 'Localiza&Co', status: 'APROVADO', score: 83.5, price: 41.60, fair_value: 54.00, mos_pct: 29.8, metrics: [{ label: 'P/L Fwd', value: '12,1x' }, { label: 'ROIC Spread', value: '+5,8pp' }, { label: 'Frota', value: '630k' }], thesis: 'Líder incontestável em locação de veículos com vantagens de escala na compra e seminovos normalizando margens.', flags: ['Sensibilidade a juros altos e depreciação de seminovos'] },
          { rank: 6, ticker: 'EMBR3', name: 'Embraer', status: 'WATCHLIST', score: 81.2, price: 54.30, fair_value: 59.50, mos_pct: 9.6, metrics: [{ label: 'Backlog', value: '$22,7B' }, { label: 'EV/EBITDA', value: '10,4x' }, { label: 'Dív/EBITDA', value: '1,2x' }], thesis: 'Carteira de pedidos recorde na aviação executiva e comercial com geração de caixa em dólar.', flags: ['Watchlist: margem de segurança comprimida após rali'] },
          { rank: 7, ticker: 'B3SA3', name: 'B3 S.A.', status: 'WATCHLIST', score: 79.8, price: 10.45, fair_value: 13.20, mos_pct: 26.3, metrics: [{ label: 'P/L', value: '12,8x' }, { label: 'Margem EBITDA', value: '70,2%' }, { label: 'FCF Yield', value: '8,1%' }], thesis: 'Monopólio de infraestrutura financeira no Brasil com forte recompra de ações em valuation deprimido.', flags: ['Watchlist: ADTV comprimido enquanto Selic segue alta'] }
        ]
      },
      {
        id: 'etf_br',
        label: 'ETFs Brasil (B3)',
        short: 'ETFs BR',
        currency: 'BRL',
        description: 'Fundos de índice listados na B3 com baixa taxa de administração, alta liquidez e eficiência tributária no reinvestimento.',
        criteria: ['Taxa Adm <= 0,50%', 'Liquidez diária adequada', 'Tracking Error baixo', 'Eficiência estrutural'],
        approved_count: 7,
        screened_count: 18,
        top7: [
          { rank: 1, ticker: 'DIVO11', name: 'It Now IDIV', status: 'APROVADO', score: 90.8, price: 91.50, fair_value: 108.00, mos_pct: 18.0, metrics: [{ label: 'Taxa Adm', value: '0,50%' }, { label: 'Índice', value: 'IDIV' }, { label: 'Ativos', value: '52' }], thesis: 'Replica o índice de dividendos da B3 com reinvestimento automático isento de giro tático manual.', flags: ['Nenhuma bandeira vermelha'] },
          { rank: 2, ticker: 'IVVB11', name: 'iShares S&P 500 B3', status: 'APROVADO', score: 90.1, price: 368.00, fair_value: 392.00, mos_pct: 6.5, metrics: [{ label: 'Taxa Adm', value: '0,23%' }, { label: 'Moeda', value: 'USD/BRL' }, { label: 'Ativos', value: '500' }], thesis: 'Acesso líquido na B3 às 500 maiores empresas americanas com proteção cambial natural.', flags: ['Exposto ao múltiplo agregado do S&P 500'] },
          { rank: 3, ticker: 'B5P211', name: 'It Now IMA-B5 P2', status: 'APROVADO', score: 88.7, price: 92.40, fair_value: 98.50, mos_pct: 6.6, metrics: [{ label: 'Taxa Adm', value: '0,20%' }, { label: 'Duration', value: '2,1a' }, { label: 'IR', value: '15% fixo' }], thesis: 'NTN-Bs curtas (até 5 anos) com alíquota fixa de 15% de IR independente do prazo e baixíssima volatilidade.', flags: ['Reserva tática de juro real'] },
          { rank: 4, ticker: 'IMAB11', name: 'It Now IMA-B', status: 'APROVADO', score: 86.5, price: 101.20, fair_value: 112.00, mos_pct: 10.7, metrics: [{ label: 'Taxa Adm', value: '0,25%' }, { label: 'Duration', value: '6,8a' }, { label: 'IR', value: '15% fixo' }], thesis: 'Captura convexidade de fechamento da curva real (NTN-B 10Y em 7,73%) com eficiência tributária.', flags: ['Volatilidade de marcação a mercado em stress fiscal'] },
          { rank: 5, ticker: 'WRLD11', name: 'Investo FTSE Global', status: 'APROVADO', score: 85.9, price: 118.40, fair_value: 127.00, mos_pct: 7.3, metrics: [{ label: 'Taxa Adm', value: '0,38%' }, { label: 'Ativos', value: '9.500+' }, { label: 'Base', value: 'VT' }], thesis: 'Diversificação acionária global completa (EUA + Desenvolvidos + Emergentes) em um único ticker na B3.', flags: ['Spread bid-ask ligeiramente superior ao IVVB11'] },
          { rank: 6, ticker: 'LFTS11', name: 'Investo LFT', status: 'APROVADO', score: 84.2, price: 128.60, fair_value: 128.60, mos_pct: 0.0, metrics: [{ label: 'Taxa Adm', value: '0,19%' }, { label: 'Indexador', value: 'Selic' }, { label: 'Risco', value: 'Soberano' }], thesis: 'Liquidez diária em Tesouro Selic para caixa tático e rebalanceamento oportunístico.', flags: ['Checar enquadramento de IR vigente em ETFs de RF'] },
          { rank: 7, ticker: 'SMAL11', name: 'iShares Small Cap', status: 'WATCHLIST', score: 78.6, price: 98.10, fair_value: 124.00, mos_pct: 26.4, metrics: [{ label: 'Taxa Adm', value: '0,50%' }, { label: 'Índice', value: 'SMLL' }, { label: 'Beta', value: '1,28' }], thesis: 'Opcionalidade assimétrica de reversão à média quando o ciclo de juros domésticos flexibilizar.', flags: ['Watchlist: alta sensibilidade à curva DI longa'] }
        ]
      },
      {
        id: 'us_div',
        label: 'Ações EUA Dividendos',
        short: 'EUA Div',
        currency: 'USD',
        description: 'Dividend Aristocrats & Kings norte-americanas com balanço AAA/A+, crescimento real de proventos e proteção contra inflação.',
        criteria: ['Cresc. Div >= 10 anos', 'Payout FCF <= 75%', 'Interest Cov >= 6x', 'Altman Z >= 2,99'],
        approved_count: 6,
        screened_count: 30,
        top7: [
          { rank: 1, ticker: 'JNJ', name: 'Johnson & Johnson', status: 'APROVADO', score: 91.5, price: 154.20, fair_value: 184.00, mos_pct: 19.3, metrics: [{ label: 'DY Bruto', value: '3,2%' }, { label: 'Rating', value: 'AAA' }, { label: 'Seq. Div', value: '62a' }], thesis: 'Única empresa de saúde com rating AAA, fluxo de caixa ultra-previsível em MedTech e Oncologia.', flags: ['Litígio talco provisionado e em encaminhamento'] },
          { rank: 2, ticker: 'PG', name: 'Procter & Gamble', status: 'APROVADO', score: 89.4, price: 168.50, fair_value: 189.00, mos_pct: 12.2, metrics: [{ label: 'DY Bruto', value: '2,4%' }, { label: 'ROIC', value: '22,8%' }, { label: 'Seq. Div', value: '68a' }], thesis: 'Poder de precificação global em bens de consumo essenciais com margens operacionais resilientes.', flags: ['Valuation próximo ao histórico — entrar gradualmente'] },
          { rank: 3, ticker: 'ABBV', name: 'AbbVie Inc.', status: 'APROVADO', score: 88.2, price: 176.90, fair_value: 208.50, mos_pct: 17.9, metrics: [{ label: 'DY Bruto', value: '3,7%' }, { label: 'P/L Fwd', value: '14,8x' }, { label: 'FCF Yield', value: '6,8%' }], thesis: 'Transição bem-sucedida pós-Humira liderada por Skyrizi e Rinvoq com forte expansão de fluxo de caixa.', flags: ['Alavancagem moderada pós-aquisições em desalavancagem'] },
          { rank: 4, ticker: 'CVX', name: 'Chevron Corp.', status: 'APROVADO', score: 86.7, price: 152.40, fair_value: 179.00, mos_pct: 17.5, metrics: [{ label: 'DY Bruto', value: '4,3%' }, { label: 'Dív/EBITDA', value: '0,6x' }, { label: 'Seq. Div', value: '37a' }], thesis: 'Balanço fortaleza no setor de energia, atuando como hedge natural contra choques de commodities e inflação.', flags: ['Arbitragem aquisição Hess monitorada'] },
          { rank: 5, ticker: 'PEP', name: 'PepsiCo Inc.', status: 'APROVADO', score: 85.9, price: 161.80, fair_value: 188.00, mos_pct: 16.2, metrics: [{ label: 'DY Bruto', value: '3,4%' }, { label: 'ROIC', value: '20,1%' }, { label: 'Seq. Div', value: '52a' }], thesis: 'Duopólio global em snacks e bebidas negociando com desconto frente à média histórica de P/L.', flags: ['Elasticidade de volume em snacks nos EUA'] },
          { rank: 6, ticker: 'MCD', name: "McDonald's Corp.", status: 'APROVADO', score: 84.3, price: 292.00, fair_value: 326.00, mos_pct: 11.6, metrics: [{ label: 'DY Bruto', value: '2,4%' }, { label: 'Margem Op', value: '46,2%' }, { label: 'Seq. Div', value: '48a' }], thesis: 'Modelo de franquia e imobiliário global com conversão de caixa de alta previsibilidade.', flags: ['Retenção de 30% IR sobre dividendos EUA'] },
          { rank: 7, ticker: 'O', name: 'Realty Income (REIT)', status: 'WATCHLIST', score: 80.1, price: 56.40, fair_value: 66.00, mos_pct: 17.0, metrics: [{ label: 'DY Bruto', value: '5,6%' }, { label: 'P/AFFO', value: '13,4x' }, { label: 'Ocupação', value: '98,7%' }], thesis: 'Net-lease diversificado com dividendos mensais há mais de 30 anos e ocupação institucional.', flags: ['Watchlist: sensível ao patamar da US 10Y em 4,85%'] }
        ]
      },
      {
        id: 'us_growth',
        label: 'Ações EUA Valorização',
        short: 'EUA Val',
        currency: 'USD',
        description: 'Monopólios naturais globais com efeitos de rede, balanço de caixa líquido e alta conversão de lucro em FCF.',
        criteria: ['ROIC >= 20%', 'FCF Margin >= 20%', 'Wide Moat verificável', 'EV/FCF razoável'],
        approved_count: 6,
        screened_count: 32,
        top7: [
          { rank: 1, ticker: 'GOOGL', name: 'Alphabet Inc.', status: 'APROVADO', score: 93.4, price: 174.80, fair_value: 218.00, mos_pct: 24.7, metrics: [{ label: 'P/L Fwd', value: '19,4x' }, { label: 'ROIC', value: '29,8%' }, { label: 'Caixa Líq', value: '$80B+' }], thesis: 'Valuation mais atrativo entre Big Techs com aceleração de margem em Google Cloud e liderança em busca/YouTube.', flags: ['Risco regulatório antitruste DOJ em acompanhamento'] },
          { rank: 2, ticker: 'MSFT', name: 'Microsoft Corp.', status: 'APROVADO', score: 92.2, price: 421.30, fair_value: 486.00, mos_pct: 15.4, metrics: [{ label: 'ROIC', value: '31,2%' }, { label: 'Margem Op', value: '44,6%' }, { label: 'Rating', value: 'AAA' }], thesis: 'Sistema operacional corporativo global (Azure + Office 365 + AI Enterprise) com altíssimo custo de troca.', flags: ['Intensidade de Capex em data centers de IA'] },
          { rank: 3, ticker: 'BRK.B', name: 'Berkshire Hathaway', status: 'APROVADO', score: 91.0, price: 462.10, fair_value: 515.00, mos_pct: 11.4, metrics: [{ label: 'P/B', value: '1,48x' }, { label: 'Caixa T-Bill', value: '$300B+' }, { label: 'Beta', value: '0,86' }], thesis: 'Fortaleza de capital com float de seguros, infraestrutura real e liquidez massiva em T-Bills rendendo > 4,3%.', flags: ['Não distribui dividendos (reinvestimento composto)'] },
          { rank: 4, ticker: 'V', name: 'Visa Inc.', status: 'APROVADO', score: 89.6, price: 308.40, fair_value: 356.00, mos_pct: 15.4, metrics: [{ label: 'Margem Op', value: '67,1%' }, { label: 'ROIC', value: '38,4%' }, { label: 'FCF Conv', value: '104%' }], thesis: 'Pedágio global sobre o consumo nominal sem assumir risco de crédito direto.', flags: ['Regulação de tarifas de intercâmbio'] },
          { rank: 5, ticker: 'META', name: 'Meta Platforms', status: 'APROVADO', score: 87.9, price: 568.00, fair_value: 662.00, mos_pct: 16.5, metrics: [{ label: 'P/L Fwd', value: '22,1x' }, { label: 'ROIC', value: '34,0%' }, { label: 'Margem Op', value: '41,2%' }], thesis: 'Efeito de rede global com mais de 3,2 bilhões de usuários ativos diários e monetização crescente via IA.', flags: ['Prejuízo operacional recorrente em Reality Labs'] },
          { rank: 6, ticker: 'UNH', name: 'UnitedHealth Group', status: 'APROVADO', score: 86.1, price: 584.20, fair_value: 668.00, mos_pct: 14.3, metrics: [{ label: 'P/L Fwd', value: '19,2x' }, { label: 'ROE', value: '25,4%' }, { label: 'CAGR 10a', value: '14,8%' }], thesis: 'Plataforma integrada de saúde e dados (Optum) com escala defensiva e crescimento secular.', flags: ['Monitorar Medical Care Ratio (MCR) no Medicare'] },
          { rank: 7, ticker: 'AMZN', name: 'Amazon.com Inc.', status: 'WATCHLIST', score: 83.8, price: 204.50, fair_value: 232.00, mos_pct: 13.4, metrics: [{ label: 'AWS Growth', value: '+19%' }, { label: 'FCF 12m', value: '$51B' }, { label: 'EV/EBITDA', value: '16,8x' }], thesis: 'Expansão estrutural de margens em AWS, Publicidade e logística regionalizada no varejo.', flags: ['Watchlist: Capex elevado em infraestrutura cloud/IA'] }
        ]
      },
      {
        id: 'etf_us',
        label: 'ETFs EUA (NYSE/NASDAQ)',
        short: 'ETFs EUA',
        currency: 'USD',
        description: 'ETFs core norte-americanos com custos mínimos (Expense Ratio ≤ 0,15%), liquidez institucional e fatores comprovados.',
        criteria: ['Expense Ratio <= 0,15%', 'AUM >= $10B', 'Diversificação setorial', 'Liquidez institucional'],
        approved_count: 7,
        screened_count: 20,
        top7: [
          { rank: 1, ticker: 'SCHD', name: 'Schwab US Dividend Equity', status: 'APROVADO', score: 92.8, price: 84.60, fair_value: 96.20, mos_pct: 13.7, metrics: [{ label: 'Exp Ratio', value: '0,06%' }, { label: 'DY Bruto', value: '3,5%' }, { label: 'Ativos', value: '100' }], thesis: 'Filtro quantitativo nativo de qualidade (ROE, FCF/Dívida e crescimento de dividendos por 10 anos).', flags: ['Retenção de 30% IR EUA sobre proventos'] },
          { rank: 2, ticker: 'VOO', name: 'Vanguard S&P 500 ETF', status: 'APROVADO', score: 91.2, price: 548.20, fair_value: 582.00, mos_pct: 6.2, metrics: [{ label: 'Exp Ratio', value: '0,03%' }, { label: 'DY Bruto', value: '1,3%' }, { label: 'Ativos', value: '500' }], thesis: 'Núcleo passivo de custo ultrabaixo para capturar o crescimento composto da economia americana.', flags: ['Concentração relevante nas top 10 empresas'] },
          { rank: 3, ticker: 'SGOV', name: 'iShares 0-3 Month Treasury', status: 'APROVADO', score: 90.4, price: 100.55, fair_value: 100.55, mos_pct: 0.0, metrics: [{ label: 'Exp Ratio', value: '0,09%' }, { label: 'Yield', value: '4,35%' }, { label: 'Duration', value: '0,1a' }], thesis: 'Caixa remunerado em dólar soberano (T-Bills) para reserva de oportunidade sem risco de duration.', flags: ['Nenhuma bandeira vermelha'] },
          { rank: 4, ticker: 'QUAL', name: 'iShares MSCI USA Quality', status: 'APROVADO', score: 88.5, price: 179.40, fair_value: 196.00, mos_pct: 9.3, metrics: [{ label: 'Exp Ratio', value: '0,15%' }, { label: 'Fator', value: 'Quality' }, { label: 'Ativos', value: '125' }], thesis: 'Concentra empresas americanas de alto ROE, baixa alavancagem e baixa variabilidade de lucros.', flags: ['Exposição relevante ao setor de tecnologia'] },
          { rank: 5, ticker: 'VIG', name: 'Vanguard Dividend Appreciation', status: 'APROVADO', score: 87.9, price: 196.80, fair_value: 214.00, mos_pct: 8.7, metrics: [{ label: 'Exp Ratio', value: '0,06%' }, { label: 'DY Bruto', value: '1,7%' }, { label: 'Ativos', value: '338' }], thesis: 'Foca em empresas com histórico mínimo de 10 anos de aumento consecutivo de dividendos.', flags: ['Menor yield inicial em troca de maior crescimento'] },
          { rank: 6, ticker: 'VXUS', name: 'Vanguard Total Intl Stock', status: 'APROVADO', score: 85.1, price: 62.90, fair_value: 72.50, mos_pct: 15.3, metrics: [{ label: 'Exp Ratio', value: '0,07%' }, { label: 'DY Bruto', value: '3,1%' }, { label: 'P/L', value: '13,6x' }], thesis: 'Exposição ex-EUA (Europa, Japão e Emergentes) com valuation descontado frente ao mercado americano.', flags: ['Menor crescimento estrutural de lucros vs EUA'] },
          { rank: 7, ticker: 'TLT', name: 'iShares 20+ Year Treasury', status: 'WATCHLIST', score: 79.2, price: 88.40, fair_value: 99.00, mos_pct: 12.0, metrics: [{ label: 'Exp Ratio', value: '0,15%' }, { label: 'Yield', value: '4,95%' }, { label: 'Duration', value: '16,4a' }], thesis: 'Hedge convexo contra recessão severa nos EUA aproveitando yields longos próximos a 5%.', flags: ['Watchlist: risco fiscal EUA gera alta volatilidade'] }
        ]
      }
    ],
    vetoed: [
      { ticker: 'MGLU3', category: 'Ação BR', price: 'R$ 9,99', reasons: ['Altman Z-Score em zona de distress (< 1,81)', 'ROIC estruturalmente abaixo do custo de dívida (Selic 13,75%)', 'FCF operacional volátil com alto consumo de capital de giro'] },
      { ticker: 'BHIA3', category: 'Ação BR', price: 'R$ 4,12', reasons: ['Reestruturação de dívida e diluição severa de acionistas', 'Prejuízo líquido recorrente sem margem de segurança verificável'] },
      { ticker: 'DEVA11', category: 'FII Brasil', price: 'R$ 34,80', reasons: ['Inadimplência recorrente na carteira de CRIs high yield', 'Desconto elevado sobre VP caracteriza value trap de crédito'] },
      { ticker: 'HCTR11', category: 'FII Brasil', price: 'R$ 26,40', reasons: ['Concentração em ativos estressados com eventos de default', 'Governança e previsibilidade de rendimentos fora do padrão institucional'] },
      { ticker: 'WBA', category: 'Ação EUA', price: '$9,85', reasons: ['Corte estrutural de dividendos e erosão de margem no varejo farmacêutico', 'Alavancagem elevada (Dív.Líq/EBITDA > 4,5x) e FCF comprimido'] },
      { ticker: 'INTC', category: 'Ação EUA', price: '$23,60', reasons: ['Capex massivo de foundry com FCF negativo', 'Perda contínua de market share em data centers e suspensão de dividendos'] }
    ],
    sources: [
      { name: 'BCB SGS (API Oficial)', scope: 'Selic Meta, IPCA 12m, PTAX Venda/Compra' },
      { name: 'ANBIMA / Tesouro Transparente', scope: 'Curva ETTJ Svensson Nominal & Real (DU/252), BEIR' },
      { name: 'FRED (Federal Reserve St. Louis)', scope: 'US Treasury 1M–30Y, EFFR, Core CPI, Sticky CPI' },
      { name: 'StatusInvest / Fundamentus / Yahoo Finance', scope: 'Múltiplos fundamentalistas B3, FIIs, Ações & ETFs EUA' },
      { name: 'Motor Determinístico Python (ADR-001)', scope: 'Beneish M-Score, Altman Z, DCF/Gordon, Ledoit-Wolf & Euler RRC' }
    ],
    disclaimer: 'Este dossiê quantitativo foi gerado pelo Conselho Buffet Screener (ADR-001) exclusivamente para fins educacionais, de pesquisa fundamentalista e suporte à deliberação humana (Human-in-the-Loop — HITL). Não constitui recomendação de investimento, oferta pública ou consultoria financeira regulada pela CVM/SEC. Rentabilidade passada não garante resultados futuros.'
  };
})();
