"""montauk-light: the red and white lighthouse at Montauk Point at first light, with surf on the boulders and anglers small on the rocks.

The picture. Low down among the wet boulders, looking along the shore. On the left a grassy bluff carries the eight-sided white tower with its one broad red-brown band, dark lantern and low white
keeper's house. The sun has not come up: a band of rose, apricot and pale gold lies on the sea's horizon at the right, cool blue above it. A big wave comes in at the lower right, deep blue-green with
a lit, see-through shoulder, and bursts white on the rocks. Three anglers stand on a low point of boulders against the bright water.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the burst at its height. It falls, runs back down between the boulders in white threads, and the sea goes quiet; one
angler's rod bends, he lifts it and a small silver fish comes up; the next swell rises, leans over and breaks, and the burst climbs to where it was. The lamp swells and sinks once; gulls wheel.

The face. The tower stands in the left side column, the clock and date on plain sky; nothing at x 10-54 above row 28 changes, and the surf stays below row 40.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'montauk-light'
FRAMES, SPEED = 48, 200
META = {"title": "Montauk Point", "category": "nature",
        "description": "First light at Montauk Point: a wave bursts on the boulders below the red and white lighthouse while three anglers fish from the rocks. "
                       "#newyork #lighthouse #pixelart"}
# the series' day pair, dark on pale: a wine-brown clock and a harbour-teal date
TEXT = ('#43102A', '#062C3C')

# The series' ramps used here, then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and day sky: harbour blue (0-1), clear blue (2-3), lilac (4), rose (5-6), apricot (7-8), pale gold (9-10)
    'ny_sky': pk.make_ramp(['#6888CA', '#98B0E0', '#CCC0E0', '#F4BCC0', '#FFCC9C', '#FFEEBC']),
    # river and harbour water: ink violet (0-2), slate violet (3-4), lilac (5-6), peach (7-8), gold (9-10)
    'ny_harbour': pk.make_ramp(['#262A5C', '#48508E', '#7C7EB8', '#B8A0C4', '#F2B8AC', '#FFE4AC']),
    # falling white water and foam: deep blue-green (0-1), blue (2-4), pale blue (5-6), white (7-8), sunlit white (9-10)
    'ny_foam': pk.make_ramp(['#2C6088', '#5490B4', '#8CBCD4', '#C0DEE8', '#E8F4F0', '#FFFBEA']),
    # brownstone: plum shade (0-2), chocolate (3-4), brownstone (5-6), rosy tan (7-8), sunlit edge (9-10)
    'ny_brownstone': pk.make_ramp(['#2A1638', '#542840', '#844040', '#B4644C', '#E29C6C', '#FFDCA0']),
    # wet dark gorge rock: ink (0-2), slate blue (3-4), blue-green slate (5-6), wet shine (7-8), pale glint (9-10)
    'ny_gorge': pk.make_ramp(['#10183C', '#22345C', '#38587C', '#5494A2', '#98CCB8', '#EEF6CE']),
    # grass and vineyard rows: teal shade (0-2), grass (3-5), bright grass (6-7), sunlit (8-10)
    'ny_grass': pk.make_ramp(['#17465A', '#1E7054', '#42984A', '#86BE4A', '#D0DA62', '#FCF0A4']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # painted steel and boat hulls: navy (0-2), harbour blue (3-5), pale blue (6-7), warm edge (8-10)
    'ny_steel': pk.make_ramp(['#14204C', '#244678', '#3C72A4', '#78AACC', '#C8D8E6', '#FFF4DA']),
    # lamps and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ny_lamp': pk.make_ramp(['#301648', '#782C50', '#C85240', '#F8943C', '#FFD068', '#FFF6D0']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # yellow flowers (marigold, sunflower): russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
    # the near sea with first light behind it: deep blue-green (0-2), sea green (3-5), light through the wave (6-8), glint (9-10)
    'ny_montauk_surf': pk.make_ramp(['#0E2450', '#12476E', '#1A7488', '#3CA89C', '#92DCBC', '#F4F8D4']),
    # the tower's paint: blue-violet shade (0-2), lilac (3-5), rose (6-7), rosy cream (8-10)
    'ny_montauk_paint': pk.make_ramp(['#545CA4', '#8488C8', '#B8B0E0', '#E8C4DC', '#FFDCCC', '#FFF6DE']),
    # its red-brown band: plum shade (0-3), red-brown (4-6), sunlit red (7-10)
    'ny_montauk_band': pk.make_ramp(['#38163C', '#5E2040', '#8C2E3C', '#B8443C', '#E06C50', '#FFB088']),
    # wet boulders, violet: ink (0-2), violet (3-5), lilac (6-7), first light on the edge (8-10)
    'ny_montauk_violet': pk.make_ramp(['#1C1A48', '#383070', '#5E4C94', '#9474AC', '#E4A4AC', '#FFE0B4']),
    # wet boulders, rust: wine (0-2), rust (3-5), copper (6-7), first light (8-10)
    'ny_montauk_rust': pk.make_ramp(['#2C1640', '#582A4C', '#8E4450', '#C46C54', '#F4A468', '#FFE2AC']),
    # wet boulders, weed and sea-green: ink teal (0-2), sea green (3-5), pale weed (6-7), first light (8-10)
    'ny_montauk_weed': pk.make_ramp(['#102444', '#1C4658', '#30706C', '#6AA07C', '#CCCC90', '#FFEEB8']),
})
FINE = ('ny_sky',)          # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


def trace(pts, ease_=True):
    """The pixels of a thin line through (x, row) points, once each and in order, with no doubled corners."""
    P = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.linspace(0, at[-1], int(at[-1] * 12) + 2)
    f = curve if ease_ else lambda p, q: np.interp(q, [i for i, _ in p], [j for _, j in p])
    xs, ys = f(list(zip(at, P[:, 0])), s), f(list(zip(at, P[:, 1])), s)
    out = []
    for q in zip(np.floor(xs + 0.5).astype(int).tolist(), np.floor(ys + 0.5).astype(int).tolist()):
        if not out or out[-1] != q:
            out.append(q)
            while len(out) > 2 and abs(out[-1][0] - out[-3][0]) == 1 and abs(out[-1][1] - out[-3][1]) == 1:
                out.pop(-2)
    return out


def river(T, top, bands, ramp='ny_harbour', seed=2):
    """Still water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def dashes(T, rows, p=0, ramp='ny_harbour'):
    """Level dashes of light lying still on water: rows of (row, [(first column, length), ...], step). Each row swells and dims by under a step once a loop, one row after the other."""
    for i, (y, marks, step) in enumerate(rows):
        lift = 0.9 * math.sin(2 * math.pi * p / BEATS + 1.9 * i)
        for x, long in marks:
            for q in range(x, x + long):
                T.dot(q, y, ramp, step + lift)


