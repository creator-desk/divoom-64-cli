"""cape-st-marys-gannets: a sea stack whitened by thousands of nesting gannets beside the green cliffs of Cape St. Mary's, with fog coming in.

The picture. A cool summer morning seen from the clifftop. One tall steep rock stands close to the cliffs, its broad sloping top crowded with white seabirds: on the near rim single birds are clear (white body,
buff-gold head, black wingtip), and behind them they thin to a speckle of close tones over the dark earth they nest on. Smaller companies sit along the broken ledges of the dark face. Sheep-cropped green lies on
the clifftop at the left, over dark layered walls that drop to a deep blue-green sea with white surf at the foot. Silver fog lies on the sea and half hides a far headland. Two small watchers stand on the green.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Quiet; one gannet lifts off the near rim, glides out over the sea in a wide curve, folds its wings and drops; a small white splash
far below; another comes in from the sea and lands in the empty place. A tongue of fog slides in over the sea, thickens, and thins away again. A few heads turn in the crowd, never many at once.

How the loop closes: the bird that lands stands exactly where the first one stood; the two wheeling birds go once round; each billow of the fog moves to the place and size of the next.

The face. The stack and the sea lie below the date; clock and date are on plain pale sky. Nothing at x 10-54 above row 28 changes.

Ramps and helpers come from the series' opener, iceberg_alley.py; the text pair is the series' day pair.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cape-st-marys-gannets'
FRAMES, SPEED = 48, 200
META = {"title": "Cape St. Mary's", "category": "nature",
        "description": "Thousands of gannets whiten a sea stack beside the green cliffs of Cape St. Mary's in Newfoundland, one diving for a fish as fog "
                       "slides in. #newfoundland #gannet #pixelart"}
TEXT = ('#4C0C1E', '#0A2460')                          # the series' day pair, dark on pale
TEXT_MIN_LUMA = 0.30

# The series' ramps used here (from iceberg_alley.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'nl_sky': pk.make_ramp(['#6099DA', '#86B6E8', '#BCD8F0', '#F0D6DC', '#FFCCA4', '#FFEAB0']),
    'nl_sea': pk.make_ramp(['#0C2C54', '#124C70', '#237894', '#68AEBC', '#C0DCD8', '#FFE2BC']),
    'nl_glow': pk.make_ramp(['#0C3A60', '#0E6484', '#1498A8', '#3CCCC4', '#90ECD8', '#E0FFF0']),
    'nl_fog': pk.make_ramp(['#6C98C4', '#94B8D8', '#B8D2E6', '#D6E6EE', '#ECF2F0', '#FFFAEC']),
    'nl_rock': pk.make_ramp(['#141C40', '#30345C', '#585478', '#8C7C90', '#CCA89C', '#FFDCB4']),
    'nl_green': pk.make_ramp(['#0E3C50', '#1C6850', '#3C944C', '#80BC50', '#C8DC6C', '#F8F2A8']),
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    'nl_skin': pk.make_ramp(['#3C1C2C', '#6C3830', '#A45C40', '#D88C60', '#F8BC90', '#FFE4C8']),
    'nl_denim': pk.make_ramp(['#101838', '#1C305C', '#34588C', '#6890B8', '#B0CCDC', '#FCF4E4']),
    # this design's own: the trodden earth the birds nest on, ink plum (0-2), plum (3-4), mauve grey (5-6), pale lilac grey (7-8), cream (9-10)
    'nl_stmarys_roost': pk.make_ramp(['#22203E', '#403A58', '#6E6278', '#A4989F', '#D6CED0', '#FFF8EC']),
    # the gannets' heads: rust (0-3), buff gold (5-7), straw (8-10)
    'nl_stmarys_buff': pk.make_ramp(['#6C3C38', '#A86438', '#DC9440', '#F4B858', '#FCDC94', '#FFF4D0']),
})
FINE = ('nl_sky',)                                     # laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='nl_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


# ---- the sea, the rock and the green

def sea(T, top, bands, ramp='nl_sea', seed=2):
    """Water seen from high above in broad level bands: bands of (first row, step), each edge broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


