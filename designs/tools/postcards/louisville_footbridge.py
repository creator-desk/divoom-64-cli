"""louisville-footbridge: Walking Bridge, for the Kentucky series.

The picture. Dusk on the Ohio at Louisville. We stand on the bank below the first stone pier of an old iron railway
bridge that is a footbridge now, and its spans run away from us to the right, one hump behind another, to the trees of the
far bank. The steel itself is lit: soft bands of teal, violet, amber and rose lie along it, each a few panels of the truss
wide. A warm line of light marks the walkway, where small people cross: two cyclists, someone with a dog, and a stroller
or two. The broad deep blue river holds the bridge's colours in long broken dashes. The last rose of the day is low
behind a dark line of trees.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): the colours travel once along the
bridge, from the near bank to the far one, a whole panel at a time, and are back where they began. Everyone crosses the
same way, away from us, with room between them: a dog walker, whose dog sits down to look at the water and then trots on, a
stroller, and two cyclists well apart. No one ever covers anyone else. Everyone who leaves is followed by someone alike, so
the loop closes. Frame 0: a cyclist, the stroller and the dog walker on the near span.

The face. The same bridge, lower, with its highest chord below row 28; the clock and the date sit on plain deep dusk sky.

The bridge (`Bridge`) is one plane, laid out in spans and seen in one perspective: `to` takes a place along it and a height
to the panel. Each member is a line between two panel points (`members`): uprights, one slanting brace to a panel, and
the top chord. No tie or handrail crosses an upright, so nothing makes a cross.
The light (`hue`) is a ring of four colours of nearly one brightness with a chosen colour half-way between each two, so no
change goes grey or dips. A panel takes 1.5 seconds to change and then rests.
Text: the series' dark-scene pair, light on dark, on the sky's steps up to `ky_footbridge_sky` 3.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'louisville-footbridge'
FRAMES, SPEED = 48, 200
META = {"title": "Walking Bridge", "category": "creative",
        "description": "An old iron railway bridge at Louisville, now a footbridge, lit in slowly changing colours over the "
                       "Ohio at dusk as cyclists and a dog walker cross. #kentucky #louisville #pixelart"}
# the series' pair for dusk, night and indoor scenes: a silver-mint clock and a gold date
TEXT_DARK = ('#E2F6E2', '#FFD45E')

pk.register_ramps({
    # the last of the dusk: deep blue (0-2), blue-violet (3-4), mauve (5-6), rose (7-8), peach (9-10)
    'ky_footbridge_sky': pk.make_ramp(['#24307C', '#34429A', '#4A50A4', '#7A5CA6', '#B8709E', '#EC9494', '#FFC49C']),
    # the Ohio: deep blue-violet (0-3), violet (4-6), the sky's rose on it (7-10)
    'ky_footbridge_river': pk.make_ramp(['#141A4E', '#1E2868', '#303884', '#504A9C', '#8A62A6', '#D088A4']),
    # trees, far town and the bank at our feet: blue-green dark, up to a leaf that catches the bridge's light
    'ky_footbridge_bank': pk.make_ramp(['#0C1838', '#14304C', '#1E4C5C', '#3A7468', '#7CA878']),
    # the piers' limestone in the dusk: violet shade to a rose-buff face
    'ky_footbridge_pier': pk.make_ramp(['#221E54', '#443A74', '#75608E', '#AC8CA0', '#E2BEB0']),
})

YY, XX = np.mgrid[0:N, 0:N].astype(float)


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
    t = min(1.0, max(0.0, t))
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


def put(im, on, name, step):
    im[on] = colours(name, np.broadcast_to(step, (N, N)).astype(float))[on]


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(hor=45, x0=2.0, b=74.0, c=0.90, deck=13.6, rise=31.0, eye=4.8,
               sky=[(0, 0.6), (10, 1.6), (20, 3.2), (29, 5.2), (37, 7.4), (45, 9.0)],
               clouds=[(8, 45, 55, 0.9), (9, 39, 61, 1.9), (10, 43, 50, 1.1), (15, 56, 63, 0.9), (16, 50, 63, 1.9),
                       (5, 0, 8, 1.6), (6, 0, 4, 0.9)], stars=[(33, 3), (59, 3), (17, 1)],
               town=[(17, 23, 3, 4.4)], windows=[(21, 3), (47, 1)],
               bank=[(0, 53), (7, 55), (13, 59), (19, 64)]),
    False: dict(hor=54, x0=2.0, b=74.0, c=0.90, deck=9.8, rise=21.6, eye=3.0,
                sky=[(0, 1.0), (12, 2.0), (25, 3.0), (33, 4.8), (43, 7.2), (54, 9.0)],
                clouds=[], stars=[],
                town=[(17, 23, 3, 4.4)], windows=[(21, 3), (47, 1)],
                bank=[(0, 58), (7, 60), (12, 64)]),
}
PANELS = (6, 4, 3, 2)                  # panels of the truss in each span, near to far: fewer where they would run together
HUMP = {6: (0, 0.74, 0.92, 1.0, 1.0, 0.84, 0), 4: (0, 0.86, 1.0, 0.92, 0), 3: (0, 1.0, 0.96, 0), 2: (0, 1.0, 0)}
TALL = (1.0, 0.86, 0.80, 0.74)        # how tall each span's truss is, beside the near one: the far ones are lower and longer


class Bridge:
    """The bridge's near side as a plane: q spans along it from the first pier, z over our eye."""

    def __init__(self, P):
        self.P = P

    def to(self, q, z):
        w = 1 / (1 + self.P['c'] * q)
        return (self.P['x0'] + self.P['b'] * q) * w, self.P['hor'] - z * w

    def along(self, x):
        return (self.P['x0'] - x) / (self.P['c'] * x - self.P['b'])

    def scale(self, x):
        return 1 / (1 + self.P['c'] * self.along(x))

    def deck_row(self, x):
        """The row of the lit walkway at a column."""
        return int(round(self.P['hor'] - self.P['deck'] * self.scale(x)))


