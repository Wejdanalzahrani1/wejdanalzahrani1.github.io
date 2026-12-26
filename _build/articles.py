"""Her own articles, listed in «حديث القلب» on the home page, at /articles/<id>/. Add one = one dict in ITEMS + the approved text in _build/article_<id>.md
(Markdown subset: #, ##, paragraphs, **bold**, [links](url), - lists, 1. lists, ---). The text is her approved,
frozen wording: never edit it here. Pages get Article + FAQPage JSON-LD (FAQ = the bold questions under «أسئلة شائعة»)."""
import html, json, os, re
E = html.escape
D = os.path.dirname(os.path.abspath(__file__))
ITEMS = [
    {'id': 'seha-virtual-hospital', 'date': '2026-12-26',
     'title': 'مستشفى صحة الافتراضي: خبرة القلب تصل للمريض أينما كان',
     'desc': 'ما هو مستشفى صحة الافتراضي، وكيف يخدم مرضى القلب في السعودية؟ أرقام 2025 وجديد 2026، بقراءة طبيبة القلب د. وجدان الزهراني.',
     'og': 'og-seha-virtual-hospital', 'figure_after': 'ما هو مستشفى صحة الافتراضي؟'},
]

def inline(s):
    s = E(s, quote=False)
    keep = []
    def link(m):
        txt, url = m[1], m[2]
        bold = txt.startswith('**') and txt.endswith('**')
        txt = txt.strip('*')
        if not re.search(r'[\u0600-\u06FF]', txt): txt = f'<bdi dir="ltr">{txt}</bdi>'
        if bold: txt = f'<strong>{txt}</strong>'
        ext = '' if 'drwejdanalzahrani.com' in url else ' target="_blank" rel="noopener"'
        keep.append(f'<a href="{url.replace("https://drwejdanalzahrani.com/", "/")}"{ext}>{txt}</a>')
        return f'\x00{len(keep) - 1}\x00'
    s = re.sub(r'\[(.+?)\]\((.+?)\)', link, s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w">])([A-Za-z][A-Za-z0-9 .+-]*[A-Za-z0-9])(?![^<]*>)', r'<bdi dir="ltr">\1</bdi>', s)
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m[1])], s)

def md(text, figure_after=None, figure=''):
    out, buf, lst = [], [], None
    def flush():
        nonlocal buf
        if buf: out.append('<p>' + '<br>'.join(inline(x) for x in buf) + '</p>'); buf = []
    def close():
        nonlocal lst
        if lst: out.append(f'</{lst}>'); lst = None
    h1 = ''
    for line in text.splitlines():
        l = line.rstrip()
        if not l: flush(); close(); continue
        if l.startswith('# '): h1 = l[2:]; continue
        if l.startswith('## '):
            flush(); close()
            if figure_after and out and out[-1:] and getattr(md, '_pending', False): pass
            out.append(f'<h2>{inline(l[3:])}</h2>')
            continue
        if l == '---': flush(); close(); out.append('<hr>'); continue
        m = re.match(r'^(\d+)\. (.*)', l)
        if l.startswith('- ') or m:
            flush(); kind = 'ol' if m else 'ul'
            if lst != kind: close(); out.append(f'<{kind}>'); lst = kind
            out.append(f'<li>{inline(m[2] if m else l[2:])}</li>'); continue
        close(); buf.append(l)
    flush(); close()
    html_ = '\n'.join(out)
    if figure_after and figure:
        # place the figure at the end of the named section (before the next h2)
        k = html_.find(f'<h2>{inline(figure_after)}</h2>')
        if k >= 0:
            n = html_.find('<h2>', k + 5)
            html_ = html_[:n] + figure + '\n' + html_[n:] if n > 0 else html_ + figure
    return h1, html_

def faqs(text):
    if '## أسئلة شائعة' not in text: return []
    part = text.split('## أسئلة شائعة', 1)[1].split('\n## ', 1)[0]
    return re.findall(r'\*\*(.+?)\*\*\n(.+)', part)

