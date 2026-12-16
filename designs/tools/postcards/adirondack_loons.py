"""adirondack-loons: a loon carries her chick across a misty Adirondack lake at dawn.

The picture. The first of the sun shows behind the shoulder of a near hill; three rounded blue mountains stand beyond a low far shore, their feet in level layers of mist. The lake is still: apricot
and rose under the far shore, lilac in the middle, deep blue-green near us. On it, low in the water and in clean profile, a loon swims left with one brown downy chick on her back, the long V of her
wake crossing the dark reflections behind her. On the right, under tall wind-shaped white pines, an open log lean-to with a small campfire and a red canoe pulled up on the stones.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: she glides, the chick up. She glides on, 3 px more; her wake thins away as she stops; she lifts her head and calls, and one
soft ring spreads from her breast; the chick settles; she drifts back 6 px while it naps, then swims again and the chick looks up. The mist slides a few pixels out and back, the fire breathes, a thread of smoke
climbs.

How the loop closes: every mover returns to its own place. She leaves by as many pixels as she drifts back, the mist slides on one sine, the fire and the smoke repeat every 16 poses.

The face. The pines and the lean-to keep to the right side column; the clock and the date lie on plain sky from blue to rose, every step safe for the series' day pair; the smoke stays below row 28.
The loon is drawn again for it, a little smaller.

Helpers that others may want: LOON and CHICK (three poses each, two sizes), LEANTO, CANOE, pine (a white pine from hand-laid boughs), mist (level sliding layers with a soft crest), wake, ring.
The colour ramps and the painting helpers are the opener's (brooklyn_bridge_dawn.py).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'adirondack-loons'
FRAMES, SPEED = 48, 200
META = {"title": "Adirondack Morning", "category": "nature",
        "description": "A loon carries her chick across a misty Adirondack lake at dawn, past dark pines, a log lean-to with a small campfire and a red "
                       "canoe pulled up on the stones. #newyork #loon #pixelart"}
TEXT = ('#43102A', '#062C3C')         # the New York series' day pair: a wine-brown clock and a harbour-teal date

# Ramps: shadow .. full light, 11 steps (0-10). The New York series' own, then this lake's.
pk.register_ramps({
    # sunrise and day sky: harbour blue (0-1), clear blue (2-3), lilac (4), rose (5-6), apricot (7-8), pale gold (9-10)
    'ny_sky': pk.make_ramp(['#6888CA', '#98B0E0', '#CCC0E0', '#F4BCC0', '#FFCC9C', '#FFEEBC']),
    # mist and far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ny_mist': pk.make_ramp(['#5474AC', '#8098CC', '#AEB8E0', '#D6CCE4', '#F6DCD4', '#FFF2DC']),
    # deep upstate forest: blue-black (0-1), pine (2-4), forest green (5-6), sunlit green (7-8), gold edge (9-10)
    'ny_forest': pk.make_ramp(['#0A1C3C', '#0E3C48', '#14604C', '#34884A', '#84B850', '#ECE48C']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # lamps and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ny_lamp': pk.make_ramp(['#301648', '#782C50', '#C85240', '#F8943C', '#FFD068', '#FFF6D0']),
    # pale stone and granite: violet shade (0-2), mauve (3-4), rose stone (5-6), honey (7-8), sunlit cream (9-10)
    'ny_stone': pk.make_ramp(['#3A2C64', '#64487E', '#9A688A', '#D0927E', '#F6C07C', '#FFECB4']),
    # this lake at dawn: deep blue-green (0-2), teal (3-4), lilac (5-6), rose (7-8), apricot shine (9-10)
    'ny_adirondack_lake': pk.make_ramp(['#0B2440', '#12495E', '#3B7C98', '#9AA0CA', '#F0B6BC', '#FFD8A8']),
    # brown down of a young loon: dark umber (0-3), warm brown (4-6), buff (7-8), lit tips (9-10)
    'ny_adirondack_down': pk.make_ramp(['#24121E', '#4A2624', '#7C4630', '#B47848', '#F0BC7C', '#FFE4B4']),
})
FINE = ('ny_sky',)                    # laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (-0.94, -0.34)                  # toward the sun: low on the left, behind the far hills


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


# ---- the loon and the chick, drawn by hand, facing left. k black, m its blue sheen, e red eye, g bill, G its lit upper edge, w white, v white in shade, d the back, c a check, r the sun along the back

LOON = {
    True: {'swim': ['.......kkk',
                    '.....kkmmkk',
                    '.....kekkkkk',
                    'GGGGGkkkkkkk',
                    '..gggkkkkkkk',
                    '......kkkkkk',
                    '.......kkkkk',
                    '.......wkwkw....rrrr',
                    '.......wkwkw.rrrddddrr',
                    '......wkkkkkcdcdcdcdcdrr',
                    '.....wwwkkddddddddddddddr',
                    '.....wwwwkdcdcdcdcdcdcdddd',
                    '.....wwwwwddddddddddddddd',
                    '......vwwwwvvddddddddd'],
           'lift': ['.......kkk',
                    'GG...kkmmkk',
                    '.gGGGkekkkkk',
                    '...ggkkkkkkk',
                    '......kkkkkk',
                    '.......kkkkk',
                    '.......kkkkk',
                    '.......kkkkk',
                    '.......wkwkw....rrrr',
                    '.......wkwkw.rrrddddrr',
                    '......wkkkkkcdcdcdcdcdrr',
                    '.....wwwkkddddddddddddddr',
                    '.....wwwwkdcdcdcdcdcdcdddd',
                    '.....wwwwwddddddddddddddd',
                    '......vwwwwvvddddddddd'],
           'call': ['..G',
                    '..GG...kk',
                    '...GG.kmkk',
                    '...gGGekkkk',
                    '....gkkkkkkk',
                    '.....gkkkkkk',
                    '......kkkkkk',
                    '.......kkkkk',
                    '.......kkkkk',
                    '.......wkwkw....rrrr',
                    '.......wkwkw.rrrddddrr',
                    '......wkkkkkcdcdcdcdcdrr',
                    '.....wwwkkddddddddddddddr',
                    '.....wwwwkdcdcdcdcdcdcdddd',
                    '.....wwwwwddddddddddddddd',
                    '......vwwwwvvddddddddd']},
    False: {'swim': ['......kkk',
                     '....kkmkkk',
                     '....kekkkk',
                     'GGGGkkkkkk',
                     '..ggkkkkkk',
                     '.....kkkkk',
                     '......wkwk....rrr',
                     '......wkwk.rrrdddrr',
                     '.....wkkkkdcdcdcdcdr',
                     '....wwwkkdddddddddddr',
                     '....wwwwkdcdcdcdcdcddd',
                     '.....vwwwvvdddddddd'],
            'lift': ['......kkk',
                     'GG..kkmkkk',
                     '.gGGkekkkk',
                     '..ggkkkkkk',
                     '.....kkkkk',
                     '......kkkk',
                     '......kkkk',
                     '......wkwk....rrr',
                     '......wkwk.rrrdddrr',
                     '.....wkkkkdcdcdcdcdr',
                     '....wwwkkdddddddddddr',
                     '....wwwwkdcdcdcdcdcddd',
                     '.....vwwwvvdddddddd'],
            'call': ['.G',
                     '.GG...kk',
                     '..GG.kmkk',
                     '..gGGekkkk',
                     '...gkkkkkk',
                     '....gkkkkk',
                     '......kkkk',
                     '......kkkk',
                     '......wkwk....rrr',
                     '......wkwk.rrrdddrr',
                     '.....wkkkkdcdcdcdcdr',
                     '....wwwkkdddddddddddr',
                     '....wwwwkdcdcdcdcdcddd',
                     '.....vwwwvvdddddddd']},
}
LOON_INKS = dict(k=('ny_iron', 0.4), m=('ny_iron', 3.0), e=('ny_tomato', 5.5), g=('ny_iron', 2.4), G=('ny_iron', 4.4), w=('ny_white', 7.4), v=('ny_white', 4.0), d=('ny_iron', 0.8), c=('ny_white', 6.4),
                 r=('ny_sky', 8.2))
# the chick: o dark down, s brown, a lit down, b buff breast, e eye, n bill. Up, half down, settled with her head on her back
CHICK = {True: [['.asa', 'nbeso..', '.bssooo', '.bbssooo', '..bssoo'], ['.asa', 'nbesooo', '.bbssooo', '..bssoo'], ['.aasaoo', 'nbessooo', '..bssoo']],
         False: [['.asa', 'nbes..', '.bssoo', '.bbssoo'], ['.asaoo', 'nbessoo', '.bbssoo'], ['.assoo', 'nbbssoo']]}
CHICK_INKS = dict(o=('ny_adirondack_down', 2.0), s=('ny_adirondack_down', 4.2), a=('ny_adirondack_down', 7.4), b=('ny_adirondack_down', 6.6), e=('ny_adirondack_down', 0.2), n=('ny_iron', 1.6))

# an open log lean-to: R sunlit roof edge, r roof, q roof in shade, p front post, i the dark inside, j inside lit by the fire, l a log, t the log below it, s the long front log
LEANTO = {True: ['....RRRR',
                 '..RRrrrrRRR',
                 'RRrrrrrrrrrRRR',
                 'qqqqqrrrrrrrrrRR',
                 'piiiipqqqrrrrrrrRR',
                 'piiiiplllqqqrrrrrr',
                 'pjiiiptttttttqqqrr',
                 'phjiipllllllllllll',
                 'phhjiptttttttttttt',
                 'sssssslllllllllllt'],
          False: ['...RRR',
                  '.RRrrrRR',
                  'RrrrrrrrRR',
                  'qqqqrrrrrrRR',
                  'piiipqqrrrrrR',
                  'piiiplllqqrrr',
                  'pjiipttttttqq',
                  'phjipllllllll',
                  'ssssstttttttt']}
LEANTO_INKS = dict(R=('ny_stone', 7.6), r=('ny_stone', 4.2), q=('ny_wood', 1.4), p=('ny_wood', 6.6), i=('ny_lamp', 0.6), j=('ny_lamp', 2.6), h=('ny_lamp', 4.6), l=('ny_wood', 5.4), t=('ny_wood', 3.8),
                   s=('ny_wood', 7.4))

# the canoe, pulled up, its bow to the water: g sunlit gunwale, h the dark inside, u hull, U its lit flank, d hull in shade
CANOE = {True: ['...............gg',
                'gg..........ggguu',
                'uUgggggggggghuuu',
                '.uUUUUUUuuuuuuu',
                '..ddddddddddd'],
         False: ['............gg',
                 'gg.......gguu',
                 'uUggggggguuu',
                 '.dddddddddd']}
CANOE_INKS = dict(g=('ny_wood', 8.6), h=('ny_wood', 2.0), u=('ny_tomato', 3.4), U=('ny_tomato', 5.2), d=('ny_tomato', 1.4))


# ---- the place

def hill(T, pts, step, foot, rim=1.2, ramp='ny_mist'):
    """A far rounded mountain: one flat blue with two broad soft folds, a warm row along the side of its crest that faces the sun, paler toward the mist at its foot."""
    top = np.round(curve(pts, XX))
    on = (YY >= top) & (YY <= foot) & (XX >= pts[0][0]) & (XX <= pts[-1][0])
    deep = (YY - top) / np.maximum(1, foot - top)
    fold = (vn(XX + 0.9 * YY, YY * 0.5, 7.0, int(pts[0][1]) + 3) > 0.56) * 0.5
    T.put(on, ramp, whole(step + fold + 1.6 * deep ** 2, 2))
    T.put(on & (YY == top) & (np.gradient(curve(pts, XX), axis=1) < 0.12), ramp, step + rim)


def pine(T, x, top, foot, lean, boughs, step=1.6, trunk=2.0):
    """A tall white pine shaped by the wind: a bare trunk leaning a little and flat plumes of needles laid by hand at unlike heights, (row, reach left, reach right, depth), each ragged below,
    rising toward its tip and lit along its upper left."""
    mid = x + lean * (foot - YY) / (foot - top)
    wide = 0.45 + 0.75 * np.clip((YY - top) / (foot - top), 0, 1)
    T.put((np.abs(XX - mid) <= wide) & (YY > boughs[0][0]) & (YY <= foot), 'ny_wood', np.where(XX < mid - 0.1, trunk + 1.6, trunk - 0.8))
    for i, (row, a, b, deep) in enumerate(boughs):
        c = x + lean * (foot - row) / (foot - top)
        u = np.where(XX < c, (c - XX) / max(a, 0.1), (XX - c) / max(b, 0.1))
        rise = 1.6 * u ** 2
        up = deep * np.clip(1 - u ** 2, 0, 1) ** 0.75 * (0.6 + 0.8 * vn(XX, 0 * XX, 2.2, 7 * i + int(x)))
        low = 0.3 + 1.5 * (vn(XX, 0 * XX, 1.5, 11 * i + 5 + int(x)) - 0.35)
        on = (u <= 1) & (YY >= np.round(row - rise - up)) & (YY <= np.round(row - rise + low * (1 - 0.6 * u)))
        lit = (YY <= np.round(row - rise - up) + (XX < c)) * np.where(XX < c, 1.6, 0.8)
        T.put(on, 'ny_forest', whole(step + lit - 0.7 * (YY > row - rise), 2))


def wood(T, line, foot, step=0.8, seed=3):
    """The dark wood behind: one mass of overlapping pointed and rounded crowns under a hand-laid skyline."""
    top = np.interp(XX, *zip(*line)) + 3.4 * (vn(XX, 0 * XX, 2.1, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot) & (XX >= line[0][0])
    T.put(on, 'ny_forest', whole(step + 1.2 * (YY <= np.round(top)) + 0.8 * (vn(XX, YY, 2.6, seed + 5) > 0.6), 2))


def stones(T, rocks):
    """Small worn shore stones: (x, row, half width, half height, step), lit at the upper left, dark at the waterline."""
    for x, y, rx, ry, s in rocks:
        ux, uy = (XX - x) / rx, (YY - y) / ry
        on = np.abs(ux) ** 2.2 + np.abs(uy) ** 2.2 <= 1
        T.put(on, 'ny_stone', np.where(ux * SUN[0] + uy * -0.7 > 0.3, s + 2.4, np.where(uy > 0.35, s - 1.6, s)))


def mist(T, banks, p):
    """Level layers of mist: (row, from column, to column, depth above, depth below, step, how far it slides, seed), far ones first. Pale and warm along the crest, lilac beneath, with a low uneven
    top and thin ends; each slides a few pixels out and back once a loop."""
    for row, a, b, up, low, step, slide, seed in banks:
        x = XX - round(slide * math.sin(2 * math.pi * p / BEATS))
        u = np.clip((x - a) / (b - a), 0, 1)
        end = np.clip(np.sin(math.pi * u) * 3.2, 0, 1)
        h = np.round(up * end * (0.35 + 0.9 * vn(x, 0 * x, 6.5, seed)))
        f = np.round(low * end * (0.35 + 0.9 * vn(x, 0 * x, 5.0, seed + 20)))
        on = (u > 0) & (u < 1) & (YY >= row - h) & (YY <= row + f) & (end > 0.12)
        T.put(on, 'ny_mist', whole(step - 1.7 * np.clip((YY - row + h) / np.maximum(1, h + f), 0, 1), 2))
        T.put(on & (YY == row - h) & (h > 0), 'ny_mist', step - 2.6)            # a thin lilac edge, so that the crest is soft


PLAN = {
    True: dict(
        sky=[(0, 2.0), (7, 3.75), (13, 5.5), (18, 7.25), (24, 8.75)], glow=(9, 20, 17, 1.3, 0.6), sun=(8.6, 19.6, 3.0),
        hills=[([(-2, 20), (5, 20), (12, 17.4), (18, 14.4), (23, 13.6), (28, 15), (36, 19.5), (46, 24)], 2.6), ([(-2, 15.6), (2, 16.4), (7, 20), (12, 23.6), (19, 27)], 1.6), ([(16, 27), (23, 23.6), (30, 20), (36, 19), (43, 21), (52, 26)], 1.0)],
        far=30, line=[(-1, 25), (5, 25.6), (11, 26.4), (18, 26.6), (26, 26), (34, 25), (44, 24)],
        bands=[(30, 8.8), (33, 8.0), (36, 7.2), (39, 6.4), (42, 5.4), (46, 4.4), (50, 3.4), (54, 2.6), (59, 1.8)],
        wood=[(37, 32), (39, 28), (42, 23), (46, 20), (51, 18), (57, 19), (64, 17)], ground=33,
        water=[(35, 32.6), (40, 34), (46, 37), (53, 39), (64, 41.6)],
        pines=[(62, 6, 34, 1.5, [(8, 1, 2, 1.4), (11, 4, 4, 2), (15, 7, 3, 2.2), (19, 5, 4, 2), (23, 8, 3, 2)], 0.8),
               (53, 0, 32, -2.5, [(1.6, 1.4, 1.2, 1.2), (4, 4, 1.6, 1.6), (7, 2, 5, 1.8), (10, 7, 2, 2), (13, 3, 7, 2), (16.4, 9, 2, 2.2), (20, 5, 6, 2)], 1.4),
               (45, 13, 32, -1, [(15, 1.6, 1, 1.2), (18, 4, 1.4, 1.4), (21, 2, 4, 1.6), (24.4, 5, 3, 1.8)], 1.2)],
        leanto=(46, 33), fire=(43, 34), canoe=(39, 38), smoke=(42, 30, 9, 5),
        stones=[(37, 33, 1.6, 1, 4), (57, 38.6, 2.4, 1.4, 4.4), (61.4, 39.8, 2.6, 1.8, 3.6), (53.6, 38.4, 1.6, 1, 5)],
        path=[(32, [(5, 8)], 9.4), (34, [(8, 5), (3, 3)], 9.2), (36, [(6, 6)], 9.0)],
        mist=[(27, -22, 50, 3.2, 1.0, 8.4, 3, 2), (29, -16, 34, 2.0, 1.0, 9.2, 4, 5), (29, 20, 62, 1.8, 1.2, 8.8, -4, 14), (33, 14, 50, 1.0, 0.8, 8.8, 4, 9)],
        loon=(8, 53), chick=(16, 46)),
    False: dict(
        sky=[(0, 1.5), (8, 2.75), (16, 4.0), (24, 5.75), (28, 7.25), (33, 8.75)], glow=(9, 30, 15, 1.2, 0.5), sun=(9, 29.4, 2.8),
        hills=[([(-2, 30), (6, 30), (12, 28), (18, 26.2), (23, 26), (29, 27.4), (37, 30.6), (48, 34)], 2.6), ([(-2, 26.6), (2, 27.4), (7, 30), (12, 32.6), (19, 35)], 1.6), ([(16, 35), (23, 32.6), (30, 30), (36, 29), (43, 31), (52, 35)], 1.0)],
        far=38, line=[(-1, 34), (5, 34.4), (11, 35), (18, 35), (26, 34.6), (34, 34), (48, 33)],
        bands=[(38, 8.8), (40, 8.0), (43, 7.2), (46, 6.4), (48, 5.4), (51, 4.4), (55, 3.4), (59, 2.6)],
        wood=[(43, 38), (45, 35), (48, 31), (52, 28), (57, 26), (64, 24)], ground=39,
        water=[(42, 39), (46, 42), (53, 43.4), (64, 45.4)],
        pines=[(63, 9, 40, 0, [(11, 1, 1, 1.2), (14, 3, 3, 1.8), (18, 5, 3, 2), (22, 3, 3, 2), (26, 6, 3, 2)], 0.8), (57, 3, 39, -2, [(5.6, 1.2, 1, 0.5), (7, 3, 1.4, 1.4), (10, 2, 4, 1.6), (13.4, 6, 1.6, 1.8), (17, 2, 5, 1.8), (20.4, 6, 2, 2), (25, 3, 5, 1.8)], 1.4),
               (49, 26, 39, -0.5, [(28, 1, 1, 1), (30.6, 3, 1, 1.2), (33.4, 2, 3, 1.4)], 1.2)],
        leanto=(51, 40), fire=(48, 40), canoe=(44, 44), smoke=(48, 36, 29, 4),
        stones=[(43.6, 39.4, 1.5, 1, 4), (58, 43.4, 2, 1.2, 4.4), (62, 44.4, 2, 1.5, 3.6)],
        path=[(40, [(6, 7)], 9.4), (42, [(9, 4), (3, 3)], 9.2), (44, [(6, 5)], 8.8)],
        mist=[(35, -22, 54, 2.6, 0.8, 8.4, 3, 2), (37, -16, 36, 1.8, 1.0, 9.2, 4, 5), (37, 20, 66, 1.6, 1.0, 8.8, -4, 14), (41, 16, 54, 0.9, 0.7, 8.8, 4, 9)],
        loon=(8, 59), chick=(13, 53)),
}
_STILL = {}


def still(art):
    """What never moves: (sky, hills and water; the shore with its trees, lean-to, canoe and stones)."""
    if art in _STILL:
        return _STILL[art]
    P, A, B = PLAN[art], Tones(), Tones()
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r, up, flat = P['glow']
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    A.put(YY < N, 'ny_sky', whole(np.clip(s, 0, 9.8), 4))
    x, y, r = P['sun']
    A.put(np.hypot(XX - x, YY - y) <= r, 'ny_sky', 10)     # the first of the sun, behind the shoulder of the near hill
    for pts, step in P['hills']:
        hill(A, pts, step, P['far'] - 1)
    haze = whole(6.6 + 1.2 * vn(XX, 0 * XX, 9.0, 6), 2)
    line = np.round(np.interp(XX, *zip(*P['line'])) + 2.6 * (vn(XX, 0 * XX, 2.0, 8) - 0.5))
    A.put((YY >= line) & (YY < P['far']), 'ny_mist', 0.2 + 0.8 * (YY == line))
    A.put((YY >= P['far'] - 2) & (YY < P['far']), 'ny_mist', haze)
    far = P['far']
    s = np.full((N, N), float(P['bands'][0][1]))
    for row, step in P['bands'][1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, 2) > 0.55), step, s)
    water_ = YY >= far
    # the hills turned over in the lake, softer, their edges slipped in pairs of rows
    up = np.clip(2 * far - 1 - YY, 0, N - 1).astype(int)
    slip = np.array([0, 0, 1, 1, -1, -1, 2, 2, 0, 0, -2, -2])[((YY - far) % 12).astype(int)]
    name = A.name[up, np.clip(XX + slip, 0, N - 1).astype(int)]
    for ramp, less in (('ny_mist', 1.4),):
        s = np.where(water_ & (name == A.index(ramp)), s - less * np.clip(1.3 - (YY - far) / 22, 0.3, 1), s)
    A.put(water_, 'ny_adirondack_lake', whole(np.clip(s, 0, 9.6), 2))
    for y, marks, step in P['path']:                       # the sun's first light on the water
        for x, long in marks:
            for q in range(x, x + long):
                A.dot(q, y, 'ny_adirondack_lake', step)

    wood(B, P['wood'], P['ground'])
    for x, top, foot, lean, boughs, step in P['pines']:
        pine(B, x, top, foot, lean, boughs, step)
    top = P['pines'][1]
    tip = int(round(top[0] + top[3]))
    B.put((XX == tip) & (YY >= top[1]) & (YY <= top[1] + 3), 'ny_forest', 1.6)     # one clean tip on the tallest pine
    for _ in range(4):                                     # close the small holes between the plumes: four sides of wood make a window
        on = np.pad(B.step >= 0, 4, mode='edge')
        near = [np.any([on[4 + j * dy:4 + j * dy + N, 4 + j * dx:4 + j * dx + N] for j in (1, 2)], axis=0) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        B.put((B.step < 0) & np.all(near, axis=0), 'ny_forest', 0.8)
    edge = np.round(curve(P['water'], XX))
    land = (XX >= P['water'][0][0]) & (YY <= edge) & (YY >= P['ground'] - 1 + (XX < P['water'][0][0] + 2))
    B.put(land, 'ny_stone', whole(3.2 + 2.0 * (vn(XX * 0.6, YY, 1.6, 4) > 0.55) - 0.8 * (YY == edge), 2))
    B.put(land & (YY <= P['ground']) & (XX > P['water'][0][0] + 4), 'ny_forest', 1.6)
    x, foot = P['leanto']
    B.sprite(LEANTO[art], x, foot, LEANTO_INKS)
    stones(B, P['stones'])
    x, foot = P['canoe']
    B.sprite(CANOE[art], x, foot, CANOE_INKS)
    uncross(B)
    # the shore turned over in the lake: each column about its own waterline, deep green, broken into level strands
    for y in range(N):
        for x in range(N):
            e = int(edge[y, x])
            if x >= P['water'][0][0] and y > e:
                d = y - e
                q = min(N - 1, max(0, x + int(slip[min(N - 1, far + d - 1), 0])))
                src = e - int(round(d * 1.15))
                if d == 1:
                    A.dot(x, y, 'ny_adirondack_lake', 0.8)
                elif src >= 0 and B.step[src, q] >= 0:
                    n = B.names[B.name[src, q]]
                    t = {'ny_forest': 1.0, 'ny_wood': 2.0, 'ny_stone': 3.4, 'ny_tomato': 2.4}.get(n, 2)
                    A.dot(x, y, 'ny_adirondack_lake', t + (1.0 if vn(x / 6.0, y, 1.0, 9) > 0.66 else 0))
    _STILL[art] = A, B
    return _STILL[art]


# ---- what is alive

GLIDE = [3, 3, 4, 4, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0, 1, 1, 2, 2]     # how far she has gone at each pose
HEAD = {8: 'lift', 14: 'lift'} | {p: 'call' for p in range(9, 14)}
WAKE = [1, 1, 1, 1, 1, 1, .9, .8, .65, .5, .4, .3, .2, .1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, .15, .3, .5, .65, .8, .9]     # how strong her wake is


def chick_pose(p):
    """Up at frame 0, settled while she drifts back, half up in between."""
    return 2 if 19 <= p <= 26 else 1 if p in (18, 27) else 0


def wake(T, x, foot, wide, art, p):
    """The long V behind her: two thin lines that part slowly, one from under her breast toward us and one from behind her tail, light over dark, breaking up with distance."""
    on = WAKE[p]
    if on <= 0:
        return
    for side, start, slope in ((-1, wide - 1, 0.13), (1, 9, 0.16)):
        for q in range(start, N - x):
            y = foot + (2 if side > 0 else -1) + int(math.floor(side * slope * (q - start) + 0.5))
            if (q + 4 * side) % 13 < 11 - (q - start) // 11:
                T.lift(x + q, y, 3.4 * on * (1 - (q - start) / 70))
                T.lift(x + q, y + 1, -0.9 * on)


def ring(T, cx, cy, t):
    """One soft ring from her breast: the near and the far arc only, growing and fading."""
    rx, ry = 13 + 16 * t, 1.6 + 3.8 * t
    for q in range(-int(rx), int(rx) + 1):
        u = q / rx
        if abs(u) < 0.8:
            h = ry * (1 - 0.3 * u * u)
            T.lift(cx + q, cy + h, 3.8 * (1 - t) ** 0.7)
            T.lift(cx + q, cy - h, 3.0 * (1 - t) ** 0.7)


def lift(self, x, y, up):
    """Raise the lake's tone at one pixel, on its own ramp."""
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N and self.name[y, x] == self.index('ny_adirondack_lake'):
        self.step[y, x] = min(9.4, max(0.2, self.step[y, x] + up))