# ---- the picture

# the lantern by hand: k dark iron, K its sunny side, g the lamp's glass, r the gallery, R its sunny side, s the shade under it
LANTERN = {True: ['....kK....',
                  '...kkKK...',
                  '..kkkkKK..',
                  '..kggggK..',
                  '..kggggK..',
                  '..kggggK..',
                  '.rrrrrrRR.',
                  'rrrrrrrRRR',
                  '.ssssssSS.'],
           False: ['..kK..',
                   '.kkKK.',
                   '.kggK.',
                   '.kggK.',
                   'rrrrRR',
                   '.ssSS.']}

# an angler looking out to sea on the right: h cap or hair, s skin, c jacket, d its shade, t waders, q the far leg
ANGLER = {'hold': ['.hh.',
                   '.hs.',
                   'dcc.',
                   'dccs',
                   'dcc.',
                   '.tt.',
                   '.tq.',
                   '.tq.'],
          'lean': ['hh..',
                   'hs..',
                   'dcc.',
                   'dccs',
                   '.cc.',
                   '.tt.',
                   '.tq.',
                   'tq..']}
LOOKS = [dict(h=('ny_iron', 1.0), s=('ny_wood', 6.0), c=('ny_tomato', 5.2), d=('ny_tomato', 2.6)),
         dict(h=('ny_steel', 2.0), s=('ny_wood', 7.0), c=('ny_white', 8.6), d=('ny_white', 4.0)),
         dict(h=('ny_iron', 1.0), s=('ny_wood', 4.8), c=('ny_marigold', 5.8), d=('ny_marigold', 2.6))]

