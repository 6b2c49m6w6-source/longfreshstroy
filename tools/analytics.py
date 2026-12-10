"""Add the Google Analytics 4 tag to every HTML page.

Runs at the end of the Netlify build (after the generated pages exist) and is
safe to run again: pages that already have the tag are left as they are.
Usage: python3 tools/analytics.py [site_root]
"""
import sys
from pathlib import Path

GA_ID = 'G-B055SL47RD'

# Standard gtag.js loader plus generate_lead events for calls, messengers,
# e-mail links and Netlify form submissions. Nothing is sent from inside
# iframes, so the 3D intro on the homepage (/3d/?intro=1) is not a page view.
SNIPPET = (
    '<script>(function(){if(window.self!==window.top)return;var id="' + GA_ID + '";'
    'window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}window.gtag=gtag;'
    'gtag("js",new Date());gtag("config",id);'
    'var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id="+id;document.head.appendChild(s);'
    'function lead(p){p.page_path=location.pathname;gtag("event","generate_lead",p)}'
    'document.addEventListener("click",function(e){var a=e.target&&e.target.closest&&e.target.closest("a[href]");if(!a)return;'
    'var h=a.getAttribute("href")||"",m=/^tel:/i.test(h)?"phone":/wa\\.me|whatsapp/i.test(h)?"whatsapp":/^viber:/i.test(h)?"viber":'
    '/t\\.me\\/|telegram/i.test(h)?"telegram":/^mailto:/i.test(h)?"email":"";if(m)lead({method:m,link_url:h})},true);'
    'document.addEventListener("submit",function(e){var f=e.target;if(f&&f.hasAttribute&&f.hasAttribute("data-netlify"))'
    'lead({method:"form",form_name:f.getAttribute("name")||""})},true)})();</script>'
)

SKIP = {'__forms.html'}


def main(root='.'):
    changed = 0
    for path in sorted(Path(root).rglob('*.html')):
        if path.name in SKIP or any(p.startswith('.') or p == 'node_modules' for p in path.parts):
            continue
        source = path.read_text(encoding='utf-8')
        if GA_ID in source:
            continue
        if source.count('</head>') != 1:
            raise ValueError('Expected one </head>: ' + str(path))
        path.write_text(source.replace('</head>', SNIPPET + '</head>', 1), encoding='utf-8')
        changed += 1
    print('GA4 tag added to', changed, 'page(s)')


if __name__ == '__main__':
    main(*sys.argv[1:])
