(function () {
  const stage = document.getElementById('deckStage');
  const slides = Array.from(document.querySelectorAll('.slide'));
  const total = slides.length;
  const counterEl = document.getElementById('hudCounter');
  const progressEl = document.getElementById('hudProgress');
  const chapBtns = Array.from(document.querySelectorAll('.hud-chap'));
  const modal = document.getElementById('overviewModal');
  const overviewGrid = document.getElementById('overviewGrid');

  let current = 0;

  function fitStage() {
    if (!stage) return;
    const scale = Math.min(window.innerWidth / 1600, window.innerHeight / 900);
    stage.style.transform = `scale(${scale.toFixed(5)})`;
  }

  function pad(n) { return String(n).padStart(2, '0'); }

  function showSlide(idx, pushHash = true) {
    current = Math.max(0, Math.min(total - 1, idx));
    slides.forEach((s, i) => s.classList.toggle('is-active', i === current));
    if (counterEl) counterEl.textContent = `${pad(current + 1)} / ${pad(total)}`;
    if (progressEl) progressEl.style.width = `${((current + 1) / total) * 100}%`;

    const activeChapter = slides[current].dataset.chapter || '';
    chapBtns.forEach(btn => btn.classList.toggle('is-on', btn.dataset.chapter === activeChapter));

    if (pushHash) history.replaceState(null, '', `#slide-${current + 1}`);
    syncOverviewActive();
  }

  function next() { showSlide(current + 1); }
  function prev() { showSlide(current - 1); }

  function toggleFullscreen() {
    if (!document.fullscreenElement) document.documentElement.requestFullscreen?.().catch(() => {});
    else document.exitFullscreen?.().catch(() => {});
  }

  function buildOverview() {
    if (!overviewGrid) return;
    overviewGrid.innerHTML = '';
    slides.forEach((s, i) => {
      const btn = document.createElement('button');
      btn.className = 'overview-card';
      btn.innerHTML = `<span>SLIDE ${pad(i + 1)} · ${(s.dataset.chapter || '').toUpperCase()}</span><strong>${s.dataset.title || 'Slide ' + (i + 1)}</strong>`;
      btn.addEventListener('click', () => { showSlide(i); modal.classList.remove('is-open'); });
      overviewGrid.appendChild(btn);
    });
  }

  function syncOverviewActive() {
    if (!overviewGrid) return;
    Array.from(overviewGrid.children).forEach((el, i) => el.classList.toggle('is-current', i === current));
  }

  function toggleOverview() {
    if (!modal) return;
    modal.classList.toggle('is-open');
    syncOverviewActive();
  }

  // Interactive 3D tilt on holographic cards (desktop fine pointer)
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.querySelectorAll('.tcg-card.interactive-tilt').forEach(card => {
      card.addEventListener('pointermove', e => {
        const r = card.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width;
        const py = (e.clientY - r.top) / r.height;
        const rx = (0.5 - py) * 14;
        const ry = (px - 0.5) * 16;
        card.style.transform = `perspective(900px) rotateX(${rx.toFixed(1)}deg) rotateY(${ry.toFixed(1)}deg) scale(1.04)`;
      });
      card.addEventListener('pointerleave', () => { card.style.transform = ''; });
    });
  }

  document.getElementById('btnPrev')?.addEventListener('click', prev);
  document.getElementById('btnNext')?.addEventListener('click', next);
  document.getElementById('btnFs')?.addEventListener('click', toggleFullscreen);
  document.getElementById('btnGrid')?.addEventListener('click', toggleOverview);
  document.getElementById('btnCloseOverview')?.addEventListener('click', () => modal?.classList.remove('is-open'));

  chapBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const target = parseInt(btn.dataset.goto, 10);
      if (!isNaN(target)) showSlide(target);
    });
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal?.classList.contains('is-open')) { modal.classList.remove('is-open'); return; }
    if (e.key === 'g' || e.key === 'G') { toggleOverview(); return; }
    if (e.key === 'f' || e.key === 'F') { toggleFullscreen(); return; }
    if (modal?.classList.contains('is-open')) return;
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') { e.preventDefault(); next(); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); prev(); }
    else if (e.key === 'Home') { e.preventDefault(); showSlide(0); }
    else if (e.key === 'End') { e.preventDefault(); showSlide(total - 1); }
  });

  let startX = 0;
  document.addEventListener('touchstart', (e) => { startX = e.touches[0].clientX; }, { passive: true });
  document.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - startX;
    if (Math.abs(dx) > 50) dx < 0 ? next() : prev();
  }, { passive: true });

  function fromHash() {
    const m = window.location.hash.match(/slide-(\d+)/);
    if (m) {
      const n = parseInt(m[1], 10) - 1;
      if (n >= 0 && n < total) return n;
    }
    return 0;
  }

  window.addEventListener('resize', fitStage);
  window.addEventListener('hashchange', () => showSlide(fromHash(), false));

  buildOverview();
  fitStage();
  showSlide(fromHash(), false);
  window.__DECK__ = { showSlide, total };
})();