# the catch, held by its mouth: w silver side, b blue back and tail, e eye
FISH = ['.bbb.b',
        'wewwb.',
        '.www.b']
FISH_INKS = dict(w=('ny_white', 9.0), b=('ny_steel', 3.6), e=('ny_iron', 1.0))

# a gull wheeling, wings up, level, down: w body, g wings
GULL = [['g.....g', '.gg.gg.', '...ww..'],
        ['.gg.gg.', 'g..ww.g'],
        ['..wwgg.', '.gg...g', 'g......'],
        ['.gg.gg.', 'g..ww.g']]

V, R, G = 'ny_montauk_violet', 'ny_montauk_rust', 'ny_montauk_weed'

PLAN = {
    True: dict(
        sky=[(0, 0.0), (8, 0.75), (15, 2.0), (21, 3.5), (26, 5.25), (31, 7.0), (36, 8.25)], glow=(62, 37, 24, 1.6, 0.45), horizon=36,
        bars=[(38, 62, 12, 3.0), (46, 70, 19, 5.0), (26, 47, 25, 5.5)],
        tower=dict(left=[(11, 8), (21, 7), (33, 6)], right=[(11, 15), (16, 16), (26, 17)], rows=(11, 37), band=(19, 28), windows=((11, 14, 2), (12, 22, 2), (11, 32, 2)), lantern=(7, 2)),
        house=(19, 27, 34, 38, 30), chimney=(21, 29),
        crest=[(-1, 37.4), (8, 37.4), (20, 38), (25, 38.6), (28, 40.4), (30, 43.6), (32, 48), (34, 52)],
        far=[(41, 50.4, 5.6, 4.2, V, 3.4), (30.4, 49.6, 6.6, 3.8, R, 3.2), (21, 51, 5.0, 3.2, G, 2.6), (11.4, 49.6, 6.4, 3.8, V, 2.6), (2, 50.6, 5, 3.2, R, 2.4)],
        near=[(54, 62.4, 7.0, 4.4, V, 3.4), (39.4, 59.8, 8.0, 5.8, G, 3.6), (22.6, 58.4, 10.4, 6.6, R, 3.8), (3.6, 59.4, 10.6, 7.4, V, 3.4), (32, 65.4, 6.4, 4.2, V, 4.2), (13.4, 65.4, 6.6, 3.6, G, 3.4)],
        bands=[(37, 8.0), (39, 6.6), (42, 5.4), (45, 4.2), (48, 3.2)], surf=50,
        path=[(38, [(50, 12)], 9.6), (40, [(47, 5), (55, 7)], 9.2), (42, [(51, 6), (60, 4)], 8.4), (44, [(56, 6)], 7.4)],
        men=[(40, 46, 0, 'hold'), (34, 46, 1, 'lean'), (27, 46, 2, 'hold')], rods=[(11, -10), (8, -13), (5, -12)], line=48, gulls=[(47, 5.4, 6, 2, 0), (31, 15, 4, 2, 13), (57, 24, 3, 1.4, 22)],
        wave=(0, 0, 1.0), halo=5.5),
    False: dict(
        sky=[(0, 0.75), (8, 0.75), (16, 1.0), (22, 2.0), (28, 3.5), (33, 5.25), (40, 7.75)], glow=(62, 41, 25, 1.6, 0.42), horizon=40,
        bars=[(40, 64, 31, 5.75), (26, 45, 35, 6.5)],
        tower=dict(left=[(17, 3), (29, 2)], right=[(17, 7), (22, 8), (36, 9)], rows=(17, 41), band=(24, 32), windows=((5, 19, 2), (6, 27, 2), (5, 36, 2)), lantern=(2, 11)),
        house=(12, 19, 37, 41, 34), chimney=(14, 33),
        crest=[(-1, 41), (8, 41), (17, 41.4), (21, 43), (23, 46), (25, 50), (27, 54)],
        far=[(32, 53.2, 5.0, 3.6, V, 3.4), (22, 52.6, 6.2, 3.4, R, 3.2), (12.6, 53.6, 4.8, 2.8, G, 2.6), (4, 52.6, 6, 3.4, V, 2.6)],
        near=[(54, 63, 7.0, 3.8, V, 3.4), (39, 61, 7.6, 4.8, G, 3.6), (22.6, 60.2, 9.8, 5.4, R, 3.8), (3.8, 61, 10, 5.8, V, 3.4), (31.4, 66, 6.2, 4, V, 4.2), (13.4, 66, 6.4, 3.4, G, 3.4)],
        bands=[(41, 8.0), (43, 6.6), (45, 5.4), (48, 4.2), (51, 3.2)], surf=53,
        path=[(42, [(48, 12)], 9.6), (44, [(44, 5), (54, 7)], 9.2), (46, [(49, 6), (59, 4)], 8.4), (48, [(54, 6)], 7.4)],
        men=[(31, 50, 0, 'hold'), (24, 49, 1, 'lean')], rods=[(10, -9), (6, -12)], line=51, gulls=[(57, 32, 3, 1.4, 22)],
        wave=(0, 10.4, 0.835), halo=3.6),
}
_STILL = {}


