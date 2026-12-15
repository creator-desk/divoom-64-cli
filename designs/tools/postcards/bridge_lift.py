"""bridge-lift: a steel lift bridge in Portland rises for a sailboat at sunrise, from the Oregon series.

The picture. Sunrise on a calm river in Portland, seen from the near bank beside the road. A vertical-lift bridge stands over the water at a slant: the near
tower large on the right, the far one little more than half its height on the left, each with one upright leg, one raked leg and a zigzag of braces. The
truss span between them hangs on cables, level as a lift, high above its road; in each tower the brick-red counterweight has gone down as the span went up.
A small sailboat with a cream mainsail slides beneath. On the road in front two cyclists wait, one foot down, at a lowered striped barrier. Gulls sit on the
near tower. Behind the river a low bank of dark trees and a few plain buildings with lit windows, and the sun just up: rose and peach low in the sky.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the span up, the boat beneath. The boat slides on behind the near
tower; the span comes down a pixel a pose, and the counterweights climb. The barrier lifts and the two cyclists ride off onto the
bridge. The barrier drops, two more like them roll up and put a foot down. The next boat comes in from the left; the span rises, and the boat slides into the
first one's place.

The face. Plain morning sky lies behind the clock and the date, between the towers; the span's whole travel lies below row 28. Nothing at x 10-54 above row
28 changes.

Ramps from the series (gorge_wildflowers.py): or_steel, or_clay, or_basalt, or_fir, or_lamp, or_rose, or_meadow. This picture's own: or_lift_sky, a pale sunrise that is
safe behind the day text pair at every step; or_lift_water, the same sky in the river; or_lift_bank, the far bank in violet haze; or_lift_road, asphalt in warm
morning light.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bridge-lift'
FRAMES, SPEED = 48, 200
META = {"title": "Bridge Lift", "category": "creative",
        "description": "A steel lift bridge in Portland rises for a sailboat at sunrise while two cyclists wait at the barrier and gulls sit on the "
                       "tower. #portland #bridge #pixelart"}
# the series' day and sunset pair, dark on pale: a marionberry clock and a lake-blue date
TEXT = ('#4C0A2C', '#06325A')

pk.register_ramps({
    # sunrise: soft blue (0-1), lilac (2-4), rose (5-6), peach (7-8), pale gold (9-10)
    'or_lift_sky': pk.make_ramp(['#7EA2D8', '#98A4DA', '#B896CA', '#E296A4', '#FAAC7E', '#FFDE9C']),
    # the river under it: deep blue-violet (0-2), violet (3-4), rose (5-6), peach (7-8), gold (9-10)
    'or_lift_water': pk.make_ramp(['#1E2A66', '#3C4488', '#7060A2', '#BC7CA0', '#F4A688', '#FFE0A0']),
    # the far bank in haze: dark violet (0-2), plum (3-5), dusty rose (6-7), peach (8-10)
    'or_lift_bank': pk.make_ramp(['#2A2C5C', '#423C70', '#664E80', '#96688A', '#D0908E', '#FAC8A0']),
    # asphalt in low sun: blue-violet (0-2), slate violet (3-5), warm grey (6-7), sunlit (8-10)
    'or_lift_road': pk.make_ramp(['#1E2048', '#34345E', '#504A72', '#766680', '#B08C8C', '#F0C4A0']),
    # the series' own, as its opener sets them
    'or_steel': pk.make_ramp(['#141C40', '#22406E', '#38708C', '#68A69E', '#B8D4B4', '#FFF0C0']),
    'or_clay': pk.make_ramp(['#3A1444', '#782444', '#B6403C', '#DC7A40', '#F2B65A', '#FFE8A4']),
    'or_basalt': pk.make_ramp(['#1A1C40', '#33355E', '#565470', '#8A7674', '#C69E76', '#F8D290']),
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    'or_lamp': pk.make_ramp(['#30183C', '#6C2C4A', '#B4503E', '#EE8E3A', '#FFCA5E', '#FFF4C4']),
    'or_rose': pk.make_ramp(['#3C0C44', '#80184C', '#C83460', '#EE6E8A', '#FEB4AE', '#FFEEDC']),
    'or_meadow': pk.make_ramp(['#123E4C', '#1C6A4C', '#48983A', '#94BE3A', '#DCDA56', '#FFF2A0']),
})
FINE = ('or_lift_sky', 'or_lift_water')          # ramps laid in quarter steps; the others in half steps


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


# ---- the bridge

def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line of one tone."""
    x0, y0, x1, y1 = (round(v) for v in (x0, y0, x1, y1))
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        T.dot(x0 + (x1 - x0) * i / n + 1e-6, y0 + (y1 - y0) * i / n + 1e-6, name, step)


