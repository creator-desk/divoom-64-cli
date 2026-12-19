"""stonington-harbour: a moored fleet of lobster boats below a granite hill of white houses, in the Maine series on a 64x64 LED panel.

The picture. July noon. Lobster boats in white, red, green, butter and pale blue lie at their moorings on teal water in three sizes, near, middle and far, every bow to the left into the tide. Behind them white gabled houses
with slate and grey shingle roofs step up a steep hill of pink granite and dark spruce. In the near corner stands the end of a wharf: wire traps in a pile, a coil of rope, buoys hung under the deck, a gull on the post, and
someone in orange bibs with a yellow trap in hand.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). At frame 0 the trap is held. It is set down on the deck; the person straightens and looks out while a skiff with one rower comes in from the left
and passes in behind the red boat; the gull turns its head; the trap is picked up again. All through it the tide swings the fleet a pixel one way and back, the near boats most and the far ones least.

The face. The hill is lower and wider, five boats lie on the water instead of seven, and the sky behind the text is plain. Nothing at x 10-54 above row 28 changes.

How it is made. HOUSES, TREES, BOATS, PERSON, GULL and SKIFF are drawn by hand; PLAN places them for either version; `faces` lays the bare granite; MIRROR is each hull's colours in the water; `swing` is the tide."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'stonington-harbour'
FRAMES, SPEED = 48, 200
META = {"title": "Stonington", "category": "nature",
        "description": "Lobster boats lie at their moorings, every bow into the tide, below white houses that climb a granite hill, while traps are stacked on the wharf at noon in Stonington, Maine. "
                       "#maine #harbour #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sea blue and a date in lobster red
TEXT = ('#0C2450', '#5C0A2A')

# The series' ramps, as its opener (lobster_boat_dawn.py) set them, and this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # salt-blue morning sky: salt blue (0-2), clear blue (3-4), pale blue (5-6), silver (7-8), cream (9-10)
    'me_morning': pk.make_ramp(['#2F6AB8', '#5592D6', '#86B8EA', '#B6D8F2', '#DDEBF0', '#FFF6E0']),
    # calm dark lake water: ink (0-2), blue black (3-4), deep blue (5), lake blue (6-7), silver (8-10)
    'me_lake': pk.make_ramp(['#06142E', '#0C2646', '#164664', '#3A7490', '#8CAEC8', '#F0E4DE']),
    # pink granite: violet shade (0-2), mauve (3-4), rose (5-6), pink granite (7-8), sunlit (9-10)
    'me_granite': pk.make_ramp(['#3A3464', '#6C5486', '#A87896', '#DCA09E', '#F8C8B0', '#FFEAD4']),
    # dark wet ledge rock: ink (0-1), slate blue (2-4), blue grey (5-6), wet shine (7-10)
    'me_ledge': pk.make_ramp(['#101A38', '#232F54', '#3E4A74', '#6670A0', '#9CA2C8', '#E4DCE6']),
    # rockweed gold: plum (0-1), russet (2-3), amber brown (4-5), gold (6-7), pale gold (8-10)
    'me_weed': pk.make_ramp(['#2E2046', '#6A3A38', '#AC6424', '#DC9A22', '#F6CA4C', '#FFF2A4']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # lily pads: deep water green (0-2), pad green (3-5), light green (6-7), shine (8-10)
    'me_lily': pk.make_ramp(['#0C2E48', '#145A5C', '#268A62', '#5EB674', '#A8DC98', '#ECF8CC']),
    # weathered shingle: violet shade (0-2), slate lilac (3-4), silver lilac (5-7), sunlit (8-10)
    'me_shingle': pk.make_ramp(['#2E3060', '#54588C', '#8082B0', '#B0AACA', '#DECED4', '#FFF0DC']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # teal paint of boats and buoys, and green cloth: navy (0-1), deep teal (2-3), teal (4-5), aqua (6-7), pale (8-10)
    'me_teal': pk.make_ramp(['#0A2444', '#0E4C66', '#127C84', '#36AEA4', '#8CDCC8', '#E8FAEC']),
    # oilskins, orange and yellow paint, yellow trap wire, warm cloth: wine (0-1), rust (2-3), orange (4-5), amber (6), yellow (7-8), pale (9-10)
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # gull and loon, black and white: black (0-1), slate (2-4), back of a gull (5-6), pale grey (7-8), white (9-10)
    'me_gull': pk.make_ramp(['#0A1024', '#2A3450', '#5C6C90', '#98A8C8', '#D4DCEA', '#FFFFFA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # clear harbour water at noon: deep blue-green (0-2), teal (3-5), light teal (6-7), pale aqua (8), shine (9-10)
    'me_stonington_water': pk.make_ramp(['#0A3650', '#115A74', '#1E8492', '#5AB4B4', '#AADCD6', '#F0FAF0']),
})
FINE = ('me_morning',)          # ramps laid in quarter steps; the others in half steps
WATER = 'me_stonington_water'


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, an antenna, a rod."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


# ---- sky and water

def sky(T, stops):
    """The noon sky: stops of (row, step of me_morning), laid in quarter steps."""
    T.put(YY < N, 'me_morning', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))


CLOUD = ['.....lww......', '...lwwwwwl.ww.', '.wwwwwwwwwwwwl', 'llwwwwlllwwlll']


def cloud(T, x, foot):
    """One small fair-weather cloud with a level base."""
    T.sprite(CLOUD, x, foot, dict(w=('me_white', 8.6), l=('me_morning', 7.2)))


def sea(T, top, p=0, far=5.2, near=2.8):
    """Harbour water from the horizon `top`: teal, deeper toward us, with low ripples that draw together with distance and roll one place nearer in a loop."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.7 * (vn(XX / 13.0, YY / 2.0, 1.0, 2) - 0.5) + 0.35 * (vn(XX / 4.0, YY, 1.0, 3) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.8 + wander * 0.7 - p / BEATS))
    s = np.interp(q, [0, 4, 16, N - top], [far, far - 0.6, (far + near) / 2, near]) + np.where(roll > 0.72, 0.8, np.where(roll < -0.75, -0.5, 0))
    T.put(YY >= top, WATER, whole(s, 2))


