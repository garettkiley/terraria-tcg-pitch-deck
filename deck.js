(() => {
  const stage = document.getElementById('deckStage');
  const slides = Array.from(document.querySelectorAll('.slide'));
  const chaps = Array.from(document.querySelectorAll('.hud-chap'));
  const counter = document.getElementById('hudCounter');
  const progress = document.getElementById('hudProgress');
  const btnPrev = document.getElementById('btnPrev');
  const btnNext = document.getElementById('btnNext');
  const btnGrid = document.getElementById('btnGrid');
  const btnFs = document.getElementById('btnFs');
  const modal = document.getElementById('overviewModal');
  const grid = document.getElementById('overviewGrid');
  const btnClose = document.getElementById('btnCloseOverview');

  let current = 0;

  function fitStage() {
    const scale = Math.min(window.innerWidth / 1600, window.innerHeight / 900);
    stage.style.transform = `scale(${scale})`;
  }

  function showSlide(idx) {
    current = Math.max(0, Math.min(slides.length - 1, idx));
    slides.forEach((s, i) => s.classList.toggle('is-active', i === current));
    const num = String(current + 1).padStart(2, '0');
    const tot = String(slides.length).padStart(2, '0');
    counter.textContent = `${num} / ${tot}`;
    progress.style.width = `${((current + 1) / slides.length) * 100}%`;

    const activeChap = slides[current].dataset.chapter;
    chaps.forEach(c => c.classList.toggle('is-on', c.dataset.chapter === activeChap));
    history.replaceState(null, '', `#slide-${num}`);
    buildOverview();
  }

  function buildOverview() {
    grid.innerHTML = '';
    slides.forEach((s, i) => {
      const btn = document.createElement('button');
      btn.className = `overview-item${i === current ? ' is-current' : ''}`;
      btn.innerHTML = `<div class="ov-num">${String(i + 1).padStart(2, '0')} / ${String(slides.length).padStart(2, '0')}</div><div class="ov-title">${s.dataset.title || ''}</div>`;
      btn.addEventListener('click', () => {
        showSlide(i);
        modal.classList.remove('is-open');
      });
      grid.appendChild(btn);
    });
  }

  btnPrev.addEventListener('click', () => showSlide(current - 1));
  btnNext.addEventListener('click', () => showSlide(current + 1));
  btnGrid.addEventListener('click', () => modal.classList.toggle('is-open'));
  btnClose.addEventListener('click', () => modal.classList.remove('is-open'));
  btnFs.addEventListener('click', () => {
    if (!document.fullscreenElement) document.documentElement.requestFullscreen?.();
    else document.exitFullscreen?.();
  });

  chaps.forEach(c => c.addEventListener('click', () => showSlide(Number(c.dataset.goto || 0))));

  window.addEventListener('keydown', e => {
    if (e.key === 'Escape') { modal.classList.remove('is-open'); return; }
    if (modal.classList.contains('is-open')) return;
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') { e.preventDefault(); showSlide(current + 1); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); showSlide(current - 1); }
    else if (e.key.toLowerCase() === 'g') modal.classList.toggle('is-open');
    else if (e.key.toLowerCase() === 'f') btnFs.click();
    else if (e.key === 'Home') showSlide(0);
    else if (e.key === 'End') showSlide(slides.length - 1);
  });

  window.addEventListener('resize', fitStage);
  fitStage();

  const match = location.hash.match(/slide-(\d+)/);
  showSlide(match ? Number(match[1]) - 1 : 0);
})();