# the beds of the rock, the same in the stack and the cliffs: (rows deep, step added to the body, step added to the top row: a ledge that catches the light)
BEDS = [(3, 0.4, 1.8), (2, -0.8, 0.0), (4, 0.2, 1.4), (3, -0.4, 0.6), (2, 0.8, 1.8), (4, -0.6, 0.4), (3, 0.5, 1.6), (2, -0.9, 0.0), (5, 0.0, 1.5)]


def wall(T, on, top, foot_, faces, dip, shift=0.0, light=0.0):
    """A dark layered sea cliff inside the mask `on`, between a top line and a foot line (arrays of rows): faces are hand-laid (column at the top, column at the foot, step) planes, each running down to the right of its
    cut; the beds dip by `dip` rows a column, slip a little from plane to plane, and their lit ledges break off."""
    u = np.clip((YY - top) / np.maximum(1, foot_ - top), 0, 1)
    s, slipped = np.full((N, N), float(faces[0][2])), np.zeros((N, N))
    edge = np.zeros((N, N), bool)
    for i, (a, b, tone) in enumerate(faces):
        cut = a + (b - a) * u + 1.2 * (vn(XX * 0, YY, 3.0, 11 + i) - 0.5)
        s = np.where(XX >= cut, tone, s)
        slipped = np.where(XX >= cut, (i * 1.7) % 2.0, slipped)
        edge = np.where(XX >= cut, XX < cut + 1, edge)
    depth = np.floor(YY - dip * XX + shift + slipped + 0.8 * vn(XX, YY * 0, 6.0, 5)).astype(int)
    total = sum(b[0] for b in BEDS)
    d = depth % total
    at = 0
    for i, (deep, body, lip) in enumerate(BEDS):
        here = (d >= at) & (d < at + deep)
        s = np.where(here, s + body, s)
        broken = vn(XX, depth // total * 7.0 + i * 13.0, 3.6, 21 + i) > 0.42
        s = np.where(here & (d == at) & broken, s + lip - body, s)
        at += deep
    s = s - 0.9 * edge                                            # the shaded seam where one plane meets the next
    s = np.where(YY >= foot_ - 1, np.minimum(s, 1.0), s)          # wet at the foot
    T.put(on, 'nl_rock', whole(np.clip(s + light, 0.3, 8), 2))


def rows_of(points):
    return curve(points, XX)


# ---- the gannets, all drawn by hand. w white, v shaded white, g buff head, k black wingtip, b bill, d the dark earth under a bird

NEAR = {'stand': ['gg..', '.ww.', '.www', '..vk'], 'tall': ['.g..', 'gww.', '.www', '.vwk', '...k'], 'sit': ['gg...', '.wwwk', '..vv.'], 'turned': ['.gg.', '.ww.', '.wwk', '..vk'], 'low': ['g...', 'wwwk', '.vv.']}
MID = [['gw.', '.wv'], ['g.', 'wv'], ['g..', 'wwk'], ['gw', 'wv']]
FAR = [['w'], ['wv'], ['w'], ['v'], ['ww']]
BIRD = dict(w=('nl_white', 9.4), v=('nl_white', 5.0), g=('nl_stmarys_buff', 5.8), k=('nl_roof', 0.8), b=('nl_roof', 6.0), d=('nl_stmarys_roost', 2.0))
FARTHER = dict(BIRD, w=('nl_white', 9.0), v=('nl_white', 6.0), g=('nl_stmarys_buff', 8.0), k=('nl_white', 3.0))


def roost(T, P):
    """The crowded top of the stack: trodden earth between the back line and the near rim, then the birds from far to near: single pixels of close tones, then birds of two by two. Room is left for the near birds,
    P['near'], which are placed by hand with dark earth round each (near_birds)."""
    back, rim = rows_of(P['back']), rows_of(P['rim'])
    a, b = P['back'][0][0], P['back'][-1][0]
    on = (XX >= a) & (XX <= b) & (YY >= np.round(back)) & (YY <= np.round(rim))
    v = np.clip((YY - back) / np.maximum(1, rim - back), 0, 1)
    T.put(on, 'nl_stmarys_roost', whole(np.interp(v, *zip(*P['earth'])) + 1.0 * (vn(XX, YY, 4.0, 3) - 0.5), 2))
    taken = np.zeros((N, N), bool)                                # where the near birds stand, and a pixel of earth round them
    for kind, x, y, _ in P['near']:
        rows = NEAR[kind]
        taken[max(0, y - len(rows)):y + 1, x - 1:x + len(rows[0])] = True
    tall = float(np.mean([np.interp(q, *zip(*P['rim'])) - np.interp(q, *zip(*P['back'])) for q in range(int(a) + 2, int(b) - 1)]))
    v, i = 0.0, 0
    while v <= 0.97:
        size = 0 if v < P['mid'] else 1
        step = P['step'][size]
        x = a + 1 + step * _hash(float(i), 1.0, 4)
        while x <= b - 2:
            j = float(_hash(float(round(x * 3)), float(i), 6))
            y = np.interp(x, *zip(*P['back'])) * (1 - v) + np.interp(x, *zip(*P['rim'])) * v + (j - 0.5) * (0.9, 1.2)[size]
            rows = (FAR, MID)[size]
            r = rows[int(j * 977) % len(rows)]
            q, w = int(round(x)), max(int(round(y)), int(math.ceil(np.interp(x, *zip(*P['back'])))))
            if not taken[max(0, w - len(r) + 1):w + 1, q:q + len(r[0])].any():
                T.sprite(r, q, w, FARTHER, flip=(j * 31) % 1 > 0.6)
            x += step * (0.8 + 0.45 * _hash(float(i), float(round(x * 5)), 8))
        v += P['rank'][size] / tall
        i += 1


def stack(T, P):
    """The sea stack: its wall, the companies on its ledges, its crowded top."""
    rim, foot_ = rows_of(P['rim']), rows_of(P['foot'])
    on = poly(P['sides']) & (YY >= np.round(rim) - 1)
    wall(T, on, rim, foot_, P['faces'], P['dip'], P['shift'])
    for x, y, slope, marks in P['ledges']:                        # w a bird, u one whose back is in shade, g one whose head shows; the dark of the ledge under each
        for i, ch in enumerate(marks):
            if ch != '.':
                q, w = x + i, y + int(math.floor(slope * i + 0.5))
                T.dot(q, w, *dict(w=('nl_white', 9.2), u=('nl_white', 5.6), g=('nl_stmarys_buff', 6.4))[ch])
                T.dot(q, w + 1, *(('nl_white', 8.0) if ch == 'g' else ('nl_rock', 0.8)))
    roost(T, P)


def cliffs(T, P):
    """The green clifftop and the dark walls under it: crest and brow (column, row) lines, the wall between the brow and the foot."""
    crest, brow, foot_ = rows_of(P['crest']), rows_of(P['brow']), rows_of(P['foot'])
    wall(T, poly(P['sides']) & (YY >= np.round(brow) - 1), brow, foot_, P['faces'], P['dip'], P['shift'])
    hem = np.round(brow + 2.4 * (vn(XX, XX * 0, 2.4, 9) - 0.35))
    on = poly(P['sides']) & (YY >= np.round(crest)) & (YY <= hem)
    u = np.clip((YY - crest) / np.maximum(1, brow - crest), 0, 1)
    swell = vn(XX + 1.6 * YY, YY * 1.5, 7.0, 14)
    T.put(on, 'nl_green', whole(np.clip(7.2 - 2.6 * u + 1.6 * (swell - 0.5) + 1.2 * (YY == np.round(crest)) - 1.0 * (YY >= hem), 2, 9), 2))


# two people on the clifftop: h hair, s skin, c coat, d its shade, t legs
WATCHERS = [(['.h', '.s', 'cd', 'cd', 'tt'], dict(h=('nl_roof', 0.8), s=('nl_skin', 8.0), c=('nl_red', 5.6), d=('nl_red', 3.4), t=('nl_denim', 2.0))),
            (['h.', 's.', 'cd', 'cd', 'tt'], dict(h=('nl_skin', 2.0), s=('nl_skin', 7.0), c=('nl_yellow', 6.4), d=('nl_yellow', 4.0), t=('nl_roof', 1.4)))]


# ---- the fog

def headland(T, crest, foot, step, ramp='nl_denim'):
    """The far headland, blue in the haze: one tone, its upper edge half a step paler where the light lies."""
    top = np.round(rows_of(crest))
    on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= top) & (YY <= foot)
    T.put(on, ramp, step + 0.8 * (YY == top))


