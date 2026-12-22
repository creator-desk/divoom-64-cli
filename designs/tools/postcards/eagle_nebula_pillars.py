"""Star Nursery: three tall columns of dark dust in the Eagle Nebula, their edges glowing gold against teal gas, while new stars light at their tips one after another. Part of the Galaxies and Nebulae series.

The picture: we are low down among the columns, close in, looking up between them. All three grow from one bank of dust and lean toward the same light, a cluster of hot young stars out of sight above, so they draw together without being alike: a broad torn mass that runs off the left side, a thin ragged splinter further back, and the tallest, a leaning wall with a long broken slope for a top. Inside they are umber and plum, folded lengthways; where they face the light they have a broken rim of gold, one pixel wide, strongest at the tips. Behind is the glowing wall of the nebula: teal and bright between the tips, violet further out, rose low down. Faint streamers lift off the lit edges toward the light.

The story, one a loop: a star lights in the tip of the left column, its light runs down that column's edge and its streamers brighten; as it sinks to an ember the tallest column does the same, and then the splinter. Then all is quiet again.

Facts: the columns are cold hydrogen and dust, light-years tall, and their tips point to the young stars that light them and wear them away; gas boils off their surfaces in streamers; dense globules shelter the gas behind them, and a few hold new stars near the tips. Oxygen glows blue-green, hydrogen rose. Bent: this is an invented view, not the one seen from Earth; the stars that light the columns are left out; three stars would not light within ten seconds, nor go out again; the colours are stronger than the eye sees.

Helpers of its own: Field (the picture's coordinates), body (a column: how deep each sample lies in it, how squarely its edge faces the light, its lumps), lit, birth, front (the light running down an edge), still.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'eagle-nebula-pillars'
FRAMES, SPEED = 48, 200
META = {"title": "Star Nursery", "category": "nature",
        "description": "Star Nursery: three tall columns of dark dust in the Eagle Nebula, their edges glowing gold against teal gas, while new stars light at their tips one after another. #nebula #space #pixelart"}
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
    # where rose and teal meet, as The Orion Nebula mixes them. Ink violet (0-1), violet (2-4), lilac (5-6), rose cream (7-8), cream (9-10)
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


# The hot stars, out of the picture above
LIGHT = (22.0, -10.0)
# The three columns, the farthest first: a closed outline in the art's pixels, where the new star lights, the way the column leans, its darkest step and how much violet haze lies in front of it
COLUMNS = (
    dict(line=((33, 68), (31.5, 60), (29.5, 55.5), (27, 51), (25, 47.5), (25, 43.5), (21.5, 40.5), (22, 36.5), (20, 33.5), (20.5, 30), (23, 29.5), (24, 32), (27, 33.5), (27.5, 36.5), (31.5, 37.5), (32, 41), (36, 43), (37, 47), (41, 50), (44, 57), (46, 68)), star=(23, 33), axis=(-0.42, -0.91), low=3.2, haze=0.22, seed=640),
    dict(line=((-24, 50), (-20, 41), (-12, 35), (-10, 30), (-5, 27.5), (-5, 22), (-3, 17), (0.5, 16), (1.5, 12.5), (5.5, 12.5), (7, 16), (10, 17), (10.5, 20.5), (13.5, 22.5), (15.5, 27), (14, 31.5), (12, 33), (13, 38.5), (9.5, 43), (6.5, 47), (7, 52), (10, 57), (17, 61), (17, 70), (-20, 70)), star=(4, 16), axis=(0.45, -0.89), low=2.8, haze=0.06, seed=620),
    dict(line=((33, 68), (36, 61), (41, 55), (40.5, 49), (43.5, 43), (42.5, 38), (39, 35), (39.5, 30), (37, 26.5), (36.5, 22.5), (35.5, 20), (35, 16.5), (38, 14.5), (38.5, 9.5), (41.5, 8.5), (42, 4.5), (44.5, 2), (48.5, 3), (49, 9), (52.5, 14), (53, 23), (54.5, 29), (57, 34), (59.5, 41), (64, 48), (70, 52), (90, 50), (90, 68)), star=(45, 6), axis=(-0.33, -0.94), low=2.6, haze=0.0, seed=600),
)
# The bank they all grow from, nearest of all
BANK = dict(star=(30, 40), axis=(-0.5, -0.86), line=((-20, 56), (3, 58), (8, 61), (15, 58.5), (21, 61.5), (28, 60), (34, 57.5), (39, 59.5), (47, 54), (55, 56), (68, 49), (90, 44), (90, 72), (-20, 72)), low=1.6, haze=0.0, seed=660)
# The pose each star starts to light, in the columns' order
STARTS = (17.0, 3.0, 10.0)
# Each version: where the picture's corner falls on the panel and its scale, how far each column and the bank are moved, and the stars in front: (x, y, step, the side of a dimmer second pixel)
PLAN = {
    True: dict(at=(-0.2, 0.2, 1.0), shift=((0, 0), (0, 0), (0, 0)), bank=(0, 0), stars=((57, 9, 7.4, 'v'), (3, 5, 8.0, ''), (61, 27, 4.6, ''))),
    False: dict(at=(5.15, 24.6, 0.80), shift=((1.6, -8.6), (2, -5), (0, 0)), bank=(0, -12), stars=((4, 9, 7.0, 'v'), (60, 16, 5.4, ''), (58, 4, 3.8, ''))),
}


class Field:
    """The picture's own coordinates at FINE x FINE samples a pixel, in the art's pixels."""

    def __init__(self, ox, oy, scale):
        o = (np.arange(N * FINE) + 0.5) / FINE
        self.x, self.y = np.meshgrid((o - ox) / scale, (o - oy) / scale)
        self.ox, self.oy, self.scale = ox, oy, scale
        self.d = 1 / FINE / scale


def lit(c, z, up=5.0):
    """How squarely the surface of height z faces the light beyond the tips, 0..1."""
    gy, gx = np.gradient(z, c.d, c.d)
    lx, ly = LIGHT[0] - c.x, LIGHT[1] - c.y
    n = np.hypot(lx, ly)
    lx, ly, lz = 12 * lx / n, 12 * ly / n, up
    return np.clip(((-gx * lx - gy * ly + lz) / np.sqrt(144 + lz ** 2) / np.sqrt(gx ** 2 + gy ** 2 + 1) + 0.3) / 1.3, 0, 1)


def birth(p, start):
    """A new star's light at pose p, 0..1."""
    return float(np.interp(p, [start, start + 5, start + 8, start + 12.5, 31], [0, 1, 1, 0.35, 0]))


