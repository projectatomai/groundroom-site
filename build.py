#!/usr/bin/env python3
"""Render clean, static Groundroom pages. No network calls or dependencies."""
from html import escape
from pathlib import Path
from urllib.parse import urljoin
import json, shutil

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"dist"
URL="https://groundroom.ai/"
NAME="Groundroom"
ROLES="https://projectatom.ai/jobs?from=groundroom.ai#apply"
DESC="Groundroom is an early native design project for planning rooms and gardens with editable 3D layouts."
PAGES={
 "": ("Groundroom | Plan rooms and gardens together",DESC),
 "help/": ("Groundroom | Questions and project scope","Learn what Groundroom is exploring, which devices are planned, and how to follow the project."),
 "privacy/": ("Groundroom | Website privacy","Groundroom’s informational site has no accounts, forms, analytics or design uploads."),
}
FAQ=(
 ("Can I download Groundroom?","No. Groundroom is in early development, and there is no public build or installer."),
 ("Which devices are planned?","Mac is the first prototype target. Native iPhone, iPad and Vision Pro experiences are planned, with no release dates announced."),
 ("Can I build a model from photos?","The project is exploring approximate, editable layouts from photos. A single exterior photo can inform a rough house model; several room photos can help with an initial interior. Neither replaces checking dimensions."),
 ("Will I need another design app?","The project aims to let people start from a house or room template and edit in Groundroom. STL is being considered as optional interchange, not a requirement."),
)
def e(s): return escape(str(s),quote=True)
def write(path, data):
 p=OUT/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(data,encoding="utf-8")
