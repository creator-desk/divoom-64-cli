"""The Orion Nebula: rose and teal gas opened like a cave around four young white stars, with dark dust curling in front and small new stars lighting inside it. Part of the Galaxies and Nebulae series.

The picture: we look into a hollow that four hot stars have blown in the face of a dark cloud. Its far wall is teal, brightest near the stars, where it goes to pale cream; its folds go through lilac and violet to rose on the near rims. The wall is lit from inside: every fold has a bright lip and falls away behind it, the light reaches further on some sides than on others, and the hollow stands open at the lower left, where the gas thins out into space. The dust is the nearest thing: a dark bank fills the right side, hangs over the hollow as a ragged roof and curls round under the stars, crisp against the light, with a thin lit edge where it faces them. The four stars, the Trapezium, are an uneven quadrilateral of white points; the brightest is two pixels tall.

The story, one a loop: the dust lies dark; then three small gold stars light inside it one after another, each building over a second, warming the dust and the gas beside it; they settle to a steadier glow and sink slowly back into the dark. The gas breathes a little all the while.

Facts: the Trapezium's stars stand in their true arrangement (A, B, C and D at 13 and 17 and 13 arcseconds from C, the brightest), with the sky turned about 105 degrees clockwise from north up and never mirrored; so the dark bay, which comes in from the north-east, enters from the upper right, the straight bright edge in the south-east lies at the upper left, and the open south-west side is at the lower left. Oxygen glows blue-green near the stars and hydrogen rose further out. New stars do form in the dust behind and beside the hollow. Bent: the four stars are drawn about three times too far apart for the gas, the colours are stronger than the eye sees, the dust curls further round than the real bay, and a new star takes far longer than a second to light and does not go out again.

For the later nebulae: gas(step, hue) mixes gx_rose and gx_teal by way of gx_orion_mid. Helpers of its own: ridge, thread, gas, Cave (the nebula's own coordinates), beyond (a fold's lip), outline and inside (a sheet of dust), lit, birth, still.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'orion-nebula'
FRAMES, SPEED = 48, 200
META = {"title": "The Orion Nebula", "category": "nature",
        "description": "The Orion Nebula: rose and teal gas opened like a cave around four young white stars, dark dust curling in front, while three small new stars light one after another. #nebula #space #pixelart"}
# the series' light pair, for dark space: a clock in warm cream and a date in pale rose
TEXT_LIGHT = ('#FFF3DC', '#F6BFD6')
# the series' dark pair, for a bright field (a wall of glowing gas): a clock in violet ink and a date in deep wine
TEXT = ('#0C0A2C', '#460A2C')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # open space: violet black (0-1), deep violet blue (2-5), violet haze (6-8), pale haze (9-10)
    'gx_space': pk.make_ramp(['#07061A', '#120F33', '#1E1A4C', '#302A6C', '#4C4694', '#7C78BE']),
    # stars: dim violet grey (0-2), lilac grey (3-5), white (6-8), warm white (9-10)
    'gx_star': pk.make_ramp(['#221E4C', '#544E88', '#9690C4', '#DCDAF2', '#FFF8EA']),
    # old stars, a galaxy's core: plum (0-1), mauve brown (2-3), amber (4-5), gold (6-7), pale gold (8-9), cream (10)
    'gx_gold': pk.make_ramp(['#2A1B48', '#5E3A58', '#A8643E', '#E09C46', '#FFD27E', '#FFF6D8']),
    # young stars, a spiral arm: violet blue (0-2), blue (3-5), light blue (6-8), blue white (9-10)
    'gx_arm': pk.make_ramp(['#1E1A4C', '#2C3A86', '#4468C0', '#7CA4EA', '#B8D6FC', '#F0F8FF']),
    # glowing hydrogen: wine (0-1), deep rose (2-4), rose (5-7), pale rose (8-9), blush white (10)
    'gx_rose': pk.make_ramp(['#2A123C', '#661E56', '#B0386E', '#EC6C90', '#FFAEBC', '#FFEAE8']),
    # glowing oxygen: ink teal (0-1), deep teal (2-4), teal (5-7), pale teal (8-9), mint white (10)
    'gx_teal': pk.make_ramp(['#0E1A3C', '#12485E', '#1E8088', '#54BCB2', '#A4E6D4', '#EAFFF4']),
    # dust in front of light: violet black (0-2), umber plum (3-5), rust brown (6-8), lit tan (9-10)
    'gx_dust': pk.make_ramp(['#0C081E', '#1E1230', '#3A2038', '#643A3E', '#9C6448', '#D6A270']),
    # this nebula's own: where rose and teal meet. Ink violet (0-1), violet (2-4), lilac (5-6), rose cream (7-8), cream (9-10)
    'gx_orion_mid': pk.make_ramp(['#1A1240', '#3C2A74', '#7450A4', '#B88CC0', '#F4D2C4', '#FFF8E8']),
})
GX = ('gx_space', 'gx_star', 'gx_gold', 'gx_arm', 'gx_rose', 'gx_teal', 'gx_dust')
# the lowest step of each ramp that may lie behind TEXT, and the highest that may lie behind TEXT_LIGHT, at 4.55:1 or better (None: no step may)
SAFE = {'gx_space': None, 'gx_star': 4.6, 'gx_gold': 4.9, 'gx_arm': 5.2, 'gx_rose': 5.6, 'gx_teal': 4.9, 'gx_dust': 8.9}
SAFE_LIGHT = {'gx_space': 8.3, 'gx_star': 2.5, 'gx_gold': 2.7, 'gx_arm': 3.0, 'gx_rose': 3.3, 'gx_teal': 2.8, 'gx_dust': 6.8}


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix) * 127.1 + np.asarray(iy) * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps, as float RGB."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def quant(v, per=4):
    """Round to 1/per: quarter steps for wide smooth fields keep the palette small and every change gentle."""
    return np.round(np.asarray(v) * per) / per


def over(im, colour, alpha):
    """Lay colour (an array or one RGB) over im by alpha (an array), in place."""
    a = np.clip(alpha, 0, 1)[..., None]
    im[:] = im * (1 - a) + np.asarray(colour, float) * a


FINE = 3                              # each pixel is the mean of FINE x FINE samples


def down(a):
    """Samples to pixels: the mean of each FINE x FINE block."""
    return a.reshape(N, FINE, N, FINE).mean(axis=(1, 3))


def clean(a, low=0.09):
    """Cut the faint tail off an alpha, so that a glow ends on plain space and leaves no blotches there."""
    return np.clip((np.asarray(a) - low) / (1 - low), 0, 1)


def bell(x, w):
    return np.exp(-(x / w) ** 2)


def ridge(x, y, scale, seed):
    """Ridged noise in 0..1: sharp crests with soft hollows between, bent by a wider noise so that no crest runs straight."""
    bx = x + 0.9 * scale * (vn(x, y, scale * 1.7, seed + 50) - 0.5)
    by = y + 0.9 * scale * (vn(x, y, scale * 1.7, seed + 51) - 0.5)
    return 1 - np.abs(2 * vn(bx, by, scale, seed) - 1)


def thread(x, y, scale, seed, width):
    """Fine threads: the level line of a bent noise, a hair wide, 0..1."""
    bx = x + 1.2 * scale * (vn(x, y, scale * 0.8, seed + 60) - 0.5)
    by = y + 1.2 * scale * (vn(x, y, scale * 0.8, seed + 61) - 0.5)
    n = vn(bx, by, scale, seed)
    gy, gx = np.gradient(n, y[1, 0] - y[0, 0], x[0, 1] - x[0, 0])
    return bell((n - 0.5) / np.maximum(np.hypot(gx, gy), 0.02), width)


def gas(step, hue):
    """The colour of glowing gas: step 0..10 is how bright it is, hue 0..1 runs from rose (hydrogen) to teal (oxygen) by way of gx_orion_mid, which is violet where the gas is dim and cream where it is bright."""
    h = np.clip(hue, 0, 1)[..., None] * 2
    mid = colours('gx_orion_mid', step)
    return np.where(h < 1, colours('gx_rose', step) * (1 - h) + mid * h, mid * (2 - h) + colours('gx_teal', step) * (h - 1))


# The folds of the wall, from the far one to the near one: the lip of each as (angle in degrees from the right, anticlockwise; distance from the hollow's middle), then its brightest step at the lip, how far the light runs out over it, the step it falls to, its hue at the lip and how fast that goes to rose.
FOLDS = (
    dict(lip=((0, 60), (120, 34), (150, 22), (180, 17), (205, 15), (235, 14), (262, 22), (290, 60)), span=(170, 200, 226, 252), top=6.6, run=4.0, low=3.6, hue=0.95, fade=0.045, seed=560),
    dict(lip=((0, 70), (150, 33), (185, 27), (215, 29), (245, 27), (270, 40)), span=(176, 200, 236, 262), top=4.8, run=4.5, low=2.6, hue=0.62, fade=0.05, seed=540),
    dict(lip=((0, 23), (40, 21), (62, 17), (85, 15), (104, 12.5), (120, 7.5), (134, 13.5), (148, 11.5), (166, 24), (185, 40), (215, 60), (245, 40), (272, 15), (300, 14), (318, 16), (335, 21)), top=6.8, run=5.0, low=3.2, hue=0.60, fade=0.06, seed=100),
    dict(lip=((0, 22), (40, 24), (75, 20), (100, 16), (125, 15), (145, 21), (168, 34), (182, 38), (200, 44), (222, 70), (240, 70), (262, 30), (285, 20), (325, 20)), top=6.8, run=5.0, low=2.6, hue=0.24, fade=0.03, seed=200),
    dict(lip=((0, 34), (40, 28), (80, 24), (115, 25), (140, 30), (160, 33), (178, 41), (200, 58), (250, 70), (275, 33), (300, 27), (325, 28)), top=5.0, run=6.0, low=1.2, hue=0.10, fade=0.02, seed=300),
)
# The dark bay: sheets of dust nearer than all the gas, the far one first, each as a closed outline of (x, y) points from the stars: in from the right, over the hollow as a ragged overhang, and down its right side
DUST = (
    dict(line=((-17, -15.5), (-13, -17), (-7, -16.5), (-3, -15), (2, -13.5), (6, -10.5), (7.5, -7), (11.5, -6), (12.5, -2.5), (16, -1.5), (17, 2), (15, 4.5), (14.5, 8), (9.5, 9.5), (6, 12), (0.5, 12.5), (-3.5, 15.5), (1.5, 15), (7, 14.5), (12, 12.5), (17, 13), (20.5, 14.5), (25.5, 14.5), (29.5, 21), (33, 28), (40, 44), (64, 44), (64, -18), (38, -25), (27, -26), (17, -23), (8, -21), (0, -20.5), (-8, -21), (-13, -19)), edge=7.6, low=2.8, seed=600),
    dict(line=((-24, -11), (-22, -14.5), (-19.5, -15), (-21, -12)), edge=5.0, low=2.4, seed=620),
    dict(line=((64, -13), (44, -20), (33, -21), (25, -19.5), (22.5, -15), (26, -9.5), (29.5, -5), (27.5, 0.5), (29, 6), (33.5, 11), (36, 19), (43, 28), (50, 44), (64, 44)), edge=5.6, low=1.7, seed=640),
)
# The four stars at the heart, from the brightest: (x, y, step, the side of a dimmer second pixel, how far it lights the gas)
FOUR = ((-3, -1, 10.0, 'v', 3.4), (1, -5, 9.6, 'h', 2.4), (-1, 4, 9.4, '', 2.6), (3, 2, 9.0, '', 1.8))
LIGHT = (0.0, 0.0)
PLAN = {
    True: dict(at=(33.0, 31.0, 1.0), stars=((5, 5, 7.4, 'v'), (12, 58, 5.4, ''), (57, 60, 6.6, 'h'), (20, 62, 3.8, ''))),
    False: dict(at=(33.0, 47.0, 0.80), stars=((4, 10, 7.4, 'v'), (60, 14, 5.4, ''), (6, 27, 4.4, ''), (58, 3, 3.8, ''))),
}
# The new stars, in the order they light: (x, y, the pose the first light starts, how far it reaches)
NEW = ((23.0, -14.0, 3.0, 7.5), (-5.0, -18.0, 8.0, 6.0), (27.0, 1.5, 12.0, 6.5))


class Cave:
    """The nebula's own coordinates at FINE x FINE samples a pixel: x right and y down from the four stars, in the art's pixels."""

    def __init__(self, cx, cy, scale):
        o = (np.arange(N * FINE) + 0.5) / FINE
        self.x, self.y = np.meshgrid((o - cx) / scale, (o - cy) / scale)
        self.cx, self.cy, self.scale = cx, cy, scale
        self.d = 1 / FINE / scale

    def warp(self, wide, fine, seed):
        x, y = self.x, self.y
        return (x + wide * (vn(x, y, 10, seed) - 0.5) + fine * (vn(x, y, 3.8, seed + 1) - 0.5),
                y + wide * (vn(x, y, 10, seed + 2) - 0.5) + fine * (vn(x, y, 3.8, seed + 3) - 0.5))


def beyond(c, lip, seed):
    """How far each sample lies outside a fold's lip, in pixels (negative inside)."""
    px, py = c.warp(9, 4.5, seed)
    th = np.degrees(np.arctan2(-py, px)) % 360
    a = [q[0] for q in lip] + [360]
    r = [q[1] for q in lip] + [lip[0][1]]
    return np.hypot(px, py) - np.interp(th, a, r)


