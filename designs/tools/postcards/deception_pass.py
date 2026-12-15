"""deception-pass: Deception Pass, in the Washington series.

The picture. Spring rain is clearing over Deception Pass. We are low on the water, looking up and across at the high
steel bridge: a long slender deck that comes toward us from the far headland to the near one, carried by a cantilever
truss that is deep over each rock pier and thin in the middle, so that its lower chord arches over the gap. Fir-covered
headlands of wet rock close both sides, hazy island hills and low mist fill the gap, and the sky behind the steel is
silver. Below, the tide races out in deep jade and teal, with whirlpools, smooth pale boils and thin foam lines that bend
round them. A harbour seal's round head rides in the current.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The whirlpools turn slowly, the foam slides through the pass and the
mist shifts in the gap. The seal looks one way, then round to the other, sinks until only rings are left, and comes up
again where it was. Frame 0: the seal is up, looking down the current.

The face. The same view from further off: the deck passes below the date, so the clock and date have only silver sky
behind them. The art version comes closer, with the bridge high in the panel.

The bridge (`bridge`) is laid out in metres and seen by one small camera (`Lens`), so that deck, truss and piers shrink
together toward the far headland. Its slanted members run in a zigzag, each from chord to chord: none crosses another and
none stands upright.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'deception-pass'
FRAMES, SPEED = 48, 200
META = {"title": "Deception Pass", "category": "nature",
        "description": "The high steel bridge over Deception Pass after spring rain, green tide swirling through below "
                       "and a harbour seal in the current. #washington #bridge #pixelart"}
# the series' text pair and the least relative luminance behind it
TEXT = ('#0A2440', '#520832')
TEXT_MIN_LUMA = 0.275

pk.register_ramps({
    # the series' own: rinsed sky, rain cloud, mist, fir
    'wa_sky': pk.make_ramp(['#39508E', '#5580BE', '#82B0DC', '#B2D2EA', '#DCE8E6', '#FAEDC6', '#FFE39C']),
    'wa_cloud': pk.make_ramp(['#3A3868', '#5C5C94', '#8486BA', '#AEB0D8', '#D6D2E6', '#F8EADC', '#FFF8E8']),
    'wa_mist': pk.make_ramp(['#2E5674', '#4E7E98', '#7FAABE', '#AFCFDA', '#DAE8E8', '#FBF3E0']),
    'wa_fir': pk.make_ramp(['#0A1E34', '#0F3442', '#174E4C', '#2C7052', '#5E9A58', '#B4CC74']),
    # the tide: deep teal (0-2), jade (3-5), pale boils (6-8), foam (9-10)
    'wa_deception_tide': pk.make_ramp(['#06304A', '#08505C', '#0C766E', '#26A084', '#74C8A4', '#C4ECD4', '#F6FFF0']),
    # wet rock: plum-black cracks, slate, warm grey, lit tan
    'wa_deception_rock': pk.make_ramp(['#1C1C34', '#383850', '#5E5C6C', '#8E8686', '#C2B4A2', '#EEDFC4']),
    # painted steel: dark grey-green to wet silver
    'wa_deception_steel': pk.make_ramp(['#142838', '#22424C', '#3C6468', '#6C9490', '#A8C4BC', '#E2F0E4']),
    # the seal: wet slate with a pale muzzle
    'wa_deception_seal': pk.make_ramp(['#0E1226', '#262C44', '#4A5068', '#8C8C98', '#CFC8C0', '#FBF2E2']),
})
TIDE, ROCK, STEEL, SEAL = 'wa_deception_tide', 'wa_deception_rock', 'wa_deception_steel', 'wa_deception_seal'

YY, XX = np.mgrid[0:N, 0:N].astype(float)


def arr(c):
    return np.array(rgb(c), float)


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
    return np.round(np.asarray(step, float) * per) / per


def dot(im, x, y, name, step, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + colours(name, np.array(float(step))) * a


# ---- the plan, for the art version and the face

PLAN = {
    False: dict(
        sky=[(0, 3.7), (10, 4.5), (20, 5.4), (30, 5.9), (40, 6.8), (48, 7.6)],
        clouds=[(-1, 3, 7, 5), (6, 1, 7, 5), (57, 1, 7, 5), (64, 4, 7, 6)],
        hor=46, far=(0.262, 14.5), near=(0.352, 48.5), water=47,
        left=[(0, 26), (3, 28), (6, 33), (9, 40), (14, 43), (19, 48)], right=[(44, 50), (46, 45), (51, 43), (54, 36), (58, 29), (64, 24)],
        crag={'left': 7, 'right': 9}, clear=6,
        hills=[(0, 42), (18, 41.5), (26, 41), (34, 42.5), (46, 43.5), (64, 44)], mist=44,
        pools=[(39, 55.5, 11.5, 4.8, 1, 0.0), (8, 51.4, 6.5, 2.0, 1, 2.0)], boil=[(19, 59.0, 11, 3.2)],
        seal=(17, 59), small=True),
    True: dict(
        sky=[(0, 3.2), (8, 4.6), (18, 5.8), (28, 6.6), (40, 7.6)],
        clouds=[(-2, 4, 8, 5), (7, 3, 8, 5), (17, 2, 8, 4), (27, 3, 7, 3), (64, -1, 5, 4)],
        hor=37, far=(0.31, 14.0), near=(0.53, 48.0), water=39,
        left=[(0, 16), (3, 18), (6, 25), (9, 32), (14, 35), (20, 41)], right=[(41, 43), (44, 37), (50, 35), (54, 27), (58, 15), (64, 8)],
        crag={'left': 9, 'right': 13}, clear=7,
        hills=[(0, 34), (18, 33.5), (26, 32.5), (34, 34), (44, 35.5), (64, 36)], mist=36,
        pools=[(42, 51.5, 14, 6.6, 1, 0.0), (7, 44.6, 8, 2.8, 1, 2.0)], boil=[(17, 56.5, 13, 4.6)],
        seal=(16, 57), small=False),
}


# ---- behind the bridge

def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    h = xs[i + 1] - xs[i]
    t = np.clip((x - xs[i]) / h, 0, 1)
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


def sky(P):
    """Silver sky after rain, palest low in the gap."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    s = whole(s, 3)
    return np.round(0.45 * colours('wa_sky', s) + 0.55 * colours('wa_mist', s + 0.9))


