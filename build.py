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
            "title": "The Great and Glorious Gospel",
            "slug": "the-great-and-glorious-gospel",
            "date": "2026-12-21",
            "date_display": "December 21, 2026",
            "author": "GLCF",
            "category": "1 Timothy Series",
            "image": "static/images/series_1_timothy.webp",
            "spotify": '<iframe data-testid="embed-iframe" style="border-radius:12px" src="https://open.spotify.com/embed/episode/3sbV2XBGxJuaG8D8ensxRW?utm_source=generator&si=0f5d560be7354e12" width="100%" height="352" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>"',
            "audio_url": "https://archive.org/download/the-great-and-glorious-gospel/the-great-and-glorious-gospel.m4a",
            "video_url": "",
            "scripture": "",
            "summary": "",
            "body": "",
    },
    {
        "title": "Salt and Light",
        "slug": "salt-and-light",
        "date": "2026-01-25",
        "date_display": "January 25, 2026",
        "author": "GLCF",
        "category": "Topical",
        "image": "static/images/salt.webp",
        "spotify": "",
        "audio_url": "",
        "video_url": "",
        "scripture": "",
        "summary": "",
        "body": "",
    },
    {
        "title": "The Believers Walk",
        "slug": "the-believers-walk",
        "date": "2025-02-21",
        "date_display": "February 21, 2025",
        "author": "GLCF",
        "category": "",
        "image": "",
        "spotify": "",
        "audio_url": "",
        "video_url": "",
        "scripture": "",
        "summary": "",
        "body": "",
    },
    {
        "title": "Confidence In GOD",
        "slug": "welcome-to-the-family-of-god",
        "date": "2025-02-20",
        "date_display": "February 20, 2025",
        "author": "GLCF",
        "category": "",
        "image": "",
        "spotify": "",
        "audio_url": "",
        "video_url": "",
        "scripture": "",
        "summary": "",
        "body": "",
    },
]


# SET UP
env  = Environment(loader=FileSystemLoader("templates"))

output_dir = Path("docs")
output_dir.mkdir(exist_ok=True)

# Regular page rendering (listen.html page not included here but is rendered separately below)
pages = [
    "index.html",
    "about.html",
    "ministry-groups.html",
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
    html = sermon_template.render(sermon=sermon, related_sermons=SERMONS)

    output_file = output_dir / f"{sermon['slug']}.html"
    output_file.write_text(html, encoding="utf-8")
    print(f"Built {output_file}")