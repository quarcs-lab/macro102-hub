"""Give a hosted weekly digest page (digests/<date>/index.html) the look of the book website (issue #10).

    python3 scripts/style_digest_page.py digests/2026-12-21/index.html

It links assets/digest-page.css and assets/digest-page.js (the site's palette and fonts, and its saved light or dark
theme), turns the site bar into the site's header with a theme button, puts the illustrated banner at the top of the
header and each economy's picture at the head of its case (Chile and China from 21 Dec 2026, issues #15 and #18). Works on a page built from the digest template, with or
without the site bar. The page's own text, charts and scripts are untouched.
Running it again changes nothing. Pictures are used only if their files exist in assets/art/.
"""
import re
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
ART = {'digest-hero': 'Illustration: four island cities at night, a port, a central bank, Tokyo and La Paz, joined by arcs of light',
       'world': 'Illustration: gas tanks and a tanker at a harbour at night',
       'us': 'Illustration: a petrol station and a shop on a quiet street at dusk',
       'japan': 'Illustration: the Bank of Japan building by a river at dusk',
       'bolivia': 'Illustration: cable cars over La Paz at night, Illimani behind',
       'chile': 'Illustration: Santiago at dusk, its towers lit and the snow-capped Andes behind',
       'china': 'Illustration: a container ship under tall cranes at dusk, a city skyline across the water'}
ECONOMIES = [('world', 'World'), ('us', 'U.S.'), ('japan', 'Japan'), ('bolivia', 'Bolivia'), ('chile', 'Chile'), ('china', 'China')]   # section ids and names
MARK = '<!-- site style: scripts/style_digest_page.py -->'


def style(html):
    if MARK in html:
        return html
    have = lambda n: (R / f'assets/art/{n}.jpg').is_file()
    head = (f'{MARK}\n<link rel="stylesheet" href="../../assets/digest-page.css">\n'
            '<script src="../../assets/digest-page.js"></script>\n</head>')
    assert html.count('</head>') == 1, 'expected one </head>'
    html = html.replace('</head>', head, 1)
    # the site bar, as on the site: brand mark, links and a theme button. Replaces a bar the page already has, or adds one.
    bar = ('<div class="sitebar"><div class="in"><a class="brand" href="../../digest.html"><span class="brand-mark" aria-hidden="true">m</span>'
           '<span>← All macro digests</span></a><nav aria-label="Book website"><a href="../../tracker.html">Macro Tracker</a>'
           '<a href="../../index.html">Data Science &amp; Macroeconomics</a><a href="https://quarcs-lab.github.io/macro102-site/">Read the book ↗</a>'
           '<button class="theme-toggle" id="theme-toggle" type="button" aria-label="Switch theme" title="Switch theme">☼</button></nav></div></div>')
    html, n = re.subn(r'<div class="sitebar"><div class="in">.*?</nav></div></div>', lambda m: bar, html, count=1, flags=re.S)
    if n == 0:
        html, n = re.subn(r'<body([^>]*)>', lambda m: m.group(0) + '\n' + bar, html, count=1)
    assert n == 1, 'no <body> found'
    if have('digest-hero'):
        html, n = re.subn(r'(<header class="band">\s*<div class="in">\s*)(<span class="tab">)',
                          r'\1<figure class="digest-banner"><img src="../../assets/art/digest-hero.jpg" alt="' + ART['digest-hero']
                          + r'" decoding="async"><span>' + ' · '.join(n for e, n in ECONOMIES if f'id="{e}"' in html) + r'</span></figure>\n\2', html, count=1)
        assert n == 1, 'header not found'
    for eco, _ in ECONOMIES:
        if not have(eco) or f'id="{eco}"' not in html:   # a page may have fewer cases (before Chile and China were added)
            continue
        pat = re.compile(r'(<section class="band[^"]*" id="' + eco + r'">\s*<div class="in">\s*)<div class="case-head">(.*?</h2>)</div>', re.S)
        html, n = pat.subn(lambda m: m.group(1) + f'<div class="case-head has-art"><img class="case-art" src="../../assets/art/{eco}.jpg" alt="{ART[eco]}" loading="lazy" decoding="async"><div>'
                           + m.group(2) + '</div></div>', html, count=1)
        assert n == 1, f'case head for {eco} not found'
    return html


if __name__ == '__main__':
    for f in sys.argv[1:]:
        p = Path(f)
        p.write_text(style(p.read_text()))
        print('styled', f)