def glints(T, marks, p):
    """Small clear ripples that catch the sun: hand-laid (column, row, length), each swelling and dimming once a loop, one after another."""
    for i, (x, y, long) in enumerate(marks):
        up = 5.9 + 0.9 * math.sin(2 * math.pi * (p / BEATS + 0.37 * i))
        for q in range(x, x + long):
            if 0 <= q < N and 0 <= y < N and T.names[T.name[y, q]] == WATER:
                T.dot(q, y, WATER, whole(up - 0.8 * (q in (x, x + long - 1)), 2))


# ---- the hill and its houses

def hill(T, crest, shore):
    """The hill: crest, hand-laid (column, row) points; a dark wooded body, its tone in broad patches, down to the row above `shore`."""
    xs, ys = zip(*crest)
    top = np.round(np.interp(XX, xs, ys, left=99, right=99))
    on = (YY >= top) & (YY < shore)
    s = 2.4 + 1.5 * (vn(XX, YY * 1.5, 5.0, 11) - 0.5)
    T.put(on, 'me_spruce', whole(s, 2))
    return on


def faces(T, rocks, on):
    """Bare granite: hand-laid flat faces (corners, step), each with a lit upper edge, kept on the hill."""
    for pts, step in rocks:
        m = poly(pts) & on
        T.put(m, 'me_granite', step)
        edge = m & ~np.roll(m, 1, 0)
        T.put(edge, 'me_granite', min(9, step + 1.6))


def cracks(T, marks):
    for x, y, long, lean in marks:
        for j in range(long):
            c, r = int(math.floor(x + lean * j + 0.5)), y + j
            if 0 <= c < N and 0 <= r < N and T.names[T.name[r, c]] == 'me_granite':
                T.dot(c, r, 'me_granite', 2.4)