def panel_at(q):
    """Which panel of the truss, counted from the near bank, is at q spans along."""
    n = 0
    if q < 0:
        return -1
    for i, k in enumerate(PANELS):
        if q < i + 1:
            return n + int((q - i) * k)
        n += k
    return n


# ---- the light on the steel

RING = ['#34CFC2', '#6CB4F4', '#B49AFF', '#EE8CC0', '#FFA94C', '#FF9078', '#FF82B4', '#B896EC']
RING = np.array([rgb(c) for c in RING], float)      # teal, violet, amber, rose, with the colour half-way after each
BAND = 3                              # panels to a band of colour
SET = 2.40                            # which colours stand where at frame 0
CHANGE = 0.62                         # the part of a band's time in which a panel changes; then it rests
NIGHT = np.array(rgb('#2A2468'), float)


def hue(i, p):
    """The light on panel i at pose p."""
    u = (4 * p / BEATS - i / BAND + SET) % 4
    j, f = int(u), min(1.0, (u % 1) / CHANGE)
    f = round(f * 5) / 5
    a, m, b = RING[2 * j], RING[2 * j + 1], RING[(2 * j + 2) % 8]
    return a + (m - a) * 2 * f if f < 0.5 else m + (b - m) * (2 * f - 1)


def lit(c, strength):
    """A colour of light on steel, 1 full, less in the shade; over 1 it goes toward cream."""
    if strength > 1:
        return c + (np.array([255., 246, 224]) - c) * (strength - 1)
    return NIGHT + (c - NIGHT) * strength


def line(x0, y0, x1, y1, steep):
    """The pixels of a line, one to a row (steep) or one to a column."""
    if steep:
        a, b = sorted((int(round(y0)), int(round(y1))))
        return [(int(round(x0 + (x1 - x0) * (y - y0) / ((y1 - y0) or 1))), y) for y in range(a, b + 1)]
    a, b = sorted((int(round(x0)), int(round(x1))))
    return [(x, int(round(y0 + (y1 - y0) * (x - x0) / ((x1 - x0) or 1)))) for x in range(a, b + 1)]


