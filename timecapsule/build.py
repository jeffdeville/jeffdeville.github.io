#!/usr/bin/env python3
"""Turn each timecapsule/<slug>.yaml into a web page and a plain-text tracklist.

    python3 timecapsule/build.py            rebuild everything
    python3 timecapsule/build.py --check    change nothing; fail if a page is out of date

Needs only Python 3.8 or newer. Nothing to install. See README.md in this folder.
"""
import datetime
import json
import re
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote_plus

HERE = Path(__file__).resolve().parent
MAX_BYTES = 50 * 1000
SLUG = re.compile(r"(\d{4}-\d{2}-\d{2})-[a-z0-9]+(?:-[a-z0-9]+)+")

# (field in the YAML file, button text, small print), in the order shown on the page.
PLAYERS = [
    ("youtube_playlist", "Play on YouTube", "Free, no account needed"),
    ("amazon_music", "Play on Amazon Music", "Needs an Amazon account"),
    ("spotify", "Play on Spotify", "Needs a Spotify account"),
    ("apple_music", "Play on Apple Music", "Needs an Apple Music account"),
]
CAPSULE_FIELDS = ["title", "recipient", "date", "cover", "cover_alt", "note"] + [p[0] for p in PLAYERS] + ["tracks"]
TRACK_FIELDS = ["number", "title", "artist", "album", "year", "father_song", "note"]


class Problem(Exception):
    """A mistake in a YAML file, worded for the person editing it."""


# --- Reading the YAML ---------------------------------------------------------
# These files use a small, fixed part of YAML, read here so the script never
# depends on a library that might not be around in twenty years.

def read_value(raw, where):
    raw = raw.strip()
    if raw.startswith('"'):
        try:
            value, end = json.JSONDecoder().raw_decode(raw)
        except ValueError:
            raise Problem(where + ': check the double quotes around the text. '
                          'A " inside the text must be written \\"')
        rest = raw[end:].strip()
        if rest and not rest.startswith("#"):
            raise Problem(where + ": unexpected text after the closing quote")
        return value
    raw = re.sub(r"(^|\s)#.*$", "", raw).strip()
    if raw in ("true", "false"):
        return raw == "true"
    if re.fullmatch(r"\d+", raw):
        return int(raw)
    if raw == "" or re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
        return raw
    raise Problem(where + ': put double quotes around the text, like "' + raw.replace('"', "") + '"')


def read_yaml(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    data, tracks, target, i = {}, [], None, 0
    while i < len(lines):
        line, where = lines[i], "%s line %d" % (path.name, i + 1)
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if "\t" in line[:len(line) - len(line.lstrip())]:
            raise Problem(where + ": use spaces, not tabs, at the start of the line")
        match = re.fullmatch(r"(  - |    |)([a-z_]+):(?:\s+(.*))?", line)
        if not match:
            raise Problem(where + ": expected something like   title: \"Song name\"   "
                          "(check the spaces at the start)")
        indent, key, raw = match.group(1), match.group(2), match.group(3) or ""
        if indent == "":
            target, allowed = data, CAPSULE_FIELDS
        else:
            if "tracks" not in data:
                raise Problem(where + ": songs must come after the line   tracks:")
            if indent == "  - ":
                target = {"_where": where}
                tracks.append(target)
            elif target is data:
                raise Problem(where + ": each song must start with   - number:")
            allowed = TRACK_FIELDS
        if key not in allowed:
            raise Problem(where + ": unknown field '" + key + "'. Use one of: " + ", ".join(allowed))
        if key in target:
            raise Problem(where + ": '" + key + "' appears twice")
        if target is data and key == "note" and raw.strip() == "|":
            block = []
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith("  ")):
                block.append(lines[i][2:].rstrip())
                i += 1
            target[key] = "\n".join(block).strip()
        elif key == "tracks":
            if raw.strip():
                raise Problem(where + ": nothing should follow   tracks:")
            target[key] = tracks
        else:
            target[key] = read_value(raw, where + " (" + key + ")")
    return data