def front(p, start, along):
    """How strongly the light running down a column's edge shines at a distance along from the tip."""
    run = 5.5 * (p - start - 2.0)
    head = ease((run - along) / 8 + 0.5) * np.exp(-np.clip(run - along, 0, 99) / 30.0)
    return head * float(np.interp(p, [start + 2, start + 4, start + 10, start + 14.5], [0, 1, 1, 0]))


_STILL = {}


def body(c, f, by=(0, 0)):
    x, y = c.x - by[0], c.y - by[1]
    px = x + 2.0 * (vn(x, y, 7, f['seed']) - 0.5) + 1.3 * (vn(x, y, 2.4, f['seed'] + 1) - 0.5)
    py = y + 2.0 * (vn(x, y, 7, f['seed'] + 2) - 0.5) + 1.3 * (vn(x, y, 2.4, f['seed'] + 3) - 0.5)
    ax, ay = f['axis']
    u, w = x * -ay + y * ax, x * ax + y * ay                                       # across the column and along it: its folds run lengthways
    s = inside(px, py, f['line'])
    skin = np.clip(3.2 - s, 0, 1)                                                    # only the outer edge can catch the light, not a crease inside
    s = s + 1.5 * (vn(u, 0.28 * w, 1.7, f['seed'] + 4) - 0.75) * bell(s, 4) * ease((np.hypot(x - f['star'][0], y - f['star'][1]) - 5) / 9)     # frayed lengthways, all but the tips
    gy, gx = np.gradient(s, c.d, c.d)
    lx, ly = LIGHT[0] - c.x, LIGHT[1] - c.y
    n = np.hypot(lx, ly) * np.maximum(np.hypot(gx, gy), 0.3)
    to = np.clip(-(lx * gx + ly * gy) / n * 1.3 + 0.1, 0, 1) * skin
    u = u + 3 * (vn(x, y, 8, f['seed'] + 9) - 0.5)
    lump = lit(c, 5.0 * vn(u, 0.42 * w, 4.6, f['seed'] + 6) + 2.0 * vn(u, 0.6 * w, 2.3, f['seed'] + 7) + 2.0 * np.sqrt(np.clip(s, 0, 9)))
    return s, to, lump


