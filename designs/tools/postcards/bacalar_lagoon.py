"""bacalar-lagoon: a child jumps off the end of a jetty, the splash lands on somebody dozing in a hammock over the water, and a trailing foot answers it; Bacalar, Mexico, for 18 March 2029, on a 64x64 LED panel.

The picture. A clear lagoon seen from a little above, in bands that bend and break: white sand and pale aqua in front, turquoise, blue, and deep ink far out under a low line of mangroves. A small sailing boat with a plain sail crosses, its shadow on the sand below it. From the right the end of a wooden jetty with one low step, an empty hammock slung between its posts; at the left a second hammock between two posts that stand in the water, a grown-up in it with an open book, one foot in the lagoon.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The child is in the air, arms up; the splash throws drops over the hammock. The grown-up opens an eye, a hand leaves the book and wipes the face, twice. The child comes up laughing, takes hold of the low step, climbs out and stands on the jetty's end. The foot in the water draws back and flicks a handful of lagoon across the gap; the child laughs with both arms up, runs back along the planks, turns, and comes again at a run.

How the loop closes. The run ends in the jump that is the first frame, and the grown-up's eyes are shut again. The child is out of sight only under water, for four poses. The boat leaves at the left; about a second later the bow of a boat comes in at the right.

The face. The clock stands on the deep far water, one even band of dark blue from row 4 to row 26 with the light text pair; its long swells lie still. Everything that moves stays below row 28: the boat sails lower with a shorter sail, the hammock's posts end below its hull so that mast and post never join into a cross, and jetty and hammock stand four rows lower than in the art.

Facts, each from a page that was read. Wikipedia on Lake Bacalar: about 2 km wide, clear and blue partly because of its white limestone bottom, 15 to 18 m deep on average; the length is 60 km there, 42 km in the magazine Chilango and about 50 km on the travel pages of the Barcelo hotels, which name turquoise, greenish blue and navy and put the colours down to depth and bottom, and advise a sailing boat as the gentler way to see the lagoon. Civitatis on a sailing trip there: mangroves, clear water, no engine named. Mexico Desconocido: a wooden jetty of a kilometre at the Ecoparque, people who sit on the jetties, kayaks and sails. Hammocks over the water were found only in search extracts, so no source is claimed for them.

Sizes. The grown-up would stand about 24 rows high, the child stands 15: 14 px to the metre with 1.59 to 1.72 m for adults in Mexico (Wikipedia's table of heights) and 1.10 m at five years (WHO growth standards). An arm is 7.0 px from shoulder to hand for the grown-up and 5.6 px for the child, in every pose. The hammock is 25 px from post to post, 1.8 m; Wikipedia gives 1.8 to 3.3 m for the bed. The jetty shows its last 2 m. The boat's hull is 19 px; a Wayfarer dinghy is 4.83 m long with a mast of 6.78 m (Wikipedia), so the boat stands at 4 px to the metre, and its mast should be 27 rows: it is 17 in the art and 12 on the face.

Where it departs from them. People, jetty and near hammock are to one scale, the boat is smaller by its distance, though it sails only a few metres behind them. The bands lie much closer together than in the real lagoon. The boat's shadow lies on the bottom also where the water would be too deep to show it, only fainter. The jetty, the step and the hammocks are invented.

New here: `mx_sevenblue` in a finished picture; the helpers `depth` and `bands` (seven steps of one ramp with soft wandering edges), `sink` (a shadow under water that follows each band), `boat_shade`, `child`, `dozer`, `hang`, `flick`, `wet`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bacalar-lagoon'
FRAMES, SPEED = 48, 200
META = {"title": "Lagoon of Seven Blues", "category": "nature",
        "description": "Bacalar's clear lagoon lies in bands from white sand to deep blue. A small sailing boat slides over its own shadow, a child cannonballs off the end of a wooden jetty, and the splash lands on somebody dozing in a hammock over the water, who has a foot trailing and knows how to answer. "
                       "#bacalar #mexico #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_softmorning': pk.make_ramp(['#4A66A4', '#7CA2CA', '#AECCCC', '#DCDEBE', '#F6E9C2', '#FFF8E2']),
    'mx_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'mx_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_sevenblue': pk.make_ramp(['#0A1E5A', '#12489A', '#1E82C0', '#3CB8CC', '#8CE0D4', '#F0F8E0']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_sailcloth': pk.make_ramp(['#46588E', '#7E94BE', '#B4C6DC', '#E2E6E6', '#F8F2E2', '#FFFEF6']),
    'mx_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mx_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mx_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('mx_softmorning', 'mx_sevenblue',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version
# far: row of the far shore; deck: top row of the jetty's planks; sail: rows from the boat's waterline to its masthead; lane: that waterline; fall: how far the boat's shadow lies to the right and below on the sand
PLAN = {
    True: dict(far=6, deck=44, lane=29, sail=17, fall=(4, 7), base=[(7, 1.3), (12, 1.7), (17, 3.0), (24, 4.4), (31, 5.4), (39, 6.0), (47, 6.6), (55, 7.3), (63, 7.8)]),
    False: dict(far=3, deck=49, lane=39, sail=11, fall=(3, 5), base=[(4, 1.5), (26, 1.7), (30, 2.8), (35, 4.2), (40, 5.2), (47, 6.2), (55, 7.0), (63, 7.7)]),
}
BLUES = np.array([1.5, 2.5, 3.5, 4.6, 5.7, 6.8, 7.8])                          # the seven blues, as steps of one ramp


def at_pose(table, p):
    """The last entry of a {pose: value} table at or before pose p."""
    return table[max(q for q in table if q <= p)]


def stack(T, B, on=None):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0 if on is None else (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, for what tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def elbow(a, b, bone, side=1):
    """The joint of a limb of two equal bones between a and b; side 1 bends it below the line of a reach to the right. The build stops when b is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def line(T, a, b, name, step):
    """A line one pixel wide without corners doubled."""
    n = max(1, int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))))
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, name, step)