def load(path):
    slug = path.stem
    match = SLUG.fullmatch(slug)
    if not match:
        raise Problem(path.name + ": the file name must look like 2026-12-25-name-playlist.yaml")
    capsule = read_yaml(path)
    for field in ("title", "recipient", "date"):
        if not isinstance(capsule.get(field), str) or not capsule[field]:
            raise Problem("%s: '%s' is missing" % (path.name, field))
    if capsule["date"] != match.group(1):
        raise Problem(path.name + ": the date must match the date in the file name")
    try:
        capsule["day"] = datetime.date(*map(int, capsule["date"].split("-")))
    except ValueError:
        raise Problem(path.name + ": the date is not a real date")
    for field, _, _ in PLAYERS:
        link = capsule.get(field, "")
        if link and not re.fullmatch(r"https://[^\s\"<>]+", str(link)):
            raise Problem("%s: %s must be a full link starting with https://" % (path.name, field))
    if capsule.get("cover"):
        if not re.fullmatch(r"[a-z0-9-]+\.(jpg|png|webp)", str(capsule["cover"])):
            raise Problem(path.name + ": cover must be a plain picture file name, like cover.jpg")
        if not (HERE / slug / capsule["cover"]).is_file():
            raise Problem("%s: put the cover picture at %s/%s" % (path.name, slug, capsule["cover"]))
        if not capsule.get("cover_alt"):
            raise Problem(path.name + ": cover_alt should describe the cover picture in words")
    if not capsule.get("tracks"):
        raise Problem(path.name + ": there are no songs under   tracks:")
    for expected, track in enumerate(capsule["tracks"], 1):
        where = track["_where"]
        if track.get("number") != expected:
            raise Problem("%s: this song should be number %d (songs count up from 1)" % (where, expected))
        for field in ("title", "artist"):
            if not isinstance(track.get(field), str) or not track[field]:
                raise Problem("%s: song %d needs %s, in double quotes" % (where, expected, field))
        if track.get("year") and not re.fullmatch(r"\d{4}", str(track["year"])):
            raise Problem("%s: song %d has a year that is not four digits" % (where, expected))
        if track.get("father_song", False) not in (True, False):
            raise Problem("%s: father_song must be true or false" % where)
    capsule["slug"] = slug
    return capsule


