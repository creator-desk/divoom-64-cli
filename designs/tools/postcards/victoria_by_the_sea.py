"""victoria-by-the-sea: the little square range light, painted sheds and kayaks of Victoria, Prince Edward Island, in evening sun on a 64x64 LED panel.

The picture. On a low grassy bank at the left stands the harbour's front range light: a white wooden tower, four-sided and strongly tapering, that flares out again under a wide gallery, with a small red lantern room, a red
door under a red gable and one red-framed window. A string of plain bunting hangs from it to the first of three painted sheds (teal, butter, rose) on a low timber wharf, its deck dead level on even piles. Behind them lie the
strait and a low red shore, under a sky from blue through rose to peach. In front the water thins out over red sand, where four bright kayaks lie with a paddle beside them.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Two people lift the yellow kayak, carry it down to the water, let a small wave rock it, then carry it back up and lay it in its place, so the loop
closes by itself. Meanwhile the sun slides: the violet shade climbs a little on the walls and the lantern warms, then both go back. A gull glides in, stands on a mooring post and leaves. The bunting flutters by a pixel and two
small waves run up the sand.

The face. The same harbour lies lower and smaller, the light in the left side column. Nothing at x 10-54 above row 28 changes.

The ramps named pe_* and the helpers down to `line` are copied from the series' opener, red_cliffs_cavendish.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'victoria-by-the-sea'
FRAMES, SPEED = 48, 200
META = {"title": "Victoria by the Sea", "category": "creative",
        "description": "Evening sun on the little square lighthouse and painted sheds of Victoria, Prince Edward Island: two friends carry a yellow kayak down the red sand and back, under a string of bunting. "
                       "#pei #lighthouse #pixelart"}
TEXT = ('#08342C', '#5C120E')         # the series' dark pair, for pale skies

# The series' ramps used here: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # cream cloud: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'pe_cloud': pk.make_ramp(['#8A9CD4', '#B0BAE4', '#D6D2E8', '#F4E0DE', '#FFF0DA', '#FFFCF0']),
    # pale blue sea: deep (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'pe_sea': pk.make_ramp(['#144E8E', '#2476B4', '#48A0D2', '#82C8E4', '#BCE4EE', '#F8F8EC']),
    # dark calm bay and the light stirred up in it: ink (0-2), blue black (3-4), deep teal (5), glowing blue-green (6-8), mint white (9-10)
    'pe_bay': pk.make_ramp(['#040C24', '#081E42', '#0C3C62', '#108A98', '#38D8C4', '#D8FFE8']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # red sandstone: violet plum (0-1), plum (2-3), brick (4-5), red rose (6), rose (7-8), lit edge (9-10)
    'pe_cliff': pk.make_ramp(['#38124C', '#6E2050', '#AA3044', '#DC5046', '#F28472', '#FFC8B0']),
    # mint grass: blue shade (0-1), deep mint (2-3), green mint (4-5), mint (6-7), sunlit mint (8-10)
    'pe_grass': pk.make_ramp(['#0E4658', '#147660', '#36AA6E', '#76D28A', '#B8ECA4', '#F2FCC8']),
    # deep green field and potato leaf: blue shade (0-1), deep green (2-3), leaf green (4-6), light leaf (7-8), sunlit (9-10)
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    # maple leaf and fern: blue shade (0-1), forest green (2-3), maple green (4-5), fern green (6-7), sunlit (8-10)
    'pe_maple': pk.make_ramp(['#103E52', '#1C6C56', '#42A04C', '#88CE54', '#CEEC78', '#FAFCC4']),
    # potato blossom, white and mauve: violet (0-2), mauve (3-5), pale mauve (6-7), white (8-10)
    'pe_blossom': pk.make_ramp(['#4E468C', '#8470BC', '#B8A0DE', '#DEC8F2', '#F8ECF6', '#FFFFFA']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # blue paint, boats and denim: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # weathered wood and shingle, boardwalks, posts: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver (6-7), sunlit (8-10)
    'pe_wood': pk.make_ramp(['#2A2452', '#56507C', '#8E74A4', '#CAA4B0', '#E6CEB8', '#FFF0D8']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # lanterns and lit windows, and whatever stands in their light: night blue (0-1), plum (2-3), brick rose (4), orange (5-6), butter (7-8), cream (9-10)
    'pe_lamp': pk.make_ramp(['#1C1E5A', '#5C2C68', '#BC5450', '#FF983E', '#FFD270', '#FFF6D2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # this harbour's own, each from violet shade to low gold sun.
    # white paint: violet (0-1), lilac (2-4), rose pearl (5-6), warm cream (7-8), sunlit (9-10)
    'pe_victoria_white': pk.make_ramp(['#4A3C86', '#7A6CB8', '#AE9CD4', '#E6C2CE', '#FFE6BC', '#FFF9E2']),
    # evening sky: blue (0-1), periwinkle (2-3), mallow (4-5), rose (6), peach (7-8), pale gold (9-10)
    'pe_victoria_sky': pk.make_ramp(['#4068C8', '#7E98DE', '#BCA8DC', '#F4AEC0', '#FFC8A6', '#FFE2B0']),
    # red sand: plum (0-2), wine (3-4), red (5-6), rose (7-8), shine (9-10)
    'pe_victoria_sand': pk.make_ramp(['#3A1848', '#6C2450', '#9C3850', '#C65454', '#E67E70', '#FFC4AE']),
    # harbour water with the evening sky in it: deep blue (0-2), blue (3-4), lilac (5-6), rose (7-8), peach (9-10)
    'pe_victoria_water': pk.make_ramp(['#1C3A88', '#3466B6', '#6496D6', '#AEAAE0', '#F0B0C0', '#FFDCB2']),
    # teal paint
    'pe_victoria_teal': pk.make_ramp(['#1C2460', '#1E4C80', '#1C7E90', '#2EB0A0', '#84DCAE', '#E4FAC4']),
    # butter paint
    'pe_victoria_butter': pk.make_ramp(['#54306E', '#96507A', '#D6885E', '#F8BC50', '#FFDC7C', '#FFF6C4']),
    # rose paint
    'pe_victoria_rose': pk.make_ramp(['#44205E', '#7E2A74', '#B83E84', '#E6608E', '#FF92A4', '#FFD2CC']),
    # blue and violet plastic and cloth
    'pe_victoria_violet': pk.make_ramp(['#1E1A5C', '#3A2E92', '#5C4CC4', '#8A7AE4', '#C0AEF6', '#F2E6FF']),
    # lime plastic and cloth
    'pe_victoria_lime': pk.make_ramp(['#1E3A5C', '#2E6C5C', '#4E9C4C', '#8CC846', '#CCEC70', '#FAFCC8']),
    # shingled roofs
    'pe_victoria_roof': pk.make_ramp(['#1C1848', '#322C66', '#504880', '#7C6898', '#B08CA4', '#EEC4B4']),
    # wharf timber
    'pe_victoria_wharf': pk.make_ramp(['#24183E', '#4A2C54', '#7C4C62', '#B07C74', '#DEB08C', '#FFE6BE']),
})
FINE = ('pe_victoria_sky',)          # ramps laid in quarter steps; the others in half steps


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


# ---- the harbour light

def light(T, c, foot, art):
    """The square range light, its middle on column c and its foot on row `foot`: 29 rows for the art, 26 for the face. The broad front is in the sun, a narrow side to the left in shade."""
    W, R, K = 'pe_victoria_white', 'pe_berry', 'pe_mussel'
    tall = 16 if art else 14                                                     # rows of tower under the cornice
    top, base = (4, 8) if art else (3, 5)                                        # half widths of the tower
    top_row = foot - tall + 1
    for y in range(top_row, foot + 1):
        u = (y - top_row) / (tall - 1)
        h = int(math.floor(top + (base - top) * u + 0.5))
        edge = c - h + int(math.floor((0.50 if art else 0.48) * (h + 1) + 0.5))      # the corner between the shaded side and the sunlit front
        for x in range(c - h, c + h + 1):
            lap = 0.8 if (foot - y) % 3 == 2 else 0.0                            # clapboards, a faint line every third row
            T.dot(x, y, W, (2.8 - lap * 0.6) if x < edge else 8.6 - lap - (x == edge) * 0.4)
    half = 6 if art else 4                                                       # the cornice flares out to the gallery
    for j, h in enumerate((half, half - 1, top) if art else (half, top)):
        for x in range(c - h, c + h + 1):
            T.dot(x, top_row - (3 if art else 2) + j, W, (3.4, 2.6, 2.2)[j] if x < c - h + 2 + (h - top) // 2 else (9.2, 7.6, 6.4)[j])
    g = top_row - (4 if art else 3)                                              # the gallery's red edge, and its two end posts
    for x in range(c - half, c + half + 1):
        T.dot(x, g, R, 2.6 if x < c - half + 3 else 4.6)
    if art:                                                                      # its thin rail on short posts, the sky showing through
        for x in (*range(c - half, c - 2), *range(c + 3, c + half + 1)):
            T.dot(x, g - 2, R, 3.6 if x < c else 6.2)
        for x in (c - half, c - half + 2, c + half - 2, c + half):
            T.dot(x, g - 1, R, 3.6 if x < c else 6.2)
    rows = (['...s...', '..rss..', '.rrsss.', 'rrrssss', '.krPPs.', '.krPPs.', '.krPPs.', '.krsss.'] if art else
            ['..s..', '.rss.', 'rrsss', 'kkPPs', 'kkPPs', 'kkPPs'])
    T.sprite(rows, c - len(rows[0]) // 2, g - 1, dict(k=(R, 2.2), r=(R, 3.4), s=(R, 5.2), P=('pe_lamp', 5.4)))
    win = ['rrr', 'rkr', 'rkr', 'rrr'] if art else ['rr', 'kk', 'kk']             # a red-framed window, one whole pane
    T.sprite(win, c + 1, top_row + (6 if art else 5), dict(r=(R, 4.4), k=(K, 2.4)))
    door = ['..rr..', '.rrrr.', 'rwwwwr', '.wrRw.', '.wrRw.', '.wrRw.', '.wrRw.'] if art else ['rrR', 'rrR', 'rrR', 'rrR', 'rrR']
    T.sprite(door, c, foot, dict(r=(R, 4.2), R=(R, 5.2), w=(W, 9.4)))


def lantern(T, c, foot, art, lamp):
    """The lamp coming on softly, lamp 0 to 1: its one pane goes from amber to cream, and the sky round it warms a little; on the face only beside the panel's edge."""
    y0 = foot - (23 if art else 19)
    for y in range(y0, y0 + 3):
        for x in (c, c + 1):
            T.dot(x, y, 'pe_lamp', 5.4 + 4.0 * lamp)
    near = np.hypot(XX - c - 0.5, YY - y0 - 1)
    on = (T.name == T.index('pe_victoria_sky')) & (near < 9) & (art | (XX < 10))
    T.step = np.where(on, T.step + whole(1.6 * lamp * ease(1 - near / 9) * (1 if art else ease((10 - XX) / 4)), 4), T.step)


