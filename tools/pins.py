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
 dict(id="p17", head="Glow-in-the-Dark Solar System Gift", sub="Build and paint 3D planets", name="National Geographic Glow in the Dark Solar System Model",
      pts=["Movable arms", "Paint 3D planets", "Ages 8 to 12"], pal=1),
 dict(id="p18", head="Space Dig Kit for Ages 6 and Up", sub="Dig out 15 gemstones", name="GobiDex 15 Gemstones Dig Kit, Space Science Kit",
      pts=["15 gemstones", "Planet collection", "Ages 6+"], pal=2),
 dict(id="p19", head="Space Craft Kit With 100+ Pieces", sub="Launch a rocket and paint planets", name="National Geographic Mega Space Science and Craft Kit",
      pts=["100+ pieces", "Launch a rocket", "Glowing constellations"], pal=3),
 dict(id="p20", head="First Microscope Gift for Kids", sub="Prepared and blank slides included", name="National Geographic Microscope for Kids",
      pts=["Up to 400x", "Prepared slides", "Rock specimens"], pal=0),
 dict(id="p21", head="Soda Geyser Science Experiment", sub="A classic backyard science show", name="Steve Spangler Science Geyser Tube",
      pts=["Soda and Mentos", "Includes 1 tube", "Camp and school"], pal=1),
 dict(id="p22", head="Crystal Growing Kit for Ages 8 to 12", sub="Grow 6 crystals at home", name="National Geographic Mega Crystal Growing Kit",
      pts=["6 crystals to grow", "Glow-in-the-dark crystal", "Light-up night display"], pal=1),
 dict(id="p23", head="Moon Phases Light for a Kid's Room", sub="12 lunar phases on the wall", name="Uncle Milton Moon in My Room",
      pts=["12 light-up phases", "Remote or automatic", "Ages 6+"], pal=0),
 dict(id="p24", head="Space Activity Book for Stockings", sub="100+ ways to learn about space", name="Astronomy Activity Book for Kids",
      pts=["100+ activities", "Learn about space", "Stargazing ideas"], pal=3),
 dict(id="p25", head="First Telescope? Add This Kids Book", sub="50 things to find in the night sky", name="50 Things To See With A Telescope: Kids",
      pts=["50 things to see", "Constellation focused", "Made for kids"], pal=2),
 dict(id="p26", head="Crack Open Real Geodes", sub="A rock kit with crystals inside", name="National Geographic Break Open 10 Geodes Kit",
      pts=["10 real geodes", "Safety goggles", "Ages 8 to 12"], pal=0),
 dict(id="p27", head="Electronics Kit for Ages 8 and Up", sub="100+ snap-together projects", name="Snap Circuits Explorer SC-100",
      pts=["100+ projects", "28 snap-together parts", "Full-color manual"], pal=2),
 dict(id="p28", head="Solar System Floor Puzzle for Ages 3+", sub="48 big pieces, 3 x 2 feet", name="Melissa and Doug Solar System Jumbo Floor Puzzle",
      pts=["48 large pieces", "Space scene", "Planet guide"], pal=1),
 dict(id="p29", head="Space Game the Whole Family Wins Together", sub="A cooperative game for ages 7 and up", name="Peaceable Kingdom Space Escape",
      pts=["Cooperative play", "From Pandemic's inventor", "Ages 7+"], pal=0),
 dict(id="p30", head="Dinosaur Fossil Dig Kit for Ages 8 to 12", sub="Dig out a dino tooth replica", name="National Geographic Dinosaur Fossil Dig Kit",
      pts=["Replica dinosaur tooth", "Excavation tools", "Full-color dino book"], pal=3),
 dict(id="p31", head="LEGO Space Set: 3 Builds in 1 Box", sub="Drone, cyber mech or scooter", name="LEGO Creator 3 in 1 Cyber Drone 31111",
      pts=["3 builds in one", "Space toy", "Ages 6+"], pal=1),
 dict(id="p32", head="Coding Robot Mouse for Ages 5 to 7", sub="Build a maze, then code the path", name="Learning Resources Code and Go Robot Mouse Activity Set",
      pts=["Maze challenge", "Early coding skills", "Screen-free play"], pal=0),
 dict(id="p33", head="Magnet Science Set for Curious Kids", sub="Hands-on physics at home", name="Learning Resources STEM Explorers Magnet Movers",
      pts=["Magnet science kit", "Hands-on physics", "Activity set"], pal=2),
 dict(id="p34", head="Weather Station Kit for Kids", sub="Measure the weather at home", name="Learning Resources Weather Center",
      pts=["Barometer", "Thermometer", "Hygrometer"], pal=1),
 dict(id="p35", head="Bug Catcher Kit for Little Explorers", sub="Catch, look closely, let go", name="National Geographic Bug Catcher Kit and Insect Habitat",
      pts=["360-degree viewer", "2 magnifying lenses", "Net and tweezers"], pal=3),
 dict(id="p36", head="Glow Marble Run for Ages 8 to 12", sub="Build tracks, then dim the lights", name="National Geographic Glow-in-the-Dark Marble Run",
      pts=["15 glow marbles", "Storage bag", "STEM building"], pal=0),
 dict(id="d02", head="Need a First Circuit Kit for Ages 5 to 9?", sub="Simple snap-together builds", name="Snap Circuits Beginner SCB-20",
      pts=["Beginner friendly", "Introduces circuits", "Ages 5 to 9"], pal=0),
 dict(id="p37", head="Solar Robot Kit With 12 Builds", sub="Build it, then let the sun run it", name="Sillbird 12-in-1 Solar Robot Kit",
      pts=["12 robot builds", "190 pieces", "Ages 8 to 13"], pal=2),
 dict(id="p38", head="Human Body Model With Glowing Bones", sub="Organs and muscles to explore", name="NatGeo Human Body Model",
      pts=["32 pieces", "Glow-in-the-dark bones", "Forceps and ID chart"], pal=1),
 dict(id="p39", head="Start a Real Rock Collection", sub="Gemstones, crystals and an expert book", name="NatGeo Rock Collection Box and Book",
      pts=["Real gemstones", "Rocks and minerals book", "Storage box"], pal=3),
 dict(id="p40", head="AR World Globe for Curious Kids", sub="1000+ facts on animals and places", name="PlayShifu Orboot Earth",
      pts=["1000+ facts", "Animals and monuments", "Ages 4 to 10"], pal=0),
 dict(id="p41", head="A Tiny Garden That Glows", sub="A terrarium kit for ages 6 and up", name="Grow 'N Glow Terrarium Kit",
      pts=["Terrarium kit", "STEM science", "Ages 6+"], pal=2),
 dict(id="d03", head="First Circuit Kit for Kids 5 to 9", sub="Simple snap-together builds", name="Snap Circuits Beginner SCB-20",
      pts=["Beginner friendly", "Introduces circuits", "Ages 5 to 9"], pal=4),
    # 2026-12-16 extra gift pins (not experiment pins)
    dict(id="p42", head="A Brain Teaser With 228 Challenges", sub="A 3D puzzle for kids 8 to 12", name="Educational Insights Kanoodle",
         pts=["228 challenges", "3D brain teaser", "Ages 8 to 12"], pal=1),
    dict(id="p43", head="45 Gross Experiments", sub="Slime making and a brain dissection", name="National Geographic STEM Science Kit",
         pts=["45 experiments", "Slime making", "Ages 8 to 12"], pal=2),
    dict(id="p44", head="Science Magic for Kids", sub="100+ experiments for kids 8 to 12", name="National Geographic Science Magic Kit",
         pts=["100+ experiments", "Magic tricks", "Ages 8 to 12"], pal=3),
    dict(id="p45", head="A Classic Walking Spring Toy", sub="The original metal Slinky", name="Slinky Brand The Original Slinky",
         pts=["Metal walking spring", "Party favor size", "Fidget toy"], pal=0),
    dict(id="p46", head="A Falling Marble Logic Game", sub="A STEM brain game for kids 8 to 12", name="ThinkFun Gravity Maze",
         pts=["Marble maze logic", "STEM toy", "Ages 8 to 12"], pal=2),
    # 2026-12-16 daily batch (Plan A: pins link to guide pages, not Amazon)
    dict(id="p47", tag="CHRISTMAS GIFT GUIDE", cta="Tap to see the guide", head="Stocking Stuffers for Kids Who Love Space", sub="5 small space gifts, ages 3 and up", name="Inside the guide",
         pts=["Sticker and water pads", "LEGO space cards", "Astronomy activity book"], pal=0),
    dict(id="p48", tag="CHRISTMAS GIFT GUIDE", cta="Tap to see the guide", head="Electronics Kits for Kids Who Love to Build", sub="5 circuit kits, from age 5 up", name="Inside the guide",
         pts=["Snap Circuits Beginner", "Build a working radio", "120-project circuit kit"], pal=2),
    dict(id="p49", tag="CHRISTMAS GIFT GUIDE", cta="Tap to see the guide", head="Space Gifts for Kids Ages 3 to 7", sub="Playsets, moon sand and a first space book", name="Inside the guide",
         pts=["Rocket ship playset", "NASA moon sand kit", "First Big Book of Space"], pal=1),
    dict(id="p50", tag="GIFT GUIDE", cta="Tap to see the guide", head="Science Experiment Kits for Kids 8 to 12", sub="Chemistry, slime and magic tricks", name="Inside the guide",
         pts=["Chemistry set, 100+", "45 gross experiments", "Science magic kit"], pal=3),
    dict(id="p51", tag="GIFT GUIDE", cta="Tap to see the guide", head="Marble Run Sets for Kids by Age", sub="Build tracks and test gravity, ages 3 to 12", name="Inside the guide",
         pts=["Glow-in-the-dark marbles", "Motorized elevator", "Magnetic tracks, ages 3+"], pal=0),
    # experiment Day 4 (variable = board only; image = Day 1 template, new star layout)
    dict(id="d04", head="First Circuit Kit for Kids 5 to 9", sub="Simple snap-together builds", name="Snap Circuits Beginner SCB-20",
         pts=["Beginner friendly", "Introduces circuits", "Ages 5 to 9"], pal=0),
 dict(id="e01", head="Moon Lamp Gift for a Kid's Room", sub="16 colors with timer and dimming", name="3D Printed Moon Lamp Night Light, 4.8 inch",
      pts=["16 colors", "Timer and dimming", "USB rechargeable"], pal=0),
 dict(id="e02", head="Crystal Garden Kit for Ages 8 to 12", sub="Fast 6-hour growing time", name="National Geographic Crystal Growing Craft Kit",
      pts=["6-hour growing time", "Real geode specimen", "STEM craft project"], pal=1),
 dict(id="e03", head="Galaxy Projector for a Kid's Bedroom", sub="A nebula on the ceiling", name="Galaxy Projector Nebula Ceiling LED Lamp",
      pts=["Remote and timer", "Nebula ceiling light", "Night light for kids"], pal=2),
 dict(id="e04", head="Star Projector With a Bluetooth Speaker", sub="Ceiling lights plus music", name="Galaxy Projector with Bluetooth Speaker",
      pts=["Bluetooth speaker", "Ceiling projector", "Room decor"], pal=3),
 dict(id="e05", head="Star Projector Gift for Kids and Adults", sub="Timer and remote control", name="Star Projector Galaxy Night Light",
      pts=["Timer", "Remote control", "Birthday gift idea"], pal=1),
]
PALETTES = [((15,27,61),(40,62,121),(242,179,61),(70,120,210)),
            ((38,16,58),(90,40,120),(255,140,170),(120,90,220)),
            ((10,48,56),(20,100,110),(255,200,80),(60,170,160)),
            ((52,22,22),(120,50,50),(255,190,90),(220,110,90)),
            ((247,249,253),(222,233,250),(242,179,61),(120,170,230))]  # 4 = light/bright (experiment Day 3)
