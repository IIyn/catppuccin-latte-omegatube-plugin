#!/usr/bin/env python3
"""Renders every image of the Catppuccin Latte plugin into images/ (needs numpy and Pillow).

Each image is plain RGBA. Names ending in .9.png are nine-patches: a 1 px border marks the part that stretches
(top / left) and the content area (bottom / right), so the app can draw them at any size without blurring the
corners. Tizen 5.5 has no rounded corners, shadows or blur, so all of that is baked in here.

Usage: python3 tools/make_images.py
"""
import os

import numpy as np
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), "..", "images")
SS = 4   # supersampling for anti-aliasing

# Catppuccin Latte (https://catppuccin.com/palette, MIT)
BASE = (239, 241, 245)
MANTLE = (230, 233, 239)
PINK = (234, 118, 203)
TEXT = (76, 79, 105)


def mix(a, b, t):
    return tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(3))


BLUSH = mix(BASE, PINK, 0.12)    # the faintest pink: panels at rest
PETAL = mix(BASE, PINK, 0.25)    # lit panels, the menu chip


def rounded_alpha(w, h, radius, inset=0.0):
    """Coverage (0..1) of a rounded rectangle inset by `inset` px in a w x h image, anti-aliased."""
    ys, xs = np.mgrid[0:h * SS, 0:w * SS]
    px, py = (xs + 0.5) / SS, (ys + 0.5) / SS
    hw, hh = w / 2.0 - inset, h / 2.0 - inset
    qx = np.abs(px - w / 2.0) - (hw - radius)
    qy = np.abs(py - h / 2.0) - (hh - radius)
    dist = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - radius
    inside = (dist <= 0).astype(np.float64)
    return inside.reshape(h, SS, w, SS).mean(axis=(1, 3))


def rgba(color, alpha):
    img = np.zeros(alpha.shape + (4,), np.uint8)
    img[..., :3] = color
    img[..., 3] = np.clip(alpha * 255 + 0.5, 0, 255).astype(np.uint8)
    return Image.fromarray(img, "RGBA")


def panel(size, radius, fill, fill_a, rim, rim_a, rim_w):
    """A rounded panel: a fill and a rim of rim_w px, composited."""
    outer = rounded_alpha(size, size, radius)
    inner = rounded_alpha(size, size, max(radius - rim_w, 0.5), inset=rim_w)
    rim_cov = np.clip(outer - inner, 0, 1) * rim_a
    fill_cov = inner * fill_a
    alpha = rim_cov + fill_cov * (1 - rim_cov)
    safe = np.maximum(alpha, 1e-6)
    img = np.zeros((size, size, 4), np.uint8)
    for k in range(3):
        img[..., k] = np.clip((rim[k] * rim_cov + fill[k] * fill_cov * (1 - rim_cov)) / safe + 0.5, 0, 255)
    img[..., 3] = np.clip(alpha * 255 + 0.5, 0, 255).astype(np.uint8)
    return Image.fromarray(img, "RGBA")


def nine_patch(content, fixed):
    """Adds the 1 px nine-patch border: the middle (size - 2 * fixed) stretches, the corners stay."""
    w, h = content.size
    out = Image.new("RGBA", (w + 2, h + 2), (0, 0, 0, 0))
    out.paste(content, (1, 1))
    black = (0, 0, 0, 255)
    for x in range(1 + fixed, 1 + w - fixed):
        out.putpixel((x, 0), black)
        out.putpixel((x, h + 1), black)
    for y in range(1 + fixed, 1 + h - fixed):
        out.putpixel((0, y), black)
        out.putpixel((w + 1, y), black)
    return out


def blurred(alpha, sigma):
    r = int(sigma * 3)
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2)
    k /= k.sum()
    a = np.apply_along_axis(lambda row: np.convolve(row, k, mode="same"), 1, alpha)
    return np.apply_along_axis(lambda col: np.convolve(col, k, mode="same"), 0, a)


