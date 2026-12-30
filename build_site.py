#!/usr/bin/env python3
"""Builds the Hex Bridge Media site. Change the words or lists below, then run:
    python3 build_site.py
Look: site.css. Behaviour: site.js. Pictures: art/ (each saved at several widths)."""
import json
import re
from html import escape as h
from pathlib import Path

HERE = Path(__file__).parent
SITE = "https://hexbridgemedia.co.uk/"
CHANNEL = "https://www.youtube.com/@HexbridgeMedia"

GAMES = [
    dict(slug="dusk-forager", name="Dusk Forager", art="dusk-fight-woods", alt="A fight in the woods in Dusk Forager", play=True, step=320, stage="dusk-sunset",
         kind="Pixel adventure", line="Hunt, forage and fight your way through the valley to get your family back.",
         about=["Slizars and his lizards have taken your family. To reach them you'll need food, a decent bow and the help of the people in Hollin Cross, and there are four enormous beasts in the way.",
                "You calm the animals you fight instead of killing them. It gets properly dark at 8pm, so carry a torch or be home by then. When you've had enough of all that, the Sleeping Fox has pool, darts, ping-pong, table football and bowling."],
         facts=[("Type", "Adventure, one player"), ("Price", "Free"), ("Plays on", "Computer, tablet or phone, in the browser"), ("Controller", "Supported"), ("First load", "About 80 MB"), ("Saving", "Sleep in a bed. Saves stay on your device")],
         keys=[("Arrows or WASD", "Walk"), ("E", "Talk, pick up, open"), ("Space or J", "Dagger"), ("F, L or click", "Bow"), ("Shift or K", "Dash"), ("Q and R", "Drink a health or kindness potion"), ("Tab or I", "Bag, journal and map"), ("Esc", "Pause")],
         keynote="Phones and tablets get on-screen buttons. Turn a phone sideways.",
         shots=[("dusk-fight-woods", "Fighting in the woods"), ("dusk-talk-nell", "Nell welcoming you to the Sleeping Fox"), ("dusk-boss-frost", "A frost stag seen from the watchtower"), ("dusk-hunt", "Hunting from the hide"), ("dusk-fight-orchard", "A fight in the orchard"), ("dusk-tavern", "The games room in the tavern")]),
    dict(slug="rainbow-rooster", name="Rainbow Rooster", art="rooster-g300-6", alt="Rainbow Rooster surrounded by rings of colour while the horde closes in", play=True, step=0, stage="rooster-title-2-5",
         kind="Survival action", line="A man in a chicken hat, a warehouse full of trouble and ten minutes on the clock.",
         about=["In the story, someone has killed the man from MegaMart. Get to the warehouse, talk to the crew, recruit a team, clear the Red Zones and work out who did it.",
                "Classic Shift, on the title screen, is the original game: last ten minutes against the horde, then beat the Horde King. Your weapons fire by themselves, so all you have to do is keep moving."],
         facts=[("Type", "Survival action, one player"), ("Price", "Free"), ("Plays on", "Computer, tablet or phone, in the browser"), ("Classic Shift", "Ten minutes and a boss"), ("First load", "Almost instant")],
         keys=[("Arrows or WASD", "Move"), ("E or Space", "Talk"), ("Tab", "Case file"), ("Shift", "Super jump, in a fight"), ("Space", "Supernova, when the bar is full"), ("Esc", "Pause"), ("M", "Mute")],
         keynote="On a phone, drag anywhere to move.",
         shots=[("rooster-g480-13", "Late in Classic Shift"), ("rooster-qp-20", "A crowd in the warehouse"), ("rooster-qg-24", "The horde coming in"), ("rooster-qhome-5", "The start of the story, at home")]),
    dict(slug="fox-hole", name="Fox Hole", art="fox-poster", alt="Dolores the hen above the Fox, who is wearing a top hat, in the Fox Hole title painting", play=False, stage="fox-art",
         kind="Action roguelite", line="The Fox has taken Pauline. Dolores, a hen, goes down the hole after her.",
         about=["Dolores starts each run with a beak, a pair of wings and a good flap. She picks up the rest on the way down, with help from four hens who tried it before her: Bess, Marjorie, Big Sue and The Other Bess.",
                "There are eight stages and three bosses. Two ferrets called Nip and Tuck come first, then the Badger, then the Fox. A rat runs a shop outside each boss's door and takes payment in corn."],
         facts=[("Type", "Action roguelite, one player"), ("Status", "In development"), ("Runs on", "Mac, for now"), ("Controls", "Keyboard and mouse, or a PS5 controller"), ("Length", "Eight stages, three bosses")],
         shots=[("fox-boss8-paws", "The Fox's room, and the Fox's paw"), ("fox-thorn-strike1", "Dolores in the thorn garden"), ("fox-chapel-special0", "The chapel"), ("fox-boss3-cross", "The yard, home of the first boss"), ("fox-boss6-sweep", "The Badger")]),
    dict(slug="theyre-coming", name="They're Coming", art="coming-home", alt="A lamplit living room in They're Coming, with the curtains still open", play=False, stage="coming-home",
         kind="Survival horror", line="The monsters have come out. Keep your children safe until morning.",
         about=["You're the dad. By day you feed everyone, plant the garden, mend what broke and walk to the neighbours' houses to see what's left in the cupboards. You need to be home before the light goes.",
                "By night you board up the windows and listen. The first one at the window is somebody you know. After that it isn't people. There are ten kinds of monster, and which ones turn up changes as the week goes on."],
         facts=[("Type", "Survival horror, one player"), ("Status", "In development. The title may change"), ("Runs on", "Mac, for now"), ("Story", "Friday night to the Monday after next"), ("Suits", "Teenagers and adults")],
         shots=[("coming-smash", "Something comes through the window"), ("coming-d3-morning-house", "The family on Sunday morning"), ("coming-d3-trip-street", "Out on the street for supplies"), ("coming-d3-morning-garden", "The back garden"), ("coming-d6-trip-shop", "The corner shop, after dark")]),
]
SHORTS = [  # (YouTube id, title, cover), newest first
    ("EiGR6BDPclc", "This Burning Ship Is the Smallest Explosion in This Video", "s015"),
    ("iXeZnbCIB9E", "Stack 20 Giraffes and You Just Reach the Top of This Tree", "s014"),
    ("XppL3-lS2kM", "Acre for Acre, England Gets More Tornadoes Than America", "s013"),
    ("FEMorNFuJ2M", "This Beetle Would Beat a Blue Whale at Tug of War", "s012"),
    ("UItcOajCTIo", "There Are Animals Living on Your Face", "s011"),
    ("KPyKRVhTVwE", "Something Alive Is Bigger Than Paris", "s010"),
    ("Owjz2l_VWRA", "This Bang Burst Eardrums 64 km Away", "s009"),
    ("B_0NlaFUMqM", "Your Dinner Plate Is Wider Than the Deepest Hole on Earth", "s-dinner"),
    ("1Ov7hjZHEUA", "You're Faster Than Any Plane Right Now", "s006"),
    ("T2_wgrx_pmU", "Can GTA 6 Beat the Best-Selling Games of All Time?", "s004"),
    ("nsDCm556mzk", "How Could a T. Rex Lose to an Insect?", "s003"),
]
PANELS = {"s013": "panel-013", "s012": "panel-012", "s010": "panel-010c", "s009": "panel-009"}  # home page stills
CLOSER = [
    ("F15APza-kJ0", "Cells, part 1: with a nucleus, and without", "closer-1"),
    ("Z6sX1bU1AK8", "Cells, part 2: animal and plant", "closer-2"),
    ("3LLY1Ui2a2E", "Cells, part 3: specialised cells", "closer-3"),
]
BOOKS = [
    dict(id="the-neighbours", name="The Neighbours", cover="neighbours-cover", line="An unreasonably interesting guide to the animals of England.", tone="#dcd2bd",
         about=["The fox on your street moved into town in the 1930s. Wild boar were hunted out by the 1600s, then escaped from farms in the 1990s and settled in the Forest of Dean. This is a guide to the animals living around you and how they came to be there.",
                "It covers 44 everyday birds and 43 other animals, with a map for every one, life-size footprints and engravings by Thomas Bewick."],
         facts=[("Pages", "204"), ("For", "Families, ages 8 and up"), ("Formats", "Paperback and hardcover")],
         pages=[("neighbours-p022", "The red fox"), ("neighbours-p052", "The wild boar"), ("neighbours-p109", "Long-tailed tit and robin"), ("neighbours-p190", "Footprints and signs")],
         uk="https://www.amazon.co.uk/dp/B0HS5626T6", us="https://www.amazon.com/dp/B0HS5626T6"),
    dict(id="the-history-of-christmas", name="The History of Christmas", cover="christmas-cover", line="A colouring book about where our Christmas traditions came from.", tone="#c9d8cc",
         about=["There are 23 pictures to colour, each with a short piece of history underneath: why stockings hang by the fire, why Silent Night was first sung to a guitar, and why Sweden builds a goat out of straw.",
                "Six activities follow the pictures."],
         facts=[("Pages", "64"), ("For", "Ages 6 to 10"), ("Format", "Paperback, 8.5 × 11 in")],
         pages=[("christmas-p47", "The Yule goat"), ("christmas-p17", "Hanging stockings"), ("christmas-p29", "Silent Night"), ("christmas-p05", "The first Christmas")],
         uk="https://www.amazon.co.uk/s?k=History+of+Christmas+Coloring+Book+Hextall", us="https://www.amazon.com/s?k=History+of+Christmas+Coloring+Book+Hextall"),
]
QUIZ = [
    ("Right now, you're moving at about 67,000 mph.", True, "That's Earth carrying you round the Sun. Faster than any plane ever built."),
    ("A strawberry is a berry.", False, "To a botanist, a strawberry isn't a berry. A banana is."),
    ("A woodlouse is an insect.", False, "It's a crustacean, a land-living cousin of crabs and lobsters."),
    ("T. rex has the strongest bite ever measured.", False, "Nobody could measure a T. rex, so its 35,000 newton bite is an estimate. The strongest measured bite belongs to a saltwater crocodile, at 16,414."),
    ("An experiment in Oxfordshire got hotter than the middle of the Sun.", True, "The plasma inside JET hit 150 million °C, about ten times hotter than the Sun's core."),
    ("Upset a ladybird and it oozes yellow fluid from its knees.", True, "It tastes bitter, which puts birds off eating the ladybird."),
    ("A peanut is a nut.", False, "It's a legume, a cousin of peas and beans."),
    ("Before 1971 there were 240 pennies in a pound.", True, "Britain went decimal on 15 February 1971. Ask a grandparent how they coped."),
]

