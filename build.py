from jinja2 import Environment, FileSystemLoader
from pathlib import Path
import shutil


# DATA
# ---------------------------------------------------------------------------
# Sermons: add a new dict here for each new sermon.
# "slug" becomes the filename.
# NOTE: Sermon slugs must not match an existing page name (index, about, listen,
# ministry-groups, events, contact), or the sermon will overwrite that page.
# Newest first, so the related-sermons sidebar shows recent messages.
# Leave a field as "" (or delete it) and that part of the page is hidden.
# ---------------------------------------------------------------------------

SERMONS = [
    {
        "title": "Fight the Good Fight of Faith",
        "slug": "fight-the-good-fight-of-faith",
        "date": "2026-12-29",
        "date_display": "December 29, 2026",
        "author": "Pastor Dennis Lewis",
        "category": "1 Timothy Series",
        "image": "static/images/fight.webp",
        "spotify": '<iframe data-testid="embed-iframe" style="border-radius:12px" src="https://open.spotify.com/embed/episode/67T0SE5WOzzzVbYVGjHSmY?utm_source=generator&si=0e9c8c5c86bf4460" width="100%" height="352" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>',
        "audio_url": "",
        "video_url": "",
        "scripture": "1 Timothy 6:12-16",
        "summary": "",
        "body": "",
    },
    {
        "title": "A Witness of God at Work",
        "slug": "a-witness-of-god-at-work",
        "date": "2026-12-29",
        "date_display": "December 29, 2026",
        "author": "Pastor Dennis Lewis",
        "category": "1 Timothy Series",
        "image": "static/images/lightning.webp",
        "spotify": '<iframe data-testid="embed-iframe" style="border-radius:12px" src="https://open.spotify.com/embed/episode/3MppzxSZ1dhPcngv3VnpgZ?utm_source=generator&si=68704f36bcc843fe" width="100%" height="352" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>',
        "audio_url": "",
        "video_url": "",
        "scripture": "1 Timothy 6:1-2",
        "summary": "",
        "body": "",
    },
    {
        "title": "Care for Elders",
        "slug": "care-for-elders",
        "date": "2026-12-29",
        "date_display": "December 29, 2026",
        "author": "Pastor Dennis Lewis",
        "category": "1 Timothy Series",
        "image": "static/images/elders.webp",
        "spotify": '<iframe data-testid="embed-iframe" style="border-radius:12px" src="https://open.spotify.com/embed/episode/1FvCrAnOUEaDKlkQamuc5U?utm_source=generator&si=1a5cfbcbcd5c46ba" width="100%" height="352" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>',
        "audio_url": "",
        "video_url": "",
        "scripture": "1 Timothy 5:17-25",
        "summary": "",
        "body": "",
    }
]


# SET UP
env  = Environment(loader=FileSystemLoader("templates"))

output_dir = Path("docs")
output_dir.mkdir(exist_ok=True)

# Regular page rendering (listen.html page not included here but is rendered separately below)
pages = [
    "index.html",
    "about.html",
    "missions.html",
    "events.html",
    "contact.html"
]

for page in pages:
    template = env.get_template(page)

    html = template.render()

    output_file = output_dir / page
    output_file.write_text(html, encoding="utf-8")

    print(f"Built {output_file}")


# Rendering for the Listen page
listen_template = env.get_template("listen.html")

html = listen_template.render(sermons=SERMONS)

output_file = output_dir / "listen.html"
output_file.write_text(html, encoding="utf-8")
print(f"Built {output_file}")


# Rendering for individual sermon pages
sermon_template = env.get_template("base-sermon.html")

for sermon in SERMONS:
    html = sermon_template.render(sermon=sermon, other_sermons=SERMONS)

    output_file = output_dir / f"{sermon['slug']}.html"
    output_file.write_text(html, encoding="utf-8")
    print(f"Built {output_file}")