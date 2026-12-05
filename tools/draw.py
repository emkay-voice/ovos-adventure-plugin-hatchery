"""The Hatchery's pictures, drawn from code so they stay alike.

    python tools/draw.py            writes pictures/<name>.svg

Rooms are 800 x 500, things 100 x 100 (adventure.json "at" is the top left
corner and the size). The wake-word owl is a voice: owl_on while it speaks,
owl_off while it listens. The egg is the OpenVoiceOS egg logo (CC0, from
OpenVoiceOS/ovos_assets), redrawn here in plain shapes. Plain SVG: no scripts,
no animation, no images inside - so they show on every screen.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "pictures"
random.seed(7)                      # the same pictures every time
EGG = "M50 4 C76 4 92 44 92 64 C92 86 74 98 50 98 C26 98 8 86 8 64 C8 44 24 4 50 4 Z"


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            + "".join(parts) + "</svg>\n")


def gradient(id_, top, bottom):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>')


def place(x, y, size, *parts):
    """Draw 100 x 100 parts at x, y in the given size."""
    return f'<g transform="translate({x} {y}) scale({size / 100})">' + "".join(parts) + "</g>"


def ring_dots(cx, cy, rx, ry, r, colour="#40c4ff"):
    return "".join(f'<circle cx="{cx + rx * math.cos(a / 12 * 2 * math.pi):.1f}" cy="{cy + ry * math.sin(a / 12 * 2 * math.pi):.1f}" '
                   f'r="{r}" fill="{colour}"/>' for a in range(12))


def ovos_egg(cracked=False):
    """The OVOS egg: black, a red sound wave across it and O V O S on four white bubbles."""
    wave = " ".join(f"{x},{60 + (random.choice([-1, 1]) * random.uniform(2, 13) if 14 < x < 86 else 0):.0f}" for x in range(8, 94, 4))
    letters = "".join(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#d9d9d9"/>'
                      f'<text x="{cx}" y="{cy + 5}" font-family="sans-serif" font-size="15" font-weight="bold" fill="#111" text-anchor="middle">{t}</text>'
                      for cx, cy, t in ((34, 62, "O"), (50, 52, "V"), (66, 62, "O"), (50, 74, "S")))
    crack = ('<path d="M8 50 L22 42 L32 54 L44 40 L56 54 L68 40 L80 52 L92 46" fill="none" stroke="#f3d9a4" stroke-width="5"/>'
             if cracked else "")
    return (f'<path d="{EGG}" fill="#0d0d0d"/><path d="M30 18 Q22 30 20 44" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="4" stroke-linecap="round"/>'
            f'<polyline points="{wave}" fill="none" stroke="#ff4040" stroke-width="3"/>' + letters + crack)


def straw(x0, x1, y0, y1, n=70):
    return "".join(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x + random.uniform(-30, 30):.0f}" y2="{y + random.uniform(-8, 8):.0f}" '
                   f'stroke="#e8c15a" stroke-width="3" stroke-linecap="round"/>'
                   for x, y in ((random.uniform(x0, x1), random.uniform(y0, y1)) for _ in range(n)))


def books(x, y, w, h):
    out, cx = [], x
    while cx < x + w - 12:
        bw = random.randint(10, 22)
        bh = random.randint(int(h * 0.7), h)
        colour = random.choice(["#b03a2e", "#2e86c1", "#28b463", "#d4ac0d", "#7d3c98", "#ca6f1e", "#17a589"])
        out.append(f'<rect x="{cx}" y="{y + h - bh}" width="{bw}" height="{bh}" fill="{colour}"/>')
        cx += bw + 2
    return "".join(out)


# ---- rooms ------------------------------------------------------------------

def nest():
    eggs = "".join(place(x, 70, 60, ovos_egg()) for x in (40, 120, 200, 470, 550))
    return svg(800, 500, gradient("wall", "#f6dfb0", "#c98b4b"), '<rect width="800" height="500" fill="url(#wall)"/>',
               '<rect x="20" y="130" width="680" height="12" fill="#8a5a2b"/>', eggs,
               '<rect x="700" y="200" width="90" height="200" rx="6" fill="#8a5a2b"/><rect x="712" y="212" width="66" height="188" fill="#a5d6a7"/>',
               '<rect y="400" width="800" height="100" fill="#b07a3b"/>',
               '<ellipse cx="400" cy="430" rx="360" ry="70" fill="#d9a93c"/>', straw(80, 720, 380, 470))


def yard():
    fence = "".join(f'<rect x="{x}" y="300" width="14" height="90" fill="#fff"/>' for x in range(0, 800, 40))
    signs = ('<rect x="380" y="180" width="10" height="210" fill="#7a5230"/>'
             '<path d="M390 190 H500 L520 205 L500 220 H390 Z" fill="#f4d03f"/><path d="M380 230 H270 L250 245 L270 260 H380 Z" fill="#f4d03f"/>'
             '<path d="M390 270 H490 L510 285 L490 300 H390 Z" fill="#f4d03f"/>')
    chicks = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="14" fill="#fff176"/><circle cx="{x + 8}" cy="{y - 4}" r="2" fill="#000"/>'
                     f'<path d="M{x + 15} {y} l8 2 l-8 3 Z" fill="#ff9800"/>' for x, y in ((120, 430), (210, 455), (600, 440), (660, 465)))
    return svg(800, 500, gradient("sky", "#87ceeb", "#e0f7fa"), '<rect width="800" height="500" fill="url(#sky)"/>',
               '<circle cx="110" cy="80" r="45" fill="#fff59d"/>',
               '<path d="M0 330 Q200 280 400 320 T800 310 V500 H0 Z" fill="#7cb342"/>', fence,
               '<rect y="390" width="800" height="110" fill="#8bc34a"/>', signs,
               '<rect x="725" y="110" width="22" height="290" fill="#7a5230"/>', chicks)


def library():
    shelves = ('<rect x="610" y="40" width="180" height="370" fill="#6d4c2f"/>'
               + "".join(f'<rect x="618" y="{y}" width="164" height="6" fill="#4e3420"/>' + books(620, y - 70, 160, 66)
                         for y in (120, 200, 280, 360, 405)))
    return svg(800, 500, gradient("wall", "#d7c4a3", "#9c8159"), '<rect width="800" height="500" fill="url(#wall)"/>', shelves,
               '<path d="M360 50 H540 V170 H360 Z" fill="#bbdefb"/><path d="M450 50 V170 M360 110 H540" stroke="#6d4c2f" stroke-width="6"/>',
               '<rect x="330" y="210" width="120" height="190" rx="10" fill="#5d4037"/><rect x="342" y="222" width="96" height="178" rx="6" fill="#3e2723"/>',
               '<rect y="410" width="800" height="90" fill="#8d6e63"/><rect x="250" y="440" width="300" height="40" rx="6" fill="#c62828" fill-opacity="0.6"/>')


def busstop():
    windows = "".join(f'<rect x="{x}" y="215" width="60" height="55" rx="6" fill="#e3f2fd"/>' for x in range(150, 450, 75))
    bus = ('<rect x="120" y="190" width="560" height="190" rx="30" fill="#1e88e5"/>' + windows +
           '<rect x="465" y="215" width="190" height="85" rx="8" fill="#0d47a1"/>'
           '<text x="300" y="320" font-family="sans-serif" font-size="30" font-weight="bold" fill="#fff" text-anchor="middle">MESSAGE BUS</text>'
           '<circle cx="230" cy="385" r="32" fill="#263238"/><circle cx="230" cy="385" r="12" fill="#90a4ae"/>'
           '<circle cx="570" cy="385" r="32" fill="#263238"/><circle cx="570" cy="385" r="12" fill="#90a4ae"/>')
    sign = ('<rect x="56" y="150" width="8" height="260" fill="#9e9e9e"/><circle cx="60" cy="140" r="34" fill="#fff" stroke="#e53935" stroke-width="8"/>'
            '<text x="60" y="150" font-family="sans-serif" font-size="28" font-weight="bold" fill="#1e88e5" text-anchor="middle">B</text>')
    return svg(800, 500, gradient("sky", "#90caf9", "#e3f2fd"), '<rect width="800" height="500" fill="url(#sky)"/>',
               '<path d="M0 300 Q150 250 300 290 T600 270 T800 290 V420 H0 Z" fill="#a5d6a7"/>',
               '<rect y="410" width="800" height="90" fill="#616161"/><rect y="400" width="800" height="12" fill="#bdbdbd"/>',
               '<path d="M0 455 H800" stroke="#fff" stroke-width="5" stroke-dasharray="40 30"/>', bus, sign)


def marsh():
    reeds = "".join(f'<path d="M{x} 420 Q{x + random.randint(-12, 12)} {380 - random.randint(0, 60)} {x + random.randint(-20, 20)} {300 - random.randint(0, 60)}" '
                    f'fill="none" stroke="#33691e" stroke-width="4"/>' for x in range(10, 800, 23))
    asks = "".join(f'<text x="{random.randint(40, 760)}" y="{random.randint(60, 300)}" font-family="serif" font-size="{random.randint(24, 46)}" '
                   f'fill="#e0f2f1" fill-opacity="{random.uniform(0.25, 0.6):.2f}">?</text>' for _ in range(16))
    fog = "".join(f'<ellipse cx="{random.randint(0, 800)}" cy="{random.randint(150, 400)}" rx="{random.randint(80, 200)}" ry="{random.randint(18, 40)}" '
                  f'fill="#cfd8dc" fill-opacity="0.22"/>' for _ in range(12))
    return svg(800, 500, gradient("sky", "#37474f", "#546e7a"), '<rect width="800" height="500" fill="url(#sky)"/>',
               '<rect y="360" width="800" height="140" fill="#2e4a2e"/>',
               '<ellipse cx="200" cy="440" rx="160" ry="30" fill="#26414a"/><ellipse cx="640" cy="460" rx="140" ry="26" fill="#26414a"/>',
               '<path d="M330 500 Q380 420 420 390 Q470 360 520 340 L560 345 Q500 380 470 420 Q440 460 450 500 Z" fill="#8d7b5a"/>',
               reeds, fog, asks)


def store():
    spots = ((40, 80), (130, 80), (40, 180), (130, 180), (590, 80), (680, 80), (590, 180), (680, 180))
    colours = ("#ef5350", "#ab47bc", "#42a5f5", "#26a69a", "#ffa726", "#66bb6a", "#ec407a", "#5c6bc0")
    boxes = "".join(f'<rect x="{x}" y="{y}" width="70" height="60" rx="4" fill="{c}"/>'
                    f'<path d="M{x} {y + 12} H{x + 70}" stroke="#fff" stroke-width="4"/>' + place(x + 22, y + 18, 26, ovos_egg())
                    for (x, y), c in zip(spots, colours))
    shelves = "".join(f'<rect x="{x}" y="{y}" width="190" height="10" fill="#8d6e63"/>' for x in (30, 580) for y in (140, 240))
    return svg(800, 500, gradient("wall", "#fff8e1", "#ffe0b2"), '<rect width="800" height="500" fill="url(#wall)"/>', shelves, boxes,
               '<rect x="350" y="40" width="100" height="280" fill="#5d4037"/><path d="M400 40 V320" stroke="#212121" stroke-width="5"/>',
               '<rect y="400" width="800" height="100" fill="#a1887f"/>',
               '<rect x="220" y="320" width="360" height="110" rx="8" fill="#6d4c41"/><rect x="220" y="320" width="360" height="16" fill="#8d6e63"/>')


def device():
    return svg(800, 500, gradient("wall", "#fffde7", "#ffecb3"), '<rect width="800" height="500" fill="url(#wall)"/>',
               '<rect x="520" y="60" width="200" height="160" fill="#b3e5fc"/><path d="M620 60 V220 M520 140 H720" stroke="#fff" stroke-width="8"/>',
               '<rect y="330" width="800" height="170" fill="#bcaaa4"/><rect x="80" y="310" width="640" height="30" rx="6" fill="#8d6e63"/>',
               '<circle cx="400" cy="250" r="80" fill="#40c4ff" fill-opacity="0.15"/>',
               '<rect x="350" y="240" width="100" height="72" rx="20" fill="#263238"/><ellipse cx="400" cy="240" rx="50" ry="16" fill="#37474f"/>',
               ring_dots(400, 240, 42, 12, 5), '<circle cx="180" cy="290" r="22" fill="#ff7043"/><rect x="560" y="270" width="40" height="42" rx="6" fill="#fff"/>')


# ---- things -----------------------------------------------------------------

def egg():
    return svg(100, 100, ovos_egg(cracked=True))


def ring():
    return svg(100, 100, '<circle cx="50" cy="50" r="46" fill="#40c4ff" fill-opacity="0.18"/>',
               '<circle cx="50" cy="50" r="34" fill="none" stroke="#263238" stroke-width="14"/>', ring_dots(50, 50, 34, 34, 6))


def intents():
    lines = "".join(f'<line x1="26" y1="{y}" x2="74" y2="{y}" stroke="#795548" stroke-width="3"/>' for y in range(34, 70, 9))
    return svg(100, 100, '<rect x="18" y="22" width="64" height="56" fill="#fff3d6"/>', lines,
               '<rect x="12" y="16" width="76" height="12" rx="6" fill="#e0c48a"/><rect x="12" y="72" width="76" height="12" rx="6" fill="#e0c48a"/>')


def shelves():
    return svg(100, 100, '<rect x="2" y="2" width="96" height="96" fill="#6d4c2f"/>',
               "".join(f'<rect x="5" y="{y}" width="90" height="4" fill="#4e3420"/>' + books(7, y - 26, 86, 25) for y in (32, 62, 94)))


def dialogs():
    return svg(100, 100, '<path d="M10 28 Q30 18 50 28 V84 Q30 74 10 84 Z" fill="#c62828"/><path d="M90 28 Q70 18 50 28 V84 Q70 74 90 84 Z" fill="#e53935"/>',
               '<path d="M16 34 Q30 26 46 34 V78 Q30 70 16 78 Z" fill="#fff8e1"/><path d="M84 34 Q70 26 54 34 V78 Q70 70 84 78 Z" fill="#fff8e1"/>',
               '<text x="31" y="60" font-family="sans-serif" font-size="16" fill="#c62828" text-anchor="middle">"…"</text>')


def desk():
    return svg(100, 100, '<rect x="4" y="40" width="92" height="12" fill="#8d6e63"/><rect x="10" y="52" width="10" height="46" fill="#6d4c41"/>',
               '<rect x="60" y="52" width="32" height="46" fill="#6d4c41"/><rect x="64" y="60" width="24" height="14" fill="#5d4037"/>',
               '<rect x="12" y="26" width="10" height="14" fill="#795548"/><rect x="9" y="22" width="16" height="6" rx="2" fill="#c62828"/>')


def manifest():
    lines = "".join(f'<line x1="28" y1="{y}" x2="72" y2="{y}" stroke="#90a4ae" stroke-width="3"/>' for y in range(24, 64, 9))
    return svg(100, 100, '<rect x="20" y="10" width="60" height="80" fill="#fff"/>', lines,
               '<circle cx="62" cy="74" r="12" fill="none" stroke="#c62828" stroke-width="4"/>'
               '<text x="62" y="79" font-family="sans-serif" font-size="12" font-weight="bold" fill="#c62828" text-anchor="middle">OK</text>')


def driver():
    return svg(100, 100, '<rect x="18" y="66" width="64" height="34" rx="12" fill="#1565c0"/>', '<circle cx="50" cy="46" r="22" fill="#ffcc99"/>',
               '<path d="M26 38 Q50 14 74 38 Z" fill="#0d47a1"/><rect x="22" y="36" width="60" height="7" rx="3" fill="#0d47a1"/>',
               '<circle cx="42" cy="48" r="3" fill="#000"/><circle cx="58" cy="48" r="3" fill="#000"/><path d="M42 57 Q50 63 58 57" fill="none" stroke="#000" stroke-width="2"/>')


def frog():
    return svg(100, 100, '<ellipse cx="50" cy="94" rx="44" ry="6" fill="#5d4037"/><ellipse cx="50" cy="66" rx="40" ry="28" fill="#43a047"/>',
               '<circle cx="32" cy="38" r="14" fill="#43a047"/><circle cx="68" cy="38" r="14" fill="#43a047"/>',
               '<circle cx="32" cy="38" r="8" fill="#fff"/><circle cx="68" cy="38" r="8" fill="#fff"/><circle cx="33" cy="39" r="4" fill="#000"/><circle cx="67" cy="39" r="4" fill="#000"/>',
               '<path d="M26 66 Q50 80 74 66" fill="none" stroke="#1b5e20" stroke-width="4"/>')


def clerk():
    return svg(100, 100, '<rect x="16" y="64" width="68" height="36" rx="14" fill="#8e24aa"/>', '<circle cx="50" cy="42" r="22" fill="#f1c27d"/>',
               '<path d="M26 40 Q28 14 50 16 Q72 14 74 40 Q66 26 50 26 Q34 26 26 40 Z" fill="#6d4c41"/>',
               '<circle cx="42" cy="48" r="6" fill="none" stroke="#000" stroke-width="2"/><circle cx="58" cy="48" r="6" fill="none" stroke="#000" stroke-width="2"/>',
               '<path d="M48 48 H52" stroke="#000" stroke-width="2"/><path d="M43 58 Q50 63 57 58" fill="none" stroke="#000" stroke-width="2"/>')


def owl(on):
    """The wake-word owl: its eyes light up while it speaks."""
    eye = "#ffd740" if on else "#5d4b1a"
    glow = ('<circle cx="34" cy="40" r="20" fill="#ffd740" fill-opacity="0.35"/><circle cx="66" cy="40" r="20" fill="#ffd740" fill-opacity="0.35"/>'
            if on else "")
    return svg(100, 100, '<ellipse cx="50" cy="58" rx="36" ry="40" fill="#8d6e63"/>'
               '<path d="M18 24 L30 34 M82 24 L70 34" stroke="#5d4037" stroke-width="8" stroke-linecap="round"/>',
               '<ellipse cx="50" cy="72" rx="20" ry="22" fill="#d7ccc8"/>', glow,
               f'<circle cx="34" cy="40" r="13" fill="#fff"/><circle cx="66" cy="40" r="13" fill="#fff"/><circle cx="34" cy="40" r="8" fill="{eye}"/>'
               f'<circle cx="66" cy="40" r="8" fill="{eye}"/><circle cx="34" cy="40" r="3" fill="#000"/><circle cx="66" cy="40" r="3" fill="#000"/>',
               '<path d="M46 50 L50 58 L54 50 Z" fill="#ff9800"/>')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    drawings = {"nest": nest, "yard": yard, "library": library, "busstop": busstop, "marsh": marsh, "store": store, "device": device,
                "egg": egg, "ring": ring, "intents": intents, "shelves": shelves, "dialogs": dialogs, "desk": desk,
                "manifest": manifest, "driver": driver, "frog": frog, "clerk": clerk,
                "owl_on": lambda: owl(True), "owl_off": lambda: owl(False)}
    for name, draw in drawings.items():
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8")
        print(name, end=" ")
