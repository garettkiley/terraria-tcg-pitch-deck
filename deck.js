(() => {
  const params = new URLSearchParams(window.location.search);
  const isPrint = params.get('print') === '1';
  if (isPrint) {
    document.body.classList.add('print-mode');
  }

  const wrapper = document.getElementById('slides-wrapper');
  const slides = Array.from(document.querySelectorAll('.slide'));
  const total = slides.length;
  let current = 0;

  const counter = document.getElementById('hud-counter');
  const prevBtn = document.getElementById('btn-prev');
  const nextBtn = document.getElementById('btn-next');
  const gridBtn = document.getElementById('btn-grid');
  const fsBtn = document.getElementById('btn-fs');
  const ov = document.getElementById('overview-grid');
  const ovItems = document.getElementById('ov-items');

  function fitStage() {
    if (isPrint) {
      wrapper.style.transform = 'none';
      return;
    }
    const sw = window.innerWidth;
    const sh = window.innerHeight;
    const scale = Math.min(sw / 1600, sh / 900);
    wrapper.style.transform = `scale(${scale})`;
  }

  function showSlide(idx) {
    current = Math.max(0, Math.min(total - 1, idx));
    slides.forEach((s, i) => s.classList.toggle('active', i === current));
    if (counter) {
      counter.textContent = `${String(current + 1).padStart(2, '0')} / ${String(total).padStart(2, '0')}`;
    }
    if (!isPrint) {
      window.location.hash = `slide-${current + 1}`;
    }
  }

  // Build overview grid
  if (ovItems) {
    slides.forEach((s, i) => {
      const title = s.dataset.title || `Slide ${i + 1}`;
      const div = document.createElement('div');
      div.className = 'ov-item';
      div.innerHTML = `<div class="on">SLIDE ${String(i + 1).padStart(2, '0')}</div><div class="ot">${title}</div>`;
      div.addEventListener('click', () => {
        showSlide(i);
        ov.classList.remove('open');
      });
      ovItems.appendChild(div);
    });
  }

  prevBtn?.addEventListener('click', () => showSlide(current - 1));
  nextBtn?.addEventListener('click', () => showSlide(current + 1));
  gridBtn?.addEventListener('click', () => ov?.classList.toggle('open'));
  fsBtn?.addEventListener('click', () => {
    if (!document.fullscreenElement) document.documentElement.requestFullscreen?.();
    else document.exitFullscreen?.();
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
      e.preventDefault();
      showSlide(current + 1);
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault();
      showSlide(current - 1);
    } else if (e.key === 'g' || e.key === 'G') {
      ov?.classList.toggle('open');
    } else if (e.key === 'Escape') {
      ov?.classList.remove('open');
    } else if (e.key === 'f' || e.key === 'F') {
      fsBtn?.click();
    }
  });

  window.addEventListener('resize', fitStage);
  fitStage();

  // Initial slide from ?slide=N or #slide-N
  const qSlide = parseInt(params.get('slide') || '', 10);
  const hMatch = window.location.hash.match(/slide-(\d+)/);
  if (!isNaN(qSlide) && qSlide >= 1 && qSlide <= total) {
    showSlide(qSlide - 1);
  } else if (hMatch) {
    showSlide(parseInt(hMatch[1], 10) - 1);
  } else {
    showSlide(0);
  }
})();
