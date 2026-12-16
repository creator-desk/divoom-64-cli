"""confederation-trail: cyclists cross a low timber trestle on an old rail bed over a tidal river, for the Prince Edward Island series on a 64x64 LED panel.

The picture. A clear morning, seen from low beside the water. A level plank deck with a plum-painted edge and rail stands on a row of dark timber piles, two knee braces to each, and runs at both ends into grassy banks
faced with broken rock. Cyclists in bright plain clothes and helmets ride over it against the pale sky. Under the deck lie the far shore's green fields, dark spruces and a red clay margin; the river is blue-green, with
the piles and the plum edge broken up in it and salt-marsh grass along it. Wild roses flower near us at the lower left. On the right bank a tall pole carries a flat heap of sticks: an osprey's nest, with one of the pair
standing on it and the heads of two chicks.

The story, once a loop (48 frames at 200 ms). Three cyclists make the same round at their own offsets (P['party'], LAP): over the trestle from left to right, off the panel, and on again at the
left, so the loop closes exactly and nobody is in the picture twice. The second osprey glides in with a fish, lands at the nest, the chicks' heads come up, and it leaves to the left with empty feet; by the end it
is coming in again. The water slips along.

The face. The deck lies sixteen rows lower, the nest keeps to the right edge, and the osprey flies low, between the date and the cyclists. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: trestle (level deck, beam, alike piles with knee braces, rail whose posts stand between the piles), bank (grass over rock), cyclist (wheels, frame, pedalling legs and rider as layers), OSPREY, nest,
rose and rosebush, river (dashes on a lap of 24 columns, so that they close in one loop)."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'confederation-trail'
FRAMES, SPEED = 48, 200
META = {"title": "Confederation Trail", "category": "nature",
        "description": "Cyclists ride an old rail bed over a low wooden trestle across a tidal river on Prince Edward Island, while an osprey brings a fish home to the nest on its pole. #pei #cycling #pixelart"}
# the series' dark pair, for pale skies: a clock in deep field green and a date in red clay
TEXT = ('#08342C', '#5C120E')

# The series' ramps, as the opener (red_cliffs_cavendish.py) sets them, and this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # soft blue late-day sky: summer blue (0-2), soft blue (3-4), pale blue (5-6), pearl (7-8), cream (9-10)
    'pe_day': pk.make_ramp(['#4690DA', '#70AEE8', '#9CCAF0', '#C8E0F4', '#EEE8E6', '#FFF0D4']),
    # cream cloud: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'pe_cloud': pk.make_ramp(['#8A9CD4', '#B0BAE4', '#D6D2E8', '#F4E0DE', '#FFF0DA', '#FFFCF0']),
    # dark calm bay and the light stirred up in it: ink (0-2), blue black (3-4), deep teal (5), glowing blue-green (6-8), mint white (9-10)
    'pe_bay': pk.make_ramp(['#040C24', '#081E42', '#0C3C62', '#108A98', '#38D8C4', '#D8FFE8']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # red clay, dry: earth banks and roads: plum (0-1), wine (2-3), red clay (4-5), clay rose (6-7), dusty rose (8-10)
    'pe_clay': pk.make_ramp(['#48183E', '#862C42', '#BA463C', '#DE7054', '#F4A282', '#FFD8BC']),
    # marram grass: blue shade (0-1), sage green (2-4), silver green (5-6), straw (7-8), pale (9-10)
    'pe_marram': pk.make_ramp(['#184A60', '#34706C', '#669E74', '#A6C880', '#DEE4A4', '#FAF8D0']),
    # mint grass: blue shade (0-1), deep mint (2-3), green mint (4-5), mint (6-7), sunlit mint (8-10)
    'pe_grass': pk.make_ramp(['#0E4658', '#147660', '#36AA6E', '#76D28A', '#B8ECA4', '#F2FCC8']),
    # deep green field and potato leaf: blue shade (0-1), deep green (2-3), leaf green (4-6), light leaf (7-8), sunlit (9-10)
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    # maple leaf and fern: blue shade (0-1), forest green (2-3), maple green (4-5), fern green (6-7), sunlit (8-10)
    'pe_maple': pk.make_ramp(['#103E52', '#1C6C56', '#42A04C', '#88CE54', '#CEEC78', '#FAFCC4']),
    # shorn gold field, hay and biscuit: plum (0-1), russet (2-3), honey (4-5), gold (6-7), pale straw (8-10)
    'pe_hay': pk.make_ramp(['#5A3058', '#A05A50', '#DC984C', '#FAC65A', '#FFE28A', '#FFF6CC']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # blue paint, boats and denim: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # painted rail and edge board, the trail's plum: deep plum (0-2), plum (3-4), bright plum (5-6), pink (7-8)
    'pe_trail_plum': pk.make_ramp(['#3A1040', '#701C5A', '#A83474', '#CC5E94', '#EC9CBC', '#FAD4DC']),
    # tarred timber: ink violet (0-1), dark plum brown (2-3), mauve brown (4-5), worn (6-8)
    'pe_trail_timber': pk.make_ramp(['#1A1234', '#38244C', '#5C3E5E', '#8C6474', '#BC9890', '#E8D0B8']),
    # grey planks, sun-bleached: violet shade (0-3), silver (4-6), warm white (7-10)
    'pe_trail_plank': pk.make_ramp(['#34305C', '#645E8C', '#988EB0', '#CABECA', '#F2E2D4', '#FFF8E8']),
    # tidal river: deep blue-green (0-2), blue-green (3-5), pale aqua (6-8), shine (9-10)
    'pe_trail_river': pk.make_ramp(['#0C3450', '#12566C', '#22848E', '#58B4B4', '#A6DCD2', '#EEF8E8']),
    # broken rock of the banks: violet (0-2), grey mauve (3-5), rose grey (6-7), sunlit (8-10)
    'pe_trail_rock': pk.make_ramp(['#2C2650', '#544C78', '#86789A', '#B8A4AE', '#E2CCC0', '#FFF0DC']),
    # wild rose: wine (0-1), deep rose (2-3), rose pink (4-6), pale pink (7-8), blush (9-10)
    'pe_trail_rose': pk.make_ramp(['#5A1048', '#A62468', '#E84C90', '#FF84B0', '#FFBCCC', '#FFECE8']),
    # osprey's back: ink (0-1), dark brown (2-3), brown in the sun (4-6)
    'pe_trail_osprey': pk.make_ramp(['#1A1230', '#38243C', '#5E4048', '#8E6A60', '#C4A08A', '#F0DCC4']),
    # dry sticks: plum (0-2), brown (3-5), straw grey (6-10)
    'pe_trail_stick': pk.make_ramp(['#2C1838', '#5C3848', '#906054', '#BC9070', '#E2C4A0', '#FFF0D4']),
})
FINE = ('pe_day',)                    # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='pe_cloud', sun=1, seed=3):
    """A cream cloud low over the sea. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, cream toward the sun (1 right, -1 left) and lilac away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = 0.75 * sun * u - 0.65 * v
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own > 0.42, own > -0.12, own > -0.6], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


