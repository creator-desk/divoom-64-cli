"""supercell-horizon: a lone supercell far off over Oklahoma wheat at sunset, the second design of the Oklahoma series.

The picture. One enormous rotating storm stands alone on the plain, kilometres away. Its anvil is a broad plane across the top that sweeps down into the tower like a trumpet; the tower is a stack of a
few turned bands, with three soft heads boiling up on its sunny flank; its base is flat and dark. The sun is low on the left: gold and peach on that side, rose in the middle, violet and slate away from it. A soft
slanting curtain of rain hangs from the far end of the base, and clear glowing sky runs under the cloud and up beside the tower, so it reads as far away. Below lies open wheat, gold
going bronze toward us. A pale gravel road runs straight to the horizon beneath the storm, with three fence posts for scale.

Something alive. A hawk sits on the nearest fence post, 8 px tall.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: quiet. A slow light swells inside the far shoulder of the tower and passes from one band to the next over about two
seconds, then fades. After a long dark quiet it answers low on the other side. No bolt and no flash. The hawk looks round, opens its wings, glides low over the wheat and out, comes back and lands, then preens and stretches a wing. One wave of wind runs through the wheat, and the rain drifts two pixels and back.

The face. The same storm is drawn again, wider, so that the anvil is one even plane behind the clock and the date. The light stays below row 28.

Helpers worth copying: band_at and storm (a turned cloud tower from a few hand-set bands), trumpet (the share between two flaring edges, for flutes of tone), tidy (removes scraps of tone), glow_at (light that lives in one band
and leaks into its neighbours), curtain (rain as steps of the sky's ramp), ground (wheat to the horizon), road.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'supercell-horizon'
FRAMES, SPEED = 48, 200
META = {"title": "Supercell", "category": "nature",
        "description": "A lone supercell stands far off over open Oklahoma wheat at sunset, lit peach and violet, lightning glowing slowly inside it, a "
                       "gravel road running to it. #storm #oklahoma #pixelart"}
# the series' day and sunset pair, dark on pale: a prairie-green clock and an oxblood date
TEXT = ('#0B3A22', '#6A0E1C')

# The series' ramps used here (from tallgrass_bison.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # storm cloud: ink-slate shade (0-2), slate blue (3-4), lilac-grey (5), mauve (6), rose-peach (7-8), peach-lit top (9-10)
    'ok_storm': pk.make_ramp(['#1C2A4C', '#34486E', '#566C98', '#8C88B0', '#C69CAC', '#F6B898', '#FFE0B4']),
    # ripe wheat and dry grass: plum shade (0-2), bronze (3-4), gold (5-6), pale gold (7-8), cream (9-10)
    'ok_wheat': pk.make_ramp(['#52305A', '#8A5048', '#BE803A', '#E4AC46', '#F8D272', '#FFF2B8']),
    # weathered wood, posts: violet-brown (0-2), brown (3-4), grey-tan (5-6), silver board (7-8), cream (9-10)
    'ok_wood': pk.make_ramp(['#22183C', '#46304C', '#70504E', '#9C7A66', '#CEB08E', '#F8E6C0']),
    # this design's sunset: slate-violet (0-1), violet (2-3), lilac-rose (4-5), peach (6-7), gold (8), pale gold (9-10)
    'ok_supercell_sky': pk.make_ramp(['#48549A', '#6260A8', '#8E74B2', '#D28CA6', '#FDB684', '#FFE2A4']),
    # the storm in shade and sun: indigo shade (0-1), violet (2-4), mauve (5), rose (6), peach (7-8), gold-lit edge (9-10)
    'ok_supercell': pk.make_ramp(['#262850', '#3E4078', '#645C9A', '#9A78AA', '#D88E9E', '#FBB48C', '#FFE6B0']),
    # the slow light inside it: from its own violet to a soft lilac-white
    'ok_supercell_glow': pk.make_ramp(['#3E4078', '#6660A8', '#9488CC', '#C0B4E6', '#E6DCF4', '#FFF6EC']),
    # pale gravel at sunset: plum shade (0-2), mauve (3-4), rose-tan (5-6), pale sand (7-8), cream (9-10)
    'ok_supercell_gravel': pk.make_ramp(['#5A3C62', '#8C6474', '#BC9088', '#E2BC9C', '#F8DEB4', '#FFF4D4']),
})
FINE = ('ok_supercell_sky',)          # ramps laid in quarter steps; the others in half steps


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
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


# ---- the storm

def band_at(b):
    """One turned band of the storm: its mask, how far across it each pixel lies (-1 the sunny end .. 1) and how far down (0 its upper rim .. 1 its lower one). b: left and right ends, the rows of its
    upper and lower rims at the middle, how far each rim bows (we look up at it, so its near side stands higher), and how many rows its right end lies above its left."""
    x0, x1, top, low, bow, flat, tilt = b[:7]
    u = (XX - (x0 + x1) / 2) / ((x1 - x0) / 2)
    a, z = top - tilt * u / 2 + bow * u * u, low - tilt * u / 2 + flat * u * u
    v = (YY - a) / np.maximum(1, z - a)
    end = np.clip(1 - 0.16 * np.clip(2 * np.abs(np.clip(v, 0, 1) - 0.42), 0, 1) ** 2.2, 0, 1)      # rounded ends
    on = (np.abs(u) <= end) & (YY >= np.round(a)) & (YY < np.round(z))
    return on, u, v


def z_rows(b):
    """How many rows deep a band is at its middle."""
    return b[3] - b[2]


def trumpet(P):
    """Where each pixel of the anvil lies between its two flaring edges, 0 the sunny one .. 1: lines of equal share fan out from the tower like the flutes of a trumpet."""
    left, right = P['left'], P['right']
    ys = np.arange(N)
    a, b = np.interp(ys, *zip(*[(y, x) for x, y in left])), np.interp(ys, *zip(*[(y, x) for x, y in right]))
    return ((XX - a[:, None]) / (b - a)[:, None]), a[:, None], b[:, None]


def tidy(step, on, small=4):
    """Give every scrap of fewer than `small` joined pixels of one tone the tone that borders it most."""
    seen = np.zeros((N, N), bool)
    for y0, x0 in zip(*np.where(on)):
        if seen[y0, x0]:
            continue
        patch, beside, at = [(y0, x0)], [], 0
        seen[y0, x0] = True
        while at < len(patch):
            y, x = patch[at]
            at += 1
            for q in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= q[0] < N and 0 <= q[1] < N and on[q]:
                    if step[q] != step[y0, x0]:
                        beside.append(step[q])
                    elif not seen[q]:
                        seen[q] = True
                        patch.append(q)
        if len(patch) < small and beside:
            tones, count = np.unique(beside, return_counts=True)
            for q in patch:
                step[q] = tones[count.argmax()]


def storm(T, P):
    """The supercell. The anvil is one broad plane between a flat top and two flaring edges that sweep down into the tower like a trumpet, shaded in a few wide flutes; the tower is
    a stack of unlike turned bands; the base is flat and dark. Returns which large form each pixel belongs to (the flutes from 0, then the bands from 20; -1 none)."""
    owner = np.full((N, N), -1)
    R = 'ok_supercell'
    f, a, b = trumpet(P)
    top = np.round(np.interp(XX, *zip(*P['top'])))
    on = (YY >= top) & (YY <= P['neck']) & (XX >= np.round(a)) & (XX <= np.round(b))
    s = np.zeros((N, N))
    last = -9
    for i, (share, step) in enumerate(P['flutes']):
        here = (f >= last) & (f < share)
        s[here] = step
        owner[on & here] = i
        last = share
    for step, line in P.get('lines', ()):               # or flutes between hand-laid lines of (column, row), where the text needs an even plane
        s = np.where(XX >= np.round(np.interp(YY, [y for _, y in line], [x for x, _ in line])), step, s)
    s = np.where(YY < top + 1, s + P['rim'], s)
    under = on & (np.roll(on, -1, 0) == 0) & (YY < P['neck']) & (not P['balls'])
    s = np.where(under, s - 1, s)
    T.put(on, R, np.clip(s, 0.5, 9.8))
    for i, b in enumerate(P['bands']):
        on, u, v = band_at(b)
        light, mid, shade = b[7:10]
        w = u + 0.45 * (v - 0.5)                           # the edge between sun and shade slants: the twist
        s = np.where(w < -0.78, light + 1, np.where(w < b[10], light, np.where(w < b[11], mid, shade)))
        rows = z_rows(b)
        s = s + np.where(v < 1.6 / rows, np.where(P['balls'] & (w < b[10]), 0, 1.0), np.where(v > 1 - 1.7 / rows, -2.0 if i < len(P['bands']) - 1 else -1.0, 0))
        T.put(on, R, np.clip(s, 0.4, 9.6))
        owner[on] = 20 + i
        for cx, cy, r, step in P['billows'].get(i, ()):     # a few soft heads boiling up on the sunny flank
            q = np.hypot(XX - cx, (YY - cy) * 1.1) / r
            if P['balls']:                              # cream top, peach, rose, mauve foot
                g = ((XX - cx) * 0.55 + (YY - cy) * 0.84) / r
                T.put(q <= 1, R, np.where(g < -0.50, step + 1, np.where(g < 0.08, step, np.where(g < 0.55, step - 1.5, step - 3))))
                owner[q <= 1] = 20 + i
                continue
            g = (XX - cx) * 0.72 + (YY - cy) * 0.70
            T.put(q <= 1, R, np.where(g < -0.45 * r, step + 1, np.where(g < 0.35 * r, step, step - 2)))
            owner[q <= 1] = 20 + i
    tidy(T.step, owner >= 0)
    return owner


def curtain(P, shift=0.0):
    """One soft slanting curtain of rain under the far end of the base: where it hangs, and how many steps it takes from the sky's own ramp, so that the glow shows through."""
    x0, x1, top, low, lean, deep = P['rain']
    x = XX - shift - lean * (YY - top)
    u = (x - x0) / (x1 - x0)
    thick = np.clip(np.minimum(u / 0.2, (1 - u) / 0.2), 0, 1)
    thread = 0.8 + 0.45 * (vn(x, 0 * YY, 2.2, 5) - 0.5)
    return (u > 0) & (u < 1) & (YY >= top) & (YY <= low), deep * ease(thick) * thread


