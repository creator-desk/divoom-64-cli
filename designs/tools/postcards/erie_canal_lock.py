"""erie-canal-lock: a small cruiser waits in an old stone lock on the Erie Canal while the gates open.

The picture. Late on a June afternoon, from just behind and above the lock, looking along it. Two walls of big limestone blocks run toward a pair of heavy wooden gates: the right one in warm sun, the
left one in violet shade, both mossy at the waterline. The gates stand ajar and through the gap the canal runs on, carrying the sky's blue and rose, and slips behind the trees below a small hump of hills. A blue cruiser with a cream
cabin lies in the chamber, one person at the tiller and one holding the rope. On the towpath a cyclist has stopped, with a small dog; a white lock-keeper's hut stands across the water.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the gates ajar. They swing wide, the boat noses forward 3 px, the cyclist waves and the dog looks up at him; the boat
drops back and the gates swing to where they began. The water turns slowly in two swirls, a leak runs down each wall and the dog's tail wags.

How it is drawn. One small camera in metres (PLAN: the vanishing point, the pixels a metre at the gates): walls, gates, beams and boat all pass through `at`. Each gate leaf (`leaf`) is a plane hinged
at its wall and solved for every column, so its planks and its one diagonal keep their perspective at every angle; the two diagonals mirror each other and never meet, and the planks differ by half a
step, so nothing makes a cross. People, bicycle and dog are drawn by hand.

The face. The clock and the date stand on plain sky, trees only in the side columns; nothing at x 10-54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'erie-canal-lock'
FRAMES, SPEED = 48, 200
META = {"title": "Erie Canal", "category": "creative",
        "description": "A little blue cruiser waits in an old stone lock on the Erie Canal as the wooden gates swing open, a cyclist and a small dog "
                       "watching from the towpath. #newyork #canal #pixelart"}
# the series' day pair, dark on pale
TEXT = ('#43102A', '#062C3C')

# The series' ramps (brooklyn_bridge_dawn.py), and this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and day sky: harbour blue (0-1), clear blue (2-3), lilac (4), rose (5-6), apricot (7-8), pale gold (9-10)
    'ny_sky': pk.make_ramp(['#6888CA', '#98B0E0', '#CCC0E0', '#F4BCC0', '#FFCC9C', '#FFEEBC']),
    # mist and far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ny_mist': pk.make_ramp(['#5474AC', '#8098CC', '#AEB8E0', '#D6CCE4', '#F6DCD4', '#FFF2DC']),
    # pale stone and granite: violet shade (0-2), mauve (3-4), rose stone (5-6), honey (7-8), sunlit cream (9-10)
    'ny_stone': pk.make_ramp(['#3A2C64', '#64487E', '#9A688A', '#D0927E', '#F6C07C', '#FFECB4']),
    # wet dark gorge rock: ink (0-2), slate blue (3-4), blue-green slate (5-6), wet shine (7-8), pale glint (9-10)
    'ny_gorge': pk.make_ramp(['#10183C', '#22345C', '#38587C', '#5494A2', '#98CCB8', '#EEF6CE']),
    # deep upstate forest: blue-black (0-1), pine (2-4), forest green (5-6), sunlit green (7-8), gold edge (9-10)
    'ny_forest': pk.make_ramp(['#0A1C3C', '#0E3C48', '#14604C', '#34884A', '#84B850', '#ECE48C']),
    # new leaf, street trees in June: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'ny_leaf': pk.make_ramp(['#0E3A4C', '#146450', '#2C9048', '#6CBC44', '#BCDC54', '#F8F2A0']),
    # fern and moss: deep teal (0-1), moss shade (2-3), moss (4-5), bright fern (6-8), wet light (9-10)
    'ny_fern': pk.make_ramp(['#0C2C40', '#185044', '#36803C', '#78B03C', '#C4DC5C', '#F6F6AC']),
    # grass and vineyard rows: teal shade (0-2), grass (3-5), bright grass (6-7), sunlit (8-10)
    'ny_grass': pk.make_ramp(['#17465A', '#1E7054', '#42984A', '#86BE4A', '#D0DA62', '#FCF0A4']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # painted steel and boat hulls: navy (0-2), harbour blue (3-5), pale blue (6-7), warm edge (8-10)
    'ny_steel': pk.make_ramp(['#14204C', '#244678', '#3C72A4', '#78AACC', '#C8D8E6', '#FFF4DA']),
    # copper-green, statue and roofs: deep teal (0-2), verdigris shade (3-4), verdigris (5-6), mint (7-8), sunlit (9-10)
    'ny_copper': pk.make_ramp(['#143854', '#1E6474', '#389488', '#70C0A0', '#B8E2BA', '#FCF6CC']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # sail cloth: blue-violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), sunlit (9-10)
    'ny_sail': pk.make_ramp(['#6468A8', '#9C94CC', '#D0B8D8', '#F4D4CC', '#FFEACC', '#FFFCEC']),
    # pink and red flowers (geranium, rose): wine (0-2), crimson (3-4), geranium (5-6), pink (7-8), blush (9-10)
    'ny_geranium': pk.make_ramp(['#5C1448', '#A81C50', '#E83860', '#FF7488', '#FFB4B8', '#FFE8E0']),
    # violet flowers (lilac, petunia): deep violet (0-2), violet (3-5), lilac (6-7), pale (8-10)
    'ny_petunia': pk.make_ramp(['#3C2480', '#6C40B0', '#9C6CD4', '#C89CE8', '#E8C8F4', '#FFF0FA']),
    # yellow flowers (marigold, sunflower): russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # falling white water and foam: deep blue-green (0-1), blue (2-4), pale blue (5-6), white (7-8), sunlit white (9-10)
    'ny_foam': pk.make_ramp(['#2C6088', '#5490B4', '#8CBCD4', '#C0DEE8', '#E8F4F0', '#FFFBEA']),
    # red barn boards: plum (0-2), barn shade (3-4), barn red (5-6), sunlit red (7-8), pale edge (9-10)
    'ny_barn': pk.make_ramp(['#361242', '#70203E', '#AC2E3A', '#D8503C', '#F4905C', '#FFD8A4']),
    # canal water: deep bottle green (0-2), green (3-5), olive gold (6-7), sunlit gold (8-10)
    'ny_erie_water': pk.make_ramp(['#0C2C48', '#14505C', '#2C7C64', '#84A85C', '#ECCC74', '#FFF2B8']),
    # the canal beyond the gates, the sky lying in it: bottle green (0), blue (2), pale blue-lilac (4-6), rose (8), apricot (10)
    'ny_erie_sky': pk.make_ramp(['#22706C', '#4C8CAC', '#90B0E0', '#BCB8E4', '#F0BCC6', '#FFD2A6']),
    # limestone in shade: blue-violet (0-3), lilac stone (4-7), pale lilac (8-10)
    'ny_erie_shade': pk.make_ramp(['#1E2454', '#343C78', '#545C98', '#7C80B4', '#A8A4CC', '#D8CCE0']),
})
FINE = ('ny_sky',)          # laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (-0.94, -0.34)                  # toward the sun: low on the left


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
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def along(path):
    """For every pixel: how far along a hand-laid path of (x, row, width) its nearest point lies, how far off it is (minus on the
    left of the way), and the path's width there."""
    P = np.array(path, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.arange(0, at[-1], 0.2)
    x, y, w = (curve(list(zip(at, P[:, i])), s) for i in range(3))
    far = np.hypot(XX[..., None] - x, YY[..., None] - y)
    i = far.argmin(2)
    dx, dy = np.gradient(x), np.gradient(y)
    side = np.sign((XX - x[i]) * -dy[i] + (YY - y[i]) * dx[i])
    return s[i], side * np.take_along_axis(far, i[..., None], 2)[..., 0], w[i], (s, x, y, w)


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


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def trace(pts, ease_=True):
    """The pixels of a thin line through (x, row) points, once each and in order, with no doubled corners."""
    P = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.linspace(0, at[-1], int(at[-1] * 12) + 2)
    f = curve if ease_ else lambda p, q: np.interp(q, [i for i, _ in p], [j for _, j in p])
    xs, ys = f(list(zip(at, P[:, 0])), s), f(list(zip(at, P[:, 1])), s)
    out = []
    for q in zip(np.floor(xs + 0.5).astype(int).tolist(), np.floor(ys + 0.5).astype(int).tolist()):
        if not out or out[-1] != q:
            out.append(q)
            while len(out) > 2 and abs(out[-1][0] - out[-3][0]) == 1 and abs(out[-1][1] - out[-3][1]) == 1:
                out.pop(-2)
    return out


# ---- the lock, in metres: X across from the eye, Y up from the water, Z away

EYE, TOP = 5.2, 3.0                   # the eye and the top of the walls above the water
LEFT, RIGHT = -2.7, 2.8             # the two walls
LENS = 100.0
PLAN = {
    True: dict(vx=24.0, hy=19, tip=0.45, gate=4.5, sky=[(0, 1.25), (6, 2.5), (10, 4.5), (14, 6.75), (18, 8.75)],
               boat=(0.2, 7.8), cyclist=(51, 36), dog=(42, 34), hut=(1, 27), size='big',
               hills=[(0, 17), (14, 17), (21, 14.6), (27, 13), (33, 14.4), (40, 17), (64, 17)]),
    False: dict(vx=26.0, hy=29, tip=0.4, gate=3.8, sky=[(0, 0.75), (8, 1.25), (15, 2.25), (20, 3.75), (24, 5.75), (29, 8.25)],
                boat=(0.2, 6.4), cyclist=(52, 44), dog=(43, 42), hut=(0, 36), size='small',
                hills=[(0, 28), (16, 28), (23, 26.6), (28, 25.4), (34, 26.6), (41, 28), (64, 28)]),
}


def at(art, X, Y, s):
    """Where a point lies on the panel: s is how many pixels a metre measures at its distance."""
    P = PLAN[art]
    return P['vx'] + s * X, P['hy'] + s * (EYE - Y)


def land(T, art):
    """Everything beyond and beside the lock: sky, hills, the trees along the canal, grass, the canal itself."""
    P = PLAN[art]
    vx, hy, g = P['vx'], P['hy'], P['gate']
    T.put(YY < N, 'ny_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
    T.put(YY >= np.round(curve(P['hills'], XX)), 'ny_mist', np.where(XX < vx + 1, 4.0, 2.5))
    for i, (off, tall, wide, step) in enumerate(P['trees']):           # two files of round trees, shrinking toward the bend
        r = wide / 2
        cx, cy = vx + off, hy + 1 - tall / 2
        x, y = (XX - cx) / r, (YY - cy) / (tall / 2)
        on = np.hypot(x, y) < 0.86 + 0.5 * (vn(XX, YY, 1.8, i) - 0.4)
        T.put(on | ((np.abs(XX - cx) < r * 0.8) & (YY > cy) & (YY <= hy + 2)), 'ny_leaf',
              whole(np.clip(step + 1.7 * (x * SUN[0] - 0.75 * y) + 1.8 * (vn(XX, YY, 2.0, 30 + i) - 0.5), 1, 8.5)))
    a = P['vx'] + g * LEFT, P['vx'] + g * RIGHT
    T.put(YY > hy + 1, 'ny_grass', whole(np.clip(5.2 + 1.2 * (vn(XX, YY * 2.2, 5.0, 4) - 0.5) + 0.05 * (YY - hy), 3, 8)))
    # the canal beyond the gates: flat water that carries the sky, sweeping level behind the trees on the left
    foot = hy + g * (EYE - TOP)
    l, r = (np.round(curve(P[k], YY)) for k in ('left', 'right'))
    l, r = np.where(YY > foot, a[0], l), np.where(YY > foot, a[1], r)
    woods = (T.name == T.index('ny_leaf')) & (YY <= hy + 2) & (XX < P['woods'])
    on = (YY > hy) & (YY <= hy + g * EYE + 2) & (XX >= l) & (XX <= r) & ~woods
    T.put(on, 'ny_erie_sky', whole(np.interp(YY - hy, *zip(*P['mirror'])), 2))
    for dy, x0, x1, up in P['streaks']:                                # long level streaks, each running out from a bank
        T.put(on & (YY == hy + dy) & (XX >= x0) & (XX <= x1), 'ny_erie_sky', np.interp(dy, *zip(*P['mirror'])) + up)
    # the trees of the left bank lie in it, their tops ragged
    deep = P['dark'] * np.clip((YY - hy) / 4, P['near'], 1) + 5.0 * (_hash(0 * YY, YY, 4) - 0.6)
    T.put(on & (XX < l + deep) & (YY <= foot + 3), 'ny_forest', whole(3.4 + 0.8 * (vn(XX, YY * 2, 3.0, 8) > 0.5), 2))


def leaning(T, art):
    """The old tree that leans over the towpath: a bent trunk, then a ragged crown of flat clumps, lit on the sun's side."""
    for pts in PLAN[art]['trunk']:
        _, d, w, _ = along(pts)
        T.put((np.abs(d) <= w / 2) & (YY <= pts[0][1]) & (XX > pts[-1][0] - 2), 'ny_wood', np.where(d > 0.1 * w, 2.0, 4.6))
    for i, (cx, cy, rx, ry, s) in enumerate(PLAN[art]['crown']):
        x, y = (XX - cx) / rx, (YY - cy) / ry
        on = np.hypot(x, y) < 0.8 + 0.6 * (vn(XX, YY, 1.6, 70 + i) - 0.4)
        T.put(on, 'ny_leaf', whole(np.clip(s + 1.5 * (x * SUN[0] - 0.8 * y) + 1.6 * (vn(XX, YY, 1.6, 90 + i) - 0.5), 0.8, 9)))


def fill_gaps(T, name='ny_leaf'):
    """Close lone gaps of a pixel or two in foliage, which would twinkle like beads."""
    for _ in range(2):
        n = T.name == T.index(name)
        c = np.roll(n, 1, 0).astype(int) + np.roll(n, -1, 0) + np.roll(n, 1, 1) + np.roll(n, -1, 1)
        T.put(~n & (c >= 3) & (YY > 0) & (XX > 0) & (XX < N - 1), name, 2.5)


def hut(T, art):
    x, f = PLAN[art]['hut']
    w, h = (11, 7) if art else (9, 6)
    T.put((XX >= x) & (XX < x + w) & (YY > f - h) & (YY <= f), 'ny_white', np.where(XX < x + 1, 9.0, 6.6))
    for j in range(4):
        T.put((XX >= x - 1 + j) & (XX <= x + w - j) & (YY == f - h - j), 'ny_iron', 3.6 if j else 1.8)
    d = x + w - 4
    T.put((XX >= d) & (XX < d + 2) & (YY > f - h + 1) & (YY <= f), 'ny_tomato', 4.4)
    T.put((XX >= x + 2) & (XX < x + 4) & (YY > f - h + 1) & (YY <= f - h + 3), 'ny_steel', 2.4)
    for i, (dx, dy, s) in enumerate(((0, 0, 4.6), (1, -1, 6.4), (2, 0, 5.2), (3, 0, 7.0), (4, 0, 4.2), (w - 1, 0, 6.2), (w, 0, 4.6), (w, -1, 7.0))):
        T.dot(x + dx, f + 1 + dy, 'ny_petunia', s)


def wall(T, art, side):
    """One wall of the chamber: big blocks a half step apart, a pale coping, dark wet moss at the water."""
    P = PLAN[art]
    X = LEFT if side < 0 else RIGHT
    s = (XX - P['vx']) / X
    Y = EYE - (YY - P['hy']) / np.maximum(s, 0.01)
    on = (s >= P['gate'] * 0.93) & (Y <= TOP + 0.02) & (Y >= 0)
    Z = LENS / np.maximum(s, 0.01)
    row = np.floor(Y / 0.75)
    q = _hash(np.floor((Z + 0.9 * (row % 2)) / 1.8), row, 3 if side < 0 else 8)
    tone = np.where(q < 0.33, -0.5, np.where(q > 0.67, 0.5, 0.0)) + 0.25 * (row % 2)
    if side < 0:
        T.put(on, 'ny_erie_shade', whole(4.0 + 1.2 * tone + 0.3 * (row - 1.5), 2))
    else:
        T.put(on, 'ny_stone', whole(7.0 + 1.4 * tone + 0.3 * (row - 1.5), 2))
    cell = row * 97 + np.floor((Z + 0.9 * (row % 2)) / 1.8)
    joint = (cell != np.roll(cell, 1, 0)) | (cell != np.roll(cell, 1, 1))                   # faint joints
    T.step[on & joint] -= 0.7
    edge = np.round(P['hy'] + s * (EYE - TOP))
    T.put(on & (YY <= edge), 'ny_erie_shade' if side < 0 else 'ny_stone', 8.0 if side < 0 else 9.6)
    wet = 0.55 + 0.35 * vn(Z * 2.2, 0 * Z, 1.6, 5)
    T.put(on & (Y < wet + 0.22), 'ny_fern', 2.0 if side < 0 else 4.5)
    T.put(on & (Y < wet - 0.1), 'ny_gorge', 1.4 if side < 0 else 2.6)
    return on


def path(T, art):
    """The towpath on the right, pale gravel behind the coping with a ragged grass edge."""
    P = PLAN[art]
    s = (YY - P['hy']) / (EYE - TOP)
    X = (XX - P['vx']) / np.maximum(s, 0.1)
    on = (s > 1.6) & (X > RIGHT - 0.1) & (s > P['gate'] * 0.8)
    far = LENS / np.maximum(s, 0.1)
    rag = 0.35 * (vn(far, 0 * s, 1.3, 2) - 0.5)
    T.put(on & (X < RIGHT + 0.5), 'ny_stone', whole(8.0 + (_hash(np.floor(far / 1.7), 0, 3) > 0.5), 2))      # the coping
    west = (s > P['gate'] * 0.93) & (X > LEFT - 0.5) & (X < LEFT + 0.1)
    T.put(west, 'ny_stone', whole(7.4 + 0.5 * (_hash(np.floor(far / 1.7), 0, 4) > 0.5), 2))
    T.put(on & (X >= RIGHT + 0.95 + rag) & (X < RIGHT + 2.9 - rag), 'ny_wood', whole(6.6 + 0.6 * (vn(XX, YY * 2, 4.0, 9) > 0.6)))


def water(T, art, p):
    """The chamber: deep green, the lit wall and the gold of the gap lying on it, two slow swirls."""
    P = PLAN[art]
    vx, hy = P['vx'], P['hy']
    s = (YY - hy) / EYE
    X, Z = (XX - vx) / np.maximum(s, 0.1), LENS / np.maximum(s, 0.1)
    on = (s >= P['gate'] * 0.93) & (X >= LEFT) & (X <= RIGHT)
    m = (X - LEFT) / (RIGHT - LEFT)
    t = 3.0 + 1.6 * m - 2.0 * (m < 0.13) + np.where(YY % 2 == 0, 0.5, 0) * (vn(XX / 6, YY, 1.0, 7) > 0.45)
    t = t + 1.0 * np.exp(-((m - 0.46) / 0.16) ** 2) * np.clip((s.max() * 0.9 - s) / (s.max() * 0.9 - P['gate']), 0, 1)
    for cx, cz, r, turn in P['swirls']:
        dx, dz = X - cx, (Z - cz) * 0.55
        d = np.hypot(dx, dz)
        a = np.arctan2(dz, dx) + 2.6 * np.log(np.maximum(d, 0.05)) - turn * 2 * math.pi * p / BEATS
        t = t + 1.7 * (np.cos(a) > 0.45) * (YY % 2 == 0) * (_hash(np.floor((XX + 2 * YY) / 3), YY, 6) > 0.3) * (d < r) * (d > 0.25 * r)
    T.put(on, 'ny_erie_water', whole(np.clip(t, 0.5, 9), 2))


def leaf(T, art, side, turn):
    """One gate leaf hinged at its wall and swung `turn` degrees toward us from straight across, with its long balance beam over the bank."""
    P = PLAN[art]
    vx, hy, g = P['vx'], P['hy'], P['gate']
    hx, hz = (LEFT if side < 0 else RIGHT), LENS / g
    c, d = -side * math.cos(math.radians(turn)), math.sin(math.radians(turn))
    long = (RIGHT - LEFT) / 2 / math.cos(math.radians(18))
    k = XX - vx
    den = LENS * c + k * d
    u = (k * hz - LENS * hx) / np.where(np.abs(den) < 1e-6, 1e-6, den)          # metres along the leaf from its hinge
    s = LENS / np.maximum(0.1, hz - u * d)
    Y = EYE - (YY - hy) / s
    on = (u >= 0) & (u <= long) & (Y >= 0) & (Y <= TOP)
    v, w = u / long, Y / TOP
    base = 1.6 if side < 0 else 3.4
    plank = np.floor(w * 5)
    tone = base + 0.5 * (plank % 2) + 0.3
    tone = np.where(np.abs(w - (0.1 + 0.72 * v)) < 0.085, base + 2.2, tone)            # the one diagonal, rising to the gap
    tone = np.where(v > 0.9, base + 1.4, tone)
    tone = np.where(w < 0.16, base - 1.0, tone)
    T.put(on, 'ny_wood', whole(np.clip(tone, 0.4, 9), 2))
    beam = (u >= -3.4) & (u <= long)
    r0 = np.round(hy + s * (EYE - TOP - 0.32))
    T.put(beam & (YY >= r0) & (YY <= r0 + 2), 'ny_wood', np.where(YY == r0, 7.6 if side > 0 else 6.2, 3.0 if side > 0 else 2.0) + 0.0)


# ---- the boat and who is about, by hand

def boat(T, art, ahead=0):
    """The cruiser from behind, with its two people, pots of flowers on the roof and the rope up to the post on the left wall; ahead: how many rows it has nosed forward."""
    P, B = PLAN[art], Tones()
    X0, g = P['boat']
    z0 = LENS / g

    def q(X, Y, dz):                        # seen a little more from above than the lock, so that its bow shows
        x, y = at(art, X0 + X, Y, LENS / (z0 + dz))
        return x, y - P['tip'] * dz

    hull = [(-1.0, 0), (-1.3, 1.2), (-1.38, 3), (-1.25, 4.8), (-0.8, 6.6), (0, 7.8), (0.8, 6.6), (1.25, 4.8), (1.38, 3), (1.3, 1.2), (1.0, 0)]
    rise = lambda z: 0.95 + 0.5 * max(0, (z - 3.5) / 4.1) ** 1.3  # noqa: E731           the deck climbs to the bow
    for a, c in zip(hull, hull[1:]):
        B.put(poly([q(a[0], 0, a[1]), q(c[0], 0, c[1]), q(c[0], rise(c[1]), c[1]), q(a[0], rise(a[1]), a[1])]), 'ny_steel', 2.0)
    B.put(poly([q(x, rise(z), z) for x, z in hull]), 'ny_sail', 7.8)                                  # the pale rim of the deck
    B.put(poly([q(x * 0.82, rise(z), 0.4 + z * 0.9) for x, z in hull]), 'ny_steel', 3.8)              # the blue deck
    B.put(poly([q(-.85, .95, .3), q(.85, .95, .3), q(.85, .95, 1.8), q(-.85, .95, 1.8)]), 'ny_wood', 5.4)   # planks of the open stern
    B.put(poly([q(-.78, .9, 1.7), q(.78, .9, 1.7), q(.78, 1.75, 1.7), q(-.78, 1.75, 1.7)]), 'ny_sail', 5.6)   # the cabin
    B.put(poly([q(-.55, .9, 1.7), q(-.1, .9, 1.7), q(-.1, 1.65, 1.7), q(-.55, 1.65, 1.7)]), 'ny_iron', 2.0)   # its open door
    B.put(poly([q(-.85, 1.75, 1.6), q(.85, 1.75, 1.6), q(.76, 1.75, 4.3), q(-.76, 1.75, 4.3)]), 'ny_sail', 8.8)     # its roof
    (l, t), (r, f) = (tuple(int(round(v)) for v in q(x, y, 0)) for x, y in ((-1.12, .95), (1.12, 0)))
    (hx, hy_) = (int(round(v)) for v in q(-1.1, 1.0, 2.6))
    for y in range(t, f + 1):                                                                         # the transom, its lower corners rounded
        for x in range(l, r + 1):
            cut = max(0, y - f + 2)
            if l + cut <= x <= r - cut:
                B.dot(x, y, 'ny_sail' if y == t else 'ny_steel', 8.4 if y == t else 3.6 if y == t + 1 else 1.0 if y == f else 2.6 - 0.6 * (x > r - 3))
    for x, dz, kind in ((-.3, 4.2, 1), (.5, 2.5, 0)):                                  # pots on the roof
        a, c = (int(round(v)) for v in q(x, 1.75, dz))
        B.sprite(POTS[kind], a - 1, c, POT_INKS)
    size = PERSON[P['size']]
    B.sprite(size['rope'], hx - 2, hy_, FOLK[1], flip=True)
    B.sprite(size['tiller'], r - len(size['tiller'][0]), t, FOLK[0], flip=True)
    c = (l + r) // 2
    for y in range(t + 2, f + 1):
        B.dot(c, y, 'ny_steel', 0.8)                                                                  # the rudder
    for x in range(c, r - len(size['tiller'][0]) + 1):
        B.dot(x, t - 1, 'ny_wood', 7.4)                                                               # and its tiller
    if ahead:
        for a in (B.step, B.name):
            a[:-ahead] = a[ahead:].copy()
        B.step[-ahead:] = -1
    hand, end = (hx - 3, hy_ - len(size['rope']) + 1 - ahead), P['post']
    for x, y in trace([hand, ((hand[0] + end[0]) / 2, (hand[1] + end[1]) / 2 + (1 if ahead else 2)), end]):
        T.dot(x, y, 'ny_sail', 7.0)
    for d in (0, 1):
        for i in (0, 1):
            T.dot(end[0] - i, end[1] - d, 'ny_iron', 1.0 + 1.5 * d)
    for y in range(f + 1 - ahead, N):                                                                 # its broken reflection
        d = y - f - 1 + ahead
        for x in range(l + 1, r):
            if d == 0:
                T.dot(x, y, 'ny_erie_water', 0.6)
            elif d < 6 and (x + 3 * (d // 2)) % 7 < 5:
                T.dot(x + (d // 2) % 2, y, 'ny_steel' if d < 4 else 'ny_erie_water', 1.6 if d < 4 else 5.4)
    over(T, B)


# pots of flowers, and the two aboard from behind: h hair, s skin, c top, d its shade, a arm, t legs
POTS = [['jpj', 'pgp', '.o.'], ['yjy', 'gyg', '.o.'], ['.p.', 'pjp', '.o.']]
POT_INKS = dict(p=('ny_geranium', 6.0), j=('ny_geranium', 4.0), g=('ny_leaf', 3.6), y=('ny_petunia', 4.6), o=('ny_tomato', 3.0))
PERSON = {'big': {'tiller': ['.hhh..', '.hhh..', '.shs..', 'cccccc', 'cccccd', 'ccccds', 'ccccd.', 'ccccd.'],
                  'rope': ['......s', '.hh..s.', '.hhh.c.', '.shscc.', '.cccc..', '.cccd..', '.cccd..', '.cccd..']},
          'small': {'tiller': ['.hh..', '.hh..', 'cccc.', 'cccdc', 'cccds', 'cccd.'],
                    'rope': ['....s', '.hh.s', '.hhc.', '.ccc.', '.ccd.', '.ccd.']}}
FOLK = [dict(h=('ny_wood', 1.0), s=('ny_wood', 6.6), c=('ny_tomato', 4.8), d=('ny_tomato', 2.6)), dict(h=('ny_wood', 3.4), s=('ny_wood', 7.4), c=('ny_marigold', 6.4), d=('ny_marigold', 4.0))]

# a cyclist who has stopped, one foot down, facing left: h helmet, s skin, c top, d its shade, t shorts and legs, k tyre, j its soft corner, r frame
CYCLIST = {'big': [['......hhh...',
                    '.....shhh...',
                    '.....ss.....',
                    '....cccc....',
                    '...cccccd...',
                    '...s.cccd...',
                    '..s..cccd...',
                    '..k..tttt...',
                    'jkkjr.ttjkkj',
                    'k..krrttk..k',
                    'k..k.rs.k..k',
                    'jkkj.kk.jkkj'],
                   ['..s...hhh...',
                    '..c..shhh...',
                    '...c.ss.....',
                    '....cccc....',
                    '....ccccd...',
                    '.....cccd...',
                    '.....cccd...',
                    '..kk.tttt...',
                    'jkkjr.ttjkkj',
                    'k..krrttk..k',
                    'k..k.rs.k..k',
                    'jkkj.kk.jkkj'],
                   ['......hhh...',
                    '.s...shhh...',
                    '..cc.ss.....',
                    '....cccc....',
                    '....ccccd...',
                    '.....cccd...',
                    '.....cccd...',
                    '..kk.tttt...',
                    'jkkjr.ttjkkj',
                    'k..krrttk..k',
                    'k..k.rs.k..k',
                    'jkkj.kk.jkkj']],
           'small': [['....hh....',
                      '...shh....',
                      '...ccc....',
                      '..cccd....',
                      '.s.ccd....',
                      '.k.ttt....',
                      'jkjrttjkj.',
                      'k.krs.k.k.',
                      'jkjkk.jkj.'],
                     ['.s..hh....',
                      '.c.shh....',
                      '..cccc....',
                      '...ccd....',
                      '...ccd....',
                      '.kkttt....',
                      'jkjrttjkj.',
                      'k.krs.k.k.',
                      'jkjkk.jkj.'],
                     ['....hh....',
                      's..shh....',
                      '.ccccc....',
                      '...ccd....',
                      '...ccd....',
                      '.kkttt....',
                      'jkjrttjkj.',
                      'k.krs.k.k.',
                      'jkjkk.jkj.']]}
CYCLIST_INKS = dict(h=('ny_white', 8.4), s=('ny_wood', 7.2), c=('ny_tomato', 5.4), d=('ny_tomato', 2.8), t=('ny_iron', 1.4), k=('ny_iron', 0.8), j=('ny_wood', 4.6), r=('ny_steel', 4.0))
DOG = {'big': {'ahead': ['........', '....ob..', '....obbn', '..bbww..', '.obbbw..', '.oob.w..', '.bbb.ww.'],
               'up': ['....o.bn', '....obb.', '....bww.', '..bbbw..', '.obbbw..', '.oob.w..', '.bbb.ww.']},
       'small': {'ahead': ['...ob.', '...obn', '.bbbw.', '.bbbw.', '.bb.w.'],
                 'up': ['...obn', '...ob.', '.bbbw.', '.bbbw.', '.bb.w.']}}
DOG_INKS = dict(b=('ny_white', 8.0), w=('ny_white', 9.0), o=('ny_wood', 2.6), t=('ny_wood', 2.6), n=('ny_iron', 0.4))


def scene(art, p):
    P = PLAN[art]
    T = Tones()
    land(T, art)
    hut(T, art)
    path(T, art)
    leaning(T, art)
    fill_gaps(T)
    for side in (-1, 1):
        wall(T, art, side)
    water(T, art, p)
    leaks(T, art, p)
    turn = gates(p)
    leaf(T, art, -1, turn)
    leaf(T, art, 1, turn)
    boat(T, art, ahead(p))
    wave = 11 <= p <= 20
    T.sprite(CYCLIST[P['size']][1 + (p - 11) // 3 % 2 if wave else 0], *P['cyclist'], CYCLIST_INKS)
    x, y = P['dog']
    T.sprite(DOG[P['size']]['up' if 10 <= p <= 21 else 'ahead'], x, y, DOG_INKS)
    T.dot(x if P['size'] == 'small' or p // 4 % 2 == 0 else x + 1, y - 1 - (p // 4 % 2) * (2 if art else 1), 'ny_wood', 2.6)          # the tail
    return T


AJAR, WIDE = 42, 66                   # how far the gates stand open, in degrees, in frame 0 and at their widest


def gates(p):
    """Six clean steps open from pose 3, six back from pose 23."""
    return AJAR + (WIDE - AJAR) / 6 * (min(6, max(0, p - 2)) - min(6, max(0, p - 22)))


def ahead(p):
    """The boat noses forward three rows while the gates stand wide, and drops back."""
    return min(3, max(0, (p - 8) // 2)) - min(3, max(0, (p - 16) // 2))


def leaks(T, art, p):
    """Two thin threads of water down the mossy walls, brighter beads sliding a pixel a pose."""
    P = PLAN[art]
    for x, tall, at_ in P['leaks']:
        X = LEFT if x < P['vx'] else RIGHT
        s = (x - P['vx']) / X
        top, foot = int(round(P['hy'] + s * (EYE - tall))), int(round(P['hy'] + s * EYE))
        for y in range(top, foot + 1):
            bead = math.cos(2 * math.pi * (y - p + at_) / 8)
            if bead > -0.75:
                T.dot(x, y, 'ny_gorge', whole(6.0 + 2.0 * bead, 2))


for a in PLAN:
    PLAN[a]['trunk'] = [[(64, 33, 5), (62, 24, 4), (59, 15, 3), (57, 11, 2)], [(60, 19, 2), (63, 12, 1.6)]] if a else [[(64, 40, 4), (62.5, 32, 3), (59, 24, 2.4), (56, 18, 1.6)]]
    PLAN[a]['crown'] = [(62, 4, 7, 6, 2.6), (54, 2, 8, 5, 3.4), (48, 7, 6, 3.6, 4.4), (59, 10, 5, 3, 3.4), (55, 8, 3, 2, 3.0), (53, 11, 4.4, 2.4, 4.6)] if a else \
        [(63, 14, 6, 6, 2.6), (57, 12, 6, 5, 3.4), (53, 16, 4, 3, 4.4), (61, 20, 4, 2.6, 3.4)]
    PLAN[a]['leaks'] = [(4, 1.3, 0), (45, 0.85, 3)] if a else [(7, 1.3, 0), (45, 0.85, 3)]
    PLAN[a]['post'] = (6, 31) if a else (9, 42)
    PLAN[a]['swirls'] = [(-1.75, 15.6, 0.8, 1), (2.0, 13.6, 0.75, -1)]
PLAN[True]['trees'] = [(-7, 4, 5, 4.4), (5, 3.4, 4, 4.4), (-8, 5, 5, 4.2), (8.5, 6, 6, 4.6), (-13, 8, 8, 4.0), (14, 9, 8, 4.4), (-20, 12, 11, 3.6), (21, 7, 9, 4.2), (29, 10, 11, 3.4), (37, 7.5, 11, 3.6)]
# the canal's two banks as (row, column), the bend's far end first; what its water mirrors by rows below the horizon; streaks (row, from, to, steps added)
PLAN[True].update(left=[(20, 12), (22, 13), (25, 13), (29, 11.9)], right=[(20, 25), (21, 30), (22, 34), (24, 39), (26, 42), (29, 44)], woods=19, dark=4.5, near=0.3,
                  mirror=[(1, 9.5), (2, 8.0), (3, 6.5), (5, 5.0), (8, 4.5), (11, 4.0), (14, 1.5), (17, 0.5), (24, 0)], streaks=[(4, 25, 50, 1.5), (6, 12, 27, 1.0), (10, 24, 29, 1.0)])
PLAN[False].update(left=[(30, 9), (37, 9)], right=[(30, 28), (31, 35), (32, 39), (34, 42), (36, 43.5), (38, 44)], woods=20, dark=8, near=0.8,
                   mirror=[(1, 9.5), (2, 7.5), (3, 6.0), (5, 5.0), (8, 4.5), (9, 4.0), (11, 1.5), (14, 0.5), (20, 0)], streaks=[(3, 27, 50, 1.5), (6, 12, 28, 1.0)])
# on the face they stay low under the date
PLAN[False]['trees'] = [(-5, 3, 4, 4.4), (4.5, 3, 4, 4.4), (-8.5, 4.4, 5, 4.2), (8, 4.5, 6, 4.6), (-13, 6.5, 6, 4.0), (12, 3.4, 5, 3.8), (17, 4.6, 7, 4.4), (-18, 9, 8, 3.6), (22.5, 3.6, 6, 3.6), (28, 6.4, 8, 4.2), (36, 8, 9, 3.4)]


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lock')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('ny_sky', s)) for y, s in PLAN[False]['sky'][:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
