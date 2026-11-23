(() => {
  'use strict';
  const isRo = document.body.dataset.lang === 'ro' || document.documentElement.lang === 'ro';
  const l = isRo ? 'ro' : 'ru';
  const phone = '37369336522';
  const urls = {wa:'https://wa.me/'+phone,tg:'https://t.me/+'+phone,vb:'viber://chat?number=%2B'+phone};
  const labels = {
    ru:{help:'Помощь',assistant:'Поддержка LONGFRESH',subtitle:'Вопросы передаются администратору. Быстрые ответы доступны ниже.',welcome:'Здравствуйте! Вы можете посмотреть ответы на частые вопросы или написать администратору. Ваше сообщение отправится по электронной почте после заполнения контактных данных.',cost:'Стоимость',time:'Сроки',warranty:'Гарантия',human:'Связаться со специалистом',prompt:'Напишите вопрос...',send:'➤',close:'Закрыть чат',call:'Написать администратору',name:'Ваше имя',mobile:'Телефон для ответа',email:'Email (необязательно)',message:'Ваш вопрос администратору',submit:'Отправить администратору',privacy:'Данные используются только для ответа на обращение. Ответ администратора не мгновенный.',formOk:'Обращение отправлено. Администратор свяжется с вами по указанным контактам в рабочее время.',formBad:'Не удалось отправить обращение. Напишите в WhatsApp или позвоните, чтобы не потерять запрос.',typing:'Отправляем обращение…',askContact:'Оставьте контакты, чтобы администратор мог ответить на ваш вопрос.',placeholder:'Напишите вопрос администратору…'},
    ro:{help:'Asistență',assistant:'Asistență LONGFRESH',subtitle:'Mesajele sunt trimise administratorului. Răspunsuri rapide mai jos.',welcome:'Bună ziua! Puteți consulta întrebările frecvente sau scrie direct administratorului. Mesajul se trimite după completarea datelor de contact.',cost:'Prețuri',time:'Durată',warranty:'Garanție',human:'Vorbește cu specialistul',prompt:'Scrieți întrebarea...',send:'➤',close:'Închide chatul',call:'Scrie administratorului',name:'Numele dvs.',mobile:'Telefon pentru contact',email:'Email (opțional)',message:'Mesaj către administrator',submit:'Trimite administratorului',privacy:'Datele sunt folosite numai pentru a răspunde. Răspunsul uman nu este instant.',formOk:'Mesajul a fost trimis. Administratorul vă va contacta în timpul programului.',formBad:'Mesajul nu a putut fi trimis. Scrieți pe WhatsApp sau sunați.',typing:'Trimitem mesajul…',askContact:'Lăsați datele de contact pentru a primi răspuns de la administrator.',placeholder:'Scrieți administratorului…'}
  }[l];
  const faq = {
    ru:{
      price:'Косметический ремонт от €75/м², капитальный от €150/м², дизайнерский от €250/м², ванная под ключ от €750/м². Стоимость предварительная, без материалов. Для точного расчёта нужен замер.',
      time:'Сроки зависят от площади и состояния объекта. Косметический ремонт ориентировочно 2–4 недели, капитальный 2–4 месяца, ванная под ключ 3–4 недели. Точный срок согласуем после замера.',
      guarantee:'Условия гарантии на работы фиксируются в договоре. Уточните покрытие по конкретной услуге перед началом работ.',
      materials:'Можем организовать подбор, закупку и доставку материалов. Объём и стоимость согласовываются до выполнения работ.',
      payment:'Этапы и график оплаты согласовываются в договоре до старта работ.',
      consultation:'Для консультации можно позвонить по номеру +373 69 33 65 22 или написать в WhatsApp, Telegram, Viber. Компания работает Пн–Сб, 09:00–19:00. Скорость ответа оператора зависит от загрузки.',
      default:'Уточните, пожалуйста, что интересует: стоимость, сроки, гарантия, материалы или связь со специалистом. Я отвечаю сразу на частые вопросы. Для нестандартного вопроса оставьте обращение.'
    },
    ro:{
      price:'Renovare cosmetică de la €75/m², capitală de la €150/m², după proiect de la €250/m², baie la cheie de la €750/m². Prețurile sunt orientative și nu includ materialele. Oferta exactă se face după măsurători.',
      time:'Depinde de suprafață și de starea obiectului. Orientativ: cosmetică 2–4 săptămâni, capitală 2–4 luni, baia 3–4 săptămâni. Confirmăm termenul după măsurători.',
      guarantee:'Condițiile garanției sunt prevăzute în contract. Pentru un anumit serviciu, confirmați condițiile înainte de începere.',
      materials:'Putem organiza selecția, achiziția și livrarea materialelor, după aprobarea costurilor.',
      payment:'Etapele și graficul plăților sunt stabilite în contract înainte de începerea lucrărilor.',
      consultation:'Ne puteți apela la +373 69 33 65 22 sau contacta pe WhatsApp, Telegram, Viber. Program: Lu–Sâ, 09:00–19:00. Timpul răspunsului personal depinde de disponibilitate.',
      default:'Vă pot răspunde rapid despre preț, durată, garanție și materiale. Pentru alte întrebări, trimiteți o solicitare specialistului.'
    }
  }[l];
  const icon = {
    wa:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2a9.8 9.8 0 0 0-8.4 14.8L2 22l5.2-1.4A9.8 9.8 0 1 0 12 2.2Zm0 17.6a7.7 7.7 0 0 1-4-1.1l-.3-.2-3 .8.8-2.9-.2-.3A7.7 7.7 0 1 1 12 19.8Zm4.3-5.8c-.2-.1-1.4-.7-1.6-.8-.2 0-.3-.1-.5.2l-.7.8c-.1.2-.3.2-.5.1a7.2 7.2 0 0 1-3.1-2.8c-.2-.3.2-.4.5-1.1.1-.2 0-.3 0-.4l-.7-1.7c-.2-.5-.4-.4-.5-.4h-.4c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.1s.9 2.4 1.1 2.6c.1.2 1.7 2.7 4.2 3.6 1.6.6 2.2.6 2.9.5.5-.1 1.4-.6 1.6-1.1.2-.6.2-1.1.1-1.2l-.4-.3Z"/></svg>',
    tg:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m20.5 4.1-17.4 6.7c-1.2.5-1.2 1.1-.2 1.4l4.4 1.4L17.6 7c.5-.3 1-.1.6.3l-8.3 7.5-.3 4.5c.4 0 .6-.2.9-.5l2.1-2 4.4 3.3c.8.4 1.3.2 1.5-.8l3-14c.3-1.2-.5-1.7-1-1.2Z"/></svg>',
    vb:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2C6.6 2 3 5.2 3 10.5c0 2.8 1 4.8 2.5 6.1L5 21l4.1-2.3c.9.3 1.8.4 2.9.4 5.4 0 9-3.3 9-8.6C21 5.2 17.4 2 12 2Zm4.8 12.6c-.3.6-1.3 1.3-1.9 1.4-.5 0-1.1 0-3-.9-2.5-1.2-4.3-3.8-4.5-4.1-.2-.3-1-1.4-.9-2.6.1-1.2.7-1.7 1.2-1.8.4-.1.8 0 1 .4.3.6.7 1.6.8 1.9.1.2 0 .5-.2.7l-.5.7c.5.9 1.8 2.1 2.8 2.6.3-.2.5-.6.8-.8.2-.3.5-.4.8-.3l2.3 1.1c.4.2.5.5.3 1.1Zm-1.3-7.1a5.2 5.2 0 0 0-3.7-1.5c-.3 0-.3-.5 0-.5A5.7 5.7 0 0 1 17.5 11c0 .3-.5.3-.5 0a5.1 5.1 0 0 0-1.5-3.5Zm-3.7.3c-.3 0-.3-.5 0-.5a4 4 0 0 1 4 4c0 .3-.5.3-.5 0a3.5 3.5 0 0 0-3.5-3.5Z"/></svg>'
  };
  // The Telegram number-based link works only when the account permits discovery by phone.
  const widget=document.createElement('div');
  widget.innerHTML=`<div class="lf-dock" id="lf-help">
    <div class="lf-social-list" id="lf-social-list" hidden>
      <a class="lf-wa" href="${urls.wa}" title="WhatsApp" aria-label="WhatsApp" target="_blank" rel="noopener noreferrer">${icon.wa}</a>
      <a class="lf-tg" href="${urls.tg}" title="Telegram" aria-label="Telegram" target="_blank" rel="noopener noreferrer">${icon.tg}</a>
      <a class="lf-vb" href="${urls.vb}" title="Viber (app)" aria-label="Viber">${icon.vb}</a>
    </div>
    <button id="lf-social-toggle" type="button" class="lf-social-toggle" aria-controls="lf-social-list" aria-expanded="false" aria-label="${l==='ro'?'Deschide mesageria':'Открыть мессенджеры'}" title="${l==='ro'?'Mesagerie':'Мессенджеры'}">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11.5a7.5 7.5 0 0 1-7.5 7.5 9 9 0 0 1-3.5-.7L4 20l1.7-5A9 9 0 0 1 5 11.5a7.5 7.5 0 0 1 15 0Z"/><path d="M9 11.5h7M9 14.5h4"/></svg>
    </button>
    <button id="lf-launch" type="button" class="lf-help-open" aria-controls="lf-panel" aria-expanded="false"><span class="lf-pulse"></span>${labels.help}</button>
  </div>
  <aside id="lf-panel" class="lf-panel" role="dialog" aria-modal="false" aria-label="${labels.assistant}" hidden>
    <div class="lf-head"><div><strong>${labels.assistant}</strong><small><span class="lf-head-dot"></span>${labels.subtitle}</small></div><button id="lf-close" class="lf-close" aria-label="${labels.close}" type="button">×</button></div>
    <div class="lf-log" id="lf-log" role="log" aria-live="polite" aria-relevant="additions"></div>
    <div class="lf-choices"><button type="button" data-topic="price">${labels.cost}</button><button type="button" data-topic="time">${labels.time}</button><button type="button" data-topic="guarantee">${labels.warranty}</button><button type="button" data-topic="consultation">${labels.human}</button></div>
    <div class="lf-actions"><a href="${urls.wa}" target="_blank" rel="noopener noreferrer">WhatsApp ↗</a><a href="${urls.tg}" target="_blank" rel="noopener noreferrer">Telegram ↗</a><a href="${urls.vb}">Viber ↗</a><a href="tel:+${phone}">☎ +373 69 33 65 22</a><button id="lf-request-btn" class="lf-request-btn" type="button">${labels.call}</button></div>
    <form id="lf-request-form" class="lf-callback" name="support-${l}" method="POST" action="/${l==='ro'?'ro/':''}thank-you.html" data-netlify="true" netlify-honeypot="bot-field" hidden>
      <button type="button" id="lf-callback-back" class="lf-back">← ${l==='ro'?'Înapoi la chat':'Назад к чату'}</button>
      <input type="hidden" name="form-name" value="support-${l}"/>
      <p class="lf-honeypot" hidden><label>Do not fill<input name="bot-field" autocomplete="off" tabindex="-1"></label></p>
      <label>${labels.name}<input name="name" type="text" maxlength="100" required autocomplete="name"></label>
      <label>${labels.mobile}<input name="phone" type="tel" required minlength="7" maxlength="35" autocomplete="tel"></label>
      <label>${labels.email}<input name="email" type="email" maxlength="160" autocomplete="email"></label>
      <input type="hidden" name="source_url" value="">
      <input type="hidden" name="language" value="${l}">
      <label>${labels.message}<textarea name="message" maxlength="2000" required></textarea></label>
      <button type="submit">${labels.submit}</button><p class="lf-privacy">${labels.privacy}</p><p class="lf-form-status" id="lf-form-status" aria-live="polite"></p>
    </form>
    <form class="lf-form" id="lf-chat-form"><input id="lf-question" type="text" maxlength="400" required autocomplete="off" aria-label="${labels.placeholder}" placeholder="${labels.placeholder}"><button aria-label="${labels.submit}" type="submit">${labels.send}</button></form>
  </aside>`;
  document.body.appendChild(widget);
  const panel=document.getElementById('lf-panel'),launch=document.getElementById('lf-launch'),log=document.getElementById('lf-log');
  const form=document.getElementById('lf-request-form');
  const question=document.getElementById('lf-question');
  const status=document.getElementById('lf-form-status');
  const socialToggle=document.getElementById('lf-social-toggle');
  const socialList=document.getElementById('lf-social-list');
  const setSocialOpen=enabled=>{socialList.hidden=!enabled;socialToggle.setAttribute('aria-expanded',String(enabled));};
  socialToggle.addEventListener('click',()=>{setSocialOpen(socialList.hidden);});
  document.addEventListener('click',e=>{if(!e.target.closest('#lf-dock') && !e.target.closest('#lf-help'))setSocialOpen(false);});
  socialList.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>setSocialOpen(false)));
  let filled=false;
  const add=(message,who='bot')=>{const bubble=document.createElement('div');bubble.className='lf-msg '+who;bubble.textContent=message;log.appendChild(bubble);log.scrollTop=log.scrollHeight;};
  const open=(enabled)=>{ if(enabled)setSocialOpen(false); panel.hidden=!enabled;launch.setAttribute('aria-expanded',String(enabled)); if(enabled){if(!filled){add(labels.welcome);filled=true;} question.focus();} else launch.focus(); };
  launch.addEventListener('click',()=>open(panel.hidden));
  document.getElementById('lf-close').addEventListener('click',()=>open(false));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'){if(!socialList.hidden){setSocialOpen(false);socialToggle.focus();}else if(!panel.hidden)open(false);}});
  document.querySelectorAll('[data-support-open]').forEach(a=>a.addEventListener('click', e=>{e.preventDefault();open(true)}));
  const callbackMode=show=>{form.hidden=!show;panel.classList.toggle('is-callback',show);if(show){form.querySelector('[name="source_url"]').value=location.href;form.querySelector('[name="name"]').focus();}else question.focus();};
  const answer=k=>{add(faq[k]||faq.default);if(k==='consultation')callbackMode(true);};
  document.querySelectorAll('[data-topic]').forEach(b=>b.addEventListener('click',()=>answer(b.dataset.topic)));
  document.getElementById('lf-chat-form').addEventListener('submit',e=>{e.preventDefault();const v=question.value.trim();if(!v)return;add(v,'user');question.value='';form.querySelector('[name="message"]').value=v;callbackMode(true);});
  document.getElementById('lf-request-btn').addEventListener('click',()=>callbackMode(true));
  document.getElementById('lf-callback-back').addEventListener('click',()=>callbackMode(false));
  form.addEventListener('submit',async e=>{
    e.preventDefault();if(!form.reportValidity())return;
    const submit=form.querySelector('button[type="submit"]');submit.disabled=true;status.textContent=labels.typing;
    const data=new URLSearchParams(new FormData(form));
    try{const result=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:data.toString()});if(!result.ok)throw Error('Form submission failed');status.textContent=labels.formOk;form.reset();add(labels.formOk);}
    catch(e){status.textContent=labels.formBad;}
    finally{submit.disabled=false;}
  });
  // SITE123's 100_ thumbnails can look blurred when stretched. Try an original only after a successful fetch.
  // Never replace an image with a guessed CDN path before it actually loads.
  document.querySelectorAll('[data-photo-upgrade="true"]').forEach(el=>{
    const bg=el.style.backgroundImage;
    const match=bg.match(/url\(["']?(https:\/\/files\.cdn-files-a\.com\/[^"')]+\/100_[^"')]+)["']?\)/);
    if(!match)return;
    const candidate=match[1].replace('/100_','/');
    const probe=new Image();probe.onload=()=>{if(probe.naturalWidth>=750)el.style.backgroundImage=`url("${candidate}")`;};probe.src=candidate;
  });
})();