"""The course summaries library «اشتغل بذكاء» / Work Smart: section on both home pages + /learn/.
Add a course = add one dict to ITEMS (in course order), put the PDF in files/learn/ and the cover
(.jpg + .webp, 480 px wide) in assets/img/learn/, then run build.py."""
import html
E = html.escape
NAME, NAME_EN = 'اشتغل بذكاء', 'Work Smart'
KICKER = 'ملخصات الدورات'
DL = 'لتحميل ملخصات الدورات PDF مجانًا'
INTRO = 'دورات في الذكاء الاصطناعي، ملخصة بالعربي وبالصور، بطريقة سهلة ومبسطة.'
ITEMS = [
    {'id': 'claude-101', 'title': 'Claude 101',
     'about': 'دورة للمبتدئين تعلمك أساسيات Claude، مساعد الذكاء الاصطناعي، وكيف تستخدمه في شغلك اليومي.',
     'covers': ['كتابة الطلب', 'المشاريع', 'المخرجات', 'المهارات', 'ربط الأدوات', 'البحث العميق'],
     'pdf': 'claude-101-ar.pdf', 'pdf_meta': '13 محاضرة في 17 صفحة', 'wh': (480, 678),
     'start': 'https://academy.claude.com/courses/claude-101/what-is-claude', 'og': 'og-claude-101',
     'badge': ('https://academy.claude.com/verify/73aa4cfa4d4f77f7c18915e64d9a9ca4', '22 ديسمبر 2026')},
]
I_DL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11m0 0 4.5-4.5M12 15l-4.5-4.5M5 20h14"/></svg>'
I_AW = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="5.5"/><path d="m9 13.8-1.5 7.2 4.5-2.4 4.5 2.4-1.5-7.2"/><path d="m10 9 1.4 1.4L14.2 7.6"/></svg>'

def course(n, it):
    w, h = it['wh']
    return f'''<li class="co" id="{it['id']}">
<div class="co-head"><span class="co-n" aria-hidden="true">{n}</span><div><h2 dir="auto">{E(it['title'])}</h2><p class="co-about">{E(it['about'])}</p>
<p class="co-cov"><b>تغطي:</b> {E('، '.join(it['covers']))}</p></div></div>
<div class="co-boxes">
<a class="co-box co-pdf" href="/files/learn/{it['pdf']}" download><picture><source srcset="/assets/img/learn/{it['id']}.webp" type="image/webp"><img src="/assets/img/learn/{it['id']}.jpg" alt="" width="{w}" height="{h}"></picture>
<span class="co-t"><b>ملخص الدورة</b><small>{E(it['pdf_meta'])}، بالعربي</small><span class="co-go">{I_DL}تحميل PDF مجانًا</span></span></a>
<a class="co-box co-cert" href="{E(it['start'])}" target="_blank" rel="noopener"><i>{I_AW}</i>
<span class="co-t"><b>الدورة كاملة والشهادة</b><small>ادرسها مجانًا في Claude Academy بالإنجليزي، وبعد اجتياز الاختبار تاخذ شارة إتمام</small><span class="co-go">ابدأ من أول درس <span aria-hidden="true">←</span></span></span></a>
</div>
<p class="co-view"><a href="/files/learn/{it['pdf']}" target="_blank" rel="noopener">تصفح الملخص بدون تحميل</a></p></li>'''

def badges():
    """Her Claude Academy completion badges; one is added per finished course ('badge' in ITEMS)."""
    got = [i for i in ITEMS if i.get('badge')]
    if not got: return ''
    return ('<section class="bd" aria-labelledby="bd-h"><div class="bd-t"><h2 id="bd-h">أتعلمها أول، وبعدين ألخصها لكم</h2>'
            '<p>شاراتي من Claude Academy، اضغط على الشارة للتحقق منها</p></div><ul>' + ''.join(
            f'<li><a href="{E(i["badge"][0])}" target="_blank" rel="noopener"><i>{I_AW}</i><span><b dir="ltr">{E(i["title"])}</b><small>شارة إتمام · {E(i["badge"][1])}</small></span></a></li>'
            for i in got) + '</ul></section>')

def home_section(lang):
    ar = lang == 'ar'
    kick, name, intro, btn = ((KICKER, NAME, INTRO, 'شوف الدورات') if ar else
        ('Course summaries', NAME_EN, 'AI courses, summarised in simple, illustrated Arabic guides. Free to download.', 'See the courses (in Arabic)'))
    chips = ''.join(f'<li><span aria-hidden="true">{n}</span><bdi>{E(i["title"])}</bdi></li>' for n, i in enumerate(ITEMS, 1))
    return f'''
<section class="sec" id="learn" aria-labelledby="lr-h">
 <div class="wrap">
  <p class="kicker rv">{kick}</p>
  <h2 id="lr-h" class="rv"><em>{name}</em></h2>
  <p class="intro rv">{intro}</p>
  <ul class="lr-chips rv">{chips}</ul>
  <p class="rv" style="margin:28px 0 0"><a class="btn btn-p" href="/learn/">{btn} <span aria-hidden="true">{'←' if ar else '→'}</span></a></p>
 </div>
</section>'''

def learn_page(site, v, name, beacon):
    title = f'{NAME} | {NAME_EN} · {name}'
    og = f'{site}/assets/img/learn/{ITEMS[-1]["og"]}.jpg'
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
<header class="top solid lr-top"><div class="wrap"><a class="brand" href="/"><span class="mono" aria-hidden="true">و</span><span>{E(name)}</span></a><a class="lr-home" href="/">الصفحة الرئيسية</a></div></header>
<main id="main" class="sec-light lr-page"><div class="wrap">
<p class="kicker">{KICKER}</p>
<h1><em>{NAME}</em><span lang="en" dir="ltr">{NAME_EN}</span></h1><p class="lr-dl">{I_DL}{DL}</p><p class="ab-lead">{INTRO}</p>
{badges()}
<ol class="co-list">{''.join(course(n, i) for n, i in enumerate(ITEMS, 1))}</ol>
<p class="lr-soon">الدورة القادمة قريبًا</p>
</div></main>
<footer><div class="wrap"><span>© 2026 {E(name)}</span><span>الملخصات مستقلة وغير رسمية. شاركوها كاملة مع ذكر المصدر، بدون تعديل أو بيع.</span></div></footer>
{beacon}</body></html>
'''
