"""petrified-forest: Petrified Forest, a design of the Arizona series.

The picture. A clear early morning in the Painted Desert. One huge log of stone lies across the foreground, broken
into three thick drums with small gaps between them. Its cut end is turned to us: a slightly uneven disc of crystal
in a rough dark bark rim, with patches of ruby, orange, gold, cream, violet and a little teal of unlike size, and two
fine pale veins of quartz wandering through them. In each gap the next drum's cut end shows as a bright sliver.
Smaller logs and bright chips lie farther back and close by, each at its own angle. Behind them stand the badlands:
soft rounded hills in level bands of blue-grey, lavender, rose, white and rust, cut by gullies, paler with distance,
under a clean blue sky. The low sun comes from the left, so lit sides go gold and shade goes violet.

Something alive. A raven stands on the log against the pale hills: glossy blue-black with a blue-grey sheen along its
back, a heavy bill, a shaggy throat and a wedge of a tail. It looks back over its shoulder, sidles two steps along the
log, dips to peck once, looks up, and sidles back to its place. A slow gleam slides across the crystals, with two soft
sparkles; a cloud's shadow crosses the hills; tufts of dry grass bend as a puff of wind goes by.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the raven in profile, the air still, the light whole. The
raven is a set of fixed hand-drawn sprites moved by whole pixels, never turned.

The face. Clock and date sit on still blue sky; the hills stay at or below row 28, the raven stands clear of the
text, and nothing changes at x 10-54 above row 28. The art version raises the hills and draws the log larger.

The sky, sand and scrub ramps and the text pair are the series' own (superbloom_saguaro.py). This design's own ramps,
shadow .. full light: az_petri_* for the stone's bark and crystals, az_paint_* for the bands of the hills.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'petrified-forest'
FRAMES, SPEED = 48, 200
META = {"title": "Petrified Forest", "category": "nature",
        "description": "A great log of rainbow-coloured petrified wood glints in the low sun before the Painted Desert's "
                       "banded hills, a raven strolling along it. #arizona #desert #pixelart"}
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # the series' own
    'az_sky': pk.make_ramp(['#0A2060', '#103480', '#1846A0', '#2A60BC', '#5A90D8', '#9CB8E4', '#DCCCDC', '#FADCC0',
                            '#FFECC4']),
    'az_sand': pk.make_ramp(['#523A56', '#805A68', '#AE8070', '#D2A47C', '#EAC492', '#F8DEB0', '#FFF2D2']),
    'az_scrub': pk.make_ramp(['#122A34', '#1E423E', '#346046', '#588250', '#8AA660', '#BCC67C', '#E6E2A4']),
    # the stone's outside: wine-brown shade, rust, a gold edge
    'az_petri_bark': pk.make_ramp(['#2C1228', '#4E1E30', '#7A3234', '#A44E3C', '#CA784E', '#EAAA6E', '#FFDCA0']),
    # its crystals
    'az_petri_ruby': pk.make_ramp(['#4A0C30', '#7E1236', '#B41E3A', '#DE3C40', '#F46C56', '#FFA688', '#FFE4D0']),
    'az_petri_orange': pk.make_ramp(['#7E2A18', '#B84A16', '#E66E1A', '#FF942E', '#FFBA5A', '#FFDE9C', '#FFF6DC']),
    'az_petri_gold': pk.make_ramp(['#7E4C20', '#B0782A', '#DCA83A', '#F8CC58', '#FFE488', '#FFF4BE', '#FFFCEC']),
    'az_petri_cream': pk.make_ramp(['#8E6C78', '#BC9E98', '#E0C8B4', '#F8E6CC', '#FFF4E0', '#FFFBF2', '#FFFFFF']),
    'az_petri_violet': pk.make_ramp(['#2E1A54', '#4A2A7A', '#7044A4', '#9A66C8', '#C294E2', '#E4C4F4', '#FAECFF']),
    'az_petri_teal': pk.make_ramp(['#0E3A48', '#165E68', '#228A88', '#42B4A6', '#80D6BE', '#C0F0DC', '#F0FFF6']),
    # the hills' bands: violet in shade, warm in the sun
    'az_paint_rust': pk.make_ramp(['#4C2850', '#743A58', '#A0505A', '#C66E60', '#E0927A', '#F4B898', '#FFDCBC']),
    'az_paint_rose': pk.make_ramp(['#5A3A68', '#825074', '#AC6E84', '#D09094', '#E8B0A8', '#F8CEBE', '#FFE8D6']),
    'az_paint_white': pk.make_ramp(['#6A5C90', '#8E80AC', '#B4A6C4', '#D8C8D2', '#F0E2DC', '#FCF2E4', '#FFFAEE']),
    'az_paint_lav': pk.make_ramp(['#463A74', '#625290', '#8270A8', '#A490BE', '#C4B0D0', '#DECCDC', '#F2E4E6']),
    'az_paint_blue': pk.make_ramp(['#344070', '#4C5C8C', '#6A7CA6', '#8C9CBC', '#AEB8CC', '#CCD0DA', '#E8E6E6']),
})
MATS = ['az_sand', 'az_scrub', 'az_petri_bark', 'az_petri_ruby', 'az_petri_orange', 'az_petri_gold', 'az_petri_cream',
        'az_petri_violet', 'az_petri_teal', 'az_paint_rust', 'az_paint_rose', 'az_paint_white', 'az_paint_lav',
        'az_paint_blue']
(SAND, SCRUB, BARK, RUBY, ORANGE, GOLD, CREAM, VIOLET, TEAL, H_RUST, H_ROSE, H_WHITE, H_LAV, H_BLUE) = range(14)
_TABLE = np.array([[rgb(c) for c in pk.paint_kit.RAMPS[m]] for m in MATS], float)
HAZE = '#C8BCE0'


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def sky_stops(art):
    """Deep blue overhead and behind the clock and date, warming quickly to the pale horizon."""
    if art:
        return [(0, ramp('az_sky', 1.0)), (6, ramp('az_sky', 1.7)), (11, ramp('az_sky', 2.9)),
                (15, ramp('az_sky', 3.8)), (22, ramp('az_sky', 6.2)), (63, ramp('az_sky', 8.4))]
    return [(0, ramp('az_sky', 1.2)), (10, ramp('az_sky', 1.8)), (19, ramp('az_sky', 2.5)), (25, ramp('az_sky', 3.3)),
            (28, ramp('az_sky', 5.4)), (31, ramp('az_sky', 7.2)), (63, ramp('az_sky', 8.4))]


# ---- noise


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Picture:
    """The land as materials: each pixel a ramp, a step on it, how much the gleam moves it (`glint`), how much the
    cloud's shadow does (`hill`) and how much of the far haze lies over it."""
    KEYS = ('mat', 'step', 'glint', 'hill', 'haze', 'on')

    def __init__(self):
        self.mat = np.zeros((N, N), int)
        self.step = np.zeros((N, N))
        self.glint = np.zeros((N, N))
        self.hill = np.zeros((N, N))
        self.haze = np.zeros((N, N))
        self.on = np.zeros((N, N), bool)

    def copy(self):
        p = Picture()
        for k in self.KEYS:
            setattr(p, k, getattr(self, k).copy())
        return p

    def put(self, x, y, mat, step, glint=0.0, hill=0.0, haze=0.0):
        if 0 <= x < N and 0 <= y < N:
            self.mat[y, x], self.step[y, x], self.glint[y, x] = mat, step, glint
            self.hill[y, x], self.haze[y, x], self.on[y, x] = hill, haze, True

    def render(self, sky, gleam, cloud):
        s = np.clip(self.step + self.glint * gleam - self.hill * cloud, 0, 9.9999)
        i = np.floor(s).astype(int)
        t = (s - i)[..., None]
        c = _TABLE[self.mat, i] * (1 - t) + _TABLE[self.mat, i + 1] * t
        c = c + (arr(HAZE) - c) * self.haze[..., None]
        return np.where(self.on[..., None], c, sky)


