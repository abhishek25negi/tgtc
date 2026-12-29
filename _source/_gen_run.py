# -*- coding: utf-8 -*-
import os, json
from _gen_data import *
from _gen_build import *
from _gen_pages import *

OUTD = OUT

# ---------- pages ----------
build_home(); build_treks_index()
for t in TREKS: build_trek(t)
build_about(); build_contact(); build_credits(); build_404()

# ---------- logo / favicon ----------
def mark(bg=None, ink=DEODAR, trail=SNOW, accent=SUNRISE, vb="8 28 184 130", extra=""):
    b = ('<rect width="200" height="200" rx="44" fill="' + bg + '"></rect>') if bg else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="' + vb + '">' + b + extra +
            '<circle cx="156" cy="58" r="18" fill="' + accent + '"/>'
            '<path d="' + RIDGE + '" fill="' + ink + '"/>'
            '<path d="' + TRAIL + '" fill="' + trail + '"/></svg>')

open(os.path.join(OUTD, "assets/logo.svg"), "w").write(mark())
# favicon: mark reversed inside a dark rounded square
open(os.path.join(OUTD, "assets/favicon.svg"), "w").write(
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">'
  '<rect width="200" height="200" rx="44" fill="' + DEODAR + '"/>'
  '<g transform="translate(27.9,33) scale(0.72)">'
  '<circle cx="156" cy="58" r="18" fill="' + SUNRISE + '"/>'
  '<path d="' + RIDGE + '" fill="' + SNOW + '"/>'
  '<path d="' + TRAIL + '" fill="' + DEODAR + '"/></g></svg>')

# ---------- robots / sitemap / manifest / CNAME ----------
urls = ["/", "/treks.html", "/about.html", "/contact.html", "/photo-credits.html"] + ["/treks/%s.html" % t["slug"] for t in TREKS]
prio = {"/": "1.0", "/treks.html": "0.9"}
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    p = prio.get(u, "0.8" if u.startswith("/treks/") else "0.5")
    sm.append("  <url><loc>%s%s</loc><changefreq>monthly</changefreq><priority>%s</priority></url>" % (SITE, u, p))
sm.append("</urlset>")
open(os.path.join(OUTD, "sitemap.xml"), "w").write("\n".join(sm) + "\n")

open(os.path.join(OUTD, "robots.txt"), "w").write(
  "User-agent: *\nAllow: /\n\n"
  "# Keep working files out of the index\n"
  "Disallow: /scripts/\n\n"
  "Sitemap: " + SITE + "/sitemap.xml\n")

open(os.path.join(OUTD, "site.webmanifest"), "w").write(json.dumps({
  "name": NAME, "short_name": SHORT,
  "description": "Guided Himalayan treks in Garhwal, Uttarakhand.",
  "start_url": "/", "scope": "/", "display": "standalone",
  "background_color": SNOW, "theme_color": DEODAR,
  "icons": [{"src": "/assets/favicon.svg", "sizes": "any", "type": "image/svg+xml"},
            {"src": "/assets/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}]
}, indent=2) + "\n")

open(os.path.join(OUTD, "CNAME"), "w").write("tgtc.in\n")
open(os.path.join(OUTD, ".nojekyll"), "w").write("")
open(os.path.join(OUTD, ".gitignore"), "w").write(
  "# Photos pulled by scripts/fetch-photos.mjs — regenerate rather than commit if you prefer\n"
  "# assets/img/*.jpg\n\n"
  "node_modules/\n.DS_Store\nThumbs.db\n*.log\n")
print("pages + meta written")
