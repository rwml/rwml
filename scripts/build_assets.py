import io
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PORTFOLIO = ROOT.parent / "portfolio"
IMGS = (PORTFOLIO / "src/assets/imgs").as_uri()
CROW = (ROOT / "scripts/crow.png").as_uri()
FONTS = (PORTFOLIO / "node_modules/@fontsource-variable").as_uri()

CSS = f"""
@font-face {{ font-family: Raleway; font-weight: 100 900; src: url({FONTS}/raleway/files/raleway-latin-wght-normal.woff2); }}
@font-face {{ font-family: Lexend; font-weight: 100 900; src: url({FONTS}/lexend-deca/files/lexend-deca-latin-wght-normal.woff2); }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ background: transparent; font-family: Lexend; color: hsl(210 20% 95%); }}
#root {{ background: hsl(200 28% 13%); border: 2px solid hsl(200 20% 28%); border-radius: 24px; overflow: hidden; }}
h1, h2 {{ font-family: Raleway; font-weight: 700; font-feature-settings: "lnum"; letter-spacing: -.01em; }}
p {{ color: hsl(205 16% 78%); line-height: 1.45; }}
.accent {{ color: hsl(199 90% 55%); }}
.shot {{ display: block; object-fit: cover; }}

.card .shot {{ width: 100%; height: 460px; border-bottom: 2px solid hsl(200 20% 28%); }}
.card .text {{ padding: 30px 34px 32px; height: 290px; display: flex; flex-direction: column; }}
.card h2 {{ font-size: 44px; }}
.card p {{ font-size: 28px; margin-top: 10px; }}
.stack {{ margin-top: auto; font-size: 25px; font-weight: 500; color: hsl(199 90% 62%); }}

.wide {{ display: flex; height: 600px; }}
.wide .shot {{ width: 1066px; height: 100%; object-position: left; border-right: 2px solid hsl(200 20% 28%); }}
.wide .text {{ flex: 1; padding: 48px 44px; display: flex; flex-direction: column; }}
.wide h2 {{ font-size: 50px; line-height: 1.12; }}
.wide p {{ font-size: 29px; margin-top: 22px; }}
.wide .stack {{ font-size: 27px; line-height: 1.5; }}

.banner {{ position: relative; height: 520px; }}
.banner .text {{ position: absolute; left: 72px; top: 70px; bottom: 0; width: 720px; display: flex; flex-direction: column; justify-content: center; }}
.banner h1 {{ font-size: 150px; line-height: 1; }}
.banner p {{ font-size: 36px; margin-top: 28px; }}
.perch {{ position: relative; display: inline-block; isolation: isolate; }}
.crow {{ position: absolute; height: .9em; left: 50%; bottom: calc(100% - .21em); z-index: -1; transform: translateX(-55%); }}
.banner .shot {{ position: absolute; border-radius: 14px; border: 2px solid hsl(200 20% 34%); width: 620px; height: 349px; }}
.banner .a {{ left: 850px; top: -70px; }}
.banner .b {{ left: 1110px; top: 125px; }}
.banner .c {{ left: 810px; top: 310px; }}
.banner.narrow {{ height: 650px; }}
.banner.narrow .text {{ left: 48px; top: 130px; bottom: auto; width: 700px; }}
.banner.narrow h1 {{ font-size: 130px; }}
.banner.narrow p {{ font-size: 36px; margin-top: 20px; }}
.banner.narrow .shot {{ width: 480px; height: 270px; }}
.banner.narrow .a {{ left: -50px; top: 480px; }}
.banner.narrow .b {{ left: 390px; top: 435px; }}
.banner.narrow .c {{ display: none; }}

.skills {{ padding: 44px 52px; display: grid; gap: 28px; }}
.row {{ display: grid; grid-template-columns: 250px 1fr; align-items: center; }}
.row h2 {{ font-size: 32px; }}
.items {{ display: flex; flex-wrap: wrap; gap: 14px; }}
.item {{ font-size: 27px; padding: 10px 22px; border-radius: 10px; background: hsl(200 25% 20%); border: 2px solid hsl(200 20% 30%); white-space: nowrap; }}
.skills.narrow {{ padding: 40px; }}
.skills.narrow .row {{ grid-template-columns: 1fr; gap: 16px; }}
.skills.narrow h2 {{ font-size: 40px; }}
.skills.narrow .item {{ font-size: 34px; }}

#root.title {{ background: none; border: 0; border-radius: 0; width: 460px; padding: 10px 40px 24px 28px; }}
.title div {{ background: hsl(200 28% 13%); border: 5px solid hsl(210 20% 95%); box-shadow: 12px 12px 0 hsl(199 90% 48%); transform: skewX(-10deg); padding: 20px 0 24px; text-align: center; }}
.title h2 {{ transform: skewX(10deg); font-size: 64px; font-weight: 800; line-height: 1; }}
"""