# ---- the lagoon

def bank_row(P, art):
    return P['lane'] + (5 if art else 3)


def depth(art, x, y):
    """The step of the water before it is parted into bands: 0 deep, 10 dry sand. Banks and pools bend it, so that no band runs level."""
    P = PLAN[art]
    d = P['deck']
    v = np.interp(y, [r for r, _ in P['base']], [s for _, s in P['base']])
    open_ = np.clip((y - (9 if art else 27)) / (6.0 if art else 3.0), 0, 1)
    v = v + open_ * (2.3 * (vn(x / 21.0, (y + .13 * x) / 3.6, 1.0, 114) - .5) + 1.1 * (vn(x / 9.0, (y - .08 * x) / 1.9, 1.0, 12) - .5))
    bank = bank_row(P, art) - .05 * (x - 26)                       # a long bank of white sand under the boat's way
    v = v + open_ * .022 * (x - 32) * np.clip((bank_row(P, art) - y) / 8.0, 0, 1)          # the deep side runs aslant
    v = v + 2.4 * np.exp(-((y - bank) / (3.4 if art else 2.6)) ** 2 - np.maximum(np.abs(x - 26) - 18, 0) ** 2 / 160.0)
    mid = np.interp(y, [d - 10, d - 2, d + 6, d + 13, d + 18], [47, 39, 35, 34, 30]) + 1.8 * np.sin(y / 2.1)
    half = np.interp(y, [d - 10, d - 2, d + 6, d + 13, d + 18], [9, 6, 6.5, 8.5, 7])
    v = v - 1.9 * np.exp(-((x - mid) / half) ** 2) * np.clip((y - bank - 1) / 4.0, 0, 1) * np.clip((d + 19 - y) / 4.0, 0, 1)   # a deeper channel off the jetty's end
    v = v + .9 * np.exp(-((x - 12) / 11.0) ** 2 - ((y - d - 17) / 5.0) ** 2)
    return v


def bands(art):
    """The seven blues: each pixel the mean of four samples, so that an edge has one soft pixel."""
    out = np.zeros((N, N))
    for dx in (-.25, .25):
        for dy in (-.25, .25):
            v = depth(art, XX + dx, YY + dy)
            out += BLUES[np.abs(v[..., None] - BLUES).argmin(-1)] / 4
    return out


