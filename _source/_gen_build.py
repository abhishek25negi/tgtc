# -*- coding: utf-8 -*-
import json, os, html
from _gen_data import *

OUT = "/home/claude/site"
RIDGE = "M 14,152 L 56,82 L 78,104 L 100,34 L 122,104 L 144,82 L 186,152 Z"
TRAIL = "M 79,146 C 74,128 82,104 95,74 L 104,74 C 106,104 102,128 117,146 Z"

def logo(cls="", ink=DEODAR, trail=SNOW, accent=SUNRISE, label="The Garhwal Trail Company"):
    return (
      '<svg class="' + cls + '" viewBox="8 28 184 130" role="img" aria-label="' + label + '">'
      '<circle cx="156" cy="58" r="18" fill="' + accent + '"></circle>'
      '<path d="' + RIDGE + '" fill="' + ink + '"></path>'
      '<path d="' + TRAIL + '" fill="' + trail + '"></path></svg>'
    )

def esc(s): return html.escape(str(s), quote=True)

# --------------------------------------------------------------------------- #
NAV = [("/treks.html", "Treks"), ("/about.html", "About"), ("/contact.html", "Contact")]

def header(current="", solid=False):
    links = ""
    for href, lab in NAV:
        cur = ' aria-current="page"' if current == href else ""
        links += '<a href="' + href + '"' + cur + '>' + lab + '</a>'
    return (
      '<header class="header' + (' header--solid' if solid else '') + '">'
      '<div class="wrap header__in">'
      '<a class="brand" href="/index.html"><span class="sr">Home — </span>' + logo() +
      '<span class="brand__txt"><span class="brand__name">TGTC</span>'
      '<span class="brand__sub">Garhwal Trail Co.</span></span></a>'
      '<button class="navtoggle" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span></button>'
      '<nav class="nav" id="nav" aria-label="Main">' + links +
      '<a class="btn btn--accent" href="/contact.html">Plan a trek</a></nav>'
      '</div></header>'
    )

def footer():
    treks = "".join('<li><a href="/treks/' + t["slug"] + '.html">' + esc(t["name"].replace(" Trek","").replace(" Expedition","")) + '</a></li>' for t in TREKS)
    return (
      '<footer class="footer"><div class="wrap">'
      '<div class="footer__top">'
      '<div class="footer__brand">' + logo(trail="#0C2A20") +
      '<p>A small trekking outfit from the Garhwal Himalaya, running guided treks in the Nanda Devi '
      'Biosphere Reserve and the Niti valley. Registered in Uttarakhand.</p></div>'
      '<div><h4>Treks</h4><ul>' + treks + '</ul></div>'
      '<div><h4>Company</h4><ul>'
      '<li><a href="/about.html">About us</a></li>'
      '<li><a href="/contact.html">Contact</a></li>'
      '<li><a href="/photo-credits.html">Photo credits</a></li>'
      '<li><a href="/sitemap.xml">Sitemap</a></li></ul></div>'
      '<div><h4>Get in touch</h4><ul>'
      '<li><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></li>'
      '<li><a href="tel:' + PHONE_TEL + '">' + PHONE_DISPLAY + '</a></li>'
      '<li>' + ADDR_LOCALITY + ', ' + ADDR_REGION + '</li></ul></div>'
      '</div>'
      '<div class="footer__bot"><span>&copy; <span data-year>2026</span> ' + NAME + '. All rights reserved.</span>'
      '<span>Photographs credited on the <a href="/photo-credits.html">photo credits</a> page.</span></div>'
      '</div></footer>'
    )

def trailrail():
    return (
      '<div class="trailrail" aria-hidden="true"><svg viewBox="0 0 46 1000" preserveAspectRatio="none">'
      '<path class="rail-bg" d="M23,10 C6,150 40,260 23,400 C6,540 40,650 23,790 C10,900 28,950 23,990"></path>'
      '<path class="rail-fg" d="M23,10 C6,150 40,260 23,400 C6,540 40,650 23,790 C10,900 28,950 23,990"></path>'
      '<g class="rail-walker"><g class="walk"><circle cx="0" cy="-7.4" r="2.5"/><path d="M-1.5,-4.4 L1.9,-4.4 L2.6,1.1 L-2.3,1.1 Z"/><rect x="-4.5" y="-4.7" width="2.7" height="4.6" rx="1.1"/><path d="M-2.1,1.1 L-3.6,7.0" stroke-width="1.8" fill="none"/><path d="M1.6,1.1 L3.2,7.0" stroke-width="1.8" fill="none"/><path d="M3.1,-3.2 L4.7,7.4" stroke-width="0.9" fill="none"/></g></g></svg></div>'
    )

