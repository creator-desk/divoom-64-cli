"""virginia-city-boardwalk: an empty old boardwalk street in Montana under towering storm clouds, with a tumbleweed and a cat in a window, on a 64x64 LED panel.

The picture. A dry afternoon with the sun low on the left. Four wooden shops stand side by side, each with a tall flat front wall that hides a lower roof: silver-grey boards, oxblood, a low teal one with a raised middle, a tall ochre one under a
low gable. Their paint is worn and every board is blank. One porch roof on evenly spaced posts and one boardwalk run along all of them, level from end to end. Behind are dry gold hills, and over the hills a thunderhead, cream and apricot where
the sun reaches it and blue-violet at its foot. Nobody is about. One window is lit, and a dark cat sits in it. A tumbleweed lies in the dusty street. The buildings follow the common pattern of the old wooden shops of Virginia City and Nevada City,
Montana, and are no one of them.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The wind rises and lifts a little dust. The tumbleweed rocks, rolls off to the right in three hops past the shops and is gone; the cat's head follows it and the tip of
its tail curls; a loose shutter swings to and settles. The street is empty for a while. Then a last breath of wind brings the tumbleweed in from the left, and it comes to rest where it began, under the cat's eye. There is no lightning, and the clouds
stand still.

The face. The shops are lower, the tall ochre one fills the right column, and the cloud's even shade lies behind the clock. Nothing at x 10-54 above row 28 changes.

Ramps: the series' mt_* ramps, copied from going_to_the_sun.py, and this design's own, mt_ghost_*."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'virginia-city-boardwalk'
FRAMES, SPEED = 48, 200
META = {"title": "Ghost Town Afternoon", "category": "creative",
        "description": "A tumbleweed rolls past the empty boardwalk and weathered wooden shops of a Montana ghost town while a cat watches from a lit window and thunderheads stand over the hills. "
                       "#montana #ghosttown #pixelart"}
# the series' light pair, for dusk and night, here on the cloud's dark shade: a clock in warm cream and a date in apricot
TEXT_LIGHT = ('#FFF2D4', '#FFD0A0')
SHADE = 2.4                           # the step of mt_thunder that lies, quite even, behind the text

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # ---- the series' ramps, from going_to_the_sun.py
    # huge clear day: strong blue (0-2), azure (3-4), pale blue (5-6), pearl (7), apricot haze over the horizon (8-10)
    'mt_day': pk.make_ramp(['#2C7CDC', '#4C9EEC', '#7CC0F6', '#BEDCF4', '#FBDCC2', '#FFC890']),
    # thunderhead: slate blue (0-2), violet (3-4), mauve rose (5-6), peach (7-8), cream (9-10)
    'mt_thunder': pk.make_ramp(['#1E2A66', '#404890', '#7468B0', '#BE88B4', '#FCBC9C', '#FFF2D4']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mt_spruce': pk.make_ramp(['#071A3E', '#0A3852', '#125E5C', '#30866A', '#78B68A', '#CEE8BC']),
    # lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'mt_lamp': pk.make_ramp(['#1C1E5C', '#602A6C', '#C0504E', '#FF983C', '#FFD26C', '#FFF8D6']),
    # brown fur: bison, marmots, bark, brown hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    # ---- this design's own
    # weathered grey boards: ink violet (0-1), slate violet (2-3), silver mauve (4-5), warm silver (6-7), cream (8-10)
    'mt_ghost_silver': pk.make_ramp(['#231C4C', '#4A4070', '#807490', '#B8A8A4', '#E8D4B4', '#FFF4D4']),
    # worn ochre paint: plum (0-1), brown (2-3), ochre (4-5), gold ochre (6-7), straw (8-10)
    'mt_ghost_ochre': pk.make_ramp(['#3A1C48', '#744050', '#B4744C', '#DCA45C', '#F8D08C', '#FFF0C4']),
    # faded teal paint: ink blue (0-1), deep teal (2-3), dusty teal (4-5), pale teal (6-7), chalk (8-10)
    'mt_ghost_teal': pk.make_ramp(['#142050', '#224C6C', '#3E7E84', '#74AA9C', '#BCD4B4', '#F8F2D0']),
    # oxblood paint: ink plum (0-1), wine (2-3), oxblood (4-5), red clay (6-7), dusty rose (8-10)
    'mt_ghost_oxblood': pk.make_ramp(['#280E3C', '#581E46', '#943848', '#C05E50', '#E89C78', '#FFDCB4']),
    # old window glass: ink (0-2), storm blue (3-5), pale reflection (6-10)
    'mt_ghost_glass': pk.make_ramp(['#0E1038', '#20265C', '#3C4C8C', '#7088BC', '#B8C4DC', '#F4ECE0']),
    # the dusty street: violet shade (0-2), mauve brown (3-4), dusty tan (5-6), pale dust (7-8), cream dust (9-10)
    'mt_ghost_dust': pk.make_ramp(['#3A2A60', '#6A4A74', '#9C6E74', '#CC9C80', '#F0CC9C', '#FFF0CC']),
    # dry grass hills in low sun: plum (0-1), mauve brown (2-3), dusty gold (4-5), gold (6-7), pale straw (8-10)
    'mt_ghost_hill': pk.make_ramp(['#4A2C5C', '#8A5660', '#C08458', '#E8B062', '#FAD88E', '#FFF2C4']),
    # dry tumbleweed: ink plum (0-1), brown (2-3), tan (4-5), straw gold (6-7), pale straw (8-10)
    'mt_ghost_weed': pk.make_ramp(['#3C1C40', '#70383C', '#B07048', '#E4AC5E', '#FFE29A', '#FFF6D0']),
    # the tumbleweed's dry twigs: plum (0-1), umber (2-3), brown (4-5), dull tan (6-7), straw (8-10)
    'mt_ghost_twig': pk.make_ramp(['#2C1A36', '#553234', '#83563C', '#B98C56', '#D8B67C', '#E8D2A0']),
})
FINE = ('mt_day',)                     # ramps laid in quarter steps; the others in half steps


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='mt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the storm

def storm(T, heads, body, base, plain=None, seed=3):
    """The thunderhead. heads: hand-laid (column, row, radius, steps of light), far ones first, unlike in size; each is shaded as its own ball, cream toward the sun and violet away from it. body: a polygon of even shade that they grow out of.
    base: the row where the flat foot begins. plain: a mask that stays one even tone, for the text."""
    rough = 1.5 * (vn(XX, YY, 3.0, seed) - 0.5)
    T.put(poly(body, rough), 'mt_thunder', 2.4)
    for k, (x, y, r, light) in enumerate(heads):
        u, v = (XX - x) / r, (YY - y) / (0.92 * r)
        d = np.hypot(u, v) + 0.10 * (vn(XX, YY, 2.6, seed + k) - 0.5)
        e = np.hypot(u + 0.46, v + 0.50) + 0.16 * (vn(XX, YY, 3.0, seed + 20 + k) - 0.5)                  # rounds about the ball's own sunlit brow
        T.put(d < 1, 'mt_thunder', whole(np.clip(np.select([e < 0.46, e < 0.82, e < 1.12, e < 1.40], [9.2, 8.0, 6.6, 4.8], 3.2) + light, 2.4, 10), 2))
    here = T.name == T.index('mt_thunder')
    low = base + 1.6 * (vn(XX, 0 * XX, 6.0, seed + 5) - 0.5)
    T.step = np.where(here & (YY >= low), np.minimum(T.step, 2.4), T.step)
    T.step = np.where(here & (YY >= low + 3), np.minimum(T.step, 1.8), T.step)
    if plain is not None:
        T.step = np.where(here & plain, 2.4, T.step)


def hills(T, crest, spurs, trees, lit=6.2, seed=4):
    """Dry gold hills: one crest of (column, row) points, shaded folds as (polygon, step) and a few dark junipers (column, row)."""
    top = np.round(curve(crest, XX))
    T.put(YY >= top, 'mt_ghost_hill', whole(lit - 0.06 * (YY - top) + 0.9 * (vn(XX, YY * 2.0, 4.0, seed) - 0.5), 2))
    for pts, step in spurs:
        T.put(poly(pts) & (YY >= top), 'mt_ghost_hill', step)
    for x, y in trees:
        T.dot(x, y, 'mt_spruce', 2.6)
        T.dot(x + 1, y, 'mt_spruce', 1.4)


# ---- the buildings

def boards(T, x0, x1, top, foot, ramp, tone, seed=1, wear=1.0, flakes=True):
    """A wall of level boards from column x0 to x1, rows top to foot: each board is two lit rows over a seam a step darker, and here and there a length of it is paler or darker, where the sun has bleached it."""
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
    row = YY - top
    n = np.floor(row / 3)
    own = vn(XX + 13 * n, n * 5.0, 5.0, seed)
    s = tone + wear * np.select([own > 0.70, own < 0.26], [0.9, -0.9], 0.0) - 0.9 * (np.mod(row, 3) == 2) - 0.02 * row
    T.put(on, ramp, whole(s, 2))
    if flakes and ramp != 'mt_ghost_silver':                                       # bare grey wood where the paint has flaked off
        bare = on & (vn(XX + 29 * n, n * 7.0 + 3, 3.4, seed + 3) > 0.74) & (np.mod(row, 3) < 2)
        T.put(bare, 'mt_ghost_silver', whole(tone + 0.2 + 0.6 * (np.mod(row, 3) == 0), 2))
    T.put(on & (XX == x0), ramp, tone + 1.4)                           # the corner board toward the sun
    T.put(on & (XX == x1), ramp, tone - 1.8)                           # and the one away from it


def cap(T, x0, x1, row, ramp, tone, deep=2, brackets=0, at=2):
    """A cornice: a lit board, its shaded face and a shadow on the wall below it. brackets: a little block every so many columns under it."""
    for x in range(x0, x1 + 1):
        T.dot(x, row, ramp, tone + 2.6)
        for j in range(1, deep):
            T.dot(x, row + j, ramp, tone + 0.4)
        T.dot(x, row + deep, ramp, tone - 2.8)
        if brackets and (x - x0) % brackets == at:
            T.dot(x, row + deep, ramp, tone + 1.2)
            T.dot(x, row + deep + 1, ramp, tone - 1.6)


def pane(T, x0, x1, top, foot, bars=(), tone=2.2, frame=('mt_ghost_silver', 6.0), lit=False):
    """A window in a frame of one pixel: dark old glass, or lamplight; bars: the columns of its upright bars."""
    for y in range(top - 1, foot + 2):
        for x in range(x0 - 1, x1 + 2):
            edge = x in (x0 - 1, x1 + 1) or y in (top - 1, foot + 1)
            if edge:
                T.dot(x, y, frame[0], frame[1] + (0.9 if y == foot + 1 else 0) - (1.2 if x == x1 + 1 else 0))
            elif x in bars:
                T.dot(x, y, *(('mt_lamp', 5.4) if lit else ('mt_ghost_glass', tone + 1.6)))
            elif lit:
                T.dot(x, y, 'mt_lamp', 8.2 if y > top else 7.4)
            else:
                T.dot(x, y, 'mt_ghost_glass', tone + (1.6 if (x - x0) + (y - top) in (1, 2) else 0))


def door(T, x0, x1, top, foot, ramp, tone):
    """A plain plank door: upright boards, a dark edge, a knob."""
    for y in range(top, foot + 1):
        for x in range(x0, x1 + 1):
            T.dot(x, y, ramp, tone + (0.8 if (x - x0) % 2 == 0 else -0.2) if x < x1 else tone - 1.8)
    for x in range(x0, x1 + 1):
        T.dot(x, top - 1, 'mt_ghost_silver', 5.6)
    T.dot(x1 - 1, (top + foot) // 2 + 1, 'mt_ghost_weed', 7.0)


# ---- what moves

# a cat sitting in the window, 7 px wide: k its dark coat, e an eye, t the tail; the head in three drawings over one body, the tail's tip in two
HEAD = {'left': ['.k.k...', '.kkkk..', '.kekk..', 'kkkkk..'], 'ahead': ['k...k..', 'kkkkk..', 'kekek..', 'kkkkk..'], 'right': ['.k.k...', 'kkkk...', 'kkek...', 'kkkkk..']}
BODY = {'down': ['.kkk..t', '.kkkk.t', '.kkkktt'], 'curl': ['.kkk.tt', '.kkkk.t', '.kkkktt']}
CAT = dict(k=('mt_bison', 0.6), e=('mt_ghost_teal', 8.6), t=('mt_bison', 0.6))
# which way it looks, pose by pose: l left, a ahead, r right; and its tail: d down, c curled
LOOK = 'lllllll' + 'aa' + 'rrrrrrrrr' + 'a' + 'lllllllllllll'
TAIL = 'dddddddddd' + 'cccccc' + 'dddddddddddddddd'

# the tumbleweed: curved twigs on a disc of radius 1 that turns, the far ones first; each is (its points as (angle in degrees clockwise from the right, radius), n near or f far)
TWIGS = (([(3, 0.84), (100, 0.58), (139, 1.02)], 'f'),
         ([(215, 0.76), (290, 0.27), (352, 0.32), (77, 0.97)], 'f'),
         ([(271, 0.60), (5, 0.33), (57, 0.40), (107, 0.65)], 'f'),
         ([(119, 0.74), (149, 0.86), (140, 0.99), (172, 1.00), (207, 1.00), (193, 1.25)], 'n'),
         ([(191, 0.84), (212, 0.96), (208, 1.01), (246, 1.02), (300, 1.00), (286, 1.25)], 'n'),
         ([(300, 0.98), (308, 1.01), (324, 0.96), (333, 1.02), (319, 1.00), (25, 1.25)], 'n'),
         ([(36, 0.86), (20, 1.00), (48, 1.00), (78, 0.98), (103, 1.00), (92, 1.25)], 'n'),
         ([(133, 1.25), (136, 0.95), (239, 0.30), (237, 0.34), (332, 0.97)], 'n'),
         ([(357, 0.69), (78, 0.38), (105, 0.49)], 'n'))
TWIG_TAN, TWIG_DARK = 7.1, 2.0
# its way along the street, pose by pose: (columns from where it rests, rows above the ground, eighths of a turn); None while it is out of the picture
WAY = [(0, 0, 0)] * 4 + [(1, 0, 0), (3, 0, 1), (7, 1, 2), (12, 2, 3), (17, 1, 4), (22, 0, 5), (27, 3, 6), (32, 5, 7), (37, 4, 8), (42, 1, 9), (47, 0, 10), (52, 2, 11)] + [None] * 4 \
    + [(-21, 1, 2), (-17, 3, 3), (-12, 3, 4), (-8, 0, 5), (-4, 0, 6), (-1, 0, 7), (1, 0, 8), (0, 0, 8)] + [(0, 0, 8)] * 4
# the loose shutter's width on the panel, pose by pose: 3 lies open against the wall, 1 is edge on, -2 half across the glass
SWING = [3] * 7 + [2, 1, -2, -2, 1, 2, 2] + [3] * 18
# dust: (first pose, column, rows above the panel's foot, columns it drifts a pose, how wide it grows)
DUST = ((2, 6, 4, 2.2, 8), (4, 24, 3, 2.4, 9), (7, 38, 3, 2.4, 9), (10, 50, 4, 2.2, 8), (19, 2, 3, 1.8, 7), (22, 12, 3, 1.4, 7))


def cat(T, x, foot, p):
    """The cat on the window's sill, its left column x, the last row of its body `foot`."""
    T.sprite(HEAD[dict(l='left', a='ahead', r='right')[LOOK[p]]] + BODY['curl' if TAIL[p] == 'c' else 'down'], x, foot, CAT)


