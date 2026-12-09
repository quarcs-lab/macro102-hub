// The For AI page: copy buttons.
document.querySelectorAll('.ai-copy').forEach((b) => b.addEventListener('click', async () => {
  const label = b.textContent;
  try {
    await navigator.clipboard.writeText(b.getAttribute('data-copy'));
    b.textContent = 'Copied';
  } catch {
    b.textContent = 'Select and copy';
  }
  setTimeout(() => { b.textContent = label; }, 1500);
}));
