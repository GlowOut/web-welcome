#!/usr/bin/env python3
"""Build features, pricing, freelancers and salons .html, and sitemap.xml.

    python3 tools/build_pages.py

The menu, footer, cookie banner, features list and prices are copied from
index.html, so run this after changing any of them. Everything else on these
pages is written below. GitHub Pages serves pricing.html at /pricing.
"""
import json
import re
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://helloglowout.com"
HOME = (ROOT / "index.html").read_text("utf-8")


def between(start, end):
    return HOME[HOME.index(start):HOME.index(end)]


def one(pattern, new, text):
    text, count = re.subn(pattern, lambda _: new, text, flags=re.S)
    if count != 1:
        raise SystemExit(f"index.html changed: expected one match for {pattern!r}, found {count}")
    return text


def section(start, end, name):
    """A home page section without its id and heading: the page's own H1 replaces them."""
    html = one(rf' id="{name}"', "", between(start, end))
    return one(r'        <div class="section-header">.*?\n        </div>\n\n', "", html)


FEATURES = one(
    r'        <a href="/pricing" class="features-price-banner">.*?</a>\n', "",
    section("<!-- Features Section -->", "<!-- Destinations Section -->", "features"),
)
PRICING = section("<!-- Pricing Section -->", "<!-- Footer -->", "pricing")


def cards(title, items):
    body = "".join(
        f'          <article class="info-card">\n            <span class="feature-icon" aria-hidden="true"><i class="fas {icon}"></i></span>\n'
        f"            <h3>{escape(heading)}</h3>\n            <p>{escape(text)}</p>\n          </article>\n"
        for icon, heading, text in items
    )
    return f"""    <section class="info">
      <div class="container">
        <h2 class="section-title">{escape(title)}</h2>
        <div class="info-grid">
{body}        </div>
      </div>
    </section>

"""


def faq(items):
    body = "".join(
        f'          <details class="faq-item">\n            <summary>{escape(q)}</summary>\n            <p>{escape(a)}</p>\n          </details>\n'
        for q, a in items
    )
    return f"""    <section class="info">
      <div class="container">
        <h2 class="section-title">Questions about pricing</h2>
        <div class="faq">
{body}        </div>
      </div>
    </section>

"""


def quote(name):
    """A partner's testimonial from the home page, by avatar file name."""
    found = [q for q in re.findall(r'<article class="testimonial-quote".*?</article>', HOME, re.S) if f"avatar-{name}" in q]
    return f"""    <section class="info info-quote">
      <div class="container">
          {re.sub(r' data-aos(-delay)?="[^"]*"', "", found[0])}
      </div>
    </section>

"""


