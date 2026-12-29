# -*- coding: utf-8 -*-
import json, os
from _gen_data import *
from _gen_build import *

def icon(d, extra=""):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + extra + '</svg>')
IC = {
 "peak":  icon('<path d="M3 20l6-11 4 6 2-3 6 8z"/><path d="M9 9l1.6-2.8"/>'),
 "guide": icon('<circle cx="12" cy="7" r="3"/><path d="M5 21v-1a7 7 0 0114 0v1"/>'),
 "shield":icon('<path d="M12 3l7 3v6c0 4.4-3 7.8-7 9-4-1.2-7-4.6-7-9V6z"/><path d="M9.5 12l1.8 1.8 3.4-3.6"/>'),
 "group": icon('<circle cx="9" cy="8" r="3"/><path d="M2 20v-1a6 6 0 017.5-5.8"/><circle cx="17" cy="10" r="2.5"/><path d="M14 20v-.5a4 4 0 018 0V20"/>'),
 "leaf":  icon('<path d="M20 4C9 4 4 9.5 4 16v4"/><path d="M20 4c0 9-5.5 13-12 13"/>'),
 "pack":  icon('<path d="M8 7V5a4 4 0 018 0v2"/><rect x="4" y="7" width="16" height="14" rx="3"/><path d="M9 12h6"/>'),
 "route": icon('<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 6H14a4 4 0 010 8H10a4 4 0 000 8h5.5"/>'),
 "clock": icon('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>'),
}
STAR = ('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L10 '
        '14.9 4.8 17.6l1-5.8L1.5 7.7l5.9-.9z"/></svg>')


# --- one distinct illustration per trek, used until a photograph is dropped in ---
ART = [
 # Kuari Pass — the classic three-peak ridge
 dict(sun=(325,70,28), back="M0,200 L70,120 L120,165 L190,95 L250,160 L310,115 L400,185 L400,300 L0,300 Z",
      front="M0,245 L80,195 L160,235 L240,190 L330,240 L400,210 L400,300 L0,300 Z", mid="#1C5240", extra=""),
 # Pangarchulla — one dominant summit
 dict(sun=(80,72,24), back="M0,215 L90,160 L150,185 L215,60 L290,175 L340,140 L400,200 L400,300 L0,300 Z",
      front="M0,255 L100,210 L190,250 L280,205 L370,250 L400,235 L400,300 L0,300 Z", mid="#1C5240", extra=""),
 # Valley of Flowers — soft rolling meadow
 dict(sun=(300,62,26), back="M0,210 C60,165 110,195 170,170 C230,145 280,190 340,165 C370,152 390,168 400,162 L400,300 L0,300 Z",
      front="M0,255 C70,225 130,255 200,235 C270,215 330,250 400,230 L400,300 L0,300 Z", mid="#276B4F", extra=""),
 # Satopanth — jagged peaks above a lake
 dict(sun=(60,62,22), back="M0,190 L55,105 L95,150 L140,75 L195,155 L240,110 L290,165 L345,120 L400,180 L400,300 L0,300 Z",
      front="M0,240 L90,195 L170,238 L250,192 L340,242 L400,215 L400,300 L0,300 Z", mid="#1C5240",
      extra='<ellipse cx="200" cy="281" rx="126" ry="15" fill="#2F6B52" opacity=".55"></ellipse>'),
 # Dronagiri — steep twin faces
 dict(sun=(340,85,22), back="M0,225 L75,150 L130,190 L185,80 L245,185 L300,135 L400,205 L400,300 L0,300 Z",
      front="M0,262 L95,205 L185,255 L275,200 L365,252 L400,235 L400,300 L0,300 Z", mid="#1C5240", extra=""),
 # Niti — wide, low, big sky
 dict(sun=(310,95,30), back="M0,235 L90,200 L170,225 L260,195 L340,222 L400,205 L400,300 L0,300 Z",
      front="M0,268 L110,245 L220,268 L330,246 L400,262 L400,300 L0,300 Z", mid="#1C5240", extra=""),
]
def art(i, cls="ph"):
    a = ART[i % len(ART)]
    sx, sy, sr = a["sun"]
    return ('<svg class="' + cls + '" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<rect width="400" height="300" fill="#11392C"></rect>'
            '<circle cx="%d" cy="%d" r="%d" fill="#D97B29" opacity=".85"></circle>' % (sx, sy, sr) +
            '<path fill="' + a["mid"] + '" d="' + a["back"] + '"></path>'
            '<path fill="#0C2A20" d="' + a["front"] + '"></path>' + a["extra"] + '</svg>')


def traildiv():
    """A dashed route that draws itself as you scroll past — the map-line motif."""
    d = "M 0,34 C 140,34 180,8 320,8 C 470,8 520,38 680,38 C 830,38 880,10 1030,10 C 1140,10 1180,30 1240,30"
    return ('<div class="traildiv" aria-hidden="true">'
            '<svg viewBox="0 0 1240 46" preserveAspectRatio="none" data-traildiv>'
            '<path class="td-line" d="' + d + '"></path>'
            '<path class="td-draw" d="' + d + '"></path>'
            '<circle class="td-pin" cx="0" cy="34" r="3.4"></circle>'
            '<circle class="td-pin" cx="1240" cy="30" r="3.4"></circle>'
            '</svg></div>')

def grade_chip(g):
    k = g.lower()
    cls = "chip--easy" if "easy" in k and "moder" not in k else ("chip--hard" if "diff" in k else "chip--mod")
    return '<span class="chip ' + cls + '">' + esc(g) + '</span>'

def trek_card(t, delay=0):
    return (
      '<article class="card reveal" data-d="' + str(delay) + '" data-trek data-grade="' + t["grade_key"] + '">'
      '<div class="card__media">'
      + art(TREKS.index(t)) +
      '<img src="/assets/img/' + t["slug"] + '.jpg" alt="' + esc(t["name"]) + ', ' + esc(t["base"]) + ', Uttarakhand" '
      'loading="lazy" decoding="async" width="400" height="300">'
      '<span class="card__badge">' + esc(t["days"]) + '</span>'
      '<span class="card__alt">' + esc(t["alt_ft"]) + '</span>'
      '</div>'
      '<div class="card__body">'
      '<h3><a href="/treks/' + t["slug"] + '.html">' + esc(t["name"]) + '</a></h3>'
      '<p class="card__desc">' + esc(t["tagline"]) + '</p>'
      '<div class="card__meta">' + grade_chip(t["grade"]) +
      '<span class="chip">' + esc(t["distance"]) + '</span>'
      '<span class="chip">Base: ' + esc(t["base"].split(",")[0]) + '</span></div>'
      '</div></article>'
    )

REVIEW_NOTE = ('<!-- Replace each [REVIEW] block with a real review from a real trekker, with their '
               'permission. Do not publish invented reviews. -->')
