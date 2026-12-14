#!/usr/bin/env python3
"""Generates the suburb pages, the blog (content/blog/*.md) and sitemap.xml.

Run from the repo root after editing SUBURBS:  python3 scripts/build.py
The output is committed, so Vercel serves plain files with no build step.
"""
import datetime
import html
import json
import os

SITE = "https://www.josephdrivingschool.com.au"
PHONE = "0412 489 478"
TEL = "+61412489478"

SUBURBS = [
    {
        "slug": "fairfield",
        "name": "Fairfield",
        "title": "Driving Lessons Fairfield | Joseph Driving School",
        "desc": "Driving lessons in Fairfield and Canley Vale for learners of all ages. Beginner lessons, test preparation and refreshers. Call 0412 489 478.",
        "intro": "Fairfield is home. Joseph Driving School is based in Fairfield West, so lessons around Fairfield are on streets we know well.",
        "practice": "Lessons start on quieter residential streets, then move to the roads you'll actually drive on: The Horsley Drive, Hamilton Road and the Cumberland Highway. We also practise around the busy Ware Street shopping area, where pedestrians, parking cars and buses all need watching at once.",
        "nearby": ["Canley Vale", "Smithfield", "Guildford", "Cabramatta", "Wetherill Park"],
        "faq": [
            ("Do you teach in Canley Vale?", "Yes. Canley Vale is right next to Fairfield and close to our base in Fairfield West."),
        ],
    },
    {
        "slug": "liverpool",
        "name": "Liverpool",
        "title": "Driving Lessons Liverpool | Joseph Driving School",
        "desc": "Driving lessons in Liverpool, Mount Pritchard and nearby. Beginner lessons, driving test preparation and refreshers. Call 0412 489 478.",
        "intro": "Learning to drive in Liverpool means getting comfortable with some of Western Sydney's busiest roads. We build up to them step by step.",
        "practice": "Once the basics are solid, lessons move onto multi-lane roads like the Hume Highway, Elizabeth Drive and Hoxton Park Road, so lane changes, merging and big intersections become second nature before your test.",
        "nearby": ["Mount Pritchard", "Cecil Hills", "Elizabeth Hills", "Bonnyrigg", "Cabramatta"],
        "faq": [
            ("Can you help with busy multi-lane roads?", "Yes. We practise lane changes, merging and large intersections on Liverpool's main roads once you're ready."),
        ],
    },
    {
        "slug": "parramatta",
        "name": "Parramatta",
        "title": "Driving Lessons Parramatta | Joseph Driving School",
        "desc": "Driving lessons in Parramatta, Granville, Oatlands and Ermington. Build confidence in city traffic. Call Joseph Driving School on 0412 489 478.",
        "intro": "Parramatta is Sydney's second CBD, and driving here takes real confidence. Lessons help you get there calmly, at your own pace.",
        "practice": "Lessons cover city-style driving around Church Street, James Ruse Drive and the Great Western Highway: heavy traffic, frequent signals, pedestrians, and sharing the road with the light rail.",
        "nearby": ["Granville", "Oatlands", "Ermington", "Merrylands", "Guildford"],
        "faq": [
            ("Do you teach in Oatlands and Ermington?", "Yes. We cover Oatlands and Ermington as well as Parramatta and Granville."),
            ("I'm nervous about city traffic. Can you help?", "Yes. We start away from the busiest streets and only move into heavier traffic when you're ready."),
        ],
    },
    {
        "slug": "merrylands",
        "name": "Merrylands",
        "title": "Driving Lessons Merrylands & Guildford | Joseph Driving School",
        "desc": "Driving lessons in Merrylands, Guildford and Granville for learners of all ages. Beginner lessons, test preparation and refreshers. Call 0412 489 478.",
        "intro": "Merrylands, Guildford and Granville sit between Fairfield and Parramatta, so they're a regular part of our lesson area.",
        "practice": "Lessons use Merrylands Road, Woodville Road and Guildford Road, with practice at busy shopping-centre car parks, roundabouts and right turns across steady traffic.",
        "nearby": ["Guildford", "Granville", "Parramatta", "Fairfield"],
        "faq": [
            ("Do you cover Guildford and Granville?", "Yes. Guildford and Granville are both in our lesson area."),
        ],
    },
    {
        "slug": "cabramatta",
        "name": "Cabramatta",
        "title": "Driving Lessons Cabramatta | Joseph Driving School",
        "desc": "Driving lessons in Cabramatta, Canley Vale and Bonnyrigg. Beginner lessons, test preparation and refreshers. Call Joseph Driving School on 0412 489 478.",
        "intro": "Cabramatta is just down the road from our base in Fairfield West, so it's one of the areas we teach in most.",
        "practice": "Lessons cover the busy streets around John Street, plus Cabramatta Road and the Hume Highway, with plenty of practice at parking, pedestrian crossings and roundabouts.",
        "nearby": ["Canley Vale", "Mount Pritchard", "Bonnyrigg", "St Johns Park", "Fairfield"],
        "faq": [
            ("Is Cabramatta close to where you're based?", "Yes. We're based in nearby Fairfield West."),
        ],
    },
    {
        "slug": "wetherill-park",
        "name": "Wetherill Park",
        "title": "Driving Lessons Wetherill Park & Smithfield | Joseph Driving School",
        "desc": "Driving lessons in Wetherill Park, Smithfield and Horsley Park. Learners of all ages and levels. Call Joseph Driving School on 0412 489 478.",
        "intro": "Wetherill Park and Smithfield sit right next to our base in Fairfield West, making them some of the easiest areas for us to teach in.",
        "practice": "Lessons use The Horsley Drive, Cowpasture Road and the streets around the industrial area, where you learn to share the road safely with trucks and other heavy vehicles.",
        "nearby": ["Smithfield", "Horsley Park", "Bossley Park", "Abbotsbury"],
        "faq": [
            ("Do you teach around Smithfield and Horsley Park too?", "Yes. Smithfield and Horsley Park are both close to our base."),
        ],
    },
    {
        "slug": "bossley-park",
        "name": "Bossley Park",
        "title": "Driving Lessons Bossley Park & Cecil Hills | Joseph Driving School",
        "desc": "Driving lessons in Bossley Park, Abbotsbury, Cecil Hills, Elizabeth Hills, Bonnyrigg and St Johns Park. Call Joseph Driving School on 0412 489 478.",
        "intro": "Bossley Park, Abbotsbury and Cecil Hills are a short drive from our base in Fairfield West, with plenty of quiet streets for first lessons.",
        "practice": "New learners start on the quieter residential streets, then progress to busier roads like Cowpasture Road and Elizabeth Drive for higher speeds, lane changes and larger intersections.",
        "nearby": ["Abbotsbury", "Cecil Hills", "Elizabeth Hills", "Bonnyrigg", "St Johns Park", "Horsley Park"],
        "faq": [
            ("Do you cover Elizabeth Hills and Cecil Hills?", "Yes. Both are in our lesson area, along with Abbotsbury, Bonnyrigg and St Johns Park."),
        ],
    },
    {
        "slug": "blacktown",
        "name": "Blacktown",
        "title": "Driving Lessons Blacktown & Toongabbie | Joseph Driving School",
        "desc": "Driving lessons in Blacktown and Toongabbie for beginners, test preparation and refreshers. Learners of all ages and levels. Call 0412 489 478.",
        "intro": "Blacktown mixes quiet suburban streets with fast arterial roads, which makes it a good place to build every skill you need for the test.",
        "practice": "We start in the side streets and work up to roads like the Great Western Highway, Richmond Road and Flushcombe Road, practising speed management, roundabouts and right turns across traffic.",
        "nearby": ["Toongabbie", "Seven Hills", "Prospect"],
        "faq": [
            ("Do you teach in Toongabbie?", "Yes. Toongabbie is in our lesson area along with Blacktown."),
        ],
    },
]

