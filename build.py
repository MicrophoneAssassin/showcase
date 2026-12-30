"""Writes index.html. Edit PROJECTS, then run: python3 build.py"""
from html import escape
from pathlib import Path

OWNER = "MicrophoneAssassin"
# repo, title, group, description, image path in repo (or None), has a download
PROJECTS = [
    ("OneMoreEpisode", "One More Episode", "Windows apps", "A lightweight media center for your own movie and TV files. It tracks what you've watched and where you left off; VLC does the playing.", "docs/screenshots/movies.png", True),
    ("Heft", "Heft", "Windows apps", "A fast, ad-free disk space analyzer. It shows what's filling a drive as a folder list beside a color-coded map.", "docs/images/folders.png", True),
    ("TouchThatDial", "Touch That Dial", "Windows apps", "A tray app that turns a volume knob into a Game/Chat mix crossfader.", "assets/banner.png", True),
    ("FourOnTheFloor", "Four on the Floor", "Windows apps", "An instant-on house music groovebox. Play it from a MIDI pad controller, keyboard, mouse or phone.", "docs/banner.png", True),
    ("to-dune-list", "To-Dune List", "Windows apps", "A checklist and notepad that floats over Dune: Awakening, solo or shared with friends.", "docs/banner.png", True),
    ("bobquest", "Bobquest", "Game mods", "A Minecraft 1.21.1 RPG mod: skills, perk trees, towns, dungeons and exploration for a small server.", "docs/banner.webp", True),
    ("GreasyBoys", "Greasy Boys", "Game mods", "Four trailer-park characters for Slay the Spire 2, built for co-op.", "docs/cards_ricky.png", True),
    ("Chevron-9", "Chevron 9", "Game mods", "A Stargate-themed Minecraft 1.21.1 mod: run missions from the SGC and dial alien worlds.", None, False),
    ("TallTales", "TallTales", "Game mods", "Townsfolk in Bobquest who talk back. In progress.", None, False),
    ("LogNet", "LogNet", "Hardware", "An offline arcade and camp hub on an ESP32-S3. It runs its own Wi-Fi and phones play in the browser.", "docs/screenshots/arcade.jpg", False),
]

def card(repo, title, group, text, image, download):
    url = f"https://github.com/{OWNER}/{repo}"
    pic = (f'<img src="https://raw.githubusercontent.com/{OWNER}/{repo}/main/{image}" alt="{escape(title)}" loading="lazy">'
           if image else f'<span>{escape(title)}</span>')
    links = f'<a class="main" href="{url}/releases/latest">Download</a>' if download else ""
    links += f'<a href="{url}">View on GitHub</a>'
    return f'<article><a class="pic" href="{url}">{pic}</a><h3>{escape(title)}</h3><p>{escape(text)}</p><nav>{links}</nav></article>'

sections = "".join(
    f'<h2>{g}</h2><div class="grid">' + "".join(card(*p) for p in PROJECTS if p[2] == g) + "</div>"
    for g in dict.fromkeys(p[2] for p in PROJECTS))

Path(__file__).with_name("index.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Things we've built</title>
<style>
:root {{ color-scheme: light dark; --bg:#f6f5f2; --card:#fff; --ink:#1d1d1f; --mute:#62626a; --line:#e2e0da; --accent:#3457d5; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#141416; --card:#1e1e22; --ink:#eee; --mute:#a5a5ad; --line:#303036; --accent:#8aa2ff; }} }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.5 system-ui,sans-serif; }}
main {{ max-width:1100px; margin:0 auto; padding:40px 20px; }}
h1 {{ margin:0; font-size:2rem; }}
h2 {{ margin:40px 0 16px; font-size:1.25rem; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(300px,1fr)); gap:20px; }}
article {{ display:flex; flex-direction:column; background:var(--card); border:1px solid var(--line); border-radius:12px; overflow:hidden; }}
.pic {{ display:flex; align-items:center; justify-content:center; aspect-ratio:16/9; background:#101014; color:#eee; font-size:1.4rem; font-weight:600; text-decoration:none; }}
.pic img {{ width:100%; height:100%; object-fit:contain; }}
h3 {{ margin:14px 16px 0; font-size:1.05rem; }}
p {{ margin:6px 16px 14px; color:var(--mute); }}
nav {{ display:flex; gap:10px; margin:auto 16px 16px; }}
nav a {{ padding:6px 12px; border:1px solid var(--line); border-radius:8px; color:var(--accent); text-decoration:none; font-size:.9rem; }}
nav a.main {{ background:var(--accent); border-color:var(--accent); color:var(--bg); }}
footer {{ margin-top:40px; color:var(--mute); font-size:.85rem; }}
</style>
</head>
<body>
<main>
<h1>Things we've built</h1>
{sections}
<footer>Game mods are unofficial fan projects, not affiliated with or endorsed by the owners of the games or shows.</footer>
</main>
</body>
</html>
""", encoding="utf-8")