def review(i):
    return ('<figure class="quote reveal" data-d="' + str(i) + '">'
            '<div class="stars">' + STAR * 5 + '</div>'
            '<blockquote><p>[PASTE A REAL REVIEW HERE — two or three sentences in the trekker\u2019s own words.]</p></blockquote>'
            '<figcaption><span class="av">?</span><span>[NAME] &middot; [TREK], [MONTH YEAR]</span></figcaption>'
            '</figure>')

# =========================================================================== #
#  HOME
# =========================================================================== #
def build_home():
    cards = "".join(trek_card(t, i % 4) for i, t in enumerate(TREKS))
    body = (
      '<section class="hero">' + hero_art() +
      '<div class="wrap hero__in">'
      '<p class="eyebrow">Joshimath &middot; Chamoli &middot; Uttarakhand</p>'
      '<h1>Garhwal, walked by the people who <em>grew up in it</em>.</h1>'
      '<p class="hero__lede">Small guided groups on the trails above Joshimath — Kuari Pass, Pangarchulla, '
      'the Valley of Flowers, Satopanth Tal and the Niti valley. Led by guides from these villages.</p>'
      '<div class="hero__cta">'
      '<a class="btn btn--accent" href="/treks.html">See the treks'
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
      'stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg></a>'
      '<a class="btn btn--ghost" href="/contact.html">Talk to us</a></div>'
      '<div class="hero__facts">'
      '<div class="hero__fact"><b data-count="6">6</b><span>Routes</span></div>'
      '<div class="hero__fact"><b>12</b><span>Max group size</span></div>'
      '<div class="hero__fact"><b>1:4</b><span>Guide to trekker</span></div>'
      '<div class="hero__fact"><b>15,100<span class="sr"> feet</span></b><span>Highest point</span></div>'
      '</div></div>'
      '<div class="scrollcue">Scroll<i></i></div>'
      '</section>'

      '<section class="section"><div class="wrap">'
      '<div class="sechead sechead--row">'
      '<div><p class="eyebrow">The treks</p><h2>Six routes out of one valley</h2>'
      '<p class="lede">Everything we run starts within a few hours of Joshimath, in and around the Nanda Devi '
      'Biosphere Reserve. That is deliberate — we would rather know six trails completely than thirty badly.</p></div>'
      '<a class="btn btn--ghost" href="/treks.html">All treks</a></div>'
      '<div class="grid grid--treks">' + cards + '</div>'
      '</div></section>'

      + traildiv() +

      '<section class="section band"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Why us</p>'
      '<h2>Local guides, small groups, honest grading</h2>'
      '<p class="lede">We are a Garhwali outfit, not a booking platform. The people who walk with you are from '
      'Joshimath, Dronagiri and the Niti villages.</p></div>'
      '<div class="feats">'
      '<div class="feat reveal"><div class="feat__ic">' + IC["guide"] + '</div>'
      '<h3>Guides from this valley</h3><p>Every lead guide was born within 50 km of the trailhead. They know '
      'which nullah floods, which family will open a kitchen at 9 pm, and what the weather is about to do.</p></div>'
      '<div class="feat reveal" data-d="1"><div class="feat__ic">' + IC["group"] + '</div>'
      '<h3>Twelve people, maximum</h3><p>One lead guide and an assistant for every four trekkers. Small enough '
      'that nobody walks alone and the mountain stays quiet.</p></div>'
      '<div class="feat reveal" data-d="2"><div class="feat__ic">' + IC["shield"] + '</div>'
      '<h3>Altitude taken seriously</h3><p>Pulse oximeter checks every evening above 10,000 ft, bottled oxygen '
      'and a pressure bag on high departures, and a satellite communicator on every trek.</p></div>'
      '<div class="feat reveal" data-d="3"><div class="feat__ic">' + IC["leaf"] + '</div>'
      '<h3>Everything comes back down</h3><p>We carry out what we carry in, including other people\u2019s litter. '
      'No single-use plastic on any departure, and homestays before hotels wherever the village has them.</p></div>'
      '</div></div></section>'

      '<section class="section"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">How it works</p><h2>From first email to the trailhead</h2></div>'
      '<div class="feats">'
      '<div class="feat reveal"><div class="feat__ic">' + IC["route"] + '</div><h3>1 &middot; Pick a route</h3>'
      '<p>Tell us your dates and what you have walked before. If a trek is wrong for you we will say so and '
      'suggest another.</p></div>'
      '<div class="feat reveal" data-d="1"><div class="feat__ic">' + IC["clock"] + '</div><h3>2 &middot; Get ready</h3>'
      '<p>We send a fitness plan four to six weeks out, a kit list, and the permit paperwork for your trek.</p></div>'
      '<div class="feat reveal" data-d="2"><div class="feat__ic">' + IC["pack"] + '</div><h3>3 &middot; Meet in Joshimath</h3>'
      '<p>Kit check and briefing the evening before. Anything you are missing, we rent locally.</p></div>'
      '<div class="feat reveal" data-d="3"><div class="feat__ic">' + IC["peak"] + '</div><h3>4 &middot; Walk</h3>'
      '<p>Your guide sets the pace from the slowest person in the group, not the fastest.</p></div>'
      '</div></div></section>'

      '<section class="section section--tight"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Trekkers</p><h2>What people say</h2></div>'
      + REVIEW_NOTE +
      '<div class="quotes">' + review(0) + review(1) + review(2) + '</div>'
      '</div></section>'

      '<section class="section"><div class="wrap">'
      '<div class="cta reveal">'
      '<h2>Thinking about a season in Garhwal?</h2>'
      '<p>Tell us when you can travel and what you have walked before. We will come back with one or two routes '
      'that actually fit, and the honest version of how hard they are.</p>'
      '<div class="cta__btns"><a class="btn btn--accent" href="/contact.html">Plan a trek</a>'
      '<a class="btn btn--on-dark" href="mailto:' + EMAIL + '">' + EMAIL + '</a></div>'
      '</div></div></section>'
    )
    ld = {"@context":"https://schema.org","@type":"WebSite","@id":SITE+"/#website","url":SITE+"/",
          "name":NAME,"publisher":{"@id":SITE+"/#org"},"inLanguage":"en-IN"}
    itemlist = {"@context":"https://schema.org","@type":"ItemList","name":"Treks",
      "itemListElement":[{"@type":"ListItem","position":i+1,"name":t["name"],
        "url":SITE+"/treks/"+t["slug"]+".html"} for i,t in enumerate(TREKS)]}
    page("/index.html", "Garhwal Himalaya Treks from Joshimath | The Garhwal Trail Company",
         "Guided treks in the Garhwal Himalaya — Kuari Pass, Pangarchulla Peak, Valley of Flowers, Satopanth Tal, "
         "Dronagiri and the Niti valley. Local guides, groups of 12, run out of Joshimath, Uttarakhand.",
         body, lds=[ld, itemlist])

