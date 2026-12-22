"""The summaries library: section on the Arabic home page + /learn/.
Add a summary = add one dict to ITEMS (newest first), put the PDF in files/learn/ and the cover
(.jpg + .webp, 480 px wide) in assets/img/learn/, then run build.py. Rename the section in NAME."""
import html
E = html.escape
NAME = 'الزبدة'
KICKER = 'ملخصاتي'
INTRO = 'أشياء أتعلمها وألخصها لكم بالعربي: مختصرة، مبسطة، وبالصور.'
ITEMS = [
    {'id': 'claude-101', 'title': 'Claude 101', 'topic': 'الذكاء الاصطناعي', 'date': 'ديسمبر 2026',
     'desc': 'أهم أدوات Claude في ملف واحد: وش تسوي كل أداة، وين تلقونها، ومتى تفيدكم.',
     'facts': ['13 محاضرة', '17 صفحة', 'PDF مجاني'], 'pdf': 'claude-101-ar.pdf', 'wh': (480, 678),
     'source': ('الدورة الأصلية في Claude Academy', 'https://academy.claude.com/courses/claude-101'),
     'og': 'og-claude-101'},
]

def card(it, home=False):
    w, h = it['wh']; pdf = f'/files/learn/{it["pdf"]}'
    tag = 'h3' if home else 'h2'
    src = '' if home else f'<p class="lr-src">المصدر: <a href="{E(it["source"][1])}" target="_blank" rel="noopener">{E(it["source"][0])}</a>. الملف ملخص مستقل غير رسمي.</p>'
    return f'''<article class="lr" id="{'' if not home else 'home-'}{it['id']}">
<a class="lr-cover" href="{pdf}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><picture><source srcset="/assets/img/learn/{it['id']}.webp" type="image/webp"><img src="/assets/img/learn/{it['id']}.jpg" alt="" width="{w}" height="{h}" loading="{'lazy' if home else 'eager'}"></picture></a>
<div><p class="lr-meta">{E(it['topic'])} · {E(it['date'])}</p><{tag}>{E(it['title'])}</{tag}><p>{E(it['desc'])}</p>
<div class="lr-facts">{''.join(f'<span>{E(x)}</span>' for x in it['facts'])}</div>
<div class="lr-act"><a class="btn btn-p" href="{pdf}" target="_blank" rel="noopener">اقرأ الملخص</a><a class="btn btn-g" href="{pdf}" download>تنزيل الملف</a></div>{src}</div></article>'''

def home_section():
    return f'''
<section class="sec" id="learn" aria-labelledby="lr-h">
 <div class="wrap">
  <p class="kicker rv">{KICKER}</p>
  <h2 id="lr-h" class="rv"><em>{NAME}</em></h2>
  <p class="intro rv">{INTRO}</p>
  <div class="lr-list rv">{card(ITEMS[0], True)}</div>
  <p class="lr-all rv"><a href="/learn/">كل الملخصات <span aria-hidden="true">←</span></a></p>
 </div>
</section>'''

def learn_page(site, v, name, beacon):
    title = f'{NAME}: ملخصات عربية بالصور · {name}'
    og = f'{site}/assets/img/learn/{ITEMS[0]["og"]}.jpg'
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(INTRO)}"><meta name="author" content="{E(name)}">
<link rel="canonical" href="{site}/learn/"><meta name="theme-color" content="#221A26">
<meta property="og:type" content="website"><meta property="og:site_name" content="{E(name)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(INTRO)}">
<meta property="og:url" content="{site}/learn/"><meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="675"><meta property="og:locale" content="ar_SA">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@drwejdanh"><meta name="twitter:creator" content="@drwejdanh">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/css/site.css?v={v}"></head>
<body><a class="skip" href="#main">انتقل إلى المحتوى</a>
<header class="top solid"><div class="wrap"><a class="brand" href="/"><span class="mono" aria-hidden="true">و</span><span>{E(name)}</span></a><a class="lr-home" href="/">الصفحة الرئيسية</a></div></header>
<main id="main" class="lr-page"><div class="wrap">
<p class="kicker">{KICKER}</p><h1><em>{NAME}</em></h1><p class="intro">{INTRO}</p>
<div class="lr-list">{''.join(card(i) for i in ITEMS)}</div>
<p class="lr-soon">الملخص القادم قريبًا</p>
</div></main>
<footer><div class="wrap"><span>© 2026 {E(name)}</span><span>شاركوا الملفات كاملة مع ذكر المصدر، بدون تعديل أو بيع</span></div></footer>
{beacon}</body></html>
'''