# ---- sheds and wharf

def gable_shed(T, x, foot, front, side, wall, rise, paint, door, window, trim=8.6, light_=0.0):
    """A shed with its gable to us, `front` px wide from column x and lit, its long side `side` px to the left in violet shade under the roof. door, window: (columns from x, width, rows up to its top, height)."""
    eave, apex, mid = foot - wall + 1, foot - wall + 1 - rise, x + (front - 1) / 2
    R = 'pe_victoria_roof'
    for y in range(apex, foot + 1):
        h = front if y >= eave else (y - apex + 0.5) * (front / 2 + 0.5) / rise
        for q in range(x, x + front):
            if y >= eave or abs(q - mid) <= h:
                T.dot(q, y, paint, 7.2 - (0.9 if (q - x) % 3 == 2 else 0) + light_)
    for y in range(eave, foot + 1):
        for q in range(x - side, x):
            T.dot(q, y, paint, (2.0 if y == eave else 2.9) + light_)
    for y in range(apex, eave + 1):                                              # the roof going back on the left, its edge on the right in the sun
        h = (y - apex + 0.5) * (front / 2 + 0.5) / rise
        l, r = int(math.ceil(mid - h)), int(math.floor(mid + h))
        for q in range(max(l - side, x - side - 1 if y == eave else -9), l + 1):
            T.dot(q, y, R, 3.6 - (0.9 if (y - apex) % 3 == 2 else 0) + (1.0 if y == apex else 0))
        T.dot(r, y, R, 7.4)
        if y == apex:
            for q in range(l, r + 1):
                T.dot(q, y, R, 6.4)
    openings(T, x, foot, paint, door, window)


