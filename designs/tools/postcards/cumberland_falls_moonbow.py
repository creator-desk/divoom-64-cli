"""cumberland-falls-moonbow: Moonbow, of the Kentucky series.

The picture. Cumberland Falls at night: a broad, low curtain of silver water, far wider than it is high, curving a little
across the river under a dark wooded rim. A moonbow stands in the mist at its foot, one wide pale arc from the water on the
left to the boulders on the right, silver with a breath of rose, gold, mint and lilac. Dark rocks break the silver river, and
three small visitors in jackets stand on a flat rock near us, seen from behind.

The light. A rainbow always stands opposite its light, so the full moon is high behind us and cannot be in the picture, and
neither can its reflection in the water ahead. Its light shows it instead: on the water, on the tops of the trees, on the
rock and on the visitors' backs, and in their shadows, which fall away from us.

The story, once a loop (48 frames at 200 ms). Frame 0: the bow is complete. The mist thins and the bow fades to a trace.
Then the mist thickens, and the bow grows along its arc from the left foot to the right one. The visitor in the red jacket
points at it. The arm comes down again, and the bow holds.

The face. The scene is drawn again, lower and smaller, under a plain night sky; nothing at x 10-54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cumberland-falls-moonbow'
FRAMES, SPEED = 48, 200
META = {"title": "Moonbow", "category": "nature",
        "description": "A pale moonbow stands in the mist of Cumberland Falls on a full-moon night, the river silver and "
                       "three visitors on the rocks. #kentucky #waterfall #pixelart"}
# the series' pair for night scenes, light on dark
TEXT = ('#E2F6E2', '#FFD45E')

pk.register_ramps({
    # the series' evening and night sky: blue night (0-2), slate violet (3-4)
    'ky_dusk': pk.make_ramp(['#0C1C44', '#1C3C74', '#4A5A9C', '#96688E', '#DC8460', '#FDB850', '#FFE9A4']),
    # falling water and foam by moonlight: blue shade (0-3), slate blue (4-6), silver (7-10)
    'ky_moon_fall': pk.make_ramp(['#18244A', '#2E4272', '#4C689A', '#7C9AC0', '#B2CADE', '#EAF4F4']),
    # the river: deep blue (0-3), blue (4-5), silver (6-10)
    'ky_moon_river': pk.make_ramp(['#0E1E42', '#1C3866', '#345C8E', '#6288B2', '#A2C0D6', '#E6F2F2']),
    # sandstone by moonlight: near black (0-1), slate violet (2-5), silver (6-10)
    'ky_moon_rock': pk.make_ramp(['#10142E', '#22274C', '#3C416C', '#646A94', '#989EBC', '#D0D6E0']),
    # the wooded rim: blue-green shade (0-3), moonlit leaf (4-7)
    'ky_moon_wood': pk.make_ramp(['#0A1830', '#102842', '#1A3C54', '#2C5868', '#4C7E86', '#88AEAC']),
    # jackets: red, and gold, a little cooled by the night
    'ky_moon_red': pk.make_ramp(['#3A1030', '#7A1C3C', '#C03048', '#E85C5C', '#F8A498', '#FFE0D4']),
    'ky_moon_gold': pk.make_ramp(['#3A2C3C', '#6E5248', '#A88450', '#D8B468', '#F0D898', '#FFF2CC']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def line(pts, x=None):
    """Straight runs through (x, row) points, for every column."""
    return np.interp(XX if x is None else x, [a for a, _ in pts], [b for _, b in pts])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, self.step)[on]


# ---- sky, wooded rim, rock

def sky(T, P):
    T.put(YY < N, 'ky_dusk', whole(np.interp(YY, *P['sky']), 4))
    for x, y, s in P['stars']:
        T.dot(x, y, 'ky_moon_fall', s)


def woods(T, ranks):
    """Ranks of round crowns, far to near. Each rank: its skyline, the crowns' radius, its tone, a seed. The moon lights
    the crowns' upper left."""
    for pts, r0, tone, seed in ranks:
        T.put(YY >= line(pts) + r0, 'ky_moon_wood', max(0.6, tone - 1.6))
        x, n = -3.0, 0
        while x < N + 4:
            r = r0 * (0.72 + 0.6 * _hash(n, 1, seed))
            cy = float(line(pts, x)) + r * (0.9 + 0.5 * _hash(n, 2, seed))
            a = np.arctan2(YY - cy, XX - x)
            rag = 0.92 + 0.20 * vn(4 + 3 * np.cos(a), 4 + 3 * np.sin(a), 1.0, seed + n)
            d = np.hypot((XX - x) / 1.12, YY - cy) / (r * rag)
            light = -0.45 * (XX - x) / r - 0.85 * (YY - cy) / r
            s = tone + 1.25 * light + 1.3 * (vn(XX, YY, 1.6, seed + 9 + n) - 0.5) + 0.8 * (_hash(n, 3, seed) - 0.5)
            T.put(d <= 1, 'ky_moon_wood', whole(np.clip(s, 0.6, 6.6)))
            x += r * (1.15 + 0.5 * _hash(n, 4, seed))
            n += 1


