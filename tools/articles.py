"""Build step: generate the guide "How much does a renovation cost in Chișinău".

Runs in the Netlify build after the pricing pages exist (it uses /prices/ and
/ro/prices/ as the page template) and before build/seo_schema.py, so the new
pages get the company, breadcrumb and FAQ markup like every other page.
Adds both pages to sitemap.xml and links them from the pricing pages.
Usage: python3 tools/articles.py
"""
import re
from html import escape
from pathlib import Path

DOMAIN = 'https://longfreshstroy.md'
LASTMOD = '2026-12-16'
RU = '/articles/remont-kvartiry-cena/'
RO = '/ro/articole/pret-reparatie-apartament/'

ARTICLES = {
    'ru': {
        'route': RU, 'alt': RO, 'prices': '/prices/', 'home': '/',
        'title': 'Сколько стоит ремонт квартиры в Кишинёве в 2027 году',
        'desc': 'Цены на ремонт квартиры в Кишинёве за м²: косметический от €75, капитальный от €150, дизайнерский от €250. Примеры для 60 м², сроки и от чего зависит смета.',
        'home_label': 'Главная', 'prices_label': 'Все цены на ремонт', 'cta': 'Рассчитать стоимость',
        'request': 'Запросить смету', 'faq_title': 'Частые вопросы',
        'intro': 'Коротко: работы по ремонту квартиры в Кишинёве у LONGFRESH STROY стоят от €75 до €250 за м² в зависимости от вида ремонта. Квартира 60 м² обходится в €4 500 за косметический ремонт, €9 000 за капитальный и €15 000 за дизайнерский. Материалы считаются отдельно. Цены актуальны на декабрь 2026 года.',
        'sections': [
            ('Цены за м² по видам ремонта', None, [
                ('Вид ремонта', 'Цена работ', 'Срок', 'Квартира 60 м²'),
                ('Косметический', 'от €75/м²', '2–4 недели', '€4 500'),
                ('Капитальный', 'от €150/м²', '2–4 месяца', '€9 000'),
                ('Дизайнерский', 'от €250/м²', 'по проекту', '€15 000'),
                ('Ванная под ключ', 'от €750/м² площади ванной', '3–4 недели', 'ванная 4 м²: €3 000'),
            ]),
            ('Что входит в каждый вид ремонта', [
                'Косметический ремонт обновляет стены, потолки и полы без замены коммуникаций. Подходит, если электрика, сантехника и основания в порядке.',
                'Капитальный ремонт включает демонтаж, новую электрику и сантехнику, выравнивание оснований и чистовую отделку. Это обычный вариант для вторичного жилья и квартир в новостройках без отделки.',
                'Дизайнерский ремонт выполняется по согласованному дизайн-проекту: сложные потолки, нестандартные решения, точная раскладка материалов.',
                'Ванная под ключ считается по площади самой ванной, а не всей квартиры: демонтаж, гидроизоляция, сантехника, плитка и монтаж оборудования.',
            ], None),
            ('От чего зависит итоговая смета', [
                'Состояние квартиры: сколько демонтировать и насколько ровные стены и полы.',
                'Электрика и сантехника: замена полностью или частично, количество точек.',
                'Сложность отделки: потолки в несколько уровней, крупноформатная плитка, скрытые двери.',
                'Материалы: их выбираете вы, и они в цену работ не входят.',
                'Точную смету составляем после замера и фиксируем в договоре вместе с перечнем работ и сроками.',
                ('Заложите в бюджет и финальную уборку от строительной пыли. Её можно заказать у клининговой компании: ', 'уборка после ремонта в Кишинёве', 'https://oxycleaning.md/ru/post-renovation-cleaning-chisinau.html'),
            ], None),
            ('Как сэкономить без потери качества', [
                'Сразу определитесь с видом ремонта: переход с косметического на капитальный в процессе стоит дороже, чем капитальный с самого начала.',
                'Согласуйте план розеток, освещения и сантехники до начала работ, чтобы не переделывать.',
                'Делайте ванную и кухню вместе с остальной квартирой: так меньше повторного демонтажа и уборки.',
            ], None),
        ],
        'faq': [
            ('Входят ли материалы в цену за м²?', 'Нет. Цены за м² указаны только за работы. Материалы и дополнительные работы рассчитываются отдельно.'),
            ('Сколько стоит ремонт квартиры 60 м² в Кишинёве?', 'Ориентир за работы: €4 500 за косметический, €9 000 за капитальный и €15 000 за дизайнерский ремонт. Точная сумма после замера.'),
            ('Сколько длится ремонт?', 'Косметический ремонт обычно занимает 2–4 недели, капитальный 2–4 месяца, ванная под ключ 3–4 недели.'),
        ],
        'link_text': 'Подробный разбор: сколько стоит ремонт квартиры в Кишинёве',
        'footer_label': 'Сколько стоит ремонт', 'services': '/services/',
    },
    'ro': {
        'route': RO, 'alt': RU, 'prices': '/ro/prices/', 'home': '/ro/',
        'title': 'Cât costă reparația unui apartament în Chișinău în 2027',
        'desc': 'Prețuri reparație apartament în Chișinău pe m²: cosmetică de la €75, capitală de la €150, după design de la €250. Exemple pentru 60 m², termene și ce influențează devizul.',
        'home_label': 'Acasă', 'prices_label': 'Toate prețurile', 'cta': 'Calculează costul',
        'request': 'Solicită un deviz', 'faq_title': 'Întrebări frecvente',
        'intro': 'Pe scurt: manopera pentru reparația unui apartament în Chișinău la LONGFRESH STROY costă între €75 și €250 pe m², în funcție de tipul reparației. Pentru un apartament de 60 m² înseamnă €4 500 pentru o reparație cosmetică, €9 000 pentru una capitală și €15 000 pentru una după design. Materialele se calculează separat. Prețuri valabile în decembrie 2026.',
        'sections': [
            ('Prețuri pe m² după tipul reparației', None, [
                ('Tipul reparației', 'Preț manoperă', 'Termen', 'Apartament 60 m²'),
                ('Cosmetică', 'de la €75/m²', '2–4 săptămâni', '€4 500'),
                ('Capitală', 'de la €150/m²', '2–4 luni', '€9 000'),
                ('După design (euroreparație)', 'de la €250/m²', 'după proiect', '€15 000'),
                ('Baie la cheie', 'de la €750/m² din suprafața băii', '3–4 săptămâni', 'baie de 4 m²: €3 000'),
            ]),
            ('Ce include fiecare tip de reparație', [
                'Reparația cosmetică reîmprospătează pereții, tavanele și pardoselile fără înlocuirea instalațiilor. Este potrivită când instalațiile și suprafețele sunt în stare bună.',
                'Reparația capitală include demontarea, instalații electrice și sanitare noi, nivelarea suprafețelor și finisajele. Este varianta obișnuită pentru apartamentele vechi și pentru cele noi fără finisaje.',
                'Reparația după design se execută conform unui proiect de design convenit: tavane complexe, soluții nestandard, așezarea exactă a materialelor.',
                'Baia la cheie se calculează după suprafața băii, nu a întregului apartament: demontare, hidroizolație, instalații sanitare, faianță și montarea echipamentelor.',
            ], None),
            ('Ce influențează devizul final', [
                'Starea apartamentului: cât trebuie demontat și cât de drepte sunt pereții și pardoselile.',
                'Instalațiile electrice și sanitare: înlocuire completă sau parțială, numărul de puncte.',
                'Complexitatea finisajelor: tavane pe mai multe niveluri, plăci de format mare, uși ascunse.',
                'Materialele: le alegeți dumneavoastră și nu sunt incluse în prețul manoperei.',
                'Devizul exact îl facem după măsurătoare și îl fixăm în contract, împreună cu lista lucrărilor și termenele.',
                ('Includeți în buget și curățenia finală de praful de construcție. O puteți comanda la o firmă specializată: ', 'curățenie după reparație în Chișinău', 'https://oxycleaning.md/post-renovation-cleaning-chisinau.html'),
            ], None),
            ('Cum economisiți fără să pierdeți din calitate', [
                'Alegeți tipul reparației de la început: trecerea de la cosmetică la capitală pe parcurs costă mai mult decât o reparație capitală planificată.',
                'Stabiliți pozițiile prizelor, iluminatului și instalațiilor sanitare înainte de începerea lucrărilor.',
                'Faceți baia și bucătăria odată cu restul apartamentului: mai puține demontări și curățenie repetată.',
            ], None),
        ],
        'faq': [
            ('Materialele sunt incluse în prețul pe m²?', 'Nu. Prețurile pe m² sunt doar pentru manoperă. Materialele și lucrările suplimentare se calculează separat.'),
            ('Cât costă reparația unui apartament de 60 m² în Chișinău?', 'Orientativ, manopera costă €4 500 pentru reparația cosmetică, €9 000 pentru cea capitală și €15 000 pentru cea după design. Suma exactă după măsurătoare.'),
            ('Cât durează o reparație?', 'Reparația cosmetică durează de regulă 2–4 săptămâni, cea capitală 2–4 luni, iar o baie la cheie 3–4 săptămâni.'),
        ],
        'link_text': 'Ghid detaliat: cât costă reparația unui apartament în Chișinău',
        'footer_label': 'Cât costă reparația', 'services': '/ro/services/',
    },
}

