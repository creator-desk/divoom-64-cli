"""charlottetown-rowhouses: a street of old town houses in Charlottetown at dusk, part of the Prince Edward Island series on a 64x64 LED panel.

The picture. Three old houses side by side, seen straight on: butter yellow clapboard with shutters, a panelled red door and a dormer; a narrow deep teal one with its gable to the street; and dusty red brick behind the trunk
of a big horse chestnut, whose fan-shaped leaves hang in from the right. Window boxes are full of pink, white and red flowers. A bicycle leans beside the teal house's steps under a plain street lamp. On the left a side street
runs down to a band of mallow pink sky, with a blue-grey house and a second, far lamp.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The street is lit. One by one, in soft steps, windows and lamps go out until only a few are left, the blue dusk holds for a moment, and then the
far lamp, the near one and the windows come on again. Meanwhile someone waters the flowers, a neighbour on the steps looks up and down again, a moth goes round the lamp and a breeze passes through the chestnut.

The face. The same street, smaller, under plain dusk sky: nothing at x 10-54 above row 28 changes, and every roof, chimney and leaf keeps 2 px from any pixel the digits can light."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'charlottetown-rowhouses'
FRAMES, SPEED = 48, 200
META = {"title": "Charlottetown", "category": "creative",
        "description": "Lamps and windows glow along a street of old brick and clapboard houses in Charlottetown, Prince Edward Island, at dusk, with full window boxes, a horse chestnut and a bicycle by the steps. "
                       "#pei #dusk #pixelart"}
# the series' light pair, for dusk and night: a clock in pale mint and a date in dusty clay rose; pe_dusk is safe behind it up to step 3.5
TEXT_LIGHT = ('#E4FFEA', '#FFC6A4')
SAFE_DUSK = 3.5

# The series' ramps, from red_cliffs_cavendish.py: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # blue-dusk sky: night blue (0-1), dusk blue (2-4), periwinkle (5-6), mallow pink (7-8), rose clay (9-10)
    'pe_dusk': pk.make_ramp(['#121C54', '#223888', '#3E5CB4', '#7680CC', '#CC92C0', '#FFB49E']),
    # dark calm bay and the light stirred up in it: ink (0-2), blue black (3-4), deep teal (5), glowing blue-green (6-8), mint white (9-10)
    'pe_bay': pk.make_ramp(['#040C24', '#081E42', '#0C3C62', '#108A98', '#38D8C4', '#D8FFE8']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # blue paint, boats and denim: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # old brick: violet (0-1), plum (2-3), dusty brick (4-5), rosy brick (6-7), sunlit (8-10)
    'pe_brick': pk.make_ramp(['#2E184C', '#5E2C56', '#964450', '#C2685C', '#E89E84', '#FCD6BC']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # this street's own materials: blue dusk shade (0-2), the paint at dusk (3-6), the same in lamplight, through rose to gold (7-10)
    'pe_town_butter': pk.make_ramp(['#3C2C62', '#86587A', '#C8946A', '#F2C060', '#FFDC7C', '#FFF2B4']),
    'pe_town_teal': pk.make_ramp(['#0A1C40', '#0E3C5C', '#14626E', '#2E8C86', '#86BC90', '#F0E4A0']),
    'pe_town_blue': pk.make_ramp(['#20285A', '#3C4C86', '#6078AC', '#8CA2C4', '#CCC4C4', '#FFE8C4']),
    'pe_town_brick': pk.make_ramp(['#2C1648', '#5A2852', '#92384A', '#C2564C', '#EC8C62', '#FFD69A']),
    'pe_town_trim': pk.make_ramp(['#4A4684', '#8880B6', '#BEB0CE', '#E8D4D0', '#FFECC8', '#FFFAE4']),
    'pe_town_slate': pk.make_ramp(['#121840', '#242C60', '#3E4480', '#665E92', '#A88A9C', '#F0C8A0']),
    # brick pavement: violet (0-1), plum (2-3), dusky rose (4-5), copper (6-7), gold in lamplight (8-10)
    'pe_town_pave': pk.make_ramp(['#281848', '#4C2C62', '#804868', '#BC6C62', '#F0A468', '#FFE09C']),
    # horse chestnut leaf: blue shade (0-1), deep green (2-3), leaf green (4-6), lamplit (7-10)
    'pe_town_leaf': pk.make_ramp(['#081E3C', '#0C3E48', '#18664C', '#429250', '#A0C658', '#F4EC8C']),
    # bark: ink violet (0-1), mauve brown (2-5), lamplit (6-10)
    'pe_town_bark': pk.make_ramp(['#1C1440', '#40264C', '#6C4252', '#A0644E', '#DC9C62', '#FFDA9C']),
    # window glass: blue dusk (0-2), rose as the lamp comes up (4), orange (6), butter (8), cream (10)
    'pe_town_glass': pk.make_ramp(['#182258', '#34448A', '#96507A', '#F28C4C', '#FFCE6C', '#FFF4C4']),
    # pink flowers
    'pe_town_bloom': pk.make_ramp(['#561C58', '#A0387C', '#E45C92', '#FF92AC', '#FFC6C4', '#FFF2E0']),
})
FINE = ('pe_dusk',)                   # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


# ---- the light: which lamps and windows burn at each pose

# how far up each light is: (pose it starts to fade, pose it is out, pose it starts to come up, pose it is full); a light that is not listed burns all through
LIGHTS = {'near': (7, 12, 15, 21), 'far': (4, 8, 12, 16), 'attic': (2, 6, 24, 28), 'yellow up': (5, 10, 20, 25), 'teal up': (9, 13, 18, 23), 'brick down': (3, 8, 22, 27), 'blue': (8, 12, 16, 20)}


def burn(name, p):
    """How strongly a light burns at pose p: 0 to 1."""
    if name not in LIGHTS:
        return 0.0 if name == 'dark' else 1.0
    a, b, c, d = LIGHTS[name]
    return float(max(1 - ease((p - a) / (b - a)), ease((p - c) / (d - c))))


# ---- the houses

def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, ends included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def boards(T, on, ramp, step, foot, every=3):
    """Clapboard: level boards `every` rows deep, the lowest row of each in shade."""
    T.put(on, ramp, step - 0.9 * ((foot - YY) % every == 0))


def bricks(T, on, ramp, step, seed=4):
    """Old brick: one tone to a brick of 4 x 2 px, every course shifted, no joints."""
    row = np.floor(YY / 2)
    k = np.floor((XX + 2 * (row % 2) + np.floor(3 * _hash(row, 1.0, seed))) / 4)
    T.put(on, ramp, step + np.select([_hash(k, row, seed) < 0.22, _hash(k, row, seed) > 0.8], [-1.4, 1.1], 0.0))


def window(T, p, x, y, w, h, lit, bar=None, shut=None, trim=('pe_town_trim', 5.6), seed=0):
    """A window of w x h px of glass from (x, y): a pale head above and a sill below. bar: 'level' for one level bar, or None for a whole pane (an upright bar under the pale head is a letter T when the light is out). shut: shutters of 2 px, as (ramp, step). lit: the light in it."""
    b = burn(lit, p)
    T.put(box(x, y - 1, x + w - 1, y - 1), *trim)
    T.put(box(x, y + h, x + w - 1, y + h), trim[0], trim[1] + 0.6)
    g = 1.4 + 6.8 * b + 0.9 * b * ((YY - y) > h * 0.35) - 1.2 * b * (XX == x) + (1 - b) * 1.2 * ((XX - x) + (YY - y) < w * 0.8)
    T.put(box(x, y, x + w - 1, y + h - 1), 'pe_town_glass', g)
    if bar == 'level':
        T.put(box(x, y + h // 2, x + w - 1, y + h // 2), trim[0], trim[1] - 0.6)
    if shut:
        for a in (x - 2, x + w):
            T.put(box(a, y - 1, a + 1, y + h), shut[0], shut[1] - 0.9 * ((YY - y) % 2 == 0) * (XX == a + 1))


# flowers of a window box, hand-laid: p pink, q deep pink, w white, r red, g leaf, d dark leaf, . nothing; the last row trails over the box
BLOOMS = {
    8: ['.q..pr..', 'qpgrqpgp', 'gwwrgwqg', 'dgg.dggd'],
    7: ['...r.p.', 'qpgrpqg', 'gwwgrwp', 'dg.dggd'],
    6: ['qp..r.', 'pgqrpg', 'gwwwgd'],
}
BLOOM_INK = dict(p=('pe_town_bloom', 6.4), q=('pe_town_bloom', 4.4), w=('pe_town_trim', 8.4), r=('pe_berry', 4.8), g=('pe_town_leaf', 5.6), d=('pe_town_leaf', 3.4))


def flowers(T, x, y, w, paint=('pe_town_trim', 4.4), flip=False):
    """A window box w px wide, its top edge on row y: flowers above it, leaves trailing over its front."""
    T.put(box(x, y, x + w - 1, y + 1), paint[0], paint[1] - 1.2 * (YY == y + 1))
    T.sprite(BLOOMS[w], x, y if w >= 7 else y - 0, BLOOM_INK, flip=flip)


def door(T, x, y, w, h, paint, p, fan='hall', knob=1):
    """A panelled door of w x h px under a lit pane, in a pale frame, with a brass knob."""
    T.put(box(x - 1, y - 3, x + w, y + h - 1), 'pe_town_trim', 6.0)
    T.put(box(x, y - 2, x + w - 1, y - 2), 'pe_town_glass', 8.4 * burn(fan, p) + 1.0 * (1 - burn(fan, p)))
    T.put(box(x, y, x + w - 1, y + h - 1), *paint)
    for a, b in ((y + 1, y + h // 2 - 1), (y + h // 2 + 1, y + h - 2)):                       # two panels, one above the other
        T.put(box(x + 1, a, x + w - 2, b), paint[0], paint[1] - 1.4)
        T.put(box(x + w - 2, a, x + w - 2, b), paint[0], paint[1] + 1.0)
    T.dot(x + (w - 1) * knob, y + h // 2, 'pe_butter', 7.0)


def steps(T, x0, x1, y, n, tread=1):
    """n stone steps down from row y, each 2 px deep (a lit tread over a shaded riser) and `tread` px wider at each side than the one above."""
    for i in range(n):
        T.put(box(x0 - i * tread, y + 2 * i, x1 + i * tread, y + 2 * i), 'pe_town_trim', 5.8)
        T.put(box(x0 - i * tread, y + 2 * i + 1, x1 + i * tread, y + 2 * i + 1), 'pe_town_trim', 3.0)


def chimney(T, x, y0, y1, w=3):
    T.put(box(x, y0, x + w - 1, y1), 'pe_town_brick', 3.4 + 1.4 * (XX == x + w - 1))
    T.put(box(x, y0, x + w - 1, y0), 'pe_town_brick', 2.0)


# ---- the street

def lamp(T, p, name, x, top, foot, big=True):
    """A plain street lamp: a lantern on a post with no arm (the far one's foot is behind the hedge). big: 4 px wide with a dark cap and a 2 px post; else 2 px wide."""
    b = burn(name, p)
    ink = ('pe_mussel', 2.0)
    if big:
        T.put(box(x, top + 7, x + 1, foot), ink[0], ink[1] + 3.2 * (XX == x + 1))
        T.put(box(x, top, x + 1, top), *ink)
        T.put(box(x - 1, top + 1, x + 2, top + 1), *ink)
        T.put(box(x - 1, top + 2, x + 2, top + 5), 'pe_town_glass', 1.6 + 6.0 * b)
        T.put(box(x, top + 2, x + 1, top + 4), 'pe_town_glass', 2.4 + 7.4 * b)
        T.put(box(x, top + 6, x + 1, top + 6), *ink)
        T.put(box(x - 1, foot - 1, x + 1, foot), ink[0], ink[1] + 0.8 * (XX > x))
    else:
        T.put(box(x, top + 3, x, foot), ink[0], 3.0)
        T.put(box(x, top, x + 1, top + 2), 'pe_town_glass', 2.0 + 7.2 * b + 0.6 * b * (YY == top + 1))


def pool(p, name, x, y, reach, ground, steps_=4.2):
    """The steps a lamp whose light is at (x, y) adds: round it on the walls, and as a flat pool on the ground at its foot."""
    d = np.hypot((XX - x) / reach, (YY - y) / (1.15 * reach)) + 0.10 * (vn(XX, YY, 3.0, 8) - 0.5)
    g = np.hypot((XX - x) / (1.5 * reach), (YY - ground - 3) / (0.62 * reach)) + 0.16 * (vn(XX, YY * 2, 3.0, 9) - 0.5)
    return burn(name, p) * steps_ * np.maximum(np.exp(-(1.25 * d) ** 2), 0.95 * np.exp(-(1.2 * g) ** 2) * (YY >= ground - 3))


# ---- the horse chestnut

# fans of five to seven drooping leaflets from one stalk: l sunny half, m leaf, d shaded, s the dark between
FANS = {
    'a': ['.....l......', '.mmlllmmd...', 'mlll.l.mmmd.', 'mll.ll.l.mdd', 'm..mll.ll..d', '..mll..lm..d', '..ml...lm...', '..m.....m...'],
    'b': ['....l....', '.mllmmd..', 'mll.l.mdd', 'ml.ll.m.d', '..mll.md.', '..ml..m..', '..m......'],
    'c': ['...l...', '.mlmmd.', 'ml.l.md', 'm.ml..d', '..ml...', '..m....'],
}


def chestnut(T, P, gust):
    """The big tree: trunk and one bough first, then a dark round crown, then fans of leaves laid by hand, far and dark ones first, each lit a little more the nearer and lower it hangs. gust: steps added per pixel."""
    for (x0, y0, w0), (x1, y1, w1) in zip(P['trunk'], P['trunk'][1:]):
        for y in range(min(y0, y1), max(y0, y1) + 1):
            t = (y - y0) / (y1 - y0)
            a, w = x0 + (x1 - x0) * t, w0 + (w1 - w0) * t
            u = (XX - a) / w
            T.put((YY == y) & (u >= 0) & (u < 1), 'pe_town_bark', 3.4 + 1.6 * (u < 0.34) - 1.4 * (u > 0.72) - 1.0 * (vn(XX * 2.1, YY * 0.33, 1.0, 5) > 0.66))
    for x, y, a, b, s in P['crown']:
        r = np.hypot((XX - x) / a, (YY - y) / b) + 0.30 * (vn(XX, YY, 2.2, 3) - 0.5)
        T.put(r < 1, 'pe_town_leaf', s + 0.9 * (vn(XX, YY, 2.0, 6) > 0.62))
    for x, y, kind, s, flip in P['fans']:
        T.sprite(FANS[kind], x, y + len(FANS[kind]) - 1, dict(l=('pe_town_leaf', s + 1.4), m=('pe_town_leaf', s), d=('pe_town_leaf', s - 1.3)), flip=flip)
    for x, y in P['husks']:                                                                  # small green conker husks
        T.dot(x, y, 'pe_town_leaf', 8.0)
        T.dot(x + 1, y, 'pe_town_leaf', 6.8)
        T.dot(x, y + 1, 'pe_town_leaf', 6.8)
        T.dot(x + 1, y + 1, 'pe_town_leaf', 5.4)
    on = T.name == T.index('pe_town_leaf')
    T.step = np.where(on & (T.step > 0), T.step + gust, T.step)


# ---- the bicycle and the people

# o tyre, f frame, k saddle and its post, g handlebar and stem
BICYCLE = ['............gg..',
           '...kkk.....g..g.',
           '....k......g....',
           '....ffffffff....',
           '..ooff....ffoo..',
           '.o.fo.f..f.of.o.',
           'o..f.of.f.o.f..o',
           'o....o.ff.o....o',
           '.o..o..f...o..o.',
           '..oo........oo..']


def bicycle(T, x, foot):
    """A plain bicycle of 16 x 10 px in thin lines, the street showing through: two equal open wheels and an aqua diamond frame, leaning at the wall."""
    T.sprite(BICYCLE, x, foot, dict(o=('pe_mussel', 1.0), f=('pe_bay', 8.2), k=('pe_mussel', 0.6), g=('pe_bay', 8.2)))


# the door with its light above is 2.1 m: 12 px in the art version, 10 on the face; so someone standing by it is 9 px, or 8 without the row in brackets
# h hair, s skin, e eye, c top, d its shade, t trousers, q far leg, u shoe, m mug
GARDENER = ['.hhh', 'hhes', 'hhss', '.ccc', 'dccc', '(dcc', '.ttq', '.t.q', '.u.u']
GARDENER_INK = dict(h=('pe_fox', 1.6), s=('pe_skin', 7.6), e=('pe_fox', 0.0), c=('pe_butter', 6.6), d=('pe_butter', 4.8), t=('pe_blue', 2.8), q=('pe_blue', 1.8), u=('pe_white', 7.0))
# the watering can: a body of 4 x 3 px, an open handle over it, a thin spout rising in front
CAN = ['.kk...', 'k..k..', 'aaaa.k', 'aaaak.', 'bbbb..']
CAN_INK = dict(k=('pe_berry', 4.6), a=('pe_berry', 5.6), b=('pe_berry', 4.2))
NEIGHBOUR = {
    'level': ['..hhh.', '..sehh', '..sshh', '...ccc', 'mm.ccc', 'mmsscc', '.ttttt', '.t....', '.t....', 'uu....'],
    'up': ['..shh.', '..ehhh', '..sshh', '...ccc', 'mm.ccc', 'mmsscc', '.ttttt', '.t....', '.t....', 'uu....'],
}
NEIGHBOUR_INK = dict(h=('pe_fox', 0.8), s=('pe_skin', 6.6), e=('pe_fox', 0.0), c=('pe_town_bloom', 4.6), t=('pe_blue', 3.2), u=('pe_white', 7.4), m=('pe_blue', 7.6))


def gardener(T, x, top, pose, short=False):
    """Someone watering the flowers, the top of the head on row `top`: pour (the can held up, its spout over the box), lift, or hold (the can hanging at the knee). short: 8 px instead of 9."""
    rows = [r.replace('(', '.') for r in GARDENER if not (short and '(' in r)]
    T.sprite(rows, x, top + len(rows) - 1, GARDENER_INK)
    can, arm = {'pour': (-4, ((4, 3), (4, 2), (5, 1))), 'lift': (0, ((4, 3), (5, 1))), 'hold': (2 if short else 3, ((4, 4), (5, 3 if short else 4)))}[pose]
    T.sprite(CAN, x + 5, top + can + 4, CAN_INK)
    for a, r in arm:
        T.dot(x + a, top + r, *(GARDENER_INK['c'] if r == 3 and pose != 'hold' else GARDENER_INK['s']))


# the columns are the same in both versions; the rows are set by hand for each. up, down: (first row of glass, its height, the box's top edge); door: (first row, height); lamps: (column, top, foot)
PLAN = {
    True: dict(
        sky=[(0, 1.0), (10, 2.75), (20, 4.75), (30, 7.0), (42, 8.25)], foot=52, ridge=12, eaves=20, dormer=9, attic=(14, 4), chimney=(23, 7, 12), up=(24, 6, 32), down=(39, 6, 47), door=(39, 10), gable=7, peep=12,
        brick=8, far_house=(31, 36, 50), near=(42, 27, 57), far=(7, 33, 43), bike=60, gardener=45, neighbour=54, reach=15,
        trunk=[(53, 57, 9), (55, 53, 6.5), (56, 44, 5), (56, 30, 5), (54, 16, 5), (50, 6, 4)],
        crown=[(58, 5, 15, 14, 1.4), (46, 3, 9, 8, 1.4), (61, 18, 6, 7, 1.0)],
        fans=[(43, -4, 'b', 2.2, False), (53, -3, 'a', 2.2, True), (36, 0, 'b', 3.2, False), (48, 2, 'b', 2.8, True), (57, 5, 'a', 2.8, False), (39, 7, 'a', 4.4, False), (51, 10, 'a', 4.2, True),
              (60, 13, 'b', 3.6, False), (47, 15, 'c', 5.2, False), (55, 18, 'b', 4.6, False), (61, 23, 'c', 4.6, False)],
        husks=[(53, 18), (43, 14)]),
    False: dict(
        sky=[(0, 1.0), (14, 2.5), (24, 3.5), (28, 5.0), (36, 7.25), (46, 8.25)], foot=57, ridge=26, eaves=32, dormer=25, attic=(29, 2), chimney=(11, 21, 26), up=(35, 4, 41), down=(46, 5, 53), door=(46, 8), gable=25, peep=29,
        brick=28, far_house=(36, 40, 55), near=(42, 37, 61), far=(7, 43, 47), bike=62, gardener=51, neighbour=59, reach=12,
        trunk=[(54, 61, 8), (56, 58, 6), (57, 48, 4.5), (57, 34, 4.5), (56, 20, 4), (55, 12, 4)],
        crown=[(61, 11, 13, 12, 1.4), (59, 24, 8, 6, 1.2)],
        fans=[(51, 0, 'b', 2.2, False), (58, 1, 'a', 2.4, True), (48, 7, 'b', 3.4, False), (56, 9, 'a', 3.0, False), (49, 14, 'a', 4.2, False), (58, 17, 'b', 3.8, True), (50, 22, 'b', 4.6, False), (58, 25, 'a', 4.4, False)],
        husks=[(52, 20), (60, 24)]),
}


def street(T, P, p):
    """The houses from left to right, the side street at their end and the brick pavement."""
    foot, (u, uh, ub), (g, gh, gb), (d, dh) = P['foot'], P['up'], P['down'], P['door']
    # the side street: a hedge, a blue-grey house
    top, eave, low = P['far_house']
    T.put((YY > low - 8 + 1.4 * np.sin(XX * 1.3)) & (XX < 9) & (YY <= foot), 'pe_town_leaf', 2.0)
    boards(T, box(0, eave, 5, low), 'pe_town_blue', 4.6, low)
    T.put((YY >= top) & (YY < eave) & (XX <= 5 - (eave - 1 - YY) * 0.6), 'pe_town_slate', 3.0)
    window(T, p, 1, eave + 3, 2, 3, 'blue')
    # the pavement: one tone to a brick, deeper and longer toward us
    course = np.where(YY <= foot + 4, YY, np.floor((YY - foot - 5) / 2) + 900)
    long_ = np.where(YY <= foot + 4, 4, 6)
    k = np.floor((XX + (course % 2) * long_ / 2) / long_)
    T.put(YY > foot, 'pe_town_pave', 2.7 + np.select([_hash(k, course, 3) > 0.72, _hash(k, course, 3) < 0.3], [0.7, -0.7], 0.0))
    # butter yellow clapboard, the ridge along the street, a dormer and a chimney
    e, r = P['eaves'], P['ridge']
    chimney(T, *P['chimney'])
    T.put((YY >= r) & (YY < e) & (XX >= 9 + (e - 1 - YY) * 0.3) & (XX <= 27), 'pe_town_slate', 3.4 - 0.7 * ((YY - r) % 2) + 1.0 * (YY == r))
    boards(T, box(9, e, 27, foot), 'pe_town_butter', 5.4, foot)
    T.put(box(9, e, 27, e) | box(9, e, 9, foot), 'pe_town_trim', 5.2)
    m = P['dormer']
    T.put((YY >= m + 1) & (YY < e) & (np.abs(XX - 16) <= np.minimum(YY - m, 3)), 'pe_town_butter', 5.0)
    T.put((YY >= m) & (YY <= m + 4) & (np.abs(np.abs(XX - 16) - (YY - m)) < 0.5), 'pe_town_trim', 5.6)
    window(T, p, 15, *P['attic'][:1], 3, P['attic'][1], 'attic')
    green = ('pe_town_teal', 2.6)
    window(T, p, 13, u, 4, uh, 'yellow up', 'level', green)
    flowers(T, 11, ub, 8)
    window(T, p, 22, u + 1, 3, uh - 1, 'dark')
    window(T, p, 13, g, 4, gh, 'yellow down', 'level', green)
    flowers(T, 11, gb, 8, flip=True)
    door(T, 21, d, 4, dh, ('pe_berry', 3.6), p, knob=0)
    steps(T, 19, 29, foot - 3, 2)
    # deep teal clapboard, its gable to the street
    a = P['gable']
    slope = 9.2 / (e - 2 - a) if a < 20 else 1.1
    T.put(((YY > a) & (YY < e - 1) & (np.abs(XX - 35.5) < (YY - a) * slope) & (XX > 27) & (XX < 44)) | box(28, e - 2, 43, foot), 'pe_town_teal', 4.4 - 0.9 * ((foot - YY) % 3 == 0))
    T.put((YY >= a) & (YY < e - 1) & (np.abs(np.abs(XX - 35.5) - (YY - a) * slope) < 0.95), 'pe_town_trim', 5.6)
    T.put(box(28, e - 2, 28, foot) | box(43, e - 2, 43, foot), 'pe_town_trim', 4.6)
    window(T, p, 35, P['peep'], 2, 3 if a < 20 else 2, 'dark')
    window(T, p, 32, u - (2 if a < 20 else 0), 5, uh, 'teal up')
    flowers(T, 31, ub - (2 if a < 20 else 0), 7)
    window(T, p, 31, g, 4, gh, 'teal down')
    flowers(T, 30, gb, 6)
    door(T, 37, d, 4, dh, ('pe_butter', 4.4), p, 'dark')
    steps(T, 36, 41, foot - 3, 2)
    # dusty red brick
    bricks(T, box(44, P['brick'], 63, foot), 'pe_town_brick', 4.2)
    if P['brick'] > 20:
        T.put(box(44, P['brick'], 63, P['brick']), 'pe_town_slate', 3.6)
    window(T, p, 47, u - 1, 4, uh + (a < 20), 'brick up', 'level')
    flowers(T, 46, ub, 6, flip=True)
    window(T, p, 48, g - 1, 4, gh, 'brick down')
    flowers(T, 47, gb - 1, 6)
    T.put(box(9, foot, 63, foot) & (T.name != T.index('pe_town_trim')), 'pe_town_slate', 2.6)


def breeze(p, art, first=9, last=21):
    """The steps a breeze adds to the leaves as it passes from the left, between the poses first and last."""
    u = (p - first) / (last - first)
    if not 0 < u < 1:
        return 0 * XX
    lift = 1.3 * np.exp(-((XX + 0.5 * YY - 34 - 56 * u) / 7.0) ** 2)
    return lift * ((XX > 54) | (YY > 28) | art)                                               # on the face only beside the clock's space


def moth(T, p, x, y):
    """A pale moth, 2 px, once and a half round the lantern while it burns."""
    q = (p + 11) % BEATS                                                                     # 0 when the lamp is full again
    if q <= 17:
        a = 2 * math.pi * (0.08 + 1.5 * q / 17)
        c, r = x + 6.4 * math.cos(a), y + 4.6 * math.sin(a)
        T.dot(c, r, 'pe_town_trim', 9.0)
        T.dot(c + (1 if math.cos(a) > 0 else -1), r - (q % 2), 'pe_town_trim', 7.0)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='pe_dusk')
    street(T, P, p)
    lamp(T, p, 'far', *P['far'], big=False)
    chestnut(T, P, breeze(p, art))
    lamp(T, p, 'near', *P['near'])
    bicycle(T, 46, P['bike'])
    T.sprite(NEIGHBOUR['up' if 12 <= p <= 23 else 'level'], 23, P['neighbour'], NEIGHBOUR_INK)
    pose = 'lift' if p in (4, 14) else 'hold' if 5 <= p <= 13 else 'pour'
    gardener(T, 1, P['gardener'], pose, short=not art)
    uncross(T)
    x, y = P['near'][:2]
    lift = pool(p, 'near', x + 0.5, y + 3, P['reach'], P['foot']) + pool(p, 'far', P['far'][0] + 0.5, P['far'][1] + 1, 7, P['foot'], 2.4)
    if not art:
        lift = lift * np.clip((YY - 28) / 4, 0, 1)                                           # on the face nothing above row 28 changes
    lift = np.where(T.name == T.index('pe_town_leaf'), 0.6 * lift, lift)
    still = [T.index(n) for n in T.names if n in ('pe_town_glass', 'pe_dusk', 'pe_mussel', 'pe_bay')]
    T.step = np.where(np.isin(T.name, still), T.step, np.minimum(T.step + lift, np.maximum(T.step, 8.6)))
    if pose == 'pour' and p not in (3, 15):                                                  # the water
        for a, r, s in ((12, -1, 8.6), (12, 0, 9.4), (13, 1, 8.6)):
            T.dot(a, P['gardener'] + r, 'pe_blue', s)
    moth(T, p, x + 0.5, y + 3)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'street')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('pe_dusk', i / 10))) for t in TEXT_LIGHT for i in range(round(SAFE_DUSK * 10) + 1)) >= 4.55
    skies = {'dusk': [(y, pk.shade('pe_dusk', s)) for y, s in ((0, 1.0), (14, 2.5), (24, 3.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
