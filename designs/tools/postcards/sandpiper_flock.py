"""sandpiper-flock: thousands of western sandpipers over the tidal flats of the Fraser River, in the British Columbia series.

The picture. A clear, silver-gold late afternoon in early May at low tide. Wide wet mudflats run out to the sea, with winding
channels and shallow pools that hold the colours of the sky. Far off lies a long low shore, and behind it the blue coast mountains
with snow on their tops. Over it all wheels one enormous flock: a long, thin, bending ribbon of separate birds with sky between them all
the way through. Where the birds tilt their white undersides to us the flock glitters silver; elsewhere we see their warm brown
backs. A few birds fly clear of it. Some sandpipers feed on the mud close by, and show what the birds in the flock are.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the flock lies across the sky in one long S,
silver in its middle. It streams on to the right while the ribbon slowly bends, swings and bends back into the shape of frame 0.
A slanting band of silver runs through it once from its tail to its head. The tide's thin pale edge creeps a few rows over the
flats and draws back. The near birds peck, run three steps and stop.

How the flock is drawn. Every bird is a mark of 2 or 3 px along the line of flight, on a loose lattice laid along a hand-drawn
middle line (`Flock`). Nothing is filled in under them: the flock is dense only because its birds are close. Most backs are a
fixed small step of lightness darker than the sky in their row, so a moving bird never counts as a flash.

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
    # the flock: warm grey-brown backs, dark to pale
    'bc_flats_back': pk.make_ramp(['#3C2C28', '#5E4A40', '#82695A', '#A68C7A', '#CDB8A4', '#EADCCA']),
    # and white undersides: silver (8) to white (10)
    'bc_flats_bird': pk.make_ramp(['#6E7480', '#8E96A2', '#AEB6C2', '#CCD4DC', '#E8EEF2', '#FFFFFC']),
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

def lightness(c):
    """CIE L* of a colour, 0..100."""
    c = np.asarray(c, float) / 255
    y = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])
    return 116 * np.where(y > 216 / 24389, np.cbrt(y), (24389 / 27 * y + 16) / 116) - 16


# a bird by the way it flies to the right: its pixels from its head, for a path that is level, climbs or falls
LEVEL, UP, DOWN = [(0, 0), (-1, 0)], [(0, 0), (-1, 1)], [(0, 0), (-1, -1)]
CHEVRON = [(0, 0), (-1, -1), (-1, 1)]
# the birds clear of the ribbon, seen a little from the side: wings up in a shallow V, one wing often the longer
LOOSE = [[(0, 0), (-1, -1), (1, -1)], [(0, 0), (-1, 0), (-2, -1), (1, -1)], [(0, 0), (-1, -1), (1, 0), (2, -1)]]


class Flock:
    """One flock: a long ribbon of separate birds, with sky between them everywhere. P['keys']: the ribbon's middle line from tail to
    head, by hand, at evenly spaced moments of the loop; P['long'] and P['wide']: its length and its greatest width, in pixels.
    The birds keep a loose lattice, P['gap'] apart along the line and P['lane'] across it, and all fly one pixel forward a pose;
    in a loop each comes to the place of the one `LAP` ahead of it."""

    def __init__(self, P):
        self.P = P
        self.lap = int(round(BEATS / P['gap']))          # places a bird gains in a loop
        self.gap = BEATS / self.lap

    def line(self, p):
        """The middle line at pose p, a point every quarter pixel, counted from its middle."""
        keys = np.array(self.P['keys'], float)
        n = len(keys)
        t = p / BEATS * n
        i, u = int(t) % n, ease(t - int(t))
        pts = keys[i] * (1 - u) + keys[(i + 1) % n] * u
        q = smooth_path([tuple(v) for v in pts], 600)
        length = np.hypot(*np.diff(q, axis=0).T).sum()
        return smooth_path([tuple(v) for v in pts], int(length * 4)), length

    def lay(self, im, p, free):
        P = self.P
        q, length = self.line(p)
        g = np.gradient(q, axis=0)
        for _ in range(3):
            g = (np.roll(g, 6, 0) + g + np.roll(g, -6, 0)) / 3 if len(g) > 40 else g
        g /= np.maximum(1e-6, np.hypot(*g.T))[:, None]
        half = P['long'] / 2
        band = (P['silver'] + 1.45 * p / BEATS) % 1.45 - 0.2      # the silver's place, from tail (0) to head (1)
        birds = []
        lanes = int(P['wide'] / P['lane'] / 2) + 1
        places = int(half / self.gap) + self.lap + 2
        for j in range(-lanes, lanes + 1):
            for i in range(-places, places):
                h = [float(_hash(i % self.lap, j, n)) for n in (1, 2, 3, 4)]
                s = (i + 0.5 * (j % 2) + 0.36 * (h[0] - 0.5)) * self.gap + p
                v = (j + 0.36 * (h[1] - 0.5)) * P['lane']
                u = s / P['long'] + 0.5
                if not 0 < u < 1 or abs(v) > 0.5 * P['wide'] * float(np.interp(u, *zip(*P['shape']))):
                    continue
                birds.append((s, v, u, h[2], h[3], False))
        for i, (u, v) in enumerate(P['loose']):
            birds.append(((u - 0.5) * P['long'], v, u, 0.3, i % 3, True))
        for s, v, u, tone, look, loose in birds:
            k = int(round(4 * (s + length / 2)))
            m = min(len(q) - 1, max(0, k))
            x, y = q[m] + g[m] * (k - m) / 4 + np.array([-g[m, 1], g[m, 0]]) * v
            x, y = int(round(x)), int(round(y))
            # on a slope some birds are drawn slanted and some level: all slanted alike, they weave a checkerboard
            way = 0 if abs(g[m, 1]) < 0.36 + 0.42 * tone else (1 if g[m, 1] < 0 else -1)
            if loose:
                shape = LOOSE[int(look)]
            elif way == 0 and look > 1 - P['chevrons']:
                shape = CHEVRON
            else:
                shape = {0: LEVEL, 1: UP, -1: DOWN}[way]
            d = abs((u - 0.5) * P['long'] + 0.55 * v - (band - 0.5) * P['long'])     # pixels from the middle of the silver, on a slant
            for dx, dy in shape:
                a, b = x + dx, y + dy
                if not (0 <= a < N and 0 <= b < N and free[b, a]):
                    continue
                if d < P['band']:
                    im[b, a] = colours('bc_flats_bird', np.array(9.8 if d < P['band'] - 1.5 else 8.0))
                else:
                    # a back: warm brown, always the same small distance darker than the sky behind it
                    im[b, a] = self.back[b, 1 if loose or tone < P['deep'] else 0]
        return birds

    def tones(self, ground):
        """The two browns for each row: `soft` and `strong` steps of L* darker than the sky there."""
        self.sky = ground[:, 2]
        ramp = colours('bc_flats_back', np.linspace(0, 10, 401))
        light = lightness(ramp)
        self.back = np.array([[ramp[np.argmin(np.abs(light - (lightness(c) - d)))] for d in (self.P['soft'], self.P['strong'])]
                              for c in self.sky])


# ---- the sandpipers on the mud, drawn by hand, facing left

# k crown and back, K darker wing, e eye, w white face and breast, W its shade, b bill, l legs, q the far leg
BIG = {
    'stand': ['...kkk......',
              '..kkekk.....',
              '.bbwwwkkk...',
              'b...wwkkKkk.',
              '....wwwKkKKk',
              '.....wwwwW..',
              '......l.q...',
              '......l.q...'],
    'peck': ['.......kkk..',
             '.....kkKkKkk',
             '..kkkkkKkKK.',
             '.kkekwwwwW..',
             '.kwwww.l.q..',
             '..bw...l.q..',
             '..b....l.q..',
             '.b..........'],
    'run': ['...kkk......',
            '..kkekk.....',
            '.bbwwwkkk...',
            'b...wwkkKkk.',
            '....wwwKkKKk',
            '.....wwwwW..',
            '.....l..q...',
            '....l....q..'],
    'pass': ['...kkk......',
             '..kkekk.....',
             '.bbwwwkkk...',
             'b...wwkkKkk.',
             '....wwwKkKKk',
             '.....wwwwW..',
             '......lq....',
             '......q.l...'],
}
SMALL = {
    'stand': ['..kk....', '.kekk...', 'bbwwkKk.', '...wwKKk', '...l.q..', '...l.q..'],
    'peck': ['...kkk..', '.kkkKkk.', 'kekwwW..', '.ww.l.q.', 'b...l.q.'],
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
    [(0, 'stand', 0, 0), (1, 'peck', 0, 0), (3, 'stand', 0, 0), (9, 'peck', 0, 0), (12, 'stand', 0, 0), (20, 'peck', 0, 0), (22, 'stand', 0, 0),
     (24, 'peck', 0, 0), (27, 'stand', 0, 0)],
    [(0, 'peck', 0, 0), (2, 'stand', 0, 0), (4, 'run', -2, 0), (5, 'pass', -4, 0), (6, 'run', -6, 0), (7, 'stand', -7, 0), (9, 'peck', -7, 0),
     (12, 'stand', -7, 0), (14, 'stand', -7, 1), (15, 'run', -5, 1), (16, 'pass', -3, 1), (17, 'run', -1, 1), (18, 'stand', 0, 1), (21, 'stand', 0, 0),
     (30, 'peck', 0, 0)],
    [(0, 'stand', 0, 1), (12, 'peck', 0, 1), (15, 'stand', 0, 1), (27, 'peck', 0, 1), (29, 'stand', 0, 1)],
    [(0, 'stand', 0, 0), (8, 'peck', 0, 0), (10, 'stand', 0, 0), (21, 'peck', 0, 0), (24, 'stand', 0, 0)],
]

PLAN = {
    True: dict(
        hor=37, sky=[(0, 0.5), (12, 1.1), (21, 2.2), (27, 4.2), (32, 7.0), (37, 8.8)],
        line=[(-3, 33.4, 1), (4, 34.4, 0), (12, 30.4, 1), (15, 32, 0), (18, 31, 1), (24, 33, 0), (32, 28.2, 1), (37, 31, 0), (40, 30, 1), (46, 33, 0), (52, 30.6, 1), (56, 32.6, 0), (60, 31.6, 1), (67, 34, 0)],
        snow=33.4, tide=(3.0, 3.2),
        channels=[[(66, 41.6, 0.5), (52, 43, 0.6), (38, 45, 0.8), (27, 47.6, 1.0), (24, 50.6, 1.3), (31, 54, 1.8), (34, 58.4, 2.4), (25, 67, 3.6)],
                  [(25, 48.6, 0.8), (14, 47, 0.6), (6, 45, 0.5), (-4, 44.4, 0.5)]],
        pools=[(42, 12, 24), (43, 16, 21), (45, 56, 63), (48, 46, 58), (49, 50, 63), (50, 54, 61), (55, 0, 5), (56, 0, 8), (57, 0, 4), (62, 8, 14), (63, 5, 17)],
        keys=[[(3, 22), (14, 25), (26, 20.5), (37, 12.5), (48, 8), (60, 10)], [(4, 18), (15, 23), (27, 22), (39, 15.5), (50, 9), (61, 7)],
              [(3, 14), (14, 19), (26, 22), (38, 19), (50, 12), (60, 6)], [(3, 18), (14, 21), (26, 20), (38, 15.5), (49, 11), (60, 9)]],
        long=56, wide=9, gap=2.67, lane=1.75, shape=[(0, 0.15), (0.12, 0.45), (0.35, 0.95), (0.6, 1.0), (0.8, 0.7), (0.93, 0.35), (1, 0.15)],
        silver=0.70, band=5.0, chevrons=0.25, soft=18.5, strong=26, deep=0.22,
        loose=[(-0.04, -4), (0.05, -8.5), (0.20, -7), (0.27, -11), (0.47, -10), (0.62, -8.5), (0.70, 10), (0.81, 7), (0.93, 6), (1.05, -2)],
        birds=[('big', 10, 60, 0), ('big', 48, 61, 1), ('small', 39, 51, 2), ('small', 3, 51, 3)]),
    False: dict(
        hor=46, sky=[(0, 1.0), (12, 1.4), (28, 1.9), (36, 2.8), (41, 5.0), (46, 8.8)],
        line=[(-3, 43.3, 1), (4, 44.1, 0), (12, 41.1, 1), (15, 42.3, 0), (18, 41.6, 1), (24, 43.0, 0), (32, 39.5, 1), (37, 41.6, 0), (40, 40.8, 1), (46, 43.0, 0), (50, 42.0, 1), (56, 42.7, 0), (60, 42.0, 1), (67, 43.8, 0)],
        snow=43.2, tide=(2.4, 2.4),
        channels=[[(66, 50, 0.5), (52, 51, 0.6), (38, 52.4, 0.7), (28, 54, 0.8), (25, 56, 1.0), (31, 58.4, 1.3), (33, 61, 1.8), (26, 67, 2.6)],
                  [(26, 54.8, 0.7), (14, 53.6, 0.5), (4, 52, 0.5), (-4, 51.6, 0.5)]],
        pools=[(50, 12, 22), (54, 50, 60), (55, 54, 63), (59, 0, 5), (60, 0, 7)],
        keys=[[(2, 35), (13, 38.4), (26, 37.6), (39, 34.4), (51, 34), (58.5, 28), (60, 17)], [(3, 38), (14, 38.6), (27, 35.4), (40, 34.2), (52, 36), (59, 29), (60.4, 19)],
              [(3, 36), (14, 34.6), (27, 35), (40, 37.6), (52, 37), (59, 30), (60, 20)], [(2, 33.6), (13, 35), (26, 37.6), (39, 37.4), (51, 34.6), (58.6, 28), (60.4, 18)]],
        long=62, wide=6.4, gap=2.67, lane=1.7, shape=[(0, 0.15), (0.12, 0.5), (0.35, 0.95), (0.6, 1.0), (0.8, 0.8), (0.93, 0.5), (1, 0.2)],
        silver=0.70, band=5.0, chevrons=0.2, soft=18.5, strong=28, deep=0.45,
        loose=[(-0.03, -2), (0.07, -6.4), (0.15, -4.8), (0.33, -5.2), (0.60, -5.6), (0.67, -4.6), (0.88, 5), (1.05, 1)],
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
        flock = Flock(P)
        flock.tones(im)
        _STILL[art] = im, F, flock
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