# =========================================================================== #
#  TREKS INDEX
# =========================================================================== #
def build_treks_index():
    cards = "".join(trek_card(t, i % 4) for i, t in enumerate(TREKS))
    body = (
      '<section class="hero hero--page">' + hero_art() +
      '<div class="wrap hero__in">'
      '<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="/index.html">Home</a></li><li>Treks</li></ol></nav>'
      '<h1>Six treks in the Nanda Devi country</h1>'
      '<p class="hero__lede">From a gentle five-day journey up the Niti valley to a 15,069 ft summit. '
      'Grades here are honest — we would rather lose a booking than put you on the wrong trail.</p>'
      '</div></section>'
      '<section class="section"><div class="wrap">'
      '<div class="filters" data-filter-bar role="group" aria-label="Filter treks by grade">'
      '<button class="btn btn--accent" data-f="all" aria-pressed="true">All treks</button>'
      '<button class="btn btn--ghost" data-f="easy" aria-pressed="false">Easy</button>'
      '<button class="btn btn--ghost" data-f="moderate" aria-pressed="false">Moderate</button>'
      '<button class="btn btn--ghost" data-f="difficult" aria-pressed="false">Difficult</button></div>'
      '<div class="grid grid--treks">' + cards + '</div>'
      '</div></section>'
      '<section class="section section--tight"><div class="wrap"><div class="cta reveal">'
      '<h2>Not sure which one?</h2><p>Send us your dates and your walking history. We will tell you which of '
      'these six fits — and which does not.</p>'
      '<div class="cta__btns"><a class="btn btn--accent" href="/contact.html">Ask us</a></div>'
      '</div></div></section>'
    )
    ld = breadcrumbs([("Home","/index.html"),("Treks","/treks.html")])
    page("/treks.html", "Garhwal Treks — Kuari Pass, Pangarchulla, Valley of Flowers | TGTC",
         "All six guided treks from The Garhwal Trail Company: Kuari Pass, Pangarchulla Peak, Valley of Flowers, "
         "Satopanth Tal, Dronagiri village and the Niti valley. Grades, altitudes, seasons and itineraries.",
         body, lds=[ld], current="/treks.html")

# =========================================================================== #
#  TREK DETAIL
# =========================================================================== #
def build_trek(t):
    slug = t["slug"]; url = "/treks/" + slug + ".html"
    intro = "".join("<p>" + esc(p) + "</p>" for p in t["intro"])
    hl = "".join(
      '<div class="feat reveal" data-d="' + str(i % 4) + '"><div class="feat__ic">' + IC["peak"] + '</div>'
      '<h3>' + esc(h) + '</h3><p>' + esc(d) + '</p></div>' for i, (h, d) in enumerate(t["highlights"]))
    itin = ""
    for i, (title, kind, meta, txt) in enumerate(t["itinerary"]):
        itin += ('<li><span class="itin__n">D' + str(i + 1) + '</span>'
                 '<h3>' + esc(title) + '</h3><p>' + esc(txt) + '</p>'
                 '<div class="itin__meta"><span class="chip">' + esc(kind) + '</span>'
                 '<span class="chip">' + esc(meta) + '</span></div></li>')
    faqs = "".join(
      '<details' + (' open' if i == 0 else '') + '><summary>' + esc(q) + '</summary>'
      '<div class="acc__body"><p>' + esc(a) + '</p></div></details>' for i, (q, a) in enumerate(t["faqs"]))
    facts = [("Altitude", t["alt_ft"] + " / " + t["alt_m"]), ("Duration", t["days"]),
             ("Grade", t["grade"]), ("On foot", t["distance"]),
             ("Base", t["base"]), ("Season", t["season"]), ("Age", t["age"] + " years"),
             ("From", "\u20b9[SET PRICE]")]
    factrow = "".join('<div><dt>' + esc(k) + '</dt><dd>' + esc(v) + '</dd></div>' for k, v in facts)

    body = (
      '<section class="hero hero--page">' + hero_art() +
      '<div class="wrap hero__in">'
      '<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="/index.html">Home</a></li>'
      '<li><a href="/treks.html">Treks</a></li><li>' + esc(t["name"]) + '</li></ol></nav>'
      '<h1>' + esc(t["name"]) + '</h1>'
      '<p class="hero__lede">' + esc(t["tagline"]) + '</p>'
      '<div class="hero__cta"><a class="btn btn--accent" href="/contact.html?trek=' + slug + '">Check dates</a>'
      '<a class="btn btn--ghost" href="#itinerary">Day by day</a></div>'
      '</div></section>'

      '<section class="section section--tight"><div class="wrap">'
      '<dl class="facts reveal">' + factrow + '</dl></div></section>'

      '<section class="section"><div class="wrap">'
      '<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px;align-items:start">'
      '<div class="reveal"><p class="eyebrow">The trek</p><h2>What it is</h2>' + intro + '</div>'
      '<figure class="shot reveal" data-d="1">'
      + art(TREKS.index(t)) +
      '<img src="/assets/img/' + slug + '.jpg" alt="' + esc(t["name"]) + ' — ' + esc(t["base"]) + ', Chamoli district, Uttarakhand" '
      'loading="lazy" decoding="async" width="640" height="400">'
      '<figcaption>Photo credits and licences on the <a href="/photo-credits.html">photo credits</a> page.</figcaption>'
      '</figure></div></div></section>'

      '<section class="section band"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Highlights</p><h2>Why people walk this one</h2></div>'
      '<div class="feats">' + hl + '</div></div></section>'

      '<section class="section"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Altitude</p><h2>The profile, day by day</h2>'
      '<p class="lede">Heights in feet. Every departure is paced so you sleep lower than the highest point you '
      'reach that day wherever the terrain allows it.</p></div>'
      '<div class="reveal">' + profile_svg(t["profile"], slug.replace("-", "")) + '</div>'
      '</div></section>'

      '<section class="section" id="itinerary"><div class="wrap-narrow">'
      '<div class="sechead"><p class="eyebrow">Itinerary</p><h2>Day by day</h2>'
      '<p class="lede">Distances and times are typical for a group walking at a steady pace. Weather moves things '
      'around and your guide has the final say.</p></div>'
      '<ol class="itin reveal">' + itin + '</ol></div></section>'

      '<section class="section section--tight"><div class="wrap-narrow">'
      '<div class="sechead"><p class="eyebrow">The price</p><h2>What is and is not included</h2></div>'
      '<div class="inc reveal">'
      '<div><h3>Included</h3><ul>'
      '<li>Qualified local lead guide and assistant guides at 1:4</li>'
      '<li>All meals on trek — vegetarian, cooked fresh, eggs on request</li>'
      '<li>Tents, sleeping bags rated to the season, mats and dining shelter</li>'
      '<li>Forest and camping permits for the route</li>'
      '<li>Safety kit: oxygen, pressure bag, oximeter, first aid, satellite communicator</li>'
      '<li>Mules or porters for common gear and kitchen</li>'
      '</ul></div>'
      '<div><h3>Not included</h3><ul class="inc--out">'
      '<li>Transport to and from the base town unless you book our shared pickup</li>'
      '<li>Meals and rooms on the road days and in the base town</li>'
      '<li>Personal porter for your own backpack (bookable in advance)</li>'
      '<li>Travel and evacuation insurance — compulsory, bought by you</li>'
      '<li>Entry fees paid in person, such as the Valley of Flowers forest permit</li>'
      '<li>Anything personal: gear hire, tips, buffer-day costs</li>'
      '</ul></div></div></div></section>'

      '<section class="section"><div class="wrap-narrow">'
      '<div class="sechead"><p class="eyebrow">Questions</p><h2>Before you book</h2></div>'
      '<div class="acc reveal">' + faqs + '</div></div></section>'

      '<section class="section"><div class="wrap"><div class="cta reveal">'
      '<h2>Walk ' + esc(t["name"].replace(" Trek", "").replace(" Expedition", "")) + ' with us</h2>'
      '<p>Tell us your dates and what you have walked before, and we will send the next departures, the full kit '
      'list and an honest read on whether this trek suits you.</p>'
      '<div class="cta__btns"><a class="btn btn--accent" href="/contact.html?trek=' + slug + '">Check dates</a>'
      '<a class="btn btn--on-dark" href="/treks.html">Other treks</a></div>'
      '</div></div></section>'
    )

    trip = {"@context":"https://schema.org","@type":"TouristTrip","@id":SITE+url+"#trip",
      "name":t["name"],"description":t["meta"],"url":SITE+url,
      "provider":{"@id":SITE+"/#org"},
      "touristType":["Trekkers","Adventure travellers"],
      "itinerary":{"@type":"ItemList","numberOfItems":len(t["itinerary"]),
        "itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"Place","name":d[0]}}
                            for i,d in enumerate(t["itinerary"])]},
      "subjectOf":{"@type":"Place","name":t["base"],
        "address":{"@type":"PostalAddress","addressRegion":"Uttarakhand","addressCountry":"IN"}}}
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
      {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t["faqs"]]}
    bc = breadcrumbs([("Home","/index.html"),("Treks","/treks.html"),(t["name"],url)])
    page(url, t["name"] + " — " + t["days"] + ", " + t["alt_ft"] + " | TGTC",
         t["meta"], body, lds=[trip, faq, bc], og_type="article", current="/treks.html")

