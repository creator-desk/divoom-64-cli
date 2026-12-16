"""polar-bear-shore-walk: a polar bear and her cub walk a long gravel shore on an amber evening, small under a huge sky, part of the Nunavut series on a 64x64 LED panel.

The picture. The hero is the space: a huge amber sky, lilac at the top and gold over the horizon, crossed by long level bars of cloud that the low sun lights from below. The sea under it is flat and open, with no ice anywhere, and the sun, just down behind the cloud on the left, lays
a broad gold path on it. One long curve of gravel shore sweeps from our feet round the bay to a far point, with old storm ridges, a line of dark weed and a few pale stones lying flat. On it walk a polar bear, head low on a long neck, and one cub less than half her length, gold
toward the sun and lilac in shade, with long shadows sloping away from their feet and a line of paw marks fading behind them. A near hummock of rust and gold tundra stands on the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Mother and cub walk toward the light; the cub stops to look about; the mother stops and lifts her nose to the wind; the cub trots to catch up and bumps her side, and they walk on together, off the left
edge. When both have gone the shore is empty for a moment; then they come in again round the hummock, mother first, which is where the loop began. Two small waves slide up the gravel and back, and the gold path swells and sinks slowly.

The walk. Every foot lands in one place and keeps it until it is lifted: `track` gives an animal's column in each pose, `paws` works out from it where each foot stands and the marks it leaves, and `animal` lays the legs from the hips to those feet under a body drawn by hand.

The face. The same shore lower down and the bears smaller, so that the clock has plain sky; cloud bars stay at least 2 px from any pixel the digits can light. Nothing at x 10-54 above row 28 changes.

Text: TEXT, the series' dark pair, needs nu_shore_sky at 2.0 or more behind it."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'polar-bear-shore-walk'
FRAMES, SPEED = 48, 200
META = {"title": "Waiting for Ice", "category": "nature",
        "description": "A polar bear and her cub walk a long gravel shore in Nunavut on an amber evening, small under a huge sky, beside a flat and open sea. #nunavut #polarbear #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sound blue and a date in tundra wine
TEXT = ('#0A2856', '#5E1A20')

# Ramps: shadow .. full light, 11 steps (0-10). The first group is the series'; the nu_shore_ ones are this picture's own.
pk.register_ramps({
    # tundra in rust, lichen, iron stone: plum (0-1), brown red (2-3), rust (4-5), orange (6-7), peach (8-10)
    'nu_rust': pk.make_ramp(['#30183E', '#6A3042', '#A85038', '#DA8044', '#F8B880', '#FFE6C2']),
    # tundra in gold, dwarf willow in autumn: umber violet (0-1), copper (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'nu_gold': pk.make_ramp(['#4C2A50', '#96583E', '#D8963A', '#F8C44C', '#FFE48A', '#FFF8D0']),
    # amber evening sky, deeper than nu_evening: periwinkle (0), lilac (1-2), rose (3-4), amber (5-6), gold (7-8), pale gold (9-10)
    'nu_shore_sky': pk.make_ramp(['#5E62BC', '#B08CD2', '#E88A8C', '#F5964C', '#FDB244', '#FFE08A']),
    # level cloud bars lit from below: violet (0-1), lilac (2-3), rose (4-5), coral (6-7), gold (8-9), pale gold (10)
    'nu_shore_cloud': pk.make_ramp(['#6A60AC', '#9674BA', '#D27EA6', '#F49478', '#FFC25C', '#FFEDB0']),
    # flat sea under that sky: deep blue (0-1), blue (2-3), periwinkle (4-5), rose (6), amber (7-8), gold (9-10)
    'nu_shore_sea': pk.make_ramp(['#182A62', '#2C4E96', '#5E74BA', '#C0849E', '#F8A558', '#FFDC84']),
    # gravel in that light: indigo shade (0-1), plum (2-3), rose brown (4-5), warm stone (6-7), amber cream (8-10)
    'nu_shore_gravel': pk.make_ramp(['#22255A', '#443A66', '#735470', '#AE7E76', '#EAB884', '#FFE8B8']),
    # polar bear in low amber sun: blue shade (0-2), lilac (3-4), rose pearl (5), gold (6-7), butter (8-9), warm white (10)
    'nu_shore_bear': pk.make_ramp(['#4C5CA4', '#8A8CCC', '#C8B2D2', '#F8D096', '#FFE6AA', '#FFF9DE']),
})
FINE = ('nu_shore_sky',)          # ramps laid in quarter steps; the others in half steps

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
SUN = (-0.96, -0.28)                  # toward the sun on the panel (right, down): far out on the left and low, off the panel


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


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='nu_shore_sky'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])




# ---- the sky's cloud bars, the sea and the shore

def bars(T, pieces, seed=7):
    """Long level bars of cloud, lit from below by the low sun. pieces: (base row, tone, rows): each bar is laid by hand, its rows as (first column, last column) from the lowest up; the lowest is gold, the next coral, then rose and lilac, each a step or two darker than the sky behind it."""
    for k, (base, tone, rows) in enumerate(pieces):
        for j, (a, b) in enumerate(rows):
            for x in range(max(0, a), min(N - 1, b) + 1):
                s = (8.6, 5.4, 3.9, 2.9, 2.3)[j] + tone - 0.9 * (float(vn(x, j * 2.0 + k * 7, 4.5, seed)) > 0.62)
                T.dot(x, base - j, 'nu_shore_cloud', whole(min(s, 9.4), 1))


def sea(T, P, p):
    """A flat open sea: amber under the sky's edge, then lilac and blue toward us in long level bands; and the broad gold path of the low sun in level pieces, whose brightness swells and sinks slowly, each in its own time, once a loop."""
    h = P['horizon']
    q = YY - h
    wander = 1.2 * (vn(XX / 9.0, YY * 1.3, 1.0, 4) - 0.5) * np.clip(q / 4, 0, 1)
    s = np.interp(q + wander, *zip(*P['sea']))
    n = vn(XX / 8.0, YY * 1.1, 1.0, 5)
    s = s + 0.5 * (n > 0.74) - 0.5 * (n < 0.22)
    T.put(q >= 0, 'nu_shore_sea', whole(s, 2))
    mid, (far, near) = P['path'], P['wide']
    for y in range(h, N):
        u = (y - h) / 14
        half = far + (near - far) * min(u, 1.4)
        full = (y - h) % 2 == 0                                            # every second row is one long run, those between a few short pieces
        x = mid - half * (0.75 + 0.5 * float(_hash(float(y), 1.0, 6))) * (1 if full else 0.8)
        end = mid + half * (0.75 + 0.5 * float(_hash(float(y), 2.0, 6))) * (1 if full else 0.8)
        i = 0
        while x < end:
            i += 1
            long = (5 if full else 2) + int((7 if full else 4) * float(_hash(float(y), float(i), 7)))
            gap = (1 if full else 2) + int((1 + 2 * u) * float(_hash(float(y), float(i), 8)))
            away = abs(x + long / 2 - mid) / half
            swell = 0.7 * math.sin(2 * math.pi * (p / BEATS + float(_hash(float(y), float(i), 9))))
            tone = 9.3 - 1.7 * away - 0.5 * u - 0.7 * (not full) + swell
            for c in range(round(x), min(round(x) + long, round(end) + 1)):
                if 0 <= c < N:
                    T.dot(c, y, 'nu_shore_sea', whole(max(tone, 6.5), 2))
            x += long + gap


