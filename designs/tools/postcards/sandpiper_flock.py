"""sandpiper-flock: thousands of western sandpipers over the tidal flats of the Fraser River, in the British Columbia series.

The picture. A clear, silver-gold late afternoon in early May at low tide. Wide wet mudflats run out to the sea, with winding
channels and shallow pools that hold the colours of the sky. Far off lies a long low shore, and behind it the blue coast mountains
with snow on their tops. Over it all wheels one enormous flock, a single broad ribbon of birds, packed in its middle and breaking
up into separate birds at its edges. Where the birds tilt their white undersides to us the flock shines silver; elsewhere we see
their brown backs. A few sandpipers feed on the mud close by, and show what the birds in the flock are.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the flock is stretched out, silver in its
middle. It flies on to the right, folds over on itself, comes back below its own tail, and swings up and round again into the shape of
frame 0. The silver runs through it once from its head to its tail. The tide's thin pale edge creeps a few rows over the flats and
draws back. The near birds peck, run three steps and stop.

How the flock is drawn. Every bird follows one closed path, each at its own distance behind the leaders and to one side of them
(`Flock`). The packed part is a smooth field of how many birds cover each pixel, cut into flat tones; only the birds that fly
loose round it are drawn one by one, 1 or 2 px long, along their own steady paths. Nothing inside the flock is noise.

The face. The same view drawn lower: the clock and the date sit on open sky, the flock flies below them and climbs only at the
right edge, and nothing at x 10-54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sandpiper-flock'
FRAMES, SPEED = 48, 200
META = {"title": "Sandpipers", "category": "nature",
        "description": "Thousands of western sandpipers wheel as one silver cloud over the Fraser River mudflats in British Columbia, "
                       "with snowy mountains behind and the tide coming in. #birds #britishcolumbia #pixelart"}
TEXT = ('#06332C', '#5E1020')         # the series' day pair: a deep spruce clock and an arbutus-red date

pk.register_ramps({
    # the clear afternoon: blue (0-4), silver (5-6), pale gold (7-10); safe behind the text from step 1.0
    'bc_flats_sky': pk.make_ramp(['#5E90C4', '#84AED6', '#AECBDF', '#DCE0D8', '#F8E6C0', '#FFF2D4']),
    # the same sky lying on wet mud and in the channels
    'bc_flats_water': pk.make_ramp(['#3E5E8C', '#688EB4', '#9CBACC', '#CDD6D2', '#F2E2C2', '#FFF8E2']),
    # wet mud: violet shade (0-2), brown-grey (3-5), silver (6-8), sun on it (9-10)
    'bc_flats_mud': pk.make_ramp(['#342E4C', '#544A62', '#786A74', '#A08E86', '#D0BCA2', '#F2E2C4']),
    # the far mountains: blue (0-4), haze (5-10)
    'bc_flats_mount': pk.make_ramp(['#34527E', '#5274A0', '#7C9ABE', '#A4BAD0', '#CAD4D8', '#EADFCE']),
    # snow on them: blue shade to warm white
    'bc_flats_snow': pk.make_ramp(['#7C98C0', '#A2B8D4', '#C8D4E2', '#E8E8E8', '#FAF2E4', '#FFFCF0']),
    # the flock: brown backs in violet shade (0-3), birds side on (4-6), white undersides (7-10)
    'bc_flats_bird': pk.make_ramp(['#382C50', '#544264', '#7A6A86', '#B0AABC', '#E2E4EA', '#FFFFFC']),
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


def smooth_path(pts, n=400, closed=False):
    """A smooth line through any points (Catmull-Rom), as an array of n points evenly spaced along it."""
    p = np.array(([pts[-1]] + list(pts) + list(pts[:2])) if closed else ([pts[0]] + list(pts) + [pts[-1]]), float)
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for t in np.linspace(0, 1, 60, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    out = np.array(out + [p[-2]])
    at = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(out, axis=0).T))])
    s = np.linspace(0, at[-1], n)
    return np.stack([np.interp(s, at, out[:, i]) for i in range(p.shape[1])], axis=1)


# ---- the land, which never moves

def lay(im, on, name, step):
    """Colour the mask `on` with a ramp at a step (a number or an array)."""
    im[on] = colours(name, np.broadcast_to(np.asarray(step, float), (N, N)))[on]


def sky(im, stops, hor):
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    s = s + 1.3 * np.exp(-((XX - 62) / 26) ** 2 - ((YY - hor) / 9) ** 2)      # the sun stands low beyond the right edge
    lay(im, YY <= hor, 'bc_flats_sky', whole(s, 4))


def mountains(im, line, foot, snow, seed):
    """The coast range. line: its skyline by hand, as (column, row, 1 for a summit or 0 for a saddle); a ridge comes down from each
    summit, bending to the left, with sunlit snow on its right and blue shade on its left. snow: the row the snow comes down to."""
    xs, ys = [q[0] for q in line], [q[1] for q in line]
    tops = [(x, y) for x, y, top in line if top]
    for x in range(N):
        top = int(round(np.interp(x, xs, ys)))
        for y in range(top, foot + 1):
            # which side of the nearest ridge this is; the saddles' gullies lie half-way between two ridges
            ridges = [px - 0.45 * max(0, y - py) + 1.2 * (float(vn(px, y, 2.0, seed)) - 0.5) for px, py in tops]
            near = min(range(len(tops)), key=lambda i: abs(x - ridges[i]) + 0.4 * max(0, tops[i][1] - y))
            lit = x >= ridges[near] - 0.3
            tongue = 2.4 * float(vn(x + 0.45 * y, 0 * x, 2.2, seed + 2))
            if y < snow - 1.2 + tongue:
                im[y, x] = colours('bc_flats_snow', np.array(8.6 if lit else 2.4))
            else:
                im[y, x] = colours('bc_flats_mount', np.array(whole(1.4 + 2.4 * (y - foot + 8) / 8 + (1.2 if lit else 0.0), 1)))


def shore(im, row, seed):
    """The long low shore under the mountains: one thin dark line of trees, uneven, with gaps of paler land."""
    up = np.round(0.4 + 1.3 * vn(XX, 0 * XX, 5.0, seed) ** 1.5)
    lay(im, (YY <= row) & (YY > row - 1 - up), 'bc_flats_mount', 1.0)
    lay(im, (YY == row) & (vn(XX, 0 * XX, 7.0, seed + 3) > 0.55), 'bc_flats_mount', 3.0)


class Flats:
    """The mud and the water lying on it: P['hor'], the horizon's row; P['channels'], winding lines of (x, row, half width in
    rows); P['pools'], rows of (row, first column, last column) laid by hand."""

    def __init__(self, P):
        hor = P['hor']
        d = YY - hor
        near = np.clip(d / (N - hor), 0, 1)
        ripple = vn(XX * (0.34 - 0.20 * near), YY, 1.2, 5) - 0.5
        self.mud = whole(np.clip(6.2 - 3.9 * near ** 0.6 + 1.7 * ripple + 1.6 * np.clip((XX - 30) / 34, 0, 1) * (1 - near), 1.6, 7.0), 1)
        # what the water shows: the sky turned over, gold far off and blue near us
        self.sky = whole(np.clip(np.interp(near, [0, 0.25, 0.6, 1.0], [8.4, 7.4, 5.8, 4.4]) + 0.8 * ripple, 2, 9.6), 2)
        wet = np.full((N, N), -9.0)
        for c in P['channels']:
            for x, y, w in smooth_path(c, 260):
                wet = np.maximum(wet, 1 - np.hypot((XX - x) / (2.6 * w), (YY - y) / w))
        self.wet = wet + 0.5 * (vn(XX * 0.5, YY, 1.6, 8) - 0.5) > 0
        for y, a, b in P['pools']:
            self.wet |= (YY == y) & (XX >= a) & (XX <= b)
        self.wet &= d > 0
        above = np.roll(self.wet, 1, 0)
        self.bank = self.wet & ~above                    # the far bank's dark edge on the water
        self.lip = ~self.wet & above & (d > 1)           # the wet lip of mud on our side, shining

    def paint(self, im):
        on = YY > 0
        on &= YY >= self.hor_row
        lay(im, on, 'bc_flats_mud', self.mud)
        lay(im, self.lip, 'bc_flats_mud', np.minimum(self.mud + 2, 8))
        lay(im, self.wet, 'bc_flats_water', self.sky)
        lay(im, self.bank, 'bc_flats_mud', np.maximum(self.mud - 2.0, 0.6))


# ---- the tide

def tide(im, P, p):
    """The sea beyond the flats and its edge at pose p: one thin pale line that creeps toward us and draws back once a loop, each
    stretch of it stepping at its own moment."""
    hor, (rest, reach) = P['hor'], P['tide']
    push = reach * (0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS))
    x = np.arange(N, dtype=float)
    edge = np.round(hor + rest + push * (0.75 + 0.5 * vn(x, 0 * x, 9.0, 3)) + 1.6 * (vn(x, 0 * x, 11.0, 4) - 0.5) + 0.045 * (32 - x))
    d = YY - hor
    bar = vn(XX * 0.22, YY, 1.0, 14) - 0.5
    lay(im, (d > 0) & (YY < edge), 'bc_flats_water', whole(5.2 + 0.25 * d + 2.6 * bar, 2))
    lay(im, YY == edge, 'bc_flats_water', 9.8)
    lay(im, YY == edge + 1, 'bc_flats_mud', 3.0)


# ---- the flock

class Flock:
    """One flock on a closed path. P['path']: points (x, row, half width of the flock there), laid by hand; P['long']: the flock's
    length as a share of the path; P['start']: where its leaders are at pose 0; P['silver']: where in the flock, from head (0) to
    tail (1), the shining band is at pose 0. The leaders go once round the path in a loop, and so does everyone behind."""

    def __init__(self, P, count=2400, drawn=400, seed=4):
        self.P = P
        self.path = smooth_path(P['path'], 2000, closed=True)[:-1]
        g = np.roll(self.path[:, :2], -8, 0) - np.roll(self.path[:, :2], 8, 0)
        g /= np.hypot(*g.T)[:, None]
        self.side = np.stack([-g[:, 1], g[:, 0]], axis=1)
        self.ahead = g
        # every bird has a place of its own: u, behind the leaders; v, to the side. They gather in long strands, thick in the middle
        rnd = np.random.RandomState(seed)
        u, v = rnd.uniform(0, 1, 20 * count), np.clip(rnd.normal(0, 0.60, 20 * count), -1.9, 1.9)
        strand = vn(u * 7.0, v * 3.2, 1.0, seed) * (0.5 + 0.5 * vn(u * 16, v * 4, 1.0, seed + 1))
        # as many as there is room for, and fewer toward both ends, so that head and tail fray out instead of ending in a point
        keep = rnd.rand(len(u)) < 1.5 * strand * self.profile(u) * np.clip(np.minimum(u / 0.10, (1 - u) / 0.16), 0.15, 1)
        self.u, self.v = u[keep][:count], v[keep][:count]
        # the birds drawn one by one: some of these inside the flock, more at its edges, and a few stragglers
        order = np.argsort(-np.abs(self.v[:count]) + 0.9 * rnd.rand(len(self.v)))
        edge = order[:int(drawn * 0.6)]
        inner = order[len(order) // 3:][::7][:drawn - len(edge)]
        pick = np.concatenate([inner, edge])
        self.lu, self.lv, self.inner = self.u[pick], self.v[pick], np.arange(len(pick)) < len(inner)
        self.turn, self.pick = rnd.rand(len(pick)), pick
        self.low = P['ceiling'][0] + P['ceiling'][1] * rnd.rand(len(self.u))
        self.unit = None

    def profile(self, u):
        """How wide the flock is from its head (0) to its tail (1): a broad shoulder, then a long taper."""
        return np.interp(u, *zip(*self.P['shape']))

    def at(self, u, v, p):
        s = (self.P['start'] + p / BEATS - u * self.P['long']) % 1.0
        i = np.round(s * len(self.path)).astype(int) % len(self.path)
        q = self.path[i]
        w = q[:, 2] * self.profile(u)
        return q[:, 0] + self.side[i, 0] * v * w, q[:, 1] + self.side[i, 1] * v * w, self.ahead[i]

    def shine(self, u, v, p):
        """How far the birds there turn their undersides to us, 0..1: one band, slanting across the flock, that runs from head to
        tail once a loop."""
        lap = 1.9
        c = (self.P['silver'] + lap * p / BEATS - (u + 0.10 * v) + lap / 2) % lap - lap / 2
        return ease((0.205 - np.abs(c)) / 0.14)

    def lay(self, im, p, free):
        P = self.P
        x, y, _ = self.at(self.u, self.v, p)
        light = self.shine(self.u, self.v, p)
        here = (y > self.low) | (x > 56) | (x < 8)      # on the face they thin out under the date, at no even line
        cover, glow = np.zeros((N, N)), np.zeros((N, N))
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                ix, iy = np.round(x).astype(int) + dx, np.round(y).astype(int) + dy
                w = np.exp(-((ix - x) ** 2 + (iy - y) ** 2) / (2 * 0.72 ** 2))
                ok = here & (ix >= 0) & (ix < N) & (iy >= 0) & (iy < N)
                np.add.at(cover, (iy[ok], ix[ok]), w[ok])
                np.add.at(glow, (iy[ok], ix[ok]), (w * light)[ok])
        glow = glow / np.maximum(cover, 1e-6)
        if self.unit is None:
            self.unit = np.percentile(cover[cover > 1], 75)
        cover = cover / self.unit
        # the silver part is cut finer, so that sky shows between the white birds and it never looks like a cloud
        thin, dense = (cover > P['thin'] + 0.24 * glow) & free, (cover > P['thick']) & free
        dark, pale = np.where(dense, 2.6, 4.4), np.where(dense, 10.0, 8.0)
        lay(im, thin, 'bc_flats_bird', whole(dark + (pale - dark) * glow, 2))
        # the birds drawn one by one, each a short mark along its own flight
        a = 2 * math.pi * (p / BEATS + self.turn)
        x, y, go = self.at(self.lu, self.lv + 0.06 * np.cos(a), p)
        light = self.shine(self.lu, self.lv, p)
        birds = thin.copy()
        for i in range(len(x)):
            if y[i] <= self.low[self.pick[i]] and 8 <= x[i] <= 56:
                continue
            for k in range(2):
                q = int(round(x[i] - k * go[i, 0])), int(round(y[i] - k * go[i, 1]))
                if not (0 <= q[0] < N and 0 <= q[1] < N and free[q[1], q[0]]):
                    continue
                birds[q[1], q[0]] = True
                if thin[q[1], q[0]]:
                    if self.inner[i]:                    # over the flock: a darker back, or a wing's shade on the silver
                        s = 1.0 + 6.2 * light[i] if dense[q[1], q[0]] else 3.0 + 7.0 * light[i]
                        im[q[1], q[0]] = colours('bc_flats_bird', whole(np.array(s), 2))
                else:
                    im[q[1], q[0]] = colours('bc_flats_bird', whole(np.array(4.4 + 4.0 * light[i]), 2))
        # a gap shaped like a small plus gets one more bird in its middle
        shift = [np.roll(birds, (a, b), (0, 1)) for a in (-1, 1) for b in (-1, 1)]
        beside = [np.roll(birds, d, axis) for d in (-1, 1) for axis in (0, 1)]
        lay(im, (np.sum(shift, axis=0) >= 3) & ~np.any(beside, axis=0) & ~birds & free, 'bc_flats_bird', 4.5 + 4.0 * whole(glow, 2))


# ---- the sandpipers on the mud, drawn by hand, facing left

# k crown and back, K darker wing, e eye, w white face and breast, W its shade, b bill, l legs, q the far leg
BIG = {
    'stand': ['...kkk....',
              '.bbwekk...',
              'b..wwkkkk.',
              '...wwKkKkk',
              '....wwwKK.',
              '.....wWW..',
              '.....l.q..',
              '.....l.q..'],
    'peck': ['......kkk.',
             '....kkKkKk',
             '..kkwKkKK.',
             '.wekwwwW..',
             '.ww...l.q.',
             '.b....l.q.',
             'b.....l.q.'],
    'run': ['...kkk....',
            '.bbwekk...',
            'b..wwkkkk.',
            '...wwKkKkk',
            '....wwwKK.',
            '.....wWW..',
            '....l..q..',
            '...l....q.'],
    'pass': ['...kkk....',
             '.bbwekk...',
             'b..wwkkkk.',
             '...wwKkKkk',
             '....wwwKK.',
             '.....wWW..',
             '.....lq...',
             '.....q.l..'],
}
SMALL = {
    'stand': ['..kk...', 'bbekk..', '..wkKkk', '..wwKK.', '...l.q.', '...l.q.'],
    'peck': ['...kkk.', '..kkKkk', '.ekwwW.', '.w.l.q.', 'b..l.q.'],
    'run': ['..kk...', 'bbekk..', '..wkKkk', '..wwKK.', '..l..q.', '.l...q.'],
    'pass': ['..kk...', 'bbekk..', '..wkKkk', '..wwKK.', '...lq..', '...q.l.'],
}
INK = dict(k='#92644C', K='#5A3C44', e='#1C1428', w='#FFF8EC', W='#C8BCC4', b='#241A2C', l='#241A2C', q='#584858')


def wader(im, rows, x, foot, flip, wet):
    """One sandpiper, its feet on row `foot`, with a short soft reflection in the wet mud under it."""
    wide = len(rows[0])
    for i in range(wide):
        ch = [r[::-1][i] if flip else r[i] for r in rows]
        for j in range(2):                               # its dark shape on the wet mud, just under its feet
            if ch[len(rows) - 3] in 'wWkK' and foot + 1 + j < N and 0 <= x + i < N:
                im[foot + 1 + j, x + i] = im[foot + 1 + j, x + i] * (1 - 0.30 + 0.12 * j) + np.array(rgb('#54465E')) * (0.30 - 0.12 * j)
    for j, r in enumerate(rows):
        for i, c in enumerate(r[::-1] if flip else r):
            q = x + i, foot - len(rows) + 1 + j
            if c in INK and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(INK[c])


# each bird's story: (from this pose on, its pose, pixels from its place, facing right)
STORIES = [
    [(0, 'stand', 0, 0), (3, 'peck', 0, 0), (5, 'stand', 0, 0), (7, 'peck', 0, 0), (10, 'stand', 0, 0), (18, 'peck', 0, 0), (20, 'stand', 0, 0),
     (22, 'peck', 0, 0), (25, 'stand', 0, 0)],
    [(0, 'peck', 0, 0), (2, 'stand', 0, 0), (4, 'run', -2, 0), (5, 'pass', -4, 0), (6, 'run', -6, 0), (7, 'stand', -7, 0), (9, 'peck', -7, 0),
     (12, 'stand', -7, 0), (14, 'stand', -7, 1), (15, 'run', -5, 1), (16, 'pass', -3, 1), (17, 'run', -1, 1), (18, 'stand', 0, 1), (21, 'stand', 0, 0),
     (30, 'peck', 0, 0)],
    [(0, 'stand', 0, 1), (12, 'peck', 0, 1), (15, 'stand', 0, 1), (27, 'peck', 0, 1), (29, 'stand', 0, 1)],
    [(0, 'stand', 0, 0), (5, 'peck', 0, 0), (7, 'stand', 0, 0), (16, 'peck', 0, 0), (19, 'stand', 0, 0)],
]

PLAN = {
    True: dict(
        hor=37, sky=[(0, 0.5), (12, 1.1), (21, 2.2), (27, 4.2), (32, 7.0), (37, 8.8)],
        line=[(-3, 33.4, 1), (4, 34.4, 0), (12, 30.4, 1), (15, 32, 0), (18, 31, 1), (24, 33, 0), (32, 28.2, 1), (37, 31, 0), (40, 30, 1), (46, 33, 0), (52, 30.6, 1), (56, 32.6, 0), (60, 31.6, 1), (67, 34, 0)],
        snow=33.4, tide=(3.0, 3.2),
        channels=[[(66, 41.6, 0.5), (52, 43, 0.6), (38, 45, 0.8), (27, 47.6, 1.0), (24, 50.6, 1.3), (31, 54, 1.8), (34, 58.4, 2.4), (25, 67, 3.6)],
                  [(25, 48.6, 0.8), (14, 47, 0.6), (6, 45, 0.5), (-4, 44.4, 0.5)]],
        pools=[(42, 12, 24), (43, 16, 21), (45, 56, 63), (48, 46, 58), (49, 50, 63), (50, 54, 61), (55, 0, 5), (56, 0, 8), (57, 0, 4), (62, 8, 14), (63, 5, 17)],
        path=[(46, 8, 7.0), (55, 10, 6.2), (53.6, 15, 6.2), (41, 20, 7.0), (25, 24.4, 6.4), (11, 24.4, 5.6), (9.6, 20, 5.8), (25, 14.5, 7.4)],
        shape=[(0, 0.40), (0.07, 0.72), (0.2, 0.94), (0.4, 0.76), (0.58, 0.80), (0.78, 0.54), (0.92, 0.36), (1, 0.28)],
        thin=0.44, thick=1.04, ceiling=(-9, 0), long=0.45, start=0.055, silver=0.42,
        birds=[('big', 10, 60, 0), ('big', 48, 61, 1), ('small', 39, 51, 2), ('small', 3, 51, 3)]),
    False: dict(
        hor=46, sky=[(0, 1.0), (12, 1.4), (28, 1.9), (36, 2.8), (41, 5.0), (46, 8.8)],
        line=[(-3, 43.3, 1), (4, 44.1, 0), (12, 41.1, 1), (15, 42.3, 0), (18, 41.6, 1), (24, 43.0, 0), (32, 39.5, 1), (37, 41.6, 0), (40, 40.8, 1), (46, 43.0, 0), (50, 42.0, 1), (56, 42.7, 0), (60, 42.0, 1), (67, 43.8, 0)],
        snow=43.2, tide=(2.4, 2.4),
        channels=[[(66, 50, 0.5), (52, 51, 0.6), (38, 52.4, 0.7), (28, 54, 0.8), (25, 56, 1.0), (31, 58.4, 1.3), (33, 61, 1.8), (26, 67, 2.6)],
                  [(26, 54.8, 0.7), (14, 53.6, 0.5), (4, 52, 0.5), (-4, 51.6, 0.5)]],
        pools=[(50, 12, 22), (54, 50, 60), (55, 54, 63), (59, 0, 5), (60, 0, 7)],
        path=[(44, 35.8, 5.2), (53, 32.8, 4.6), (58.6, 27.4, 3.8), (60.6, 31, 4.0), (54, 36.6, 4.6), (41, 39, 5.0), (24, 40.2, 4.8), (10, 39.4, 4.2), (5, 36, 3.8),
              (11, 34.6, 4.4), (26, 36.6, 5.4)],
        shape=[(0, 0.40), (0.07, 0.72), (0.2, 0.94), (0.4, 0.76), (0.58, 0.80), (0.78, 0.54), (0.92, 0.36), (1, 0.28)],
        thin=0.56, thick=1.25, ceiling=(29.2, 3.6), long=0.46, start=0.14, silver=0.50,
        birds=[('big', 11, 62, 0), ('big', 50, 62, 1), ('small', 35, 57, 2), ('small', 1, 58, 3)]),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        sky(im, P['sky'], P['hor'])
        mountains(im, P['line'], P['hor'], P['snow'], 3)
        F = Flats(P)
        F.hor_row = P['hor']
        F.paint(im)
        shore(im, P['hor'], 6)
        _STILL[art] = im, F, Flock(P)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    ground, flats, flock = still(art)
    im = ground.copy()
    tide(im, P, p)
    free = np.ones((N, N), bool) if art else ~((XX >= 9) & (XX <= 55) & (YY <= 28))
    flock.lay(im, p, free & (YY < P['hor'] + 2))
    for kind, x, foot, n in P['birds']:
        _, pose, dx, right = [q for q in STORIES[n] if q[0] <= p][-1]
        wader(im, (BIG if kind == 'big' else SMALL)[pose], x + dx, foot, right, flats.wet)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'flock')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('bc_flats_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=set(INK.values()))
    pk.finish(problems, code)
