"""tablelands: the bare orange Tablelands facing green hills across one valley, for the Newfoundland and Labrador series.

The picture. A clear cool day in June. On the left a huge flat-topped mountain of bare rust-orange rock, a piece of the Earth's mantle: one long level top, a few low buttresses, the last snow in the gullies between
them, and broad smooth fans of scree below, with nothing growing on it. On the right, across one valley, ordinary hills thick with green. A cold stream marks the line between the two and winds down to us over small
steps of white water, orange stones on one bank and dark moss on the other. Three pitcher plant jugs, two tall and one small, stand in the moss under one nodding dark red flower, and one hiker in a blue jacket is on the stony path.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The hiker looks up at the mountain, then walks on and passes behind the great boulder. A cloud's shadow slides slowly over the bare slope,
across the valley and over the green hills. A bee visits a flower and goes. The hiker's next stretch of path begins at the left, and they stop at the same place and look up.

How the loop closes. The walk is one stretch of 22 px: behind the boulder it ends, at the panel's edge it begins again, and the two are never seen together. The stream's light slides 2 px a pose in a run of 16, so
32 poses are four runs.

The face. The mountain is lower, its level top at row 25, so that the clock and date lie on plain clear sky; the near ground is the same as in the art version. The shadow fades in below row 27.

Not a desert mesa: no beds or bands, no cliff under the rim, snow, cool sky, a cold stream and green beside it. The nl_ ramps and the helpers down to `sky` come from iceberg_alley.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tablelands'
FRAMES, SPEED = 48, 200
META = {"title": "The Tablelands", "category": "nature",
        "description": "The bare rust-orange Tablelands of Newfoundland, a piece of the Earth's mantle, facing green hills across a cold stream, with pitcher plants and a "
                       "hiker. #newfoundland #mountains #pixelart"}
TEXT = ('#4C0C1E', '#0A2460')         # the series' day pair, dark on pale, from iceberg_alley.py

# The series' ramps used here, from iceberg_alley.py, then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and clear day sky: cool blue (0-2), ice blue (3-4), pale rose (5-6), peach (7-8), soft gold (9-10)
    'nl_sky': pk.make_ramp(['#6099DA', '#86B6E8', '#BCD8F0', '#F0D6DC', '#FFCCA4', '#FFEAB0']),
    # iceberg ice in shade: cobalt (0-2), blue (3), turquoise (4-5), pale aqua (6-7), cold white (8-10)
    'nl_ice': pk.make_ramp(['#163E94', '#1C6CBC', '#2EA4CC', '#7CD0DC', '#C4ECEE', '#F4FCF8']),
    # ice under water, shallows over sand: deep teal (0-2), teal (3-4), turquoise (5-6), glowing aqua (7-8), pale mint (9-10)
    'nl_glow': pk.make_ramp(['#0C3A60', '#0E6484', '#1498A8', '#3CCCC4', '#90ECD8', '#E0FFF0']),
    # fog, silver and not grey: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'nl_fog': pk.make_ramp(['#6C98C4', '#94B8D8', '#B8D2E6', '#D6E6EE', '#ECF2F0', '#FFFAEC']),
    # summer green, grass and low heath: deep teal (0-2), green (3-4), fresh green (5-6), yellow-green (7-8), sunlit (9-10)
    'nl_green': pk.make_ramp(['#0E3C50', '#1C6850', '#3C944C', '#80BC50', '#C8DC6C', '#F8F2A8']),
    # spruce: ink teal (0-2), spruce (3-5), light green (6-7), sunlit tips (8-10)
    'nl_spruce': pk.make_ramp(['#0A2440', '#103C4C', '#1C5C54', '#3C8458', '#88B468', '#E4DC94']),
    # house red: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    # house yellow: umber (0-1), ochre (2-3), mustard (4-5), clear yellow (6-7), pale (8-10)
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    # house blue: navy (0-2), royal (3-4), clear blue (5-6), sky blue (7-8), sunlit (9-10)
    'nl_blue': pk.make_ramp(['#142058', '#20408C', '#2C6CC4', '#5CA0E0', '#A8D0F0', '#F4F4E4']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    # roofs, tar paper, iron and dark boots: ink (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'nl_skin': pk.make_ramp(['#3C1C2C', '#6C3830', '#A45C40', '#D88C60', '#F8BC90', '#FFE4C8']),
    # plain cool cloth, denim and jackets: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'nl_denim': pk.make_ramp(['#101838', '#1C305C', '#34588C', '#6890B8', '#B0CCDC', '#FCF4E4']),
    # the Tablelands' weathered mantle rock: violet-brown shade (0-2), rust (3-4), orange (5-6), ochre (7-8), pale sunlit stone (9-10)
    'nl_table_rock': pk.make_ramp(['#2C2248', '#6C3C50', '#AC5A3C', '#DC863C', '#F4B868', '#FFE8BC']),
})
FINE = ('nl_sky',)          # laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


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


def sky(T, stops, glow=None, ramp='nl_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def along(path):
    """For every pixel: how far along a hand-laid path of (x, row, width) its nearest point lies, how far off it is (minus on one side), and the path's width there."""
    P = np.array(path, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.arange(0, at[-1], 0.2)
    x, y, w = (curve(list(zip(at, P[:, i])), s) for i in range(3))
    far = np.hypot(XX[..., None] - x, YY[..., None] - y)
    i = far.argmin(2)
    dx, dy = np.gradient(x), np.gradient(y)
    side = np.sign((XX - x[i]) * -dy[i] + (YY - y[i]) * dx[i])
    return s[i], side * np.take_along_axis(far, i[..., None], 2)[..., 0], w[i]


def mountain(T, M):
    """The bare mountain: one long level top and a shoulder falling to the valley (M['line'], its skyline), down to M['foot']. Under the rim stand a few low buttresses of broken rock by hand (M['ribs']: column at the
    rim, column where it runs out, how far down it runs, half width); from the gullies between them broad smooth fans of scree (M['fans']: column of the point, how far down it starts, column of the middle at the foot,
    half width there) spread and join into one even apron. A fan is sunlit on its left and rust on its right, strongest near its point and nearly gone at the foot; the flank beyond M['edge'] faces the valley in half
    shade. No beds and no level lines, or it is a desert mesa."""
    top, low = np.round(curve(M['line'], XX)), curve(M['foot'], XX)
    on = (XX <= M['line'][-1][0]) & (YY >= top) & (YY <= low)
    v = np.clip((YY - M['top']) / (low - M['top']), 0, 1)                      # 0 at the level top, 1 at the foot
    rough = vn(XX, YY, 2.6, 5) - 0.5
    s = np.full((N, N), 4.5)
    best = np.full((N, N), -9.0)
    for a, start, b, half in M['fans']:
        t = np.clip((v - start) / (1 - start), 0, 1)
        q = (XX - (a + (b - a) * t ** 1.3)) / (0.7 + half * t ** 1.3)           # -1 .. 1 across the fan
        high = np.where(v >= start, 1 - np.abs(q), -9)
        hard = 1 - 0.8 * ease((t - 0.2) / 0.55)
        tone = 6.5 + hard * np.select([q < -0.3, q < 0.2], [1.0, 0.0], -2.0)
        s = np.where(high > best, tone, s)
        best = np.maximum(best, high)
    for a, b, deep, half in M['ribs']:
        t = v / deep
        q = (XX - (a + (b - a) * t) + 1.8 * rough) / (half * (1 - np.clip(t, 0, 1)) ** 0.8 + 0.3)
        s = np.where((np.abs(q) <= 1) & (t <= 1), np.select([q < -0.2, q < 0.35], [5.5, 4.0], 2.5), s)
    x, r = zip(*M['edge'])
    past = XX - np.interp(YY, r, x) + 1.4 * rough
    s = np.where(past > 0, np.maximum(1.5, s - 2.5 + 1.5 * v), s)
    T.put(on, 'nl_table_rock', whole(s, 2))
    T.put(on & (YY == top), 'nl_table_rock', np.where(past > 0, 5.5, 8.5))
    for x0, y0, rows in M['snow']:                                             # the last snow, in the gullies
        T.sprite(rows, x0, y0 + len(rows) - 1, inks('nl_white'))


def hills(T, ranks):
    """Ordinary hills thick with green: each rank (its skyline, its foot, ramp, middle step, size of its tufts), far ones first. Overlapping round tufts, lit on the upper left, in broad drifts of light and dark."""
    for n, (line, low, ramp, step, size, seed) in enumerate(ranks):
        top = np.round(curve(line, XX) + (0.9 * (vn(XX, 0 * XX, 2.3, seed) - 0.5) if size > 1 else 0))
        on = (XX >= line[0][0]) & (YY >= top) & (YY <= curve(low, XX))
        s = np.full((N, N), step) + 2.2 * (vn(XX + 0.5 * YY, YY, 9.0, seed + 1) - 0.5)
        if size > 1:
            for j in range(int(N / size * 1.7)):
                for i in range(int(N / size) + 2):
                    cx = (i + 0.5 * (j % 2) + 0.7 * (_hash(i, j, seed) - 0.5)) * size * 1.15
                    cy = (j + 0.6 * (_hash(i, j, seed + 3) - 0.5)) * size * 0.62
                    r = size * (0.55 + 0.3 * _hash(i, j, seed + 5))
                    q, w = (XX - cx) / r, (YY - cy) / (0.8 * r)
                    in_ = q * q + w * w <= 1
                    k = int(min(63, max(0, cy))), int(min(63, max(0, cx)))
                    s = np.where(in_, s[k] * 0.35 + step * 0.65 + np.select([-q - w > 0.5, -q - w > -0.6], [1.4, 0.1], -1.4), s)
        T.put(on, ramp, whole(np.clip(s + 1.0 * (YY == top), 0.5, 9), 2))


def stone(T, x, y, rx, ry, lean=0.0, power=2.6, ramp='nl_table_rock', tilt=0.3, turn=0.0):
    """One boulder: a worn block lit from low on the left in five flat tones, its middle at (x, y); lean: columns its top is shifted by; tilt: how far that top slants; turn: how far its near edge lies off the middle; a dark seam under it and on its right."""
    def inside(x, y):
        q, w = (XX - x + lean * (YY - y) / ry) / rx, (YY - y) / ry
        return np.abs(q) ** power + np.abs(w) ** power <= 1, q, w
    on, q, w = inside(x, y)
    T.put(inside(x + 1, y + 0.6)[0] & ~on, ramp, 1.5)
    light = np.where(w < -0.5 + tilt * q, 8.0, np.where(q < turn - 0.15 * w, 6.0, 3.0)) - 1.0 * (w > 0.5)
    T.put(on, ramp, whole(np.clip(light, 0.8, 9.5), 2))


# a pitcher plant's jugs, drawn by hand, seen a little from above: a narrow foot curving outward into a swelling body, a waist, the open mouth, and the hood flaring up behind it. Each is one form, lime toward
# the sun to wine red away from it: l, g, n, r, w from light to shade; h hood, v its veins, e its lime rim, o the mouth, m the pale lip on the mouth's front edge only
JUGS = {'tall': ['....eeh.', '..eeghhr', '.eeghvhr', '..eghvhr', '..eoooor', '..mooor.', '...mmr..', '...lgr..', '..lggnr.', '..lggnrw', '..lggnw.', '.lggrw..', '.lgrw...', '.lrw....'],
        'left': ['.eeh....', 'eeghhr..', 'egvhhhr.', '.egvhr..', '.eooor..', '.mooor..', '..mmr...', '..lggnr.', '...lgnrw', '....lgrw', '.....lrw'],
        'small': ['.eh..', 'eghhr', '.eoor', '.mor.', '.lgr.', '.lgnw', '..lrw']}
JUG_INKS = dict(l=('nl_green', 8.4), g=('nl_green', 6.4), n=('nl_table_rock', 4.6), r=('nl_red', 2.8), w=('nl_red', 1.4), h=('nl_red', 3.2), v=('nl_red', 1.4), e=('nl_green', 7.8), o=('nl_red', 0.8),
                m=('nl_green', 9.6))
# its nodding flower, hanging under the crook of the stem: e the lit cap, r petals, d their shade
FLOWER = ['.ee..', 'eerr.', 'errrd', 'rrrdd', 'rd.d.']
FLOWER_INKS = dict(e=('nl_red', 5.6), r=('nl_red', 3.6), d=('nl_red', 1.6))


BEE = {'up': ['w.w..', '.ww..', 'ykyk.', '.kyk.'], 'down': ['.....', '.ww..', 'ykyk.', 'wkyk.']}
BEE_INKS = dict(w=('nl_white', 9.0), y=('nl_yellow', 6.4), k=('nl_roof', 0.8))

# the hiker, walking right: h hair, s skin, c jacket, k and p pack, t near leg, q far leg, b boots
HIKER = {'up': ['..hs.', '..hh.', 'kkccc', 'ppccc', 'ppccc', '..ccs', '..tq.', '..tq.', '..bb.'],
         'stand': ['..hh.', '..hs.', 'kkccc', 'ppccc', 'ppccc', '..ccs', '..tq.', '..tq.', '..bb.'],
         'apart': ['..hh.', '..hs.', 'kkccc', 'ppccc', 'ppcccs', '..cc.', '..ttq', '.tt.q', '.b..b'],
         'pass': ['..hh.', '..hs.', 'kkccc', 'ppccc', 'ppccc', '..ccs', '..tt.', '..tq.', '..bq.']}
HIKER_INKS = dict(h=('nl_roof', 0.4), s=('nl_skin', 7.6), c=('nl_blue', 6.4), k=('nl_red', 4.6), p=('nl_red', 2.2), t=('nl_denim', 1.6), q=('nl_denim', 2.6), b=('nl_roof', 0.4))

# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (8, 1.0), (16, 2.5), (24, 3.5), (34, 4.0)],
        bars=[(40, 60, 8, 3, 8.0), (52, 72, 12, 2, 7.0)],
        mountain=dict(
            top=13, line=[(-4, 13), (10, 13), (30, 13), (34, 13.4), (37, 15.4), (39, 20), (42, 26), (47, 32), (54, 38)], foot=[(-4, 43), (20, 42), (40, 41), (54, 40)],
            edge=[(34, 10), (35, 18), (37, 26), (41, 33), (48, 40)],
            fans=[(4, 0.2, -2, 18), (17, 0.1, 18, 22), (30, 0.26, 39, 17)],
            ribs=[(-2, -1, 0.44, 5), (10.5, 9, 0.5, 5), (24.5, 26, 0.58, 5.4), (34, 36, 0.4, 2.6)],
            snow=[(2, 17, ['..sr', '.ssp', '.sr.', 'ssp.', 'sr..', 's...', 'r...']), (14, 14, ['ssssrp', '.sssrp', '.sssp.', '..ssr.', '..srp.', '..sr..', '...s..', '...r..']), (29, 20, ['sr.', 'ssp', '.sr', '..s'])]),
        hills=[([(40, 33), (46, 30.4), (52, 27), (58, 26), (64, 27)], [(40, 41), (64, 41)], 'nl_fog', 1.5, 1, 3),
               ([(43, 39), (48, 33), (53, 26), (58, 20), (64, 17)], [(40, 41), (64, 41)], 'nl_green', 4.4, 5.6, 11),
               ([(47, 40), (49, 38), (53, 36.4), (58, 37), (61, 35.4), (64, 35)], [(40, 41), (64, 41)], 'nl_spruce', 4.6, 3.4, 17)]),
    False: dict(
        sky=[(0, 0.0), (12, 0.75), (24, 2.5), (34, 4.0)], bars=[],
        mountain=dict(
            top=25, line=[(-4, 25), (10, 25), (31, 25), (35, 25.4), (38, 27.4), (41, 31.4), (45, 35.6), (49, 38.6), (54, 41)], foot=[(-4, 43), (20, 42), (40, 41), (54, 41)],
            edge=[(35, 24), (36, 29), (39, 34), (47, 42)],
            fans=[(4, 0.2, -2, 18), (17, 0.1, 18, 22), (31, 0.24, 39, 17)],
            ribs=[(-2, -1, 0.46, 5), (10.5, 9, 0.56, 5), (24.5, 26, 0.62, 5.2), (35, 37, 0.4, 2.4)],
            snow=[(2, 28, ['.sr', 'ssp', 'sr.', 's..']), (14, 26, ['ssssrp', '.sssp.', '..ssr.', '..sp..', '...s..']), (30, 29, ['ss.', '.sr', '..s'])]),
        hills=[([(42, 35), (48, 33), (54, 31), (64, 31)], [(40, 41), (64, 41)], 'nl_fog', 1.5, 1, 3),
               ([(45, 40), (49, 35), (54, 29), (59, 25), (64, 23)], [(40, 41), (64, 41)], 'nl_green', 4.4, 5.6, 11),
               ([(47, 40), (49, 38), (53, 36.4), (58, 37), (61, 35.4), (64, 35)], [(40, 41), (64, 41)], 'nl_spruce', 4.6, 3.4, 17)]),
}
STREAM = [(47, 39, 1.0), (44, 41, 1.0), (48, 43, 1.6), (45, 46, 2.6), (39, 48.6, 3.6), (37.4, 52, 4.6), (33, 56, 6.4), (25, 59.4, 8.6), (17, 63, 11), (10, 69, 14)]
FALLS = (12.5, 21.0, 33.0)                                  # where along it the water drops over a step
PATH = [(-2, 47.4), (10, 47.6), (22, 47.6), (30, 47.4), (38, 44), (43, 41)]
PLANTS = [('small', 40, 59), ('tall', 52, 62), ('left', 46, 63)]          # the two big ones lean apart from one foot, their mouths at unlike heights
STEM = [(60, 63), (61, 58), (62, 53), (62, 48), (61.4, 44), (60, 41.6), (58, 41), (57, 42)]      # the flower's bare stem, clear of the jugs, bending over
GAIT = ('apart', 'pass')
_STILL = {}


