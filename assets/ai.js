// The For AI and AI notebook pages: copy buttons, the prompt tabs, and panels that open when their anchor is targeted.
document.querySelectorAll('.ai-copy').forEach((b) => b.addEventListener('click', async () => {
  const label = b.textContent;
  try {
    await navigator.clipboard.writeText(b.getAttribute('data-copy'));
    b.textContent = b.dataset.copied || 'Copied';   // the AI notebook page translates these (es/, ja/)
  } catch {
    b.textContent = b.dataset.failed || 'Select and copy';
  }
  setTimeout(() => { b.textContent = label; }, 1500);
}));
const tabs = [...document.querySelectorAll('.ai-tab')];
tabs.forEach((t) => t.addEventListener('click', () => {
  tabs.forEach((u) => {
    const on = u === t;
    u.setAttribute('aria-selected', on);
    document.getElementById(u.getAttribute('aria-controls')).hidden = !on;
  });
}));
const openTarget = () => {
  const el = location.hash && document.getElementById(location.hash.slice(1));
  if (el && el.tagName === 'DETAILS') el.open = true;
};
window.addEventListener('hashchange', openTarget);
openTarget();