# ---- the painted hills

# the strata, level through every hill of a rank, from the top down: (rows, band)
STRATA = [(2.0, H_ROSE), (1.1, H_RUST), (1.5, H_ROSE), (1.5, H_WHITE), (2.5, H_LAV), (1.4, H_RUST), (2.6, H_WHITE), (1.7, H_BLUE),
          (4.2, H_ROSE), (2.6, H_RUST), (9.0, H_LAV)]

# each rank, far to near: the row its strata start at, their scale, its foot, its haze, and its hills as
# (summit column, summit row, half-width, seed), back to front
HILLS = {
    True: [(14.6, 0.85, 32, 0.46, [(21, 20.0, 13, 1), (35, 18.6, 15, 2), (28, 23.4, 12, 3)]),
           (13.0, 1.15, 34, 0.05, [(51, 13.4, 19, 4), (4, 14.6, 18, 5), (63, 18.6, 14, 6), (38, 21.6, 17, 7),
                                   (16, 22.4, 17, 8), (-3, 24.6, 13, 9), (56, 24.4, 17, 10)])],
    False: [(28.4, 0.62, 40, 0.46, [(22, 31.6, 12, 1), (34, 30.8, 13, 2), (28, 34.0, 11, 3)]),
            (27.2, 0.80, 41, 0.05, [(50, 28.2, 17, 4), (4, 28.2, 16, 5), (63, 31.0, 13, 6), (39, 32.4, 12, 7),
                                    (15, 33.0, 12, 8), (-3, 34.0, 11, 9), (54, 35.0, 11, 10)])],
}