def cliff(T, P):
    """The gorge's wall beside the fall: dark broken beds that dip away to the right, a few lips catching the moon."""
    C = P['cliff']
    on = (YY >= line(C['top'])) & (YY <= C['foot'])
    v = YY - 0.10 * (XX - 46) + 1.2 * (vn(XX, 0 * XX, 5.0, 31) - 0.5)
    s = np.full((N, N), 1.6)
    for row, tone, lip in C['beds']:
        s = np.where(v >= row, tone, s)
        s = np.where((v >= row) & (v < row + 1) & (vn(XX, 0 * XX, 4.0, int(row)) > 0.42), lip, s)
    s = s + 1.1 * (vn(XX + 0.4 * YY, YY * 0.6, 2.6, 33) - 0.5)
    T.put(on, 'ky_moon_rock', whole(np.clip(s, 0, 6)))


def boulder(T, cx, cy, rx, ry, seed, tone=2.4):
    """A rounded box of rock in flat faces: a lit top, a half-lit left face and a dark right one, split along a slant."""
    u, v = (XX - cx) / rx, (YY - cy) / ry
    a = np.arctan2(v, u)
    d = (np.abs(u) ** 2.6 + np.abs(v) ** 2.6) ** (1 / 2.6)
    d = d * (0.94 + 0.22 * vn(4 + 2.4 * np.cos(a), 4 + 2.4 * np.sin(a), 1.0, seed))
    lean = 0.5 * (_hash(seed, 1, 5) - 0.5)
    tilt = 0.3 if seed % 2 else -0.3
    s = np.where(v < -0.28 + tilt * u, tone + 3.4, np.where(u + lean * v < 0.1, tone + 1.0, tone - 1.2))
    s = s + 0.9 * (vn(XX + 0.5 * YY, YY, 2.2, seed + 3) - 0.5) - 0.8 * ease((v - 0.4) / 0.6)
    T.put(d <= 1, 'ky_moon_rock', whole(np.clip(s, 0, 8)))


def slab(T, S):
    """The flat rock the visitors stand on: a pale top that tilts a little, over a dark broken front."""
    top, edge = np.round(line(S['top'])), np.round(line(S['edge']) + 1.2 * (vn(XX, 0 * XX, 3.4, 51) - 0.5))
    s = S['tone'] + 1.3 * (vn(XX, YY * 2.2, 5.0, 52) - 0.5) + 0.9 * (YY == top)
    T.put((YY >= top) & (YY <= edge), 'ky_moon_rock', whole(np.clip(s, 3, 8)))
    u = XX + 0.5 * (YY - edge) + 2.0 * (vn(XX, YY, 6, 53) - 0.5)
    s = np.select([u < c for c, _ in S['faces']], [t for _, t in S['faces']], 1.0)
    for c, _ in S['faces']:
        s = np.where(np.abs(u - c) < 0.5, 0.2, s)
    T.put(YY > edge, 'ky_moon_rock', whole(np.clip(s - 0.10 * (YY - edge), 0, 5)))


# ---- water

def curtain(P, p):
    """The fall: one broad sheet made of streams of unlike width. Each column keeps its own tone, and soft dashes slide down
    it 2 px a pose in a period of 16."""
    F = P['fall']
    T = Tones()
    top = np.round(line(F['lip']) + 1.1 * (vn(XX, 0 * XX, 2.6, 61) - 0.5))
    foot = line(F['foot'])
    v = np.clip((YY - top) / np.maximum(foot - top, 1), 0, 1)
    body = line(F['streams'])
    thread = 2.0 * (_hash(XX, 0 * XX, 62) - 0.5)
    phase = 10 * vn(XX, 0 * XX, 1.6, 63)
    dash = 0.5 + 0.5 * np.cos(2 * math.pi * (YY - 2 * p + phase) / 16)
    s = body + thread * (0.5 + 0.5 * v) - (0.3 + 1.3 * v) * dash + 1.9 * (YY <= top + 0.5) - 0.9 * ease(v) + 0.5
    on = (YY >= top) & (YY <= foot + 1) & (XX <= F['end'] - 0.6 + 1.8 * v + 1.8 * (vn(YY, 0 * YY, 2.6, 64) - 0.5))
    T.put(on, 'ky_moon_fall', whole(np.clip(s, 1.4, 7.6), 2))
    return T


