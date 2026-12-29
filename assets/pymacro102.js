// The Python Library page: each live graph gets the height that its words and sliders need, and its words fit the theme.
// Tabs, panels, and Copy buttons are in assets/ai.js.
(() => {
  const PLACES = ['story', 'source', 'tell', 'guide', 'cards', 'moves', 'equations'];   // where a graph writes its words
  const page = (frame) => {
    try { const d = frame.contentDocument; return d && d.getElementById('chart') ? d : null; } catch { return null; }
  };
  function fit(frame) {
    const d = page(frame);
    if (!d) return;
    const high = Math.ceil(d.body.getBoundingClientRect().height + parseFloat(frame.contentWindow.getComputedStyle(d.body).marginBottom) * 2) + 4;
    if (high <= 120 || Math.abs(high - frame.clientHeight) <= 3) return;
    frame.style.height = high + 'px';
    stay();
  }
  // The dark theme shows the black lines of a graph in white, so its words say "white" there.
  function words(frame) {
    const d = page(frame);
    if (!d) return;
    const light = document.documentElement.classList.contains('light');
    PLACES.map((id) => d.getElementById(id)).filter(Boolean).forEach((place) => {
      const walk = d.createTreeWalker(place, 4);   // only the words
      while (walk.nextNode()) {
        const now = walk.currentNode.nodeValue;
        const text = light ? now.replace(/\bwhite\b/g, 'black') : now.replace(/\bblack\b/g, 'white');
        if (text !== now) walk.currentNode.nodeValue = text;
      }
    });
  }
  // On a phone, a graph is taller than the place kept for it. An address with a # still opens at its part of the page.
  let moved = false;
  const listen = (where) => ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach((e) => where.addEventListener(e, () => { moved = true; }, { once: true, passive: true }));
  listen(window);
  function stay() {
    const goal = !moved && location.hash && document.getElementById(location.hash.slice(1));
    if (goal) goal.scrollIntoView({ behavior: 'instant' });
  }
  const frames = [...document.querySelectorAll('iframe.pm-graph')];
  function ready(frame) {
    const d = page(frame);
    if (!d || d.pmReady) return;
    d.pmReady = true;
    const view = frame.contentWindow;
    d.documentElement.style.overflowY = 'hidden';   // the frame shows the whole graph; a scroll bar would change its width, and so its height, again and again
    listen(view);
    fit(frame); words(frame);
    new view.ResizeObserver(() => fit(frame)).observe(d.body);
    const watch = new view.MutationObserver(() => words(frame));
    PLACES.map((id) => d.getElementById(id)).filter(Boolean).forEach((place) => watch.observe(place, { childList: true, subtree: true }));
  }
  frames.forEach((frame) => { frame.addEventListener('load', () => ready(frame)); ready(frame); });
  new MutationObserver(() => frames.forEach(words)).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
  // a number or one letter must stand alone, so "chapter 1" does not find Chapter 13
  const has = (text, w) => (/^(\d+|[a-z])$/.test(w) ? new RegExp(`\\b${w}\\b`).test(text) : text.includes(w));
  // The finder of the data figures: a search opens the groups that have an answer. Without a search, all groups are closed.
  const facts = document.querySelector('.pm-factfinder');
  if (facts) {
    const search = facts.querySelector('input'), count = facts.querySelector('[role=status]');
    const rows = [...document.querySelectorAll('.pm-fact')], topics = [...document.querySelectorAll('.pm-topic')], none = document.querySelector('.pm-nofact');
    const find = () => {
      const words = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      let shown = 0;
      rows.forEach((r) => { r.hidden = !words.every((w) => has(r.dataset.words, w)); shown += !r.hidden; });
      topics.forEach((t) => { t.hidden = !t.querySelector('.pm-fact:not([hidden])'); t.open = words.length > 0 && !t.hidden;
        const all = t.querySelector('em'), here = t.querySelectorAll('.pm-fact:not([hidden])').length;
        all.textContent = `${here < +all.dataset.all ? `${here} of ` : ''}${all.dataset.all} functions`;
      });
      none.hidden = shown > 0;
      count.textContent = `${shown} of ${rows.length} functions`;
    };
    facts.hidden = false;
    search.addEventListener('input', find);
    if (search.value) find();   // the browser can keep a word after a reload
  }
  // The finder of the models: every word of the search must stand in the words of a model. Without this script, all models show.
  const finder = document.querySelector('.pm-finder:not(.pm-factfinder)');
  if (finder) {
    const search = finder.querySelector('input'), part = finder.querySelector('select'), count = finder.querySelector('[role=status]');
    const models = [...document.querySelectorAll('.pm-model')], parts = [...document.querySelectorAll('.pm-part')], none = document.querySelector('.pm-none');
    const find = () => {
      const words = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      let shown = 0;
      models.forEach((m) => {
        m.hidden = !((!part.value || m.dataset.part === part.value) && words.every((w) => has(m.dataset.words, w)));
        shown += !m.hidden;
      });
      parts.forEach((p) => { p.hidden = !p.querySelector('.pm-model:not([hidden])'); });
      none.hidden = shown > 0;
      count.textContent = `${shown} of ${models.length} models`;
    };
    finder.hidden = false;
    search.addEventListener('input', find); part.addEventListener('change', find);
    find();   // the browser can keep a word after a reload
    // a link to a hidden model shows all models again
    window.addEventListener('hashchange', () => {
      const m = document.getElementById(location.hash.slice(1));
      if (m && m.hidden) { search.value = ''; part.value = ''; find(); m.scrollIntoView({ behavior: 'instant' }); }
    });
  }
  // The tabs of the changes also answer to the arrow keys.
  document.querySelectorAll('.pm-page [role=tablist]').forEach((list) => {
    const tabs = [...list.querySelectorAll('[role=tab]')];
    list.addEventListener('keydown', (e) => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!step) return;
      const next = tabs[(tabs.indexOf(document.activeElement) + step + tabs.length) % tabs.length];
      next.focus(); next.click(); e.preventDefault();
    });
  });
})();
