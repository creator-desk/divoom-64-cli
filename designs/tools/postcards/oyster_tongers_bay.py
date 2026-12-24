"""oyster-tongers-bay: Oyster Bay, flat dories on a glassy Prince Edward Island bay at dawn, for a 64x64 LED panel.

The picture. A small flat-bottomed dory in worn mint paint lies on still water. One person in a yellow life jacket and green waders stands in it and works a pair of long oyster tongs, two honey-coloured wooden shafts pinned together low
down with two small toothed iron rakes at the foot; they make a narrow V that meets under the water. Between the two people a culling board lies across the rails with a heap of grey oysters, a few of them showing a pale inside, and
the second person, in a red life jacket, sorts them. Two more dories work farther off, smaller and bluer. The lilac, rose and peach of the sky lie in the water as broad broken bands; a low dark green shore on a brick-red
bank ends in a point, with thin mist at its foot. Two lines of small slate floats run away on the right towards one far point. A great blue heron stands in the shallows on the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The tongs open and close twice on the bed and bite; the weight sets the dory a row lower, her reflection with her; the rake comes up streaming with
oysters, swings over the board and opens; the empty tongs go down again. The sorter picks three oysters over and puts them down behind the rail. Rings spread where the rake leaves and enters the water. At the end the heron
stabs once and stands as before.

The face. The horizon lies thirteen rows lower, with plain sky behind the text; nothing at x 10-54 above row 28 changes.

How it is made. Ramps and helpers come from the series' opener (red_cliffs_cavendish.py): Tones, sky. `bay` lays the bands, `floats` the oyster lines, `dory` the near boat with its people as a painting
of its own, `reflect` turns it over in the water, and WORK and SORT are the two people's poses. No more than one large thing moves in a pose: the hull settles in one, the two people in another."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'oyster-tongers-bay'
FRAMES, SPEED = 48, 200
META = {"title": "Oyster Bay", "category": "nature",
        "description": "Dawn on a glassy bay in Prince Edward Island: from a small flat dory one person lifts oysters with long wooden tongs while another sorts them, and a great blue heron fishes in the shallows. "
                       "#pei #oysters #pixelart"}
# the series' dark pair for pale skies: a clock in deep field green and a date in red clay
TEXT = ('#08342C', '#5C120E')
TEXT_MIN_LUMA = 0.306

# Ramps, shadow .. full light, 11 steps (0-10): the opener's, and four of this bay's own.
pk.register_ramps({
    # deep green field and potato leaf: blue shade (0-1), deep green (2-3), leaf green (4-6), light leaf (7-8), sunlit (9-10)
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    # red sandstone: violet plum (0-1), plum (2-3), brick (4-5), red rose (6), rose (7-8), lit edge (9-10)
    'pe_cliff': pk.make_ramp(['#38124C', '#6E2050', '#AA3044', '#DC5046', '#F28472', '#FFC8B0']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # blue paint, boats and denim: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    # weathered wood and shingle, boardwalks, posts: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver (6-7), sunlit (8-10)
    'pe_wood': pk.make_ramp(['#2A2452', '#56507C', '#8E74A4', '#CAA4B0', '#E6CEB8', '#FFF0D8']),
    # marram grass: blue shade (0-1), sage green (2-4), silver green (5-6), straw (7-8), pale (9-10)
    'pe_marram': pk.make_ramp(['#184A60', '#34706C', '#669E74', '#A6C880', '#DEE4A4', '#FAF8D0']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # shorn gold field, hay and biscuit: plum (0-1), russet (2-3), honey (4-5), gold (6-7), pale straw (8-10)
    'pe_hay': pk.make_ramp(['#5A3058', '#A05A50', '#DC984C', '#FAC65A', '#FFE28A', '#FFF6CC']),
    # dawn sky over the bay: blue violet (0-1), lilac (2-4), rose (5-6), peach (7-8), pale gold (9-10); safe behind the dark pair from 1.5
    'pe_oyster_sky': pk.make_ramp(['#7C88D0', '#A09EDC', '#C8AADC', '#F0AEBE', '#FFBE9C', '#FFE0A6']),
    # the same sky lying in still water, deeper: night violet (0-1), violet blue (2-3), lilac (4-5), rose (6-7), peach (8-9)
    'pe_oyster_bay': pk.make_ramp(['#222C64', '#3C4890', '#6466B2', '#9A80C0', '#D892B2', '#FFBC9C']),
    # worn mint paint on the dory: deep teal (0-2), green shade (3-4), mint (5-7), chalky (8-10)
    'pe_oyster_mint': pk.make_ramp(['#0C2E4A', '#14585E', '#2C8E7C', '#62C29C', '#A8E6BC', '#F0FAD8']),
    # oyster shell: ink violet (0-1), slate (2-4), grey lilac (5-6), pearl inside (8-10)
    'pe_oyster_shell': pk.make_ramp(['#241E44', '#46426C', '#706C96', '#A29CBA', '#DCD2DC', '#FFF8EE']),
})
FINE = ('pe_oyster_sky',)          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- where things lie

# H the horizon's row; wl the near dory's waterline; x0 its bow; line the column where the buoy lines meet
PLAN = {
    True: dict(H=17, wl=47, x0=14, meet=46, sky=[(0, 0.5), (5, 2.25), (9, 4.5), (13, 6.75), (17, 9.0)], heron=(2, 60), far=((2, 29, 'mid'), (48, 25, 'far'))),
    False: dict(H=30, wl=56, x0=14, meet=46, sky=[(0, 1.5), (6, 2.0), (14, 3.5), (21, 5.25), (26, 7.0), (30, 9.0)], heron=(2, 62), far=((2, 41, 'mid'), (48, 38, 'far'))),
}


# ---- the bay

BANDS = [(0.00, 9.4), (0.06, 8.4), (0.12, 7.2), (0.18, 5.6), (0.24, 7.4), (0.33, 5.4), (0.42, 4.2), (0.49, 6.4), (0.58, 4.2), (0.67, 3.0), (0.76, 4.6), (0.85, 2.4)]          # share of the way from the horizon to us, step


def bay(T, P):
    """Still water: the dawn sky upside down as broad level bands with ragged, overlapping ends."""
    H = P['H']
    u = (YY - H) / (N - H)
    u = u + (0.020 + 0.07 * np.clip(u, 0, 1)) * 2 * (vn(XX / 15.0, np.floor(YY / 2.0) * 1.3, 1.0, 21) - 0.5)
    i = np.clip(np.searchsorted([b[0] for b in BANDS], u, side='right') - 1, 0, len(BANDS) - 1)
    hx, hy = P['heron']
    jut = 15 * (vn(0 * XX, np.floor(YY / 2.0) * 1.9, 1.0, 27) - 0.5) + 5 * (vn(XX / 7.0, YY, 1.0, 25) - 0.5)
    calm = np.clip((hx + 18 + jut - XX) / 5.0, 0, 1) * ((YY > hy - 16) & (YY <= hy + 3))          # shallows over red mud in level tongues, paler and plainer, where the heron stands
    T.put(YY >= H, 'pe_oyster_bay', whole(np.array([b[1] for b in BANDS])[i] * (1 - calm) + 6.5 * calm, 2))
    for y in range(H, N):                                                                 # no loose dashes: a run under 5 px takes the tone before it
        a = 0
        for x in range(1, N + 1):
            if x == N or T.step[y, x] != T.step[y, a]:
                if a and x - a < 5 and x < N:
                    T.step[y, a:x] = T.step[y, a - 1]
                a = x


# the far shore, as rows of wood above the red bank for each column; it ends in a low point with open water beyond
WOOD = (4, 5, 5, 5, 6, 6, 6, 5, 5, 5, 4, 4, 5, 5, 5, 4, 4, 3, 3, 3, 3, 3, 4, 4, 4, 3, 3, 3, 3, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0)


def shore(T, P):
    H = P['H']
    for x, w in enumerate(WOOD):
        bank = 2 if x < 21 else 1
        for j in range(bank):
            T.dot(x, H - 1 - j, 'pe_cliff', 4.6 - 1.6 * (j == 0) + 0.8 * (float(vn(x, j, 4.0, 8)) > 0.6))
        for j in range(w):
            T.dot(x, H - 1 - bank - j, 'pe_field', (3.6 if j == w - 1 else 2.6 if float(vn(x, j, 2.6, 9)) > 0.62 else 1.8) - 0.6 * (x > 29))
    for x in range(47, N):                                                                # a farther shore, blue with distance
        for j in range(1 + (x > 56)):
            T.dot(x, H - 1 - j, 'pe_oyster_bay', 3.8 + 0.6 * j)
    for x in range(44):                                                                   # the shore in the water, broken
        for d in range(1 if x < 18 else 2 if 17 < x < 46 else 6):          # plain water behind the second dory and the tongs
            if float(vn(x / 5.0, d * 1.3, 1.0, 31)) > 0.16 + 0.13 * d:
                T.dot(x, H + d, 'pe_field' if d > 1 else 'pe_cliff', 1.8 if d > 1 else 2.4)
    for a, b, y in ((0, 13, 0), (9, 24, 1), (21, 34, 0), (30, 47, 1), (41, 58, 0)):          # thin mist, in level pieces
        for x in range(a, b):
            T.dot(x, H + y, 'pe_oyster_sky', 5.0 if a < x < b - 1 else 4.0)


# the two lines of floats: columns to the right of the meeting place for each row down
LINES = (0.30, 0.82)


def floats(T, P):
    """Two rows of small floats on the oyster lines, running to one far point: a slate a few steps under the water's own tone, 1 px far off and 2 px near us with one paler pixel on top."""
    was = T.step.copy()
    for side in LINES:
        d = 11.0
        while P['H'] + d < N - 1:
            x, y = int(round(P['meet'] + side * d)), int(round(P['H'] + d))
            if x + 1 < N:
                for a in range(2 if d > 15 else 1):
                    T.dot(x + a, y, 'pe_oyster_bay', max(0.5, was[y, x] - 2.4))
                if d > 15:
                    T.dot(x, y - 1, 'pe_oyster_bay', min(8.0, was[y - 1, x] + 1.7))
            d += max(2.0, 0.13 * d)