# one ripe ear of wheat near us, bowed on its stalk; the letters j .. s are steps 0 .. 9 of the wheat's ramp
EAR = ['...r',
       '..rq',
       '..qp',
       '.qp.',
       '.p..',
       '.m..',
       'm...']


def inks(ramp, light=0.0):
    return {ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}


def ground(T, P):
    """Open wheat to the horizon: gold far off, bronze near us, in long level streaks that grow with nearness, then ranks of ears bowed one way."""
    H = P['horizon']
    r = YY - H
    t = np.clip(r / (N - 1 - H), 0, 1)
    near = 1 + 5 * t
    streak = vn(XX / (2.6 * near) + 0.7 * r, r / (0.6 + 1.6 * t), 1.0, 11) - 0.5
    s = np.interp(t, np.linspace(0, 1, len(P['wheat'])), P['wheat']) + P['comb'] * streak * np.clip(r / 3, 0.2, 1) * (1 - 0.5 * t)
    T.put(r >= 0, 'ok_wheat', whole(np.clip(s, 1, 9), 1))
    tidy(T.step, r >= 0, 5)
    for x, foot, flip, light in P['ears']:
        T.sprite(EAR, x, foot, inks('ok_wheat', light), flip=flip)


def road(T, P):
    """The gravel road: straight from near us to the horizon, two pale wheel tracks on a duller crown, a ragged dark verge on the side away from the sun."""
    H = P['horizon']
    vx, xl, xr = P['road']
    k = (YY - H + 0.4) / (N - 1 - H)
    left, right = vx + (xl - vx) * k, vx + (xr - vx) * k
    wide = np.maximum(right - left, 0.9)
    w = (XX - left) / wide
    edge = 0.9 * (vn(XX, YY, 1.5, 21) - 0.5) / wide * np.clip(k * 3, 0, 1)
    on = (YY >= H) & (w + edge >= 0) & (w + edge < 1)
    s = 7.1 - 1.5 * k - 1.6 * (np.abs(w - 0.52) < 0.13) * (wide > 5) - 1.2 * (w > 0.86) * (wide > 4)
    s = s + 1.2 * (vn(XX * 0.6, YY, 1.4, 8) - 0.5) * np.clip(2 * k, 0, 1)
    T.put(on, 'ok_supercell_gravel', whole(np.clip(s, 2, 9), 2))
    verge = (YY >= H + 3) & (w >= 1) & ((w - 1) * wide < 0.6 + 1.6 * k + 1.4 * k * (vn(XX, YY, 1.5, 30) - 0.5))
    T.put(verge, 'ok_wheat', whole(3.4 - 1.2 * k, 1))
    return on


