"""Build the media kit (A4 PDF) from content.py, in the brand identity.

python3 _build/mediakit.py        ->  files/Dr-Wejdan-Alzahrani-Media-Kit-AR.pdf
python3 _build/mediakit.py --en   ->  files/Dr-Wejdan-Alzahrani-Media-Kit-EN.pdf
add --shots to also write page screenshots to $MK_TMP
"""
import html, io, os, re, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C
import qrcode, qrcode.image.svg
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py'), encoding='utf8').read()
_ns = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')}
exec(_src[:_src.index('import json as _json')], _ns)
ICON, FACT_ICON, DEPT_ICON, DEPT_KEYS = _ns['ICON'], _ns['FACT_ICON'], _ns['DEPT_ICON'], _ns['DEPT_KEYS']
OFFER_IC = ['<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0"/><path class="ac" d="M12 17.5V21M9 21h6"/></svg>',
 '<svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="12" rx="2"/><path class="ac" d="m10 9.5 4.5 2.5-4.5 2.5z"/><path d="M8 21h8"/></svg>',
 '<svg viewBox="0 0 24 24"><path d="M3 11.5 7 8l3 1.5L13 7l4 1 4 3.5"/><path d="m7 8 5.5 6.5a1.4 1.4 0 0 0 2-2"/><path class="ac" d="m10.5 16.5 1.5 1.5a1.4 1.4 0 0 0 2-2M13 13l2.5 2.5a1.4 1.4 0 0 0 2-2L15 11"/></svg>',
 None]
PIN = '<svg viewBox="0 0 24 24"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle class="ac" cx="12" cy="10" r="2.3"/></svg>'
OFFER_IC[3] = FACT_ICON['globe']
BADGE_IC = {'b1': FACT_ICON['hosp'], 'b2': '<svg viewBox="0 0 24 24"><circle cx="12" cy="9" r="5.5"/><path class="ac" d="M8.8 13.6 7.5 21l4.5-2.4 4.5 2.4-1.3-7.4"/></svg>'}

LANG = 'en' if '--en' in sys.argv else 'ar'
RTL = LANG == 'ar'
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
IMG = 'file://' + ROOT + '/assets/img/'
OUT = os.path.join(ROOT, 'files', f'Dr-Wejdan-Alzahrani-Media-Kit-{LANG.upper()}.pdf')
E = lambda s: html.escape(str(s), quote=True)
t = C.T[LANG]
P = C.PEOPLE
SITE = 'drwejdanalzahrani.com'
ARROW = '←' if RTL else '→'

