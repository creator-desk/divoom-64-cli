"""lake-mcdonald-stones: an empty white rowing boat floating over red, green and blue stones in clear water, with mountains at sunset, for the Montana series on a 64x64 LED panel.

The picture. We stand at the foot of Lake McDonald in Glacier and look down through the water at our feet and up the lake to its head. The bed is smooth rounded stones, brick red, green, slate blue and violet with a few cream ones,
large near us and smaller and bluer farther out, until the lake turns deep teal and then mirrors the sunset. A wooden rowing boat, painted white outside and varnished inside, lies on a slack line to the shore with its oars shipped. It
floats clear of the bottom: its shadow lies on the stones below it and to the right. Dark wooded slopes come down on both sides to a row of sharp peaks, apricot where the last sun falls and blue-violet in the shade. The peaks are invented.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The water is quiet. A cutthroat trout slips in over the near stones with its shadow under it, passes through the boat's shadow and goes out on the right.
The boat stirs on its line as it goes by, a drop from the line starts a ring on the water, and the boat settles back. All the while thin ripple lines drift toward us, bending the stones a little, each into the place of the next.

The face. The lake begins twelve rows lower, the boat is smaller, the tall peaks stand at the sides and low ones in the middle. Nothing at x 10-54 above row 28 changes.

The drawing. Ramps and helpers come from the series' opener, going-to-the-sun; the ones named mt_mcdonald_* belong to this design. Each part moves on its own frame of the beat (see scene), so that no step changes much of the panel."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lake-mcdonald-stones'
FRAMES, SPEED = 48, 200
META = {"title": "Lake McDonald", "category": "nature",
        "description": "A white wooden rowing boat floats over red, green and blue stones in the perfectly clear water of Lake McDonald in Glacier, Montana, as the mountains glow at sunset and a trout slips by below. "
                       "#montana #glacier #pixelart"}
# the series' dark pair, for pale skies: a clock in deep mountain blue and a date in dark rust; every pixel behind it has relative luminance 0.299 or more
TEXT = ('#08244A', '#561804')

# the opener's ramps, shadow .. full light, 11 steps (0-10), then this design's own
pk.register_ramps({
    # perfectly clear lake water, its bed showing: navy (0-1), clear blue (2-4), blue-green (5-6), glass (7-8), shine (9-10)
    'mt_clear': pk.make_ramp(['#0C2460', '#164C8C', '#2A7CA8', '#62AEB4', '#B4DACA', '#FFF4DC']),
    # layered mountain rock, grey-violet: ink violet (0-1), slate violet (2-3), mauve (4-5), warm stone (6-7), apricot cream (8-10)
    'mt_rock': pk.make_ramp(['#1C1A48', '#3E3870', '#6E5A90', '#AC8AA0', '#E2BEAA', '#FFECCE']),
    # coloured lake stones: red, green and blue, each from deep water shade to a wet shine
    'mt_stone_red': pk.make_ramp(['#2C1848', '#642A58', '#A84258', '#DC6E66', '#F8AE94', '#FFE8D0']),
    'mt_stone_green': pk.make_ramp(['#0C2C50', '#14565E', '#288466', '#62B47C', '#B0DC9E', '#F2FAD4']),
    'mt_stone_blue': pk.make_ramp(['#141E5C', '#283E90', '#4668BC', '#7C9CDC', '#B8CEF0', '#F4F8F4']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mt_spruce': pk.make_ramp(['#071A3E', '#0A3852', '#125E5C', '#30866A', '#78B68A', '#CEE8BC']),
    # fresh wood, crates, planks, log walls: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'mt_plank': pk.make_ramp(['#341640', '#6E3044', '#AE5C40', '#E29450', '#FCC884', '#FFEECA']),
    # white and cream paint, aprons: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # the clear evening sky at the foot of the lake: blue (0-2), periwinkle (3-4), lilac rose (5-6), apricot (7-8), gold (9-10)
    'mt_mcdonald_sky': pk.make_ramp(['#4C86DC', '#7CA4EC', '#B4B4EC', '#ECB4C8', '#FFB088', '#FFD890']),
    # the surface of the lake far out: deep teal (0-2), blue (3-4), violet (5-6), rose (7-8), apricot gold (9-10)
    'mt_mcdonald_lake': pk.make_ramp(['#08304E', '#0E5070', '#3464A0', '#8C74B8', '#E88CA0', '#FFC088']),
    # the mountains in the last sun: deep blue violet (0-1), violet (2-3), mauve (4-5), rose (6), apricot (7-8), pale gold (9-10)
    'mt_mcdonald_peak': pk.make_ramp(['#2C3478', '#54509C', '#8C70B0', '#DC8494', '#FFAC7C', '#FFE0AC']),
    # lake stones in violet and in cream, like the opener's red, green and blue ones
    'mt_mcdonald_violet': pk.make_ramp(['#201A50', '#443478', '#74589C', '#A888BC', '#D4BEDC', '#F8ECF0']),
    'mt_mcdonald_cream': pk.make_ramp(['#2C2C58', '#5C5878', '#988C90', '#D0BCA0', '#F2E2BC', '#FFFAE4']),
    # a cutthroat trout: ink olive (0-1), olive (2-4), gold (5-7), pale (8-10)
    'mt_mcdonald_trout': pk.make_ramp(['#10203C', '#2C3C38', '#6C6430', '#CC9438', '#F8CC68', '#FFF2C0']),
})
FINE = ('mt_mcdonald_sky', 'mt_mcdonald_lake')      # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='mt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the mountains and the wooded slopes

def peak(T, line, foot, ridge, fade=5, lit=7.0, dark=2.6, spurs=(), snow=(), seed=3):
    """One broad mountain in the last sun. line: its outline as (column, row) points; foot: the row it stands on; ridge: the crooked line from the summit down between the sunny left face and the shaded one; spurs: (polygon, step) faces laid over it.
    Its foot sinks into blue shade, since the low sun no longer reaches it."""
    top = np.round(np.interp(XX, *zip(*line), left=99, right=99))
    on = (YY >= top) & (YY <= foot)
    mid = np.interp(YY, [r[1] for r in ridge], [r[0] for r in ridge])
    s = np.where(XX < mid, lit, dark)
    for pts, step in spurs:
        s = np.where(poly(pts), step, s)
    low = np.clip((YY - foot + fade + 1.6 * (vn(XX, YY, 3.0, seed) - 0.5)) / 3, 0, 1)
    T.put(on, 'mt_mcdonald_peak', whole(s + (np.minimum(s, 2.2) - s) * low, 1))
    for pts in snow:                                                     # a little old snow in slanting gullies
        here = on & poly(pts)
        T.put(here & (XX < mid), 'mt_mcdonald_peak', 9.4)
        T.put(here & (XX >= mid), 'mt_mcdonald_peak', 4.6)


def slope(T, line, foot, light=0.0, seed=2):
    """A dark wooded slope that runs down to the lake: `line` is its crest; soft patches of crowns, a little paler on the crest."""
    top = np.round(np.interp(XX, *zip(*line), left=99, right=99) + 0.9 * (vn(XX, 0 * XX, 2.0, seed) - 0.5))
    on = (YY >= top) & (YY <= foot)
    T.put(on, 'mt_spruce', whole(1.6 + 1.7 * (vn(XX, YY * 1.5, 2.6, seed) - 0.4) + 1.2 * (YY == top) + light, 1))


# ---- the bed of the lake

RAMPS = {'r': 'mt_stone_red', 'g': 'mt_stone_green', 'b': 'mt_stone_blue', 'v': 'mt_mcdonald_violet', 'c': 'mt_mcdonald_cream', 's': 'mt_rock'}


def stone(T, x, y, a, b, tilt, name, step, seed):
    """One smooth lake stone at (x, y), half as wide as `a` and half as deep as `b`, turned by `tilt` degrees: an unlike rounded outline, a lit top edge, two flat tones, a shaded foot and a dark gap round it."""
    t = math.radians(tilt)
    u, v = ((XX - x) * math.cos(t) + (YY - y) * math.sin(t)) / a, (-(XX - x) * math.sin(t) + (YY - y) * math.cos(t)) / b
    at = np.arctan2(v, u)
    h = [float(_hash(float(seed), float(i), 5)) for i in range(5)]
    much = 0.10 if a > 2.6 else 0.0
    k = 2.0 + 0.6 * h[4]
    d = (np.abs(u) ** k + np.abs(v) ** k) ** (1 / k) * (1 + much * np.sin(2 * at + 6.3 * h[0]) + 0.5 * much * np.sin(3 * at + 6.3 * h[1]))
    T.put(d < 1 + 0.7 / b, 'mt_clear', 1.6)
    on = d < 1
    far = np.hypot((XX - x) / a + 0.30, 0.95 * (YY - y) / b + 0.62)                    # how far a pixel is from the stone's sunniest spot
    s = step + np.select([far < 0.62, far < 1.12, far < 1.46], [1.0, 0.1, -0.8], -1.8)
    if a > 2.6:
        rim = on & ~np.roll(on, 1, axis=0) & (far < 1.1)
        s = np.where(rim, step + 2.2, s)
    T.put(on, RAMPS[name], whole(s, 2))


def bed(P):
    """The stones on the bottom, far ones first: small scattered ones row by row out to the deep water, then the large ones near us, laid by hand."""
    T = Tones()
    T.put(YY >= 0, 'mt_clear', 2.2)
    deep, near = P['deep'], P['near']
    y, k = float(deep), 0
    while y < N + 4:
        u = (y - deep) / (N - deep)
        a = 1.7 + 4.0 * u ** 0.95
        x = -2 * a * float(_hash(float(k), 1.0, P['seed']))
        last = ''
        while x < N + a:
            q = [float(_hash(x + i, y, P['seed'])) for i in range(6)]
            w = a * (0.75 + 0.55 * q[0])
            name = 'rgsvbsgvrc'[int(10 * q[1])]
            if name == last:
                name = 'gbrsbv'['rgbvcs'.index(name)]
            last = name
            stone(T, x + w, y + (q[2] - 0.5) * a * 0.7, w, max(0.8, w * (0.50 + 0.16 * q[3])), 24 * (q[4] - 0.5), name, 3.8 + 1.0 * (q[5] - 0.5), k)
            x += 1.75 * w + 0.5
            k += 1
        y += 1.0 + 0.95 * a
    for i, q in enumerate(near):
        stone(T, q[0], q[1], 1.14 * q[2], 1.12 * q[3], *q[4:], 100 + i)
    return T


def clear(P):
    """How much of the water's own colour lies over the bed: almost none at our feet, nearly all far out."""
    return np.interp(YY + 2.2 * (vn(XX, YY * 2, 9.0, 4) - 0.5), P['clear'][0], P['clear'][1])