def span(x0, x1, y0, y1):
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def tower(T, P):
    """The eight-sided tower: three flat faces with hard edges, lilac on the left, pale in the middle, rosy toward the light; the band's edges sit a row lower on the side faces."""
    (y0, y1), (b0, b1) = P['rows'], P['band']
    left, right = np.zeros((N, N)), np.zeros((N, N))         # the taper: the rows where each outline steps out, never two on one row
    for edge, at in ((left, P['left']), (right, P['right'])):
        for row, x in at:
            edge[YY >= row] = x
    wide = right - left + 1
    on = (YY >= y0) & (YY <= y1) & (XX >= left) & (XX <= right)
    q, r = np.round(left + 0.27 * wide), np.round(left + 0.68 * wide)
    side = np.where(XX < q, 0, np.where(XX < r, 1, 2))
    band = (YY >= b0 + (side != 1)) & (YY <= b1 + (side != 1))
    T.put(on, 'ny_montauk_paint', np.choose(side, [2.4, 5.0, 8.4]) - 0.6 * (YY > b1 + 6) * (side < 2))
    T.put(on & band, 'ny_montauk_band', np.choose(side, [1.6, 4.4, 7.2]))
    for x, y, tall in P['windows']:
        T.put(span(x, x, y, y + tall - 1), 'ny_iron', 2.0)


def house(T, H, chimney):
    """The low keeper's house: a long front in lilac half light, its end in the sun, a dark roof with one lit edge."""
    x0, x1, eaves, foot, ridge = H
    cx, cy = chimney
    T.put(span(cx, cx + 1, cy - 1, ridge), 'ny_montauk_band', np.where(XX == cx, 3.0, 6.6))
    for y in range(ridge, eaves):
        in_ = (eaves - 1 - y) // 2
        T.put(span(x0 - 1 + in_, x1 + 1 - in_, y, y), 'ny_iron', np.where(XX > x1 - 2 - in_, 5.6, np.where(YY == ridge, 4.0, 2.6)))
    T.put(span(x0, x1, eaves, foot), 'ny_montauk_paint', np.where(XX > x1 - 3, 8.6, 4.6))
    for x, lit in ((x0 + 2, False), (x0 + 6, True)):
        T.put(span(x, x + 1, eaves + 1, eaves + 2), 'ny_lamp' if lit else 'ny_iron', 7.6 if lit else 2.6)