def net(art, p):
    """The net of light on the sand: the seams between cells whose middles each go round a small circle once a loop, so that it sways and closes."""
    s = PLAN[art]['lane'] - 8
    k = np.clip(.34 + .66 * (YY - s) / (N - 1 - s), .3, 1)
    rows = np.cumsum(1 / (.55 * k[:, 0]))
    u, v = (XX - 32) / k, rows[:, None] * np.ones((1, N))
    size = 12.0
    cu, cv = np.floor(u / size), np.floor(v / size)
    d = []
    for i in range(-2, 3):
        for j in range(-2, 3):
            a, b = cu + i, cv + j
            turn = 2 * np.pi * (p / BEATS + _hash(a, b, 3))
            x = (a + .18 + .64 * _hash(a, b, 1)) * size + 2.4 * np.cos(turn)
            y = (b + .18 + .64 * _hash(a, b, 2)) * size + 2.4 * np.sin(turn)
            d.append(np.hypot(u - x, v - y))
    d = np.sort(np.array(d), 0)
    return np.clip(1 - (d[1] - d[0]) / 2.4, 0, 1)


def water(T, art, p):
    P = PLAN[art]
    v = _BANDS.setdefault(art, bands(art))
    shallow = np.clip((v - 4.0) / 3.0, 0, 1)
    v = v + .85 * net(art, p) * shallow
    deep = np.clip((4.0 - v) / 1.5, 0, 1)                                      # long low swells where it is deep; they lie still
    v = v + deep * .45 * ((vn(XX / 9.0, YY / 1.1, 1.0, 21) > .66) * 1.0 - (vn(XX / 11.0, YY / 1.2, 1.0, 22) > .7) * .8)
    v = v + .4 * (vn(XX / 7.0, YY / 1.1, 1.0, 23) > .74) * np.clip((v - 2.6) / 1.0, 0, 1) * np.clip((6.4 - v) / 1.0, 0, 1)
    T.put(YY >= P['far'], 'mx_sevenblue', v)


_BANDS = {}


def sky(T, art):
    far = PLAN[art]['far']
    T.put(YY < far, 'mx_softmorning', np.interp(YY, [0, far], [2.6, 5.4]))
    top = far - 1.2 - 1.5 * vn(XX / 9.0, 0 * XX, 1.0, 32) - .5 * vn(XX / 3.0, 0 * XX, 1.0, 31)     # low mangroves
    T.put((YY >= np.round(top)) & (YY < far + 1), 'mx_willow', 3.4)
    T.put((YY == np.round(top)) & (vn(XX / 4.0, 0 * XX, 1.0, 33) > .5), 'mx_willow', 4.6)
    T.put(YY == far, 'mx_willow', 2.0)


def sink(T, on, by=1.0):
    """A shadow on the sand under clear water: strong where it is shallow and pale, almost nothing where it is deep, so that it changes colour with every band."""
    m = on & T.isa('mx_sevenblue')
    T.lift(m, -by * np.interp(T.step, [2.0, 3.5, 5.7, 7.8], [.3, .9, 1.9, 2.8]))


# ---- the sailing boat
HULL = ['.................yy',
        'yyyyyyyyyyyyyyyyyy.',
        '.pppppppppppppppp..',
        '..PPPPPPPPPPPPP....']


def boat(art, p):
    """The boat sails to the left. Returns its painting and the mask of its outline above the water."""
    P = PLAN[art]
    B = Tones()
    x, w = (43 - 3 * p + 23) % 96 - 23, P['lane']                               # left end and waterline
    if not -22 < x < 66:
        return B, B.step >= 0, x
    ink = dict(y=('mx_paint_cream', 8.0), p=('mx_wallpink', 3.8), P=('mx_wallpink', 2.4))
    B.sprite(HULL, x + 1, w, ink, True)
    top = w - P['sail']
    foot = w - 4
    # mast raked a little; the sail hangs behind it, its foot rises toward the stern
    line(B, (x + 7, foot + 1), (x + 8, top), 'mx_bark', 4.0)
    k = (foot - top)
    lee = lambda y: x + 9 + (y - top) / k * (11 if art else 9.5) + 1.3 * np.sin(np.pi * np.clip((y - top) / k, 0, 1))
    on = (YY > top) & (XX >= x + 8) & (XX <= lee(YY)) & (YY <= foot - .16 * (XX - x - 8))
    B.put(on, 'mx_sailcloth', 7.6 - 1.1 * np.clip((XX - x - 8) / 8.0, 0, 1) - .5 * (YY > foot - 4))
    # one sailor in the stern
    B.sprite(['.hh.', '.sh.', '.cc.', 'cccc'], x + 14, w - 3, dict(h=('mx_hair', .8), s=('mx_skin', 4.4), c=('mx_marigold', 5.6)))
    return B, B.step >= 0, x


