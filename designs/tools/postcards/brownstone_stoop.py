"""brownstone-stoop: neighbours on the steps of a New York brownstone on a June afternoon.

The picture. A tall stoop seen from the pavement a little to its left, so that its flight climbs away up and to the left between two broad stone rails, lit treads over shaded risers, to a panelled
door in deep teal under a heavy lintel on brackets. The houses on both sides go on in quieter tones, mauve and dark brick. A street tree stands at the left edge and its leaves close the top; the
June sun falls through them in big soft patches on the chocolate and rose stone and the lilac pavement.

Something alive. Two neighbours sit apart on the steps talking, one with a cup; a child crouches on the pavement with a piece of chalk, by a sun, a wavy line and a flower; a black and white cat sits
on the far post with its tail hanging down. Window boxes of geraniums and petunias, a black iron railing.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: everyone at rest, the drawings complete. The child goes over one worn ray of the chalk sun, which turns fresh and
bright, and sits back; a breath of wind passes through the tree from left to right and the patches of light lean with it and come back; the cat looks down and swings its tail; one neighbour lifts
her cup, the other laughs, then she does. The fresh ray settles to its worn tone, and the loop ends as it began.

The face. The same street from a few steps further back: the tree's leaves close into one dark, even green behind the clock, the lintel just below the date. Text: the series' light pair on
ny_leaf at 1.5 or less. Nothing at x 10-54 above row 28 changes.

Helpers: stoop (steps and rails from a few hand-laid numbers), sunlight and sway (patches of light that lean in the wind), window, flower_box, railing, canopy.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'brownstone-stoop'
FRAMES, SPEED = 48, 200
META = {"title": "Brownstone Stoop", "category": "creative",
        "description": "A June afternoon on a brownstone stoop: two neighbours talking on the steps, a child's chalk drawings on the pavement, "
                       "a cat on the post. #newyork #brooklyn #pixelart"}
# the series' dusk and shade pair, light on dark: the clock stands on the shaded underside of the street tree
TEXT = ('#CFF7E4', '#FFCB86')

# the series' ramps (from brooklyn_bridge_dawn.py) and this design's own: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # brownstone: plum shade (0-2), chocolate (3-4), brownstone (5-6), rosy tan (7-8), sunlit edge (9-10)
    'ny_brownstone': pk.make_ramp(['#2A1638', '#542840', '#844040', '#B4644C', '#E29C6C', '#FFDCA0']),
    # red brick: wine shade (0-2), brick (3-4), red brick (5-6), coral (7-8), sunlit edge (9-10)
    'ny_brick': pk.make_ramp(['#34143E', '#6C2444', '#A83C40', '#D86448', '#F49C68', '#FFDCA2']),
    # pale stone and granite: violet shade (0-2), mauve (3-4), rose stone (5-6), honey (7-8), sunlit cream (9-10)
    'ny_stone': pk.make_ramp(['#3A2C64', '#64487E', '#9A688A', '#D0927E', '#F6C07C', '#FFECB4']),
    # new leaf, street trees in June: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'ny_leaf': pk.make_ramp(['#0E3A4C', '#146450', '#2C9048', '#6CBC44', '#BCDC54', '#F8F2A0']),
    # fern and moss: deep teal (0-1), moss shade (2-3), moss (4-5), bright fern (6-8), wet light (9-10)
    'ny_fern': pk.make_ramp(['#0C2C40', '#185044', '#36803C', '#78B03C', '#C4DC5C', '#F6F6AC']),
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
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # pink and red flowers (geranium, rose): wine (0-2), crimson (3-4), geranium (5-6), pink (7-8), blush (9-10)
    'ny_geranium': pk.make_ramp(['#5C1448', '#A81C50', '#E83860', '#FF7488', '#FFB4B8', '#FFE8E0']),
    # violet flowers (lilac, petunia): deep violet (0-2), violet (3-5), lilac (6-7), pale (8-10)
    'ny_petunia': pk.make_ramp(['#3C2480', '#6C40B0', '#9C6CD4', '#C89CE8', '#E8C8F4', '#FFF0FA']),
    # yellow flowers (marigold, sunflower): russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
    # bluestone pavement: violet shade (0-2), lilac-blue (3-5), rose (6-7), peach and cream in the sun (8-10)
    'ny_stoop_walk': pk.make_ramp(['#2C2A5C', '#4C4C86', '#7874A8', '#B096B8', '#ECC4AC', '#FFE8BC']),
    # skin: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ny_stoop_skin': pk.make_ramp(['#301828', '#643430', '#98583C', '#CC8858', '#F2BC8C', '#FFE4C0']),
})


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
            im[on] = colours(name, whole(s, 2))[on]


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


# ---- what is alive, by hand. In PEOPLE each letter has its ramp and step in the figure's own legend.
# h hair, s skin, S skin in the sun, c top, C top lit, d top in shade, t trousers, T lit, q in shade, f shoes, u cup, k chalk

# the neighbour on the higher step, turned to the left toward the other, cup on the knee; lifting it; laughing with her head back
HIGH = {'talk': ['..hhh..',
                 '.hhhhh.',
                 '.Ssshh.',
                 '.Ssshh.',
                 '..Ccc..',
                 '.CCcccd',
                 '.Cscccd',
                 'uusTtcd',
                 '.TTtTtt',
                 '.Tt.Ttq',
                 '.ff.ff.'],
        'lift': ['..hhh..',
                 '.hhhhh.',
                 '.Ssshh.',
                 'uuSshh.',
                 '.sCcc..',
                 '.sCcccd',
                 '.CCcccd',
                 '..TTtcd',
                 '.TTtTtt',
                 '.Tt.Ttq',
                 '.ff.ff.']}
HIGH['laugh'] = ['...hhh.', '..Sshhh', '..Ssshh', '..Ssshh'] + HIGH['talk'][4:]
# the neighbour on the lower step, turned to the right and up; laughing with a hand on the knee
LOW = {'talk': ['..hhh..',
                '.hhhhh.',
                '.hhsss.',
                '.hhsss.',
                '..cCC..',
                '.ccCCC.',
                '.dcCCcs',
                '.dcTTts',
                '.ttTtTT',
                '.qt.tT.',
                '.ff.ff.']}
LOW['laugh'] = ['.hhh...', 'hhhss..', 'hhsss..', 'hhsss..'] + LOW['talk'][4:6] + ['.dcCCC.', '.dcTsss'] + LOW['talk'][8:]
# the child, crouching, chalk in hand: at the sun's loose ray, in two poses, and sat back on the heels
CHILD = {'near': ['...hhhh...',
                  '..hhhhhh..',
                  '.hhhhsss..',
                  '.h.hhss...',
                  '..CCCc....',
                  '.CCCCcss..',
                  '.cCTTT.ss.',
                  '.cTTTtT.sk',
                  '.ffTt.ff..'],
         'back': ['..hhhh....',
                  '.hhhhhh...',
                  'hhhhsss...',
                  'h.hhss....',
                  '..CCCc....',
                  '.CCCCcs...',
                  '.cCTTTsk..',
                  '.cTTTtT...',
                  '.ffTt.ff..']}
CHILD['far'] = CHILD['near'][:6] + ['.cCTTT.sss', '.cTTTtT..k', '.ffTt.ff..']
# the cat on the post: k coat, K its lit edge, w bib, e eyes; the tail hangs down the post and is drawn apart
CAT = {'sit': ['.k...k..',
               '.kkkkk..',
               '.kekek..',
               '..kkkk..',
               '..wwkkK.',
               '..kwkkkK',
               '..kkkkkK',
               '..kwkwkk'],
       'down': ['........',
                '.k...k..',
                '.kkkkk..',
                '.kkkkk..',
                '.kekekK.',
                '..kkkkkK',
                '..wwkkkK',
                '..kwkwkk']}
# the hanging tail, (column, row) from where it leaves the post's top: still, swung to the left, to the right
TAIL = [[(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (-1, 6), (-2, 5)],
        [(0, 0), (0, 1), (0, 2), (-1, 3), (-1, 4), (-2, 5), (-3, 5), (-4, 4)],
        [(0, 0), (0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (0, 6), (-1, 6)]]

INK_HIGH = dict(h=('ny_iron', 0.8), s=('ny_stoop_skin', 5.6), S=('ny_stoop_skin', 7.4), c=('ny_marigold', 6.4), C=('ny_marigold', 8.0), d=('ny_marigold', 3.6),
                t=('ny_steel', 3.0), T=('ny_steel', 4.6), q=('ny_steel', 1.4), f=('ny_white', 8.4), u=('ny_white', 9.0))
INK_LOW = dict(h=('ny_wood', 1.0), s=('ny_stoop_skin', 8.2), c=('ny_steel', 6.4), C=('ny_steel', 7.4), d=('ny_steel', 4.8),
               t=('ny_petunia', 2.0), T=('ny_petunia', 3.4), q=('ny_petunia', 1.0), f=('ny_geranium', 4.4))
INK_CHILD = dict(h=('ny_wood', 1.4), s=('ny_stoop_skin', 6.4), c=('ny_geranium', 4.2), C=('ny_geranium', 6.0),
                 t=('ny_copper', 2.8), T=('ny_copper', 5.0), f=('ny_white', 8.4), k=('ny_marigold', 9.4))
INK_CAT = dict(k=('ny_iron', 0.8), K=('ny_iron', 3.6), w=('ny_white', 8.0), e=('ny_fern', 6.2))

# chalk on the pavement: y yellow, p pink, b pale blue, g pale green, f the loose ray the child goes over
SUN = ['f...y....',
       '.f.....y.',
       '...yyy...',
       'y.y...y..',
       '..y...y.y',
       '...yyy...',
       '.y..y..y.']
FLOWER = ['.pp...',
          '.p.ppp',
          'pyy..p',
          'p.yypp',
          '.pp.p.',
          '..gpp.',
          '..g...',
          '.gg...']
WAVE = ['...bbbb........bbbb......',
        '.bb....bb....bb....bb....',
        'b........bbbb........bbbb']
CHALK = dict(y=('ny_marigold', 8.4), p=('ny_geranium', 8.0), b=('ny_steel', 8.0), g=('ny_fern', 8.0))

# ---- the picture

# rows and columns, by hand. steps: (how many, row of the lowest tread, rows a step, its left and right end, the same at the landing)
PLAN = {
    True: dict(steps=(8, 54, 3, 27, 51, 20, 38), rail=5, newel=43, ground=57, back=45,
               door=(24, 34, 16, 29), lintel=(17, 41, 7), windows=((45, 53, 9, 24), (58, 66, 9, 24)), next=16, last=56, nwin=(7, 13, 11, 24),
               high=(39, 45), low=(29, 51), child=(4, 56), cat=(51, 42), sun=(12, 63), flower=(58, 63), wave=(27, 62),
               patches=[(33, 12, 14, 4), (48, 30, 8, 4), (47, 44, 10, 11), (19, 36, 7, 9), (59, 21, 4, 7), (10, 29, 4, 5), (36, 56, 10, 6), (62, 53, 6, 4), (9, 49, 7, 2.5)]),
    False: dict(steps=(6, 57, 3, 27, 50, 22, 38), rail=5, newel=46, ground=60, back=50,
                door=(26, 35, 30, 38), lintel=(20, 41, 25), windows=((44, 50, 25, 34), (57, 64, 25, 34)), next=17, last=55, nwin=(8, 13, 27, 35),
                high=(38, 51), low=(29, 54), child=(4, 58), cat=(50, 45), sun=(12, 63), flower=(58, 63), wave=(27, 63),
                patches=[(45, 41, 7, 4), (46, 50, 10, 9), (20, 43, 7, 8), (60, 43, 4, 4), (10, 40, 5, 4), (35, 59, 10, 5), (62, 56, 6, 3), (9, 53, 7, 2.5)]),
}


def sway(p, x):
    """How far the leaves' light has moved at column x: one slow breath of wind a loop, passing from left to right."""
    return 2.6 * np.exp(-((p - 12 - x * 0.1) / 4.2) ** 2)


