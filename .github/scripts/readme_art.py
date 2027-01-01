#!/usr/bin/env python3
"""The README's two pictures that follow numbers: how many exercises there are, and what they cost in API use.

    python3 readme_art.py [LIBRARY]

Reads LIBRARY/index.json and, when there is one, LIBRARY/data/api-costs.json; writes assets/roadmap-*.svg and
assets/api-costs-*.svg and updates the exercises badge and the two alt texts in README.md. A file is written only when
its contents change. Standard library only. The library runs this from .github/scripts/ (workflow readme.yml); the
generator of the library imports the same file."""
import datetime
import json
import os
import re
import sys

PLANNED = 1324  # exercises of the catalogue: the one place this number is written. goal() adds the requested ones
RED = "#E5484D"
SOFT_RED = "#F59CA0"  # where the bar's gradient starts
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
LOOKS = {"light": {"bg": "#FFF7F0", "ink": "#1F2328", "mute": "#59636E", "track": "#F7ECE3", "edge": "#EADBCF", "rows": "#EFE4DA"},
         "dark": {"bg": "#161B22", "ink": "#F0F6FC", "mute": "#9198A1", "track": "#10151B", "edge": "#2B323B", "rows": "#30363D"}}
BAR_X, BAR_Y, BAR_WIDTH, BAR_HEIGHT = 40, 110, 800, 20
BAR_MIN = BAR_HEIGHT  # the narrowest fill that still has two round ends
MODEL_COLOURS = ["#F07A1E", "#2F7BEA", "#8B5CF6", "#30B36B", "#14937A", "#E64C9A"]


def count(index):
    """Exercises in the current look, which is made per figure; all of them while none is (an entry in an earlier look
    keeps its files but is not counted)."""
    current = [e for e in index["exercises"] if any(f.get("figure") for f in e.get("files", []))]
    return len(current or index["exercises"])


def goal(index):
    """The exercises the library is meant to hold: PLANNED, and one more for each of its exercises that is not in the
    catalogue (one made on request); such an entry says "beyondCatalogue" (export_library.py)."""
    return PLANNED + sum(1 for e in index["exercises"] if e.get("beyondCatalogue"))


def percent(n, total=PLANNED):
    """One decimal below 10 %, whole numbers from there on; 100 only when all are there."""
    if n >= total:
        return "100"
    share = 100 * n / total
    if round(share, 1) < 10:
        return f"{max(round(share, 1), 0.1 if n > 0 else 0):.1f}"
    return str(min(99, max(10, round(share))))


def bar_width(n, total=PLANNED):
    """To scale; only a very small share is widened to BAR_MIN so that it can be seen."""
    return 0 if n <= 0 else max(BAR_MIN, BAR_WIDTH * min(n, total) / total)


def bar_title(n, total=PLANNED):
    return f"{n:,} of {total:,} exercises ({percent(n, total)} %)"


def bar(look, n, total=PLANNED):
    """A slim pill filled from the left, with a dot at its tip that pulses once the bar has filled."""
    title = bar_title(n, total)
    width, half = bar_width(n, total), BAR_HEIGHT / 2
    pill = f'x="{BAR_X}" y="{BAR_Y}" width="{BAR_WIDTH}" height="{BAR_HEIGHT}" rx="{half:g}"'
    fill = ""
    if width:
        tip, middle = BAR_X + width - half, BAR_Y + half
        fill = (f'<g clip-path="url(#clip)"><rect class="fill" x="{BAR_X}" y="{BAR_Y}" width="{width:.1f}" '
                f'height="{BAR_HEIGHT}" rx="{half:g}" fill="url(#red)"/></g>\n'
                f'<g class="tip"><circle class="pulse" cx="{tip:.1f}" cy="{middle:g}" r="22" fill="url(#glow)"/>'
                f'<circle cx="{tip:.1f}" cy="{middle:g}" r="4.5" fill="#FFFFFF"/></g>\n')
    slide, travel = "cubic-bezier(.2,.6,.2,1)", max(width - BAR_HEIGHT, 0)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 170" width="880" height="170" role="img" '
            f'aria-label="{title}">\n<title>{title}</title>\n<style>\n'
            f"text{{font-family:{FONT};font-weight:600;font-variant-numeric:tabular-nums}}\n"
            f'.i{{fill:{look["ink"]}}}.m{{fill:{look["mute"]}}}.b{{font-weight:800}}\n'
            # the end state is the drawing itself: the animations only start it from zero
            f"@keyframes fill{{from{{transform:translateX({-width:.1f}px)}}}}\n"
            f"@keyframes tip{{from{{transform:translateX({-travel:.1f}px)}}}}\n"
            "@keyframes pulse{50%{opacity:.35}}\n"
            f".fill{{animation:fill 2s {slide}}}.tip{{animation:tip 2s {slide}}}"
            ".pulse{animation:pulse 2.4s ease-in-out 2s infinite}\n"
            "@media (prefers-reduced-motion:reduce){*{animation:none!important}}\n</style>\n"
            f'<defs><linearGradient id="red"><stop offset="0" stop-color="{SOFT_RED}"/>'
            f'<stop offset="1" stop-color="{RED}"/></linearGradient>'
            f'<radialGradient id="glow"><stop offset="0" stop-color="{RED}" stop-opacity=".75"/>'
            f'<stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="clip"><rect {pill}/></clipPath></defs>\n'
            f'<rect width="880" height="170" rx="20" fill="{look["bg"]}"/>\n'
            f'<text class="i" x="{BAR_X}" y="83"><tspan class="b" font-size="60">{n:,}</tspan>'
            f'<tspan class="m" font-size="30" dx="12">of {total:,} exercises</tspan></text>\n'
            f'<text class="b" x="840" y="83" font-size="60" text-anchor="end" fill="{RED}">{percent(n, total)} %</text>\n'
            f'<rect x="{BAR_X + .5}" y="{BAR_Y + .5}" width="{BAR_WIDTH - 1}" height="{BAR_HEIGHT - 1}" '
            f'rx="{half - .5:g}" fill="{look["track"]}" stroke="{look["edge"]}"/>\n'
            f"{fill}</svg>\n")