TREES = {          # hand-drawn spruces: a lit side, b body, c shade; boughs out of step on the two sides
    'a': ['..b...', '..bc..', '.abc..', '.abbc.', 'aabbc.', '.abbcc', 'aabbcc'],
    'b': ['..b..', '.ab..', '.abc.', '.abcc', 'aabc.', 'aabcc', 'abbcc'],
    'c': ['.b..', '.bc.', 'abc.', 'abcc', 'abbc'],
}


def tree(T, kind, x, foot, light=0.0):
    """A small spruce on the hill, its sunny side to the left."""
    T.sprite(TREES[kind], x, foot, dict(a=('me_spruce', 5.6), b=('me_spruce', 3.6), c=('me_spruce', 1.4)), light=light)


# houses: R roof, r its lit edge, w wall in the sun, v wall turned away, g window, d door, c chimney, s stone foot
HOUSES = {
    'ell': ['..r........', '.rwrRRRRRR.', 'rwwwrRRRRRR', 'wwwwwRRRRRR', 'wgwwwvvvvvv', 'wgwwwvgvvvv', 'wwwwwvgvdvv', 'wwwwwvvvdvv'],
    'long': ['......c...', '.rrrrrcrr.', 'RRRRRRRRRR', 'RRRRRRRRRR', 'wwwwwwwwwv', 'wgwwdwgwgv', 'wgwwdwgwgv', 'wwwwdwwwwv'],
    'tall': ['..r...', '.rwrR.', 'rwwwrR', 'wwgwwv', 'wwgwwv', 'wwwwwv', 'dwwgwv', 'dwwgwv'],
    'small': ['.rrrrr.', 'RRRRRRR', 'wwwwwwv', 'wgwwdwv', 'wwwwdwv'],
    'gable': ['..r..', '.rwr.', 'rwwwr', 'wgwww', 'wgwdw', 'wwwdw'],
    'ell2': ['.r......', 'rwrRRRR.', 'wwwRRRRR', 'wgwvvvvv', 'wgwvgvdv', 'wwwvvvdv'],
    'shed': ['rrrr.', 'RRRRR', 'wwwwv', 'wdwwv'],
}
ROOFS = {'slate': (('me_berry', 1.0), ('me_berry', 2.6)), 'grey': (('me_shingle', 3.2), ('me_shingle', 5.2)), 'dark': (('me_ledge', 2.0), ('me_ledge', 4.4))}


def house(T, kind, x, foot, roof='slate', door=('me_red', 4.6), flip=False, wall='me_white'):
    """A plain gabled house, level, its lowest row on `foot`, with a short hard noon shadow on the ground to its right."""
    rows = HOUSES[kind]
    R, r = ROOFS[roof]
    lit, dim = (8.0, 4.6) if wall == 'me_white' else (6.4, 3.4)
    ink = dict(R=R, r=r, w=(wall, lit), v=(wall, dim), g=('me_lake', 3.0), d=door, c=('me_red', 2.6))
    if flip:
        ink.update(w=(wall, dim + 1), v=(wall, lit))
    wide = len(rows[0])
    for q in range(0, wide + 1):
        T.dot(x + q, foot + 1, 'me_granite' if q < wide * 0.45 else 'me_spruce', 4.4 if q < wide * 0.45 else 0.8)
    T.sprite(rows, x, foot, ink, flip=flip)


# ---- the fleet