# ---- the near dory

# c cap, C its peak, h hair, s skin, z skin in shade, e eye, v life jacket, V its shade, k a strap, l sleeve, L its shade, w waders, W their shade
TONGER = {
    'work': ['..ccc...',
             '.ccccc..',
             'CCcshh..',
             '.sessh..',
             '.sssz...',
             '..vvvv..',
             '.vvkvvV.',
             '.vvkvvV.',
             '.vvkvvV.',
             '.vvkvvV.',
             '.wwwwW..',
             '.wwwwW..',
             '.wwwWW..',
             '.ww.WW..',
             '.ww.WW..',
             '.ww.WW..'],
    'back': ['....ccc.',
             '...ccccc',
             '..CCcshh',
             '...sessh',
             '...sssz.',
             '...vvvv.',
             '..vvkvvV',
             '..vvkvvV',
             '..vvkvvV',
             '..vvkvV.',
             '.wwwwW..',
             '.wwwwW..',
             '.wwwWW..',
             '.ww.WW..',
             '.ww.WW..',
             '.ww.WW..'],
}
TONGER_INK = dict(c=('pe_blue', 2.6), C=('pe_blue', 1.2), h=('pe_fox', 1.2), s=('pe_skin', 7.4), z=('pe_skin', 5.8), e=('pe_fox', 1.4), v=('pe_butter', 5.6), V=('pe_butter', 3.6), k=('pe_blue', 2.0),
                  l=('pe_white', 6.6), L=('pe_white', 3.6), w=('pe_field', 2.8), W=('pe_field', 1.4))