# ---- ripples

def ripples(P, p):
    """The thin ripple lines: each row of P['lines'] is the middle height of one; through the loop every line moves to the place of the next one nearer, so the loop closes exactly. Returns (how strong the light is on each pixel, how many columns the bed is seen shifted)."""
    t = p / BEATS
    L = P['lines']
    glow, bend = np.zeros((N, N)), np.zeros((N, N))
    for i in range(len(L) - 1):
        q = i + t
        size = np.interp(q, range(len(L)), [0.5 + 0.42 * j for j in range(len(L))])
        y = np.interp(q, range(len(L)), L) + size * (1.5 * np.sin(XX / (4.2 + 1.5 * q) + 1.9 * q) + 0.9 * np.sin(XX / (9.0 + q) - 2.3 * q)) + 0.035 * (XX - 32) * (1 if i % 2 else 1)
        e = YY - np.floor(y + 0.5)
        shown = np.clip((vn(XX + 6 * q, 0 * XX + 2.0 * q, 8.0, 7) - 0.26) / 0.14, 0, 1)
        glow = np.maximum(glow, np.where(e == 0, shown, 0))
        bend = np.where((e > 0) & (e <= 1 + size), 1, bend) if size > 0.9 else bend
    return glow, bend.astype(int)


def surface(T, P, p):
    """The lake farther out: the mountains and the sunset in level broken bands near the far shore, then blue, then deep teal where we begin to look through the surface."""
    h = P['water']
    v = YY - h
    base = np.interp(v, P['shine'][0], P['shine'][1])
    wob = vn(XX + 3 * np.sin(2 * math.pi * p / BEATS + YY), YY * 5.0, 7.0, 6)
    T.put((YY >= h), 'mt_mcdonald_lake', whole(base + P['shine'][2] * (wob - 0.5) * np.clip(v / 2, 0.4, 1), 2))


