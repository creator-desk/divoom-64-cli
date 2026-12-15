"""chisos-window: The Window, in the Texas series.

The picture. Sunset in the Chisos Mountains of Big Bend, looking west from the basin. Two dark walls of old volcanic rock
fall toward each other and leave one gap, the Window. The walls are unlike: on the left a pointed peak with a broken,
steep ridge, in shade and black-violet; on the right a higher, blockier wall that comes down in cliffs and ledges and
runs out in a long gentle foot, its faces toward the gap still rose and rust. Through the gap lies the desert far below,
rank behind rank of low mesas in mauve with gold haze between them, under a blaze of gold with the sun low beside the
left ridge. In front a big agave spreads its thick blue-green leaves, each with a lit edge, with a smaller one at the
corner. A roadrunner stands on a long low rock: streaked brown, a shaggy crest, a long bill, a long dark tail.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): 32 poses. The bird stands and
looks at the gap. It lifts its crest, tips its tail up and down, runs a few quick steps along the rock, stops tall and
looks out, then turns, runs back, turns again and stands as it began. Meanwhile the light in the gap sinks from pale
gold to deep orange and eases back, once, slowly, and the lit faces of the rock go with it. Frame 0: the bird standing,
the gap at its brightest.

The face. The same view from a little further back: the walls keep to the side columns beside the clock and the blaze
starts below row 28, so nothing at x 10-54 above row 28 changes. The art version comes closer, with taller walls, two
thin drifts of evening cloud, and a larger agave.

The shared ramps and helpers (Tones, vn, ease, colours, whole, beat) are the opener's (bluebonnets_hill_country.py).
This design's own: tx_window_rock (volcanic rock, black-violet to peach), tx_window_agave (blue-green leaf to a cream
edge), and
- inside: a shape given by its corners, as a mask;
- wall: a mountain wall lit by ribs, each with a side toward the gap and a side away from it;
- leaf, agave: a rosette of thick pointed leaves, back to front, each with a lit and a shaded half;
- ranks: far mesas that fade into gold haze at the foot.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chisos-window'
FRAMES, SPEED = 48, 200
META = {"title": "The Window", "category": "nature",
        "description": "Sunset fills the gap called the Window in Big Bend's Chisos Mountains, while a roadrunner runs "
                       "along a rock beside the agaves. #texas #bigbend #pixelart"}
# the series' pair: a warm white clock and a gold date, on the deep upper sky
TEXT = ('#FFF6E0', '#FFD080')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # evening sky: 0-2 deep blue-violet, 3-4 violet, 5-6 rose, 7-8 peach to gold, 9-10 pale gold
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    # bluebonnet and other violet-blue flowers: indigo shade, clear violet-blue, pale tips
    'tx_bluebonnet': pk.make_ramp(['#1A1450', '#28268C', '#3A42C6', '#5570F0', '#8FA6FA', '#CDD2FC', '#FCF8F0']),
    # gold grass: plains, desert scrub, dust, ploughed edges
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    # live oak, cedar, cypress, agave: blue-black to olive gold
    'tx_oak': pk.make_ramp(['#0C1632', '#132E38', '#20483A', '#3E6A38', '#7E8E3C', '#D8C466']),
    # limestone, adobe, concrete, white paint, steel: violet in shade, cream in the sun
    'tx_limestone': pk.make_ramp(['#33305E', '#625C88', '#9A8CA2', '#D2BCAA', '#F5E0BE', '#FFF9E4']),
    # red canyon rock, ploughed red earth, brick
    'tx_canyon': pk.make_ramp(['#2C133A', '#62203E', '#A23A3A', '#D8603E', '#F59A64', '#FFD6A6']),
    # river, spring and Gulf water: night blue, river blue, spring turquoise, pale shine
    'tx_water': pk.make_ramp(['#0C1A48', '#123E74', '#18729A', '#2EAEB4', '#86DCC8', '#F4F2D6']),
    # weathered wood, bark, dark animals: plum-black to bleached cedar
    'tx_wood': pk.make_ramp(['#1B142E', '#3A2C40', '#645056', '#947E78', '#C8B29C', '#F2E2C6']),
    # distance, smoke and dust: blue hills, mauve, rose, peach haze
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    # lamplight, embers, a lit window: plum, rust, orange, amber, cream
    'tx_lamp': pk.make_ramp(['#3A1440', '#862C40', '#D65A30', '#FD9836', '#FFD068', '#FFF6CE']),
    # this design's own: old volcanic rock, black-violet to peach; and agave, blue-green with a cream edge
    'tx_window_rock': pk.make_ramp(['#1B1136', '#36204E', '#642C54', '#A4464C', '#E07C50', '#FFC482']),
    'tx_window_agave': pk.make_ramp(['#101C3C', '#1A3F54', '#3A747A', '#78AE9E', '#C4DAB4', '#FFF2CC']),
})


# ---- helpers the series shares

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breeze, a lamp, a cloud's
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t


# ---- the plan of each version

PLAN = {
    True: dict(
        sky=[(0, 0.6), (9, 2.4), (16, 4.2), (21, 5.8), (26, 7.4), (31, 9.0), (64, 9.4)],
        left=[(-2, 24), (1, 21.6), (3, 22.6), (4.6, 15), (7, 13.4), (8.4, 8.4), (10.4, 7), (12.2, 9.4), (12.8, 14.6),
              (15.6, 17), (16.2, 23), (15.6, 27), (19, 29.6), (20, 33), (22.6, 34.4), (22.8, 40), (25, 42), (25.4, 46),
              (28, 48), (30, 64), (-2, 64)],
        right=[(66, 1), (61, 1.4), (57, 3), (55.6, 10.6), (52.6, 12), (51.6, 20.4), (53, 23), (49, 25), (47.8, 30.4),
               (43, 32), (41.6, 36.4), (39, 37.6), (36.6, 41.4), (32.4, 43), (30, 46), (28, 48), (26, 64), (66, 64)],
        ribs_l=[[(10.4, 7), (9, 24), (4, 44)], [(13, 15), (13, 30), (10, 50)], [(17, 28), (18, 40), (17, 54)],
                [(3, 22), (-1, 40)], [(23, 37), (23, 54)]],
        ribs_r=[[(61, 1), (63, 18), (66, 34)], [(56, 8), (57, 22), (60, 42)], [(52, 18), (53, 30), (55, 46)],
                [(48, 27), (49, 37), (50, 50)], [(42, 33), (43, 42), (44, 52)], [(36, 42), (37, 52)]],
        sun=(22.6, 31.4, 4.2), horizon=36,
        floor=[(0, 53), (14, 51), (28, 50), (40, 51.5), (52, 50), (64, 48)],
        rock=[(31, 64), (32, 60.4), (34.4, 59.4), (35, 56), (40, 55), (47, 55), (50, 54.2), (57, 54.4), (58.4, 56),
              (62, 56.4), (63, 59), (66, 60), (66, 64)],
        home=46, feet=54, agaves=[(12.5, 62.5, 1.0, 0), (60.5, 66, 0.78, 1)],
    ),
    False: dict(
        sky=[(0, 0.5), (12, 1.8), (24, 3.4), (28, 5.2), (32, 7.4), (37, 9.0), (64, 9.4)],
        left=[(-2, 23), (0, 20), (1.6, 21), (2.6, 15), (4.4, 13.4), (5.4, 10), (7, 9.4), (8, 11.6), (8.4, 17), (10, 19),
              (10.2, 26), (10, 29), (13.6, 31.4), (14.4, 35), (17, 36.6), (17.2, 41.4), (20, 43.4), (20.6, 47),
              (23, 49), (25, 64), (-2, 64)],
        right=[(66, 3), (62, 4), (59.4, 6), (58.4, 13.6), (56, 15), (55.4, 23), (56.4, 26), (53, 28), (51.8, 33),
               (46.6, 34.6), (45.4, 39), (41, 40), (39, 43.4), (33, 44.6), (27.6, 46.6), (23, 49), (21, 64), (66, 64)],
        ribs_l=[[(6.6, 10), (5, 26), (0, 44)], [(9, 18), (8, 34), (5, 50)], [(13, 31), (13, 42), (11, 56)],
                [(1, 20), (-3, 40)], [(18, 40), (18, 54)]],
        ribs_r=[[(62, 5), (63, 20), (66, 34)], [(59, 12), (60, 26), (62, 42)], [(55, 24), (56, 34), (58, 46)],
                [(51, 32), (52, 42), (54, 52)], [(45, 37), (46, 45), (47, 54)], [(38, 43), (39, 54)]],
        sun=(19.0, 35.0, 4.3), horizon=40,
        floor=[(0, 54), (14, 52.6), (26, 51.4), (40, 53), (52, 52), (64, 50)],
        rock=[(31, 64), (32, 61.4), (34.4, 60.4), (35, 57), (40, 56), (47, 56), (50, 55.2), (57, 55.4), (58.4, 57),
              (62, 57.4), (63, 60), (66, 61), (66, 64)],
        home=46, feet=55, agaves=[(11.5, 63, 0.88, 0), (61, 66.5, 0.7, 1)],
    ),
}


# ---- rock and desert

def inside(pts, x=None, y=None):
    """The mask of the shape with these corners, by pixel centres."""
    x, y = (XX + 0.5 if x is None else x), (YY + 0.5 if y is None else y)
    on = np.zeros(x.shape, bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1:
            cross = (y0 > y) != (y1 > y)
            on ^= cross & (x < x0 + (x1 - x0) * (y - y0) / (y1 - y0))
    return on


def wall(T, warm, pts, ribs, side, notch, art):
    """A mountain wall. side: +1 when the gap lies to its right. Each rib has a face toward the gap and one away from
    it; crags run down the faces, and the foot of the wall sinks into blue shade. warm collects how much of the sunset
    each pixel takes."""
    on = inside(pts)
    best, off = np.full((N, N), 99.0), np.zeros((N, N))
    for i, rib in enumerate(ribs):
        xs, ys = [p[0] for p in rib], [p[1] for p in rib]
        rx = np.interp(YY, ys, xs) + 1.5 * (vn(YY, 0 * YY + i, 3.2, 31 + i) - 0.5)
        d = (XX - rx) * side
        near = np.where(YY < ys[0] - 1, 99.0, np.abs(d) + 0.9 * (d < 0))
        off = np.where(near < best, d, off)
        best = np.minimum(best, near)
    lit = np.clip(0.55 - 0.20 * np.abs(off), 0, 1) * 1.6 * (off >= -0.4) - 0.9 * (off < -0.4)
    crag = vn(XX + 0.25 * side * YY, YY / 3.4, 1.7, 5 + side) - 0.5
    reach = np.exp(-np.hypot(XX - notch[0], 0.8 * (YY - notch[1] + 4)) / 27)
    low = ease((YY - 37) / 13)
    if side > 0:
        s = 1.5 + 0.9 * lit + 1.1 * crag + 0.6 * reach
    else:
        s = 1.9 + (1.2 + 2.0 * reach) * lit + 1.5 * crag + 2.3 * reach
    bed = (YY + 0.45 * side * XX + 5.0 * vn(XX, YY, 7.0, 17 + side)) % 8.0           # broken ledges, tilted
    s = s + 0.9 * (bed < 1.0) * (vn(XX, YY, 3.0, 23) > 0.42) - 0.7 * ((bed >= 1.0) & (bed < 2.4))
    s = s * (1 - 0.62 * low) + 0.5 * low
    T.put(on, 'tx_window_rock', whole(np.clip(s, 0.2, 7.5)))
    warm[on] = (np.clip((s - 1.6) / 3, 0, 1))[on]
    edge = on & ~(np.roll(on, -side, 1) & np.roll(on, 1, 0)) & (YY < notch[1]) & (YY > 0)      # the lit rim
    glow = reach * (1.2 + 4.6 * vn(XX, YY, 2.6, 41))
    T.step[edge] = np.round(np.clip(T.step + 0.6 + glow, 0, 8.4))[edge]
    warm[edge] = 0.8
    return on


def ranks(T, warm, P):
    """The desert far below: ranks of low mesas, mauve, each fading to gold haze at its foot."""
    h = P['horizon']
    x0 = P['sun'][0]
    for i, (dy, tone, pts) in enumerate((
            (0, 6.6, [(-20, 1), (-6, 0.4), (-2, 1.4), (2, 1), (6, -0.8), (9, -1), (11, 0.6), (30, 0.2)]),
            (3, 4.8, [(-20, 0), (-5, 0.6), (-3, -0.6), (1, -0.8), (3, 1), (8, 1.2), (12, 0), (30, 0)]),
            (6, 3.6, [(-20, 0), (-3, 1), (1, 1.2), (4, 0), (7, -0.4), (10, 0.8), (30, 1)]),
            (9, 2.4, [(-20, 0), (30, 0)]))):
        top = np.round(h + dy + np.interp(XX - x0, [p[0] for p in pts], [p[1] for p in pts]))
        on = YY >= top
        T.put(on, 'tx_haze', whole(tone + 1.6 * np.clip((YY - top) / 3, 0, 1), 2))
        warm[on] = 0.7
    # level gleams of haze between the ranks, gold
    for dy, a, b in ((2, -6, 3), (2, 8, 14), (5, -2, 2), (5, 5, 10)):
        on = (YY == h + dy) & (XX >= x0 + a) & (XX <= x0 + b)
        T.put(on, 'tx_sky', 8.4)
        warm[on] = 1.0


def floor(T, warm, P, notch):
    """The basin below the gap: dark scrub in overlapping folds, with a breath of warm light under the gap."""
    for i, (drop, base) in enumerate(((0, 1.9), (4, 1.4), (8, 0.9))):
        xs, ys = [p[0] for p in P['floor']], [p[1] for p in P['floor']]
        top = np.round(np.interp(63 - XX if i == 1 else XX, xs, ys) + drop - 1.4 * vn(XX, 0 * XX + i, 2.6, 3 + i))
        on = YY >= top
        reach = np.exp(-((XX - notch[0] - 3 * i) / 12) ** 2)
        s = base + 1.0 * (YY == top) + 1.0 * (vn(XX, YY * 1.4, 2.4, 29 + 7 * i) - 0.5) + (0.9 - 0.3 * i) * reach
        T.put(on, 'tx_oak', whole(np.clip(s, 0.3, 5)))
        warm[on] = 0.0


def ledge(T, warm, P):
    """The bird's rock: long and low, its broken top lit, its front in shade with a few slanting cracks."""
    on = inside(P['rock'])
    top = np.where(on.any(0), on.argmax(0), 99)[None, :]
    down = YY - top
    s = np.where(down == 0, 7.6, np.where(down == 1, 5.6, 3.6 - 0.35 * down))
    s = s + np.where(down < 2, 0, 1.6) * (vn(XX + 0.8 * YY, YY * 1.3, 2.8, 21) - 0.5) - 0.05 * (XX - 34)
    crack = (np.abs((XX - 0.7 * YY) % 11 - 4 - 1.5 * vn(YY, 0 * YY, 2, 4)) < 0.5) & (down > 1)
    T.put(on, 'tx_window_rock', whole(np.clip(s - 1.8 * crack, 0.6, 8)))
    warm[on] = 0.0