SORTER = {
    'sort': ['..cccc..',
             '.cccccc.',
             '.cccCCCC',
             '.zssses.',
             '.hsssps.',
             '..zsss..',
             '...zz...',
             '.vvvvv..',
             'vvvkvvv.',
             'Vvvkvvv.',
             '.Vvvvv..',
             '.wwwwww.'],
}
SORTER_INK = dict(c=('pe_marram', 7.0), C=('pe_marram', 5.0), h=('pe_fox', 1.6), s=('pe_skin', 6.4), z=('pe_skin', 5.2), p=('pe_skin', 7.6), e=('pe_fox', 1.4), v=('pe_berry', 5.4), V=('pe_berry', 3.4), k=('pe_mussel', 3.0),
                  l=('pe_blue', 4.6), L=('pe_blue', 3.0), w=('pe_mussel', 4.4))


def seg(T, a, b, name, step):
    n = math.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    for i in range(n + 1):
        T.dot(math.floor(a[0] + (b[0] - a[0]) * i / n + 0.5), math.floor(a[1] + (b[1] - a[1]) * i / n + 0.5), name, step)


LONG = 33          # the near dory's columns from bow to stern


def sheer(i):
    """Rows the near rail stands above its level part, by column from the bow."""
    return 3 if i < 2 else 2 if i < 5 else 1 if i < 9 else 0