def posts(T, P):
    for x, foot, high in P['posts']:
        for j in range(high):
            T.dot(x, foot - j, 'ok_wood', 2.2 + (2.6 if j == high - 1 else 0))
            if high > 6:
                T.dot(x - 1, foot - j, 'ok_wood', 5.4 + (1.4 if j == high - 1 else 0))


PLAN = {
    True: dict(
        horizon=48, dark=14, balls=False,
        sky=[(0, 0.0), (12, 0.6), (22, 1.6), (31, 3.2), (37, 4.4), (42, 6.4), (47, 8.0)], glow=(2, 46, 22, 1.4, 0.5),
        top=[(0, 5), (4, 5), (5, 4), (13, 4), (14, 3), (23, 3), (23.4, 2), (26, 2), (26.4, 1), (34, 1), (34.4, 2), (64, 2)],
        left=[(-6, 0), (-3, 7), (4, 9), (10, 11), (15, 14), (18.5, 18), (20.5, 23), (21, 30)], right=[(130, 0), (84, 8), (64, 14), (56, 18), (51, 23), (50, 30)],
        neck=24, rim=1.0, flutes=[(0.13, 8), (0.36, 7), (0.56, 6), (0.74, 5), (0.90, 4), (9, 3)],
        bands=[(19.5, 51, 19.5, 27, 2.0, 1.8, 2.0, 8, 6, 3, -0.38, 0.10),
               (15, 53, 26, 34.5, 2.4, 1.8, 2.4, 8, 5, 2.4, -0.50, -0.05),
               (12, 55, 33, 40, 2.0, 0.8, 1.6, 7, 4, 2, -0.60, -0.20),
               (17, 52, 38.6, 42.6, 0.5, 0.0, 0.0, 2, 1, 0.6, -0.5, 0.3)],
        billows={0: [(20, 24, 3.2, 8)], 1: [(17.5, 30.5, 4.2, 8)], 2: [(13.5, 36.5, 2.6, 7.4)]},
        rain=(37, 54, 41, 47, 0.7, 3.4),
        wheat=[5.8, 5.4, 4.6, 3.6, 2.7, 2.1], comb=2.0, ears=[(-1, 61, False, 0), (2, 63, False, -1), (5, 62, False, -0.5), (30, 63, False, -0.5), (33, 61, False, 0), (37, 64, False, -1), (44, 63, False, 0), (53, 61, False, -0.5), (56, 64, False, -1), (60, 62, False, 0)], road=(35, 8, 27),
        posts=[(38, 53, 2), (41, 57, 4), (50, 63, 7)], hawk=(50, 56)),
    False: dict(
        horizon=52, dark=28, balls=True,
        sky=[(0, 0.0), (14, 0.5), (25, 1.5), (34, 3.2), (41, 4.0), (46, 6.0), (51, 7.6)], glow=(2, 50, 22, 1.4, 0.5),
        top=[(0, 4), (5, 4), (5.4, 3), (16, 3), (16.4, 2), (46, 2), (46.4, 1), (64, 1)],
        left=[(-70, 0), (-6, 5), (3, 8), (8, 11), (12, 16), (14.6, 21), (15.6, 25), (17.5, 29)], right=[(150, 0), (96, 6), (64, 14), (57, 18), (52.6, 23), (50.6, 28), (50, 34)],
        neck=29, rim=1.0, flutes=[(9, 8)],
        lines=[(7, [(-6, 3), (4, 5), (9, 8), (13, 13), (16, 19), (17.4, 26)]), (6, [(56, 2), (51, 8), (48.6, 15), (47.6, 21), (46, 29)]), (5, [(62, 4), (55, 10), (51, 16), (49, 22), (47.5, 29)]),
               (4, [(66, 7), (58, 13), (52.4, 19), (49.4, 27)])],
        bands=[(17, 50, 25.6, 32.2, 2.0, 1.8, 2.0, 8, 6, 3, -0.38, 0.10),
               (14.5, 51.5, 31.2, 39.4, 2.4, 1.8, 2.4, 8, 5, 2.4, -0.50, -0.05),
               (13.5, 53.6, 38, 45, 2.0, 0.8, 1.6, 7, 4, 2, -0.60, -0.20),
               (17.6, 51, 43.6, 47, 0.5, 0.0, 0.0, 2, 1, 0.6, -0.5, 0.3)],
        billows={0: [(24, 30, 3.0, 8), (18.5, 29.5, 3.4, 8)], 1: [(21.5, 37, 3.4, 8), (14.5, 35.6, 4.3, 8)], 2: [(10.5, 41.6, 2.9, 7.4)]},
        rain=(37, 54, 46, 51, 0.7, 3.4),
        wheat=[5.6, 5.0, 4.2, 3.4, 2.6, 2.1], comb=2.0, ears=[(-1, 63, False, 0), (2, 64, False, -1), (5, 63, False, -0.5), (29, 64, False, -0.5), (32, 63, False, 0), (36, 65, False, -1), (43, 64, False, 0), (53, 63, False, -0.5), (56, 65, False, -1), (60, 63, False, 0)],
        road=(33, 8, 26), posts=[(36, 56, 2), (39, 60, 4), (49, 65, 6)], hawk=(49, 59)),
}