# ---- the agaves: (degrees from straight up, length, width, tone), back to front

LEAVES = [
    [(-18, 15.5, 2.0, -1.2), (40, 14, 2.0, -1.4), (-64, 13.5, 1.9, -1.1), (12, 16.5, 2.2, -.6), (-42, 15.5, 2.2, -.4),
     (64, 14.5, 2.1, -.7), (-86, 12.5, 2.0, -.3), (88, 13, 2.0, -.8), (-21, 11, 2.5, .4), (36, 10.5, 2.5, .2),
     (-62, 8.5, 2.4, .4), (7, 8, 2.6, .7)],
    [(-46, 15, 2.1, -1), (-14, 16.5, 2.2, -.7), (16, 14, 2.1, -.9), (-74, 13, 2.1, -.3), (-30, 10, 2.6, .5), (6, 8, 2.5, .6)],
]


def leaf(T, x, y, deg, length, wide, tone, sun):
    """One thick leaf: widest a third of the way out, then a long taper to a dark spine; the half toward the light is
    paler, with a cream edge, and the other half is in shade."""
    a = math.radians(deg)
    ux, uy = math.sin(a), -math.cos(a)
    px, py = XX + 0.5 - x, YY + 0.5 - y
    along, across = px * ux + py * uy, px * -uy + py * ux
    across = across + 0.010 * math.copysign(1, deg) * np.maximum(0, along) ** 1.6 * (abs(deg) > 30)     # droops a little
    t = along / length
    half = wide * np.where(t < 0.55, 0.72 + 0.28 * t / 0.55, np.clip((1 - t) / 0.45, 0, 1) ** 0.8)
    on = (t >= 0) & (t <= 1) & (np.abs(across) <= np.maximum(0.5, half))
    sunward = math.copysign(1, math.cos(a) * sun[0] + math.sin(a) * sun[1])
    v = across * sunward / np.maximum(0.6, half)
    s = np.where(v > 0.4, 6.8 + 0.8 * tone, np.where(v < -0.45, 3.0 + 0.6 * tone, 4.6 + 0.7 * tone))
    s = np.where(half < 0.7, 5.6 + 0.8 * tone, s)
    rim = (t >= 0.1) & (t <= 1) & (np.abs(across) <= half + 0.8) & ~on & (T.name == T.index('tx_window_agave'))
    T.put(rim, 'tx_window_agave', 0.8)                          # a dark gap where it lies over another leaf
    T.put(on, 'tx_window_agave', whole(np.clip(s, 0.3, 9.2)))


