#!/usr/bin/env python3
"""Static site + RSS generator for palebluelab.github.io. Run: python3 build.py
Rules: own images only, no prices, no star ratings, disclosure on every page,
facts only from the products' own titles."""
import os, html, datetime, random
from PIL import Image, ImageDraw, ImageFont

SITE = "https://palebluelab.github.io"
TAG = "plbsite01-20"
DISC = "As an Amazon Associate I earn from qualifying purchases."
NAME = "Pale Blue Lab"
PIN_VERIFY = os.environ.get("PIN_VERIFY", "0198e812382db619c57810aef359dbc6")  # Pinterest claim tag
ROOT = os.path.dirname(os.path.abspath(__file__))
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
TODAY = datetime.date(2026, 12, 8)

def link(asin):
    return f"https://www.amazon.com/dp/{asin}?tag={TAG}"

# Facts below come only from each product's own Amazon title (checked in stock 08/12/2026).
GUIDES = [
 dict(slug="telescopes-for-kids", board="Telescopes for Beginners",
  title="Telescopes for Kids and Beginners: 2 Portable 80mm Picks",
  h1="Telescopes for Kids and Beginners",
  kicker="STARGAZING GIFTS", cover_line="Portable 80mm refractors",
  desc="Two portable 80mm refractor telescopes for kids and first-time stargazers, with what to check before you buy.",
  intro="A first telescope should be easy to set up, steady on its tripod and simple enough that a child wants to use it again. Both picks below are 80mm refractors, a common beginner design.",
  how=[("Aperture","The front lens size (80mm here). A larger lens collects more light, so the Moon and bright planets look sharper."),
       ("Refractor design","A lens-based tube has no mirrors to align, which keeps setup simple for kids."),
       ("Tripod and phone adapter","A stable tripod matters more than extra magnification. A phone adapter lets kids photograph what they see."),
       ("Best first target","The Moon. Craters stand out best when it is a half Moon, not a full Moon.")],
  items=[
   dict(asin="B0HCMVQWY6", name="UncleHu 80mm FMC Refractor Telescope", age="Kids 8+ and adults",
        blurb="An 80mm refractor with a 400mm focal length, listed for Moon viewing and landscape exploration. Comes with DIY stickers, so kids can decorate the tube.",
        pts=["80mm fully multi-coated refractor","400mm focal length","DIY stickers included"]),
   dict(asin="B0FSCF8TK7", name="80mm 500mm Portable Refractor Telescope (Purple)", age="Kids and adults",
        blurb="A travel-friendly 80mm refractor with a 500mm focal length. The listing includes a tripod, phone adapter, stickers and a backpack, so it packs up for trips.",
        pts=["80mm / 500mm portable refractor","Tripod and phone adapter","Backpack and stickers included"]),
  ]),
 dict(slug="solar-system-space-building-kits", board="Planet & Solar System Models",
  title="Space and Solar System Building Kits for Kids: 3 Picks",
  h1="Space and Solar System Building Kits",
  kicker="STEM GIFTS", cover_line="Build planets, rockets and shuttles",
  desc="Three space building kits for kids ages 6 to 14: two rotating solar systems and a 12-in-1 shuttle set.",
  intro="Building kits make a good space gift because the project lasts more than one afternoon. These three are brick-style sets, all compatible with popular building bricks according to their listings.",
  how=[("Piece count","More pieces means a longer build. 500 to 1,000 pieces suits kids who already enjoy brick sets."),
       ("Age range","Check the age printed on the listing and pick for the youngest builder, since a harder set can end unfinished."),
       ("Display value","Rotating planets and rockets make a finished set that stays on a shelf as a space decoration.")],
  items=[
   dict(asin="B0F8QR9LF8", name="Solar System Building Set, 775 Pieces", age="Ages 8 to 14",
        blurb="A rotatable solar system with 9 planets and rocket sets, listed as compatible with popular building bricks.",
        pts=["775 pieces","9 planets and rocket sets","Rotatable planets"]),
   dict(asin="B0FJF1K2TJ", name="Spinning Solar System Kit, 964 Pieces", age="Ages 6 to 14 and adults",
        blurb="A larger solar system build with 9 rotating planets, a launch rocket and a smooth gear transmission, so the planets turn together.",
        pts=["964 pieces","9 rotating planets and a launch rocket","Gear transmission"]),
   dict(asin="B0BG1TFJHC", name="12-in-1 Space Exploration Shuttle Kit, 566 Pieces", age="Ages 6 to 12",
        blurb="A 12-in-1 aerospace set with a heavy transport rocket and launcher. One box, several different space builds.",
        pts=["566 pieces","12 builds in one set","Rocket and launcher"]),
  ]),
 dict(slug="science-experiment-kits-for-kids", board="Kids Science Experiment Kits",
  title="Science Experiment Kits for Kids Ages 8-12: 3 Picks",
  h1="Science Experiment Kits for Kids",
  kicker="STEM GIFTS", cover_line="Chemistry, slime and crystals",
  desc="Three science experiment kits for kids ages 8 to 12, from crystal growing to brain dissection, with what to check before you buy.",
  intro="A good science kit gives kids a result they can see: crystals, slime or a chemical reaction. These three are listed for ages 8 to 12 and come with the experiments in one box.",
  how=[("Number of experiments","More experiments means more repeat use. Look for kits that list the count, so you know how long it will last."),
       ("Age range","Check the age printed on the listing. Kits for 8 and up usually need an adult nearby for some steps."),
       ("Mess level","Slime and chemistry kits are messy. Put a tray or old tablecloth down before the first experiment.")],
  items=[
   dict(asin="B093CPZYR8", name="National Geographic Amazing Chemistry Set, 100+ Experiments", age="Ages 8 to 12",
        blurb="A chemistry set with more than 100 experiments, listed for crystal growing and chemical reactions. A good all-round gift for a first science kit.",
        pts=["100+ experiments","Crystal growing and chemical reactions","Ages 8 to 12"]),
   dict(asin="B08VDDKVL5", name="National Geographic STEM Science Kit, 45 Experiments", age="Ages 8 to 12",
        blurb="A 45-experiment kit with a gross-science theme, including brain dissection and slime making. Suits kids who like the strange side of science.",
        pts=["45 experiments","Brain dissection and slime making","Ages 8 to 12"]),
   dict(asin="B0CXLVTYRS", name="Butterfly EduFields Science Kit, 150+ Experiments", age="Ages 8 to 14",
        blurb="The biggest set of the three, listed with more than 150 experiments including a volcano and a chemistry set.",
        pts=["150+ experiments","Volcano and chemistry set","Ages 8 to 14"]),
  ]),
 dict(slug="space-books-for-kids", board="Illustrated Space Books",
  title="Space Books for Kids: 5 Picks for Ages 3 to 12",
  h1="Space Books for Kids",
  kicker="READING GIFTS", cover_line="Planets, rockets and astronauts",
  desc="Five space books for kids, from a rhyming picture book to a NASA astronaut Q and A, with the age range for each.",
  intro="Space books work as gifts at almost any age. These five cover the range from picture books for young readers to fact books for kids around 12.",
  how=[("Reading age","Pick for the child's reading level, not their interest alone. Picture books suit ages 3 to 7; fact books suit 8 and up."),
       ("Format","Picture books are read aloud together. Fact and Q and A books are good for kids who read alone."),
       ("Activity books","A puzzle book is a quiet-time gift that needs no adult help.")],
  items=[
   dict(asin="0679891153", name="There's No Place Like Space! All About Our Solar System", age="Young readers",
        blurb="A rhyming Dr. Seuss-style fact book about the sun, the moon, the planets, constellations and astronauts.",
        pts=["Rhyming text","Sun, moon, planets and astronauts","Read-aloud friendly"]),
   dict(asin="1950904075", name="Solar System Amazing Space Adventure", age="Ages 3 to 9",
        blurb="A picture book where Arthur the dog travels from Mercury to Neptune, one planet at a time.",
        pts=["Picture book story","Visits each planet","Ages 3 to 9"]),
   dict(asin="1639623191", name="Why, How, and Wow! Space", age="Ages 7 and up",
        blurb="Real questions from kids, with NASA astronaut interviews, solar system discoveries and trivia.",
        pts=["Real kid questions","NASA astronaut interviews","Science trivia"]),
   dict(asin="B0FMNKBX92", name="153 Things Kids Should Know About Space", age="Ages 8 to 12",
        blurb="A fact book on planets, black holes and astronauts, written for readers aged 8 to 12.",
        pts=["153 space facts","Planets and black holes","Ages 8 to 12"]),
   dict(asin="B0C2SPBTY6", name="Space Activity Book for Kids 8-12", age="Ages 8 to 12",
        blurb="A space-themed puzzle book with math puzzles, mazes, word searches, crosswords and drawing activities.",
        pts=["Math puzzles and mazes","Word searches and crosswords","Drawing activities"]),
  ]),
 dict(slug="glow-in-the-dark-space-room-decor", board="Space Gifts by Age",
  title="Glow in the Dark Space Decor for Kids' Rooms: 4 Picks",
  h1="Glow in the Dark Space Decor",
  kicker="ROOM MAKEOVER", cover_line="Stars and planets for the ceiling",
  desc="Four glow-in-the-dark star and planet sticker sets for a kid's space bedroom, from 9 big planets to 1,000+ stars.",
  intro="Glow stickers are an easy way to turn a bedroom ceiling into a night sky. These four sets mix planets and stars in different amounts, so you can choose by how big a room you are covering.",
  how=[("Planets or stars","Big planet stickers make a focal point. Small stars fill the gaps, so many kids like a mix of both."),
       ("Sticker count","Counts run from 9 planets to over a thousand pieces. Match the count to the size of the ceiling."),
       ("Charge the glow","Stickers glow after a few minutes under a lamp. Put them where they get daytime light.")],
  items=[
   dict(asin="B07RVCGXMN", name="MAFOX Glow in the Dark Planets, 9 Solar System Stickers", age="Kids and teens",
        blurb="Nine glowing planet stickers, including the Sun, Earth and Mars, for a bedroom or living room ceiling.",
        pts=["9 planet stickers","Sun, Earth, Mars and more","Ceiling or wall"]),
   dict(asin="B0CVXK9ZB7", name="Glow in the Dark Stars and Planets with Astronaut and Spaceship", age="Kids",
        blurb="A solar system set with an astronaut and a spaceship, listed as a birthday gift for boys and girls.",
        pts=["Planets, astronaut and spaceship","Ceiling decals","Gift-ready"]),
   dict(asin="B0CCL1H64L", name="Solar System Wall Decals, 780 Pieces (Blue)", age="Kids",
        blurb="A 780-piece set of stars, dots and solar system planets for a nursery or kid's bedroom.",
        pts=["780 pieces","Stars, dots and planets","Nursery or bedroom"]),
   dict(asin="B095XZYZ63", name="1078-Piece Glow in the Dark Stars, Planets and Rocket Set", age="Kids",
        blurb="The largest set here at 1,078 pieces, with stars, planets, a rocket and an astronaut.",
        pts=["1078 pieces","Stars, planets, rocket, astronaut","Covers a large ceiling"]),
  ]),
]

