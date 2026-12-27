"""Compose the wax seal, envelope, stamps, and brand overview as SVG."""

import json
import math
from pathlib import Path

from lettering import number, text

TOKENS = json.loads((Path(__file__).resolve().parent / "tokens.json").read_text())
C = TOKENS["colors"]
S = TOKENS["shades"]
SHIELD = "M32 8.5L52 15v15.5c0 12-8 20.5-20 25.5C20 51 12 42.5 12 30.5V15z"
SHIELD_CENTER = "M32 15.5L45.5 20v11c0 8.2-5.2 14-13.5 17.8C23.7 45 18.5 39.2 18.5 31V20z"
SHIELD_CENTER_LEFT = "M32 15.5V48.8C23.7 45 18.5 39.2 18.5 31V20z"


def shape(d, fill, extra=""):
    return f'<path d="{d}" fill="{fill}"{extra}/>'


def rect(x, y, width, height, fill, radius=0):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{fill}"/>'


def wax(center_x, center_y, radius):
    """Return a pressed-wax outline: a circle with a fixed, uneven edge."""
    points = []
    for step in range(120):
        angle = step / 120 * 2 * math.pi
        edge = radius * (1 + .035 * math.sin(3 * angle + .6) + .028 * math.sin(5 * angle + 2) + .018 * math.sin(9 * angle))
        points.append(f"{number(center_x + edge * math.cos(angle))} {number(center_y + edge * math.sin(angle))}")
    return "M" + "L".join(points) + "z"


def seal(x, y, size):
    """Draw the PrivyDNS mark in a square with its top left corner at x, y."""
    body = shape(wax(33, 34.5, 27), C["night"], ' fill-opacity=".28"')
    body += shape(wax(32, 32, 27), C["violet"])
    body += f'<circle cx="32" cy="32" r="21.5" fill="{S["sealDeep"]}"/><circle cx="32" cy="32.7" r="20.8" fill="{S["sealFace"]}"/>'
    body += '<g transform="translate(9.6 9.3) scale(.7)">'
    body += shape(SHIELD, S["sealShadow"], ' transform="translate(-1 -1.3)"') + shape(SHIELD, C["lilac"])
    body += shape(SHIELD_CENTER, C["violet"]) + shape(SHIELD_CENTER_LEFT, S["sealDeep"]) + "</g>"
    body += f'<path d="M12.5 21C16 13.5 23 8.8 31 8.5" fill="none" stroke="{S["sealShine"]}" stroke-width="1.6" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({size / 64})">{body}</g>'


def avatar():
    return rect(0, 0, 512, 512, C["mint"]) + seal(0, 0, 512)


def envelope():
    body = shape("M592 142H1330V640H592z", C["night"], ' fill-opacity=".2"')
    body += shape("M570 116H1310V610H570z", S["envelopeBody"])
    body += shape("M570 610L880 330L1310 610z", S["envelopeFold"])
    body += shape("M570 116L860 372L570 610z", S["envelopeSide"])
    body += shape("M570 128L900 424Q940 456 980 424L1310 128z", S["flapShadow"])
    body += shape("M570 116L900 408Q940 440 980 408L1310 116z", C["night"])
    body += f'<path d="M570 116L900 408Q940 440 980 408L1310 116" fill="none" stroke="{S["envelopeEdge"]}" stroke-width="2.5"/>'
    body += f'<g transform="rotate(9 940 402)">{seal(804, 266, 272)}</g>'
    return f'<g transform="rotate(-9 900 330)">{body}</g>'


def banner():
    body = rect(0, 0, 1200, 630, C["mint"]) + envelope()
    for index, value in enumerate(TOKENS["headline"]):
        body += text(value, 64, 133 + index * 85.3, 82, C["night"], "serif", tracking=-1, max_width=440)
    body += text(TOKENS["name"], 64, 489, 34, C["night"], "serif")
    words = TOKENS["descriptor"].rsplit(" ", 2)
    body += text(words[0], 64, 532, 25, C["night"], max_width=440)
    return body + text(" ".join(words[1:]), 64, 565, 25, C["night"], max_width=440)


def stamp(transport, x, y):
    width, height, across, down = 340, 216, 20, 12
    body = rect(0, 0, width, height, C["white"])
    if transport["stamp"] == "white":
        body += f'<path d="M22 22H318V194H22z" fill="none" stroke="{C["night"]}" stroke-width="2"/>'
    else:
        body += rect(14, 14, 312, 188, C[transport["stamp"]])
    holes = [(i * width / across, edge) for i in range(across + 1) for edge in (0, height)]
    holes += [(edge, i * height / down) for i in range(1, down) for edge in (0, width)]
    body += "".join(f'<circle cx="{number(cx)}" cy="{number(cy)}" r="6" fill="{C["mint"]}"/>' for cx, cy in holes)
    ink = C[transport["ink"]]
    body += text(transport["name"], 36, 93, 66, ink, "serif", max_width=280)
    body += text(transport["description"], 36, 171, 21, ink, max_width=280)
    return f'<g transform="translate({x} {y})">{body}</g>'


def transports():
    body = rect(0, 0, 1200, 280, C["mint"])
    return body + "".join(stamp(item, 56 + index * 374, 32) for index, item in enumerate(TOKENS["transports"]))


def palette(width, height):
    body = ""
    column = width / len(C)
    for index, (name, color) in enumerate(C.items()):
        ink = C["night"] if name in ("mint", "lilac", "white") else C["white"]
        body += rect(index * column, 0, column, height, color)
        body += text(name.capitalize(), index * column + 24, height - 58, 26, ink, "serif")
        body += text(color, index * column + 24, height - 28, 19, ink)
    return body + f'<path d="M.5.5H{width - .5}V{height - .5}H.5z" fill="none" stroke="{C["night"]}"/>'


def overview():
    def place(x, y, body, scale=1.0):
        return f'<g transform="translate({x} {y}) scale({scale:.6f})">{body}</g>'

    # Nested svg elements clip the envelope, which runs past the banner's edges.
    clipped = f'<svg x="40" y="40" width="1000" height="525" viewBox="0 0 1200 630">{banner()}</svg>'
    body = rect(0, 0, 1600, 1120, C["white"]) + clipped
    body += rect(1080, 40, 480, 525, C["mint"]) + seal(1120, 102.5, 400)
    body += place(40, 605, transports(), 1000 / 1200)
    body += place(40, 878, palette(1000, 202))
    lettering = rect(0, 0, 480, 475, C["violet"])
    lettering += text("Aa", 32, 168, 170, C["white"], "serif")
    lettering += text("Young Serif", 32, 234, 34, C["white"], "serif")
    lettering += text("Headlines and the name", 32, 268, 20, C["white"])
    lettering += text("Aa", 32, 372, 76, C["white"], weight=500)
    lettering += text("Geist", 32, 414, 28, C["white"], weight=600)
    lettering += text("Everything else", 32, 446, 20, C["white"])
    return body + place(1080, 605, lettering)