class Shore:
    """The gravel shore, laid out once: its waterline by hand as (column, row) points from near us round the bend to the far point; `far` is the distance of each pixel from the waterline measured in the shore's own scale, which shrinks toward the horizon, so that
    every ridge of gravel follows the one long curve; `at` is the place along the curve, 0 near us to 1 at the far point."""

    def __init__(self, P):
        h = P['horizon']
        L = along(P['waterline'], 30)
        self.land = poly(list(map(tuple, L)) + P['inland'] + [(N + 3, N + 3), (-4, N + 3)])
        scale = np.maximum(L[:, 1] - h + 1.0, 0.8)
        d = np.hypot((XX[..., None] - L[:, 0]) * 0.42, YY[..., None] - L[:, 1]) / scale
        self.far = d.min(-1)
        self.at = d.argmin(-1) / (len(L) - 1)
        self.size = np.clip((YY - h) / (N - h), 0, 1)


def reach(at, p):
    """How far up the gravel the sea stands at pose p, in the shore's own scale: two small waves a loop slide up quickly and back slowly, running along the shore."""
    u = np.mod(2 * p / BEATS - 0.55 * at + 0.15, 1)
    return 0.02 + 0.17 * np.where(u < 0.3, ease(u / 0.3), 1 - ease((u - 0.3) / 0.7))