def ring(im, at, p, first=19, ages=9):
    """The ring that spreads where a drop from the wet line falls: a pale near arc and a fainter far one, open at both sides, wider and weaker with age."""
    a = p - first
    if not 0 <= a < ages:
        return im
    wide = 2.0 + 1.1 * a
    u = (XX - at[0]) / wide
    y = wide * 0.40 * np.sqrt(np.clip(1 - u ** 2, 0, 1))
    here = np.abs(u) < 0.86
    k = np.where(here & (YY == np.floor(at[1] + y + 0.5)), 1.0, np.where(here & (YY == np.floor(at[1] - y + 0.5)) & (a > 1), 0.75, 0)) * (1 - 0.8 * (a / ages) ** 1.5)
    return im * (1 - k[..., None]) + np.array(rgb('#E8F8EE')) * k[..., None]


# ---- the boat

# the boat seen from above its left side, bow up and to the left: R the near rail, r the far rail, s its lit side, S the side near the water, t the transom in shade, I the inside planks, f the floor, C a thwart
BOAT = {
    True: ['RR..........................',
           'sRRrrr......................',
           'ssRIIIrrrr..................',
           '.ssRIIIIIIrrr...............',
           '.sssRfIICCCIIrrrr...........',
           '..sssRfCCCIIIIIIIrrr........',
           '..SsssRCCffffIIIIIIIrrr.....',
           '...SsssRRffffffICCCIIIIrrr..',
           '....SsssRRffffCCCCIIIIIIIrrr',
           '.....SssssRRfCCCffffIIICCCRt',
           '......SSssssRRRfffffffCCCCRt',
           '.........SSsssRRRRfffCCCCRtt',
           '............SSssssRRRRRRRRtt',
           '................SSSsssssstt.',
           '.....................SSSSt..'],
    False: ['RR....................',
            'sRRrrr................',
            'ssRIIIrrr.............',
            '.ssRIICCIrrr..........',
            '..sssRCCIIIIrrr.......',
            '..SsssRfffIICCIrrr....',
            '...SsssRRffCCCIIIIrrr.',
            '....SssssRRfCffffICCRt',
            '......SSssssRRffffCCRt',
            '.........SSsssRRRRRRtt',
            '.............SSssssstt',
            '.................SSSt.'],
}
OARS = {True: ((8, 4.6, 24, 9.8), (11, 4.2, 25, 8.6)), False: ((6, 4, 17, 8),)}          # the oars, laid inside along the boat: first and last pixel
PAINT = dict(R=('mt_white', 8.6), r=('mt_white', 6.8), s=('mt_white', 6.6), l=('mt_white', 5.4), S=('mt_white', 4.6), t=('mt_white', 2.4), I=('mt_plank', 3.4), f=('mt_plank', 1.8), C=('mt_plank', 6.2), o=('mt_plank', 8.4))
# its shadow on the bed, as corners from the boat's upper left pixel: below it and to the right, with a strip of sunlit stones between
CAST = {True: [(8, 15.6), (13, 15.2), (20, 17), (28, 18.6), (35, 21), (37, 23.4), (32, 25), (25, 24.4), (16, 22.2), (10, 19)],
        False: [(7, 12.6), (11, 12.2), (17, 13.6), (24, 15.2), (28, 17), (29, 18.6), (25, 19.6), (19, 19), (12, 17.2), (8, 15)]}