STYLE = ('<style>.article-body{max-width:820px;line-height:1.8}.article-body h2{margin:40px 0 14px}'
         '.article-body li{margin:8px 0}.article-table{width:100%;border-collapse:collapse;margin:18px 0}'
         '.article-table th,.article-table td{border:1px solid #dad6ce;padding:10px 12px;text-align:left}'
         '.article-table th{background:#f3efe7}.article-scroll{overflow-x:auto}'
         '@media(max-width:760px){.article-table{font-size:13px}.article-table th,.article-table td{padding:8px}}</style>')


def item(p):
    # A tuple is (text, link text, url): the item ends with a link to another site.
    if isinstance(p, str):
        return escape(p)
    text, label, url = p
    return escape(text) + '<a style="color:#8a4f12;text-decoration:underline" href="' + escape(url, quote=True) + '">' + escape(label) + '</a>.'


def body(a):
    out = '<p><strong>' + escape(a['intro']) + '</strong></p>'
    for heading, paragraphs, table in a['sections']:
        out += '<h2>' + escape(heading) + '</h2>'
        if table:
            head, *rows = table
            out += ('<div class="article-scroll"><table class="article-table"><thead><tr>' + ''.join('<th>' + escape(c) + '</th>' for c in head)
                    + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join('<td>' + escape(c) + '</td>' for c in r) + '</tr>' for r in rows)
                    + '</tbody></table></div>')
        if paragraphs:
            out += '<ul>' + ''.join('<li>' + item(p) + '</li>' for p in paragraphs) + '</ul>'
    out += '<p><a class="text-link" href="' + a['prices'] + '">' + escape(a['prices_label']) + '</a></p>'
    return out