def ground(T):
    """The near ground: bare orange stones on the mountain's side of the stream, moss and heath on the other, the divide running down the valley to us."""
    s, d, w = along(STREAM)
    near = YY >= curve([(0, 42.4), (30, 41), (47, 39.4), (64, 40)], XX)
    bare = d * 1.0 > 0
    patch = vn(XX / 2.2, YY, 2.6, 21)
    T.put(near & bare, 'nl_table_rock', whole(4.5 + 0.8 * (patch > 0.64) - 0.8 * (patch < 0.26) + 0.8 * (YY < 44) - 0.4 * (YY > 52), 2))
    moss = vn(XX / 1.8, YY, 2.4, 31)
    T.put(near & ~bare, 'nl_green', whole(np.interp(YY, [40, 44, 52, 63], [6.6, 4.4, 2.6, 1.6]) + 0.6 * ((moss > 0.6) * 1.0 - (moss < 0.3)) * (YY < 50), 2))
    row = curve(PATH, XX)                                    # the stony path, widening toward us
    half = np.interp(XX, [0, 30, 43], [1.1, 0.7, 0.4])
    T.put(near & bare & (np.abs(YY - row - 0.4) <= half + 0.7 * (vn(XX, YY, 2.0, 8) - 0.5)), 'nl_table_rock', 8.5)
    return s, d, w


