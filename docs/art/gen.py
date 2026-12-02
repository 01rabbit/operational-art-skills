#!/usr/bin/env python3
"""Draw the banner concepts for operational-art-skills. Concept A is docs/banner.png (2x) and docs/social-preview.png (1x).

Requires rsvg-convert and the fonts Noto Sans CJK JP and DejaVu Sans Mono. Output goes next to this script."""
import math
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent
W, H = 1280, 640
SANS = "Noto Sans CJK JP"
CJK = "Noto Sans CJK JP"
MONO = "DejaVu Sans Mono"

NIGHT = "#18212B"
GRID = "#2A3642"
CREAM = "#F2EFE6"
MUTED = "#7A848C"
KHAKI = "#B9A66B"
OLIVE = "#7D8C5A"
AMBER = "#E08A2B"
CONTOUR = "#3A4A3E"


def text(x, y, s, size=16, fill=CREAM, weight="normal", anchor="start", family=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def grid(step=32, opacity=0.55):
    lines = [f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W + 1, step)]
    lines += [f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H + 1, step)]
    return f'<g stroke="{GRID}" stroke-width="1" opacity="{opacity}">{"".join(lines)}</g>'


def headline(lines, accent_last=True, x=64, y=230, size=56, gap=64):
    out = []
    for i, line in enumerate(lines):
        fill = AMBER if accent_last and i == len(lines) - 1 else CREAM
        out.append(text(x, y + i * gap, line, size=size, weight="bold", fill=fill))
    return "".join(out)


def label(s, x=64, y=120):
    return text(x, y, s, size=14, fill=KHAKI, weight="bold", family=MONO, extra='letter-spacing="2.5"')


def footer(x=64, y=580):
    return text(x, y, "github.com/01rabbit/operational-art-skills", size=16, fill=MUTED, family=MONO)


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="100%" height="100%" fill="{NIGHT}"/>{body}</svg>')