CSS = """
:root{--navy:#0F1B3D;--ink:#17203a;--gold:#F2B33D;--bg:#F6F7FB;--card:#fff;--mut:#5b6480}
*{box-sizing:border-box}body{margin:0;font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg)}
header{background:var(--navy);color:#fff}header .w{display:flex;justify-content:space-between;align-items:center;padding:14px 20px}
header a{color:#fff;text-decoration:none;font-weight:700}header nav a{margin-left:18px;font-weight:500;opacity:.9}
.w{max-width:960px;margin:0 auto;padding:0 20px}.disc{background:#fff8e6;border-bottom:1px solid #f1dfae;font-size:14px;padding:8px 0;color:#6b5a1f}
h1{font-size:34px;line-height:1.2;margin:30px 0 10px}h2{margin:34px 0 10px}.lead{color:var(--mut);font-size:19px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px;margin:20px 0}
.card{background:var(--card);border-radius:14px;box-shadow:0 1px 6px rgba(15,27,61,.1);overflow:hidden}
.card img{width:100%;display:block}.card div{padding:14px 16px}.card h3{margin:0 0 6px;font-size:18px}.card a{color:inherit;text-decoration:none}
.item{background:var(--card);border-radius:14px;box-shadow:0 1px 6px rgba(15,27,61,.1);padding:20px;margin:18px 0}
.item h3{margin:0 0 4px;font-size:22px}.age{color:var(--mut);font-size:14px;margin:0 0 8px}
.item ul{margin:10px 0 14px;padding-left:20px}.btn{display:inline-block;background:var(--gold);color:#1a1a1a;font-weight:700;padding:11px 20px;border-radius:999px;text-decoration:none}
.how dt{font-weight:700;margin-top:10px}.how dd{margin:2px 0 0;color:var(--mut)}
footer{margin:50px 0 30px;color:var(--mut);font-size:14px}footer a{color:var(--mut)}
.tag{display:inline-block;background:var(--navy);color:var(--gold);font-size:12px;letter-spacing:.08em;padding:3px 10px;border-radius:999px;font-weight:700}
"""

