document.documentElement.classList.add('js');
try { if (localStorage.getItem('theme') === 'light') document.documentElement.classList.add('light'); } catch {}