def outline(line, steps=6):
    """A smooth closed curve through the points."""
    p = np.array(line, float)
    out = []
    for i in range(len(p)):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % len(p)], p[(i + 2) % len(p)]
        for t in np.arange(steps) / steps:
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


def inside(x, y, line):
    """How far each sample lies inside a closed outline, in pixels (negative outside)."""
    p = outline(line)
    best, odd = np.full(x.shape, 1e9), np.zeros(x.shape, bool)
    for (x0, y0), (x1, y1) in zip(p, np.roll(p, -1, axis=0)):
        dx, dy = x1 - x0, y1 - y0
        t = np.clip(((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy), 0, 1)
        best = np.minimum(best, np.hypot(x - x0 - t * dx, y - y0 - t * dy))
        if y0 != y1:
            odd ^= ((y0 > y) != (y1 > y)) & (x < x0 + (y - y0) * dx / dy)
    return np.where(odd, best, -best)


def lit(c, z):
    """How squarely the surface of height z faces the four stars, 0..1."""
    gy, gx = np.gradient(z, c.d, c.d)
    lx, ly, lz = LIGHT[0] - c.x, LIGHT[1] - c.y, 5.0
    return np.clip(((-gx * lx - gy * ly + lz) / np.sqrt(lx ** 2 + ly ** 2 + lz ** 2) / np.sqrt(gx ** 2 + gy ** 2 + 1) + 0.3) / 1.3, 0, 1)


def birth(p, start):
    """A new star's light at pose p, 0..1: it builds over five poses, stands bright, settles to a steadier glow, and sinks slowly away before the loop ends."""
    return float(np.interp(p, [start, start + 5, start + 7, start + 11, 21 + start / 6, 31], [0, 1, 1, 0.7, 0.7, 0]))


_STILL = {}


def still(art):
    """Everything that does not change: the gas as steps and hues, its cover, the sheets of dust as steps and alphas, the space behind."""
    if art in _STILL:
        return _STILL[art]
    c = Cave(*PLAN[art]['at'])
    x, y = c.x, c.y
    r = np.hypot(x, y)
    far = np.maximum(r + 7.0 * (vn(x, y, 7, 71) - 0.5) + 3.0 * (vn(x, y, 3, 72) - 0.5) + 0.18 * (x + 1.4 * y), 0)     # the light reaches further on some sides
    form = lit(c, 3.9 * ridge(x, y, 11, 5) + 1.95 * ridge(x, y, 5.5, 6) + 0.75 * ridge(x, y, 2.8, 7))
    patch = 0.6 * vn(x, y, 14, 11) + 0.4 * vn(x, y, 6, 12)
    # the far wall
    step = 3.4 + 3.3 / (1 + (far / 12.0) ** 2) + 3.4 * (form - 0.62) + 3.8 * (patch - 0.5)
    for sx, sy, _, _, wide in FOUR:
        step += 0.62 * wide * bell(np.hypot(x - sx, y - sy) + 2.4 * (vn(x, y, 2.6, 33) - 0.5), 0.62 * wide)
    hue = np.interp(far, [0, 3, 8, 16, 30, 48], [0.74, 0.84, 1.0, 0.95, 0.68, 0.42]) + 0.6 * (vn(x, y, 9, 31) - 0.5)
    near = 1.35 / (1 + (r / 26.0) ** 2) + 0.05
    # the light is uneven: a second bright sheet at the upper left of the wall, and a shade across its foot
    step += 2.3 * bell(np.hypot((x + 13) * 0.8, (y + 5) * 1.3) + 5 * (vn(x, y, 4.5, 73) - 0.5), 6.5) - 1.6 * bell((y - 9 + 0.5 * x) + 6 * (vn(x, y, 6, 74) - 0.5), 3.5)
    for f in FOLDS:
        s = beyond(c, f['lip'], f['seed'])
        st = f['low'] + (f['top'] - f['low']) * near * np.exp(-np.clip(s, 0, 99) / f['run']) + 3.4 * (form - 0.6) * (0.5 + 0.5 * near) + 2.8 * (patch - 0.5)
        st += 2.6 * bell(s - 0.5, 0.7) * near * np.clip(2.6 * vn(x, y, 5.5, f['seed'] + 7) - 0.75, -0.1, 1)                                      # the lip itself, a pixel wide
        hu = f['hue'] - f['fade'] * np.clip(s, 0, 20) + 0.55 * (vn(x, y, 12, f['seed'] + 9) - 0.5) + 0.25 * (vn(x, y, 5, f['seed'] + 8) - 0.5)
        hu = np.maximum(hu, f['hue'] - 0.28)
        m = np.clip(s / 0.7 + 0.5, 0, 1)
        if 'span' in f:                                                            # a fold that dies away at both ends
            a = np.degrees(np.arctan2(-y, x)) % 360
            m = m * ease(np.interp(a, f['span'], [0, 1, 1, 0])) * np.exp(-np.clip(s, 0, 99) / 9.0)
        step, hue = step * (1 - m) + st * m, hue * (1 - m) + hu * m
    step += 1.3 * thread(x, y, 12, 21, 0.4) * np.clip(2.4 * vn(x, y, 8, 23) - 0.8, 0, 1)
    edge = np.hypot(np.where(x < 0, 0.62, 0.95) * x + 0.2 * y, 1.06 * y - 0.1 * x) + 16 * (vn(x, y, 15, 41) - 0.5) + 6 * (vn(x, y, 6, 42) - 0.5)
    cover = np.clip((40 - edge) / 12, 0, 1)
    fy = np.arange(N * FINE)[:, None] / FINE + 0 * x
    step += 2.0 * ease((-x - 16) / 14) * (vn(x * 0.5 + y, y - 0.4 * x, 5, 45) - 0.35)      # the outflow: long uneven streaks towards the lower left
    if not art:                                                                    # the face's gas ends under the date in an uneven edge
        cover = cover * ease((fy - 23.5 - 8 * vn(x, y, 11, 43) - 3 * vn(x, y, 4, 44)) / 5)
    sheets = []
    near = 1.25 / (1 + (r / 26.0) ** 2)
    for f in DUST:
        px, py = c.warp(2.6, 2.6, f['seed'])
        s = inside(px, py, f['line']) + 1.5 * (vn(x, y, 1.9, f['seed'] + 5) - 0.5)
        gy, gx = np.gradient(s, c.d, c.d)
        to = np.clip((x * gx + y * gy) / np.maximum(r, 1) / np.maximum(np.hypot(gx, gy), 0.3) * 1.4 + 0.2, 0, 1)      # the edge that faces the stars
        lump = lit(c, 5.0 * vn(x + 3 * vn(x, y, 6, f['seed'] + 9), y, 6.5, f['seed'] + 6) + 1.8 * vn(x, y, 3.2, f['seed'] + 7))
        st = f['low'] + 3.6 * (lump - 0.55) + 2.0 * to * near * np.exp(-np.clip(s, 0, 99) / 2.2)
        st += np.maximum(f['edge'] * near * to - 0.8, 0) * bell(s - 0.45, 0.62) * np.clip(2.8 * vn(x, y, 4.5, f['seed'] + 8) - 0.55, 0.1, 1)
        sheets.append((np.clip(st, 0.4, 9.0), np.clip(s / 0.5 + 0.5, 0, 1), 0.35 + 0.95 * lump))
    space = colours('gx_space', quant(np.interp(fy, [0, 63], [3.5, 4.7])))
    _STILL[art] = c, np.clip(step, 0.3, 10), hue, clean(cover, 0.05), sheets, space
    return _STILL[art]


def scene(art, k=0, dust=True, stars=True):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    c, step, hue, cover, sheets, space = still(art)
    x, y = c.x, c.y
    warm = [(birth(p, t0), np.hypot(x - nx, y - ny) + 3.0 * (vn(x, y, 3.4, 81) - 0.5), reach) for nx, ny, t0, reach in NEW]
    glow = sum(v * bell(np.maximum(d, 0), reach) for v, d, reach in warm)
    breath = 0.5 * np.sin(TURN * p + 9.0 * vn(x, y, 12, 91)) - 0.5 * np.sin(9.0 * vn(x, y, 12, 91))      # soft patches, each in its own time, at rest in frame 0
    big = space.copy()
    over(big, gas(np.clip(step + breath + 2.2 * glow, 0.3, 10), hue - 0.4 * glow), cover)
    for st, alpha, lump in (sheets if dust else ()):
        over(big, colours('gx_dust', st), alpha)
        over(big, colours('gx_gold', 2.4 + 4.6 * glow * lump), alpha * np.clip(1.25 * glow * lump, 0, 0.92))
    im = np.stack([down(big[..., i]) for i in range(3)], axis=-1)
    if not stars:
        return np.clip(im, 0, 255).round()
    for sx, sy, v, side, _ in FOUR:
        i, j = round(c.cx + sx), round(c.cy + sy)
        im[j, i] = (255, 255, 255)
        if side:
            im[(j, i + 1) if side == 'h' else (j + 1, i)] = colours('gx_star', np.array(v - 1.6))
    for (nx, ny, _, _), (v, _, _) in zip(NEW, warm):
        i, j = round(c.cx + nx * c.scale), round(c.cy + ny * c.scale)
        a = 0.25 + 0.75 * v
        im[j, i] = im[j, i] * (1 - a) + colours('gx_gold', np.array(4.0 + 6.0 * v)) * a
    for i, j, v, side in P['stars']:
        im[j, i] = colours('gx_star', np.array(v))
        if side:
            im[(j, i + 1) if side == 'h' else (j + 1, i)] = colours('gx_star', np.array(v - 3.0))
    im = np.clip(im, 0, 255).round()
    if not art:                       # nothing changes beside the clock: there the face keeps its first frame
        if k == 0:
            _STILL['face0'] = im.copy()
        elif 'face0' not in _STILL:
            scene(False, 0)
        calm = (XX >= 10) & (XX <= 54) & (YY <= 27)
        im[calm] = _STILL['face0'][calm]
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([scene(art, k) for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'nebula')


KEYS = [0, 7, 12, 18, 24, 31, 38, 45]


def moments():
    """Eight moments of each version at 8x, and at 1x and 2x together, and every frame at 2x."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))
        sheet = Image.new('RGB', (8 * 132, 6 * 132), (36, 36, 36))
        for k, im in enumerate(fr):
            sheet.paste(Image.fromarray(im.astype('uint8')).resize((128, 128), Image.NEAREST), (k % 8 * 132, k // 8 * 132))
        sheet.save(os.path.join(folder, f'sheet2x-{version}.png'))


def check_pairs():
    """The clock's pair at 4.55:1 or more on every step its SAFE_LIGHT table allows."""
    for name, v in SAFE_LIGHT.items():
        low = min(pk.contrast(rgb(t), rgb(pk.shade(name, i / 10))) for t in TEXT_LIGHT for i in range(round(v * 10) + 1))
        assert low >= 4.55, (name, low)


if __name__ == '__main__':
    check_pairs()
    space = [(y, pk.shade('gx_space', float(np.interp(y, [0, 63], [3.5, 4.7])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], space[-1][1]]},
                                 keep=[pk.shade('gx_space', i / 4) for i in range(14, 20)])
    moments()
    pk.finish(problems, code)