def page(title, desc, body, path, extra_head=""):
    canon = SITE + path
    verify = f'<meta name="p:domain_verify" content="{PIN_VERIFY}"/>' if PIN_VERIFY else ""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{canon}">
{verify}<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="article">
<style>{CSS}</style>{extra_head}</head><body>
<header><div class="w"><a href="/">{NAME}</a><nav><a href="/">Gift guides</a><a href="/about.html">About</a></nav></div></header>
<div class="disc"><div class="w">{DISC} Product links on this page are affiliate links.</div></div>
<main class="w">{body}</main>
<div class="w"><footer>&copy; 2026 {NAME}. Independent gift ideas for kids who love space and science. Product details come from each listing and can change; check the listing before you buy. <a href="/about.html">About and disclosure</a></footer></div>
</body></html>"""

def cover(g, path):
    W, H = 1000, 1500
    im = Image.new("RGB", (W, H), (15, 27, 61))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(15 + 25 * t), int(27 + 35 * t), int(61 + 60 * t)))
    rnd = random.Random(g["slug"])
    for _ in range(90):
        x, y, r = rnd.randint(0, W), rnd.randint(0, H), rnd.choice([1, 1, 2, 3])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    # planet motif
    d.ellipse([560, 1000, 1160, 1600], fill=(242, 179, 61))
    d.ellipse([620, 1060, 1100, 1540], fill=(230, 150, 60))
    d.ellipse([-120, 1150, 330, 1600], fill=(70, 120, 210))
    f = lambda s: ImageFont.truetype(FONT, s)
    d.rounded_rectangle([70, 90, 70 + 40 + d.textlength(g["kicker"], font=f(36)), 160], 35, fill=(242, 179, 61))
    d.text((90, 103), g["kicker"], font=f(36), fill=(15, 27, 61))
    def wrap(text, font, maxw):
        words, lines, cur = text.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= maxw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur); return lines
    y = 230
    for line in wrap(g["h1"], f(96), 860):
        d.text((70, y), line, font=f(96), fill=(255, 255, 255)); y += 112
    y += 20
    for line in wrap(g["cover_line"], f(46), 860):
        d.text((70, y), line, font=f(46), fill=(190, 205, 240)); y += 60
    d.text((70, 1390), "palebluelab.github.io", font=f(36), fill=(242, 179, 61))
    im.save(path, optimize=True)

def build():
    os.makedirs(f"{ROOT}/guides", exist_ok=True)
    os.makedirs(f"{ROOT}/img", exist_ok=True)
    os.makedirs(f"{ROOT}/feeds", exist_ok=True)
    cards = []
    for g in GUIDES:
        cover(g, f"{ROOT}/img/{g['slug']}.png")
        how = "".join(f"<dt>{html.escape(a)}</dt><dd>{html.escape(b)}</dd>" for a, b in g["how"])
        items = ""
        for i, it in enumerate(g["items"], 1):
            pts = "".join(f"<li>{html.escape(p)}</li>" for p in it["pts"])
            items += f"""<section class="item"><h3>{i}. {html.escape(it['name'])}</h3><p class="age">{html.escape(it['age'])}</p>