def band_at(e):
    for h, m in STRATA:
        if e < h:
            return m
        e -= h
    return H_RUST


def hill(P, cx, top, w, seed, rank):
    """One rounded badland hill: a soft crown, a slope that eases out at the foot, gullies that fan down from the
    crown and bend the level bands a little, its left side turned to the sun."""
    start, scale, foot, haze, _ = rank
    for x in range(N):
        u = (x + 0.5 - cx) / w
        if abs(u) >= 1:
            continue
        edge = top + (foot - top) * (0.5 - 0.5 * math.cos(math.pi * abs(u) ** 1.5))
        edge += 0.6 * (float(vn(x, seed, 2.8, 40)) - 0.5)
        for y in range(max(0, int(round(edge))), int(foot) + 1):
            v = max(0.0, (y - top) / (foot - top))              # 0 at the crown, 1 at the foot
            a = u / (0.30 + 0.70 * v)                           # a gully keeps its place in the fan
            g = (float(vn(20 + a * 7.0 + 0.8 * v, seed, 1.5, 60)) - 0.5) * min(1.0, 0.3 + 1.6 * v)
            s = (3.95 if foot < 35 else 4.6) - 2.3 * max(-1.0, min(1.0, 1.25 * a - 0.1)) + 3.6 * g - 0.4 * v
            if y - edge < 0.9 and u < 0.25:
                s += 1.0
            P.put(x, y, band_at(max(0, (y - start) / scale + 1.8 * g)), max(1.2, min(8.6, s)), 0, 1.0, haze)


# ---- the ground

PLAIN = {True: 32.2, False: 39.0}


def ground(P, art):
    """The desert floor: rosy clay with long soft swells, paler and smoother with distance."""
    top = PLAIN[art]
    for x in range(N):
        t = top + 0.6 * math.sin(x / 9.0 + 1)
        for y in range(int(round(t)), N):
            v = (y - t) / (N - t)
            sz = 4 + 6 * v
            s = (3.3 if art else 4.2) - 0.4 * v + 1.8 * (float(vn(x * 0.55 + 0.6 * y, y * 1.7, sz, 92)) - 0.5)
            s += 0.8 * (float(vn(x, y * 1.5, 2.4, 93)) - 0.5) * (0.4 + v)
            P.put(x, y, SAND, s, 0, 0, 0.22 * (1 - v) ** 3)


# ---- the logs

# the crystals of the great cut end: (x, y, size, material, step) with x, y in -1..1 across the disc
CELLS = [(-0.50, -0.50, 1.35, RUBY, 4.2), (0.06, -0.80, 1.05, ORANGE, 5.2), (0.52, -0.62, 0.70, GOLD, 4.8),
         (-0.92, 0.06, 0.75, ORANGE, 4.6), (-0.16, -0.10, 1.15, GOLD, 5.2), (0.34, -0.26, 0.50, CREAM, 4.4),
         (0.74, -0.14, 1.20, VIOLET, 4.6), (-0.66, 0.46, 0.80, VIOLET, 4.6), (-0.30, 0.20, 0.55, CREAM, 4.6),
         (0.24, 0.26, 1.15, ORANGE, 4.8), (0.74, 0.44, 0.60, RUBY, 4.2), (0.46, 0.76, 0.75, GOLD, 4.0),
         (-0.16, 0.74, 1.35, RUBY, 4.0), (-0.56, 0.02, 0.50, TEAL, 5.0), (0.44, 0.02, 0.35, TEAL, 4.8),
         (-0.62, 0.80, 0.50, ORANGE, 4.0)]