def gravel(T, S, P, p):
    """The shore itself: ridges of gravel thrown up by old storms, each with a lit brow, parallel to the sea; a wet strip the waves have just left; a thin pale edge of foam; a broken line of dark weed; a few pale stones lying flat."""
    d, size = S.far, S.size
    grain = vn(XX, YY * 1.5, 1.5, 12)
    broad = vn(XX / 2.4, YY, 3.0, 3)
    s = np.interp(d, *zip(*P['ridges'])) + 0.9 * (grain > 0.76) * (0.4 + size) - 0.5 * (grain < 0.2) * (0.4 + size) + 0.8 * (broad - 0.5)
    s = s + 1.5 * np.exp(-((S.at - 0.60) / 0.16) ** 2) * np.exp(-(d / 1.3) ** 2) * (0.5 + vn(XX, YY, 2.4, 15))      # the bend faces the low sun
    T.put(S.land, 'nu_shore_gravel', whole(s, 2))
    wet = np.max([reach(S.at, p - k) - 0.006 * k for k in range(9)], axis=0)
    T.put(S.land & (d < wet + 0.035), 'nu_shore_sea', whole(4.6 + 1.4 * (vn(XX / 3.0, YY * 2, 1.0, 8) > 0.6) - 1.2 * (d > wet), 2))
    up = S.land & (d < reach(S.at, p))
    T.put(up, 'nu_shore_sea', 5.0)
    water = up | ~S.land
    edge = np.zeros((N, N), bool)
    edge[:-1] |= water[:-1] & ~water[1:]
    edge[:, :-1] |= water[:, :-1] & ~water[:, 1:] & (YY[:, :-1] > P['horizon'] + 4)
    T.put(edge & (YY > P['horizon'] + 1), 'nu_shore_sea', whole(9.6 - 2.0 * (vn(XX, YY, 2.6, 9) > 0.5) - 1.6 * (vn(XX, YY, 2.6, 9) > 0.66), 1))
    weed = S.land & (np.abs(d - P['weed'] - 0.05 * (vn(XX, YY, 5.0, 2) - 0.5)) < 0.028) & (vn(XX / 1.6, YY, 1.6, 21) > 0.33) & (YY > P['horizon'] + 3)
    T.put(weed, 'nu_rust', whole(1.2 + 1.4 * (vn(XX, YY, 1.3, 22) > 0.6), 1))
    for x, y, rows in P['stones']:
        T.sprite(rows, x, y, dict(W=('nu_shore_gravel', 7.6), w=('nu_shore_gravel', 6.0), b=('nu_shore_gravel', 4.0), d=('nu_shore_gravel', 0.8)))


def hidden(P):
    """The pixels the near hummock covers."""
    xs = np.arange(0, N + 12, 0.25)
    ys = np.interp(xs, *zip(*P['fold'])) + 0.9 * (vn(xs, 0 * xs, 1.5, 41) - 0.5)
    return (YY >= np.floor(np.interp(XX, xs, ys) + 0.5)) & (XX >= P['fold'][0][0])