def bank(T, heads, base, p, lit=9.0, fall=1.0, low=3.5, seed=0):
    """One bank of silver fog, laid as steps of its own ramp so that it never greys: heads are (column, half width, height) low domes on a base that frays into level wisps. In one loop every head moves to the place
    and size of the one before it in the list, so the loop closes. Each pixel takes its tone from its depth below the head it lies in."""
    u = p / BEATS
    s = np.full((N, N), -1.0)
    for i in range(len(heads) - 1, 0, -1):
        (xa, ra, ha), (xb, rb, hb) = heads[i], heads[i - 1]
        x, r, h = xa + (xb - xa) * u, ra + (rb - ra) * u, ha + (hb - ha) * u
        q = (XX - x) / r
        top = np.round(base - h * np.sqrt(np.clip(1 - q * q, 0, 1)))
        on = (np.abs(q) < 1) & (YY >= top) & (YY <= base)
        s = np.where(on, np.clip(lit - fall * (YY - top) - 1.0 * np.maximum(0, q), low, 10), s)
    wisp = vn(XX / 6.0, YY, 1.0, 40 + seed)
    body = np.zeros((N, N), bool)
    for x, r, h in heads:
        body |= np.abs(XX - x) < r
    T.put(body & (YY > base) & (YY <= base + 2) & (wisp > 0.35 + 0.22 * (YY - base)) & (s < 0), 'nl_fog', low - 0.5 * (YY - base - 1) - 0.5)
    T.put(s >= 0, 'nl_fog', whole(s, 2))