# two wandering veins of quartz, apart from each other
VEINS = [[(-0.98, 0.02), (-0.78, -0.10), (-0.60, -0.24), (-0.40, -0.34), (-0.18, -0.40), (0.02, -0.50), (0.18, -0.66),
          (0.28, -0.96)],
         [(-0.34, 0.50), (-0.14, 0.46), (0.08, 0.50), (0.30, 0.48), (0.50, 0.36), (0.68, 0.20), (0.97, 0.12)]]

# the great log's drums, near to far: (x0, y0, x1, y1, rx0, ry0, rx1, ry1): its cut end and its far end. They lie a
# little out of line, as they fell when the log broke
DRUMS = {
    True: [(15.5, 46.8, 30.0, 46.2, 11.4, 12.4, 10.2, 11.4), (35.2, 48.6, 46.0, 47.6, 9.0, 10.4, 8.2, 9.6),
           (54.2, 45.6, 74.0, 42.4, 7.6, 9.4, 5.8, 7.6)],
    False: [(14.5, 51.8, 28.5, 51.4, 10.2, 11.0, 9.2, 10.2), (33.4, 53.0, 45.0, 52.2, 8.2, 9.2, 7.4, 8.5),
            (53.0, 50.6, 74.0, 48.0, 7.0, 8.4, 5.4, 6.8)],
}
# the stump of a limb on the nearest drum: its left column and its foot's row
STUMP = {True: (24, 37), False: (25, 42)}


def vein_near(u, v, pts):
    best = 9.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        t = max(0, min(1, ((u - x0) * dx + (v - y0) * dy) / (dx * dx + dy * dy)))
        best = min(best, math.hypot(u - x0 - t * dx, v - y0 - t * dy))
    return best


def crystal(u, v, seed=0):
    """The stone at (u, v) of a cut end: (material, step), patches of unlike size with wandering edges."""
    wu = u + 0.42 * (float(vn(u * 10, v * 10, 2.2, 101 + seed)) - 0.5)
    wv = v + 0.42 * (float(vn(u * 10, v * 10, 2.2, 102 + seed)) - 0.5)
    d, m, st, fx, fy = min((math.hypot(wu - x, wv - y) / s, m, st, (wu - x) / s, (wv - y) / s)
                           for x, y, s, m, st in CELLS)
    # each crystal brightens toward its upper left, like a polished facet; the disc as a whole does too
    s = st + 2.6 * (float(vn(u * 10, v * 10, 1.5, 103 + seed)) - 0.5) - 2.0 * (0.7 * fx + 0.7 * fy) - 0.5 * (u + v)
    return m, s