# Every suburb the business targets, shown on the homepage and landing page.
AREAS = [
    "Fairfield", "Canley Vale", "Smithfield", "Wetherill Park", "Bossley Park", "Abbotsbury",
    "Horsley Park", "Cecil Hills", "Elizabeth Hills", "Bonnyrigg", "St Johns Park", "Cabramatta",
    "Mount Pritchard", "Liverpool", "Guildford", "Merrylands", "Granville", "Parramatta",
    "Oatlands", "Ermington", "Toongabbie", "Blacktown",
]

HEAD_COMMON = """  <meta name="theme-color" content="#ffd400">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="preload" href="/assets/fonts/archivo-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/manrope-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/manrope-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/styles.css?v=e2d1b295">"""

PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'

FORM = """        <form id="booking-form" class="form-card" novalidate>
          <h2>Request a call back</h2>
          <p class="sub">Leave your details and we'll call you to book a time. Lessons are in an automatic car.</p>
          <div class="row-2">
            <div class="field">
              <label for="f-name">Your name</label>
              <input id="f-name" name="name" autocomplete="name" required>
            </div>
            <div class="field">
              <label for="f-phone">Mobile number</label>
              <input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required>
            </div>
          </div>
          <div class="field">
            <label for="f-suburb">Suburb</label>
            <input id="f-suburb" name="suburb" autocomplete="address-level2" value="{suburb}">
          </div>
          <div class="field">
            <fieldset>
              <legend>Driving experience</legend>
              <div class="choices">
                <label><input type="radio" name="experience" value="Never driven"><span>Never driven</span></label>
                <label><input type="radio" name="experience" value="Some practice"><span>Some practice</span></label>
                <label><input type="radio" name="experience" value="Test coming up"><span>Test coming up</span></label>
                <label><input type="radio" name="experience" value="Refresher"><span>Refresher</span></label>
              </div>
            </fieldset>
          </div>
          <div class="field">
            <label for="f-when">Best time to call</label>
            <select id="f-when" name="when">
              <option value="">Any time</option>
              <option>Morning</option>
              <option>Afternoon</option>
              <option>Evening</option>
            </select>
          </div>
          <div class="hp" aria-hidden="true"><label>Company <input name="company" tabindex="-1" autocomplete="off"></label></div>
          <button class="btn btn-plate" type="submit">Request a call back</button>
          <p class="form-msg" role="status" aria-live="polite"></p>
          <div class="fallback" role="alert">
            <strong>One more tap.</strong> Send your details to us by text and we'll call you back.
            <a class="btn btn-ink" href="sms:+61412489478">Send by text</a>
          </div>
          <p class="privacy-note">We only use your details to contact you about lessons. <a href="/privacy">Privacy</a></p>
        </form>"""