def shutter(T, x, top, foot, width):
    """The loose shutter, hung at the column x beside the glass: boards of grey wood, narrower and darker as it turns away from us."""
    for y in range(top, foot + 1):
        for i in range(abs(width)):
            T.dot(x + i if width > 0 else x - 1 - i, y, 'mt_ghost_silver', {3: 6.0, 2: 5.0, 1: 7.2, -2: 3.6}[width] - 1.5 * ((y - top) % 3 == 2) - 1.2 * (y == foot))


def tangle(turn):
    """The tumbleweed after so many eighths of a turn: {(column, row) from its middle: its step}. One set of twigs turns, so their ends travel round; the whole stays a little wider than tall, and its light stays at the upper left."""
    out = {}
    for points, depth in TWIGS:
        a = np.unwrap(np.radians([p[0] for p in points])) + math.radians(45 * turn)
        t, u, r = np.linspace(0, len(points) - 1, 160), np.arange(len(points)), np.array([p[1] for p in points])
        line = []
        for x, y in zip(np.round(np.interp(t, u, r * np.cos(a)) * 4.6).astype(int), np.round(np.interp(t, u, r * np.sin(a)) * 3.7).astype(int)):
            if not line or (x, y) != line[-1]:
                line.append((int(x), int(y)))
            if len(line) > 2 and max(abs(line[-1][0] - line[-3][0]), abs(line[-1][1] - line[-3][1])) == 1:
                del line[-2]                                           # no corners: a twig is one pixel thick
        for x, y in line:
            out[x, y] = TWIG_DARK if depth == 'f' or x + 2.4 * y > 4.6 else TWIG_TAN
    return out


