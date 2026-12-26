import re
#!/usr/bin/env python3
"""Builds the bilingual site from one source: python3 _build/build.py
Edit the content in content.py, then run this. Output: index.html, en/index.html,
404.html, sitemap.xml, robots.txt, site.webmanifest."""
import json, os, sys, html, datetime
sys.path.insert(0, os.path.dirname(__file__))
from content import SITE, PEOPLE, T  # noqa

import learn
import articles
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
TODAY = datetime.date.today().isoformat()

ICON = {
 'x':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.9 2H22l-7.6 8.7L23 22h-6.8l-5.3-6.9L4.8 22H1.7l8.1-9.3L1 2h7l4.8 6.3L18.9 2Zm-1.2 18h1.9L7.4 3.9H5.4L17.7 20Z"/></svg>',
 'in':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3V9Zm7 0h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.2 1.5-2.2 2.9V21h-4V9Z"/></svg>',
 'ig':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.8.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8C2.4 3.9 3.9 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2Zm0 4.9a4.9 4.9 0 1 0 0 9.8 4.9 4.9 0 0 0 0-9.8Zm0 8.1a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4Zm5.1-9.4a1.15 1.15 0 1 0 0 2.3 1.15 1.15 0 0 0 0-2.3Z"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm9 7.2L4 7.3V17h16V7.3l-8 4.9ZM5.3 7l6.7 4.1L18.7 7H5.3Z"/></svg>',
 'dl':'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m0 0 5-5m-5 5-5-5M4 21h16"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>',
 'play':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>',
}

_fi = '<svg viewBox="0 0 24 24">{}</svg>'
FACT_ICON = {
 'hosp': _fi.format('<path d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.6a4.3 4.3 0 0 1 7.5 2.7c0 5.6-7.5 10.2-7.5 10.2z"/><path class="ac" d="M6.5 12.5h3l1.2-2.2 2 4.4 1.3-2.2h3.5"/>'),
 'grad': _fi.format('<path d="M2.5 9.5 12 5l9.5 4.5L12 14z"/><path d="M6.5 11.6v4.2c1.4 1.4 3.3 2.2 5.5 2.2s4.1-.8 5.5-2.2v-4.2"/><path class="ac" d="M21.5 9.5v5"/>'),
 'spark': _fi.format('<path d="M12 3.5c.6 3.9 2.1 5.4 6 6-3.9.6-5.4 2.1-6 6-.6-3.9-2.1-5.4-6-6 3.9-.6 5.4-2.1 6-6z"/><path class="ac" d="M18.5 15.5c.3 1.6.9 2.2 2.5 2.5-1.6.3-2.2.9-2.5 2.5-.3-1.6-.9-2.2-2.5-2.5 1.6-.3 2.2-.9 2.5-2.5z"/>'),
 'globe': _fi.format('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17"/><path class="ac" d="M12 3.5c2.3 2.4 3.4 5.2 3.4 8.5s-1.1 6.1-3.4 8.5c-2.3-2.4-3.4-5.2-3.4-8.5S9.7 5.9 12 3.5z"/>'),
}

SA_MAP = __import__('json').load(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'sa_map.json')))
_di = '<svg viewBox="0 0 24 24" aria-hidden="true">{}</svg>'
DEPT_KEYS = ['med', 'dent', 'pharm', 'nurse', 'physio', 'er', 'lab', 'nutri', 'anes', 'prep']
DEPT_ICON = {
 'med': _di.format('<path d="M6 3.5v5a4 4 0 0 0 8 0v-5"/><path d="M10 12.5v2.5a4.5 4.5 0 0 0 9 0v-2"/><circle class="ac" cx="19" cy="11" r="2"/>'),
 'dent': _di.format('<path d="M7.5 4c-2.5 0-4 2-3.6 4.6.3 2 1.3 3.2 1.7 5.2.5 2.6.9 6.2 2.6 6.2 1.6 0 1.5-4.5 3.8-4.5s2.2 4.5 3.8 4.5c1.7 0 2.1-3.6 2.6-6.2.4-2 1.4-3.2 1.7-5.2C20.5 6 19 4 16.5 4c-1.9 0-2.8 1.2-4.5 1.2S9.4 4 7.5 4z"/>'),
 'pharm': _di.format('<rect x="3.2" y="8.6" width="17.6" height="6.8" rx="3.4" transform="rotate(-40 12 12)"/><path class="ac" d="m9.4 9.1 5.2 5.8"/>'),
 'nurse': _di.format('<path d="M5 10.5c0-3 3-5.5 7-5.5s7 2.5 7 5.5v1H5z"/><path d="M6.5 11.5v1.5a5.5 5.5 0 0 0 11 0v-1.5"/><path class="ac" d="M12 6.8v3M10.5 8.3h3"/>'),
 'physio': _di.format('<circle cx="13" cy="4.5" r="1.8"/><path d="m9 21 2.5-6 3 2.5V22"/><path d="M8 11l3-3.5 3 1.5 2.5 3"/><path class="ac" d="M11 7.5l.5 7.5"/>'),
 'er': _di.format('<path d="M4 20h16"/><path d="M7 20v-6a5 5 0 0 1 10 0v6"/><path class="ac" d="M12 3v2.5M4.5 6.5l1.8 1.8M19.5 6.5l-1.8 1.8M12 13v4M10 15h4"/>'),
 'lab': _di.format('<path d="M9.5 3.5h5M10.5 3.5v5.5L5 18.5A1.5 1.5 0 0 0 6.3 20.7h11.4a1.5 1.5 0 0 0 1.3-2.2L13.5 9V3.5"/><path class="ac" d="M7.5 15h9"/>'),
 'nutri': _di.format('<path d="M12 7.5c-1.5-1.2-3.4-1.5-5-.6-2.6 1.5-2.6 5.6-.8 9 1.3 2.4 3.2 4.3 5.8 3 2.6 1.3 4.5-.6 5.8-3 1.8-3.4 1.8-7.5-.8-9-1.6-.9-3.5-.6-5 .6z"/><path class="ac" d="M12 7.5c0-2 1-3.5 3-4"/>'),
 'anes': _di.format('<path d="M8 3.5h8v5a4 4 0 0 1-8 0z"/><path d="M12 12.5V17a3 3 0 0 0 3 3h3"/><path class="ac" d="M10 6.5h4"/>'),
 'prep': _di.format('<path d="M3.5 5.5c2.8-1 5.6-1 8.5.8 2.9-1.8 5.7-1.8 8.5-.8v13c-2.8-1-5.6-1-8.5.8-2.9-1.8-5.7-1.8-8.5-.8z"/><path class="ac" d="M12 6.3v13"/>'),
 'remote': _di.format('<rect x="4" y="5" width="16" height="10.5" rx="1.8"/><path d="M2.5 19h19"/><path class="ac" d="M9.5 10.3a3.5 3.5 0 0 1 5 0M11.2 12.1a1.1 1.1 0 0 1 1.6 0"/>'),
}