PAGES = [
    {
        "slug": "features",
        "name": "Features",
        "title": "Salon Software Features & Tools | GlowOut Partners",
        "description": "Online booking, deposits, card payments, reminders, waitlists, team logins and reports. Every feature is included for £14.99 a month.",
        "h1": "Every feature, in one app",
        "intro": "Online booking, deposits, card payments, reminders, waitlists, team logins and reports. It’s all included for £14.99 a month.",
        "body": FEATURES + cards("What that means day to day", [
            ("fa-credit-card", "Fewer no-shows", "Ask for a deposit when clients book, as a fixed amount or a percentage. You can also save a card, so you can charge for a no-show or late cancellation."),
            ("fa-calendar", "Gaps filled faster", "Clients join a waitlist when you’re full. When a slot opens, let them know and turn it into a booking in a tap."),
            ("fa-wand-magic-sparkles", "Set up from a photo", "Take a photo of your price list and GlowOut drafts your services for you to check and edit."),
            ("fa-comment-sms", "Clients who remember", "Email and push reminders are included. If you want texts as well, SMS packs start at £6."),
            ("fa-users", "The right access for your team", "Give each person their own login and choose what they can see and change."),
            ("fa-briefcase", "Numbers you can use", "See your revenue, top services and what’s coming up, and download reports as PDF or CSV."),
        ]),
    },
    {
        "slug": "pricing",
        "name": "Pricing",
        "title": "Pricing: £14.99 a Month, No Commission | GlowOut Partners",
        "description": "One plan at £14.99 a month with every feature, unlimited bookings and team members, and no commission. See card fees and optional SMS packs.",
        "h1": "One price, everything included",
        "intro": "£14.99 a month for every feature, with unlimited bookings, clients, services and team members. No commission and no hidden charges.",
        "body": PRICING + faq([
            ("Does GlowOut take commission?", "No. You pay £14.99 a month and GlowOut doesn’t take a cut of your bookings."),
            ("What does it cost to take card payments?", "Stripe processes card payments at 1.5% + 20p, and Klarna at 4.99% + 35p. On a £50 service paid by card, you receive about £49.05. Fees can vary by card type and region."),
            ("Do I pay more for a bigger team?", "No. Team members are unlimited on the same plan, and each person can have their own login."),
            ("Do I have to buy text messages?", "No. Email and push reminders are included. SMS packs are optional: 100 texts for £6, 500 for £27 or 1,000 for £50."),
            ("Is it worth it if I work on my own?", "GlowOut is built for freelancers and mobile beauticians as well as salons. You get every feature, including deposits, no-show protection and your own booking link."),
        ]),
    },
    {
        "slug": "freelancers",
        "name": "For freelancers",
        "title": "App for Freelance & Mobile Beauticians | GlowOut Partners",
        "description": "Take bookings and deposits from one link, set your travel area and charges, and keep every client in one app. £14.99 a month, no commission.",
        "h1": "For freelance and mobile beauticians",
        "intro": "Take bookings and deposits from one link, set how far you travel and what you charge for it, and keep every client in one app.",
        "image": ("audience-freelancer.webp", "Freelance beauty professional at work"),
        "body": cards("Made for working on your own", [
            ("fa-shop", "Home visits, your way", "Set how far you’ll travel in miles and add a fixed or percentage travel charge. If you also work from a salon, home visits can have their own hours."),
            ("fa-calendar", "One link for your bio", "Get your own link, like yourname.glowout.me. Clients open it, see your services and prices, and book."),
            ("fa-credit-card", "Paid before you set off", "Ask for a deposit when clients book, and save a card to cover no-shows and late cancellations."),
            ("fa-users", "Every client in one place", "See past and upcoming visits, contact details and consultation forms without digging through messages."),
            ("fa-wand-magic-sparkles", "Quick to set up", "Take a photo of your price list and GlowOut drafts your services for you to check and edit."),
            ("fa-gift", "Ways to earn more", "Sell gift cards, packages and group classes from the same app, at no extra monthly cost."),
        ]) + quote("adele"),
    },
    {
        "slug": "salons",
        "name": "For salons",
        "title": "Salon Management Software for UK Salons | GlowOut Partners",
        "description": "Run your team, diary, deposits, clients and reports in one app. Unlimited staff logins and every feature for £14.99 a month, no commission.",
        "h1": "For salon owners and their teams",
        "intro": "Run your team, diary, deposits, clients and reports in one app. Staff logins are unlimited, so the price stays the same as you grow.",
        "image": ("audience-salon.webp", "Salon interior with beauty stations"),
        "body": cards("Made for a busy salon", [
            ("fa-users", "A login for everyone", "Add as many team members as you like. Choose Staff, View only or Full access, or pick exactly what each person can do."),
            ("fa-calendar", "One diary for the whole team", "See everyone’s bookings, holidays and working hours together."),
            ("fa-shop", "More than one location", "Manage several branches from one app, each with its own hours, services and team."),
            ("fa-credit-card", "Protected bookings", "Take deposits as a fixed amount or percentage, and save a card to cover no-shows and late cancellations."),
            ("fa-briefcase", "Reports without the spreadsheet", "See revenue, top services and who booked what, then download it as PDF or CSV."),
            ("fa-star", "Reviews that bring people in", "Collect reviews from your clients and show them on your GlowOut page."),
        ]) + quote("cw"),
    },
]