def boat_shade(T, art, on):
    dx, dy = PLAN[art]['fall']
    w = PLAN[art]['lane']
    # the sun stands high at the left: the outline lies on the bottom turned over and pressed flat, right below the hull
    m = np.zeros((N, N), bool)
    for y in range(N):
        src = w - 1 - (y - w - 2) if y < w + 4 else w - 5 - int(round((y - w - 4) * 2.8))
        if y >= w + 2 and w - PLAN[art]['sail'] <= src <= w:
            m[y] = shifted(on, dx, 0)[src]
    sink(T, m)


# ---- the jetty and the empty hammock under its edge
END = 43


def jetty(T, art):
    d = PLAN[art]['deck']
    sink(T, box(END - 2, d + 14, 63, d + 17) & (YY < d + 16 + .06 * (XX - 50)), .8)
    wood = 'mx_haywood'
    for x in (50, 57):                                                         # the far row of posts, in the shade under the deck
        T.put(box(x, d + 5, x, d + 9), wood, 2.6)
    for x in POSTS_IN:
        T.put(box(x, d + 5, x + 1, d + 12), wood, 3.2)
        T.put(box(x, d + 5, x, d + 12), wood, 4.8)
        T.put(box(x, d + 13, x + 1, d + 14), 'mx_sevenblue', 4.6)
    # the empty hammock between them
    u = np.sin(np.pi * np.clip((XX - POSTS_IN[0] - 1.5) / 12.0, 0, 1))
    top, low = np.round(d + 5.6 + 2.2 * u), np.round(d + 6 + 4.0 * u ** .55)
    on = (XX >= POSTS_IN[0] + 2) & (XX <= POSTS_IN[1] - 1)
    T.put(on & (YY >= top) & (YY <= low), 'mx_marigold', 4.2)
    T.put(on & (YY == top), 'mx_marigold', 3.2)
    T.put(on & (YY == np.minimum(top + 1, low)), 'mx_marigold', 6.6)
    # the low end, one step down from the deck
    line(T, (POSTS_IN[0], d + 12), (39, d + 7), wood, 3.6)                     # a slanting brace carries it
    T.put(box(END - 5, d + 5, POSTS_IN[0], d + 6), wood, 6.4)
    T.put(box(END - 5, d + 5, END, d + 5), wood, 7.4)
    T.put(box(END - 5, d + 7, POSTS_IN[0], d + 7), wood, 3.0)
    T.put(box(END, d + 1, 63, d + 3), wood, 6.4)
    for x in (46, 49, 53, 56, 61):
        T.put(box(x, d + 1, x, d + 3), wood, 5.4)
    T.put(box(END, d, 63, d), wood, 7.6)
    T.put(box(END, d + 4, 63, d + 4), wood, 3.0)


POSTS_IN = (46, 60)


# ---- people. Letters: h hair, H lit hair, s skin, l a soft nose from the front, n nose in profile, m mouth, k corner of a smile, e eye, d shut eye
def ink(skin, hair):
    return dict(h=('mx_hair', hair), H=('mx_hair', hair + 1.2), s=('mx_skin', skin), l=('mx_skin', skin + .5), n=('mx_skin', skin + .7), m=('mx_skin', skin - 1.0), k=('mx_skin', skin - .4),
                e=('mx_hair', 0), d=('mx_skin', skin - 2.0))


KID, ELDER = ink(4.6, .8), ink(3.6, .3)
KID_SIDE = ['.hhh..',
            'hhhss.',
            'hhses.',
            'hssssn',
            '.smms.',
            '.ssss.']
KID_FRONT = ['.hhhh.',
             'hhHHhh',
             'ssssss',
             'sesses',
             'kslssk',
             'ssmmss',
             '.ssss.']
