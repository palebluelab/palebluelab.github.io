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
TODAY = datetime.date(2026, 12, 13)  # default for new guides; each guide keeps its own "checked" date
OLD_DEFAULT = "2026-12-10"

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
  ]),

 dict(slug="kids-binoculars-for-stargazing-and-nature", board="Telescopes for Beginners",
  title="Kids Binoculars for Stargazing and Nature: 4 Easy Picks",
  h1="Kids Binoculars for Stargazing and Nature",
  kicker="OUTDOOR GIFTS", cover_line="First binoculars for little explorers",
  desc="Four kids binoculars listed for bird watching, hiking and looking at the sky, from toy-style to 8x21 shockproof.",
  intro="Binoculars are an easy first step into watching the sky and nature. These four are listed for kids and cover a simple toy-style pair up to an 8x21 shockproof model.",
  how=[("Magnification","An 8x model magnifies eight times. Higher numbers are harder for small hands to hold steady."),
       ("Easy focus","Look for a center focus dial that a child can turn without help."),
       ("Strap and grip","A neck strap and rubber grip help when kids carry them outdoors.")],
  items=[
   dict(asin="B094PPC8KP", sh="ESSENSON Kids Binoculars", name="ESSENSON Binoculars for Kids, Blue", age="Ages 3 to 10+",
        blurb="Kids binoculars listed for outdoor play and bird watching, aimed at ages 3 to 10 and up.",
        pts=["Made for kids' eyes","Bird watching and outdoor play","Gift for ages 3 to 10+"]),
   dict(asin="B0BRNBCWKF", sh="8x21 Shockproof Binoculars", name="Kids Binoculars Shockproof 8 x 21 High Resolution", age="Ages 3 to 12",
        blurb="An 8x21 pair listed as shockproof, for bird watching, hiking, camping and travel.",
        pts=["8x21 magnification","Shockproof","Hiking and camping"]),
   dict(asin="B071WP41M2", sh="Scotamalone Toy Binoculars", name="Scotamalone Kids Toy Binoculars", age="Ages 3 to 12",
        blurb="Toy-style binoculars listed for bird watching, hiking and camping, for ages 3 to 12.",
        pts=["Toy-style","Bird watching","Ages 3 to 12"]),
   dict(asin="B0BRNBM4KL", sh="8x21 Camping Binoculars", name="Binoculars for Kids 8x21 High-Resolution", age="Kids",
        blurb="An 8x21 high-resolution pair for bird watching and camping.",
        pts=["8x21","High-resolution","Bird watching and camping"]),
  ]),
 dict(slug="bridge-and-engineering-stem-kits-for-kids", board="Kids Science Experiment Kits",
  title="Bridge and Engineering STEM Kits for Kids: 4 Build-It Picks",
  h1="Bridge and Engineering STEM Kits",
  kicker="BUILD LIKE AN ENGINEER", cover_line="Build bridges, test what holds",
  desc="Four engineering kits where kids build bridges and structures, from a wooden bascule bridge to a 323-piece skyscraper set.",
  intro="Building a bridge shows kids why shapes hold weight. These four kits suit different ages, from a wooden drawbridge puzzle to a larger structural engineering set.",
  how=[("Age range","Check the age on the listing. Several are for ages 8 and up."),
       ("Piece type","Wooden and craft-stick kits are quiet and low-tech. Plastic kits snap together and rebuild into new models."),
       ("Adult help","Larger sets take time. Plan an hour or two for a first build.")],
  items=[
   dict(asin="B01D37PKM4", sh="Engino Buildings and Bridges", name="Engino STEM Structures, Buildings and Bridges", age="Ages 9+",
        blurb="A construction set that introduces structural design, with 9 model options.",
        pts=["9 model options","Buildings and bridges","Ages 9+"]),
   dict(asin="B004BVS1CS", sh="Wooden Bascule Bridge Kit", name="Pathfinders Strauss Bascule Bridge Kit", age="Kids",
        blurb="A wooden mechanical engineering kit that shows how a drawbridge lifts with counterweights and gears.",
        pts=["Wooden 3D puzzle","Counterweights and gears","Drawbridge model"]),
   dict(asin="B0C6R95969", sh="Fun Express Bridge Kit", name="Fun Express STEM Bridge Building Kit", age="Ages 8 to 13",
        blurb="A craft-style kit listed as making 10 bridges, with wooden craft sticks and paper tubes.",
        pts=["Makes 10 bridges","Craft sticks and tubes","Ages 8 to 13"]),
   dict(asin="B06VT7WQPH", sh="Thames and Kosmos Skyscrapers", name="Thames and Kosmos Structural Engineering: Bridges and Skyscrapers", age="Ages 8+",
        blurb="A structural engineering set with 323 building pieces and short experiments after each model.",
        pts=["323 pieces","Bridges and skyscrapers","Ages 8+"]),
  ]),
 dict(slug="science-fair-and-earth-science-kits-for-kids", board="Kids Science Experiment Kits",
  title="Science Fair and Earth Science Kits for Kids: 5 Experiment Picks",
  h1="Science Fair and Earth Science Kits",
  kicker="SCIENCE FAIR SEASON", cover_line="Volcanoes, crystals and experiments",
  desc="Five experiment kits with volcanoes, crystals and space activities, handy for science fair season.",
  intro="Science fair season is a good time for a kit with ready-made experiments. These five include volcano, crystal and space activities, so kids can pick one to present.",
  how=[("Pick one experiment","A fair project goes best when the child chooses one experiment and explains it."),
       ("Experiment count","Big counts like 150 or 250 give choice. Fewer, better explained ones can be easier for younger kids."),
       ("Ages","Check the age on the listing, since many kits start at 3 or 4 but suit older kids better.")],
  items=[
   dict(asin="B082ZLM39R", sh="Nat Geo Earth Science Kit", name="National Geographic Earth Science Kit with 100+ Activities", age="Ages 8 to 12",
        blurb="Grow a crystal, erupt a reusable volcano, dig out specimens and make a water tornado.",
        pts=["Crystal growing","Reusable volcano","Rock collection"]),
   dict(asin="B0C5MMYRJ3", sh="UNGLINGA 150 Experiments", name="UNGLINGA 150 Experiments Science Kit", age="Kids",
        blurb="A chemistry-lab style kit with volcano, crystal and physics experiments.",
        pts=["150 experiments","Volcano and crystals","Scientist tool set"]),
   dict(asin="B0DRKQSX5T", sh="UNGLINGA 210 Experiments", name="UNGLINGA 210 Experiments Science Kit", age="Kids",
        blurb="A chemistry set listed with 210 experiments, including volcanoes and growing crystals.",
        pts=["210 experiments","Volcano","Growing crystals"]),
   dict(asin="B0FFSYTKR4", sh="250+ Experiments Kit", name="250+ Experiments Science Kit for Kids", age="Kids",
        blurb="A large kit with a chemistry set, erupting volcano and growing crystal tree.",
        pts=["250+ experiments","Erupting volcano","Crystal tree"]),
   dict(asin="B0DQ17R5TR", sh="Doctor Jupiter Space Science", name="Doctor Jupiter Space Science Toy", age="Ages 8 and up",
        blurb="A space science kit listed with 50+ experiments, including rocket launches and planet formation.",
        pts=["50+ space experiments","Rocket launches","Planet formation"]),
  ]),
 dict(slug="valentines-day-space-and-science-gifts-for-kids", board="Space Gifts by Age",
  title="Valentine's Day Space and Science Gifts for Kids: 4 Classroom-Ready Packs",
  h1="Valentine's Day Space and Science Gifts",
  kicker="VALENTINE'S DAY", cover_line="Candy-free Valentines for curious kids",
  desc="Four candy-free Valentine's Day packs with space and science themes for kids' classroom exchanges.",
  intro="Skip the candy this Valentine's Day. These four packs come with cards and space or science toys, sized for a classroom exchange.",
  how=[("Count the class","Packs range from 24 to 36 sets. Check the number against your class size."),
       ("Cards included","Each listing here mentions Valentine's cards or a Valentine's theme."),
       ("Order early","Some listings show low stock close to the holiday, so order ahead.")],
  items=[
   dict(asin="B0G43L7L79", sh="28 Space Valentines + LED Lights", name="ZICZLI 28 Pack Space-Themed Valentine's Gifts", age="Classroom",
        blurb="28 astronaut-themed cards with 28 LED finger lights that glow in the dark.",
        pts=["28 sets","Astronaut cards","LED finger lights"]),
   dict(asin="B0DHG9XDLP", sh="24 Volcano Science Kits", name="Valentine's 24 Pack Erupting Volcano Science Kit", age="Classroom",
        blurb="24 volcano kits with Valentine's cards for classroom exchange, with 4 lava colors.",
        pts=["24 kits","4 lava colors","Cards included"]),
   dict(asin="B0CMHJNPTB", sh="36 Outer Space Valentine Sets", name="Pasimy 36 Sets Outer Space Valentines Toys with Cards", age="Classroom",
        blurb="36 sets of outer space cards with mini astronaut toys, for school exchanges.",
        pts=["36 sets","Outer space cards","Mini astronaut toys"]),
   dict(asin="B0FD6QYWXD", sh="24 STEM Kits Treasure Box", name="LINAYE 24 Pack STEM Kits, 6 in 1 Treasure Box", age="Ages 8 to 12",
        blurb="A wooden STEM set of 24 building kits, listed as a Valentine's gift for classrooms.",
        pts=["24 building kits","Wooden STEM","Ages 8 to 12"]),
  ]),
 dict(slug="easter-basket-science-and-dig-kits-for-kids", board="Space Gifts by Age",
  title="Easter Basket Science and Dig Kits for Kids: 5 Candy-Free Fillers",
  h1="Easter Basket Science and Dig Kits",
  kicker="EASTER BASKET IDEAS", cover_line="Candy-free fillers kids will dig",
  desc="Five candy-free Easter basket ideas: dino egg dig kits and a space science toy, listed as science and STEM activities.",
  intro="Easter baskets do not have to be all candy. Dino egg dig kits and a space science kit give kids something to do after the hunt. Easter 2027 falls on March 28.",
  how=[("Mind the age","Dig kits list ages from 3. Chisels and small figures suit kids who no longer put things in their mouths."),
       ("Number of eggs","Sets of 12 or 24 work for sharing between siblings or a class."),
       ("Mess","Digging makes dust. A tray or newspaper keeps it contained.")],
  items=[
   dict(asin="B07H9GY33H", sh="Dig a Dozen Dino Egg Kit", name="Dig a Dozen Dino Egg Kit", age="Ages 3 to 12",
        blurb="12 dino eggs with a toy dinosaur in each, plus chisels, guides and learning cards.",
        pts=["12 eggs","Chisel and brush each","Learning cards"]),
   dict(asin="B0BRP4RG1C", sh="12-Pack Dino Eggs Dig Kit", name="Dino Eggs Dig Kit, 12 Pack, Easter Gift", age="Ages 3 to 11",
        blurb="A 12-egg excavation set listed as an Easter gift with 12 cards.",
        pts=["12 eggs","12 cards","Easter gift"]),
   dict(asin="B083W8VZ7J", sh="12 Dino Eggs Science Kit", name="Dino Eggs Dig Kit, 12 Pack, Science Experiments", age="Ages 6+",
        blurb="12 dinosaur eggs to excavate, from T-Rex to Triceratops, listed as a science experiments kit.",
        pts=["12 dinosaurs","Science experiment kit","Ages 6+"]),
   dict(asin="B0D7T5ZLNX", sh="24 Dino Eggs with Magnifier", name="24 Dinosaur Eggs Dig Kit with Magnifier", age="Ages 3 and up",
        blurb="24 dino eggs with a magnifier, listed for Easter baskets and party favors.",
        pts=["24 eggs","Magnifier included","Easter basket"]),
   dict(asin="B0DQ17R5TR", sh="Doctor Jupiter Space Science", name="Doctor Jupiter Space Science Toy", age="Ages 8 and up",
        blurb="For the older kid: a space science kit with 50+ experiments including rocket launches.",
        pts=["50+ experiments","Rocket launches","Ages 8 and up"]),
  ]),
 dict(slug="geminids-meteor-shower-stargazing-gear", board="Space Gifts by Age",
  title="Geminids Meteor Shower Stargazing Gear: 5 Easy Picks",
  h1="Geminids Meteor Shower Stargazing Gear",
  kicker="GEMINIDS 2026", cover_line="Gear for the December meteor shower",
  desc="Five stargazing picks for watching the Geminids: red night-vision lights, a star chart, a backyard sky guide and astronomy binoculars.",
  intro="The Geminids peak around December 13 and 14. You mainly need a dark spot and patience, but a red light, a sky map and a guide make the night easier. Here are five listed stargazing picks.",
  how=[("Keep your night vision","Red light is gentler on dark-adapted eyes than white light, so astronomy lights use red LEDs."),
       ("Know the sky","A star chart or guide helps you find the radiant and the constellations around it."),
       ("Dress and wait","Meteor watching is about time outside. Bring layers and give your eyes about 20 minutes to adjust.")],
  items=[
   dict(asin="B0000665V5", sh="Celestron Red LED Flashlight", name="Celestron Night Vision Red LED Flashlight for Astronomy and Camping", age="All ages",
        blurb="A red LED flashlight listed to preserve night vision, with variable brightness.",
        pts=["Preserves night vision","Variable red LED brightness","Gift idea for astronomers"]),
   dict(asin="B0DHT45XSQ", sh="Celestron Red LED Headlamp", name="Celestron Night Vision Red LED Headlamp for Astronomy and Camping", age="All ages",
        blurb="A hands-free red headlamp listed for astronomy and camping.",
        pts=["Hands-free lighting","45 degree adjustable beam","Multiple light modes"]),
   dict(asin="B09HYYH66D", sh="Tirion Planisphere Star Chart", name="Explore Scientific Tirion Double-Sided Planisphere, Star Chart and Sky Map", age="Teens and adults",
        blurb="A durable plastic planisphere listed as a constellation finder for latitudes 0 to 60 degrees north.",
        pts=["Double-sided","Constellation finder","Durable plastic"]),
   dict(asin="1426220154", sh="NatGeo Backyard Night Sky Guide", name="National Geographic Backyard Guide to the Night Sky, 2nd Edition", age="Teens and adults",
        blurb="A backyard guide to the night sky for finding what is overhead.",
        pts=["Backyard guide","2nd edition","Night sky for beginners"]),
   dict(asin="B00008Y0VN", sh="Celestron SkyMaster 15x70", name="Celestron SkyMaster 15x70 Astronomy Binoculars for Stargazing and Deep-Sky", age="Adults",
        blurb="15x70 binoculars listed for stargazing and deep-sky viewing, with a tripod adapter and carry case.",
        pts=["15x70","Tripod adapter","Carry case"]),
  ]),
 dict(slug="telescope-accessories-filters-and-eyepieces", board="Telescopes for Beginners",
  title="Telescope Accessories: 5 Moon Filters and Eyepiece Kits",
  h1="Telescope Accessories: Filters and Eyepiece Kits",
  kicker="TELESCOPE UPGRADES", cover_line="Add-ons for the telescope you own",
  desc="Five telescope accessories for 1.25 inch eyepieces: moon filters, a lunar and planetary filter set and a full eyepiece kit.",
  intro="Already have a telescope? Filters and eyepieces are the usual add-ons. These five are listed for 1.25 inch eyepieces, from a single moon filter to a 14-piece kit.",
  how=[("Check the barrel size","Most listings here fit 1.25 inch eyepieces. Check what your telescope takes before ordering."),
       ("Moon filter","A moon filter is listed to reduce lunar glare and improve contrast."),
       ("Start small","One filter or a small set is enough to learn what you like before buying a big kit.")],
  items=[
   dict(asin="B00006LSVL", sh="Celestron Moon Filter", name="Celestron Moon Filter for Telescopes, Fits Most 1.25\" Eyepieces", age="Adults and teens",
        blurb="A single moon filter listed to reduce lunar glare and improve contrast.",
        pts=["Fits most 1.25\" eyepieces","Reduces lunar glare","Improves contrast"]),
   dict(asin="B07ST7HVCX", sh="Celestron Moon Filter Set", name="Celestron Moon Filter Set, Neutral Density and Sky Glow Filters, Moon Map", age="Adults and teens",
        blurb="A moon filter kit with a moon map, listed for 1.25 inch eyepieces.",
        pts=["Neutral density and sky glow filters","Includes a moon map","Fits 1.25\" eyepieces"]),
   dict(asin="B00008Y0TP", sh="Lunar and Planetary Filter Set", name="Celestron Lunar and Planetary Telescope Filter Set", age="Adults and teens",
        blurb="Four stackable colored filters in aluminum housings with a storage case.",
        pts=["4 stackable colored filters","Aluminum housings","Storage case"]),
   dict(asin="B0BGPYQYS8", sh="NEEWER 10-Pack Filter Set", name="NEEWER 1.25' Telescope Eyepiece Filter Set (10 Pack)", age="Adults and teens",
        blurb="A 10-piece set including planetary, variable, UHC, lunar and starglow filters.",
        pts=["10 filters","Planetary and lunar filters","UHC and starglow"]),
   dict(asin="B00006RH5I", sh="Celestron 14-Piece Accessory Kit", name="Celestron Eyepiece, Barlow and Filter Telescope Accessory Kit, 1.25\" Barrel", age="Adults and teens",
        blurb="A 14-piece kit with eyepieces, a 2x Barlow, colored and moon filters and a metal case.",
        pts=["5 Plossl eyepieces","2x Barlow","Colored and moon filters"]),
  ]),
 dict(slug="astronomy-gifts-for-adults-who-love-the-night-sky", board="Space Gifts by Age",
  title="Astronomy Gifts for Adults Who Love the Night Sky: 5 Picks",
  h1="Astronomy Gifts for Adults",
  kicker="GIFTS FOR STARGAZERS", cover_line="Night sky gifts for grown-ups",
  desc="Five astronomy gift ideas for adults: a stargazer's atlas, a beginner sky guide, laminated stargazing cards and star finders.",
  intro="Not every space gift is for kids. These five are listed for adult beginners and hobbyists, from a large atlas to laminated constellation and Messier cards. Easy to wrap and easy to use outside.",
  how=[("Match the latitude","Star finders are made for a latitude range. The US ones here are listed for northern latitudes."),
       ("Book or cards","Atlases suit the coffee table. Laminated cards suit the backyard."),
       ("Beginner or hobbyist","Constellation cards suit beginners. Messier cards are listed with a telescope and binocular guide.")],
  items=[
   dict(asin="1426222203", sh="NatGeo Stargazer's Atlas", name="National Geographic Stargazer's Atlas: The Ultimate Guide to the Night Sky", age="Adults",
        blurb="A large night sky atlas for people who want to go deeper than a basic guide.",
        pts=["Night sky atlas","National Geographic","Gift for hobbyists"]),
   dict(asin="1616898003", sh="50 Things to See in the Sky", name="50 Things to See in the Sky: illustrated beginner's guide to stargazing", age="Beginners",
        blurb="An illustrated beginner's guide with step by step instructions, diagrams and a glow in the dark cover.",
        pts=["Illustrated","Step by step diagrams","Glow in the dark cover"]),
   dict(asin="B0FSR8ST17", sh="Constellations Stargazing Cards", name="Cosmic Shards Stargazing Cards: Constellations, 88 Astronomy Flashcards", age="Kids and adults",
        blurb="88 laminated cards with star maps, mythology and practical tips.",
        pts=["88 cards","Star maps and mythology","Laminated"]),
   dict(asin="B0DJGKMTYK", sh="Messier Catalog Stargazing Cards", name="Cosmic Shards Stargazing Cards: Messier Catalog, 110 Astronomy Flashcards", age="Kids and adults",
        blurb="110 laminated cards with a telescope and binocular guide, star charts and facts.",
        pts=["110 cards","Telescope and binocular guide","Star charts"]),
   dict(asin="0961320753", sh="The Night Sky Star Finder", name="The Night Sky 30-40 (Large; North Latitude)", age="Beginners",
        blurb="A large star finder for northern latitudes 30 to 40 degrees.",
        pts=["Large size","North latitude 30 to 40","Star finder"]),
  ]),

 dict(slug="space-toys-and-gifts-for-kids-ages-3-to-7", board="Space Gifts by Age",
  title="Space Toys and Gifts for Kids Ages 3 to 7: 5 Picks",
  h1="Space Gifts for Kids Ages 3 to 7",
  kicker="SPACE GIFTS BY AGE", cover_line="Rockets, shuttles and first space books",
  desc="Five space gift ideas for little kids ages 3 to 7: rocket and shuttle playsets, a moon sand kit, a first space book and a LEGO space shuttle.",
  intro="Younger kids like space best when they can hold it. These five picks are listed for ages 3 and up, from pretend-play rocket ships to a first big book of space. Check the age on each listing before you order.",
  how=[("Check the age range","Each listing states a minimum age. Small pieces matter for the youngest kids, so read the age note first."),
       ("Mix play and learning","A rocket playset starts the story and a picture book answers the questions that follow."),
       ("Think about storage","Playsets with astronauts and rovers have many parts. A bin keeps them together.")],
  items=[
   dict(asin="B0GWCVBG18", sh="TOY Life Rocket Ship Playset", name="TOY Life Rocket Ship Playset with Astronauts and Rover, Space Toy, Kids 3-8", age="Ages 3 to 8",
        blurb="A rocket ship playset listed as opening into a command center, hovercraft and scooter, for STEM pretend play.",
        pts=["Includes astronauts and rover","Opens into a command center","Listed for kids 3-8"]),
   dict(asin="B0BZ45LB26", sh="TOY Life Space Shuttle", name="TOY Life Space Shuttle Toy with Light and Sound, 2 Astronauts, Kids Ages 3+", age="Ages 3+",
        blurb="A space shuttle toy listed with light and sound, two astronauts, detachable parts and rolling wheels.",
        pts=["Light and sound","2 astronauts","Detachable parts and rolling wheels"]),
   dict(asin="B0FP3TS7DY", sh="NASA Moon Sand Play Kit", name="NASA Moon Sand Sensory Play Kit with Tray and Space Molds for Kids", age="Young kids",
        blurb="A sensory kit with 1.5 lbs of moldable sand, space molds, an astronaut figure, a tray and a shovel.",
        pts=["1.5 lbs of moldable sand","Space molds and astronaut figure","Play tray and shovel"]),
   dict(asin="1426310145", sh="NatGeo First Big Book of Space", name="National Geographic Little Kids First Big Book of Space", age="Little kids",
        blurb="A first space book for little kids from National Geographic.",
        pts=["National Geographic","Made for little kids","Space basics"]),
   dict(asin="B0BLJ4FDT4", sh="LEGO Creator 3-in-1 Space Shuttle", name="LEGO Creator 3 in 1 Space Shuttle Toys, Ages 6+, Option to Build 2 Spaceships or Astronaut, 31134", age="Ages 6+",
        blurb="A LEGO set listed as a 3-in-1 build: a space shuttle, a second spaceship or an astronaut.",
        pts=["3-in-1 build","Ages 6+","Set 31134"]),
  ]),
 dict(slug="rocket-launcher-toys-for-kids-ages-8-to-12", board="Space Gifts by Age",
  title="Rocket Launcher Toys and Rocket Kits for Kids Ages 8 to 12: 5 Picks",
  h1="Rocket Launchers and Rocket Kits for Kids",
  kicker="SPACE GIFTS BY AGE", cover_line="Launch, build and fly",
  desc="Five rocket gift ideas for kids ages 8 to 12: motorized and air-powered rocket launchers, a glow-in-the-dark launcher, a flying rocket model kit and a LEGO Technic NASA rocket.",
  intro="Older kids want a rocket that really goes up. These five picks range from foam-tipped air rockets to a build-and-launch model kit and a LEGO Technic NASA rocket. Always read the age and safety notes on each listing.",
  how=[("Air or motor","Air-powered rockets use foam tips and a stomp or pump. Motorized launchers use a rechargeable motor."),
       ("Launch outside","Use an open yard or park, away from trees, roads and power lines."),
       ("Build or launch","Model kits and LEGO sets are a quieter build-it-yourself gift for indoor days.")],
  items=[
   dict(asin="B09FCK7YB3", sh="NatGeo Motorized Rocket Launcher", name="National Geographic Motorized Rocket Launcher for Kids Ages 8-12, Launches Up to 200 Feet", age="Ages 8 to 12",
        blurb="A motorized launcher listed with a rechargeable motor, 3 flight settings and a helicopter landing, for launches up to 200 feet.",
        pts=["Launches up to 200 feet","Rechargeable motor","3 flight settings"]),
   dict(asin="B07PM8J9GJ", sh="NatGeo LED Air Rocket Launcher", name="National Geographic LED Air Rocket Launcher Toy for Kids Ages 8-12", age="Ages 8 to 12",
        blurb="An air-powered launcher listed with foam-tipped rockets and a light-up rocket, for launches up to 100 feet.",
        pts=["Launches up to 100 feet","Foam-tipped rockets","Light-up rocket"]),
   dict(asin="B0D1TJL7X9", sh="NatGeo Glow Air Rocket Launcher", name="National Geographic Glow in the Dark Air Rocket Launcher Toy for Kids 8-12", age="Ages 8 to 12",
        blurb="An air rocket launcher listed with glow-in-the-dark foam rockets and an adjustable base.",
        pts=["Glow-in-the-dark rockets","Launches up to 100 feet","Adjustable base"]),
   dict(asin="B002VLP67S", sh="Estes Tandem X Rocket Kit", name="Estes 1469 Tandem X Rocket-Building Kit, Beginner Flying-Rocket Model Kit for Ages 10+", age="Ages 10+",
        blurb="A beginner flying-rocket model kit listed with a launch pad and controller.",
        pts=["Beginner flying-rocket kit","Includes launch pad and controller","Ages 10+"]),
   dict(asin="B0FMS8BW3K", sh="LEGO Technic NASA Artemis SLS", name="LEGO Technic NASA Artemis Space Launch System Rocket 42221, Ages 9+, 632 Pieces", age="Ages 9+",
        blurb="A LEGO Technic NASA rocket listed with working 3-stage functions and 632 pieces.",
        pts=["632 pieces","Working 3-stage functions","Ages 9+"]),
  ]),
 dict(slug="microscopes-for-kids-beginner-science-kits", checked="2026-12-11", board="Kids Science Experiment Kits",
  title="Best Microscopes for Kids: 5 Beginner Microscope Kits With Slides",
  h1="Microscopes for Kids: 5 Beginner Kits",
  kicker="KIDS SCIENCE KITS", cover_line="See the tiny world up close",
  desc="Five beginner microscope kits for kids, from a National Geographic 400x microscope to dual-LED and 1200x kits with prepared slides, a carrying case and a phone holder.",
  intro="A microscope is a gift that keeps going: kids look at hair, leaves, salt and pond water, then ask for more slides. These five kits come with prepared and blank slides and are listed for ages 5 to 12. Read the age notes and magnification claims on each listing.",
  how=[("Magnification","Higher numbers are not always clearer. 400x to 640x is plenty for a first microscope."),
       ("Slides and tools","Look for prepared slides, blank slides and simple tools so kids can make their own samples."),
       ("Light","LED light means no mirror to adjust and works on cloudy days and at night.")],
  items=[
   dict(asin="B09ZDRP5DM", sh="NatGeo 400x Microscope", name="National Geographic Microscope for Kids with Up to 400x Magnification, Prepared and Blank Slides, Rock and Mineral Specimens, Ages 6+", age="Ages 6+",
        blurb="A kids microscope listed with up to 400x magnification, prepared and blank slides and rock and mineral specimens.",
        pts=["Up to 400x magnification","Prepared and blank slides","Rock and mineral specimens"]),
   dict(asin="B01ICAU41E", sh="NatGeo Dual LED Microscope", name="National Geographic Dual LED Microscope Science Kit for Kids Ages 8-12, 10 Prepared Slides, 10 Blank Slides, 50+ Pieces", age="Ages 8 to 12",
        blurb="A microscope kit listed with dual LED illumination, 10 prepared slides, 10 blank slides and 50+ pieces.",
        pts=["Dual LED illumination","10 prepared and 10 blank slides","50+ pieces"]),
   dict(asin="B0DSGB1HLS", sh="Wow in the World Microscope", name="Wow in The World Kids' Microscope & Biology Kit by Thames & Kosmos, Up to 720x Magnification, LED Illumination, Ages 6+", age="Ages 6+",
        blurb="A beginner microscope and biology kit listed with up to 720x magnification, LED illumination and companion audio content.",
        pts=["Up to 720x magnification","LED illumination","Companion audio content"]),
   dict(asin="B09DVFG6JN", sh="Uarzt 58-Piece Microscope Kit", name="Uarzt 58-Piece Kids Microscope Kit with Carrying Case, Prepared Slides and Accessories, Ages 5-12", age="Ages 5 to 12",
        blurb="A 58-piece kit listed with metal parts, a carrying case, prepared slides and accessories.",
        pts=["58 pieces","Carrying case","Metal parts"]),
   dict(asin="B0FL7FVRVX", sh="61-Piece Microscope Kit", name="Kids Microscope Kit with Blank and Prepared Slides, 61 PCS Science Kit 100X-1200X with LED Light, Phone Holder, Ages 6-12", age="Ages 6 to 12",
        blurb="A 61-piece kit listed with 100X-1200X magnification, an LED light, a phone holder and a carrying box.",
        pts=["100X-1200X magnification","LED light and phone holder","61 pieces"]),
  ]),
 dict(slug="crystal-growing-and-geode-kits-for-kids", checked="2026-12-11", board="Kids Science Experiment Kits",
  title="Crystal Growing Kits for Kids: 5 Crystal and Geode Science Kits",
  h1="Crystal Growing and Geode Kits for Kids",
  kicker="KIDS SCIENCE KITS", cover_line="Grow crystals, crack geodes",
  desc="Five crystal growing and geode kits for kids ages 8 to 12, from a National Geographic mega kit with 6 crystals to a glow-in-the-dark jumbo crystal and a break-open geode set.",
  intro="Crystal kits are a favorite first chemistry project: kids mix, wait a few days and then watch something grow. Geodes add the fun of cracking a plain rock to find crystals inside. These five kits are listed for ages 8 to 12, so an adult should help with mixing and cleanup.",
  how=[("Growing time","Some kits grow in hours, others take days. Check the listing if the child is impatient."),
       ("Display","Light-up or glow-in-the-dark displays make the result feel like a trophy on the shelf."),
       ("Adult help","Crystal solutions and geode breaking both need an adult nearby. Read the safety notes on each listing.")],
  items=[
   dict(asin="B084R8X13B", sh="NatGeo Mega Crystal Kit", name="National Geographic Mega Crystal Growing Kit with 6 Crystals for Kids 8-12", age="Ages 8 to 12",
        blurb="A crystal kit listed with 6 crystals to grow, a glow-in-the-dark crystal, a light-up night display and real crystal specimens.",
        pts=["6 crystals to grow","Glow-in-the-dark crystal","Light-up night display"]),
   dict(asin="B0BHTVH1LC", sh="NatGeo Crystal Tree Kit", name="National Geographic Crystal Tree Growing Science Craft Kit for Ages 8-12", age="Ages 8 to 12",
        blurb="A craft and science kit listed with a fast 6-hour growing time, art supplies and a real geode specimen.",
        pts=["Fast 6-hour growing time","Art supplies included","Real geode specimen"]),
   dict(asin="B09PB1KMHN", sh="Light-up Crystal Kit", name="Light-up Crystal Growing Kit for Kids - Science Kits for Kids Age 8-12", age="Ages 8 to 12",
        blurb="A crystal growing kit with a light-up display, listed as a science kit for ages 8 to 12.",
        pts=["Light-up display","Crystal growing experiment","Ages 8 to 12"]),
   dict(asin="B0CZPLQT11", sh="NatGeo Jumbo Glow Crystal", name="National Geographic Jumbo Glow-in-the-Dark Crystal Growing Kit for Kids", age="Kids",
        blurb="A kit listed for growing one giant glow-in-the-dark crystal in days, as a crystal chemistry experiment.",
        pts=["One giant crystal","Glows in the dark","Crystal chemistry experiment"]),
   dict(asin="B0160JB7IS", sh="NatGeo Break Open 10 Geodes", name="National Geographic Break Open 10 Geodes Rock Kit for Kids Ages 8-12", age="Ages 8 to 12",
        blurb="A geology kit listed with 10 real crystal geodes to break open and safety goggles.",
        pts=["10 real geodes","Safety goggles","Break your own geodes"]),
  ]),
 dict(slug="moon-gifts-for-kids-lamps-phases-and-globes", checked="2026-12-11", board="Space Gifts by Age",
  title="Moon Gifts for Kids: 5 Moon Lamps, Phase Lights and Globes",
  h1="Moon Gifts for Kids Who Love the Night Sky",
  kicker="SPACE GIFTS", cover_line="Bring the Moon to their room",
  desc="Five moon gifts for kids: a light-up lunar phases display, two paint-your-own moon lamp kits, a bouncy Moon Ball and a 12 inch moon globe with over 3000 place names.",
  intro="The Moon is the first thing kids can see in the night sky without any equipment, which makes it a great theme for a gift. This list mixes a phases light for the bedroom, two craft kits where kids paint their own moon lamp, an outdoor toy and a detailed moon globe for older kids.",
  how=[("For the bedroom","A phases light or a moon lamp doubles as a night light."),
       ("For crafty kids","Paint-your-own lamp kits turn the gift into an afternoon project."),
       ("For older kids","A detailed moon globe with place names suits a real space fan or a desk.")],
  items=[
   dict(asin="B071NM2DZB", sh="Moon in My Room", name="Uncle Milton Moon in My Room - 12 Light-Up Lunar Phases, Remote Control or Automatic", age="Ages 6+",
        blurb="A wall moon listed with 12 light-up lunar phases that run by remote control or automatically.",
        pts=["12 light-up lunar phases","Remote control or automatic","Ages 6+"]),
   dict(asin="B0DFW9KNR8", sh="HOLA Paint a Moon Lamp", name="HOLA Paint Your Own Moon Lamp Kit, USB Rechargeable, Kids Crafts", age="Ages 4 to 13+",
        blurb="A craft kit listed for painting your own moon lamp, with a USB rechargeable light.",
        pts=["Paint your own moon","USB rechargeable","Arts and crafts kit"]),
   dict(asin="B0CN6YJSBQ", sh="Klever Kits 3D Moon Light", name="Klever Kits DIY 3D Moon Night Light - Paint Your Own Moon Lamp for Kids 6-12", age="Ages 6 to 12",
        blurb="A DIY 3D moon night light that kids paint themselves, listed for ages 6 to 12.",
        pts=["DIY 3D moon night light","Paint it yourself","Ages 6 to 12"]),
   dict(asin="B0G27DQXR1", sh="Waboba Moon Ball", name="Waboba Moon Ball, Super Bouncy Balls for Kids, Outdoor Toys and Games", age="Ages 5+",
        blurb="A super bouncy ball listed with easy-grip space craters and a pop sound on pavement.",
        pts=["Super high bounce","Easy-grip space craters","Ages 5+"]),
   dict(asin="B00004WJU1", sh="12 in Moon Globe", name="12 inch Diameter Moon Globe, NASA Approved with over 3000 Place Names and an Acrylic Base", age="Older kids and adults",
        blurb="A 12 inch moon globe listed with over 3000 place names, craters, seas and mountain ranges, and an acrylic base.",
        pts=["12 inch diameter","Over 3000 place names","Acrylic base"]),
  ]),
 dict(slug="constellation-books-and-star-charts-for-kids", checked="2026-12-11", board="Illustrated Space Books",
  title="Constellation Books for Kids: 5 Star Guides and Sky Charts",
  h1="Constellation Books and Star Charts for Kids",
  kicker="SPACE BOOKS", cover_line="Learn the stars, one by one",
  desc="Five constellation books and star charts for kids, from Constellations for Kids and DK Star Finder! to 50 Things To See With A Telescope and Celestron seasonal sky maps.",
  intro="Knowing a few constellations turns any clear night into a treasure hunt. These books and charts help kids find star patterns by season, and two of them pair well with a first telescope. Winter evenings are a great time to start, with Orion high in the sky.",
  how=[("Start simple","Pick a book that teaches a few bright patterns first, then builds up."),
       ("Use it outside","Charts and step-by-step guides are made to take outdoors with a red flashlight."),
       ("With a telescope","A telescope book points kids to objects that look good in small scopes.")],
  items=[
   dict(asin="1638788340", sh="Constellations for Kids", name="Constellations for Kids: An Easy Guide to Discovering the Stars", age="Kids",
        blurb="A beginner book that presents itself as an easy guide to discovering the stars.",
        pts=["An easy guide","Discovering the stars","Made for kids"]),
   dict(asin="1465464751", sh="DK Star Finder!", name="Star Finder!: A Step-by-Step Guide to the Night Sky", age="Kids",
        blurb="A step-by-step guide to finding stars and constellations in the night sky.",
        pts=["Step-by-step guide","The night sky","Find constellations"]),
   dict(asin="0999034650", sh="50 Things to See: Kids", name="50 Things To See With A Telescope - Kids: A Constellation Focused Approach", age="Kids",
        blurb="A telescope book for kids that takes a constellation focused approach to 50 night sky targets.",
        pts=["50 things to see","Constellation focused","Pairs with a telescope"]),
   dict(asin="0544763424", sh="Find the Constellations", name="Find the Constellations: A Classic Guide to Tracking Planets and the Solar System with Star Charts for Children", age="Ages 10 to 12",
        blurb="A classic guide with star charts for children, listed for ages 10 to 12, that also covers tracking planets.",
        pts=["Classic guide","Star charts","Ages 10 to 12"]),
   dict(asin="B0000665V8", sh="Celestron Sky Maps", name="Celestron Sky Maps - Seasonal Star Charts for Stargazing", age="Beginners",
        blurb="Seasonal star charts listed for learning constellations and deep-sky objects, made for beginners.",
        pts=["Seasonal star charts","Constellations and deep sky","Beginner friendly"]),
  ]),
 dict(slug="space-stocking-stuffers-for-kids", checked="2026-12-11", board="Space Gifts by Age",
  title="Space Stocking Stuffers for Kids: 5 Small Space Gifts",
  h1="Space Stocking Stuffers for Kids",
  kicker="LAST-MINUTE GIFTS", cover_line="Small gifts, big space fun",
  desc="Five small space gifts for stockings: a Melissa and Doug astronaut sticker pad, a space Water Wow! pad, LEGO Build IT! space cards, the Cows In Space game and an astronomy activity book.",
  intro="Stockings need small gifts that still feel special. These five space-themed picks fit a stocking or a party bag, cover ages 3 and up, and keep kids busy on travel days and the slow afternoons after the holidays.",
  how=[("Toddlers","Mess-free pads like Water Wow! and sticker stampers suit ages 3 and up."),
       ("School age","LEGO cards and a two-player game work for ages 6 and up."),
       ("Readers","An activity book adds 100+ things to do with no screens.")],
  items=[
   dict(asin="B0CN1MGVC8", sh="Astronaut Sticker WOW!", name="Melissa and Doug Sticker WOW! Astronaut Stamper Toy and Activity Pad", age="Ages 3+",
        blurb="An astronaut sticker stamper listed with 300 surprise stickers and a 24-page activity pad.",
        pts=["300 surprise stickers","Astronaut stamper","24-page pad"]),
   dict(asin="B083JZ2NLY", sh="Water Wow! Space", name="Melissa and Doug On The Go Water Wow! Reusable Water-Reveal Activity Pad - Space", age="Toddlers",
        blurb="A reusable, mess-free water-reveal activity pad with a space theme.",
        pts=["Reusable pad","Mess-free water reveal","Space theme"]),
   dict(asin="832534685X", sh="LEGO Build IT! Space", name="LEGO: Build IT! Cards and Bricks - Space", age="Ages 6+",
        blurb="A space building set listed with 30+ activity cards and 25 LEGO elements.",
        pts=["30+ activity cards","25 LEGO elements","Ages 6+"]),
   dict(asin="B0DS6JD8DR", sh="Cows In Space", name="Cows In Space - The Kid-Friendly Extraterrestrial Game by Relatable", age="Kids",
        blurb="A two-player space game listed with 2 UFO headbands, a spinning base and 21 cows.",
        pts=["2-player game","2 UFO headbands","21 cows"]),
   dict(asin="0593435486", sh="Astronomy Activity Book", name="Astronomy Activity Book for Kids: 100+ Fun Ways to Learn About Space and Stargazing", age="Kids",
        blurb="An activity book with 100+ fun ways to learn about space and stargazing.",
        pts=["100+ activities","Learn about space","Stargazing ideas"]),
  ]),
 dict(slug="lego-space-sets-for-kids", checked="2026-12-13", board="Space Gifts by Age",
  title="LEGO Space Sets for Kids: 5 Rover, Mech and Space Station Builds",
  h1="LEGO Space Sets for Kids",
  kicker="BUILDING GIFTS", cover_line="Rovers, mechs and a space station",
  desc="Five LEGO space sets for kids: a Creator 3 in 1 Cyber Drone, a Technic NASA Mars Rover Perseverance build, the City Lunar Space Station, the Friends Mars Space Base and the Space Science Mech.",
  intro="LEGO space sets give kids a model to build and a space scene to play with afterwards. This list runs from small add-on sets to a NASA-inspired space station with five astronauts, so you can match the gift to the builder's age and how big a project they want.",
  how=[("Age on the box","LEGO prints an age on every set. Pick for the builder's age so the instructions are not too hard."),
       ("Small or big build","Small sets take an evening. Bigger sets with several minifigures make a weekend project."),
       ("Play or display","City and Friends sets are made for pretend play. Technic models are built to be shown off on a shelf.")],
  items=[
   dict(asin="B08HVYL9S6", sh="Creator 3 in 1 Cyber Drone", name="LEGO Creator 3 in 1 Cyber Drone Space Toy, 31111", age="Ages 6+",
        blurb="A 3 in 1 space set that transforms from a drone into a cyber mech or a cyber scooter, listed for kids 6 and up.",
        pts=["3 builds in one box","Drone, mech or scooter","Ages 6+"]),
   dict(asin="B09JKVWKWM", sh="City Lunar Space Station", name="LEGO City Lunar Space Station, 60349", age="Kids",
        blurb="A NASA-inspired space station model with a docking capsule, labs and 5 astronaut minifigures.",
        pts=["NASA inspired","Docking capsule and labs","5 astronaut minifigures"]),
   dict(asin="B0CGY8CS78", sh="Friends Mars Space Base", name="LEGO Friends Mars Space Base and Rocket Set, 42605", age="Ages 8+",
        blurb="A pretend-play Mars base with a spaceship toy and 3 mini-dolls, listed for kids 8 and up who love tech and outer space.",
        pts=["Mars base and rocket","3 mini-dolls","Ages 8+"]),
   dict(asin="B0CR6JNJNC", sh="Technic NASA Mars Rover", name="LEGO Technic NASA Mars Rover Perseverance, 30682", age="Technic fans",
        blurb="A LEGO Technic build of NASA's Mars rover Perseverance, set number 30682.",
        pts=["LEGO Technic","NASA Mars Rover Perseverance","Set 30682"]),
   dict(asin="B0FP9ZWGMS", sh="Space Science Mech", name="LEGO Space Science Mech, 30694", age="Kids",
        blurb="A LEGO space science mech, set number 30694, to add a robot to a kid's space collection.",
        pts=["Space science mech","Set 30694","Adds to a space collection"]),
  ]),
 dict(slug="electronics-and-circuit-kits-for-kids", checked="2026-12-13", board="Kids Science Experiment Kits",
  title="Electronics and Circuit Kits for Kids: 5 Snap and Build STEM Picks",
  h1="Electronics and Circuit Kits for Kids",
  kicker="STEM GIFTS", cover_line="Build circuits, lights and a radio",
  desc="Five electronics kits for kids ages 5 and up: Snap Circuits Beginner, Explorer and Radio, a National Geographic circuit kit with 120 projects and a space-themed circuit kit.",
  intro="Circuit kits let kids build something that works, from a simple circuit to a real radio, and learn how electricity flows along the way. The three Snap Circuits sets use snap-together parts according to their listings. The picks start at age 5 and go up to kits for 8 and older.",
  how=[("Project count","The number of projects shows how long a kit will last, from a beginner set to 120 projects."),
       ("Age range","Beginner sets start at age 5. Kits for 8 and up have more parts and harder projects."),
       ("Batteries","Electronics kits need power. Check the listing for the battery type and have them ready on gift day.")],
  items=[
   dict(asin="B011M0XXXM", sh="Snap Circuits Beginner", name="SNAP CIRCUITS Beginner SCB-20 STEM Electronics Toy", age="Ages 5 to 9",
        blurb="A beginner-friendly set that introduces circuits through simple snap-together builds, listed for kids ages 5 to 9.",
        pts=["Snap-together builds","Beginner friendly","Ages 5 to 9"]),
   dict(asin="B00008BFZH", sh="Snap Circuits Explorer SC-100", name="SNAP CIRCUITS Explorer SC-100 STEM Electronics Kit", age="Ages 8+",
        blurb="100+ projects built with 28 snap-together parts and a full-color project manual.",
        pts=["100+ projects","28 snap-together parts","Full-color project manual"]),
   dict(asin="B00MVBXC8I", sh="Snap Circuits Radio Kit", name="SNAP CIRCUITS STEM Radio Kit", age="Ages 8+",
        blurb="Kids build a working electronic radio while learning basic circuitry and components.",
        pts=["Build a working radio","Basic circuitry","Ages 8+"]),
   dict(asin="B0D21N1453", sh="NatGeo 120-Project Circuit Kit", name="National Geographic Circuit Kit for Kids with 120 Electrical Projects", age="Kids",
        blurb="A circuit board building kit listed with 120 electrical projects and electricity experiments.",
        pts=["120 electrical projects","Circuit board building","Electricity experiments"]),
   dict(asin="B0F65NF77K", sh="Klever Kits Space Circuits", name="JOVA Klever Kits Space Circuits, 50+ Projects", age="Ages 5 and up",
        blurb="A space-themed electronics kit listed with 50+ projects and 46+ components.",
        pts=["Space theme","50+ projects","46+ components"]),
  ]),
 dict(slug="solar-system-puzzles-for-kids", checked="2026-12-13", board="Planet & Solar System Models",
  title="Solar System Puzzles for Kids: 5 Planet Puzzles from 48 to 540 Pieces",
  h1="Solar System Puzzles for Kids",
  kicker="SCREEN-FREE GIFTS", cover_line="Learn the planets piece by piece",
  desc="Five solar system puzzles for kids: a Melissa and Doug jumbo floor puzzle, a 100-piece planet puzzle, a Ravensburger 200-piece puzzle, a round wooden Hape puzzle with an LED sun and a Ravensburger 3D planet set.",
  intro="A planet puzzle is a quiet way to learn the order of the solar system. These five range from 48 big floor pieces for preschoolers to a 540-piece set of 9 3D planets, so there is one for every age in the family.",
  how=[("Piece count","48 large pieces suits ages 3 and up. 100 to 200 pieces suits school-age kids."),
       ("Floor or table","A floor puzzle is big enough for kids to build together on the rug. Smaller puzzles fit a table."),
       ("2D or 3D","A 3D planet set becomes a display piece once it is finished.")],
  items=[
   dict(asin="B0FKPFHP5L", sh="Melissa & Doug Floor Puzzle", name="Melissa and Doug Solar System Jumbo Floor Puzzle, 48 Pieces", age="Ages 3+",
        blurb="48 large pieces that make a 3 by 2 foot space scene, with a planet guide.",
        pts=["48 large pieces","3 x 2 feet","Planet guide"]),
   dict(asin="B0BGH7N4HN", sh="100-Piece Planet Puzzle", name="Solar System Space Kids Jigsaw Puzzle, 100 Pieces", age="Ages 4 to 8",
        blurb="A 100-piece science puzzle with the 8 planets, listed for ages 4 to 8.",
        pts=["100 pieces","8 planets","Ages 4 to 8"]),
   dict(asin="B0014A7QO8", sh="Ravensburger 200 Pieces", name="Ravensburger Solar System Jigsaw Puzzle, 200 Pieces", age="Kids",
        blurb="A 200-piece solar system puzzle with unique pieces, listed as FSC certified.",
        pts=["200 unique pieces","FSC certified","Ravensburger"]),
   dict(asin="B07M8JRB5G", sh="Hape Round Puzzle", name="Hape Round Solar System Puzzle with Glowing LED Sun", age="Kids",
        blurb="A round solar system puzzle with solid wood pieces and a glowing LED sun.",
        pts=["Round puzzle","Solid wood pieces","Glowing LED sun"]),
   dict(asin="B079NPW2DZ", sh="Ravensburger 3D Planets", name="Ravensburger Solar System 3D Jigsaw Puzzle Set, 540 Pieces", age="Kids and adults",
        blurb="A set of 9 3D planet puzzles with 540 pieces in total, listed with Easy Click technology.",
        pts=["540 pieces","9 3D planets","Kids and adults"]),
  ]),
 dict(slug="space-board-games-for-family-game-night", checked="2026-12-13", board="Space Gifts by Age",
  title="Space Board Games for Family Game Night: 5 Picks for Ages 3 to 14+",
  h1="Space Board Games for Family Game Night",
  kicker="FAMILY GIFTS", cover_line="Play your way across the galaxy",
  desc="Five space games for families: Ravensburger Space Memory, Space Escape, Skillmatics Guess in 10 NASA Space, Blue Orange Planet and the Space Base dice game.",
  intro="Winter break is a great time for game night. These five space games cover different ages, from a matching game for 3-year-olds to a strategy dice game for teens, so you can pick by who will be at the table.",
  how=[("Age on the box","Pick for the youngest player who will play often."),
       ("Cooperative or competitive","In a cooperative game the whole family wins or loses together, which helps with young kids."),
       ("Game length","Short card games fit a school night. Longer strategy games suit weekends.")],
  items=[
   dict(asin="B07WJ312N2", sh="Ravensburger Space Memory", name="Ravensburger Space Memory Game", age="Ages 3+",
        blurb="A cosmic matching game listed for building focus and memory, for kids ages 3 and up.",
        pts=["Cosmic matching game","Focus and memory","Ages 3+"]),
   dict(asin="B07QC4BSJ8", sh="Space Escape (Co-op)", name="Peaceable Kingdom Space Escape Cooperative Game", age="Ages 7+",
        blurb="A cooperative strategy space adventure by the inventor of Pandemic, where players use teamwork to win.",
        pts=["Cooperative","By the inventor of Pandemic","Ages 7+"]),
   dict(asin="B0CQ7S8SB8", sh="Guess in 10: NASA Space", name="Skillmatics Guess in 10 NASA Space Card Game", age="Ages 8+",
        blurb="An educational trivia card game about science and planets, made for screen-free family fun.",
        pts=["Family trivia","Science and planets","Ages 8+"]),
   dict(asin="B07N8FN8R1", sh="Blue Orange Planet", name="Blue Orange Games Planet Board Game", age="Ages 8+",
        blurb="An award-winning 3D strategy board game for 2 to 4 players.",
        pts=["3D board game","2 to 4 players","Ages 8+"]),
   dict(asin="B0793MT3Y6", sh="Space Base Dice Game", name="Space Base Engine-Building Dice Game", age="Ages 14+",
        blurb="A space exploration dice game for 2 to 5 players, about 60 minutes, that blends strategy and luck.",
        pts=["2 to 5 players","About 60 minutes","Ages 14+"]),
  ]),
 dict(slug="fossil-dig-kits-for-kids", checked="2026-12-13", board="Kids Science Experiment Kits",
  title="Fossil Dig Kits for Kids: 5 Dinosaur, Shark Tooth and Amber Digs",
  h1="Fossil Dig Kits for Kids",
  kicker="KIDS SCIENCE KITS", cover_line="Dig like a paleontologist",
  desc="Five fossil dig kits for kids ages 5 to 12: a National Geographic dinosaur fossil dig, a real fossil dig kit, a shark tooth dig with a necklace, an amber bug dig and an ocean fossil dig with real shells.",
  intro="A dig kit turns a block into a paleontology project: kids chip and brush until a fossil, a tooth or a shell appears. These five kits are listed for ages 5 to 12. Some include real specimens and some use replicas, and each listing says which.",
  how=[("Real or replica","Some kits include real fossils and shells, others use replicas. Check the listing if that matters to you."),
       ("Mess","Digging makes dust. Work on a tray or outside, and keep a damp cloth nearby."),
       ("Something to keep","Kits with a book or a necklace give kids something to keep after the dig.")],
  items=[
   dict(asin="B09KT9CSNM", sh="NatGeo Dinosaur Fossil Dig", name="National Geographic Dinosaur Fossil Dig Kit with Dino Book", age="Ages 8 to 12",
        blurb="A dig kit listed with a replica dinosaur tooth fossil, excavation tools and a full-color dino book.",
        pts=["Replica dinosaur tooth","Excavation tools","Full-color dino book"]),
   dict(asin="B0CJZ9RYM7", sh="Real Fossil Dig Kit", name="Real Fossil Dig Kit for Kids", age="Ages 8 to 12",
        blurb="A fossil digging science kit listed with real fossils, for kids ages 8 to 12.",
        pts=["Real fossils","Fossil digging STEM toy","Ages 8 to 12"]),
   dict(asin="B0GKLT6MHN", sh="NatGeo Shark Tooth Dig", name="National Geographic Shark Tooth Fossil Dig Kit and Necklace", age="Kids",
        blurb="A dig kit with replica shark teeth and fossils, excavation tools and a shark tooth necklace to make.",
        pts=["Replica shark teeth","Make a necklace","Excavation tools"]),
   dict(asin="B0BKGRL8JZ", sh="Amber Bug Dig Kit", name="Woumserta Amber Dig Kit with 8 Insect Specimens", age="Ages 5 to 12",
        blurb="A bug-themed dig kit listed with 8 insect specimens for starting a bug collection.",
        pts=["8 insect specimens","Bug collection","Ages 5 to 12"]),
   dict(asin="B0CHFGK87J", sh="Ocean Fossil Dig Kit", name="PIBEX Ocean Fossil Dig Kit, 20+ Real Shells", age="Ages 6 to 12",
        blurb="A sea life excavation kit listed with 20+ real shells and sea snails in a jumbo coral reef brick.",
        pts=["20+ real shells","Jumbo coral reef brick","Ages 6 to 12"]),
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
        day = datetime.date.fromisoformat(g.get("checked", OLD_DEFAULT))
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
<p class="age">Last checked {day.strftime('%B %d, %Y')}. Availability can change.</p>"""
        open(f"{ROOT}/guides/{g['slug']}.html", "w").write(page(g["title"], g["desc"], body, f"/guides/{g['slug']}.html"))
        cards.append(f"""<div class="card"><a href="/guides/{g['slug']}.html"><img src="/img/{g['slug']}.png" alt="{html.escape(g['h1'])}"><div><h3>{html.escape(g['h1'])}</h3><span class="age">{len(g['items'])} picks</span></div></a></div>""")
        # RSS feed for this board
        pub = day.strftime("%a, %d %b %Y 09:00:00 +0000")
        feed = f"""<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/"><channel><title>{NAME} - {html.escape(g['board'])}</title><link>{SITE}/</link><description>{html.escape(g['desc'])}</description>
<item><title>{html.escape(g['title'])}</title><link>{SITE}/guides/{g['slug']}.html</link><guid isPermaLink="true">{SITE}/guides/{g['slug']}.html</guid><pubDate>{pub}</pubDate>
<description>{html.escape(g['desc'])} Updated {day.isoformat()}.</description><enclosure url="{SITE}/img/{g['slug']}.png" type="image/png" length="{os.path.getsize(f"{ROOT}/img/{g['slug']}.png")}"/><media:content url="{SITE}/img/{g['slug']}.png" type="image/png" medium="image" width="1000" height="1500"/></item></channel></rss>"""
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
