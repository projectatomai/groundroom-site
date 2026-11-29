import json,re,subprocess,sys,unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dist"
URL="https://groundroom.com/"

class Page(HTMLParser):
 def __init__(self, path):
  super().__init__(convert_charrefs=True)
  self.tags=[]; self.feed(path.read_text())
 def handle_starttag(self, tag, attrs):
  self.tags.append((tag,dict(attrs)))

class GroundroomSite(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  subprocess.run([sys.executable,str(ROOT/"build.py")],check=True)
 def test_pages_and_footer(self):
  for route in ("","help/","privacy/"):
   page=OUT/route/"index.html"
   raw=page.read_text()
   tags=Page(page).tags
   self.assertEqual([a["href"] for t,a in tags if t=="link" and a.get("rel")=="canonical"],[URL+route])
   self.assertEqual(sum(t=="h1" for t,a in tags),1)
   self.assertIn(("main",{"id":"main"}),tags)
   self.assertEqual([a["content"] for t,a in tags if t=="meta" and a.get("property")=="og:image"],[URL+"assets/social-card.png"])
   payload=re.search(r'<script type="application/ld\+json">(.*?)</script>',raw).group(1)
   graph=json.loads(payload)["@graph"]
   self.assertTrue(any(d["@type"]=="WebPage" for d in graph))
   self.assertEqual(any(d["@type"]=="FAQPage" for d in graph), route=="help/")
   self.assertNotRegex(raw.lower(),r"script src=|gtag\(|google-analytics|gemini|plasticity|data-ga=|<form|powered by")
 def test_local_links_and_assets(self):
  for page in OUT.rglob("*.html"):
   for tag,a in Page(page).tags:
    for attr in ("src","href"):
     url=a.get(attr,"")
     if not url.startswith("/") or url.startswith("//"): continue
     path=OUT/urlparse(url).path.lstrip("/")
     if path.is_dir(): path=path/"index.html"
     self.assertTrue(path.is_file(),(page,tag,attr,url))
 def test_search_and_security(self):
  sitemap=ET.parse(OUT/"sitemap.xml")
  self.assertEqual([a.text for a in sitemap.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")],
                   [URL,URL+"help/",URL+"privacy/"])
  self.assertIn("Sitemap: "+URL+"sitemap.xml",(OUT/"robots.txt").read_text())
  self.assertIn("no public installer",(OUT/"llms.txt").read_text())
  self.assertIn("form-action 'none'",(OUT/"_headers").read_text())
  self.assertFalse((OUT/"download").exists())
  self.assertIn('content="noindex"',(OUT/"404.html").read_text())
