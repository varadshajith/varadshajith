"""Render the profile's paired SVGs with the Geist subsets already used by the marquee."""

import math
import re
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "readme"
PALETTES = {
    "light": ("#f5f4ec", "#20271e", "#485545", "#b4bcaa", "#566a17", "#e2e8c8"),
    "dark": ("#111610", "#f1f2e7", "#b6c1af", "#465043", "#d3ea86", "#2e3925"),
}
CSS = """
text { fill:var(--ink); font-family:Geist,Arial,sans-serif }
.mono { font-family:'Geist Mono',monospace; fill:var(--dim) }
.accent { fill:var(--accent) }
.rule { stroke:var(--rule); fill:none }
.wire { stroke:var(--ink); fill:none; stroke-width:2 }
.pulse { fill:none; stroke:var(--accent); stroke-width:3; stroke-linecap:round;
         stroke-dasharray:8 92; animation:travel 6s linear infinite }
@keyframes travel { to { stroke-dashoffset:-100 } }
@media (prefers-reduced-motion:reduce) { * { animation:none!important } }
"""


def label(x, y, value, size, kind="", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" class="{kind}" {extra}>'
            f'{escape(value)}</text>')


def path(d, kind="wire", extra=""):
    return f'<path d="{d}" class="{kind}" {extra}/>'


def trace(d):
    return path(d) + path(d, "pulse", 'pathLength="100"')


def hero():
    # Sample a folded surface. The moving dashes follow the same contours as the ink.
    lines = []
    for row in range(38):
        points = []
        for col in range(63):
            u, v = col / 62, row / 37
            ridge = math.exp(-((u - .49 - .17 * math.sin(v * 5)) / .23) ** 2)
            height = (42 + 76 * math.sin(math.pi * v) ** 2) * ridge
            x = 494 + 206*u + 78*v
            y = 220 + 72*v - 46*u - height
            points.append(f'{x:.1f},{y:.1f}')
        d = 'M' + ' '.join(points)
        lines.append(path(d, "rule", 'stroke-width="1.05"'))
        if row in (7, 18, 29):
            lines.append(path(d, "pulse", 'pathLength="100" style="animation-delay:-%ds"' % (row % 6)))
    return (''.join(lines) + path('M26 57H774 M26 288H452', 'rule')
            + label(26, 37, 'Varad Shajith', 23)
            + label(774, 36, "Nashik, IN  /  CS ’28", 15, 'mono', 'text-anchor="end"')
            + label(24, 129, 'I build systems', 62, '', 'letter-spacing="-3"')
            + label(24, 196, 'that show', 62, '', 'letter-spacing="-3"')
            + label(24, 263, 'their work.', 62, 'accent', 'letter-spacing="-3"')
            + label(26, 320, 'AI / research engineering', 21, 'mono'))


def now():
    result = [label(25, 49, 'Right now', 38, '', 'letter-spacing="-1.5"'),
              path('M26 67H774 M400 82V242 M26 160H774', 'rule')]
    # Each small diagram uses the same visual language as its case study.
    icons = [
        path('M4 18v-6a8 8 0 0 1 16 0v6 M1 18h22v16H1z'),
        trace('M0 20h6l5 -12h15 M6 20h20 M6 20l5 12h15'),
        path('M1 16v8m5 -15v22m5 -27v31m5 -25v21m5 -16v10m5 -8v6'),
        path('M1 6h24v28H1z M6 13h14 M6 18h10 M6 23h12'),
    ]
    items = [(26,106,'Clinic security','Backups restored offline'),
             (426,106,'Local AI systems','Testing the worker harness'),
             (26,200,'MockMate Gemma','An interview coach on one GPU'),
             (426,200,'PromptPilot','Rewrites you can review')]
    for (x,y,name,detail), icon in zip(items,icons):
        result += [f'<g transform="translate({x} {y-22})">{icon}</g>',
                   label(x+45,y+4,name,29),
                   label(x+45,y+32,detail,16,'mono')]
    return ''.join(result)


def plate(title, caption, drawing):
    grid = '<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".9" fill="var(--rule)"/></pattern>'
    return (f'<defs>{grid}</defs><rect width="800" height="168" fill="url(#dots)" opacity=".5"/>'
            + drawing + '<rect y="168" width="800" height="55" fill="var(--band)"/>'
            + label(24,203,title,23) + label(775,202,caption,17,'mono','text-anchor="end"'))


