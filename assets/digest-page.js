// The weekly digest pages (digests/<date>/index.html) follow the site's theme: dark unless the reader chose light on
// the site (localStorage 'theme', set by assets/site.js). The page's own charts redraw when data-theme changes.
// Loaded in <head> without defer, so the page never flashes in the wrong theme; the toggle is wired once the DOM is ready.
(function () {
  const root = document.documentElement;
  function set(mode) { root.dataset.theme = mode; }
  let mode = 'dark';
  try { if (localStorage.getItem('theme') === 'light') mode = 'light'; } catch {}
  set(mode);
  document.addEventListener('DOMContentLoaded', function () {
    const b = document.querySelector('#theme-toggle');
    if (!b) return;
    const label = () => b.setAttribute('aria-label', 'Switch to ' + (root.dataset.theme === 'light' ? 'dark' : 'light') + ' theme');
    label();
    b.addEventListener('click', function () {
      const next = root.dataset.theme === 'light' ? 'dark' : 'light';
      set(next);
      try { localStorage.setItem('theme', next); } catch {}
      label();
    });
  });
})();