def still(art):
    P, A = PLAN[art], Tones()
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r, up, flat = P['glow']
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    A.put(YY < N, 'ok_supercell_sky', whole(np.clip(s, 0, 9.8), 4))
    owner = storm(A, P)
    ground(A, P)
    road(A, P)
    posts(A, P)
    return A, owner


# ---- what moves

# The slow light inside the cloud: each lobe is (x, row, reach, the band it lives in, strength, the pose it is brightest at, poses it takes to swell, poses it takes to fade). First the far shoulder,
# lobe by lobe; a long dark quiet; then the answer low on the other side.
GLOW = {
    True: [(43, 31, 11.0, 1, 0.80, 6.5, 5.5, 6.5), (37, 24, 8.0, 0, 0.50, 7.5, 5.0, 6.0), (33, 36, 10.0, 2, 0.72, 10, 5.5, 5.5),
           (26, 37, 9.0, 2, 0.80, 24, 5.5, 6.0), (30, 31, 8.0, 1, 0.50, 25, 5.0, 5.0)],
    False: [(42, 36, 11.0, 1, 0.80, 6.5, 5.5, 6.5), (33, 41, 10.0, 2, 0.72, 10, 5.5, 5.5),
            (26, 42, 9.5, 2, 0.82, 24, 5.5, 6.0), (30, 36, 8.0, 1, 0.50, 25, 5.0, 5.0)],
}