# the white side mirrored in the water under it: (column, row, length, strength) from the boat's upper left pixel
GLEAM = {True: ((3, 9, 3, 0.55), (6, 12, 4, 0.6), (9, 14, 5, 0.6), (15, 16, 4, 0.5), (21, 17, 4, 0.5)),
         False: ((4, 8, 3, 0.55), (6, 10, 4, 0.6), (11, 12, 4, 0.55), (16, 14, 3, 0.5))}


def hull(art):
    """The pixels of the boat as (column, row, letter), with the line between two planks on its side and the oars laid inside."""
    rows = [list(r) for r in BOAT[art]]
    for x in range(3, len(rows[0])):
        col = [r[x] for r in rows]
        if 'R' in col:
            y = len(col) - 1 - col[::-1].index('R') + 2
            if y < len(rows) - 1 and rows[y][x] == 's':
                rows[y][x] = 'l'
    for x0, y0, x1, y1 in OARS[art]:
        for x in range(x0, x1 + 1):
            y = math.floor(y0 + (y1 - y0) * (x - x0) / (x1 - x0) + 0.5)
            if rows[y][x] in 'IfC':
                rows[y][x] = 'o'
    return [(x, y, c) for y, r in enumerate(rows) for x, c in enumerate(r) if c != '.']