def area_links(current=None):
    items = []
    for s in SUBURBS:
        if s["slug"] == current:
            continue
        items.append('<li><a href="/driving-lessons/%s">%s</a></li>' % (s["slug"], html.escape(s["name"])))
    return "".join(items)


def footer():
    return """  <footer class="site-footer">
    <div class="wrap">
      <a class="brand" href="/"><span class="plate" aria-hidden="true">L</span><span>Joseph Driving School<small>Fairfield West, NSW</small></span></a>
      <address class="footer-address">96 Lombard Street, Fairfield West NSW 2165</address>
      <ul class="footer-links">
        <li><a href="tel:+61412489478" data-action="call" data-phone-text>0412 489 478</a></li>
        <li><a href="https://www.facebook.com/josephdrivingschool/" rel="noopener" target="_blank">Facebook</a></li>
        <li><a href="/blog">Driving tips</a></li>
        <li><a href="/review" rel="noopener" target="_blank">Leave a review</a></li>
        <li><a href="/privacy">Privacy</a></li>
      </ul>
      <nav class="footer-areas" aria-label="Areas we cover">
        <span>Driving lessons in:</span>
        <ul>%s</ul>
      </nav>
      <p class="copy">© <span data-year>2026</span> Joseph Driving School</p>
    </div>
  </footer>""" % area_links()


