"""sunflower-prairie-storm: big sunflowers lean to the last low sun in front of a blue-black prairie storm, on a 64x64 LED panel.

The picture. Evening in Alberta. Five large sunflowers stand close to us, all turned to the low sun off the left edge, each with its own tilt, size and petals: a dark seed heart pushed to the sunny side, a lighter ring round it, pointed petals
longer on the far side. Behind them the field shrinks, row by row, to heads with one dark pixel, then to bands of yellow and green dots. Over it all stands one tall wall of storm cloud with a ragged base, lit from below at the left, where a strip
of gold sky is still open. Violet rain hangs under the rest of it. A plain white farmhouse with one lit window and two bent trees stands alone on the skyline.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A thin far bolt is fading as the loop begins. The wind comes out of the storm: from right to left the near heads bow a pixel or two, one after another, and come back,
while a paler breath runs over the field. A glow wakes inside the cloud and a second, smaller bolt shows and fades. It is quiet; then the first bolt lights up again over two poses. The rain slides past all the while and the window stays lit.

The face. The cloud behind the clock and the date is one plain dark tone, so the series' light pair is used; its edges, the rain and the bolts stay below the text or at the sides. Nothing at x 10-54 above row 28 changes.

Helpers to copy: HEADS (sunflowers of 10 to 16 px turned to the left), head, stalk, LEAVES, seam, rows (a field of sunflowers from dots to small heads), wall and shelf (a storm cloud lit from below), under (open sky and rain below it), strike (a far bolt
that swells and fades on the ground's own colour), house."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sunflower-prairie-storm'
FRAMES, SPEED = 48, 200
META = {"title": "Sunflowers and Storm", "category": "nature",
        "description": "Big sunflowers face the last low sun on the Alberta prairie while a blue-black storm stands behind them, with far lightning, sliding rain and one lit farmhouse window. "
                       "#alberta #sunflowers #pixelart"}
# the series' light pair, for dusk and night: a clock in cream and a date in canola gold
TEXT = ('#FFF4DC', '#FFD68C')

# The series' ramps, shadow .. full light, 11 steps (0-10), as the opener (moraine_lake_canoes.py) sets them, and three of this picture's own.
pk.register_ramps({
    # storm cloud: blue black (0-2), slate blue (3-4), violet grey (5-6), gold rose (7-8), cream (9-10)
    'ab_storm': pk.make_ramp(['#101C48', '#24386E', '#46589A', '#8C80B4', '#F0B49C', '#FFF0C8']),
    # sunflower petals: wine brown (0-1), rust (2-3), orange gold (4-5), sun yellow (6-7), lemon (8-10)
    'ab_sunflower': pk.make_ramp(['#4A1C34', '#A04A2C', '#F09428', '#FFC828', '#FFE564', '#FFF9C4']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # weathered grey timber: ink violet (0-1), slate (2-3), silver mauve (4-5), warm silver (6-7), sunlit (8-10)
    'ab_timber': pk.make_ramp(['#22224E', '#4A4672', '#7E7292', '#B2A0A2', '#DECAB2', '#FFF0D6']),
    # lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'ab_lamp': pk.make_ramp(['#1A205C', '#5C2C68', '#BC524E', '#FF9A3E', '#FFD470', '#FFF8D8']),
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # the open strip under the cloud and the rain: storm blue (0-1), slate violet (2-3), mauve (4-5), apricot (6-7), gold (8), pale gold (9-10)
    'ab_sunstorm_gap': pk.make_ramp(['#1E2C5E', '#3E4684', '#8A6A9C', '#F09A6C', '#FFCA54', '#FFEFA6']),
    # a far bolt and the glow inside the cloud: storm blue (0-1), violet blue (2-3), lilac (5-6), white (8-10)
    'ab_sunstorm_bolt': pk.make_ramp(['#1C2A5A', '#4450A0', '#8C88DC', '#CFC4F6', '#F6EEFF', '#FFFDF4']),
    # sunflower leaves in low sun: ink green (0-1), deep green (2-4), leaf (5-6), gold green (7-8), pale (9-10)
    'ab_sunstorm_leaf': pk.make_ramp(['#06243A', '#0C4444', '#1C6E44', '#4E9A3C', '#A8C648', '#F0EC8C']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


FINE = ('ab_storm', 'ab_sunstorm_gap')                                   # ramps laid in quarter steps; the others in half steps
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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)

# ---- the storm

def wall(T, base, lumps, plain, floor=0.0):
    """The wall of cloud: `plain`, its one even step, from the top of the panel down to the ragged base line; lumps: hand-laid (column, row, half width, half height, light), far ones first, few, large and unlike. The low sun is at the left
    and below them, so each is palest on its lower left brow and sinks into the dark toward the upper right, but never below the step `floor`."""
    low = np.interp(XX, *zip(*base))
    T.put(YY <= low, 'ab_storm', plain)
    for x, y, w, h, light in lumps:
        u, v = (XX - x) / w, (YY - y) / h
        on = (np.hypot(u, v) + 0.16 * (vn(XX, YY, 3.2, x) - 0.5) < 1) & (YY <= low)
        own = np.hypot(u + 0.45, v - 0.40) + 0.20 * (vn(XX, YY * 1.4, 4.0, x + 9) - 0.5)
        T.put(on, 'ab_storm', np.maximum(floor, np.select([own < 0.50, own < 0.90, own < 1.25], [2.9, 2.1, 1.4], 0.6) + light))


def shelf(T, base, rim, deep=3):
    """The ragged base: hanging rags of unlike length under the line `base`, and the last sun on them. rim: (column, step) points of the light along it, from gold at the left to nothing; `deep` rows, each dimmer going up."""
    low = np.interp(XX, *zip(*base))
    rag = np.floor(low + 2.6 * (vn(XX, 0 * XX, 2.6, 4) - 0.35) + 1.2 * (vn(XX, 0 * XX, 1.2, 5) - 0.5) + 0.5)
    lit = np.interp(XX, *zip(*rim))
    up = rag - YY                                                          # 0 on the lowest row
    n = vn(XX, YY * 2.0, 3.0, 6)
    T.put((up >= 0) & (YY > low - 4), 'ab_storm', 1.0)
    for j in range(deep):
        s = lit - 1.5 * j - 1.2 * (n > 0.62)
        T.put((up == j) & (s > 1.6), 'ab_sunstorm_gap', whole(s, 2))
    return rag


def under(T, rag, skyline, gold, p):
    """The air between the cloud's base and the skyline, on one ramp so that nothing greys: gold where the sky is open at the left, then violet rain. gold: (column, step) points; the rain leans and slides one way, two widths of streak that come
    round to their own place once a loop."""
    s = np.interp(XX, *zip(*gold)) + 0.10 * (YY - skyline + 6)
    at = XX + 0.55 * YY
    slide = 2 * math.pi * p / BEATS
    soft = 0.55 * np.sin(2 * math.pi * at / 21.3 - slide) + 0.45 * np.sin(2 * math.pi * at / 8.0 - 2 * slide + 1.0)
    wet = np.clip((XX - 20) / 10, 0, 1)
    s = s + wet * whole(soft, 2) * 0.8 + (1 - wet) * 0.9 * (vn(XX, YY * 3.2, 7.0, 8) - 0.5)
    T.put((YY > rag) & (YY < skyline), 'ab_sunstorm_gap', whole(np.clip(s, 0.5, 9.4), 2))


def strike(T, bolt, power, glow, still=None):
    """One far bolt at a strength of 0 to 1 and the light it throws inside the cloud. bolt: lists of (column, row) corners, the main channel first, then its branches, which are dimmer. still: pixels that never change (beside the
    clock). glow: (column, row, half width, half height, steps)."""
    if power <= 0:
        return
    x, y, w, h, up = glow
    d = np.hypot((XX - x) / w, (YY - y) / h) + 0.35 * (vn(XX, YY, 4.0, 12) - 0.5)
    for name in ('ab_storm', 'ab_sunstorm_gap'):
        on = (T.name == T.index(name)) & (True if still is None else ~still)
        T.step = np.where(on & (T.step < 4.4), np.minimum(4.6, T.step + whole(up * power * np.clip(1.25 - d, 0, 1), 4)), T.step)
    for i, path in enumerate(bolt):
        for a, b in zip(path, path[1:]):
            for q in pk.line(*a, *b):
                T.dot(*q, 'ab_sunstorm_bolt', (8.8 if i == 0 else 6.4) * power ** 0.8 + 0.8)


# ---- the farm

# far off and low in the sun: r roof, R its sunny edge, W boards in the sun, w boards in shade, g the lit window, d the dark foot
HOUSE = ('....R.....',
         '...Rrrrrr.',
         '..Rrrrrrrr',
         '..WWrrrrrr',
         '.WWWWwwwww',
         '.WWWWwgGww',
         '.WWWWwgGww',
         '.WWWWwwwww')
TREES = ('..kkk...', '.klllk..', 'klmllkk.', '.kkllkk.', '...kjk..', '....jj..', '.....j..', '.....j..')
BUSH = ('.kkk..', 'klllk.', '.kklkk', '...jk.', '...j..')


def house(T, x, foot, tree, bush):
    ink = dict(R=('ab_sunstorm_gap', 5.0), r=('ab_timber', 1.6), W=('ab_white', 7.6), w=('ab_white', 2.6), g=('ab_lamp', 8.6), G=('ab_lamp', 7.0))
    T.sprite(TREES, tree, foot, inks('ab_sunstorm_leaf'))
    T.sprite(BUSH, bush, foot, inks('ab_sunstorm_leaf'))
    T.sprite(HOUSE, x, foot, ink)


# ---- the field

# a small head at each size, its one dark heart toward the sun
SMALL = {1: ('y',), 2: ('yo',), 3: ('Yy.', 'kyo'), 4: ('.Yy.', 'Ykyo', '.oo.'), 5: ('.Yy..', 'YHkyy', 'yHkyo', '.yoo.'), 6: ('..Yy..', 'YYyyy.', 'YHkHyo', 'yHkHyy', '.yoyo.', '..o.o.'),
         7: ('..Y.y..', '.YYyyo.', 'YHHHyyy', 'yHkkHyo', 'YHkkHyy', '.yHHoyo', '..y.yo.')}
GOLD = dict(Y=('ab_sunflower', 8.6), y=('ab_sunflower', 7.0), o=('ab_sunflower', 5.0), H=('ab_sunflower', 2.8), h=('ab_fur', 2.2), k=('ab_fur', 0.8))


def rows(T, skyline, ranks, gust=None, near=None):
    """The field from the skyline down: dark green leaf first, then ranks of heads from far to near. ranks: (rows below the skyline, size, gap between heads, first column), the farthest only dots; gust: steps of light added to the leaves; near: the
    pixels the large heads take in any pose; a small head that they would hide by a third is left out, or scraps of it would show."""
    n = vn(XX, YY * 1.3, 2.2, 21)
    q = np.clip((YY - skyline) / 12, 0, 1)
    s = 4.6 - 2.4 * q + 1.3 * (n > 0.62) - 0.9 * (n < 0.34)
    T.put(YY >= skyline, 'ab_sunstorm_leaf', whole(s + (0 if gust is None else gust), 2))
    for r, (down, size, gap, first) in enumerate(ranks):
        x, i = first, 0
        while x < N + 4:
            j = float(_hash(float(i), float(r), 31))
            kind = SMALL[size]
            y = skyline + down + (0 if size < 3 else int(round(1.6 * (float(_hash(float(i), float(r), 33)) - 0.5))))
            if size >= 3:
                box = near[max(0, y - len(kind) + 1):y + 1, max(0, x):max(0, x + size)]
                if box.size and box.mean() > 0.30:
                    x += 2
                    continue
            if size >= 5:                                                  # a dark bed, so that neighbours stay apart
                for dy in range(len(kind) + 1):
                    for dx in range(-1, size + 1):
                        if 0 <= x + dx < N and 0 <= y - dy + 1 < N:
                            T.dot(x + dx, y - dy + 1, 'ab_sunstorm_leaf', 1.6)
            T.sprite(kind, x, y, GOLD, light=-0.5 * (j > 0.7))
            x += size + gap + int(round(j * (1.2 if size < 3 else 2.4)))
            i += 1


# ---- the sunflowers near us, every one by hand, turned to the sun at the left: Y, y, o petals from light to shade, H the ring, h and k the seeds
HEADS = {
    'queen': ('.......Y...y....', '....Y..YY..yy...', '....YY.YYo.yyo..', '.Y..YYoYYyoyyo..', '.YY.YYYYyyyyo.yy', '..YYYHHHoyyoyyyo', '..YHHhhhHoyyyyo.', '.YHhhkkhhHyyoo..', 'YYHhkkkkhHoyyyyy', '.oHhkkkkhHyyyyo.', 'YYHhkkkkhHoyoo..', '.YHhhkkkhHyyyyy.', '..YHhhkhHoyoyyyo', '.YYoHHHHoyyo.oo.', '.Y..Yoyyoyyoo...', '....yy.yyo.yyo..', '....y..yy...yo..', '.......y.....o..'),
    'tilted': ('.....Y...Y.....', '..Y..YY.YYo.y..', '..YY.YYoYYoyyo.', '...YYYYYYyyyo..', '.YoYYHHoyyoyyyy', '.YYHHhhHoyyyyo.', '..YHhkkhHoyyo..', 'YYHhkkkhHyyoyy.', '.oHhkkkhHoyyyyo', 'YYHhkkkhHyyoo..', '.oHhhkkhHoyyyy.', '..YHhhhHoyoyyyo', '.YYoHHHoyyo.oo.', '.y..yoyyoyyo...', '...yy.yyo.yyo..', '...y...y...o...'),
    'nodding': ('....Y...Y....', '....YY.YYo.y.', '.Y..YYoYYoyyo', '.YYoYYYyoyyo.', '..YYYYyyyyoyy', '...YYyyoyyyo.', 'YYoHHHHoyyoyy', '.YHHhhhHoyyyo', '.oHhkkkhHyyo.', 'YYHhkkkhHoyyy', '.oHhhkkhHyyo.', '..yHhhhHoyoyy', '.yyoHHHoyyo.o', '.y.yy.yyo.yo.', '...y...y...o.'),
    'young': ('....Y..y....', '.Y..YYoyy...', '.YYoYYoyyo..', '..YYYYyyoyyo', '..YHHHoyyyo.', 'YYHhhhHoyoyy', '.oHhkkhHyyyo', 'YYHhkkhHoyo.', '.oHhkkhHyyoy', '.yYHhhHoyyyo', '.y.oHHoyoyo.', '...yyoyyo.yo', '...y..yo..o.', '......y.....'),
    'side': ('...Y..y...', '.Y.YYoyy..', '.YYYYoyo.y', '..YHHoyyyo', 'YYHhhHoyo.', '.oHkkhHyyy', 'YYHkkhHoo.', '.oHhkhHyyo', '..yHHHoyoy', '.yyoyoyy..', '.y..yy.yo.', '....y...o.'),
}
# broad leaves, j .. s steps 0 .. 9: a pale rib, the half above it in the sun; the stalk is at the right end
LEAVES = {'big': ('....opppo...', '..oppppppo..', '.opppppoooq.', '.oppoooqqqqq', 'opoqqqqnnnm.', 'oqqnnnnmmm..', 'qnmmmmml....', '.ll.........'), 'small': ('..oppo..', '.opppooq', 'oppoqqq.', 'oqqqnnm.', 'qnnmml..', '.ll.....')}


def seam(T, kind, x0, y0):
    """A thin dark line round a sprite about to be laid with its first pixel at (x0, y0), so that it stands clear of leaves and other heads; the sky takes none."""
    on = np.zeros((N + 2, N + 2), bool)
    for j, row in enumerate(kind):
        for i, ch in enumerate(row):
            if ch != '.' and 0 <= x0 + i < N and 0 <= y0 + j < N:
                on[y0 + j + 1, x0 + i + 1] = True
    near = on.copy()
    near[1:] |= on[:-1]
    near[:-1] |= on[1:]
    near[:, 1:] |= on[:, :-1]
    near[:, :-1] |= on[:, 1:]
    T.put(near[1:-1, 1:-1] & np.isin(T.name, [T.index(n) for n in ('ab_sunstorm_leaf', 'ab_sunflower', 'ab_fur')]), 'ab_sunstorm_leaf', 1.0)


def head(T, name, x, y):
    """A near head with its middle at (x, y)."""
    kind = HEADS[name]
    x0, y0 = x - len(kind[0]) // 2, y - len(kind) // 2
    seam(T, kind, x0, y0)
    T.sprite(kind, x0, y0 + len(kind) - 1, GOLD)


def stalk(T, x, y, foot, bend, leaves, dx=0):
    """The stalk from under the head at (x + dx, y) to its foot, which stays where it is; leaves: (rows above the bottom of the panel, kind, flipped). Only its upper part gives with the wind."""
    for r in range(int(y), N):
        u = (r - y) / max(1, N - 1 - y)
        c = (1 - u) ** 2 * (x + dx) + 2 * u * (1 - u) * (x + bend + 0.4 * dx) + u * u * foot
        c = int(math.floor(c + 0.5))
        for i, s in ((-1, 5.8), (0, 4.0), (1, 1.4)):
            T.dot(c + i, r, 'ab_sunstorm_leaf', s)
    for cx, cy, kind, flip in leaves:
        seam(T, LEAVES[kind], cx, cy - len(LEAVES[kind]) + 1)
        T.sprite(LEAVES[kind], cx, cy, inks('ab_sunstorm_leaf', -0.6 if flip else 0.2), flip=flip)


# ---- the two versions
PLAN = {
    True: dict(
        skyline=35, plain=1.0,
        base=((0, 20), (9, 21), (16, 19), (26, 22), (36, 21), (47, 24), (56, 22), (63, 24)),
        lumps=((52, 0, 26, 13, -0.3), (16, -2, 24, 12, 0.0), (38, 12, 19, 10, 0.1), (64, 17, 19, 8, 0.2), (7, 11, 17, 10, 0.7), (24, 17, 9, 4, 1.0), (5, 18, 10, 5, 1.7)),
        rim=((0, 7.4), (12, 6.6), (22, 5.4), (32, 3.6), (44, 2.4), (63, 2.0)),
        gold=((0, 8.6), (10, 8.2), (17, 6.8), (23, 5.0), (29, 3.4), (40, 2.2), (63, 1.8)),
        house=(23, 34, 34, 18),
        bolts=((((61, 21), (59, 24), (61, 28), (59, 31), (60, 34)), ((59, 24), (57, 26), (57, 28), (55, 30))), (((48, 21), (46, 23), (47, 26), (46, 30)), ((46, 23), (43, 25), (42, 27)))),
        glows=((59, 15, 13, 9, 2.4), (38, 12, 15, 9, 1.8)),
        ranks=((1, 1, 1, 0), (2, 2, 1, 1), (4, 3, 1, -1), (7, 4, 1, 0), (11, 5, 2, -2), (16, 6, 2, 1), (23, 7, 3, -3)),
        near=(('side', 31, 46, 34, 1, ((28, 59, 'small', False),)), ('queen', 9, 44, 12, 2, ((0, 62, 'big', False), (13, 58, 'small', True))), ('young', 25, 57, 27, 1, ()),
              ('tilted', 48, 38, 45, -2, ((34, 61, 'big', False),)), ('nodding', 57, 55, 60, -1, ((44, 63, 'small', False),))),
    ),
    False: dict(
        skyline=42, plain=1.2,
        base=((0, 26), (8, 28), (16, 30), (26, 30), (36, 32), (47, 31), (56, 32), (63, 31)),
        lumps=((-5, 6, 17, 15, 0.2), (71, 9, 17, 9, 0.1), (74, 23, 24, 7, 0.7), (-6, 20, 17, 8, 1.0), (4, 26, 11, 4, 1.7), (25, 30, 14, 3.2, 1.3), (47, 31, 13, 3.2, 0.8)),
        rim=((0, 7.4), (12, 6.8), (24, 5.6), (36, 4.0), (48, 2.8), (63, 2.4)),
        gold=((0, 8.6), (10, 8.2), (17, 6.8), (23, 5.0), (29, 3.4), (40, 2.2), (63, 1.8)),
        house=(22, 41, 33, 17),
        bolts=((((62, 29), (60, 32), (62, 36), (60, 38), (61, 41)), ((60, 32), (57, 34), (56, 36), (54, 37))), (((48, 30), (46, 32), (47, 35), (46, 38)), ((46, 32), (43, 34), (42, 36)))),
        glows=((65, 20, 7, 12, 2.6), (43, 31, 12, 4, 1.8)),
        ranks=((1, 1, 1, 0), (2, 2, 1, 1), (4, 3, 1, -1), (7, 4, 1, 0), (11, 5, 2, -2), (16, 6, 2, 1), (21, 7, 3, -3)),
        near=(('side', 31, 52, 34, 1, ((27, 62, 'small', False),)), ('queen', 9, 48, 12, 2, ((0, 63, 'big', False),)), ('young', 23, 59, 25, 1, ()),
              ('tilted', 49, 44, 46, -2, ((36, 62, 'big', False),)), ('nodding', 58, 57, 60, -1, ())),
    ),
}
# how far a head bows, pose by pose, as the wind passes it: (columns, rows)
DEEP = ((-1, 0), (-1, 0), (-2, 1), (-2, 1), (-2, 2), (-2, 2), (-2, 2), (-2, 1), (-2, 1), (-1, 0), (-1, 0))
SLIGHT = ((-1, 1),) * 6
BOW = {'queen': DEEP, 'tilted': DEEP, 'nodding': DEEP, 'young': SLIGHT, 'side': SLIGHT}
WHEN = {'nodding': 3, 'tilted': 6, 'side': 9, 'young': 13, 'queen': 16}     # the pose at which the wind reaches each, from the right
FLASH = {29: 0.5, 30: 1.0, 31: 0.86, 0: 0.72, 1: 0.58, 2: 0.44, 3: 0.30, 4: 0.18, 5: 0.08}
SECOND = {17: 0.45, 18: 0.9, 19: 0.76, 20: 0.62, 21: 0.48, 22: 0.34, 23: 0.2, 24: 0.08}

CALM = (XX >= 10) & (XX <= 54) & (YY <= 28)                              # beside the clock and the date: nothing here changes on the face


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    wall(T, P['base'], P['lumps'], P['plain'], floor=0.0 if art else P['plain'])
    rag = shelf(T, P['base'], P['rim'])
    under(T, rag, P['skyline'], P['gold'], p)
    for bolt, glow, when in zip(P['bolts'], P['glows'], (FLASH, SECOND)):
        strike(T, bolt, when.get(p, 0), glow, None if art else CALM)
    gust = 1.2 * np.exp(-((np.mod(XX + 0.6 * YY + 128 * p / BEATS - 60, 128) - 64) / 11.0) ** 2) * (YY > P['skyline'] + 2)
    near = np.zeros((N, N), bool)
    for name, x, y, foot, _, leaves in P['near']:
        near |= (np.abs(XX - (x + foot) / 2) < 3 + abs(x - foot) / 2) & (YY > y)
        for cx, cy, leaf, _ in leaves:
            w, h = len(LEAVES[leaf][0]), len(LEAVES[leaf])
            near |= (XX >= cx) & (XX < cx + w) & (YY > cy - h) & (YY <= cy)
        kind = HEADS[name]
        for dx, dy in ((0, 0), (-1, 1), (-2, 2)):
            near |= (np.abs(XX - x - dx) < len(kind[0]) / 2 - 1) & (np.abs(YY - y - dy) < len(kind) / 2 - 1)
    rows(T, P['skyline'], P['ranks'], gust, near)
    house(T, P['house'][0], P['house'][1], P['house'][2], P['house'][3])
    for name, x, y, foot, bend, leaves in P['near']:
        at = p - WHEN[name]
        dx, dy = BOW[name][at] if 0 <= at < len(BOW[name]) else (0, 0)
        stalk(T, x + 1, y + 2 + dy, foot, bend, leaves, dx)
        head(T, name, x + dx, y + dy)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sunflower field')


if __name__ == '__main__':
    skies = {'storm': [(y, pk.shade('ab_storm', PLAN[False]['plain'])) for y in (0, 28)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