LOGO = '''<svg class="mark" viewBox="0 0 100 112" aria-hidden="true"><defs><clipPath id="hx"><path d="M50 4 95 30v52L50 108 5 82V30z"/></clipPath></defs><g clip-path="url(#hx)"><path fill="#1c2350" d="M0 0h100v32H0z"/><path fill="#4b2a70" d="M0 31h100v17H0z"/><path fill="#c5483c" d="M0 47h100v12H0z"/><path fill="#ff6a1a" d="M0 58h100v24H0z"/><circle cx="50" cy="80" r="19" fill="#ffc43c"/><path fill="#0b1026" d="M0 80h100v32H0z"/><path d="M30 88h40M35 95h30M41 102h18" stroke="#ff6a1a" stroke-width="3"/><path d="M0 63Q18 48 27 31 38 74 50 74T73 31Q82 48 100 63" fill="none" stroke="#0b1026" stroke-width="3.4"/><path fill="#f2efe8" stroke="#0b1026" stroke-width="2" d="M23 26h8v58h-8zM69 26h8v58h-8z"/><path stroke="#0b1026" stroke-width="8" d="M0 77h100"/><path stroke="#3ddcff" stroke-width="3.6" d="M0 77h100"/></g><path d="M50 4 95 30v52L50 108 5 82V30z" fill="none" stroke="#ff6a1a" stroke-width="6"/></svg>'''