# lobster boats in three sizes, every bow to the left: h the pale rail, H hull in the sun, K hull turned under, B bottom paint, R roof, S its underside, w wheelhouse, v its shade, g glass, d the open back, m aerial, o gear on deck
BOATS = {
    'near': ['........m.........',
             '........m.........',
             '.....RRRRRRRRR....',
             '......SSSSSSS.....',
             '......gwggwdd.....',
             'hh....gwggwdd..oo.',
             'HHhhhwwwwwwdd..oo.',
             'HHHHhhhhhhhhhhhhhh',
             '.HHHHHHHHHHHHHHHHH',
             '..HHHHHHHHHHHHHHHH',
             '..KKKKKKKKKKKKKKKK',
             '...BBBBBBBBBBBBBB.'],
    'mid': ['.....m......',
            '...RRRRRR...',
            '....ggwgd...',
            'h...ggwwd...',
            'hhhwwwwwd...',
            'HHhhhhhhhhhh',
            '.HHHHHHHHHHH',
            '.KKKKKKKKKKK',
            '..BBBBBBBBB.'],
    'far': ['..RRR..', 'h.gwd..', 'hhwwd..', 'HHhhhhh', '.HHHHHH', '.BBBBB.'],
}
# their colours in the water: (rows below the waterline, first column, length, letter), hand-laid, more water toward us
MIRROR = {
    'near': [(1, 2, 15, '0'), (2, 3, 6, 'H'), (2, 11, 4, 'H'), (3, 5, 5, 'w'), (3, 12, 4, 'H'), (4, 3, 3, 'H'), (4, 9, 4, 'H'), (5, 6, 4, 'w'), (6, 9, 3, 'H')],
    'mid': [(1, 2, 8, '0'), (2, 2, 4, 'H'), (2, 7, 3, 'H'), (3, 4, 4, 'w')],
    'far': [(1, 1, 5, '0'), (2, 2, 3, 'H')],
}
PAINT = {          # hull in the sun, hull turned under, bottom paint, roof
    'white': (('me_white', 7.6), ('me_white', 5.2), ('me_red', 3.0), ('me_berry', 6.4)),
    'green': (('me_lily', 3.8), ('me_lily', 2.0), ('me_red', 3.0), ('me_white', 8.6)),
    'red': (('me_red', 4.6), ('me_red', 2.8), ('me_berry', 0.8), ('me_white', 8.8)),
    'blue': (('me_berry', 7.2), ('me_berry', 5.2), ('me_red', 2.6), ('me_white', 8.8)),
    'butter': (('me_oilskin', 8.0), ('me_oilskin', 6.2), ('me_teal', 2.0), ('me_white', 8.8)),
}


def boat(T, kind, x, wl, paint, aerial=True):
    """A moored lobster boat in one of three sizes, the lowest row of its bottom paint on the waterline row wl."""
    H, K, B, R = PAINT[paint]
    ink = dict(H=H, K=K, B=B, R=R, S=('me_berry', 2.0), h=('me_white', 9.2), w=('me_white', 7.4), v=('me_white', 5.0), g=('me_lake', 4.0), d=('me_berry', 0.6), m=('me_gull', 8.0), o=('me_oilskin', 5.0))
    if paint == 'white':
        ink.pop('o')                                          # nothing on the deck nearest the next boat's buoy
    if not aerial:
        ink.pop('m')
    T.sprite(BOATS[kind], x, wl, ink)


