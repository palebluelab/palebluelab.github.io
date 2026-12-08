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
 dict(slug="stem-robot-building-kits-for-kids", board="Kids Science Experiment Kits",
  title="STEM Robot Building Kits for Kids Ages 8 to 12: 5 Picks",
  h1="STEM Robot Building Kits for Kids",
  kicker="CODING GIFTS", cover_line="Build it, then code it",
  desc="Five STEM robot kits for kids ages 8 to 12 that combine building with app or block coding.",
  intro="A robot kit gives kids two projects in one: first they build it, then they program it. These five are listed for ages 8 and up, with app control, block coding or both.",
  how=[("Piece count","Around 500 to 750 pieces is a weekend build for ages 8 to 12. Bigger counts suit older kids."),
       ("Coding method","App and remote control is the easiest start. Scratch or Arduino support lets kids keep learning later."),
       ("Batteries","Most kits are rechargeable. Check whether a charger is included before gifting.")],
  items=[
   dict(asin="B083B82JZ7", sh="Apitor 6-in-1 Robot Kit", name="Apitor STEM Coding Robot Toy, 6-in-1, 480 Blocks", age="Ages 7 to 12",
        blurb="A 6-in-1 building kit with 480 blocks, app remote control and block coding.",
        pts=["480 blocks, 6 models","App remote control","Block coding"]),
   dict(asin="B0GF1W79N3", sh="HPROMOT 757-Piece Robot Kit", name="HPROMOT STEM Robot Building Kit, 757 Pieces, 5-in-1", age="Ages 8 to 16",
        blurb="A 757-piece 5-in-1 robot with app and remote control, listed with 4 control modes.",
        pts=["757 pieces, 5 models","4 control modes","App and remote"]),
   dict(asin="B08HM4ZVQS", sh="OKK 635-Piece Robot Kit", name="OKK Robot Building Kit, 635 Pieces", age="Ages 8 to 14",
        blurb="A 635-piece robot with a rechargeable battery and 5 app modes for creative programming.",
        pts=["635 pieces","Rechargeable battery","5 app modes"]),
   dict(asin="B0DLJZLQXH", sh="635-Piece App Robot Toy", name="STEM Robot Building Toy, 635 Pieces, App and Remote", age="Ages 8 to 12",
        blurb="A 635-piece robot listed with app and remote control and a rechargeable battery.",
        pts=["635 pieces","App and remote control","Rechargeable"]),
   dict(asin="B00SK5RUQY", sh="Makeblock mBot Coding Robot", name="Makeblock mBot STEM Coding Robot", age="Ages 8 to 12",
        blurb="A coding robot listed for learning with Scratch and Arduino, a step up for kids who want real programming.",
        pts=["Scratch and Arduino","Learn to code","Ages 8 and up"]),
  ]),
 dict(slug="star-projectors-and-moon-lamps-for-kids", board="Space Gifts by Age",
  title="Star Projectors and Moon Lamps for Kids: 5 Space Night Lights",
  h1="Star Projectors and Moon Lamps",
  kicker="NIGHT LIGHT GIFTS", cover_line="Bring the night sky indoors",
  desc="Five star projectors and moon lamps for kids' bedrooms, from a moon lamp to 13-scene galaxy projectors.",
  intro="A star projector or moon lamp turns a bedroom into a small planetarium. These five suit different budgets and room sizes, from a desk moon lamp to a ceiling projector.",
  how=[("Projector or lamp","A projector fills a whole ceiling. A moon lamp is a smaller glowing object for a desk or shelf."),
       ("Timer and remote","An auto-off timer and a remote mean kids can start it at bedtime without getting up."),
       ("Power","Check whether the listing is USB, plug-in or rechargeable for the place you plan to use it.")],
  items=[
   dict(asin="B086LFS3VQ", sh="Galaxy Moon Lamp, 16 Colors", name="Mind-Glowing Galaxy Moon Lamp, 16 Colors", age="Kids and teens",
        blurb="A 4.7 inch moon lamp with 16 colors, touch and remote control, dimming and an auto-off timer.",
        pts=["16 colors","Touch and remote control","Auto-off timer"]),
   dict(asin="B09FL6YR9L", sh="Astronaut Star Projector", name="Star Projector Galaxy Night Light, Astronaut", age="Kids",
        blurb="An astronaut-shaped galaxy projector with a timer and remote, listed for kids' room decor.",
        pts=["Astronaut design","Timer and remote","Nebula ceiling light"]),
   dict(asin="B0D6W3K8C9", sh="13-Scene Galaxy Projector", name="Galaxy Projector Night Light, 13-in-1", age="Kids and teens",
        blurb="A planetarium-style projector with 13 space scenes, 360-degree rotation, focus and a timer.",
        pts=["13 space scenes","360-degree rotation","Focus and timer"]),
   dict(asin="B0H8XJKNJW", sh="2-in-1 USB Galaxy Projector", name="Galaxy Projector Night Light, 2-in-1 USB", age="Kids",
        blurb="A USB projector with 3 interchangeable films, Saturn, Moon and Galaxy, and adjustable brightness.",
        pts=["3 projection films","Saturn, Moon, Galaxy","Adjustable brightness"]),
   dict(asin="B09TZRH852", sh="Star and Moon Night Light", name="Star Projector Night Light, Stars and Moon", age="Ages 3 to 9",
        blurb="A star and moon projection lamp listed for kids ages 3 to 9 to fall asleep to.",
        pts=["Stars and moon projection","Kids bedroom","Ages 3 to 9"]),
  ])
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

