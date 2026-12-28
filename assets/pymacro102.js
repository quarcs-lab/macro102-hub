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
