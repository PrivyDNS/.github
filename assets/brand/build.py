"""Export the brand artwork, or check that the exports match their sources."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from xml.sax.saxutils import escape

import artwork

ROOT = Path(__file__).resolve().parent
NAME = artwork.TOKENS["name"]
PROMISE = " ".join(artwork.TOKENS["headline"])
# File name: drawing, drawn size, PNG sizes by file name, and title.
EXPORTS = {
    "avatar": (artwork.avatar, (512, 512), {"avatar": 512}, f"{NAME}: a shield pressed into a wax seal"),
    "social-preview": (artwork.banner, (1200, 630), {"social-preview": 1200, "profile-banner": 2400}, f"{NAME}. {PROMISE}"),
    "transports": (artwork.transports, (1200, 280), {"transports": 2400}, f"{NAME} transports: DoH, DoT, and mTLS"),
    "brand-overview": (artwork.overview, (1600, 1120), {"brand-overview": 1600}, f"{NAME} brand overview"),
}
SOURCES = [
    "tokens.json", "fonts/GeistVF.woff", "fonts/OFL.txt", "fonts/YoungSerif-Regular.ttf", "fonts/YoungSerif-OFL.txt",
    "source/hero.png", "source/prompt.txt", "icons/LICENSE.md", "icons/python.svg", "icons/pytest.svg", "icons/docker.svg",
]


def export(destination):
    names = []
    for name, (draw, (width, height), pngs, title) in EXPORTS.items():
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
            f'role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>{draw()}</svg>\n'
        )
        (destination / f"{name}.svg").write_text(svg)
        names.append(f"{name}.svg")
        for png, png_width in pngs.items():
            command = ["rsvg-convert", "--width", str(png_width), "--keep-aspect-ratio"]
            rendered = subprocess.run(command, input=svg.encode(), capture_output=True, check=True)
            (destination / f"{png}.png").write_bytes(rendered.stdout)
            names.append(f"{png}.png")
    return names


def check():
    with tempfile.TemporaryDirectory() as temporary:
        for name in export(Path(temporary)):
            if (Path(temporary) / name).read_bytes() != (ROOT / name).read_bytes():
                raise SystemExit(f"Stale export: {name}")
    print("Exports match their sources.")


def build():
    manifest = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in export(ROOT) + SOURCES}
    (ROOT / "checksums.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    if parser.parse_args().check:
        check()
    else:
        build()