def pic(name, alt, sizes="100vw", cls="", eager=False):
    ws = sorted(int(re.search(r"-(\d+)\.webp$", p.name)[1]) for p in (HERE / "art").glob(name + "-*.webp") if re.fullmatch(re.escape(name) + r"-\d+\.webp", p.name))
    assert ws, name
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img{f" class={cls!r}" if cls else ""} src="~/art/{name}-{ws[min(1, len(ws)-1)]}.webp" srcset="{", ".join(f"~/art/{name}-{w}.webp {w}w" for w in ws)}" sizes="{sizes}" alt="{h(alt)}" {load} decoding="async">'


def ext(url, text, cls=""):
    return f'<a{f" class={cls!r}" if cls else ""} href="{url}" target="_blank" rel="noopener">{text}</a>'


def page(path, title, desc, body, here=""):
    root = "../" * path.count("/")
    mi = lambda g: f'<li><a href="~/games/{g["slug"]}/">{pic(g["art"], "", "220px")}<b>{h(g["name"])}</b><span>{h(g["kind"])}</span></a></li>'
    cur = lambda k: ' aria-current="page"' if k == here else ""
    out = f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{h(title)}</title>
<meta name="description" content="{h(desc)}"><meta name="theme-color" content="#ffffff"><meta property="og:type" content="website"><meta property="og:site_name" content="Hex Bridge Media"><meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}art/share.jpg"><meta property="og:url" content="{SITE}{path.replace("index.html", "")}"><meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{SITE}{path.replace("index.html", "")}">
<link rel="icon" href="~/art/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="~/img/logo.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&display=swap"><link rel="stylesheet" href="~/site.css"></head><body>
<a class="skip" href="#main">Skip to the page</a>
<header class="nav"><div class="wrap"><a class="brand" href="~/index.html" aria-label="Hex Bridge Media, home">{LOGO}<span>Hex Bridge Media</span></a>
<button class="burger" aria-expanded="false" aria-controls="menu">Menu</button>
<nav class="menu" id="menu" aria-label="Main"><a class="l" href="~/films/"{cur("films")}>Films</a><button class="gbtn{' on' if here == 'games' else ''}" aria-expanded="false" aria-controls="games-menu">Games<svg width="11" height="7" viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg></button>
<div class="drop" id="games-menu" hidden><div class="wrap"><ul>{"".join(mi(g) for g in GAMES)}</ul><p><a href="~/games/">All games</a><a href="~/games/true-or-false/">True or False quiz</a></p></div></div>
<a class="l" href="~/books/"{cur("books")}>Books</a><a class="l" href="~/about/"{cur("about")}>About</a>{ext(CHANNEL, "YouTube", "l yt")}</nav></div></header>
<main id="main">{body}</main>
<footer><div class="wrap"><div class="fb"><a class="brand" href="~/index.html" aria-label="Hex Bridge Media, home">{LOGO}<span>Hex Bridge Media</span></a><p>Animated films, games and illustrated books.</p></div>
<div><h2>Films</h2><ul><li><a href="~/films/#shorts">Shorts</a></li><li><a href="~/films/#closer">Closer</a></li><li>{ext(CHANNEL, "YouTube channel")}</li></ul></div>
<div><h2>Games</h2><ul>{"".join(f'<li><a href="~/games/{g["slug"]}/">{h(g["name"])}</a></li>' for g in GAMES)}<li><a href="~/games/true-or-false/">True or False</a></li></ul></div>
<div><h2>Books</h2><ul>{"".join(f'<li><a href="~/books/#{b["id"]}">{h(b["name"])}</a></li>' for b in BOOKS)}</ul></div>
<div><h2>Studio</h2><ul><li><a href="~/about/">About</a></li><li><a href="~/about/#contact">Contact</a></li><li><a href="~/about/#press">Press kit</a></li></ul></div>
<p class="legal">© 2026 Hex Bridge Media. Games save on your own device. Films play from YouTube in its privacy-enhanced mode.</p></div></footer>
<dialog id="player" aria-label="Film"><button type="button">Close</button></dialog><dialog id="shot" aria-label="Picture"><button type="button" class="x">Close</button><img alt=""><p></p><div><button type="button" class="pv">Previous</button><button type="button" class="nx">Next</button></div></dialog>
<script src="~/site.js"></script></body></html>'''
    f = HERE / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out.replace('"~/', '"' + root).replace("'~/", "'" + root).replace(", ~/", ", " + root))


def head(title, link="", text=""):
    return f'<div class="sh"><h2>{title}</h2>{f"<p>{text}</p>" if text else ""}{link}</div>'


def game_card(g, sizes="(max-width:700px) 92vw, 33vw"):
    act = "Play now" if g["play"] else "In development"
    return f'<a class="card" href="~/games/{g["slug"]}/"><span class="im">{pic(g["art"], g["alt"], sizes)}</span><span class="tt"><b>{h(g["name"])}</b><em{" class=go" if g["play"] else ""}>{act}</em></span><span class="ln">{h(g["line"])}</span></a>'


def video(v, cover, sizes, cls="", clip=""):
    i, t, _ = v
    mv = f'<video class="hv" muted loop playsinline preload="none" data-hover="~/clips/{clip}.mp4" aria-hidden="true"></video>' if clip else ""
    return f'<button type="button" class="vid {cls}" data-yt="{i}" data-title="{h(t)}" aria-label="Play film: {h(t)}"><span class="im">{pic(cover, "", sizes)}{mv}</span><b>{h(t)}</b></button>'


def facts(rows):
    return '<dl class="facts">' + "".join(f"<div><dt>{h(a)}</dt><dd>{h(b)}</dd></div>" for a, b in rows) + "</dl>"


def shots(items, cls=""):
    return f'<div class="shots {cls}">' + "".join(f'<button type="button" data-shot="{h(c)}">{pic(n, c, "(max-width:700px) 92vw, " + ("1328px" if i == 0 and len(items) % 2 and not cls else "650px"))}</button>' for i, (n, c) in enumerate(items)) + "</div>"


D, R, F, T = GAMES
door = lambda href, art, alt, name, line: f'<a href="~/{href}"><span class="im">{pic(art, alt, "(max-width:700px) 92vw, 31vw", eager=True)}</span><div><h2>{name}</h2><p>{line}</p></div></a>'
home_game = lambda g, art, alt: game_card({**g, "art": art, "alt": alt}, "(max-width:700px) 92vw, 48vw")
HOME = f'''<section class="hero wrap"><h1>Hex Bridge Media makes animated films, games and illustrated books.</h1>
<p class="big">The films are free to watch and two of the games are free to play, right here on the site. The books are sold on Amazon.</p></section>
<section class="doors wrap" aria-label="What we make">
{door("films/", "door-films", "The Earth racing through space, with the words: You're faster than any plane right now", "Films", "Short animated films about surprising facts, and a science series.")}
{door("games/", "door-games", "The lamplit family living room in They're Coming", "Games", "Two to play now, two in development. Pictured: They're Coming.")}
{door("books/", "door-books", "An engraving of a pigeon, from the cover of The Neighbours", "Books", "A guide to England's animals, and a Christmas colouring book.")}
</section>
<section class="wrap sec row">{head("Films", '<a class="more" href="~/films/">All films</a>')}
<div class="g4">{"".join(video(v, PANELS[v[2]], "(max-width:700px) 45vw, 24vw", "sq", "hover-" + v[2][1:]) for v in SHORTS if v[2] in PANELS)}</div>
<p class="also">There is also Closer, a longer science series. The first three parts are about cells. <a class="more" href="~/films/#closer">Watch Closer</a></p></section>
<section class="wrap sec row">{head("Games", '<a class="more" href="~/games/">All games</a>')}
<div class="g2">{home_game(D, "dusk-sunset", "A traveller looking towards a cottage at sunset in Dusk Forager")}{home_game(R, "rooster-logo", "The Rainbow Rooster title, with a man in a chicken hat")}{home_game(F, F["art"], F["alt"])}{home_game(T, "coming-window", "Something climbing through the living room window in They're Coming")}</div></section>
<section class="wrap sec row">{head("Books", '<a class="more" href="~/books/">Look inside</a>')}
<div class="g2">{"".join(f'<a class="card bk" href="~/books/#{b["id"]}"><span class="im" style="background:{b["tone"]}">{pic(b["cover"], "Cover of " + b["name"], "(max-width:700px) 40vw, 22vw")}</span><span class="tt"><b>{h(b["name"])}</b></span><span class="ln">{h(b["line"])}</span></a>' for b in BOOKS)}</div>
<p class="scan">Here from the code in the back of a book? Thank you for buying it. The films and games are free, so have a look round.</p></section>'''

GAMES_PAGE = f'''<section class="wrap top"><h1>Games</h1><p class="big">Two are ready to play here, free, with nothing to install. Two more are being built.</p></section>
<section class="wrap sec first">{head("Play now")}<div class="g2">{game_card(D, "(max-width:700px) 92vw, 48vw")}{game_card(R, "(max-width:700px) 92vw, 48vw")}</div>
<a class="quizrow" href="~/games/true-or-false/"><b>True or False</b><span>Eight statements from the films and books. See how many you get.</span><em>Take the quiz</em></a></section>
<section class="wrap sec">{head("In development")}<div class="g2">{game_card(F, "(max-width:700px) 92vw, 48vw")}{game_card(T, "(max-width:700px) 92vw, 48vw")}</div></section>'''


def game_page(g):
    n = GAMES[(GAMES.index(g) + 1) % len(GAMES)]
    intro = f'<div class="gh"><h1>{h(g["name"])}</h1><p class="big">{h(g["line"])}</p></div>'
    if g["play"]:
        top = f'''<section class="wrap gtop">{intro}<div class="stagebox"><div class="stage" data-game="game/index.html" data-step="{g["step"]}" data-title="{h(g["name"])}"><button type="button" class="cover" aria-label="Start {h(g["name"])}">{pic(g["stage"], "", "(max-width:1300px) 100vw, 1280px", eager=True)}<span class="btn">Start the game</span></button><button type="button" class="exit">Exit</button></div></div>