def bluff(T, crest, foot):
    """The bluff: grass along the top, hanging down the bank in uneven tongues over bare rose-brown earth; the end toward the light is brighter."""
    top = np.round(curve(crest, XX) - 0.7 * (vn(XX, 0 * XX, 1.6, 3) > 0.62))
    d = YY - top
    far = np.clip((XX - crest[0][0]) / (crest[-1][0] - crest[0][0]), 0, 1)
    on = (d >= 0) & (YY <= foot) & (XX <= crest[-1][0])
    hang = 4.6 + 6.0 * vn(XX + 0.6 * YY, 0 * XX, 4.2, 8)
    s = 2.6 + 1.6 * far + 1.6 * (vn(XX + 0.8 * YY, YY * 0.5, 2.6, 5) - 0.5) - 0.22 * d
    T.put(on, 'ny_brownstone', whole(2.4 + 2.6 * far + 1.8 * (vn(XX + 0.5 * YY, YY * 0.35, 2.4, 6) - 0.5) - 0.12 * d, 1))
    T.put(on & (d <= hang), 'ny_grass', whole(s, 1))
    T.put(on & (d == 0), 'ny_grass', 5.0 + 2.6 * far)


def stones(T, rocks, seed=0):
    """Large wet boulders worn round, far ones first: (x, row, half width, half height, ramp, step). Each is a solid in about five flat tones lit low from the right, with a bright edge toward the light."""
    for i, (cx, cy, rx, ry, ramp, step) in enumerate(rocks):
        lean = 0.25 * (_hash(i, 1, seed) - 0.5)
        x, y = (XX - cx - lean * (YY - cy)) / rx, (YY - cy) / ry
        r = np.abs(x) ** 2.4 + np.abs(y) ** 2.3
        on = r <= 1 + 0.16 * (vn(XX, YY, 3.0, seed + i) - 0.5)
        light = 0.72 * x - 0.62 * y + 0.25 * np.sqrt(np.clip(1 - r, 0, 1)) + 0.34 * (vn(XX + 0.6 * YY, YY, 3.2, seed + 30 + i) - 0.5)
        s = step + np.select([light > 0.78, light > 0.46, light > 0.12, light > -0.3], [3.4, 1.8, 0.4, -0.9], -2.0)
        T.put(on, ramp, whole(s, 1))
        up = on & ~np.roll(on, 1, 0)
        T.put(up & (x > -0.35) & (x < 0.86), ramp, np.where(x > 0.0, 8.6, 6.4))
        T.put(on & ~np.roll(on, 1, 1) & (x < -0.5), ramp, 0.6)


def still(art):
    """What never moves: (sky, sea, bluff, tower and the far boulders; the near boulders)."""
    if art not in _STILL:
        P, A, B = PLAN[art], Tones(), Tones()
        s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
        s = s - 1.2 * ease((34 - XX) / 34) * ease((YY - 14) / 20)          # the light is on the right
        x, y, r, up, flat = P['glow']
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
        A.put(YY < N, 'ny_sky', whole(np.clip(s, 0, 9.8), 4))
        for x0, x1, row, step in P['bars']:
            u = (XX - x0) / (x1 - x0)
            A.put((u >= 0) & (u <= 1) & ((YY == row) | ((YY == row - 1) & (u > 0.24) & (u < 0.66))), 'ny_sky', step + 1.25 * (YY == row))
        river(A, P['horizon'] + 1, P['bands'])
        A.put(YY >= P['surf'] + (vn(XX / 7.0, YY, 1.0, 4) > 0.5), 'ny_montauk_surf', whole(3.0 - 0.14 * (YY - P['surf']), 2))
        house(A, P['house'], P['chimney'])
        tower(A, P['tower'])
        bluff(A, P['crest'], P['surf'] - 1)
        stones(A, P['far'], 3)
        stones(B, P['near'], 11)
        _STILL[art] = A, B
    return _STILL[art]