def swing(k):
    """How many columns the boat has swung out on its line at frame k: it stirs as the trout goes by under it, and settles back."""
    return int(np.interp(k, *zip(*((0, 0), (21, 0), (22, 1), (24, 1), (25, 2), (33, 2), (34, 1), (39, 1), (40, 0), (47, 0)))))


# ---- the trout

# a cutthroat trout seen from a little above, swimming right: o its olive back and fins, g gold, k spots, c the pale side, e its eye; three drawings of one tail beat
TROUT = [['oo......ooo....',
          '.ooo.okgkgggo..',
          '..oggccccccccgo',
          '.ooo.ccccccceg.',
          'oo......gg.....'],
         ['oo.............',
          '.ooo....ooo....',
          '..og.okgkgggo..',
          '.ooggccccccccgo',
          '.oo..ccccccceg.',
          '........gg.....'],
         ['........ooo....',
          '.oo..okgkgggo..',
          '.ooggccccccccgo',
          '..og.ccccccceg.',
          '.ooo....gg.....',
          'oo.............']]
FISH = dict(o=('mt_mcdonald_trout', 6.0), g=('mt_mcdonald_trout', 7.6), k=('mt_mcdonald_trout', 4.8), c=('mt_mcdonald_trout', 9.6), e=('mt_mcdonald_trout', 0.4))


def trout(P, p):
    """Where the trout is at pose p: (column of its tail, row of its back, drawing), or None."""
    q = p - 3
    x = -12 + 4 * q
    if q < 1 or x >= N:
        return None
    u = (x + 12) / 76
    return x, int(round(np.interp(u, P['swim'][0], P['swim'][1]))), (0, 1, 0, 2)[q % 4]


# ---- the picture

