"""Draw text as filled paths, so exported artwork needs no installed font."""

from functools import lru_cache
import io
from pathlib import Path

from fontTools.ttLib import TTFont
import uharfbuzz as hb

FONTS = Path(__file__).resolve().parent / "fonts"
SOURCES = {"serif": "YoungSerif-Regular.ttf", "sans": "GeistVF.woff"}


@lru_cache(maxsize=None)
def font_at(face, weight):
    source = TTFont(FONTS / SOURCES[face])
    # HarfBuzz reads only uncompressed font data, and Geist ships as WOFF.
    source.flavor = None
    data = io.BytesIO()
    source.save(data)
    font = hb.Font(hb.Face(data.getvalue()))
    if face == "sans":
        font.set_variations({"wght": weight})
    return font


def number(value):
    return f"{value:.2f}".rstrip("0").rstrip(".")


def path_pen(commands, scale, offset_x, baseline):
    def points(*values):
        pairs = zip(values[::2], values[1::2])
        return " ".join(f"{number(offset_x + x * scale)} {number(baseline - y * scale)}" for x, y in pairs)

    pen = hb.DrawFuncs()
    pen.set_move_to_func(lambda x, y, _: commands.append("M" + points(x, y)))
    pen.set_line_to_func(lambda x, y, _: commands.append("L" + points(x, y)))
    pen.set_quadratic_to_func(lambda a, b, x, y, _: commands.append("Q" + points(a, b, x, y)))
    pen.set_cubic_to_func(lambda a, b, c, d, x, y, _: commands.append("C" + points(a, b, c, d, x, y)))
    pen.set_close_path_func(lambda _: commands.append("Z"))
    return pen


def text(value, x, baseline, size, color, face="sans", weight=500, tracking=0, max_width=None):
    font = font_at(face, weight)
    buffer = hb.Buffer()
    buffer.add_str(value)
    buffer.guess_segment_properties()
    hb.shape(font, buffer, {"kern": True})
    scale = size / font.face.upem
    commands = []
    cursor = x
    for glyph, position in zip(buffer.glyph_infos, buffer.glyph_positions):
        font.draw_glyph(glyph.codepoint, path_pen(commands, scale, cursor + position.x_offset * scale, baseline), None)
        cursor += position.x_advance * scale + tracking
    if max_width is not None and cursor - tracking - x > max_width:
        raise ValueError(f"Lettering exceeds its space: {value}")
    return f'<path fill="{color}" d="{"".join(commands)}"/>'