def surf(T, points, p, reach=2, seed=0):
    """White water at the foot of a rock: points (column, row) of the waterline; a broken white line on it and a thin blue-green wash below that frays into the sea, both swelling twice a loop, one stretch after another."""
    line = np.round(rows_of(points))
    a, b = points[0][0], points[-1][0]
    ends = np.clip(np.minimum(XX - a, b - XX) / 4.0, 0, 1)
    ends = np.where((a <= 0) & (XX < 8), 1, ends)
    swell = np.sin(2 * math.pi * (2 * p / BEATS + XX / 13.0 + 0.3 * seed))
    thick = (reach * (0.35 + 0.95 * vn(XX, XX * 0, 2.6, 30 + seed)) + 0.4 * swell) * ends
    d = YY - line
    inside = (XX >= a) & (XX <= b) & (d >= 0)
    T.put(inside & (d < thick + 2.6 * ends) & (vn(XX / 2.4, YY * 1.7, 1.5, 33 + seed) < 0.78 - 0.14 * d), 'nl_glow', whole(np.clip(4.8 - 0.9 * d + 0.5 * swell, 2, 8), 2))
    T.put(inside & (d < thick) & (vn(XX, XX * 0, 2.2, 50 + seed) > 0.22), 'nl_white', whole(np.clip(8.8 - 1.5 * d + 0.5 * swell, 4, 10), 2))