def members(P):
    """Every pixel of lit steel, {(x, row): (panel, strength, whether it is a brace)}, braces first, then
    uprights, then the chord."""
    B, out, n = Bridge(P), {}, 0
    back = lambda q, z: (B.to(q, z)[0] - 3.4 / (1 + P['c'] * q), B.to(q, 0.93 * z)[1])
    for j in range(4):                                   # the near span's far side, dim behind the near one
        h = [P['deck'] + P['rise'] * HUMP[6][j + m] for m in (0, 1)]
        a, b = back(j / 6, h[0]), back((j + 1) / 6, h[1])
        for q in line(*a, *b, abs(b[1] - a[1]) > abs(b[0] - a[0])):
            out[q] = (j, 0.0, False)
    for i, k in enumerate(PANELS):
        top = [B.to(i + j / k, P['deck'] + P['rise'] * TALL[i] * HUMP[k][j]) for j in range(k + 1)]
        low = [B.to(i + j / k, P['deck']) for j in range(k + 1)]
        for j in range(1, k - 1):                        # one brace a panel, leaning in toward the middle of the span
            a, b = (top[j], low[j + 1]) if j < k / 2 else (low[j], top[j + 1])
            if i < 2:
                for q in line(*a, *b, True):
                    out[q] = (n + j, (0.70, 0.46)[i], True)
        for j in range(1, k):
            x = int(round(top[j][0]))
            for y in range(int(round(top[j][1])), int(round(low[j][1])) + 1):
                out[x, y] = (n + j, 0.86 if i < 2 else 0.66, False)
                if i == 0 and j < 3:
                    out[x + 1, y] = (n + j, 0.50, False)
        for j in range(k):
            a, b = top[j], top[j + 1]
            steep = j in (0, k - 1)
            for x, y in line(*a, *b, steep and abs(b[1] - a[1]) > abs(b[0] - a[0])):
                if i == 0:
                    under = (x + 1, y) if steep and j == 0 else (x - 1, y) if steep else (x, y + 1)
                    out[under] = (n + j, 0.62, False)
                out[x, y] = (n + j, 1.12 if i < 2 else 0.9, False)
        n += k
    return {q: v for q, v in out.items() if 0 <= q[0] < N and 0 <= q[1] < N and q[1] < B.deck_row(q[0])}


# ---- what stands still

def piers(im, P):
    """The stone piers, a paler face and a shaded side, from under the deck down into the water."""
    B = Bridge(P)
    for i in (3, 2, 1, 0):
        x, top = B.to(i, P['deck'])
        w = 1 / (1 + P['c'] * i)
        foot = P['hor'] + P['eye'] * w
        wide = max(1.0, 4.2 * w)
        flare = 0.07 * (YY - top)
        on = (YY >= top) & (YY <= round(foot)) & (XX >= np.round(x - wide - flare)) & (XX <= np.round(x + wide + flare))
        step = np.where(XX > np.round(x + 0.25 * wide), 2.4, 5.6)
        if i < 2:                                        # a course of shade here and there, never right across
            joint = (np.round(YY - top) % 4 == 3) & (vn(XX, YY, 2.6, 5 + i) > 0.5)
            step = step - 1.4 * joint
        put(im, on, 'ky_footbridge_pier', whole(step - 2.0 * (YY - top < 4 * w + 1), 2))
        put(im, on & (YY == round(foot)), 'ky_footbridge_pier', 0.4)