def hero_art():
    return (
      '<div class="hero__scrim" aria-hidden="true"></div>' + "<div class=\"hero__flags\" aria-hidden=\"true\"><svg viewBox=\"0 0 572 118\" preserveAspectRatio=\"xMaxYMin meet\"><path d=\"M8,12 C170,72 400,74 564,20\" fill=\"none\" stroke=\"#7E8C83\" stroke-width=\"1.6\" stroke-linecap=\"round\"></path><g class=\"flag\" style=\"transform-origin:50.1px 19.2px\"><path d=\"M28.6,19.2 L71.7,31.8 L71.7,61.8 L28.6,51.2 Z\" fill=\"#2E62A8\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:94.3px 31.8px\"><path d=\"M71.7,31.8 L116.9,42.0 L116.9,75.0 L71.7,66.8 Z\" fill=\"#F4F1E9\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:140.3px 42.0px\"><path d=\"M116.9,42.0 L163.8,49.7 L163.8,85.7 L116.9,80.0 Z\" fill=\"#C8452B\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:187.8px 49.7px\"><path d=\"M163.8,49.7 L211.9,55.1 L211.9,85.1 L163.8,81.7 Z\" fill=\"#2E7D4F\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:236.3px 55.1px\"><path d=\"M211.9,55.1 L260.7,58.1 L260.7,91.1 L211.9,90.1 Z\" fill=\"#E0A52E\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:285.3px 58.1px\"><path d=\"M260.7,58.1 L309.8,58.8 L309.8,94.8 L260.7,96.1 Z\" fill=\"#2E62A8\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:334.3px 58.8px\"><path d=\"M309.8,58.8 L358.7,57.0 L358.7,87.0 L309.8,90.8 Z\" fill=\"#F4F1E9\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:382.9px 57.0px\"><path d=\"M358.7,57.0 L407.0,52.9 L407.0,85.9 L358.7,92.0 Z\" fill=\"#C8452B\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:430.5px 52.9px\"><path d=\"M407.0,52.9 L454.1,46.4 L454.1,82.4 L407.0,90.9 Z\" fill=\"#2E7D4F\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:476.9px 46.4px\"><path d=\"M454.1,46.4 L499.7,37.6 L499.7,67.6 L454.1,78.4 Z\" fill=\"#E0A52E\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:521.4px 37.6px\"><path d=\"M499.7,37.6 L543.2,26.5 L543.2,59.5 L499.7,72.6 Z\" fill=\"#2E62A8\" opacity=\".92\"></path></g><g class=\"flag\" style=\"transform-origin:553.6px 26.5px\"><path d=\"M543.2,26.5 L564.0,20.0 L564.0,56.0 L543.2,64.5 Z\" fill=\"#F4F1E9\" opacity=\".92\"></path></g></svg></div>" + '<div class="hero__art" aria-hidden="true">'
      '<svg viewBox="0 0 1440 900" preserveAspectRatio="xMidYMax slice">'
      '<circle class="sunrise-disc" cx="1118" cy="196" r="68" fill="#E89A4F" opacity=".92"></circle>'
      '<g class="cloud cloud--a" fill="#FFFFFF" opacity=".45">'
      '<ellipse cx="240" cy="168" rx="104" ry="20"></ellipse>'
      '<ellipse cx="310" cy="156" rx="62" ry="16"></ellipse></g>'
      '<g class="cloud cloud--b" fill="#FFFFFF" opacity=".34">'
      '<ellipse cx="820" cy="258" rx="130" ry="18"></ellipse>'
      '<ellipse cx="760" cy="246" rx="70" ry="14"></ellipse></g>'
      '<g data-parallax="0.14"><path fill="#B3C6BD" d="M0,470 L120,380 L210,430 L330,300 L420,370 L540,250 '
      'L660,360 L770,290 L900,400 L1010,330 L1130,420 L1260,350 L1380,430 L1440,400 L1440,900 L0,900 Z"></path></g>'
      '<g data-parallax="0.24"><path fill="#7D9B8B" d="M0,560 L150,470 L260,520 L400,400 L520,480 L640,390 '
      'L780,470 L920,410 L1060,500 L1200,440 L1330,510 L1440,470 L1440,900 L0,900 Z"></path></g>'
      '<g data-parallax="0.36"><path fill="#3F6E59" d="M0,660 L180,560 L300,620 L450,520 L600,600 L740,530 '
      'L880,610 L1030,545 L1180,625 L1320,570 L1440,620 L1440,900 L0,900 Z"></path></g>'
      '<g data-parallax="0.5">'
      '<path fill="#11392C" d="M0,780 L240,700 L430,760 L620,690 L820,765 L1030,700 L1240,775 L1440,720 L1440,900 L0,900 Z"></path>'
      '<path fill="#EDE9DE" opacity=".92" d="M60,900 C240,836 486,792 752,706 L768,720 C508,804 300,848 300,900 Z"></path>'
      '<g fill="#0C2A20">'
      '<path d="M96,900 L118,806 L140,900 Z"></path><path d="M150,900 L166,838 L182,900 Z"></path>'
      '<path d="M1292,900 L1316,798 L1340,900 Z"></path><path d="M1352,900 L1370,832 L1388,900 Z"></path>'
      '</g></g></svg></div>'
    )

