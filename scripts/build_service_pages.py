#!/usr/bin/env python3
"""Build service pages for North London Dog Walking.

Edit scripts/service_data.py, then run:
    python3 scripts/build_service_pages.py

Generates:
  dog-walking-services-in-north-london/index.html   (services index)
  <slug>/index.html                                  (one per service)
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from service_data import SITE, SERVICES, WHY_CHOOSE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

AREAS_JSON = json.dumps([a.strip() for a in SITE["areas"].split(",")])

SERVICE_LINKS = [
    ("Dog Walking", "/dog-walking-in-north-london/"),
    ("Solo Dog Walks", "/solo-dog-walks-in-north-london/"),
    ("Group Dog Walks", "/group-dog-walks-in-north-london/"),
    ("Puppy Visits", "/puppy-visits-in-north-london/"),
    ("Dog Boarding", "/dog-boarding-in-north-london/"),
    ("Overnight Pet Sitting", "/overnight-pet-sitting-in-north-london/"),
    ("Cat Visits", "/cat-visits-in-north-london/"),
    ("Dog Taxi", "/dog-taxi-in-north-london/"),
]

INDEX_INTROS = {
    "Dog Walking": "Daily dog walking for dogs across North London, solo or in small groups.",
    "Solo Dog Walks": "One-to-one walks for dogs who prefer their own company, including reactive, nervous and senior dogs.",
    "Group Dog Walks": "Small groups of up to four dogs, matched by size and temperament.",
    "Puppy Visits": "Toilet breaks, feeding, socialisation and company for puppies home alone.",
    "Dog Boarding": "Licensed home boarding in our house while you're away.",
    "Overnight Pet Sitting": "We stay in your home so your pets keep their own routine.",
    "Cat Visits": "Feeding, litter, medication and company for cats while you're away.",
    "Dog Taxi": "Vet runs, groomer pickups and boarding drop-offs across North London.",
}


def header(active_services=False, active_page=None):
    active = {}
    if active_services:
        active["services"] = ' class="active"'
    if active_page:
        active[active_page] = ' class="active"'
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}}</title>
<meta name="description" content="{{meta}}">
<link rel="canonical" href="{SITE['domain']}{{canonical}}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta property="og:title" content="{{title}}">
<meta property="og:description" content="{{meta}}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE['domain']}{{canonical}}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🐾</text></svg>">
{{schema}}
</head>
<body>

<!-- ============ HEADER ============ -->
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="/" aria-label="North London Dog Walking home">
      <svg viewBox="0 0 24 24" fill="none" stroke="#e87c2a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <circle cx="11" cy="4" r="2"/><circle cx="18" cy="8" r="2"/><circle cx="20" cy="16" r="2"/><circle cx="9" cy="20" r="2"/>
        <path d="M10.5 5.5 12 8l-1.5 3.5L12 15l-2 4M18.5 9.5 15 12l1 4M19 18l-3-1-1 3"/>
      </svg>
      <span class="brand-name">North London Dog Walking<span>Dog Walking &amp; Pet Care</span></span>
    </a>
    <nav class="main-nav" aria-label="Primary">
      <ul>
        <li><a href="/"{active.get('home','')}>Home</a></li>
        <li><a href="/about-us/"{active.get('about','')}>About Us</a></li>
        <li class="has-dropdown">
          <a href="/dog-walking-services-in-north-london/"{active.get('services','')}>Services</a>
          <div class="dropdown">
            <a href="/dog-walking-in-north-london/">Dog Walking</a>
            <a href="/solo-dog-walks-in-north-london/">Solo Dog Walks</a>
            <a href="/group-dog-walks-in-north-london/">Group Dog Walks</a>
            <a href="/puppy-visits-in-north-london/">Puppy Visits</a>
            <a href="/dog-boarding-in-north-london/">Dog Boarding</a>
            <a href="/overnight-pet-sitting-in-north-london/">Overnight Pet Sitting</a>
            <a href="/cat-visits-in-north-london/">Cat Visits</a>
            <a href="/dog-taxi-in-north-london/">Dog Taxi</a>
            <a href="/dog-walking-services-in-north-london/" class="all-services">All Services &rarr;</a>
          </div>
        </li>
        <li><a href="/projects/"{active.get('projects','')}>Walks</a></li>
        <li><a href="/contacts/"{active.get('contacts','')}>Contact</a></li>
      </ul>
    </nav>
    <div class="header-cta">
      <!-- PLACEHOLDER: replace phone number with the real one -->
      <a class="header-phone" href="{SITE['phone_href']}">{SITE['phone']}</a>
      <a class="btn btn-sm" href="/contacts/">Get A Quote</a>
    </div>
    <button class="nav-toggle" aria-label="Open menu">&#9776;</button>
  </div>
</header>
"""


