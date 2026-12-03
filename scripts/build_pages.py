#!/usr/bin/env python3
"""Builds index.html and projects/*.html from the project data below.

Project text lives in scripts/projects_data.py. Run:  python3 scripts/build_pages.py
"""
from pathlib import Path
from html import escape
import functools
import re
import subprocess

ROOT = Path(__file__).resolve().parent.parent

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from projects_data import PROJECTS  # noqa: E402

PREFIX = {"home": "", "project": "../"}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def section_list(proj):
    return [(h, slug(h)) for h, body in proj["sections"] if not (body == "DOCS" and not proj["docs"])]


def nav(current, p):
    items = []
    for proj in PROJECTS:
        cur = ' aria-current="page"' if proj["slug"] == current else ""
        items.append(f'<a href="{p}projects/{proj["slug"]}.html"{cur}>{proj["name"]}<span>{proj["dates"]}</span></a>')
    return items


def shell(title, current, p, main):
    items = nav(current, p)
    home_cur = ' aria-current="page"' if current == "home" else ""
    side_items = []
    for proj, i in zip(PROJECTS, items):
        toc = ""
        if proj["slug"] == current:
            links = "".join(f'<li><a href="#{a}">{h}</a></li>' for h, a in section_list(proj))
            toc = f'<ol class="toc" aria-label="Sections of this page">{links}</ol>'
        side_items.append(f"        <li>{i}{toc}</li>")
    side_list = "\n".join(side_items)
    menu_list = "\n".join(f"      {i}" for i in items)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Engineering projects designed, built and tested by Armaan Murthy, 2024–2026.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{p}assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<header class="topbar">
  <a href="{p}index.html">Armaan Murthy</a>
  <details>
    <summary>Projects</summary>
    <nav class="menu" aria-label="Projects">
      <a href="{p}index.html"{home_cur}>Overview<span>All five projects</span></a>
{menu_list}
    </nav>
  </details>
</header>

<div class="shell">
  <aside class="side">
    <div class="who">
      <a href="{p}index.html"{home_cur}>Armaan Murthy</a>
      <p>Hands-on project portfolio</p>
    </div>
    <nav aria-label="Projects">
      <h2>Projects</h2>
      <ol>
{side_list}
      </ol>
    </nav>
    <p class="foot">Every project page opens with a video of the build working.</p>
  </aside>

  <main id="main">
{main}
  </main>