def water(T, s, d, w, p):
    """The stream: clear cold green, paler far off, its light sliding down it 2 px a pose in a run of 16, with white water under each small step."""
    on = (np.abs(d) <= w / 2) & (YY >= 39)
    T.put((np.abs(d) <= w / 2 + 1) & ~on & (YY >= 42) & (d > 0), 'nl_table_rock', 2.0)
    T.put((np.abs(d) <= w / 2 + 1) & ~on & (YY >= 42) & (d < 0), 'nl_green', 1.5)
    lane = np.round(d / 1.5)
    slide = np.cos(2 * math.pi * (s - 2 * p + 5 * lane) / 16)
    tone = np.interp(s, [0, 12, 30, 50], [7.0, 5.6, 4.4, 3.4]) + 1.0 * (slide > 0.55) - 0.6 * (np.abs(d) > w / 2 - 1)
    T.put(on, 'nl_glow', whole(tone, 2))
    for i, at in enumerate(FALLS):
        deep = 2.2 + 0.9 * i
        u = s - at + 0.5 * np.cos(2.2 * d + i)
        fall = on & (u >= 0) & (u < deep)
        T.put(fall, 'nl_ice', whole(9.4 - 1.6 * (np.mod(np.round(d) + i, 3) == 1) - 0.4 * u, 2))
        T.put(on & (u >= -1) & (u < 0), 'nl_glow', 2.0)
        foam = on & (u >= deep) & (u < deep + 3.5) & (np.cos(2 * math.pi * (s - 2 * p) / 16 + 2.5 * lane) > 0.1)
        T.put(foam, 'nl_ice', 7.5)