# ---- the wave: hand-laid outlines at key poses, each from the foot of its hollow up to the lip, over the crest and down its back to the right
WAVE = [(0, [(47, 60), (48, 57), (50, 53), (53, 48), (56, 45), (60, 43), (66, 42)]),
        (4, [(46, 60), (48, 58), (51, 56), (54, 53), (57, 50.6), (61, 49), (66, 48.4)]),
        (8, [(44, 60), (47, 59), (50, 58), (54, 57), (58, 56), (62, 55.6), (66, 55.4)]),
        (13, [(44, 60), (47, 58.6), (50, 57.4), (54, 56), (58, 55), (62, 54.6), (66, 54.6)]),
        (18, [(42, 60), (46, 57.6), (49, 55), (52, 52.4), (56, 50), (61, 48.8), (66, 48.6)]),
        (23, [(40, 60), (45, 56), (47, 52), (49, 48.2), (53, 45), (59, 43.6), (66, 44)]),
        (26, [(40, 60), (46, 56), (46.6, 51.6), (43, 47.4), (48, 42.6), (56, 41.8), (66, 43)]),
        (28, [(43, 60), (46.6, 56), (46, 52.6), (42, 50), (47.6, 44), (56, 42), (66, 43)]),
        (32, [(47, 60), (48, 57), (50, 53), (53, 48), (56, 45), (60, 43), (66, 42)])]


def placed(P, x, y):
    """A wave point in this version's own place and size."""
    dx, dy, k = P['wave']
    return 66 - (66 - x) * (k if k == 1 else 0.94) + dx, y * k + dy


def wave(T, P, p):
    """The swell at pose p: deep blue-green at the foot, the light of the morning showing through its thin top, strands drawn up its face, a white lip once it leans over."""
    i = max(j for j, (q, _) in enumerate(WAVE[:-1]) if q <= p)
    (a, A), (b, B) = WAVE[i], WAVE[i + 1]
    t = (p - a) / (b - a)
    pts = [placed(P, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t) for (x0, y0), (x1, y1) in zip(A, B)]
    foot = placed(P, 0, 62)[1]
    on = poly([(pts[0][0], foot)] + pts + [(70, foot)])
    crest = np.full((N, N), 99.0)
    for x in range(N):
        ys = np.nonzero(on[:, x])[0]
        if len(ys):
            crest[:, x] = ys[0]
    d = YY - crest
    high = max(0.0, (54 - min(y for _, y in WAVE[i][1]) * (1 - t) - min(y for _, y in WAVE[i + 1][1]) * t) / 11)
    lean = XX - 0.55 * d
    s = 2.0 + 6.0 * high * np.exp(-(d / 5.2) ** 2) + 1.8 * high * (vn(lean, 0 * XX, 1.7, 5) - 0.5) - 0.10 * d
    T.put(on, 'ny_montauk_surf', whole(np.clip(s, 0.6, 8.4), 1))
    T.put(on & (d < 1), 'ny_montauk_surf', 3.4 + 5.4 * high)
    lip = ease((p - 22) / 4) if p < 31 else 0.0                 # foam along the lip, thickest at the tip
    if lip > 0:
        tip = pts[3][0]
        thick = 1 + 3.2 * lip * np.clip(1 - (XX - tip) / 13, 0, 1) + 0.9 * (vn(XX, YY, 1.6, 7) - 0.5)
        T.put(on & (d < thick) & (XX < tip + 15 * lip), 'ny_foam', np.where(d < 1, 9.0, np.where(d < 2, 7.4, 5.4)))


# the burst: tongues of water thrown up along the rock, far ones first, each (where it leaves, sideways speed, upward speed, width, delay in poses)
TONGUES = [(-6, -0.75, 3.6, 1.9, 0.9), (6, 0.85, 4.0, 1.9, 1.0), (2, 0.3, 5.2, 2.2, 0.0), (-4, -0.42, 4.5, 2.1, 0.5), (4.4, 0.5, 4.5, 2.1, 0.7), (-1.6, -0.16, 4.9, 2.4, 0.2), (0.8, 0.1, 4.3, 2.8, 0.3),
           (-7, -1.25, 2.3, 1.5, 1.5), (7, 1.3, 2.4, 1.6, 1.3), (-3.6, -0.35, 3.6, 2.7, 0.6), (3.6, 0.4, 3.7, 2.7, 0.4), (0, 0.0, 2.4, 3.4, 0.4)]
