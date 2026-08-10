# North London Dog Walking (dogwalkingnorthlondon.co.uk)

Static HTML lead-generation site, built as an SEO clone of londontreesurgeon.uk's
architecture, adapted for dog walking in North London. No framework, no build step
for the site itself (service pages are generated from a script).

## Structure

- `index.html` — homepage hub (hero, areas we cover, about, walks preview, trust,
  reviews, gallery, FAQ, contact form)
- `/dog-walking-services-in-north-london/` — services index ("View Our Services" target)
- `/dog-walking-in-north-london/` — main dog walking service page
- `/solo-dog-walks-in-north-london/`, `/group-dog-walks-in-north-london/`,
  `/puppy-visits-in-north-london/`, `/dog-boarding-in-north-london/`,
  `/overnight-pet-sitting-in-north-london/`, `/cat-visits-in-north-london/`,
  `/dog-taxi-in-north-london/` — service pages
- `/about-us/`, `/projects/`, `/contacts/` — core pages
- `/hampstead-heath-morning-solo/`, `/puppy-socialisation-in-highgate-woods/`,
  `/group-walk-at-alexandra-park/` — walk posts (portfolio)
- `thanks.html` — form confirmation page (noindex)
- `css/style.css`, `js/main.js` — shared assets
- `robots.txt`, `sitemap.xml`

## Editing service pages

Edit `scripts/service_data.py` (content) then regenerate:

```bash
python3 scripts/build_service_pages.py
```

Never edit the generated `/<slug>/index.html` files directly; edits get overwritten.

## Validation

```bash
python3 scripts/validate_site.py
```

Checks titles, meta descriptions, H1s, canonical, JSON-LD, internal links, word
counts and sitemap coverage.

## Deploy (when ready)

```bash
cd ~/Documents/dogwalkingnorthlondon
export NVM_DIR="$HOME/.nvm" && . "$NVM_DIR/nvm.sh" && nvm use 22
npx wrangler pages deploy . --project-name=dogwalkingnorthlondon --branch=main --commit-dirty=true
```

Then point the domain's CNAME (or AAAA/A records) at the Cloudflare Pages project.
Domain is on Cloudflare nameservers already.

## PLACEHOLDER CHECKLIST (do before go-live)

Everything below is a placeholder or sample and MUST be replaced before the site
goes live. Search the codebase for `PLACEHOLDER` to find every spot.

1. **Phone number** — currently `07700 900123` (Ofcom drama range). Replace in:
   header, contact section, footer, floating buttons, JSON-LD, service-page
   generator (`scripts/service_data.py` → `SITE["phone"]`).
2. **Email address** — currently `hello@dogwalkingnorthlondon.co.uk`. Replace in
   header/contact/footer/JSON-LD and in the FormSubmit action in `index.html`,
   `contacts/index.html`. Activate the FormSubmit alias before testing the form.
3. **Google review badge** (hero) — rating and count are sample values (`5.0`, `12`).
4. **Sample reviews** — the three review cards on the homepage are sample copy;
   replace with real Google reviews once you have them.
5. **Accreditations** — insurance/DBS/first aid claims must be true; confirm the
   home-boarding licence wording and council before go-live.
6. **Gallery photos** — all images are free-license Unsplash demo photos. Replace
   with real walk photos (alt text is written; keep the same pattern).
7. **Walk posts** — dates, dog names and addresses in the three posts are sample.
   Keep the structure (Job Address line works for local SEO) but use real walks.
8. **Social links** — Facebook/Instagram links are `#` placeholders.
9. **Opening hours** on /contacts/ — adjust to real availability.
10. **LocalBusiness schema** — deliberately has NO address (none fabricated).
    If you add a real street address to the site, add it to the JSON-LD too.

## Images & licensing

- `assets/img/logo.png` — AI-generated logo mark (OpenAI gpt-image-2): dog +
  London skyline (Big Ben, Shard, Gherkin), deep green / orange / cream palette.
  Regenerate if you want a different look; keep it square for the header/favicon.
- `assets/img/hero-parliament-hill.jpg` — "London from Parliament Hill" by
  Duncan Harris, CC BY 2.0, via Wikimedia Commons
  (https://commons.wikimedia.org/wiki/File:Flickr_-_Duncan~_-_London_from_Parliament_Hill_(1).jpg).
  Hero background is dark-overlaid, so a wide skyline shot works best.
- All other photos (about, gallery, walk posts) are free-license Unsplash demo
  photos and should be replaced with real walk photos before go-live.

## Design system

- Deep green base (`#14352a`), cream sections (`#faf6ee`), orange (`#e87c2a`)
  reserved for CTAs, green ticks for trust claims
- Fonts: Nunito (headings), Inter (body)
- Sticky header, floating Phone/WhatsApp/Email/SMS buttons bottom-right
- Mobile: hamburger nav, single-column grids

## SEO architecture (mirrors londontreesurgeon.uk)

- Homepage = North London service hub with all key sections
- Every service page targets `<service> in North London` (H1, title, first
  paragraph, meta, canonical, JSON-LD Service schema)
- LocalBusiness schema on home with `areaServed`, no fabricated address
- FAQPage schema on home for question-based keywords
- Internal linking: header dropdown, footer, homepage service grid, post pages
  cross-link to service pages
