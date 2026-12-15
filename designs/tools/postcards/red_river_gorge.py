"""red-river-gorge: Natural Bridge, in the Kentucky series.

The picture. Natural Bridge in Red River Gorge early in May: one long, low, thick span of buff and rust sandstone with a flat top
that people walk on. It is seen a little from below and from the left, so its underside and the inner wall of its right pier show
in violet shade, with green light thrown up from the leaves. Its beds run with the span in a few wandering ledges, and pines stand
at each end. Under it the gorge opens: new-green crowns in three depths, a pale cliff, and blue and lilac ridges in the haze.

Something alive. Four hikers on top, five pixels tall, tell how big the rock is. A red-tailed hawk circles below them.

The story, once a loop (48 frames at 200 ms). Frame 0: two hikers look out from the middle of the span and two more stand off to
the left. The two on the left stroll over to the others, who wave; they stop, look at the view, and stroll back. Meanwhile the hawk
makes one wide circle over the forest, passing behind the left pier, and a cloud's shade slides over the trees.

The face. The same bridge, flatter and lower, under a plain soft sky; nothing at x 10-54 above row 28 changes.

How it is made. The front edge of the opening is one hand-placed line. The far edge is that line drawn in toward a vanishing point
low on the left, and what lies between the two is the underside. Crowns are hand-placed in ranks and shaded one by one.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'red-river-gorge'
FRAMES, SPEED = 48, 200
META = {"title": "Natural Bridge", "category": "nature",
        "description": "Hikers stroll across the great sandstone arch of Natural Bridge in Kentucky, with a hawk circling below them "
                       "over the new green forest of Red River Gorge. #kentucky #hiking #pixelart"}
# the series' day pair, dark on pale
TEXT = ('#3C1A0A', '#06304A')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and soft day sky: clear blue (0-2), lilac-blue (3-4), rose and peach (5-7), gold (8), sun (9-10)
    'ky_sky': pk.make_ramp(['#4C74B4', '#86ACDA', '#C4C4E0', '#F4C6BC', '#FFDC9C', '#FFF3CC']),
    # spring trees, mint, tobacco: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'ky_leaf': pk.make_ramp(['#10303A', '#1E5646', '#3C7E3E', '#74A83C', '#B8D058', '#F4EE9C']),
    # hazy ridges: near blue (0-2), middle (3-5), far lilac (6-8), rose-gold haze (9-10)
    'ky_hill': pk.make_ramp(['#234A6E', '#42708C', '#6E94AC', '#A0B2C4', '#D8CACC', '#FAE4C4']),
    # barrels, dark timber, fences, horses: near black (0-1), dark oak (2-4), amber wood (5-7), honey (8-10)
    'ky_oak': pk.make_ramp(['#1A1220', '#3C2228', '#6E3C2A', '#A86434', '#DC9C54', '#FBDCA0']),
})

pk.register_ramps({
    # the bridge's sandstone in soft sun: violet shade (0-2), rust (3-5), buff (6-8), sunlit (9-10)
    'ky_bridge_rock': pk.make_ramp(['#3A2848', '#6E3F50', '#A85E48', '#D08E5C', '#EBC088', '#FFF0C8']),
    # its underside: deep violet (0-3), mauve (4-6), green light from the leaves (7-10)
    'ky_bridge_under': pk.make_ramp(['#2A1E40', '#43304F', '#5C4668', '#75627A', '#7E8070', '#9CA46C']),
    # crowns in the middle distance, through haze: blue-green shade to a soft new green
    'ky_bridge_far': pk.make_ramp(['#3E6E84', '#528A8C', '#6CA58C', '#90BE8C', '#BCD698', '#E8ECB4']),
    # small clouds: lilac base to cream
    'ky_bridge_cloud': pk.make_ramp(['#8CA0CC', '#A8B4DC', '#C4C8E4', '#DCD8E8', '#F2E8E4', '#FFF6E6']),
    # pale cliffs far off: lilac shade to cream
    'ky_bridge_cliff': pk.make_ramp(['#6C7C9C', '#8C90AC', '#B4A8B4', '#D8C4B4', '#F0DCC0', '#FFF2DC']),
    # lichen on the rock
    'ky_bridge_lichen': pk.make_ramp(['#4C5A50', '#74826A', '#A2AC84', '#CCD0A4', '#ECEAC8']),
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
SUN = (0.90, -0.44)                   # toward the sun: low on the right


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name == 'ky_sky' else 2))[on]


# ---- shapes

def smooth_line(pts, per=10):
    """A smooth line through hand-placed points, as many points."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for t in np.arange(per) / per:
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-2]])