ELDER_HEAD = ['..hhhh..',
              '.hhHHhh.',
              '.hhhhss.',
              'hhhhsss.',
              'hhhsses.',
              'h.hssssn',
              'h..smms.',
              '...ssss.']
ARMS = {}                                                                     # the length of every arm drawn, for the report
BONE = 2.8                                                                    # half an arm of the child
SHIRT, TRUNKS = ('mx_wallpink', 4.6), ('mx_wallblue', 2.0)
# trunks and legs, looking right
LEGS = {
    'stand': ['.pppp.', '.pppp.', '.s..s.', '.s..s.', '.ss.ss'],
    'wide': ['.pppp.', 'pppppp', 's....s', 's....s', 'ss...ss'],
    'bend': ['.pppp.', 'ppppp.', '.s.ss.', 'ss..s.', '.s..ss'],
    'reach': ['..pppp..', '.pppppp.', '.ss...ss', 'ss.....s', 's.......'],
    'pass': ['..pppp..', '..pppp..', '...sss..', '..ss.s..', '.s...ss.'],
    'tuck': ['.pppp.', 'pppppp', 'ss..ss', 'ss..ss'],
    'fall': ['.pppp.', '.pppp.', '.ss.s.', '.s.ss.', '.ss.s.'],
    'step': ['.pppp.', '.ppppp', '.s..ss', '.s...s', '.ss..s'],
}


