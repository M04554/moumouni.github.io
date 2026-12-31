"""Lit le profil Google Scholar (via SerpApi) et écrit publications.js."""
import json, os, sys, urllib.parse, urllib.request

params = urllib.parse.urlencode({
    "engine": "google_scholar_author", "author_id": os.environ["SCHOLAR_ID"],
    "sort": "pubdate", "num": 100, "api_key": os.environ["SERPAPI_KEY"]})
with urllib.request.urlopen("https://serpapi.com/search.json?" + params, timeout=60) as r:
    data = json.load(r)

pubs = [{"titre": a.get("title", ""), "auteurs": a.get("authors", ""),
         "revue": a.get("publication", ""), "annee": str(a.get("year", "")),
         "lien": a.get("link", "")} for a in data.get("articles", [])]
if not pubs:
    sys.exit("Aucun article reçu : publications.js n'est pas modifié.")

with open("publications.js", "w", encoding="utf-8") as f:
    f.write("const PUBLICATIONS = " + json.dumps(pubs, ensure_ascii=False, indent=2) + ";\n")
print(len(pubs), "publications enregistrées")