def inside(poly, x, y):
    """Which points lie inside a closed outline."""
    on = np.zeros(np.shape(x), bool)
    for (x0, y0), (x1, y1) in zip(poly, np.roll(poly, -1, axis=0)):
        if y0 != y1:
            on ^= ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / (y1 - y0) + x0)
    return on


def crown(T, ramp, x, y, r, base, low, high, seed, flat=1.2):
    """One tree's crown: a ragged dome, sun on its upper right, a dark edge low on its left."""
    a = np.arctan2(YY - y, XX - x)
    rag = 1 + 0.42 * (vn(5 + 2.6 * np.cos(a), 5 + 2.6 * np.sin(a), 1.0, seed) - 0.5)
    d = np.hypot(XX - x, (YY - y) * np.where(YY < y, flat, 0.8)) / (r * rag)
    lit = 0.62 * (XX - x) / r - 0.95 * (YY - y) / r
    s = base - 1.3 * ((d > 0.8) & (lit < -0.2)) + 1.9 * lit + 1.5 * (vn(XX, YY, max(1.2, 0.42 * r), seed + 7) - 0.5) * min(1, r / 3)
    T.put(d <= 1, ramp, whole(np.clip(s, low, high), 1))


def pine(T, x, foot, rows):
    """A pine on the rim, drawn by hand: d, m, l dark, middle and lit needles, t trunk; its last row on row `foot`, its trunk on column x."""
    T.sprite(rows, x - rows[-1].index('t'), foot, {'d': ('ky_leaf', 0.8), 'm': ('ky_leaf', 2.2), 'l': ('ky_leaf', 4.4), 't': ('ky_oak', 2.6)})


PINES = {
    'tall': ['....l...', '...dml..', '..dmml..', '...ddm..', '.ddmmll.', 'ddmmmll.', '..ddd...', '.ddmmll.', 'ddmmmmll', '.ddd.dd.', '...t....', '...t....',
             '...t....'],
    'low': ['...l..', '..dml.', '.ddmll', 'ddmml.', '..ddd.', '.ddmll', '..dt..', '...t..'],
    'bent': ['...dll.', '.ddmmll', '..ddml.', 'ddmmld.', 'ddmmmll', '.dd.ddl', '....t..', '....t..', '...t...'],
}


# ---- the plan, in the art version's rows; the face draws it lower and flatter (row)

PLAN = {
    True: dict(row=lambda y: y, crowns=1.0,
               sky=[(0, 1.8), (12, 2.7), (24, 3.7), (40, 4.8)], clouds=True, hawk=(26.5, 46, 14.5, 4.0),
               pines=[(8, 'low'), (3, 'tall'), (55, 'bent')], at=(15, 19, 34, 38)),
    False: dict(row=lambda y: 35 + (np.asarray(y, float) - 20) * 0.72, crowns=0.86,
                sky=[(0, 1.8), (14, 2.3), (28, 3.1), (36, 4.0), (48, 4.8)], clouds=False, hawk=(26.5, 53, 14.5, 2.6),
                pines=[(8, 'low'), (3, 'bent'), (56, 'low')], at=(15, 19, 34, 38)),
}
# the opening's front edge, from the left foot over the crown to the right foot: a flat slab with blunt corners, not a round arch
OPENING = [(10.4, 70), (10.4, 57), (11.6, 50), (12.4, 45), (15.4, 41.4), (16.6, 38), (20.4, 35), (23, 32.2), (28, 30.8), (34, 29.8), (41, 29.6),
           (46, 30.8), (49.4, 33.4), (50.4, 37), (52.6, 40.6), (52.2, 46), (53.4, 51), (52.8, 57), (53.4, 70)]