def child(T, x, foot, legs, hands, left=False, front=False, eye='e', below=None, lean=0):
    """The child: x is the middle, foot the lowest row; hands: ((dx, dy, side of the elbow), far one first) from each shoulder, as if looking right; below: the first row hidden by the water."""
    B = Tones()
    f = -1 if left else 1
    rows = LEGS[legs]
    hip = foot - len(rows)                                                     # the row above the trunks
    X = lambda c: x + f * c
    top = hip - 3                                                              # the row of the shoulders
    sh = [(X(lean + 1.4), top + .3), (X(lean - 1.4), top + .3)] if not front else [(x - 1.7, top + .3), (x + 1.7, top + .3)]

    def limb(i):
        dx, dy, side = hands[i]
        a = sh[i]
        c = (a[0] + f * dx, a[1] + dy)
        e = elbow(a, c, BONE, side * f)
        ARMS.setdefault('child', set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
        far = i == 0 and not front
        line(B, a, e, 'mx_wallpink', SHIRT[1] - (1.4 if far else -.8))
        line(B, e, c, 'mx_skin', KID['s'][1] - (.9 if far else -.2))
        B.dot(*c, 'mx_skin', KID['s'][1] + (0 if far else .9))
        B.dot(c[0] - np.sign(c[0] - e[0] or f), c[1] - (1 if abs(c[1] - e[1]) < abs(c[0] - e[0]) else 0), 'mx_skin', KID['s'][1] + (0 if far else .9))

    if not front:
        limb(0)
    w = len(rows[0])
    legend = dict(p=TRUNKS, s=('mx_skin', KID['s'][1] + .1))
    B.sprite(rows, x - w // 2 + (1 if left else 0), foot, legend, left)
    for j in range(4):
        k = int(round(lean * (3 - j) / 3))
        for c in range(-2, 2):
            B.dot(X(c + k) + (1 if left else 0) + (0 if left else 0), top + j, SHIRT[0], SHIRT[1] + (.7 if c == (1 if not left else -2) else -.8 if c == (-2 if not left else 1) else 0))
    head = [r.replace('e', eye) for r in (KID_FRONT if front else KID_SIDE)]
    hx = x - 3 if front else x + f * int(round(lean)) - (2 if not left else 3)
    B.sprite(head, hx, top - 1, KID, left)
    if front:
        limb(0)
    limb(1)
    stack(T, B, None if below is None else YY < below)


UP = ((-4.4, -3.3, 1), (4.4, -3.3, -1))                                        # both arms up in a V, from the front
RUN = (((4.2, -1.6, 1), (-2.2, 2.4, 1)), ((-2.4, 2.2, 1), (4.0, -1.0, 1)))
DOWN = ((-2.4, 4.9, 1), (2.4, 4.9, -1))
# pose: (column, rows above the deck of the feet, legs, hands, looks left, from the front, eye)
CHILD = {
    0: (36, 6, 'tuck', UP, 1, 1, 'e'), 1: (34, -3, 'fall', UP, 1, 1, 'e'), 2: None,
    12: (45, 0, 'stand', ((-.6, 5.4, 1), (-1.4, 3.4, 1)), 1, 0, 'e'), 13: (46, 0, 'stand', ((-.6, 5.4, 1), (-1.8, 3.0, 1)), 1, 0, 'e'),
    15: (46, 0, 'wide', UP, 0, 1, 'd'), 17: (46, 1, 'tuck', UP, 0, 1, 'd'), 18: (47, 0, 'pass', RUN[0], 0, 0, 'e'), 19: (50, 0, 'reach', RUN[1], 0, 0, 'e'), 20: (53, 0, 'pass', RUN[0], 0, 0, 'e'),
    21: (56, 0, 'reach', RUN[1], 0, 0, 'e'), 22: (58, 0, 'pass', RUN[0], 0, 0, 'e'), 23: (58, 0, 'stand', DOWN, 0, 1, 'e'), 25: (58, 0, 'bend', RUN[1], 1, 0, 'e'),
    26: (56, 0, 'reach', RUN[0], 1, 0, 'e'), 27: (54, 0, 'pass', RUN[1], 1, 0, 'e'), 28: (51, 0, 'reach', RUN[0], 1, 0, 'e'), 29: (48, 0, 'pass', RUN[1], 1, 0, 'e'),
    30: (44, 0, 'bend', ((-2.0, 3.4, 1), (-3.4, 2.6, 1)), 1, 0, 'e'), 31: (40, 4, 'wide', UP, 1, 1, 'e'),
}


def kid(T, art, p):
    d = PLAN[art]['deck']
    if 6 <= p <= 11:
        sea = d + 13
        if p <= 7:                                                             # up again, laughing, and to the low step
            x = 34 + (p - 6)
            ring = np.abs(np.hypot(XX - x, (YY - sea) * 2.4) - 5.0 - (p - 6)) < .8
            T.put(ring & T.isa('mx_sevenblue'), 'mx_sevenblue', 8.8)
            T.sprite(['.cccc.', 'cccccc'], x - 3, sea + 1, dict(c=('mx_wallpink', 3.6)))
            T.sprite(KID_FRONT if p == 6 else KID_SIDE, x - 3, sea - 1, KID)
            T.put(box(x - 3, sea + 1, x + 3, sea + 1), 'mx_sevenblue', 8.4)
        elif p == 8:                                                           # hands on the low step
            child(T, 34, d + 17, 'stand', ((3.4, -3.8, 1), (4.2, -3.2, 1)), below=d + 14)
        elif p == 9:
            child(T, 35, d + 15, 'stand', ((4.2, -1.6, 1), (5.2, .4, 1)), below=d + 14)
        elif p == 10:
            child(T, 41, d + 4, 'step', RUN[1])
        else:
            child(T, 44, d + 1, 'step', RUN[0])
        return
    now = at_pose(CHILD, p)
    if now:
        x, up, legs, hands, left, front, eye = now
        child(T, x, d + 2 - up, legs, hands, bool(left) and not front, bool(front), eye)


# ---- the hammock and who dozes in it
REACH, THIGH = 3.5, 4.6                                                        # half an arm, and half a leg
BLOUSE = ('mx_jacaranda', 4.0)
POSTS = (1, 26)


def hang(c, d):
    """The hammock's curve: c 0 the far edge, 1 the near edge, 2 its lowest fold."""
    t = np.clip((XX - 2) / 24.0, 0, 1)
    return d - 4 + (7.0, 9.4, 13.0)[c] * np.sin(np.pi * t) ** .75


def limb2(B, who, a, c, bone, side, first, second, r=.85):
    e = elbow(a, c, bone, side)
    B.put(along(e, c, r), *second)
    B.put(along(a, e, r + .1), *first)
    if who:
        ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))


