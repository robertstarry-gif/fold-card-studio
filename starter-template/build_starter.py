#!/usr/bin/env python3
"""Zero-dependency Open-Source Starter Builder for Fold Card Studio.

Edit `content.json` and replace images in `assets/`, then run:
    python3 build_starter.py
Outputs a self-contained single-file interactive tri-fold brochure in `dist/index.html`.
"""

from __future__ import annotations
import base64, json, math, random, re, struct, zlib
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
EDITABLE = ROOT / "editable"
DIST = ROOT / "dist"

SANS = "'Avenir Next','Inter','Helvetica Neue','PingFang SC','Noto Sans CJK SC',sans-serif"
SERIF = "'Songti SC','Noto Serif CJK SC','Baskerville','Georgia',serif"
MONO = "'Menlo','SFMono-Regular',monospace"


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def make_cotton_tile(size: int = 256) -> bytes:
    rng = random.Random(2026)
    rows = []
    for y in range(size):
        laid = int(2.6 * math.sin(y * 2 * math.pi / 8.0))
        row = bytearray([0])
        for x in range(size):
            d = laid + rng.randint(-4, 4)
            row.extend((min(255, 249 + d), min(255, 248 + d), min(255, 244 + d)))
        rows.append(bytes(row))
    raw = b"".join(rows)
    def chunk(tag: bytes, payload: bytes) -> bytes:
        return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", zlib.crc32(tag + payload) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b"")


def svg(body: str, w: int = 4200, h: int = 2300) -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'


def paper(tile_rid: int, w: int = 4200, h: int = 2300) -> str:
    return (
        f'<defs><pattern id="paper" width="512" height="512" patternUnits="userSpaceOnUse">'
        f'<image width="512" height="512" href="__GT_RESOURCE_{tile_rid}__"/></pattern></defs>'
        f'<rect width="{w}" height="{h}" fill="#fdfdfa"/><rect width="{w}" height="{h}" fill="url(#paper)" opacity="0.5"/>'
    )