def river(P, p):
    """The river running toward us: silver where the moon strikes it, darker in the still reaches. A broad soft swell of
    light slides along its level ripples, one whole pixel a pose."""
    R = P['river']
    T = Tones()
    n = 0.5 + 0.5 * np.cos(2 * math.pi * ((XX - p) / 32 + _hash(YY, 1, 71)))
    m = 0.5 + 0.5 * np.cos(2 * math.pi * (XX / 21 + _hash(YY, 2, 75) + 0.4 * vn(XX, YY, 6, 73)))
    reach = 15 + 5 * np.clip((YY - R['top']) / (N - R['top']), 0, 1)
    path = np.exp(-((XX - line(R['path'], YY)) / reach) ** 2)
    s = R['tone'] + 4.2 * path + 1.6 * (n - 0.5) + 2.4 * (m - 0.5) - 0.7 * (YY % 2)
    T.put(YY >= R['top'], 'ky_moon_river', whole(np.clip(s, 1.6, 8.6)))
    return T


def mist_at(p):
    """How thick the mist is, 0..1: it thins in the first third of the loop and gathers before the bow does."""
    return float(1 - ease((p - 2) / 8.0)) if p < 12 else float(ease((p - 12) / 9.0))


def mist(P, p):
    """How much mist lies over each pixel, 0..1: small unlike puffs along the foot of the fall that swell and lift."""
    full = mist_at(p)
    t = 2 * math.pi * p / BEATS
    m = np.zeros((N, N))
    for x, y, rx, ry, a, ph in P['mist']:
        cx, cy = x + 1.6 * math.sin(t + ph), y - 1.0 - 1.3 * math.cos(t + ph)
        d = np.hypot((XX - cx) / rx, (YY - cy) / (ry * np.where(YY > cy, 0.7, 1)))
        d = d * (0.9 + 0.3 * vn(XX + 9 * ph, YY, 2.6, 81))
        m = 1 - (1 - m) * (1 - a * (0.6 + 0.4 * full) * ease(1.35 * (1 - d)))
    return np.clip(m, 0, 0.86)


# ---- the bow

# from the outer edge inward: (colour, weight)
BOW = [('#ECBACA', 0.80), ('#FAEACC', 1.0), ('#E0F5EA', 1.0), ('#C0CAF2', 0.85)]
TRACE = 0.20                          # how much of the bow is left when the mist is thin


def bow_at(p):
    """(how far along its arc the bow has grown, how strong the whole arc is) at pose p."""
    if p < 14:
        return 1.28, 1 - (1 - TRACE) * float(ease((p - 3) / 8.0))
    return 1.28 * (p - 14) / 11.0, TRACE


def bow(im, P, p):
    B = P['bow']
    cx, cy, r = B['at']
    d = r - np.hypot(XX - cx, YY - cy)                           # 0 at the outer edge, growing inward
    a = np.degrees(np.arctan2(cy - YY, cx - XX))                 # 0 at the left foot, 180 at the right
    low, high = B['span']
    q = np.clip((a - low) / (high - low), 0, 1)
    ends = ease((a - low + 4) / 26) * ease((high - a + 4) / 26)
    grown, base = bow_at(p)
    k = base if p < 14 else base + (1 - base) * ease((grown - q) / 0.28)
    k = k * ends * B['light']
    inner = (d > 3.5) & (YY <= B['sill'])                        # the sky within a bow is a little lighter than without
    veil = 0.10 * np.where(inner, k, 0) * np.exp(-np.clip(d - 3.5, 0, 99) / 7)
    im[:] = im * (1 - veil[..., None]) + np.array(rgb('#B8CCE4'), float) * veil[..., None]
    col, cover = np.zeros((N, N, 3)), np.zeros((N, N))
    for i, (c, w) in enumerate(BOW):
        b = np.clip(1.0 - np.abs(d - 0.5 - i), 0, 1) * w
        col += b[..., None] * np.array(rgb(c), float)
        cover += b
    c = col / np.maximum(cover, 1e-6)[..., None]
    k = np.round(np.clip(cover, 0, 1) * k * 20) / 20
    im[:] = im * (1 - k[..., None]) + c * k[..., None]