def clouds(im, P):
    """The last of the rain cloud: puffs (x, y, radius across, radius down) melted into one soft bank, pale on the crowns
    and the side the light comes from, light enough everywhere to stand behind the text."""
    fine = 4
    y, x = (np.mgrid[0:N * fine, 0:N * fine] + 0.5) / fine - 0.5
    total = np.zeros_like(x)
    for cx, cy, rx, ry in P['clouds']:
        bump = 1 - ((x - cx) / rx) ** 2 - (np.minimum(0, y - cy) / ry) ** 2 - (np.maximum(0, y - cy) / (0.6 * ry)) ** 2
        total += np.exp(8 * np.clip(bump, -3, 1))
    high = np.log(total) / 8 + 0.22 * (vn(x, y, 3.0, 5) - 0.5)
    dy, dx = np.gradient(high * 5.0, 1 / fine)
    tone = 5.0 + 3.6 * (0.62 * dx + 0.55 * dy) / np.sqrt(1 + dx ** 2 + dy ** 2)
    part = lambda a: a.reshape(N, fine, N, fine).mean((1, 3))
    on = part((high > 0).astype(float)) > 0.5
    im[on] = colours('wa_cloud', whole(np.clip(part(tone), 4.0, 9)))[on]


def hills(im, P):
    """Two ranks of island hills in the haze beyond the gap."""
    top = curve(P['hills'], XX)
    for k, (up, step) in enumerate(((0, 5.0), (2.6, 3.7))):
        line = np.round(top + up + 0.8 * np.sin(XX / 6.0 + 2 * k) + 1.3 * (vn(XX, 0 * XX, 1.4, 60 + k) - 0.5))
        on = (YY >= line) & (YY <= P['water'] + 1)
        im[on] = colours('wa_mist', whole(step + 0.35 * (YY - line), 2))[on]