# ---- the trestle and its banks

PILES = (16, 26, 36, 46)                          # the first column of each 2 px pile: ten apart, the same on both sides of the panel's middle
POSTS = (11, 21, 31, 41, 51)


def trestle(T, P):
    """The trestle from the side. Its deck is dead level on the row P['deck'] for its whole width: a pale row of planks, the plum edge board, a dark beam two rows deep. Alike piles stand in the water with one knee brace on
    each side. One plum rail runs behind the riders, and its posts stand between the piles and end under it, so that nothing crosses."""
    d, foot = P['deck'], P['line']
    for x in PILES:
        for y in range(d + 3, foot + 1):
            T.dot(x, y, 'pe_trail_timber', 2.0 if y < foot - 1 else 1.0)
            T.dot(x + 1, y, 'pe_trail_timber', 4.6 if y < foot - 1 else 2.6)
        for q in range(P['brace']):
            for c in (x - 1 - q, x + 2 + q):
                T.dot(c, d + 3 + P['brace'] - q, 'pe_trail_timber', 2.4)
    for x in range(N):
        T.dot(x, d, 'pe_trail_plank', 7.6 if x % 5 else 6.4)
        T.dot(x, d + 1, 'pe_trail_plum', 5.0)
        T.dot(x, d + 2, 'pe_trail_timber', 2.6)
        T.dot(x, d + 3, 'pe_trail_timber', 1.0)