def fold(T, P):
    """A near fold of the shore on the right, in front of the bears' way: a low round hummock under long level mats of rust and gold tundra, thinning to bare dark earth toward us; only its brow takes the sun."""
    xs = np.arange(0, N + 12, 0.25)
    ys = np.interp(xs, *zip(*P['fold'])) + 0.9 * (vn(xs, 0 * xs, 1.5, 41) - 0.5)
    on = hidden(P)
    deep = np.hypot(XX[..., None] - xs, YY[..., None] - ys).min(-1)        # how far in from the brow
    T.put(on, 'nu_shore_gravel', whole(1.6 + 0.9 * (vn(XX, YY * 1.5, 2.2, 31) > 0.66) - 0.7 * (vn(XX, YY * 1.5, 2.2, 33) > 0.66), 1))
    patch, tuft = vn(XX / 1.7, YY, 1.9, 44), vn(XX / 1.3, YY, 1.2, 46)
    s = np.interp(deep, (0, 1.0, 2.5, 5, 9, 14), (5.4, 4.2, 3.6, 2.8, 2.0, 1.2)) + 0.9 * (tuft > 0.64) - 0.9 * (tuft < 0.3)
    mat = on & (vn(XX / 1.5, YY, 2.1, 43) > np.interp(deep, (0, 4, 8, 14), (0.0, 0.16, 0.40, 0.62)))
    T.put(mat, 'nu_rust', whole(s, 1))
    T.put(mat & (patch > 0.66), 'nu_gold', whole(np.maximum(s - 0.6, 0.6), 1))


# ---- the bears. Body rows by hand, all facing left toward the sun; the legs are laid from the hips to feet that keep their own place on the gravel.
# w fur, h the ear, e the eye, k the nose

MOTHER = {
    'walk': ['...........wwww...',
             '...h...wwwwwwwwww.',
             '..wwwwwwwwwwwwwwww',
             '..ewwwwwwwwwwwwwww',
             'wwwwwwwwwwwwwwwwww',
             'kww..wwwwwwwwwwwww',
             '......wwwwwwwwwwww'],
    'lift': ['...........wwww...',
             '..wwh.wwwwwwwwwww.',
             'wwewwwwwwwwwwwwwww',
             'kwwwwwwwwwwwwwwwww',
             '...wwwwwwwwwwwwwww',
             '.....wwwwwwwwwwwww',
             '......wwwwwwwwwwww'],
    'nose': ['kw................',
             'wwewh......www....',
             '.wwwwww.wwwwwwww..',
             '..wwwwwwwwwwwwwww.',
             '..wwwwwwwwwwwwwwww',
             '...wwwwwwwwwwwwwww',
             '.....wwwwwwwwwwwww',
             '......wwwwwwwwwwww'],
}
CUB = {
    'walk': ['.h.h....',
             '.wwwwww.',
             'wwewwwww',
             'kwwwwwww',
             '...wwwww'],
    'up': ['.h.h....',
           'wwewwww.',
           'kwwwwwww',
           '.wwwwwww',
           '...wwwww'],
}
MOTHER_SMALL = {
    'walk': ['.......wwwwww.',
             '...w.wwwwwwwww',
             '.wwwwwwwwwwwww',
             'wwewwwwwwwwwww',
             'kww.wwwwwwwwww'],
    'lift': ['..w.....www...',
             '.wwww.wwwwwww.',
             'wwewwwwwwwwwww',
             'kwwwwwwwwwwwww',
             '...wwwwwwwwwww',
             '....wwwwwwwwww'],
    'nose': ['kw............',
             'wwew....www...',
             '.wwwwwwwwwwww.',
             '..wwwwwwwwwwww',
             '...wwwwwwwwwww',
             '....wwwwwwwwww'],
}
CUB_SMALL = {
    'walk': ['.w.w..',
             'wwwwww',
             'wwewww',
             'kwwwww'],
    'up': ['.w.w..',
           'wewww.',
           'kwwwww',
           '.wwwww'],
}
# legs: rows; for each, near fore, near hind, far fore, far hind: (hip column, width); how far ahead of the hip a foot lands, how far it goes back a pose; poses in a cycle; when each foot lands
BUILD = {'mother': dict(body=MOTHER, legs=4, hips=((6, 3), (14, 3), (8, 2), (13, 2)), ahead=3, cycle=4, lands=(2, 1, 0, 3)),
         'mother small': dict(body=MOTHER_SMALL, legs=4, hips=((4, 2), (11, 3), (6, 1), (10, 1)), ahead=3, cycle=4, lands=(2, 1, 0, 3)),
         'cub': dict(body=CUB, legs=2, hips=((2, 2), (6, 2), (4, 1), (5, 1)), ahead=2, cycle=2, lands=(0, 1, 1, 0)),
         'cub small': dict(body=CUB_SMALL, legs=2, hips=((1, 1), (3, 2), (2, 1), (4, 1)), ahead=1, cycle=2, lands=(0, 1, 1, 0))}


