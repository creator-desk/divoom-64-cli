"""channel-islands-fox: Channel Islands, part of the California series.

The picture. A clear golden afternoon late in spring on the Channel Islands. A great green headland sweeps in from the right and
drops sheer to the Pacific in broken bands of rose-tan and ochre rock, with violet shade in its gullies. We stand on the slope
beside it. A thin pale trail runs along the brink and climbs away over the headland's back. The last wildflowers stand in three
unlike clumps: shaggy yellow giant coreopsis on stubby trunks, lilac island flowers, and a few orange poppies. Out in the blue
water lies a long dark islet pierced by a tall opening, with sea, horizon and sky showing through it.

Something alive. One island fox, 13 px long: grey back, rust on its neck, legs and ears, white chin and chest, and a black-tipped
tail carried low. One far gull.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the fox trotting along the brink, the blue
water behind it. It stops, lifts its nose over the sea, and trots on out of sight behind the lilac clump; another comes out from
behind the coreopsis and reaches the first one's place as the loop closes. One slow wave of wind runs over the grass and flowers.
One swell pushes white water through the arch and drains away.

The face. The clock and the date sit on plain afternoon sky. The headland climbs only in the right side column, and nothing at
x 10-54 above row 28 changes.

The ca_* ramps, the text pair and the helpers come from yosemite_falls_spring.py; the ca_isle_* ramps are this picture's own.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'channel-islands-fox'
FRAMES, SPEED = 48, 200
META = {"title": "Channel Islands", "category": "nature",
        "description": "Late wildflowers dot a green sea cliff on the Channel Islands, where a small island fox trots the trail above a "
                       "rock arch in blue water. #california #islandfox #pixelart"}
TEXT = ('#2C1660', '#581E08')         # the series' day pair: a jacaranda-violet clock and a cinnamon date

pk.register_ramps({
    # from the series: Pacific (deep blue 0-2, sea blue 3-4, aqua 5-6, silver 7-8, gold shine 9-10), meadow, foam and sand
    'ca_sea': pk.make_ramp(['#0C2250', '#155488', '#2F8CB0', '#7CBCD0', '#DCD8DC', '#FFE4AC']),
    'ca_meadow': pk.make_ramp(['#143A4C', '#1E6450', '#3E9444', '#8CC040', '#D2DC58', '#FFF4A4']),
    'ca_mist': pk.make_ramp(['#5468A0', '#8498C4', '#B4C4DC', '#DCE2EA', '#F8ECDC', '#FFFAEA']),
    'ca_sand': pk.make_ramp(['#4A3458', '#846070', '#B89078', '#DCBC84', '#F4DEA4', '#FFF6D4']),
    'ca_bark': pk.make_ramp(['#2A1238', '#5A2438', '#93402E', '#C46C3C', '#EAA468', '#FFE0A8']),
    # this picture's own. A golden afternoon with no rose in it: clear blue (0-3), pale blue (4-5), cream (6-7), warm gold (8-10)
    'ca_isle_sky': pk.make_ramp(['#4A8CCC', '#74AEDE', '#A4CCE4', '#D8E2D4', '#FBE2A8', '#FFF0C4']),
    # the cliff's two rocks, which share their violet shade (0-3): rose-tan and ochre, gold where the sun is full on them
    'ca_isle_rose': pk.make_ramp(['#33224E', '#5C3E6C', '#94607A', '#CC8C7C', '#EEB890', '#FFE2B4']),
    'ca_isle_ochre': pk.make_ramp(['#38264C', '#664664', '#A06E5C', '#D09C54', '#F0C670', '#FFEAB0']),
    # the islet, darker and browner: violet shade (0-3), brown (4-5), tan (6-7), pale lichen (8-10)
    'ca_isle_dark': pk.make_ramp(['#2A2046', '#4A3858', '#765862', '#A67E6C', '#D6B084', '#F2DCAC']),
    # flowers: coreopsis yellow, poppy orange, island lilac
    'ca_isle_gold': pk.make_ramp(['#5E3A20', '#9C6420', '#DC9C1C', '#FFC824', '#FFE45C', '#FFF6B4']),
    'ca_isle_poppy': pk.make_ramp(['#6C2030', '#A83422', '#E05C1C', '#FF8A28', '#FFB24C', '#FFDC94']),
    'ca_isle_lilac': pk.make_ramp(['#3A2870', '#6648A4', '#9470CC', '#BC98E4', '#DCC0F4', '#F8E8FC']),
})
FINE = ('ca_isle_sky',)               # laid in quarter steps; the others in half steps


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



# ---- the water and the arch

def sea(T, hor, near):
    """The Pacific below its horizon row: deep blue far out, aqua toward `near`, broken by long level bars that grow toward us."""
    d = YY - hor
    t = d / (near - hor)
    s = 2.9 + 0.5 * (d < 1) + 2.5 * np.clip(t, 0, 1.2) ** 1.5
    n = np.clip(t, 0, 1)
    bar = vn(XX * (0.26 - 0.14 * n), YY, 1.15, 5) - 0.5
    T.put(d >= 0, 'ca_sea', whole(np.clip(s + (1.0 + 1.2 * n) * bar, 1, 6.6), 2))


def islet(T, I):
    """The dark islet with its tall opening: flat leaning faces, one tone each, pale with lichen along its top. I: its faces as
    (corners, ramp, step), the opening's corners, the side of the rock that shows inside it, and the top's (x, row) line."""
    hole = poly(I['hole'])
    rock = np.zeros((N, N), bool)
    for pts, ramp, step in I['faces']:
        on = poly(pts) & ~hole
        rock |= on
        T.put(on, ramp, whole(np.clip(step + 1.1 * (vn(XX + 0.5 * YY, YY * 0.8, 2.2, 8) - 0.5), 0, 10), 2))
    top = rock & ~np.roll(rock, 1, 0) & (YY < I['cap'])
    T.put(top, 'ca_isle_ochre', whole(np.where(XX < I['turn'], 7.6, 6.2)))
    inside = poly(I['inside']) & ~hole & rock
    T.put(inside, 'ca_isle_dark', 1.0)
    wet = rock & (YY >= I['foot'] - 2 * vn(XX, 0 * XX, 2.2, 3))
    T.put(wet, 'ca_isle_dark', 0.4)
    return rock


def surge(t):
    """The swell's white water at time t (0..1 of the loop): how full the opening is with it."""
    return float(np.interp(t, [0.22, 0.38, 0.46, 0.78], [0, 1, 1, 0]))


