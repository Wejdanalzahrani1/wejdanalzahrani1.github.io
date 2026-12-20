"""Build the Arabic media kit (A4 PDF) from content.py, in the brand identity.

python3 _build/mediakit.py  ->  files/Dr-Wejdan-Alzahrani-Media-Kit-AR.pdf
"""
import html, io, os, re, sys, asyncio
sys.path.insert(0, os.path.dirname(__file__))
import content as C
import qrcode, qrcode.image.svg

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
IMG = 'file://' + ROOT + '/assets/img/'
OUT = os.path.join(ROOT, 'files', 'Dr-Wejdan-Alzahrani-Media-Kit-AR.pdf')
E = lambda s: html.escape(str(s), quote=True)
t = C.T['ar']
P = C.PEOPLE
SITE = 'drwejdanalzahrani.com'


def strip_em(s):
    return re.sub(r'</?em>', '', s)


def em(s):
    return s.replace('<em>', '<em>').replace('</em>', '</em>')


def qr_svg(data):
    img = qrcode.make(data, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    buf = io.BytesIO(); img.save(buf)
    svg = buf.getvalue().decode()
    svg = re.sub(r'<\?xml[^>]*>', '', svg)
    return svg.replace('fill="#000000"', 'fill="#221A26"')


def ig(name, cls='', pos='center'):
    return f'<img class="{cls}" src="{IMG}{name}.jpg" style="object-position:{pos}" alt="">'


def head(kicker, h, n):
    return (f'<header class="ph"><span class="kick">{E(kicker)}</span><span class="pn">{n:02d}</span></header>'
            f'<h2>{h}</h2>')


def foot(dark=False):
    return (f'<footer class="pf"><span>د. وجدان الزهراني · الملف الإعلامي 2026</span>'
            f'<span dir="ltr">{SITE} · @drwejdanh</span></footer>')


pages = []

# 1 COVER ---------------------------------------------------------------
pages.append(f'''
<section class="page cover">
  <div class="cv-glow"></div>
  <svg class="cv-ecg" viewBox="0 0 800 120" preserveAspectRatio="none"><path d="M0 70 H250 l18 -38 22 76 20 -62 14 24 H520 l12 -22 16 40 14 -18 H800"/></svg>
  <div class="cv-top"><span class="mono">و</span><span>الملف الإعلامي · Media Kit 2026</span></div>
  <div class="cv-grid">
    <div class="cv-text">
      <p class="eyebrow">من جدة إلى Göteborg</p>
      <h1>د. وجدان<br>الزهراني</h1>
      <p class="latin" dir="ltr">Dr. Wejdan Alzahrani</p>
      <div class="roles">{''.join(f'<span>{E(r)}</span>' for r in t['hero']['roles'])}</div>
      <p class="cv-lead">من مقاعد كلية الطب في جدة إلى أقسام القلب في Göteborg..
      طبيبة سعودية أسّست أكاديمية درّبت 12,000 متدرب وهي طالبة، وتبني اليوم بالعلم والكلمة
      جسراً صحياً وثقافياً بين المملكة والسويد.</p>
    </div>
    <div class="cv-photo"><div class="arch">{ig('hero-sahlgrenska', pos='50% 20%')}</div>
      <div class="badge b1"><b>Sahlgrenska</b><small>التخصص في أمراض القلب</small></div>
      <div class="badge b2"><b>ESC 2026</b><small>نهائي هاكاثون الذكاء الاصطناعي</small></div>
    </div>
  </div>
  <div class="cv-stats"><div><b>12,000+</b><span>متدرب في أكاديميتها</span></div><div><b>160</b><span>دورة معتمدة</span></div><div><b>3</b><span>العربية والإنجليزية والسويدية</span></div><div><b>ESC 2026</b><span>نهائي هاكاثون الذكاء الاصطناعي</span></div></div>
  <div class="cv-bot"><span dir="ltr">{SITE}</span><span dir="ltr">@drwejdanh</span><span dir="ltr">{P['email']}</span></div>
</section>''')

# 2 ABOUT + NUMBERS -----------------------------------------------------
nums = ''.join(
    f'<div class="num"><b>{int(n):,}{p}</b><span>{E(l)}</span></div>' for n, p, l in t['nums'])
facts = ''.join(f'<li><i>{ic}</i><div><b>{E(h)}</b><span>{E(s)}</span></div></li>'
                for ic, h, s, *_ in t['about']['facts'])
pages.append(f'''
<section class="page light">
  {head('نبذة', 'طبيبة تؤمن أن <em>العلم والمبادرة</em> لغة يفهمها العالم', 2)}
  <div class="two">
    <div class="prose">
      <p class="lede">حين كانت طالبة في السنة الخامسة طب، لم تنتظر وجدان التخرّج لتبدأ.
      أطلقت مشروعاً صغيراً لخدمة زملائها، فكبر حتى صار أكاديمية بثلاثة فروع و12,000 متدرب.
      واليوم تحمل التجربة ذاتها إلى السويد: طبيبة في أحد أبرز مراكز القلب في السويد، وصوتاً سعودياً حاضراً في محافل الدبلوماسية والثقافة.</p>
      {''.join(f'<p>{E(p)}</p>' for p in t['about']['body'])}
    </div>
    <ul class="facts">{facts}</ul>
  </div>
  <blockquote><span>الرسالة</span>{E(t['about']['quote'])}</blockquote>
  <h3 class="sub">بالأرقام</h3>
  <div class="nums">{nums}</div>
  {foot()}
</section>''')

# 3 JOURNEY -------------------------------------------------------------
AR_MONTH = {'Nov': 'نوفمبر', 'Sep': 'سبتمبر', 'Aug': 'أغسطس'}
def when_ar(w):
    for k, v in AR_MONTH.items():
        w = w.replace(k, v)
    return w
items = ''.join(
    f'<li class="{"next" if len(it) > 3 else ""}"><time>{E(when_ar(it[0]))}</time><div><b>{E(it[1])}</b><p>{E(it[2])}</p></div></li>'
    for it in t['journey']['items'])
pages.append(f'''
<section class="page light">
  {head('المسيرة المهنية والتعليم', 'من مقاعد كلية الطب <em>إلى قلب السويد</em>', 3)}
  <ol class="tl">{items}</ol>
  <div class="langs"><b>اللغات</b><span>العربية</span><span dir="ltr">English</span><span dir="ltr">Svenska · C1</span></div>
  {foot()}
</section>''')

# 4 ACADEMY -------------------------------------------------------------
s = t['sma']
cards = ''.join(f'<div class="chipcard"><h4>{ic} {E(h)}</h4><div class="chips">' +
                ''.join(f'<span>{E(x)}</span>' for x in xs) + '</div></div>' for ic, h, xs in s['cards'])
pages.append(f'''
<section class="page plum">
  {head('ريادة الأعمال في الصحة', 'الأكاديمية الطبية السعودية <em>(SMA)</em>', 4)}
  <p class="intro">{E(s['intro'])}</p>
  <div class="pills">{''.join(f'<span><b>{E(a)}</b>{E(b)}</span>' for a, b in s['pills'])}</div>
  <div class="feats">
    <article class="feat">{ig('sehhati-sah-poster-2016', pos='50% 30%')}<div><span class="tag">{E(s['feat']['tag'])}</span><h4>{E(s['feat']['h'])}</h4><p>{E(s['feat']['p'])}</p><p>{E(s['feat']['p2'])}</p></div></article>
    <article class="feat">{ig('sma-sign-language-jazan')}<div><span class="tag">{E(s['feat2']['tag'])}</span><h4>{E(s['feat2']['h'])}</h4><p>{E(s['feat2']['p'])} {E(s['feat2']['p2'])}</p></div></article>
  </div>
  <div class="cards3">{cards}</div>
  {foot(True)}
</section>''')

# 5 INITIATIVES + COURSES -----------------------------------------------
pages.append(f'''
<section class="page light">
  {head('أثر في المجتمع', 'مبادرات وحملات <em>صحية</em>', 5)}
  <p class="intro">21 مبادرة وحملة توعوية نُفّذت بالشراكة مع وزارة الصحة وجهات حكومية وأهلية، من المراكز التجارية إلى دور الأيتام والمدن الرياضية.</p>
  <ul class="inits">{''.join(f'<li>{E(x)}</li>' for x in s['initiatives'])}</ul>
  <h3 class="sub">{E(s['courses_h'])}</h3>
  <ul class="courses">{''.join(f'<li>{E(x)}</li>' for x in s['courses'])}</ul>
  {foot()}
</section>''')

# 6 DIPLOMACY -----------------------------------------------------------
dp = t['diplomacy']
dcards = ''.join(
    f'<article class="dc">{ig(c["img"], pos="50% 25%")}<div><time>{E(c["when"])} {c.get("flags", "")}</time><h4>{E(c["h"])}</h4><p>{E(c["p"])}</p></div></article>'
    for c in dp['cards'][1:])
pages.append(f'''
<section class="page plum">
  {head('الدبلوماسية والتبادل الثقافي', 'حضور يمثّل <em>الطبيبة السعودية</em> في أوروبا', 6)}
  <p class="intro">{E(dp['intro'])}</p>
  <div class="dip">
    <article class="speech">{ig('speech-national-day-96-poster', pos='50% 30%')}
      <div><span class="tag">{E(dp['speech']['tag'])} 🇸🇦 🇸🇪</span><h4>كلمة بالسويدية في اليوم الوطني 96</h4>
      <p>قدّمت احتفال سفارة المملكة العربية السعودية باليوم الوطني 96 في ستوكهولم، وألقت كلمتها كاملة باللغة السويدية.</p>
      <a class="lnk" href="https://{SITE}/#diplomacy">شاهد الكلمة على الموقع ←</a></div></article>
    <div class="dcs">{dcards}</div>
  </div>
  <div class="more">{''.join(f'<div><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in dp['more'])}</div>
  {foot(True)}
</section>''')

# 7 HONORS --------------------------------------------------------------
def hcard(x):
    media = ig(x['img'], pos='50% 25%') if x.get('img') else f'<div class="ico">{x["ico"]}</div>'
    link = f'<a class="lnk" href="{x["link"][0]}">{E(x["link"][1])} ←</a>' if x.get('link') else ''
    return f'<article class="hc">{media}<div><time>{E(x["when"])}</time><h4>{E(x["h"])}</h4><p>{E(x["p"])}</p>{link}</div></article>'
pages.append(f'''
<section class="page light">
  {head('التكريمات والإنجازات', 'تقدير <em>يحكي المسيرة</em>', 7)}
  <div class="honors">{''.join(hcard(x) for x in t['honors']['items'])}</div>
  {foot()}
</section>''')

# 8 MEDIA ---------------------------------------------------------------
tv = ''.join(
    f'<a class="tv" href="https://www.youtube.com/watch?v={v["id"]}">{ig(v["cover"], pos="50% 25%")}<div><span class="tag">TV ▶</span><b>{E(v["title"])}</b><small>{E(v["sub"])}</small></div></a>'
    for v in t['videos'])
press = ''.join(
    f'<li><a href="{pr["url"]}" lang="{pr["lang"]}" dir="{"rtl" if pr["lang"] == "ar" else "ltr"}">{E(pr["title"])}</a><span>{E(pr["outlet"])} · {E(pr["by"])} · {E(pr["when"])}</span></li>'
    for pr in t['press'])
pubs = ''.join(
    f'<li><time>{y}</time><div dir="ltr"><b>{E(ti)}</b><span>{E(ci)}</span></div></li>' for y, ti, ci, _ in P['pubs'])
pages.append(f'''
<section class="page light">
  {head('الظهور الإعلامي والنشر العلمي', 'على الشاشة <em>وفي الصحافة</em>', 8)}
  <p class="intro">استضافت قناتان سعوديتان د. وجدان للحديث عن مشروعها في بداياته، وكتبت عنها الصحافة السعودية والسويدية.</p>
  <div class="tvs">{tv}</div>
  <h3 class="sub">كُتب عنها</h3>
  <ul class="press">{press}</ul>
  <h3 class="sub">أبحاث منشورة</h3>
  <ul class="pubs">{pubs}</ul>
  {foot()}
</section>''')

# 9 GALLERY -------------------------------------------------------------
gal = [('sahlgrenska-portrait', 'big', '50% 20%', 'في مستشفى Sahlgrenska الجامعي، Göteborg.'),
       ('sahlgrenska-monitor', '', '50% 30%', 'في قسم القلب، مستشفى Sahlgrenska الجامعي.'),
       ('sahlgrenska-echo', '', '50% 30%', 'أثناء فحص الإيكو للقلب.'),
       ('sahlgrenska-corridor', '', '50% 40%', 'في أروقة المستشفى.'),
       ('esc-hackathon-basel', '', '50% 30%', 'هاكاثون ESC، Basel، نوفمبر 2026.'),
       ('embassy-students-meeting', '', '100% 50%', 'لقاء الطلبة المبتعثين، سفارة المملكة في ستوكهولم.'),
       ('qatar-national-day-ambassador', '', '50% 25%', 'مع سعادة سفيرة دولة قطر، ديسمبر 2025.'),
       ('plus-diploma-2026', '', '50% 30%', 'تسلّم دبلوم برنامج PLUS، Göteborg، ديسمبر 2026.')]
pages.append(f'''
<section class="page dark">
  {head('معرض الصور', 'لحظات <em>من المسيرة</em>', 9)}
  <div class="gal">{''.join(f'<figure class="{c}">{ig(n, pos=p)}<figcaption>{E(cap)}</figcaption></figure>' for n, c, p, cap in gal)}</div>
  <p class="credit">صور مستشفى Sahlgrenska: تصوير Paul Björkman.</p>
  {foot(True)}
</section>''')

# 10 COLLAB + CONTACT ---------------------------------------------------
offers = [('🎤', 'محاضرات وجلسات حوارية', 'في صحة القلب والوقاية، وتجربة الطبيبة السعودية في أوروبا، وريادة الأعمال في الصحة. بالعربية والإنجليزية والسويدية.'),
          ('📺', 'تعاون إعلامي', 'لقاءات تلفزيونية وبودكاست وتغطيات للفعاليات، ومحتوى في الصحة ونمط الحياة وتطوير الذات.'),
          ('🤝', 'شراكات صحية وتعليمية', 'مبادرات تربط بين المملكة والسويد في التعليم الطبي والصحة الرقمية، بما يخدم مستهدفات رؤية 2030.'),
          ('🌍', 'التبادل الثقافي', 'المشاركة في الفعاليات الدبلوماسية والثقافية وتقديمها، وبناء جسور التواصل بين الثقافتين.')]
pages.append(f'''
<section class="page cover end">
  <div class="cv-glow"></div>
  {head('للتعاون والتواصل', 'لنصنع <em>أثراً معاً</em>', 10)}
  <div class="offers">{''.join(f'<div><i>{a}</i><b>{E(b)}</b><p>{E(c)}</p></div>' for a, b, c in offers)}</div>
  <div class="contact">
    <div class="qr">{qr_svg('https://' + SITE)}<small>امسح للموقع الرسمي</small></div>
    <ul>
      <li><span>البريد للتعاون الإعلامي</span><a dir="ltr" href="mailto:{P['email']}">{P['email']}</a></li>
      <li><span>الموقع الرسمي</span><a dir="ltr" href="https://{SITE}">{SITE}</a></li>
      <li><span>إنستقرام · X · لينكدإن</span><a dir="ltr" href="{P['links']['ig']}">@drwejdanh</a></li>
    </ul>
  </div>
  <p class="sign">د. وجدان الزهراني · <span dir="ltr">Dr. Wejdan Alzahrani</span></p>
</section>''')

CSS = open(os.path.join(os.path.dirname(__file__), 'mediakit.css'), encoding='utf8').read()
DOC = f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>الملف الإعلامي · د. وجدان الزهراني</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600;700;800&family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=block" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>'''

HTML_OUT = os.path.join(os.environ.get('MK_TMP', '/tmp'), 'mediakit.html')
open(HTML_OUT, 'w', encoding='utf8').write(DOC)


import subprocess
r = subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mediakit_render.js'), HTML_OUT, OUT,
                    os.environ.get('MK_TMP', '/tmp') if '--shots' in sys.argv else ''], capture_output=True, text=True)
print(r.stdout.strip())
if r.returncode:
    print(r.stderr[-2000:])
print('wrote', OUT, os.path.getsize(OUT) // 1024, 'KB')
