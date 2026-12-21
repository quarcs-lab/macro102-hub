// The Macro Digest archive (digest.html): filter the weekly digests by words, economy and chapter. Without
// JavaScript every digest stays visible. A selected economy or chapter dims the cases of a digest that do not match.
(() => {
  const search = document.querySelector('#digest-search'), economy = document.querySelector('#digest-economy'), chapter = document.querySelector('#digest-chapter');
  if (!search) return;
  const entries = [...document.querySelectorAll('.digest-entry')], count = document.querySelector('#digest-count'), empty = document.querySelector('.digest-archive .empty');
  function caseMatches(li) {
    return (!economy.value || li.dataset.economy === economy.value) && (!chapter.value || li.dataset.chapters.split(' ').includes(chapter.value));
  }
  function filter() {
    const words = search.value.toLowerCase().split(/\s+/).filter(Boolean); let n = 0;
    entries.forEach(entry => {
      const cases = [...entry.querySelectorAll('.digest-cases li')];
      const any = cases.some(caseMatches), text = entry.dataset.search.toLowerCase();
      const match = any && words.every(w => text.includes(w));
      entry.hidden = !match; if (match) n++;
      cases.forEach(li => li.classList.toggle('is-dim', (economy.value || chapter.value) ? !caseMatches(li) : false));
    });
    count.textContent = `${n} of ${entries.length} digest${entries.length === 1 ? '' : 's'}`;
    empty.hidden = n !== 0;
  }
  [search, economy, chapter].forEach(el => el.addEventListener(el === search ? 'input' : 'change', filter));
  filter();
})();

// The case summaries (digest.html): English, Spanish and Japanese. They open in the language the reader last picked
// on the site (the home pages' saved choice, shared with assets/i18n.js); a pick here is saved the same way.
// Without JavaScript all three languages show.
(() => {
  const boxes = [...document.querySelectorAll('.digest-summaries')];
  if (!boxes.length) return;
  const KEY = 'macro102-home-lang';
  let lang = 'en';
  try { const saved = localStorage.getItem(KEY); if (saved === 'es' || saved === 'ja') lang = saved; } catch {}
  function show(l, save) {
    boxes.forEach(box => {
      box.querySelectorAll('.summary-panel').forEach(p => { p.hidden = p.dataset.lang !== l; });
      box.querySelectorAll('.summary-switch button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
    });
    if (save) { try { localStorage.setItem(KEY, l); } catch {} }
  }
  boxes.forEach(box => {
    box.classList.add('summaries-ready');
    box.querySelector('.summary-switch').hidden = false;
    box.querySelectorAll('.summary-switch button').forEach(b => b.addEventListener('click', () => show(b.dataset.lang, true)));
  });
  if (lang !== 'en') boxes[0].open = true;   // a Spanish or Japanese reader sees the latest digest's summaries at once
  show(lang, false);
})();