def river(P):
    """The river's tones: rose under the far trees, then deep blue-violet, in long level bars."""
    d = np.clip((YY - P['hor']) / (N - P['hor']), 0, 1)
    s = 7.6 - 6.0 * d ** 0.42 + 2.4 * (vn(XX * 0.16 + 3, YY, 1.5, 31) - 0.5)
    return whole(np.clip(s, 0.4, 8))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        put(im, YY < N, 'ky_footbridge_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
        for row, x0, x1, up in P['clouds']:
            put(im, (YY == row) & (XX >= x0) & (XX <= x1), 'ky_footbridge_sky', whole(np.interp(row, *zip(*P['sky'])) + up, 4))
        for x, y in P['stars']:
            im[y, x] = rgb('#C8CCF4')
        for x0, x1, high, step in P['town']:
            put(im, (XX >= x0) & (XX <= x1) & (YY < P['hor']) & (YY >= P['hor'] - high), 'ky_footbridge_bank', step)
        top = P['hor'] - 1.2 - 2.2 * vn(XX, 0 * XX, 9, 4)
        put(im, (YY >= np.round(top)) & (YY < P['hor']), 'ky_footbridge_bank', 2.6)
        put(im, (YY >= np.round(top + 1.4)) & (YY < P['hor']), 'ky_footbridge_bank', 1.4)
        floor = np.array([Bridge(P).deck_row(x) for x in range(N)])[None, :]
        put(im, (XX >= 38) & (YY > floor + 1) & (YY < P['hor'] - 1), 'ky_footbridge_bank', 2.6)   # no scraps of sky there
        for x, up in P['windows']:
            im[P['hor'] - up, x] = rgb('#FFC064')
        put(im, YY >= P['hor'], 'ky_footbridge_river', river(P))
        piers(im, P)
        _STILL[art] = im
    return _STILL[art].copy()


def bank(im, P):
    """The grass bank at our feet, ragged at its edge."""
    xs, ys = zip(*P['bank'])
    edge = np.interp(XX, xs, ys) - 2.2 * (vn(XX, 0 * XX, 1.5, 61) - 0.3)
    on = (YY >= np.round(edge)) & (XX <= xs[-1])
    put(im, on, 'ky_footbridge_bank', whole(2.4 + 2.2 * (vn(XX + 0.4 * YY, YY * 0.4, 1.4, 62) - 0.5)))
    put(im, on & (YY < np.round(edge) + 1), 'ky_footbridge_bank', 5.0)


# ---- the light on the water

def dashes(P):
    """The dashes of the bridge's light on the river: (row, first column, length, strength, which way it drifts), fixed for
    the whole loop. Rows are used in turn with a gap between; each span has its own, with dark water under each pier."""
    B, out = Bridge(P), []
    for i in range(3):
        w0, w1 = 1 / (1 + P['c'] * i), 1 / (1 + P['c'] * (i + 1))
        a, b = B.to(i, 0)[0] + 5.0 * w0, B.to(i + 1, 0)[0] - 4.6 * w1
        r = P['hor'] + (4, 3, 2)[i]
        n = 0
        while r < N:
            d = (r - P['hor']) / (N - P['hor'])
            x = a + (b - a) * 0.34 * float(_hash(r, i, 3))
            while x < b - 1:
                long = (3 + 7 * float(_hash(r, x, 4))) * (1.0, 0.7, 0.5)[i]
                end = min(b, x + long)
                if end - x >= 1.6:
                    out.append((r, int(round(x)), int(round(end - x)), (0.80 - 0.36 * d) * (0.8 + 0.3 * float(_hash(r, x, 6))),
                                1 if n % 2 else -1))
                x = end + 1.6 + 4 * float(_hash(r, x, 5)) * (1.0, 0.6, 0.4)[i]
            r += 2
            n += 1
    return out


def water(im, P, p):
    """Lay the light on the river, each dash the colour of the steel over it, sliding a pixel out and back once a loop."""
    B = Bridge(P)
    for r, x0, long, strong, way in dashes(P):
        slip = int(round(1.4 * way * math.sin(2 * math.pi * (p / BEATS + 0.13 * r))))
        for x in range(x0 + slip, x0 + slip + long):
            if 0 <= x < N:
                c = lit(hue(panel_at(B.along(min(max(x, 9), 62))), p), strong)
                im[r, x] = c


# ---- the people on the walkway, in three sizes

# h hair or helmet, s skin, c coat, d the coat's shade, t trousers, w a wheel's rim, b the bicycle's frame; all face right.
# A wheel is an open ring with the scene showing through it (g: its corners, half dark, so the small ring looks round), and
# the rider's leg works in the gap between the two.
CYCLIST = {6: [['....hh...', '....hs...', '..ccc....', '.dcc.ss..', '..ttbbb..', '.ww.t.ww.', 'w..wtw..w', 'w..w.w..w', '.ww...ww.'],
               ['....hh...', '....hs...', '..ccc....', '.dcc.ss..', '..ttbbb..', '.ww.t.ww.', 'w..wtw..w', 'w..wtw..w', '.ww...ww.']],
           5: [['...hh..', '...hs..', '.dccss.', '..tbbb.', 'gwgtgwg', 'w.wtw.w', 'gwg.gwg'],
               ['...hh..', '...hs..', '.dccss.', '..tbbb.', 'gwgtgwg', 'w.wtw.w', 'gwgtgwg']]}
WALKER = {6: [['hs', 'cc', 'dc', 'dc', 'tt', 't.'], ['hs', 'cc', 'dc', 'dc', 'tt', '.t']],
          5: [['hs', 'cc', 'dc', 'tt', 't.'], ['hs', 'cc', 'dc', 'tt', '.t']],
          4: [['hs', 'cc', 'dc', 'tt'], ['hs', 'cc', 'dc', 't.']]}
# k the dog's coat, n its muzzle and chest; by the size of the person with it
DOG = {'walk': {6: [['....kk.', 'k...kkn', '.kkkk..', '.k..k..'], ['....kk.', 'k...kkn', '.kkkk..', '..kk...']],
                4: [['...kk.', 'kkkkkn', '.k..k.'], ['...kk.', 'kkkkkn', '..kk..']]},
       'sit': [['...kk..', '...kkn.', '..kkn..', '.kkkk..']]}


def sprite(out, rows, x0, foot, ink):
    """Lay a hand-drawn sprite into {(x, row): colour}, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= x < N and 0 <= y < N:
                out[x, y] = ink[ch]


RIDERS = [dict(h='#FFF0D0', s='#F6BC94', c='#E8403C', d='#A82844', t='#5C78D8', w='#1C1848', g='#6A4A88', b='#FFE27A'),
          dict(h='#3CD0C0', s='#A86C4C', c='#FFD050', d='#C08A30', t='#4C9CB0', w='#1C1848', g='#6A4A88', b='#FF8C9C')]
STROLLER = dict(h='#3A1C30', s='#E8A880', c='#A8DCFF', d='#6C9CDC', t='#2A2A64')
DOGGY = dict(h='#2A1830', s='#B87850', c='#2E9C6C', d='#1C6858', t='#221C4C')
DOGINK = dict(k='#562426', n='#FFE0B4')

# Everyone walks and rides away from us, to the right, in an order that never lets one reach another on the near span: the dog
# walker, a stroller, then two cyclists well apart, then the next dog walker. How far each goes in each pose of its own lap:
WAIT = range(8, 14)                    # the poses in which the dog sits and its walker waits
GO = {'dog': [0 if p in WAIT else 2 for p in range(BEATS)], 'walk': [2] * BEATS, 'ride': [3] * BEATS}
STARTS = {'dog': [(0, -2)], 'walk': [(9, -2)], 'ride': [(17, -9), (23, -9)]}     # (pose it comes in, column)
FIRST = 22                             # the pose of that order which is frame 0
LAST = 52                              # beyond this column a person is too small to draw


def places(kind, p):
    """Where each of a kind is at pose p of the loop: (which one, pose of its own lap, column)."""
    out = []
    for n, (begin, x) in enumerate(STARTS[kind]):
        t = (p + FIRST - begin) % BEATS
        for lap in (0, 1):
            out.append((n, t, x + sum(GO[kind][:t]) + lap * sum(GO[kind])))
    return out


def size(B, x):
    w = B.scale(max(x, 0))
    return 6 if w > 0.80 else 5 if w > 0.565 else 4


def people(P, p):
    """Everyone on the walkway at pose p, as {(x, row): colour}."""
    B, out = Bridge(P), {}

    def stand(rows, x, ink, last=LAST):
        if x + len(rows[0]) - 1 <= LAST or last < LAST:
            foot = B.deck_row(min(max(x + len(rows[0]) // 2, 0), N - 1)) - 1
            mine = {}
            sprite(mine, rows, x, foot, ink)
            out.update({q: c for q, c in mine.items() if q[0] <= last})

    for _, t, x in places('dog', p):
        waits, sits = t in WAIT, t in WAIT[1:-1]
        stand(WALKER[size(B, x)][0 if waits else t % 2], x, DOGGY)
        stand(DOG['sit'][0] if sits else DOG['walk'][6 if size(B, x + 4) > 4 else 4][0 if waits else t % 2], x + 3, DOGINK)
    for _, t, x in places('walk', p):
        stand(WALKER[size(B, x)][t % 2], x, STROLLER)
    post = int(B.to(1, 0)[0]) - 2                        # the cyclists leave behind the near span's end post
    for n, t, x in places('ride', p):
        if x < post - 2:                                 # once only a scrap of a wheel would show, leave it out
            stand(CYCLIST[6 if B.scale(max(x, 0)) > 0.72 else 5][t % 2], x, RIDERS[n], post)
    return out


# ---- the loop

def frame_at(p, art):
    P = PLAN[art]
    im = still(art)
    B = Bridge(P)
    water(im, P, p)
    bank(im, P)
    crowd = people(P, p)
    beside = {(x + a, y) for x, y in crowd for a in (-1, 1)}
    for (x, y), (i, strong, brace) in members(P).items():
        if not (brace and (x, y) in beside):             # a brace breaks off beside a person; an upright runs on to the deck
            im[y, x] = lit(hue(i, p), strong)
    for x in range(N):                                   # the deck: a warm line of light, lit steel, the girder's shade
        r = B.deck_row(x)
        c = hue(panel_at(B.along(x)), p)
        im[r, x] = rgb('#FFE4AC')
        im[r + 1, x] = lit(c, 0.62)
        for d in range(2, 4 if B.along(x) < 1 else 3):
            im[r + d, x] = lit(c, 0.14)
    for (x, y), c in crowd.items():
        im[y, x] = rgb(c)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'bridge lights')


if __name__ == '__main__':
    stops = [(r, hexc(colours('ky_footbridge_sky', np.array(whole(s, 4))))) for r, s in PLAN[False]['sky']]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies={'dusk': stops})
    pk.finish(problems, code)
