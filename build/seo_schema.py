"""Build step: enrich schema.org JSON-LD on every page.

Runs after the pages are generated (netlify.toml) and before minification:
- Organization -> HomeAndConstructionBusiness with logo, image and sameAs.
- FAQPage built from the visible <details class="faq-item"> blocks.
- Pages generated without JSON-LD (prices, new-build, house) get WebPage,
  BreadcrumbList and, for service pages, Service.
"""
import json
import re
from html import unescape
from pathlib import Path

DOMAIN = 'https://longfreshstroy.md'
ORG_ID = DOMAIN + '/#organization'
ORG = {
    '@type': 'HomeAndConstructionBusiness',
    '@id': ORG_ID,
    'name': 'LONGFRESH STROY',
    'url': DOMAIN + '/',
    'logo': DOMAIN + '/assets/logo-512.png',
    'image': DOMAIN + '/assets/images/hero-desktop-v2.webp',
    'telephone': '+37369336522',
    'email': 'Longfreshstroy@gmail.com',
    'priceRange': '€€',
    'sameAs': ['https://www.facebook.com/share/1UYCUFG1Jv/'],
    'areaServed': [
        {'@type': 'City', 'name': 'Chișinău'},
        {'@type': 'Country', 'name': 'Moldova'},
    ],
}
LD_RE = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
FAQ_RE = re.compile(r'<details class="faq-item"[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>', re.S)


def text(fragment):
    fragment = re.sub(r'<span aria-hidden="true">.*?</span>', '', fragment, flags=re.S)
    return re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', fragment))).strip()


def meta(source, pattern):
    found = re.search(pattern, source, re.S)
    return unescape(found.group(1)).strip() if found else ''


def page_url(source):
    return meta(source, r'<link rel="canonical" href="([^"]+)"')


def base_graph(source, url):
    ro = '<html lang="ro"' in source
    home = DOMAIN + ('/ro/' if ro else '/')
    title = meta(source, r'<title>(.*?)</title>')
    h1 = title.split(' | ')[0].strip() or text(meta(source, r'<h1[^>]*>(.*?)</h1>'))
    graph = [
        {'@type': 'WebSite', '@id': DOMAIN + '/#website', 'name': 'LONGFRESH STROY', 'url': DOMAIN + '/'},
        {
            '@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': title,
            'description': meta(source, r'<meta name="description" content="([^"]*)"'),
            'inLanguage': 'ro-MD' if ro else 'ru-MD',
            'isPartOf': {'@id': DOMAIN + '/#website'}, 'publisher': {'@id': ORG_ID},
            'breadcrumb': {'@id': url + '#breadcrumb'},
        },
        {
            '@type': 'BreadcrumbList', '@id': url + '#breadcrumb',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Acasă' if ro else 'Главная', 'item': home},
                {'@type': 'ListItem', 'position': 2, 'name': h1, 'item': url},
            ],
        },
    ]
    if '/services/' in url:
        graph.append({
            '@type': 'Service', '@id': url + '#service', 'name': h1, 'serviceType': h1, 'url': url,
            'provider': {'@id': ORG_ID}, 'areaServed': {'@type': 'City', 'name': 'Chișinău'},
        })
    return graph


def enrich(path):
    source = path.read_text(encoding='utf-8')
    url = page_url(source)
    if not url or 'noindex' in meta(source, r'<meta name="robots" content="([^"]*)"'):
        return False
    found = LD_RE.search(source)
    data = json.loads(found.group(1)) if found else {'@context': 'https://schema.org', '@graph': base_graph(source, url)}
    graph = data.setdefault('@graph', [])
    graph[:] = [node for node in graph if node.get('@id') != ORG_ID and node.get('@type') != 'FAQPage']
    graph.insert(0, ORG)
    faq = [(text(q), text(a)) for q, a in FAQ_RE.findall(source)]
    if faq:
        graph.append({
            '@type': 'FAQPage', '@id': url + '#faq', 'url': url,
            'mainEntity': [
                {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                for q, a in faq if q and a
            ],
        })
    block = '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '</script>'
    if found:
        source = source[:found.start()] + block + source[found.end():]
    else:
        source = source.replace('</head>', block + '</head>', 1)
    path.write_text(source, encoding='utf-8')
    return True


if __name__ == '__main__':
    done = [str(p) for p in sorted(Path('.').rglob('*.html'))
            if not any(part.startswith('.') or part in ('node_modules', 'build') for part in p.parts) and enrich(p)]
    if len(done) < 10:
        raise SystemExit('JSON-LD enrichment touched too few pages: %d' % len(done))
    print('JSON-LD enriched:', len(done), 'pages')