<div class="bar"><p class="sm">Plays right here. Click the game once if the keys don&#x27;t respond.</p><button type="button" class="btn alt" id="full">Play full screen</button></div></section>'''
        side = f'<section class="wrap sec keysec"><h2>Controls</h2><div><dl class="keys">{"".join(f"<div><dt>{h(a)}</dt><dd>{h(b)}</dd></div>" for a, b in g["keys"])}</dl><p class="sm">{h(g["keynote"])}</p></div></section>'
    else:
        top = f'<section class="wrap gtop">{intro}<div class="key">{pic(g["stage"], g["alt"], "(max-width:1300px) 100vw, 1280px", eager=True)}</div></section>'
        side = ""
    return f'''{top}<section class="wrap info"><div><h2>About the game</h2>{"".join(f"<p>{h(p)}</p>" for p in g["about"])}{"" if g["play"] else f"<p>It&#x27;s still being built, so it can&#x27;t be played here yet.</p>"}</div>{facts(g["facts"])}</section>
<section class="wrap sec">{head("Screenshots")}{shots(g["shots"])}</section>{side}
<section class="next"><a class="wrap" href="~/games/{n["slug"]}/"><span><small>Next game</small><b>{h(n["name"])}</b><i>{h(n["line"])}</i></span>{pic(n["art"], "", "(max-width:700px) 92vw, 560px")}</a></section>'''