def weed(T, x, foot, at):
    """The tumbleweed, its middle column x where it rests, the ground's row `foot`; at: one entry of WAY."""
    if at is None:
        return
    dx, up, turn = at
    half = 4 - (up + 1) // 2                                           # its soft shadow on the street, to the right, smaller and paler as it leaves the ground
    for i in range(-half, half + 1):
        for y in (foot, foot + 1) if up < 2 else (foot + 1,):
            if 0 <= x + dx + i + 1 + (y > foot) < N:
                T.dot(x + dx + i + 1 + (y > foot), y, 'mt_ghost_dust', (1.9 if up < 3 else 2.5) + 0.9 * (abs(i) == half))
    for (i, j), step in tangle(turn % 8).items():
        if 0 <= x + dx + i < N:
            T.dot(x + dx + i, foot - up - 4 + j, 'mt_ghost_twig', step)


def dust(T, p, top):
    """Low soft puffs of dust: each drifts, widens and thins over nine poses, and only lifts what is behind it along its own ramp."""
    k = np.zeros((N, N))
    for born, x, up, drift, wide in DUST:
        t = (p - born) / 9.0
        if 0 <= t < 1:
            a = wide * (0.45 + 0.75 * t)
            d = np.hypot((XX - x - drift * (p - born)) / a, (YY - (N - 1 - up - 1.6 * t)) / (1.8 + 2.4 * t))
            k = np.maximum(k, math.sin(math.pi * (0.08 + 0.92 * t)) * np.clip(1.25 - d - 0.5 * (vn(XX - drift * (p - born), YY * 1.6, 3.2, born) - 0.4), 0, 1))
    if WAY[p]:                                                         # thinner right behind the tumbleweed, so that its twigs stay clear
        k = k * np.clip((np.hypot((XX - WEED_AT - WAY[p][0]) / 1.2, YY - (N - 6 - WAY[p][1])) - 3.5) / 4.0, 0.25, 1)
    k = np.round(np.clip(k * 1.25, 0, 1) * 3)
    k = np.where(YY >= top, k, 0)
    on = T.name == T.index('mt_ghost_dust')
    T.step = np.where(on, np.minimum(T.step + 0.9 * k, np.maximum(T.step, 8.0)), np.where(k > 0, np.minimum(T.step + 0.7 * k, np.maximum(T.step, 7.4)), T.step))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (8, 1.0), (14, 3.0), (18, 6.0), (22, 8.75)],
        heads=[(60, 17, 6, -4.2), (53, 10, 7, -3.2), (45, 3, 8, -1.8), (34, 0, 9, 0.3), (52, 18, 8, -4.8), (41, 11, 10, -3.0), (23, 6, 7, 0.5), (30, 9, 9, -0.6), (14, 13, 5, 0.3), (21, 15, 7, -0.8), (34, 17, 8, -3.4), (8, 17, 4, 0.0)],
        body=[(7, 22), (4, 20), (5, 17), (18, 12), (30, 3), (46, 4), (56, 12), (66, 19), (66, 40), (12, 40), (12, 23)], base=18,
        crest=[(-2, 23), (3, 25), (8, 28), (18, 31), (30, 29), (38, 25), (46, 22), (54, 21), (66, 26)], folds=(([(3, 25), (5, 27), (1, 36), (-3, 44), (-6, 44), (-1, 33)], 4.4), ([(8, 28), (12, 30), (7, 42), (3, 46), (5, 38)], 4.6)), trees=((1, 26), (4, 30)),
        porch=(37, 41), deck=52, street=55, upper=(22, 31),
        fronts=dict(silver=(21, 12, 25), oxblood=(14, 26, 37), teal=(26, 38, 52), ochre=(17, 53, 66))),
    False: dict(
        sky=[(0, 0.0), (10, 1.0), (18, 3.0), (23, 6.0), (27, 8.75)],
        heads=[(57, 4, 8, -3.2), (63, 12, 8, -3.8), (10, 1, 7, 0.4), (3, 9, 6, 0.2), (9, 11, 7, -0.4), (3, 19, 6, -0.6), (9, 21, 7, -1.6)],
        body=[(-2, 27), (-2, 20), (4, 14), (8, -2), (66, -2), (66, 40), (2, 40), (0, 30)], base=24,
        crest=[(-2, 28), (3, 30), (8, 32), (18, 35), (30, 34), (38, 31), (46, 29), (54, 29), (66, 31)], folds=(([(3, 30), (5, 31), (1, 40), (-3, 48), (-6, 48), (-1, 37)], 4.4), ([(8, 32), (12, 34), (7, 46), (3, 50), (5, 42)], 4.6)), trees=((1, 30), (4, 34)),
        porch=(42, 45), deck=55, street=58, upper=(33, 38),
        fronts=dict(silver=(30, 12, 25), oxblood=(26, 26, 37), teal=(34, 38, 52), ochre=(18, 53, 66))),
}
POSTS = (13, 25, 37, 49, 61)
CAT_AT, WEED_AT = 29, 18              # the cat's left column, and the middle of the tumbleweed where it rests