def long_shed(T, x, foot, front, gable, wall, rise, paint, door, window, light_=0.0):
    """A shed with its long side to us, `front` px from column x, under a wide roof; its right-hand end, `gable` px, is turned to the sun."""
    R, eave = 'pe_victoria_roof', foot - wall + 1
    for y in range(eave, foot + 1):
        for q in range(x, x + front):
            T.dot(q, y, paint, (3.2 if y == eave else 5.2 - (0.8 if (foot - y) % 3 == 2 else 0)) + light_)
        for q in range(x + front, x + front + gable):
            T.dot(q, y, paint, 7.4 - (0.7 if (q - x - front) % 3 == 2 else 0) + light_)
    for j in range(rise):                                                        # the roof leans back; the end wall's point stands beside it
        y, u = eave - 1 - j, (j + 1) / rise
        into = int(math.floor(u * gable / 2 + 0.5))
        for q in range(x - 1 + into, x + front + into):
            T.dot(q, y, R, 4.6 - (0.9 if j % 3 == 1 else 0) + (1.4 if j == rise - 1 else 0))
        for q in range(x + front + into, x + front + gable - into):
            T.dot(q, y, paint, 7.4 - (0.7 if (q - x - front) % 3 == 2 else 0) + light_)
        T.dot(x + front + gable - into, y, R, 7.6)
    openings(T, x, foot, paint, door, window)


