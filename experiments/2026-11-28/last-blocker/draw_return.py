"""Draw the exact first common clearance after t = 1/3 for one known lineup."""
from fractions import Fraction as F
from itertools import combinations
from math import cos, pi, sin
from pathlib import Path
from xml.etree import ElementTree as ET


WEIGHTS = (60, 63, 449, 644)
D, HORIZON = F(1, 16), F(7, 5)
SPEEDS = sorted(sum(group) for n in range(1, 5) for group in combinations(WEIGHTS, n))
INK, GRAY, RULE = "#172c3a", "#405462", "#ccd7db"
RED, RED_PALE = "#a84430", "#f1c7bc"
TEAL, GREEN_PALE = "#006b59", "#d6f2e9"
X0, X1 = 575, 1255


def blocked_bands(v):
    """Open intervals in scaled time u = 960*(t-1/3); include unclipped ends."""
    phase = F(v % 3, 3)
    last_phase = phase + v * HORIZON / 960
    for lap in range(int(last_phase + D) + 1):
        a = 960 * (lap - D - phase) / v
        b = 960 * (lap + D - phase) / v
        if b > 0 and a < HORIZON:
            yield a, b


def x(u):
    return X0 + float(u / HORIZON) * (X1 - X0)


def draw():
    bands = {v: list(blocked_bands(v)) for v in SPEEDS}
    opening = max(b for v in SPEEDS for a, b in bands[v] if a < 0 < b)
    closing = min(a for intervals in bands.values() for a, b in intervals if a > opening)
    assert (opening, closing) == (1, F(385, 304))
    assert not any(a < closing and b > opening for intervals in bands.values() for a, b in intervals)

    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width="1320", height="780",
                     viewBox="0 0 1320 780", role="img",
                     attrib={"aria-labelledby": "title desc", "font-family": "DejaVu Sans, sans-serif"})
    def el(tag, **attrs):
        return ET.SubElement(svg, tag, {k.replace("_", "-"): str(v) for k, v in attrs.items()})
    def txt(px, py, words, size=17, fill=INK, weight=400, anchor="start"):
        el("text", x=px, y=py, font_size=size, fill=fill, font_weight=weight,
           text_anchor=anchor).text = words
    def rect(px, py, w, h, fill):
        el("rect", x=px, y=py, width=w, height=h, fill=fill)
    def line(xa, ya, xb, yb, stroke, width=1):
        el("line", x1=xa, y1=ya, x2=xb, y2=yb, stroke=stroke, stroke_width=width)
    def ring_point(phase):
        angle = 2 * pi * phase
        return 195 + 88 * sin(angle), 286 - 88 * cos(angle)

    el("title", id="title").text = "First common clearance after t = 1/3"
    el("desc", id="desc").text = (
        "Track at the anchor: three moving speeds coincide with the origin, four are at one third, "
        "and eight at two thirds. Row bars cover times at distance below 1/16. In units u = "
        "960(t − 1/3), speed 60 blocks throughout 0 ≤ u < 1. All fifteen speeds clear the origin "
        "on the closed interval from 1 to 385/304; speed 1216 blocks immediately afterward."
    )
    rect(0, 0, 1320, 780, "white")
    txt(40, 56, "First common clearance after t = 1/3", 35, weight=700)
    txt(42, 91, "Subset sums of 60, 63, 449 and 644   ·   Stationary reference at 0   ·   Required distance 1/16 lap", 18, GRAY)
    line(40, 117, 1280, 117, RULE)
    line(368, 144, 368, 737, RULE)

    txt(40, 157, "At the anchor", 23, weight=700)
    txt(195, 184, "0  ·  reference + 3", 16, weight=700, anchor="middle")
    el("circle", cx=195, cy=286, r=88, fill="none", stroke="#758c95", stroke_width=3)
    p, q = ring_point(-1/16), ring_point(1/16)
    el("path", d=f"M {p[0]:.3f} {p[1]:.3f} A 88 88 0 0 1 {q[0]:.3f} {q[1]:.3f}",
       fill="none", stroke=RED_PALE, stroke_width=11)
    for phase, color in ((0, RED), (1/3, INK), (2/3, INK)):
        px, py = ring_point(phase)
        el("circle", cx=px, cy=py, r=7, fill=color, stroke="white", stroke_width=2)
    txt(195, 280, "Phase", 16, GRAY, anchor="middle")
    txt(195, 305, "clockwise", 16, GRAY, anchor="middle")
    txt(44, 355, "2/3  ·  8", 16, weight=700)
    txt(346, 355, "1/3  ·  4", 16, weight=700, anchor="end")
    txt(40, 408, "Counts are moving runners at each phase.", 14, GRAY)
    line(40, 433, 340, 433, RULE)

    txt(40, 468, "Boundary events", 23, weight=700)
    events = [
        ("u = 20/59", "767 is first among the initially clear", "runners to reach the blocked arc."),
        ("u = 20/41", "123 is first among the three at the", "origin to clear the reference."),
        ("u = 1", "60 clears. All 15 now meet the bound.", ""),
        ("u = 385/304", "1216 reaches the threshold and blocks", "immediately afterward."),
    ]
    ypos = 502
    for label, first, second in events:
        txt(40, ypos, label, 16, TEAL if label == "u = 1" else INK, 700)
        txt(40, ypos+23, first, 14, GRAY)
        if second:
            txt(40, ypos+42, second, 14, GRAY)
        ypos += 65 if second else 48

    txt(398, 157, "Distance from the reference over time", 23, weight=700)
    txt(400, 185, "Each horizontal bar marks distance below 1/16 for one moving speed.", 16, GRAY)
    top, base = 220, 670
    rect(x(opening), top, x(closing)-x(opening), base-top, GREEN_PALE)
    for i in range(8):
        px = x(F(i, 5))
        line(px, top, px, base, RULE)
    for u in [opening, closing]:
        line(x(u), top, x(u), base, TEAL, 1.7)
    txt((x(opening)+x(closing))/2, top-8, "All clear", 15, TEAL, 700, "middle")
    txt(400, top+2, "Phase", 14, GRAY, 700)
    txt(548, top+2, "Speed", 14, GRAY, 700, "end")

    row = 248
    for residue, label in enumerate(("0", "1/3", "2/3")):
        txt(400, row+5, label, 16, weight=700)
        for v in (v for v in SPEEDS if v % 3 == residue):
            txt(548, row+5, str(v), 17, weight=700 if v in (60, 1216) else 400, anchor="end")
            line(X0, row, X1, row, "#b4c5c9", 0.8)
            for a, b in bands[v]:
                left, right = x(max(0, a)), x(min(b, HORIZON))
                rect(left, row-5, right-left, 10, RED)
                for edge in (a, b):
                    if 0 <= edge <= HORIZON:
                        el("circle", cx=x(edge), cy=row, r=3.1, fill="white", stroke=RED, stroke_width=1.4)
            row += 26
        if residue < 2:
            line(400, row-11, X1, row-11, RULE)
            row += 14

    line(X0, base, X1, base, GRAY)
    for i in range(8):
        px = x(F(i, 5))
        line(px, base, px, base+6, GRAY)
        txt(px, base+26, f"{i / 5:g}", 15, GRAY, anchor="middle")
    txt((X0+X1)/2, 726, "Scaled time after the anchor,  u = 960(t − 1/3)", 18, weight=700, anchor="middle")
    txt(400, 759, "Open circles mark equality. A runner exactly 1/16 lap from the reference is clear.", 15, GRAY)
    ET.indent(svg)
    target = Path(__file__).with_name("return.svg")
    ET.ElementTree(svg).write(target, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    draw()