def boat_mirror(T, kind, x, wl, paint, p):
    H = PAINT[paint][0]
    for dy, a, long, ch in MIRROR[kind]:
        off = int(round(1.1 * math.sin(2 * math.pi * p / BEATS + 1.7 * (dy // 2)))) if dy > 1 else 0
        for q in range(x + a + off, x + a + off + long):
            y = wl + dy
            if 0 <= q < N and 0 <= y < N and T.names[T.name[y, q]] == WATER:
                if ch == '0':
                    T.dot(q, y, WATER, 0.8)
                elif ch == 'w':
                    T.dot(q, y, WATER, 7.0)
                else:
                    T.dot(q, y, H[0], H[1] - 1.8)


def mooring(T, kind, x, wl, bow, color):
    """The mooring buoy, which stays where it is, and the line from it up to the bow."""
    big = kind == 'near'
    if kind != 'far':
        line(T, x + 1, wl - 1, bow, wl - (5 if big else 3), WATER, 7.6)
    for a, b, s in (((0, 0, 4.6), (1, 0, 3.6), (0, -1, 6.4), (1, -1, 5.0)) if big else ((0, 0, 4.6), (1, 0, 5.6)) if kind == 'mid' else ((0, 0, 5.0),)):
        T.dot(x + a, wl + b, color, s)


# ---- the skiff

# one rower with their back to the way they go (right): h hair, s skin, v life jacket, w sleeve, G gunwale, r hull, k its waterline
SKIFF = ['...hh.....', '...sh.....', '..wvv.....', '..wvv.....', 'GGGGGGGGGG', '.rrrrrrrr.', '..kkkkkk..']
SKIFF_INK = dict(h=('me_moose', 1.6), s=('me_skin', 7.0), v=('me_red', 4.8), w=('me_white', 8.0), G=('me_white', 9.0), r=('me_wood', 6.6), k=('me_wood', 3.0))


def skiff(T, x, wl, p):
    for q in range(1, 9):
        if 0 <= x + q < N:
            T.dot(x + q, wl + 1, WATER, 1.0)
    T.sprite(SKIFF, x, wl, SKIFF_INK)
    dx = (-2, 0, 2, 0)[p % 4]                                  # the blade's reach, pulled through and swung back
    up = p % 4 == 3
    line(T, x + 3, wl - 3, x + 3 + dx, wl + (0 if up else 1), 'me_wood', 7.0)
    if not up:
        T.dot(x + 3 + dx, wl + 1, WATER, 8.4)


# ---- the wharf

TRAP = ['ttttttt', 'yyyyyyy', 'kmkmkmk', 'mkmkmkm', 'ooooooo']
YELLOW = dict(t=('me_oilskin', 6.2), y=('me_oilskin', 8.6), o=('me_oilskin', 7.0), m=('me_weed', 5.6), k=('me_spruce', 2.0))
GREEN = dict(t=('me_lily', 5.0), y=('me_lily', 7.6), o=('me_lily', 6.0), m=('me_lily', 4.4), k=('me_spruce', 1.0))


def trap(T, x, foot, ink):
    """A wire trap, 7 x 5 px, its lowest row on `foot`."""
    T.sprite(TRAP, x, foot, ink)


# someone in a cap, a blue sweatshirt, orange bibs and dark boots, 12 px tall, facing right: c cap, k its peak, h hair, s skin, b sweatshirt, u its shade, o bibs, q their shade, f boots
PERSON = {
    'hold': ['..ccc...', '..ccckk.', '..hsss..', '...ss...', '.bbob...', 'bbboobs.', 'bbbbbbss', '.uooo...', '.oooo...', '.oo.qo..', '.oo.qq..', '.ff.ff..'],
    'lower': ['........', '...ccc..', '...ccckk', '...hsss.', '..bbss..', '.bbbb...', '.bbbbb..', '.uoobbss', '.oooo...', '.oo.qo..', '.oo.qq..', '.ff.ff..'],
    'down': ['........', '........', '....ccc.', '....ccck', '...bhss.', '..bbbss.', '.bbbbb..', '.uoobb..', '.oooo.bb', '.oo.qo.s', '.oo.qq..', '.ff.ff..'],
    'stand': ['..ccc...', 'kkccc...', '.sssh...', '..ss....', '..bbbb..', '.bbobbb.', '.bboobb.', '.sooobs.', '..oooo..', '..oo.qo.', '..oo.qq.', '..ff.ff.'],
}
PERSON_INK = dict(c=('me_white', 8.6), k=('me_white', 5.6), h=('me_moose', 2.0), s=('me_skin', 7.0), b=('me_berry', 5.0), u=('me_berry', 3.0), o=('me_oilskin', 4.8), q=('me_oilskin', 3.4), f=('me_lake', 1.0))

GULL = {'left': ['.WW...', 'yWW...', '.WWgg.', '..WWgK', '..l...'], 'right': ['.WW...', '.WWy..', '.WWgg.', '..WWgK', '..l...']}
GULL_INK = dict(W=('me_gull', 9.8), g=('me_gull', 6.4), K=('me_gull', 0.8), y=('me_oilskin', 6.0), l=('me_skin', 6.8))


def wharf(T, x0, deck, p):
    """The wharf's corner: a level deck on one row from column x0 to the panel's edge, a beam under it, and posts that stand in the water."""
    T.put((XX >= x0 + np.round(1.5 * vn(0 * XX, YY / 2.0, 1.0, 4) - 0.6)) & (YY > deck + 2), WATER, whole(np.where(vn(XX / 3.0, YY * 1.3, 1.0, 9) > 0.62, 1.8, 0.8), 1))
    for x in range(x0, N):
        T.dot(x, deck, 'me_wood', 6.4 if (x - x0) % 5 == 4 else 8.2)
        T.dot(x, deck + 1, 'me_wood', 4.2)
        T.dot(x, deck + 2, 'me_wood', 1.4)
    foot = min(62, deck + 10)
    for i, x in enumerate(range(x0 + 1, N, 7)):
        for y in range(deck + 3, foot + 1):
            wet = y > foot - 4
            T.dot(x, y, 'me_weed' if wet else 'me_wood', 3.0 if wet else 5.4)
            T.dot(x + 1, y, 'me_weed' if wet else 'me_wood', 1.4 if wet else 3.0)
        for q in range(-1, 3):
            T.dot(x + q, foot + 1, WATER, 5.4 if (q + i) % 4 else 2.0)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.75), (10, 3.0), (20, 5.0), (25, 6.5)], top=24, shore=27, cloud=(2, 12),
        crest=[(7, 27), (9, 24), (12, 22), (14, 18), (18, 16), (21, 12), (25, 10), (28, 6), (33, 4), (39, 3), (45, 4), (49, 7), (55, 8), (63, 11)],
        rocks=[([(8, 27), (10, 23), (13, 22), (17, 24), (18, 27)], 6.2), ([(14, 20), (18, 16), (23, 16), (22, 22), (15, 22)], 5.4), ([(28, 8), (32, 4), (41, 3), (44, 5), (45, 9), (36, 11), (29, 12)], 6.4), ([(28, 12), (36, 10), (38, 14), (33, 15)], 4.4),
               ([(47, 8), (52, 7), (58, 9), (60, 13), (52, 15)], 5.8), ([(24, 27), (25, 24), (32, 24), (34, 27)], 5.6), ([(52, 27), (53, 24), (58, 24), (61, 27)], 5.0), ([(22, 20), (35, 17), (37, 21), (25, 22)], 4.8), ([(44, 20), (50, 18), (53, 22), (45, 23)], 5.4)],
        cracks=[(12, 23, 4, 0.4), (17, 17, 5, -0.4), (33, 4, 6, 0.5), (41, 4, 4, -0.5), (54, 8, 6, 0.4), (47, 20, 3, 0.5)],
        trees=[('b', 23, 12), ('a', 45, 8), ('c', 25, 10), ('c', 49, 8), ('b', 59, 13), ('a', 10, 21), ('c', 47, 16), ('b', 59, 20), ('c', 33, 17), ('c', 22, 18), ('a', 39, 26), ('c', 19, 26), ('c', 43, 11)],
        houses=[('small', 36, 7, 'grey', ('me_teal', 4.4), False), ('gable', 29, 12, 'slate', ('me_red', 4.6), False), ('small', 52, 13, 'slate', ('me_red', 4.6), True),
                ('ell2', 15, 18, 'dark', ('me_teal', 4.4), False), ('ell2', 38, 16, 'slate', ('me_oilskin', 7.0), True), ('gable', 52, 19, 'grey', ('me_red', 4.6), False), ('small', 25, 18, 'grey', ('me_berry', 4.0), False),
                ('ell', 9, 25, 'grey', ('me_red', 4.6), False), ('tall', 23, 24, 'slate', ('me_teal', 4.4), False), ('long', 30, 24, 'dark', ('me_red', 4.6), False), ('ell', 44, 25, 'slate', ('me_teal', 4.4), True), ('gable', 58, 25, 'grey', ('me_oilskin', 7.0), False)],
        boats=[('far', 18, 34, 'blue'), ('far', 44, 33, 'red'), ('far', 56, 34, 'white'), ('mid', 4, 42, 'butter'), ('mid', 31, 41, 'green'), ('near', 20, 53, 'red'), ('near', 3, 61, 'white')],
        wharf=(41, 53), skiff=51),
    False: dict(
        sky=[(0, 2.5), (14, 3.0), (24, 4.0), (32, 5.25), (40, 6.5)], top=38, shore=41, cloud=(-3, 31),
        crest=[(5, 41), (7, 38), (11, 36), (14, 33), (19, 31), (23, 28), (28, 27), (33, 25), (42, 25), (47, 26), (52, 28), (63, 29)],
        rocks=[([(6, 41), (8, 37), (12, 37), (15, 41)], 6.2), ([(13, 35), (16, 32), (20, 32), (18, 36)], 5.4), ([(28, 29), (33, 25), (40, 25), (41, 28), (35, 31)], 6.4), ([(47, 30), (52, 28), (56, 30), (50, 33)], 5.8), ([(30, 41), (32, 38), (38, 38), (40, 41)], 5.4)],
        cracks=[(10, 37, 4, 0.4), (35, 26, 4, 0.5), (52, 29, 3, 0.5)],
        trees=[('c', 22, 31), ('c', 26, 30), ('c', 45, 30), ('c', 59, 33), ('c', 18, 39), ('c', 40, 40), ('c', 34, 35), ('c', 54, 35)],
        houses=[('shed', 37, 30, 'grey', ('me_teal', 4.4), False), ('shed', 50, 32, 'slate', ('me_red', 4.6), True), ('shed', 29, 32, 'slate', ('me_red', 4.6), False),
                ('small', 18, 34, 'dark', ('me_teal', 4.4), False), ('ell2', 40, 34, 'slate', ('me_oilskin', 7.0), True), ('gable', 57, 34, 'grey', ('me_red', 4.6), False),
                ('ell2', 10, 39, 'grey', ('me_red', 4.6), False), ('gable', 22, 39, 'slate', ('me_teal', 4.4), False), ('small', 30, 39, 'dark', ('me_red', 4.6), False), ('ell2', 46, 39, 'slate', ('me_teal', 4.4), True), ('small', 57, 39, 'grey', ('me_oilskin', 7.0), False)],
        boats=[('far', 18, 47, 'white'), ('far', 56, 46, 'blue'), ('mid', 4, 49, 'butter'), ('mid', 28, 48, 'green'), ('near', 12, 60, 'red')],
        wharf=(41, 57), skiff=57),
}
GLINTS = {True: [(1, 36, 3), (20, 38, 4), (40, 37, 3), (44, 41, 4), (55, 38, 4), (15, 46, 4), (40, 46, 3), (22, 59, 4), (34, 61, 4), (2, 47, 3), (58, 34, 3)], False: [(1, 44, 3), (30, 45, 3), (50, 46, 4), (17, 52, 4), (38, 52, 3), (58, 43, 3)]}