def openings(T, x, foot, paint, door, window):
    a, w, h, ramp, tone = door
    for q in range(w):
        for j in range(h):
            T.dot(x + a + q, foot - j, ramp, tone + (0.9 if q == w - 1 else 0) - (1.0 if j == h - 1 else 0))
    if window:
        a, w, up, h = window
        for q in range(w):
            for j in range(h):
                T.dot(x + a + q, foot - up + j, 'pe_mussel', 2.6 + (1.6 if q == w - 1 and j == 0 else 0))


def wharf(T, x0, deck, posts, depth):
    """The low timber wharf from column x0 to the panel's edge: its deck one lit row, dead level, a dark beam under it, and even piles of 2 px standing in the water."""
    W = 'pe_victoria_wharf'
    for x in range(x0, N):
        T.dot(x, deck, W, 8.4)
        T.dot(x, deck + 1, W, 4.4)
        T.dot(x, deck + 2, W, 0.8)
    for x in posts:
        for j in range(3, depth + 1):
            T.dot(x, deck + j, W, 1.6)
            T.dot(x + 1, deck + j, W, 5.4 - 1.4 * (j == 3))


# ---- bunting

FLAGS = (('pe_butter', 6.0), ('pe_victoria_teal', 5.0), ('pe_victoria_rose', 4.8), ('pe_victoria_lime', 5.6), ('pe_victoria_violet', 4.2), ('pe_butter', 4.2))
FLUTTER = 'jjjjjjkkkkkjjjjjjjjllllljjjjjjjj'              # which way a flag's tip leans in each pose: j down, k right, l left


def bunting(T, swags, p):
    """Plain triangles on strings through hand-laid (column, row) points, each tip leaning a pixel in the breeze in its own time. swags: (points, the flags' first columns)."""
    i = 0
    for pts, first in swags:
        xs, ys = zip(*pts)
        row = {x: int(math.floor(float(np.interp(x, xs, ys)) + 0.5)) for x in range(xs[0], xs[-1] + 1)}
        for x, y in row.items():
            T.dot(x, y, 'pe_victoria_white', 1.6)
        for x in first:
            ramp, s = FLAGS[i % len(FLAGS)]
            lean, y = {'j': 0, 'k': 1, 'l': -1}[FLUTTER[(p - 2 * i) % BEATS]], row[x + 1]
            for q in range(3):
                T.dot(x + q, y, ramp, s + (0.6 if q == 2 else 0))
                if row[x + q] < y:
                    T.dot(x + q, row[x + q], ramp, s)
            for q in range(2 + (lean == 0)):
                T.dot(x + q + (lean > 0), y + 1, ramp, s - 0.4 + (0.6 if q else 0))
            T.dot(x + 1 + lean, y + 2, ramp, s - 0.8)
            i += 1


# ---- kayaks

def kayak(T, x, y, long, wide, turn, ramp, tone, pit, shade=True):
    """A kayak lying on the sand, its middle at (x, y), seen from above at a slant: pointed ends, a pale deck toward the sun, a darker side below and a dark cockpit with a pale rim a little behind the middle. turn: degrees
    its bow (to the right) is raised on the panel; pit: the cockpit's pixels, laid by hand from the middle. Each pixel goes whole to the part that covers most of it."""
    k, a = 6, math.radians(turn)
    o = (np.arange(k) + 0.5) / k - 0.5
    votes = np.zeros((5, N, N))
    for dx in o:
        for dy in o:
            u0, v0 = XX + dx - x, YY + dy - y
            u, v = u0 * math.cos(a) - v0 * math.sin(a), u0 * math.sin(a) + v0 * math.cos(a)
            t = u / (long / 2)
            h = wide / 2 * np.clip(1 - np.abs(t) ** 2.2, 0, 1) ** 0.8
            on = (np.abs(t) < 1) & (np.abs(v) < h)
            part = np.where(~on, 0, np.where(v > 0.40 * h, 1, np.where(v < -0.45 * h, 3, 2)))
            low = ~on & (np.abs((u + 0.4) / (long / 2)) < 1) & (np.abs(v - 1.1) < h + 0.2)
            part = np.where(low & (v > 0), 4, part)
            for i in range(5):
                votes[i] += part == i
    hull = votes[1:4].sum(0)
    if shade:
        T.put((votes[4] >= 0.4 * k * k) & (hull < 0.5 * k * k), 'pe_victoria_sand', 2.0)
    best = votes[1:4].argmax(0) + 1
    for i, d in ((1, -2.4), (2, 0.0), (3, 1.8)):
        T.put((hull >= 0.5 * k * k) & (best == i), ramp, tone + d)
    for a, b in pit:
        T.dot(x + a, y + b, 'pe_mussel', 1.0)