class Side:
    """The bridge seen at a slant: column and row of a place `u` (0 at the near tower .. 1 at the far one) and `h` pixels above the eye, as measured at
    the near tower."""

    def __init__(self, near, far, ratio, eye):
        self.near, self.eye, self.k = near, eye, 1 / ratio - 1
        self.vanish = (far - ratio * near) / (1 - ratio)

    def scale(self, u):
        return 1 / (1 + self.k * u)

    def at(self, u, h):
        s = self.scale(u)
        return self.vanish + (self.near - self.vanish) * s, self.eye - h * s


def span(T, S, up, P):
    """The lift span: a deck with a lit edge and a dark underside, a top chord that rises to the middle, and one zigzag of braces that meet the chords only
    at their joints. up: pixels above the road, at the near tower."""
    low = P['road'] + up
    n = P['panels']
    joint = [S.at(i / n, low) if i % 2 == 0 else S.at(i / n, low + P['depth'] + P['rise'] * math.sin(math.pi * i / n)) for i in range(n + 1)]
    for i, (a, b) in enumerate(zip(joint, joint[1:])):
        line(T, round(a[0]), round(a[1]), round(b[0]), round(b[1]), 'or_steel', 2.4 if i % 2 else 6.2)
    tops, crest = joint[1::2], {}
    for a, b in zip(tops, tops[1:]):
        for x in range(round(b[0]), round(a[0]) + 1):
            y = round(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))
            T.dot(x, y, 'or_steel', 8.6)
            T.dot(x, y + 1, 'or_steel', 2.6)
            crest[x] = min(y, crest.get(x, N))
    x0, x1 = round(joint[-1][0]), round(joint[0][0])
    for x in range(x0, x1 + 1):
        y = round(np.interp(x, [joint[-1][0], joint[0][0]], [joint[-1][1], joint[0][1]]))
        T.dot(x, y, 'or_steel', 9.2)
        T.dot(x, y + 1, 'or_steel', 1.6)
    m = S.at(0.5, low + P['depth'] + P['rise'])              # the small plain cabin of the one who works the lift
    if P['cabin']:
        x = round(m[0])
        y = max(crest[x + i] for i in range(-2, 3))
        for i in range(-2, 3):
            T.dot(x + i, y - 3, 'or_steel', 7.6)
            for j in (1, 2):
                T.dot(x + i, y - j, 'or_steel', 3 if i < 2 else 5)
        T.dot(x - 1, y - 2, 'or_lamp', 8.4)
        T.dot(x, y - 2, 'or_lamp', 7.4)
    return joint


def tower(T, G, weight, flip=False, air=0.0):
    """One lift tower by hand: an upright leg toward the span, a raked leg behind it, a zigzag of braces, a sheave deck on top, and the counterweight
    between the legs, its top on row `weight`. G: x the upright leg, top and foot rows, head the raked leg's column at the top and base at the foot, wide
    the legs' width, bays the rows of the joints, box the counterweight's (first column, width, depth)."""
    x, top, foot, head, base, wide = (G[k] for k in ('x', 'top', 'foot', 'head', 'base', 'wide'))
    way = -1 if flip else 1

    def back(y):
        return head + (base - head) * (y - top) / (foot - top)
    for i, (a, b) in enumerate(zip(G['bays'], G['bays'][1:])):
        p = (x + way * (wide - 1), a), (back(b), b)
        if i % 2:
            p = (back(a), a), (x + way * (wide - 1), b)
        line(T, *p[0], *p[1], 'or_steel', 3.0 + air)
    bx, bw, bd = G['box']
    for j in range(bd):
        for i in range(bw):
            T.dot(bx + i, weight + j, 'or_clay', (5.8 if j == 0 else 4.4 if i < bw - 2 else 3.2) if not flip else (5.8 if j == 0 else 4.4 if i else 3.2))
    for y in range(top, foot + 1):
        for i in range(wide):
            T.dot(x + way * i, y, 'or_steel', (9.3 if i == 0 else 2.8) + air * (i > 0))
            T.dot(round(back(y)) + way * i, y, 'or_steel', (3.8 if i == 0 else 1.8) + air)
    a, b = sorted((x - way, head + way * wide))
    for q in range(a, b + 1):
        T.dot(q, top - 1, 'or_steel', 8.8)
        T.dot(q, top, 'or_steel', 2.0 + air)
    for q in G['sheaves']:
        for i in range(2):
            T.dot(q + i, top - 2, 'or_steel', 3.4 + air)


