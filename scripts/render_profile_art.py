"""Draw the four animated project illustrations using the marquee's licensed Geist subsets."""

import math
import re
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "readme"
PALETTES = {
    "light": ("#1f2328", "#49535d", "#b7bdc4", "#d1d9e0"),
    "dark": ("#f0f6fc", "#aeb8c2", "#616a74", "#3d444d"),
}

STYLE = """
text { fill:var(--ink); font-family:Geist,Arial,sans-serif }
.caption { fill:var(--muted); font:17px 'Geist Mono',monospace }
.kicker { fill:var(--muted); font:15px 'Geist Mono',monospace; letter-spacing:1.8px }
.wire,.fine,.trace,.bar { fill:none; stroke-linecap:round; stroke-linejoin:round }
.wire { stroke:var(--ink); stroke-width:2 }
.fine { stroke:var(--line); stroke-width:1.3 }
.trace { stroke:var(--ink); stroke-width:3; stroke-dasharray:8 92; animation:flow 5s linear infinite }
.beat { transform-box:fill-box; transform-origin:center; animation:listen 1.7s ease-in-out infinite alternate }
.cursor { animation:edit 4s ease-in-out infinite }
.sheet { animation:file 4s ease-in-out infinite }
@keyframes flow { to { stroke-dashoffset:-100 } }
@keyframes listen { to { transform:scaleY(.36) } }
@keyframes edit { 0%,15% {transform:translateX(0)} 70%,100% {transform:translateX(28px)} }
@keyframes file { 0%,100% {transform:translate(0,0)} 50% {transform:translate(-4px,-4px)} }
@media(prefers-reduced-motion:reduce) { * {animation:none!important} }
"""


def line(d, style="wire", extra=""):
    return f'<path d="{d}" class="{style}" {extra}/>'


def signal(d):
    return line(d, "fine") + line(d, "trace", 'pathLength="100"')


def clinic():
    lanes = [signal("M4 44H27Q33 44 41 32T55 20H94"),
             line("M29 44h65 M29 44q8 0 15 12t16 12h34", "fine")]
    for x in (4, 95):
        for y in ([44] if x == 4 else [20, 44, 68]):
            lanes.append(f'<circle cx="{x}" cy="{y}" r="4" fill="var(--ink)"/>')
    return ''.join(lanes)


def exocortex():
    routes = signal("M15 58C34 16 101 8 92 44S26 79 15 58Z")
    sheets = (line("M25 46l25 -12 24 12 -25 13z")
              + line("M25 52l24 13 25 -13 M25 58l24 13 25 -13", "fine"))
    return routes + f'<g class="sheet">{sheets}</g>'


def mockmate():
    bars = []
    for i in range(19):
        height = 4 + abs(math.sin(i * 1.31)) * (12 + 17 * math.sin(i * math.pi / 18))
        x = 7 + 4.8 * i
        bars.append(line(f"M{x:.1f} {44-height:.1f}v{2*height:.1f}", "wire beat",
                         f'style="animation-delay:-{i*.19:.2f}s"'))
    return ''.join(bars)


def promptpilot():
    paper = line("M5 18h86v54H5z", "fine")
    text = line("M15 32h50 M15 42h63 M15 54h19")
    return paper + text + line("M38 50v9", "wire cursor")


PROJECTS = [
    ("Clinic system", "From mock to real API", clinic),
    ("Exocortex", "A local-first assistant", exocortex),
    ("MockMate Gemma", "Offline interview coaching", mockmate),
    ("PromptPilot", "Review before sending", promptpilot),
]


def draw(theme, palette):
    ink, muted, line_color, hair = palette
    fonts = re.findall(r"@font-face \{[^}]+\}", (ASSETS / "stack-marquee-light.svg").read_text())
    variables = f":root{{--ink:{ink};--muted:{muted};--line:{line_color};--hair:{hair}}}"
    cells = []
    for index, (name, caption, icon) in enumerate(PROJECTS):
        x, y = 18 + (index % 2) * 396, 66 + (index // 2) * 106
        cells.append(f'<g transform="translate({x} {y})">\n'
                     f'<g transform="translate(0 -7)">{icon()}</g>\n'
                     f'<text x="115" y="32" font-size="31" letter-spacing="-1.3">{escape(name)}</text>\n'
                     f'<text x="115" y="59" class="caption">{escape(caption)}</text>\n</g>')
    art = (f'<svg xmlns="http://www.w3.org/2000/svg" width="810" height="270" viewBox="0 0 810 270" '
           'role="img" aria-labelledby="title">\n<title id="title">Right now. Clinic system, Exocortex, '
           'MockMate Gemma and PromptPilot.</title>\n<style>\n' + '\n'.join(fonts)
           + '\n' + variables + STYLE + '</style>\n'
           + '<text x="18" y="35" class="kicker">RIGHT NOW</text>\n'
           + line("M18 51H792M18 156H792M405 65v76M405 170v76", "fine", 'style="stroke:var(--hair)"')
           + '\n' + '\n'.join(cells) + '\n</svg>\n')
    (ASSETS / f"now-{theme}.svg").write_text(art)


if __name__ == "__main__":
    for theme_name, colors in PALETTES.items():
        draw(theme_name, colors)
