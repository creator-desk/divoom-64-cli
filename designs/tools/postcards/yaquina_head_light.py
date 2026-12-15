"""yaquina-head-light: the tall white lighthouse at Yaquina Head at dusk, above a rock covered with murres.

The picture. Dusk on the Oregon coast: deep blue overhead, a band of rose and amber on the horizon, a violet swell. At the left the slim white tower, black
at its lantern and gallery, stands with its low white annexe on a dark basalt headland. Offshore below it lies a flat-topped sea stack whose whole top is
alive with common murres: hundreds of small upright birds, dark backs and white fronts, and a dozen nearer ones along its front edge.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the beam lies out over the sea to the right. It makes one slow
turn: it swings toward us, climbs and widens overhead, passes over the rock, is gone behind the tower, and comes back along the horizon. As its light crosses
the rock the near murres bow one after another. One murre leaves its place and flies off low over the swell; another comes in over the sea, lands in the gap
and bows. One swell breaks white along the foot of the stack and slides back.

The beam is real geometry: a level ray turning about the lantern, seen through a small camera, so that it shortens toward the horizon when it points away and
climbs out of the panel when it points at us. It lifts the sky along `or_yaquina_beam`, a paler twin of `or_dusk`, in six even levels.

The face. Plain dusk sky lies behind the clock and the date. The tower stands in the left column with its lantern below row 28, so the beam crosses only the
sea haze under the text, and fades out before it would rise. Nothing at x 10-54 above row 28 changes.

Helpers to copy: beam_at (a turning beam in perspective), sea_light (where that beam touches the water), tower, crowd (a colony on a flat rock), MURRE.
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

# Common murres by hand, facing right: slim and upright, the head dark to the throat, a straight fine bill, a white breast, a dark folded wing.
# k dark head, n brown-black wing, w white breast, b bill, f feet; n, m and o also draw the far birds
MURRE = {
    'stand': ['..kk..',
              '.kkkb.',
              '.kkw..',
              'nkkww.',
              'nnkww.',
              'nnkw..',
              '.n.f..'],
    'long': ['..kk..',
             '..kkbb',
             '.nkw..',
             'nnkww.',
             'nnkww.',
             'nnww..',
             'n..f..'],
    'tall': ['...b..',
             '.kkb..',
             '.kk...',
             'nkw...',
             'nnww..',
             'nnww..',
             'nnw...',
             '..f...'],
    'bow': ['......',
            '.nkk..',
            'nnkkk.',
            'nnwwkb',
            'nnww..',
            'n.f...'],
    'small': ['.kk.',
              '.kkb',
              'nkw.',
              'nnw.',
              '.f..'],
    'smallbow': ['....',
                 '.kk.',
                 'nkkb',
                 'nnw.',
                 '.f..'],
}
# in the air, facing right: a slim body on a slant, dark above and white below, the narrow wings swept back
FLYER = {'up': ['.nn.....',
                '..nnn...',
                '..nnnn..',
                '..kkkkkb',
                '.kkkwww.',
                '.kk.....'],
         'down': ['........',
                  '...kkkkb',
                  '.kkkkww.',
                  'kknnnw..',
                  '..nnn...',
                  '..n.....']}
INK = dict(k='#14102C', w='#FFF6EC', b='#14102C', f='#3A3050', n='#30264E', m='#DCCEDC', o='#A89CC0')


def crowd(P):
    """The far part of the colony: [(column, foot row, size, look, when it shuffles or None)], far birds first. They stand in close ranks over the stack's top,
    larger toward us, with bare rock round each of the near birds."""
    rnd = np.random.RandomState(P['seed'])
    out, row, rank = [], 0.0, 0
    near = [(x, y, 5 if kind.startswith('small') else 7) for x, y, kind, _ in P['near'] + [(*P['gap'], 'stand', 1)]]
    while row <= 12:
        big = row > 4.6
        x = P['stack_x'] + 0.6 + 1.1 * (rank % 2) + rnd.uniform(0, 0.7)
        while x < N + 1:
            y = float(curve(P['back'], x)) + row + rnd.uniform(-0.8, 0.8)
            clear = all(not (a - 2.4 <= x <= a + 3.6 and b - h + 1 < y < b + 3.4) for a, b, h in near)
            clear = clear and all(abs(a - round(x)) >= 1 or abs(b - y) >= 3.6 for a, b, *_ in out)      # no two make one dark post
            if clear and y < float(curve(P['front'], x)) - 1.5 and rnd.uniform() > (0.08 if row else 0.3):
                out.append((int(round(x)), int(round(y)), int(big), rnd.randint(5), rnd.randint(BEATS) if rnd.uniform() < 0.12 else None))
            x += rnd.uniform(1.4, 2.1) + 0.4 * big
        row += 1.7 + 0.7 * big
        rank += 1
    return sorted(out, key=lambda b: (b[1], b[0]))


# a far bird by its size, dark head over a white front or a plain dark back
FAR = {0: (['n', 'm'], ['n', 'm'], ['n', 'n'], ['n', 'm'], ['n', 'o']),
       1: (['n.', 'nm', 'nm'], ['.n', 'mn', 'mn'], ['n', 'n', 'n'], ['n.', 'nm', 'no'], ['.n', 'mn', 'on'])}


def lay_crowd(im, P, p):
    for x, y, size, look, when in CROWD[P['key']]:
        if when is not None and (p - when) % BEATS < 14:
            x += 1
        figure(im, FAR[size][look], x, y, INK)


# ---- the scene

PLAN = {
    True: dict(key='art', up=True, surge=2.2, start=47, lamp=(12, 7.5), hor=28, focus=50, middle=33, deep=0.16, wide=0.15,
               sky=[(0, 0.8), (8, 2.0), (15, 3.4), (20, 5.2), (24, 7.0), (28, 8.6)],
               tower=(12, 2, 36, 4), annexe=(17, 23, 36),
               turf=[(-1, 35.6), (8, 36.4), (16, 36.6), (22, 37), (25, 38.4), (28, 41)],
               faces=[dict(pts=[(-1, 36), (9, 37), (11, 64), (-1, 64)], step=2.6, lean=0.25, seed=1), dict(pts=[(8, 37), (17, 37), (19, 64), (10, 64)], step=1.3, lean=-0.2, seed=2),
                      dict(pts=[(16, 37), (23, 37), (24, 64), (18, 64)], step=3.2, lean=0.3, seed=3), dict(pts=[(22, 37), (29, 39), (31, 64), (23, 64)], step=4.6, lean=0.3, seed=4)],
               head_foot=[(-1, 51), (8, 50), (14, 48.4), (21, 46.6), (28, 44.4)],
               stack_x=21, back=[(21, 51), (24, 47), (29, 44), (37, 42), (46, 40.4), (55, 41), (65, 39.4)],
               front=[(21, 52), (26, 55.6), (33, 57), (43, 56.4), (53, 57.6), (65, 57)],
               foot=[(20, 57), (26, 60), (34, 61.6), (45, 61.2), (55, 62.2), (65, 61.6)],
               seed=6,
               near=[(31, 49, 'small', 1), (45, 48, 'small', 0), (57, 49, 'small', 1),
                     (34, 57, 'long', 1), (41, 57, 'stand', 1), (48, 57, 'tall', 0), (54, 57, 'long', 0), (60, 57, 'stand', 0)],
               gap=(27, 55), lane=31),
    False: dict(key='face', up=False, surge=1.5, start=47, lamp=(5, 30.5), hor=41, focus=50, middle=33, deep=0.16, wide=0.15,
                sky=[(0, 0.8), (12, 1.8), (26, 3.0), (31, 4.4), (36, 6.6), (41, 8.6)],
                tower=(5, 25, 52, 4), annexe=(10, 15, 52),
                turf=[(-1, 51.6), (8, 52.4), (14, 52.8), (18, 54), (21, 56.6)],
                faces=[dict(pts=[(-1, 52), (9, 53), (11, 64), (-1, 64)], step=2.6, lean=0.25, seed=1), dict(pts=[(8, 53), (15, 53), (17, 64), (10, 64)], step=1.3, lean=-0.2, seed=2),
                       dict(pts=[(14, 53), (23, 56), (24, 64), (16, 64)], step=4.2, lean=0.3, seed=3)],
                head_foot=[(-1, 62.4), (8, 61.6), (14, 60.4), (21, 58.4)],
                stack_x=21, back=[(21, 56), (24, 53), (29, 50.4), (37, 48.4), (46, 46.8), (55, 47), (65, 45.6)],
                front=[(21, 57), (26, 59.8), (33, 60.8), (43, 60.2), (53, 61), (65, 60.6)],
                foot=[(20, 60.4), (26, 62), (34, 62.8), (45, 62.4), (55, 63), (65, 62.6)],
                seed=14,
                near=[(31, 54, 'small', 1), (45, 53, 'small', 0), (57, 54, 'small', 1),
                      (34, 61, 'long', 1), (41, 60, 'stand', 1), (48, 60, 'tall', 0), (54, 61, 'long', 0), (60, 61, 'stand', 0)],
                gap=(27, 60), lane=40),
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
    back, front, foot = (curve(P[q], XX) for q in ('back', 'front', 'foot'))
    here = XX >= P['stack_x']
    side = here & (YY >= np.round(front)) & (YY <= np.round(foot))
    u = XX + 0.5 * (YY - front) + 1.4 * (vn(XX, YY, 4, 41) - 0.5)
    slab = np.floor(u / 3.8)
    t = (YY - front) / np.maximum(1, foot - front)
    C.put(side, 'or_basalt', whole(np.clip(2.6 + 2.6 * (_hash(slab, np.floor(t * 1.8 + _hash(slab, 2, 5)), 9) - 0.5) - 1.0 * t, 0.3, 6), 2))
    top = here & (YY >= np.round(back)) & (YY < np.round(front))
    v = (YY - back) / np.maximum(1, front - back)
    C.put(top, 'or_yaquina_guano', whole(np.clip(4.2 + 0.7 * v + 0.8 * (vn(XX * 0.5, YY, 2.2, 43) - 0.5), 1, 8), 2))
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


def murre(im, kind, x, foot, left):
    rows = MURRE[kind]
    figure(im, rows, x - (len(rows[0]) - 3 if left else 1), foot, INK, flip=bool(left))


BOW = 9                                # the pose the beam's light reaches the near birds


def life(im, P, p):
    """The near birds at pose p, and the two that change places."""
    gx, gy = P['gap']
    for i, (x, foot, kind, left) in enumerate(P['near']):
        when = (BOW + i * 3 % 8) % BEATS
        low = (p - when) % BEATS < 3
        pose = {'small': 'smallbow'}.get(kind, 'bow') if low else kind
        murre(im, pose, x, foot, left)
    if p < 9 or p >= 26:                                   # at home, turned to the water; it stretches up before it goes, the new one bows when it has landed
        murre(im, 'bow' if p in (26, 27) else 'tall' if p in (7, 8) else 'stand', gx, gy, 1)
    for q, out in ((p - 9, True), (25 - p, False)):        # one goes up from its place and off to the right; the other comes in the same way
        if 0 <= q < 9 and (out or p >= 17):
            x = gx - 2 + [1, 4, 9, 14, 19, 24, 29, 34, 39][q]
            y = round(P['lane'] + (gy - 4 - P['lane']) * [0.8, 0.5, 0.25, 0.1, 0, 0, 0, 0, 0][q]) - (0 if out else 2) + (q == 6) - (q == 7)
            figure(im, FLYER['up' if q % 2 == 0 else 'down'], x, y + 2, INK, flip=not out)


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
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=set(INK.values()))
    pk.finish(problems, code)