Tones.lift = lift


def loon(T, art, p):
    P = PLAN[art]
    x0, foot = P['loon']
    x = x0 + 3 - GLIDE[p]
    rows = LOON[art][HEAD.get(p, 'swim')]
    wide = max(map(len, rows))
    swim = LOON[art]['swim']
    # her reflection: the drawing turned over and squashed, darker, its rows slipped and broken
    for j, src in enumerate((1, 2, 4, 6, 7, 9, 10, 11)):
        row = swim[len(swim) - 1 - src] if src < len(swim) else ''
        for i, ch in enumerate(row):
            if ch != '.' and ch not in 'Gg' and (i + j * 3) % 7 < 7 - j // 2:
                T.dot(x + i + (0, 0, 1, 1, -1, -1, 1, 1)[j], foot + 1 + j, 'ny_adirondack_lake', 6.0 - 0.3 * j if ch in 'wv' else 0.5 + 0.12 * j)
    wake(T, x, foot, wide, art, p)
    if 11 <= p <= 18:
        ring(T, x + (14 if art else 12), foot, (p - 10) / 8)
    cx, cfoot = P['chick']
    T.sprite(rows, x, foot, LOON_INKS)
    T.sprite(CHICK[art][chick_pose(p)], x + cx - 2, cfoot + 1, CHICK_INKS)