# =========================================================================== #
#  ABOUT / CONTACT / CREDITS / 404
# =========================================================================== #
def build_about():
    body = (
      '<section class="hero hero--page">' + hero_art() +
      '<div class="wrap hero__in">'
      '<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="/index.html">Home</a></li><li>About</li></ol></nav>'
      '<h1>We are from here</h1>'
      '<p class="hero__lede">The Garhwal Trail Company is a small trekking outfit based in Joshimath, Chamoli '
      'district, Uttarakhand. Registered in Uttarakhand and run by people who grew up under these mountains.</p>'
      '</div></section>'
      '<section class="section"><div class="wrap-narrow stack">'
      '<p class="eyebrow">Our story</p><h2>Six trails, known properly</h2>'
      '<p>[REPLACE WITH YOUR STORY — how the company started, who started it, and why. Two or three paragraphs '
      'in your own voice is worth more than anything we could write for you.]</p>'
      '<p>What we can say is the shape of it. We run six routes, all within a few hours of Joshimath, all inside '
      'or alongside the Nanda Devi Biosphere Reserve. We keep groups to twelve. Our lead guides were born in this '
      'valley and most of our kitchen and support crew come from the villages the trails pass through.</p>'
      '<h2>How we think about safety</h2>'
      '<p>Altitude is the thing that hurts people in Garhwal, not falls. So every departure above 10,000 ft carries '
      'bottled oxygen, a portable pressure bag, a pulse oximeter and a satellite communicator, and we take oxygen '
      'saturation readings every evening. Guides are trained in wilderness first aid and have the authority to turn '
      'any trekker, or the whole group, around. Nobody overrules that call.</p>'
      '<h2>How we think about the valley</h2>'
      '<p>Everything carried in is carried out, including litter that is not ours. No single-use plastic on any '
      'departure. We use village homestays before hotels where the village has them, and we pay porters and mule '
      'handlers at rates we are happy to publish on request.</p>'
      '<h2>Registration and credentials</h2>'
      '<p>[ADD YOUR REGISTRATION DETAILS — Uttarakhand Tourism Development Board registration number, company '
      'registration (CIN or LLPIN), GSTIN, and any Indian Mountaineering Foundation or Adventure Tour Operators '
      'Association of India membership. Trekkers look for these, and in India your legal name and registration '
      'number must appear on your invoices and signage anyway.]</p>'
      '</div></section>'
      '<section class="section"><div class="wrap"><div class="cta reveal">'
      '<h2>Come and walk with us</h2><p>Tell us when you can travel and we will find you a route.</p>'
      '<div class="cta__btns"><a class="btn btn--accent" href="/contact.html">Get in touch</a></div>'
      '</div></div></section>'
    )
    page("/about.html", "About The Garhwal Trail Company | Joshimath, Uttarakhand",
         "A small guided trekking outfit based in Joshimath, Chamoli district, Uttarakhand. Local guides, groups "
         "of twelve, and a serious approach to altitude safety in the Nanda Devi Biosphere Reserve.",
         body, lds=[breadcrumbs([("Home","/index.html"),("About","/about.html")])], current="/about.html")