def head(page):
    url = f"{SITE}/{page['slug']}"
    title, description = escape(page["title"]), escape(page["description"])
    html = HOME[:HOME.index("  </head>")]
    html = re.sub(r'    (<!--[^\n]*-->\n    )?<script type="application/ld\+json">.*?</script>\n\n?', "", html, flags=re.S)
    html = one(r"<title>.*?</title>", f"<title>{title}</title>", html)
    for name in ("description", "twitter:title", "twitter:description", "twitter:url"):
        value = {"twitter:title": title, "twitter:url": url}.get(name, description)
        html = one(rf'<meta\s+name="{name}"\s+content="[^"]*"\s*/>', f'<meta name="{name}" content="{value}" />', html)
    for name, value in (("og:url", url), ("og:title", title), ("og:description", description)):
        html = one(rf'<meta\s+property="{name}"\s+content="[^"]*"\s*/>', f'<meta property="{name}" content="{value}" />', html)
    html = one(r'<link rel="canonical" href="[^"]*" />', f'<link rel="canonical" href="{url}" />', html)
    html = re.sub(r'(<link\s+rel="alternate"\s+href=")[^"]*', lambda m: m.group(1) + url, html)
    crumbs = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "GlowOut Partners", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": page["name"], "item": url},
        ],
    }
    return html.rstrip() + f'\n\n    <script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>\n  </head>\n'


def hero(page):
    image = ""
    if "image" in page:
        src, alt = page["image"]
        image = f'\n        <img class="page-hero-image" src="Images/{src}" alt="{escape(alt)}" width="600" height="900" />'
    return f"""    <main>
    <section class="page-hero{' page-hero-split' if image else ''}">
      <div class="container">
        <div class="page-hero-copy">
          <h1>{escape(page['h1'])}</h1>
          <p>{escape(page['intro'])}</p>
          <a href="https://glowout.me/partners/" class="btn page-btn" target="_blank" rel="noopener">
            Get started <i class="fas fa-arrow-right" aria-hidden="true"></i>
          </a>
        </div>{image}
      </div>
    </section>

"""


def more(page):
    links = "".join(
        f'          <a href="/{other["slug"]}">{other["name"]}</a>\n' for other in PAGES if other is not page
    )
    return f"""    <section class="page-more">
      <div class="container">
        <h2>Ready when you are</h2>
        <p>£14.99 a month, every feature included.</p>
        <a href="https://glowout.me/partners/" class="btn page-btn" target="_blank" rel="noopener">
          Get started <i class="fas fa-arrow-right" aria-hidden="true"></i>
        </a>
        <nav class="page-more-links" aria-label="More about GlowOut Partners">
{links}        </nav>
      </div>
    </section>
    </main>

"""


def build(page):
    menu = re.sub(r'href="#home"', 'href="/"', between("    <!-- Navigation -->", "    <!-- Hero Section -->"))
    menu = re.sub(r'href="#(\w+)"', r'href="/#\1"', menu)
    menu = menu.replace(f'<a href="/{page["slug"]}" class="nav-link', f'<a href="/{page["slug"]}" aria-current="page" class="nav-link active')
    html = (
        head(page) + "\n  <body>\n" + menu + hero(page) + page["body"].strip("\n").replace("<!-- ", "    <!-- ", 1).replace("        <!--", "    <!--", 1)
        + "\n\n" + more(page) + between("    <!-- Footer -->", "    <!-- Promo Offer Modal -->") + HOME[HOME.index("    <!-- Back to Top Button -->"):]
    )
    html = html.replace("<!DOCTYPE html>", "<!DOCTYPE html>\n<!-- Built by tools/build_pages.py. Don't edit this file. -->", 1)
    (ROOT / f"{page['slug']}.html").write_text(html, "utf-8")


for item in PAGES:
    build(item)

today = date.today().isoformat()
urls = "".join(
    f"  <url>\n    <loc>{SITE}/{slug}</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n" for slug in ["", *(p["slug"] for p in PAGES)]
)
(ROOT / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', "utf-8"
)
print("Built", ", ".join(p["slug"] for p in PAGES), "and sitemap.xml")
