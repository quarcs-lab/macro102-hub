/* AI Videos: a click on a lecture's picture, or on one of its parts, plays it in full screen on this page. So does a click
   on a chapter's Video Overview button on the home pages (a.chapter-action[data-video]) and on the one that opens them (a.hero-video). The player is
   YouTube's, from youtube-nocookie.com, and nothing loads from YouTube before the click. Leaving full screen (Esc), the
   Close button or the end of the lecture brings the reader back to the page, and a lecture left midway resumes there.
   Browsers that cannot show a page element in full screen (iPhones) get the player over the whole window instead. */
(() => {
  const page = document.querySelector('.videos-page');
  const overviews = document.querySelectorAll('a.chapter-action[data-video], a.hero-video');
  if (!page && !overviews.length) return;
  // English defaults; the Spanish and Japanese home pages set window.SITE_I18N (data/i18n/*.json, "js")
  const T = Object.assign({ video_close: 'Close', video_fill: 'Full screen', video_title: '{title}, video lecture' }, window.SITE_I18N || {});
  const ORIGIN = 'https://www.youtube-nocookie.com';
  const canFill = document.fullscreenEnabled || document.webkitFullscreenEnabled;
  const fullElement = () => document.fullscreenElement || document.webkitFullscreenElement;
  const left = new Map();   // video id -> the second it was left at
  let theater, stage, screen, title, opener, now = null, hideBar;

  function build() {
    theater = document.createElement('dialog');
    theater.className = 'video-theater';
    theater.setAttribute('aria-labelledby', 'theater-title');
    theater.innerHTML = '<div class="theater-stage"><div class="theater-screen"></div><div class="theater-edge" aria-hidden="true"></div><div class="theater-bar"><p id="theater-title"></p><button type="button" class="theater-fill" hidden></button><button type="button" class="theater-close"><span class="theater-close-label"></span> <span aria-hidden="true">✕</span></button></div></div>';
    document.body.append(theater);
    stage = theater.querySelector('.theater-stage');
    screen = theater.querySelector('.theater-screen');
    title = theater.querySelector('#theater-title');
    theater.querySelector('.theater-fill').textContent = T.video_fill;
    theater.querySelector('.theater-close-label').textContent = T.video_close;
    theater.querySelector('.theater-close').addEventListener('click', () => theater.close());
    theater.querySelector('.theater-fill').addEventListener('click', fill);
    theater.querySelector('.theater-edge').addEventListener('pointerenter', showBar);
    theater.querySelector('.theater-bar').addEventListener('pointerenter', () => clearTimeout(hideBar));
    theater.querySelector('.theater-bar').addEventListener('pointerleave', showBar);
    theater.addEventListener('close', closed);
    for (const name of ['fullscreenchange', 'webkitfullscreenchange']) {
      document.addEventListener(name, () => { if (!fullElement() && theater.open) theater.close(); });
    }
  }
  function showBar() {
    stage.classList.add('bar-shown');
    clearTimeout(hideBar);
    hideBar = setTimeout(() => stage.classList.remove('bar-shown'), 3500);
  }
  function windowed(refused) {   // the player covers the window; after a refusal the bar offers full screen again
    stage.classList.add('bar-fixed');
    theater.querySelector('.theater-fill').hidden = !refused;
  }
  function fill() {
    if (!canFill) { windowed(false); return; }
    const request = stage.requestFullscreen || stage.webkitRequestFullscreen;
    Promise.resolve(request.call(stage, { navigationUI: 'hide' })).then(() => {
      stage.classList.remove('bar-fixed');
      theater.querySelector('.theater-fill').hidden = true;
      window.screen.orientation?.lock?.('landscape').catch(() => {});   // phones: turn the video sideways
    }, () => { if (theater.open) windowed(true); });
  }
  function play(frame, start) {   // frame: an element with the lecture's data-video and data-title
    if (!frame) return;
    if (!theater) build();
    document.querySelectorAll('audio').forEach(audio => audio.pause());   // a podcast playing on the page
    opener = frame.matches('a') ? frame : document.activeElement?.closest('button') || frame.querySelector('.video-play');
    const id = frame.dataset.video;
    const from = Math.floor(start ?? left.get(id) ?? 0);
    const options = new URLSearchParams({ autoplay: 1, rel: 0, cc_load_policy: 1, hl: 'en', enablejsapi: 1,
      origin: location.origin, start: from, fs: canFill ? 0 : 1, playsinline: canFill ? 1 : 0 });
    const iframe = document.createElement('iframe');
    iframe.src = `${ORIGIN}/embed/${encodeURIComponent(id)}?${options}`;
    iframe.title = T.video_title.replace('{title}', () => frame.dataset.title);
    iframe.allow = 'accelerometer; autoplay; encrypted-media; fullscreen; gyroscope; picture-in-picture';
    iframe.allowFullscreen = true;
    iframe.referrerPolicy = 'strict-origin-when-cross-origin';
    // Ask the player to report its time and state (YouTube's documented player API, without loading its script)
    iframe.addEventListener('load', () => iframe.contentWindow?.postMessage(JSON.stringify({ event: 'listening', id: 1, channel: 'widget' }), ORIGIN));
    title.textContent = frame.dataset.title;
    now = { id, iframe, ended: false };
    theater.showModal();
    document.documentElement.classList.add('theater-open');
    fill();   // before the player goes in: the click must reach the full-screen request first
    screen.replaceChildren(iframe);
    showBar();
    iframe.focus({ preventScroll: true });
  }
  function closed() {
    clearTimeout(hideBar);
    stage.classList.remove('bar-shown', 'bar-fixed');
    screen.replaceChildren();
    document.documentElement.classList.remove('theater-open');
    if (now?.ended) left.delete(now.id);
    const back = () => opener?.focus({ preventScroll: true });   // to the button that opened the player
    if (fullElement()) Promise.resolve((document.exitFullscreen || document.webkitExitFullscreen).call(document)).then(back, back);
    else back();
    now = null;
  }
  addEventListener('message', event => {
    if (event.origin !== ORIGIN || !now || event.source !== now.iframe.contentWindow) return;
    let info;
    try { info = JSON.parse(event.data).info; } catch { return; }
    if (typeof info?.currentTime === 'number' && info.currentTime > 1) left.set(now.id, info.currentTime);
    if (info?.playerState === 0) { now.ended = true; theater.close(); }
  });

  overviews.forEach(link => link.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;   // a new tab: the lecture's card on AI Videos
    event.preventDefault();
    play(link);
  }));
  if (!page) return;

  // The AI Videos page
  const search = document.querySelector('#resource-search');
  const topic = document.querySelector('#topic-filter');
  page.querySelectorAll('.video-frame[data-video] .video-play').forEach(button => {
    button.addEventListener('click', () => play(button.closest('.video-frame')));
  });
  page.querySelectorAll('button.video-part').forEach(button => {
    button.addEventListener('click', () => play(button.closest('.episode').querySelector('.video-frame[data-video]'), Number(button.dataset.start)));
  });
  const start = page.querySelector('[data-video-start]');
  if (start) {
    start.hidden = false;
    start.addEventListener('click', () => play(start.closest('.podcast-feature').querySelector('.video-frame[data-video]')));
  }

  // A link in the chapter directory shows its card even when the search or the topic hides it
  page.querySelectorAll('a[href^="#chapter-"]').forEach(link => {
    link.addEventListener('click', () => {
      if (!document.getElementById(link.hash.slice(1))?.hidden) return;
      search.value = ''; topic.value = '';
      search.dispatchEvent(new Event('input', { bubbles: true }));
    });
  });
  const count = document.querySelector('#result-count');
  function lectureCount() { count.textContent = `${page.querySelectorAll('.episode:not([hidden])').length} of 21 lectures`; }
  search.addEventListener('input', lectureCount); topic.addEventListener('change', lectureCount); lectureCount();
})();