def street(T, P):
    """The dusty street, in the same low light, with two old wheel ruts."""
    top = P['street']
    s = np.interp(YY, [top, top + 2, N], [3.6, 4.7, 4.0]) + 0.9 * (vn(XX, YY * 3.0, 8.0, 6) - 0.5)
    T.put(YY >= top, 'mt_ghost_dust', whole(s, 2))
    for x, y, long in ((-2, top + 5, 13), (27, top + 6, 15), (50, top + 4, 9)):
        for i in range(long):
            T.dot(x + i, y, 'mt_ghost_dust', 2.8)


def side(T, x0, top, deck):
    """The first building's long side, going away from us: upright boards in the sun, and the low roof that its tall front hides."""
    for x in range(5, x0):
        u = (x0 - x) / 7.0
        eave, foot = round(top + 8 + 1.6 * u), round(deck + 1 - 1.0 * u)
        for y in range(eave - 4, foot + 1):
            T.dot(x, y, 'mt_ghost_silver', 5.2 if y == eave - 4 else 3.0 if y < eave else 1.8 if y == eave else 5.4 if y == eave + 1 else (7.6, 6.4, 7.4, 7.8, 6.4, 7.2, 7.6)[x - 5] - (0.8 if y > foot - 3 else 0))


def town(T, P):
    beam, deck, f = P['porch'][1], P['deck'], P['fronts']
    top, x0, x1 = f['silver']
    side(T, x0, top, deck)
    boards(T, x0, x1, top, deck, 'mt_ghost_silver', 5.6, seed=2)
    cap(T, x0 - 1, x1, top, 'mt_ghost_silver', 5.6, brackets=4)
    top, x0, x1 = f['ochre']
    boards(T, x0, x1, top, deck, 'mt_ghost_ochre', 5.4, seed=7)
    for x in range(x0 - 1, N):                                          # its low gable, cut from boards
        r = top - 3 + abs(x - 61) // 3
        for y in range(r, top + 2):
            T.dot(x, y, 'mt_ghost_ochre', 8.0 if y == r else 4.8)
    cap(T, x0 - 1, x1, top + 1, 'mt_ghost_ochre', 5.4)
    top, x0, x1 = f['teal']
    boards(T, x0, x1, top, deck, 'mt_ghost_teal', 5.4, seed=9)
    boards(T, x0 + 3, x1 - 3, top - 3, top + 1, 'mt_ghost_teal', 5.4, seed=5)
    for a, b in ((x0, x0 + 2), (x1 - 2, x1)):
        cap(T, a, b, top, 'mt_ghost_teal', 5.4, deep=1)
    cap(T, x0 + 3, x1 - 3, top - 3, 'mt_ghost_teal', 5.4, deep=1)
    top, x0, x1 = f['oxblood']
    boards(T, x0, x1, top, deck, 'mt_ghost_oxblood', 4.8, seed=12, flakes=False)
    cap(T, x0 - 1, x1 + 1, top, 'mt_ghost_oxblood', 5.2, deep=3)
    under = (YY > beam - 1) & (YY <= deck) & (XX >= 12)                 # the porch's shade on the walls
    T.step = np.where(under, np.clip(T.step - np.where(YY <= beam + 2, 3.2, 2.4), 0.6, 10), T.step)