# Text that exists only in the media kit (everything else comes from content.py)
L = {
 'ar': dict(
   kit='الملف الإعلامي · Media Kit 2026', foot='د. وجدان الزهراني · الملف الإعلامي 2026',
   eyebrow='من جدة إلى Göteborg', h1='د. وجدان<br>الزهراني', alt_name='Dr. Wejdan Alzahrani', alt_dir='ltr',
   lead='من مقاعد كلية الطب في جدة إلى أقسام القلب في Göteborg.. طبيبة سعودية أسّست أكاديمية درّبت 12,000 متدرب وهي طالبة، وتبني اليوم بالعلم والكلمة جسراً صحياً وثقافياً بين المملكة والسويد.',
   b1='التخصص في أمراض القلب', b2='نهائي هاكاثون الذكاء الاصطناعي',
   stats=[('12,000+', 'متدرب في أكاديميتها'), ('160', 'دورة معتمدة'), ('3', 'العربية والإنجليزية والسويدية'), ('ESC 2026', 'نهائي هاكاثون الذكاء الاصطناعي')],
   lede='حين كانت طالبة في السنة الخامسة طب، لم تنتظر وجدان التخرّج لتبدأ. أطلقت مشروعاً صغيراً لخدمة زملائها، فكبر حتى صار أكاديمية بثلاثة فروع و12,000 متدرب. واليوم تحمل التجربة ذاتها إلى السويد: طبيبة في أحد أبرز مراكز القلب في السويد، وصوتاً سعودياً حاضراً في محافل الدبلوماسية والثقافة.',
   mission='الرسالة', numbers='بالأرقام',
   journey_k='المسيرة المهنية والتعليم', langs='اللغات', langs_list=['العربية، الإنجليزية، السويدية (C1)'],
   init_k='أثر في المجتمع', init_h='مبادرات وحملات <em>صحية</em>',
   init_p='21 مبادرة وحملة توعوية نُفّذت بالشراكة مع وزارة الصحة وجهات حكومية وأهلية، من المراكز التجارية إلى دور الأيتام والمدن الرياضية.',
   speech_h='كلمة بالسويدية في اليوم الوطني 96',
   speech_p='قدّمت احتفال سفارة المملكة العربية السعودية باليوم الوطني 96 في ستوكهولم، وألقت كلمتها كاملة باللغة السويدية.',
   speech_link='شاهد الكلمة على الموقع',
   media_k='الظهور الإعلامي والنشر العلمي', media_h='على الشاشة <em>وفي الصحافة</em>',
   media_p='استضافت قناتان سعوديتان د. وجدان للحديث عن مشروعها في بداياته، وكتبت عنها الصحافة السعودية والسويدية.',
   gal_k='معرض الصور', gal_h='لحظات <em>من المسيرة</em>', credit='صور مستشفى Sahlgrenska: تصوير Paul Björkman.',
   gal=['في مستشفى Sahlgrenska الجامعي، Göteborg.', 'في قسم القلب، مستشفى Sahlgrenska الجامعي.', 'أثناء فحص الإيكو للقلب.',
        'في أروقة المستشفى.', 'هاكاثون ESC، Basel، نوفمبر 2026.', 'لقاء الطلبة المبتعثين، سفارة المملكة في ستوكهولم.',
        'مع سعادة سفيرة دولة قطر، ديسمبر 2025.', 'تسلّم دبلوم برنامج PLUS، Göteborg، ديسمبر 2026.'],
   end_k='للتعاون والتواصل', end_h='لنصنع <em>أثراً معاً</em>',
   offers=[('🎤', 'محاضرات وجلسات حوارية', 'في صحة القلب والوقاية، وتجربة الطبيبة السعودية في أوروبا، وريادة الأعمال في الصحة. بالعربية والإنجليزية والسويدية.'),
           ('📺', 'تعاون إعلامي', 'لقاءات تلفزيونية وبودكاست وتغطيات للفعاليات، ومحتوى في الصحة ونمط الحياة وتطوير الذات.'),
           ('🤝', 'شراكات صحية وتعليمية', 'مبادرات تربط بين المملكة والسويد في التعليم الطبي والصحة الرقمية، بما يخدم مستهدفات رؤية 2030.'),
           ('🌍', 'التبادل الثقافي', 'المشاركة في الفعاليات الدبلوماسية والثقافية وتقديمها، وبناء جسور التواصل بين الثقافتين.')],
   scan='امسح للموقع الرسمي', c_mail='البريد للتعاون الإعلامي', c_site='الموقع الرسمي', c_social='لينكدإن · X · إنستقرام',
   sign='د. وجدان الزهراني · <span dir="ltr">Dr. Wejdan Alzahrani</span>', title='الملف الإعلامي · د. وجدان الزهراني',
   months={'Nov': 'نوفمبر', 'Sep': 'سبتمبر', 'Aug': 'أغسطس'}),
 'en': dict(
   kit='Media Kit 2026 · الملف الإعلامي', foot='Dr. Wejdan Alzahrani · Media Kit 2026',
   eyebrow='From Jeddah to Gothenburg', h1='Dr. Wejdan<br>Alzahrani', alt_name='د. وجدان الزهراني', alt_dir='rtl',
   lead='From medical school in Jeddah to the cardiology wards of Gothenburg. A Saudi physician who, as a student, founded an academy that trained 12,000 people, and who today builds a health and cultural bridge between Saudi Arabia and Sweden.',
   b1='Cardiology training', b2='AI hackathon finalist',
   stats=[('12,000+', 'trainees at her academy'), ('160', 'accredited courses'), ('3', 'Arabic, English and Swedish'), ('ESC 2026', 'AI hackathon finalist')],
   lede='As a fifth-year medical student, Wejdan did not wait for graduation to begin. She launched a small project to help her classmates, and it grew into an academy with three branches and 12,000 trainees. Today she brings the same drive to Sweden: a physician at one of the country’s leading heart centres, and a Saudi voice present in diplomatic and cultural circles.',
   mission='Mission', numbers='By the numbers',
   journey_k='Career & education', langs='Languages', langs_list=['Arabic, English, Swedish (C1)'],
   init_k='Community impact', init_h='Health initiatives <em>and campaigns</em>',
   init_p='21 initiatives and awareness campaigns delivered with the Saudi Ministry of Health and public and private partners, from shopping malls to orphanages and sports cities.',
   speech_h='A Swedish address on National Day 96',
   speech_p='Hosted the Royal Embassy of Saudi Arabia’s 96th National Day reception in Stockholm and delivered her full address in Swedish.',
   speech_link='Watch the address on the website',
   media_k='Media & publications', media_h='On screen <em>and in print</em>',
   media_p='Two Saudi TV channels hosted Dr. Wejdan to talk about her project in its early days, and the Saudi and Swedish press have written about her.',
   gal_k='Gallery', gal_h='Moments <em>along the way</em>', credit='Sahlgrenska photos: Paul Björkman.',
   gal=['At Sahlgrenska University Hospital, Gothenburg.', 'In cardiology, Sahlgrenska University Hospital.', 'During a cardiac ultrasound.',
        'On the wards.', 'ESC hackathon, Basel, November 2026.', 'Saudi students meeting, Royal Embassy in Stockholm.',
        'With the Ambassador of Qatar, December 2025.', 'Receiving her PLUS program diploma, Gothenburg, December 2026.'],
   end_k='Work with me', end_h='Let’s create <em>impact together</em>',
   offers=[('🎤', 'Talks & panels', 'On heart health and prevention, the journey of a Saudi woman physician in Europe, and health entrepreneurship. In Arabic, English or Swedish.'),
           ('📺', 'Media collaborations', 'TV interviews, podcasts and event coverage, plus content on health, lifestyle and self-development.'),
           ('🤝', 'Health & education partnerships', 'Initiatives connecting Saudi Arabia and Sweden in medical education and digital health, in support of Vision 2030.'),
           ('🌍', 'Cultural exchange', 'Taking part in and hosting diplomatic and cultural events, and building bridges between the two cultures.')],
   scan='Scan for the official website', c_mail='Media & collaboration email', c_site='Official website', c_social='LinkedIn · X · Instagram',
   sign='Dr. Wejdan Alzahrani · <span dir="rtl">د. وجدان الزهراني</span>', title='Media Kit · Dr. Wejdan Alzahrani',
   months={}),
}[LANG]