def suburb_page(s):
    url = "%s/driving-lessons/%s" % (SITE, s["slug"])
    name = html.escape(s["name"])
    faq_all = s["faq"] + [
        ("Do lessons count towards my logbook?", "Yes. In NSW, each one-hour lesson with a licensed driving instructor is recorded as three logbook hours, for up to ten lessons (30 hours)."),
        ("How much do lessons cost?", "Call or message us for current prices."),
    ]
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "serviceType": "Driving lessons",
            "name": "Driving lessons in %s" % s["name"],
            "url": url,
            "provider": {"@id": SITE + "/#school"},
            "areaServed": [{"@type": "Place", "name": n + ", NSW"} for n in [s["name"]] + s["nearby"]],
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Driving lessons in %s" % s["name"], "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_all
            ],
        },
    ]
    faq_html = "\n".join(
        "          <details>\n            <summary>%s</summary>\n            <p>%s</p>\n          </details>" % (html.escape(q), html.escape(a))
        for q, a in faq_all
    )
    # Nearby suburbs: open their own page if they have one; otherwise jump to this
    # page's booking form with the suburb filled in.
    own = {x["name"]: x["slug"] for x in SUBURBS}
    def nearby_chip(n):
        if n in own:
            return '<li><a href="/driving-lessons/%s">%s</a></li>' % (own[n], html.escape(n))
        return '<li><a href="#booking-form" data-suburb="%s">%s</a></li>' % (html.escape(n), html.escape(n))
    nearby = "".join(nearby_chip(n) for n in s["nearby"])

    return """<!doctype html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Joseph Driving School">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{site}/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="en_AU">
  <meta name="twitter:card" content="summary_large_image">
{head}
  <script type="application/ld+json">{schema}</script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>

  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="/">
        <span class="plate" aria-hidden="true">L</span>
        <span>Joseph Driving School<small>Fairfield West · Western Sydney</small></span>
      </a>
      <nav class="nav" aria-label="Main">
        <a href="/#lessons">Lessons</a>
        <a href="/#areas">Areas</a>
        <a href="/#faq">FAQ</a>
        <a href="/blog">Driving tips</a>
        <a class="btn btn-plate btn-sm" href="tel:{tel}" data-action="call">Call <span data-phone-text>{phone}</span></a>
      </nav>
    </div>
  </header>

  <main id="main">
    <nav class="crumbs wrap" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <span aria-current="page">Driving lessons in {name}</span></nav>

    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <span class="eyebrow"><span class="plate sm" aria-hidden="true">L</span> {name} &amp; nearby suburbs</span>
          <h1>Driving lessons in <em>{name}</em></h1>
          <p class="lede">{intro}</p>
          <div class="btn-row">
            <a class="btn btn-plate" href="tel:{tel}" data-action="call">{svg} Call <span data-phone-text>{phone}</span></a>
            <a class="btn btn-ghost" href="sms:{tel}" data-action="sms">Send a text</a>
            <a class="btn btn-ghost hidden" href="#" data-action="whatsapp">WhatsApp</a>
          </div>
          <ul class="hero-points">
            <li><span class="tick" aria-hidden="true">✓</span> Lessons for learners of all ages and levels</li>
            <li><span class="tick" aria-hidden="true">✓</span> Beginner lessons, test preparation and refreshers</li>
            <li><span class="tick" aria-hidden="true">✓</span> Each lesson counts as 3 logbook hours (NSW rules)</li>
          </ul>
        </div>
{form}
      </div>
    </section>

    <section class="alt">
      <div class="wrap prose">
        <span class="kicker">Where you'll practise</span>
        <h2>Learning to drive around {name}</h2>
        <p>{practice}</p>
        <p>Every learner is different, so your lessons follow what you need to work on, whether that's your very first drive, getting test-ready, or rebuilding confidence after time off the road.</p>
        <h3>Lessons we offer in {name}</h3>
        <ul class="tick-list">
          <li>First lessons for new learners</li>
          <li>Driving test preparation</li>
          <li>Refresher lessons</li>
          <li>Lessons for overseas licence holders</li>
        </ul>
      </div>
    </section>

    <section>
      <div class="wrap">
        <div class="section-head">
          <span class="kicker">Nearby</span>
          <h2>Also covering suburbs near {name}</h2>
        </div>
        <ul class="areas nearby">{nearby}</ul>
        <p class="areas-note">See also: </p>
        <ul class="areas linked">{others}</ul>
      </div>
    </section>

    <section class="alt">
      <div class="wrap">
        <div class="section-head">
          <span class="kicker">FAQ</span>
          <h2>Questions about lessons in {name}</h2>
        </div>
        <div class="faq">
{faq}
        </div>
      </div>
    </section>

    <div class="cta-band">
      <div class="wrap">
        <h2>Book a driving lesson in {name}.</h2>
        <div class="btn-row">
          <a class="btn btn-ink" href="tel:{tel}" data-action="call">Call <span data-phone-text>{phone}</span></a>
          <a class="btn btn-ghost" href="#booking-form">Request a call back</a>
        </div>
      </div>
    </div>
  </main>

{footer}

  <div class="mobile-bar">
    <a class="btn btn-plate" href="tel:{tel}" data-action="call">Call now</a>
    <a class="btn btn-ink" href="#booking-form">Call back</a>
  </div>

  <script src="/assets/config.js?v=e2d1b295"></script>
  <script src="/assets/site.js?v=e2d1b295" defer></script>
</body>
</html>
""".format(
        title=html.escape(s["title"]),
        desc=html.escape(s["desc"]),
        url=url,
        site=SITE,
        head=HEAD_COMMON,
        schema=json.dumps(schema, ensure_ascii=False),
        name=name,
        intro=html.escape(s["intro"]),
        practice=html.escape(s["practice"]),
        tel=TEL,
        phone=PHONE,
        svg=PHONE_SVG,
        form=FORM.replace("{suburb}", name),
        nearby=nearby,
        others=area_links(s["slug"]),
        faq=faq_html,
        footer=footer(),
    )