import json as _json, os as _os
FLAG_BG = {'🇸🇪': 'fl-se', '🇦🇪': 'fl-ae', '🇶🇦': 'fl-qa', '🇸🇦 🇸🇪': 'fl-sase'}
BRIDGE_MAP = _json.load(open(_os.path.join(_os.path.dirname(__file__), 'bridge_map.json')))

def img(name, alt, w, h, cls='', eager=False, sizes='(max-width: 960px) 100vw, 50vw'):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    ss = f'/assets/img/{name}-600.webp 600w, /assets/img/{name}.webp {w}w" sizes="(max-width: 960px) 80vw, 440px' if name == 'hero-sahlgrenska' else f'/assets/img/{name}.webp'
    return (f'<picture><source srcset="{ss}" type="image/webp">'
            f'<img src="/assets/img/{name}.jpg" alt="{E(alt)}" width="{w}" height="{h}" {load}'
            + (f' class="{cls}"' if cls else '') + '></picture>')

def social(cls='social'):
    items = [('in', 'LinkedIn', PEOPLE['links']['in']), ('x', 'X', PEOPLE['links']['x']), ('ig', 'Instagram', PEOPLE['links']['ig'])]
    return (f'<div class="{cls}">' + ''.join(
        f'<a class="so so-{k}" href="{u}" target="_blank" rel="noopener me" aria-label="{n} @drwejdanh" title="{n}"><span class="so-c">{ICON[k]}</span></a>'
        for k, n, u in items) + '</div>')

