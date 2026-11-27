#!/usr/bin/env python3
"""Make safe-zone and cover-crop overlays (SVG, and PNG when a converter is installed) from zones.json.

    python3 make_overlays.py                 # writes ./overlays/
    python3 make_overlays.py --out my-dir    # writes somewhere else

Change a number in zones.json and run it again. Python 3 only, no packages. PNGs need
rsvg-convert (librsvg) or ImageMagick's magick on your PATH; without them you get the SVGs.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHADE = "rgba(230,40,40,0.38)"
LINE = "#22c55e"


def text(x, y, s, size=36, anchor="middle"):
    return (
        f'<text x="{x}" y="{y}" font-family="Helvetica, Arial, sans-serif" font-size="{size}" '
        f'font-weight="700" fill="#ffffff" stroke="#000000" stroke-width="5" paint-order="stroke" '
        f'text-anchor="{anchor}">{s}</text>'
    )


def platform_svg(z, W, H):
    L, T, R, B = z["left"], z["top"], W - z["right"], H - z["bottom"]
    cuts = z.get("cutouts", [])
    shade = f"M0 0H{W}V{H}H0Z M{L} {T}H{R}V{B}H{L}Z"
    for c in cuts:  # evenodd: a cut-out inside the clear box is shaded again
        shade += f" M{c['x']} {c['y']}h{c['w']}v{c['h']}h{-c['w']}Z"
    # The clear area's outline. Cut-outs here sit in the box's lower right corner.
    pts = [(L, T), (R, T)]
    for c in cuts:
        pts += [(R, c["y"]), (c["x"], c["y"]), (c["x"], B)]
    pts += [(R, B)] if not cuts else []
    pts += [(L, B)]
    outline = " ".join(f"{x},{y}" for x, y in pts)
    nums = f"top {z['top']}  bottom {z['bottom']}  left {z['left']}  right {z['right']} px"
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        f'<path d="{shade}" fill="{SHADE}" fill-rule="evenodd"/>',
        f'<polygon points="{outline}" fill="none" stroke="{LINE}" stroke-width="6"/>',
        text(W / 2, max(T / 2, 60), z["label"]),
        text(W / 2, max(T / 2, 60) + 48, "keep words, faces and logos inside the green line", 28),
        text(W / 2, H - z["bottom"] / 2, nums, 30),
        "</svg>",
    ])


def covers_svg(c, W, H):
    colours = ["#38bdf8", "#facc15", "#f472b6"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    tightest = max(c["crops"], key=lambda k: k["y0"])
    out.append(f'<path d="M0 0H{W}V{tightest["y0"]}H0Z M0 {tightest["y1"]}H{W}V{H}H0Z" fill="{SHADE}"/>')
    for i, k in enumerate(c["crops"]):
        col = colours[i % len(colours)]
        for y in (k["y0"], k["y1"]):
            out.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{col}" stroke-width="5" stroke-dasharray="24 14"/>')
        label_y = k["y0"] - 12 if i != 2 else k["y1"] + 40  # the third label goes under its foot line
        out.append(text(24, label_y, f'{k["what"]}: y {k["y0"]} to {k["y1"]}', 26, "start").replace('fill="#ffffff"', f'fill="{col}"'))
    core = c["core"]
    out.append(f'<rect x="{core["x0"]}" y="{core["y0"]}" width="{core["x1"] - core["x0"]}" height="{core["y1"] - core["y0"]}" fill="none" stroke="{LINE}" stroke-width="6"/>')
    out.append(text(W / 2, core["y0"] + 50, "cover core: words, faces and logos here", 30))
    out.append("</svg>")
    return "\n".join(out)


def to_png(svg_path):
    png = svg_path.with_suffix(".png")
    if shutil.which("rsvg-convert"):
        cmd = ["rsvg-convert", str(svg_path), "-o", str(png)]
    elif shutil.which("magick"):
        cmd = ["magick", "-background", "none", str(svg_path), str(png)]
    else:
        return None
    subprocess.run(cmd, check=True)
    return png


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else HERE / "overlays"
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads((HERE / "zones.json").read_text())
    W, H = data["frame"]["width"], data["frame"]["height"]
    files = {out / f"{name}-1080x1920.svg": platform_svg(z, W, H) for name, z in data["platforms"].items()}
    # The cover overlay belongs to the cover-crop skill when it sits beside this one.
    covers = HERE.parent / "cover-crop" / "overlays"
    files[(covers if covers.is_dir() else out) / "cover-crops-1080x1920.svg"] = covers_svg(data["covers"], W, H)
    for p, svg in files.items():
        p.write_text(svg)
        png = to_png(p)
        print(f"wrote {p}" + (f" and {png.name}" if png else " (no PNG: install librsvg or ImageMagick)"))


if __name__ == "__main__":
    main()