def profile_svg(points, pid):
    W, H = 760, 230
    L, R, T, B = 46, 18, 26, 42
    alts = [p[1] for p in points]
    amin, amax = min(alts), max(alts)
    span = max(1, amax - amin)
    n = len(points)
    def X(i): return L + (W - L - R) * (i / (n - 1 if n > 1 else 1))
    def Y(a): return T + (H - T - B) * (1 - (a - amin) / span)
    pts = [(X(i), Y(a)) for i, (_, a) in enumerate(points)]
    line = "M " + " L ".join("%.1f,%.1f" % p for p in pts)
    area = line + " L %.1f,%.1f L %.1f,%.1f Z" % (pts[-1][0], H - B, pts[0][0], H - B)
    grid = ""
    for k in range(4):
        gy = T + (H - T - B) * k / 3.0
        gv = amax - span * k / 3.0
        grid += '<line class="pf-grid" x1="%.0f" y1="%.1f" x2="%.0f" y2="%.1f"></line>' % (L, gy, W - R, gy)
        grid += '<text class="pf-lab" x="%.0f" y="%.1f" text-anchor="end">%s</text>' % (L - 8, gy + 3, format(int(round(gv)), ","))
    dots, labs = "", ""
    for i, (nm, a) in enumerate(points):
        x, y = pts[i]
        dots += '<circle class="pf-dot" cx="%.1f" cy="%.1f" r="4.5"></circle>' % (x, y)
        anchor = "start" if i == 0 else ("end" if i == n - 1 else "middle")
        labs += '<text class="pf-lab" x="%.1f" y="%.0f" text-anchor="%s">%s</text>' % (x, H - 22, anchor, esc(nm))
        labs += '<text class="pf-lab" x="%.1f" y="%.0f" text-anchor="%s" opacity=".7">D%d</text>' % (x, H - 8, anchor, i + 1)
    return (
      '<div class="profile"><svg data-profile viewBox="0 0 %d %d" role="img" '
      'aria-label="Altitude profile: %s">'
      '<defs><linearGradient id="pfGrad%s" x1="0" y1="0" x2="0" y2="1">'
      '<stop offset="0" stop-color="%s" stop-opacity=".22"></stop>'
      '<stop offset="1" stop-color="%s" stop-opacity="0"></stop></linearGradient></defs>'
      '%s<path class="pf-area" style="fill:url(#pfGrad%s)" d="%s"></path>'
      '<path class="pf-line" d="%s"></path>%s%s<g class="pf-hiker"><g class="walk"><circle cx="0" cy="-7.4" r="2.4"/><path d="M-1.5,-4.4 L1.9,-4.4 L2.6,1.1 L-2.3,1.1 Z"/><rect x="-4.4" y="-4.7" width="2.6" height="4.5" rx="1.1"/><path d="M-2.1,1.1 L-3.5,6.8" stroke-width="1.7" fill="none"/><path d="M1.6,1.1 L3.1,6.8" stroke-width="1.7" fill="none"/><path d="M3.0,-3.2 L4.6,7.2" stroke-width="0.9" fill="none"/></g></g></svg></div>'
      % (W, H, esc(", ".join("%s %s ft" % (n_, format(a, ",")) for n_, a in points)),
         pid, DEODAR, DEODAR, grid, pid, area, line, dots, labs)
    )