<p>{html.escape(it['blurb'])}</p><ul>{pts}</ul>
<a class="btn" href="{link(it['asin'])}" rel="sponsored nofollow noopener" target="_blank">See it on Amazon</a></section>"""
        body = f"""<span class="tag">{html.escape(g['kicker'])}</span><h1>{html.escape(g['h1'])}</h1>
<p class="lead">{html.escape(g['intro'])}</p><img src="/img/{g['slug']}.png" alt="{html.escape(g['title'])}" width="400" style="border-radius:12px;max-width:100%">
<h2>What to check before you buy</h2><dl class="how">{how}</dl>
<h2>The picks</h2>{items}
<p class="age">Last checked {TODAY.strftime('%B %d, %Y')}. Availability can change.</p>"""
        open(f"{ROOT}/guides/{g['slug']}.html", "w").write(page(g["title"], g["desc"], body, f"/guides/{g['slug']}.html"))
        cards.append(f"""<div class="card"><a href="/guides/{g['slug']}.html"><img src="/img/{g['slug']}.png" alt="{html.escape(g['h1'])}"><div><h3>{html.escape(g['h1'])}</h3><span class="age">{len(g['items'])} picks</span></div></a></div>""")
        # RSS feed for this board
        pub = TODAY.strftime("%a, %d %b %Y 09:00:00 +0000")
        feed = f"""<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{NAME} - {html.escape(g['board'])}</title><link>{SITE}/</link><description>{html.escape(g['desc'])}</description>
