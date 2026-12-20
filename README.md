# drwejdanalzahrani.com

Bilingual (Arabic / English) portfolio of Dr. Wejdan Alzahrani. Static site, no framework, hosted free on GitHub Pages.

## Edit content
All text lives in `_build/content.py`. After editing:

```bash
python3 _build/build.py
```

This regenerates `index.html`, `en/index.html`, `sitemap.xml`, `robots.txt`, `site.webmanifest` and `404.html`.
To move to another domain, change `SITE` at the top of `_build/content.py` and rebuild.

## Go live
1. Repo `wejdanalzahrani1.github.io` (Public) → Settings → Pages → Deploy from branch `main` / root.
2. Buy `drwejdanalzahrani.com`, add a `CNAME` file containing the domain, and point DNS to GitHub Pages
   (A records 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153; CNAME `www` → `wejdanalzahrani1.github.io`). Tick "Enforce HTTPS".
3. Google Search Console: add the domain, verify via DNS, submit `https://drwejdanalzahrani.com/sitemap.xml`. Same in Bing Webmaster Tools.
4. Put the site link in the bios of X, Instagram and LinkedIn.

Fonts: Alexandria and IBM Plex Sans Arabic (SIL OFL, see `assets/fonts/licenses`).