def hull_inside(T, x0, r):
    """What lies behind the people: the far rail and the open inside."""
    for i in range(5, LONG + 1):
        T.dot(x0 + i, r - 3 - (i < 8), 'pe_oyster_mint', 6.0)
        for y in range(r - 2 - (i < 8), r + 1):
            T.dot(x0 + i, y, 'pe_oyster_mint', 1.8 if y > r - 2 else 3.0)
    T.dot(x0 + 4, r - 3, 'pe_oyster_mint', 6.0)


def hull_side(T, x0, r):
    """The near side: a pale rail, two plain planks and a lap between them, a brick-red bottom and a dark line at the water."""
    for i in range(LONG + 1):
        top = r - sheer(i)
        T.dot(x0 + i, top, 'pe_oyster_mint', 7.8)
        for y in range(top + 1, r + 6):
            j = y - r
            if i < (j + 3) * 0.75 - 0.5 or i > LONG - max(0, j) * 0.4:
                continue
            step = 5.8 if y < r + 2 else 4.0 if y == r + 2 else 4.8
            T.dot(x0 + i, y, 'pe_oyster_mint', step - 0.8 * (i < 9)) if j < 4 else T.dot(x0 + i, y, 'pe_cliff', 3.4) if j == 4 else T.dot(x0 + i, y, 'pe_mussel', 0.8)
    for i, j, n in ((12, 1, 3), (24, 3, 2), (6, 1, 1), (29, 1, 2), (17, 3, 2)):          # worn places
        for q in range(n):
            T.dot(x0 + i + q, r + j, 'pe_wood', 6.0)
    for j in range(1, 4):                                                                # the stern, catching the light
        T.dot(x0 + LONG - (j > 2), r + j, 'pe_oyster_mint', 8.6)


# the heap on the culling board, rows from the top: o shell, O dark shell, p its pale inside
HEAP = {0: ['...oO...', '.oOpoOo.', 'OoOoOoOo'], 1: ['..oOpo..', '.oOooOo.', 'OpOoOoOo']}
SHELL = dict(o=('pe_oyster_shell', 5.4), O=('pe_oyster_shell', 2.4), p=('pe_oyster_shell', 9.2))


def board(T, x, r, heap=0):
    for i in range(9):
        T.dot(x + i, r - 2, 'pe_hay', 5.6)
        T.dot(x + i, r - 1, 'pe_hay', 6.6)
        T.dot(x + i, r, 'pe_hay', 3.0)
    T.sprite(HEAP[heap], x, r - 2, SHELL)


# the tongs in each pose: the rake's column from the bow and its row below the rail, how far the tops stand to the right of it, how far apart they are, the rows from rake to tops, the tonger's pose, oysters held
REST = (20, 14, -1, 8, 32, 'work', 0)
SHUT = (20, 14, -1, 4, 32, 'work', 0)
WORK = [REST, REST, REST, SHUT, SHUT, SHUT, REST, REST, REST, SHUT, SHUT, SHUT,
        (20, 10, 0, 3, 28, 'work', 1), (20, 6, 1, 2, 26, 'back', 1), (20, 2, 2, 2, 23, 'back', 1), (20, -2, 3, 2, 20, 'back', 1), (18, -5, 3, 2, 17, 'work', 1), (14, -6, 5, 2, 16, 'over', 1),
        (14, -6, 5, 5, 16, 'over', 0), (14, -7, 5, 5, 15, 'over', 0), (18, -4, 3, 3, 18, 'work', 2), (20, 1, 2, 3, 23, 'work', 2), (20, 3, 1, 5, 26, 'work', 2), (20, 6, 0, 7, 28, 'work', 2)]