def make(p):
    W, H = 1000, 1500
    top, bot, acc, pl = PALETTES[p["pal"]]
    light = p["pal"] == 4
    ink = (15, 27, 61) if light else top            # text on the accent pill and in the white box
    head_c = (15, 27, 61) if light else (255, 255, 255)
    sub_c = (60, 78, 120) if light else (200, 212, 245)
    star_c = (190, 204, 232) if light else (255, 255, 255)
    im = Image.new("RGB", (W, H), top); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    rnd = random.Random(p["id"])
    for _ in range(80):
        x, y, r = rnd.randint(0, W), rnd.randint(0, H), rnd.choice([1, 1, 2, 3])
        if 60 < x < 940 and 150 < y < 1130: continue
        d.ellipse([x-r, y-r, x+r, y+r], fill=star_c)
    f = lambda s: ImageFont.truetype(FONT, s)
    def wrap(t, font, mw):
        ws, ls, c = t.split(), [], ""
        for w in ws:
            q = (c + " " + w).strip()
            if d.textlength(q, font=font) <= mw: c = q
            else: ls.append(c); c = w
        ls.append(c); return ls
    tag = p.get("tag", "GIFT IDEA")
    d.rounded_rectangle([70, 80, 70 + 40 + d.textlength(tag, font=f(34)), 146], 33, fill=acc)
    d.text((90, 93), tag, font=f(34), fill=ink)
    y = 200
    for l in wrap(p["head"], f(92), 860): d.text((70, y), l, font=f(92), fill=head_c); y += 106
    y += 10
    for l in wrap(p["sub"], f(44), 860): d.text((70, y), l, font=f(44), fill=sub_c); y += 58
    y += 50
    nl = wrap(p["name"], f(40), 780)
    bh = 50 + 56 * len(nl) + 30 + 110 * len(p["pts"]) + 20
    d.rounded_rectangle([70, y, 930, y + bh], 30, fill=(255, 255, 255), outline=(200, 214, 240) if light else None, width=3 if light else 0)
    yy = y + 40
    for l in nl: d.text((110, yy), l, font=f(40), fill=ink); yy += 56
    yy += 30
    for t in p["pts"]:
        d.ellipse([110, yy + 12, 150, yy + 52], fill=acc)
        d.text((176, yy + 6), t, font=f(46), fill=ink); yy += 110
    cy = y + bh + 60
    lab = p.get("cta", "Tap to see it on Amazon")
    d.rounded_rectangle([70, cy, 70 + 60 + d.textlength(lab, font=f(40)), cy + 90], 45, fill=acc)
    d.text((100, cy + 20), lab, font=f(40), fill=ink)
    d.text((70, 1440), "palebluelab.github.io", font=f(30), fill=(200, 212, 245))
    d.ellipse([620, 1250, 1180, 1810], fill=acc); d.ellipse([-160, 1330, 260, 1750], fill=pl)
    d.text((70, 1440), "palebluelab.github.io", font=f(30), fill=(15, 27, 61) if light else (255, 255, 255))
    os.makedirs(f"{ROOT}/img/pins", exist_ok=True)
    im.save(f"{ROOT}/img/pins/{p['id']}.png", optimize=True)
import sys
only = set(sys.argv[1:])  # pass pin ids to build only those (keeps older pin files unchanged)
for p in PINS:
    if not only or p["id"] in only: make(p)
print("ok")