PALETTES = [((15,27,61),(40,62,121),(242,179,61),(70,120,210)),
            ((38,16,58),(90,40,120),(255,140,170),(120,90,220)),
            ((10,48,56),(20,100,110),(255,200,80),(60,170,160)),
            ((52,22,22),(120,50,50),(255,190,90),(220,110,90))]

def short(n, lim=34):
    n = n.split("|")[0].split(":")[0].replace("(", "").replace(")", "").strip()
    if len(n) <= lim: return n
    return n[:lim].rsplit(" ", 1)[0]

def cover(g, path):
    W, H = 1000, 1500
    top, bot, accent, planet = PALETTES[sum(map(ord, g["slug"])) % len(PALETTES)]
    im = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    rnd = random.Random(g["slug"])
    for _ in range(90):
        x, y, r = rnd.randint(0, W), rnd.randint(0, H), rnd.choice([1, 1, 2, 3])
        if 60 < x < 940 and 180 < y < 1040: continue
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    d.ellipse([620, 1150, 1180, 1710], fill=accent)
    d.ellipse([680, 1210, 1120, 1650], fill=tuple(int(c * 0.85) for c in accent))
    d.ellipse([-160, 1250, 260, 1670], fill=planet)
    f = lambda s: ImageFont.truetype(FONT, s)
    d.rounded_rectangle([70, 80, 70 + 40 + d.textlength(g["kicker"], font=f(34)), 146], 33, fill=accent)
    d.text((90, 93), g["kicker"], font=f(34), fill=top)
    def wrap(text, font, maxw):
        words, lines, cur = text.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= maxw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur); return lines
    y = 200
    for line in wrap(g["h1"], f(88), 860):
        d.text((70, y), line, font=f(88), fill=(255, 255, 255)); y += 100
    y += 10
    for line in wrap(g["cover_line"], f(42), 860):
        d.text((70, y), line, font=f(42), fill=(200, 212, 245)); y += 54
    y += 40
    # numbered list of the picks (typographic list format)
    n = len(g["items"])
    d.text((70, y), f"{n} PICKS INSIDE", font=f(34), fill=accent); y += 66
    for i, it in enumerate(g["items"], 1):
        d.ellipse([70, y, 134, y + 64], fill=accent)
        num = str(i); tw = d.textlength(num, font=f(38))
        d.text((102 - tw / 2, y + 10), num, font=f(38), fill=top)
        d.text((158, y + 12), it.get("sh") or short(it["name"]), font=f(38), fill=(255, 255, 255))
        y += 86
    d.rounded_rectangle([70, 1340, 70 + 40 + d.textlength("Tap to see all picks", font=f(36)), 1408], 34, outline=accent, width=4)
    d.text((90, 1353), "Tap to see all picks", font=f(36), fill=accent)
    d.text((70, 1440), "palebluelab.github.io", font=f(30), fill=(200, 212, 245))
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