v0 = next(v for v in SHORTS if v[2] == "s014")  # the big film at the top
FILMS = f'''<section class="wrap top"><h1>Films</h1><p class="big">Two series, both drawn and animated in code. Press any picture to watch it here.</p></section>
<section class="dark"><div class="wrap sec" id="shorts"><div class="lead"><button type="button" class="vid" data-yt="{v0[0]}" data-title="{h(v0[1])}" aria-label="Play film: {h(v0[1])}"><span class="im">{pic("giraffe", "", "(max-width:800px) 80vw, 400px", eager=True)}<video muted loop playsinline preload="none" data-src="~/clips/giraffes.mp4" aria-hidden="true"></video></span></button>
<div><h2>Shorts</h2><p class="big">Each film takes a claim that sounds wrong and checks it.</p><h3>{h(v0[1])}</h3><p>This one stacks giraffes up the side of the tallest known tree until they reach the top.</p><p class="acts"><button type="button" class="btn" data-yt="{v0[0]}" data-title="{h(v0[1])}">Watch it</button>{ext(CHANNEL, "Subscribe on YouTube", "btn alt")}</p></div></div>
<div class="g5">{"".join(video(v, v[2], "(max-width:700px) 45vw, 19vw", "tall") for v in SHORTS if v != v0)}</div></div></section>
<section class="wrap sec" id="closer">{head("Closer", "", "A science series for anyone studying it, or anyone who wishes they&#x27;d listened. Each part begins with something you can see and zooms in from there.")}<div class="g3">{"".join(video(v, v[2], "(max-width:700px) 92vw, 33vw", "w") for v in CLOSER)}</div></section>'''

