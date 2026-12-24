import json, urllib.request, xml.etree.ElementTree as ET
URL = ("https://export.arxiv.org/api/query?search_query=cat:cs.SE"
       "&sortBy=submittedDate&sortOrder=descending&max_results=12")
ns = {"a": "http://www.w3.org/2005/Atom"}
req = urllib.request.Request(URL, headers={"User-Agent": "vaelon.space research feed"})
root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())
items = []
for e in root.findall("a:entry", ns):
    text = lambda tag: " ".join((e.findtext(tag, "", ns)).split())
    names = [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)]
    items.append({"title": text("a:title"), "url": text("a:id").replace("http://", "https://"),
                  "date": text("a:published")[:10],
                  "authors": ", ".join(names[:3]) + (" et al." if len(names) > 3 else "")})
if items:  # keep the old file if arXiv returns nothing
    with open("research.json", "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=1)
