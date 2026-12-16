"""yaquina-head-light: the tall white lighthouse at Yaquina Head at dusk, above a rock covered with murres.

The picture. Dusk on the Oregon coast: deep blue overhead, a band of rose and amber on the horizon, a violet swell. At the left the slim white tower, black
at its lantern and gallery, stands with its low white annexe on a dark basalt headland. Offshore below it lies a sea stack crowded with common murres: five
near ones stand along its crest as slim outlines against the bright sea, and small companies of far ones fill the ledges below.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the beam lies out over the sea to the right. It makes one slow
turn: it swings toward us, climbs and widens overhead, passes over the rock, is gone behind the tower, and comes back along the horizon. As its light crosses
the rock the near murres nod one after another, and the one that was bowing looks up. One murre leaves its place and flies off over the sea; another comes in
the same way, lands in the gap and nods. One swell breaks white along the foot of the stack and slides back.

The beam is real geometry: a level ray turning about the lantern, seen through a small camera, so that it shortens toward the horizon when it points away and
climbs out of the panel when it points at us. It lifts the sky along `or_yaquina_beam`, a paler twin of `or_dusk`, in six even levels.

The face. Plain dusk sky lies behind the clock and the date. The tower stands in the left column with its lantern below row 28, so the beam crosses only the
sea haze under the text, and fades out before it would rise. Nothing at x 10-54 above row 28 changes.

Helpers to copy: beam_at (a turning beam in perspective), sea_light (where that beam touches the water), tower, crowd (a colony on its ledges),
MURRE, FLYER.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'yaquina-head-light'
FRAMES, SPEED = 48, 200
META = {"title": "Yaquina Head", "category": "nature",
        "description": "The tall white lighthouse at Yaquina Head turns its beam over the sea at dusk, above a rock covered with thousands of "
                       "murres. #oregon #lighthouse #pixelart"}
TEXT = ('#D8F8E6', '#FFC4A4')         # the series' dusk and night pair, light on dark: glacier mint and peach

# The series' ramps used here, then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # dusk and night sky: night blue (0-2), lake blue (3-4), violet (5), dusty rose (6-7), amber (8), pale gold (9-10)
    'or_dusk': pk.make_ramp(['#0A1236', '#143060', '#2E5692', '#706EAE', '#C47A98', '#F49C68', '#FFD88C']),
    # basalt and dark wet rock: blue-violet shade (0-2), slate (3-4), warm grey (5-6), lit brown (7-8), gold (9-10)
    'or_basalt': pk.make_ramp(['#1A1C40', '#33355E', '#565470', '#8A7674', '#C69E76', '#F8D290']),
    # lamp and window light: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'or_lamp': pk.make_ramp(['#30183C', '#6C2C4A', '#B4503E', '#EE8E3A', '#FFCA5E', '#FFF4C4']),
    # snow and glacier: blue shade (0-2), ice blue (3-5), lilac-white (6), rose cream (7-8), cream (9-10)
    'or_snow': pk.make_ramp(['#4860A8', '#7896D0', '#AAC6E8', '#DCDEEE', '#FEE4CA', '#FFF8E2']),
    # the same dusk sky with the beam's light in it, step for step
    'or_yaquina_beam': pk.make_ramp(['#28406E', '#3E6A9C', '#6C98C2', '#A6A6D2', '#E6B0B4', '#FFCC9A', '#FFF0C0']),
    # the evening swell: indigo (0-2), violet (3-5), mauve (6-7), rose shine (8-10)
    'or_yaquina_sea': pk.make_ramp(['#141A4A', '#2A3272', '#4A4C96', '#7C6CAE', '#C08CAE', '#F8BC9E']),
    # the stack's whitewashed top: violet shade (0-3), lilac (4-6), rose cream (7-10)
    'or_yaquina_guano': pk.make_ramp(['#2C2850', '#524C7C', '#8078A2', '#AEA2BC', '#DCC4C4', '#FFE8D4']),
    # turf on the headland at dusk: blue-green dark (0-3), olive (4-6), warm rim (7-10)
    'or_yaquina_turf': pk.make_ramp(['#12203E', '#1E3A4A', '#34544C', '#5E6C50', '#A08458', '#E8B072']),
})
FINE = ('or_dusk', 'or_yaquina_beam')          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, warm=None, clouds=(), ramp='or_sky'):
    """The sky: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if warm:
        x, y, r, up = warm
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.2 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def wall(T, faces, ramp='or_basalt', light=0.0):
    """A cliff of big flat faces, far ones first: dict(pts=corners (x, row), step, lean=columns its joints drift a row,
    fade=steps it loses to its foot, grain=how unlike its slabs are, slab=their width, seed). Each face breaks into long leaning
    slabs of one tone each, with slanting breaks at unlike heights: short or level ones would read as masonry."""
    for i, f in enumerate(faces):
        on = poly(f['pts'])
        rows = [r for _, r in f['pts']]
        y = YY - min(rows)
        seed, wide = f.get('seed', i) * 3 + 11, f.get('slab', 3.4)
        u = (XX - f.get('lean', 0.0) * y) / wide + 0.5 * (vn(XX, YY, 6.0, seed) - 0.5)
        c = np.floor(u)
        v = y + 0.9 * (u - c) * wide * np.where(_hash(c, 2, seed) > 0.5, 1, -1) + 30 * _hash(c, 1, seed)
        long = 8 + 9 * _hash(c, 3, seed)
        n = np.floor(v / long)
        s = f['step'] + light - f.get('fade', 0.6) * np.clip(y / max(1, f.get('deep', 34)), 0, 1.2)
        s = s + f.get('grain', 1.0) * (2.6 * (_hash(c, n, seed + 1) - 0.5) + 0.9 * (v - n * long < 1) * (_hash(c, n, seed + 2) > 0.4))
        T.put(on, ramp, whole(np.clip(s, 0, 10), 2))


