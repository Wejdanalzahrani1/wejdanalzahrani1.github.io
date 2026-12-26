"""Her own articles, listed in «حديث القلب» on the home page, at /articles/<id>/. Add one = one dict in ITEMS + the approved text in _build/article_<id>.md
(Markdown subset: #, ##, paragraphs, **bold**, [links](url), - lists, 1. lists, ---). The text is her approved,
frozen wording: never edit it here. Pages get Article + FAQPage JSON-LD (FAQ = the bold questions under «أسئلة شائعة»)."""
import html, json, os, re
E = html.escape
D = os.path.dirname(os.path.abspath(__file__))
EN = {'seha-virtual-hospital': {'title': 'Seha Virtual Hospital: Heart Expertise for Every Patient',
  'desc': 'What is Seha Virtual Hospital and how does it serve heart patients in Saudi Arabia? 2025 figures and 2026 updates, by cardiologist Dr. Wejdan Alzahrani.',
  'og': 'og-seha-virtual-hospital-en', 'figure_after': 'What is Seha Virtual Hospital?', 'date_txt': '26 December 2026'}}
ITEMS = [
    {'id': 'seha-virtual-hospital', 'date': '2026-12-26',
     'title': 'مستشفى صحة الافتراضي: خبرة القلب تصل للمريض أينما كان',
     'desc': 'ما هو مستشفى صحة الافتراضي، وكيف يخدم مرضى القلب في السعودية؟ أرقام 2025 وجديد 2026، بقراءة طبيبة القلب د. وجدان الزهراني.',
     'og': 'og-seha-virtual-hospital', 'figure_after': 'ما هو مستشفى صحة الافتراضي؟'},
    {'id': 'health-sector-transformation-program', 'date': '2027-01-04', 'date_txt': '4 يناير 2027',
     'title': 'برنامج تحول القطاع الصحي ببساطة: ماذا قالت رؤية 2030؟',
     'desc': 'ما هو برنامج تحول القطاع الصحي، وما أهدافه، وماذا يعني لك كمريض؟ شرح مبسط من وثيقة رؤية 2030 ومصادر وزارة الصحة، بقلم د. وجدان الزهراني.',
     'og': 'og-health-sector-transformation-program', 'figure_after': 'ما هو برنامج تحول القطاع الصحي؟',
     'figure': '''<figure class="ar-fig"><picture><source srcset="/assets/img/learn/hstp-vision-to-bed.webp" type="image/webp"><img src="/assets/img/learn/hstp-vision-to-bed.jpg" alt="إنفوجرافيك: خمس أفكار من رؤية 2030، ثم أربعة أهداف لبرنامج تحول القطاع الصحي، ثم متوسط العمر المتوقع من 74 إلى 79.7 والهدف 80" width="1520" height="920" loading="lazy" style="width:100%;height:auto;border-radius:22px"></picture>
<figcaption>من الرؤية إلى سريرك.</figcaption></figure>'''},
]

def inline(s, en=False):
    s = E(s, quote=False)
    keep = []
    def link(m):
        txt, url = m[1], m[2]
        bold = txt.startswith('**') and txt.endswith('**')
        txt = txt.strip('*')
        if not en and not re.search(r'[\u0600-\u06FF]', txt): txt = f'<bdi dir="ltr">{txt}</bdi>'
        if bold: txt = f'<strong>{txt}</strong>'
        ext = '' if 'drwejdanalzahrani.com' in url else ' target="_blank" rel="noopener"'
        keep.append(f'<a href="{url.replace("https://drwejdanalzahrani.com/", "/")}"{ext}>{txt}</a>')
        return f'\x00{len(keep) - 1}\x00'
    s = re.sub(r'\[(.+?)\]\((.+?)\)', link, s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    if not en: s = re.sub(r'(?<![\w">])([A-Za-z][A-Za-z0-9 .+-]*[A-Za-z0-9])(?![^<]*>)', r'<bdi dir="ltr">\1</bdi>', s)
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m[1])], s)