SKILLS = {
    "Languages": ["Python", "JavaScript", "PHP", "SQL"],
    "Databases": ["PostgreSQL", "Oracle", "MySQL", "SQLite", "DBeaver", "DataGrip"],
    "Data & BI": ["Power BI", "Superset", "PowerAMC"],
    "Web": ["HTML5", "CSS3", "React", "Symfony", "Flask"],
    "DevOps": ["Git", "Docker", "Linux", "Nginx", "Proxmox", "Cloudflare"],
    "AI": ["Gemini", "Claude", "ChatGPT"],
    "Editors": ["VS Code", "Cursor", "PyCharm", "PhpStorm", "WebStorm", "Antigravity"],
}

MOONWALKER = (
    "moonwalker1.webp", "top", "Moonwalker",
    "Tracks my Michael Jackson listening on Spotify and turns it into dashboards.",
    "Python, Flask, PostgreSQL, Chart.js",
)

CARDS = {
    "marvel": ("marveltracker1.webp", "top", "Marvel Tracker", "Watch the whole MCU in chronological order, with progress synced between viewers.", "Python, Flask, PostgreSQL, PWA"),
    "reston": ("reston.png", "top", "Resto'N", "Bookings, menus and orders for restaurants. University team project.", "PHP, Symfony, Doctrine, MySQL"),
    "apero": ("ac2.jpg", "top", "Apéro Clock", "Finds where in the world it is time for a drink, and estimates blood alcohol level.", "JavaScript, Leaflet, Chart.js"),
    "casabot": ("casabot2.png", "50% 78%", "CasaBot", "Discord bot that follows Spanish Royal House news, photos and live streams.", "Python, discord.py, BeautifulSoup"),
    "authgate": ("authgate3.webp", "top", "AuthGate", "Single sign-on portal for my self-hosted services, with TOTP and per-site access rules.", "Node.js, SQLite, Docker, Nginx"),
    "planning": ("planning1.webp", "top", "Shared planning", "Installable app to plan outings with friends: dates, votes, photos and expenses.", "React, TypeScript, PostgreSQL"),
}


def shot(name, position="top", cls=""):
    return f'<img class="shot {cls}" src="{IMGS}/{name}" style="object-position:{position}">'


def project(cls, image, position, title, text, stack):
    return f'<div id="root" class="{cls}">{shot(image, position)}<div class="text"><h2>{title}</h2><p>{text}</p><div class="stack">{stack}</div></div></div>'


def banner(cls):
    return (
        f'<div id="root" class="banner {cls}">'
        + shot("marveltracker1.webp", cls="a") + shot("moonwalker1.webp", cls="b") + shot("ac2.jpg", cls="c")
        + '<div class="text"><h1>r<span class="accent">wm<span class="perch">l<img class="crow" src="' + CROW + '"></span></span></h1><p>Web apps, data and bots</p></div></div>'
    )


def skills(cls):
    rows = "".join(
        f'<div class="row"><h2>{title}</h2><div class="items">'
        + "".join(f'<div class="item">{name}</div>' for name in items)
        + "</div></div>"
        for title, items in SKILLS.items()
    )
    return f'<div id="root" class="skills {cls}">{rows}</div>'


PAGES = {
    **{f"title-{name.lower()}": (460, f'<div id="root" class="title"><div><h2>{name}</h2></div></div>') for name in ("Skills", "Projects", "Stats")},
    "banner": (1640, banner("")),
    "banner-narrow": (820, banner("narrow")),
    "skills": (1640, skills("")),
    "skills-narrow": (820, skills("narrow")),
    "moonwalker": (1640, project("wide", *MOONWALKER)),
    "moonwalker-narrow": (820, project("card", *MOONWALKER)),
    **{name: (820, project("card", *data)) for name, data in CARDS.items()},
}

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page()
    source = ROOT / "assets/.source.html"
    for name, (width, html) in PAGES.items():
        source.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{html}')
        page.set_viewport_size({"width": width, "height": 900})
        page.goto(source.as_uri())
        page.evaluate("document.fonts.ready")
        broken = page.evaluate("[...document.images].filter(i => !i.naturalWidth).map(i => i.src)")
        clipped = page.evaluate("[...document.querySelectorAll('.text, .item')].filter(e => e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1).map(e => e.innerText)")
        assert not broken and not clipped, (name, broken, clipped)
        png = page.locator("#root").screenshot(omit_background=True)
        Image.open(io.BytesIO(png)).save(ROOT / f"assets/{name}.webp", quality=88, method=6)
    source.unlink()
    browser.close()