def agave(T, x, y, z, kind):
    sun = (0.5, -0.85) if kind == 0 else (-0.6, -0.8)        # toward the gap
    for deg, length, wide, tone in LEAVES[kind]:
        leaf(T, x, y, deg, length * z, wide, tone, sun)
    mine = T.name == T.index('tx_window_agave')                 # fill lone dark specks inside the rosette
    pale = np.where(mine & (T.step > 2.5), T.step, 0)
    sides = np.stack([np.roll(pale, *r) for r in ((1, 0), (-1, 0), (1, 1), (-1, 1))])
    speck = mine & (T.step <= 2.5) & ((sides > 0).sum(0) >= 3)
    T.put(speck, 'tx_window_agave', np.round(sides.sum(0) / np.maximum(1, (sides > 0).sum(0))) - 1)


# ---- the roadrunner, 12-13 px long, drawn facing left

BIRD = {'b': '#B9A6B4', 'c': '#5A3040', 'C': '#A4623E', 'e': '#1A1030', 't': '#F4D29C', 'T': '#BC8250',
        'w': '#FFF2D4', 'd': '#70443A', 'K': '#A06A50', 'D': '#63404A', 'p': '#F0D0A0', 'l': '#D8A47C'}
POSES = {
    'stand': ['....CCCc....p',
              'bbbeTcCC...KK',
              '...wtTc...KKD',
              '...wdT...KKD.',
              '....wtTdTKD..',
              '....wtTTddT..',
              '.....wwtTTd..',
              '......l.l....',
              '.....ll.l....'],
    'crest': ['......CC.....',
              '....CCCc.....',
              'bbbeTCC.....p',
              '...wtTc....KK',
              '...wtT....KKD',
              '...wdT...KKD.',
              '....wtTdTKD..',
              '....wtTTddT..',
              '.....wwtTTd..',
              '......l.l....',
              '.....ll.l....'],
    'level': ['......CC.....',
              '....CCCc.....',
              'bbbeTCC......',
              '...wtTc......',
              '...wtT.......',
              '....wtTdTT...',
              '....wtTTddKKK',
              '.....wwtTTDDp',
              '......l.l....',
              '.....ll.l....'],
    'down': ['......CC.....',
             '....CCCc.....',
             'bbbeTCC......',
             '...wtTc......',
             '...wtT.......',
             '....wtTdTT...',
             '....wtTTddK..',
             '.....wwtTTKK.',
             '......l.l.DKK',
             '.....ll.l..Dp'],
    'runa': ['....CCCC.....',
             'bbbeTccC.....',
             '...wtTc......',
             '....wtTdTTKKK',
             '....wtTTddDDp',
             '.....wwtTT...',
             '.....l...l...',
             '....l.....l..'],
    'runb': ['....CCCC.....',
             'bbbeTccC.....',
             '...wtTc....Kp',
             '....wtTdTTKKD',
             '....wtTTddDD.',
             '.....wwtTT...',
             '.......l.l...',
             '.......ll....'],
    'look': ['......CC.....',
             '....CCCc.....',
             'bbbeTCC......',
             '...wtTc......',
             '...wtT.......',
             '...wtTd......',
             '....wtTdTT...',
             '....wtTTddKKK',
             '.....wwtTTDDp',
             '......l.l....',
             '.....ll.l....'],
    'turn': ['..CCc...',
             '.CCcCC..',
             'beTcC...',
             '..wtTc..',
             '..wdTd..',
             '..wtTdT.',
             '..wtTTdK',
             '...wtTKK',
             '....l.lD',
             '...ll.l.'],
}


