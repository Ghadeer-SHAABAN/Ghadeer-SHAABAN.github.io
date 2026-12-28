document.querySelectorAll('.gallery-controls button').forEach((button) => {
  button.addEventListener('click', () => {
    const gallery = document.querySelector('.gallery');
    if (!gallery) return;
    const card = gallery.querySelector('.certificate-card');
    const distance = card ? card.getBoundingClientRect().width + 16 : gallery.clientWidth;
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    gallery.scrollBy({ left: Number(button.dataset.scroll) * distance, behavior: reducedMotion ? 'instant' : 'smooth' });
  });
});