def still(art):
    """Everything that does not change."""
    if art in _STILL:
        return _STILL[art]
    c = Field(*PLAN[art]['at'])
    x, y = c.x, c.y
    fy = np.arange(N * FINE)[:, None] / FINE + 0 * x
    r = np.hypot(x - 25, 0.8 * (y - 14)) + 9 * (vn(x, y, 9, 71) - 0.5) + 3 * (vn(x, y, 3, 72) - 0.5)
    r = np.maximum(r, 0)
    form = lit(c, 3.9 * ridge(x, y, 12, 5) + 1.95 * ridge(x, y, 5.5, 6) + 0.7 * ridge(x, y, 2.8, 7))
    patch = 0.6 * vn(x, y, 14, 11) + 0.4 * vn(x, y, 6, 12)
    step = 2.2 + 4.2 / (1 + (r / 19.0) ** 2) + 3.4 * (form - 0.62) + 3.6 * (patch - 0.5) - 1.0 * ease((y - 40) / 14)
    if not art:                                                                    # behind the clock the gas is only a dim veil
        up = ease((36 + 5 * (vn(x, y, 9, 45) - 0.5) - fy) / 13)
        step = step * (1 - up) + up * (0.9 + 0.22 * step)
    step += 1.3 * thread(x, y, 12, 21, 0.4) * np.clip(2.4 * vn(x, y, 8, 23) - 0.8, 0, 1)
    low = ease((y - 34) / 24) if art else ease((fy - 46) / 13)                       # rose low down
    if not art:
        step = step - 1.7 * low
    hue = np.interp(r, [0, 10, 20, 32, 48], [0.9, 1.0, 0.86, 0.55, 0.32]) + 0.6 * (vn(x, y, 9, 31) - 0.5) - (0.35 if art else 0.6) * low
    sheets, stream = [], []
    lx, ly = LIGHT[0] - x, LIGHT[1] - y
    n = np.hypot(lx, ly)
    ang = np.degrees(np.arctan2(lx, -ly))
    streak = np.clip(2.6 * (0.6 * vn(ang, n / 9, 2.6, 401) + 0.4 * vn(ang, n / 14, 1.1, 402)) - 0.75, 0, 1)
    for f, by in zip(COLUMNS, PLAN[art]['shift']):
        s, to, lump = body(c, f, by)
        sx, sy = f['star'][0] + by[0], f['star'][1] + by[1]
        along = np.hypot(x - sx, y - sy)
        base = 1.0 / (1 + (along / 26.0) ** 2)
        st = f['low'] + 5.0 * (lump - 0.45) + 1.6 * to * base * np.exp(-np.clip(s, 0, 99) / 2.4)
        broken = np.clip(2.8 * vn(x, y, 3.6, f['seed'] + 8) - 0.3, 0.12, 1)
        rim = bell(s - 0.55, 0.62) * np.clip(1.5 * to, 0, 1) * broken
        # streamers: how soon a line drawn away from the light meets this column
        near = np.full(x.shape, 99.0)
        for t in np.arange(12.0, 0, -0.5):
            j = np.clip(np.round((np.arange(N * FINE)[:, None]) - ly / n * t / c.d).astype(int), 0, N * FINE - 1)
            i = np.clip(np.round((np.arange(N * FINE)[None, :]) - lx / n * t / c.d).astype(int), 0, N * FINE - 1)
            near = np.where(s[j, i] > 0, t, near)
        stream.append(np.where(s > 0, 0, np.exp(-near / 5.0) * streak * np.exp(-along / 30)))
        sheets.append((st, np.clip(s / 0.5 + 0.5, 0, 1), lump, rim, base, along, f['haze']))
    s, to, lump = body(c, BANK, PLAN[art]['bank'])
    sheets.append((BANK['low'] + 3.4 * (lump - 0.5), np.clip(s / 0.5 + 0.5, 0, 1), lump, bell(s - 0.5, 0.6) * to * np.clip(2.6 * vn(x, y, 5, 91) - 1, 0, 1), 0.35 + 0 * x, None, 0.0))
    cover = np.ones_like(x)
    if not art:
        cover = ease((fy + 2 - 14 * vn(x, y, 13, 43) - 5 * vn(x, y, 5, 44)) / 24)
    space = colours('gx_space', quant(np.interp(fy, [0, 63], [3.5, 4.7])))
    _STILL[art] = c, step, hue, clean(cover, 0.05), sheets, stream, space
    return _STILL[art]


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    c, step, hue, cover, sheets, stream, space = still(art)
    x, y = c.x, c.y
    tips = [(f['star'][0] + by[0], f['star'][1] + by[1]) for f, by in zip(COLUMNS, P['shift'])]
    v = [birth(p, t0) for t0 in STARTS]
    breath = 0.4 * np.sin(TURN * p + 9.0 * vn(x, y, 12, 91)) - 0.4 * np.sin(9.0 * vn(x, y, 12, 91))
    flow = sum(q * (2.2 + 3.6 * a) for q, a in zip(stream, v))
    glow = sum(a * bell(np.hypot(x - tx, y - ty) + 2.4 * (vn(x, y, 3, 81) - 0.5), 5.5) for a, (tx, ty) in zip(v, tips))
    big = space.copy()
    if not art:                                                                    # and it lies still there
        calm = ease((np.arange(N * FINE)[:, None] / FINE - 28) / 6)
        breath, flow, glow = breath * calm, flow * calm, glow * calm
    wall = gas(np.clip(step + breath + flow + 1.4 * glow, 0.3, 9.6), hue - 0.35 * glow)
    over(big, wall, cover)
    for q, (st, alpha, lump, rim, base, along, haze) in enumerate(sheets):
        over(big, colours('gx_dust', np.clip(st, 0.6, 8)) * (1 - haze) + colours('gx_orion_mid', np.array(3.0)) * haze, alpha)
        lift = 0.0
        if along is not None:
            lift = front(p, STARTS[q], along)
            g = v[q] * bell(np.hypot(x - tips[q][0], y - tips[q][1]) + 2.4 * (vn(x, y, 3, 82) - 0.5), 5.0)
            over(big, colours('gx_gold', 2.4 + 5.4 * g * (0.4 + 0.6 * lump)), alpha * np.clip(1.6 * g * (0.4 + 0.6 * lump), 0, 0.9))
        over(big, colours('gx_gold', np.clip(3.4 + 3.2 * base + 3.4 * lift, 0, 8.2)), alpha * np.clip(rim * (0.45 + 0.75 * base + 0.6 * lift), 0, 1))
    im = np.stack([down(big[..., i]) for i in range(3)], axis=-1)
    for (tx, ty), a in zip(tips, v):
        i, j = round(c.ox + tx * c.scale), round(c.oy + ty * c.scale)
        m = 0.35 + 0.65 * a
        im[j, i] = im[j, i] * (1 - m) + colours('gx_gold', np.array(5.0 + 5.0 * a)) * m
        im[j + 1, i] = im[j + 1, i] * (1 - 0.7 * a) + colours('gx_gold', np.array(4.0 + 3.6 * a)) * 0.7 * a
    for i, j, s, side in P['stars']:
        im[j, i] = colours('gx_star', np.array(s))
        if side:
            im[(j, i + 1) if side == 'h' else (j + 1, i)] = colours('gx_star', np.array(s - 3.0))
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