def bird(im, pose, x, foot, right=False):
    """Lay a pose with its feet on row `foot`, its body over column x. Only ever mirrored, never turned."""
    rows = POSES[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in BIRD:
                px, py = x + (5 - i if right else i - 5), foot - len(rows) + 1 + j
                if 0 <= px < N and 0 <= py < N:
                    im[py, px] = arr(BIRD[ch])


# the story: {pose of the beat: (drawing, columns from home, facing right)}
WALK = {5: ('crest', 0, 0), 6: ('crest', 0, 0), 7: ('level', 0, 0), 8: ('down', 0, 0), 9: ('level', 0, 0),
        10: ('crest', 0, 0), 11: ('crest', 0, 0), 12: ('runa', -2, 0), 13: ('runb', -5, 0), 14: ('runa', -8, 0),
        15: ('look', -8, 0), 16: ('look', -8, 0), 17: ('look', -8, 0), 18: ('look', -8, 0), 19: ('look', -8, 0),
        20: ('turn', -8, 0), 21: ('runa', -6, 1), 22: ('runb', -3, 1), 23: ('runa', 0, 1), 24: ('level', 0, 1),
        25: ('turn', 0, 1), 26: ('level', 0, 0), 27: ('level', 0, 0)}


# ---- the light

def sink(p):
    """How far the sunset has sunk at pose p, 0..1: down once, held a little, and back."""
    return float(min(ease((p - 5) / 10), 1 - ease((p - 20) / 10)))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        xs, ys = [r for r, _ in P['sky']], [s for _, s in P['sky']]
        s = np.interp(YY, xs, ys)
        x, y, r = P['sun']
        far = np.hypot(XX + 0.5 - x, 1.25 * (YY + 0.5 - y))
        s = s + 1.0 * np.exp(-(far / 9) ** 2) - 0.035 * np.maximum(0, XX - x) * ease((YY - 24) / 6)
        S = Tones()
        S.put(s > -1, 'tx_sky', whole(np.clip(s, 0, 9.4), 4))
        if art:
            drifts(S, s)
        warm = np.ones((N, N))
        disc = np.hypot(XX + 0.5 - x, YY + 0.5 - y) <= r
        S.put(disc, 'tx_sky', 10)
        warm[disc] = 0.5
        T = Tones()
        ranks(T, warm, P)
        notch = P['left'][-3]
        wall(T, warm, P['right'], P['ribs_r'], -1, notch, art)
        wall(T, warm, P['left'], P['ribs_l'], 1, notch, art)
        floor(T, warm, P, notch)
        ledge(T, warm, P)
        for a in P['agaves']:
            agave(T, *a)
            warm[T.name == T.index('tx_window_agave')] = 0.0
        if not art:
            warm *= np.where((XX >= 9) & (XX <= 55), ease((YY - 27) / 5), 1.0)
        _STILL[art] = (S, T, warm)
    return _STILL[art]


DRIFTS = [(19, 12, 'aaabbbbba..aab'), (24, 13, 'bbcccccccccbbbaaa'), (30, 14, 'aabbccca'),
          (33, 18, 'abbba.aa'), (30, 19, 'bbcccccccbba')]


def drifts(S, s):
    """Two thin drifts of evening cloud over the gap, lit from below."""
    for x0, y, row in DRIFTS:
        for i, ch in enumerate(row):
            if ch != '.':
                S.dot(x0 + i, y, 'tx_sky', round(2 * (s[y, x0 + i] + {'a': 0.7, 'b': 1.2, 'c': 1.9}[ch])) / 2)


def frame_at(p, art):
    P = PLAN[art]
    S, T, warm = still(art)
    im = np.zeros((N, N, 3))
    d = sink(p) * warm
    sky_, land = S.copy(), T.copy()
    sky_.step = S.step - 1.2 * d * ease((S.step - 3.5) / 3)
    for i, name in enumerate(sky_.names):
        on = sky_.name == i
        im[on] = colours(name, whole(sky_.step, 4))[on]
    for i, name in enumerate(land.names):
        on = land.name == i
        im[on] = colours(name, whole(land.step - 0.9 * d, 4))[on]
    pose, dx, right = WALK.get(p, ('stand', 0, False))
    bird(im, pose, P['home'] + dx, P['feet'], right)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'sunset')


if __name__ == '__main__':
    stops = [(y, pk.shade('tx_sky', s)) for y, s in PLAN[False]['sky'][:3]]
    keep = {hexc(colours('tx_sky', whole(np.array(s), 4))) for s in np.arange(0, 3.6, 0.25)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'dusk': stops},
                                 keep=keep)
    pk.finish(problems, code)