# ---- the visitors

INK = {'h': ('ky_moon_rock', 0.4), 'H': ('ky_moon_gold', 0.8),
       'r': ('ky_moon_red', 5.4), 'R': ('ky_moon_red', 3.6), 'y': ('ky_moon_gold', 7.0), 'Y': ('ky_moon_gold', 5.0),
       'm': ('ky_moon_fall', 8.6), 'M': ('ky_moon_fall', 6.4), 'b': ('ky_moon_rock', 0.6), 'B': ('ky_moon_rock', 1.6)}
RED = [['.hh..', '.hh..', '.rR..', '.rR..', '.bB..', '.b...'],
       ['.hh..', '.hh..', '.rRr.', '.rR..', '.bB..', '.b...'],
       ['.hh.r', '.hhr.', '.rR..', '.rR..', '.bB..', '.b...']]
GOLD = ['HH', 'HH', 'yY', 'yY', 'Bb', 'Bb']
PALE = ['hh', 'mM', 'mM', 'Bb', '.b']


def visitors(T, P, p):
    arm = 0 if not 20 <= p <= 28 else 1 if p in (20, 28) else 2
    for x, foot, who in P['people']:
        T.sprite({'red': RED[arm], 'gold': GOLD, 'pale': PALE}[who], x, foot, INK)


def shadows(T, P):
    """Their shadows on the slab fall away from us and a little to the right, short on the flat rock."""
    for x, foot, who in P['people']:
        x += who == 'red'
        for dx, dy in ((2, 0), (3, 0), (4, 0)):
            if T.step[foot + dy, x + dx] > 3:
                T.dot(x + dx, foot + dy, 'ky_moon_rock', 2.4)


# ---- the plan

STREAMS = [(0, 4.6), (3, 5.8), (6, 5.6), (8, 3.4), (10, 5.4), (14, 6.2), (17, 5.6), (18, 3.0), (20, 5.0), (25, 6.2), (28, 5.6), (30, 3.4),
           (32, 5.6), (36, 5.8), (38, 3.2), (40, 5.4), (43, 5.6), (46, 4.0)]