PIT_STEEP = ((0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1))
PIT = ((0, -1), (1, -1), (-1, 0), (0, 0), (1, 0))
PIT_FLAT = ((-1, -1), (0, -1), (1, -1), (-2, 0), (-1, 0), (0, 0))


# the kayak that is carried, side on and a little from above; s sunlit deck, m its colour, d its shaded side, k the cockpit
CARRIED = ['....sssssss...', 'sssskkkkssssss', '.mmmmmmmmmmmm.', '...ddddddd....']
CARRY_INK = dict(s=('pe_butter', 8.0), m=('pe_butter', 5.6), d=('pe_butter', 3.0), k=('pe_mussel', 1.2))


# ---- people of 9 px: h hair, f face, n its shaded side, c top, e its shade, a bare arm, t trousers, q the far leg, u shoes
FOLK = {
    'stand': ['.hhh.', '.hff.', '.nff.', '.ecc.', 'necca', 'necca', '.qtt.', '.q.t.', '.u.u.'],
    'bend': ['.....', '..hhh', '..hff', '.ecff', 'eccc.', 'eccaa', 'qtt.a', 'q.t..', 'u.u..'],
    'go1': ['.hhh.', '.hff.', '.nff.', '.ecc.', '.ecca', '.ecca', '.qtt.', '.q.t.', 'u..u.'],
    'go2': ['.hhh.', '.hff.', '.nff.', '.ecc.', '.ecca', '.ecca', '.qtt.', '..tq.', '..uu.'],
}
LOOKS = (dict(h=('pe_fox', 0.9), f=('pe_skin', 7.6), n=('pe_skin', 6.0), c=('pe_victoria_white', 8.8), e=('pe_victoria_white', 4.6), a=('pe_skin', 7.0), t=('pe_blue', 2.4), q=('pe_blue', 1.4), u=('pe_victoria_white', 7.0)),
         dict(h=('pe_mussel', 0.6), f=('pe_skin', 4.8), n=('pe_skin', 3.4), c=('pe_victoria_teal', 6.6), e=('pe_victoria_teal', 4.0), a=('pe_skin', 4.6), t=('pe_victoria_violet', 1.6), q=('pe_victoria_violet', 0.6), u=('pe_butter', 6.4)))

# the carry, pose by pose: (columns down the sand, what they do, rows the kayak is raised, which way they face)
REACH = 16


def carry_at(p):
    if p < 2 or p >= 31:
        return 0, 'stand', 0, 1
    if p < 4:
        return 0, 'bend', 0, 1
    if p < 12:
        return 2 * (p - 3), ('go1', 'go2')[p % 2], 3, 1
    if p < 14:
        return REACH, 'bend', 0, 1
    if p < 19:
        return REACH, 'stand', 0, 1
    if p < 21:
        return REACH, 'bend', 0, -1
    if p < 29:
        return REACH - 2 * (p - 20), ('go1', 'go2')[p % 2], 3, -1
    return 0, 'bend', 0, -1


def carriers(T, x, foot, p, wet):
    """The two who carry the yellow kayak. x: the kayak's first column where it lies; foot: the row of their feet; wet(x, y): whether water stands there."""
    d, pose, up, way = carry_at(p)
    a = x + d
    rock = 1 if p in (15, 16) else 0                                            # the small wave lifts it
    T.sprite(CARRIED, a, foot - up - rock, CARRY_INK)
    if up == 0:
        for q in range(2, 12):
            if not wet(a + q, foot + 1):
                T.dot(a + q, foot + 1, 'pe_victoria_sand', 2.0)
            elif q % 5 < 3:
                T.dot(a + q, foot + 1 - rock, 'pe_victoria_water', 1.6)
    for who, at in ((0, a - 4), (1, a + 13)):
        flip = way < 0
        if pose in ('stand', 'bend'):
            flip = who == 1                                                      # at rest they face one another over the boat
        T.sprite(FOLK[pose], at, foot, LOOKS[who], flip=flip)
        for q in range(5):
            if wet(at + q, foot) and q % 3 != 1:
                T.dot(at + q, foot, 'pe_victoria_water', 7.4)                # a waterline across wet ankles