def glow_at(p, art, owner):
    """How strongly the light inside the cloud shows at each pixel at pose p, 0 .. 1 in eighths. Each lobe lights one turned band from within, with a lumpy edge, and only leaks into the bands
    beside it; the groove under a band stays dark. So it takes the cloud's own shape and never reads as a round lamp."""
    P = PLAN[art]
    out = np.zeros((N, N))
    lump = 0.45 + 1.1 * vn(XX + 0.5 * YY, YY * 1.4, 3.6, 17)
    for x, y, reach, band, strong, peak, rise, fall in GLOW[art]:
        u = (p - peak) / (rise if p < peak else fall)
        a = strong * math.cos(min(1, abs(u)) * math.pi / 2) ** 2
        r = np.hypot((XX - x) / reach, (YY - y + 0.28 * (XX - x)) / (0.6 * reach)) / lump
        leak = np.where(owner == 20 + band, 1.0, 0.55)
        out = np.maximum(out, a * leak * (1 - ease(r / 1.15)))
    for i, b in enumerate(P['bands']):
        on, _, v = band_at(b)
        rows = z_rows(b)
        out = np.where(on & (owner == 20 + i) & (v > 1 - 1.7 / rows), out * 0.5, out)
    out = out * np.clip((8.0 - _STILL[art][0].step) / 3, 0, 1)  # none on the sunlit heads, where lilac over peach would go grey
    return np.round(np.clip(out * (owner >= 20) * np.clip((YY - P['dark']) / 4, 0, 1), 0, 1) * 8) / 8


def gust(p, x):
    """How strong the one wave of wind is at column x at pose p, 0 .. 1: it runs through the wheat from left to right once a loop."""
    return np.cos(np.clip((x + 24 - 5.0 * (p - 4)) / 17, -1, 1) * math.pi / 2) ** 2