# --- Writing the page ---------------------------------------------------------

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#f6efe0;color:#2b2118;font:18px/1.45 Georgia,"Times New Roman",serif;-webkit-text-size-adjust:100%}
.tape{height:20px;background:#c8431f;border-bottom:7px solid #e0982b;box-shadow:0 7px 0 #2e6f73}
main{max-width:640px;margin:0 auto;padding:36px 18px 48px}
h1{margin:0;font-size:36px;line-height:1.12}
h2{margin:44px 0 4px;font-size:24px}
p{margin:0 0 14px}
.for{margin:10px 0 0;color:#5d4c3b}
.cover{background:#292116;color:#fdf6e6;border-radius:6px;overflow:hidden;box-shadow:0 8px 24px rgba(43,33,24,.45)}
.cover h1{padding:22px 18px 0;font-size:clamp(33px,9.4vw,60px);line-height:1.05;text-align:center}
.cover .for{margin:8px 0 14px;color:#eccf9a;text-align:center}
.cover .photo{position:relative}
.cover .photo:before{content:"";position:absolute;top:0;left:0;right:0;height:20%;background:linear-gradient(#292116,rgba(41,33,22,0))}
.cover img{display:block;width:100%;height:auto}
.note{margin:24px 0 0;padding:2px 0 2px 18px;border-left:4px solid #e0982b;font-size:20px}
.note p:last-child{margin:0}
.play{margin-top:28px}
.play a{display:block;margin:0 0 12px;padding:16px 20px;border-radius:10px;background:#2f4a4c;color:#fff;font-size:22px;font-weight:bold;text-decoration:none}
.play a.youtube_playlist{background:#b32d10}
.play small{display:block;font-size:16px;font-weight:normal}
.hint{color:#5d4c3b;font-size:17px}
ol{list-style:none;margin:0;padding:0;border-top:1px solid #d5c6aa}
li{border-bottom:1px solid #d5c6aa}
li a{display:block;position:relative;min-height:56px;padding:11px 4px 11px 46px;color:#2b2118;text-decoration:none}
li a:hover b,li a:focus b,.text a{text-decoration:underline}
.n{position:absolute;left:0;top:11px;width:32px;text-align:right;color:#6b5844}
li b{font-size:19px}
li small{display:block;color:#5d4c3b;font-size:16px}
li .tie{margin:7px 0 3px;padding-left:12px;border-left:3px solid #e0982b;color:#2b2118;font-size:17px}
.dad{color:#a3290e;font-size:15px;white-space:nowrap}
.text{margin-top:20px}
.text a{display:inline-block;padding:12px 0;color:#8f240c}
""".strip().replace("\n", "")


def search_link(track):
    return "https://www.youtube.com/results?search_query=" + quote_plus(
        (track["artist"] + " " + track["title"]).replace("\u2019", "'").replace("\u2018", "'"))


def long_date(day):
    return "%s %d, %d" % (day.strftime("%B"), day.day, day.year)


def album_line(track):
    return ", ".join(str(track[f]) for f in ("album", "year") if track.get(f))


def html_page(c):
    new_tab = ' target="_blank" rel="noopener noreferrer"'
    out = [
        "<!DOCTYPE html>", '<html lang="en">', "<head>", '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta name="robots" content="noindex, nofollow">',
        "<title>%s</title>" % escape(c["title"]), "<style>%s</style>" % CSS,
        "</head>", "<body>", '<div class="tape"></div>', "<main>",
    ]
    if c.get("cover"):
        # The picture is laid out like an album cover, with the title across the top.
        out += ['<div class="cover">', "<h1>%s</h1>" % escape(c["title"]),
                '<p class="for">%s</p>' % long_date(c["day"]),
                '<div class="photo"><img src="/timecapsule/%s/%s" alt="%s"></div>'
                % (c["slug"], c["cover"], escape(c["cover_alt"])), "</div>"]
    else:
        out += ["<h1>%s</h1>" % escape(c["title"]),
                '<p class="for">For %s<br>%s</p>' % (escape(c["recipient"]), long_date(c["day"]))]
    if c.get("note"):
        paragraphs = re.split(r"\n\s*\n", c["note"])
        out.append('<div class="note">%s</div>' % "".join(
            "<p>%s</p>" % escape(p).replace("\n", "<br>") for p in paragraphs))
    buttons = ['<a class="%s" href="%s"%s>%s<small>%s</small></a>'
               % (field, escape(c[field]), new_tab, label, small)
               for field, label, small in PLAYERS if c.get(field)]
    if buttons:
        out += ['<div class="play">'] + buttons + ["</div>"]
    out += ["<h2>The songs</h2>",
            '<p class="hint">Tap a song to search for it on YouTube.%s</p>' % (
                ' <span class="dad">&#9733;</span> marks a father song.'
                if any(t.get("father_song") for t in c["tracks"]) else ""),
            "<ol>"]
    for t in c["tracks"]:
        out.append('<li><a href="%s"%s><span class="n">%d</span><b>%s</b>%s<br>%s%s%s</a></li>' % (
            escape(search_link(t)), new_tab, t["number"], escape(t["title"]),
            ' <span class="dad">&#9733; Father song</span>' if t.get("father_song") else "",
            escape(t["artist"]),
            "<small>%s</small>" % escape(album_line(t)) if album_line(t) else "",
            '<small class="tie">%s</small>' % escape(t["note"]) if t.get("note") else ""))
    # The link names the capsule folder, so it works with or without the final slash.
    out += ["</ol>",
            '<p class="text"><a href="/timecapsule/%s/tracklist.txt">Plain text copy of this list</a></p>' % c["slug"],
            "</main>", "</body>", "</html>", ""]
    return "\n".join(out)


def text_page(c):
    out = [c["title"], "For " + c["recipient"], long_date(c["day"]), ""]
    if c.get("note"):
        out += [c["note"], ""]
    links = ["%s: %s" % (label, c[field]) for field, label, _ in PLAYERS if c.get(field)]
    if links:
        out += links + [""]
    for t in c["tracks"]:
        line = "%d. %s - %s" % (t["number"], t["title"], t["artist"])
        if album_line(t):
            line += " (%s)" % album_line(t)
        if t.get("father_song"):
            line += " * father song"
        out.append(line)
        if t.get("note"):
            out.append("   " + t["note"])
    return "\n".join(out) + "\n"


# --- Main ---------------------------------------------------------------------

def main():
    check = sys.argv[1:] == ["--check"]
    if sys.argv[1:] and not check:
        sys.exit(__doc__)
    paths = sorted(HERE.glob("*.yaml"))
    if not paths:
        sys.exit("No .yaml files found in " + str(HERE))
    outputs, warnings = {}, []
    try:
        for path in paths:
            c = load(path)
            page = html_page(c).encode("utf-8")
            if len(page) >= MAX_BYTES:
                raise Problem("%s: the page is %d bytes; keep it under %d" % (path.name, len(page), MAX_BYTES))
            outputs[HERE / c["slug"] / "index.html"] = page
            # The -sig marker makes accents display properly on any host or from a saved copy.
            outputs[HERE / c["slug"] / "tracklist.txt"] = text_page(c).encode("utf-8-sig")
            missing = [f for f in ("note", "youtube_playlist", "amazon_music") if not c.get(f)]
            if missing:
                warnings.append("%s: still empty: %s" % (path.name, ", ".join(missing)))
    except Problem as problem:
        sys.exit("Nothing was changed. Please fix this first:\n  " + str(problem))
    stale = [p for p, body in outputs.items() if not p.exists() or p.read_bytes() != body]
    if check:
        if stale:
            sys.exit("Out of date, run python3 timecapsule/build.py:\n  "
                     + "\n  ".join(str(p.relative_to(HERE)) for p in stale))
        print("All %d capsules are up to date." % len(paths))
    else:
        for p in stale:
            p.parent.mkdir(exist_ok=True)
            p.write_bytes(outputs[p])
            print("wrote " + str(p.relative_to(HERE)))
        print("Done: %d capsules, %d files changed." % (len(paths), len(stale)))
    for warning in warnings:
        print("Note: " + warning)


if __name__ == "__main__":
    main()