def footer():
    service_items = "\n".join(
        f'          <li><a href="{href}">{label}</a></li>' for label, href in SERVICE_LINKS
    )
    return f"""
<!-- ============ FOOTER ============ -->
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <span class="brand-name">North London Dog Walking</span>
        <p>Local dog walking and pet care across North London. Solo walks, group walks, puppy visits, home boarding and pet sitting. Free meet and greet first.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="/">Home</a></li>
          <li><a href="/about-us/">About Us</a></li>
          <li><a href="/projects/">Walks &amp; Visits</a></li>
          <li><a href="/contacts/">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
{service_items}
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="{SITE['phone_href']}">{SITE['phone']}</a></li>
          <li><a href="mailto:{SITE['email']}">{SITE['email']}</a></li>
          <li>North London</li>
        </ul>
        <p style="margin-top:14px;">Follow us</p>
        <ul>
          <!-- PLACEHOLDER: link to real social profiles -->
          <li><a href="#">Facebook</a></li>
          <li><a href="#">Instagram</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="container">
        <span>&copy; 2026 North London Dog Walking. All rights reserved.</span>
        <span>Serving Barnet, Finchley, Muswell Hill, Crouch End, Highgate, Hampstead and across North London</span>
      </div>
    </div>
  </div>
</footer>

<!-- ============ FLOATING CONTACT ============ -->
<div class="float-contact">
  <!-- PLACEHOLDER: replace phone number -->
  <a class="fc-phone" href="{SITE['phone_href']}" aria-label="Call us">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
  </a>
  <!-- PLACEHOLDER: replace WhatsApp link (https://wa.me/447700900123) -->
  <a class="fc-whatsapp" href="https://wa.me/447700900123" aria-label="WhatsApp us">
    <svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.297-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413z"/></svg>
  </a>
  <a class="fc-email" href="mailto:{SITE['email']}" aria-label="Email us">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>
  </a>
  <!-- PLACEHOLDER: replace SMS link (sms:+447700900123) -->
  <a class="fc-sms" href="sms:+447700900123" aria-label="Send us a text">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
  </a>
</div>

<script src="/js/main.js"></script>
</body>
</html>
"""


def service_schema(name, url):
    return f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "WebPage",
      "@id": "{SITE['domain']}{url}#webpage",
      "url": "{SITE['domain']}{url}",
      "name": "{name}",
      "isPartOf": {{ "@id": "{SITE['domain']}/#website" }}
    }},
    {{
      "@type": "Service",
      "serviceType": "{name}",
      "provider": {{
        "@type": "LocalBusiness",
        "name": "{SITE['name']}",
        "url": "{SITE['domain']}/",
        "telephone": "{SITE['phone']}"
      }},
      "areaServed": {AREAS_JSON},
      "url": "{SITE['domain']}{url}"
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "{SITE['domain']}/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Services", "item": "{SITE['domain']}/dog-walking-services-in-north-london/" }},
        {{ "@type": "ListItem", "position": 3, "name": "{name}", "item": "{SITE['domain']}{url}" }}
      ]
    }}
  ]
}}
</script>"""


def why_choose_html():
    items = "\n".join(
        f'      <li><strong>{title}:</strong> {body}</li>' for title, body in WHY_CHOOSE
    )
    return f"""      <div class="why-box">
        <h2>Why Choose North London Dog Walking?</h2>
        <ul class="tick-list" style="margin-top:14px;">
{items}
        </ul>
      </div>"""


def service_page(svc):
    subs = "\n".join(
        f'      <li><h3>{i}. {title}</h3><p>{body}</p></li>'
        for i, (title, body) in enumerate(svc["subsections"], 1)
    )
    url = f"/{svc['slug']}/"
    html = header(active_services=True).format(
        title=svc["page_title"],
        meta=svc["meta"],
        canonical=url,
        schema=service_schema(svc["crumb"], url),
    )
    html += f"""