def foam(T, spots, full):
    """White water: (x, row, half length, how full the swell must be before it shows, step)."""
    for x, y, half, when, step in spots:
        if full < when:
            continue
        grow = min(1.0, 0.45 + 0.55 * (full - when) / max(0.05, 1 - when)) if when > 0 else 1.0
        h = half * grow
        fade = 1.8 * (1 - grow)
        for i in range(int(round(x - h)), int(round(x + h)) + 1):
            T.dot(i, y, 'ca_mist', step - fade - (1.6 if abs(i - x) > h - 1 else 0) - 3.4 * (when > 0 and _hash(i // 2, y, 3) > 0.62))


# ---- the headland

BEDS = [(3.0, 'rose', 0.2), (1.2, 'ochre', 1.6), (2.4, 'rose', -0.8), (1.0, 'rose', -2.2), (3.4, 'ochre', 0.8), (1.6, 'rose', 0.0),
        (1.0, 'ochre', -1.8), (2.6, 'ochre', 1.2), (2.2, 'rose', -0.4), (1.0, 'rose', -2.4), (3.0, 'ochre', 0.4), (2.0, 'rose', 0.8)]


def cliff(T, C):
    """The sheer face between the brink and the sea. C: its corners (pts), the brink's line, its ribs by hand as (x at the brink, tone),
    each running down to the next, how far a rib leans a row, how the beds dip, and its foot."""
    on = poly(C['pts'])
    brink = np.interp(XX, *zip(*C['brink']))
    d = YY - brink
    u = XX + C['lean'] * d + 1.3 * (vn(XX, YY, 3.4, 21) - 0.5)
    xs = np.array([r[0] for r in C['ribs']])
    i = np.clip(np.searchsorted(xs, u, side='right') - 1, 0, len(xs) - 1)
    tone = np.array([r[1] for r in C['ribs']])[i]
    for x, y0, y1, w, t in C['clefts']:                             # gullies that start and end part-way down
        c = x - C['lean'] * (YY - y0) + 1.2 * (vn(0 * XX, YY, 3.0, 40 + x) - 0.5)
        wide = w * np.clip((YY - y0 + 1) / 4, 0, 1)
        tone = np.where((YY >= y0) & (YY <= y1) & (np.abs(XX - c) <= wide), t, tone)
    level = YY + C['dip'] * XX + 1.5 * (_hash(i, 0, 9) - 0.5) + C['bed0']       # the beds are broken from one rib to the next
    edges = np.cumsum([0] + [b[0] for b in BEDS])
    k = np.searchsorted(edges, np.mod(level, edges[-1]), side='right') - 1
    off = np.array([b[2] for b in BEDS])[k]
    lit = np.clip((tone - 2) / 4, 0.35, 1)
    s = tone + off * lit - 0.035 * d + 0.8 * (vn(XX, YY * 1.5, 1.8, 33) - 0.5)
    ochre = np.array([b[1] == 'ochre' for b in BEDS])[k]
    for name in ('rose', 'ochre'):
        T.put(on & (ochre == (name == 'ochre')), 'ca_isle_' + name, whole(np.clip(s, 0.6, 9.4), 1))
    return on


def grass(T, on, s):
    T.put(on, 'ca_meadow', whole(np.clip(s, 1.4, 8.6), 2))


def headland(T, H):
    """The headland's green back, its cliff below, and the trail over it."""
    rock = cliff(T, H)
    crest = curve(H['crest'], XX)
    brink = np.interp(XX, *zip(*H['brink']))
    rag = np.round(1.4 * vn(XX, 0 * XX, 1.6, 3) - 0.2)           # grass hangs over the brink in uneven tongues
    on = (XX >= H['tip']) & (YY >= np.round(crest)) & (YY <= np.round(brink) + rag)
    v = np.clip((YY - crest) / np.maximum(2, brink - crest), 0, 1)
    swale = sum(a * np.exp(-((XX - x - lean * (YY - crest)) / w) ** 2) for x, lean, w, a in H['swales'])
    s = 6.7 - 1.9 * v + swale + 0.9 * (vn(XX * 0.7, YY, 1.7, 14) - 0.5) + 0.9 * (YY - np.round(crest) < 1)
    grass(T, on, s)
    for x, y in H['bloom']:
        T.dot(x, y, 'ca_isle_gold', 6.4)
        T.dot(x + 1, y, 'ca_isle_gold', 5.0)
    for (x0, y0), (x1, y1) in zip(H['trail'], H['trail'][1:]):
        n = int(2 * max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            T.dot(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, 'ca_sand', 7.6)
    return rock, on


def slope(T, S):
    """The near slope: a ragged lip of grass at the brink, the trail behind it and the meadow falling toward us."""
    top = np.round(np.interp(XX, *zip(*S['top'])))
    d = YY - top
    tuft = _hash(XX, 0, 5) > 0.55
    on = (d >= 0) | ((d == -1) & tuft)
    s = np.interp(d, [-1, 0, 4, 10, 22], [7.2, 6.4, 6.4, 4.8, 3.0])
    blade = vn(XX + 0.25 * YY, YY * 0.42, 1.5, 6) - 0.5                  # upright grass, gold at its tips
    s = s + 2.6 * blade + 1.6 * (vn(XX + 1.4 * YY, YY, 9, 12) - 0.5)
    grass(T, on, s)
    wide = S['trail']
    path = (d >= 1) & (d <= wide)
    T.put(path, 'ca_sand', whole(np.where(d == 1, 8.4, 7.2) + 1.2 * (vn(XX, YY, 2.4, 17) - 0.5), 2))
    T.put((d == wide + 1), 'ca_meadow', whole(3.4 + 2.2 * vn(XX, 0 * XX, 1.4, 4), 2))


# ---- the flowers, drawn by hand

# coreopsis heads, shaggy and unlike: w pale tip, y petal in the sun, o petal in shade, b the brown-gold heart
HEADS = [['..yw.', 'ywyyw', 'yybby', 'oyboy', '.oo.o'],
         ['.wy.y', 'wyyyy', '.ybby', 'yoboo', 'o.oo.'],
         ['.yw.', 'yyyy', 'obby', '.ooo'],
         ['yw.y', 'yyby', '.boo', 'oo..'],
         ['.wy', 'yby', 'oo.']]
HEAD_INK = dict(w=('ca_isle_gold', 8.6), y=('ca_isle_gold', 6.4), o=('ca_isle_gold', 4.4), b=('ca_isle_gold', 2.0))
# a spent head going to seed
SPENT = ['.oo.', 'obbo', '.bo.']
# poppies: cups seen from the side; p lit, q body, r shade
POPPIES = [['p.q', 'pqq', 'qqr', '.r.'], ['pq.', 'pqr', 'qr.'], ['pq', 'qr']]
POPPY_INK = dict(p=('ca_isle_poppy', 7.6), q=('ca_isle_poppy', 5.6), r=('ca_isle_poppy', 3.0))
# lilac heads: round and loose; l light, m bloom, n shade, g the gold heart
LILACS = [['.ll.', 'lmlm', 'mgmn', '.nn.'], ['ll.', 'mlm', 'ngn'], ['.lm', 'lmn', 'mn.'], ['lm', 'mn']]
LILAC_INK = dict(l=('ca_isle_lilac', 8.4), m=('ca_isle_lilac', 6.2), n=('ca_isle_lilac', 3.6), g=('ca_isle_gold', 6.0))


def bush(T, rounds, ramp='ca_meadow', low=1.2, high=5.0):
    """A leafy mound of overlapping tufts (x, row, half width, half height), far ones first, lit at the upper left, with a ragged edge."""
    for i, (cx, cy, rx, ry) in enumerate(rounds):
        x, y = (XX - cx) / rx, (YY - cy) / ry
        r = np.hypot(x, y) + 0.45 * (_hash(XX, YY, 50 + i) - 0.5)
        s = low + (high - low) * np.clip(0.5 - 0.42 * x - 0.5 * y, 0, 1) + 1.2 * (_hash(XX, YY, 60 + i) - 0.5)
        T.put(r <= 1, ramp, whole(s))


def trunks(T, lines):
    """Stubby coreopsis trunks: (x, row, x, row) from the crown down to the ground, 3 px thick, lit on the left."""
    for x0, y0, x1, y1 in lines:
        for j in range(int(y0), int(y1) + 1):
            x = x0 + (x1 - x0) * (j - y0) / max(1, y1 - y0)
            T.dot(x, j, 'ca_bark', 5.8)
            T.dot(x + 1, j, 'ca_bark', 4.0)
            T.dot(x + 2, j, 'ca_bark', 2.0)


def lay_flowers(T, beds, blow):
    """The heads of one clump: (x, row, kind, number). blow(x): how many pixels the wind leans a head at column x."""
    for x, y, kind, n in beds:
        rows, ink = {'c': (HEADS, HEAD_INK), 's': ([SPENT], HEAD_INK), 'p': (POPPIES, POPPY_INK), 'l': (LILACS, LILAC_INK)}[kind]
        rows = rows[n]
        T.sprite(rows, x + blow(x), y + len(rows) - 1, ink)


# ---- what is alive

# the fox, facing left: h pale rim of the grey back, g grey, d dark saddle, r rust, e rust in shade, w white, k black, i the ear's inside
TORSO = ['..r..r.......',
         '..ggrr.......',
         '.ggkgr.hh....',
         'kwwwrrhggh...',
         '..wwrrggggh..',
         '...wrrgrrdhh.']
FOX = {
    'a': TORSO + ['...rr.erre.gg', '..rr.e..er.kk', '..r..e..e.r..'],
    'b': TORSO + ['...rr..er..gg', '...r.e.re..kk', '....re.re....'],
    'c': TORSO + ['...rre.rr..gg', '..e..rr.e..kk', '..e...r..e...'],
    'd': TORSO + ['...rr..er..gg', '...er..er..kk', '...er..er....'],
    'stand': TORSO + ['...rr..er..gg', '...r.e.re..kk', '...r.e.r.e...'],
    'sniff': ['k...r........',
              'wwgg.r.......',
              '.wwkgr.......',
              '..wggr.hh....',
              '..wwrrhggh...',
              '...wrrggggh..',
              '...wrrgrrdhh.', '...rr..er..gg', '...r.e.re..kk', '...r.e.r.e...']}
FOX_INK = dict(h='#A9A4AC', g='#75707E', d='#4A465C', r='#C8642C', e='#87402C', w='#FFF4E4', k='#1E1A2C', i='#E8A070')
# the fox's day: (from this pose on, its column, its drawing); the gait a b c d is 2 px a pose
GAIT = 'abcd'


def fox_at(p, F):
    """Where the fox is at pose p: (column, drawing). It trots from F['at'], stops over the sea and goes on behind the left clump;
    from pose F['next'] its look-alike comes from behind the right clump and takes the first one's place."""
    halt, go = F['halt']
    if p < halt:
        return F['at'] - 2 * p, GAIT[p % 4]
    stop = F['at'] - 2 * halt
    if p < go:
        return stop, 'stand' if p in (halt, go - 1) else 'sniff'
    if p < F['next']:
        return stop - 2 * (p - go + 1), GAIT[(p - go + 1) % 4]
    return F['at'] + 2 * (BEATS - p), GAIT[(p - BEATS) % 4]


GULLS = [['ww...ww', '..wgw..'], ['w.....', '.w..ww', '..wg..']]
GULL_INK = dict(w='#FFF8EC', g='#D8DCE4')


def figure(im, rows, x, foot, ink, cover=None):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`; cover: the pixels that hide it."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N and not (cover is not None and cover[q[1], q[0]]):
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 0.6), (6, 2.4), (12, 5.0), (17, 7.6)], hor=18, near=50,
        islet=dict(foot=30, cap=19, turn=15,
                   faces=[([(-1, 31), (-1, 15.4), (1.6, 14), (3.4, 14.4), (5, 12), (8, 11), (10, 11.6), (12, 10.6), (12, 31)], 'ca_isle_dark', 4.6),
                          ([(3, 14.4), (5, 12), (6.6, 15), (9, 22), (9, 31), (5, 31), (4.4, 23)], 'ca_isle_dark', 3.2), ([(-1, 22), (1, 20), (2.2, 24), (1.4, 31), (-1, 31)], 'ca_isle_dark', 3.4),
                          ([(10, 11.4), (13, 10), (15, 10.6), (17, 8.8), (19, 7), (21.6, 8.4), (22.4, 11.4), (24.6, 12), (24.8, 16.4), (26.6, 17.4), (26.6, 23), (28.4, 25), (28.6, 31), (13, 31), (13, 18)], 'ca_isle_dark', 2.4),
                          ([(15.6, 10.6), (17, 8.8), (19, 7), (20.6, 7.8), (21.4, 13), (19.6, 19), (21, 25), (20.4, 31), (17, 31), (16.6, 18)], 'ca_isle_dark', 4.4),
                          ([(22.4, 11.4), (24.6, 12), (24.8, 16.4), (26.6, 17.4), (26.6, 23), (28.4, 25), (28.6, 31), (25, 31), (24.6, 22), (22.8, 16)], 'ca_isle_dark', 4.0)],
                   hole=[(8.4, 31.5), (8, 27), (9.4, 23), (8.8, 18.6), (10.4, 15.4), (13, 14), (15, 15.4), (15.2, 20), (16.4, 24), (16, 31.5)],
                   inside=[(12, 12), (16, 14), (17.4, 24), (17.4, 31), (15, 31)]),
        rest=[(3, 31, 4, 0, 7.6), (21, 31, 4, 0, 7.6), (26, 31, 1, 0, 6.4), (23, 32, 3, 0, 6.6), (1, 32, 2, 0, 6.0)],
        swell=[(12, 30, 3, 0.1, 8.6), (12, 31, 4, 0.2, 9.0), (12, 29, 2, 0.5, 8.2), (13, 28, 1, 0.8, 7.6), (10, 32, 5, 0.4, 8.4), (12, 33, 5, 0.7, 7.4), (18, 32, 3, 0.6, 7.6)],
        glints=[(2, 35, 4), (9, 37, 3), (15, 35, 2), (3, 39, 3), (16, 40, 3)],
        head=dict(tip=32, pts=[(32, 15), (40, 18), (48, 23), (56, 30), (64, 38), (64, 50), (27, 50), (27.6, 41), (29.4, 34), (30, 26), (31.6, 20)],
                  brink=[(30, 16), (36, 17), (42, 19.4), (48, 23), (56, 30), (64, 38)],
                  crest=[(30, 14.6), (36, 13.4), (42, 10), (48, 8.4), (54, 5.6), (64, 2)],
                  ribs=[(0, 8.2), (33.0, 5.8), (34.6, 2.4), (36.0, 7.9), (40.0, 6.8), (43.6, 4.2), (45.0, 2.2), (47.4, 7.4), (51.0, 6.2), (55.0, 2.8), (57.6, 7.0), (61, 5.4)],
                  clefts=[(39, 27, 44, 0.7, 2.6), (50, 33, 50, 0.9, 2.4)],
                  lean=0.16, dip=0.30, bed0=4.0,
                  swales=[(42, -0.5, 3.0, -2.0), (52, -0.8, 3.6, -2.4), (47, -0.6, 2.4, 0.9), (60, -0.6, 3.0, 0.8)],
                  bloom=[(39, 14), (44, 12), (46, 15), (51, 12), (55, 18), (57, 11), (60, 21), (50, 19), (61, 14)],
                  trail=[(64, 31), (60, 28), (57, 25), (55, 22), (51, 19), (47, 17), (42, 16), (38, 15)]),
        surf=[(30, 37, 1, 0, 6.6), (29, 40, 1, 0, 7.6), (28, 41, 2, 0, 8.8), (26, 42, 3, 0, 7.4), (29, 43, 1, 0, 8.8), (27, 44, 2, 0, 8.0), (23, 45, 3, 0, 6.4), (28, 46, 2, 0, 8.4)],
        slope=dict(top=[(0, 50), (14, 49), (28, 48), (40, 46), (52, 43), (64, 38)], trail=3),
        bushes=[[(3, 49, 5, 7), (8, 51, 5, 8), (4, 55, 8, 7), (3, 60, 8, 5)], [(62, 42, 5, 7), (54, 43, 6, 4.4), (61, 46, 4.6, 3.6)], [(30, 61, 5, 3)]],
        trunks=[(52, 46, 54, 57), (56, 45, 54, 53), (62, 47, 59, 60)],
        beds=[[(1, 41, 'l', 0), (6, 43, 'l', 1), (-1, 46, 'l', 1), (3, 47, 'l', 2), (8, 47, 'l', 0), (5, 52, 'l', 0), (11, 53, 'l', 1), (0, 54, 'l', 1), (7, 57, 'l', 2), (2, 59, 'l', 0)],
              [(52, 37, 'c', 0), (59, 34, 'c', 1), (48, 42, 'c', 3), (54, 43, 'c', 2), (59, 41, 'c', 0), (57, 47, 's', 0), (63, 46, 'c', 3)],
              [(27, 57, 'p', 0), (32, 59, 'p', 1), (24, 60, 'p', 2), (36, 56, 'p', 2), (19, 57, 'p', 1)]],
        fox=dict(at=18, halt=(2, 8), next=15, show=(3, 46)),
        gull=dict(row=11, start=46, when=(4, 30))),
}
A = PLAN[True]
FOOT = 45                             # the face's waterline under the islet


def low(pts):
    """The islet's corners at the face's size: 0.86 as wide, 0.74 as high, on its own waterline."""
    return [(0.86 * x, FOOT + 0.5 - 0.74 * (31 - y)) for x, y in pts]


def down(rows, n):
    """Things listed as (x, row, ...) set n rows lower."""
    return [(r[0], r[1] + n) + tuple(r[2:]) for r in rows]


PLAN[False] = dict(
    sky=[(0, 1.5), (16, 1.5), (24, 2.4), (30, 4.4), (35, 7.6)], hor=36, near=54,
    islet=dict(foot=FOOT, cap=36, turn=13, faces=[(low(p), r, s) for p, r, s in A['islet']['faces']],
               hole=[(5.6, 45.6), (6.4, 42), (8, 39.4), (7.6, 36.6), (9.4, 34.4), (11, 32.6), (12.6, 33.4), (12.8, 37), (14, 40), (14.2, 45.6)],
               inside=[(11.4, 32), (13.6, 33), (15.4, 40), (15.4, 45.6), (13, 45.6)]),
    rest=[(3, 45, 3, 0, 7.6), (18, 45, 3, 0, 7.6), (22, 46, 2, 0, 6.6), (1, 46, 2, 0, 6.0)],
    swell=[(10, 44, 2, 0.1, 8.6), (10, 45, 3, 0.2, 9.0), (10, 43, 2, 0.5, 8.2), (11, 42, 1, 0.8, 7.6), (9, 46, 5, 0.4, 8.4), (11, 47, 4, 0.7, 7.4), (15, 46, 3, 0.6, 7.6)],
    glints=[(2, 49, 3), (14, 49, 3), (8, 51, 2)],
    head=dict(tip=32, pts=[(32, 31), (40, 33), (48, 36), (56, 41), (64, 46), (64, 58), (27, 58), (27.6, 52), (29.4, 46), (30, 40), (31.6, 35)],
              brink=[(30, 33), (36, 33.6), (42, 35), (48, 37.4), (56, 42), (64, 47)],
              crest=[(30, 32), (38, 30.6), (46, 29.4), (52, 28.6), (54, 28), (56, 25.6), (59, 21.4), (62, 18.4), (64, 17)],
              ribs=[(0, 8.2), (33.0, 5.8), (34.6, 2.4), (36.0, 7.9), (41.0, 6.6), (45.2, 4.2), (46.6, 2.4), (48.6, 7.4), (53, 6.0), (57, 3.0)], clefts=[(40, 43, 58, 0.6, 2.8)], lean=0.16, dip=0.30, bed0=2.0,
              swales=[(44, -0.6, 2.4, -1.8), (57, -0.5, 2.4, -2.2), (51, -0.6, 2.0, 0.8), (62, -0.5, 2.0, 0.8)],
              bloom=[(41, 32), (47, 31), (52, 32), (57, 29), (60, 25), (62, 33), (58, 33), (61, 21)],
              trail=[(64, 41), (61, 39), (58, 37), (54, 34.4), (50, 33), (45, 32.4), (40, 32)]),
    surf=[(30, 45, 1, 0, 6.6), (29, 47, 1, 0, 7.6), (28, 48, 2, 0, 8.8), (26, 49, 3, 0, 7.4), (29, 50, 1, 0, 8.8), (27, 51, 2, 0, 8.0), (23, 52, 3, 0, 6.4)],
    slope=dict(top=[(0, 54), (14, 53), (28, 52), (40, 50), (52, 47), (64, 42)], trail=3),
    bushes=[down(b, 4) for b in A['bushes']], trunks=[(x, r + 4, q, e + 4) for x, r, q, e in A['trunks']],
    beds=[down(b, 4) for b in A['beds'][:2]] + [down(A['beds'][2], 3)],
    fox=A['fox'], gull=None)

_STILL = {}


def wind(p, x):
    """The wave of wind at pose p, 0..1: one long swell that crosses from the sea side once a loop."""
    c = -16 + 100 * np.clip((p - 3) / 24, 0, 1)
    return np.where(np.abs(x - c) < 14, 0.5 + 0.5 * np.cos(math.pi * (x - c) / 14), 0.0)


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        A, H, S = Tones(), Tones(), Tones()
        A.put(YY < N, 'ca_isle_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
        sea(A, P['hor'], P['near'])
        for x, y, long in P['glints']:                          # a few glints of the low sun
            for i in range(long + 1):
                A.dot(x + i, y, 'ca_sea', 7.0 if 0 < i < long else 6.0)
        rock = islet(A, P['islet'])
        headland(H, P['head'])
        slope(S, P['slope'])
        _STILL[art] = A, H, S, rock
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, H, S, rock = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    W = Tones()
    full = surge(p / BEATS)
    foam(W, P['swell'], full)
    W.step[rock] = -1
    W.name[rock] = -1
    foam(W, P['rest'], 1)
    W.lay(im)
    g = P['gull']
    if g and g['when'][0] <= p <= g['when'][1]:
        q = p - g['when'][0]
        figure(im, GULLS[(q // 4) % 2], g['start'] - 2 * q, g['row'] - q // 4, GULL_INK)
    lift = whole(1.5 * wind(p, XX + 0.6 * (YY - 40)), 2)
    if not art:                                                      # nothing changes beside the clock
        lift = np.where((XX <= 54) & (YY < 28), 0, lift)
    H.lay(im, lift, ('ca_meadow', 'ca_isle_gold'))
    F = Tones()
    foam(F, P['surf'], 1)
    F.lay(im)
    S.lay(im, lift, ('ca_meadow',))
    B = Tones()
    blow = lambda x: int(round(1.2 * float(wind(p, np.array(x + 4.0)))))
    trunks(B, P['trunks'])
    for rounds in P['bushes'][:2]:
        bush(B, rounds)
    for bed in P['beds'][:2]:
        lay_flowers(B, bed, blow)
    x, pose = fox_at(p, P['fox'])
    if P['fox']['show'][0] <= x <= P['fox']['show'][1]:              # not the last scraps of it at the edge of a clump
        foot = int(round(np.interp(x + 6, *zip(*P['slope']['top'])))) + 3       # the trail climbs to the right
        figure(im, FOX[pose], x - (pose == 'sniff'), foot, FOX_INK)
    B.lay(im, lift * 0.6, ('ca_meadow', 'ca_isle_gold', 'ca_isle_lilac'))
    C = Tones()
    bush(C, P['bushes'][2])
    lay_flowers(C, P['beds'][2], blow)
    C.lay(im, lift * 0.6, ('ca_meadow', 'ca_isle_poppy'))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'isle')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('ca_isle_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = set(FOX_INK.values()) | set(GULL_INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