BOOKS_PAGE = '<section class="wrap top"><h1>Books</h1><p class="big">Two illustrated books, both sold on Amazon.</p></section>' + "".join(f'''<section class="book" id="{b["id"]}"><div class="wrap"><div class="bc" style="background:{b["tone"]}">{pic(b["cover"], "Cover of " + b["name"], "(max-width:800px) 70vw, 420px", eager=i == 0)}</div><div class="bt"><h2>{h(b["name"])}</h2><p class="big">{h(b["line"])}</p>{"".join(f"<p>{h(p)}</p>" for p in b["about"])}{facts(b["facts"])}<p class="acts">{ext(b["uk"], "Buy on Amazon UK", "btn")}{ext(b["us"], "Amazon US", "btn alt")}</p></div>
<h3>Inside the book</h3>{shots(b["pages"], "pp")}</div></section>''' for i, b in enumerate(BOOKS))

ABOUT = f'''<section class="wrap top"><h1>About the studio</h1><p class="big">Hex Bridge Media is the independent studio of Samuel J Hextall. It makes games, animated films and illustrated books.</p></section>
<section class="wrap"><div class="ab">{pic("fox-poster", "Dolores the hen and the Fox, from the Fox Hole title painting", "(max-width:700px) 92vw, 62vw", eager=True)}{pic("panel-012", "A dung beetle and a blue whale, from one of the Shorts", "(max-width:700px) 92vw, 34vw", eager=True)}</div></section>
<section class="wrap sec made">{head("How the work is made")}<div class="g3"><div><h3>Games</h3><p>Dusk Forager, Fox Hole and They&#x27;re Coming are built in Godot. Rainbow Rooster is written from scratch for the browser.</p><a class="more" href="~/games/">See the games</a></div><div><h3>Films</h3><p>The films are drawn in code, one frame at a time, with some shots modelled in 3-D in Blender. Facts are checked against two sources before they go in.</p><a class="more" href="~/films/">See the films</a></div><div><h3>Books</h3><p>The Neighbours pairs new writing with engravings Thomas Bewick made more than two hundred years ago. The pictures in the Christmas book are new.</p><a class="more" href="~/books/">See the books</a></div></div></section>
<section class="dark"><div class="wrap sec two"><div id="contact"><h2>Contact</h2><p>The quickest way to reach the studio is a comment on the YouTube channel, whether it&#x27;s about a game, a film or a book. If something breaks in a game, say what you were playing it on.</p><p class="acts">{ext(CHANNEL, "Go to the channel", "btn")}</p></div>
<div id="press"><h2>Press kit</h2><p>Logos, screenshots from all four games and both book covers at full size, in one download. You&#x27;re welcome to use them when writing about the work.</p><p class="acts"><a class="btn alt" href="~/art/hex-bridge-media-press-kit.zip" download>Download (15 MB)</a></p></div></div></section>'''