def jsonld(t, lang):
    url = SITE + t['path']
    person = {
      "@type": "Person", "@id": SITE + "/#person",
      "name": t['name'], "alternateName": PEOPLE['alternate'],
      "honorificPrefix": t['dr'], "givenName": t['given'], "familyName": t['family'],
      "jobTitle": t['jobtitle'], "description": t['desc'],
      "url": SITE + "/", "image": SITE + "/assets/img/sahlgrenska-portrait.jpg",
      "email": "mailto:" + PEOPLE['email'],
      "nationality": {"@type": "Country", "name": "Saudi Arabia"},
      "homeLocation": {"@type": "Place", "name": "Gothenburg, Sweden"},
      "worksFor": {"@type": "Hospital", "name": "Sahlgrenska University Hospital", "url": "https://www.sahlgrenska.se/"},
      "alumniOf": {"@type": "CollegeOrUniversity", "name": "Batterjee Medical College"},
      "founder": {"@type": "EducationalOrganization", "name": "Saudi Medical Academy (SMA)", "alternateName": "الأكاديمية الطبية السعودية", "foundingDate": "2016", "dissolutionDate": "2020"},
      "knowsLanguage": ["ar", "en", "sv"],
      "knowsAbout": PEOPLE['knows'],
      "award": t['awards_ld'],
      "sameAs": PEOPLE['same_as'],
      "subjectOf": [{"@type": "NewsArticle", "headline": pr['title'], "url": pr['url'], "inLanguage": pr['lang'],
                     "publisher": {"@type": "Organization", "name": pr['outlet']}} for pr in t['press']],
    }
    graph = [person,
      {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": t['name'],
       "alternateName": PEOPLE['alternate'], "inLanguage": ["ar", "en"], "publisher": {"@id": SITE + "/#person"}},
      {"@type": "ProfilePage", "@id": url + "#page", "url": url, "name": t['title'], "inLanguage": lang,
       "isPartOf": {"@id": SITE + "/#site"}, "mainEntity": {"@id": SITE + "/#person"},
       "dateCreated": "2026-12-20T11:42:45+00:00",
       "dateModified": TODAY, "primaryImageOfPage": SITE + "/assets/img/og-" + lang + ".jpg"},
      {"@type": "VideoObject", "@id": url + "#video-sign-language", "name": re.sub(r'^[^:]+:\s*', '', t['sma']['feat2']['label']),
       "description": t['sma']['feat2']['p'], "inLanguage": lang,
       "thumbnailUrl": [SITE + "/assets/img/sma-sign-language-jazan.jpg"],
       "uploadDate": "2026-12-20T13:31:16+00:00", "duration": "PT1M34S",
       "contentUrl": SITE + "/assets/video/sma-sign-language-jazan.mp4", "width": 848, "height": 480,
       "publisher": {"@id": SITE + "/#person"}, "isPartOf": {"@id": url + "#page"}},
      {"@type": "VideoObject", "@id": url + "#video-national-day-96", "name": re.sub(r'^[^:]+:\s*', '', t['diplomacy']['speech']['label']),
       "description": t['diplomacy']['speech']['p'], "inLanguage": lang,
       "thumbnailUrl": [SITE + "/assets/img/speech-national-day-96-poster.jpg"],
       "uploadDate": "2026-12-20T13:47:59+00:00", "duration": "PT1M28S",
       "contentUrl": SITE + "/assets/video/speech-swedish-national-day-96.mp4", "width": 720, "height": 1280,
       "publisher": {"@id": SITE + "/#person"}, "isPartOf": {"@id": url + "#page"}},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

def page(lang):
    t = T[lang]; rtl = lang == 'ar'
    fsub = 'arabic' if lang == 'ar' else 'latin'
    other = T['en' if rtl else 'ar']
    url = SITE + t['path']
    o = []
    a = o.append
    a(f'''<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}" class="no-js">
<head>
<meta charset="utf-8">
<script>(function(){{try{{var h='{lang}',s=localStorage.getItem('wl'),n=navigator,l=((n.languages&&n.languages[0])||n.language||'').toLowerCase();if(/bot|crawl|spider|slurp|lighthouse|pagespeed|headless/i.test(n.userAgent))return;var w=s||(l.indexOf('ar')===0?'ar':'en');if(w!==h)location.replace((w==='ar'?'/':'/en/')+location.search+location.hash)}}catch(e){{}}}})()</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(t['title'])}</title>
<meta name="description" content="{E(t['desc'])}">
<meta name="author" content="{E(t['name'])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ar" href="{SITE}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta name="theme-color" content="#221A26">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="{E(t['name'])}">
<meta property="og:title" content="{E(t['title'])}">
<meta property="og:description" content="{E(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-{lang}.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(t['name'])}">
<meta property="og:locale" content="{'ar_SA' if rtl else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if rtl else 'ar_SA'}">
<meta property="profile:first_name" content="{E(t['given'])}"><meta property="profile:last_name" content="{E(t['family'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@drwejdanh"><meta name="twitter:creator" content="@drwejdanh">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" as="image" fetchpriority="high" href="/assets/img/hero-sahlgrenska.webp" imagesrcset="/assets/img/hero-sahlgrenska-600.webp 600w, /assets/img/hero-sahlgrenska.webp 900w" imagesizes="(max-width: 960px) 80vw, 440px" type="image/webp">
<link rel="preload" href="/assets/fonts/Alexandria-Variable-{fsub}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/IBMPlexSansArabic-Regular-{fsub}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={PEOPLE['v']}">
<script type="application/ld+json">
{jsonld(t, lang)}
</script>
</head>
<body>
<a class="skip" href="#main">{E(t['skip'])}</a>
<header class="top">
 <div class="wrap">
  <a class="brand" href="{t['path']}"><span class="mono" aria-hidden="true">{t['mono']}</span><span>{E(t['short'])}</span></a>
  <nav class="nav" id="nav" aria-label="{E(t['menu'])}">''')
    for href, label in t['nav']:
        a(f'<a href="{"/learn/" if href == "learn" else "#" + href}">{E(label)}</a>')
    a(f'''<a class="lang" href="{other['path']}" hreflang="{other['lang']}" lang="{other['lang']}">{E(t['switch'])}</a>
  </nav>
  <a class="lang-q" href="{other['path']}" hreflang="{other['lang']}" lang="{other['lang']}" title="{E(t['switch'])}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path class="lq-m" d="M12 3.5c-2.6 2.4-3.9 5.2-3.9 8.5s1.3 6.1 3.9 8.5c2.6-2.4 3.9-5.2 3.9-8.5S14.6 5.9 12 3.5Z"/><path d="M3.8 9.5h16.4M3.8 14.5h16.4"/></svg><b aria-hidden="true">{t['lang_badge']}</b><span class="sr">{E(t['switch'])}</span></a>
  <button class="menu-btn" aria-controls="nav" aria-expanded="false" aria-label="{E(t['menu'])}">☰</button>
 </div>
</header>
<main id="main">''')

    # HERO
    h = t['hero']
    a(f'''
<section class="hero" id="top" aria-labelledby="h1">
 <div class="wrap hero-grid">
  <div class="hero-in">
   <span class="eyebrow"><span class="pulse"></span>{E(h['eyebrow'])}</span>
   <h1 id="h1">{E(t['name_display'])}<span class="alt" lang="{other['lang']}">{E(other['name_display'])}</span></h1>
   <div class="roles">''' + ''.join(f'<span>{E(r)}</span>' for r in h['roles']) + f'''</div>
   <p class="lead">{h['lead']}</p>
   <div class="ctas">
    <a class="btn btn-p" href="/files/{t['kit_file']}" download>{ICON['dl']}{E(h['cta_kit'])}</a>
    <a class="btn btn-g" href="#contact">{E(h['cta_contact'])}{ICON['arrow']}</a>
   </div>
  </div>
  <div class="portrait hero-in hero-in2">
   <div class="orbit" aria-hidden="true"></div>
   <div class="arch">{img('hero-sahlgrenska', h['img_alt'], 900, 1200, eager=True)}</div>
   <div class="badge b1"><i class="bi"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.8 8.6c0 5-8.8 10.4-8.8 10.4S3.2 13.6 3.2 8.6A4.6 4.6 0 0 1 12 6.4a4.6 4.6 0 0 1 8.8 2.2Z"/><path d="M3.6 12h4.2l1.6-2.6 2.4 5 1.8-3.4h6.8"/></svg></i><div><b>{E(h['b1'][0])}</b><small>{E(h['b1'][1])}</small></div></div>
   <div class="badge b2"><i class="bi"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9" r="5.5"/><path d="m9.2 13.8-1.7 7.2 4.5-2.4 4.5 2.4-1.7-7.2"/><path d="m12 6.6.8 1.6 1.8.3-1.3 1.2.3 1.8-1.6-.9-1.6.9.3-1.8-1.3-1.2 1.8-.3Z"/></svg></i><div><b>{E(h['b2'][0])}</b><small>{E(h['b2'][1])}</small></div></div>
  </div>
 </div>
 <span class="scroll-cue" aria-hidden="true"></span>
</section>''')

    a('''
<div class="ecg-sep" aria-hidden="true">
 <svg class="ecg" viewBox="0 0 1440 120" preserveAspectRatio="none">
  <defs><linearGradient id="ecgG" x1="0" x2="1"><stop offset="0" stop-color="#B9A2E6" stop-opacity="0"/><stop offset=".35" stop-color="#B9A2E6"/><stop offset=".7" stop-color="#FFAB8A"/><stop offset="1" stop-color="#FFAB8A" stop-opacity="0"/></linearGradient></defs>
  <path class="ecg-base" pathLength="1000" d="M0 70 H360 l14-8 14 8 h40 l10 -6 10 6 h22 l10 22 18 -84 18 96 12 -34 h46 l16 -10 16 10 H900 l14-8 14 8 h40 l10 -6 10 6 h22 l10 22 18 -84 18 96 12 -34 h46 l16 -10 16 10 H1440"/>
  <path class="ecg-pulse" pathLength="1000" d="M0 70 H360 l14-8 14 8 h40 l10 -6 10 6 h22 l10 22 18 -84 18 96 12 -34 h46 l16 -10 16 10 H900 l14-8 14 8 h40 l10 -6 10 6 h22 l10 22 18 -84 18 96 12 -34 h46 l16 -10 16 10 H1440"/>
  <path class="ecg-pulse ecg-pulse2" pathLength="1000" d="M0 70 H360 l14-8 14 8 h40 l10 -6 10 6 h22 l10 22 18 -84 18 96 12 -34 h46 l16 -10 16 10 H900 l14-8 14 8 h40 l10 -6 10 6 h22 l10 22 18 -84 18 96 12 -34 h46 l16 -10 16 10 H1440"/>
 </svg>
</div>''')

    # BRIDGE
    b = t['bridge']
    m = BRIDGE_MAP
    (jx, jy), (gx, gy) = m['j'], m['g']
    mx, my = (jx+gx)/2, (jy+gy)/2
    dx, dy = gx-jx, gy-jy; ln = (dx*dx+dy*dy)**.5
    cx, cy = mx - dy/ln*90, my + dx/ln*90
    fly = f"M{jx} {jy}Q{cx:.0f} {cy:.0f} {gx} {gy}"
    plane = 'M13 0c0-1.2-1-2-2.2-2H4L-3-11h-3l3.5 9H-8l-2.6-3.2H-13l1.6 5.2L-13 5.2h2.4L-8 2h4.5L-6 11h3L4 2h6.8C12 2 13 1.2 13 0z'
    def row(k, c, x):
        return (f'<li class="br-row br-{k}" data-hl="{k}"><span class="br-pin"></span>'
                f'<div><strong>{E(c[0])}</strong><span>{E(c[1])} · {E(c[2])}</span></div></li>')
    a(f'''
<section class="bridge" aria-label="{E(b['aria'])}">
 <div class="wrap">
  <div class="bridge-card rv">
   <div class="br-map">
    <svg id="brMap" viewBox="0 0 {m['w']} {m['h']}" role="img" aria-label="{E(b['aria'])}">
     <defs>
      <linearGradient id="arcG" gradientUnits="userSpaceOnUse" x1="{jx}" y1="{jy}" x2="{gx}" y2="{gy}"><stop offset="0" stop-color="#FFAB8A"/><stop offset="1" stop-color="#B9A2E6"/></linearGradient>
      <radialGradient id="brFade" cx=".5" cy=".5" r=".62"><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
      <mask id="brMask"><rect width="{m['w']}" height="{m['h']}" fill="url(#brFade)"/></mask>
     </defs>
     <g class="br-land" mask="url(#brMask)">{m['svg']}</g>
     <text class="br-cn br-cn-sa" x="{m['sa'][0]}" y="{m['sa'][1]}" text-anchor="middle">{E(b['sa'])}</text>
     <text class="br-cn br-cn-se" x="{m['se'][0]}" y="{m['se'][1]}" text-anchor="middle">{E(b['se'])}</text>
     <path class="br-route" d="{fly}"/>
     <path id="flyTrail" class="br-trail" d="{fly}"/>
     <g class="br-city br-j"><circle class="ring" cx="{jx}" cy="{jy}" r="16"/><circle cx="{jx}" cy="{jy}" r="7"/></g>
     <g class="br-city br-g"><circle class="ring" cx="{gx}" cy="{gy}" r="16"/><circle cx="{gx}" cy="{gy}" r="7"/></g>
     <text class="br-lbl" x="{jx-20}" y="{jy+6}" text-anchor="end">{E(b['left'][0])}</text>
     <text class="br-lbl" x="{gx-20}" y="{gy+6}" text-anchor="end">{E(b['right'][0])}</text>
     <g id="plane" transform="translate({gx} {gy})"><circle r="17" class="pl-glow"/><path d="{plane}" transform="scale(1.25)"/></g>
    </svg>
   </div>
   <div class="br-info">
    <p class="br-mid">{E(b['mid'])}</p>
    <ul class="br-rows">{row('sa', b['left'], jx)}<li class="br-line" aria-hidden="true"></li>{row('se', b['right'], gx)}</ul>
    <p class="br-dist">{E(b['dist'])}</p>
    <button type="button" class="br-replay" id="brReplay"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.34-5.66M20 4v5h-5"/></svg>{E(b['replay'])}</button>
   </div>
  </div>
 </div>
</section>''')

    # ABOUT + NUMBERS
    ab = t['about']
    a(f'''
<section class="sec sec-light" id="about" aria-labelledby="about-h">
 <div class="wrap">
  <div class="about-grid">
   <div class="rv">
    <p class="kicker">{E(ab['kicker'])}</p>
    <h2 id="about-h">{ab['h']}</h2>
    <p class="ab-lead">{E(ab['lead'])}</p>
    <dl class="ab-pts">''' + ''.join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in ab['points']) + f'''</dl>
    <blockquote class="quote">{E(ab['quote'])}</blockquote>
   </div>
   <div class="facts rv">''' + ''.join(
        f'<div class="fact"><i aria-hidden="true">{FACT_ICON[f[0]]}</i><div><b>{E(f[1])}</b><span>{('<bdi dir="ltr">'+E(f[2])+'</bdi>') if f[2][:1].isdigit() and len(f[2])<14 else E(f[2])}</span>' +
        (('<div class="langs">' + ''.join(f'<span>{E(x)}</span>' for x in f[3]) + '</div>') if len(f) > 3 else '') +
        '</div></div>' for f in ab['facts']) + '''
   </div>
  </div>
 </div>
</section>
<section class="sec" style="padding:0" aria-label="''' + E(t['nums_aria']) + '''">
 <div class="wrap"><div class="nums rv" style="margin:-1px auto 0;transform:translateY(-50%)">''' + ''.join(
        f'<div class="num"><strong data-to="{n}" data-suf="{s}">{int(n):,}<span>{s}</span></strong><p>{E(l)}</p></div>'
        for n, s, l in t['nums']) + '''</div></div>
</section>''')

    # JOURNEY
    j = t['journey']
    a(f'''
<section class="sec" id="journey" aria-labelledby="journey-h" style="padding-top:30px">
 <div class="wrap">
  <p class="kicker rv">{E(j['kicker'])}</p>
  <h2 id="journey-h" class="rv">{j['h']}</h2>
  <ol class="tl" id="tl" style="list-style:none;padding:0;margin-bottom:0"><li class="tl-fill" aria-hidden="true"></li><li class="tl-dot" aria-hidden="true"></li>''')
    for when, title, desc, *tag in j['items']:
        tg = f'<span class="tag">{E(tag[0])}</span>' if tag else ''
        a(f'<li class="tl-item rv"><time>{E(when)}</time><div class="tl-card">{tg}<h3>{E(title)}</h3><p>{E(desc)}</p></div></li>')
    a(f'</ol></div></section>')

    # SMA
    s = t['sma']
    a(f'''
<section class="sec sec-light" id="academy" aria-labelledby="sma-h">
 <div class="wrap">
  <div class="sma-head">
   <div class="rv"><p class="kicker">{E(s['kicker'])}</p><h2 id="sma-h">{s['h']}</h2><p class="intro">{s['intro']}</p></div>
   <div class="sma-stats rv">''' + ''.join(f'<span class="pill"><b>{E(x)}</b> {E(y)}</span>' for x, y in s['pills']) + f'''</div>
  </div>
  <div class="feature rv">
   {img('sehhati-sah-poster-2016', s['feat']['alt'], 1130, 1600)}
   <div><span class="tag">{E(s['feat']['tag'])}</span><h3>{E(s['feat']['h'])}</h3><p>{E(s['feat']['p'])}</p><p style="margin:0">{E(s['feat']['p2'])}</p></div>
  </div>
  <div class="feature feature-vid rv">
   <video controls preload="none" playsinline data-poster="/assets/img/sma-sign-language-jazan.webp" width="848" height="480" aria-label="{E(s['feat2']['label'])}"><source src="/assets/video/sma-sign-language-jazan.mp4" type="video/mp4"></video>
   <div><span class="tag">{E(s['feat2']['tag'])}</span><h3>{E(s['feat2']['h'])}</h3><p>{E(s['feat2']['p'])}</p><p style="margin:0">{E(s['feat2']['p2'])}</p></div>
  </div>
  <div class="acad">''')
    (_, bt, bitems), (_, dt, ditems), (_, pt, pitems) = s['cards']
    m = SA_MAP; c = m['c']
    pins = ''.join(f'<g class="pin" style="--d:{k*0.5}s"><circle class="pr" cx="{c[key][0]}" cy="{c[key][1]}" r="9"/><circle cx="{c[key][0]}" cy="{c[key][1]}" r="5"/>'
                   f'<text x="{c[key][0]+(12 if key!="jed" else -12)}" y="{c[key][1]+5}" text-anchor="{"start" if key!="jed" else "end"}">{E(bitems[k])}</text></g>'
                   for k, key in enumerate(['jed', 'ruh', 'jaz']))
    a(f'''<div class="ac-panel ac-br rv"><h3 class="ac-h"><span class="idx-n" aria-hidden="true">01</span>{E(bt)}</h3>
    <svg class="ac-map" viewBox="-40 -6 {m['w']+80} {m['h']+16}" role="img" aria-label="{E(bt)}: {E('، '.join(bitems[:3]))}"><path class="land" d="{m['d']}"/>{pins}</svg>
    <p class="ac-remote">{DEPT_ICON['remote']}<span>{E(bitems[3])}</span></p></div>''')
    a(f'<div class="ac-panel ac-dp rv"><h3 class="ac-h"><span class="idx-n" aria-hidden="true">02</span>{E(dt)}</h3><ul class="ac-grid">' +
      ''.join(f'<li style="--i:{n}">{DEPT_ICON[DEPT_KEYS[n]]}<span>{E(x)}</span></li>' for n, x in enumerate(ditems)) + '</ul></div>')
    row = ''.join(f'<li>{E(x)}</li>' for x in pitems)
    a(f'<div class="ac-panel ac-pt rv"><h3 class="ac-h"><span class="idx-n" aria-hidden="true">03</span>{E(pt)}</h3>'
      f'<div class="mq"><ul class="mq-track">{row}<li class="mq-gap" aria-hidden="true"></li>{row.replace("<li>", "<li aria-hidden=\"true\">")}<li class="mq-gap" aria-hidden="true"></li></ul></div></div>')
    a(f'''</div>
  <h3 class="sub-h rv">{E(s['init_h'])}</h3>
  <ul class="list rv">''' + ''.join(f'<li>{E(x)}</li>' for x in s['initiatives'][:8]) + f'''</ul>
  <details class="more rv"><summary>{E(s['init_more'])}</summary><div class="panel"><ul class="list">''' +
      ''.join(f'<li>{E(x)}</li>' for x in s['initiatives'][8:]) + f'''</ul></div></details>
  <h3 class="sub-h rv">{E(s['courses_h'])}</h3>
  <p class="muted rv" style="max-width:46em">{E(s['courses_p'])}</p>
  <details class="more rv"><summary>{E(s['courses_more'])}</summary><div class="panel"><ol class="courses">''' +
      ''.join(f'<li><span>{E(x)}</span></li>' for x in s['courses']) + '''</ol></div></details>
 </div>
</section>''')

    # DIPLOMACY
    dp = t['diplomacy']
    a(f'''
<section class="sec sec-plum" id="diplomacy" aria-labelledby="dip-h">
 <div class="wrap">
  <p class="kicker rv">{E(dp['kicker'])}</p>
  <h2 id="dip-h" class="rv">{dp['h']}</h2>
  <p class="intro rv">{dp['intro']}</p>
  <div class="feature feature-vid feature-vert rv">
   <video controls preload="none" playsinline data-poster="/assets/img/speech-national-day-96-poster.webp" width="720" height="1280" aria-label="{E(dp['speech']['label'])}"><source src="/assets/video/speech-swedish-national-day-96.mp4" type="video/mp4"></video>
   <div class="sp-glow"><span class="tag">{E(dp['speech']['tag'])}</span><h3>{E(dp['speech']['h'])}</h3><p>{E(dp['speech']['p'])}</p>{f'<p class="dl"><a href="{dp["speech"]["src"][0]}" target="_blank" rel="noopener">{E(dp["speech"]["src"][1])}</a></p>' if dp['speech'].get('src') else ''}</div>
  </div>
  <div class="dip">''')
    for c in dp['cards']:
        a(f'''<article class="dcard rv{' wide' if c.get('wide') else ''}"><figure>{img(c['img'], c['alt'], *c['wh'])}</figure>
<div class="body{(' fl ' + FLAG_BG.get(c['flags'], '')) if c.get('flags') else ''}"><time>{E(c['when'])}</time><h3>{E(c['h'])}</h3><p>{E(c['p'])}</p></div></article>''')
    a('</div><div class="dip-list">' + ''.join(f'<div class="rv"><b>{E(m[0])}</b>{E(m[1])}' + (f' <a class="dl" href="{m[2][0]}" target="_blank" rel="noopener">{E(m[2][1])}</a>' if len(m) > 2 else '') + '</div>' for m in dp['more']) + '</div></div></section>')

    # HONORS
    hn = t['honors']
    a(f'''
<section class="sec sec-light" id="honors" aria-labelledby="hon-h">
 <div class="wrap">
  <p class="kicker rv">{E(hn['kicker'])}</p>
  <h2 id="hon-h" class="rv">{hn['h']}</h2>
  <div class="honors">''')
    for x in hn['items']:
        media = img(x['img'], x['alt'], *x['wh']) if x.get('img') else (f'<div class="ico ico-flag {FLAG_BG[x["ico"]]}" aria-hidden="true"></div>' if x['ico'] in FLAG_BG else f'<div class="ico" aria-hidden="true">{x["ico"]}</div>')
        link = f' <a href="{x["link"][0]}" target="_blank" rel="noopener">{E(x["link"][1])}</a>' if x.get('link') else ''
        a(f'<article class="honor rv">{media}<div><time>{E(x["when"])}</time><h3>{E(x["h"])}</h3><p>{E(x["p"])}{link}</p></div></article>')
    a('</div></div></section>')

    # MEDIA + PUBS
    md = t['media']
    a(f'''
<section class="sec" id="media" aria-labelledby="media-h">
 <div class="wrap">
  <p class="kicker rv">{E(md['kicker'])}</p>
  <h2 id="media-h" class="rv">{md['h']}</h2>
  <p class="intro rv">{E(md['intro'])}</p>
  <div class="media-grid">''')
    for v in t['videos']:
        a(f'''<div class="yt rv" data-id="{v['id']}" data-title="{E(v['title'])}">{img(v['cover'], '', 1280, 720, cls='yt-cover')}<button type="button" aria-label="{E(md['play'])}: {E(v['title'])}"><span class="play">{ICON['play']}</span><b>{E(v['title'])}</b><small>{E(v['sub'])}</small></button></div>''')
    a('</div>')
    a(f'<h3 class="sub-h rv">{E(t["press_h"])}</h3><div class="pubs">')
    for pr in t['press']:
        a(f'<article class="pub rv"><span class="yr">📰</span><div><h3 lang="{pr["lang"]}" style="direction:{"rtl" if pr["lang"]=="ar" else "ltr"};text-align:start">'
          f'<a href="{E(pr["url"])}" target="_blank" rel="noopener" style="color:inherit">{E(pr["title"])}</a></h3>'
          f'<p style="direction:inherit;text-align:start">{E(pr["outlet"])} · {E(pr["by"])} · {E(pr["when"])}</p></div></article>')
    a(f'</div><h3 class="sub-h rv">{E(md["pubs_h"])}</h3><div class="pubs">')
    for yr, title, ref, link in PEOPLE['pubs']:
        lk = f' · <a href="{link}" target="_blank" rel="noopener">DOI</a>' if link else ''
        a(f'<article class="pub rv"><span class="yr">{yr}</span><div><h3 lang="en">{E(title)}</h3><p lang="en">{E(ref)}{lk}</p></div></article>')
    a('</div></div></section>')

    # WRITING
    w = t['writing']
    a(f'''
<section class="sec sec-light" id="writing" aria-labelledby="wr-h">
 <div class="wrap">
  <p class="kicker rv">{E(w['kicker'])}</p>
  <h2 id="wr-h" class="rv">{w['h']}</h2>
  <p class="intro rv">{E(w['intro'])}</p>
  <div class="wr-list">''')
    for it in w['items']:
        tags = ''.join(f'<span>{E(x)}</span>' for x in it['tags'])
        a(f'''<article class="wr rv"><p class="wr-meta">{E(it['meta'])}</p>
<h3><a href="{E(it['url'])}"{'' if it['url'].startswith('/') else ' target="_blank" rel="noopener"'}>{E(it['title'])}</a></h3>
<blockquote>{E(it['quote'])}</blockquote>
<div class="wr-foot"><div class="wr-tags">{tags}</div><a class="wr-cta" href="{E(it['url'])}"{'' if it['url'].startswith('/') else ' target="_blank" rel="noopener"'}>{E(w['read'])} <span aria-hidden="true">{'←' if rtl else '→'}</span></a></div></article>''')
    a(f'<p class="wr-soon rv">{E(w["soon"])}</p></div></div></section>')

    # GALLERY
    g = t['gallery']
    a(f'''
<section class="sec sec-plum" id="gallery" aria-labelledby="gal-h" style="padding-top:40px">
 <div class="wrap">
  <p class="kicker rv">{E(g['kicker'])}</p>
  <h2 id="gal-h" class="rv">{g['h']}</h2>
  <div class="gallery">''')
    for name, w, hh, cap in g['items']:
        a(f'<button type="button" class="rv" data-full="/assets/img/{name}.jpg"><figure style="margin:0">{img(name, '', w, hh)}<figcaption>{E(cap)}</figcaption></figure></button>')
    a(f'''</div>
 </div>
</section>''')

    # CONTACT
    c = t['contact']
    a(f'''
<section class="sec contact" id="contact" aria-labelledby="ct-h">
 <div class="wrap">
  <div class="contact-card rv">
   <div>
    <p class="kicker">{E(c['kicker'])}</p>
    <h2 id="ct-h">{c['h']}</h2>
    <p class="intro" style="color:rgba(246,238,244,.8)">{E(c['p'])}</p>
    <div class="ctas"><a class="btn btn-p" href="mailto:{PEOPLE['email']}">{ICON['mail']}{E(c['email_btn'])}</a>
    <a class="btn btn-g" href="/files/{t['kit_file']}" download>{ICON['dl']}{E(t['hero']['cta_kit'])}</a></div>
   </div>
   <div class="socials">
    <a href="mailto:{PEOPLE['email']}">{ICON['mail']}<span><b>{E(c['email'])}</b><small>{PEOPLE['email']}</small></span></a>
    <a href="{PEOPLE['links']['in']}" target="_blank" rel="noopener me">{ICON['in']}<span><b>LinkedIn</b><small>in/drwejdanh</small></span></a>
    <a href="{PEOPLE['links']['x']}" target="_blank" rel="noopener me">{ICON['x']}<span><b>X</b><small>@drwejdanh</small></span></a>
    <a href="{PEOPLE['links']['ig']}" target="_blank" rel="noopener me">{ICON['ig']}<span><b>Instagram</b><small>@{PEOPLE['ig_handle']}</small></span></a>
   </div>
  </div>
 </div>
</section>
</main>
<footer>
 <div class="wrap">
  <span>© <span id="yr">{datetime.date.today().year}</span> {E(t['name'])} · {E(t['footer'])}</span>
  {social('social social-sm')}
  <span><a href="{other['path']}" hreflang="{other['lang']}" lang="{other['lang']}">{E(t['switch'])}</a> · <a href="#top">{E(t['backtop'])}</a></span>
 </div>
</footer>
<div class="lb" role="dialog" aria-modal="true" aria-label="{E(g['h_plain'])}">
 <button class="x" type="button" aria-label="{E(t['close'])}">✕</button>
 <button class="nv prev" type="button" aria-label="{E(t['prev'])}">{'›' if rtl else '‹'}</button>
 <img alt=""><p></p>
 <button class="nv next" type="button" aria-label="{E(t['next'])}">{'‹' if rtl else '›'}</button>
</div>
<script src="/assets/js/site.js?v={PEOPLE['v']}" defer></script>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "4dbd217c6e164f3c98c4236a46cf1d13"}}'></script><script defer src="/assets/js/ev.js?v=1"></script>
</body>
</html>
''')
    out = '\n'.join(o)
    # relative links so the site works on any host or sub-path (canonical/og stay absolute)
    import re
    pre = '' if rtl else '../'
    out = re.sub(r'(\s(?:href|src|srcset|data-full|poster))="/(?!/)', lambda m: f'{m.group(1)}="{pre}', out)
    out = out.replace('href=""', 'href="./"')
    return out

