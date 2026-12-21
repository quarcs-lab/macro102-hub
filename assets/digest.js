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