def build_contact():
    opts = "".join('<option value="' + t["slug"] + '">' + esc(t["name"]) + '</option>' for t in TREKS)
    body = (
      '<section class="hero hero--page">' + hero_art() +
      '<div class="wrap hero__in">'
      '<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="/index.html">Home</a></li><li>Contact</li></ol></nav>'
      '<h1>Plan a trek</h1>'
      '<p class="hero__lede">Tell us roughly when you can travel and what you have walked before. We reply to '
      'everything, usually within a day.</p></div></section>'
      '<section class="section"><div class="wrap">'
      '<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:44px;align-items:start">'
      '<div class="reveal"><h2>Send us a note</h2>'
      '<form class="form" data-mailto="' + EMAIL + '" method="post" action="mailto:' + EMAIL + '" '
      'enctype="text/plain">'
      '<div class="form__row">'
      '<div class="field"><label for="name">Your name</label><input id="name" name="name" required autocomplete="name"></div>'
      '<div class="field"><label for="phone">Phone or WhatsApp</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>'
      '</div>'
      '<div class="field"><label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email"></div>'
      '<div class="form__row">'
      '<div class="field"><label for="trek">Which trek</label><select id="trek" name="trek">'
      '<option value="">Not sure yet</option>' + opts + '</select></div>'
      '<div class="field"><label for="people">How many of you</label>'
      '<input id="people" name="people" type="number" min="1" max="30" value="2"></div></div>'
      '<div class="field"><label for="month">Preferred month</label><input id="month" name="month" '
      'placeholder="e.g. late April 2027"></div>'
      '<div class="field"><label for="message">What have you walked before?</label>'
      '<textarea id="message" name="message" placeholder="Previous treks, highest altitude reached, current '
      'fitness, anything we should know."></textarea></div>'
      '<button class="btn btn--accent" type="submit">Send enquiry</button>'
      '<p class="form__note">This form opens your email app with the details filled in. '
      '[TO TAKE ENQUIRIES DIRECTLY, connect a form service — see README.md.]</p>'
      '</form></div>'
      '<div class="reveal" data-d="1"><h2>Or reach us directly</h2>'
      '<p class="lede">We are in Joshimath, which is the base town for every trek on this site.</p>'
      '<dl class="facts" style="grid-template-columns:1fr">'
      '<div><dt>Email</dt><dd><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></dd></div>'
      '<div><dt>Phone / WhatsApp</dt><dd>' + PHONE_DISPLAY + '</dd></div>'
      '<div><dt>Office</dt><dd>[SET STREET ADDRESS]<br>' + ADDR_LOCALITY + ', Chamoli<br>' + ADDR_REGION + ' [PIN]</dd></div>'
      '<div><dt>Best time to call</dt><dd>9 am \u2013 8 pm IST, all week</dd></div></dl>'
      '<h3 style="margin-top:30px">Before you write</h3>'
      '<p>It helps enormously if you can tell us three things: the window you can travel in, the highest altitude '
      'you have reached before, and how much walking you currently do in a week. That is usually enough for us to '
      'recommend a route and tell you honestly whether you are ready for it.</p>'
      '</div></div></div></section>'
    )
    ld = {"@context":"https://schema.org","@type":"ContactPage","url":SITE+"/contact.html",
          "about":{"@id":SITE+"/#org"}}
    page("/contact.html", "Contact & Trek Enquiries | The Garhwal Trail Company",
         "Plan a Garhwal Himalaya trek with TGTC. Email, phone and WhatsApp for Kuari Pass, Pangarchulla, Valley "
         "of Flowers, Satopanth Tal, Dronagiri and Niti valley departures from Joshimath, Uttarakhand.",
         body, lds=[ld, breadcrumbs([("Home","/index.html"),("Contact","/contact.html")])], current="/contact.html")