<!-- ============ PAGE HERO ============ -->
<section class="page-hero">
  <div class="container">
    <p class="crumbs"><a href="/">Home</a> / <a href="/dog-walking-services-in-north-london/">Services</a> / {svc['crumb']}</p>
    <h1>{svc['h1']}</h1>
  </div>
</section>

<section class="section">
  <div class="container">
    <article class="article">
      <p>{svc['intro']}</p>
      <h2>Our {svc['crumb']} Services</h2>
      <ol class="services">
{subs}
      </ol>
{why_choose_html()}
      <h2>Get in Touch for {svc['crumb']} in North London</h2>
      <p>{svc['cta']}</p>
      <div class="cta-strip">
        <h2>Free Meet And Greet</h2>
        <p>Call {SITE['phone']} or send the form and we'll get back to you the same day.</p>
        <a class="btn" href="/contacts/">Get A Free Quote</a>
      </div>
    </article>
  </div>
</section>
"""
    html += footer()
    return svc["slug"], html


def index_page():
    url = "/dog-walking-services-in-north-london/"
    title = "Dog Walking Services in North London - North London Dog Walking"
    meta = "All dog walking and pet care services across North London: solo walks, group walks, puppy visits, home boarding, pet sitting, cat visits and dog taxi."
    html = header(active_services=True).format(
        title=title, meta=meta, canonical=url,
        schema=service_schema("Dog Walking Services", url),
    )
    items = "\n".join(
        f"""      <div class="card" style="padding:20px 24px;">
        <h3 style="margin-bottom:4px;"><a href="{href}">{label}</a></h3>
        <p style="margin:0;">{INDEX_INTROS[label]}</p>
      </div>"""
        for label, href in SERVICE_LINKS
    )
    html += f"""
<!-- ============ PAGE HERO ============ -->
<section class="page-hero">
  <div class="container">
    <p class="crumbs"><a href="/">Home</a> / Services</p>
    <h1>Dog Walking Services In North London</h1>
  </div>
</section>

<section class="section">
  <div class="container">
    <article class="article">
      <p>All the dog care services we offer across North London in one place. If you're not sure what your dog needs, call us and we'll talk it through.</p>
      <h2>Our Dog Walking Services In North London</h2>
      <div class="grid-2" style="margin-top:18px; align-items:stretch;">
{items}
      </div>
{why_choose_html()}
      <h2>Get in Touch for Dog Walking Services in North London</h2>
      <p>Every service starts the same way: a free meet and greet at your home, so you and your dog can meet us before we take the first walk. Call {SITE['phone']} or send the form and we'll get back to you the same day.</p>
      <div class="cta-strip">
        <h2>Free Meet And Greet</h2>
        <p>Call {SITE['phone']} or send the form and we'll get back to you the same day.</p>
        <a class="btn" href="/contacts/">Get A Free Quote</a>
      </div>
    </article>
  </div>
</section>
"""
    html += footer()
    return "dog-walking-services-in-north-london", html


def main():
    pages = [index_page()] + [service_page(svc) for svc in SERVICES]
    for slug, html in pages:
        out_dir = os.path.join(ROOT, slug)
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "index.html")
        with open(path, "w") as f:
            f.write(html)
        print(f"Wrote {path} ({len(html)} bytes)")


if __name__ == "__main__":
    main()