# pose: (hand from the shoulder, elbow's side), eye, foot
HAND = {0: (6.2, -.4, 1), 4: (5.0, -1.6, 1), 5: (3.4, -3.2, 1), 6: (2.6, -4.4, 1), 8: (3.6, -2.8, 1), 9: (2.6, -4.4, 1), 10: (5.0, -1.6, 1), 11: (6.2, -.4, 1)}
EYE = {0: 'd', 3: 'e', 5: 'd', 10: 'e', 20: 'd'}
FOOT = {0: 24, 12: 6, 14: 40, 15: 66, 16: 48, 17: 24}                               # the shin's angle from straight down


def dozer(T, art, p):
    d = PLAN[art]['deck']
    B = Tones()
    far, near, low = hang(0, d), hang(1, d), hang(2, d)
    inside = (XX >= 3) & (XX <= 26)
    sink(T, np.hypot((XX - 18) / 9.5, (YY - d - 16.6) / 1.7) < 1, .8)
    top = d - 7 if art else d - 5                                              # on the face a row of water stays between the hull and the posts: no cross
    for x in POSTS:
        T.put(box(x - 1, top, x, d + 14), 'mx_haywood', 3.4)
        T.put(box(x - 1, top, x - 1, d + 14), 'mx_haywood', 5.0)
        T.put(box(x - 1, top, x, top), 'mx_haywood', 7.4)
        T.put(box(x - 1, d + 15, x, d + 16), 'mx_sevenblue', 5.2)
    B.put(inside & (YY >= np.round(far)) & (YY <= np.round(low)), 'mx_marigold', 3.4)
    B.put(inside & (YY == np.round(far)), 'mx_marigold', 5.6)
    sh, hip = (8.4, d + 1.4), (14.0, d + 5.0)
    skin = ELDER['s'][1]
    # far arm along the far edge
    limb2(B, 'grown-up', (sh[0] + 1.2, sh[1] - .4), (sh[0] + 7.6, sh[1] + .6), REACH, 1, (BLOUSE[0], BLOUSE[1] - 1.4), ('mx_skin', skin - 1.0), .7)
    # far leg, its knee up, its foot on the cloth
    limb2(B, None, hip, (21.4, d + .8), THIGH, -1, ('mx_denim', 3.0), ('mx_skin', skin - .7), .9)
    B.put(box(21, d - 2, 22, d + 1), 'mx_skin', skin + .2)
    # trunk and head
    B.put(along(sh, hip, 2.3, 2.0), *BLOUSE)
    B.put(along((sh[0] - .6, sh[1] - .6), (hip[0] - 1, hip[1] - 1.6), 1.0), BLOUSE[0], BLOUSE[1] + .9)
    B.sprite([r.replace('e', at_pose(EYE, p)) for r in ELDER_HEAD], 5, d - 1, ELDER)
    # the near side of the cloth covers what lies in it
    front = inside & (YY >= np.round(near)) & (YY <= np.round(low))
    B.put(front, 'mx_marigold', 4.8 - .28 * (YY - near))
    B.put(inside & (YY == np.round(near)), 'mx_marigold', 7.0)
    # near leg over the edge, its foot in the water
    turn = np.radians(at_pose(FOOT, p))
    k = (17.6, d + 8.0)
    B.put(along(hip, k, 1.1), 'mx_denim', 4.0)
    ft = (k[0] + 6.4 * np.sin(turn), k[1] + 6.4 * np.cos(turn))
    B.put(along(k, ft, .85), 'mx_skin', skin + .3)
    n = (ft[0] + 1.0, ft[1] + .4)
    B.put(box(int(round(n[0])) - 1, int(round(n[1])), int(round(n[0])) + 1, int(round(n[1]))), 'mx_skin', skin + .9)
    # the book, open on the lap, face down
    B.sprite(['.vvv..', 'vVVvv.', 'wVVVvv', '.wwwVw'], 13, d + 4, dict(v=('mx_cloth_teal', 5.4), V=('mx_cloth_teal', 4.0), w=('mx_paint_cream', 8.4)))
    # near arm
    hx, hy, side = at_pose(HAND, p)
    c = (sh[0] + hx, sh[1] + hy)
    limb2(B, 'grown-up', sh, c, REACH, side, (BLOUSE[0], BLOUSE[1] + 1.4), ('mx_skin', skin + .8))
    cx, cy = int(round(c[0])), int(round(c[1]))
    B.put(box(cx - 1, cy - 1, cx + 1, cy), 'mx_skin', skin + 1.9)
    stack(T, B)