PLAN = {
    True: dict(
        rope=(4, 4), ring=(10, 37), fade=5, water=21, deep=30, seed=4, boat=(26, 25),
        sky=[(0, 1.0), (5, 2.5), (9, 4.5), (13, 6.5), (18, 8.5)],
        peaks=(dict(line=[(19, 20), (24, 15), (27, 13), (30, 14), (34, 17), (40, 20)], foot=20, ridge=[(27, 13), (28, 16), (27, 20)], lit=6.4, dark=3.4),
               dict(line=[(-6, 14), (0, 10), (3, 8), (6, 8), (9, 10), (13, 12), (19, 17), (24, 20)], foot=20, ridge=[(6, 8), (7, 11), (5, 14), (9, 17), (8, 20)], spurs=(([(12, 11), (13, 14), (12, 18), (17, 18), (16, 14)], 5.0), ([(1, 9), (3, 11), (1, 15), (-3, 15), (-1, 11)], 5.6)), snow=([(4, 9), (5, 11), (3, 14), (2, 13)],)),
               dict(line=[(28, 20), (33, 14), (36, 10), (39, 5), (41, 3), (43, 3), (45, 6), (49, 8), (53, 12), (58, 12), (68, 18)], foot=20, ridge=[(43, 3), (42, 7), (45, 10), (42, 14), (46, 20)], snow=([(40, 6), (41, 8), (39, 12), (38, 11)], [(46, 9), (48, 13), (47, 16), (45, 12)], [(36, 13), (37, 15), (35, 17)]),
                    spurs=(([(48, 8), (51, 12), (49, 18), (55, 18), (54, 12)], 5.4), ([(38, 9), (39, 12), (37, 18), (34, 18), (37, 13)], 5.0)))),
        slopes=(([(-1, 13), (6, 15), (14, 18), (20, 19.4), (25, 20.4)], 0.0), ([(34, 20.4), (40, 18), (48, 16), (55, 13), (64, 10)], -0.4)),
        shine=([0, 1, 3, 5, 7, 9, 12, 40], [2.4, 5.0, 8.2, 7.6, 6.0, 4.2, 2.2, 1.0], 3.4),
        clear=([29, 32, 36, 43, 54], [1.0, 0.78, 0.5, 0.2, 0.1]),
        lines=[27, 31, 36, 42, 50, 59, 70], swim=([0, 0.3, 0.6, 1], [55, 50, 43, 35]),
        near=((31, 41, 3.4, 1.9, 6, 'c', 5.0), (39, 42, 3.4, 1.9, 8, 'r', 5.0), (46, 42.6, 3.2, 1.8, 10, 'c', 4.4), (57, 45, 4.2, 2.5, 10, 'r', 4.4), (8, 46, 4.4, 2.6, -8, 's', 4.4), (20, 49, 4.6, 2.8, 12, 'g', 4.6), (49, 51, 4.8, 2.9, -10, 'v', 4.0), (33, 51, 4.4, 2.6, 4, 's', 4.2), (60, 51, 4.6, 2.8, 4, 'b', 4.2),
              (2, 52, 5.0, 3.2, 10, 'r', 5.0), (11, 55, 5.4, 3.3, -6, 'b', 4.4), (59, 57, 5.6, 3.4, -6, 's', 4.6), (25, 56, 5.4, 3.3, 8, 'r', 5.6), (40, 57, 5.8, 3.5, -10, 'g', 5.0), (50, 60, 5.6, 3.5, 8, 'r', 5.0),
              (3, 61, 6.0, 3.8, 6, 'g', 4.8), (17, 62, 6.4, 4.0, -8, 'v', 4.4), (32, 63, 6.2, 4.0, 10, 'b', 4.6), (45, 66, 6.0, 3.8, -6, 'c', 5.0), (60, 65, 6.4, 4.2, 8, 'g', 4.6))),
}
PLAN[False] = dict(
    PLAN[True], rope=(4, 4), ring=(13, 48), fade=3, water=33, deep=40, boat=(32, 37),
    sky=[(0, 1.0), (8, 1.75), (16, 3.0), (22, 4.75), (27, 6.75), (32, 8.5)],
    peaks=(dict(line=[(16, 32), (21, 29), (24, 27), (26, 27), (29, 29), (35, 32)], foot=32, ridge=[(25.5, 27), (27, 29), (26, 32)], lit=6.6, dark=3.4),
           dict(line=[(-6, 26), (-1, 22), (3, 18), (5, 17), (7, 20), (10, 25), (15, 29), (21, 32)], foot=32, ridge=[(5, 17), (6, 21), (4, 25), (8, 29), (7, 32)], spurs=(([(8, 22), (9, 26), (8, 30), (13, 30), (11, 26)], 5.0),),
                snow=([(3, 19), (4, 21), (2, 24), (1, 23)],)),
           dict(line=[(29, 32), (33, 30), (37, 27.6), (39, 27), (42, 28), (46, 30), (52, 32)], foot=32, ridge=[(39, 27), (40, 29), (39, 32)], lit=7.0, dark=3.0),
           dict(line=[(44, 32), (49, 29), (53, 27), (56, 22), (59, 18), (61, 19), (68, 25)], foot=32, ridge=[(59, 18), (60, 23), (58, 27), (61, 32)], snow=([(57, 21), (58, 23), (56, 27), (55, 26)],))),
    slopes=(([(-1, 25), (6, 27), (14, 30), (22, 32.4)], 0.0), ([(34, 32.4), (41, 31), (49, 29.4), (57, 26), (64, 22)], -0.4)),
    shine=([0, 1, 3, 5, 7, 9, 40], [2.4, 5.0, 8.2, 7.4, 5.0, 2.6, 1.0], 3.4),
    clear=([39, 42, 46, 52, 60], [1.0, 0.65, 0.36, 0.2, 0.1]),
    lines=[38, 41.5, 46, 52, 59, 68], swim=([0, 0.3, 0.6, 1], [57, 54, 49, 43]),
    near=tuple(q for q in PLAN[True]['near'] if q[1] > 50.5))
