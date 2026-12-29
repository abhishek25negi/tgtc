#!/usr/bin/env node
/**
 * fetch-photos.mjs — pull freely licensed trek photos from Wikimedia Commons.
 *
 *   node scripts/fetch-photos.mjs            download anything missing
 *   node scripts/fetch-photos.mjs --force    re-download everything
 *   node scripts/fetch-photos.mjs --list     show candidates, download nothing
 *
 * Needs Node 18+ (uses global fetch). No dependencies.
 *
 * Only images under a free licence are kept — public domain, CC0, CC BY and
 * CC BY-SA. CC BY and CC BY-SA REQUIRE attribution, so every file saved is
 * written into IMAGE-CREDITS.md with its author, licence and source page.
 * Publish that list (see /photo-credits/) or the licence is not satisfied.
 */

import { mkdir, writeFile, access } from 'node:fs/promises';
import { constants } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const IMG = path.join(ROOT, 'assets', 'img');
const API = 'https://commons.wikimedia.org/w/api.php';
const UA = 'TGTC-site-photo-fetch/1.0 (https://tgtc.in; hello@tgtc.in)';
const WIDTH = 1600;

const FORCE = process.argv.includes('--force');
const LIST_ONLY = process.argv.includes('--list');

/* Search terms per trek, most specific first. */
const TREKS = [
  { slug: 'kuari-pass',        terms: ['Kuari Pass', 'Gorson Bugyal Auli', 'Nanda Devi from Auli', 'Auli Uttarakhand meadow'] },
  { slug: 'pangarchulla-peak', terms: ['Pangarchulla', 'Khullara', 'Dronagiri peak', 'Joshimath snow peak'] },
  { slug: 'valley-of-flowers', terms: ['Valley of Flowers National Park', 'Valley of Flowers Uttarakhand', 'Ghangaria', 'Hemkund Sahib'] },
  { slug: 'satopanth-tal',     terms: ['Satopanth', 'Vasudhara Falls', 'Mana village Uttarakhand', 'Chaukhamba'] },
  { slug: 'dronagiri',         terms: ['Dronagiri', 'Dunagiri Chamoli', 'Bagini glacier', 'Changabang'] },
  { slug: 'niti-valley',       terms: ['Niti valley', 'Malari Uttarakhand', 'Niti village', 'Dhauliganga valley'] },
];

/* Licences we accept. Anything else is skipped. */
const FREE = /^(cc0|cc[- ]by(?:[- ]sa)?(?:[- ][\d.]+)?|public domain|pd-.*|no restrictions)/i;

const q = (o) => Object.entries(o).map(([k, v]) => `${k}=${encodeURIComponent(v)}`).join('&');

async function api(params) {
  const res = await fetch(`${API}?${q({ format: 'json', origin: '*', ...params })}`, {
    headers: { 'User-Agent': UA, 'Accept': 'application/json' },
  });
  if (!res.ok) throw new Error(`Commons API ${res.status} ${res.statusText}`);
  return res.json();
}

const clean = (s) => (s || '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();

async function candidates(term) {
  const data = await api({
    action: 'query',
    generator: 'search',
    gsrsearch: `filetype:bitmap ${term}`,
    gsrnamespace: '6',
    gsrlimit: '12',
    prop: 'imageinfo',
    iiprop: 'url|extmetadata|size',
    iiurlwidth: String(WIDTH),
  });
  const pages = data?.query?.pages ? Object.values(data.query.pages) : [];
  return pages.map((p) => {
    const ii = p.imageinfo?.[0];
    if (!ii) return null;
    const m = ii.extmetadata || {};
    const licence = clean(m.LicenseShortName?.value) || clean(m.License?.value);
    const author = clean(m.Artist?.value) || 'Unknown author';
    if (!FREE.test(licence)) return null;
    if ((ii.width || 0) < 1100) return null;                 // too small to use
    if ((ii.width || 0) / (ii.height || 1) < 1.15) return null; // want landscape
    return {
      title: p.title,
      file: ii.thumburl || ii.url,
      descUrl: ii.descriptionurl,
      licence,
      licenceUrl: clean(m.LicenseUrl?.value),
      author,
      caption: clean(m.ImageDescription?.value).slice(0, 180),
    };
  }).filter(Boolean);
}

async function exists(p) {
  try { await access(p, constants.F_OK); return true; } catch { return false; }
}

async function main() {
  await mkdir(IMG, { recursive: true });
  const credits = [];
  let saved = 0, skipped = 0;

  for (const trek of TREKS) {
    const dest = path.join(IMG, `${trek.slug}.jpg`);
    if (!FORCE && !LIST_ONLY && await exists(dest)) {
      console.log(`· ${trek.slug}: already present, skipping (use --force to replace)`);
      skipped++;
      continue;
    }

    let picked = null;
    for (const term of trek.terms) {
      process.stdout.write(`· ${trek.slug}: searching "${term}" … `);
      let list = [];
      try { list = await candidates(term); }
      catch (e) { console.log(`failed (${e.message})`); continue; }
      console.log(`${list.length} usable`);
      if (list.length) { picked = list[0]; break; }
    }

    if (!picked) { console.warn(`  ! ${trek.slug}: nothing freely licensed found — leaving the artwork in place`); continue; }
    if (LIST_ONLY) { console.log(`  → would use ${picked.title} (${picked.licence})`); continue; }

    const res = await fetch(picked.file, { headers: { 'User-Agent': UA } });
    if (!res.ok) { console.warn(`  ! ${trek.slug}: download failed ${res.status}`); continue; }
    await writeFile(dest, Buffer.from(await res.arrayBuffer()));
    console.log(`  ✓ ${trek.slug}.jpg ← ${picked.title}`);
    saved++;
    credits.push({ slug: trek.slug, ...picked });
  }

  if (credits.length) {
    const md = [
      '# Image credits',
      '',
      'Generated by `scripts/fetch-photos.mjs`. Every photograph below is used under a free',
      'licence from Wikimedia Commons. CC BY and CC BY-SA **require** that the author, the',
      'licence and a link to the source are shown wherever the image appears, so keep this',
      'list published at /photo-credits/.',
      '',
      ...credits.flatMap((c) => ([
        `## ${c.slug}.jpg`,
        '',
        `- **Source:** [${c.title}](${c.descUrl})`,
        `- **Author:** ${c.author}`,
        `- **Licence:** ${c.licence}${c.licenceUrl ? ` — ${c.licenceUrl}` : ''}`,
        ...(c.caption ? [`- **Description:** ${c.caption}`] : []),
        '',
      ])),
    ].join('\n');
    await writeFile(path.join(ROOT, 'IMAGE-CREDITS.md'), md);
    console.log('\nWrote IMAGE-CREDITS.md');
    console.log('Now copy its contents into the "Credits" section of photo-credits/index.html.');
  }

  console.log(`\nDone. ${saved} downloaded, ${skipped} already present.`);
  if (saved === 0 && skipped === 0) {
    console.log('Nothing was saved — the site will keep showing its own illustrated artwork, which is fine.');
  }
}

main().catch((e) => { console.error(e); process.exit(1); });