def still(art):
    """What never moves but for the cloud's shadow, and the stream's place in it."""
    if art in _STILL:
        return _STILL[art]
    P, A = PLAN[art], Tones()
    sky(A, P['sky'])
    for a, b, row, deep, step in P['bars']:
        cloud(A, a, b, row, deep, step)
    far, *near = P['hills']
    hills(A, [far])
    mountain(A, P['mountain'])
    hills(A, near)
    s, d, w = ground(A)
    for a in ((2, 43.6, 1.6, 1.0), (19, 43, 1.4, 0.9), (41, 43.4, 1.5, 1.2)):
        stone(A, *a)
    _STILL[art] = A, (s, d, w)
    return _STILL[art]


def cloud(T, a, b, row, deep, step):
    """A long low cloud: level below, unlike heads above, silver under a pearl crest."""
    u = (XX - a) / (b - a)
    tall = np.maximum(1, np.round(deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.5 + 0.9 * vn(XX, 0 * XX, 6.0, a))))
    on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
    T.put(on, 'nl_fog', np.where(YY == row, step - 2, step + 1))


def stones(T):
    """The near stones, laid over the hiker: the great one hides them while one walk gives way to the next."""
    for a in ((12, 51, 2.0, 1.4), (23, 51.4, 2.6, 1.8), (4, 53.2, 2.4, 1.8)):
        stone(T, *a)
    stone(T, 36.4, 59.6, 2.8, 2.0, 0.4)
    stone(T, 17, 56, 3.6, 2.8, 0.6, tilt=-0.4)
    stone(T, 8, 59, 5.6, 4.8, 0.8, tilt=0.5, turn=0.1)
    stone(T, 0, 61.5, 4.4, 4.4, -0.4, tilt=-0.3)
    stone(T, 32, 46, 4.7, 7.2, 1.4, 2.3)
    stone(T, 28.4, 51, 3.6, 2.6, 0.5)