CREDITS = [
 ("kuari-pass", "Kuari Pass",
  "View of Himalayan Peaks Chaukhamba, Neelkanth, Kamet, Mana, Gori Parbat and Hathi Parbat from Kuari Pass.jpg",
  "View_of_Himalayan_Peaks_Chaukhamba,_Neelkanth,_Kamet,_Mana,_Gori_Parbat_and_Hathi_Parbat_from_Kuari_Pass.jpg",
  "Bidhubhusan Patel", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0"),
 ("pangarchulla-peak", "Pangarchulla Peak", "Gorson Bugyal.jpg", "Gorson_Bugyal.jpg",
  "Vaibhav78545", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0"),
 ("valley-of-flowers", "Valley of Flowers",
  "A panoramic view of valley of flowers Chamoli, India (24)",
  "%22A_panoramic_view_of_valley_of_flowers_Chamoli,_India%22.jpg_24.jpg",
  "Naresh Chandra", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0"),
 ("satopanth-tal", "Satopanth Tal", "Satopanth Glacial Lake.jpg", "Satopanth_Glacial_Lake.jpg",
  "Photos Worldwide", "CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/"),
 ("dronagiri", "Dronagiri", "Dunagiri from Kuari Pass.jpg", "Dunagiri_from_Kuari_Pass.jpg",
  "Sumodm", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0"),
 ("niti-valley", "Niti Valley", "Niti village, Chamoli, Uttarakhand.jpg", "Niti_village,_Chamoli,_Uttarakhand.jpg",
  "Harshit SR", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0"),
]

def build_credits():
    rows = ""
    for slug, label, title, urlname, author, lic, licurl in CREDITS:
        rows += ('<tr><td><a href="/treks/' + slug + '.html">' + esc(label) + '</a><br>'
                 '<span class="muted" style="font-size:.8rem">assets/img/' + slug + '.jpg</span></td>'
                 '<td>' + esc(author) + '</td>'
                 '<td><a href="' + licurl + '" rel="license nofollow">' + esc(lic) + '</a></td>'
                 '<td><a href="https://commons.wikimedia.org/wiki/File:' + urlname + '" rel="nofollow">'
                 + esc(title) + '</a></td></tr>')
    body = (
      '<section class="section" style="padding-top:calc(var(--header-h) + 48px)"><div class="wrap-narrow stack">'
      '<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="/index.html">Home</a></li>'
      '<li>Photo credits</li></ol></nav>'
      '<h1>Photo credits</h1>'
      '<p class="lede">Every photograph on this site comes from Wikimedia Commons under a free licence. '
      'Free does not mean credit-free \u2014 CC BY-SA requires the photographer, the licence and a link to the '
      'original to be shown wherever the image appears. That is what this page is for.</p>'
      '<div class="cmp-wrap"><table class="cmp">'
      '<thead><tr><th scope="col">Used on</th><th scope="col">Photographer</th>'
      '<th scope="col">Licence</th><th scope="col">Original on Wikimedia Commons</th></tr></thead>'
      '<tbody>' + rows + '</tbody></table></div>'
      '<p>Each image has been cropped and resized for the web; nothing else was changed. The images marked '
      'CC BY-SA 4.0 are used under that licence, and these adapted versions are available under the same '
      'licence. The Satopanth Tal photograph is CC0, which places it in the public domain and requires no '
      'attribution at all \u2014 we credit the photographer regardless.</p>'
      '<h2>Replacing these with your own</h2>'
      '<p>Your own trek photographs would beat all of these, and they remove the attribution requirement '
      'entirely. Overwrite the files in <code>assets/img/</code>, keeping the same names \u2014 '
      '<code>kuari-pass.jpg</code>, <code>pangarchulla-peak.jpg</code>, <code>valley-of-flowers.jpg</code>, '
      '<code>satopanth-tal.jpg</code>, <code>dronagiri.jpg</code> and <code>niti-valley.jpg</code> \u2014 at '
      'around 1600&nbsp;px wide. Then delete that row from the table above.</p>'
      '</div></section>'
    )
    page("/photo-credits.html", "Photo Credits | The Garhwal Trail Company",
         "Photographer, licence and source for every photograph used on tgtc.in.",
         body, lds=[breadcrumbs([("Home","/index.html"),("Photo credits","/photo-credits.html")])])

def build_404():
    body = (
      '<section class="section" style="padding-top:calc(var(--header-h) + 64px);min-height:60vh">'
      '<div class="wrap-narrow center stack">'
      '<p class="eyebrow" style="justify-content:center">Error 404</p>'
      '<h1>This trail does not go anywhere</h1>'
      '<p class="lede" style="margin-inline:auto">The page you were looking for has moved or never existed. '
      'The treks are all still here.</p>'
      '<div class="cta__btns"><a class="btn btn--accent" href="/treks.html">See the treks</a>'
      '<a class="btn btn--ghost" href="/index.html">Back to the start</a></div></div></section>'
    )
    # 404 must sit at the root as 404.html
    import _gen_build as B
    html_path = os.path.join(OUT, "404.html")
    old = B.page
    page("/404.html", "Page not found | The Garhwal Trail Company",
         "That page could not be found.", body)


# =========================================================================== #
#  LONG-FORM TREK PAGE (overrides the short version above)
# =========================================================================== #
from _gen_extra import EXTRA, PACKING_CORE

def inr(n):
    s = str(int(n)); 
    if len(s) <= 3: return "\u20b9" + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return "\u20b9" + ",".join(parts + [tail])

def _tag(status):
    return '<span class="tag t-' + status.lower() + '">' + status + '</span>'

def rel_card(slug):
    t = TREK_BY_SLUG[slug]
    return ('<a class="rel" href="/treks/' + slug + '.html">' + art(TREKS.index(t), cls="") +
            '<span><b>' + esc(t["name"]) + '</b>'
            '<span>' + esc(t["days"]) + ' \u00b7 ' + esc(t["grade"]) + ' \u00b7 ' + esc(t["alt_ft"]) + '</span></span></a>')

def build_trek(t):
    slug = t["slug"]; url = "/treks/" + slug + ".html"; x = EXTRA[slug]
    i = TREKS.index(t)
    price = x["price"]; pr_rsh = x["price_rishikesh"]

    intro = "".join("<p>" + esc(p) + "</p>" for p in t["intro"])
    hl = "".join(
      '<div class="feat reveal" data-d="' + str(k % 4) + '"><div class="feat__ic">' + IC["peak"] + '</div>'
      '<h3>' + esc(h) + '</h3><p>' + esc(d) + '</p></div>' for k, (h, d) in enumerate(t["highlights"]))
    itin = ""
    for k, (title, kind, meta, txt) in enumerate(t["itinerary"]):
        itin += ('<li><span class="itin__n">D' + str(k + 1) + '</span>'
                 '<h3>' + esc(title) + '</h3><p>' + esc(txt) + '</p>'
                 '<div class="itin__meta"><span class="chip">' + esc(kind) + '</span>'
                 '<span class="chip">' + esc(meta) + '</span></div></li>')
    all_faqs = list(t["faqs"]) + list(x["faqs_extra"])
    faqs = "".join(
      '<details' + (' open' if k == 0 else '') + '><summary>' + esc(q) + '</summary>'
      '<div class="acc__body"><p>' + esc(a) + '</p></div></details>' for k, (q, a) in enumerate(all_faqs))
    months = "".join(
      '<div class="month' + (' month--closed' if st == "Closed" else '') + '">'
      '<b>' + m + '</b>' + _tag(st) + '<p>' + esc(note) + '</p></div>' for m, st, note in x["months"])
    reach = "".join('<div><dt>' + esc(k) + '</dt><dd>' + esc(v) + '</dd></div>' for k, v in x["reach"])
    packing = "".join(
      '<div><h3>' + esc(h) + '</h3><ul>' + "".join('<li>' + esc(li) + '</li>' for li in items) + '</ul></div>'
      for h, items in PACKING_CORE)
    packing += ('<div><h3>For this trek specifically</h3><ul>' +
                "".join('<li>' + esc(li) + '</li>' for li in x["packing_extra"]) + '</ul></div>')
    related = "".join(rel_card(s) for s in x["related"])
    facts = [("Altitude", t["alt_ft"] + " / " + t["alt_m"]), ("Duration", t["days"]),
             ("Grade", t["grade"]), ("On foot", t["distance"]),
             ("Base", t["base"]), ("Season", t["season"]), ("Age", t["age"] + " years"),
             ("From", inr(price))]
    factrow = "".join('<div><dt>' + esc(k) + '</dt><dd>' + esc(v) + '</dd></div>' for k, v in facts)
    prime = ", ".join(m for m, st, _ in x["months"] if st == "Prime")

    toc = ('<nav class="toc" aria-label="On this page">'
           '<a href="#overview">Overview</a><a href="#highlights">Highlights</a>'
           '<a href="#altitude">Altitude</a><a href="#itinerary">Itinerary</a>'
           '<a href="#best-time">Best time</a><a href="#getting-there">Getting there</a>'
           '<a href="#fitness">Fitness</a><a href="#permits">Permits</a>'
           '<a href="#packing">What to pack</a><a href="#cost">Cost</a>'
           '<a href="#safety">Safety</a><a href="#faq">FAQ</a></nav>')

    body = (
      '<section class="hero hero--page">' + hero_art() +
      '<div class="wrap hero__in">'
      '<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="/index.html">Home</a></li>'
      '<li><a href="/treks.html">Treks</a></li><li>' + esc(t["name"]) + '</li></ol></nav>'
      '<h1>' + esc(t["name"]) + '</h1>'
      '<p class="hero__lede">' + esc(t["tagline"]) + '</p>'
      '<div class="hero__facts">'
      '<div class="hero__fact"><b>' + esc(t["alt_ft"]) + '</b><span>Highest point</span></div>'
      '<div class="hero__fact"><b>' + esc(t["days"]) + '</b><span>Duration</span></div>'
      '<div class="hero__fact"><b>' + esc(t["grade"]) + '</b><span>Grade</span></div>'
      '<div class="hero__fact"><b>' + inr(price) + '</b><span>Per person + GST</span></div></div>'
      '<div class="hero__cta"><a class="btn btn--accent" href="/contact.html?trek=' + slug + '">Check dates</a>'
      '<a class="btn btn--ghost" href="#itinerary">Day by day</a></div>'
      '</div></section>'

      + toc +

      '<section class="section section--tight"><div class="wrap">'
      '<dl class="facts reveal">' + factrow + '</dl></div></section>'

      '<section class="section" id="overview"><div class="wrap">'
      '<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px;align-items:start">'
      '<div class="reveal"><p class="eyebrow">The trek</p><h2>What it is</h2>' + intro +
      '<div class="callout"><p><b>Best months:</b> ' + esc(prime) + '. '
      'The month-by-month breakdown is <a href="#best-time">further down this page</a>.</p></div></div>'
      '<figure class="shot reveal" data-d="1">' + art(i) +
      '<img src="/assets/img/' + slug + '.jpg" alt="' + esc(t["name"]) + ' \u2014 ' + esc(t["base"]) +
      ', Chamoli district, Uttarakhand" loading="lazy" decoding="async" width="640" height="400">'
      '<figcaption>Photo credits on the <a href="/photo-credits.html">photo credits</a> page.</figcaption>'
      '</figure></div></div></section>'

      '<section class="section band" id="highlights"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Highlights</p><h2>Why people walk this one</h2></div>'
      '<div class="feats">' + hl + '</div></div></section>'

      '<section class="section" id="altitude"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Altitude</p><h2>The profile, day by day</h2>'
      '<p class="lede">Heights in feet. Every departure is paced so you sleep lower than the highest point you '
      'reach that day wherever the terrain allows it.</p></div>'
      '<div class="reveal">' + profile_svg(t["profile"], slug.replace("-", "")) + '</div></div></section>'

      '<section class="section" id="itinerary"><div class="wrap-narrow">'
      '<div class="sechead"><p class="eyebrow">Itinerary</p><h2>Day by day</h2>'
      '<p class="lede">Distances and times are typical for a group walking at a steady pace. Weather moves things '
      'around and your guide has the final say.</p></div>'
      '<ol class="itin reveal">' + itin + '</ol></div></section>'

      + traildiv() +

      '<section class="section" id="best-time"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Season</p><h2>Best time to do the ' +
      esc(t["name"].replace(" Trek", "").replace(" Expedition", "")) + ' trek</h2>'
      '<p class="lede">What each month is actually like on this route, and the months we will not run it at all.</p></div>'
      '<div class="months reveal">' + months + '</div></div></section>'

      '<section class="section" id="getting-there"><div class="wrap-narrow">'
      '<div class="sechead"><p class="eyebrow">Getting there</p><h2>How to reach the trailhead</h2></div>'
      '<dl class="reach reveal">' + reach + '</dl></div></section>'

      '<section class="section" id="fitness"><div class="wrap-narrow stack">'
      '<p class="eyebrow">Difficulty</p><h2>How fit you need to be</h2>'
      '<p class="lede">' + esc(x["fitness"]) + '</p>'
      '<div class="callout"><p><b>Our grading is not marketing.</b> If we think a trek is wrong for you we will '
      'say so and point you at another one. Overselling a route is how people get hurt at altitude.</p></div>'
      '</div></section>'

      '<section class="section" id="permits"><div class="wrap-narrow stack">'
      '<p class="eyebrow">Paperwork</p><h2>Permits and documents</h2>'
      '<p>' + esc(x["permits"]) + '</p></div></section>'

      '<section class="section" id="packing"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Kit</p><h2>What to pack</h2>'
      '<p class="lede">We check this with you the evening before, in Joshimath. Anything you are missing can be '
      'hired locally \u2014 tell us in advance and we will have it waiting.</p></div>'
      '<div class="packing reveal">' + packing + '</div></div></section>'

      '<section class="section" id="cost"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Cost</p><h2>What it costs, and what that buys</h2></div>'
      '<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:34px;align-items:start">'
      '<div class="pricebox reveal">'
      '<span class="amt">' + inr(price) + '</span><span class="per">per person + 5% GST</span>'
      '<ul><li><span>Trek, ex-Joshimath</span><b>' + inr(price) + '</b></li>'
      '<li><span>Rishikesh return transport</span><b>+ ' + inr(pr_rsh) + '</b></li>'
      '<li><span>Backpack offloading</span><b>+ \u20b9350 / day</b></li>'
      '<li><span>Single tent supplement</span><b>+ \u20b91,500</b></li></ul>'
      '<p class="form__note" style="margin-top:16px">' + esc(x["market"]) + '</p></div>'
      '<div class="inc reveal" data-d="1" style="grid-template-columns:1fr">'
      '<div><h3>Included</h3><ul>'
      '<li>Qualified local lead guide and assistant guides at 1:4</li>'
      '<li>All meals on trek \u2014 vegetarian, cooked fresh, eggs on request</li>'
      '<li>Tents, sleeping bags rated to the season, mats and dining shelter</li>'
      '<li>Forest and camping permits for the route</li>'
      '<li>Safety kit: oxygen, pressure bag, oximeter, first aid, satellite communicator</li>'
      '<li>Mules or porters for common gear and kitchen</li></ul></div>'
      '<div style="margin-top:22px"><h3>Not included</h3><ul class="inc--out">'
      '<li>5% GST</li>'
      '<li>Meals and rooms on road days and in the base town</li>'
      '<li>Travel and evacuation insurance \u2014 compulsory, bought by you</li>'
      '<li>Entry fees paid in person, such as the Valley of Flowers forest permit</li>'
      '<li>Anything personal: gear hire, tips, buffer-day costs</li></ul></div>'
      '</div></div></div></section>'

      '<section class="section band" id="safety"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Safety</p><h2>How we handle altitude</h2>'
      '<p class="lede">Altitude is what hurts people in Garhwal, not falls. So this is the part of our operation '
      'we are strictest about.</p></div>'
      '<div class="feats">'
      '<div class="feat reveal"><div class="feat__ic">' + IC["shield"] + '</div><h3>Nightly checks</h3>'
      '<p>Pulse oximeter and resting heart rate every evening above 10,000 ft, written down and tracked across '
      'the trek rather than read once and forgotten.</p></div>'
      '<div class="feat reveal" data-d="1"><div class="feat__ic">' + IC["pack"] + '</div><h3>What we carry</h3>'
      '<p>Bottled oxygen, a portable hyperbaric pressure bag, a full first-aid kit and a satellite communicator '
      'on every departure, whatever the group size.</p></div>'
      '<div class="feat reveal" data-d="2"><div class="feat__ic">' + IC["guide"] + '</div><h3>Who decides</h3>'
      '<p>Guides are wilderness-first-aid trained and have absolute authority to turn a trekker or the whole '
      'group around. That call is never overruled, by us or by you.</p></div>'
      '<div class="feat reveal" data-d="3"><div class="feat__ic">' + IC["clock"] + '</div><h3>Buffer days</h3>'
      '<p>Winter and high-altitude departures carry a spare day. Weather in Garhwal does not negotiate and a '
      'schedule with no slack is how groups get pushed into bad decisions.</p></div>'
      '</div></div></section>'

      '<section class="section" id="faq"><div class="wrap-narrow">'
      '<div class="sechead"><p class="eyebrow">Questions</p><h2>' + esc(t["name"]) + ' FAQ</h2></div>'
      '<div class="acc reveal">' + faqs + '</div></div></section>'

      '<section class="section section--tight"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Also consider</p><h2>If this one is not quite right</h2></div>'
      '<div class="related reveal">' + related + '</div></div></section>'

      '<section class="section"><div class="wrap"><div class="cta reveal">'
      '<h2>Walk ' + esc(t["name"].replace(" Trek", "").replace(" Expedition", "")) + ' with us</h2>'
      '<p>Tell us your dates and what you have walked before, and we will send the next departures, the full kit '
      'list and an honest read on whether this trek suits you.</p>'
      '<div class="cta__btns"><a class="btn btn--accent" href="/contact.html?trek=' + slug + '">Check dates</a>'
      '<a class="btn btn--on-dark" href="tel:' + PHONE_TEL + '">' + PHONE_DISPLAY + '</a></div>'
      '</div></div></section>'
    )

    trip = {"@context":"https://schema.org","@type":"TouristTrip","@id":SITE+url+"#trip",
      "name":t["name"],"description":t["meta"],"url":SITE+url,
      "image":SITE+"/assets/og/"+slug+".jpg",
      "provider":{"@id":SITE+"/#org"},
      "touristType":["Trekkers","Adventure travellers"],
      "offers":{"@type":"Offer","price":str(price),"priceCurrency":"INR",
                "availability":"https://schema.org/InStock","url":SITE+url,
                "seller":{"@id":SITE+"/#org"},
                "description":"Per person, ex-Joshimath, excluding 5% GST."},
      "itinerary":{"@type":"ItemList","numberOfItems":len(t["itinerary"]),
        "itemListElement":[{"@type":"ListItem","position":k+1,"item":{"@type":"Place","name":d[0]}}
                            for k,d in enumerate(t["itinerary"])]},
      "subjectOf":{"@type":"Place","name":t["base"],
        "address":{"@type":"PostalAddress","addressRegion":"Uttarakhand","addressCountry":"IN"}}}
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
      {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in all_faqs]}
    bc = breadcrumbs([("Home","/index.html"),("Treks","/treks.html"),(t["name"],url)])
    page(url, t["name"] + " \u2014 " + t["days"] + ", " + t["alt_ft"] + ", from " + inr(price) + " | TGTC",
         t["meta"], body, lds=[trip, faq, bc], og_type="article", current="/treks.html",
         og_image="/assets/og/" + slug + ".jpg")

# =========================================================================== #
#  TREKS INDEX with a comparison table (overrides the version above)
# =========================================================================== #
def build_treks_index():
    cards = "".join(trek_card(t, i % 4) for i, t in enumerate(TREKS))
    rows = ""
    for t in TREKS:
        x = EXTRA[t["slug"]]
        rows += ('<tr><td><a href="/treks/' + t["slug"] + '.html">' + esc(t["name"]) + '</a></td>'
                 '<td>' + esc(t["days"]) + '</td><td>' + esc(t["grade"]) + '</td>'
                 '<td>' + esc(t["alt_ft"]) + '</td><td>' + esc(t["distance"]) + '</td>'
                 '<td>' + esc(", ".join(m for m, st, _ in x["months"] if st == "Prime")) + '</td>'
                 '<td>' + inr(x["price"]) + '</td></tr>')
    body = (
      '<section class="hero hero--page">' + hero_art() +
      '<div class="wrap hero__in">'
      '<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="/index.html">Home</a></li><li>Treks</li></ol></nav>'
      '<h1>Six treks in the Nanda Devi country</h1>'
      '<p class="hero__lede">From a gentle five-day journey up the Niti valley to a 15,069 ft summit. '
      'Grades here are honest \u2014 we would rather lose a booking than put you on the wrong trail.</p>'
      '</div></section>'
      '<section class="section"><div class="wrap">'
      '<div class="filters" data-filter-bar role="group" aria-label="Filter treks by grade">'
      '<button class="btn btn--accent" data-f="all" aria-pressed="true">All treks</button>'
      '<button class="btn btn--ghost" data-f="easy" aria-pressed="false">Easy</button>'
      '<button class="btn btn--ghost" data-f="moderate" aria-pressed="false">Moderate</button>'
      '<button class="btn btn--ghost" data-f="difficult" aria-pressed="false">Difficult</button></div>'
      '<div class="grid grid--treks">' + cards + '</div>'
      '</div></section>'
      '<section class="section" id="compare"><div class="wrap">'
      '<div class="sechead"><p class="eyebrow">Side by side</p><h2>Compare all six</h2>'
      '<p class="lede">Prices are per person, ex-Joshimath, excluding 5% GST. Return road transport from '
      'Rishikesh is charged separately.</p></div>'
      '<div class="cmp-wrap reveal"><table class="cmp">'
      '<thead><tr><th scope="col">Trek</th><th scope="col">Days</th><th scope="col">Grade</th>'
      '<th scope="col">Max altitude</th><th scope="col">On foot</th><th scope="col">Best months</th>'
      '<th scope="col">From</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
      '</div></section>'
      '<section class="section section--tight"><div class="wrap"><div class="cta reveal">'
      '<h2>Not sure which one?</h2><p>Send us your dates and your walking history. We will tell you which of '
      'these six fits \u2014 and which does not.</p>'
      '<div class="cta__btns"><a class="btn btn--accent" href="/contact.html">Ask us</a>'
      '<a class="btn btn--on-dark" href="tel:' + PHONE_TEL + '">' + PHONE_DISPLAY + '</a></div>'
      '</div></div></section>'
    )
    ld = breadcrumbs([("Home","/index.html"),("Treks","/treks.html")])
    itemlist = {"@context":"https://schema.org","@type":"ItemList","name":"Garhwal treks",
      "itemListElement":[{"@type":"ListItem","position":i+1,"name":t["name"],
        "url":SITE+"/treks/"+t["slug"]+".html"} for i,t in enumerate(TREKS)]}
    page("/treks.html", "Garhwal Treks \u2014 Kuari Pass, Pangarchulla, Valley of Flowers | Prices & Dates",
         "All six guided Garhwal treks from TGTC with prices, grades, altitudes and best months: Kuari Pass, "
         "Pangarchulla Peak, Valley of Flowers, Satopanth Tal, Dronagiri village and the Niti valley.",
         body, lds=[ld, itemlist], current="/treks.html")

# price on the home/index cards
_orig_card = trek_card
def trek_card(t, delay=0):
    html_ = _orig_card(t, delay)
    return html_.replace('<span class="chip">Base: ',
                         '<span class="chip">From ' + inr(EXTRA[t["slug"]]["price"]) + '</span>'
                         '<span class="chip">Base: ', 1)