# ---- water thrown up
def splash(T, art, p):
    q = p - 2
    d = PLAN[art]['deck']
    x, y = 34, d + 13
    if 0 <= q < 6:
        h, open_ = [(6, .8), (12, .95), (13, 1.1), (9, 1.25), (4.5, 1.3), (2, 1.3)][q]
        for i, (way, tall) in enumerate(((.2, 1.0), (-.7, .84), (.95, .66), (-1.5, .60), (1.7, .42), (-2.4, .34), (2.5, .24))):
            up = (y - YY) / (h * tall)
            mid = x + way * open_ * (.7 + 2.1 * np.clip(up, 0, 1.2) ** 1.4)
            on = (up >= 0) & (up <= 1) & (np.abs(XX - mid) <= .75 * (1.2 - .5 * up))
            if q >= 2:
                on &= vn(XX * 1.7, YY / 1.7 - q * 1.3, 1.0, 80 + i) > .06 + .13 * q
            T.put(on, 'mx_sevenblue', 9.6 if i < 4 else 8.8)
        T.put(np.hypot((XX - x) / (2.4 * open_ + 1.8), (YY - y) / 1.2) < 1, 'mx_sevenblue', 9.0)
    if 1 <= q <= 5:
        r = 2.4 + 1.7 * q
        ring = (np.abs(np.hypot(XX - x, (YY - y) * 2.6) - r) < .9) & (vn(XX / 2.5, YY, 1.0, 70 + q) > .3)
        T.put(ring & T.isa('mx_sevenblue'), 'mx_sevenblue', 8.6)
    for i, (vx, vy) in enumerate(((-2.4, -7.6), (-1.6, -6.0), (3.2, -5.4), (1.4, -7.8))):   # loose drops
        t = q - .4
        if .5 < t < 4.6:
            X, Y = x + vx * t, y - 2 + vy * t + 1.5 * t * t
            if Y < y - 1 and abs(X - x) > 5:   # never beside the plume: a drop across it makes a cross
                T.put(box(int(round(X)), int(round(Y)), int(round(X)) + (i % 2), int(round(Y))) | box(int(round(X)), int(round(Y)), int(round(X)), int(round(Y)) + 1 - i % 2), 'mx_sevenblue', 9.6)


WET = {3: [(24, -5), (21, -7), (27, -6)], 4: [(19, -6), (16, -8), (22, -3), (14, -10)], 5: [(15, -3), (18, 0), (13, -7), (5, -10)], 6: [(16, 0), (20, 1)]}   # drops over the hammock: column, row from the deck; none on a mouth


def wet(T, art, p):
    d = PLAN[art]['deck']
    for i, (x, y) in enumerate(WET.get(p, [])):
        T.put(box(x, d + y, x + i % 2, d + y + 1 - i % 2), 'mx_sevenblue', 9.8)


def flick(T, art, p):
    """The foot's answer: a handful of drops in an arc from the hammock to the child at the jetty's end."""
    q = p - 14
    d = PLAN[art]['deck']
    if 0 <= q <= 3:
        for x, y in FLICKED[q]:
            T.put(box(x, d + y, x + (x + y) % 2, d + y), 'mx_sevenblue', 9.8)


FLICKED = (((26, 9), (28, 6), (31, 5)), ((29, 2), (32, -1), (34, 3), (37, 0)), ((34, -4), (38, -6), (40, -1), (36, 1)), ((40, -7), (52, -5), (38, 3)))   # the drops, set by hand, each a little apart


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    water(T, art, p)
    B, on, x = boat(art, p)
    boat_shade(T, art, on)
    stack(T, B)
    jetty(T, art)
    flick(T, art, p)
    if p < 6:
        kid(T, art, p)
    splash(T, art, p)
    if p >= 6:
        kid(T, art, p)
    dozer(T, art, p)
    wet(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the lagoon')


if __name__ == '__main__':
    skies = {'deep band': [(y, pk.shade('mx_sevenblue', s)) for y in range(4, 26) for s in (1.2, 2.0)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