def track(start, moves, wide):
    """The left column of an animal `wide` px long at each pose of a loop, and the steps it has taken by then: start, its column in pose 0; moves: the columns it goes on (to the left) between each pose and the next. Once the whole animal is off the left edge it is put
    back on the right, one lap (the sum of its moves) away, behind the hummock, so that the last pose leads into the first."""
    xs, steps, x, n = [], [], start, 0
    for m in moves:
        xs.append(x + (sum(moves) if x <= -wide else 0))
        steps.append(n)
        x -= m
        n += m > 0
    return xs, steps


def paws(kind, start, moves):
    """Where the four feet of an animal are at each pose, as (panel column, rows off the ground), and the marks they leave, as (panel column, 1 for a far foot, pose in which the foot left it). A foot lands `ahead` columns in front of its hip and keeps that
    place on the gravel until it is lifted; a walking bear has three feet down, a trotting cub steps from one pair to the other. Worked out over two laps, so that the marks and feet of pose 0 follow from the last pose."""
    B = BUILD[kind]
    wide, lap = len(B['body']['walk'][0]), sum(moves)
    xs, n, x = [], [], start + lap
    for m in moves * 2:
        xs.append(x)
        n.append(n[-1] + (xs[-2] != x) if n else 0)
        x -= m
    stride = B['cycle']
    last, feet, marks = [None] * 4, [], []
    for p, x in enumerate(xs):
        now = []
        for i, ((hip, _), due) in enumerate(zip(B['hips'], B['lands'])):
            phase = (n[p] - due) % stride
            new = p == 0 or n[p] != n[p - 1]
            if stride == 4 and phase == 3:                                 # in the air, or set down under the hip if she stops here
                if new and last[i] is not None:
                    marks.append((last[i], i, p))
                last[i] = None
                going = moves[p % len(moves)] > 0
                now.append((x + hip - 1, 1) if going else (x + hip, 0))
                continue
            if new and phase == 0 or last[i] is None:
                if last[i] is not None:
                    marks.append((last[i], i, p))
                last[i] = x + hip - B['ahead'] + 3 * phase
            now.append((last[i], 0))
        feet.append(now)
    poses = len(moves)
    home = [lap if x <= -wide else 0 for x in xs[poses:]]
    feet = [[(c + home[p], up) for c, up in feet[poses + p]] for p in range(poses)]
    return feet, sorted({(c - (p < poses) * lap + d, int(i > 1), p % poses) for c, i, p in marks for d in (0, lap)})


def animal(kind, pose, x, feet):
    """The outline of an animal at pose `pose`: {(column, rows above the ground): letter}, the far legs as f, the near ones as n."""
    B = BUILD[kind]
    rows, legs = B['body'][pose], B['legs']
    out = {}
    order = (2, 3, 0, 1)
    for i in order:
        (hip, wide), (foot, up) = B['hips'][i], feet[i]
        for j in range(legs - up):
            u = (j + 1) / (legs - up)
            c = math.floor(x + hip + (foot - x - hip) * u + 0.5)
            for w in range(wide):
                out[c + w, legs - 1 - j] = 'n' if i < 2 else 'f'
        if i < 2 and wide > 2:
            out[foot - 1, up] = 'n'                                        # the broad paw
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                out[x + i, legs + len(rows) - 1 - j] = ch
    return out