def contour(cx, cy, rx, ry, wobble, seed, points=72):
    coords = []
    for i in range(points):
        a = 2 * math.pi * i / points
        r = 1 + wobble * (math.sin(3 * a + seed) * 0.6 + math.sin(5 * a + 2 * seed) * 0.4)
        coords.append(f"{cx + rx * r * math.cos(a):.1f},{cy + ry * r * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(coords)}" fill="none" stroke="{CONTOUR}" stroke-width="1.5"/>'


def unit(x, y):
    """A friendly unit symbol: a framed rectangle with crossed lines."""
    return (f'<g stroke="{CREAM}" stroke-width="2" fill="none"><rect x="{x - 18}" y="{y - 12}" width="36" height="24"/>'
            f'<line x1="{x - 18}" y1="{y - 12}" x2="{x + 18}" y2="{y + 12}"/>'
            f'<line x1="{x - 18}" y1="{y + 12}" x2="{x + 18}" y2="{y - 12}"/></g>')


def concept_a():
    """Operations overlay: lines of operation run through decisive points to the objective."""
    body = [grid()]
    for k in range(6):
        body.append(contour(1010, 300, 70 + 38 * k, 50 + 30 * k, 0.08 + 0.01 * k, 1.3 + k * 0.4))
    for k in range(4):
        body.append(contour(760, 520, 40 + 30 * k, 26 + 20 * k, 0.1, 0.5 + k))
    for x, name in ((720, "PL ALPHA"), (880, "PL BRAVO"), (1040, "PL CHARLIE")):
        body.append(f'<line x1="{x}" y1="80" x2="{x}" y2="600" stroke="{KHAKI}" stroke-width="1.5" stroke-dasharray="8 6" opacity="0.8"/>')
        body.append(text(x + 6, 96, name, size=12, fill=KHAKI, family=MONO, extra='letter-spacing="1.5"'))
    obj = (1150, 300)
    routes = [
        [(640, 170), (800, 190), (960, 230)],
        [(640, 320), (800, 300), (960, 300)],
        [(640, 470), (800, 430), (960, 380)],
    ]
    for route in routes:
        pts = route + [obj]
        d = f"M{pts[0][0]},{pts[0][1]} " + " ".join(
            f"Q{(a[0] + b[0]) / 2},{a[1]} {b[0]},{b[1]}" for a, b in zip(pts, pts[1:]))
        body.append(f'<path d="{d}" fill="none" stroke="{AMBER}" stroke-width="3" opacity="0.9"/>')
        body.append(unit(*route[0]))
        for i, (x, y) in enumerate(route[1:]):
            body.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{NIGHT}" stroke="{CREAM}" stroke-width="2"/>')
    body.append(f'<circle cx="{obj[0]}" cy="{obj[1]}" r="34" fill="none" stroke="{AMBER}" stroke-width="3"/>')
    body.append(f'<circle cx="{obj[0]}" cy="{obj[1]}" r="6" fill="{AMBER}"/>')
    body.append(f'<line x1="{obj[0] - 48}" y1="{obj[1]}" x2="{obj[0] + 48}" y2="{obj[1]}" stroke="{AMBER}" stroke-width="2"/>')
    body.append(f'<line x1="{obj[0]}" y1="{obj[1] - 48}" x2="{obj[0]}" y2="{obj[1] + 48}" stroke="{AMBER}" stroke-width="2"/>')
    body.append(text(obj[0], obj[1] + 70, "END STATE", size=12, fill=AMBER, anchor="middle", family=MONO, extra='letter-spacing="2"'))
    body.append(label("OPERATIONAL ART × CLAUDE SKILLS"))
    body.append(headline(["Turn a goal into", "a campaign of", "operations"]))
    body.append(text(64, 450, "7 skills for cybersecurity and business", size=22, fill=CREAM, extra='opacity="0.85"'))
    body.append(text(64, 482, "US Army doctrine · JP 5-0 · Sun Tzu · Go Rin no Sho", size=18, fill=MUTED))
    body.append(footer())
    return svg("".join(body))


SKILLS = [
    ("campaign-design", [(0, 5)]),
    ("operational-design-and-reframing", [(0, 1), (3, 4)]),
    ("planning-and-decision", [(1, 2)]),
    ("initiative-and-tempo", [(2, 4)]),
    ("defense-in-depth", [(0, 5)]),
    ("adversary-campaign-analysis", [(0, 5)]),
    ("mission-command", [(2, 5)]),
]


def concept_b():
    """Synchronization matrix: seven skills laid out across the phases of a campaign."""
    body = [grid()]
    x0, x1, y0 = 900, 1220, 150
    col = (x1 - x0) / 5
    row = 54
    phases = ["0", "I", "II", "III", "IV"]
    body.append(text(x0, y0 - 52, "PHASE", size=12, fill=KHAKI, family=MONO, extra='letter-spacing="2"'))
    for i, name in enumerate(phases):
        x = x0 + i * col
        body.append(text(x + col / 2, y0 - 22, name, size=12, fill=KHAKI, anchor="middle", family=MONO, extra='letter-spacing="1.5"'))
        if i:
            body.append(f'<line x1="{x}" y1="{y0 - 10}" x2="{x}" y2="{y0 + row * 7}" stroke="{KHAKI}" stroke-width="1" stroke-dasharray="4 5" opacity="0.6"/>')
    for r, (name, spans) in enumerate(SKILLS):
        y = y0 + r * row + row / 2
        body.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GRID}" stroke-width="1"/>')
        for start, end in spans:
            fill = AMBER if name in ("initiative-and-tempo",) else (OLIVE if r % 2 else KHAKI)
            body.append(f'<rect x="{x0 + start * col + 4}" y="{y - 13}" width="{(end - start) * col - 8}" height="26" rx="4" fill="{fill}" opacity="0.9"/>')
        body.append(text(x0 - 14, y + 5, name, size=12, fill=CREAM, anchor="end", family=MONO, extra='opacity="0.8"'))
    for x in (x0 + 2 * col, x0 + 4 * col):
        body.append(f'<polygon points="{x},{y0 + row * 7 + 8} {x + 9},{y0 + row * 7 + 20} {x},{y0 + row * 7 + 32} {x - 9},{y0 + row * 7 + 20}" fill="{AMBER}"/>')
    body.append(text(x0 + 2 * col + 16, y0 + row * 7 + 26, "transition", size=12, fill=AMBER, family=MONO))
    body.append(f'<rect x="0" y="0" width="360" height="{H}" fill="{NIGHT}" opacity="0.0"/>')
    body.append(label("OPERATIONAL ART × CLAUDE SKILLS"))
    body.append(headline(["Sequence the work,", "seize the initiative,", "consolidate gains"], size=44, gap=54, y=220))
    body.append(text(64, 420, "7 skills for cybersecurity and business", size=20, fill=CREAM, extra='opacity="0.85"'))
    body.append(text(64, 450, "US Army doctrine · JP 5-0 · Sun Tzu · Go Rin no Sho", size=16, fill=MUTED))
    body.append(footer())
    return svg("".join(body))