def build() -> None:
    cfg = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
    DIST.mkdir(parents=True, exist_ok=True)
    resources: list[dict] = [{} for _ in range(20)]

    def add_bytes(data: bytes, mime: str) -> int:
        rid = len(resources)
        resources.append({"mime": mime, "data": b64(data)})
        return rid

    def add_img(fn: str) -> int:
        p = ASSETS / fn
        mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
        return add_bytes(p.read_bytes(), mime)

    tile = add_bytes(make_cotton_tile(), "image/png")
    pano = add_img("cover-panorama.jpg")
    still = add_img("still-life.jpg")
    hero = add_img("card-back-hero.jpg")
    prods = {p["file"]: add_img(p["file"]) for p in cfg["products_left"] + cfg["products_right"]}

    def cover(front: bool, width: int = 4200, panorama: bool = False, offset: int | None = None) -> str:
        off = (0 if panorama or not front else 4300) if offset is None else offset
        out = [paper(tile, width), f'<g transform="translate({-off} 0)">',
               f'<image width="8500" height="2300" href="__GT_RESOURCE_{pano}__" preserveAspectRatio="xMidYMid slice"/>',
               '<rect width="8500" height="2300" fill="#0b1015" opacity="0.24"/>']
        if front or panorama:
            out.append(f'<text x="6400" y="1180" text-anchor="middle" fill="#fff" font-family="{SANS}" font-size="118" letter-spacing="26">{escape(cfg["brand"])}</text>')
            out.append(f'<text x="6400" y="1310" text-anchor="middle" fill="#fff" opacity="0.86" font-family="{SANS}" font-size="38" letter-spacing="10">{escape(cfg["cover_sub"])}</text>')
        out.append("</g>")
        return svg("".join(out), width)

    def hinge(w: int) -> str:
        return svg(paper(tile, w) + f'<path d="M1 0V2300M{w-1} 0V2300" stroke="#cfcfc7" stroke-width="1.5"/>', w)

    def family(items: list[dict], label: str) -> str:
        out = [paper(tile),
               f'<text x="210" y="236" fill="#9c8353" font-family="{SANS}" font-size="48" letter-spacing="8">{escape(cfg["family_kicker"])}</text>',
               f'<text x="210" y="476" fill="#1f2120" font-family="{SERIF}" font-size="146">{escape(cfg["family_title"])}</text>',
               f'<text x="3990" y="424" text-anchor="end" fill="#5d605d" font-family="{SANS}" font-size="56">{escape(cfg["brand"])} / {label}</text>',
               '<line x1="210" y1="646" x2="3990" y2="646" stroke="#b4b6af" stroke-width="2"/>']
        for item, cx in zip(items, [682.5, 1627.5, 2572.5, 3517.5]):
            out.append(f'<text x="{cx}" y="772" text-anchor="middle" fill="#9c8353" font-family="{MONO}" font-size="38">NO. {escape(item["no"])}</text>')
            out.append(f'<image x="{cx-410}" y="820" width="820" height="820" href="__GT_RESOURCE_{prods[item["file"]]}__" preserveAspectRatio="xMidYMid meet" style="mix-blend-mode:multiply"/>')
            out.append(f'<text x="{cx}" y="1792" text-anchor="middle" fill="#1f2120" font-family="{SANS}" font-size="68" font-weight="500">{escape(item["name"])}</text>')
            out.append(f'<text x="{cx}" y="1912" text-anchor="middle" fill="#5d605d" font-family="{SERIF}" font-size="50">{escape(item["sub"])}</text>')
        return svg("".join(out))

    def center() -> str:
        out = [paper(tile),
               f'<text x="210" y="236" fill="#9c8353" font-family="{SANS}" font-size="48" letter-spacing="8">{escape(cfg["center_kicker"])}</text>',
               f'<text x="210" y="476" fill="#1f2120" font-family="{SERIF}" font-size="146">{escape(cfg["center_title"])}</text>',
               '<line x1="210" y1="646" x2="3990" y2="646" stroke="#b4b6af" stroke-width="2"/>',
               '<defs><clipPath id="c"><rect x="210" y="770" width="800" height="1080" rx="6"/></clipPath></defs>',
               f'<image x="210" y="770" width="800" height="1080" href="__GT_RESOURCE_{still}__" preserveAspectRatio="xMidYMid slice" clip-path="url(#c)"/>']
        y = 870
        for para in cfg["center_paragraphs"]:
            for ln in para:
                out.append(f'<text x="1160" y="{y}" fill="#303330" font-family="{SERIF}" font-size="60">{escape(ln)}</text>')
                y += 92
            y += 42
        for i, q in enumerate(cfg["center_quote"]):
            out.append(f'<text x="1160" y="{1920 + i*112}" fill="#1f2120" font-family="{SERIF}" font-size="78">{escape(q)}</text>')
        return svg("".join(out))

    def spread(pairs: list[tuple[int, int]]) -> str:
        x, out = 0, []
        for rid, w in pairs:
            out.append(f'<image x="{x}" y="0" width="{w}" height="2300" href="__GT_RESOURCE_{rid}__"/>')
            x += w
        return svg("".join(out), x)

    svgs = {
        4: svg(paper(tile) + f'<text x="210" y="232" fill="#1f2120" font-family="{SERIF}" font-size="132">随卡礼遇</text>'),
        5: family(cfg["products_left"], "01—04"),
        6: center(),
        7: cover(True),
        8: cover(False),
        9: hinge(100),
        10: cover(False, 100, False, 4200),
        11: hinge(60),
        12: hinge(60),
        13: svg(paper(tile, 3840, 2160) + f'<text x="240" y="340" fill="#1f2120" font-family="{SERIF}" font-size="140">横向三折结构 · 638 × 115 mm</text>', 3840, 2160),
        14: family(cfg["products_right"], "05—08"),
        15: svg(f'<rect width="3924" height="920" fill="#eceee9"/><text x="1962" y="420" text-anchor="middle" fill="#1f2120" font-family="{SANS}" font-size="172">{escape(cfg["pocket_en"])}</text><text x="1962" y="638" text-anchor="middle" fill="#5d605d" font-family="{SERIF}" font-size="66">{escape(cfg["pocket_cn"])}</text>', 3924, 920),
        17: svg(paper(tile, 4320, 2280) + f'<rect x="72" y="72" width="4176" height="2136" rx="16" fill="none" stroke="#b4b6af" stroke-width="3"/><text x="2160" y="1080" text-anchor="middle" fill="#1f2120" font-family="{SANS}" font-size="150" letter-spacing="24">{escape(cfg["brand"])}</text><text x="2160" y="1280" text-anchor="middle" fill="#5d605d" font-family="{SERIF}" font-size="72">{escape(cfg["pocket_cn"])}</text>', 4320, 2280),
        18: svg(f'<rect width="4320" height="2280" fill="#fdfdfa"/><image x="1220" y="420" width="1880" height="1780" href="__GT_RESOURCE_{hero}__" preserveAspectRatio="xMidYMid meet" style="mix-blend-mode:multiply"/><text x="2160" y="340" text-anchor="middle" fill="#1f2120" font-family="{SANS}" font-size="168">{escape(cfg["brand"])} · Edition</text>', 4320, 2280),
    }
    svgs[19] = svg('<image x="0" y="0" width="4200" height="2300" href="__GT_RESOURCE_4__"/><image x="450" y="480" width="3300" height="1742" href="__GT_RESOURCE_17__"/><image x="138" y="1380" width="3924" height="920" href="__GT_RESOURCE_15__"/>')
    svgs[16] = spread([(5, 4200), (9, 100), (14, 4200)])
    svgs[2] = cover(True, 8500, True)
    svgs[0] = spread([(5, 4200), (9, 100), (6, 4200), (11, 60), (19, 4200)])
    svgs[1] = spread([(14, 4200), (12, 60), (8, 4200), (10, 100), (7, 4200)])
    svgs[3] = svg('<rect width="3840" height="2160" fill="#f1f0eb"/><image x="232" y="320" width="3376" height="608" href="__GT_RESOURCE_0__"/><image x="232" y="1140" width="3376" height="608" href="__GT_RESOURCE_1__"/>', 3840, 2160)

    for rid, content in svgs.items():
        resources[rid] = {"mime": "image/svg+xml", "svg": content}

    template = (EDITABLE / "template.html").read_text(encoding="utf-8")
    shell = (EDITABLE / "shell.html").read_text(encoding="utf-8")
    pack = {"template": b64(template.encode("utf-8")), "resources": resources}
    pack_json = json.dumps(pack, ensure_ascii=False, separators=(",", ":")).replace("<", "\u003c")
    out_html = shell.replace("__FOLD_REFERENCE_PACK_V1__", pack_json)
    (DIST / "index.html").write_text(out_html, encoding="utf-8")
    print(f"Built open-source starter brochure: {DIST / 'index.html'} ({len(out_html.encode('utf-8'))/1024/1024:.2f} MB)")


if __name__ == "__main__":
    build()