EYE = (9, 62)                         # where the bridge's depth lines meet, low on the left
DEPTH = 0.83                          # the far edge's size beside the near one's
# the rock's outer edge on the right, from the flat top down
TOP = [(-2, 18.6), (7, 19), (9, 20), (24, 20), (26, 19.6), (41, 19.8), (43, 20.6), (55, 21), (57, 21.6)]
SIDE = [(57, 21.6), (60, 23.4), (60.4, 27), (59, 29), (59.6, 33), (61.4, 35), (61, 41), (62, 43), (61.6, 50), (63, 55), (64, 70)]
# beds: each one's lower edge (a ledge) as (column, row) points, and the tone of the rock above it; they run with the span
BEDS = [([(0, 22.6), (10, 23.4), (24, 22.4), (38, 23.0), (50, 23.4), (62, 25.4)], 8.6),
        ([(0, 29.6), (9, 29), (18, 26.6), (30, 25.6), (42, 25.8), (52, 28), (62, 32)], 6.2),
        ([(0, 37.4), (8, 36.2), (16, 31.6), (26, 28.6), (40, 28), (50, 31), (56, 36), (62, 39)], 7.4),
        ([(0, 44), (8, 43.2), (14, 42), (50, 42), (56, 43.6), (62, 45.6)], 5.4),
        ([(0, 51), (12, 50), (50, 50), (62, 52)], 6.6),
        ([(0, 80), (62, 80)], 5.2)]
# crowns: (column, row of the middle, radius, tone), far to near, then the near ones that stand before the piers' feet
FAR = [(2, 44.6, 1.9, 5), (13, 43.6, 1.9, 5), (16.4, 43.2, 2, 6), (20, 43.8, 1.9, 5), (23.6, 43.4, 1.9, 6), (27, 43.8, 2, 5), (30.6, 43.2, 1.9, 6),
       (34, 42.6, 2.1, 5), (37.8, 42, 2, 6), (41.4, 42.4, 2.1, 5), (45, 43, 2, 6), (62.6, 43, 2.3, 6),
       (12, 46.2, 2.3, 4), (16, 46, 2.4, 6), (20.4, 46.4, 2.4, 5), (24.6, 46.8, 2.3, 4), (29, 46.6, 2.4, 6), (33.4, 46, 2.4, 5), (37.6, 45.6, 2.4, 4),
       (42, 45.8, 2.4, 6), (46, 46.4, 2.4, 5), (63, 46.6, 2.4, 4)]
MID = [(12, 49.6, 2.8, 5), (17, 50.2, 2.9, 4), (22, 50.6, 3, 5.6), (27.4, 50.8, 2.9, 4.4), (32.6, 50.2, 3, 6), (38, 49.6, 3, 4.6), (43, 49.8, 2.9, 5.8),
       (47.6, 50.2, 2.8, 4.4), (63.4, 50, 3, 5),
       (14, 54.4, 3.6, 5.6), (21, 55, 3.7, 4.2), (28.4, 55.4, 3.8, 6), (36, 54.8, 3.7, 4.6), (43, 54.2, 3.6, 5.8), (49, 54.6, 3.3, 4.2)]
NEAR = [(3, 56.4, 5.2, 4.4), (10, 59.6, 5.0, 5.8), (52.6, 58, 4.8, 5.8), (61, 58.4, 5.2, 4.2),
        (18.6, 61.6, 5.2, 4.4), (28, 61.6, 5.2, 6.2), (37, 61.2, 5.0, 4.2), (46.4, 59.6, 5.0, 4.8),
        (4, 64.4, 5.8, 6), (14, 65.4, 5.4, 5.4), (23, 66, 5.2, 5.2), (33, 66, 5.2, 4.8), (42, 66, 5.2, 6), (51, 64.6, 5.2, 4.4), (59, 64.8, 5.6, 5.4)]
# the pale cliffs, level bands far off among the trees: (first column, row of the rim, how far down each column starts)
CLIFFS = [(15, 41.4, (1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 2, 2))]


