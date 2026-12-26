(function () {
  const slides = Array.from(document.querySelectorAll('.slide'));
  const wrapper = document.getElementById('slides-wrapper');
  const counter = document.getElementById('hud-counter');
  let current = 0;

  function fitStage() {
    if (document.body.classList.contains('print-mode')) return;
    const scale = Math.min(window.innerWidth / 1600, window.innerHeight / 900);
    wrapper.style.transform = `scale(${scale})`;
  }

  function show(idx) {
    current = Math.max(0, Math.min(slides.length - 1, idx));
    slides.forEach((s, i) => s.classList.toggle('active', i === current));
    if (counter) counter.textContent = `${String(current + 1).padStart(2, '0')} / ${String(slides.length).padStart(2, '0')}`;
    if (!document.body.classList.contains('print-mode')) {
      history.replaceState(null, '', `#slide-${current + 1}`);
    }
  }

  const params = new URLSearchParams(window.location.search);
  if (params.get('print') === '1') {
    document.body.classList.add('print-mode');
  }

  const hashMatch = window.location.hash.match(/slide-(\d+)/);
  const startIdx = hashMatch ? parseInt(hashMatch[1], 10) - 1 : 0;

  window.addEventListener('resize', fitStage);
  window.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
      e.preventDefault();
      show(current + 1);
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault();
      show(current - 1);
    } else if (e.key === 'Home') {
      show(0);
    } else if (e.key === 'End') {
      show(slides.length - 1);
    }
  });

  const btnPrev = document.getElementById('btn-prev');
  const btnNext = document.getElementById('btn-next');
  if (btnPrev) btnPrev.addEventListener('click', () => show(current - 1));
  if (btnNext) btnNext.addEventListener('click', () => show(current + 1));

  fitStage();
  show(startIdx);
  window.goToSlide = show;
})();