def mist(im, P, p):
    """Low mist in the gap: two level banks that slide slowly against each other."""
    for k, (up, deep, st) in enumerate(((2.2, 2.4, 8.2), (-0.8, 2.0, 9.0))):
        wave = np.cos(2 * np.pi * ((XX / 64.0) + (1 if k else -1) * p / BEATS + 0.4 * k))
        row = P['mist'] - up + 0.9 * np.sin(XX / 7.0 + k)
        a = (0.66 + 0.34 * wave) * ease(1 - np.abs(YY - row) / deep)
        a = np.where(YY <= P['water'], np.round(a * 6) / 6, 0)
        im[:] = im * (1 - a[..., None]) + colours('wa_mist', st + 0 * XX) * a[..., None]


# ---- the headlands

def fir(im, x, top, foot, half, base, seed):
    """One drooping fir, its boughs on unlike rows left and right, the sun's side lighter."""
    h = max(1, foot - top)
    for y in range(int(top), int(foot) + 1):
        u = (y - top) / h
        for sd in (-1, 1):
            tier = ((y - top + (2 if sd > 0 else 0)) % 4) / 3.0
            w = half * u ** 0.85 * (0.6 + 0.55 * tier) + 0.15
            for k in range(0 if sd < 0 else 1, int(round(w)) + 1):
                lit = 1.9 if sd < 0 and k >= w - 1 and u > 0.12 else 0
                dot(im, x + sd * k, y, 'wa_fir', whole(max(0, base + lit - 0.8 * (sd > 0))))