# ---- the gull on its post: W white, g grey wing, K black tip, y bill, l legs
GULLS = {'rest': ['.WW....', 'yWWw...', '.WWwww.', '..WWwwK', '...l...'], 'glide': ['.....wK..', '....ww...', 'yWWWWWw..', '...WWW...', '.....WWK.'],
         'land': ['....wK.', '...ww..', 'yWWWWw.', '..WWWgK', '...l...']}
GULL_INK = dict(W=('pe_victoria_white', 9.4), w=('pe_victoria_white', 5.6), g=('pe_mussel', 7.4), K=('pe_mussel', 1.2), y=('pe_butter', 5.0), l=('pe_victoria_rose', 4.0))
VISIT = {6: ('glide', 4, -4, 0), 7: ('glide', 1, -2, 0), 8: ('land', 0, 0, 0), 25: ('land', 0, 0, 1), 26: ('glide', 1, -2, 1), 27: ('glide', 4, -4, 1)}      # pose: its drawing, columns and rows from the post, turned round


def gull(T, x, y, p):
    """It glides in over the water from the right, stands on the post (x, y its feet) and leaves again the way it came."""
    if 9 <= p <= 24:
        T.sprite(GULLS['rest'], x - 3, y, GULL_INK)
    elif p in VISIT:
        kind, dx, dy, flip = VISIT[p]
        T.sprite(GULLS[kind], x - 3 + dx, y + dy, GULL_INK, flip=bool(flip))


def mooring(T, x, top, foot):
    """A lone mooring post in the shallows, two columns wide, and its broken reflection."""
    for y in range(top, foot + 1):
        T.dot(x, y, 'pe_victoria_wharf', 1.8)
        T.dot(x + 1, y, 'pe_victoria_wharf', 7.6 if y == top else 5.8)
    for dx, dy, long in ((0, 1, 2), (0, 2, 1), (0, 4, 2)):
        for q in range(long):
            T.dot(x + dx + q, foot + dy, 'pe_victoria_water', 1.6)


def paddle(T, x0, y0, x1, y1):
    """A paddle lying on the sand: a pale shaft and a bright blade at each end, turned unlike ways."""
    line(T, x0, y0 + 1, x1, y1 + 1, 'pe_victoria_sand', 2.0)
    line(T, x0, y0, x1, y1, 'pe_victoria_white', 7.6)
    for x, y, d in ((x0, y0, -1), (x1, y1, 1)):
        for a, b in ((0, 0), (d, 0), (0, -d), (d, -d), (2 * d, -d)):
            T.dot(x + a, y + b, 'pe_butter', 7.6)


# ---- water, sand and the picture

PLAN = {
    True: dict(sky=[(0, 0.0), (8, 1.25), (16, 3.25), (22, 5.25), (27, 6.75), (33, 8.0)], H=33, deck=38, light=(10, 37), shore=[(0, 45), (14, 45), (26, 46), (38, 49), (48, 53), (56, 58), (63, 62)],
               bunting=((((17, 19), (20, 22), (25, 24), (30, 23), (33, 21)), (18, 22, 26)), (((39, 21), (43, 22), (48, 23), (53, 24), (57, 23)), (43, 47, 51))), x0=21, posts=range(25, 64, 7), foot=53, rest=20, post=(58, 50, 56)),
    False: dict(sky=[(0, 0.75), (4, 2.0), (12, 2.25), (20, 3.0), (26, 4.5), (31, 6.25), (38, 8.0)], H=38, deck=43, light=(5, 42), shore=[(0, 49), (14, 49), (26, 50), (38, 52), (48, 55), (56, 59), (63, 62)],
                bunting=((((10, 27), (13, 29), (17, 30), (21, 30), (26, 29)), (10, 14, 18)), (((31, 29), (36, 30), (42, 30), (48, 30), (52, 30)), (35, 40, 45))), x0=14, posts=range(18, 64, 7), foot=56, rest=20, post=(58, 53, 59)),
}


def run_at(t):
    """How far up the sand a small wave stands, 0 to 1, at the time t (0 to 1) of its run: up quickly, back slowly."""
    t = np.asarray(t, float) % 1.0
    return np.where(t < 0.34, ease(t / 0.34), 1 - ease((t - 0.34) / 0.60))