# ---------------------------------------------------------------------------
# Blog ("Driving tips"): one Markdown file per article in content/blog/.
# File name: YYYY-MM-DD-slug.md, starting with a front-matter block:
#   ---
#   title: Article title (shown as the H1)
#   description: One sentence for Google and social previews (under 160 chars)
#   date: 2026-12-15
#   slug: url-slug
#   updated: 2026-12-20        (optional)
#   ---
# Articles dated in the future are skipped until that day's build.
# ---------------------------------------------------------------------------

def _inline(text):
    import re
    out = html.escape(text, quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    def link(m):
        label, href = m.group(1), m.group(2)
        ext = href.startswith("http") and "josephdrivingschool.com.au" not in href
        attrs = ' rel="noopener" target="_blank"' if ext else ""
        return '<a href="%s"%s>%s</a>' % (html.escape(href), attrs, label)
    out = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, out)
    return out


def _anchor(text):
    import re
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def md_to_html(md):
    """Small Markdown subset: ## / ### headings, paragraphs, - and 1. lists,
    > tip boxes, **bold** and [links](url). Returns (html, list of (id, h2))."""
    import re
    lines = md.strip("\n").split("\n")
    out, toc, para, items, kind, quote = [], [], [], [], None, []

    def flush():
        nonlocal para, items, kind, quote
        if para:
            out.append("<p>%s</p>" % _inline(" ".join(para)))
            para = []
        if items:
            tag = "ol" if kind == "ol" else "ul"
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % _inline(i) for i in items), tag))
            items, kind = [], None
        if quote:
            out.append('<aside class="tip"><p>%s</p></aside>' % _inline(" ".join(quote)))
            quote = []

    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            flush()
            continue
        if line.startswith("### "):
            flush()
            out.append("<h3>%s</h3>" % _inline(line[4:]))
        elif line.startswith("## "):
            flush()
            t = line[3:]
            a = _anchor(t)
            toc.append((a, t))
            out.append('<h2 id="%s">%s</h2>' % (a, _inline(t)))
        elif re.match(r"^[-*] ", line):
            if kind not in (None, "ul") or para or quote:
                flush()
            kind = "ul"
            items.append(line[2:])
        elif re.match(r"^\d+\. ", line):
            if kind not in (None, "ol") or para or quote:
                flush()
            kind = "ol"
            items.append(re.sub(r"^\d+\. ", "", line))
        elif line.startswith("> "):
            if para or items:
                flush()
            quote.append(line[2:])
        elif items and raw.startswith("  "):
            items[-1] += " " + line.strip()
        else:
            if items or quote:
                flush()
            para.append(line.strip())
    flush()
    return "\n".join(out), toc


def load_posts(root, include_future=False):
    import glob
    today = datetime.date.today().isoformat()
    posts = []
    for path in sorted(glob.glob(os.path.join(root, "content", "blog", "[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-*.md"))):
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        if not text.startswith("---"):
            raise SystemExit("Missing front matter: " + path)
        _, head, body = text.split("---", 2)
        meta = {}
        for ln in head.strip().splitlines():
            k, _, v = ln.partition(":")
            meta[k.strip()] = v.strip()
        for k in ("title", "description", "date", "slug"):
            if not meta.get(k):
                raise SystemExit("%s: front matter needs '%s'" % (path, k))
        if meta["date"] > today and not include_future:
            continue
        body_html, toc = md_to_html(body)
        words = len(body.split())
        meta.update(body=body_html, toc=toc, minutes=max(3, round(words / 220)), url="%s/blog/%s" % (SITE, meta["slug"]))
        posts.append(meta)
    posts.sort(key=lambda p: p["date"], reverse=True)
    slugs = [p["slug"] for p in posts]
    if len(slugs) != len(set(slugs)):
        raise SystemExit("Two blog posts share a slug")
    return posts