FALL = 0.82                                              # what gravity takes from the upward speed in a pose
ROCK = (53, 60)


def burst(T, P, p):
    """The wave breaking on the rock, as water thrown up in twelve tongues of unlike height: each is a string of drops that left the rock one after the other, so it climbs, leans out, parts from the rock and
    falls by itself. Pale gold toward the light, blue on the other side and low down."""
    q = (p + 5) % BEATS + 0.7                            # poses since it struck
    if q > 14:
        return
    k = P['wave'][2]
    for x0, vx, vy, wide, late in TONGUES:
        for e in np.arange(3.6, -0.01, -0.3):            # the last to leave first, the tip last
            t = q - late - e
            if t <= 0:
                continue
            v = vy * (1 - 0.13 * e)
            up = v * t - FALL / 2 * t * t - 0.3 * max(0, t - 6.5) ** 2
            if up < -1:
                continue
            x, y = placed(P, ROCK[0] + x0 + vx * t * (1 - 0.1 * e), ROCK[1] - up)
            r = k * wide * (0.66 + 0.17 * e) * (1 if t < 7 else max(0.5, 1 - 0.1 * (t - 7)))
            on = np.hypot(XX - x, YY - y) < r + 0.5 * (vn(XX, YY, 1.5, 3) - 0.5)
            side = (XX - placed(P, ROCK[0], 0)[0]) / 9.0
            tone = 7.9 + 1.3 * side + 1.5 * ((XX - x) * 0.8 - (YY - y) * 0.6) / max(r, 1) - 0.8 * e - 0.2 * max(0, t - 6)
            T.put(on, 'ny_foam', whole(np.clip(tone, 3.0, 9.6), 1))


def white_water(T, P, p):
    """Foam on the water round the near rocks: it spreads after the burst, then thins through its own lace."""
    q = (p + 4) % BEATS
    k = P['wave'][2]
    n = vn(XX * 0.26 + 0.15 * q, YY, 1.2, 21)
    much = 0.8 * float(ease(q / 5) * (1 - ease((q - 7) / 12)))
    top = placed(P, 0, 55.4)[1] + 0.8 * np.sin(XX / 3.1)
    on = (YY >= top) & (XX > 20) & (n < much)
    T.put(on, 'ny_foam', whole(4.4 + 4.0 * much + 1.6 * (n < much - 0.2), 1))


# where the water runs back off the near boulders: (points from the top down, first pose, last pose)
THREADS = {True: [([(31, 54), (32, 57), (31, 60), (31, 63)], 4, 12), ([(47, 56), (47, 58), (47.6, 61), (47, 63)], 5, 14), ([(12.6, 54), (13, 57), (13, 60), (12, 62)], 6, 13)],
           False: [([(31, 56), (32, 58), (31, 61), (31, 63)], 4, 12), ([(47, 58), (47, 60), (47.6, 62), (47, 63)], 5, 14), ([(12.6, 56), (13, 58), (13, 61), (12, 63)], 6, 13)]}


# drops thrown clear of the burst: (sideways speed, upward speed, delay)
DROPS = [(-1.0, 4.0, 0.4), (-0.45, 5.5, 0.2), (0.75, 6.0, 0.1), (-2.0, 3.0, 0.6)]


def drops(T, P, p):
    q = (p + 5) % BEATS + 0.7
    for vx, vy, late in DROPS:
        t = q - late
        up = vy * t - FALL / 2 * t * t
        if t > 2 and up > 2 and t < 13:
            x, y = placed(P, ROCK[0] + vx * t * 0.9 + 3 * np.sign(vx), ROCK[1] - up)
            T.dot(x, y, 'ny_foam', 8.6)
            T.dot(x, y + 1, 'ny_foam', 6.6)


def threads(T, art, p):
    for pts, a, b in THREADS[art]:
        if a <= p <= b + 5:
            px = trace(pts)
            for i, (x, y) in enumerate(px):
                late = i * 0.7
                t = (p - a - late) / (b - a)
                if 0 <= t <= 1:
                    T.dot(x, y, 'ny_foam', 8.4 - 4.6 * t)