def build(lang, a):
    template_path = Path(a['prices'].lstrip('/') + 'index.html')
    page = template_path.read_text(encoding='utf-8')
    old_url, old_alt = DOMAIN + a['prices'], DOMAIN + ARTICLES['ro' if lang == 'ru' else 'ru']['prices']
    page = page.replace(old_url, DOMAIN + a['route']).replace(old_alt, DOMAIN + a['alt'])
    # Language switcher in the header points to the other language of the article.
    page = page.replace('href="' + ARTICLES['ro' if lang == 'ru' else 'ru']['prices'] + '"', 'href="' + a['alt'] + '"')
    title = a['title'] + ' | LONGFRESH STROY'
    page = re.sub('<title>.*?</title>', lambda m: '<title>' + escape(title) + '</title>', page, count=1)
    for attr, name, value in (('name', 'description', a['desc']), ('property', 'og:title', title), ('property', 'og:description', a['desc'])):
        page = re.sub('<meta ' + attr + '="' + name + '" content="[^"]*">',
                      lambda m: '<meta ' + attr + '="' + name + '" content="' + escape(value, quote=True) + '">', page, count=1)
    page = page.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">', 1)
    page = page.replace('</head>', STYLE + '</head>', 1)
    calc = re.search(r'<section[^>]*id="estimate">.*?</section>', page, flags=re.S)
    if not calc:
        raise ValueError('Missing calculator in ' + str(template_path))
    faq = ''.join('<details class="faq-item"><summary>' + escape(q) + '</summary><p>' + escape(ans) + '</p></details>' for q, ans in a['faq'])
    main = ('<main><section class="pricing-hero"><div class="wrap"><a href="' + a['home'] + '">' + escape(a['home_label'])
            + '</a><h1>' + escape(a['title']) + '</h1><a class="btn btn-copper" href="#estimate">' + escape(a['cta'])
            + '</a></div></section><section class="section section-light"><div class="wrap article-body">' + body(a)
            + '</div></section>' + calc.group(0) + '<section class="section section-warm"><div class="wrap price-note"><h2>'
            + escape(a['faq_title']) + '</h2>' + faq + '<p><a class="btn btn-copper" href="' + a['home'] + '#contact">'
            + escape(a['request']) + '</a></p></div></section></main>')
    start, end = page.index('<main>'), page.index('</main>') + len('</main>')
    page = page[:start] + main + page[end:]
    out = Path(a['route'].lstrip('/') + 'index.html')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    # Link from the pricing page to the guide, just before its FAQ heading.
    prices = template_path.read_text(encoding='utf-8')
    link = '<p><a class="text-link" href="' + a['route'] + '">' + escape(a['link_text']) + '</a></p>'
    if a['route'] not in prices:
        marker = '<h2>' + escape(a['faq_title']) + '</h2>'
        if marker not in prices:
            raise ValueError('No FAQ heading on ' + str(template_path))
        template_path.write_text(prices.replace(marker, link + marker, 1), encoding='utf-8')