def sky(T, P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, 'ky_sky', whole(s, 4))
    if P['clouds']:                                      # two soft summer clouds, pale tops and lilac bases
        for cx, base, puffs in ((20, 11, [(-9, 1.6, 3), (-4, 3.4, 4), (2, 4.6, 4.6), (8, 2.8, 4), (13, 1.2, 3)]),
                                (50, 6, [(-6, 1.2, 3), (-1, 2.8, 3.6), (5, 2.2, 3.6), (10, 0.8, 3)])):
            for dx, up, r in puffs:
                d = np.hypot(XX - cx - dx, (np.minimum(YY, base - up) - base + up) * 1.25)
                on = (d <= r) & (YY <= base)
                T.put(on, 'ky_bridge_cloud', whole(np.clip(6.2 + 2.6 * (base - YY) / 5 + 0.8 * (XX - cx - dx) / r, 4.5, 9), 1))


def gorge(T, P):
    """Everything seen under and beside the bridge: ridges in haze, a pale cliff, two ranks of crowns."""
    row = P['row']
    for line, step, seed in (([(0, 38), (14, 37.6), (26, 39), (38, 36.4), (52, 38.4), (64, 35.8)], 6.0, 3),
                             ([(0, 41), (12, 41), (22, 39.4), (36, 41.6), (48, 40), (64, 40.6)], 3.6, 5)):
        top = np.round(row(curve(line, XX)) - 0.7 * vn(XX, 0 * XX, 2.6, seed))
        T.put(YY >= top, 'ky_hill', whole(step + 0.3 * np.clip(YY - top, 0, 6), 2))
    k = P['crowns']
    T.put(YY >= row(45), 'ky_bridge_far', 3)
    T.put(YY >= row(51), 'ky_leaf', 3)
    for i, (x, y, r, s) in enumerate(FAR):
        crown(T, 'ky_bridge_far', x, float(row(y)), r * k, s, 2, 9, 100 + i)
        if i == 11:                                      # the pale cliffs stand before the far rank and behind the nearer one
            for x0, y0, down in CLIFFS:
                for j, n in enumerate(down):
                    for d in range(5):
                        T.dot(x0 + j, round(float(row(y0))) + n + d, 'ky_bridge_cliff', (8.8, 7, 5.6, 4.6, 4)[d] - 1.4 * (j in (3, 8)))
    for i, (x, y, r, s) in enumerate(MID):
        crown(T, 'ky_leaf', x, float(row(y)), r * k, s + 0.8, 3, 8, 140 + i)