def clinic():
    layers = []
    for y in [100, 85, 70]:
        layers.append(path(f'M63 {y}l51 -22 51 22 -51 22z','wire','style="fill:var(--bg)"'))
    route = trace('M166 85H258Q273 85 273 70V58Q273 49 285 49H449')
    route += trace('M258 85Q273 85 273 100V114Q273 123 285 123H449')
    keys = ''
    for y in (49,123):
        keys += (f'<circle cx="464" cy="{y}" r="14" class="wire"/>'
                 + path(f'M478 {y}h40m-15 0v9m9 -9v6')
                 + label(535,y+7,'Offline key-holder '+('A' if y==49 else 'B'),19))
    return plate('Encrypted backup', 'Restore happens offline', ''.join(layers)+route+keys)


def foreman():
    routes = ''
    for n,y in enumerate([38,84,130]):
        d=f'M81 84H139Q150 84 168 {y}H390'
        routes += trace(d) if n==1 else path(d,'rule','stroke-width="2"')
        routes += f'<circle cx="397" cy="{y}" r="6" fill="var(--accent)"/>'
    return plate('Isolated workers','First verified diff wins',routes + trace('M407 84H538')
                 + '<rect x="539" y="54" width="192" height="60" rx="6" class="wire"/>'
                 + label(635,92,'verify_cmd',24,'mono','text-anchor="middle"'))


def mockmate():
    wave=''
    for i in range(57):
        height=4+64*(math.sin(i*.20)**2)*(.45+.55*math.sin(i*1.6)**2)*math.sin(i*math.pi/56)**.6
        x=54+i*4
        wave+=path(f'M{x} {84-height:.1f}v{2*height:.1f}','wire')
    return plate('Local inference','One model hears and grades',wave+trace('M289 84H386')
                 + '<rect x="388" y="45" width="190" height="78" rx="39" class="wire"/>'
                 +label(483,94,'Gemma',30,'','text-anchor="middle"')
                 +trace('M579 84H630')+label(642,92,'Score',24))


def promptpilot():
    paper='<rect width="148" height="88" rx="6" class="wire" style="fill:var(--bg)"/>'
    original='<g transform="translate(44 40)">'+paper+path('M17 27h97 M17 43h72 M17 59h87','rule','stroke-width="4"')+'</g>'
    return plate('Prompt validation','You decide what gets sent',original+trace('M193 84H333')
                 +path('M336 84l56 -46 56 46 -56 46z','wire','style="fill:var(--band)"')
                 +path('M380 84l9 9 18 -20')+trace('M449 84H496Q511 84 511 68V53H561')
                 +path('M496 84Q511 84 511 98V117H561','rule','stroke-width="2"')
                 +label(575,60,'Suggestion',24)+label(575,124,'Original',24))


def render():
    fonts = re.findall(r'@font-face \{[^}]+\}', (ASSETS/'stack-marquee-light.svg').read_text())
    panels = [('cover',348,'Varad Shajith. I build systems that show their work.',hero),
              ('focus',256,'Right now: clinic security, local AI systems, MockMate Gemma and PromptPilot.',now),
              ('backup',223,'Encrypted backup with two offline key-holders.',clinic),
              ('workers',223,'Isolated workers race to pass the task’s verification command.',foreman),
              ('inference',223,'Voice flows into Gemma for transcription and grading.',mockmate),
              ('rewrite',223,'Validation selects a suggestion or preserves the original prompt.',promptpilot)]
    for theme, palette in PALETTES.items():
        variables = ';'.join(f'--{key}:{color}' for key,color in
                             zip(('bg','ink','dim','rule','accent','band'),palette))
        for name,height,title,draw in panels:
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {height}" '
                   f'width="800" height="{height}" role="img" aria-labelledby="title">\n'
                   f'<title id="title">{escape(title)}</title>\n<style>\n'+'\n'.join(fonts)
                   +f'\n:root {{{variables}}}\n'+CSS+'</style>\n'
                   +f'<rect width="800" height="{height}" fill="var(--bg)"/>\n'+draw()+'\n</svg>\n')
            (ASSETS/f'{name}-{theme}.svg').write_text(svg)


if __name__ == '__main__':
    render()
