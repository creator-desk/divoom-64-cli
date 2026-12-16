"""gloss-mountains: the Gloss Mountains of Oklahoma at sunset, for the Oklahoma series.

The picture. One big flat-topped mesa of red shale fills the right side and runs off the panel: a hard pale cap of gypsum on top, steep slopes below it that rain has cut into fluted
gullies, and level bands of pale blue-green and white gypsum across them. Its left flank glows red-orange in the low sun and its folds sink into wine and violet. A small cone with a
scrap of the same cap stands farther off. Green prairie with a few dark cedars runs away to a level horizon under a lilac and peach sky.

What makes the place itself. Selenite crystal lies over the red slopes. It shows as small clusters of pale glints, each of which swells and fades once a loop.

The trail. Pale steps with a low wooden rail climb the sunny flank in five unlike legs to a gap in the cap, with one small walker on them.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A turkey vulture rides one slow circle on raised wings, tilting as it turns. The light on the crystal travels
up the slope in one slow wave. The walker climbs a few steps, stops to look out over the plain and goes back down.

The face. The mesa lies below and beside the clock, and plain sky lies behind the text. Nothing at x 10-54 above row 28 changes.

The ramps, the text pair and the small helpers are copied from the series' opener, tallgrass_bison.py. Added here: ok_gloss_gypsum (the cap, the bands and the steps),
ok_gloss_rock (the shale in the last sun, redder at its lit end than ok_earth) and ok_gloss_glint (crystal, from the rock's own red to cool white). Helpers: mesa (a hand-laid slope
with folds), trail (steps and rail), butte, glints, vulture, walker.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'gloss-mountains'
FRAMES, SPEED = 48, 200
META = {"title": "Gloss Mountains", "category": "nature",
        "description": "The red mesas of the Gloss Mountains in Oklahoma glitter with crystal at sunset, a trail of steps climbing one side, a turkey "
                       "vulture circling. #oklahoma #mesa #pixelart"}
# the series' day and sunset pair, dark on pale: a prairie-green clock and an oxblood date
TEXT = ('#0B3A22', '#6A0E1C')

# The series' ramps used here: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunset sky: soft violet (0-1), lilac (2-3), rose-mauve (4-5), peach (6-7), gold (8), pale gold (9-10)
    'ok_sunset': pk.make_ramp(['#867EC2', '#B09ACE', '#D8A4C2', '#F6AE9C', '#FFCA8C', '#FFEAB2']),
    # storm cloud: ink-slate shade (0-2), slate blue (3-4), lilac-grey (5), mauve (6), rose-peach (7-8), peach-lit top (9-10)
    'ok_storm': pk.make_ramp(['#1C2A4C', '#34486E', '#566C98', '#8C88B0', '#C69CAC', '#F6B898', '#FFE0B4']),
    # far prairie and fields in morning or evening haze: slate-teal (0-2), sage (3-5), pale sage (6-7), straw light (8-10)
    'ok_haze': pk.make_ramp(['#3E6E84', '#5E9090', '#8AB096', '#BACA9C', '#E6DEAA', '#FFF0C0']),
    # prairie and field green: blue-green shade (0-2), grass (3-5), fresh green (6-7), sun through it (8-10)
    'ok_prairie': pk.make_ramp(['#123A48', '#1B5E48', '#348444', '#70AC42', '#BCCE58', '#F6E896']),
    # woodland leaf and fern: blue shade (0-2), deep leaf (3-4), leaf (5-6), new leaf (7-8), lit edge (9-10)
    'ok_leaf': pk.make_ramp(['#0A263C', '#0F483C', '#1E7040', '#4C9C42', '#9EC850', '#ECEE98']),
    # weathered wood, posts, bark: violet-brown (0-2), brown (3-4), grey-tan (5-6), silver board (7-8), cream (9-10)
    'ok_wood': pk.make_ramp(['#22183C', '#46304C', '#70504E', '#9C7A66', '#CEB08E', '#F8E6C0']),
    # red shale in the last sun: wine and violet shade (0-2), brick (3-4), glowing red-orange (5-7), coral gold (8-10)
    'ok_gloss_rock': pk.make_ramp(['#3A1848', '#682450', '#A03444', '#D6503A', '#F07C48', '#FFB878']),
    # gypsum: violet-blue shade (0-2), blue-green grey (3-5), pale blue-green (6-7), warm white (8-10)
    'ok_gloss_gypsum': pk.make_ramp(['#50487E', '#7878A2', '#98AEB8', '#BCD6CA', '#F2E8CE', '#FFFAE6']),
    # selenite crystal on the shale: brick (0-1), rose (2-4), pale lilac (5-7), cool white (8-10)
    'ok_gloss_glint': pk.make_ramp(['#C04A40', '#DA8078', '#ECB4B4', '#E8DCEC', '#F4F6FC', '#FFFFFF']),
})
FINE = ('ok_sunset',)          # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.90, -0.44)                  # toward the sun: low on the left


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


def cloud_bars(T, bars, ramp='ok_storm', seed=0, sun_x=None):
    """Long clean bars of cloud, far (low) ones first: (from column, to column, row of the flat underside, depth, step of the body). The underside is level, the top swells in
    two or three broad steps, and both ends taper. The row under the sun side is lit: more the nearer it lies to column sun_x."""
    sun_x = (0 if SUN[0] < 0 else N) if sun_x is None else sun_x
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        rise = np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 9.0, seed + i))
        tall = np.maximum(1, np.round(deep * rise))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        near = np.exp(-((XX - sun_x) / 34.0) ** 2)
        under = YY > row - np.maximum(1, np.round(tall * 0.34))
        s = step + np.where(under, 0.8 + 3.4 * near, np.where(YY <= row - tall + 1, -0.2, -0.8 + 0.6 * near))
        T.put(on, ramp, whole(np.clip(s, 0, 10), 2))


# ---- the mesa

def edge(path, rough=0.0, seed=0):
    """The column of a hand-laid line of (x, row) points at every row, as an array over the panel; rough: how far rain has frayed it."""
    xs, ys = [p[0] for p in path], [p[1] for p in path]
    return np.interp(YY, ys, xs) + rough * 2 * (vn(YY, 0 * YY, 2.2, seed) - 0.5)


def slope_row(path, x):
    return np.interp(x, [p[0] for p in path], [p[1] for p in path])


def mesa(T, P, way=()):
    """A flat-topped mesa, laid by hand. P: skyline (the left outline, cap to foot), rim (the line under the cap), foot, folds (each a crest and a gully path that part as they go
    down: the rock between them turns from the sun), beds (row at the left, thickness, step), cap (its top line and its cracks). Returns the mask of the shale."""
    left = edge(P['skyline'], 0.5, 3)
    rim, foot = slope_row(P['rim'], XX), np.round(curve(P['foot'], XX))
    on = (XX >= left) & (YY >= rim) & (YY <= foot)
    deep = np.clip((YY - rim) / np.maximum(1, foot - rim), 0, 1)
    s = P['lit'] - P['turn'] * np.clip((XX - left) / 34, 0, 1) - 0.9 * deep
    shade = np.zeros((N, N), bool)
    for i, f in enumerate(P['folds']):
        a, b = edge(f['crest'], 0.35, 20 + i), edge(f['gully'], 0.35, 50 + i)
        r0, r1 = f['crest'][0][1], f['crest'][-1][1]
        in_ = on & (XX >= a) & (XX < b) & (YY >= r0) & (YY <= r1)
        s = np.where(in_, f.get('step', 2.4) + 0.5 * ((XX - a) < (b - a) * 0.4), s)
        s = np.where(on & (XX >= a - 1) & (XX < a) & (YY >= r0 + 2) & (YY <= r1), np.minimum(8, s + 0.9), s)
        s = np.where(in_ & (XX >= b - 1), np.maximum(0.8, s - 0.9), s)
        shade |= in_
    T.put(on, 'ok_gloss_rock', whole(np.clip(s, 0.6, 8.5), 2))
    clear = np.ones((N, N), bool)                              # no pale bed within 2 px of the pale steps
    for x, y, _ in way:
        clear[max(0, y - 1):y + 3, max(0, x - 2):x + 3] = False
    for row, thick, step, drop in P['beds']:                  # level gypsum, a row lower where the rock turns away, broken in places
        r = np.round(row + drop * (XX - 20) / 44 + 0.9 * shade + 1.1 * (vn(XX, 0 * XX, 5.0, int(row)) - 0.5))
        band = on & clear & (YY >= r) & (YY < r + thick) & (vn(XX, 0 * XX, 2.6, int(row) + 7) > 0.2)
        T.put(band, 'ok_gloss_gypsum', np.where(shade, step - 3.4, step - 0.8 * (YY > r)))
    for x, r0, r1, lean in P['rills']:                        # thin gullies in the open faces, frayed by a pixel
        for r in range(r0, r1 + 1):
            q = int(round(x + lean * (r - r0) + 0.8 * (float(vn(r, x, 2.6, 8)) - 0.5)))
            if 0 <= q < N and on[r, q] and T.names[T.name[r, q]] == 'ok_gloss_rock':
                T.dot(q, r, 'ok_gloss_rock', max(1, T.step[r, q] - 1.9))
    top = slope_row(P['cap'], XX)
    cap = (XX >= P['cap'][0][0]) & (YY >= np.round(top)) & (YY < rim)
    tone = 8.6 - 1.5 * np.clip((XX - P['cap'][0][0]) / 9, 0, 1) - 0.9 * (YY >= rim - 1.5)
    tone = tone + 0.7 * (YY <= np.round(top))
    T.put(cap, 'ok_gloss_gypsum', whole(tone, 2))
    for x, r0, r1, lean in P['cracks']:
        for r in range(r0, r1 + 1):
            if T.step[r, int(x + lean * (r - r0))] >= 0:
                T.dot(x + lean * (r - r0), r, 'ok_gloss_gypsum', 2.6)
    under = on & (YY >= rim) & (YY < rim + 1)
    T.put(under, 'ok_gloss_rock', 1.6)
    return on


def butte(T, P):
    """The smaller butte beyond: the same shale paler with distance, two lit faces and two shaded ones, a broken pale bed and a flat scrap of cap."""
    a, b = edge(P['left'], 0.3, 5), edge(P['right'], 0.3, 6)
    r0, r1 = P['left'][0][1], P['left'][-1][1]
    on = (XX >= a) & (XX <= b) & (YY >= r0) & (YY <= r1)
    s = np.full((N, N), 6.2)
    for crest, gully, step in P['folds']:
        s = np.where((XX >= edge(crest)) & (XX < edge(gully)), step, s)
    T.put(on, 'ok_gloss_rock', s)
    T.put(on & (np.abs(YY - P['bed'] - 0.8 * (s < 5)) < 0.6), 'ok_gloss_gypsum', np.where(s > 5, 6.0, 3.2))
    x0, x1, r = P['cap']
    T.put((XX >= x0) & (XX <= x1) & (YY >= r) & (YY < r0), 'ok_gloss_gypsum', whole(8.2 - 3.4 * (XX - x0) / (x1 - x0), 2))


def walk_line(points):
    """The steps of the trail: every pixel of each leg, (x, row, leg), from the foot up, the rows rounded so that treads are 2 to 3 px long."""
    out = []
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(points, points[1:])):
        n = int(abs(x1 - x0))
        for j in range(n + (i == len(points) - 2)):
            out.append((int(x0 + (x1 - x0) * j / n), int(round(y0 + (y1 - y0) * j / n)), i))
    return out


def trail(T, points, rails=()):
    """Pale treads 2 to 3 px long, two rows deep on the first leg, each over a dark riser, dimmer leg by leg as they climb, with a small level landing at every turn. A low rail, one unbroken
    line two rows clear of the treads on a post every 6 px, runs along the open side of the legs in `rails`."""
    way = walk_line(points)
    for x, y, i in way:
        T.dot(x, y + 1, 'ok_gloss_rock', 1.6 + 0.35 * i)
    for i, (x, y) in enumerate(points[1:-1]):
        for dx in (0, 1 if i % 2 == 0 else -1):
            T.dot(x + dx, y, 'ok_wood', 8.8 - 0.3 * i)
            T.dot(x + dx, y + 1, 'ok_gloss_rock', 1.6 + 0.35 * i)
    for x, y, i in way:
        T.dot(x, y, 'ok_wood', (9.8, 8.9, 8.6, 8.2, 8.0)[i])
    for i, a, b in rails:
        for j, (x, y, _) in enumerate([q for q in way if q[2] == i][a:b]):
            T.dot(x, y - 3, 'ok_wood', 3.2)
            if j % 6 == 2:
                T.dot(x, y - 2, 'ok_wood', 3.2)
                T.dot(x, y - 1, 'ok_wood', 3.2)
    return way


def land(T, P):
    """The plain: a hazy far edge on a level horizon, then green grass combed in long level streaks that darken toward us, a few cedars with their shadows."""
    h = P['horizon']
    d = YY - h
    T.put((d >= 0) & (d < 2), 'ok_haze', 4.6)
    s = 5.8 - 3.0 * ease(d / (N - h) * 1.15) + 1.6 * (vn(XX / (2.0 + d * 0.45), YY * 0.8, 1.6, 4) - 0.5)
    T.put(d >= 2, 'ok_prairie', whole(np.clip(s, 1.2, 8)))
    for x, y, w in P['far']:
        T.put((np.abs(XX - x) <= w) & (YY == y), 'ok_leaf', 2.6)


def cedar(T, x, foot, w, h, seed=0):
    """One dark rounded cedar, wider than tall or nearly so, lit on its left, with a long soft shadow to the right."""
    sh = (np.abs(YY - foot) < 0.6) & (XX > x) & (XX < x + w * 3.2)
    T.put(sh, 'ok_prairie', 2)
    on = (np.hypot((XX - x) / w, (YY - (foot - h * 0.5)) / (h * 0.55)) < 1.0 + 0.2 * (vn(XX, YY, 1.6, seed) - 0.5)) & (YY <= foot)
    T.put(on, 'ok_leaf', whole(np.clip(2.6 - 1.5 * (XX - x) / w - 0.8 * (YY - foot + h * 0.5) / h, 0.6, 5)))


def tufts(T, places):
    for x, foot, tall, lean, s in places:
        for b in range(-2, 3):
            h = tall - abs(b) - (b == 1)
            for j in range(h):
                T.dot(x + b + lean * (j / max(1, h)) ** 2 * 2, foot - j, 'ok_prairie', s - 1.6 * (b % 2) + 0.5 * j)


# ---- what is alive
# the turkey vulture: K near black, k dark brown wing lining, S silver trailing half, s the same in shade, R its small red head, t tail
VULTURE = {
    'right': ['Kk.........',
              'SKk........',
              'SSKKk.....k',
              '.SSKKKk.kKK',
              '..SSKKKKKSS',
              '.kKKKKKKRR.',
              '....kKKk...'],
    'away': ['..........k',
             '.........kK',
             'k.......kKS',
             'KKk...kKKSS',
             'SSKKkKKKSS.',
             '.SSKKKKSS..',
             '....KKK....',
             '.....KK....'],
    'left': ['........kK',
             '.......kKS',
             'k....kKKSS',
             'KKk.kKKSS.',
             'SSKKKKSS..',
             '.RRKKKKKk.',
             '...kKKk...'],
    'near': ['k..........',
             'Kk.........',
             'SKk.......k',
             'SSKKk...kKK',
             '.SSKKKkKKSS',
             '..SSKKKKSS.',
             '....KKK....',
             '....RR.....'],
}
WALKER = {
    'up': ['.hh', '.hs', 'pcc', 'pcc', '.tt', 't.q'],
    'up2': ['.hh', '.hs', 'pcc', 'pcc', '.tt', '.tq'],
    'stand': ['hh.', 'sh.', 'ccp', 'ccp', 'tt.', 'tt.'],
    'down': ['hh.', 'sh.', 'ccp', 'ccp', 'tt.', 'q.t'],
    'down2': ['hh.', 'sh.', 'ccp', 'ccp', 'tt.', 'qt.'],
}
INK = {'h': '#3A2030', 's': '#F2B890', 'c': '#2C8CA8', 'p': '#F4D070', 't': '#28305C', 'q': '#404878',
       'K': '#1E1428', 'k': '#4A3040', 'S': '#8E8698', 'R': '#C8323C'}


def lay_sprite(im, rows, x, foot, ink):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


PLAN = {
    True: dict(
        sky=[(0, 1.0), (10, 2.2), (20, 4.0), (30, 6.2), (39, 8.4), (44, 9.0)],
        bars=[(-9, 5, 31, 2, 5.6), (15, 31, 33, 1, 5.6), (44, 72, 9, 3, 4.2), (30, 56, 5, 3, 3.8)],
        land=dict(horizon=43, far=[(1, 45, 1), (20, 45, 2), (18, 48, 1)]),
        butte=dict(left=[(8, 34), (7, 37), (4.4, 41), (-1, 46)], right=[(11, 34), (13, 38), (15, 41), (20, 46)], cap=(8, 10, 33), bed=39,
                   folds=[([(10, 34), (10, 39), (9, 46)], [(11.6, 34), (12.4, 39), (12.6, 46)], 3.2), ([(12.6, 37), (14, 41), (16, 46)], [(20, 34), (20, 41), (21, 46)], 4.0), ([(6, 40), (3, 46)], [(6, 40), (5, 46)], 4.4)]),
        mesa=dict(lit=6.6, turn=1.2, skyline=[(33.5, 18), (32.4, 24), (30, 31), (26.5, 38), (22, 45), (16, 52), (9, 57)],
                  rim=[(30, 21), (44, 20), (64, 18)], foot=[(0, 57), (10, 56.4), (20, 57.6), (31, 56), (40, 59), (47, 57), (56, 60), (64, 58)],
                  cap=[(31, 17), (40, 16.6), (41, 15.6), (52, 15.4), (53, 14.4), (64, 14)],
                  cracks=[(38, 18, 19, 0.5), (45, 16, 19, 0.3), (49, 16, 17, 0), (58, 14, 17, 0.4)],
                  beds=[(26, 1, 7.4, -2), (36, 2, 6.8, -1.6), (46, 1, 7.0, 1)],
                  folds=[dict(crest=[(47, 21), (46.5, 30), (45, 42), (42, 60)], gully=[(47, 21), (50, 30), (51.5, 42), (50, 60)]),
                         dict(crest=[(56, 20), (57, 30), (59.5, 42), (61, 60)], gully=[(56, 20), (61, 30), (66, 42), (70, 60)]),
                         dict(crest=[(54, 35), (55, 46), (55, 60)], gully=[(54, 35), (57, 46), (58.5, 60)]),
                         dict(crest=[(33.4, 22), (33, 25), (32, 28)], gully=[(33.4, 22), (34.4, 25), (34, 28)], step=3.2),
                         dict(crest=[(24, 46), (19, 52), (14, 58)], gully=[(24, 46), (21.4, 52), (19, 58)], step=3.2)],
                  rills=[(43, 24, 30, 0.10), (44, 36, 46, -0.10), (52, 24, 33, 0.16), (28, 40, 43, -0.5), (49, 46, 56, 0), (62, 22, 27, 0.3)]),
        trail=[(19, 57), (44, 50), (32, 43), (43, 35), (35, 28), (39, 21)], rails=((0, 3, -3),),
        cedars=[(3, 53, 2.4, 4, 1), (14, 62, 3.6, 5, 2), (48, 62, 3.0, 5, 3), (59, 63, 4.2, 5, 4), (26, 60, 1.8, 3, 5)],
        tufts=[(3, 63, 4, 1, 4), (30, 63, 4, 1, 4), (38, 64, 4, 1, 4)],
        glints=[(30, 45, 0), (37, 40, 1), (26, 50, 2), (54, 56, 0), (46, 43, 1), (63, 43, 0), (49, 32, 2), (55, 27, 1), (19, 53, 0), (33, 55, 2), (44, 54, 0), (27, 45, 2), (52, 53, 1), (48, 48, 2), (26, 40, 1), (41, 44, 0), (52, 42, 2), (36, 38, 0), (57, 47, 0), (62, 52, 1), (40, 37, 2), (46, 34, 1), (31, 34, 2), (53, 31, 0), (34, 30, 1), (43, 27, 2), (41, 24, 0), (59, 26, 1), (51, 23, 2), (62, 36, 1), (57, 38, 2), (47, 40, 0), (61, 22, 0), (29, 57, 1)],
        bird=(15, 12, 10, 5), walk=(8, 5)),
    False: dict(
        glow=0.8, sky=[(0, 1.8), (16, 1.8), (25, 2.6), (33, 4.0), (40, 5.8), (47, 7.4)],
        bars=[(-8, 6, 36, 1, 5.6), (50, 76, 22, 4, 4.0)],
        land=dict(horizon=47, far=[(1, 50, 1), (19, 49, 2), (16, 52, 1), (4, 55, 2)]),
        butte=dict(left=[(6, 42), (5.6, 44), (4, 47), (0, 50)], right=[(9, 42), (10, 44), (12.4, 47), (16, 50)], cap=(6, 8, 41), bed=45,
                   folds=[([(8, 42), (8, 45), (7, 50)], [(9.4, 42), (9.6, 45), (10, 50)], 3.2), ([(10.4, 44), (11.4, 47), (13, 50)], [(20, 42), (20, 47), (20, 50)], 4.0)]),
        mesa=dict(lit=6.5, turn=1.2, skyline=[(33.5, 29), (32.4, 34), (30, 40), (26.5, 46), (21, 53), (12, 60)],
                  rim=[(30, 32), (44, 31), (64, 29)], foot=[(0, 60), (12, 59.6), (22, 60.8), (33, 59), (42, 62), (49, 60), (57, 62.6), (64, 61)],
                  cap=[(31, 28), (54, 27.6), (55, 26.4), (64, 26)],
                  cracks=[(38, 29, 30, 0.5), (46, 28, 29, 0.3), (59, 27, 29, 0.4)],
                  beds=[(37, 1, 7.4, -2), (45, 1, 6.8, -1), (53, 1, 7.0, 1)],
                  folds=[dict(crest=[(47, 32), (46.5, 39), (45, 49), (42, 62)], gully=[(47, 32), (50, 39), (51.5, 49), (50, 62)]),
                         dict(crest=[(56, 31), (57, 39), (59.5, 49), (61, 63)], gully=[(56, 31), (61, 39), (66, 49), (70, 63)]),
                         dict(crest=[(54, 44), (55, 52), (55, 63)], gully=[(54, 44), (57, 52), (58.5, 63)]),
                         dict(crest=[(24, 51), (19, 57), (15, 61)], gully=[(24, 51), (22, 57), (20, 61)], step=3.2)],
                  rills=[(43, 35, 40, 0.10), (44, 46, 52, -0.10), (52, 35, 42, 0.16), (49, 51, 60, 0)]),
        trail=[(21, 60), (44, 53), (33, 47), (43, 40), (36, 36), (39, 31)], rails=((0, 3, -3),),
        cedars=[(4, 58, 2.6, 4, 6), (13, 64, 3.0, 4, 2), (59, 65, 3.6, 4, 4), (31, 63, 1.8, 3, 5)],
        tufts=[(6, 64, 3, 1, 4), (22, 64, 3, 1, 4), (47, 64, 3, 1, 4)],
        glints=[(28, 46, 0), (35, 41, 1), (50, 56, 2), (36, 59, 1), (54, 50, 0), (43, 60, 1), (63, 48, 0), (24, 55, 0), (30, 53, 1), (37, 56, 2), (47, 56, 0), (32, 48, 2), (40, 51, 1), (54, 55, 1), (50, 50, 2), (30, 45, 1), (44, 47, 0), (54, 46, 2), (39, 42, 0), (59, 50, 0), (61, 54, 1), (44, 40, 1), (35, 38, 2), (53, 40, 0), (38, 34, 1), (45, 35, 2), (57, 36, 1), (51, 33, 2), (61, 42, 1), (57, 44, 2), (61, 32, 0)],
        bird=(16, 34, 7, 2.4), walk=(8, 5)),
}
_STILL = {}


def still(art):
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        T.put(YY < N, 'ok_sunset', whole(np.clip(np.interp(YY, *zip(*P['sky'])) + P.get('glow', 1.4) * np.exp(-((XX + 4) / 30) ** 2 - ((YY - P['land']['horizon']) / 13) ** 2), 0, 9.8), 4))
        cloud_bars(T, P['bars'], sun_x=34)
        land(T, P['land'])
        butte(T, P['butte'])
        rock = mesa(T, P['mesa'], walk_line(P['trail']))
        way = trail(T, P['trail'], P['rails'])
        for c in P['cedars']:
            cedar(T, *c)
        tufts(T, P['tufts'])
        uncross(T)
        _STILL[art] = T, rock, way
    return _STILL[art]


GLINT = [[(0, 0, 1), (1, -1, .6)], [(0, 0, 1), (1, 0, .7), (2, -1, .5)], [(0, 0, .6), (1, 0, 1), (1, -1, .7), (-1, 1, .4)]]


def glints(im, P, p, way):
    """The crystal: each cluster swells and fades once a loop, later the higher it lies, so the light climbs the slope in one slow wave."""
    top, low = min(g[1] for g in P['glints']), max(g[1] for g in P['glints'])
    steps = {(x + a, y + b) for x, y, _ in way for a in (-1, 0, 1) for b in range(-3, 3)}
    for i, (x, y, kind) in enumerate(P['glints']):
        if any((x + dx, y + dy) in steps for dx, dy, _ in GLINT[kind]):      # none beside the trail, so that the steps stay one clear line
            continue
        at = 20 + BEATS * 0.86 * (low - y) / (low - top) + 2.0 * math.sin(i * 2.4)
        u = (p - at + BEATS / 2) % BEATS - BEATS / 2
        a = math.cos(min(1, abs(u) / 8.5) * math.pi / 2) ** 2
        for dx, dy, part in GLINT[kind]:
            if 0 <= x + dx < N:
                im[y + dy, x + dx] = colours('ok_gloss_glint', np.array(0.9 + 8.6 * part * round(a * 6) / 6))


def vulture(im, P, b):
    cx, cy, rx, ry = P['bird']
    a = 2 * math.pi * (b / 16) + 0.5 * math.pi            # from the near side of the circle, going to the right
    x, y = cx + rx * math.sin(a - 0.5 * math.pi), cy - ry * -math.cos(a - 0.5 * math.pi)
    kind = ('right', 'away', 'left', 'near')[int(((b + 2) % 16) // 4)]
    rows = VULTURE[kind]
    lay_sprite(im, rows, int(round(x)) - len(rows[0]) // 2, int(round(y)) + len(rows) // 2, INK)


WALK = {6: 1, 7: 2, 8: 3, 9: 4, 10: 5, 11: 6, 20: 5, 21: 4, 22: 3, 23: 2, 24: 1}


def walker(im, P, way, p):
    start, far = P['walk']
    n = WALK.get(p, 6 if 11 < p < 20 else 0)
    n = min(n, far)
    x, y, _ = way[start + n]
    pose = ('up', 'up2')[n % 2] if p < 12 else 'stand' if p < 20 else ('down', 'down2')[n % 2] if p < 25 else 'up2'
    lay_sprite(im, WALKER[pose], x - 1, y - 1, INK)


def frame_at(p, art):
    P = PLAN[art]
    T, rock, way = still(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    glints(im, P, p, way)
    walker(im, P, way, p)
    vulture(im, P, p // 2)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mesa')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('ok_sunset', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
