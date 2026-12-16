"""corner-store-cat: a lit corner store at night in the rain, a cat asleep on the newspapers outside, in the New York series.

The picture. A little shop on a street corner at night, seen from a first-floor window across the way: gold light under a plain striped awning that wraps round the corner, everything about it deep
blue, one window lit upstairs. Sloping crates of oranges, limes, apples, lemons and melons on the left, each kind one block of colour; buckets of tulips, sunflowers and carnations round the corner;
the shopkeeper small behind the counter, reading. A silver tabby is curled on a low stack of papers by the door, against the dark panel under the window, the one cool pale shape in the warm light.
Nothing carries a name, a price or a letter.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the cat asleep, its side rising and falling. A drop falls off the awning and an ear flicks; someone with a red
umbrella walks past; the cat lifts its head to look, yawns, and tucks its nose back; the shopkeeper turns a page. All the while thin rain slants over the dark parts and rings open on the wet ground.

How the loop closes: every stroke of rain falls 4 rows a pose, two full panels a loop; the rings and the light on the ground have the loop as their period; the walker comes in and goes out off the panel.

The face. The clock and date stand on an even stretch of the dark wall above the awning; no rain falls at x 10-54 above row 28.

To copy: mirror with GLEAMS (light on wet ground, laid by hand), rain and rings (steps added on the dark ramps only, so they stay dim and never grey), awning (stripes round a corner), fruit, goods.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'corner-store-cat'
FRAMES, SPEED = 48, 200
META = {"title": "Corner Store Cat", "category": "creative",
        "description": "Rain on the pavement, fruit and flowers stacked under the awning, and a tabby cat fast asleep on the newspapers outside a little lit "
                       "corner store. #newyork #cat #pixelart"}
# the series' dusk and night pair, light on dark: a copper-green clock and a lamplight date
TEXT_DARK = ('#CFF7E4', '#FFCB86')

# Ramps, 11 steps, 0 shadow to 10 light: the series' own, from its opener brooklyn_bridge_dawn.py, then four of this picture's.
pk.register_ramps({
    # dusk and night sky: ink blue (0-2), indigo (3-4), violet (5-6), orchid (7), rose ember (8-10)
    'ny_dusk': pk.make_ramp(['#0C1236', '#1B2458', '#383C84', '#68549E', '#A868A4', '#E8908C', '#FFC890']),
    # new leaf, street trees in June: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'ny_leaf': pk.make_ramp(['#0E3A4C', '#146450', '#2C9048', '#6CBC44', '#BCDC54', '#F8F2A0']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # painted steel and boat hulls: navy (0-2), harbour blue (3-5), pale blue (6-7), warm edge (8-10)
    'ny_steel': pk.make_ramp(['#14204C', '#244678', '#3C72A4', '#78AACC', '#C8D8E6', '#FFF4DA']),
    # copper-green, statue and roofs: deep teal (0-2), verdigris shade (3-4), verdigris (5-6), mint (7-8), sunlit (9-10)
    'ny_copper': pk.make_ramp(['#143854', '#1E6474', '#389488', '#70C0A0', '#B8E2BA', '#FCF6CC']),
    # lamps and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ny_lamp': pk.make_ramp(['#301648', '#782C50', '#C85240', '#F8943C', '#FFD068', '#FFF6D0']),
    # wet night pavement: ink (0-2), night blue (3-4), violet sheen (5-6), rose sheen (7-8), lamp shine (9-10)
    'ny_wet': pk.make_ramp(['#0C1032', '#1A2254', '#34387C', '#68509A', '#C4788C', '#FFD08C']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # pink and red flowers (geranium, rose): wine (0-2), crimson (3-4), geranium (5-6), pink (7-8), blush (9-10)
    'ny_geranium': pk.make_ramp(['#5C1448', '#A81C50', '#E83860', '#FF7488', '#FFB4B8', '#FFE8E0']),
    # violet flowers (lilac, petunia): deep violet (0-2), violet (3-5), lilac (6-7), pale (8-10)
    'ny_petunia': pk.make_ramp(['#3C2480', '#6C40B0', '#9C6CD4', '#C89CE8', '#E8C8F4', '#FFF0FA']),
    # yellow flowers (marigold, sunflower): russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
    # the building's bricks at night: ink blue (0-1), blue-violet (2-4), plum (5-6), rose-brown (7-8), lamplit (9-10)
    'ny_corner_wall': pk.make_ramp(['#0E1238', '#1C2156', '#33306E', '#5E3F74', '#A05C64', '#F0A860']),
    # pale canvas with the shop's light behind it: violet (0-2), mauve (3-4), rose (5-6), cream (7-10)
    'ny_corner_canvas': pk.make_ramp(['#3C3470', '#6E5490', '#AC7C9C', '#E6B2A0', '#FFDCA8', '#FFF4D2']),
    # a silver tabby: ink violet (0-1), slate (2-3), blue-grey (4-5), silver (6-7), warm white (8-10)
    'ny_corner_tabby': pk.make_ramp(['#1E1A44', '#3A3A6A', '#6A6C96', '#A4A6C0', '#DCD8DC', '#FFFAEE']),
    # newsprint under the awning: violet (0-2), lilac-grey (3-5), warm paper (6-8), white (9-10)
    'ny_corner_paper': pk.make_ramp(['#383468', '#6A6494', '#A49CB4', '#D8CCC4', '#F6E8CC', '#FFFAE6']),
})
FINE = ('ny_dusk',)                   # laid in quarter steps; the others in half steps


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


# ---- sprites, by hand. The cat: h pale, l light, o coat, t stripe, s shade, w cream, e shut eye, n nose, i inside of the ear, g open eye, m mouth
CAT_INK = dict(h=('ny_corner_tabby', 7.6), l=('ny_corner_tabby', 6.6), o=('ny_corner_tabby', 5.4), t=('ny_corner_tabby', 3.4), s=('ny_corner_tabby', 2.2), k=('ny_corner_tabby', 4.2),
               w=('ny_corner_tabby', 9.4), e=('ny_corner_tabby', 2.0), n=('ny_geranium', 6.0), i=('ny_geranium', 5.0), g=('ny_leaf', 8.0), m=('ny_geranium', 2.2))

def _cat(body, head, tail, gap=0):
    """Join the body's rows (left), the head's rows (right, starting `gap` rows from the body's top; minus is higher) and the tail that lies in front."""
    top = min(0, gap)
    rows = []
    for y in range(top, len(body)):
        b = body[y] if y >= 0 else '.' * len(body[0])
        h = head[y - gap] if 0 <= y - gap < len(head) else '.' * len(head[0])
        rows.append(b + h)
    return rows + [tail]


_BODY = {True: ['...hhhhh.', '.hhhhhhhh', 'hhltlltlk', 'hlltlltlk', 'lltlltlok', 'soooooook'],
         False: ['..hhhh.', '.hhhhhh', 'hltlltk', 'soooook']}
_HIGH = {True: ['...hhhh..', '.hhhhhhh.', 'hhhhhhhhh', 'hhltlltlk', 'hlltlltlk', 'lltlltlok', 'soooooook'],
         False: ['..hhh..', '.hhhhh.', 'hhhhhhh', 'hltlltk', 'soooook']}
_TAIL = {True: '.hhthhthhthhww..', False: '.hhthhthhww...'}
_HEAD = {True: dict(out=['h.....h', 'li...il', 'ltltltl', 'lllllll', 'leeleel', 'olwnwlo', 'swwwwws'],
                    flick=['h......', 'li.....', 'ltltltl', 'lllllll', 'leeleel', 'olwnwlo', 'swwwwws'],
                    up=['h.....h', 'li...il', 'ltltltl', 'lllllll', 'lgelegl', 'olwnwlo', 'swwwwws', 'olwwwlo', 'olwwwlo', 'olwwwlo', 'owwwwwo'],
                    open=['h.....h', 'li...il', 'ltltltl', 'leeleel', 'olwnwlo', 'owwmwwo', 'swwwwws', 'olwwwlo', 'olwwwlo', 'olwwwlo', 'owwwwwo'],
                    yawn=['h.....h', 'll...ll', 'ltltltl', 'leeleel', 'olwwwlo', 'owmmmwo', 'owmnmwo', 'swwwwws', 'olwwwlo', 'olwwwlo', 'owwwwwo']),
         False: dict(out=['h.....h', 'li...il', 'ltltltl', 'leeleel', 'owwnwwo'],
                     flick=['h......', 'li.....', 'ltltltl', 'leeleel', 'owwnwwo'],
                     up=['h.....h', 'li...il', 'ltltltl', 'lgelegl', 'owwnwwo', 'swwwwws', 'olwwwlo'],
                     open=['h.....h', 'li...il', 'ltltltl', 'leeleel', 'owwnwwo', 'swwmwws', 'olwwwlo'],
                     yawn=['h.....h', 'll...ll', 'ltltltl', 'leeleel', 'owmmmwo', 'owmnmwo', 'olwwwlo'])}
CAT = {a: dict(out=_cat(_BODY[a], _HEAD[a]['out'], _TAIL[a], -1), breath=_cat(_HIGH[a], _HEAD[a]['out'], _TAIL[a], 0),
               flick=_cat(_BODY[a], _HEAD[a]['flick'], _TAIL[a], -1), up=_cat(_BODY[a], _HEAD[a]['up'], _TAIL[a], -5 if a else -3),
               open=_cat(_BODY[a], _HEAD[a]['open'], _TAIL[a], -5 if a else -3),
               yawn=_cat(_BODY[a], _HEAD[a]['yawn'], _TAIL[a], -5 if a else -3)) for a in (True, False)}

# someone walking by: U, u, d the umbrella's lit side, middle and shade; h hair, s skin, c coat, k coat in shade, p pole, t near leg, q far leg, b shoe
WALK_INK = dict(U=('ny_tomato', 6.0), u=('ny_tomato', 4.4), d=('ny_tomato', 2.4), h=('ny_wood', 2.0), s=('ny_wood', 6.6), c=('ny_steel', 4.2), k=('ny_steel', 2.4),
                p=('ny_iron', 6.0), t=('ny_wood', 3.0), q=('ny_wood', 1.4), b=('ny_iron', 0.6))
_TOP = ['......d......', '....UUuud....', '..UUUuuuudd..', '.UUuuuuuuddd.', 'UUuuuuuuudddd', 'd..du...dd..d', '....hhhp.....', '....hssp.....', '....hssp.....',
        '...kcccp.....', '..kkccccs....', '..kkcccpc....', '..kkcccc.....', '...kcccc.....', '...kcccc.....']
_LEGS = [['....qtt......', '...qq.tt.....', '..bq...tt....', '..b....bb....'], ['....qtt......', '....qqtt.....', '....q..t.....', '....bb.bb....'],
         ['....ttq......', '....tqt......', '....tqq......', '....bbb......'], ['....ttq......', '...tt.qq.....', '...t...q.....', '..bb...bb....']]
_TOP_S = ['.....d.....', '...Uuud....', '.UUuuuudd..', 'UUuuuuuudd.', 'd..u..d..d.', '...hhp.....', '...hsp.....', '..kccp.....', '..kccs.....', '..kccc.....', '..kccc.....']
_LEGS_S = [['...qtt.....', '..q..t.....', '..b..bb....'], ['...qtt.....', '...q.t.....', '...b.bb....'], ['...ttq.....', '...tq......', '...bb......'], ['...ttq.....', '..t..q.....', '..bb.b.....']]
WALK = {True: [_TOP + g for g in _LEGS], False: [_TOP_S + g for g in _LEGS_S]}

# the shopkeeper behind the counter, reading: h hair, s skin, c shirt, a apron, w page
KEEPER_INK = dict(h=('ny_wood', 0.8), s=('ny_wood', 6.2), c=('ny_steel', 3.4), k=('ny_steel', 2.0), w=('ny_corner_paper', 9.0), v=('ny_corner_paper', 6.0), x=('ny_wood', 4.0))
KEEPER = {True: [['..hhh..', '.hhhss.', '.hssss.', '..sss..', '.kcccc.', 'kccccck', 'kcwwvvs', 'swwwvvv'],
                 ['..hhh..', '.hhhss.', '.hssss.', '..sss..', '.kcccc.', 'kcccwck', 'kcwwwvs', 'swwwvvv']],
          False: [['.hhh.', '.hss.', '.sss.', 'kcccc', 'cwwvs', 'swwvv'], ['.hhh.', '.hss.', '.sss.', 'kcwcc', 'cwwvs', 'swwvv']]}

# flowers in buckets: tulips, sunflowers, carnations. a bright, b middle, d shade, y heart, g leaf, f leaf in shade; z, Z, v the bucket
TULIPS = ['..a....a.', 'ab.a..ab.', 'abdab.bd.', '.bgbd.g.a', '..ggfgfab', '.g.gfg.gb', '..gfgfgf.']
SUNFL = ['..aab....', '..ayb....', 'ab.bd.aab', 'bdg...ayb', '.g.gg.bbd', '..gfgfg..', '..gfgf...']
CARNA = ['...ab....', '.abbd.ab.', '.bd.ababd', 'abgab.bd.', 'bdfbdgab.', '..gfgf...', '..fgfg...']


# light on the wet ground: (rows below the wall's foot, first column, last column, ramp, step)
GLEAMS = {
    True: ((1, 37, 45, 'ny_lamp', 7.4), (2, 38, 46, 'ny_lamp', 7.0), (3, 38, 42, 'ny_lamp', 6.8), (4, 40, 46, 'ny_lamp', 6.6), (5, 37, 44, 'ny_lamp', 6.2), (7, 38, 41, 'ny_lamp', 6.0),
           (7, 43, 46, 'ny_lamp', 6.0), (8, 39, 44, 'ny_lamp', 5.8), (10, 37, 42, 'ny_lamp', 5.2), (11, 41, 45, 'ny_lamp', 5.0), (13, 39, 43, 'ny_lamp', 4.4), (15, 40, 45, 'ny_lamp', 4.0),
           (4, 0, 6, 'ny_tomato', 3.0), (5, 2, 8, 'ny_tomato', 3.0), (4, 9, 15, 'ny_marigold', 3.6), (5, 11, 16, 'ny_marigold', 3.4), (7, 0, 5, 'ny_marigold', 2.4), (7, 9, 14, 'ny_leaf', 4.0),
           (8, 3, 7, 'ny_marigold', 2.2), (8, 11, 16, 'ny_leaf', 3.6), (10, 1, 5, 'ny_lamp', 3.2), (10, 8, 10, 'ny_lamp', 3.2), (11, 11, 15, 'ny_lamp', 3.0), (13, 4, 7, 'ny_lamp', 2.4),
           (4, 19, 23, 'ny_corner_paper', 3.4), (4, 26, 33, 'ny_corner_paper', 3.6), (6, 20, 27, 'ny_corner_tabby', 4.2), (6, 29, 32, 'ny_corner_tabby', 4.6), (7, 23, 31, 'ny_corner_tabby', 3.6), (10, 21, 25, 'ny_lamp', 3.4),
           (11, 28, 32, 'ny_lamp', 3.2), (13, 22, 25, 'ny_lamp', 2.6)),
    False: ((1, 36, 44, 'ny_lamp', 7.2), (2, 37, 45, 'ny_lamp', 6.8), (3, 38, 42, 'ny_lamp', 6.4), (4, 36, 43, 'ny_lamp', 6.0), (6, 37, 40, 'ny_lamp', 5.4), (6, 42, 45, 'ny_lamp', 5.4),
            (7, 38, 43, 'ny_lamp', 5.0), (9, 39, 44, 'ny_lamp', 4.2),
            (2, 0, 6, 'ny_tomato', 3.0), (3, 2, 7, 'ny_tomato', 2.8), (2, 9, 15, 'ny_marigold', 3.6), (3, 11, 16, 'ny_marigold', 3.2), (5, 0, 5, 'ny_marigold', 2.2), (5, 9, 14, 'ny_leaf', 3.8),
            (7, 2, 6, 'ny_lamp', 3.0), (8, 10, 14, 'ny_lamp', 2.8), (3, 20, 23, 'ny_corner_paper', 3.2), (3, 26, 32, 'ny_corner_paper', 3.4), (5, 22, 30, 'ny_corner_tabby', 4.0), (7, 20, 24, 'ny_lamp', 3.2), (8, 28, 32, 'ny_lamp', 2.8)),
}


# ---- the two pictures: where everything stands. Rows run down; the street is seen from a first-floor window across the way.
PLAN = {
    True: dict(wall=1.9, corner=46, side=58, top=12, eave=20, drop=3, base=48, eye=6, deep=40, lit=((5, -3, 9, 10, 7.0),), dark=((25, -4, 9, 11),),
               window=(0, 34), sill=34, door=(37, 45), cat=(19, 44), papers=(17, 36, 45, 50), stand=(0, 16), keeper=(38, 39), counter=40,
               flowers=((CARNA, 'ny_petunia', 57, 49), (SUNFL, 'ny_marigold', 52, 52), (TULIPS, 'ny_geranium', 46, 55)), walk=62, small=(50, 55, 28, 39)),
    False: dict(wall=1.5, corner=47, side=57, top=27, eave=32, drop=2, base=53, eye=16, deep=40, lit=((1, 5, 7, 11, 6.6),), dark=(),
                window=(0, 34), sill=42, door=(36, 45), cat=(20, 50), papers=(19, 33, 51, 54), stand=(0, 16), keeper=(38, 46), counter=47,
                flowers=((SUNFL, 'ny_marigold', 54, 55), (TULIPS, 'ny_geranium', 47, 58)), walk=63, small=(50, 54, 38, 47)),
}


def back(P, y, x):
    """The row where a level line at row y on the corner goes as it runs away down the side street to column x."""
    return y + (P['eye'] - y) * np.clip(np.asarray(x, float) - P['corner'], 0, 99) / P['deep']


def still(art):
    P, T = PLAN[art], Tones()
    c, e, base = P['corner'], P['side'], P['base']
    B = P['base']
    # the sky and the far end of the side street
    T.put(YY < N, 'ny_dusk', whole(np.interp(YY, [0, B], [1.0, 5.0]), 4))
    far = (XX > e) & (YY >= (B - 34 if art else B - 26)) & (YY < back(P, B, e))
    T.put(far, 'ny_corner_wall', 1.2)
    for y in (B - 29, B - 22) if art else (B - 22,):
        T.put(far & (XX >= 62) & (XX <= 63) & (YY >= y) & (YY <= y + 2), 'ny_lamp', 5.4)
    # the building: its front, and its side in deeper shade
    def brick(seed, w=4):
        return 0.5 * (np.floor(_hash(np.floor((XX + 2 * (np.floor(YY / 2) % 2)) / w), np.floor(YY / 2), seed) * 3) - 1)
    front = (XX <= c) & (YY <= base)
    calm = np.zeros((N, N), bool) if art else (XX >= 12) & (YY < 27)
    T.put(front, 'ny_corner_wall', P['wall'] + np.where(calm, 0, brick(1) * 0.8))
    side = (XX > c) & (XX <= e) & (YY <= back(P, base, XX))
    T.put(side, 'ny_corner_wall', np.maximum(0.2, P['wall'] - 1.0 + np.where(YY < 27, 0, 0.6 * brick(2, 3))))
    for x, y, w, h, s in P['lit']:                              # someone is at home upstairs: a lamp behind a half-drawn curtain
        T.put((XX >= x - 1) & (XX <= x + w) & (YY >= y - 1) & (YY <= y + h), 'ny_corner_wall', 4.0)
        T.put((XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h), 'ny_lamp', np.where(XX - x < 2 + (YY - y) * 0.25, 4.6, np.where(XX > x + w - 2, 5.4, s)))
        T.put((XX >= x - 1) & (XX <= x + w) & (YY == y + h), 'ny_corner_wall', 6.0)
    for x, y, w, h in P['dark']:
        T.put((XX >= x - 1) & (XX <= x + w) & (YY >= y - 1) & (YY <= y + h), 'ny_corner_wall', 3.4)
        T.put((XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h), 'ny_iron', np.where(XX - x + (YY - y) < 7, 2.6, 1.2))
        T.put((XX >= x - 1) & (XX <= x + w) & (YY == y + h), 'ny_corner_wall', 4.6)
    a, b, y0, y1 = P['small']                                   # a small window round the corner
    T.put((XX >= a - 1) & (XX <= b + 1) & (YY >= back(P, y0, XX) - 1) & (YY <= back(P, y1, XX) + 1), 'ny_copper', 1.6)
    T.put((XX >= a) & (XX <= b) & (YY >= back(P, y0, XX)) & (YY <= back(P, y1, XX)), 'ny_lamp', np.where(YY - np.round(back(P, (y0 + y1) / 2, XX)) == 0, 3.6, np.where(XX == b, 5.4, 6.4)))
    inside(T, art, P)
    pavement(T, art, P)
    stand(T, art, P)
    for sp, ramp, x, foot in P['flowers']:
        bucket(T, sp, ramp, x, foot)
    papers(T, P)
    awning(T, art, P)
    mirror(T, art, P)
    return T


def mirror(T, art, P):
    """The shop's light on the wet ground, laid by hand: under each thing a column of level dashes in its own colour, broken and dimmer toward us."""
    for d, x0, x1, ramp, step in GLEAMS[art]:
        for x in range(x0, x1 + 1):
            if T.names[T.name[P['base'] + d, x]] == 'ny_wet':
                T.dot(x, P['base'] + d, ramp, step)


def goods(T, x0, x1, foot, tall, seed, light=0.0):
    """A shelf: a row of plain boxes and tins with no labels, of unlike widths and heights, over a dark board."""
    inks_ = (('ny_lamp', 4.6), ('ny_copper', 4.0), ('ny_lamp', 8.2), ('ny_lamp', 5.6), ('ny_wood', 5.4), ('ny_lamp', 4.0), ('ny_marigold', 5.4), ('ny_steel', 4.0))
    x, i = x0, 0
    while x <= x1:
        w = (2, 3, 2, 2, 3)[(i + seed) % 5]
        h = tall - (0, 1, 0, 0, 1, 0, 1)[(i * 3 + seed) % 7]
        r, s = inks_[(i * 5 + seed) % len(inks_)]
        for a in range(x, min(x1, x + w - 1) + 1):
            for y in range(foot - h + 1, foot + 1):
                T.dot(a, y, r, s + light + (0.8 if a == x else 0))
        x, i = x + w + (1 if i % 3 == 2 else 0), i + 1


def inside(T, art, P):
    """The lit room seen through the window and the open door."""
    top, base, (w0, w1), (d0, d1) = P['eave'], P['base'], P['window'], P['door']
    T.put((XX <= P['corner']) & (YY >= top) & (YY <= base), 'ny_copper', 0.8)            # the painted shop front
    T.put((XX >= w0) & (XX <= w1) & (YY >= top) & (YY <= P['sill'] - 1), 'ny_lamp', 7.4)
    T.put((XX >= w0) & (XX <= w1 + 1) & (YY == P['sill']), 'ny_copper', 2.6)
    T.put((XX >= d0) & (XX <= d1) & (YY >= top) & (YY <= base), 'ny_lamp', np.where(YY > base - 3, 6.4, 8.2))
    k = P['counter']
    if art:
        goods(T, w0, w1, 29, 4, 1)
        T.put((XX <= w1) & (YY == 30), 'ny_lamp', 3.6)
        goods(T, d0, d1, 28, 3, 2, 0.6)
        T.put((XX >= d0) & (XX <= d1) & (YY == 29), 'ny_lamp', 4.0)
    else:
        goods(T, w0, w1, 39, 4, 1)
        T.put((XX <= w1) & (YY == 40), 'ny_lamp', 3.6)
        goods(T, d0, d1, 38, 3, 2, 0.6)
        T.put((XX >= d0) & (XX <= d1) & (YY == 39), 'ny_lamp', 4.0)
    x, foot = P['keeper']
    T.put((XX >= d0) & (XX <= d1) & (YY >= k) & (YY <= base - 3), 'ny_wood', np.where(YY == k, 7.4, 4.0))


def pavement(T, art, P):
    """The wet pavement round the corner: night blue, the shop's light lying on it in broken level bars."""
    c, e, B = P['corner'], P['side'], P['base']
    edge = np.where(XX <= c, B, back(P, B, XX))
    edge = np.where(XX > e, back(P, B, e), edge)
    on = YY > edge
    near = (YY - B) / (N - B)
    s = 3.2 - 1.2 * near + np.where(XX > c, -0.6, 0)
    T.put(on, 'ny_wet', whole(s, 2))
    d0, d1 = P['door']
    lights = ((d0 - 1, d1 + 1, 'ny_lamp', 7.6, 1.0), (P['papers'][0] + 1, P['papers'][1], 'ny_lamp', 5.0, 0.55), (0, P['stand'][1], 'ny_lamp', 4.4, 0.6),
              (48, 52, 'ny_geranium', 4.0, 0.45))
    warm = np.zeros((N, N))
    for a, b, ramp, st, full in lights:                        # the ground itself goes violet and rose under each light
        m = (a + b) / 2
        warm = np.maximum(warm, (st - 3.4) * np.clip(1.15 - np.abs(XX - m) / ((b - a) / 2 + 2.5), 0, 1) ** 0.6 * np.clip(1 - near / full, 0, 1))
    T.put(on, 'ny_wet', whole(np.clip(s + warm, 0.8, 7.4), 2))


def fruit(T, x0, x1, row, ramp, step, odd=0, wide=3):
    """One kind of fruit in its crate: two rows of crisp round ones, the back row showing between the front ones."""
    T.put((XX >= x0) & (XX <= x1) & (YY >= row) & (YY <= row + 4), ramp, max(0.6, step - 2.4))
    for j, y in ((0, row), (1, row + 2)):                       # the back row first, its tops showing between the front ones
        x = x0 - (2 if j == odd else 0)
        while x <= x1:
            for dx, dy, d in ((1, 0, 0.4), (2, 0, 0.4), (0, 1, 0.2), (1, 1, 1.8), (2, 1, 0.2), (3, 1, -0.4), (0, 2, -0.2), (1, 2, 0), (2, 2, -0.4), (3, 2, -1.0)):
                if x0 <= x + dx <= x1:
                    T.dot(x + dx, y + dy, ramp, step + d - (0.6 if j == 0 else 0))
            x += 4


def stand(T, art, P):
    """The sloping stand of fruit: crates stepping down toward us, each kind one block of colour."""
    a, b = P['stand']
    rows = ((32, 0), (38, 0), (44, 1)) if art else ((41, 0), (47, 0))
    m = (a + b) // 2
    kinds = ((('ny_marigold', 3.6), ('ny_leaf', 6.4)), (('ny_tomato', 4.0), ('ny_marigold', 7.2)))
    foot = rows[-1][0] + 6
    for i, (y, melon) in enumerate(rows):
        for x0, x1, k in ((a, m - 1, 0), (m + 1, b, 1)):
            if melon:
                continue
            fruit(T, x0, x1, y, *kinds[i][k], odd=k)
        T.put((XX >= a) & (XX <= b + 1) & (YY == y + 5), 'ny_wood', 5.4)
        T.put((XX == b + 1) & (YY >= y - 1) & (YY <= y + 5), 'ny_wood', 3.0)
        T.put((XX == m) & (YY >= y) & (YY <= y + 4), 'ny_wood', 4.2)
        if melon:
            T.put((XX >= a) & (XX <= b) & (YY >= y) & (YY <= y + 4), 'ny_wood', 1.0)
            for x, tone in ((2.0, 3.6), (8.0, 4.6), (14.0, 3.6)):
                r = np.hypot((XX - x) / 2.8, (YY - y - 2) / 2.6)
                T.put(r <= 1.02, 'ny_leaf', tone + 1.8 * (YY == y) + 1.4 * ((XX == x - 1) & (YY > y)) - 1.4 * (YY == y + 4) - 1.2 * (XX == x + 2))


def bucket(T, rows, ramp, x, foot):
    """A bucket of cut flowers of one kind, x its left column, foot its lowest row."""
    s = {'ny_marigold': (7.4, 6.0, 4.0), 'ny_geranium': (7.4, 6.0, 4.2), 'ny_petunia': (7.8, 6.0, 4.0)}[ramp]
    ink = dict(a=(ramp, s[0]), b=(ramp, s[1]), d=(ramp, s[2]), y=('ny_wood', 3.0), g=('ny_leaf', 4.4), f=('ny_leaf', 2.2))
    T.sprite(rows, x, foot - 4, ink)
    for j in range(4):
        for i in range(2 if j < 3 else 2, 7 if j < 3 else 6):
            T.dot(x + i, foot - 3 + j, 'ny_steel', (7.0 if j == 0 else 5.0) - 0.8 * (i - 2))


def papers(T, P):
    """A low stack of folded papers: pale slabs out of line, each with a plain grey bar or two."""
    a, b, top, foot = P['papers']
    T.put((XX >= a) & (XX <= b + 1) & (YY == foot + 1), 'ny_wet', 0.6)
    for i, y in enumerate(range(top, foot + 1, 2)):
        o = (0, 1, 0)[i % 3]
        on = (XX >= a + o) & (XX <= b - 1 + o)
        T.put(on & (YY == y), 'ny_corner_paper', 8.4)
        T.put(on & (YY == y + 1) & (YY <= foot), 'ny_corner_paper', np.where(XX > b - 4, 4.6, 5.6))


def awning(T, art, P):
    """The plain striped awning, wrapped round the corner, the shop's light coming through it."""
    c, e, top, eave, drop = P['corner'], P['side'], P['top'], P['eave'], P['drop']
    out = 3 if art else 2
    u = (YY - top) / (eave - top)
    cx = c + out * u                                                 # the corner's edge comes out toward us as it falls
    front = (YY >= top) & (YY <= eave) & (XX <= cx)

    def stripe(q):
        return np.floor(q / 4) % 2 == 0

    q = (XX - 22) / (1 + 0.10 * u) + 22
    for on, s in ((front & stripe(q), 0), (front & ~stripe(q), 1)):
        if s:
            T.put(on, 'ny_corner_canvas', whole(5.4 + 2.0 * u, 2))
        else:
            T.put(on, 'ny_copper', whole(2.6 + 1.6 * u, 2))
    q = (XX - 22) / 1.10 + 22
    val = (YY > eave) & (XX <= c + out) & (YY <= eave + drop - ((np.floor(q) % 4 == 3) | (np.floor(q) % 4 == 0)) * 1)
    T.put(val & stripe(q), 'ny_copper', 2.2)
    T.put(val & ~stripe(q), 'ny_corner_canvas', 5.0)
    # the part over the side street: the same stripes, narrower and in shade
    x = np.maximum(0, XX - cx)
    f = np.clip(x / (e - c - out + 3), 0, 1)
    t2, e2 = back(P, top, XX), back(P, eave, XX + 0)
    side = (XX > cx) & (XX <= e + 1) & (YY >= t2) & (YY <= e2 + drop - 1)
    g = np.floor((x + 0.4 * x * f) / 3.4) % 2 == 1
    T.put(side & g, 'ny_corner_canvas', 2.6)
    T.put(side & ~g, 'ny_copper', 1.0)
    T.put((YY == top - 1) & (XX <= c), 'ny_corner_wall', 4.0 if art else P['wall'] + 1)


_STILL = {}


def cat_pose(p):
    """What the cat does at pose p: asleep, breathing slowly; an ear flicks at a drop; it looks up as someone passes, yawns, and tucks its nose back."""
    if p in (5, 6):
        return 'flick'
    if 14 <= p <= 19:
        return 'up'
    if 20 <= p <= 23:
        return 'yawn' if p in (21, 22) else 'open'
    return 'breath' if p % 8 in (3, 4, 5, 6) else 'out'


RINGS = {True: ((8, 60, 3), (30, 60, 9), (55, 60, 14), (14, 60, 20), (34, 57, 26), (57, 58, 29), (50, 61, 5), (22, 61, 31)),
         False: ((6, 61, 3), (29, 61, 9), (56, 61, 15), (16, 60, 21), (33, 60, 27), (60, 59, 29), (50, 61, 5))}
# falling strokes: (column at the top, row at pose 0); each falls 4 rows a pose and leans one column in four
RAIN = {True: ((3, 0), (9, 41), (12, 22), (17, 6), (20, 45), (24, 27), (27, 10), (32, 60), (35, 33), (38, 2), (42, 53), (45, 37), (47, 17), (53, 42), (58, 5), (60, 57), (63, 28), (68, 50), (70, 11), (72, 33),
               (76, 59), (80, 20), (84, 43), (88, 3), (90, 26)),
        False: ((4, 14), (8, 40), (9, 0), (14, 57), (20, 47), (28, 20), (33, 60), (36, 2), (45, 30), (50, 58), (57, 12), (60, 44), (62, 2), (66, 22), (70, 33), (72, 10), (74, 50), (78, 15), (80, 0), (84, 37), (88, 60))}
DIM = ('ny_corner_wall', 'ny_dusk', 'ny_wet', 'ny_iron')         # rain shows on these only, as steps of their own


def rain(T, art, p):
    for x0, y0 in RAIN[art]:
        y = (y0 + 4 * p) % 64
        for j in range(6 if art else 5):
            q, r = int(math.floor(x0 - (y + j) / 2.0 + 0.5)), y + j
            if not (0 <= q < N and 0 <= r < N) or (not art and r < 29 and 9 <= q <= 55):
                continue
            if T.names[T.name[r, q]] in DIM and T.step[r, q] < 3.6:
                T.step[r, q] += 2.4


def rings(T, art, p):
    """A drop's ring on the wet ground: a spot, then two open arcs that spread and fade."""
    for x, y, at in RINGS[art]:
        t = (p - at) % BEATS
        if t > 4:
            continue
        if t == 0:
            marks = [(0, 0), (1, 0)]
        else:
            w, h = ((2, 1), (3, 1), (4, 2), (5, 2))[t - 1]
            marks = [(i, -h) for i in range(-w + 1, w)] + [(i, h) for i in range(-w + 2, w)] + ([(-w, -h + 1), (w, h - 1)] if t > 1 else [])
        for i, j in marks:
            q, r = x + i, y + j
            if 0 <= q < N and 0 <= r < N and T.names[T.name[r, q]] in ('ny_wet', 'ny_lamp'):
                T.step[r, q] = min(9, T.step[r, q] + (3.6, 3.0, 2.6, 2.0, 1.2)[t])


def frame_at(p, art):
    P = PLAN[art]
    if art not in _STILL:
        S = still(art)
        uncross(S)
        _STILL[art] = S
    T = Tones()
    over(T, _STILL[art])
    for i, (d, x0, x1, ramp, _) in enumerate(GLEAMS[art]):     # each gleam swells and dims by under a step once a loop
        on = (YY == P['base'] + d) & (XX >= x0) & (XX <= x1) & (T.name == T.index(ramp))
        T.step[on] += 0.7 * math.sin(2 * math.pi * p / BEATS + 1.9 * i)
    rain(T, art, p)
    rings(T, art, p)
    x, foot = P['keeper']
    T.sprite(KEEPER[art][24 <= p <= 28], x, foot, KEEPER_INK)
    x, foot = P['cat']
    cat = CAT[art][cat_pose(p)]
    T.sprite(cat, x, foot, CAT_INK)
    if 1 <= p <= 4:                                                 # a drop off the awning, on to the cat's ear
        ear, top = foot - len(cat) + 2, P['eave'] + P['drop'] + 1
        y = int(round(top + (ear - 2 - top) * (p - 1) / 3))
        for j in (0, 1):
            T.dot(x + len(cat[0]) - 1, y + j, 'ny_steel', 8.0 - 2 * (j == 0))
    if 4 <= p <= 31:
        T.sprite(WALK[art][p % 4], -14 + 3 * (p - 4), P['walk'], WALK_INK)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'corner')


if __name__ == '__main__':
    skies = {'wall': [(y, pk.shade('ny_corner_wall', PLAN[False]['wall'])) for y in (0, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
