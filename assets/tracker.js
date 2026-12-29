// The Macro Tracker (tracker.html): interactive Plotly charts in the style of the book's figures (plotly_white, the
// book's palette), drawn from the data that scripts/build_tracker.py puts in #tracker-data. Each chart replaces its
// static SVG once Plotly has loaded; without JavaScript, or if Plotly cannot load, the SVG stays.
// Features: values on hover, zoom, time-range buttons and slider, legend toggles, PNG (toolbar) and CSV downloads,
// and an economy selector for the charts that compare economies.
(() => {
  const node = document.querySelector('#tracker-data');
  if (!node) return;
  const D = JSON.parse(node.textContent);
  const SERIES = Object.fromEntries(D.series.map(s => [s.id, s]));
  const root = document.documentElement;
  // The book's palette (BLUE #16528c, TEAL #008070, GREEN #7fb23a, GRAY #8a96a3) and lighter versions for dark mode.
  const PALETTE = {
    light: { us: '#16528c', ea: '#008070', jp: '#7fb23a', bo: '#008070', bo2: '#b7791f', cl: ['#16528c', '#4a86c5', '#c0392b', '#b7791f'], cu: '#b4532a', cn: ['#16528c', '#c0392b', '#b7791f'], pl: '#a8275f', intl: { us: '#16528c', ea: '#008070', jp: '#7fb23a', cn: '#b3202c', cl: '#7a5cc4', bo: '#8a5a00' }, parts: ['#16528c', '#3f9bd1', '#d08a10', '#7a5cc4'], grid: '#e5e9f0', text: '#334155', muted: '#64748b', paper: '#ffffff', zero: '#94a3b8' },
    dark: { us: '#5aa0d8', ea: '#2bb3a0', jp: '#a3d65c', bo: '#2bb3a0', bo2: '#f5b942', cl: ['#5aa0d8', '#8dcaff', '#ff8a7a', '#f5b942'], cu: '#e0875a', cn: ['#5aa0d8', '#ff8a7a', '#f5b942'], pl: '#f58bb8', intl: { us: '#5aa0d8', ea: '#2bb3a0', jp: '#a3d65c', cn: '#ff6b6b', cl: '#b79cf0', bo: '#f5b942' }, parts: ['#5aa0d8', '#9fdcf7', '#f5b942', '#b79cf0'], grid: 'rgba(157,179,219,.16)', text: '#e2e8f0', muted: '#a5b3cb', paper: 'rgba(0,0,0,0)', zero: '#64748b' }
  };
  const isLight = () => root.classList.contains('light');
  const MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
  const QMID = { 1: '02', 2: '05', 3: '08', 4: '11' };   // a quarter (2026-Q3) is drawn at its middle month
  const xOf = d => d.length === 4 ? `${d}-07-01` : d[5] === 'Q' ? `${d.slice(0, 4)}-${QMID[d[6]]}-15` : `${d}-15`;   // a month at its middle, a year at mid-year
  const label = d => d[5] === 'Q' ? `${d.slice(5)} ${d.slice(0, 4)}` : d.length > 4 ? `${MONTHS[+d.slice(5, 7) - 1]} ${d.slice(0, 4)}` : d;
  const shown = new Set(['us', 'ea', 'jp', 'bo', 'cl', 'cn']);
  const plots = [];

  function colorOf(s, i, c) {
    const P = PALETTE[isLight() ? 'light' : 'dark'];
    if (c.palette === 'parts') return P.parts[i % P.parts.length];   // the parts of one total, by their order
    if (c.group === 'fx' || c.group === 'bop') return P.intl[s.economy];   // the international charts: one color per economy
    if (s.economy === 'bo') return i === 0 ? P.bo : P.bo2;
    if (s.economy === 'cl') return c.series.length === 1 ? P.cu : P.cl[i % P.cl.length];   // Chile: one-series charts (peso, copper) in copper
    if (s.economy === 'cn') return c.series.length === 1 ? P.pl : P.cn[i % P.cn.length];   // China: one-series charts (current account, yuan) in plum
    return P[s.economy];
  }

  function traces(c) {
    return c.series.map((sid, i) => {
      const s = SERIES[sid], rows = D.data[sid], color = colorOf(s, i, c);
      const sparse = s.frequency === 'annual' || s.method === 'manual';
      const base = {
        name: s.short, x: rows.map(r => xOf(r[0])), y: rows.map(r => r[1]), customdata: rows.map(r => label(r[0])),
        hovertemplate: `<b>${s.name}</b><br>%{customdata}: %{y:.2f}<extra></extra>`,
        visible: shown.has(s.economy) ? true : 'legendonly', meta: s.economy, showlegend: !s.extends   // the page's own list names every series
      };
      if (c.kind === 'bars') return { ...base, type: 'bar', marker: { color, opacity: .85 } };
      return { ...base, type: 'scatter', mode: sparse || s.frequency === 'twice a year' ? 'lines+markers' : 'lines',
        line: { color, width: sparse ? 1.6 : 2.4, dash: sparse ? 'dot' : 'solid' }, marker: { color, size: sparse ? 7 : 4 } };
    });
  }

  // The name of each line at its end (charts with labels), so that a reader never needs color alone. The labels of lines
  // that end close together are moved apart; a line that is switched off loses its label.
  const CODES = { us: 'U.S.', ea: 'Euro', jp: 'Japan', cn: 'China', cl: 'Chile', bo: 'Bolivia' };
  function endLabels(c, hidden = []) {
    if (!c.labels) return [];
    const P = PALETTE[isLight() ? 'light' : 'dark'];
    const from = Date.parse(`${c.from}-01-01`);
    const values = c.series.flatMap(sid => D.data[sid].filter(r => Date.parse(xOf(r[0])) >= from).map(r => r[1]));
    const gap = (Math.max(...values) - Math.min(...values)) * .075;
    const ends = c.series.map(sid => ({ sid, y: D.data[sid].at(-1)[1] })).filter(e => !hidden.includes(e.sid)).concat(c.table === 'big_mac' ? [{ y: 0, name: 'U.S.' }] : []).sort((a, b) => a.y - b.y);
    ends.forEach((e, i) => { if (i && e.y < ends[i - 1].y + gap) e.y = ends[i - 1].y + gap; });
    return ends.map(e => ({ xref: 'paper', x: 1.005, xanchor: 'left', y: e.y, yanchor: 'middle', showarrow: false, text: e.name || CODES[SERIES[e.sid].economy], font: { size: 12, color: P.text } }));
  }
  const hiddenIn = (c, div) => c.series.filter((sid, i) => div.data[i].visible !== true && div.data[i].visible !== undefined);

  const phone = () => window.innerWidth <= 560;
  function layout(c, hidden = []) {
    const P = PALETTE[isLight() ? 'light' : 'dark'];
    const last = Math.max(...c.series.flatMap(sid => D.data[sid].map(r => Date.parse(xOf(r[0])))));
    const first = Math.min(...c.series.flatMap(sid => D.data[sid].map(r => Date.parse(xOf(r[0])))));
    const start = Math.max(first, Date.parse(`${c.from}-01-01`));
    const end = new Date(last); end.setMonth(end.getMonth() + 3);
    return {
      paper_bgcolor: P.paper, plot_bgcolor: P.paper, height: phone() ? 340 : 400,   // the heights of .tk-plotly in tracker.css
      showlegend: !(phone() && (c.group === 'fx' || c.group === 'bop')),   // on a phone the list under the chart is its legend
      font: { family: 'Inter, system-ui, sans-serif', size: 12, color: P.text },
      annotations: endLabels(c, hidden), margin: { l: 52, r: c.labels ? 58 : 16, t: phone() && (c.group === 'fx' || c.group === 'bop') ? 34 : 78, b: 10 }, hovermode: 'closest',
      hoverlabel: { bgcolor: isLight() ? '#ffffff' : '#131e33', bordercolor: P.grid, font: { color: P.text } },
      legend: { orientation: 'h', x: 0, y: 1.28, xanchor: 'left', yanchor: 'top', bgcolor: 'rgba(0,0,0,0)', font: { size: 12 } },
      xaxis: {
        type: 'date', range: [new Date(start).toISOString().slice(0, 10), end.toISOString().slice(0, 10)],
        gridcolor: P.grid, linecolor: P.grid, tickfont: { color: P.muted },
        rangeselector: { x: 1, xanchor: 'right', y: 1.02, yanchor: 'bottom', bgcolor: isLight() ? '#edf2f9' : '#1e293b', activecolor: isLight() ? '#c7d7ee' : '#334155', font: { size: 11, color: P.text },
          buttons: [{ count: 1, label: '1y', step: 'year', stepmode: 'backward' }, { count: 5, label: '5y', step: 'year', stepmode: 'backward' },
                    { count: 10, label: '10y', step: 'year', stepmode: 'backward' }, { step: 'all', label: 'All' }] },
        rangeslider: { visible: true, thickness: .07, ...(c.table ? { range: [new Date(start).toISOString().slice(0, 10), end.toISOString().slice(0, 10)] } : {}), bgcolor: isLight() ? '#f1f5f9' : 'rgba(30,41,59,.6)', bordercolor: P.grid }
      },
      yaxis: { title: { text: c.unit, font: { size: 11, color: P.muted } }, gridcolor: P.grid, zerolinecolor: P.zero, tickfont: { color: P.muted }, automargin: true, fixedrange: false },
      bargap: .25, barmode: 'overlay'   // two bars in one chart: the second is a part of the first
    };
  }

  const CONFIG = c => ({ responsive: true, displaylogo: false, scrollZoom: false,
    modeBarButtonsToRemove: ['lasso2d', 'select2d', 'autoScale2d'],
    toImageButtonOptions: { format: 'png', filename: `macro-tracker-${c.id}`, width: 1200, height: 600, scale: 2 } });

  function csv(c) {
    const dates = [...new Set(c.series.flatMap(sid => D.data[sid].map(r => r[0])))].sort();
    const maps = c.series.map(sid => Object.fromEntries(D.data[sid]));
    const head = ['date', ...c.series.map(sid => `"${SERIES[sid].name} (${c.unit})"`)].join(',');
    const body = dates.map(d => [d, ...maps.map(m => m[d] ?? '')].join(','));
    const note = `# Macro Tracker, ${c.title}. Sources: ${c.series.map(sid => SERIES[sid].source).join('; ')}. https://quarcs-lab.github.io/macro102-hub/tracker.html`;
    const blob = new Blob([[note, head, ...body].join('\n') + '\n'], { type: 'text/csv' });
    const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(blob), download: `macro-tracker-${c.id}.csv` });
    document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }

  function draw() {
    D.charts.forEach(c => {
      const host = document.querySelector(`#plot-${c.id}`);
      if (!host) return;
      const div = document.createElement('div'); div.className = 'tk-plotly';
      host.replaceChildren(div); host.classList.add('is-live');
      window.Plotly.newPlot(div, traces(c), layout(c), CONFIG(c));
      if (c.labels) div.on('plotly_restyle', () => window.Plotly.relayout(div, { annotations: endLabels(c, hiddenIn(c, div)) }));   // from the legend or the economy selector
      plots.push({ c, div });
    });
    document.querySelectorAll('[data-csv]').forEach(b => {
      const c = D.charts.find(x => x.id === b.dataset.csv);
      b.hidden = false; b.addEventListener('click', () => csv(c));
    });
    const picker = document.querySelector('.tk-picker');
    if (picker) {
      picker.hidden = false;
      picker.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
        const e = b.dataset.economy, on = !shown.has(e);
        if (on) shown.add(e); else shown.delete(e);
        b.setAttribute('aria-pressed', String(on));
        plots.forEach(({ c, div }) => {
          if (new Set(c.series.map(sid => SERIES[sid].economy)).size < 2) return;   // a chart of one economy stays as it is
          const idx = c.series.map((sid, i) => SERIES[sid].economy === e ? i : -1).filter(i => i >= 0);
          if (idx.length) window.Plotly.restyle(div, { visible: on ? true : 'legendonly' }, idx);
        });
      }));
    }
    // follow the site's light and dark themes
    new MutationObserver(() => plots.forEach(({ c, div }) => {
      const t = traces(c);
      window.Plotly.react(div, t.map((tr, i) => ({ ...tr, visible: div.data[i].visible })), { ...layout(c, hiddenIn(c, div)), xaxis: { ...layout(c).xaxis, range: div.layout.xaxis.range } }, CONFIG(c));
    })).observe(root, { attributes: true, attributeFilter: ['class'] });
  }

  const s = document.createElement('script');
  s.src = 'https://cdn.plot.ly/plotly-basic-2.35.2.min.js';
  s.onload = draw;
  s.onerror = () => { const n = document.querySelector('.tk-js-note'); if (n) n.hidden = false; };
  document.head.append(s);
})();