<item><title>{html.escape(g['title'])}</title><link>{SITE}/guides/{g['slug']}.html</link><guid isPermaLink="true">{SITE}/guides/{g['slug']}.html</guid><pubDate>{pub}</pubDate>
<description>{html.escape(g['desc'])} Updated {TODAY.isoformat()}.</description><enclosure url="{SITE}/img/{g['slug']}.png" type="image/png" length="{os.path.getsize(f"{ROOT}/img/{g['slug']}.png")}"/></item></channel></rss>"""
        open(f"{ROOT}/feeds/{g['slug']}.xml", "w").write(feed)
    home = f"""<span class="tag">SPACE AND SCIENCE GIFTS</span><h1>Gift ideas for kids who love space and science</h1>
<p class="lead">Short, honest gift guides: telescopes, building kits and more, picked by age and interest.</p><div class="grid">{''.join(cards)}</div>"""
    open(f"{ROOT}/index.html", "w").write(page(f"{NAME} | Space and Science Gift Guides for Kids", "Gift guides for kids who love space and science: telescopes, solar system kits and STEM builds.", home, "/"))
    about = f"""<h1>About and disclosure</h1><p>{NAME} publishes gift guides for kids who love space and science.</p>
<p><strong>Affiliate disclosure:</strong> {DISC} Links to Amazon on this site are affiliate links: if you buy through them we may earn a small commission at no extra cost to you. We do not show prices or star ratings, because they change; check the listing for current details.</p>
<p>We pick products from their own listings and only describe what the listing states.</p>"""
    open(f"{ROOT}/about.html", "w").write(page("About and disclosure | " + NAME, "About Pale Blue Lab and affiliate disclosure.", about, "/about.html"))
    open(f"{ROOT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    urls = ["/", "/about.html"] + [f"/guides/{g['slug']}.html" for g in GUIDES]
    open(f"{ROOT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>")
    open(f"{ROOT}/.nojekyll", "w").write("")

if __name__ == "__main__":
    build(); print("built")
