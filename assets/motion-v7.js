/* LONGFRESH STROY editorial reveal effects. Keeps content readable without JS and honors reduced motion. */
(() => {
  'use strict';
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduced || window.matchMedia('(max-width: 760px)').matches || !('IntersectionObserver' in window)) return;
  const targets = [
    '.section-head', '.numbers .number', '.calc-card', '.estimate-copy',
    '.contact-info', '.form-panel', '.faq-grid > div:first-child',
    '.detail-hero-copy', '.detail-hero-visual', '.detail-intro',
    '.detail-price-card', '.detail-price-grid > div:first-child',
    '.detail-process-lead', '.detail-request .section-head',
    '.related-card', '.detail-card', '.faq-item'
  ];
  const nodes = Array.from(document.querySelectorAll(targets.join(',')))
    .filter(el => !el.classList.contains('reveal') && !el.closest('.lf-panel'));
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('lf-shown');
      observer.unobserve(entry.target);
    }
  }, {rootMargin:'0px 0px -25px 0px', threshold:0.05});
  nodes.forEach((el,i) => {
    const adjacent = el.previousElementSibling;
    const groupStagger = adjacent && adjacent.classList.contains('lf-entry') ? ((i % 3) * 80) : 0;
    el.style.setProperty('--lf-delay',`${groupStagger}ms`);
    el.classList.add('lf-entry');
    observer.observe(el);
  });
  document.body.classList.add('lf-motion');
})();