def figure(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the light

def swing(p, start):
    """The way the beam points at pose p, in radians: 0 straight out to sea, a quarter turn to the right, a half turn toward us. One turn a loop."""
    return 2 * math.pi * (start / 360 + p / BEATS)


def beam_at(P, p):
    """How much of the beam each pixel of the sky shows at pose p, 0..1 in sixths. P: lamp (column, row), the horizon (hor), the camera (focus, middle), the
    beam's half width in radians (wide), and up: the beam may rise above its lamp (the art version only)."""
    a = swing(p, P['start'])
    lx, ly = P['lamp']
    c, s = math.cos(a), math.sin(a)
    dx, dy = c * (P['middle'] - lx) + P['focus'] * s, c * (P['hor'] - ly)
    long = math.hypot(dx, dy) / max(1e-6, c) if c > 0.02 else 1e6       # pointing away, it shortens toward its vanishing point on the horizon
    near = max(0.0, -c)                                                # 1 when it points at us: wider and thinner
    half = P['wide'] * (1 + 1.6 * near)
    x, y = XX - lx, YY - ly
    far = np.hypot(x, y)
    off = np.abs((np.arctan2(y, x) - math.atan2(dy, dx) + math.pi) % (2 * math.pi) - math.pi)
    q = ease((half - off) / (0.75 * half)) * (1 - 0.45 * np.clip(far / 70, 0, 1)) * (1 - 0.5 * near)
    q = q * ease((1.02 - far / long) / 0.25)
    if not P['up']:                                                    # on the face it fades before it would climb to the date
        q = q * ease((66 - abs(math.degrees(math.atan2(s, c)))) / 24) * np.where(XX >= 10, ease((YY - 27.4) / 2.6), 1)
    return np.round(np.clip(1.15 * q, 0, 1) * 6) / 6


def sea_light(P, p):
    """The faint light the beam lays on the sea and the rock at pose p, 0..1 in halves: each pixel is carried back to its place on the water."""
    a = swing(p, P['start'])
    z = 1 / np.maximum(0.35, YY - P['hor'] + 0.5)
    X, Z = (XX - P['middle']) * z / P['focus'], z
    X0, Z0 = (P['lamp'][0] - P['middle']) * P['deep'] / P['focus'], P['deep']
    way = np.arctan2(X - X0, Z - Z0)
    off = np.abs((way - a + math.pi) % (2 * math.pi) - math.pi)
    return np.round(ease((0.50 - off) / 0.4) * 2) / 2 * (YY >= P['hor'])


# ---- the headland and its tower

def tower(T, x, top, foot, lamp_rows=4):
    """The tall slim tower, x its middle column: a white shaft that tapers in straight lines, blue on the left and lit by the afterglow on the right, under a
    black gallery two rows deep, a black lantern with one clear pane of light and a small dome."""
    g = top + 3 + lamp_rows                                # the gallery's first row
    for y in range(g + 2, foot + 1):
        t = (y - g - 2) / (foot - g - 2)
        left, right = x - 2 - (t > 0.62), x + 2 + (t > 0.30)
        for q in range(left, right + 1):
            T.dot(q, y, 'or_snow', 2.6 if q < x - 1 else 4.4 if q == x - 1 else 8.8 if q >= x + 2 else 7.2)
    for q in range(x - 2, x + 3):                          # the shadow under the gallery
        T.dot(q, g + 2, 'or_snow', 1.6 if q < x + 1 else 3.4)
    for q in range(x - 3, x + 4):
        T.dot(q, g, 'or_basalt', 2.6 if q < x + 2 else 5.4)
        if abs(q - x) < 4:
            T.dot(q, g + 1, 'or_basalt', 0.4)
    for y in range(top + 3, g):
        for q in range(x - 2, x + 3):
            T.dot(q, y, 'or_basalt', 0.6)
    for q in range(x - 2, x + 3):                          # the dome, a vent off its middle
        T.dot(q, top + 2, 'or_basalt', 1.0 if q < x + 2 else 4.6)
    for q in range(x - 1, x + 2):
        T.dot(q, top + 1, 'or_basalt', 1.4 if q < x + 1 else 5.0)
    T.dot(x, top, 'or_basalt', 2.0)
    for y in (g + 7, g + 15):                              # two small windows, out of line
        T.dot(x + (1 if y == g + 7 else 0), y, 'or_basalt', 1.6)
        T.dot(x + (1 if y == g + 7 else 0), y + 1, 'or_basalt', 2.4)


def annexe(T, x0, x1, foot):
    """The low white oil house beside the tower: one long roof and a plain wall."""
    for q in range(x0, x1 + 1):
        T.dot(q, foot - 4, 'or_basalt', 2.6 if q < x1 else 5)
        T.dot(q, foot - 3, 'or_basalt', 1.2)
        for y in range(foot - 2, foot + 1):
            T.dot(q, y, 'or_snow', 5.4 if q < x1 - 1 else 8.2)
    T.dot(x0 + 2, foot - 1, 'or_lamp', 7.4)


# ---- the murres

# The near murres by hand, facing right, made to read as one-colour outlines against the sea: a slim body leaning a little forward, a neck of 1 px, a small
# head, a straight bill and a short tail behind. The white runs down the front edge only. k head and back, w white breast, b bill, f feet
MURRE = {
    'stand': ['..kk..',
              '..kkbb',
              '..k...',
              '.kkw..',
              '.kkw..',
              '.kkw..',
              'kkkw..',
              'kkw...',
              'k..f..'],
    'stretch': ['....b.',
                '...b..',
                '..kk..',
                '..k...',
                '..k...',
                '.kkw..',
                '.kkw..',
                'kkkw..',
                'kkw...',
                'k..f..'],
    'nod': ['..kk..',
            '.kkkb.',
            '.kk..b',
            '.kkw..',
            '.kkw..',
            'kkkw..',
            'kkw...',
            'k..f..'],
    'bow': ['...kk..',
            '..kkkbb',
            '.kkkw..',
            '.kkw...',
            'kkkw...',
            'kkw....',
            'k..f...'],
}
# in the air, facing right: a slim level body with the neck stretched out, a white line below it, and two narrow pointed wings on one slant
FLYER = {'up': ['nn........',
                '.nnn......',
                '...nn.kkbb',
                '..kkkkkww.',
                'kkkwwww...',
                '.....nn...',
                '....n.....',
                '..........'],
         'down': ['..........',
                  '.....n....',
                  '.....nkkbb',
                  '..kkkkkww.',
                  'kkkwnnw...',
                  '....nn....',
                  '...nn.....',
                  '...n......']}
INK = dict(k='#14102C', w='#FFF6EC', b='#14102C', f='#4A3E62', n='#33284C')
# the crowd: one upright stroke to a bird with a pale pixel at its breast: (its dark, its breast) by rank, from the back to the front
STROKES = [('#463B62', '#B8AECA'), ('#382E54', '#CEC4D8'), ('#30274A', '#E0D6E0')]
GAPS = ((2, 2, 3, 2), (3, 2, 3), (3, 4, 3))                     # the columns from one bird to the next, by rank
# the ledges by hand, no two in line: (from column, to column, how far down the stack's top at each end, rank)
LEDGES = [(25, 32, 0.36, 0.24, 0), (36, 47, 0.22, 0.32, 0), (51, 64, 0.34, 0.20, 0), (23, 29, 0.66, 0.56, 1), (33, 42, 0.52, 0.62, 1), (46, 54, 0.68, 0.56, 1),
          (58, 64, 0.50, 0.58, 1), (28, 36, 0.97, 0.88, 2), (40, 49, 0.90, 0.99, 2), (53, 62, 0.97, 0.86, 2)]


def crest(P, x):
    """The stack's top edge: a broken shoulder at its left, then nearly flat."""
    return np.interp(x, *zip(*P['back']))


def ledge(P, x, L):
    """The row of a ledge at column x: a slanting line between its two ends, measured from the stack's crest to its front rim."""
    x0, x1, a0, a1, _ = L
    top, front = 0.35 * crest(P, x) + 0.65 * P['level'], curve(P['front'], x)
    return top + (a0 + (a1 - a0) * (x - x0) / (x1 - x0)) * (front - top)


def crowd(P):
    """The far colony: [(column, foot row, rank, side of its breast: 1 right, -1 left or 0 for a back, when it turns or None)]. One small company stands on each
    ledge, closest together at the back, and no two birds touch."""
    rnd = np.random.RandomState(P['seed'])
    out = []
    for L in LEDGES:
        x, rank, side = L[0] + rnd.randint(2), L[4], rnd.choice([-1, 1])
        while x <= min(L[1], N - 1):
            look = side if rnd.uniform() < (0.35, 0.8, 0.85)[rank] else 0
            out.append((x, int(round(float(ledge(P, x, L)))), rank, look, rnd.randint(BEATS) if rnd.uniform() < 0.10 else None))
            x += GAPS[rank][rnd.randint(len(GAPS[rank]))]
    return out


def lay_crowd(im, P, p):
    tall = (2, 3, 3)
    dark = {(x, y - j) for x, y, rank, _, _ in CROWD[P['key']] for j in range(tall[rank])}
    for x, y, rank, side, when in CROWD[P['key']]:
        for j in range(tall[rank]):
            im[y - j, x] = rgb(STROKES[rank][0])
        if when is not None and (p - when) % BEATS < 14:
            side = 0 if side else 1
        q = x + side, y - (tall[rank] == 3)
        if side and 0 <= q[0] < N and q not in dark and (q[0] + side, q[1]) not in dark:
            im[q[1], q[0]] = rgb(STROKES[rank][1])


# ---- the scene

PLAN = {
    True: dict(key='art', up=True, surge=2.2, start=47, lamp=(12, 7.5), hor=28, focus=50, middle=33, deep=0.16, wide=0.15,
               sky=[(0, 0.8), (8, 2.0), (15, 3.4), (20, 5.2), (24, 7.0), (28, 8.6)],
               tower=(12, 2, 36, 4), annexe=(17, 23, 36),
               turf=[(-1, 35.6), (8, 36.4), (16, 36.6), (22, 37), (25, 38.4), (28, 41)],
               faces=[dict(pts=[(-1, 36), (9, 37), (11, 64), (-1, 64)], step=2.6, lean=0.25, seed=1), dict(pts=[(8, 37), (17, 37), (19, 64), (10, 64)], step=1.3, lean=-0.2, seed=2),
                      dict(pts=[(16, 37), (23, 37), (24, 64), (18, 64)], step=3.2, lean=0.3, seed=3), dict(pts=[(22, 37), (29, 39), (31, 64), (23, 64)], step=4.6, lean=0.3, seed=4)],
               head_foot=[(-1, 51), (8, 50), (14, 48.4), (21, 46.6), (28, 44.4)],
               stack_x=21, back=[(21, 51), (22, 48.6), (24, 46.4), (26, 44.6), (28, 43.2), (33.4, 43), (35, 42), (40, 41.6), (49.4, 42.2), (50.6, 43.4), (55.6, 43.2), (57, 42), (65, 41.4)],
               front=[(21, 52), (26, 55.6), (33, 57), (43, 56.4), (53, 57.6), (65, 57)],
               foot=[(20, 57), (26, 60), (34, 61.6), (45, 61.2), (55, 62.2), (65, 61.6)],
               level=42.2, seed=26,
               near=[(36, 'stand', 0), (44, 'stand', 1), (51, 'stretch', 0), (57, 'bow', 0)],
               gap=28, lane=22),
    False: dict(key='face', up=False, surge=1.5, start=47, lamp=(5, 30.5), hor=41, focus=50, middle=33, deep=0.16, wide=0.15,
                sky=[(0, 0.8), (12, 1.8), (26, 3.0), (31, 4.4), (36, 6.6), (41, 8.6)],
                tower=(5, 25, 52, 4), annexe=(10, 15, 52),
                turf=[(-1, 51.6), (8, 52.4), (14, 52.8), (18, 54), (21, 56.6)],
                faces=[dict(pts=[(-1, 52), (9, 53), (11, 64), (-1, 64)], step=2.6, lean=0.25, seed=1), dict(pts=[(8, 53), (15, 53), (17, 64), (10, 64)], step=1.3, lean=-0.2, seed=2),
                       dict(pts=[(14, 53), (23, 56), (24, 64), (16, 64)], step=4.2, lean=0.3, seed=3)],
                head_foot=[(-1, 62.4), (8, 61.6), (14, 60.4), (21, 58.4)],
                stack_x=21, back=[(21, 56), (22, 54.6), (24, 52.4), (26, 50.6), (28, 49.2), (33.4, 49), (35, 48), (40, 47.6), (49.4, 48.2), (50.6, 49.4), (55.6, 49.2), (57, 48), (65, 47.4)],
                front=[(21, 57), (26, 59.8), (33, 60.8), (43, 60.2), (53, 61), (65, 60.6)],
                foot=[(20, 60.4), (26, 62), (34, 62.8), (45, 62.4), (55, 63), (65, 62.6)],
                level=48.2, seed=15,
                near=[(36, 'stand', 0), (44, 'stand', 1), (51, 'stretch', 0), (57, 'bow', 0)],
                gap=28, lane=29),
}
CROWD = {P['key']: crowd(P) for P in PLAN.values()}
_STILL = {}


def swell_at(P, p):
    """The steps the long swell adds to the sea at pose p: soft level bands that move one place toward us in a loop."""
    d = np.maximum(0, YY - P['hor'])
    place = 5.2 * np.log1p(d / 3.0) + 0.9 * (vn(XX, 0 * XX, 11, 3) - 0.5) - 0.012 * XX
    return 0.75 * np.sin(2 * math.pi * (place - p / BEATS)) * np.clip(d / 4, 0, 1)


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, S, B, C = Tones(), Tones(), Tones(), Tones()
    sky(A, P['sky'], ramp='or_dusk')
    d = YY - P['hor']
    bar = vn(XX * np.clip(0.26 - 0.004 * d, 0.12, 1), YY, 1.1, 21) - 0.5
    S.put(d >= 0, 'or_yaquina_sea', np.clip(np.interp(d, [0, 2, 6, 14, 30], [8.4, 7.0, 5.2, 3.8, 2.6]) + (0.8 + 0.04 * d) * bar, 0.5, 9.5))
    # the headland
    rim = curve(P['turf'], XX)
    end = P['turf'][-1][0]
    low = np.interp(XX, *zip(*P['head_foot']))
    wall(B, P['faces'])
    B.step[(YY > low)] = -1
    B.name[(YY > low)] = -1
    e = YY - np.round(rim)
    turf = (e >= 0) & (e < 2.4 + 2.2 * vn(XX, 0 * XX, 2.2, 31)) & (XX <= end)
    B.put(turf, 'or_yaquina_turf', whole(np.clip(4.6 - 1.2 * e + 1.2 * (vn(XX, YY, 1.6, 33) - 0.5) + 1.6 * (e < 1) * np.clip(XX / 20, 0, 1), 0.6, 8), 2))
    B.put((e < 0), 'or_basalt', -1)
    B.step[e < 0] = -1
    B.name[e < 0] = -1
    annexe(B, *P['annexe'])
    tower(B, *P['tower'])
    # the stack
    back, front, foot = crest(P, XX), curve(P['front'], XX), curve(P['foot'], XX)
    here = XX >= P['stack_x']
    side = here & (YY >= np.round(front)) & (YY <= np.round(foot))
    u = XX + 0.5 * (YY - front) + 1.4 * (vn(XX, YY, 4, 41) - 0.5)
    slab = np.floor(u / 3.8)
    t = (YY - front) / np.maximum(1, foot - front)
    C.put(side, 'or_basalt', whole(np.clip(2.6 + 2.6 * (_hash(slab, np.floor(t * 1.8 + _hash(slab, 2, 5)), 9) - 0.5) - 1.0 * t, 0.3, 6), 2))
    top = here & (YY >= np.round(back)) & (YY < np.round(front))
    v = (YY - back) / np.maximum(1, front - back)
    slab = np.floor((XX + 0.7 * (YY - back) + 2.0 * (vn(XX, YY, 4, 47) - 0.5)) / 5.2)
    C.put(top, 'or_yaquina_guano', whole(3.3 + 1.5 * (_hash(slab, np.floor(v * 2.2 + _hash(slab, 4, 6)), 13) - 0.5), 2))
    for L in LEDGES:                                       # each ledge: a pale lip at its birds' feet with a ragged end, shade under its middle
        row = np.round(ledge(P, XX, L))
        C.put(top & (YY == row + 1) & (XX >= L[0] - 1) & (XX <= L[1] + 1), 'or_yaquina_guano', whole(4.6 + 1.0 * vn(XX, 9 * L[0] + 0 * XX, 3.0, 59), 2))
        C.put(top & (YY == row + 2) & (XX >= L[0] + 1) & (XX <= L[1] - 2), 'or_yaquina_guano', 2.6)
    C.put(top & (YY == np.round(back)), 'or_yaquina_guano', whole(4.8 + 1.4 * vn(XX, 0 * XX, 4.0, 63), 2))
    C.put(top & (YY >= np.round(front) - 1), 'or_yaquina_guano', 6.6)
    _STILL[art] = A, S, B, C, low, foot
    return _STILL[art]


def bump(p, at, wide):
    """0 but for one smooth rise and fall of `wide` poses that starts at pose `at`."""
    q = ((p - at) % BEATS) / wide
    return math.sin(math.pi * q) ** 2 if q < 1 else 0.0


SURGE = 12                             # the pose the swell reaches the rock


def foam(im, P, p, foot, x0, x1, seed, big):
    """White water along a rock's foot: a thin broken edge all the time, and once a loop the swell climbs the rock, spreads and slides back."""
    for x in range(max(0, x0), min(N, x1)):
        f = int(round(float(foot[0, x])))
        s = bump(p, SURGE + 0.07 * (x - x0), 15)
        n = float(vn(x, 0, 3.0, seed))
        up = int(round(big * s * (0.4 + 1.2 * n)))
        down = int(round(0.4 + 0.8 * n + big * 0.9 * s * (1.3 - n)))
        for j in range(-up, down + 1):
            y = f + 1 + j
            if 0 <= y < N:
                lace = float(vn(x, y, 1.7, seed + 2))
                if 0 < j < down and lace < 0.34:                 # dark water shows through the sheet
                    continue
                im[y, x] = colours('or_snow', np.array(6.6 if j <= 0 else 5.6 if j < down else 3.6))


def murre(im, P, kind, x, left):
    """One near bird; x: the first column of its six, so that its body keeps its place in every pose."""
    rows = MURRE[kind]
    foot = int(round(float(crest(P, x + (4 if left else 1)))))
    figure(im, rows, x - (len(rows[0]) - 6 if left else 0), foot, INK, flip=bool(left))


NOD = 9                                # the pose the beam's light reaches the near birds


def life(im, P, p):
    """The near birds on the crest at pose p, and the two that change places."""
    for i, (x, kind, left) in enumerate(P['near']):
        lit = (p - NOD - 2 * i) % BEATS < 4
        murre(im, P, {'bow': 'stand'}.get(kind, 'nod') if lit else kind, x, left)       # as the light passes the others nod, and the bowing one looks up
    if p < 9 or p >= 26:                                   # at home; it stretches up before it goes, the new one nods when it has landed
        murre(im, P, 'nod' if p in (27, 28) else 'stretch' if p in (7, 8) else 'stand', P['gap'], 1)
    for q, out in ((p - 9, True), (25 - p, False)):        # one goes up from its place and off to the right; the other comes in the same way
        if 0 <= q < 9 and (out or p >= 17):
            x = P['gap'] - 4 + [0, 5, 10, 15, 20, 25, 30, 35, 40][q]
            y = P['lane'] + [5, 2, 1, 0, 0, 1, 1, 0, 0][q]
            figure(im, FLYER['up' if q % 2 == 0 else 'down'], x, y + 7, INK, flip=not out)


def frame_at(p, art):
    P = PLAN[art]
    A, S, B, C, low, foot = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    ray = beam_at(P, p)[..., None]
    glow = sea_light(P, p)
    S.lay(im, whole(swell_at(P, p) + 0.9 * glow, 2))
    paler = colours('or_yaquina_beam', A.step)
    above = (YY < P['hor'])[..., None]
    im = np.where(above, im * (1 - ray) + paler * ray, im * (1 - 0.3 * ray) + np.array(rgb('#E8C4D0')) * 0.3 * ray)
    B.lay(im)
    lamp(im, P, p)
    foam(im, P, p, low[:1] if low.ndim == 2 else low, -1, P['head_foot'][-1][0], 5, 1.2)
    C.lay(im, 0.8 * glow)
    foam(im, P, p, foot, P['stack_x'], N, 8, P['surge'])
    lay_crowd(im, P, p)
    life(im, P, p)
    return im


def lamp(im, P, p):
    """The lantern's light: a clear pane that is brightest as the beam comes round toward us, with a soft glow on the sky beside it."""
    x, y = int(P['lamp'][0]), int(P['lamp'][1])
    near = max(0.0, -math.cos(swing(p, P['start'])))
    for j in (-1, 0, 1):
        for i in (-1, 0, 1):
            im[y + j, x + i] = colours('or_lamp', np.array(round(2 * (7.6 + 1.4 * near + 0.8 * (i == 0) - 1.2 * (j == -1))) / 2))


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'dusk')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('or_dusk', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=set(INK.values()) | {c for pair in STROKES for c in pair})
    pk.finish(problems, code)