def bridge(T, P):
    """The rock: its sunlit front, and the underside between the opening's near edge and its far one."""
    row = P['row']
    front = smooth_line([(x, float(row(y))) for x, y in OPENING])
    eye = np.array([EYE[0], float(row(EYE[1]))])
    back = eye + (front - eye) * DEPTH
    back = np.vstack([back, [[back[-1][0], 90], [back[0][0], 90]]])
    hole, far = inside(front, XX, YY), inside(back, XX, YY)
    side = smooth_line([(x, float(row(y))) for x, y in SIDE])
    top = smooth_line([(x, float(row(y))) for x, y in TOP])
    rock = inside(np.vstack([top, side, [[70, 90], [-5, 90], [-5, top[0][1]]]]), XX, YY + 0.01)
    under = hole & ~far & rock
    face = rock & ~hole

    # the front, bed by bed
    s = np.full((N, N), 6.0)
    last = np.interp(XX, top[:, 0], top[:, 1])
    crest = last.copy()
    for i, (line, tone) in enumerate(BEDS):
        low = row(curve(line, XX) + 1.2 * (vn(XX, 0 * XX, 6, 20 + i) - 0.5))
        on = (YY >= np.round(last)) & (YY < np.round(low))
        s[on] = tone - 1.0 * ease((YY - last) / np.maximum(low - last, 1))[on]
        open_ = vn(XX, 0 * XX, 6, 60 + i) > 0.40         # each ledge fades out here and there
        s[on & (YY == np.round(last)) & (i > 0)] += 1.0  # its lit lip
        s[on & (YY == np.round(low) - 1) & open_ & (i < len(BEDS) - 1)] -= 2.0
        last = low
    s = s + 1.5 * (vn(XX + 0.8 * YY, 1.5 * YY, 8, 31) - 0.5) + 0.030 * (XX - 34) - 0.05 * np.clip(YY - row(34), 0, 30)
    for x, a, b, w in ((5, 23, 34, 1.5), (19, 23, 27, 1.2), (37, 23, 27, 1.6), (56.5, 30, 40, 1.0)):     # dark stains down the face
        on = (np.abs(XX - x - 1.2 * (vn(0 * XX, YY, 4, int(x)) - 0.5)) < w) & (YY > row(a)) & (YY < row(b))
        s[on] -= 1.2
    s[YY <= np.round(crest)] = 10
    T.put(face, 'ky_bridge_rock', whole(np.clip(s, 1.4, 10), 1))
    for x, y, r in ((11, 26, 1.3), (47, 26.4, 1.3), (3.5, 40.6, 1.4)):          # lichen
        on = face & (np.hypot((XX - x) / 1.6, YY - row(y)) < r * (0.6 + 0.7 * vn(XX, YY, 1.6, int(x)))) & (YY > crest + 1)
        T.put(on, 'ky_bridge_lichen', whole(np.clip(s - 1.2, 3, 7), 1))

    # the underside: darkest behind the near edge, greener where it looks down on the leaves
    u = np.hypot(XX - eye[0], YY - eye[1])
    reach = np.zeros((N, N))
    ang, edge = np.arctan2(YY - eye[1], XX - eye[0]), np.arctan2(front[:, 1] - eye[1], front[:, 0] - eye[0])
    order = np.argsort(edge)
    reach = np.interp(ang, edge[order], np.hypot(front[:, 0] - eye[0], front[:, 1] - eye[1])[order])
    t = np.clip((1 - u / reach) / (1 - DEPTH), 0, 1)     # 0 at the near edge, 1 at the far one
    t = np.median([np.roll(t, (j, i), (0, 1)) for j in (-1, 0, 1) for i in (-1, 0, 1)], axis=0)
    wall = ease((XX - 40) / 8)                           # the right pier's inner wall
    v = 2.0 + 3.6 * t + 1.2 * (vn(XX, YY * 1.8, 4.5, 44) - 0.5) + wall * (3.8 * ease((YY - row(40)) / (row(58) - row(40))) - 0.8)
    for i, y in enumerate((39.5, 44.6, 50.4)):           # the front's beds carry on round the corner
        line = np.round(row(y + 0.16 * (XX - 46)))
        v = np.where((YY == line) & (wall > 0.9), v - 1.5, v)
    T.put(under, 'ky_bridge_under', whole(np.clip(v, 1, 8.6), 1))
    return face | under


# ---- hawk and hikers

# banking, seen from a little above: w dark wing, W the wing's lit edge, b back, h pale head, t rust tail
HAWK = {
    'side': ['.ww.....', '..ww....', '..www.h.', 'tt.wbbb.', '.tbbbw..', '....www.', '.....Ww.', '......W.'],
    'near': ['......ww', 'tt..www.', '.tbwww..', '..wbbw..', '.Wwwbb..', 'WWw..h..'],
    'away': ['..h...ww', '..bbwww.', '.wbbww..', 'wwwbb...', 'W...tt..'],
}
HAWK_INK = {'w': ('ky_oak', 1.2), 'W': ('ky_oak', 4.4), 'b': ('ky_oak', 4.2), 'h': ('ky_oak', 9.0), 't': ('ky_bridge_rock', 5.0)}