QUIZ_PAGE = f'''<section class="wrap top"><h1>True or False</h1><p class="big">Eight statements from the films and books. Some of them are lying.</p></section><section class="dark"><div class="wrap sec qz"><div id="q" aria-live="polite"></div><noscript>The quiz needs JavaScript.</noscript></div></section><script type="application/json" id="qdata">{json.dumps(QUIZ, ensure_ascii=False)}</script>'''

(HERE / "art/mark.svg").write_text(LOGO.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" '))
page("index.html", "Hex Bridge Media", "Hex Bridge Media makes animated films, games and illustrated books. Watch the films and play the games free.", HOME)
page("games/index.html", "Games by Hex Bridge Media", "Play Dusk Forager and Rainbow Rooster free in your browser, and see what's in development.", GAMES_PAGE, "games")
for g in GAMES:
    page(f"games/{g['slug']}/index.html", f"{g['name']} by Hex Bridge Media", g["line"] + (" Free in your browser." if g["play"] else ""), game_page(g), "games")
page("games/true-or-false/index.html", "True or False by Hex Bridge Media", "Eight statements from the films and books. How many can you get right?", QUIZ_PAGE, "games")
page("films/index.html", "Films by Hex Bridge Media", "Animated Shorts about facts that sound made up, and Closer, a science series.", FILMS, "films")
page("books/index.html", "Books by Hex Bridge Media", "The Neighbours, a guide to the animals of England, and The History of Christmas, a colouring book.", BOOKS_PAGE, "books")
page("about/index.html", "About Hex Bridge Media", "The independent studio behind Dusk Forager, Fox Hole, the Hex Bridge Media films and The Neighbours.", ABOUT, "about")
(HERE / "404.html").write_text((HERE / "about/index.html").read_text().split('<main id="main">')[0].replace('"../', '"/').replace(", ../", ", /").replace("About Hex Bridge Media", "Page not found") + '<main id="main"><section class="wrap top"><h1>That page isn&#x27;t here</h1><p class="big">It may have moved when the site was rebuilt.</p><p class="acts"><a class="btn" href="/">Go to the home page</a></p></section></main><script src="/site.js"></script></body></html>')
print("built")