def day(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d:%b %Y}"


def about(usd):
    """An estimate as it is shown: to hundreds, from 10,000 on to thousands."""
    step = 100 if round(usd / 100) * 100 < 10_000 else 1000
    return f"~${round(usd / step) * step:,}"


def cost_title(data):
    estimate = data["estimate"]
    return (f"${data['total']:,.0f} of agent work at API list prices"
            + (f"; still to come, estimated, + {about(estimate)} at list prices" if estimate else "")
            + f" (as of {day(data['date'])})")


def costs(look, data):
    """data: {"date", "total", "estimate", "models": [{"model", "usd"}]}, the contents of data/api-costs.json."""
    ink, mute, track = look["ink"], look["mute"], look["rows"]
    models, total, estimate = data["models"], data["total"], data["estimate"]
    height = 178 + 42 * len(models)
    title = cost_title(data)
    heads = [(40, f"${total:,.0f}", "so far, at API list prices")]
    if estimate:
        heads.append((480, f"+ {about(estimate)}", "still to come, estimated"))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {height}" width="880" height="{height}" role="img" aria-label="{title}">',
           f"<title>{title}</title>",
           f"<style>text{{font-family:{FONT};font-weight:600}}"
           f".i{{fill:{ink}}}.m{{fill:{mute}}}.g{{animation:g 3s ease-in-out infinite}}"
           "@keyframes g{50%{opacity:.6}}@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>",
           f'<rect width="880" height="{height}" rx="20" fill="{look["bg"]}"/>']
    for x, big, line in heads:
        out += [f'<text class="i" x="{x}" y="66" font-size="44" font-weight="800">{big}</text>',
                f'<text class="i" x="{x}" y="96" font-size="18">{line}</text>']
    top = max((m["usd"] for m in models), default=0) or 1
    for i, m in enumerate(models):
        y = 122 + 42 * i
        label = m["model"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        out += [f'<text class="i" x="40" y="{y + 17}" font-size="18">{label}</text>',
                f'<rect x="300" y="{y}" width="420" height="22" rx="11" fill="{track}"/>',
                f'<rect class="g" style="animation-delay:{i * .25:.2f}s" x="300" y="{y}" '
                f'width="{max(22, 420 * m["usd"] / top):.0f}" height="22" rx="11" fill="{MODEL_COLOURS[i % len(MODEL_COLOURS)]}"/>',
                f'<text class="m" x="840" y="{y + 17}" font-size="18" text-anchor="end">${m["usd"]:,.2f}</text>']
    out.append(f'<text class="m" x="840" y="{height - 20}" font-size="24" text-anchor="end">as of {day(data["date"])}</text>')
    return "\n".join(out + ["</svg>"]) + "\n"


def badge(n, total=PLANNED):
    message = f"{n:,} of {total:,}"
    return (f'<img alt="exercises: {message}" src="https://img.shields.io/badge/'
            f'exercises-{message.replace(" ", "%20").replace(",", "%2C")}-555555">')


def write_if_changed(path, text):
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            if f.read() == text:
                return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return True


def draw(library, name, drawing, *values):
    return [f"assets/{name}-{theme}.svg" for theme, look in LOOKS.items()
            if write_if_changed(os.path.join(library, "assets", f"{name}-{theme}.svg"), drawing(look, *values))]


def replace_once(text, pattern, new, what):
    text, found = re.subn(pattern, lambda m: new(m), text)
    if found != 1:
        sys.exit(f"README.md: expected one {what}, found {found}")
    return text


def update(library):
    """Redraws from the library's own files; returns the names of the files that changed."""
    with open(os.path.join(library, "index.json"), encoding="utf-8") as f:
        index = json.load(f)
    n, total = count(index), goal(index)
    changed = draw(library, "roadmap", bar, n, total)
    readme = os.path.join(library, "README.md")
    with open(readme, encoding="utf-8") as f:
        text = f.read()
    text = replace_once(text, r'<img alt="exercises: [^"]*" src="[^"]*">', lambda m: badge(n, total), "exercises badge")
    text = replace_once(text, r'(<img src="assets/roadmap-light\.svg" alt=")[^"]*',
                        lambda m: m.group(1) + bar_title(n, total), "roadmap picture")
    path = os.path.join(library, "data", "api-costs.json")
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        changed += draw(library, "api-costs", costs, data)
        text = replace_once(text, r'(<img src="assets/api-costs-light\.svg" alt=")[^"]*',
                            lambda m: m.group(1) + cost_title(data), "cost picture")
    if write_if_changed(readme, text):
        changed.append("README.md")
    return changed


if __name__ == "__main__":
    changed = update(sys.argv[1] if len(sys.argv) > 1 else ".")
    print("changed: " + ", ".join(changed) if changed else "nothing changed")