def rise(p, up, down):
    """0 to 1 between the poses of `up`, back to 0 between those of `down`."""
    return float(ease((p - up[0]) / (up[1] - up[0])) - ease((p - down[0]) / (down[1] - down[0])))


def anglers(T, P, p):
    """The anglers and their rods, each one clean line that bends toward its tip. The first one's rod is pulled down, he lifts it, and a small silver fish comes up out of the water."""
    for i, (x, foot, look, pose) in enumerate(P['men']):
        dx, dy = P['rods'][i]
        bend = 0.0
        if i == 0:
            pull, lift = rise(p, (7, 9), (12, 14)), rise(p, (12, 15), (20, 24))
            bend, dy, dx = 1.6 * pull + 0.8 * lift, dy + 4.5 * pull - 1.0 * lift, dx + 1.0 * pull - 3.0 * lift
        hx, hy = x + 3, foot - 4
        tip = hx + dx, hy + dy
        T_ = trace([(hx, hy), (hx + 0.40 * dx - 0.3 * bend, hy + 0.50 * dy - bend), (hx + 0.76 * dx, hy + 0.86 * dy - bend), tip])
        end = T_[-1]
        if i == 0:                                       # the line, and the fish on it
            up = rise(p, (12, 16), (20, 24))
            low = int(round(P['line'] - (P['line'] - end[1] - 5) * up))
            if 12 <= p < 22:
                for y in range(end[1] + 1, low):
                    T.dot(end[0], y, 'ny_iron', 6.5)
                if p >= 13:
                    T.sprite(FISH, end[0], low + 1, FISH_INKS)
        for j, (a, b) in enumerate(T_):
            T.dot(a, b, 'ny_iron', 2.0 if j < 0.4 * len(T_) else 3.6 if j < 0.75 * len(T_) else 5.0)
        T.sprite(ANGLER[pose], x, foot, dict(LOOKS[look], t=('ny_gorge', 1.8), q=('ny_gorge', 0.6)))


def frame_at(p, art):
    P = PLAN[art]
    A, B = still(art)
    T = Tones()
    over(T, A)
    dashes(T, P['path'], p)
    for x, y, rx, ry, at in P['gulls']:
        a = 2 * math.pi * (p + at) / BEATS
        T.sprite(GULL[(p + at) // 2 % 4], int(round(x + rx * math.cos(a))) - 3, int(round(y + ry * math.sin(a))) + 2, dict(w=('ny_white', 8.6 if y < 20 else 3.0), g=('ny_white', 7.0 if y < 12 else 1.0)), flip=math.sin(a) > 0)
    anglers(T, P, p)
    wave(T, P, p)
    white_water(T, P, p)
    over(T, B)
    burst(T, P, p)
    drops(T, P, p)
    threads(T, art, p)
    # the lamp: a soft light that swells and sinks once a loop
    glow = 0.5 - 0.5 * math.cos(2 * math.pi * (p - 4) / BEATS)
    x, y = P['tower']['lantern']
    rows = LANTERN[art]
    T.sprite(rows, x, y + len(rows) - 1, dict(k=('ny_iron', 1.0), K=('ny_iron', 4.6), r=('ny_iron', 0.8), R=('ny_iron', 4.0), s=('ny_montauk_paint', 1.6), S=('ny_montauk_paint', 5.6), g=('ny_lamp', 7.4 + 2.2 * glow)))
    a, b = x + (4.5 if art else 2.5), y + (4 if art else 2.5)
    e = np.hypot(XX - a, YY - b)
    part = 1.0 if art else np.clip((10 - XX) / 3, 0, 1)
    halo = (2.0 + 2.4 * glow * part) * np.exp(-(e / P['halo']) ** 2)
    im = np.zeros((N, N, 3))
    T.lay(im, lift=halo, only=('ny_sky',))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'surf')


if __name__ == '__main__':
    skies = {'first light': [(y, pk.shade('ny_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