def nice_date(iso):
    d = datetime.date.fromisoformat(iso)
    return "%d %s %d" % (d.day, d.strftime("%B"), d.year)


def page_shell(title, desc, url, schema, crumbs, main, og_type="website"):
    """Common page wrapper for generated pages other than suburb pages."""
    return """<!doctype html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="application/rss+xml" title="Joseph Driving School: Driving tips" href="/blog/feed.xml">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Joseph Driving School">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{site}/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="en_AU">
  <meta name="twitter:card" content="summary_large_image">
{head}
  <script type="application/ld+json">{schema}</script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>

  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="/">
        <span class="plate" aria-hidden="true">L</span>
        <span>Joseph Driving School<small>Fairfield West · Western Sydney</small></span>
      </a>
      <nav class="nav" aria-label="Main">
        <a href="/#lessons">Lessons</a>
        <a href="/#areas">Areas</a>
        <a href="/blog">Driving tips</a>
        <a class="btn btn-plate btn-sm" href="tel:{tel}" data-action="call">Call <span data-phone-text>{phone}</span></a>
      </nav>
    </div>
  </header>

  <main id="main">
    <nav class="crumbs wrap" aria-label="Breadcrumb">{crumbs}</nav>
{main}
  </main>

{footer}

  <div class="mobile-bar">
    <a class="btn btn-plate" href="tel:{tel}" data-action="call">Call now</a>
    <a class="btn btn-ink" href="/#book">Call back</a>
  </div>

  <script src="/assets/config.js?v=e2d1b295"></script>
  <script src="/assets/site.js?v=e2d1b295" defer></script>
</body>
</html>
""".format(
        title=html.escape(title), desc=html.escape(desc), url=url, site=SITE, og_type=og_type,
        head=HEAD_COMMON, schema=json.dumps(schema, ensure_ascii=False), crumbs=crumbs,
        main=main, tel=TEL, phone=PHONE, footer=footer(),
    )


CTA_BAND = """    <div class="cta-band">
      <div class="wrap">
        <h2>Ready for your next lesson?</h2>
        <div class="btn-row">
          <a class="btn btn-ink" href="tel:{tel}" data-action="call">Call <span data-phone-text>{phone}</span></a>
          <a class="btn btn-ghost" href="/#book">Request a call back</a>
        </div>
      </div>
    </div>""".format(tel=TEL, phone=PHONE)


def post_card(p):
    return """          <li class="post-card">
            <a href="/blog/{slug}">
              <span class="post-meta"><time datetime="{date}">{nice}</time> · {mins} min read</span>
              <h3>{title}</h3>
              <p>{desc}</p>
              <span class="post-more">Read the guide →</span>
            </a>
          </li>""".format(slug=p["slug"], date=p["date"], nice=nice_date(p["date"]), mins=p["minutes"],
                        title=html.escape(p["title"]), desc=html.escape(p["description"]))