def swing(kind, p):
    """Whole columns the tide swings a boat about its mooring at pose p: the near ones most, the middle ones a little later, the far ones hardly at all."""
    reach, late = {'near': (1.35, 0), 'mid': (0.95, 2), 'far': (0.62, 4)}[kind]
    return int(round(reach * math.sin(2 * math.pi * (p - late) / BEATS)))


def person_at(p):
    """The person's pose and the place of the trap in hand: (columns right, rows up from the deck)."""
    if p <= 5 or p >= 28:
        return 'hold', (6, 5)
    if p in (6, 7, 26, 27):
        return 'lower', (7, 3)
    if p in (8, 9, 10, 24, 25):
        return 'down', (8, 0)
    return 'stand', (8, 0)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    cloud(T, *P['cloud'])
    sea(T, P['top'], p)
    for x in range(0, 13):                                    # the next island out, low and blue
        for j in range(int(np.interp(x, [0, 5, 12], [3, 2, 1]))):
            T.dot(x, P['top'] - 1 - j, 'me_morning', 0.8)
    S = Tones()
    on = hill(S, P['crest'], P['shore'])
    faces(S, P['rocks'], on)
    cracks(S, P['cracks'])
    for t in P['trees']:
        tree(S, *t)
    for h in P['houses']:
        house(S, *h)
    for x in range(P['crest'][0][0] + 1, N):                   # the granite shore under the lowest houses, with patches of weed at its foot
        for j in range(2 if vn(x / 5.0, 3.0, 1.0, 31) > 0.3 else 1):
            y = P['shore'] - 1 - j
            if S.names[S.name[y, x]] in ('me_spruce', 'me_granite'):
                weed = j == 0 and vn(x / 3.6, 1.0, 1.0, 8) > 0.52
                S.dot(x, y, 'me_weed' if weed else 'me_granite', 2.0 if weed else (4.2 if j == 0 else 6.6) - (2.2 if _hash(float((x + j) // 2), float(j), 5) < 0.2 else 0))
    over(T, S)
    for x in range(int(P['crest'][0][0]), N):                 # the hill's dark foot in the water, broken, and a little of the white above it
        for j in range(3):
            if vn(x / 3.4, j * 1.9, 1.0, 21) > 0.24 + 0.2 * j:
                T.dot(x, P['shore'] + j, WATER, 1.6 + 0.6 * j)
    glints(T, GLINTS[art], p)
    for kind, x, wl, paint in P['boats']:
        boat_mirror(T, kind, x + swing(kind, p), wl, paint, p)
    for i, (kind, x, wl, paint) in enumerate(P['boats']):
        if kind == 'near' and paint == 'red':
            t = p - 7
            if 2 <= t and -8 + 2 * t <= x + 2:                                  # in from the left, past the near boat and in behind the red one
                skiff(T, -8 + 2 * t, P['skiff'], p)
        b = x + swing(kind, p)
        if art or kind != 'far':
            mooring(T, kind, x - 3 if kind == 'near' else x - (3 if kind == 'mid' else 2), wl, b, ('me_oilskin', 'me_red')[i % 2])
        boat(T, kind, b, wl, paint, art and (kind, paint) != ('near', 'red'))          # the green boat's buoy floats just over the red one's roof
    x0, deck = P['wharf']
    wharf(T, x0, deck, p)
    trap(T, x0 + 19, deck - 1, GREEN)
    trap(T, x0 + 20, deck - 6, GREEN)
    if art:
        trap(T, x0 + 19, deck - 11, YELLOW)
    T.sprite(['.yyy.', 'ykkky', 'zyyyz'], x0 + 2, deck - 1, dict(y=('me_wood', 7.4), z=('me_wood', 4.6), k=('me_wood', 1.4)))            # a coil of rope, and buoys hung under the deck's edge
    for x, c in ((x0 + 4, 'me_oilskin'), (x0 + 6, 'me_lily'), (x0 + 11, 'me_red')):
        T.sprite(['aa', 'ww', 'ab'], x, deck + (4 if x != x0 + 6 else 5), dict(a=(c, 5.6), b=(c, 4.0), w=('me_white', 8.0)))
    pose, (a, up) = person_at(p)
    trap(T, x0 + 6 + a, deck - 1 - up, YELLOW)
    T.sprite(PERSON[pose], x0 + 6, deck - 1, PERSON_INK)
    for y in range(deck - 3, deck):                           # the gull's post stands at the deck's corner
        T.dot(x0, y, 'me_wood', 6.6)
        T.dot(x0 + 1, y, 'me_wood', 3.6)
    T.sprite(GULL['right' if 14 <= p <= 19 else 'left'], x0 - 1, deck - 4, GULL_INK)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    skies = {'noon': [(y, pk.shade('me_morning', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