def page(route, body):
 title,desc=PAGES[route]; canonical=urljoin(URL,route)
 base={"@type":"WebPage","@id":canonical+"#page","url":canonical,"name":title,"description":desc,"isPartOf":{"@id":URL+"#site"}}
 graph=[{"@type":"WebSite","@id":URL+"#site","url":URL,"name":NAME},base]
 if route=="help/":
  graph.append({"@type":"FAQPage","@id":canonical+"#faqs","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]})
 schema=json.dumps({"@context":"https://schema.org","@graph":graph},separators=(",",":")).replace("<","\\u003c")
 return f"""<!doctype html>
<html lang="en">
<head>
 <meta charset="utf-8">
 <meta name="viewport" content="width=device-width, initial-scale=1">
 <title>{e(title)}</title>
 <meta name="description" content="{e(desc)}">
 <meta name="theme-color" content="#f6f2e8">
 <link rel="canonical" href="{canonical}">
 <link rel="icon" href="/assets/mark.svg" type="image/svg+xml">
 <link rel="stylesheet" href="/assets/site.css">
 <meta property="og:type" content="website">
 <meta property="og:site_name" content="Groundroom">
 <meta property="og:title" content="{e(title)}">
 <meta property="og:description" content="{e(desc)}">
 <meta property="og:url" content="{canonical}">
 <meta property="og:image" content="{URL}assets/social-card.png">
 <meta property="og:image:width" content="1200">
 <meta property="og:image:height" content="630">
 <meta property="og:image:alt" content="Illustration of a house and planting beds in a sample layout.">
 <meta name="twitter:card" content="summary_large_image">
 <meta name="twitter:title" content="{e(title)}">
 <meta name="twitter:description" content="{e(desc)}">
 <meta name="twitter:image" content="{URL}assets/social-card.png">
 <script type="application/ld+json">{schema}</script>
</head>
<body>
 <a class="skip" href="#main">Skip to content</a>
 <header class="site-header">
  <div class="wrap site-header-inner">
   <a class="brand-link" href="/" aria-label="Groundroom home"><img src="/assets/mark.svg" width="32" height="32" alt=""><span>Groundroom</span></a>
   <nav aria-label="Main">
    <a href="/#project">The project</a><a href="/help/">Questions</a><a class="nav-cta" href="{ROLES}">Contribute</a>
   </nav>
  </div>
 </header>
 <main id="main">{body}</main>
 <footer class="wrap site-footer">
  <a href="/" class="footer-brand">Groundroom</a>
  <p>An early native design project.</p>
  <nav aria-label="Footer"><a href="/help/">Questions</a><a href="/privacy/">Privacy</a><span>Hosted on Cloudflare</span></nav>
 </footer>
</body>
</html>
"""
def main():
 OUT.mkdir(exist_ok=True)
 shutil.copytree(ROOT/"assets",OUT/"assets",dirs_exist_ok=True)
 shutil.copyfile(ROOT/"_headers",OUT/"_headers")
 for route,body in {"":HOME,"help/":HELP,"privacy/":PRIVACY}.items():
  write(route+"index.html",page(route,body))
 write("404.html",page("","""<section class="wrap text-page"><h1>That page isn’t here.</h1><p>You can return to the Groundroom project.</p><a class="nav-cta" href="/">Back to Groundroom</a></section>""").replace("<title>Groundroom | Plan rooms and gardens together</title>","<title>Page not found | Groundroom</title>\n <meta name=\"robots\" content=\"noindex\">"))
 write("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f" <url><loc>{urljoin(URL,r)}</loc></url>\n" for r in PAGES)+"</urlset>\n")
 write("robots.txt","User-agent: *\nAllow: /\n\nSitemap: "+URL+"sitemap.xml\n")
 write("llms.txt",f"""# Groundroom

> Early native home and garden design project. There is no public installer.

Groundroom is exploring editable 3D layouts for indoor and outdoor spaces. The scope includes house and room templates, approximate photo-assisted models, plant placement, furniture swaps, and an optional shared asset library. Mac is the initial prototype; iPhone, iPad and Vision Pro are planned.

- [Project overview]({URL})
- [Questions and current availability]({URL}help/)
- [Privacy]({URL}privacy/)
- [Community contribution roles]({ROLES})
""")
 print(f"Built {len(PAGES)} canonical pages and a 404 in {OUT}")
HOME=f"""
 <section class="wrap hero" aria-labelledby="headline">
  <div class="hero-copy">
   <h1 id="headline">Plan the rooms.<br>Shape the garden.</h1>
   <p>Groundroom is a native design project for arranging interiors and gardens in one editable 3D plan.</p>
   <a class="button" href="#project">Explore the project</a>
  </div>
  <figure class="hero-art">
   <img src="/assets/garden-concept.webp" width="1200" height="630" alt="Illustration of a house and planting beds in a sample 3D layout.">
   <figcaption>Garden workspace concept. Not a product screenshot.</figcaption>
  </figure>
 </section>
 <section class="wrap project" id="project" aria-labelledby="project-title">
  <header><h2 id="project-title">Start with the space you have.</h2><p>Three ideas for the first Groundroom prototypes.</p></header>
  <ol class="work">
   <li><span aria-hidden="true">01</span><div><h3>Block out your home</h3><p>Start from a house or room template. The project is exploring editable 3D approximations from an exterior photo or a set of room photos, with dimensions you can check and adjust.</p></div></li>
   <li><span aria-hidden="true">02</span><div><h3>Try a different layout</h3><p>Move plants around the house, try another sofa, or borrow an outdoor piece for a different plan. The planned library reuses plants and furniture across projects.</p></div></li>
   <li><span aria-hidden="true">03</span><div><h3>Keep control of the design</h3><p>Optional ATOM design assistance is in scope. The editor is intended to stay useful without it, with suggestions you can review, decline or adjust.</p></div></li>
  </ol>
 </section>
 <section class="project-status" aria-labelledby="status-title"><div class="wrap status-inner">
   <div><h2 id="status-title">Early development</h2><p>Mac is the first prototype. Native iPhone, iPad and Vision Pro experiences are planned. There is no public build to download.</p></div>
   <a class="button button-dark" href="{ROLES}">See contribution roles</a>
 </div></section>
"""
HELP="""<article class="wrap text-page"><h1>Groundroom questions</h1>"""+''.join(f'<section><h2>{e(q)}</h2><p>{e(a)}</p></section>' for q,a in FAQ)+"""</article>"""
PRIVACY="""<article class="wrap text-page"><h1>Website privacy</h1>
<p>This is an informational website. It does not ask you to create an account, upload photos or floor plans, or enter your location. No analytics scripts or advertising trackers are included.</p>
<p>The host may handle routine connection information for security and delivery. Links to other sites are governed by those sites’ privacy policies.</p>
<p>Product privacy details will be documented separately before a public app release. Do not send private home photos or plans through public contribution channels.</p></article>"""
if __name__=="__main__":
 main()