# ---- by hand

# a cyclist of no one in particular, waiting with one foot down or riding: m helmet, h hair, s skin, c coat, d its shade, t trousers, b frame, w tyre
WAIT = ['...mmm....',
        '..mmmm....',
        '...hss....',
        '..ccc.....',
        '.dccss.b..',
        '.dcc.ssb..',
        '..ttt.bb..',
        '.wwtbb.ww.',
        'w..wtbw..w',
        'w..wt.w..w',
        '.ww.t..ww.']
RIDE = [['....mmm...', '...mmmm...', '....hss...', '..cccc....', '.dccss.b..', '..cc.ssb..', '..ttt.bb..', '.wwbtb.ww.', 'w..wtbw..w', 'w..wt.w..w', '.ww....ww.'],
        ['....mmm...', '...mmmm...', '....hss...', '..cccc....', '.dccss.b..', '..ccttsb..', '..tt.tbb..', '.wwbtb.ww.', 'w..wb.w..w', 'w..w..w..w', '.ww....ww.']]
SMALL = [['...mm..', '...hs..', '.dccss.', '..tbbb.', '.wtb.w.', 'w.wtw.w', '.w...w.'],
         ['...mm..', '...hs..', '.dccss.', '..tbbb.', '.wbt.w.', 'w.wtw.w', '.w...w.']]
TINY = [['..m.', '.cs.', '.tb.', 'w..w'], ['..m.', '.cs.', '.bt.', 'w..w']]
LOOKS = [dict(m='#FFE08A', h='#3A2038', s='#E8A47C', c='#E8506A', d='#A02C58', t='#2C3068', b='#74C4DC', w='#141434'),
         dict(m='#F4F0E8', h='#241834', s='#A86850', c='#58C0B0', d='#2C7C88', t='#3C2C54', b='#F09850', w='#141434')]
# the sailboat: m its raked mast, W w the cream mainsail, j the rose foresail, c the sailor, h cabin, H hull's lit edge, g hull, k waterline
BOAT = ['.....m.......',
        '....Wmj......',
        '...WWmj......',
        '...WWwmj.....',
        '..WWWwmjj....',
        '.WWWWwmjj....',
        '.WWWWwwmjj...',
        '..c.hhhmjjj..',
        'HHHHHHHHHHHHH',
        '.ggggggggggg.',
        '..kkkkkkkkk..']
SHIP = dict(m='#6A4258', W='#FFF4D8', w='#F0CCB0', j='#E8788C', c='#28406C', h='#E8B890', H='#FFF0D0', g='#2C5C84', k='#161C48')
# gulls at rest on the tower: w white, g grey wing, t dark wing end, r bill
GULL = {'sit': ['...ww.', '..wwwr', '.gggw.', 'tgww..'], 'look': ['...ww.', '..rww.', '.gggw.', 'tgww..'], 'low': ['......', '...ww.', '.ggwwr', 'tgww..'],
        'far': ['.ww', 'ggw'], 'far low': ['...', 'gww']}
GULL_INK = dict(w='#FFF8EC', g='#6878A8', t='#2A2E5C', r='#E88830')


def figure(im, rows, x, foot, ink, flip=False, only=None):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N and (only is None or only(*q)):
                im[q[1], q[0]] = rgb(ink[ch])