def md(text, figure_after=None, figure='', en=False):
    L = (lambda x: inline(x, en))
    out, buf, lst = [], [], None
    def flush():
        nonlocal buf
        if buf: out.append('<p>' + '<br>'.join(L(x) for x in buf) + '</p>'); buf = []
    def close():
        nonlocal lst
        if lst: out.append(f'</{lst}>'); lst = None
    h1 = ''
    for line in text.splitlines():
        l = line.rstrip()
        if not l: flush(); close(); continue
        if l.startswith('# '): h1 = l[2:]; continue
        if l.startswith('### '):
            flush(); close(); out.append(f'<h3>{L(l[4:])}</h3>'); continue
        if l.startswith('## '):
            flush(); close()
            if figure_after and out and out[-1:] and getattr(md, '_pending', False): pass
            out.append(f'<h2>{L(l[3:])}</h2>')
            continue
        if l == '---': flush(); close(); out.append('<hr>'); continue
        m = re.match(r'^(\d+)\. (.*)', l)
        if l.startswith('- ') or m:
            flush(); kind = 'ol' if m else 'ul'
            if lst != kind: close(); out.append(f'<{kind}>'); lst = kind
            out.append(f'<li>{L(m[2] if m else l[2:])}</li>'); continue
        close(); buf.append(l)
    flush(); close()
    html_ = '\n'.join(out)
    if figure_after and figure:
        # place the figure at the end of the named section (before the next h2)
        k = html_.find(f'<h2>{L(figure_after)}</h2>')
        if k >= 0:
            n = html_.find('<h2>', k + 5)
            html_ = html_[:n] + figure + '\n' + html_[n:] if n > 0 else html_ + figure
    return h1, html_

def faqs(text):
    if '## أسئلة شائعة' not in text: return []
    part = text.split('## أسئلة شائعة', 1)[1].split('\n## ', 1)[0]
    return re.findall(r'\*\*(.+?)\*\*\n(.+)', part)

FIGURE = '''<figure class="ar-fig"><picture><source srcset="/assets/img/learn/seha-map.webp" type="image/webp"><img src="/assets/img/learn/seha-map.jpg" alt="مخطط يوضح كيف يربط مستشفى صحة الافتراضي المستشفيات بفرق القلب عن بعد" width="1520" height="920" loading="lazy" style="width:100%;height:auto;border-radius:22px"></picture>
<figcaption>المريض يبقى في منطقته، والخبرة تصل إليه.</figcaption></figure>'''

def title_html(h1):
    # main title, then the part after the colon as a calm second line (same words, layout only)
    if ':' in h1:
        a, b = h1.split(':', 1)
        return f'{E(a.strip())}<span class="ar-h1-sep">:</span><span class="ar-h1-sub">{E(b.strip())}</span>'
    return E(h1)

def page(it, site, v, name, beacon, shell):
    text = open(os.path.join(D, f'article_{it["id"]}.md'), encoding='utf-8').read()
    h1, body = md(text, it.get('figure_after'), it.get('figure', FIGURE))
    url = f'{site}/articles/{it["id"]}/'
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": it['title'], "description": it['desc'], "inLanguage": "ar",
           "datePublished": it['date'], "dateModified": it['date'], "mainEntityOfPage": url, "image": f'{site}/assets/img/learn/{it["og"]}.jpg',
           "author": {"@type": "Person", "name": "Dr. Wejdan Alzahrani", "alternateName": "د. وجدان الزهراني", "url": site + '/'},
           "publisher": {"@type": "Person", "name": "Dr. Wejdan Alzahrani", "url": site + '/'}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs(text)]}]
    ld = [x for x in ld if x["@type"] != "FAQPage" or x["mainEntity"]]
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    content = f'''<article class="ar-art"><p class="kicker"><a href="/#writing">حديث القلب</a></p><h1 class="ar-h1">{title_html(h1)}</h1><p class="ar-meta">د. وجدان الزهراني · <time datetime="{it['date']}">{it.get('date_txt', '26 ديسمبر 2026')}</time></p>
{body}</article>'''
    return clean_footer(shell(site, v, name, beacon, f'/articles/{it["id"]}/', f'{it["title"]} · {name}', it['desc'], it['og'], content, ('/#writing', 'حديث القلب'),
                 f'<link rel="stylesheet" href="/assets/css/learn.css?v={v}">{lds}' + (hreflang(site, it['id']) if it['id'] in EN else '')))