WORK += [REST] * (BEATS - len(WORK))


def tongs_at(p, x0, r):
    """(rake column, rake row, left top, right top) in panel pixels."""
    x, y, lean, wide, high = WORK[p][:5]
    bx, by = x0 + x + 0.5, r + y
    top = max(by - high, r - 18)                                                        # the tops stay on the water, under the far shore
    return bx, by, (bx + lean - wide / 2, top), (bx + lean + wide / 2, top)


def pole_at(top, pin, y):
    """The column of a shaft's light side at a row."""
    return math.floor(top[0] + (pin[0] - top[0]) * (y - top[1]) / max(1, pin[1] - top[1]))


# the rake by state: K iron, t its lit inner edge; two curved claws, open and half shut (level teeth spelled a letter), and full
RAKE = {
    'open': ['...KK...', '..KKKK..', '.KKt.KK.', 'KKt...KK', 'Kt....tK', '.Kt..tK.'],
    'shut': ['...KK...', '..KKKK..', '.KKt.KK.', '.Kt...K.', '.KK.tKK.', '..K..K..'],
    'full': ['...KK...', '..KoKp..', '.KpoOoK.', '.KoOpoOK', '..KKKK..'],
}


def tongs(T, p, x0, r):
    """Two long wooden shafts pinned together low down, honey with a darker edge, and at the foot two small facing iron rakes; what is under water is left out."""
    bx, by, left, right = tongs_at(p, x0, r)
    wide, full = WORK[p][3], WORK[p][6]
    low = r + 8                                                                         # the water where they go in, a little nearer than the hull
    pin = (bx, by - 4)
    for edge in (True, False):
        for top, step in ((left, 7.0), (right, 6.4)):
            for y in range(int(top[1]), min(low, int(pin[1])) + 1):
                T.dot(pole_at(top, pin, y) + edge, y, 'pe_hay', 1.6 if edge else step)
    rows = RAKE['full' if full == 1 else 'open' if wide > 3 else 'shut']
    for j, row in enumerate(rows):
        y = by - 4 + j
        if y <= low:
            for i, ch in enumerate(row):
                ink = dict(K=('pe_mussel', 1.0), t=('pe_mussel', 4.6), **SHELL).get(ch)
                if ink:
                    T.dot(math.floor(bx) - 3 + i, y, *ink)


def tonger(T, p, x0, r):
    pose = WORK[p][5]
    T.sprite(TONGER['back' if pose == 'back' else 'work'], x0 + 24 - 4 * (pose == 'over'), r, TONGER_INK)


REACH = dict(tonger=4.15, sorter=3.15)          # the upper arm, and as long the forearm


def elbow(a, b, bone, side):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(math.hypot(dx, dy), 0.1)
    if far > 2 * bone + 0.05:
        raise ValueError(f'out of reach: {a} to {b} is {far:.1f}')
    out = side * math.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def sleeve(T, joints, ink, shade):
    """An arm two pixels thick through shoulder, elbow and wrist, the lower or hinder pixel in shade."""
    for lower, c in ((1, shade), (0, ink)):
        for a, b in zip(joints, joints[1:]):
            steep = abs(b[1] - a[1]) > abs(b[0] - a[0])
            seg(T, (a[0] + lower * steep, a[1] + lower * (not steep)), (b[0] + lower * steep, b[1] + lower * (not steep)), *c)


def grips(p, x0, r):
    """Where the far hand holds the left shaft and the near hand the right one: the middle of each fist."""
    bx, by, left, right = tongs_at(p, x0, r)
    pin = (bx, by - 4)
    row = max(r - 12, min(r - 6 - (WORK[p][5] == 'back'), pin[1] - 2))
    return (pole_at(left, pin, row - 3), row - 3), (pole_at(right, pin, row), row)