def fire(T, art, p):
    """The small campfire: two flames of unlike height that breathe, their light on the stones and the front logs, and a thread of smoke that thins out as it climbs."""
    x, foot = PLAN[art]['fire']
    a = 0.5 + 0.5 * math.sin(2 * math.pi * p / 16)
    b = 0.5 + 0.5 * math.sin(2 * math.pi * p / 16 + 2)
    for dx, dy, s in ((-2, 0, 2.6), (2, 0, 2.6), (-1, 0, 5.0 + a), (0, 0, 8.4 + 0.8 * a), (1, 0, 5.4 + b), (0, -1, 7.4 + a), (-1, -1, 4.4 + b), (0, -2, 5.0 + 1.4 * a), (1, -1, 3.6 + 1.4 * b)):
        T.dot(x + dx, foot + dy, 'ny_lamp', s)
    for dx, dy, up in ((-3, 1, 1), (-2, 1, 2), (-1, 1, 2.6), (0, 1, 3), (1, 1, 2.6), (2, 1, 2), (3, 1, 1.4)):
        y, q = foot + dy, x + dx
        if T.names[T.name[y, q]] == 'ny_stone':
            T.step[y, q] = min(9, T.step[y, q] + up * (0.7 + 0.3 * a))
    x, low, high, drift = PLAN[art]['smoke']
    for y in range(low, high - 1, -1):
        u = (low - y) / max(1, low - high)
        q = x + 0.5 - drift * u ** 0.8 + (0.4 + 1.0 * u) * math.sin(2 * math.pi * ((y + p) / 16 + 0.1))
        q = math.floor(q)
        n, s = T.names[T.name[y, q]], T.step[y, q]
        T.dot(q, y, *(('ny_mist', 5.0 + 1.0 * u) if n == 'ny_sky' else ('ny_mist', min(9, s + 2.2)) if n == 'ny_mist' else ('ny_mist', 3.4 - 1.5 * u)))


def frame_at(p, art):
    P = PLAN[art]
    A, B = still(art)
    T = Tones()
    over(T, A)
    M = Tones()
    mist(M, P['mist'][:2], p)
    over(T, M)
    over(T, B)
    M = Tones()
    mist(M, P['mist'][2:], p)
    over(T, M, (T.name == T.index('ny_adirondack_lake')))
    fire(T, art, p)
    loon(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'loon')


if __name__ == '__main__':
    skies = {'dawn': [(y, pk.shade('ny_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
