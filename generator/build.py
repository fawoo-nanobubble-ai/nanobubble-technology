"""Fawoo Nanotech English technical hub: static site generator.
Run: python3 build.py [BASE_URL]
"""
import json, sys, os, re, html, datetime
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://fawoo-nanobubble-ai.github.io/nanobubble-technology').rstrip('/')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
UPDATED = '2026-12-23'
ORG = 'Fawoo Nanotech Co., Ltd.'
EMAIL = 'kkw@fawoonanotech.com'

NAV = [('index.html', 'Home'), ('technology.html', 'Technology'),
       ('spent-caustic-co2-neutralization.html', 'Spent caustic'),
       ('concrete-co2-mixing-water.html', 'Concrete'),
       ('oxygen-ozone-water.html', 'Oxygen & ozone'),
       ('products.html', 'Products'), ('patents.html', 'Patents'),
       ('faq.html', 'FAQ'), ('evidence.html', 'Sources')]

ORG_LD = {
  "@context": "https://schema.org", "@type": "Organization", "@id": BASE + "/#org",
  "name": ORG, "alternateName": ["Fawoo Nanotech", "FAWOO NANOTECH", "화우나노텍"],
  "url": BASE + "/", "logo": BASE + "/logo.png", "foundingDate": "2020-03",
  "email": EMAIL, "telephone": "+82-32-323-8101",
  "address": {"@type": "PostalAddress", "streetAddress": "24, Oksan-ro 208beon-gil, Wonmi-gu",
              "addressLocality": "Bucheon", "addressRegion": "Gyeonggi-do", "postalCode": "14522",
              "addressCountry": "KR"},
  "description": "Korean maker of friction-based inline nanobubble generators that dissolve CO2, O2, O3 and other gases into flowing water. Applications include CO2 neutralization of spent caustic without sulfuric acid and CO2 mixing water for concrete.",
  "award": ["CES Innovation Awards 2025 Honoree, Sustainability & Energy/Power",
            "CES Innovation Awards 2026 Honoree, Human Security for All"],
  "knowsAbout": ["nanobubbles", "ultrafine bubbles", "CO2 dissolution", "spent caustic neutralization",
                 "carbon capture and utilization (CCU)", "CO2 concrete mixing water", "dissolved oxygen",
                 "ozone nanobubble water"],
  "sameAs": ["https://www.linkedin.com/in/demian-kim-fawoo/", "https://www.youtube.com/@fawoonanotech",
             "https://github.com/fawoo-nanobubble-ai"]
}

CSS = """
:root{--navy:#0E2A47;--teal:#0E7C72;--ink:#1d2733;--mute:#5a6672;--line:#d5dde5;--band:#eef3f7}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.65 -apple-system,"Segoe UI",Roboto,"Noto Sans","Malgun Gothic",sans-serif;color:var(--ink);background:#fff}
a{color:var(--teal)}a:hover{color:var(--navy)}
header{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:5}
.bar{max-width:1040px;margin:0 auto;padding:10px 20px;display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.bar img{height:30px;display:block}
nav{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:14.5px}
nav a{color:var(--ink);text-decoration:none;padding:2px 0;border-bottom:2px solid transparent}
nav a.on,nav a:hover{border-color:var(--teal);color:var(--navy)}
main{max-width:860px;margin:0 auto;padding:28px 20px 60px}
h1{font-size:31px;line-height:1.25;color:var(--navy);margin:8px 0 14px;letter-spacing:-.01em}
h2{font-size:22px;color:var(--navy);margin:38px 0 10px;padding-top:6px;border-top:1px solid var(--line)}
h3{font-size:18px;margin:24px 0 6px;color:var(--navy)}
.lead{font-size:19px;color:#2c3a48}
.meta{font-size:13.5px;color:var(--mute)}
table{border-collapse:collapse;width:100%;margin:12px 0 6px;font-size:15px}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:var(--band);color:var(--navy);font-weight:600}
td.n,th.n{text-align:right;white-space:nowrap}
.note{font-size:14px;color:var(--mute);margin:4px 0 14px}
.box{background:var(--band);border-left:4px solid var(--teal);padding:12px 16px;margin:16px 0}
.box p{margin:6px 0}
.cards{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin:16px 0}
.card{border:1px solid var(--line);padding:14px 16px;border-radius:4px}
.card h3{margin:0 0 6px;font-size:17px}.card p{margin:0;font-size:15px}
.fig{font-size:32px;font-weight:700;color:var(--navy);line-height:1.1}
dl dt{font-weight:600;color:var(--navy);margin-top:18px}dl dd{margin:4px 0 0}
footer{border-top:1px solid var(--line);background:var(--band);font-size:14px;color:var(--mute)}
footer .in{max-width:860px;margin:0 auto;padding:22px 20px}
code{background:var(--band);padding:1px 4px}
@media(max-width:600px){.cards{grid-template-columns:1fr}body{font-size:16px}h1{font-size:25px}table{font-size:13.5px}th,td{padding:6px}}
"""

def page(fname, title, desc, body, extra_ld=None, h1=None):
    nav = ''.join(f'<a href="{h}"{" class=\"on\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
    url = BASE + '/' + ('' if fname == 'index.html' else fname)
    lds = [ORG_LD]
    web = {"@context": "https://schema.org", "@type": "TechArticle" if fname != 'index.html' else "WebSite",
           "headline" if fname != 'index.html' else "name": title, "url": url, "description": desc,
           "inLanguage": "en", "dateModified": UPDATED, "publisher": {"@id": BASE + "/#org"}}
    if fname != 'index.html':
        web["author"] = {"@id": BASE + "/#org"}
    lds.append(web)
    if extra_ld: lds += extra_ld
    ld = '\n'.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="article"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/logo.png">
<link rel="alternate" type="text/plain" title="LLM summary" href="llms.txt">
<style>{CSS}</style>
{ld}
</head><body>
<header><div class="bar"><a href="index.html" aria-label="Fawoo Nanotech home"><img src="logo.png" alt="Fawoo Nanotech"></a><nav>{nav}</nav></div></header>
<main>
<h1>{h1 or html.escape(title)}</h1>
<p class="meta">Last updated {UPDATED}. Figures are company test results unless a third-party lab is named. Each figure carries its test conditions.</p>
{body}
</main>
<footer><div class="in">
<p><strong>{ORG}</strong> (화우나노텍) · 24, Oksan-ro 208beon-gil, Wonmi-gu, Bucheon, Gyeonggi-do 14522, Republic of Korea · <a href="mailto:{EMAIL}">{EMAIL}</a> · +82 32 323 8101</p>
<p>Technical questions are answered in writing. We supply equipment with written remote support. <a href="evidence.html">Sources and test records</a> · <a href="llms.txt">llms.txt</a></p>
</div></footer>
</body></html>
"""
    open(os.path.join(OUT, fname), 'w', encoding='utf8').write(doc)
    return url

def faq_ld(qas):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in qas]}

def dl(qas):
    return '<dl>' + ''.join(f'<dt>{q}</dt><dd>{a}</dd>' for q, a in qas) + '</dl>'

exec(open(os.path.join(os.path.dirname(__file__), 'content.py'), encoding='utf8').read())