# Service pages where the cost guide is a natural next read (not the tile products page).
GUIDE_SERVICES = ('cosmetic', 'capital', 'designer', 'bathroom', 'new-build', 'house')


def add_site_links():
    """Link the guides from the footer of every page in the same language and
    from the service pages, so they are not reachable only from /prices/."""
    footer_re = re.compile(r'(<div class="footer-nav">)(.*?)(</div>)', re.S)
    changed = 0
    for path in Path('.').rglob('*.html'):
        if any(part.startswith('.') or part == 'node_modules' for part in path.parts):
            continue
        html = path.read_text(encoding='utf-8')
        new = html
        match = footer_re.search(new)
        if match:
            a = ARTICLES['ro' if 'href="/ro/' in match.group(2) else 'ru']
            own_page = path.as_posix() == a['route'].lstrip('/') + 'index.html'
            if not own_page and 'href="' + a['route'] + '"' not in match.group(2):
                nav = match.group(2) + '<a href="' + a['route'] + '">' + escape(a['footer_label']) + '</a>'
                new = new[:match.start(2)] + nav + new[match.end(2):]
        for a in ARTICLES.values():
            for slug in GUIDE_SERVICES:
                if path.as_posix() != a['services'].lstrip('/') + slug + '/index.html':
                    continue
                link = '<p><a class="text-link" href="' + a['route'] + '">' + escape(a['link_text']) + '</a></p>'
                marker = '<h2>' + escape(a['faq_title']) + '</h2>'
                if link not in new:
                    if marker not in new:
                        raise ValueError('No FAQ heading on ' + str(path))
                    new = new.replace(marker, link + marker, 1)
        if new != html:
            path.write_text(new, encoding='utf-8')
            changed += 1
    if changed < 15:
        raise ValueError('Guide links added to only %d pages' % changed)
    return changed


def add_to_sitemap():
    sitemap = Path('sitemap.xml')
    xml = sitemap.read_text(encoding='utf-8')
    for route in (RU, RO):
        loc = DOMAIN + route
        if '<loc>' + loc + '</loc>' in xml:
            continue
        xml = xml.replace('</urlset>', '<url><loc>' + loc + '</loc><lastmod>' + LASTMOD + '</lastmod>'
                          '<xhtml:link rel="alternate" hreflang="ru-MD" href="' + DOMAIN + RU + '" />'
                          '<xhtml:link rel="alternate" hreflang="ro-MD" href="' + DOMAIN + RO + '" />'
                          '<xhtml:link rel="alternate" hreflang="x-default" href="' + DOMAIN + RU + '" /></url></urlset>')
    sitemap.write_text(xml, encoding='utf-8')


if __name__ == '__main__':
    for lang, article in ARTICLES.items():
        build(lang, article)
    add_to_sitemap()
    print('Articles generated:', RU, RO, '- linked from', add_site_links(), 'pages')