def hawk(T, P, p, cover):
    """One wide circle a loop under the span, a new place every second pose; it passes behind the left pier."""
    n = BEATS // 2
    a = 2 * math.pi * ((p // 2) % n) / n - 0.55
    cx, cy, rx, ry = P['hawk']
    x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)  # nearer us on the lower half, flying left there
    if math.sin(a) > 0.75:
        rows, flip = HAWK['side'], True
    elif math.sin(a) < -0.75:
        rows, flip = HAWK['side'], False
    elif math.cos(a) > 0:
        rows, flip = HAWK['near'], True
    else:
        rows, flip = HAWK['away'], False
    px = [(round(x) - 4 + (7 - i if flip else i), round(y) - 3 + j, ch) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch != '.']
    seen = [q for q in px if 0 <= q[0] < N and 0 <= q[1] < N and not cover[q[1], q[0]]]
    if len(seen) > 0.6 * len(px):
        for i, j, ch in seen:
            T.dot(i, j, *HAWK_INK[ch])


# five rows tall, facing right: h hair, s skin, c coat, k pack, l legs; in a wave the arm goes out, then up beside the head
PERSON = {'stand': ['.hs.', 'kcc.', 'kcc.', '.ll.', '.ll.'], 'step': ['.hs.', 'kcc.', 'kcc.', '.ll.', 'l.l.'],
          'wave': ['.hs.s', 'kccc', 'kcc.', '.ll.', '.ll.'], 'high': ['...s', '.hsc', 'kcc.', 'kcc.', '.ll.', '.ll.']}
LOOKS = {'red': ('#4A2A22', '#D89A74', '#D8343C', '#2E5C74', '#2A3050'), 'gold': ('#1E1822', '#8A5238', '#F2B62C', '#7A3C70', '#34406C'),
         'blue': ('#8A4A24', '#E8B08C', '#2468C4', '#E07A30', '#3A2C34'), 'plum': ('#2A1C20', '#B87850', '#8C3C96', '#3A8A74', '#2C2A3C')}


def hikers(im, P, p, crest):
    """Two stand in the middle of the span; two walk over to them, stop, wave, and walk back."""
    go = min(max(p - 4, 0), 8) - min(max(p - 21, 0), 8)
    walking = 4 < p <= 12 or 21 < p <= 29
    arm = ('high', 'wave')
    for i, (look, x) in enumerate(zip(LOOKS, P['at'])):
        pose, left = 'stand', i > 1
        if i < 2:
            x, left = x + go, p > 20
            pose = 'step' if walking and (p + i) % 2 else 'stand'
            if i == 1 and 14 <= p <= 19:
                pose = arm[(p - 14) // 2 % 2]
        elif i == 2 and 11 <= p <= 16:
            pose = arm[(p - 11) // 2 % 2]
        foot = crest[x + 1] - 1
        for j, row in enumerate(PERSON[pose]):
            for c, ch in enumerate(row):
                if ch != '.':
                    im[foot - len(PERSON[pose]) + 1 + j, x + (2 - c if left else c)] = rgb(LOOKS[look]['hsckl'.index(ch)])


def shade(P, p):
    """A cloud's shade, in ramp steps: once a loop it slides over the forest from left to right."""
    x = -22 + 3.4 * p + 0.5 * (YY - P['row'](50))
    d = np.minimum(np.hypot((XX - x) / 12, (YY - P['row'](49)) / 9), np.hypot((XX - x - 9) / 10, (YY - P['row'](57)) / 8))
    return -1.6 * ease((1.2 - d) / 0.5)


# ---- the film

GREEN = ('ky_leaf', 'ky_bridge_far', 'ky_hill', 'ky_bridge_cliff')     # what the cloud's shade falls on

_STILL = {}


def still(art):
    """The parts that never change, far to near."""
    if art not in _STILL:
        P = PLAN[art]
        back, rock, near = Tones(), Tones(), Tones()
        sky(back, P)
        gorge(back, P)
        row = P['row']
        cover = bridge(rock, P)
        crest = np.argmax(cover, axis=0)                 # the rim's row in each column
        for x, kind in P['pines']:
            pine(rock, x, crest[x] - 1, PINES[kind])
        near.put(YY >= row(61), 'ky_leaf', 2)
        for i, (x, y, r, s) in enumerate(NEAR):
            crown(near, 'ky_leaf', x, float(row(y)), r * P['crowns'], s, 1, 9, 180 + i)
        _STILL[art] = back, rock, near, (rock.name >= 0) | (near.name >= 0), crest
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, rock, near, cover, crest = still(art)
    im = np.zeros((N, N, 3))
    lift = shade(P, p)
    back.lay(im, lift, GREEN)
    bird = Tones()
    hawk(bird, P, p, cover)
    bird.lay(im)
    rock.lay(im)
    near.lay(im, lift, GREEN)
    hikers(im, P, p, crest)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'gorge')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('ky_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {c for look in LOOKS.values() for c in look}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
