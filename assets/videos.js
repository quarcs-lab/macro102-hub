/* AI Videos: a click on a thumbnail loads that lecture's YouTube player (youtube-nocookie.com: nothing from YouTube
   loads before the click); the featured button starts the first lecture; directory links reveal filtered cards. */
(() => {
  const page = document.querySelector('.videos-page');
  if (!page) return;
  const search = document.querySelector('#resource-search');
  const topic = document.querySelector('#topic-filter');
  const smooth = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth';
  function reveal(target) {
    if (target && target.closest('.resource')?.hidden) {
      search.value = ''; topic.value = '';
      search.dispatchEvent(new Event('input', { bubbles: true }));
    }
  }
  function play(frame) {
    if (!frame || frame.querySelector('iframe')) return;
    const iframe = document.createElement('iframe');
    iframe.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(frame.dataset.video)}?autoplay=1&rel=0&cc_load_policy=1&playsinline=1`;
    iframe.title = frame.dataset.title || 'Video lecture';
    iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
    iframe.allowFullscreen = true;
    iframe.referrerPolicy = 'strict-origin-when-cross-origin';
    frame.replaceChildren(iframe);
    iframe.focus({ preventScroll: true });
  }
  page.querySelectorAll('.video-frame[data-video] .video-play').forEach(button => {
    button.addEventListener('click', () => play(button.closest('.video-frame')));
  });
  page.querySelectorAll('a[href^="#chapter-"]').forEach(link => {
    link.addEventListener('click', () => reveal(document.getElementById(link.hash.slice(1))));
  });
  const start = page.querySelector('[data-video-start]');
  if (start) {
    start.hidden = false;
    start.addEventListener('click', () => {
      const card = document.getElementById(start.dataset.videoStart);
      reveal(card);
      card.scrollIntoView({ behavior: smooth, block: 'start' });
      play(card.querySelector('.video-frame[data-video]'));
    });
  }
  const count = document.querySelector('#result-count');
  function lectureCount() { count.textContent = `${page.querySelectorAll('.episode:not([hidden])').length} of 21 lectures`; }
  search.addEventListener('input', lectureCount); topic.addEventListener('change', lectureCount); lectureCount();
})();