# ---- the birds on the wing, flying right

WING = {'glide': ['......kk.....', '.....ww......', '....www......', 'wwwwwwwwwggb.', '...svww......', '..sv.........', 'kk...........'],
        'bank': ['kk..........', '..kww.......', '....www.....', '......www...', '.wwwwwwwwggb', '.......vw...', '......vk....'],
        'turn': ['kk.......', '..ww.....', '...www...', '..wwwwgb.', '....vww..', '......vk.'],
        'up': ['k.....k', 'kw...wk', '.ww.ww.', '..www..', '.ggwwv.', '...wwv.', '....vk.'],
        'fold': ['kk...', '.wwk.', '.www.', '..ww.', '...gg', '....b'],
        'dive': ['k..', 'ww.', 'ww.', '.ww', '.wv', '.gg', '..b']}
WING_INK = dict(w=('nl_white', 9.6), s=('nl_white', 6.0), v=('nl_white', 4.0), g=('nl_stmarys_buff', 5.6), k=('nl_roof', 0.4), b=('nl_roof', 6.4))
SMALL = [['k.....', '.ww...', '..wwwg', '..v...', '.k....'], ['k....', '.w..k', '.wwwg', '..v..']]
TINY = [['kw.', '..w'], ['.wk', 'w..']]
SPLASH = {0: ['..s..', '.s...', '.srs.', 'q.srq'], 1: ['...s..', '.s....', '..sr.s', '.srsr.', 'qrqsqr'], 2: ['..s....', '.....r.', 's..s...', '.rqsqr.', 'pq.rrqp'], 3: ['....r..', '.r.....', '..qr.q.', 'p.qq.qp'], 4: ['..q..q.', 'p.oqp.o'],
          5: ['.o.pp.o']}