def sun_at(p):
    """0 to 1: how far the evening has gone; it comes on over a third of the loop, stays, and goes back."""
    return float(ease(p / 12) * (1 - ease((p - 19) / 12)))


def backdrop(T, art, p):
    P = PLAN[art]
    H, deck = P['H'], P['deck']
    sky(T, P['sky'], glow=(66, H, 26, 1.6, 0.35), ramp='pe_victoria_sky')
    q = np.clip(YY - H, 0, None)
    roll = np.sin(2 * math.pi * (1.9 * np.log(q + 1) + 1.6 * vn(XX / 9.0, YY, 1.0, 5) - p / BEATS))
    s = np.interp(q, [0, 3, 8, 14, 30], [6.0, 4.8, 3.6, 4.2, 5.8]) + np.where(roll > 0.55, 1.2, np.where(roll < -0.6, -0.7, 0))
    T.put(YY >= H, 'pe_victoria_water', whole(s, 2))
    far = np.interp(XX[0], [18, 30, 44, 54, 63], [H, H - 2, H - 2.6, H - 1.4, H - 1.2] if art else [H, H - 1, H - 2, H - 1.4, H - 1])      # the low red shore across the water
    for x in range(18, N):
        for y in range(int(math.floor(far[x] + 0.5)), H + 1):
            T.dot(x, y, 'pe_grass' if y < H - 1 else 'pe_victoria_sand', 4.0 if y < H - 1 else 4.6)


def beach(T, art, p):
    """The red sand from the hand-laid waterline down, two small waves a loop running up it, and the wet sand they leave with the sky's light in it."""
    P = PLAN[art]
    line_ = np.interp(XX, *zip(*P['shore'])) + 0.8 * (vn(XX, 0 * XX, 6.0, 3) - 0.5)
    out = YY - line_                                                            # rows inside the sand
    dry = out >= 0
    n = vn(XX + 2 * YY, YY * 2.2, 7.0, 8)
    T.put(dry, 'pe_victoria_sand', whole(np.interp(out, [0, 4, 9, 18], [5.0, 5.6, 6.4, 6.0]) + np.where(n > 0.68, 0.7, np.where(n < 0.26, -0.8, 0)), 2))
    phase = 2 * p / BEATS
    wander = 0.9 * (vn(XX, YY * 0, 7.0, 12) - 0.5)
    edge = 2.6 * run_at(phase + 0.30) + wander
    damp = dry & (out < 3.6 + wander)
    T.put(damp, 'pe_victoria_sand', whole(3.6 + 1.0 * (np.clip(out, 0, 4) / 4), 2))
    gleam = damp & (vn(XX / 4.5, YY * 1.7, 1.0, 21) > 0.60)
    T.put(gleam, 'pe_victoria_water', 7.0)                                       # the rose sky, broken, on wet sand
    T.put(~dry & (out > -2.2), 'pe_victoria_water', whole(6.8 + 0.4 * out, 2))
    T.put(dry & (out < edge), 'pe_victoria_water', 7.6)
    T.put((out >= edge - 0.5) & (out < edge + 0.5) & (YY > P['deck'] + 1), 'pe_victoria_white', whole(8.8 - 1.6 * float(ease((phase + 0.30) % 1.0)), 1))
    return lambda x, y: 0 <= x < N and 0 <= y < N and out[y, x] < max(edge[y, x], 0)


def bank(T, art):
    """The low grassy bank under the light, with its red clay edge running out to the wharf."""
    P = PLAN[art]
    x1, deck = P['x0'] + 1, P['deck']
    for x in range(x1 + 1):
        low = deck + 5 - int(max(0, x - x1 + 5) * 0.4) + int(vn(x, 0, 2.0, 9) > 0.6)
        for y in range(deck, low + 1):
            n = float(vn(x, y * 2.0, 3.0, 4))
            if y < deck + 2 + (n > 0.62):
                T.dot(x, y, 'pe_grass', 6.6 if y == deck else 4.4 - (n < 0.35))
            else:
                T.dot(x, y, 'pe_victoria_sand', 5.4 if n > 0.5 else 3.8)