</div>
<script src="{p}assets/js/site.js" defer></script>
</body>
</html>
"""


@functools.lru_cache(maxsize=None)
def aspect(src):
    """Width / height of a media file, so every photo and video is shown whole, never cropped."""
    f = str(ROOT / "assets" / "media" / src)
    if src.endswith(".mp4"):
        out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                              "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout
        w, h = (int(x) for x in out.strip().split(",")[:2])
    else:
        out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", f], capture_output=True, text=True).stdout.split()
        w, h = int(out[-3]), int(out[-1])
    return w / h


def figure(kind, src, cap, cls, p):
    m = f"{p}assets/media/{src}"
    ar = aspect(src)
    if kind == "video":
        poster = m[:-4] + ".jpg"
        body = f'<video src="{m}" poster="{poster}" controls playsinline preload="none" aria-label="{escape(cap)}"></video>'
    else:
        body = f'<button class="zoom" type="button" aria-label="Enlarge photo: {escape(cap)}"><img src="{m}" alt="{escape(cap)}" loading="lazy"></button>'
    return f'<figure style="--ar:{ar:.4f}">{body}<figcaption>{cap}</figcaption></figure>'


def gallery(items, p):
    # Pack items into rows of equal height (a "justified" gallery). A row closes once its
    # combined aspect ratio reaches 1.9; a lone item left at the end joins the row before it.
    rows, cur = [], []
    for it in items:
        cur.append(it)
        if sum(aspect(i[1]) for i in cur) >= 1.9:
            rows.append(cur)
            cur = []
    if cur:
        if rows and sum(aspect(i[1]) for i in rows[-1] + cur) <= 4.3:
            rows[-1] += cur
        else:
            rows.append(cur)
    out = []
    for r in rows:
        total = sum(aspect(i[1]) for i in r)
        figs = "\n".join(figure(*i, p) for i in r)
        out.append(f'<div class="jrow" style="--sum:{total:.4f}">\n{figs}\n</div>')
    return '<div class="gallery">\n' + "\n".join(out) + "\n</div>"


def docs(items, p):
    # Each PDF has an "Open the PDF" link and a collapsed reader made of page images
    # (pdftoppm, in <name>-pages/), which works in every browser including phones.
    out = []
    for title, href, pages, cls in items:
        url = f"{p}assets/docs/{href}"
        page_dir = ROOT / "assets" / "docs" / (href[:-4] + "-pages")
        imgs = "\n".join(
            f'<img src="{p}assets/docs/{href[:-4]}-pages/{f.name}" alt="{escape(title)}, page {n}" loading="lazy">'
            for n, f in enumerate(sorted(page_dir.glob("*.jpg")), 1))
        out.append(f'''<div class="doc">
  <div class="doc-head"><b>{title}</b><span>PDF, {pages}</span><a href="{url}" target="_blank" rel="noopener">Open the PDF</a></div>
  <details>
    <summary>Read it here</summary>
    <div class="pages" tabindex="0" role="region" aria-label="{escape(title)}, scrollable">
{imgs}
    </div>
  </details>
</div>''')
    return "\n".join(out)


def project_page(i, proj):
    p = PREFIX["project"]
    h = proj["hero"]
    silent = " muted data-silent" if h.get("muted") else ""
    silent += " data-autoview" if h.get("autoview") else ""
    hero = (f'<figure class="hero"><video src="{p}assets/media/{h["src"]}" poster="{p}assets/media/{h["poster"]}" '
            f'playsinline controls preload="auto"{silent} aria-label="{escape(h["label"])}"></video></figure>\n'
            f'    <p class="cap">{h["caption"]}</p>')
    facts = "\n".join(f"      <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in proj["facts"])
    jump = "".join(f'<a href="#{a}">{hd}</a>' for hd, a in section_list(proj))
    secs = []
    for heading, body in proj["sections"]:
        if body == "DOCS":
            if not proj["docs"]:
                continue
            body = docs(proj["docs"], p)
        for key in sorted({k for k in proj if k.startswith("gallery_")}, key=len, reverse=True):
            body = body.replace("GALLERY:" + key[8:], gallery(proj[key], p))
        body = body.replace("GALLERY", gallery(proj["gallery"], p)) if "GALLERY" in body else body
        secs.append(f'    <section class="sec" id="{slug(heading)}">\n      <h2>{heading}</h2>\n      <div class="body">{body}</div>\n    </section>')
    prev_link = (f'<a href="{p}projects/{PROJECTS[i-1]["slug"]}.html"><span>Previous project</span><b>{PROJECTS[i-1]["name"]}</b></a>'
                 if i > 0 else f'<a href="{p}index.html"><span>All projects</span><b>Overview</b></a>')
    next_link = (f'<a class="next" href="{p}projects/{PROJECTS[i+1]["slug"]}.html"><span>Next project</span><b>{PROJECTS[i+1]["name"]}</b></a>'
                 if i < len(PROJECTS) - 1 else f'<a class="next" href="{p}index.html"><span>All projects</span><b>Overview</b></a>')
    main = f"""    <header class="p-head" id="top">
      <p class="pos">Project {i+1} of {len(PROJECTS)}</p>
      <h1>{proj["title"]}</h1>
      <p>{proj["summary"]}</p>
    </header>

    <dl class="facts">
{facts}
    </dl>

    <nav class="jump" aria-label="Jump to a section"><span>Jump to</span>{jump}</nav>

    {hero}

{chr(10).join(secs)}

    <nav class="pager" aria-label="Previous and next project">
      {prev_link}
      {next_link}
    </nav>"""
    return shell(f'{proj["name"]} · Armaan Murthy', proj["slug"], p, main)


def home_page():
    p = PREFIX["home"]
    rows = []
    for proj in PROJECTS:
        pos = f' style="object-position:{proj["thumb_pos"]}"' if proj.get("thumb_pos") else ""
        dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in proj["home_facts"])
        rows.append(f"""      <li><a class="row" href="projects/{proj["slug"]}.html">
        <div class="thumb"><img src="assets/media/{proj["thumb"]}" alt="{escape(proj["thumb_alt"])}"{pos}></div>
        <div>
          <h2>{proj["title"]}</h2>
          <p class="what">{proj["one_line"]}</p>
          <dl>{dl}</dl>
          <p class="go">View project</p>
        </div>
      </a></li>""")
    main = f"""    <section class="lead">
      <h1>Five projects I designed, built and tested, 2024–2026</h1>
      <p>Each page opens with the project working, then explains how it works and shows the build. Where I measured results or wrote a report, they are there too.</p>
    </section>

    <ol class="index">
{chr(10).join(rows)}
    </ol>"""
    return shell("Armaan Murthy · Hands-on projects", "home", p, main)


if __name__ == "__main__":
    (ROOT / "projects").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(home_page())
    for i, proj in enumerate(PROJECTS):
        (ROOT / "projects" / f'{proj["slug"]}.html').write_text(project_page(i, proj))
    print("built index.html and", len(PROJECTS), "project pages")
