/* 3D-заставка: при первом заходе на главную показывает /3d/ поверх сайта.
   Условия показа проверяет inline-скрипт в <head> (класс lf-intro на <html>). */
(function () {
  var html = document.documentElement;
  if (!html.classList.contains('lf-intro')) return;
  var ro = html.lang === 'ro';
  var label = ro ? 'Intră pe site' : 'Перейти на сайт';

  var box = document.createElement('div');
  box.id = 'lf-intro';
  box.setAttribute('role', 'dialog');
  box.setAttribute('aria-label', ro ? 'Galerie 3D' : '3D-галерея');
  box.style.cssText = 'position:fixed;inset:0;z-index:2147483646;background:#E6D9C0;transition:opacity .5s ease';
  var frame = document.createElement('iframe');
  frame.src = '/3d/?intro=1' + (ro ? '&lang=ro' : '');
  frame.title = ro ? 'Galerie 3D LONGFRESH STROY' : '3D-галерея LONGFRESH STROY';
  frame.setAttribute('allow', 'fullscreen');
  frame.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;border:0;display:block';
  box.appendChild(frame);
  // Запасная кнопка, если галерея не загрузилась (например, нет WebGL)
  var skip = document.createElement('button');
  skip.type = 'button';
  skip.innerHTML = label + ' <span aria-hidden="true" class="ar ar-e"></span>';
  skip.style.cssText = 'position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);padding:16px 26px;border:1px solid #9C7430;background:#F4EBDA;color:#2A1B12;font:700 14px Manrope,Arial,sans-serif;letter-spacing:.08em;cursor:pointer;opacity:0;transition:opacity .4s;pointer-events:none';
  box.appendChild(skip);

  var closed = false;
  function close() {
    if (closed) return;
    closed = true;
    box.style.opacity = '0';
    html.classList.remove('lf-intro');
    html.style.overflow = '';
    setTimeout(function () { box.remove(); }, 520);
    var main = document.querySelector('main') || document.body;
    if (main && main.focus) { main.setAttribute('tabindex', '-1'); main.focus({ preventScroll: true }); }
  }
  skip.onclick = close;
  var loaded = false;
  frame.addEventListener('load', function () { loaded = true; });
  setTimeout(function () { if (!loaded && !closed) { skip.style.opacity = '1'; skip.style.pointerEvents = 'auto'; } }, 6000);
  window.addEventListener('message', function (e) {
    if (e.origin === location.origin && e.data === 'lf-intro-close') close();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  // Ссылка из галереи на раздел этой же страницы (#contact и т.п.)
  window.addEventListener('hashchange', function () {
    close();
    var t = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (t) setTimeout(function () { t.scrollIntoView(); }, 30);
  });

  html.style.overflow = 'hidden';
  document.body.appendChild(box);
  html.classList.add('lf-intro-ready');
})();
