# tgtc.in — The Garhwal Trail Company

A static website. No build step, no framework, no dependencies: plain HTML, one
stylesheet and one small script. It will load fast on a 3G phone in Joshimath,
which is the point.

```
index.html              Home
treks/index.html        All six treks
treks/<slug>/           One page per trek
about/ contact/ photo-credits/
404.html
assets/css/site.css     All styles
assets/js/site.js       Scroll animations, nav, filters, form handoff
assets/img/             Photographs (see "Photos" below)
scripts/fetch-photos.mjs
sitemap.xml robots.txt site.webmanifest CNAME
```

## Opening it locally

**Double-click `index.html`.** That is all. Every link, image, font and script
uses a relative path and every page is a real `.html` file, so the whole site
works straight off the disk with no server.

```
index.html              treks.html           about.html
contact.html            photo-credits.html   404.html
treks/kuari-pass.html   treks/pangarchulla-peak.html   …
```

One earlier version used folder URLs (`treks/kuari-pass/`). Those only resolve
on a web server — opened from the file system, the browser shows a directory
listing instead of the page. Hence the flat `.html` layout.

`404.html` is the one exception: it is served from arbitrary URLs by the host,
so its asset paths stay root-relative and it will only look styled on the live
site. That is correct, not a bug.

On `tgtc.in`, GitHub Pages serves `/treks/kuari-pass` and
`/treks/kuari-pass.html` interchangeably, so you lose nothing on the live site.

If you prefer a server anyway: `python -m http.server 8000`.

## Publishing to tgtc.in

The repo is set up for GitHub Pages:

1. Push this folder to GitHub.
2. Settings → Pages → Source: *Deploy from a branch*, branch `main`, folder `/`.
3. `CNAME` already contains `tgtc.in`, so Pages will pick up the custom domain.
4. At your registrar, point DNS at GitHub:
   - `A` records for `tgtc.in` → `185.199.108.153`, `185.199.109.153`,
     `185.199.110.153`, `185.199.111.153`
   - `CNAME` for `www` → `<your-github-username>.github.io`
5. Back in Settings → Pages, tick **Enforce HTTPS** once the certificate issues.

`.nojekyll` is present so GitHub serves the files as-is.

Any static host works equally well — Netlify, Cloudflare Pages, Vercel, or
plain nginx. Nothing here needs a server.

## Fill these in before you launch

Search the project for square brackets — every placeholder is marked that way.

| Placeholder | Where | What it needs |
|---|---|---|
| `[SET STREET ADDRESS]`, `[PIN]` | contact | Office address |
| `[PASTE A REAL REVIEW HERE]` | home | **Real** reviews only, with permission |
| `[REPLACE WITH YOUR STORY]` | about | How the company started |
| `[ADD YOUR REGISTRATION DETAILS]` | about | UTDB registration, CIN/LLPIN, GSTIN, IMF/ATOAI membership |

### ⚠️ Confirm the prices before you launch

The prices on the site are **mine, not yours.** I set them by researching what other
operators charge for the same route and duration, then positioning a local,
small-group, ex-Joshimath operator sensibly within that range:

| Trek | Site price (ex-Joshimath, + 5% GST) | Researched market range |
|---|---|---|
| Kuari Pass | ₹9,500 | ₹6,900 – ₹16,500 |
| Pangarchulla Peak | ₹12,500 | ₹9,850 – ₹15,000 |
| Valley of Flowers | ₹11,500 | ₹6,500 – ₹28,900 |
| Satopanth Tal | ₹18,500 | ₹12,000 – ₹32,500 |
| Dronagiri | ₹13,500 | ₹13,000 – ₹19,000 |
| Niti Valley | ₹14,500 | ₹9,000 – ₹20,000 |

Add-ons shown on every trek page: Rishikesh return transport ₹3,000 (₹3,500 for
Satopanth), offloading ₹350/day, single tent ₹1,500. These are all placeholders
in the same sense — plausible, not yours.

They appear in three places per trek: the facts strip, the price box, and the
`offers` block in the JSON-LD. Search engines treat that JSON-LD price as a
**real, bookable offer**, so a wrong number there is worse than a wrong number
in the body text. Edit `_source/_gen_extra.py` if you keep the generator, or
search the built HTML for the figure.

Two of these are legal rather than cosmetic. A company registered in
Uttarakhand must show its full legal name and registration number on its
signage and invoices, and if you are GST-registered the GSTIN belongs on the
site too. And do not invent reviews — fabricated testimonials are both a
consumer-protection problem and the fastest way to lose trust.

Departure dates are deliberately absent. Add a dates table to each trek page
once you have a 2027 calendar.

Contact details are live throughout: **+91 89586 69173** and
**hello.tgtc@gmail.com**. One suggestion — once DNS is set up, a
`hello@tgtc.in` address forwarding to that Gmail inbox costs nothing and reads
noticeably more established on a booking page. The Gmail address works fine
either way.

## Images

Six **real photographs**, one per trek, all from Wikimedia Commons under free
licences, all stored locally in `assets/img/`:

| Trek | Photograph | Photographer | Licence |
|---|---|---|---|
| Kuari Pass | Garhwal skyline from Kuari Pass | Bidhubhusan Patel | CC BY-SA 4.0 |
| Pangarchulla | Gorson Bugyal with Nanda Devi | Vaibhav78545 | CC BY-SA 4.0 |
| Valley of Flowers | Panorama of the valley | Naresh Chandra | CC BY-SA 4.0 |
| Satopanth Tal | The glacial lake | Photos Worldwide | CC0 1.0 |
| Dronagiri | Dunagiri at dawn from Kuari Pass | Sumodm | CC BY-SA 4.0 |
| Niti Valley | Niti village in its valley | Harshit SR | CC BY-SA 4.0 |

**The attribution is a legal requirement, not a courtesy.** CC BY-SA 4.0 says
the photographer, the licence and a link to the original must appear wherever
the image is used. They are all on `/photo-credits.html`, which is linked from
the footer of every page and from the caption under each trek photo. **Do not
delete that page** while these images are in use. (The Satopanth photo is CC0
and needs no attribution; it is credited anyway.)

Each image was cropped and resized for the web, nothing else.

```
assets/img/*.jpg     6 photographs, 855–1600 px wide, ~80–280 KB each
assets/og/*.jpg      6 social share cards built from the same photos
assets/og-image.jpg  default share card
```

### Swapping in your own photographs

Your own trek photos will beat these and remove the attribution obligation
entirely. Overwrite the files, keeping the names:

```
assets/img/kuari-pass.jpg          assets/img/satopanth-tal.jpg
assets/img/pangarchulla-peak.jpg   assets/img/dronagiri.jpg
assets/img/valley-of-flowers.jpg   assets/img/niti-valley.jpg
```

About 1600 px wide, JPEG quality ~80. Then delete that trek's row from the
table on `/photo-credits.html`. Nothing else needs changing — the HTML already
points at these paths with correct alt text and dimensions.

To rebuild the share cards from new photos: `python _source/_gen_og.py`.

## Fonts

Self-hosted in `assets/fonts/` — Inter in five weights plus Archivo Black for
the wordmark, subsetted to Latin, ~138 KB total and cached after first load.

There is **no Google Fonts request**, which means no third-party connection on
page load, nothing to break behind a slow connection, and one less thing in a
privacy policy. The two most-used weights are preloaded in `<head>`.

## SEO — what is already done

- One `<h1>` per page, ordered headings, semantic landmarks
- Unique `<title>` and meta description on all eleven pages, each carrying the
  terms people actually search (trek name + days + altitude + price)
- Canonical URLs on `https://tgtc.in`
- Open Graph and Twitter cards, with a **separate 1200×630 share image per
  trek** under `assets/og/` — this matters a lot for WhatsApp, which is where
  most Indian trek links get shared
- JSON-LD: `TravelAgency` sitewide, plus `TouristTrip` with a real `offers`
  block, `FAQPage` and `BreadcrumbList` on each trek page, `ItemList` on the
  home and treks pages
- Long-form trek pages (~2,000 words each) covering the long-tail queries:
  cost, best month, how to reach, fitness, permits, packing, safety
- A month-by-month season table per trek — "Kuari Pass in December" and
  "Valley of Flowers best time" are high-volume searches
- FAQ sections written against real questions, eligible for rich results
- A comparison table on `/treks/` for "which Garhwal trek should I do"
- Internal linking: home → treks → each trek → related treks → contact
- `sitemap.xml`, `robots.txt`, `site.webmanifest`
- Descriptive alt text, lazy loading, explicit `width`/`height` (no layout shift)
- No render-blocking JS; one stylesheet; self-hosted preloaded fonts
- **Zero external requests** — no fonts, analytics, CDNs or trackers. The whole
  site is 1.2 MB and renders offline

## SEO — what you still have to do

1. **Google Search Console** — verify `tgtc.in` and submit `/sitemap.xml`.
2. **Google Business Profile** — for "trekking company Joshimath" searches this
   matters more than anything on the site. Add photos, hours and your address.
3. **Write.** The six trek pages will not rank on their own. The traffic is in
   questions people actually type: "Kuari Pass trek in December", "Valley of
   Flowers best time", "Pangarchulla vs Kuari Pass". A `/journal/` folder with
   one honest post a month, written by your guides, beats any technical tweak
   here.
4. **Get listed** — Uttarakhand Tourism, ATOAI, IMF, local directories. Real
   links from real Garhwal organisations are worth more than volume.

## Animations

All trekking motifs rather than generic web motion:

- **Prayer flags** strung across the hero, each panel fluttering on its own
  rhythm
- **Parallax ridgelines** — four layers in the hero drifting at different rates
- **A hiker walking the scroll rail** — a silhouette with a pack and pole that
  tracks your scroll position down the left margin, bobbing as it walks
  (desktop ≥1420 px)
- **A hiker climbing the altitude profile** — on each trek page the profile
  line draws itself and a walker climbs it, day markers popping in behind
- **Route dividers** — dashed map-lines between sections that trace themselves
  in orange as they scroll into view
- **Staggered reveals** on cards and feature blocks

Everything is gated on `prefers-reduced-motion`, and the reveals only hide
themselves once JavaScript has confirmed it is running — if the script fails,
the page is fully visible rather than blank.

## Accessibility notes

Skip link, visible focus rings, 44 px minimum touch targets, labelled form
fields, `aria-current` on the active nav item, and colour contrast checked
against WCAG AA. One thing to keep in mind if you restyle: **Sunrise `#D97B29`
fails contrast on the cream background**, so it is only ever used for graphics
and never for text.
