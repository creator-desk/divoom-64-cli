"""chesapeake-oyster-boat: Chesapeake Waterman, in the Virginia series.

The picture. Dawn on the Chesapeake, seen from a little above the water: one long, low, white deadrise workboat lies still on
pink water. Her bow stands high and sharp on the left and the sheer sweeps down from it to a low open working deck; a
small cabin sits well forward. At the side deck stands a waterman in orange oilskin overalls and a blue jersey, with a
pair of long hand tongs: two wooden shafts that meet low at the water, their iron baskets on the bottom. The water is
nearly still, long level bands of peach, rose and lilac like glass, with the boat's soft broken reflection in it. The sun is
just coming up behind a far low shore. No name, number, flag or lettering.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): he works the shafts together and
apart, lifts the tongs dripping, swings them in and tips the oysters on the deck, then swings them out and lowers
them again. Meanwhile a gull lifts off the cabin roof, circles and settles, and rings widen and fade where the tongs go in.
The hull never moves; the water does. Frame 0: the tongs in the water, shafts apart, the gull on the roof.

The face. The same scene lower and a little smaller, all of it below the date, under an open pale dawn sky.

Helpers worth copying: `glass` (still water in level bands), `hull` (a long low hull from its sheer line), `mirror` (a
broken reflection), `rings`, and `tongs_at`, which keeps the shafts steep and clear of the body in every pose. The ramps and
small helpers come from the series' opener, virginia_bluebells.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chesapeake-oyster-boat'
FRAMES, SPEED = 48, 200
META = {"title": "Chesapeake Waterman", "category": "nature",
        "description": "A waterman works long oyster tongs from the side of his white workboat on the Chesapeake at dawn, "
                       "gulls around him, the water like pink glass. #virginia #chesapeake #pixelart"}
# the series' pair, set by virginia_bluebells.py: every pixel behind the text has relative luminance 0.312 or more
TEXT = ('#083624', '#600840')

pk.register_ramps({
    # from the opener
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    'va_ridge': pk.make_ramp(['#22306E', '#3C5298', '#6480BE', '#94ACDA', '#C2CCEA', '#EADCE8', '#FFE6D2']),
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    # this design's own: water like pink glass, violet near us (0-2), lilac and rose (3-6), peach to pale gold (7-10)
    'va_chesapeake_glass': pk.make_ramp(['#5A4C9C', '#8468B8', '#B474BC', '#DE84B2', '#F29CAE', '#FFC0AC', '#FFE6C4']),
    # tong shafts and bushel baskets: plum shade, brown, honey
    'va_chesapeake_wood': pk.make_ramp(['#3A2238', '#6A3A38', '#9C5E3C', '#CC8E54', '#F0C486']),
})
GLASS = 'va_chesapeake_glass'
WOOD = 'va_chesapeake_wood'


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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


def ink(name, step):
    return colours(name, np.array(float(step)))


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


class Cut:
    """A layer of whole pixels: a colour and whether anything is there."""

    def __init__(self):
        self.im, self.on = np.zeros((N, N, 3)), np.zeros((N, N), bool)

    def dot(self, x, y, c):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.im[y, x], self.on[y, x] = c, True

    def put(self, on, name, step):
        self.im[on] = colours(name, np.broadcast_to(np.asarray(step, float), (N, N)))[on]
        self.on |= on

    def sprite(self, rows, x0, foot, inks, shift=None):
        """Rows of letters, the last one on row `foot`; shift: columns to move each row by."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in inks:
                    self.dot(x0 + i + (shift[j] if shift else 0), foot - len(rows) + 1 + j, inks[ch])

    def lay(self, im):
        im[self.on] = self.im[self.on]


# ---- sky, shore and water