SOURCES = [
    ("孫子", "c. 500 BC", OLIVE),
    ("五輪書", "1645", OLIVE),
    ("戦闘綱要草案", "1926", KHAKI),
    ("JP 5-0", "2020", KHAKI),
    ("FM 3-12 · FM 5-0", "2024–25", KHAKI),
    ("ADP 3-0 · 6-0", "2025–26", KHAKI),
]


def concept_c():
    """Lineage: classics and doctrine from 500 BC to 2026 converge into seven skills."""
    body = [grid()]
    x_src, x_skill = 760, 1100
    top, step = 150, 66
    skill_top, skill_step = 160, 54
    for i, (name, year, color) in enumerate(SOURCES):
        y = top + i * step
        for j in range(7):
            ys = skill_top + j * skill_step
            body.append(f'<path d="M{x_src + 110},{y} C{x_src + 220},{y} {x_skill - 120},{ys} {x_skill - 10},{ys}" '
                        f'fill="none" stroke="{KHAKI}" stroke-width="1" opacity="0.22"/>')
        family = CJK if any(ord(c) > 0x3000 for c in name) else SANS
        body.append(f'<rect x="{x_src - 130}" y="{y - 20}" width="240" height="40" rx="4" fill="{color}" opacity="0.92"/>')
        body.append(text(x_src - 118, y + 7, name, size=18, fill=NIGHT, weight="bold", family=family))
        body.append(text(x_src + 98, y + 6, year, size=13, fill=NIGHT, anchor="end", family=MONO))
    for j, (name, _) in enumerate(SKILLS):
        y = skill_top + j * skill_step
        body.append(f'<rect x="{x_skill - 10}" y="{y - 18}" width="170" height="36" rx="18" fill="none" stroke="{AMBER}" stroke-width="2.5"/>')
        body.append(f'<circle cx="{x_skill + 10}" cy="{y}" r="5" fill="{AMBER}"/>')
        body.append(f'<rect x="{x_skill + 26}" y="{y - 4}" width="{70 + (j * 23) % 50}" height="8" rx="4" fill="{MUTED}"/>')
    body.append(text(x_src - 130, top - 40, "2,500 YEARS", size=12, fill=MUTED, family=MONO, extra='letter-spacing="2"'))
    body.append(text(x_skill - 10, skill_top - 40, "7 SKILLS", size=12, fill=MUTED, family=MONO, extra='letter-spacing="2"'))
    body.append(label("DOCTRINE + CLASSICS × CLAUDE SKILLS"))
    body.append(headline(["From Sun Tzu to", "ADP 6-0, applied to", "security operations"], size=46, gap=56, y=225))
    body.append(text(64, 430, "Operational art for cybersecurity and business", size=20, fill=CREAM, extra='opacity="0.85"'))
    body.append(footer())
    return svg("".join(body))


def save(name, content):
    path = OUT / f"{name}.svg"
    path.write_text(content, encoding="utf-8")
    subprocess.run(["rsvg-convert", "-z", "2", "-o", str(OUT / f"{name}_banner.png"), str(path)], check=True)
    subprocess.run(["rsvg-convert", "-o", str(OUT / f"{name}_social.png"), str(path)], check=True)


if __name__ == "__main__":
    for name, build in (("a_overlay", concept_a), ("b_syncmatrix", concept_b), ("c_lineage", concept_c)):
        if len(sys.argv) == 1 or name in sys.argv[1:]:
            save(name, build())