def barrier(im, post, reach, up):
    """The road barrier: a post and a striped arm. reach: the arm's end when it is down; up: 0 down .. 1 raised."""
    x, y = post
    a0 = math.atan2(reach[1] - (y - 4), reach[0] - x)
    a1 = math.radians(-122)
    a0 = a0 - 2 * math.pi if a0 > 0 else a0
    a = a0 + (a1 - a0) * up
    long = math.hypot(reach[0] - x, reach[1] - (y - 4))
    n = int(round(long))
    seen = {}
    for i in range(n + 1):
        q = round(x + i * math.cos(a)), round(y - 4 + i * math.sin(a))
        seen[q] = '#FFF2DC' if (i // 3) % 2 else '#D8344C'
    for (px, py), c in seen.items():
        for d, col in ((0, c), (1, '#A89098' if c == '#FFF2DC' else '#8A2048')):
            i, j = (d, 0) if up > 0.5 else (0, d)
            if 0 <= px + i < N and 0 <= py + j < N:
                im[py + j, px + i] = rgb(col)
    for j in range(5):
        for i in range(2):
            if x + i < N and y - j < N:
                im[y - j, x + i] = rgb('#F0C088' if i == 0 else '#3A3260')


PLAN = {
    True: dict(
        eye=44, sky=[(0, 0.6), (12, 2.8), (25, 4.4), (36, 5.8), (43, 7.8)], sun=(42, 42, 4.2), travel=9,
        side=dict(near=45, far=13, ratio=0.66),
        span=dict(road=-2, depth=11, rise=3.2, panels=8, cabin=True),
        near=dict(x=46, top=7, foot=47, head=54, base=61, wide=2, bays=(9, 17, 26, 36, 46), box=(48, 5, 11), sheaves=(47, 53)),
        far=dict(x=12, top=16, foot=44, head=7, base=2, wide=1, bays=(17, 23, 30, 37, 44), box=(8, 4, 7), sheaves=(7, 11)),
        weights=(11, 18), gulls=[(53, 4), (44, 4), (8, 13)],
        river=[(0, 55), (14, 55), (28, 53.4), (40, 51), (50, 47.6), (64, 46.6)],
        road=[(-1, 54), (14, 54), (28, 52.4), (40, 50), (50, 46.6), (64, 46.4), (64, 49), (59, 50), (55, 53), (49, 58), (41, 64.6), (-1, 64.6)],
        post=(48, 62), reach=(35, 55), boat=52)}
PLAN[False] = dict(PLAN[True], sky=[(0, 0.0), (14, 1.2), (26, 3.8), (36, 6.6), (43, 8.4)], travel=8,
                   side=dict(near=52, far=9, ratio=0.62), span=dict(road=-1.7, depth=7.3, rise=1.4, panels=8, cabin=True),
                   near=dict(x=53, top=8, foot=47, head=58, base=62, wide=2, bays=(10, 18, 27, 36, 46), box=(55, 3, 9), sheaves=(54, 58)),
                   far=dict(x=8, top=21, foot=44, head=5, base=1, wide=1, bays=(22, 28, 34, 39, 44), box=(5, 3, 5), sheaves=(4, 7)),
                   weights=(14, 24), gulls=[(57, 5), (50, 5), (4, 18)])
_STILL = {}


def still(art):
    """What never moves: the sky, the far bank and the river behind the bridge; the road and the bank in front of it."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, F = Tones(), Tones()
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    sx, sy, sr = P['sun']
    s = s + 1.2 * np.exp(-((XX - sx) / 16) ** 2 - ((YY - sy) / 8) ** 2)
    A.put(YY < N, 'or_lift_sky', whole(np.clip(s, 0, 9.4), 4))
    A.put(np.hypot(XX - sx, YY - sy) <= sr, 'or_lift_sky', 10)
    eye = P['eye']
    for x, wide, top, tone in ((13, 3, 41, 4.4), (16, 5, 40, 5), (22, 4, 41, 4), (56, 4, 38, 4.6), (61, 3, 40, 5)):      # plain buildings in haze
        A.put((XX >= x) & (XX < x + wide) & (YY >= top), 'or_lift_bank', tone)
        A.put((XX == (x + wide - 1 if x < sx else x)) & (YY >= top), 'or_lift_bank', tone + 2.4)
    top = np.round(43 - 2.2 * (vn(XX, 0 * XX, 3.2, 5) ** 2) + 0.6 * (np.abs(XX - sx) < 5))
    A.put((YY >= top) & (YY <= eye), 'or_lift_bank', whole(1.2 + 1.2 * (YY == top) + 1.0 * vn(XX, YY, 2.0, 8)))
    for x, y in ((14, 42), (17, 41), (20, 41), (24, 42), (57, 40), (62, 42)):
        A.dot(x, y, 'or_lamp', 8)
    d = YY - eye
    w = np.interp(d, [0, 2, 5, 10, 20], [6.8, 5.2, 3.5, 2.2, 1.0]) + 1.6 * np.exp(-((XX - sx) / (5 + 0.5 * np.maximum(d, 0))) ** 2)
    w = w + 1.1 * (vn(XX * 0.28, YY * 1.4, 1.5, 11) - 0.5)
    A.put(YY > eye, 'or_lift_water', whole(np.clip(w, 0.5, 9.4), 2))
    road = poly(P['road'])
    F.put(YY >= np.round(curve(P['river'], XX)), 'or_fir', 2)
    F.put(road, 'or_lift_road', whole(np.clip(4.0 - 0.05 * (YY - 46) + 0.9 * (vn(XX * 0.5, YY * 1.2, 2.2, 21) - 0.5), 1, 9), 2))
    edge = np.round(curve(P['river'], XX))
    F.put(YY == edge, 'or_lift_road', 9)                    # a low kerb at the river's edge, lit by the sun
    F.put(YY == edge + 1, 'or_lift_road', 1.6)
    ahead, off = along_road()
    F.put(road & (YY > edge + 1) & (np.abs(off) < 0.5) & np.any([(ahead >= a) & (ahead < b) for a, b in ((-1, 3), (15, 17.6), (30, 34), (40, 43), (47, 49))], axis=0), 'or_lift_road', 8)
    roses(F, poly([(64, 49), (59, 50), (55, 53), (49, 58), (41, 64.6), (64, 64.6)]))
    uncross(F)
    _STILL[art] = A, F
    return _STILL[art]


def along_road():
    """How far along the middle of the road each pixel lies, and how far to the side of it."""
    x, y = np.linspace(0, 52, 200), curve([(0, 60.4), (20, 59.4), (36, 55.4), (52, 48.6)], np.linspace(0, 52, 200))
    d = np.hypot(XX[..., None] - x, YY[..., None] - y)
    i = d.argmin(-1)
    return x[i], (YY - y[i])


def roses(T, on):
    """The bank beside the road: a dark hedge with a lit upper edge and small round roses."""
    T.put(on, 'or_fir', whole(np.clip(1.2 + 3.4 * vn(XX, YY, 2.3, 31), 0.5, 5), 1))
    T.put(on & ~np.roll(on, 1, 0), 'or_meadow', whole(3.4 + 2.6 * vn(XX, YY, 2.0, 33), 2))
    for x, y, s in ((60, 52, 6.4), (55, 56, 6), (61, 57, 7), (51, 60, 6.6), (57, 61, 5.6), (46, 62, 6)):
        for i, j, t in ((0, 0, 1.6), (1, 0, 0.6), (0, 1, 0), (1, 1, -1.6), (-1, 1, -2.4)):
            T.dot(x + i, y + j, 'or_rose', s + t)


ROAD = [(-12, 63), (2, 63), (18, 63), (27, 60), (36, 55), (43, 51.6), (49, 48)]          # where wheels meet the road
OFF = [18, 24, 30, 35, 39, 42, 45, 48]                                                 # a rider's columns as it rolls off


def rider_at(i, p):
    """Where rider `i` (0 the rear one, 1 the front one) and the look-alike who takes its place are at pose p: (column, rolling)."""
    go = 14 if i else 15
    path = OFF if i else [5, 11] + OFF
    out = []
    if p <= go:
        out.append((path[0], False))
    elif p - go < len(path):
        out.append((path[p - go], True))
    come = [-8, -3, 2, 8, 13, 16, 18] if i else [-8, -3, 2, 5]
    start = 17 if i else 20
    if p >= start:
        out.append((come[min(p - start, len(come) - 1)], p - start < len(come) - 1))
    return out


def boat_at(p):
    """The boat's column at pose p, or None while there is none: it leaves to the right; the next one comes in, waits, and slides on as the span clears."""
    if p <= 8:
        return (26, 29, 33, 38, 43, 48, 53, 58, 62)[p]
    come = (-12, -9, -6, -3, 0, 3, 6, 9, 12, 14, 14, 14, 14, 14, 14, 14, 14, 17, 20, 23)
    return come[p - 12] if p >= 12 else None


def lift_at(p, travel):
    """How many whole pixels the span is up at pose p: down from pose 5 on, up again in the last poses of the loop, one at a time."""
    return max(0, travel - max(0, p - 4)) if p < 18 else max(0, p - (BEATS - travel))


GLINTS = [(45, -4, 9), (47, -2, 6), (48, 3, 4), (49, -5, 5), (51, -3, 4)]          # (row, columns from the sun, length)
ARM = {13: 0.34, 14: 0.68, 22: 0.68, 23: 0.34}
GULLS = [{6: 'look', 7: 'look', 8: 'look', 20: 'sit', 21: 'sit', 22: 'sit', 23: 'sit'}, {},
         {p: 'far low' for p in range(13, 18)}]


def frame_at(p, art):
    P = PLAN[art]
    A, F = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    for n, (y, x, long) in enumerate(GLINTS):                # the sun's broken dashes on the river, sliding a pixel now and then
        at = P['sun'][0] + x + (1 if (p + 5 * n) % 32 < 16 else 0)
        for i in range(at, at + long):
            if A.names[A.name[y, i]] == 'or_lift_water':
                im[y, i] = colours('or_lift_water', np.array(9.2 if 0 < i - at < long - 1 else 7.4))
    S = Side(eye=P['eye'], **P['side'])
    up = lift_at(p, P['travel'])
    B = Tones()
    f = P['far']
    for y in range(47, 51):                                  # the far tower's pier
        for x in range(f['x'] - 5, f['x'] + 1):
            B.dot(x, y, 'or_basalt', (6 if x == f['x'] else 3.4) if y < 50 else 0.6)
    tower(B, f, round(P['weights'][1] + 0.62 * up), flip=True, air=0.6)
    for x in range(0, f['x'] + 1):                           # the road on the far bank side
        for j, t in enumerate((7.4, 1.6)):
            B.dot(x, 45 + j, 'or_steel', t)
    span(B, S, up, P['span'])
    B.lay(im)
    b = boat_at(p)
    if b is not None:
        foot = round(P['boat'] - max(0, b - 26) * 0.12)
        figure(im, BOAT, b, foot, SHIP)
    C = Tones()
    g = P['near']
    hang = round(S.at(0, P['span']['road'] + up)[1])
    for y in range(g['top'], hang):
        C.dot(g['x'] - 2, y, 'or_steel', 4.6)                 # the cables the span hangs on
    tower(C, g, round(P['weights'][0] + up))
    C.lay(im)
    F.lay(im)
    for i in (1, 0):
        for x, rolling in rider_at(i, p):
            foot = round(float(curve(ROAD, x)))
            pose = WAIT if not rolling else RIDE[p % 2] if x < 24 else SMALL[p % 2] if x < 38 else TINY[p % 2]
            figure(im, pose, x, foot, LOOKS[i])
    barrier(im, P['post'], P['reach'], ARM.get(p, 1.0 if 14 < p < 22 else 0.0))
    for i, (x, foot) in enumerate(P['gulls']):
        figure(im, GULL[GULLS[i].get(p, 'far' if i == 2 else 'sit' if i else 'low')], x, foot, GULL_INK, i < 2)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bridge')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('or_lift_sky', i / 10))) for t in TEXT for i in range(101)) >= 4.6
    skies = {'sunrise': [(y, pk.shade('or_lift_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = set(SHIP.values()) | set(GULL_INK.values()) | {c for look in LOOKS for c in look.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