def arms(T, p, x0, r, near):
    """One arm of the tonger, from the shoulder to the hand on its shaft; the elbow hangs below the line between them."""
    hand = grips(p, x0, r)[near]
    x = x0 + 24 + (2 if WORK[p][5] == 'back' else -4 if WORK[p][5] == 'over' else 0)
    sh, to = (x + 4 - (WORK[p][5] == 'over'), r - 9) if near else (x + 1, r - 10), (hand[0] + 1, hand[1])
    sleeve(T, (sh, elbow(sh, to, REACH['tonger'], -1), to), TONGER_INK['l'], TONGER_INK['L'])


def hands(T, p, x0, r):
    """Two fists round the shafts, a pixel taller than the wrists."""
    for (x, y), s in zip(grips(p, x0, r), (6.6, 7.6)):
        for b, c in ((-1, 0), (0, 0), (1, -1.2)):
            T.dot(x, y + b, 'pe_skin', s + c), T.dot(x + 1, y + b, 'pe_skin', s + c)


# the sorter's hands by pose: the near hand's place from the bow and the rail, and what it holds
SORT = [((10, -4), 0), ((10, -4), 0), ((9, -6), 1), ((9, -6), 1), ((9, -6), 1), ((7, -3), 1), ((7, -3), 0), ((9, -6), 0), ((10, -4), 0), ((10, -4), 0), ((9, -6), 1), ((9, -6), 1), ((7, -3), 1), ((7, -3), 0),
        ((8, -5), 0), ((8, -5), 0), ((8, -5), 0), ((8, -5), 0), ((8, -5), 0), ((8, -5), 0), ((9, -6), 0), ((10, -4), 0), ((10, -4), 0), ((9, -6), 1), ((9, -6), 1), ((7, -3), 1), ((7, -3), 0), ((9, -6), 0),
        ((10, -4), 0), ((10, -4), 0), ((10, -4), 0), ((10, -4), 0)]
HEAPS = [0] * 18 + [1] * 5 + [0] * 9          # the fresh oysters land, and the sorter takes the odd one off again


def sorter(T, p, x0, r):
    T.sprite(SORTER['sort'], x0 + 2, r - 1, SORTER_INK)


def sorting_arm(T, p, x0, r):
    (hx, hy), held = SORT[p]
    sh, to = (x0 + 4, r - 5), (x0 + hx, r + hy)
    e = elbow(sh, to, REACH['sorter'], 1)
    sleeve(T, (sh, e, (e[0] + (to[0] - e[0]) * 0.6, e[1] + (to[1] - e[1]) * 0.6)), SORTER_INK['l'], SORTER_INK['L'])
    for a, b, c in ((0, -1, 'p'), (-1, 0, 's'), (0, 0, 'p'), (-1, 1, 'z'), (0, 1, 's')):          # the fist, its thumb up
        T.dot(to[0] + a, to[1] + b, *SORTER_INK[c])
    if held:
        T.dot(x0 + hx + 1, r + hy, *SHELL['p']), T.dot(x0 + hx + 1, r + hy - 1, *SHELL['O'])


def dory(p, P):
    """The near dory and its two people, as a painting of its own, so that the water can mirror it."""
    T = Tones()
    x0, r = P['x0'], P['wl'] - 6 + (11 <= p <= 24)                                        # the weight of the catch sets her a row lower
    who = P['wl'] - 6 + (12 <= p <= 23)                                                   # the two on board follow a pose later
    hull_inside(T, x0, r)
    sorter(T, p, x0, who)
    tonger(T, p, x0, who)
    board(T, x0 + 10, r, HEAPS[p])
    sorting_arm(T, p, x0, who)
    hull_side(T, x0, r)
    T.step[P['wl']:] = -1
    board_front = [(x0 + 10 + i, r) for i in range(9)]
    for x, y in board_front:
        T.dot(x, y, 'pe_hay', 3.0)
    arms(T, p, x0, P['wl'] - 6, near=False)
    arms(T, p, x0, P['wl'] - 6, near=True)
    tongs(T, p, x0, P['wl'] - 6)
    hands(T, p, x0, P['wl'] - 6)
    return T