FIGURE_EN = '''<figure class="ar-fig"><picture><source srcset="/assets/img/learn/seha-map-en.webp" type="image/webp"><img src="/assets/img/learn/seha-map-en.jpg" alt="Diagram showing how Seha Virtual Hospital connects hospitals to heart teams remotely" width="1520" height="920" loading="lazy" style="width:100%;height:auto;border-radius:22px"></picture>
<figcaption>The patient stays in their region, and the expertise reaches them.</figcaption></figure>'''

def hreflang(site, i):
    return (f'<link rel="alternate" hreflang="ar" href="{site}/articles/{i}/"><link rel="alternate" hreflang="en" href="{site}/en/articles/{i}/">'
            f'<link rel="alternate" hreflang="x-default" href="{site}/articles/{i}/">')

def clean_footer(h):
    return h.replace('<span>الملخصات مستقلة وغير رسمية. شاركوها كاملة مع ذكر المصدر، بدون تعديل أو بيع.</span>', '')

def page_en(it, site, v, name_en, beacon, shell):
    e = EN[it['id']]
    text = open(os.path.join(D, f'article_{it["id"]}-en.md'), encoding='utf-8').read()
    h1, body = md(text, e['figure_after'], FIGURE_EN, en=True)
    url = f'{site}/en/articles/{it["id"]}/'
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": e['title'], "description": e['desc'], "inLanguage": "en",
          "datePublished": it['date'], "dateModified": it['date'], "mainEntityOfPage": url, "image": f'{site}/assets/img/learn/{e["og"]}.jpg',
          "author": {"@type": "Person", "name": "Dr. Wejdan Alzahrani", "url": site + '/en/'}, "publisher": {"@type": "Person", "name": "Dr. Wejdan Alzahrani", "url": site + '/en/'}}
    content = f'''<article class="ar-art"><p class="kicker"><a href="/en/#writing">From the Heart</a></p><h1 class="ar-h1">{title_html(h1)}</h1><p class="ar-meta">Dr. Wejdan Alzahrani · <time datetime="{it['date']}">{e['date_txt']}</time></p>
{body}</article>'''
    h = shell(site, v, name_en, beacon, f'/en/articles/{it["id"]}/', f'{e["title"]} · {name_en}', e['desc'], e['og'], content, ('/en/#writing', 'From the Heart'),
              f'<link rel="stylesheet" href="/assets/css/learn.css?v={v}">{hreflang(site, it["id"])}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    h = h.replace('<html lang="ar" dir="rtl">', '<html lang="en" dir="ltr">').replace('content="ar_SA"', 'content="en_US"').replace('انتقل إلى المحتوى', 'Skip to content')
    h = h.replace('<span class="mono" aria-hidden="true">و</span>', '<span class="mono" aria-hidden="true">W</span>').replace('<a class="brand" href="/">', '<a class="brand" href="/en/">')
    return clean_footer(h)

def cards():
    return ''.join(f'''<li><a class="co co-link" href="/learn/{i['id']}/"><span class="co-n" aria-hidden="true">✦</span>
<span class="co-m"><h2>{E(i['title'])}</h2><span class="co-about">{E(i['desc'])}</span></span>
<span class="co-go">اقرأ المقال <span aria-hidden="true">←</span></span></a></li>''' for i in ITEMS)