def sky(P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y = P['sun']
    s = s + 1.5 * np.exp(-((XX - x) / 17) ** 2 - ((YY - y) / 5.0) ** 2)
    for cx, cy, half, lift in P['clouds']:
        d = np.abs(XX - cx) / half
        thick = (1 - d ** 2) * (0.9 + 0.8 * vn(XX, 0 * XX, 5, cy))
        s = np.where((d < 1) & (YY <= cy) & (YY > cy - thick * 1.6), s + lift, s)
    return colours('va_sky', whole(s, 3))


def shore(im, P):
    """The far low shore, one hazy band of trees that thins to nothing, and the sun's rim just over it."""
    x, y = P['sun']
    d = np.hypot((XX - x), 1.2 * (YY - y - 3.4))
    im[(d < 4.3) & (YY < P['horizon'])] = arr('#FFF8DC')
    high = curve(P['shore'], XX)
    top = np.round(P['horizon'] - high - 1.5 * (vn(XX, 0 * XX, 3.6, 8) - 0.45) * (high > 1.2))
    on = (YY >= top) & (YY < P['horizon'])
    glow = np.exp(-((XX - x) / 9.0) ** 2)
    im[on] = colours('va_ridge', whole(P['haze'] + 2.6 * glow + 0.9 * (YY - top >= 1) + 0.5 * vn(XX, YY, 3, 2), 2))[on]


def glass(P, p):
    """Still water at pose p as steps of its ramp: level bands, pale under the sky's edge and violet near us, that slip
    slowly along their own rows and come back once a loop."""
    h = P['horizon']
    deep = (YY - h) / (63.0 - h)
    s = np.interp(deep, [0, 0.10, 0.28, 0.55, 0.8, 1], P['water'])
    u = 2 * math.pi * p / BEATS
    row = YY + 0.35 * np.sin(XX * 0.11 + 1.3)
    slip = 2.2 * np.sin(u + 0.9 * np.floor(YY / 2))
    a = vn((XX + slip) * 0.085 + 5 * _hash(0 * XX, np.floor(YY), 3), row * (1.15 - 0.45 * deep), 1.0, 21) - 0.5
    b = vn((XX - slip) * 0.20, row * 0.8, 1.0, 8) - 0.5
    s = s + (1.6 + 1.2 * deep) * a + 0.9 * b
    x = P['sun'][0] - 2.0 * deep
    path = np.exp(-((XX - x) / (3.0 + 9 * deep)) ** 2) * ease(1.15 - deep)
    s = s + 2.4 * path * (a + 0.5 * b > -0.08)
    return s


# ---- the boat

def hull(P):
    """The hull's far part (the far rail, the open deck and its gear) and its near side, from the sheer line."""
    far, near = Cut(), Cut()
    x0, x1, wl = P['bow'], P['stern'], P['wl']
    line = np.round(curve(P['sheer'], XX))
    stem = x0 + (YY - P['sheer'][0][1]) * P['rake']
    tail = x1 - (YY > line + 3)
    side = (XX >= np.round(stem)) & (XX <= tail) & (YY >= line) & (YY <= wl)
    back = np.round(curve(P['sheer'], XX) - np.interp(XX, *zip(*P['beam'])))
    inside = (XX >= x0 + 1) & (XX <= x1) & (YY >= back) & (YY < line)
    # fore deck pale, the open deck in lilac shade with planks, the far rail lit
    work = XX >= P['well']
    far.put(inside & ~work, 'va_white', 7.4)
    far.put(inside & work, 'va_white', whole(3.6 + 0.8 * (YY - back)))
    far.put(inside & (YY == back), 'va_white', 9.6)
    far.put(inside & (XX > x1 - 1.5), 'va_white', 8.4)
    v = (YY - line) / np.maximum(1, wl - line)
    s = 9.0 - 2.6 * v + 0.7 * ease((XX - 30) / 26)
    s = s - 1.7 * ease((P['well'] - 4 - XX) / 12) * (v > 0.22)        # the flare under the bow turns from the light
    near.put(side, 'va_white', whole(s))
    near.put(side & (YY == line), 'va_white', 10)
    near.put(side & (YY == line + 2) & (XX > x0 + 3), 'va_white', 5.0)  # the rubbing strake's shadow
    near.put(side & (YY == wl - 1), 'va_ridge', 3.4)                    # the painted bottom
    near.put(side & (YY == wl), 'va_bark', 0.2)                         # the dark waterline
    return far, near


CABIN = {
    True: ['...RRRRRRRRRRR...',
           '..RRRRRRRRRRRRR..',
           '..eeeeeeeeeeeeee.',
           '...gWGGGGGGGGWf..',
           '..ggWGHHGGGGGWf..',
           '..gGWHHGGGGGGWf..',
           '.ggWWWWWWWWWWWf..',
           '.wwwwwwwwwwwwwf..',
           'wwwwwwwwwwwwwwf..',
           'wwwwwwwwwwwwwwf..'],
    False: ['..RRRRRRRRRR...',
            '.RRRRRRRRRRRR..',
            '.eeeeeeeeeeeee.',
            '..gWGGGGGGGWf..',
            '.ggWGHHGGGGWf..',
            '.gWWWWWWWWWWf..',
            '.wwwwwwwwwwwf..',
            'wwwwwwwwwwwwf..',
            'wwwwwwwwwwwwf..'],
}
BUSHEL = {True: ['hhhhh', 'mnmnm', 'lmlml', '.mlm.'], False: ['hhhh', 'mnmn', 'lmlm']}
_INK = {}


def inks():
    if not _INK:
        _INK.update({
            'R': ink('va_white', 9.8), 'e': ink('va_white', 4.2), 'W': ink('va_white', 9.0), 'w': ink('va_white', 8),
            'f': ink('va_white', 5.4), 'g': ink('va_ridge', 2.6), 'G': arr('#34406E'), 'H': arr('#B886B4'),
            'h': ink(WOOD, 8.6), 'n': ink(WOOD, 7), 'm': ink(WOOD, 5.6), 'l': ink(WOOD, 3.6),
            # the waterman: navy knitted cap, brown skin, blue jersey, orange oilskins, dark boots
            'k': arr('#22305C'), 'K': arr('#3C5490'), 'i': arr('#2E1E2C'), 's': arr('#B4704C'), 'S': arr('#7E4638'),
            'b': arr('#3E66A8'), 'B': arr('#28407C'), 'c': arr('#6C96D0'),
            'o': arr('#F4741E'), 'O': arr('#B8421E'), 'y': arr('#FFA63C'),
            't': arr('#2A2C48'), 'T': arr('#4C5480'),
            # oysters and iron
            'q': arr('#86707C'), 'Q': arr('#BCA8A4'), 'P': arr('#F4E8DA'), 'z': arr('#46304A')})
    return _INK


MAN = {
    True: ['..kkk..',
           '.kkkkK.',
           '.kkkkK.',
           '.iisss.',
           '.iSss..',
           '.bbbb..',
           'Bbbbbc.',
           'Bbobyc.',
           'BbOooy.',
           '.Ooooy.',
           '.Ooooy.',
           '.OOooy.',
           '.OO.oy.',
           '.OO.oy.',
           '.tt.tT.',
           '.ttttTT'],
    False: ['..kkK..',
            '.kkkkK.',
            '.iisss.',
            '..Sss..',
            '.bbbb..',
            'Bbbbbc.',
            'BbObyc.',
            '.Ooooy.',
            '.Ooooy.',
            '.OO.oy.',
            '.OO.oy.',
            '.tt.tT.',
            '.ttttTT'],
}
# how far each part of him leans: (head, shoulders, hips) in columns
LEAN = {'up': (0, 0, 0), 'fore': (1, 1, 0), 'back': (-1, 0, 0)}


# The tongs, pose by pose: (top, low end) as columns from his middle and rows from the rail, how far apart the shafts'
# tops are, his lean, and where the low end is: 'out' over the side, 'in' over the deck.
def tongs_at(p):
    work = {0: 6, 1: 6, 2: 4, 3: 2, 4: 2, 5: 4, 6: 6, 7: 6, 8: 4, 9: 2}
    table = {
        10: ((5, -16), (13, 9), 2, 'fore', 'out'), 11: ((5, -18), (13, 6), 2, 'back', 'out'),
        12: ((4, -20), (13, 3), 2, 'fore', 'out'), 13: ((3, -21), (14, -1), 2, 'back', 'out'),
        14: ((3, -21), (14, -2), 2, 'back', 'out'), 15: ((2, -22), (14, -7), 2, 'up', 'in'),
        16: ((2, -22), (14, -5), 2, 'up', 'in'), 17: ((2, -22), (14, -5), 5, 'fore', 'in'),
        18: ((2, -22), (14, -5), 7, 'fore', 'in'), 19: ((2, -22), (14, -5), 7, 'fore', 'in'),
        20: ((2, -22), (14, -6), 4, 'up', 'in'), 21: ((2, -22), (14, -7), 2, 'up', 'in'),
        22: ((3, -21), (14, -1), 2, 'up', 'out'), 23: ((4, -20), (13, 3), 2, 'fore', 'out'),
        24: ((5, -18), (13, 7), 2, 'up', 'out'), 25: ((6, -15), (13, 10), 2, 'fore', 'out')}
    if p in table:
        return table[p]
    sep = work.get(p, {26: 2, 27: 2, 28: 4}.get(p, 6))
    return (6.7 if sep > 3 else 6, -14), (13, 11), sep, 'fore' if sep > 3 else 'up', 'out'


def shaft(L, x0, y0, x1, y1, light, dark, until=None, broken=False):
    n = int(round(y1 - y0))
    for i in range(n + 1):
        y = int(round(y0 + i))
        if until is not None and y > until:
            break
        L.dot(x0 + (x1 - x0) * i / max(1, n), y, light if i % 7 else dark)


CAGE = ['.zzzz.', 'zQqPQz', 'zqPQqz', '.z.z.z']
EMPTY = ['.zzzz.', 'z.z.zz', '.z.z.z']


def person(P, p, art):
    """The waterman and his tongs at pose p: (layer behind the near side, layer in front of it, where the shafts meet the
    water or None, whether the cage drips)."""
    I = inks()
    inner, man, front = Cut(), Cut(), Cut()
    k, m, rail = P['man'], P['stand'], P['rail']
    (tx, ty), (bx, by), sep, lean, where = tongs_at(p)
    top, low = (m + tx * k, rail + ty * k), (m + bx * k, rail + by * k)
    entry = P['wl'] + 3
    wet = where == 'out' and low[1] > entry
    L = front if where == 'out' else inner
    tone = [(ink(WOOD, 4.2), ink(WOOD, 3.2)), (ink(WOOD, 6.6), ink(WOOD, 5.0))]
    ends = []
    for side, (a, b) in zip((-1, 1), tone):
        spread = 0.5 * (sep - 2) * k
        x0 = top[0] + (side < 0) * -spread * 0.4 + (side > 0) * (1 + spread)
        x1 = low[0] + (0 if sep <= 3 else -side * 0.4) + (side > 0) * (sep <= 3)
        shaft(L, x0, top[1], x1, low[1], a, b, until=entry if wet else None)
        ends.append((x0, x1))
    if not wet:
        full = p <= 18
        cx = int(round(low[0])) - 2
        foot = int(round(low[1])) + 3
        if where == 'in' and sep > 3:
            for dx in (-3, 3):
                L.sprite(['.zz.', 'z.zz', 'z.z.'], cx + 1 + dx, foot, I)
        else:
            L.sprite(CAGE if full else EMPTY, cx, foot, I)
    # his hands on the shafts: one above the other, changing over as he lifts
    def on_shaft(i, row):
        f = np.clip((row - top[1]) / max(1, low[1] - top[1]), 0, 1)
        return ends[i][0] + (ends[i][1] - ends[i][0]) * f
    rows = MAN[art]
    a, b, _ = LEAN[lean]
    h = len(rows)
    cut = 5 if art else 4
    shift = [a if j < cut else b if j < cut + 4 else 0 for j in range(h)]
    man.sprite(rows, m - 3, rail - 1, I, shift)
    shoulder = rail - h + cut + 1
    up, down = (shoulder + 0, shoulder + 3) if p % 2 == 0 and 9 < p < 26 else (shoulder + 1, shoulder + 2)
    for i, row, c, col in ((0, down, 'B', 'o'), (1, up, 'c', 'y')):
        while on_shaft(i, row) > m + b + (9.4 if i else 8.4) * k and row > shoulder - 3:
            row -= 1                                                    # he holds it where his arms reach
        hx = on_shaft(i, row)
        sx = m + 1 + b + (i == 1)
        n = max(2, int(round(hx - sx)))
        layer = man
        for j in range(n):
            f = j / n
            yy = shoulder + (row - shoulder) * f + 1.2 * math.sin(math.pi * f)
            layer.dot(sx + j, yy, I[c])
            if f < 0.6:
                layer.dot(sx + j, yy + 1, I['B' if i == 0 else 'b'])
        for dx, dy in ((0, 0), (0, 1), (-1, 0), (-1, 1))[:4 if art else 3]:
            front.dot(hx + dx, row + dy, I[col])
    drip = not wet and where == 'out'
    return inner, man, front, ((m + 12.6 * k, entry) if wet else None), (low if drip else None)


def heap(P, p, art):
    """Oysters on the deck, level with the rail: a low heap that takes the new catch and settles again."""
    L, I = Cut(), inks()
    x, foot = P['heap'], P['rail'] - 1
    L.sprite(['...QP....', '.qQPqQP..', 'zQqQPqQQq', 'zzqqzQqqz'] if art else ['..QPq...', 'qQPQqQP.', 'zqzqqzqz'],
             x, foot, I)
    extra = {17: 1, 18: 2, 19: 2, 20: 3, 21: 3, 22: 3, 23: 3, 24: 3, 25: 3, 26: 3, 27: 2, 28: 2, 29: 1, 30: 1}.get(p, 0)
    grown = [(3, 2, 'P'), (5, 2, 'q'), (4, 3, 'Q'), (6, 2, 'Q'), (2, 2, 'q'), (5, 3, 'P')]
    if p in (17, 18):
        for dx, dy in ((4, 4), (6, 5))[:p - 16]:
            L.dot(x + dx, foot - dy, I['Q'])
    for dx, dy, ch in grown[:2 * extra]:
        L.dot(x + dx, foot - dy - art, I[ch])
    return L


# ---- gulls: wings first, a shallow M, then a small slanted body

GULL = {'t': '#4A4A78', 'g': '#8E94BE', 'G': '#B4BADA', 'w': '#FFFCF2', 'v': '#D8D4E8', 'r': '#F0A040', 'x': '#5A4A60'}
FLY = {'m': ['..ggG...Ggg..', 'tg..GgGgG..gt', '.....wwwwr...', '....vvw......'],
       'u': ['t.........t', 'gg.......gg', '.gGg...gGg.', '...GgwgGwr.', '...vwwww...', '..vv.......'],
       'd': ['....ggwwr..', '..ggGwwGg..', '.gg.vv..gg.', 'tg.......gt'],
       'small': ['.gg.gg.', 'tgGwGgt', '..vw...'],
       'small2': ['t.....t', 'gg...gg', '.gGwGg.', '..vw...']}
PERCH = ['...ww.', '...wwr', '.gGww.', 'tgGwv.', '..x.x.']


def gull_on_roof(p, P):
    """The roof gull at pose p: (shape, column, row of its middle, flipped). She lifts off, circles and settles."""
    x, y = P['perch']
    if p <= 8 or p >= 26:
        return None
    return P['circle'][p - 9]


def draw_gull(L, shape, x, y, flip=False):
    rows = FLY[shape] if shape in FLY else PERCH
    I = {c: arr(v) for c, v in GULL.items()}
    w = len(rows[0])
    L.sprite([r[::-1] for r in rows] if flip else rows, int(round(x - w // 2)), int(round(y + len(rows) // 2)), I)


# ---- reflection and rings

def mirror(im, P, up, s, p):
    """Lay the boat's reflection on the water: each pixel takes the one as far above the waterline, paled into the water's own
    rose, broken where the bands of glass are brightest and slid sideways in pairs of rows."""
    wl = P['wl']
    u = 2 * math.pi * p / BEATS
    water = colours(GLASS, whole(np.clip(s, 0, 9.4), 2))
    for y in range(wl + 1, N):
        d = y - wl
        src = wl + 1 - d
        if src < 1:
            break
        slide = int(round((0.4 + 0.09 * d) * math.sin(u + 1.1 * (d // 2))))
        for x in range(N):
            q = x - slide
            if not (0 <= q < N and up.on[src, q]):
                continue
            c = up.im[src, q]
            lum = c @ np.array([.299, .587, .114]) / 255
            tint = ink('va_sky', 3.2 + 4.6 * lum) if lum > 0.62 else c * 0.85 + arr('#8A5C98') * 0.15
            broken = _hash(np.floor((x + slide * 2) / 5 + 3 * _hash(d, 0, 4)), d, 11) < 0.10 + 0.030 * d
            a = 0.0 if broken else max(0.18, 0.78 - 0.034 * d)
            if src >= wl - 1:
                a, tint = (0.7 if d == 1 else 0.5), ink('va_ridge', 1.2)
            im[y, x] = water[y, x] * (1 - a) + tint * a


def rings(im, P, p):
    """Rings on the glass where the tongs go in: each widens a pixel a pose, a pale line with a dark one inside, and fades."""
    cx, cy = P['stand'] + 12.6 * P['man'], P['wl'] + 3
    for born, strong in P['rings']:
        age = (p - born) % BEATS
        if age > 11:
            continue
        fade = strong * (1 - age / 12.0)
        for less, step, on in ((0, 10, YY > P['wl']), (2.4, 1.6, YY > cy)):
            reach = 2.2 + 1.15 * age - less
            if reach < 1:
                continue
            disc = np.hypot(XX - cx, (YY - cy) * 2.8) <= reach
            core = disc & np.roll(disc, 1, 0) & np.roll(disc, -1, 0) & np.roll(disc, 1, 1) & np.roll(disc, -1, 1)
            on = on & disc & ~core
            im[on] += (ink(GLASS, step) - im[on]) * whole((1.0 if less == 0 else 0.7) * fade, 8)


# ---- the plan

PLAN = {
    True: dict(
        horizon=19, sky=[(0, 1.8), (6, 3.2), (12, 5.6), (16, 7.2), (19, 8.2)], sun=(50, 14.6), haze=4.0,
        clouds=[(18, 7, 15, 0.9), (40, 4, 10, 0.9), (30, 11, 12, 0.8)],
        shore=[(0, 0.8), (10, 2.2), (20, 2.6), (30, 1.6), (40, 1.0), (54, 1.0), (64, 2.4)],
        water=[7.1, 5.8, 4.8, 4.0, 3.0, 2.0],
        bow=2, stern=61, wl=46, rake=0.30, well=27,
        sheer=[(2, 31), (9, 34.0), (17, 36.6), (27, 38.8), (40, 40), (52, 40), (61, 39)],
        beam=[(2, 0), (6, 1), (16, 2), (28, 4), (50, 4), (61, 3)],
        rail=40, cabin=(11, 37), bushel=(30, 39), stand=38, man=1.0, heap=48, perch=(21, 25),
        rings=[(5, .7), (12, 1), (18, .5), (24, 1), (29, .8)],
        circle=[('u', 20, 23, True), ('d', 14, 19, True), ('m', 8, 15, True), ('m', 4, 10, True), ('u', 9, 6, False),
                ('m', 16, 5, False), ('m', 24, 6, False), ('d', 27, 8, False), ('m', 29, 11, True), ('m', 26, 13, True),
                ('u', 21, 14, True), ('m', 16, 15, True), ('m', 11, 17, True), ('u', 9, 20, False), ('m', 13, 21, False),
                ('m', 17, 21, False), ('u', 20, 22, False)],
        others=[dict(x=57, y=25, a=1.5, b=1.5, at=0, turn=1), dict(x=48, y=8, a=4, b=1.5, at=11, turn=-1, small=1)]),
    False: dict(
        horizon=29, sky=[(0, 2.0), (4, 2.5), (14, 4.0), (22, 6.2), (29, 8.3)], sun=(50, 24.6), haze=4.0,
        clouds=[],
        shore=[(0, 0.8), (10, 2.0), (20, 2.2), (30, 1.6), (40, 1.0), (54, 1.0), (64, 2.2)],
        water=[7.1, 5.8, 4.9, 4.1, 3.1, 2.2],
        bow=4, stern=59, wl=53, rake=0.30, well=26,
        sheer=[(4, 40), (10, 42.6), (17, 44.8), (26, 46.8), (38, 48), (50, 48), (59, 47)],
        beam=[(4, 0), (8, 1), (16, 2), (28, 3), (50, 3), (59, 3)],
        rail=48, cabin=(11, 45), bushel=(28, 47), stand=36, man=0.86, heap=45, perch=(19, 35),
        rings=[(5, .7), (12, 1), (18, .5), (24, 1), (29, .8)],
        circle=[('u', 18, 33, True), ('d', 13, 33, True), ('m', 7, 34, True), ('m', 2, 36, True), ('m', -5, 38, True),
                ('m', -12, 39, True), ('m', -12, 39, True), ('m', -12, 39, True), ('m', -12, 39, True),
                ('m', -12, 33, False), ('m', -6, 33, False), ('m', 0, 33, False), ('d', 6, 33, False),
                ('m', 10, 32, False), ('u', 14, 32, False), ('m', 16, 33, False), ('u', 18, 33, False)],
        others=[dict(x=57, y=37, a=1.5, b=1.5, at=0, turn=1), dict(x=29, y=32, a=1, b=0.8, at=11, turn=-1, small=1)]),
}
_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P)
        shore(im, P)
        far, near = hull(P)
        I = inks()
        far.sprite(CABIN[art], P['cabin'][0], P['cabin'][1], I)
        far.sprite(BUSHEL[art], P['bushel'][0], P['bushel'][1], I)
        _STILL[art] = im, far, near
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, far, near = still(art)
    im = back.copy()
    s = glass(P, p)
    on = YY >= P['horizon']
    im[on] = colours(GLASS, whole(np.clip(s, 0, 9.4), 2))[on]
    inner, man, front, entry, drip = person(P, p, art)
    up = Cut()
    gull, birds = Cut(), Cut()
    flying = gull_on_roof(p, P)
    if flying is None:
        draw_gull(gull, 'perch', *P['perch'])
    else:
        draw_gull(birds, *flying)
    for L in (far, gull, heap(P, p, art), inner, near, man):
        up.im[L.on], up.on = L.im[L.on], up.on | L.on
    mirror(im, P, up, s, p)
    rings(im, P, p)
    up.lay(im)
    front.lay(im)
    if drip is not None:
        c = ink(GLASS, 10)
        for j, (dx, dy) in enumerate(((-1, 5), (2, 7), (1, 10))):
            y = drip[1] + dy + (p % 2)
            if y < P['wl'] + 3:
                im[int(y), int(round(drip[0] + dx))] = c
    for o in P['others']:
        u = 2 * math.pi * (p + o['at']) / BEATS
        x, y = o['x'] + o['a'] * math.sin(u), o['y'] + o['b'] * math.cos(u)
        shape = ('small', 'small2')[(p // 4) % 2] if o.get('small') else 'mmmmmudd'[(p // 2) % 8]
        draw_gull(birds, shape, x, y, math.cos(u) * o['turn'] < 0)
    birds.lay(im)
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
    skies = {'dawn': [(y, hexc(ink('va_sky', s))) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:27, 32]} | {hexc(c) for c in inks().values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