def qr_svg(data):
    img = qrcode.make(data, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    buf = io.BytesIO(); img.save(buf)
    svg = re.sub(r'<\?xml[^>]*>', '', buf.getvalue().decode())
    return svg.replace('fill="#000000"', 'fill="#221A26"')


def ig(name, pos='center'):
    return f'<img src="{IMG}{name}.jpg" style="object-position:{pos}" alt="">'


def _grad_em(h, dark):
    _a, _b = ((0xB9, 0xA2, 0xE6), (0xFF, 0xAB, 0x8A)) if dark else ((0x4A, 0x35, 0x50), (0xC4, 0x6F, 0x52))  # same as site.css
    stops = [_a, tuple((x + y) / 2 for x, y in zip(_a, _b)), _b]
    def mix(t_):
        seg = 0 if t_ <= .5 else 1
        u = t_ * 2 - seg
        a, b = stops[seg], stops[seg + 1]
        return '#%02x%02x%02x' % tuple(round(a[k] + (b[k] - a[k]) * u) for k in range(3))
    def rep(m):
        txt = html.unescape(m.group(1))
        n = max(len(txt) - 1, 1)
        out = []
        for i, ch in enumerate(txt):
            t_ = i / n
            t_ = 1 - t_ if RTL else t_
            c = mix(t_)
            out.append(ch if ch == ' ' else f'<span style="color:{c}">{E(ch)}</span>')
        return '<em class="g">' + ''.join(out) + '</em>'
    return re.sub(r'<em>(.*?)</em>', rep, h)


def head(kicker, h, n, dark=None):
    return (f'<header class="ph"><span class="kick">{E(kicker)}</span><span class="pn">{n:02d}</span></header>'
            f'<h2>{_grad_em(h, dark)}</h2>')


def foot():
    return f'<footer class="pf"><span>{E(L["foot"])}</span><span dir="ltr">{SITE} · @drwejdanh</span></footer>'


def when(w):
    for k, v in L['months'].items():
        w = w.replace(k, v)
    return w


pages = []

# 1 COVER
pages.append(f'''
<section class="page cover">
  <div class="cv-glow"></div>
  <svg class="cv-ecg" viewBox="0 0 800 120" preserveAspectRatio="none"><path d="M0 70 H250 l18 -38 22 76 20 -62 14 24 H520 l12 -22 16 40 14 -18 H800"/></svg>
  <div class="cv-top"><span class="mono">{E(t['mono'])}</span><span>{E(L['kit'])}</span></div>
  <div class="cv-grid">
    <div class="cv-text">
      <p class="eyebrow"><i class="dot"></i>{E(L['eyebrow'])}</p>
      <h1>{L['h1']}</h1>
      <p class="latin" dir="{L['alt_dir']}">{E(L['alt_name'])}</p>
      <div class="roles">{''.join(f'<span>{E(r)}</span>' for r in t['hero']['roles'])}</div>
      <p class="cv-lead">{E(L['lead'])}</p>
    </div>
    <div class="cv-photo"><div class="arch">{ig('hero-sahlgrenska', '50% 20%')}</div>
      <div class="badge b1"><span class="bi">{BADGE_IC['b1']}</span><span><b>Sahlgrenska</b><small>{E(L['b1'])}</small></span></div>
      <div class="badge b2"><span class="bi">{BADGE_IC['b2']}</span><span><b>ESC 2026</b><small>{E(L['b2'])}</small></span></div>
    </div>
  </div>
  <div class="cv-stats">{''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in L['stats'])}</div>
  <div class="cv-bot"><span dir="ltr">{SITE}</span><span dir="ltr">@drwejdanh</span><span dir="ltr">{P['email']}</span></div>
</section>''')

# 2 ABOUT + NUMBERS
nums = ''.join(f'<div class="num"><b>{int(n):,}{p}</b><span>{E(l)}</span></div>' for n, p, l in t['nums'])
facts = ''.join(f'<li><i class="fi">{FACT_ICON.get(ic, "")}</i><div><b>{E(h)}</b><span>{E(s)}</span>' + (f'<span class="ltxt">{E(("، " if RTL else ", ").join(r[0]))}</span>' if r else '') + '</div></li>' for ic, h, s, *r in t['about']['facts'])
pages.append(f'''
<section class="page light">
  {head(t['about']['kicker'], t['about']['h'], 2)}
  <div class="two">
    <div class="prose"><p class="lede">{E(L['lede'])}</p><p class="lead">{E(t['about']['lead'])}</p>
      <dl class="pts">{''.join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in t['about']['points'])}</dl></div>
    <ul class="facts">{facts}</ul>
  </div>
  <blockquote><i class="q">“</i><span>{E(L['mission'])}</span>{E(t['about']['quote'])}</blockquote>
  <h3 class="sub">{E(L['numbers'])}</h3>
  <div class="nums">{nums}</div>
  {foot()}
</section>''')

# 3 JOURNEY
items = ''.join(
    f'<li class="{"next" if len(it) > 3 else ""}"><time>{E(when(it[0]))}</time><div><b>{E(it[1])}</b><p>{E(it[2])}</p></div></li>'
    for it in t['journey']['items'])
pages.append(f'''
<section class="page dark">
  {head(L['journey_k'], t['journey']['h'], 3, True)}
  <ol class="tl">{items}</ol>
  <div class="langs"><b>{E(L['langs'])}</b>{''.join(f'<span>{E(x)}</span>' for x in L['langs_list'])}</div>
  {foot()}
</section>''')

# 4 ACADEMY
s = t['sma']
(_, h1, br), (_, h2, dp_), (_, h3, pt) = s['cards']
cards = (f'<div class="chipcard"><h4><span class="no">01</span>{E(h1)}</h4><ul class="brs">' + ''.join(f'<li><i class="fi">{DEPT_ICON["remote"] if i == len(br)-1 else PIN}</i>{E(x)}</li>' for i, x in enumerate(br)) + '</ul></div>'
       + f'<div class="chipcard"><h4><span class="no">02</span>{E(h2)}</h4><div class="depts">' + ''.join(f'<div><i class="fi">{DEPT_ICON[k]}</i><span>{E(x)}</span></div>' for k, x in zip(DEPT_KEYS, dp_)) + '</div></div>'
       + f'<div class="chipcard wide"><h4><span class="no">03</span>{E(h3)}</h4><div class="chips">' + ''.join(f'<span>{E(x)}</span>' for x in pt) + '</div></div>')
pages.append(f'''
<section class="page plum">
  {head(s['kicker'], s['h'], 4, True)}
  <p class="intro">{E(s['intro'])}</p>
  <div class="pills">{''.join(f'<span><b>{E(a)}</b>{E(b)}</span>' for a, b in s['pills'])}</div>
  <div class="feats">
    <article class="feat">{ig('sehhati-sah-poster-2016', '50% 30%')}<div><span class="tag">{E(s['feat']['tag'])}</span><h4>{E(s['feat']['h'])}</h4><p>{E(s['feat']['p'])}</p><p>{E(s['feat']['p2'])}</p></div></article>
    <article class="feat">{ig('sma-sign-language-jazan')}<div><span class="tag">{E(s['feat2']['tag'])}</span><h4>{E(s['feat2']['h'])}</h4><p>{E(s['feat2']['p'])} {E(s['feat2']['p2'])}</p></div></article>
  </div>
  <div class="cards3">{cards}</div>
  {foot()}
</section>''')

# 5 INITIATIVES + COURSES
pages.append(f'''
<section class="page light">
  {head(L['init_k'], L['init_h'], 5)}
  <p class="intro">{E(L['init_p'])}</p>
  <ul class="inits">{''.join(f'<li>{E(x)}</li>' for x in s['initiatives'])}</ul>
  <h3 class="sub">{E(s['courses_h'])}</h3>
  <p class="cintro">{E(s['courses_p'])}</p>
  <ol class="courses">{''.join(f'<li><span>{E(x)}</span></li>' for x in s['courses'])}</ol>
  {foot()}
</section>''')

# 6 DIPLOMACY
FLAGS = {'🇸🇪': 'se', '🇦🇪': 'ae', '🇶🇦': 'qa'}
def flagbg(f):
    if f in FLAGS:
        return f' class="fl" style="--fl:url({IMG}flags/fill/{FLAGS[f]}.svg)"'
    if f == '🇸🇦 🇸🇪':
        return f' class="fl fl2" style="--fl:url({IMG}flags/fill/se.svg);--fl2:url({IMG}flags/fill/sa.svg)"'
    return ''

dp = t['diplomacy']
dcards = ''.join(
    f'<article class="dc">{ig(c["img"], "50% 25%")}<div{flagbg(c.get("flags"))}><time>{E(c["when"])}</time><h4>{E(c["h"])}</h4><p>{E(c["p"])}</p></div></article>'
    for c in dp['cards'][1:] if c['img'] != 'qatar-national-day-2025')
pages.append(f'''
<section class="page plum">
  {head(dp['kicker'], dp['h'], 6, True)}
  <p class="intro">{E(dp['intro'])}</p>
  <div class="dip">
    <article class="speech">{ig('speech-national-day-96-poster', '50% 30%')}
      <div class="sp-glow"><span class="tag">{E(dp['speech']['tag'])}</span><h4>{E(L['speech_h'])}</h4>
      <p>{E(L['speech_p'])}</p>
      <a class="lnk" href="https://{SITE}/{'' if RTL else 'en/'}#diplomacy">{E(L['speech_link'])} {ARROW}</a></div></article>
    <div class="dcs">{dcards}</div>
  </div>
  <div class="more">{''.join(f'<div><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in [(f"{c['h']} · {c['when'].split(' · ')[0]}", c['p']) for c in dp['cards'] if c['img'] == 'qatar-national-day-2025'] + list(dp['more']))}</div>
  {foot()}
</section>''')

# 7 HONORS
def hcard(x):
    media = ig(x['img'], '50% 25%') if x.get('img') else (f'<div class="ico ico-flag" style="--fl:url({IMG}flags/fill/{FLAGS[x["ico"]]}.svg)"></div>' if x['ico'] in FLAGS else f'<div class="ico">{x["ico"]}</div>')
    link = f'<a class="lnk" href="{x["link"][0]}">{E(x["link"][1])} {ARROW}</a>' if x.get('link') else ''
    return f'<article class="hc">{media}<div><time>{E(x["when"])}</time><h4>{E(x["h"])}</h4><p>{E(x["p"])}</p>{link}</div></article>'
pages.append(f'''
<section class="page light">
  {head(t['honors']['kicker'], t['honors']['h'], 7)}
  <div class="honors">{''.join(hcard(x) for x in t['honors']['items'])}</div>
  {foot()}
</section>''')

# 8 MEDIA
tv = ''.join(
    f'<a class="tv" href="https://www.youtube.com/watch?v={v["id"]}">{ig(v["cover"], "50% 25%")}<div><span class="tag">TV ▶</span><b>{E(v["title"])}</b><small>{E(v["sub"])}</small></div></a>'
    for v in t['videos'])
press = ''.join(
    f'<li><a href="{pr["url"]}" dir="{"rtl" if re.search(r"[\u0600-\u06FF]", pr["title"]) else "ltr"}">{E(pr["title"])}</a><span>{E(pr["outlet"])} · {E(pr["by"])} · {E(pr["when"])}</span></li>'
    for pr in t['press'])
pubs = ''.join(f'<li><time>{y}</time><div dir="ltr"><b>{E(ti)}</b><span>{E(ci)}</span></div></li>' for y, ti, ci, _ in P['pubs'])
pages.append(f'''
<section class="page light">
  {head(L['media_k'], L['media_h'], 8)}
  <p class="intro">{E(L['media_p'])}</p>
  <div class="tvs">{tv}</div>
  <h3 class="sub">{E(t['press_h'])}</h3>
  <ul class="press">{press}</ul>
  <h3 class="sub">{E(t['media']['pubs_h'])}</h3>
  <ul class="pubs">{pubs}</ul>
  {foot()}
</section>''')

# 9 GALLERY
gal = list(zip(['sahlgrenska-portrait', 'sahlgrenska-monitor', 'sahlgrenska-echo', 'sahlgrenska-corridor', 'esc-hackathon-basel',
                'embassy-students-meeting', 'qatar-national-day-ambassador', 'plus-diploma-2026'],
               ['big', '', '', '', '', '', '', ''],
               ['50% 20%', '50% 30%', '50% 30%', '50% 40%', '50% 30%', '100% 50%', '50% 25%', '50% 30%'], L['gal']))
pages.append(f'''
<section class="page dark">
  {head(L['gal_k'], L['gal_h'], 9, True)}
  <div class="gal">{''.join(f'<figure class="{c}">{ig(n, p)}<figcaption>{E(cap)}</figcaption></figure>' for n, c, p, cap in gal)}</div>
  <p class="credit">{E(L['credit'])}</p>
  {foot()}
</section>''')

# 10 COLLAB + CONTACT
pages.append(f'''
<section class="page cover end">
  <div class="cv-glow"></div>
  {head(L['end_k'], L['end_h'], 10, True)}
  <div class="offers">{''.join(f'<div><i class="fi">{OFFER_IC[i]}</i><b>{E(b)}</b><p>{E(c)}</p></div>' for i, (a, b, c) in enumerate(L['offers']))}</div>
  <div class="contact">
    <div class="qr">{qr_svg('https://' + SITE + ('/' if RTL else '/en/'))}<small>{E(L['scan'])}</small></div>
    <div class="socs">
      <a href="mailto:{P['email']}">{ICON['mail']}<span><b>{E(t['contact']['email'])}</b><small>{P['email']}</small></span></a>
      <a href="{P['links']['in']}">{ICON['in']}<span><b>LinkedIn</b><small>in/drwejdanh</small></span></a>
      <a href="{P['links']['x']}">{ICON['x']}<span><b>X</b><small>@drwejdanh</small></span></a>
      <a href="{P['links']['ig']}">{ICON['ig']}<span><b>Instagram</b><small>@{P['ig_handle']}</small></span></a>
      <a href="https://{SITE}{'' if RTL else '/en/'}"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm6.9 6h-3a15.7 15.7 0 0 0-1.4-3.6A8 8 0 0 1 18.9 8ZM12 4c.8 1.2 1.5 2.5 1.9 4h-3.8c.4-1.5 1.1-2.8 1.9-4ZM4.3 14a8.2 8.2 0 0 1 0-4h3.4a16.5 16.5 0 0 0 0 4H4.3Zm.8 2h3a15.7 15.7 0 0 0 1.4 3.6A8 8 0 0 1 5.1 16Zm3-8h-3a8 8 0 0 1 4.3-3.6C8 5.6 7.6 6.8 8.1 8ZM12 20c-.8-1.2-1.5-2.5-1.9-4h3.8c-.4 1.5-1.1 2.8-1.9 4Zm2.3-6H9.7a14.7 14.7 0 0 1 0-4h4.6a14.7 14.7 0 0 1 0 4Zm.3 5.6c.6-1.1 1.1-2.3 1.4-3.6h3a8 8 0 0 1-4.4 3.6Zm1.7-5.6a16.5 16.5 0 0 0 0-4h3.4a8.2 8.2 0 0 1 0 4h-3.4Z"/></svg><span><b>{E(L['c_site'])}</b><small>{SITE}</small></span></a>
    </div>
  </div>
  <p class="sign">{L['sign']}</p>
</section>''')

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mediakit.css'), encoding='utf8').read()
DOC = f'''<!DOCTYPE html><html lang="{LANG}" dir="{'rtl' if RTL else 'ltr'}"><head><meta charset="utf-8">
<title>{E(L['title'])}</title>
<link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600;700;800&family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=block" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>'''

TMP = os.environ.get('MK_TMP', '/tmp')
HTML_OUT = os.path.join(TMP, f'mediakit-{LANG}.html')
open(HTML_OUT, 'w', encoding='utf8').write(DOC)
shots = os.path.join(TMP, LANG) if '--shots' in sys.argv else ''
if shots:
    os.makedirs(shots, exist_ok=True)
r = subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mediakit_render.js'), HTML_OUT, OUT, shots],
                   capture_output=True, text=True)
print(r.stdout.strip())
if r.returncode:
    print(r.stderr[-2000:])
print('wrote', OUT, os.path.getsize(OUT) // 1024, 'KB')