FIGURE = '''<figure class="ar-fig"><svg viewBox="0 0 720 360" role="img" aria-label="مخطط يوضح كيف يربط مستشفى صحة الافتراضي المستشفيات بفرق القلب عن بعد" font-family="IBM Plex Sans Arabic, sans-serif">
<defs><linearGradient id="arg" x1="0" x2="1"><stop offset="0" stop-color="#B9A2E6"/><stop offset="1" stop-color="#FFAB8A"/></linearGradient></defs>
<rect width="720" height="360" rx="22" fill="#F6EEF4"/>
<g stroke="url(#arg)" stroke-width="2.5" fill="none" stroke-dasharray="6 7"><path d="M360 180 L130 85"/><path d="M360 180 L130 275"/><path d="M360 180 L590 85"/><path d="M360 180 L590 275"/></g>
<circle cx="360" cy="180" r="78" fill="#4A3550"/><path d="M300 186 h28 l8-14 10 30 10-40 9 24 h35" fill="none" stroke="#FFAB8A" stroke-width="3" stroke-linejoin="round"/>
<text x="360" y="150" text-anchor="middle" fill="#F6EEF4" font-size="17" font-weight="500">مستشفى صحة</text><text x="360" y="228" text-anchor="middle" fill="#F7C9B6" font-size="15">الافتراضي</text>
<g font-size="17" fill="#221A26" text-anchor="middle">
<rect x="40" y="50" width="180" height="70" rx="16" fill="#fff" stroke="#4A355026"/><text x="130" y="82">أكثر من 240</text><text x="130" y="105" font-size="14" fill="#6B4FA3">مستشفى</text>
<rect x="40" y="240" width="180" height="70" rx="16" fill="#fff" stroke="#4A355026"/><text x="130" y="272">أكثر من 1400</text><text x="130" y="295" font-size="14" fill="#6B4FA3">مركز صحي</text>
<rect x="500" y="50" width="180" height="70" rx="16" fill="#fff" stroke="#4A355026"/><text x="590" y="82">فرق القلب</text><text x="590" y="105" font-size="14" fill="#6B4FA3">للأطفال والبالغين</text>
<rect x="500" y="240" width="180" height="70" rx="16" fill="#fff" stroke="#4A355026"/><text x="590" y="272">مراقبة فشل القلب</text><text x="590" y="295" font-size="14" fill="#6B4FA3">في المنزل</text></g></svg>
<figcaption>المريض يبقى في منطقته، والخبرة تصل إليه.</figcaption></figure>'''

def title_html(h1):
    # main title, then the part after the colon as a calm second line (same words, layout only)
    if ':' in h1:
        a, b = h1.split(':', 1)
        return f'{E(a.strip())}<span class="ar-h1-sep">:</span><span class="ar-h1-sub">{E(b.strip())}</span>'
    return E(h1)

def page(it, site, v, name, beacon, shell):
    text = open(os.path.join(D, f'article_{it["id"]}.md'), encoding='utf-8').read()
    h1, body = md(text, it.get('figure_after'), FIGURE)
    url = f'{site}/articles/{it["id"]}/'
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": it['title'], "description": it['desc'], "inLanguage": "ar",
           "datePublished": it['date'], "dateModified": it['date'], "mainEntityOfPage": url, "image": f'{site}/assets/img/learn/{it["og"]}.jpg',
           "author": {"@type": "Person", "name": "Dr. Wejdan Alzahrani", "alternateName": "د. وجدان الزهراني", "url": site + '/'},
           "publisher": {"@type": "Person", "name": "Dr. Wejdan Alzahrani", "url": site + '/'}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs(text)]}]
    ld = [x for x in ld if x["@type"] != "FAQPage" or x["mainEntity"]]
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    content = f'''<article class="ar-art"><p class="kicker"><a href="/#writing">حديث القلب</a></p><h1 class="ar-h1">{title_html(h1)}</h1><p class="ar-meta">د. وجدان الزهراني · <time datetime="{it['date']}">26 ديسمبر 2026</time></p>
{body}</article>'''
    return shell(site, v, name, beacon, f'/articles/{it["id"]}/', f'{it["title"]} · {name}', it['desc'], it['og'], content, ('/#writing', 'حديث القلب'),
                 f'<link rel="stylesheet" href="/assets/css/learn.css?v={v}">{lds}')

def cards():
    return ''.join(f'''<li><a class="co co-link" href="/learn/{i['id']}/"><span class="co-n" aria-hidden="true">✦</span>
<span class="co-m"><h2>{E(i['title'])}</h2><span class="co-about">{E(i['desc'])}</span></span>
<span class="co-go">اقرأ المقال <span aria-hidden="true">←</span></span></a></li>''' for i in ITEMS)