PLAN = {
    True: dict(
        sky=([0, 6, 14, 22], [1.4, 2.2, 3.2, 3.6]),
        stars=[(5, 2, 8.4), (17, 4, 6.4), (29, 1, 9.0), (37, 5, 6.6), (47, 2, 7.4)],
        woods=[([(0, 8), (12, 10), (26, 12.5), (38, 12), (50, 8.5), (64, 4)], 3.0, 3.6, 3),
               ([(0, 12.5), (14, 14.5), (30, 17), (44, 15), (54, 11.5), (64, 9)], 3.4, 2.6, 5),
               ([(0, 18), (16, 19), (32, 20.4), (48, 19.4), (64, 16)], 2.8, 1.8, 8)],
        cliff=dict(top=[(0, 23), (44, 23), (48, 21.6), (64, 19.6)], foot=46,
                   beds=[(19, 2.4, 4.6), (23, 1.6, 4.0), (26, 2.6, 4.4), (30.5, 1.4, 3.4), (34, 2.2, 4.0), (38, 1.2, 2.6)]),
        fall=dict(lip=[(0, 23), (8, 24.2), (20, 25.4), (34, 25.4), (46, 24)], foot=[(0, 44), (14, 43.6), (30, 42.4), (48, 40.6)],
                  end=46, streams=STREAMS),
        river=dict(top=42, tone=2.8, path=[(42, 30), (50, 34), (58, 42), (64, 48)]),
        mist=[(1, 44, 11, 5, 0.75, 0.0), (11, 43.6, 10, 8, 0.62, 1.9), (21, 43.4, 12, 5.4, 0.75, 3.4), (31, 42.4, 13, 9, 0.66, 5.0),
              (42, 41.6, 11, 6, 0.75, 0.9), (51, 40, 9, 8, 0.45, 2.7), (26, 44, 24, 3.4, 0.7, 4.2)],
        bow=dict(at=(34.5, 46, 30), light=0.86, sill=46, span=(3, 177)),
        boulders=[(51, 42, 4.6, 3.2, 1, 2.2), (59, 41, 5.4, 4.0, 2, 1.8), (64, 45, 4, 3, 3, 2.6), (55, 45.4, 3.6, 2.2, 4, 2.8),
                  (49, 50.6, 4.4, 2.2, 6, 2.2), (60, 54, 5.4, 3.0, 7, 1.9), (3, 47.6, 4, 2.2, 8, 2.0)],
        slab=dict(top=[(0, 55), (12, 56), (30, 57), (38, 58.4), (41, 61), (44, 66)],
                  edge=[(0, 58.6), (14, 59.6), (30, 60), (38, 60.4), (41, 62), (44, 67)],
                  tone=5.4, faces=[(9, 2.4), (19, 1.4), (30, 2.6), (44, 1.2)]),
        people=[(11, 57, 'gold'), (14, 58, 'red'), (21, 58, 'pale')]),
    False: dict(
        sky=([0, 12, 24, 30], [1.8, 2.8, 3.5, 3.5]),
        stars=[(3, 5, 7.6), (6, 14, 6.0), (60, 8, 8.4), (57, 2, 6.2), (61, 18, 6.0)],
        woods=[([(0, 24), (8, 25.6), (14, 26.4), (34, 26.6), (48, 26.2), (56, 24.6), (64, 22.6)], 3.2, 3.6, 5),
               ([(0, 27.6), (14, 29.4), (30, 30.4), (44, 29.8), (54, 28.2), (64, 26)], 3.0, 2.2, 5)],
        cliff=dict(top=[(0, 34), (44, 34), (48, 32.6), (64, 31)], foot=51,
                   beds=[(30, 2.4, 4.6), (33.4, 1.6, 4.0), (36, 2.6, 4.4), (39.5, 1.4, 3.4), (43, 2.2, 4.0), (46, 1.2, 2.6)]),
        fall=dict(lip=[(0, 34), (8, 35), (20, 36), (34, 36), (46, 35)], foot=[(0, 49.6), (14, 49.4), (30, 48.4), (48, 47)],
                  end=46, streams=STREAMS),
        river=dict(top=48, tone=2.8, path=[(48, 30), (54, 34), (60, 42), (64, 46)]),
        mist=[(1, 50, 11, 4, 0.75, 0.0), (11, 49.6, 10, 6.4, 0.62, 1.9), (21, 49.4, 12, 4.4, 0.75, 3.4), (31, 48.6, 13, 7.4, 0.66, 5.0),
              (42, 48, 11, 5, 0.75, 0.9), (51, 46.8, 9, 6.6, 0.45, 2.7), (26, 50, 24, 2.8, 0.7, 4.2)],
        bow=dict(at=(36.5, 56.5, 27.5), light=0.86, sill=52, span=(8, 172)),
        boulders=[(51, 48.4, 4.4, 2.8, 1, 2.2), (59, 47.6, 5.2, 3.4, 2, 1.8), (64, 51, 4, 2.6, 3, 2.6), (55, 51, 3.4, 2, 4, 2.8),
                  (49, 55.6, 4.2, 1.9, 6, 2.2), (60, 58.4, 5.2, 2.6, 7, 1.9)],
        slab=dict(top=[(0, 58), (12, 58.6), (30, 59.6), (36, 61), (39, 63), (42, 67)],
                  edge=[(0, 61), (14, 61.6), (30, 62), (36, 62.4), (39, 64), (42, 68)],
                  tone=5.4, faces=[(9, 2.4), (19, 1.4), (30, 2.6), (44, 1.2)]),
        people=[(11, 60, 'gold'), (14, 61, 'red'), (21, 61, 'pale')]),
}


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        back, front = Tones(), Tones()
        sky(back, P)
        woods(back, P['woods'])
        cliff(back, P)
        for b in P['boulders']:
            boulder(front, *b)
        slab(front, P['slab'])
        shadows(front, P)
        _STILL[art] = back, front
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, front = still(art)
    im = np.zeros((N, N, 3))
    back.lay(im)
    river(P, p).lay(im)
    curtain(P, p).lay(im)
    k = np.round(mist(P, p) * 14) / 14
    c = colours('ky_moon_fall', np.clip(5.6 + 3.2 * k, 0, 8.4))
    im[:] = im * (1 - k[..., None]) + c * k[..., None]
    front.lay(im)
    bow(im, P, p)
    T = Tones()
    visitors(T, P, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'moonbow')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('ky_dusk', s)) for y, s in zip(*PLAN[False]['sky'])]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