def post_page(p, posts):
    others = [x for x in posts if x["slug"] != p["slug"]][:3]
    related = ""
    if others:
        related = """
    <section class="alt">
      <div class="wrap">
        <div class="section-head"><span class="kicker">Keep reading</span><h2>More driving tips</h2></div>
        <ul class="post-list">
%s
        </ul>
      </div>
    </section>
""" % "\n".join(post_card(x) for x in others)
    toc = ""
    if len(p["toc"]) >= 3:
        toc = '<nav class="toc" aria-label="In this guide"><strong>In this guide</strong><ol>%s</ol></nav>' % "".join(
            '<li><a href="#%s">%s</a></li>' % (a, _inline(t)) for a, t in p["toc"])
    updated = p.get("updated") or p["date"]
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": p["title"],
            "description": p["description"],
            "datePublished": p["date"],
            "dateModified": updated,
            "mainEntityOfPage": p["url"],
            "url": p["url"],
            "image": SITE + "/og.png",
            "inLanguage": "en-AU",
            "author": {"@type": "Organization", "name": "Joseph Driving School", "url": SITE + "/"},
            "publisher": {"@id": SITE + "/#school"},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Driving tips", "item": SITE + "/blog"},
                {"@type": "ListItem", "position": 3, "name": p["title"], "item": p["url"]},
            ],
        },
    ]
    crumbs = '<a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/blog">Driving tips</a> <span aria-hidden="true">/</span> <span aria-current="page">%s</span>' % html.escape(p["title"])
    main = """    <article class="article">
      <header class="wrap article-head">
        <span class="kicker">Driving tips · NSW</span>
        <h1>{title}</h1>
        <p class="lede">{desc}</p>
        <p class="post-meta">By Joseph Driving School · <time datetime="{date}">{nice}</time> · {mins} min read</p>
      </header>
      <div class="wrap article-body prose">
        {toc}
{body}
        <aside class="article-cta">
          <h2>Learning to drive in Western Sydney?</h2>
          <p>Joseph Driving School teaches learners of all ages in an automatic car around Fairfield, Liverpool, Parramatta and nearby. Each 1-hour lesson counts as 3 hours in your NSW log book.</p>
          <div class="btn-row">
            <a class="btn btn-plate" href="tel:{tel}" data-action="call">Call <span data-phone-text>{phone}</span></a>
            <a class="btn btn-ghost" href="/#book">Request a call back</a>
          </div>
        </aside>
        <p class="disclaimer">This guide is general information based on Transport for NSW rules at the time of writing. Rules can change, so check <a href="https://www.nsw.gov.au/driving-boating-and-transport" rel="noopener" target="_blank">nsw.gov.au</a> or Service NSW for the latest.</p>
      </div>
    </article>
{related}
{cta}""".format(title=html.escape(p["title"]), desc=html.escape(p["description"]), date=p["date"],
                nice=nice_date(p["date"]), mins=p["minutes"], toc=toc, body=p["body"], tel=TEL, phone=PHONE,
                related=related, cta=CTA_BAND)
    return page_shell(p["title"] + " | Joseph Driving School", p["description"], p["url"], schema, crumbs, main, "article")


def blog_index(posts):
    url = SITE + "/blog"
    title = "Driving tips for NSW learners | Joseph Driving School"
    desc = "Plain-English guides for learner drivers and parents in NSW: log book hours, the driving test, road rules and tips from a Western Sydney driving instructor."
    schema = [{
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "Joseph Driving School: Driving tips",
        "url": url,
        "publisher": {"@id": SITE + "/#school"},
        "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": p["url"], "datePublished": p["date"]} for p in posts],
    }]
    crumbs = '<a href="/">Home</a> <span aria-hidden="true">/</span> <span aria-current="page">Driving tips</span>'
    cards = "\n".join(post_card(p) for p in posts) or '          <li class="post-card"><p>New guides are on the way.</p></li>'
    main = """    <section class="hero blog-hero">
      <div class="wrap">
        <span class="eyebrow"><span class="plate sm" aria-hidden="true">L</span> Driving tips</span>
        <h1>Guides for <em>learner drivers</em> in NSW</h1>
        <p class="lede">Clear, practical advice for learners and parents, from log book hours to passing your driving test. New guide every week.</p>
      </div>
    </section>
    <section>
      <div class="wrap">
        <ul class="post-list">
{cards}
        </ul>
      </div>
    </section>
{cta}""".format(cards=cards, cta=CTA_BAND)
    return page_shell(title, desc, url, schema, crumbs, main)


def rss(posts):
    from email.utils import format_datetime
    items = []
    for p in posts[:20]:
        d = datetime.datetime.fromisoformat(p["date"]).replace(hour=9, tzinfo=datetime.timezone(datetime.timedelta(hours=10)))
        items.append("    <item><title>%s</title><link>%s</link><guid>%s</guid><pubDate>%s</pubDate><description>%s</description></item>" % (
            html.escape(p["title"]), p["url"], p["url"], format_datetime(d), html.escape(p["description"])))
    return """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Joseph Driving School: Driving tips</title>
    <link>%s/blog</link>
    <description>Guides for learner drivers and parents in NSW.</description>
    <language>en-au</language>
%s
  </channel>
</rss>
""" % (SITE, "\n".join(items))


