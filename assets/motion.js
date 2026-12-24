// Idea 9 (issue #32): cards fade in as they come into view and the opening chart draws itself. Nothing is hidden unless
// this script runs, and it does nothing when the visitor has turned motion off.
(() => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
  const deck = document.querySelector('.question-deck');
  if (deck) {
    deck.classList.add('draw-wait');
    const drawing = new IntersectionObserver(entries => {
      if (!entries.some(e => e.isIntersecting)) return;
      drawing.disconnect(); deck.classList.replace('draw-wait', 'draw-on');
    }, { threshold: .3 });
    drawing.observe(deck);
  }
  const cards = [...document.querySelectorAll('.pillars li,.part-banner,.chapter-card,.apps-chapter-card,.snap-card,.snap-country,.inside-grid li,.digest-entry,.episode,.ai-card,.ai-route,.tk-banner,.tk-card')]
    .filter(card => card.getBoundingClientRect().top > innerHeight);   // what is already on screen stays as it is
  const show = card => {
    card.classList.replace('fade-wait', 'fade-in');
    setTimeout(() => card.classList.remove('fade-in'), 700);   // leaves no trace: the card's own hover effects take over
  };
  const seen = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting || e.boundingClientRect.top < 0) { seen.unobserve(e.target); show(e.target); }
  }), { rootMargin: '0px 0px -6% 0px' });
  cards.forEach(card => { card.classList.add('fade-wait'); seen.observe(card); });
  // Reaching a card with the keyboard, or finding it with the page search, shows it at once.
  document.addEventListener('focusin', e => { const card = e.target.closest('.fade-wait'); if (card) { seen.unobserve(card); show(card); } });
})();
