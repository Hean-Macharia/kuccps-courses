/* Rotate the short homepage pathway label without replacing or reflowing headings. */
(() => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  const node = document.querySelector('[data-type-cycle]');
  if (!node || !('IntersectionObserver' in window)) return;

  const phrases = (node.dataset.typeCycle || '').split('|').filter(Boolean).slice(0, 8);
  const output = node.querySelector('[aria-hidden="true"]') || node.firstElementChild;
  if (phrases.length < 2 || phrases.some((phrase) => phrase.length > 42) || !output) return;

  let index = 0;
  let timer = null;

  function showNext() {
    index = (index + 1) % phrases.length;
    output.textContent = phrases[index];
    output.classList.remove('cycle-in');
    requestAnimationFrame(() => output.classList.add('cycle-in'));
    timer = window.setTimeout(showNext, 3200);
  }

  const observer = new IntersectionObserver(([entry]) => {
    window.clearTimeout(timer);
    if (entry.isIntersecting && !document.hidden) timer = window.setTimeout(showNext, 2600);
  });
  observer.observe(node);

  document.addEventListener('visibilitychange', () => {
    window.clearTimeout(timer);
    if (!document.hidden && node.getBoundingClientRect().bottom > 0) {
      timer = window.setTimeout(showNext, 2600);
    }
  }, { passive: true });
})();