def write(rel, s):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s); print('wrote', rel, len(s))

write('index.html', page('ar'))
write('en/index.html', page('en'))
BEACON = '''<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "4dbd217c6e164f3c98c4236a46cf1d13"}'></script><script defer src="/assets/js/ev.js?v=1"></script>'''
write('learn/index.html', learn.learn_page(SITE, PEOPLE['v'], T['ar']['name'], BEACON))
for _c in learn.ITEMS:
    write(f'learn/{_c["id"]}/index.html', learn.course_page(_c, SITE, PEOPLE['v'], T['ar']['name'], BEACON))
for _a in articles.ITEMS:
    write(f'articles/{_a["id"]}/index.html', articles.page(_a, SITE, PEOPLE['v'], T['ar']['name'], BEACON, learn.shell))
    if _a['id'] in articles.EN:
        write(f'en/articles/{_a["id"]}/index.html', articles.page_en(_a, SITE, PEOPLE['v'], T['en']['name'], BEACON, learn.shell))
LEARN_URLS = ''.join(f' <url><loc>{SITE}/articles/{_a["id"]}/</loc><lastmod>{_a["date"]}</lastmod></url>\n' + (f' <url><loc>{SITE}/en/articles/{_a["id"]}/</loc><lastmod>{_a["date"]}</lastmod></url>\n' if _a['id'] in articles.EN else '') for _a in articles.ITEMS) + ''.join(f' <url><loc>{SITE}/learn/{_c["id"]}/</loc><lastmod>{TODAY}</lastmod></url>\n' for _c in learn.ITEMS)
# Photos in which she appears, listed so Google Images links them to her name (no documents, no Prince photo).
SITEMAP_IMGS = ['hero-sahlgrenska', 'sahlgrenska-portrait', 'sahlgrenska-corridor', 'sahlgrenska-echo', 'sahlgrenska-monitor',
                'hero-national-day-95', 'saudi-national-day-95-2025', 'national-day-96-stockholm', 'speech-swedish-national-day-96',
                'esc-summit-basel', 'embassy-students-meeting', 'gothenburg-borsen-2025', 'qatar-national-day-2025',
                'qatar-national-day-2026', 'qatar-national-day-ambassador', 'uae-union-day-2025']