def dither(a, seed):
    """A little noise so 8-bit gradients do not band on the TV."""
    return a + np.random.default_rng(seed).uniform(-0.5, 0.5, a.shape) / 255


def save(img, name):
    img.save(os.path.join(OUT, name), optimize=True)
    print("wrote images/" + name)


def main():
    os.makedirs(OUT, exist_ok=True)

    # theme.json surfaces: soft pastel panels and pills, a pink rim when lit (focused).
    save(nine_patch(panel(72, 28, BLUSH, 0.94, mix(BASE, PINK, 0.35), 0.9, 1.5), 32), "panel.9.png")
    save(nine_patch(panel(72, 28, PETAL, 0.98, PINK, 1.0, 3.0), 32), "panel_lit.9.png")
    save(nine_patch(panel(80, 36, BLUSH, 0.94, mix(BASE, PINK, 0.35), 0.9, 1.5), 38), "pill.9.png")
    save(nine_patch(panel(80, 36, PETAL, 0.98, PINK, 1.0, 3.0), 38), "pill_lit.9.png")

    # cards.json: a rounder thumbnail mask (white, the alpha does the work), a pink shadow, a pink outline and the
    # focused title's panel. The mask is stretched to the thumbnail, the others are nine-patches.
    save(rgba((255, 255, 255), rounded_alpha(400, 225, 30)), "card_mask.png")
    size, margin = 136, 36
    shape = rounded_alpha(size, size, 24, inset=margin)
    save(nine_patch(rgba(mix(PINK, TEXT, 0.35), np.clip(dither(blurred(shape, 11.0) * 0.5, 3), 0, 1)), 60),
         "card_shadow.9.png")
    save(nine_patch(panel(64, 26, BASE, 0.0, PINK, 1.0, 3.0), 30), "card_ring.9.png")
    save(nine_patch(panel(48, 18, BASE, 0.93, BASE, 0.0, 0.0), 22), "card_info.9.png")

    # rail.json: the folded menu's chip and the fade behind the open menu (cream, from the screen edge).
    save(nine_patch(panel(72, 32, PETAL, 0.92, mix(BASE, PINK, 0.4), 1.0, 1.5), 34), "menu_chip.9.png")
    x = np.arange(320) / 319.0
    a = np.where(x < 0.7, 0.9, 0.9 * np.clip(1 - (x - 0.7) / 0.3, 0, 1) ** 1.5)
    save(rgba(BASE, dither(np.tile(a, (32, 1)), 1)), "menu_fade.png")

    # home.json hero: cream fades over the backdrop picture / video, so the dark title stays legible.
    x = np.arange(480) / 479.0
    a = np.clip(1 - x / 0.55, 0, 1) ** 1.2 * 0.97
    save(rgba(BASE, dither(np.tile(a, (16, 1)), 2)), "hero_left.png")
    y = np.arange(270) / 269.0
    a = 0.95 * y ** 1.6
    save(rgba(BASE, dither(np.tile(a[:, None], (1, 16)), 3)), "hero_bottom.png")

    # home.json fades over the rows band (left / right screen edges, under the first row).
    def edge(w, h, solid_left):
        xs = np.arange(w) / (w - 1.0)
        row = (1 - xs) if solid_left else xs
        ys = np.arange(h) / (h - 1.0)
        col = np.clip(ys / 0.25, 0, 1)   # fades in from the top of the band
        return rgba(BASE, np.clip(dither(np.outer(col, row) * 0.96, 4), 0, 1))
    save(edge(340, 620, True), "fade_left.png")
    save(edge(260, 620, False), "fade_right.png")
    y = np.arange(320) / 319.0
    a = 0.96 * (3 * y ** 2 - 2 * y ** 3)
    save(rgba(BASE, dither(np.tile(a[:, None], (1, 16)), 5)), "fade_bottom.png")


if __name__ == "__main__":
    main()
