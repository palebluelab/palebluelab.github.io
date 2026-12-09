#!/usr/bin/env python3
"""Value-pin images (F4) for manual pins. Facts only from product titles."""
import os, random
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PINS = [
 dict(id="p1", head="Science Gift for Ages 8 to 12", sub="100+ experiments in one box", name="National Geographic Amazing Chemistry Set",
      pts=["Crystal growing", "Chemical reactions", "100+ experiments"], pal=0),
 dict(id="p2", head="Gross Science Kit for Curious Kids", sub="Brain dissection and slime", name="National Geographic STEM Science Kit",
      pts=["45 experiments", "Slime making", "Ages 8 to 12"], pal=3),
 dict(id="p3", head="Space Book Kids Actually Ask For", sub="Real questions, NASA astronaut answers", name="Why, How, and Wow! Space",
      pts=["Real kid questions", "NASA astronaut interviews", "Science trivia"], pal=1),
 dict(id="p4", head="Moon Lamp Night Light Gift", sub="16 colors, touch and remote", name="Galaxy Moon Lamp",
      pts=["16 colors", "Auto-off timer", "Dimmable"], pal=2),
 dict(id="p5", head="Coding Robot Gift for Ages 7 to 12", sub="Build it, then code it", name="Apitor 6-in-1 Robot Kit",
      pts=["480 blocks, 6 models", "App remote control", "Block coding"], pal=0),
 dict(id="p6", head="Earth Science Kit for Ages 8 to 12", sub="Volcano, crystals and a water tornado", name="National Geographic Earth Science Kit",
      pts=["100+ activities", "Reusable volcano", "Crystal growing"], pal=2),
 dict(id="p7", head="Engineering Gift: Build Real Structures", sub="Bridges and skyscrapers", name="Thames and Kosmos Bridges and Skyscrapers",
      pts=["323 building pieces", "Short experiments", "Ages 8 and up"], pal=1),
 dict(id="p8", head="Space Science Toy for Ages 8 and Up", sub="50+ hands-on experiments", name="Doctor Jupiter Space Science Toy",
      pts=["Rocket launches", "Planet formation", "50+ experiments"], pal=3),
 dict(id="p9", head="Astronaut Star Projector for Kids", sub="A galaxy on the bedroom ceiling", name="Astronaut Galaxy Star Projector Night Light",
      pts=["Astronaut design", "Timer and remote", "Nebula ceiling light"], pal=0),
 dict(id="p10", head="First Binoculars for Little Explorers", sub="Bird watching, hiking and camping", name="Kids Binoculars Shockproof 8 x 21",
      pts=["8x21 magnification", "Shockproof", "Ages 3 to 12"], pal=2),
 dict(id="p11", head="Space Gift for Kids Who Love Stars", sub="13 space scenes on the ceiling", name="Galaxy Projector Night Light, 13-in-1",
      pts=["13 space scenes", "360 degree rotation", "Focus and timer"], pal=1),
 dict(id="p12", head="Christmas Gift for Kids Who Love Science", sub="150+ experiments in one kit", name="Butterfly EduFields Science Kit",
      pts=["150+ experiments", "Volcano and chemistry", "Ages 8 to 14"], pal=3),
 dict(id="p13", head="Solar System Gift for Space Fans", sub="Build all 8 planets with light", name="CUBIMANA Solar System Building Set",
      pts=["775 pieces", "8 planets and a rocket", "Rotating, with light"], pal=0),
 dict(id="p14", head="Watch the Geminids: 3 Easy Tips", sub="Peak night: December 13 to 14", name="Meteor shower night checklist", tag="STARGAZING TIP", cta="Tap for a red flashlight",
      pts=["Find a dark spot", "Give eyes 20 minutes", "Use red light, not white"], pal=2),
 dict(id="p15", head="3 Tips for Growing Crystals", sub="Patience makes bigger crystals", name="Crystal growing at home", tag="SCIENCE TIP", cta="Tap for a crystal kit",
      pts=["Follow every kit step", "Do not move the jar", "Check it once a day"], pal=1),
]
PALETTES = [((15,27,61),(40,62,121),(242,179,61),(70,120,210)),
            ((38,16,58),(90,40,120),(255,140,170),(120,90,220)),
            ((10,48,56),(20,100,110),(255,200,80),(60,170,160)),
            ((52,22,22),(120,50,50),(255,190,90),(220,110,90))]
def make(p):
    W, H = 1000, 1500
    top, bot, acc, pl = PALETTES[p["pal"]]
    im = Image.new("RGB", (W, H), top); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    rnd = random.Random(p["id"])
    for _ in range(80):
        x, y, r = rnd.randint(0, W), rnd.randint(0, H), rnd.choice([1, 1, 2, 3])
        if 60 < x < 940 and 150 < y < 1130: continue
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255))
    f = lambda s: ImageFont.truetype(FONT, s)
    def wrap(t, font, mw):
        ws, ls, c = t.split(), [], ""
        for w in ws:
            q = (c + " " + w).strip()
            if d.textlength(q, font=font) <= mw: c = q
            else: ls.append(c); c = w
        ls.append(c); return ls
    d.rounded_rectangle([70, 80, 70 + 40 + d.textlength(p.get("tag","GIFT IDEA"), font=f(34)), 146], 33, fill=acc)
    d.text((90, 93), p.get("tag","GIFT IDEA"), font=f(34), fill=top)
    y = 200
    for l in wrap(p["head"], f(92), 860): d.text((70, y), l, font=f(92), fill=(255, 255, 255)); y += 106
    y += 10
    for l in wrap(p["sub"], f(44), 860): d.text((70, y), l, font=f(44), fill=(200, 212, 245)); y += 58
    y += 50
    nl = wrap(p["name"], f(40), 780)
    bh = 50 + 56 * len(nl) + 30 + 110 * len(p["pts"]) + 20
    d.rounded_rectangle([70, y, 930, y + bh], 30, fill=(255, 255, 255))
    yy = y + 40
    for l in nl: d.text((110, yy), l, font=f(40), fill=top); yy += 56
    yy += 30
    for t in p["pts"]:
        d.ellipse([110, yy + 12, 150, yy + 52], fill=acc)
        d.text((176, yy + 6), t, font=f(46), fill=top); yy += 110
    cy = y + bh + 60
    lab = p.get("cta","Tap to see it on Amazon")
    d.rounded_rectangle([70, cy, 70 + 60 + d.textlength(lab, font=f(40)), cy + 90], 45, fill=acc)
    d.text((100, cy + 20), lab, font=f(40), fill=top)
    d.text((70, 1440), "palebluelab.github.io", font=f(30), fill=(200, 212, 245))
    d.ellipse([620, 1250, 1180, 1810], fill=acc); d.ellipse([-160, 1330, 260, 1750], fill=pl)
    d.text((70, 1440), "palebluelab.github.io", font=f(30), fill=(255, 255, 255))
    os.makedirs(f"{ROOT}/img/pins", exist_ok=True)
    im.save(f"{ROOT}/img/pins/{p['id']}.png", optimize=True)
for p in PINS: make(p)
print("ok")