def at(points, u):
    """The place u (0 .. 1) along a hand-laid path of (column, row) points, in whole pixels."""
    P = np.array(points, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    return tuple(int(round(float(curve(list(zip(d, P[:, i])), u * d[-1])))) for i in (0, 1))


def flying(T, pose, x, y, flip=False, ink=None):
    """A bird on the wing, its middle at (x, y)."""
    rows = WING[pose] if isinstance(pose, str) else pose
    T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, ink or WING_INK, flip=flip)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.25), (6, 1.25), (14, 3.75)], horizon=14,
        bands=[(14, 5.0), (17, 4.25), (21, 3.5), (28, 3.0), (38, 2.4), (50, 1.8)],
        headland=([(36, 12), (41, 10), (45, 8.6), (50, 7.4), (54, 5), (60, 4.4), (64, 3.6)], 17, 5.6),
        stack=dict(
            back=[(19, 32), (22, 26), (27, 24), (31, 19), (35, 14.6), (38, 13), (45, 15), (48, 18)],
            rim=[(19, 35), (23, 35), (26, 38), (29, 42), (31, 41), (34, 37), (39, 37.6), (42, 33), (45, 26), (48, 19)],
            foot=[(17, 57), (24, 59.4), (32, 60.4), (40, 59.6), (50, 56.6)],
            sides=[(18.6, 30), (18.6, 36), (17.4, 38), (17.6, 46), (16, 48), (16.4, 57.4), (24, 59.8), (32, 60.8), (40, 60), (48, 58.6), (52.4, 57), (52, 54), (50.4, 53), (49.6, 49), (47.4, 47), (48, 40), (49.4, 38), (48.6, 32), (47.4, 30), (48.4, 24), (48.4, 18), (38, 13)],
            faces=[(17, 14, 4.4), (22, 24, 2.8), (28, 27, 4.6), (33, 37, 2.8), (41, 43, 1.6)], dip=0.10, shift=3, mid=0.33, step=(1.55, 2.3), rank=(1.35, 1.8),
            earth=[(0, 7.4), (0.3, 6.8), (0.5, 5.2), (0.8, 3.8), (1, 2.8)],
            near=[('low', 36, 27, 0), ('turned', 30, 30, 1), ('low', 23, 31, 1), ('stand', 34, 32, 0), ('low', 26, 34, 0), ('stand', 38, 31, 1), ('stand', 19, 35, 0), ('turned', 23, 36, 1), ('tall', 27, 41, 0), ('turned', 31, 37, 0), ('stand', 35, 37, 1), ('sit', 37, 35, 0), ('turned', 41, 26, 1)],
            ledges=[(19, 38, 0.2, 'wu.wg'), (34, 41, -0.2, 'wu.wg..uw.w'), (23, 42, 0.25, 'w.uw.g'), (41, 42, 0.3, 'w.wu'), (37, 46, 0.3, 'uw.gw'), (18, 44, 0.3, 'wu..w'), (25, 48, -0.3, 'gu.w.w'), (43, 49, 0.3, 'wu'), (32, 50, 0.25, 'w.wg'), (18, 52, 0.3, 'wu.g'), (38, 53, -0.3, 'wu..w')]),
        cliffs=dict(
            crest=[(0, 12), (4, 13), (7, 14), (10, 17.4), (13, 23), (15, 25)], brow=[(0, 38), (3, 35), (6, 31), (9, 31), (12, 26), (15, 26)], foot=[(0, 63), (8, 61), (16, 58)],
            sides=[(-1, 10), (4, 12), (7.4, 13), (10.4, 16.4), (13.4, 22), (15.6, 24), (15.4, 27), (14.4, 28), (14.4, 33), (12.6, 36), (13, 47), (11.4, 49), (12, 59), (6, 62), (-1, 64)],
            faces=[(-2, -2, 2.8), (3, 1, 4.0), (8, 6, 2.2), (11, 10, 1.2)], dip=0.08, shift=0),
        watchers=[(2, 13), (6, 14)],
        surf=[([(15, 58), (24, 60), (32, 61), (40, 60.6), (48, 59.4), (54, 57.6)], 2), ([(-1, 63), (6, 62), (13, 59)], 2)],
        banks=[dict(base=19, heads=[(20, 9, 3), (31, 11, 4.4), (44, 10, 7), (54, 11, 10), (68, 13, 12.5), (84, 14, 13)], lit=8.0)],
        tongue=dict(base=22, heads=[(51, 10, 2.6), (59, 11, 4.4), (69, 11, 6.4), (82, 13, 8), (95, 13, 8)], slide=16),
        nest=(43, 33), away=[(45, 29), (51, 31), (56, 30), (58, 27), (55, 25), (52, 27)], plunge=[(54, 31), (56, 39), (58, 47), (59, 53)], sea=(59, 56),
        home=[(68, 42), (60, 42), (53, 38), (47, 31)],
        wheel=[('near', 25, 6, 8, 2.4, 0), ('small', 47, 4, 6, 1.6, 9)], specks=[(54, 38, 0), (60, 46, 7), (52, 50, 15)]),
    False: dict(
        sky=[(0, 0.25), (12, 1.5), (22, 3.0), (28, 4.25)], horizon=28,
        bands=[(28, 5.0), (30, 4.25), (33, 3.5), (39, 3.0), (46, 2.4), (54, 1.8)],
        headland=([(46, 27), (50, 25), (54, 21.6), (57, 19), (61, 18.4), (64, 17)], 30, 5.6),
        stack=dict(
            back=[(20, 41), (23, 36), (28, 35), (32, 30), (36, 27), (39, 26), (45, 28), (47, 30)],
            rim=[(20, 43), (24, 43), (27, 45), (30, 49), (32, 48), (35, 45), (39, 45), (42, 41), (45, 35), (47, 31)],
            foot=[(17, 59), (24, 61), (32, 62), (40, 61), (49, 58.6)],
            sides=[(19.6, 40), (19.6, 45), (18.4, 47), (18.6, 52), (17, 54), (17.4, 59.4), (24, 61.4), (32, 62.4), (40, 61.4), (47, 60.4), (51.4, 59), (51, 56.4), (49, 55), (48.6, 52), (46.4, 50), (48.4, 44), (47.4, 41), (46.6, 37), (47.4, 35), (47.4, 29.6), (39, 26)],
            faces=[(18, 15, 4.4), (23, 25, 2.8), (29, 28, 4.6), (34, 37, 2.8), (41, 42, 1.6)], dip=0.10, shift=5, mid=0.32, step=(1.45, 2.2), rank=(1.2, 1.7),
            earth=[(0, 7.8), (0.36, 7.2), (0.5, 5.2), (0.8, 3.8), (1, 2.8)],
            near=[('low', 36, 37, 0), ('turned', 31, 39, 1), ('low', 25, 40, 1), ('stand', 38, 40, 1), ('stand', 34, 41, 0), ('stand', 20, 43, 0), ('turned', 24, 44, 1), ('tall', 28, 48, 0), ('turned', 32, 45, 1), ('sit', 36, 44, 1), ('low', 41, 34, 0)],
            ledges=[(19, 46, 0.25, 'wu.gw'), (34, 50, -0.2, 'wu.wg..uw'), (24, 49, 0.25, 'w.uw.g'), (36, 54, 0.3, 'uw.gw'), (18, 52, 0.3, 'wu..w'), (43, 49, 0.3, 'w.wu'), (27, 55, -0.25, 'wu.g')]),
        cliffs=dict(
            crest=[(0, 19), (4, 20), (7, 21), (10, 24.4), (13, 30), (15, 32)], brow=[(0, 44), (3, 41), (6, 37), (9, 37), (12, 33), (15, 33)], foot=[(0, 63), (8, 62), (16, 60)],
            sides=[(-1, 17), (4, 19), (7.4, 20), (10.4, 23.4), (13.4, 29), (15.6, 31), (15.4, 34), (14.4, 35), (14.4, 40), (12.6, 43), (13, 52), (11.4, 54), (12, 60.4), (6, 62.6), (-1, 64)],
            faces=[(-2, -2, 2.8), (3, 1, 4.0), (8, 6, 2.2), (11, 10, 1.2)], dip=0.08, shift=0),
        watchers=[(2, 20), (6, 21)],
        surf=[([(16, 60), (24, 61), (32, 62), (40, 61.6), (47, 61), (53, 59.6)], 2), ([(-1, 63), (6, 62), (13, 60)], 2)],
        banks=[dict(base=31, heads=[(47, 9, 5), (56, 10, 8), (69, 12, 11), (85, 11, 12)], lit=8.0, still=True), dict(base=33, heads=[(18, 10, 2.4), (30, 11, 3.4), (43, 11, 4.4), (56, 12, 4.4), (70, 12, 4.4)], lit=8.4)],
        tongue=dict(base=35, heads=[(56, 12, 3), (66, 12, 4), (78, 13, 5), (92, 13, 5)], slide=14),
        nest=(43, 41), away=[(45, 37), (51, 40), (56, 40), (58, 37), (55, 36), (52, 38)], plunge=[(54, 41), (56, 46), (58, 51), (59, 54)], sea=(59, 57),
        home=[(68, 48), (60, 49), (53, 46), (47, 39)],
        wheel=[('small', 60, 9, 1, 3, 0)], specks=[(54, 46, 0), (60, 52, 7)]),
}
# which of the near birds turn their heads, and when: (bird, first pose, last pose)
TURNING = [(0, 3, 9), (4, 12, 19), (6, 21, 27), (3, 8, 14)]
_STILL = {}


