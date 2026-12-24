// The chart that opens the home page (hero_chart() in scripts/build_site.py). A pointer or a finger on the chart, or the year
// slider below it, shows every country's income in that year, and the takeaway line compares the U.S. with India in the same
// year; two buttons add Bolivia and Chile, and a switch
// shows the chart on a ratio scale. The page already holds the finished chart with its 2022 values, so nothing is lost if
// this script does not run.
(() => {
  const figure = document.querySelector('.hero-data');
  if (!figure) return;
  const { x: [x0, x1], y: [y0, y1], top, incomes, money, thousands, decimal } = JSON.parse(figure.querySelector('script').textContent);
  const svg = figure.querySelector('svg'), plot = figure.querySelector('.hero-plot'), cursor = svg.querySelector('.cursor');
  const slider = figure.querySelector('input'), output = figure.querySelector('output'), heading = figure.querySelector('.hero-reading strong');
  const takeaway = figure.querySelector('figcaption em');
  const scale = figure.querySelector('.hero-scale');
  const rows = [...figure.querySelectorAll('.hero-reading li')];
  const lines = Object.fromEntries([...svg.querySelectorAll('g[data-country]')].map(g => [g.dataset.country, g]));
  const phone = matchMedia('(max-width: 560px)');
  const X = year => x0 + (year - 1950) / 72 * (x1 - x0);
  let ratio = 0;   // 0: the scale of levels; 1: the ratio scale, from 1 to 80 thousand dollars; in between while the lines move
  const share = value => (1 - ratio) * value / top + ratio * Math.log(value / 1000) / Math.log(top / 1000);
  const Y = value => y0 - share(value) * (y0 - y1);
  const amount = value => money.replace('{v}', () => String(Math.round(value / 100) * 100).replace(/\B(?=(\d{3})+$)/g, thousands));
  const shown = () => rows.filter(row => !row.classList.contains('is-off'));
  const alt = svg.getAttribute('aria-label');
  const level = Object.fromEntries(Object.entries(incomes).map(([iso, values]) => [iso, Y(values[72])]));   // where the page puts each label

  const dots = {};   // one dot per country, on the line of the chosen year
  for (const [iso, g] of Object.entries(lines)) {
    dots[iso] = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
    dots[iso].setAttribute('class', 'at');
    dots[iso].setAttribute('r', 7);
    g.append(dots[iso]);
  }

  function read(year) {
    slider.value = year;
    output.textContent = heading.textContent = takeaway.querySelector('time').textContent = year;
    takeaway.querySelector('b').textContent = (incomes.USA[year - 1950] / incomes.IND[year - 1950]).toFixed(1).replace('.', decimal);
    cursor.setAttribute('transform', `translate(${X(year).toFixed(1)} 0)`);
    for (const row of rows) {
      const iso = row.dataset.country, value = incomes[iso][year - 1950];
      row.querySelector('b').textContent = amount(value);
      dots[iso].setAttribute('cx', X(year).toFixed(1));
      dots[iso].setAttribute('cy', Y(value).toFixed(1));
    }
    slider.setAttribute('aria-valuetext', `${year}: ` + shown().map(row => `${row.querySelector('span').textContent} ${row.querySelector('b').textContent}`).join(', '));
    slider.style.setProperty('--done', (year - 1950) / 72);
  }
  const reading = on => figure.classList.toggle('is-reading', on);

  // Two labels never cover each other: neighbors that come too close share the space between them
  function spread() {
    const gap = phone.matches ? 31 : 50;
    const labels = shown().map(row => ({ g: lines[row.dataset.country], from: level[row.dataset.country], y: Y(incomes[row.dataset.country][72]) })).sort((a, b) => a.y - b.y);
    labels.forEach(label => { label.to = label.y; });
    for (let round = 0; round < 60; round++) {
      for (let i = 1; i < labels.length; i++) {
        const lack = gap - (labels[i].to - labels[i - 1].to);
        if (lack > 0) { labels[i - 1].to -= lack / 2; labels[i].to += lack / 2; }
      }
    }
    for (const { g, from, to } of labels) g.querySelector('.label').setAttribute('transform', `translate(0 ${(to - from).toFixed(1)})`);
  }

  // The words of the chart for screen readers: the countries added, and the ratio scale when it is on
  function describe() {
    const added = shown().filter(row => document.querySelector(`[data-add="${row.dataset.country}"]`))
      .map(row => `${row.querySelector('span').textContent} ${amount(incomes[row.dataset.country][72])}`);
    const words = scale.getAttribute('aria-checked') === 'true' ? [scale, figure.querySelector('.hero-unit .scale-ratio'), figure.querySelector('.hero-straight')] : [];
    svg.setAttribute('aria-label', [alt, added.length && `${added.join(', ')}.`, ...words.map(word => `${word.getAttribute('aria-label') || word.textContent}.`)].filter(Boolean).join(' '));
  }

  // The ratio scale: the lines move from one scale to the other, so the same data can be seen to change shape
  function draw() {
    for (const [iso, g] of Object.entries(lines)) {
      const path = 'M' + incomes[iso].map((value, i) => `${X(1950 + i).toFixed(1)} ${Y(value).toFixed(1)}`).join('L');
      g.querySelectorAll('.line, .glow').forEach(line => line.setAttribute('d', path));
      g.querySelector('.end').setAttribute('cy', Y(incomes[iso][72]).toFixed(1));
    }
    spread();
    read(Number(slider.value));
  }
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  let moving = 0;
  scale.addEventListener('click', () => {
    const on = scale.getAttribute('aria-checked') !== 'true', from = ratio, start = performance.now();
    scale.setAttribute('aria-checked', on);
    figure.classList.toggle('is-ratio', on);
    describe();
    cancelAnimationFrame(moving);
    (function step(now) {
      const done = still.matches ? 1 : Math.min(1, Math.max(0, now - start) / 600), eased = done * done * (3 - 2 * done);
      ratio = from + (on - from) * eased;
      draw();
      if (done < 1) moving = requestAnimationFrame(step);
    })(start);
  });

  function yearAt(event) {
    const box = svg.getBoundingClientRect();
    const x = (event.clientX - box.left) / box.width * 900;
    return Math.max(1950, Math.min(2022, Math.round(1950 + (x - x0) / (x1 - x0) * 72)));
  }
  const follow = event => { read(yearAt(event)); reading(true); };
  svg.addEventListener('pointerdown', follow);
  svg.addEventListener('pointermove', follow);
  svg.addEventListener('pointerleave', event => { if (event.pointerType === 'mouse' && document.activeElement !== slider) reading(false); });
  slider.addEventListener('input', () => { read(Number(slider.value)); reading(true); });
  slider.addEventListener('focus', () => reading(true));
  slider.addEventListener('blur', () => reading(false));
  document.addEventListener('pointerdown', event => { if (!plot.contains(event.target)) reading(false); });

  figure.querySelectorAll('[data-add]').forEach(button => button.addEventListener('click', () => {
    const iso = button.dataset.add, on = button.getAttribute('aria-pressed') !== 'true';
    button.setAttribute('aria-pressed', on);
    lines[iso].classList.toggle('is-off', !on);
    rows.find(row => row.dataset.country === iso).classList.toggle('is-off', !on);
    describe();
    spread();
    read(Number(slider.value));
  }));
  phone.addEventListener('change', spread);
  spread();
  read(2022);
  figure.classList.add('is-live');
})();