def headland(im, P, side):
    """A headland: a cliff of wet rock at the water, and fir on fir above it, back to front."""
    left = side == 'left'
    pts = P[side]
    top = curve(pts, np.arange(N, dtype=float))
    xs = range(0, int(pts[-1][0]) + 1) if left else range(int(pts[0][0]), N)
    foot = P['water'] + (1 if left else 3)
    on = np.zeros((N, N), bool)
    for x in xs:
        on[int(round(top[x])):foot + 1, x] = True
    if left:
        on &= XX <= pts[-1][0] - 1.2 * (vn(YY, 0 * YY, 2, 3))
    # rock: long leaning faces, each one tone, lit toward the left, with a pale broken ledge here and there
    sh = XX + 0.5 * YY * (1 if left else -1)
    best, tone = np.full((N, N), 99.0), np.zeros((N, N))
    wide, tall_ = (4.2, 9.0) if P['small'] else (5.6, 12.0)
    for gx in range(-12, 30):
        for gy in range(-2, 10):
            cx = (gx + 0.8 * float(_hash(gx, gy, 74))) * wide
            cy = (gy + 0.8 * float(_hash(gx, gy, 75)) + 0.5 * (gx % 2)) * tall_
            d = ((sh - cx) / wide) ** 2 + ((YY - cy) / tall_) ** 2
            near = d < best
            side_ = (sh - cx) / wide
            best = np.where(near, d, best)
            tone = np.where(near, 2.6 * (float(_hash(gx, gy, 76)) - 0.5) - 1.5 * (side_ > 0.18) + 0.7 * (side_ < -0.15), tone)
    ledge = np.abs((YY + 0.35 * XX + 2.0 * vn(XX, 0 * XX, 5, 77)) % (5.0 if P['small'] else 7.0) - 1) < 0.5
    s = (3.8 if left else 5.4) + tone + 1.6 * (ledge & (vn(XX, YY, 3.2, 78) > 0.45))
    line = foot - 1.3 * vn(XX, 0 * XX, 2.6, 85)                # an uneven wet line at the tide
    s = np.where(YY >= line, 1.2, s)
    on &= YY <= foot - 1.4 * vn(XX, 0 * XX, 3.4, 86) + 0.5
    im[on] = colours(ROCK, whole(np.clip(s, 0.8, 8)))[on]
    edge_row = foot - P['crag'][side] * (0.55 + 0.75 * vn(XX, 0 * XX, 4.5, 81))
    wood = on & (YY < edge_row - 2)
    im[wood] = colours('wa_fir', 1.2 + 0 * XX)[wood]
    # firs: ranks down the slope, the cliff's top edge uneven
    n = 0
    for depth in range(-4, 60, 3):
        for x in xs:
            if abs(x - P['near' if not left else 'far'][1]) < P['clear'] or (x > P['far'][1]) == left:
                continue
            if (x + depth * 2) % 4 != (depth // 3) % 2:
                continue
            f = top[x] + depth + 4 * float(_hash(x, depth, 80))
            if f > edge_row[0, x]:
                continue
            tall = (6.0 if P['small'] else 8.0) * (0.75 + 0.6 * float(_hash(x, depth, 82))) * (0.8 if left else 1.1)
            n += 1
            fir(im, x, round(f - tall), round(f), 2.0 if left or P['small'] else 2.6,
                (2.8 if left else 2.4) + 1.8 * (float(_hash(x, depth, 83)) - 0.5), n)
    return on


# ---- the bridge

class Lens:
    """The camera: (px a metre, panel column) at the far pier and at the near one, 168 m apart, and the horizon's row."""

    def __init__(self, P):
        (s0, u0), (s1, u1) = P['far'], P['near']
        self.a, self.b = 1 / s0, (1 / s1 - 1 / s0) / SPAN
        self.p, self.q = u0 / s0, (u1 / s1 - u0 / s0) / SPAN
        self.hor = P['hor']

    def at(self, along, height):
        s = 1 / (self.a + self.b * along)
        return (self.p + self.q * along) * s, self.hor - s * height


SPAN, DECK = 168.0, 54.0              # between the piers; the deck above our eye


def chord(x):
    """The lower chord's height at x metres from the far pier: an arch between the piers, rising again outside them."""
    if 0 <= x <= SPAN:
        u = 2 * x / SPAN - 1
        return DECK - 10.0 - 17.0 * abs(u) ** 2.2
    out = -x if x < 0 else x - SPAN
    return DECK - 4 - 23.0 * max(0.0, 1 - out / 52.0) ** 1.1


def seg(im, a, b, step, alpha=1.0):
    for x, y in pk.line(*a, *b):
        dot(im, x, y, STEEL, step, alpha)


def bridge(im, P):
    """Deck, arched lower chord, and between them one zigzag of slanted members."""
    L = Lens(P)
    # piers: a pale concrete shaft on each rock foot, lit on the left
    for x, wide in ((0.0, 2), (SPAN, 3 if P['small'] else 4)):
        u, v = L.at(x, chord(x))
        foot = int(L.at(x, -8)[1])
        x0 = int(round(u)) - wide // 2
        for y in range(int(round(v)), foot + 1):
            for k in range(wide + (y > foot - 2)):
                dot(im, x0 + k, y, ROCK, 8.0 if k == 0 else 4.2 if k < wide - 1 else 2.8)
    knots = P.get('knots', [-52, -26, 0, 24, 47, 69, 90, 109, 128, 147, SPAN, 192, 220])
    for i, (x0, x1) in enumerate(zip(knots, knots[1:])):
        lo, hi = (x0, x1) if i % 2 else (x1, x0)
        seg(im, L.at(lo, chord(lo)), L.at(hi, DECK), 4.6, 0.8)
    xs = np.linspace(-52, 224, 500)
    rows = {}
    for x in xs:                                              # one clean pixel a column, or a step
        u, v = L.at(x, chord(x))
        rows.setdefault(int(round(u)), []).append(v)
    cols = sorted(rows)
    last = None
    for u in cols:
        v = int(round(float(np.mean(rows[u]))))
        for y in range(min(v, last + 1 if last is not None and last < v else v), max(v, last - 1 if last is not None and last > v else v) + 1):
            dot(im, u, y, STEEL, 1.6)
        last = v
    for u in range(N):                                        # the deck: a pale wet rail over a dark girder
        x = (u * L.a - L.p) / (L.q - u * L.b)
        v = int(round(L.at(x, DECK)[1]))
        dot(im, u, v - 1, STEEL, 6.8)
        dot(im, u, v, STEEL, 1.0)
        if not P['small'] and u > 26:
            dot(im, u, v + 1, STEEL, 2.4)


# ---- the tide

# foam lines: (row at the left edge, at the right, where its dashes start, length of the dashes), as parts of the water
LINES = [(0.05, 0.10, 3, 12), (0.17, 0.12, 30, 9), (0.30, 0.22, 14, 13), (0.40, 0.42, 44, 10), (0.55, 0.50, 22, 14),
         (0.66, 0.74, 2, 12), (0.80, 0.86, 36, 15), (0.93, 0.95, 12, 17)]


def water(P, p):
    """The water's steps at pose p: broad bands that bend round each whirlpool, turning spirals, boils and foam."""
    top = P['water']
    q = np.clip((YY - top) / (63.0 - top), 0, 1)
    u, v = XX.copy(), q.copy()
    for cx, cy, rx, ry, way, _ in P['pools']:                 # the current is wound round each pool
        dx, dy = (u - cx) / rx, (YY - cy) / ry
        r = np.hypot(dx, dy)
        turn = way * 2.2 * np.exp(-(r / 0.8) ** 2)
        c, s = np.cos(turn), np.sin(turn)
        u = np.where(r < 3, cx + rx * (dx * c - dy * s), u)
        v = np.where(r < 3, v + (ry * (dx * s + dy * c) - ry * dy) / (63.0 - top), v)
    s = 5.6 - 2.6 * ease(q / 0.75)
    s = s + 1.1 * np.sin(2 * np.pi * (2.1 * np.clip(v, 0, 2) ** 0.75 + 0.10 * np.sin(u / 11.0)) + 0.6)
    for cx, cy, rx, ry in P['boil']:                          # smooth upwelling
        d = np.hypot((XX - cx) / rx, (YY - cy) / ry) + 0.22 * (vn(XX, 2 * YY, 6, 90) - 0.5)
        k = ease((1.05 - d) / 0.55)
        s = s * (1 - k) + 5.6 * k
    foam = np.zeros((N, N))
    for a, b, start, long in LINES:
        row = a + (b - a) * u / 63.0 + (0.03 + 0.045 * a) * np.sin(u / 8.0 + start)
        near = np.abs(v - row) * (63.0 - top)
        slide = (u - start - 48.0 * p / BEATS) % 48.0
        on = np.clip(np.minimum(slide, long - slide) / 2.0, 0, 1)
        foam = np.maximum(foam, on * (near < 0.5) * (0.62 + 0.38 * (q > 0.2)))
    for cx, cy, rx, ry, way, turn0 in P['pools']:
        dx, dy = (XX - cx) / rx, (YY - cy) / ry
        r = np.hypot(dx, dy)
        ang = np.arctan2(dy, dx)
        phase = (2 * (ang - way * 2 * np.pi * p / BEATS) + way * 5.2 * np.log(r + 0.16) + turn0) / (2 * np.pi)
        arm = np.abs((phase + 0.5) % 1.0 - 0.5)
        core = ease((1.12 - r) / 0.3)
        s = s * (1 - core) + core * (2.2 + 1.9 * r + 1.2 * np.cos(2 * np.pi * phase))
        foam = np.where(r < 1.0, 0, foam)
        foam = np.maximum(foam, (arm < 0.13) * (r < 1.02) * (r > 0.36) * (0.55 + 0.45 * np.minimum(1, r / 0.5)))
    s = np.clip(whole(s), 0.6, 7)
    return np.where(foam > 0.2, s + (9.4 - s) * whole(foam, 3), s)


# ---- the seal

# k wet black, d slate, g lit slate, e eye, m pale muzzle, n nose
SIDE = ['..gggg...', '.gddddd..', 'gddddedd.', 'ddddddddn', 'dddddmmmm', '.ddddmmm.', '.dddddd..']
TURN = ['..ggggg..', '.gdddddg.', '.deddded.', 'dddmnmddd', 'dddmmmddd', '.ddddddd.', '..ddddd..']
SIDE_S = ['..ggg..', '.gdddd.', 'dddded.', 'ddddddn', 'ddddmmm', '.dddmm.']
TURN_S = ['..ggg..', '.ddddd.', 'deddded', 'ddmnmdd', 'ddmmmdd', '.ddddd.']
LEGEND = {'g': 5.0, 'd': 3.0, 'e': 0.0, 'm': 7.3, 'n': 0.2}


def seal_pose(p):
    """Which way the seal looks (1 down the current, 0 to us, -1 up it) and how many rows of it are under water."""
    if p < 6:
        look = 1
    elif p < 9:
        look = 0
    elif p < 18:
        look = -1
    else:
        look = 1
    sunk = {16: 1, 17: 3, 18: 9, 19: 9, 20: 9, 21: 9, 22: 9, 23: 9, 24: 3, 25: 1}.get(p, 0)
    return look, sunk


def seal(im, P, p):
    cx, foot = P['seal']
    look, sunk = seal_pose(p)
    # rings: they spread from where the head breaks the water and fade
    for k in range(2):
        t = ((p / BEATS * 2 + k / 2.0) % 1.0)
        rx, ry = 4.5 + 6.5 * t, 1.2 + 2.0 * t
        for a in np.arange(0, 2 * np.pi, 0.02):
            if 0.15 < (a / (2 * np.pi) + 0.13 * k) % 0.5 < 0.40:
                x, y = int(round(cx + rx * math.cos(a))), int(round(foot + ry * math.sin(a)))
                if 0 <= x < N and 0 <= y < N:
                    im[y, x] = colours(TIDE, np.array(float(whole(8.2 - 2.4 * t))))
    rows = {(0, False): TURN, (0, True): TURN_S}.get((look, P['small']), SIDE_S if P['small'] else SIDE)
    if sunk < len(rows):
        for j, row in enumerate(rows[:len(rows) - sunk]):
            for i, ch in enumerate(row):
                if ch in LEGEND:
                    x = cx - len(row) // 2 + (i if look >= 0 else len(row) - 1 - i)
                    dot(im, x, foot - len(rows) + 1 + j + sunk, SEAL, LEGEND[ch])


# ---- composing

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        back = sky(P)
        clouds(back, P)
        hills(back, P)
        _STILL[art] = back
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    im = still(art).copy()
    mist(im, P, p)
    wet = YY >= P['water']
    im[wet] = colours(TIDE, water(P, p))[wet]
    headland(im, P, 'left')
    bridge(im, P)
    headland(im, P, 'right')
    seal(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'tide')


def luma(c):
    """Relative luminance of colours 0-255."""
    c = np.asarray(c, float) / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]


if __name__ == '__main__':
    assert luma(film(False)[:, 4:25, 17:46]).min() >= TEXT_MIN_LUMA      # the text's pixels and 2 px round them
    skies = {'silver': [(y, pk.shade('wa_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:28, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