def build_blog(root):
    posts = load_posts(root)
    bdir = os.path.join(root, "blog")
    os.makedirs(bdir, exist_ok=True)
    keep = {p["slug"] for p in posts}
    # Remove pages for articles that were deleted or renamed.
    import shutil
    for name in os.listdir(bdir):
        full = os.path.join(bdir, name)
        if os.path.isdir(full) and name not in keep:
            shutil.rmtree(full)
    with open(os.path.join(bdir, "index.html"), "w", encoding="utf-8") as f:
        f.write(blog_index(posts))
    with open(os.path.join(bdir, "feed.xml"), "w", encoding="utf-8") as f:
        f.write(rss(posts))
    for p in posts:
        d = os.path.join(bdir, p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(post_page(p, posts))
    return posts


def sitemap(posts=()):
    today = datetime.date.today().isoformat()
    urls = [(SITE + "/", today, "1.0")]
    urls += [("%s/driving-lessons/%s" % (SITE, s["slug"]), today, "0.8") for s in SUBURBS]
    urls += [(SITE + "/blog", posts[0]["date"] if posts else today, "0.7")]
    urls += [(p["url"], p.get("updated") or p["date"], "0.6") for p in posts]
    urls += [(SITE + "/privacy", today, "0.2")]
    body = "\n".join(
        "  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % (u, d, p) for u, d, p in urls
    )
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % body


def inject_areas(root):
    """Writes AREAS into the homepage and landing page chips and the homepage schema."""
    import json as _json, re as _re
    # Every suburb links somewhere: its own page, or the page that covers it as "nearby".
    slugs = {x["name"]: x["slug"] for x in SUBURBS}
    for x in SUBURBS:
        for n in x["nearby"]:
            slugs.setdefault(n, x["slug"])
    missing = [a for a in AREAS if a not in slugs]
    if missing:
        raise SystemExit("No suburb page covers: " + ", ".join(missing))

    def chips(link):
        out = []
        for a in AREAS:
            if link and a in slugs:
                out.append('<li><a href="/driving-lessons/%s">%s</a></li>' % (slugs[a], html.escape(a)))
            else:
                out.append("<li>%s</li>" % html.escape(a))
        return "".join(out)

    for rel, link in (("index.html", True), ("book/index.html", False)):
        p = os.path.join(root, rel)
        with open(p, encoding="utf-8") as fh:
            s = fh.read()
        s = _re.sub(r'(<ul class="areas">\s*).*?(\s*</ul>)', lambda m: m.group(1) + chips(link) + m.group(2), s, count=1, flags=_re.S)
        if rel == "index.html":
            def fix_schema(m):
                data = _json.loads(m.group(1))
                for item in data:
                    if item.get("@type") == "DrivingSchool":
                        item["areaServed"] = [{"@type": "Place", "name": a + ", NSW"} for a in AREAS]
                return '<script type="application/ld+json">%s</script>' % _json.dumps(data, ensure_ascii=False)
            s = _re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_schema, s, count=1, flags=_re.S)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(s)

    # Keep the shared footer (with its suburb links) current on hand-written pages.
    for rel in ("index.html", "privacy/index.html"):
        p = os.path.join(root, rel)
        with open(p, encoding="utf-8") as fh:
            s = fh.read()
        s = _re.sub(r'  <footer class="site-footer">.*?</footer>', lambda m: footer(), s, count=1, flags=_re.S)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(s)


def stamp_assets(root):
    """Adds ?v=<hash> to CSS/JS links on every page so phones pick up changes at once."""
    import glob, hashlib, re
    h = hashlib.sha1()
    for f in ("assets/styles.css", "assets/site.js", "assets/config.js"):
        with open(os.path.join(root, f), "rb") as fh:
            h.update(fh.read())
    v = h.hexdigest()[:8]
    pages = glob.glob(os.path.join(root, "**", "*.html"), recursive=True)
    for p in pages:
        if os.sep + "node_modules" + os.sep in p:
            continue
        with open(p, encoding="utf-8") as fh:
            s = fh.read()
        s2 = re.sub(r'/assets/(styles\.css|site\.js|config\.js)(\?v=[0-9a-f]+)?"', lambda m: '/assets/%s?v=%s"' % (m.group(1), v), s)
        if s2 != s:
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(s2)
    return v


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for s in SUBURBS:
        d = os.path.join(root, "driving-lessons", s["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(suburb_page(s))
    posts = build_blog(root)
    with open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap(posts))
    inject_areas(root)
    v = stamp_assets(root)
    print("Built %d suburb pages, %d blog posts and sitemap.xml (assets v=%s)" % (len(SUBURBS), len(posts), v))


if __name__ == "__main__":
    main()
