(function () {
  const slides = Array.from(document.querySelectorAll('.slide'));
  const stage = document.getElementById('deck-stage');
  const counter = document.getElementById('hud-counter');
  const prevBtn = document.getElementById('hud-prev');
  const nextBtn = document.getElementById('hud-next');

  let current = 0;

  function scaleStage() {
    if (!stage) return;
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const scale = Math.min(vw / 1280, vh / 720);
    stage.style.transform = `scale(${scale})`;
  }

  function showSlide(index, updateHash = true) {
    if (slides.length === 0) return;
    current = (index + slides.length) % slides.length;
    slides.forEach((s, i) => s.classList.toggle('active', i === current));
    if (counter) counter.textContent = `${current + 1} / ${slides.length}`;
    if (updateHash) {
      history.replaceState(null, '', `#slide-${current + 1}`);
    }
  }

  function initFromHash() {
    const m = window.location.hash.match(/slide-(\d+)/i);
    if (m) {
      const idx = parseInt(m[1], 10) - 1;
      if (!isNaN(idx) && idx >= 0 && idx < slides.length) {
        showSlide(idx, false);
        return;
      }
    }
    showSlide(0, false);
  }

  if (prevBtn) prevBtn.addEventListener('click', (e) => { e.stopPropagation(); showSlide(current - 1); });
  if (nextBtn) nextBtn.addEventListener('click', (e) => { e.stopPropagation(); showSlide(current + 1); });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
      e.preventDefault();
      showSlide(current + 1);
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault();
      showSlide(current - 1);
    } else if (e.key === 'Home') {
      e.preventDefault();
      showSlide(0);
    } else if (e.key === 'End') {
      e.preventDefault();
      showSlide(slides.length - 1);
    }
  });

  if (stage) {
    stage.addEventListener('click', (e) => {
      if (e.target.closest('a, button')) return;
      const rect = stage.getBoundingClientRect();
      const relX = (e.clientX - rect.left) / rect.width;
      if (relX < 0.25) showSlide(current - 1);
      else showSlide(current + 1);
    });
  }

  window.addEventListener('resize', scaleStage);
  window.addEventListener('hashchange', initFromHash);

  scaleStage();
  initFromHash();
})();