def porch(T, P):
    (roof, beam), deck = P['porch'], P['deck']
    for x in range(11, N):
        for y in range(roof, beam):
            own = vn(x + 0.5 * (y % 2) * 3, y * 4.0, 1.7, 3)
            T.dot(x, y, 'mt_ghost_silver', 7.0 if y == roof else 4.6 + 0.9 * (own > 0.66) - 0.9 * (own < 0.34) - 0.5 * (y == beam - 1))
        T.dot(x, beam, 'mt_ghost_silver', 2.0)
        T.dot(x, deck, 'mt_ghost_silver', 7.6)
        T.dot(x, deck + 1, 'mt_ghost_silver', 5.4 - 0.9 * (x % 4 == 0))
        T.dot(x, deck + 2, 'mt_ghost_silver', 1.4)
    for x in POSTS:
        for y in range(beam + 1, deck):
            T.dot(x, y, 'mt_ghost_silver', 7.4)
            T.dot(x + 1, y, 'mt_ghost_silver', 3.4)


def still(P):
    """Everything that stands still."""
    T = Tones()
    sky(T, P['sky'])
    storm(T, P['heads'], P['body'], P['base'])
    hills(T, P['crest'], P['folds'], P['trees'])
    street(T, P)
    town(T, P)
    f, beam, deck = P['fronts'], P['porch'][1], P['deck']
    for x, y, long, name in ((15, f['silver'][0] + 8, 4, 'silver'), (41, f['teal'][0] + 5, 3, 'teal'), (54, f['ochre'][0] + 11, 2, 'ochre')):        # a board is gone here and there
        for i in range(long):
            T.dot(x + i, y, 'mt_ghost_' + name, 1.6)
    pane(T, 28, 35, beam + 2, deck - 2, lit=True)
    door(T, 16, 19, beam + 2, deck - 1, 'mt_ghost_teal', 3.0)
    pane(T, 22, 23, beam + 3, deck - 4)
    door(T, 45, 47, beam + 2, deck - 1, 'mt_ghost_oxblood', 3.0)
    pane(T, 40, 42, beam + 3, deck - 4)
    pane(T, 53, 59, beam + 3, deck - 3, bars=(56,))
    pane(T, 28, 31, *P['upper'])
    t = f['ochre'][0]
    pane(T, 58, 60, t + 7, t + 14)
    porch(T, P)
    for x, tall in ((2, 3), (4, 2), (7, 3), (9, 1), (33, 2), (35, 1), (57, 2), (58, 1)):                     # dry grass at the foot of the boardwalk
        for j in range(tall):
            T.dot(x + j // 2, P['street'] - j + (x < 5), 'mt_ghost_hill', 4.6 + 1.2 * j)
    uncross(T)
    return T


_STILL = {}


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(P)
    S = _STILL[art]
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    deck = P['deck']
    cat(T, CAT_AT, deck - 2, p)
    top, foot = P['upper']
    shutter(T, 33, top, foot, SWING[p])
    dust(T, p, deck)
    weed(T, WEED_AT, N - 2, WAY[p])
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
    assert len(WAY) == len(LOOK) == len(TAIL) == len(SWING) == BEATS
    assert min(pk.contrast(rgb(t), rgb(pk.shade('mt_thunder', SHADE))) for t in TEXT_LIGHT) >= 4.55
    skies = {'cloud': [(y, pk.shade('mt_thunder', SHADE)) for y in (0, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