def sunlight(art, p):
    """Steps of light that fall through the leaves: big soft patches, each a little rough, with a half-lit edge."""
    best = np.full((N, N), 9.0)
    x0 = XX - sway(p, XX) * (art | (YY >= 29))
    for i, (x, y, rx, ry) in enumerate(PLAN[art]['patches']):
        u, v = (x0 - x - 0.35 * (YY - y)) / rx, (YY - y) / ry
        best = np.minimum(best, np.hypot(u, v) + 0.5 * (vn(x0, YY, 4.0, i) - 0.5))
    return np.where(best < 0.86, 2.0, np.where(best < 1.06, 1.0, 0.0))


def line(a, b, t):
    return a + (b - a) * t


def wall(T, x0, x1, top, foot, step, seed, ramp='ny_brownstone'):
    """A plain front in large faint blocks, courses out of step, no joints."""
    row = np.floor((YY - top) / 5)
    q = _hash(np.floor((XX + 5 * (row % 2)) / 10), row, seed)
    T.put((XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot), ramp, step + np.where(q > 0.72, 0.5, np.where(q < 0.2, -0.5, 0)))


def window(T, x0, x1, top, foot, dim=0.0):
    """A tall parlour window: a stone head and frame, dark glass with one slanting band of sky, a sill."""
    T.put((XX >= x0 - 1) & (XX <= x1 + 1) & (YY >= top - 3) & (YY < top), 'ny_brownstone', np.where(YY == top - 3, 7.4, 5.4) - dim)
    T.put((XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot), 'ny_wood', np.where(XX == x0, 7.4, 5.0) - dim)
    glass = (XX > x0) & (XX < x1) & (YY > top) & (YY < foot)
    d = XX - x0 + 0.5 * (YY - top)
    T.put(glass, 'ny_steel', np.where((d > 4) & (d < 7), 4.4, 2.4) - dim)
    T.put(glass & (YY == (top + foot) // 2), 'ny_wood', 5.0 - dim)


def flower_box(T, x0, x1, row, ramps, seed=0):
    """A window box: leaves first, then flower heads of two or three pixels in unlike places, a trailing stem or two."""
    T.put((XX >= x0) & (XX <= x1) & (YY >= row) & (YY <= row + 2), 'ny_copper', np.where(YY == row, 4.0, 2.0))
    for x in range(x0 - 1, x1 + 2):
        for y in range(row - 2 - (x * 5 + seed) % 2, row + 1 + (x * 3 + seed) % 4 // 3 * 2):
            T.dot(x, y, 'ny_leaf', 2.4 + 2.0 * ((x * 7 + y * 5) % 3 == 0))
    for i, x in enumerate(range(x0, x1 + 1, 3)):
        y = row - 2 - (i * 2 + seed) % 3 // 2
        r = ramps[i % len(ramps)]
        for dx, dy, s in ((0, 0, 6.6), (1, 0, 5.4), (0, -1, 7.6), (1, 1, 4.0)):
            T.dot(x + dx, y + dy, r, s)


def house(T, art):
    P = PLAN[art]
    top = 0
    wall(T, 0, P['next'] - 1, top, P['back'], 3.0, 4, 'ny_stone')
    wall(T, P['next'], N, top, P['back'], 4.2, 2)
    T.put((XX == P['next']) & (YY <= P['back']), 'ny_brownstone', 6.0)
    T.put((XX == P['next'] - 1) & (YY <= P['back']), 'ny_brownstone', 1.2)
    wall(T, P['last'], N, top, P['back'], 2.6, 6, 'ny_brick')
    T.put((XX == P['last'] - 1) & (YY <= P['back']), 'ny_brownstone', 1.6)
    x0, x1, y0, y1 = P['nwin']
    window(T, x0, x1, y0, y1, 1.4)
    for x0, x1, y0, y1 in P['windows']:
        window(T, x0, x1, y0, y1)
    # the doorway: stone posts, the lintel on its two brackets, the door in deep teal under a band of glass
    a, b, y0, y1 = P['door']
    T.put((XX >= a - 4) & (XX <= b + 4) & (YY >= y0 - 2) & (YY <= y1), 'ny_brownstone', np.where(XX < a - 2, 7.0, np.where(XX > b + 2, 3.4, np.where(XX < a, 1.6, 5.6))))
    T.put((XX >= a) & (XX <= b) & (YY >= y0 - 2) & (YY <= y1), 'ny_copper', 2.2)
    T.put((XX >= a + 1) & (XX <= b - 1) & (YY >= y0 - 2) & (YY <= y0 - 1), 'ny_steel', np.where(XX - YY + y0 < (a + b) // 2 + 2, 6.2, 4.6))
    tall = y0 + 1 + int((y1 - y0) * 0.55)
    mid = (a + b) // 2
    for u, v in ((a + 2, mid - 1), (mid + 1, b - 2)):
        T.put((XX >= u) & (XX <= v) & (YY > y0) & (YY <= tall), 'ny_copper', np.where(XX == u, 1.2, 3.4))
    T.put((XX >= a + 2) & (XX <= b - 2) & (YY > tall + 1) & (YY < y1 - 0), 'ny_copper', np.where(YY == tall + 2, 1.2, 3.4))
    T.dot(b - 1, tall + 1, 'ny_lamp', 7.6)
    u, v, y = P['lintel']
    deep = y0 - 2 - y
    T.put((XX >= u + 1) & (XX <= v - 1) & (YY >= y) & (YY < y0 - 2), 'ny_brownstone', 5.4)
    for j, (o, s) in enumerate(((0, 9.0), (0, 7.4), (1, 2.0))[:3 if deep > 2 else 2]):
        T.put((XX >= u + o) & (XX <= v - o) & (YY == y + j), 'ny_brownstone', s)
    for x in (u + 2, v - 4):
        for j in range(y + min(2, deep - 1), y0 + 2):
            for i, s in enumerate((8.2, 6.0, 2.2)):
                if not (j == y0 + 1 and i == 2):
                    T.dot(x + i, j, 'ny_brownstone', s)
    if deep > 4:
        for x in range(u + 7, v - 6, 3):
            T.dot(x, y + 4, 'ny_brownstone', 7.6)
            T.dot(x + 1, y + 5, 'ny_brownstone', 3.0)


def stoop(T, art):
    """The flight of steps between its two stone rails: treads in the sun, risers in warm shade, climbing away to the left."""
    P = PLAN[art]
    n, y0, h, l0, r0, l1, r1 = P['steps']
    yt, up, g, back = y0 - n * h, P['rail'], P['ground'], P['back']
    # the far rail: its inner face in the sun, its broad top
    T.put(poly([(r0 + .5, y0 + 2), (r0 + .5, y0 - up), (r1 + .5, yt - up), (r1 + .5, yt + 2)]), 'ny_brownstone', 5.0)
    T.put(poly([(r0 + .5, y0 - up), (r0 + 5.5, y0 - up), (r1 + 4.5, yt - up - 1), (r1 + .5, yt - up - 1)]), 'ny_brownstone', 7.6)
    for i in range(n, -1, -1):
        t = i / n
        a, b, y = round(line(l0, l1, t)), round(line(r0, r1, t)), y0 - i * h
        for j in range(h):
            T.put((XX >= a - 3) & (XX <= b) & (YY == y + j), 'ny_brownstone', (7.2, 3.4, 2.6)[j] if i < n or j == 0 else 3.4)
    # the near rail: its outer face turned to the light, and its broad top
    T.put(poly([(l0 - 4.5, g + .5), (l0 - 4.5, y0 - up), (l0 - 2, y0 - up), (l1 - 1, yt - up), (l1 - 3.5, yt - up), (l1 - 3.5, back + .5)]), 'ny_brownstone', 5.8)
    T.put(poly([(l0 - 4.5, y0 - up), (l0 + .5, y0 - up), (l1 + .5, yt - up - 1), (l1 - 3.5, yt - up - 1)]), 'ny_brownstone', 7.8)
    for x0, x1 in ((l0 - 6, l0), (r0, r0 + 6)):                    # the two posts
        y = P['newel']
        T.put((XX >= x0) & (XX <= x1) & (YY >= y) & (YY <= g), 'ny_brownstone', np.where(XX < x0 + 2, 6.8, 3.8))
        T.put((XX >= x0 + 3) & (XX <= x1 - 1) & (YY >= y + 4) & (YY <= g - 3), 'ny_brownstone', np.where(XX == x0 + 3, 2.4, 4.6))
        T.put((XX >= x0 - 1) & (XX <= x1 + 1) & (YY >= y) & (YY <= y + 1), 'ny_brownstone', np.where(YY == y, 7.8, 5.6))
        T.put((XX >= x0 - 1) & (XX <= x1 + 1) & (YY >= g - 1) & (YY <= g), 'ny_brownstone', np.where(XX < x0 + 2, 6.6, 3.0))


def railing(T, x0, x1, top, foot):
    """The iron railing before the next house: a rail with uprights under it, none standing above it."""
    T.put((XX >= x0) & (XX <= x1) & (YY == top), 'ny_iron', 2.4)
    T.put((XX >= x0) & (XX <= x1) & (YY >= foot + 1) & (YY <= foot + 2), 'ny_stone', np.where(YY == foot + 1, 6.4, 3.4))
    T.put((XX >= x0) & (XX <= x1) & (YY == foot), 'ny_iron', 1.6)
    for x in range(x0 + 1, x1 + 1, 3):
        T.put((XX == x) & (YY > top) & (YY < foot), 'ny_iron', 1.6)


# the leaves of the street tree in large ragged masses, by hand: (column, row, size), far ones first
LEAVES = {True: [(24, -2, 6), (40, -2, 6), (33, -3, 5), (17, 1, 6), (48, 0, 6), (55, 3, 6), (2, 3, 8), (62, 6, 7), (11, 5, 6), (63, 13, 4), (5, 11, 5), (22, 0, 4), (45, 3, 4), (32, 0, 5)],
          False: [(62, 24, 6), (2, 25, 6), (55, 23, 6), (9, 24, 5), (14, 25, 4), (49, 25, 4), (61, 13, 7), (3, 14, 7), (4, 3, 7), (60, 3, 7)]}
BARK = [3.4, 2.6, 1.4, 2.4, 1.0, 0.4, 0.4]


def canopy(T, art, p):
    """The street tree: its trunk down the left side, its leaves over the top of the picture, lit from above. On the face they close into one dark, even green behind the clock, a little lumpy, never over
    the dark pair's limit."""
    edge = np.round(np.interp(YY, [0, 20, 54, 63], [3, 3, 3, 5]) + 0.3 * (vn(0 * XX, YY, 5.0, 3) > 0.6))
    T.put(XX <= edge, 'ny_wood', np.array(BARK)[np.minimum(XX, 6).astype(int)] + 0.6 * (vn(XX * 3, YY, 4.0, 5) > 0.6))
    if not art:
        q = vn(XX, YY * 1.3, 6.0, 8)
        T.put(YY <= 24, 'ny_leaf', np.where(q > 0.6, 1.5, np.where(q < 0.3, 0.8, 1.1)))
    for i, (x, y, r) in enumerate(LEAVES[art]):
        u, v = (XX - x) / (1.3 * r), (YY - y) / r
        rough = vn(XX, YY, 1.7, i)
        on = np.hypot(u, v) + 0.7 * (rough - 0.5) < 0.95
        s = 3.4 - 1.2 * u - 2.4 * v + 3.0 * (vn(XX, YY, 1.6, 30 + i) - 0.5)
        if not art:
            clear = np.maximum(np.maximum(0, np.abs(XX - 31) - 17) * 0.3, np.maximum(0, YY - 25) * 1.0)
            s = np.minimum(s, 1.5 + clear)
            on &= ~((np.abs(XX - 31) < 17) & (YY < 25))
        gust = 1.2 * sway(p, XX) / 2.6 * (art | (np.abs(XX - 32) > 23) | (YY >= 28))
        T.put(on, 'ny_leaf', np.clip(whole(np.clip(s, 0.6, 7.6)) + whole(gust * (rough > 0.5), 2), 0.6, 8))
    if not art:                                            # the hem over the door: ragged tips either side of the lintel
        u, v, _ = PLAN[art]['lintel']
        for x in range(14, 50):
            for y in range(25, 25 + (1, 3, 2, 4, 2, 1, 3)[x % 7] * (x < u or x > v)):
                T.dot(x, y, 'ny_leaf', 1.5 if (x + y) % 3 else 2.6)
    T.put((YY < 2) & (T.name != T.index('ny_leaf')), 'ny_leaf', 2.0)
    for _ in range(2):                                     # no pinholes among the leaves
        leaf = np.pad(T.name == T.index('ny_leaf'), 1, mode='edge')
        near = leaf[:-2, 1:-1].astype(int) + leaf[2:, 1:-1] + leaf[1:-1, :-2] + leaf[1:-1, 2:]
        T.put((near >= 3) & ~leaf[1:-1, 1:-1] & (YY < 30) & ((YY < 14) | (not art)), 'ny_leaf', 2.0)


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, B = Tones(), Tones()
    house(A, art)
    A.put(YY > P['back'], 'ny_stoop_walk', 4.4)
    A.put(YY == P['back'] + 7, 'ny_stoop_walk', 3.6)
    A.put(YY == P['back'] + 1, 'ny_stoop_walk', 2.4)
    stoop(A, art)
    for i, (x0, x1, y0, y1) in enumerate(P['windows']):
        flower_box(B, x0, x1, y1 + 1, (('ny_geranium',), ('ny_petunia', 'ny_geranium'))[i], i)
    x0, x1, y0, y1 = P['nwin']
    flower_box(B, x0, x1, y1 + 1, ('ny_petunia',), 1)
    n, yb, h, l0, r0, l1, r1 = P['steps']
    railing(B, 5, P['next'] - 2, P['back'] - 11, P['back'] - 2)
    railing(B, r0 + 8, 64, P['back'] - 11, P['back'] - 2)
    _STILL[art] = A, B
    return _STILL[art]


def script(p):
    """What everyone does at pose p: (the child's pose, how fresh its stroke is 0 .. 1, the neighbours' poses, the cat's, the tail's). Quiet, then the child goes over a ray of the chalk sun and sits
    back; the neighbours laugh and one lifts her cup; the cat looks down and its tail swings. The fresh chalk settles to the tone of the rest before the loop ends."""
    child = 'near' if 4 <= p < 6 or 8 <= p < 10 else 'far' if 6 <= p < 8 or 10 <= p < 12 else 'back'
    fresh = np.clip((p - 5) / 5, 0, 1) * np.clip((29 - p) / 14, 0, 1)
    high = 'lift' if 14 <= p < 19 else 'laugh' if 20 <= p < 25 else 'talk'
    low = 'laugh' if 17 <= p < 24 else 'talk'
    cat = 'down' if 7 <= p < 16 else 'sit'
    tail = {8: 1, 9: 1, 12: 2, 13: 2, 16: 1, 17: 1, 26: 2, 27: 2}.get(p, 0)
    return child, fresh, high, low, cat, tail


def frame_at(p, art):
    P = PLAN[art]
    A, B = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im, sunlight(art, p), only=('ny_brownstone', 'ny_stoop_walk', 'ny_stone', 'ny_brick'))
    child, fresh, high, low, cat, tail = script(p)
    D = Tones()
    over(D, B)
    D.sprite(SUN, *P['sun'], dict(CHALK, f=('ny_marigold', 6.6 + 3.2 * fresh)))
    D.sprite(FLOWER, *P['flower'], CHALK)
    D.sprite(WAVE, *P['wave'], CHALK)
    D.sprite(HIGH[high], *P['high'], INK_HIGH)
    D.sprite(LOW[low], *P['low'], INK_LOW)
    D.sprite(CHILD[child], *P['child'], INK_CHILD)
    x, y = P['cat']
    for dx, dy in TAIL[tail]:
        D.dot(x + 5 + dx, y + 1 + dy, 'ny_iron', 0.8)
    D.sprite(CAT[cat], x, y, INK_CAT)
    canopy(D, art, p)
    D.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'stoop')


if __name__ == '__main__':
    skies = {'leaves': [(y, pk.shade('ny_leaf', s)) for y, s in ((4, 0.8), (12, 1.5), (24, 1.1))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