def drum(P, d, n):
    """One drum of the great log, lying on the ground and running away to the right: its side in long bark ridges,
    lit along the top, and its cut end."""
    x0, y0, x1, y1, a0, b0, a1, b1 = d
    side = {}
    for i in range(241):                                  # far to near, so that the near rim stays on top
        t = 1 - i / 240
        cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        a, b = a0 + (a1 - a0) * t, b0 + (b1 - b0) * t
        for y in range(N):
            c = (y + 0.5 - cy) / b
            if abs(c) >= 1:
                continue
            rough = 0.035 * math.sin(9 * c + n) if n else 0
            xr = cx + a * math.sqrt(1 - c * c) * (1 + rough)
            xr += 1.1 * (float(vn(c * 6 + 3 * n, n, 1.0, 131)) - 0.5) if t > 0.9 else 0
            x = int(math.floor(xr))
            for xx in (x, x - 1):
                if 0 <= xx < N:
                    side[(xx, y)] = (t, c, b)
    for (x, y), (t, c, b) in side.items():
        th = math.asin(c)                                 # round the log: -pi/2 its top, pi/2 the ground
        ln = t * (x1 - x0)
        w = th * 4.4 + 0.9 * (float(vn(ln, th * 3, 6.0, 110 + n)) - 0.5) + 0.35 * n
        r = float(vn(ln * 0.28 + 9 * n, w * 2.0, 1.25, 111 + n)) - 0.5
        s = 4.5 - 3.0 * math.sin(th) + 4.2 * r
        if c < -0.86:
            s = max(s, 7.8 + 2.4 * r)                     # the sun along the top
        if t > 0.93:
            s -= 1.6                                      # the broken far edge turns away
        P.put(x, y, BARK, max(0.7, min(9.0, s)))
    for y in range(N):
        for x in range(N):
            u, v = (x + 0.5 - x0) / a0, (y + 0.5 - y0) / b0
            an = math.atan2(v, u)
            edge = 1 + 0.035 * math.sin(3 * an + 1.3 + n) + 0.03 * math.sin(7 * an + n)
            q = math.hypot(u, v) / edge
            if q > 1:
                continue
            rim = 1 - (1.15 + 0.9 * float(vn(10 + 5 * math.cos(an), 10 + 5 * math.sin(an), 1.4, 121 + n))) / a0
            if q > rim:
                lit = -0.75 * math.cos(an) - 0.65 * math.sin(an)
                P.put(x, y, BARK, 2.2 + 2.6 * max(0, lit) + (1.4 if lit > 0.6 and q > 0.95 else 0))
                continue
            m, s = crystal(u / rim, v / rim, n)
            near = min(vein_near(u / rim, v / rim, p) for p in VEINS)
            if near * a0 < 0.52:
                m, s = CREAM, 4.2 - 0.8 * (u + v) + 2.2 * float(vn(x, y, 2.5, 130))
            P.put(x, y, m, max(1.8, min(8.6, s)), 1.0)


def great_log(P, art):
    D = DRUMS[art]
    # its shade on the ground, close under it and a little to the right
    for x in range(N):
        for y in range(N):
            for d in D:
                t = max(0.0, min(1.0, (x - d[0]) / (d[2] - d[0])))
                cy, b = d[1] + (d[3] - d[1]) * t, d[5] + (d[7] - d[5]) * t
                if d[0] - d[4] * 0.55 < x < d[2] + d[6] and 0 <= y - (cy + b * 0.7) < b * 0.3 + 2.6 and P.mat[y, x] == SAND:
                    P.step[y, x] = min(P.step[y, x], 2.0 + 0.45 * max(0, y - cy - b))
    for n in (2, 1, 0):
        drum(P, D[n], n)
    x, y = STUMP[art]
    for j, row in enumerate(['..hh.', '.hbbd', 'hbbbd', 'bbbdd', '.bdd.']):
        for i, ch in enumerate(row):
            if ch in KIND:
                P.put(x + i, y - 4 + j, *KIND[ch])


# the smaller logs, hand-drawn: h lit edge, b bark, d dark bark, k its shade side; the cut ends' crystals
# r ruby, o orange, g gold, c cream, v violet, t teal
LOGS = {
    # running away to the right, its end to us
    'left': ['..hhhhh...', '.dhbbbbhh.', 'drobbbdbbd', 'dgvddbddk.', '.ddkkk....'],
    # lying the other way, its end at the right
    'right': ['...hhhd..', 'hhhbbhogd', 'bdbbbdvrd', '.kkdddcd.', '....kdd..'],
    # a short drum close to us
    'stub': ['...hhhh....', '.hddddhhb..', 'hdogrdbbbb.', 'doccgrdbdbb', 'drgvvodbbdb', 'dvrtogdddbk',
             '.drrodddkk.', '..ddddkkk..'],
}
KIND = {'h': (BARK, 8.4), 'b': (BARK, 5.6), 'd': (BARK, 3.0), 'k': (BARK, 1.6), 'r': (RUBY, 5.2), 'o': (ORANGE, 5.8),
        'g': (GOLD, 5.8), 'c': (CREAM, 6.2), 'v': (VIOLET, 5.4), 't': (TEAL, 5.4)}
PLACES = {True: [('left', -1, 33), ('right', 55, 32), ('stub', 46, 55)],
          False: [('right', 55, 38), ('left', -2, 39)]}