def rail(T, P):
    d = P['deck']
    for x in POSTS:
        for y in range(d - P['rail'] + 1, d):
            T.dot(x, y, 'pe_trail_plum', 7.2)
    for x in range(POSTS[0], POSTS[-1] + 1):
        T.dot(x, d - P['rail'], 'pe_trail_plum', 5.4)


# the rocks of a bank: (column from the panel's edge, rows below the deck, half width, half height)
ROCKS = [(-1, 5, 3.2, 2.0), (4.5, 4.6, 2.6, 1.8), (9.5, 5.4, 2.6, 2.4), (1.5, 8.8, 3.4, 2.2), (7, 9, 2.4, 2.0), (11, 10, 2.2, 2.4), (-1, 12.6, 2.6, 2.2), (4, 12.8, 3.0, 1.9), (9, 13.2, 2.6, 2.2), (13, 14, 2.2, 2.2),
         (1.5, 16.4, 3.0, 2.0), (6.6, 16.8, 2.4, 1.8), (11.4, 17.2, 2.6, 1.8)]


def bank(T, P, side):
    """The earth bank a deck end runs into: long grass on its level top, broken rock down to the water, a red clay foot. side: -1 left, 1 right."""
    d, foot = P['deck'], P['line']
    edge = np.interp(YY, [d, foot], P['banks'][0 if side < 0 else 1])
    edge = edge + 1.6 * (vn(0 * XX, YY, 2.0, 5 + side) - 0.5)
    on = (XX <= edge if side < 0 else XX >= edge) & (YY >= d) & (YY <= foot)
    cell, best = np.zeros((N, N)) - 1, np.full((N, N), 1e9)
    for i, (cx, down, wide, tall) in enumerate(ROCKS):                        # hand-laid blocks, each pixel to its nearest
        cx = cx if side < 0 else N - 1 - cx + 1.5 * (i % 3) - 1
        u, v = XX - cx, YY - d - down + (0.9 * (i % 3) - 0.9) * (side > 0)
        a = np.radians((28, -35, 10, -18, 40)[(i + (side > 0)) % 5])
        e = np.hypot((u * np.cos(a) + v * np.sin(a)) / wide, (v * np.cos(a) - u * np.sin(a)) / tall)
        cell[e < best], best[e < best] = i, e[e < best]
    lit = cell != np.roll(cell, 1, 0)
    dark = (cell != np.roll(cell, -1, 0)) | (cell != np.roll(cell, side, 1))
    tone = 5.0 + 1.6 * (_hash(cell, 0 * cell, 9) - 0.5) + (0.6 if side < 0 else -0.8)
    T.put(on, 'pe_trail_rock', whole(np.where(dark, tone - (2.4 if side < 0 else 1.5), np.where(lit & (vn(XX, YY, 1.9, 44) > 0.35), tone + 1.6, tone)), 1))
    T.put(on & (YY >= foot - np.round(1.7 * vn(XX, 0 * XX, 2.6, 18 + side))), 'pe_clay', whole(4.0 + 1.5 * (vn(XX, YY, 2.0, 8) - 0.5), 1))
    deep = 2.6 + 2.6 * vn(XX, 0 * XX, 2.2, 12 + side)                         # grass over the top of the rocks, in uneven tongues
    g = on & (YY < d + deep)
    T.put(g, 'pe_grass', whole(4.6 + 2.2 * (vn(XX + 0.5 * YY, YY, 1.8, 14) - 0.5) - 0.5 * (YY - d), 1))
    for x in range(N):
        if on[d, x]:
            T.dot(x, d, 'pe_grass', 7.0 if vn(x, 0, 1.6, 15) > 0.4 else 5.4)
            if vn(x, 3, 1.3, 16) > 0.62:
                T.dot(x, d - 1, 'pe_grass', 6.0)


