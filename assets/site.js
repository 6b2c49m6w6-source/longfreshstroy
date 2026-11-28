(() => {
  'use strict';
  const language = document.body.dataset.lang === 'ro' ? 'ro' : 'ru';
  const menuToggle = document.getElementById('menuToggle');
  const mobileNav = document.getElementById('mobileNav');
  if (menuToggle && mobileNav) {
    menuToggle.addEventListener('click', () => {
      const open = mobileNav.classList.toggle('open');
      menuToggle.setAttribute('aria-expanded', String(open));
    });
    mobileNav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
      mobileNav.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
    }));
  }
  const calcType = document.getElementById('calcType');
  const calcArea = document.getElementById('calcArea');
  const calcResult = document.getElementById('calcResult');
  const calcWhatsapp = document.getElementById('calcWhatsapp');
  const rates = [75, 150, 250, 750];
  const servicesRu = ['Косметический ремонт', 'Капитальный ремонт', 'Дизайнерский ремонт', 'Ванная под ключ', 'Индивидуальный заказ'];
  const servicesRo = ['Renovare cosmetică', 'Renovare capitală', 'Renovare după design', 'Baie la cheie', 'Produs personalizat'];
  if (calcType && calcArea && calcResult && calcWhatsapp) {
    const render = () => {
      const type = calcType.value;
      const raw = Number(calcArea.value);
      const area = Number.isFinite(raw) ? Math.max(0, Math.min(raw, 10000)) : 0;
      const rate = type === 'custom' ? null : rates[Number(type)];
      const price = rate && area > 0 ? Math.round(rate * area) : null;
      calcResult.textContent = type === 'custom'
        ? (language === 'ro' ? 'La cerere' : 'По запросу')
        : price === null ? '—' : `€ ${new Intl.NumberFormat(language === 'ro' ? 'ro-MD' : 'ru-RU').format(price)}`;
      const label = (language === 'ro' ? servicesRo : servicesRu)[type === 'custom' ? 4 : Number(type)];
      const detail = language === 'ro'
        ? `Bună ziua! Aș dori o estimare pentru ${label}, suprafață ${area} m².${price === null ? '' : ' Valoare orientativă: €' + price}.`
        : `Здравствуйте! Хочу обсудить ${label.toLowerCase()}, площадь ${area} м².${price === null ? '' : ' Предварительный расчёт: €' + price}.`;
      calcWhatsapp.href = `https://wa.me/37369336522?text=${encodeURIComponent(detail)}`;
    };
    calcType.addEventListener('change', render);
    calcArea.addEventListener('input', render);
    render();
  }
  if ('IntersectionObserver' in window && !window.matchMedia('(max-width: 760px)').matches && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.body.classList.add('js-animate');
    const observer = new IntersectionObserver((entries) => entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    }), {threshold: .08, rootMargin: '0px 0px -20px 0px'});
    document.querySelectorAll('.reveal').forEach(node => observer.observe(node));
  }
})();