def still(art):
    """What never moves: (sky, sea and headland; cliffs, watchers and stack)."""
    if art in _STILL:
        return _STILL[art]
    P, A, B = PLAN[art], Tones(), Tones()
    sky(A, P['sky'])
    sea(A, P['horizon'], P['bands'])
    headland(A, *P['headland'])
    cliffs(B, P['cliffs'])
    for (x, y), (rows, legend) in zip(P['watchers'], WATCHERS):
        B.sprite(rows, x, y, legend)
    stack(B, P['stack'])
    uncross(B)
    _STILL[art] = A, B
    return _STILL[art]


def near_birds(T, P, p):
    """The birds on the near rim: a few of them turn to look the other way for a while."""
    for i, (kind, x, y, flip) in enumerate(P['stack']['near']):
        T.sprite(NEAR[kind], x, y, BIRD, flip=flip != any(i == j and a <= p <= b for j, a, b in TURNING))


def wheeling(T, P, p):
    """Birds that go once round a flat ring in a loop, high over the sea, and the far ones, two pixels each."""
    for kind, x, y, rx, ry, phase in P['wheel']:
        t = 2 * math.pi * ((p // 2 * 2 + phase) % BEATS) / BEATS
        q, w = x + rx * math.cos(t), y + ry * math.sin(t)
        left, fast = math.sin(t) > 0, abs(math.sin(t)) > 0.5
        rows = WING['glide' if fast else 'bank'] if kind == 'near' else SMALL[0 if fast else 1]
        flying(T, rows, int(round(q)), int(round(w)), flip=left)
    for x, y, phase in P['specks']:
        t = 2 * math.pi * ((p // 2 * 2 + phase) % BEATS) / BEATS
        T.sprite(TINY[0 if math.sin(t) > 0 else 1], int(round(x + 4 * math.cos(t))), int(round(y + 1.5 * math.sin(t))), WING_INK)


def frame_at(p, art):
    P = PLAN[art]
    A, B = still(art)
    T = Tones()
    over(T, A)
    come = ease(math.sin(math.pi * p / BEATS) ** 2)
    for i, b in enumerate(P['banks']):
        bank(T, b['heads'], b['base'], 0 if b.get('still') else p, lit=b['lit'], fall=0.75, seed=i)
    t = P['tongue']
    bank(T, [(x - t['slide'] * come, r, h * (0.6 + 0.4 * come)) for x, r, h in t['heads']], t['base'], 0, lit=9.2, fall=0.9, low=4.5, seed=3)
    for points, reach in P['surf']:
        surf(T, points, p, reach, seed=int(points[0][0]))
    wheeling(T, P, p)
    over(T, B)
    for points, reach in P['surf']:                                       # the swell climbs a row up the rock
        surf(T, [(x, y - 1) for x, y in points], p, 0.35, seed=int(points[0][0]))
    near_birds(T, P, p)
    x, y = P['nest']
    if p < 4 or p > 29:
        T.sprite(NEAR['stand'], x - 2, y, BIRD, flip=True)
    elif p < 6 or p > 27:
        flying(T, 'up', x + 4, y - 3)
    if 6 <= p < 17:
        q, w = at(P['away'], (p - 5) / 11)
        flying(T, 'bank' if p < 9 else 'glide' if p < 12 else 'turn' if p < 14 else 'bank' if p < 16 else 'fold', q, w, flip=p > 13)
    if 17 <= p < 21:
        flying(T, 'dive', *P['plunge'][p - 17])
    if 21 <= p < 27:
        rows = SPLASH[p - 21]
        T.sprite(rows, P['sea'][0] - len(rows[0]) // 2, P['sea'][1], inks('nl_white', light=0.6))
    if 22 <= p < 28:
        q, w = at(P['home'], (p - 21) / 7)
        flying(T, 'glide' if p < 26 else 'bank', q, w, flip=True)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'gannets')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('nl_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