# ---- the river and the far shore

def far_shore(T, P):
    """Low farmland across the river: a gentle green rise with a paler field, a belt of small dark spruces, the red clay margin at the water."""
    h = P['far']
    top = np.round(h - curve(list(zip((0, 20, 36, 63), P['rise'])), XX))
    T.put((YY >= top) & (YY < h), 'pe_grass', 5.6)
    T.put((YY >= top + 1) & (YY < h) & (XX > 27) & (XX < 43), 'pe_hay', 6.6)
    for x, t in enumerate('klmnopqrs'.index(c) - 4 for c in BELT):
        for q in range(t):
            T.dot(x, h - 2 - q, 'pe_field', 2.6 + 0.8 * (q == t - 1))
    T.put((YY < h) & (YY >= h - np.round(0.6 + 1.5 * vn(XX, 0 * XX, 5.0, 41))), 'pe_clay', whole(5.6 + 1.6 * (vn(XX, YY, 3.0, 42) - 0.5), 1))


def river(T, P, p, src):
    """A tidal river: blue-green, paler far off; level dashes slip along it, each row's pattern on a lap of 24 columns, a pixel every second frame, so it closes in one loop. p: 0 to 23; src: what stands over it, whose colours lie in it
    in broken level pieces, on the water's own ramp but for the plum and the riders' clothes."""
    h, foot = P['far'], P['line']
    for y in range(h, N):
        q = (y - h) / (N - 1 - h)
        base = 6.4 - 3.0 * q ** 0.8
        row = np.full(N, base)
        if (y - h) % 2 == 1:
            for i in range(2):
                a, b, c = (float(_hash(float(i), float(y), s)) for s in (21, 22, 23))
                long = int(3 + 3 * b)
                for j in range(long):
                    row[(int(24 * (0.5 * i + 0.3 * a)) + j + p) % 24::24] += 1.2 if c > 0.35 else -1.0
        T.step[y], T.name[y] = whole(row, 2), T.index('pe_trail_river')
    im = np.zeros((N, N, 3))
    src.lay(im)
    g = im @ np.array([0.299, 0.587, 0.114]) / 255
    for y in range(foot + 1, N):
        up = int(foot - (y - foot) * P['press'])
        if up < 0:
            break
        sway = (0, 1, 1, 0, -1, -1, 0, 1)[(y // 2) % 8]
        gap = (p // 2 + 5 * y) % 12                                          # plain water opens in each row and slips along it
        for x in range(N):
            c = min(N - 1, max(0, x + sway))
            if src.step[up, c] < 0 or (x - gap) % 12 < 3:
                continue
            n, s = src.names[src.name[up, c]], src.step[up, c]
            if n == 'pe_trail_plum' and (x - gap) % 12 not in (4, 5, 6, 9, 10):     # the long edge board lies in short unequal pieces
                continue
            if n in ('pe_trail_plum', 'pe_berry', 'pe_butter'):
                T.dot(x, y, n, max(2.0, s - 1.0))
            else:
                T.dot(x, y, 'pe_trail_river', whole(min(1.4 + 5.0 * g[up, c], T.step[y, x] - 0.5), 2))


# ---- cyclists, drawn by hand, riding to the right: 14 x 14 px for the art, 12 x 12 for the face, the wheels' last row on the planks. Layers: the far leg, the bicycle, the near leg, the rider. m helmet, M its lit side,
# h hair, s skin, c jersey, d its shade, t shorts, k shoes, saddle and grips, b frame, w tyre

BIKE = {14: ['...kk....kk...',
             '....bbbbbb....',
             '.www.b..bwww..',
             'w...wb.bwb..w.',
             'w...wbb.w.b.w.',
             'w...w.b.w...w.',
             '.www.....www..'],
        12: ['...kbbbbkk..',
             '.www.b.bwww.',
             'w...wbbwb..w',
             'w...wb.w.b.w',
             'w...w..w...w',
             '.www....www.']}
RIDER = {14: ['.......mmM....',
              '......mmmmM...',
              '......hsss....',
              '.....cchs.....',
              '....ccccc.....',
              '...dcccsss....',
              '...dcc...ss...'],
         12: ['.....mmM....',
              '....mmmmM...',
              '....hsss....',
              '...cchs.....',
              '..dcccss....',
              '..dcc..ss...']}
# the near leg, its foot down, forward, up and back
LEGS = {14: [['....tt........', '....ttt.......', '......s.......', '......s.......', '......s.......', '......kk......', '..............'],
             ['....tttt......', '.......ts.....', '........s.....', '........s.....', '........kk....', '..............', '..............'],
             ['....tttt......', '.......ts.....', '.......s......', '.......kk.....', '..............', '..............', '..............'],
             ['....ttt.......', '......tt......', '......s.......', '.....s........', '.....kk.......', '..............', '..............']],
        12: [['...tt.......', '....tt......', '.....s......', '.....s......', '.....kk.....', '............'],
             ['...ttts.....', '......s.....', '......s.....', '......kk....', '............', '............'],
             ['...tttt.....', '......s.....', '.....kk.....', '............', '............', '............'],
             ['...ttt......', '.....t......', '....s.......', '....kk......', '............', '............']]}
LOOKS = [dict(m=('pe_blue', 3.4), M=('pe_blue', 6.0), h=('pe_fox', 1.0), s=('pe_skin', 7.0), c=('pe_berry', 5.0), d=('pe_berry', 3.4), t=('pe_mussel', 2.0), b=('pe_bay', 5.8)),
         dict(m=('pe_berry', 4.4), M=('pe_berry', 6.4), h=('pe_fox', 0.6), s=('pe_skin', 4.4), c=('pe_butter', 5.4), d=('pe_butter', 3.8), t=('pe_mussel', 2.4), b=('pe_blue', 4.0)),
         dict(m=('pe_butter', 4.6), M=('pe_butter', 6.4), h=('pe_fox', 2.4), s=('pe_skin', 6.8), c=('pe_bay', 5.8), d=('pe_bay', 4.8), t=('pe_mussel', 2.2), b=('pe_berry', 4.8))]
LAP, STEP = 96, 4


def cyclist(T, x, foot, look, turn=0, size=14):
    """One cyclist, its first column at x, the wheels' last row on `foot`; turn: 0 to 3, where the pedals are; size: 14 or 12."""
    ink = dict(LOOKS[look], k=('pe_mussel', 0.8), w=('pe_mussel', 1.2))
    far = dict(t=(ink['t'][0], ink['t'][1] + 1.4), s=('pe_skin', ink['s'][1] - 1.6), k=('pe_mussel', 2.4))
    T.sprite(LEGS[size][(turn + 2) % 4], x, foot, far)
    T.sprite(BIKE[size], x, foot, ink)
    T.sprite(LEGS[size][turn % 4], x, foot, ink)
    T.sprite(RIDER[size], x, foot - len(BIKE[size]), ink)


def riders(T, P, k):
    """P['party']: (look, first column at frame 0, 0 or 1). Each rider goes on 4 px every second frame, the one with a 1 on the odd frames, so that two never change together; the two sides of a wheel lie 4 px apart, so that
    a pixel they pass darkens once. Every rider is back in its own place after one loop."""
    for look, start, odd in P['party']:
        h = (k + odd) // 2
        x = (start + STEP * h + 16) % LAP - 16
        if x + P['size'] < 6 or x > N - 5:                                     # no scrap of a wheel at the panel's edge
            continue
        cyclist(T, x, P['deck'] - 1, look, h + look, P['size'])


# ---- the ospreys and their nest

# in flight to the right. d dark wing and back, e the back in the sun, t tail, w white, g the wing's pale underside, k eye stripe and bill; the fish: f belly, F back, l the talons that hold it
OSPREY = {
    'up': ['dd....dd.....',
           'dddd..ddd....',
           '.ddgd..ddd...',
           '..dggd.ddd...',
           '...ddddddwww.',
           '.ttdddeewkkwk',
           'tt..wwwwww..k'],
    'glide': ['ddd....dd....',
              'dddddd.dddd..',
              '..dggdddddd..',
              '...ddddeewww.',
              '.ttddddewkkwk',
              'tt..wwwwww..k'],
    'low': ['ddd....dddd..',
            '.dddddddddd..',
            '..dggddeewww.',
            '.ttddddewkkwk',
            'tt..wwwwww..k'],
    'flare': ['ddd....dd....',
              'dddd..ddd....',
              '.ddgd.dddwww.',
              '..dggddewkkwk',
              '...ddddwww..k',
              '..ddwwwww....',
              '.tt..l..l....'],
}
FISH = ['.....l.l.....', '..F.FFFFF....', '...FFffffff..']
# on the nest, facing left
PERCHED = {'rest': ['..www..', '.wwwww.', 'kkwkkkd', 'k.wwwdd', '..wwdde', '..wwdde', '..wdddd', '..ldddd', '.....dd'],
           'look': ['.kwww..', 'kkwkkk.', '..wwwkd', '..wwwdd', '..wwdde', '..wwdde', '..wdddd', '..ldddd', '.....dd']}
# its mate on the left rim, facing right, bent over the chicks with the fish
FEEDING = {'bent': ['...ddd....', '.ddddedww.', 'dddddwwkkw', 'dd..wwwwwk', '....ww....', '....l.....'],
           'bite': ['...ddd....', '.ddddee...', 'ddddddwww.', 'dd..wwwkkw', '....ww...k', '....l.....']}
BIRD = dict(w=('pe_white', 9.0), g=('pe_white', 4.6), d=('pe_trail_osprey', 2.0), e=('pe_trail_osprey', 4.6), t=('pe_trail_osprey', 3.4), k=('pe_trail_osprey', 0.4), l=('pe_butter', 5.0), f=('pe_white', 7.0), F=('pe_mussel', 4.6))
# the nest: a flat heap of sticks
NEST = ['..t...........',
        't.tbttbbttb.tt',
        'bttbkbbtbbkbtb',
        '.bkbbtbkbbtbb.',
        'b.bbkbbkbbb.kt',
        '....kbbk......']
CHICKS = {'up': ['.sss..', 'kskk..', '.sssss', '.skskk'], 'down': ['......', '......', '.ss...', 'kskkss']}


# ---- wild roses

# open wild roses in three turns, 6 to 7 px: five broad petals with notches between, a toward the sun, b, c away from it, round an uneven yellow heart (y, Y lit, o shaded)
ROSES = [['.bb.aa.', 'bbbaaaa', '.bbyYa.', 'ccyYobb', 'cccobbb', '.c.cbb.', '...cc..'],
         ['...aa...', '.b.aaa..', 'bbbyYaa.', 'bbbyoaab', '.ccco.bb', '.cccbbb.', '..cc.b..'],
         ['.bb.aa', 'bbbaaa', 'cbyYab', 'cccobb', '.cc.b.']]
ROSE_INK = dict(a=('pe_trail_rose', 8.0), b=('pe_trail_rose', 6.2), c=('pe_trail_rose', 4.6), y=('pe_butter', 5.4), Y=('pe_butter', 7.0), o=('pe_butter', 3.6))


def rose(T, x, y, turn):
    """One open wild rose of ROSES, its upper left corner at (x, y), in a soft dark rim of leaf."""
    rows = ROSES[turn]
    at = {(x + i, y + j) for j, r in enumerate(rows) for i, c in enumerate(r) if c != '.'}
    for j in range(-1, len(rows) + 1):
        for i in range(-1, 9):
            if (x + i, y + j) not in at and any((x + i + a, y + j + b) in at for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                T.dot(x + i, y + j, 'pe_maple', 0.8)
    T.sprite(rows, x, y + len(rows) - 1, ROSE_INK)


def rosebush(T, P):
    """A low bush at our feet: a dark ragged mass, then small toothed leaves lit from the right, then the flowers and a bud or two."""
    top = np.interp(XX, *zip(*P['bush'])) + 1.8 * (vn(XX, 0 * XX, 1.7, 31) - 0.5)
    on = YY >= np.round(top)
    T.put(on, 'pe_maple', 1.0)
    for i in range(150):
        x, y = P['bush'][-1][0] * float(_hash(float(i), 1.0, 33)), 40 + 24 * float(_hash(float(i), 2.0, 33))
        c, r = int(round(x)), int(round(y))
        if 0 <= c < N and r < N and YY[r, 0] >= top[min(r, N - 1), c] + 0.5:
            s = 2.4 + 2.6 * float(_hash(float(i), 3.0, 33)) + (1.2 if r - top[r, c] < 3 else 0)
            for a, b, e in ((0, 0, 0.6), (1, 0, 1.2), (0, 1, -0.4)):
                if r + b < N and c + a < N:
                    T.dot(c + a, r + b, 'pe_maple', whole(s + e, 1))
    for q in P['roses']:
        rose(T, *q)
    for x, y in P['buds']:
        T.dot(x, y, 'pe_trail_rose', 6.0)
        T.dot(x, y + 1, 'pe_trail_rose', 4.0)


def marsh(T, P):
    """Salt-marsh grass at the lower right: separate upright blades over a dark foot, taller toward the edge."""
    for x in range(42, N):
        for j in range(int((x - 41) / 6.5 + 3.4 * vn(x, 0, 2.6, 51))):
            T.dot(x, 63 - j, 'pe_marram', 1.4 if j < 2 else 2.6)
    for x, tall, lean, s in P['marsh']:
        for j in range(tall):
            u = j / tall
            T.dot(x + lean * u ** 1.6, 63 - j, 'pe_marram', whole(s - 2.2 * (1 - u), 1))


def nest(T, P, p):
    """The pole, the heap of sticks that lies on its top, the chicks and the adult that stays; p: 0 to 23."""
    x, y = P['nest']                                                          # the pole's first column, the row the birds' feet stand on
    for r in range(y + 3, P['pole']):
        T.dot(x, r, 'pe_trail_timber', 2.2)
        T.dot(x + 1, r, 'pe_trail_timber', 5.4)
    up = 1 <= p <= 12
    T.sprite(CHICKS['up' if up else 'down'], x - 4, y, dict(s=('pe_trail_osprey', 9.2), k=('pe_trail_osprey', 1.0)))
    T.sprite(PERCHED['look' if up else 'rest'], x + 1, y, BIRD)
    if 2 <= p <= 9:
        T.sprite(FISH[1:3], x - 8, y, BIRD)
        T.sprite(FEEDING['bite' if p in (4, 5, 8) else 'bent'], x - 11, y, BIRD)
    T.sprite(NEST, x - 7, y + 5, dict(t=('pe_trail_stick', 7.4), b=('pe_trail_stick', 5.0), k=('pe_trail_stick', 1.6)))


def mate(T, P, p):
    """The second osprey: in from the left with the fish, at the nest from pose 2 to 9, away to the left with empty feet, and in again as the loop ends. P['mate']: {pose: (column, top row, drawing, 1 with the fish)}."""
    if p in P['mate']:
        x, y, pose, fish = P['mate'][p]
        rows = OSPREY[pose]
        T.sprite(rows, x, y + len(rows) - 1, BIRD, flip=10 <= p < 18)
        if fish:
            held = FISH[:P['fish']]
            T.sprite(held, x, y + len(rows) + len(held) - 1, BIRD)


# ---- the picture

BELT = 'rsrsrrqrsrrqqrsrqrsrrqpppkkkkkkkppqrqrsrqqrqrsrrqrrsrrrrrrrrrrrr'
PLAN = {
    True: dict(deck=33, line=52, far=46, rail=9, brace=3, press=2.55, size=14, fish=3, party=[(0, 35, 0), (1, 14, 1), (2, -20, 0)],
               sky=[(0, 0.0), (8, 1.0), (16, 2.5), (24, 4.0), (32, 5.5), (40, 7.0)], cloud=[(3, 5, 4), (10, 4, 4), (16, 6, 3)], base=8, banks=((10, 14), (53, 49)), rise=(5, 3, 4, 5),
               bush=[(-1, 46), (5, 47), (10, 51), (15, 56), (20, 64)], roses=[(2, 48, 0), (9, 54, 1), (0, 57, 2)], buds=[(8, 49), (15, 61)],
               marsh=[(44, 4, 2, 5.0), (47, 7, -2, 6.0), (48, 5, 3, 5.0), (51, 10, 2, 6.6), (52, 6, -2, 5.0), (55, 8, 3, 6.0), (56, 13, -2, 6.8), (59, 7, 2, 5.2), (60, 11, 3, 6.4), (63, 14, -3, 6.8), (63, 8, 0, 5.2)],
               nest=(55, 14), pole=38,
               mate={19: (-2, 11, 'low', 1), 20: (5, 10, 'glide', 1), 21: (13, 8, 'low', 1), 22: (21, 6, 'up', 1), 23: (27, 5, 'low', 1), 0: (34, 4, 'glide', 1), 1: (39, 5, 'flare', 0),
                     10: (36, 3, 'up', 0), 11: (28, 3, 'glide', 0), 12: (19, 5, 'up', 0), 13: (10, 9, 'glide', 0), 14: (1, 11, 'low', 0), 15: (-8, 11, 'glide', 0)}),
}
PLAN[False] = dict(PLAN[True], deck=49, line=60, far=57, rail=8, brace=2, press=3.0, size=12, fish=3, party=[(0, 22, 0), (1, 4, 1), (2, -30, 0)], sky=[(0, 0.8), (14, 1.0), (23, 1.75), (30, 3.0), (40, 4.75), (50, 6.5)],
                   cloud=[(1, 23, 4), (6, 24, 3)], base=26, rise=(5, 5, 5, 5),
                   bush=[(-1, 52), (6, 53), (11, 57), (16, 64)], roses=[(1, 55, 0), (9, 58, 2)], buds=[(8, 54)],
                   marsh=[(48, 4, 2, 5.4), (51, 6, -2, 6.4), (52, 4, 3, 5.0), (55, 7, 2, 6.6), (58, 8, -2, 6.8), (59, 5, 2, 5.2), (62, 9, -2, 6.6), (63, 6, 0, 5.2)],
                   nest=(55, 33), pole=52,
                   mate={19: (-2, 28, 'glide', 1), 20: (6, 28, 'low', 1), 21: (14, 28, 'low', 1), 22: (21, 28, 'glide', 1), 23: (28, 28, 'low', 1), 0: (34, 28, 'glide', 1), 1: (39, 28, 'low', 0),
                         10: (36, 28, 'low', 0), 11: (28, 28, 'glide', 0), 12: (19, 28, 'low', 0), 13: (10, 28, 'glide', 0), 14: (1, 28, 'low', 0), 15: (-8, 28, 'glide', 0)})


def scene(art, k=0):
    """The whole picture at frame k. The still picture is also painted without its movers, and only its own small plus shapes are broken, so that a wheel passing a post stays whole."""
    P, p, fly = PLAN[art], k // 2, (k + 1) // 2 % 24

    def painted(movers):
        T = Tones()
        sky(T, P['sky'])
        cloud(T, P['cloud'], P['base'])
        far_shore(T, P)
        S = Tones()                                                            # what stands at the water
        trestle(S, P)
        for side in (-1, 1):
            bank(S, P, side)
        W = Tones()
        over(W, S)
        if movers:
            riders(W, P, k)
        river(T, P, p, W)
        rail(T, P)
        if movers:
            riders(T, P, k)
        over(T, S)
        nest(T, P, fly)
        if movers:
            mate(T, P, fly)
        marsh(T, P)
        rosebush(T, P)
        return T
    T, U = painted(True), painted(False)
    names, step = np.array(U.names), U.step.copy()
    was = names[U.name]
    uncross(U)
    now = np.array(U.names)[U.name]
    for y, x in zip(*np.where((was != now) | (step != U.step))):
        if T.names[T.name[y, x]] == was[y, x] and T.step[y, x] == step[y, x]:
            T.dot(x, y, now[y, x], U.step[y, x])
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cyclists')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('pe_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