# the hawk, facing left: k darkest brown, b brown back, a paler head, c cream breast, d its streaks, h the hooked bill, y feet, r rust tail. On the post its feet are on the last row but one
HAWK = {
    'rest': ['.aab..', 'ykaab.', 'haacb.', '.ccbbk', '.cdcbk', '.ccdbk', '..ccbk', '..yyrk', '....rr'],
    'look': ['.baa..', '.baaky', '.bcaah', '.ccbbk', '.cdcbk', '.ccdbk', '..ccbk', '..yyrk', '....rr'],
    'preen': ['......', '.aab..', 'aakab.', '.yaabk', '.cdcbk', '.ccdbk', '..ccbk', '..yyrk', '....rr'],
    'stretch': ['.aab......', 'ykaab...bk', 'haacbbbbbk', '.ccbbbbbk.', '.cdcbcdk..', '.ccdbk....', '..ccbk....', '..yyrk....', '....rr....'],
    'open': ['......kk...', '.....kbb...', '....kbbb...', '.aab.bbb.k.', 'ykaabbb.bb.', 'haacbbbbb..', '.ccdbbbk...', '..ccbbk....', '..yyrr.....', '.....rr....'],
    'up': ['.......kk', '......kbk', '.....kbb.', '.aa.kbbkb', 'ykabbbbb.', '.cccbbrr.', '...cccrrr'],
    'glide': ['.......kk..', '......bbk..', '.aa..bbb...', 'ykabbbbbrrr', '.cccbbbbrr.', '....kbbbk..', '.....kbbk..', '......kkk..'],
}
HAWK_INK = dict(k='#2C1C34', b='#6E4034', a='#A0623C', c='#FFEBC4', d='#B47850', h='#3C3450', y='#F4B83C', r='#B4502C')
# the hawk at each pose: (its drawing, turned to the right, columns and rows from its post)
FLIGHT = {4: ('look', 0, 0, 0), 5: ('look', 0, 0, 0), 6: ('look', 0, 0, 0), 7: ('open', 1, 0, 0), 8: ('up', 1, 3, -1), 9: ('glide', 1, 7, 0), 10: ('glide', 1, 11, 1), 11: ('glide', 1, 15, 1),
          12: None, 13: None, 14: None, 15: None, 16: None, 17: ('glide', 0, 12, 1), 18: ('glide', 0, 8, 1), 19: ('up', 0, 4, 0), 20: ('open', 0, 0, 0),
          24: ('preen', 0, 0, 0), 25: ('preen', 0, 0, 0), 27: ('stretch', 0, 0, 0), 28: ('stretch', 0, 0, 0)}


def hawk(im, p, art):
    """The hawk on the nearest post: it looks round, opens its wings, glides low over the wheat and out to the right, comes back and lands."""
    at = FLIGHT.get(p, ('rest', 0, 0, 0))
    if at is None:
        return
    kind, right, dx, dy = at
    rows = HAWK[kind]
    x, y = PLAN[art]['hawk']
    for j, row in enumerate(rows):
        for q, ch in enumerate(row):
            a = x + dx + (2 - q if right else q - 3)
            b = y + dy + j - (len(rows) - 2)
            if ch != '.' and 0 <= a < N and 0 <= b < N:
                im[b, a] = rgb(HAWK_INK[ch])


_STILL = {}


def frame_at(p, art):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    A, owner = _STILL[art]
    im = np.zeros((N, N, 3))
    deep = np.clip((YY - P['horizon']) / (N - P['horizon']), 0, 1)
    A.lay(im, 1.3 * gust(p, XX + 10 * deep) * np.clip(0.4 + deep * 2, 0, 1), ('ok_wheat',))
    # the rain drifts two pixels down the wind and back, once a loop
    on, wet = curtain(P, 1.0 - math.cos(2 * math.pi * p / BEATS))
    rain = on & (owner < 0) & (YY < P['horizon'])
    step = A.step - np.round(wet * 2) / 2
    im[rain] = colours('ok_supercell_sky', whole(np.clip(step, 0, 9.8), 4))[rain]
    a = glow_at(p, art, owner)
    lit = colours('ok_supercell_glow', np.clip(1.5 + 0.25 * A.step + 7.0 * a, 0, 9.9))
    k = np.clip(a * 1.5, 0, 1)[..., None]
    im = im * (1 - k) + lit * k
    hawk(im, p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'storm')


if __name__ == '__main__':
    skies = {'anvil': [(y, pk.shade('ok_supercell', 7.0)) for y in range(0, 28, 9)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