# bright chips on the ground, in loose handfuls by the logs: (x, y, material)
CHIPS = {True: [(30, 59, ORANGE), (31, 59, ORANGE), (33, 61, VIOLET), (28, 61, GOLD), (36, 59, RUBY), (37, 59, RUBY),
                (41, 61, CREAM), (42, 61, GOLD), (59, 61, RUBY), (60, 61, ORANGE)],
         False: [(38, 62, ORANGE), (39, 62, ORANGE), (43, 63, VIOLET), (47, 61, GOLD), (50, 62, RUBY), (51, 62, RUBY),
                 (55, 61, CREAM)]}


def small_logs(P, art):
    for name, x, y in PLACES[art]:
        rows = LOGS[name]
        hz = 0.0 if name == 'stub' else 0.1
        for i in range(1, len(rows[0]) + 3):              # the long shade, away from the sun
            for yy in (y + len(rows) - 1, y + len(rows) - 2):
                xx = x + i + (1 if yy < y + len(rows) - 1 else 0)
                if 0 <= xx < N and yy < N and P.mat[yy, xx] == SAND:
                    P.step[yy, xx] = min(P.step[yy, xx], 3.0)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in KIND:
                    P.put(x + i, y + j, *KIND[ch], 0, 0, hz)


def chips(P, art):
    for x, y, m in CHIPS[art]:
        P.put(x, y, m, 6.4)
        if y + 1 < N and P.mat[y + 1, x] == SAND:
            P.step[y + 1, x] = min(P.step[y + 1, x], 3.4)


# ---- grass

# each tuft: foot column, foot row, blades as (foot, lean, height)
TUFTS = {True: [(3, 63, [(0, -3, 6), (1, -1, 9), (2, 2, 8), (3, 5, 5)]), (60, 62, [(0, -3, 5), (1, -1, 8), (2, 2, 6)])],
         False: [(1, 63, [(0, -2, 4), (1, 0, 8), (2, 3, 6)]), (60, 63, [(0, -3, 4), (1, -1, 7), (2, 2, 6)])]}


def grass(P, art, p):
    """Tufts of dry grass, each bending to the right as the puff of wind reaches it."""
    for x, y, blades in TUFTS[art]:
        bend = puff(x, p)
        for foot, lean, h in blades:
            pts = [(x + foot + (lean + bend) * (i / h) ** 1.5, y - i) for i in range(h + 1)]
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                for q in pk.line(x0, y0, x1, y1):
                    f = (y - q[1]) / h
                    P.put(*q, SCRUB, 4.6 + 4.8 * f)


def puff(x, p):
    """How far, in pixels, the wind bends a tuft at column x: out and back once a loop."""
    u = (p - (17 + x / 13.0)) / 7.0
    return 2.0 * math.sin(math.pi * u) ** 2 if 0 < u < 1 else 0.0


# ---- slow light

def gleam(p, art):
    """A soft slanting band of light that slides across the crystals once a loop, left to right."""
    c = -16 + 104 * (p - 2) / 24.0
    if not 2 <= p <= 26:
        return np.zeros((N, N))
    d = (XX - 0.45 * (YY - 45) - c) / 9.0
    return np.where(np.abs(d) < 1, 2.2 * (0.5 + 0.5 * np.cos(math.pi * d)), 0)


CLOUD = [(0, 0, 13, 9), (12, 3, 11, 8), (-12, 4, 10, 7)]


def cloud(p, art):
    """A cloud's shadow sliding over the hills from left to right: three soft rounds joined."""
    if not 3 <= p <= 30:
        return np.zeros((N, N))
    c = -26 + 116 * (p - 2) / 29.0
    y0 = 26 if art else 37
    v = np.zeros((N, N))
    for dx, dy, rx, ry in CLOUD:
        r = np.hypot((XX - c - dx) / rx, (YY - y0 - dy) / ry)
        v = np.maximum(v, np.clip(1.35 - r, 0, 1))
    return 2.4 * v * v * (3 - 2 * v)


# two soft sparkles: (u, v on the great cut end, first pose)
SPARKS = [(-0.34, -0.28, 8), (0.56, 0.34, 14)]