def hiker_at(p):
    """(column, pose) of the hiker at pose p: looking up at the mountain, then on behind the great boulder; another stretch of the same walk brings them in from the left to the same place."""
    if p < 4:
        return 13, 'up'
    if p < 6:
        return 13, 'stand'
    if p < 13:
        return 13 + 2 * (p - 5), GAIT[p % 2]
    if p < 19:
        return None
    if p < 29:
        return 13 - 2 * (29 - p), GAIT[p % 2]
    return 13, 'stand' if p < 30 else 'up'


BEES = {10: (62, 37), 11: (59, 36), 12: (55, 37), 13: (51, 40), 14: (51, 43), 15: (51, 43), 16: (51, 43), 17: (51, 39), 18: (55, 36), 19: (60, 35)}


def shade_of(p, art):
    """How much the cloud's shadow takes from each pixel of far land at pose p: a long soft-edged patch that slides over the bare slope and on over the green."""
    if not 3 <= p <= 29:
        return np.zeros((N, N))
    x = -24 + 4.4 * (p - 3)
    q = np.abs(XX - x + 0.7 * (YY - 30) + 5 * (vn(XX * 0 + 3, YY, 5.0, 4) - 0.5))
    k = ease((17 - q) / 8) * ease((46 - YY) / 6)
    if not art:
        k = k * ease((YY - 27) / 3)
    return -2.2 * k


def frame_at(p, art):
    A, (s, d, w) = still(art)
    T = Tones()
    over(T, A)
    T.step = np.where(np.isin(T.name, [T.index(n) for n in ('nl_table_rock', 'nl_green', 'nl_white')]), np.maximum(0.5, T.step + shade_of(p, art)), T.step)
    water(T, s, d, w, p)
    at = hiker_at(p)
    if at:
        x, pose = at
        T.sprite(HIKER[pose], x - 2, int(round(float(curve(PATH, x)))) + 1, HIKER_INKS)
    stones(T)
    for x, y in trace(STEM):
        T.dot(x, y, 'nl_red', 2.4)
    T.sprite(FLOWER, 55, 47, FLOWER_INKS)
    for name, x, foot in PLANTS:
        T.sprite(JUGS[name], x, foot, JUG_INKS)
    if p in BEES:
        T.sprite(BEE['up' if p % 2 else 'down'], *BEES[p], BEE_INKS)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tablelands')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nl_sky', i / 10))) for t in TEXT for i in range(101)) >= 4.6
    skies = {'clear': [(y, pk.shade('nl_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