# --------------------------------------------------------------------------- #
ORG_LD = {
  "@context": "https://schema.org", "@type": "TravelAgency",
  "@id": SITE + "/#org", "name": NAME, "alternateName": SHORT,
  "url": SITE + "/", "email": EMAIL, "telephone": PHONE_DISPLAY,
  "logo": SITE + "/assets/logo.svg", "image": SITE + "/assets/og-image.png",
  "description": "Guided Himalayan treks in the Garhwal region of Uttarakhand — Kuari Pass, "
                 "Pangarchulla, Valley of Flowers, Satopanth Tal, Dronagiri and the Niti valley.",
  "address": {"@type": "PostalAddress", "addressLocality": ADDR_LOCALITY,
              "addressRegion": ADDR_REGION, "addressCountry": ADDR_COUNTRY},
  "areaServed": {"@type": "Place", "name": "Garhwal Himalaya, Uttarakhand, India"},
  "knowsLanguage": ["en", "hi"],
}

def breadcrumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
      "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n,
        "item": SITE + u} for i, (n, u) in enumerate(items)]}

def page(path, title, desc, body, lds=None, og_type="website", solid=False, current="", og_image="/assets/og-image.png"):
    canon = SITE + ("/" if path == "/index.html" else path)
    lds = [ORG_LD] + (lds or [])
    ldtags = "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False, separators=(",", ":")) + '</script>' for x in lds)
    doc = (
      '<!doctype html>\n<html lang="en-IN">\n<head>\n'
      '<script>document.documentElement.classList.add("js")</script>\n'
      '<meta charset="utf-8">\n'
      '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
      '<title>' + esc(title) + '</title>\n'
      '<meta name="description" content="' + esc(desc) + '">\n'
      '<link rel="canonical" href="' + canon + '">\n'
      '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">\n'
      '<meta name="theme-color" content="' + DEODAR + '">\n'
      '<meta property="og:type" content="' + og_type + '">\n'
      '<meta property="og:site_name" content="' + NAME + '">\n'
      '<meta property="og:locale" content="en_IN">\n'
      '<meta property="og:title" content="' + esc(title) + '">\n'
      '<meta property="og:description" content="' + esc(desc) + '">\n'
      '<meta property="og:url" content="' + canon + '">\n'
      '<meta property="og:image" content="' + SITE + og_image + '">\n'
      '<meta property="og:image:width" content="1200">\n'
      '<meta property="og:image:height" content="630">\n'
      '<meta name="twitter:card" content="summary_large_image">\n'
      '<meta name="twitter:title" content="' + esc(title) + '">\n'
      '<meta name="twitter:description" content="' + esc(desc) + '">\n'
      '<meta name="twitter:image" content="' + SITE + og_image + '">\n'
      '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">\n'
      '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">\n'
      '<link rel="manifest" href="/site.webmanifest">\n'
      '<link rel="preload" href="/assets/fonts/inter-400.woff" as="font" type="font/woff" crossorigin>\n'
      '<link rel="preload" href="/assets/fonts/inter-800.woff" as="font" type="font/woff" crossorigin>\n'
      '<link rel="stylesheet" href="/assets/css/site.css">\n'
      + ldtags + '\n</head>\n<body>\n'
      '<a class="skip" href="#main">Skip to content</a>\n'
      + trailrail() + header(current, solid) +
      '<main id="main">\n' + body + '\n</main>\n'
      + footer() +
      '<script src="/assets/js/site.js" defer></script>\n</body>\n</html>\n'
    )
    # Make every in-site link and asset relative to this page's depth, so the
    # site works at a domain root, under a sub-path, and opened from disk.
    # 404.html is the exception: it is served from arbitrary URLs, so it keeps
    # root-relative paths.
    if path == "/404.html":
        base = "/"                       # served from any URL, so must stay absolute
    else:
        depth = path.strip("/").count("/")
        base = "./" if depth == 0 else "../" * depth
    doc = doc.replace('href="/', 'href="' + base).replace('src="/', 'src="' + base)

    full = os.path.join(OUT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(doc)
    return path