_BED = {}


def scene(art, k=0):
    """Frame k. The trout and the ring move on the first two frames of each beat, the boat on the second, the ripples on the third, so no step changes much of the panel."""
    P = PLAN[art]
    p, w = beat(k), 2 * ((k + 1) // 3) % BEATS
    if art not in _BED:
        T = bed(P)
        uncross(T)
        _BED[art] = T
    B = _BED[art]
    h = P['water']
    glow, bend = ripples(P, w)
    bx, by = P['boat'][0] + swing(k), P['boat'][1]
    boat = hull(art)
    solid = np.zeros((N, N), bool)
    for x, y, c in boat:
        if 0 <= by + y < N and 0 <= bx + x < N:
            solid[by + y, bx + x] = True
    # the bed, seen through the ripples, with the shadows that lie on it
    cols = np.clip(XX.astype(int) + bend, 0, N - 1)
    rows = YY.astype(int)
    G = Tones()
    G.names = list(B.names)
    G.step, G.name = B.step[rows, cols].copy(), B.name[rows, cols].copy()
    dark = poly([(bx + x, by + y) for x, y in CAST[art]])[rows, cols]
    hidden, under = dark.copy(), np.zeros((N, N), bool)
    fish = trout(P, p)
    if fish:
        for j, r in enumerate(TROUT[fish[2]]):
            for i, c in enumerate(r):
                x, y = fish[0] + i + 3, fish[1] + j + 5
                if c != '.' and 0 <= x < N and 0 <= y < N:
                    under[y, x] = True
    im = np.zeros((N, N, 3))
    G.lay(im)
    shade = np.maximum(0.78 * dark, 0.60 * under)[..., None]                                     # a shadow on the bed is one clear shape: every stone in it goes toward the same deep blue
    im = im * (1 - shade) + np.array(rgb('#0A1646')) * shade
    if fish:
        F = Tones()
        F.sprite(TROUT[fish[2]], fish[0], fish[1] + len(TROUT[fish[2]]) - 1, FISH)
        body = F.step >= 0
        edge = body.copy()
        for q in ((1, 0), (-1, 0), (0, 1), (0, -1)):                      # a soft dark line sets it off from the coloured stones
            edge |= (np.roll(body, q[0], axis=0) if q[0] else np.roll(body, q[1], axis=1)) & (np.abs(XX - fish[0] - 7) < 12)
        rim = (0.62 * (edge & ~body))[..., None]
        im = im * (1 - rim) + np.array(rgb('#0A1646')) * rim
        F.lay(im)
        veil = (0.25 * hidden * (F.step >= 0))[..., None]                   # it dims as it crosses the boat's shadow
        im = im * (1 - veil) + np.array(rgb('#0A1646')) * veil
    W = Tones()
    surface(W, P, w)
    top = np.zeros((N, N, 3))
    W.lay(top)
    calm = np.ones((N, N))                                               # the ripples go quiet round the trout and where the ring spreads, so that both can be read
    if fish:
        calm = np.clip(np.hypot(np.maximum(0, np.abs(XX - fish[0] - 7) - 6), np.maximum(0, np.abs(YY - fish[1] - 2) - 1)) / 3 - 0.5, 0, 1)
    x, y = P['ring']
    calm = calm * (1 - float(ease((w - 13) / 5) * ease((32 - w) / 4)) * np.clip(1.6 - np.hypot((XX - x) / 11, (YY - y) / 5), 0, 1))
    glow = glow * calm
    far = np.round(clear(P) * 10)[..., None] / 10
    im = im * (1 - far) + top * far
    g = (np.interp(YY, [h + 8, N - 6], [0.50, 0.70]) * glow * (YY > h + 8))[..., None]
    warm = np.clip((h + 24 - YY) / 12, 0, 1)[..., None]                   # far out a ripple mirrors the sunset, near us the pale sky
    im = im * (1 - g) + (np.array(rgb('#DCF6EC')) * (1 - warm) + np.array(rgb('#F4A8B4')) * warm) * g
    for x, y, long, much in GLEAM[art]:                                  # the white hull in the water beside it, in a few broken level pieces
        at = (YY == by + y) & (XX >= bx + x) & (XX < bx + x + long)
        im[at] = im[at] * (1 - much) + np.array(rgb('#D4CCF0')) * much
    im = ring(im, P['ring'], p)
    # the land and the sky, and what floats
    T = Tones()
    sky(T, P['sky'], ramp='mt_mcdonald_sky')
    for q in P['peaks']:
        peak(T, fade=P['fade'], **q)
    for line, light in P['slopes']:
        slope(T, line, h - 1, light)
    T.step[h:] = -1
    T.name[h:] = -1
    foot = solid & ~np.roll(solid, -1, axis=0)
    T.put(np.roll(foot, 1, axis=0) & ~solid & (YY > by + 5), 'mt_clear', 0.6)
    for x, y, c in boat:
        T.dot(bx + x, by + y, *PAINT[c])
    (x0, y0), sag, end = (bx - 1, by + 1), P['rope'][0] - 0.75 * swing(k), P['rope'][1]
    hang = [(x0 - x) / (x0 + 1) for x in range(x0 + 1)]                  # the slack line to the shore at our left, hanging from the bow
    hang = [math.floor(y0 + end * u + sag * 4 * u * (1 - u) + 0.5) for u in hang]
    for x, y in enumerate(hang):
        if 0 < x < x0 and hang[x - 1] == hang[x + 1]:                    # no lone pixel out of line
            y = hang[x - 1]
        T.dot(x, y, 'mt_plank', 7.4)
    T.lay(im)
    return im


def steady(film):
    """The few pixels that would brighten twice within half a second, where a ripple meets the trout or the ring, leave out the single darker frame between."""
    for _ in range(6):
        g, clean = pk.lightness(film), True
        for y, x in np.argwhere(np.ptp(g, axis=0) >= 6):
            tops = [int(t + np.argmin(g[:, y, x])) for t in pk._peaks(g[:, y, x], 6.0)]        # counted from its darkest frame
            for i, j in zip(tops, tops[1:] + [t + FRAMES for t in tops[:1]]):
                if 0 < j - i <= 2:
                    film[(i + 1) % FRAMES, y, x] = film[i % FRAMES, y, x]
                    clean = False
        if clean:
            break
    return film


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = steady(np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)]))
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lake')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('mt_mcdonald_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