IMGX = ''.join(f'\n  <image:image><image:loc>{SITE}/assets/img/{n}.jpg</image:loc></image:image>' for n in SITEMAP_IMGS)
write('sitemap.xml', f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
 <url><loc>{SITE}/</loc><lastmod>{TODAY}</lastmod>
  <xhtml:link rel="alternate" hreflang="ar" href="{SITE}/"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}/en/"/><xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/>{IMGX}</url>
 <url><loc>{SITE}/en/</loc><lastmod>{TODAY}</lastmod>
  <xhtml:link rel="alternate" hreflang="ar" href="{SITE}/"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}/en/"/><xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/></url>
 <url><loc>{SITE}/learn/</loc><lastmod>{TODAY}</lastmod></url>
{LEARN_URLS}</urlset>
''')
write('robots.txt', f'User-agent: *\nAllow: /\nDisallow: /_build/\n\nSitemap: {SITE}/sitemap.xml\n')
write('site.webmanifest', json.dumps({"name": T['ar']['name'], "short_name": T['ar']['short'], "lang": "ar", "dir": "rtl",
  "start_url": "/", "display": "standalone", "background_color": "#221A26", "theme_color": "#221A26",
  "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]},
  ensure_ascii=False, indent=1))
write('404.html', f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>الصفحة غير موجودة · {E(T['ar']['name'])}</title><meta name="robots" content="noindex"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/css/site.css?v={PEOPLE['v']}"></head>
<body><main class="hero" style="text-align:center"><div class="wrap"><p class="eyebrow" style="margin-inline:auto"><span class="pulse"></span>404</p>
<h1 style="font-size:clamp(34px,5vw,60px)">الصفحة غير موجودة<span class="alt" lang="en">Page not found</span></h1>
<div class="ctas" style="justify-content:center"><a class="btn btn-p" href="/">الصفحة الرئيسية</a><a class="btn btn-g" href="/en/" lang="en">English</a></div></div></main><script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "4dbd217c6e164f3c98c4236a46cf1d13"}}'></script></body></html>
''')