def sheds(T, art):
    foot = PLAN[art]['deck'] - 1
    if art:
        long_shed(T, 56, foot, 9, 6, 9, 6, 'pe_victoria_rose', (1, 3, 7, 'pe_victoria_violet', 2.0), (6, 2, 6, 2))
        gable_shed(T, 46, foot, 7, 2, 6, 4, 'pe_victoria_teal', (3, 3, 5, 'pe_victoria_rose', 4.0), None)
        gable_shed(T, 33, foot, 9, 2, 11, 6, 'pe_victoria_butter', (1, 4, 7, 'pe_blue', 3.0), (6, 2, 9, 3))
    else:
        long_shed(T, 51, foot, 8, 5, 8, 5, 'pe_victoria_rose', (1, 2, 6, 'pe_victoria_violet', 2.0), (5, 2, 6, 2))
        gable_shed(T, 40, foot, 7, 2, 5, 4, 'pe_victoria_teal', (3, 3, 4, 'pe_victoria_rose', 4.0), None)
        gable_shed(T, 25, foot, 9, 3, 9, 5, 'pe_victoria_butter', (1, 3, 6, 'pe_blue', 3.0), (6, 2, 7, 3))


MIRROR = {True: ((31, 11, 'pe_victoria_butter', 6.0), (45, 8, 'pe_victoria_teal', 4.6), (55, 9, 'pe_victoria_rose', 4.6)),
          False: ((22, 11, 'pe_victoria_butter', 6.0), (39, 8, 'pe_victoria_teal', 4.6), (50, 13, 'pe_victoria_rose', 4.6))}
PIECES = ((4, 0.1, 0.6), (5, 0.4, 1.0), (7, 0.1, 0.8), (8, 0.6, 1.0))      # row under the deck, from and to as shares of the width


def mirror(T, art, p):
    """The painted sheds in the water before the wharf: level pieces of each colour laid by hand, thinning toward us and slipping a pixel once a loop."""
    deck = PLAN[art]['deck']
    for a, wide, ramp, s in MIRROR[art]:
        for d, u, v in PIECES:
            slip = int(round(math.sin(2 * math.pi * p / BEATS + (d // 2) * 1.9)))
            if d > 5 and ramp == 'pe_victoria_butter' or d > 7 and ramp == 'pe_victoria_rose':      # none behind the yellow kayak or the gull, where it would blur them
                continue
            for x in range(int(a + u * wide + 0.5) + slip, min(N, int(a + v * wide + 0.5) + slip)):
                if T.names[T.name[deck + d, x]] == 'pe_victoria_water':
                    T.dot(x, deck + d, ramp, s - 0.3 * (d - 4))


WARM = ('pe_victoria_white', 'pe_victoria_butter', 'pe_victoria_teal', 'pe_victoria_rose', 'pe_victoria_roof', 'pe_victoria_wharf', 'pe_victoria_sand', 'pe_grass')


def evening(T, art, late):
    """The sun slides down: every sunlit paint loses up to a step, and violet shade climbs the walls from the wharf. On the face it keeps out of the clock's space."""
    P = PLAN[art]
    up = P['deck'] - YY
    fall = -late * (0.7 + 1.5 * ease((7.5 * late + 1.5 - up) / 5.0) * (up >= 0)) * np.isin(T.name, [T.index(n) for n in WARM])
    if not art:
        fall = fall * ((YY >= 29) | (XX < 9))
    T.step = np.where(T.step >= 0, np.maximum(T.step + fall, np.minimum(T.step, 1.6)), T.step)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    backdrop(T, art, p)
    wet = beach(T, art, p)
    mirror(T, art, p)
    bank(T, art)
    wharf(T, P['x0'], P['deck'], P['posts'], 6)
    sheds(T, art)
    c, foot = P['light']
    light(T, c, foot, art)
    uncross(T)
    late = sun_at(p)
    evening(T, art, late)
    lantern(T, c, foot, art, late)
    bunting(T, P['bunting'], p)
    if art:
        paddle(T, 26, 61, 31, 57)
        kayak(T, 8, 54, 14, 4.4, 32, 'pe_victoria_teal', 5.8, PIT_STEEP)
        kayak(T, 18, 59, 14, 4.4, 24, 'pe_victoria_lime', 5.8, PIT)
        kayak(T, 40, 60, 14, 4.4, 16, 'pe_victoria_violet', 5.0, PIT_FLAT)
    else:
        paddle(T, 27, 62, 31, 59)
        kayak(T, 7, 56, 13, 4.2, 32, 'pe_victoria_teal', 5.8, PIT_STEEP)
        kayak(T, 18, 60, 13, 4.2, 22, 'pe_victoria_lime', 5.8, PIT)
        kayak(T, 40, 61, 13, 4.2, 14, 'pe_victoria_violet', 5.0, PIT_FLAT)
    carriers(T, P['rest'], P['foot'], p, wet)
    x, top, low = P['post']
    mooring(T, x, top, low)
    gull(T, x + 1, top - 1, p)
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
    skies = {'evening': [(y, pk.shade('pe_victoria_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
