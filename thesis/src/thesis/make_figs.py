"""Prepare the simulation figures: crop GUI chrome and annotate the marker detection."""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
FIG = ROOT / "assets" / "figures"
ORIG = ROOT / "assets" / "figures_orig"
FRAMES = ROOT / "assets" / "frames"


def crop(src: Path, box, out: Path, scale=1):
    im = Image.open(src).convert("RGB").crop(box)
    if scale != 1:
        im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)
    im.save(out, optimize=True)
    print(f"{src.name} -> {out.name} {Image.open(out).size}")


def otsu(gray: np.ndarray) -> int:
    hist, _ = np.histogram(gray.astype(np.uint8), bins=256, range=(0, 256))
    total = gray.size
    sum_all = float(np.dot(np.arange(256), hist))
    sum_b = 0.0
    w_b = 0.0
    best_t, best_var = 0, -1.0
    for t in range(256):
        w_b += hist[t]
        if w_b == 0:
            continue
        w_f = total - w_b
        if w_f == 0:
            break
        sum_b += t * hist[t]
        m_b = sum_b / w_b
        m_f = (sum_all - sum_b) / w_f
        var = w_b * w_f * (m_b - m_f) ** 2
        if var > best_var:
            best_var, best_t = var, t
    return best_t


def annotate_marker(src: Path, out: Path):
    im = Image.open(src).convert("RGB")
    a = np.asarray(im).copy()
    gray = np.asarray(im).astype(np.float64).mean(axis=2)
    t = otsu(gray)
    mask = gray <= t
    mask[0, :] = mask[-1, :] = False
    mask[:, 0] = mask[:, -1] = False

    # remove the debug rectangle drawn on the frame border by the demo node
    a[0, :] = a[1, :]
    a[-1, :] = a[-2, :]
    a[:, 0] = a[:, 1]
    a[:, -1] = a[:, -2]

    ys, xs = np.nonzero(mask)
    cx, cy = xs.mean(), ys.mean()

    er = mask.copy()
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        er &= np.roll(np.roll(mask, dy, axis=0), dx, axis=1)
    boundary = mask & ~er
    thick = boundary.copy()
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        thick |= np.roll(np.roll(boundary, dy, axis=0), dx, axis=1)
    a[thick] = (0, 150, 0)

    h, w = gray.shape
    icx, icy = w // 2, h // 2

    def cross(px, py, size, colour, gap=3, width=2):
        for x in range(px - size, px + size + 1):
            if 0 <= x < w and abs(x - px) >= gap:
                a[max(0, py - width // 2):py + width // 2 + 1, x] = colour
        for y in range(py - size, py + size + 1):
            if 0 <= y < h and abs(y - py) >= gap:
                a[y, max(0, px - width // 2):px + width // 2 + 1] = colour

    cross(icx, icy, 34, (30, 60, 200))
    cross(int(round(cx)), int(round(cy)), 22, (0, 120, 0))

    Image.fromarray(a).save(out, optimize=True)
    print(f"{out.name}: threshold={t} centroid=({cx:.1f},{cy:.1f}) centre=({icx},{icy})")


def main():
    crop(ORIG / "fig_scara_ef_camera.png", (9, 44, 432, 318), FIG / "fig_scara_ef_camera.png")
    crop(ORIG / "fig_scara_cell.png", (2, 66, 354, 566), FIG / "fig_scara_cell.png")
    crop(FRAMES / "litho_008.png", (471, 118, 737, 458), FIG / "fig_litho_sim.png", scale=2)
    annotate_marker(ROOT / "assets" / "source_repo" / "litho_ai" / "demos" / "autoalignment_img.png",
                    FIG / "fig_autoalignment.png")


if __name__ == "__main__":
    main()