def reflect(im, D, wl, p, deep=15, squash=1.45):
    """The dory turned over in the water under it, in its own colours sunk toward the water's, in level pieces that break up toward us."""
    col = np.zeros((N, N, 3))
    D.lay(col)
    g = col @ np.array([0.299, 0.587, 0.114]) / 255
    own = 0.50 * col * np.array([0.72, 0.70, 0.90]) + 0.50 * colours('pe_oyster_bay', 0.4 + 6.0 * g)          # its own colour, sunk toward the water's
    for d in range(deep):
        y, up, u = wl + d, wl - 1 - int(d * squash), d / deep
        if not (0 <= y < N and 0 <= up):
            continue
        slip = (0, 1, -1, 1, 0, -1, 1, 0)[(d // 2) % 8] if d > 1 else 0
        for x in range(N):
            c = min(N - 1, max(0, x + slip))
            if D.step[up, c] >= 0 and float(vn(x / 3.5, (d // 2) * 2.7, 1.0, 13)) >= 0.10 + 0.50 * u:
                im[y, x] = im[y, x] * (0.25 + 0.4 * u) + own[up, c] * (0.75 - 0.4 * u)


# ---- the farther dories: h cap, s skin, v top, w waders, r rail, b hull, B its foot, P tongs
FAR = {
    'mid': ['......hh....',
            '......ss....',
            'P..P.vvvV...',
            'P..P.vvvV...',
            '.P.PsvvvV...',
            '.P.P..vV....',
            '..PP..ww....',
            'r.PP..ww....',
            'rrrrrrrrrrrr',
            '.bbbbbbbbbb.',
            '..BBBBBBBB..'],
    'far': ['....hh..',
            '....ss..',
            '...vvvv.',
            '...vvvv.',
            'r...ww..',
            'rrrrrrrr',
            '.BBBBBB.'],
}


def far_dory(T, x, wl, kind):
    k = 0.0 if kind == 'mid' else 1.2
    T.sprite(FAR[kind], x, wl - 1, dict(h=('pe_mussel', 2.6 + k), s=('pe_skin', 6.4), v=('pe_berry', 4.4) if kind == 'mid' else ('pe_blue', 2.6), V=('pe_berry', 2.8), w=('pe_mussel', 3.4 + k), r=('pe_white', 4.0), b=('pe_blue', 3.8), B=('pe_blue', 1.6 + k), P=('pe_hay', 8.0)))
    for d, a, b in ((0, 2, 10), (1, 3, 9), (2, 1, 6), (3, 4, 9)) if kind == 'mid' else ((0, 1, 7), (1, 2, 6)):          # its reflection, in level pieces
        for i in range(a, b):
            T.dot(x + i, wl + d, 'pe_oyster_bay', (1.6 if d == 0 else 3.0 + 0.2 * d) + k * 0.6)


# ---- the heron: b slate back, B its dark edge, n neck, W pale face, K black plume, y bill, l near leg, L far leg
HERON = {
    'stand': ['...KWn.....',
              '..K..WWyyy.',
              '......n....',
              '.....nn....',
              '....nn.....',
              '....n......',
              '....nn.....',
              '.bbbbnn....',
              'bbbbbbn....',
              'BBbbbb.....',
              'B..l.L.....',
              '...l.L.....',
              '...l..L....',
              '...l..L....'],
    'reach': ['...........',
              '....KWn....',
              '...K..WWyyy',
              '.......n...',
              '.....nnn...',
              '....nn.....',
              '....nn.....',
              '.bbbbnn....',
              'bbbbbbn....',
              'BBbbbb.....',
              'B..l.L.....',
              '...l.L.....',
              '...l..L....',
              '...l..L....'],
    'stab': ['.bb..........',
             'bbbbn........',
             'bbbbbnn......',
             'BBbbb.nn.....',
             'B..l.L.nKW...',
             '...l.L..WWy..',
             '...l..L...yy.',
             '...l..L.....y'],
}
FISHING = ['stand'] * 25 + ['reach', 'stab', 'stab', 'reach'] + ['stand'] * 3


def heron(T, x, foot, p):
    T.sprite(HERON[FISHING[p]], x, foot, dict(b=('pe_mussel', 5.2), B=('pe_mussel', 2.6), n=('pe_mussel', 4.8), W=('pe_white', 9.0), K=('pe_mussel', 0.6), y=('pe_hay', 5.0), l=('pe_wood', 1.6), L=('pe_wood', 3.0)))
    for a, s in ((1, 7.4), (2, 8.0), (4, 8.0), (5, 7.4), (8, 7.4), (9, 7.4)):
        T.dot(x + a, foot, 'pe_oyster_bay', s)
    for a, s in ((3, 3.0), (7, 3.4)):
        T.dot(x + a, foot + 1, 'pe_oyster_bay', s)


def bar(T, P):
    """A low bar of red mud in the near corner with a little grass, so that the heron's water is shallow."""
    y = min(P['heron'][1] + 2, N - 1)
    for x in range(17):
        for j in range(y + (x > 4) + (x > 11), N):
            T.dot(x, j, 'pe_cliff', 5.4 if j == y + (x > 4) + (x > 11) else 3.4)
    for x, h, lean in ((0, 8, 0), (2, 5, 1), (1, 3, 1)):
        for j in range(h):
            T.dot(x + (lean if j > h - 3 else 0), y - j, 'pe_marram', 2.4 + 2.6 * j / h)

# ---- rings and drips

def ring(im, on, cx, cy, age, size=1.0):
    """One ring on the still water, laid over the reflection: a pale near arc and a dark far arc, open at the sides. on: the water."""
    rx, ry = (2.5 + 1.9 * age) * size, (1.0 + 0.6 * age) * size
    for i in range(-int(rx), int(rx) + 1):
        u = i / (rx + 0.5)
        if abs(u) > 0.80:
            continue
        h = ry * math.sqrt(1 - u * u)
        for y, s in ((cy + h, 7.6), (cy - h, 1.2)):
            x, y = int(round(cx + i)), int(round(y))
            if 0 <= x < N and 0 <= y < N and on[y, x]:
                im[y, x] += (colours('pe_oyster_bay', np.array(s)) - im[y, x]) * (0.75 - 0.13 * age)


RINGS = [(13, 1.0), (15, 0.8), (17, 0.6), (22, 1.0), (24, 0.7)]          # the pose each starts in, its size


def rings(im, on, p, P):
    for start, size in RINGS:
        if 0 <= p - start < 5:
            ring(im, on, P['x0'] + 20, P['wl'] + 3, p - start, size)


def drips(T, p, P):
    """Water running off the rake as it comes up."""
    x0, r = P['x0'], P['wl'] - 6
    rake = r + WORK[p][1]
    for q, i, a in ((14, 0, 1), (14, 2, 3), (14, 0, 4), (15, 0, 1), (15, 3, 2), (15, 1, 5), (15, 3, 6), (16, 2, 1), (16, 2, 5), (20, 1, 2), (20, 1, 6)):
        if q == p:
            for j in range(2):
                if rake + a + j < P['wl'] + 3:
                    T.dot(x0 + WORK[p][0] - 1 + i, rake + a + j, 'pe_white', 6.8)

    if p == 18:
        for i, a, c in ((2, 1, 'o'), (3, 2, 'p'), (4, 0, 'O')):
            T.dot(x0 + 11 + i, r - 5 + a, *SHELL[c])


# ---- the picture

def scene(art, p=0):
    """The still things and the water, and the near dory as a painting of its own."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='pe_oyster_sky')
    bay(T, P)
    shore(T, P)
    floats(T, P)
    for x, wl, kind in P['far']:
        far_dory(T, x, wl, kind)
    D = dory(p, P)
    drips(D, p, P)
    H = Tones()
    bar(H, P)
    heron(H, *P['heron'], p)
    return T, D, H


def frame_at(p, art):
    T, D, H = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    reflect(im, D, PLAN[art]['wl'], p)
    rings(im, (D.step < 0) & (YY >= PLAN[art]['wl']), p, PLAN[art])
    D.lay(im)
    H.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bay')


if __name__ == '__main__':
    skies = {'dawn': [(y, pk.shade('pe_oyster_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
