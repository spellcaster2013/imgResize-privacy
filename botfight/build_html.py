#!/usr/bin/env python3
"""Build botfight/index.html: src/game.html with the fonts embedded, so it works offline."""
import base64
import pathlib

root = pathlib.Path(__file__).resolve().parent
src = (root / "src" / "game.html").read_text(encoding="utf-8")


def b64(name):
    return base64.b64encode((root / "fonts" / name).read_bytes()).decode()


fonts = (
    "@font-face { font-family:'Titan One'; font-weight:400; font-display:swap;"
    f" src:url(data:font/woff2;base64,{b64('titan.woff2')}) format('woff2'); }}\n"
    "  @font-face { font-family:'Rubik'; font-weight:300 900; font-display:swap;"
    f" src:url(data:font/woff2;base64,{b64('rubik.woff2')}) format('woff2'); }}"
)
out = src.replace("/*FONTS*/", fonts, 1)
(root / "index.html").write_text(out, encoding="utf-8")
print("wrote", root / "index.html", len(out), "bytes")