def sparkles(im, art, p):
    d = DRUMS[art][0]
    for u, v, a in SPARKS:
        k = {0: 0.45, 1: 0.9, 2: 1.0, 3: 0.8, 4: 0.35}.get(p - a, 0)
        if k:
            x, y = int(d[0] + u * d[4]), int(d[1] + v * d[5])
            for dx, dy, w in ((0, 0, 1.0), (1, 0, 0.55), (0, 1, 0.4)):
                im[y + dy, x + dx] += (arr('#FFFDF4') - im[y + dy, x + dx]) * k * w


# ---- the raven

# Hand-drawn, facing left, never turned. K blue-black, N navy, S blue-grey sheen, H its brightest, B the bill,
# e the eye's glint, l a leg
RAVEN = {
    'stand': ['....KKK.......', '.BBKeKKK......', 'BBBKKKNSK.....', '...KKKNSSK....', '..KNKKNHSSK...',
              '..KKNKKNHSSK..', '..KKKKKKNSSSK.', '...KKKKKKNSSKK', '....KKKKKKKNKKK', '......l..l.KKK', '......l..l....'],
    'back': ['....KKK.......', '...KKKeKBB....', '...KNKKKBBB...', '...KKKK.......', '...KKKNSK.....',
             '..KNKKNHSSK...', '..KKNKKNHSSK..', '..KKKKKKNSSSK.', '...KKKKKKNSSKK', '....KKKKKKKNKKK', '......l..l.KKK',
             '......l..l....'],
    'step': ['....KKK.......', '.BBKeKKK......', 'BBBKKKNSK.....', '...KKKNSSK....', '..KNKKNHSSK...',
             '..KKNKKNHSSK..', '..KKKKKKNSSSK.', '...KKKKKKNSSKK', '....KKKKKKKNKKK', '.....l...l.KKK', '....l....l....'],
    'peck': ['...........KK.', '.........KKKKK', '.......KNSSKK.', '.....KKNHSSK..', '....KKNHSSKK..',
             '...KKKNSSKKK..', '..KKeKKKKKK...', '.KKKKKKKKK....', 'BBKK..l..l....', 'BB....l..l....', 'B.....l..l....'],
    'up': ['BB.KKK........', '.BBKeKK.......', '..BKKKNK......', '...KKKNSK.....', '..KNKKNHSSK...',
           '..KKNKKNHSSK..', '..KKKKKKNSSSK.', '...KKKKKKNSSKK', '....KKKKKKKNKKK', '......l..l.KKK', '......l..l....'],
}
INK = {'K': '#12142E', 'N': '#1E2C54', 'S': '#4A6AA4', 'H': '#86A6D4', 'B': '#23243A', 'e': '#7C8CB4', 'l': '#2A2234'}
# (left column, row of its feet)
PERCH = {True: (37, 38), False: (36, 44)}
# the raven's part: (first pose, sprite, columns from its place)
PART = [(0, 'stand', 0), (3, 'back', 0), (7, 'stand', 0), (9, 'step', -1), (10, 'stand', -2), (12, 'step', -3),
        (13, 'stand', -4), (15, 'peck', -4), (17, 'stand', -4), (18, 'up', -4), (22, 'stand', -4), (24, 'step', -3),
        (25, 'stand', -2), (27, 'step', -1), (28, 'stand', 0)]


def raven(im, art, p):
    _, name, dx = [a for a in PART if a[0] <= p][-1]
    rows = RAVEN[name]
    x0, feet = PERCH[art]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in INK:
                im[feet - len(rows) + 1 + j, x0 + dx + i] = arr(INK[ch])


# ---- one pose

_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        P = Picture()
        for rank in HILLS[art]:
            for h in rank[-1]:
                hill(P, *h, rank)
        ground(P, art)
        small_logs(P, art)
        great_log(P, art)
        small_logs_near(P, art)
        chips(P, art)
        _STILL[art] = (sky, P)
    return _STILL[art]


def small_logs_near(P, art):
    """The short drum close to us lies before the great log."""
    keep = PLACES[art]
    PLACES[art] = [q for q in keep if q[0] == 'stub']
    small_logs(P, art)
    PLACES[art] = keep


def frame_at(p, art):
    sky, P = still(art)
    Q = P.copy()
    grass(Q, art, p)
    im = Q.render(sky, gleam(p, art), cloud(p, art))
    sparkles(im, art, p)
    raven(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'stone')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)} | set(INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'day': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