def in_one(shape, foot, cover):
    """What shows of an outline beside the hummock: its largest joined piece, so that no loose paw or ear tip floats at the hummock's edge; nothing at all until three columns of it are clear."""
    left = {(c, h) for c, h in shape if not (0 <= c < N and cover[foot - h, c])}
    best = set()
    while left:
        piece, edge = set(), [min(left)]
        while edge:
            q = edge.pop()
            if q in left:
                left.remove(q)
                piece.add(q)
                edge += [(q[0] + i, q[1] + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
        best = max(best, piece, key=len)
    return {q: ch for q, ch in shape.items() if q in best} if len({c for c, _ in best if c < N}) > 2 else {}


def shadow(T, shape, foot, only, slant=1.5, fall=0.5):
    """The long shadow of an animal, thrown to the right and toward us by the low sun over the sea: every pixel of the outline laid along the ground, so that it slopes away from the feet."""
    on = set()
    for (c, h) in shape:
        for k in range(3):
            g = h + k / 3
            on.add((math.floor(c + slant * g + 0.5), math.floor(foot + fall * g + 0.5)))
    for x, y in sorted(on):
        if 0 <= x < N and 0 <= y < N and T.names[T.name[y, x]] in only:
            T.step[y, x] = 0.5 + 0.42 * T.step[y, x]


def bear(T, shape, foot):
    """Colour an outline: gold and cream along the back, the brow and every edge toward the sun, rose low on the flank, lilac and blue on the belly, the rump's end and the far legs."""
    fur = {q for q, ch in shape.items() if ch in 'wnhek'}
    for (c, h), ch in shape.items():
        y = foot - h
        if ch == 'f':
            s = 2.4
        elif ch == 'e' or ch == 'k':
            T.dot(c, y, 'nu_rust', 0.3)
            continue
        else:
            over = next((q for q in range(12) if (c, h + q + 1) not in fur), 0)
            ahead = next((q for q in range(24) if (c - q - 1, h) not in fur), 0)
            s = 9.4 - 0.75 * over - 0.14 * ahead + 0.8 * (ahead == 0)
            if (c + 1, h) not in fur:
                s -= 2.0
            s = max(s, 4.0)
            if ch == 'n':
                s = 7.6 if ahead == 0 else 5.0
            if ch == 'h':
                s = 5.4
        T.dot(c, y, 'nu_shore_bear', whole(s, 1))


def prints(T, marks, p, foot):
    """The line of small paw marks behind an animal: a dark dent wherever a foot has been, the far feet's a row higher than the near ones', fading as the poses go by."""
    for x, back, left in marks:
        age = (p - left) % BEATS
        if age < 16 and 0 <= x < N and T.names[T.name[foot - back, x]] == 'nu_shore_gravel':
            T.step[foot - back, x] = max(0.4, T.step[foot - back, x] - whole(2.2 * (1 - age / 16), 2))


STONES = {'long': ['.wWWw..', 'bbwwwbb', '..dddd.'], 'flat': ['.wWw', 'bbbb', '.ddd'], 'chip': ['Ww.', 'bbb']}
PLAN = {
    True: dict(
        sky=[(0, 0.25), (6, 1.25), (13, 2.75), (21, 4.75), (28, 6.5), (33, 7.75)], glow=(15, 33, 20, 1.2, 0.55),
        bars=((7, -1.6, ((0, 17), (0, 24), (0, 13))), (13, -1.0, ((29, 58), (24, 63), (33, 63), (43, 63), (50, 60))), (18, -0.4, ((8, 25), (3, 30), (10, 21))), (21, -0.2, ((41, 55), (38, 60), (45, 53))),
              (25, 0.0, ((0, 14), (0, 18), (0, 11), (0, 6))), (27, 0.2, ((30, 63), (26, 63), (37, 59), (44, 55))), (30, 0.8, ((12, 33), (20, 38)))),
        horizon=33, sea=((0, 6.8), (2, 5.8), (5, 4.6), (9, 3.6), (16, 3.0)), path=15, wide=(7, 10),
        waterline=[(-3, 50.4), (10, 48.8), (24, 46.4), (36, 43.4), (45, 40.4), (49, 38), (46, 36), (38, 34.9), (28, 34.2), (22, 33.6)], inland=[(22, 33.2), (34, 32.6), (46, 31.8), (56, 31.0), (N + 3, 30.4)],
        ridges=((0, 2.4), (0.18, 2.6), (0.24, 3.6), (0.27, 2.2), (0.42, 3.2), (0.50, 4.2), (0.55, 2.8), (0.80, 2.8), (0.90, 3.8), (0.97, 2.4), (1.4, 3.0)), weed=0.25,
        stones=((3, 61, STONES['long']), (40, 62, STONES['flat']), (21, 60, STONES['chip'])),
        fold=((48, 66), (51, 61.6), (54.4, 56), (56, 51.4), (58, 48), (61, 45.8), (66, 44.6), (76, 44)),
        foot=56, mother='mother', cub='cub', start=(22, 44),
    ),
    False: dict(
        sky=[(0, 0.25), (4, 2.0), (14, 3.75), (24, 5.25), (32, 6.5), (37, 7.25)], glow=(13, 37, 17, 0.8, 0.5),
        bars=((3, -1.6, ((0, 13), (0, 18), (0, 9))), (11, -1.2, ((56, 63), (53, 63), (58, 63))), (20, -0.4, ((0, 8), (0, 11), (0, 5))), (23, -0.2, ((55, 63), (53, 63), (57, 63), (60, 63))),
              (29, 0.2, ((26, 63), (21, 63), (33, 63), (46, 61))), (30, 0.2, ((0, 13), (0, 17), (0, 8))), (34, 0.8, ((9, 31), (16, 37)))),
        horizon=37, sea=((0, 6.6), (2, 5.4), (5, 4.2), (9, 3.2), (14, 2.6)), path=13, wide=(6, 8),
        waterline=[(-3, 52.4), (10, 51), (24, 49), (36, 46.6), (45, 44), (49, 41.8), (46, 40), (38, 38.9), (28, 38.2), (22, 37.6)], inland=[(22, 37.2), (34, 36.6), (46, 35.8), (56, 35.0), (N + 3, 34.4)],
        ridges=((0, 2.2), (0.18, 2.2), (0.24, 3.2), (0.27, 2.0), (0.42, 2.8), (0.50, 3.8), (0.55, 2.4), (0.80, 2.4), (0.90, 3.4), (0.97, 2.1), (1.4, 2.6)), weed=0.25,
        stones=((3, 62, STONES['long']), (38, 63, STONES['flat']), (21, 61, STONES['chip'])),
        fold=((47, 66), (50, 62.4), (53.4, 57), (55, 53), (57.4, 50), (61, 48), (66, 47), (76, 46.6)),
        foot=57, mother='mother small', cub='cub small', start=(22, 42),
    ),
}
# the walk, pose by pose: the columns each goes on before the next pose, and what its head does
M_MOVES = [3, 3] + [0] * 5 + [3] * 25
M_POSE = ['walk'] * 3 + ['lift', 'nose', 'nose', 'lift'] + ['walk'] * 25
C_MOVES = [0, 0, 4, 4, 4, 4, 0, 0] + [3] * 24
C_POSE = ['walk', 'up'] + ['walk'] * 4 + ['up', 'up'] + ['walk'] * 24


def scene(art, p=0, bears=True):
    P = PLAN[art]
    T = Tones()
    S = Shore(P)
    sky(T, P['sky'], P['glow'])
    bars(T, P['bars'])
    sea(T, P, p)
    gravel(T, S, P, p)
    uncross(T)
    if bears:
        film_ = []
        for kind, start, moves, poses, low in ((P['mother'], P['start'][0], M_MOVES, M_POSE, 0), (P['cub'], P['start'][1], C_MOVES, C_POSE, 1)):
            xs, _ = track(start, moves, len(BUILD[kind]['body']['walk'][0]))
            feet, marks = paws(kind, start, moves)
            prints(T, marks, p, P['foot'] + low)
            at = xs[p]
            film_.append((in_one(animal(kind, poses[p], at, feet[p]), P['foot'] + low, hidden(P)), P['foot'] + low))
        for shape, foot in film_:
            shadow(T, shape, foot + 1, ('nu_shore_gravel', 'nu_rust'))
        (her, low), (cub, near) = film_
        bear(T, her, low)
        for c, h in cub:                                                   # a soft dark seam where the cub stands in front of her, or the two melt into one
            for q in ((c - 1, h), (c, h + 1), (c - 1, h + 1), (c + 1, h + 1)):
                if q not in cub and her.get((q[0], q[1] + low - near), '.') in 'wn':
                    T.dot(q[0], near - q[1], 'nu_shore_bear', 3.0)
        bear(T, cub, near)
    fold(T, P)
    return T


def frame_at(p, art, **kw):
    im = np.zeros((N, N, 3))
    scene(art, p, **kw).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shore walk')


if __name__ == '__main__':
    skies = {'amber evening': [(y, pk.shade('nu_shore_sky', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
