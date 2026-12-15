"""roan-mountain-balds: Roan Mountain, for the Tennessee series.

The picture. The grassy balds of Roan Mountain at sunset. We stand on the crest and look along it: one broad smooth swell of
grass, gold-green on the side toward the sun and cool blue-green on the other, falls away left and right. A narrow pale
trail curves up its spine, dips behind it and climbs the next, a long low dome, and a third beyond it. A small
ridge tent, lit from within, sits on the crest beside the trail, and two walkers watch the sunset by it. Blue ridges lie
below on both sides in six flat layers, the far ones pale and warm. The sun has just gone behind them on the left.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): the shade of a long cloud slides
along the crest from us to the far bald, and the grass goes from gold to green-blue as it passes. The tent's lamp warms up
in the shade and its light spreads on the grass; one slow breath of wind crosses the slope. Then the last light comes
back along the crest the same way. Frame 0: the whole crest lit.

The face. The same crest, lower, with one walker, under a plain peach-gold sky; nothing at x 10-54 above row 28 moves.

Grass, ridges, trail and sky are each kept as steps of one ramp (`Tones`), so shade and lamplight never turn them grey.
Text: the series' day pair, on `tn_dusk` steps 6.1 and up.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'roan-mountain-balds'
FRAMES, SPEED = 48, 200
META = {"title": "Roan Mountain", "category": "nature",
        "description": "A small tent glows beside the trail on the grassy balds of Roan Mountain at sunset, blue ridges on "
                       "every side, as the last light slides along the crest. #tennessee #roanmountain #pixelart"}
# the series' day pair, dark on pale: a hemlock-green clock and a russet date
TEXT = ('#06302E', '#581A08')

pk.register_ramps({
    # the series' sunset sky: indigo (0-2), violet (3-4), rose (5-6), peach to gold (7-10)
    'tn_dusk': pk.make_ramp(['#1C1C52', '#3C3284', '#7448A0', '#BE5E9C', '#F08478', '#FFB868', '#FFE2A0']),
    # the series' lamps: plum and rust (0-3), orange (4-5), amber (6-7), gold to cream (8-10)
    'tn_lamp': pk.make_ramp(['#3E1A48', '#8A3040', '#D4602C', '#F89C34', '#FFCE6C', '#FFF2C6']),
    # ridges at sunset: near deep blue (0-3), blue (4-5), lilac (6-7), warm pale haze (8-10)
    'tn_roan_ridge': pk.make_ramp(['#20386E', '#34599A', '#5C82BA', '#96A2CC', '#D4B4C4', '#FCCEA4']),
    # bald grass: blue-green shade (0-3), green (4-5), gold-green (6-7), low sun (8-10)
    'tn_roan_grass': pk.make_ramp(['#12344E', '#1C5A60', '#3C8658', '#8CAE48', '#D8C84C', '#FFE88C']),
    # the trail's trodden earth: violet shade (0-3), rose-tan (4-6), pale gold (7-10)
    'tn_roan_trail': pk.make_ramp(['#3A4470', '#6E6688', '#AC8A90', '#DCB48C', '#FADCA0', '#FFF2CC']),
    # skin, hair and clothes of the walkers
    'tn_roan_coat': pk.make_ramp(['#2A1638', '#6A1C40', '#B4304C', '#E85A50', '#FF9670', '#FFD8B0']),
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
            im[on] = colours(name, whole(s, 4 if name == 'tn_dusk' else 2))[on]


def curve2(pts, y):
    """A column for every row, through (column, row) points."""
    return curve([(b, a) for a, b in pts], y)


# ---- sky and ridges

def dusk_sky(T, stops, glow, clouds):
    """The sunset: stops of (row, step of tn_dusk); glow (x, row, reach, lift) where the sun went down; clouds:
    (x, row, half length, depth, step), long level bars lit from below."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = glow
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.5 * r)) ** 2)
    T.put(YY < N, 'tn_dusk', whole(s, 4))
    for i, (cx, cy, half, deep, step) in enumerate(clouds):
        u = (XX - cx) / half
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.7 + 0.6 * vn(XX, 0 * XX, 7, 20 + i))
        top, low = np.round(cy - body), cy
        on = (np.abs(u) < 1) & (YY >= top) & (YY <= low) & (body > 0.4)
        T.put(on, 'tn_dusk', whole(step - 1.0 + 2.4 * (YY == low), 2))


def ridges(T, layers):
    """Flat blue ridges, far to near: (line, step). Each is one tone with a step of mist at its foot."""
    for i, (line, step) in enumerate(layers):
        top = np.round(curve(line, XX))
        d = YY - top
        T.put(d >= 0, 'tn_roan_ridge', step + 0.5 * (d >= 4) + 0.5 * (d >= 8))


# ---- the balds

def bald(G, B, seed, behind=None):
    """One swell of grass: B has its skyline, its spine (column by row), the tones of its two sides and its bands.
    The tone falls from the sunny side to the shaded one across the spine, with broad soft bands down each flank.
    behind: the skyline of the swell in front of it."""
    top = np.round(curve(B['line'], XX))
    on = YY >= top
    d = XX - curve2(B['spine'], YY)                      # right of the spine: the side away from the sun
    side = ease(0.5 + d / B['turn'])
    lit, shade = B['tones']
    s = lit + (shade - lit) * side
    run = YY - B['fall'] * np.abs(d) - 0.004 * d ** 2   # the bands leave the spine and run down the flanks
    ragged = B.get('rag', 1.5) * (vn(XX * 1.0, YY * 0.45, 1.3, seed + 3) - 0.5)
    wave = np.sin((run + ragged + 4 * vn(XX, YY, 15, seed)) * 2 * math.pi / B['wide'])
    s = s + B['deep'] * wave * (1 - 0.35 * side) - B['sink'] * ease((YY - top) / 34)
    s = s + (YY == top) * (1 - side)
    if behind is not None:                               # evening mist in the dip behind the next swell
        s = s + 2.0 * ease((YY - curve(behind, XX) + 9) / 9) * side
    G.put(on, 'tn_roan_grass', whole(np.clip(s, 1.6, 9.5), 1))
    return on


def trail(G, pts, on, side=0.0):
    """The trail: pts (column, row, width); pale earth with a shaded right edge."""
    ys = [q[1] for q in pts]
    c, w = curve([(q[1], q[0]) for q in pts], YY), np.interp(YY, ys, [q[2] for q in pts])
    here = (YY >= ys[0]) & (YY <= ys[-1]) & on
    a, b = np.round(c - w / 2), np.round(c + w / 2)
    G.put(here & (XX >= a) & (XX < b), 'tn_roan_trail', 8.0 - side)
    wide = w >= 2.6
    G.put(here & wide & (XX == b - 1), 'tn_roan_trail', 6.0 - side)
    G.put(here & wide & (XX == b), 'tn_roan_grass', 2.6)


# ---- the tent and the walkers

# d: the open door; f: the front; e: its sunny edge; r, s: the roof, upper and lower; k: seams; g: the shade at its foot
TENT = {
    True: ['....erkkkkk...',
           '...efkrrrrrk..',
           '...edfkrrrrr..',
           '..efddkrrrrrk.',
           '..efddfkssrrr.',
           '.effdddksssssk',
           '.efdddddksssss',
           'effdddddfkssss',
           '..gggggggggggg'],
    False: ['...erkkkk..',
            '..effkrrrk.',
            '..eddkrrrr.',
            '.efddfkrrrk',
            '.efdddkssss',
            'efddddfksss',
            '.gggggggggg'],
}
TENT_INK = {'e': 7.8, 'f': 7.0, 'd': 9.2, 'r': 4.8, 's': 5.6, 'k': 3.2}
WALKERS = {
    'stand': ['hh', 'nh', 'cc', 'cc', 'cc', 'pp', 'pp', 'p.'],
    'sit':   ['..hh', '..nh', '.www', 'ppww', 'p.pw'],
}
WALK_INK = {'h': ('tn_roan_coat', 0.4), 'n': ('tn_roan_coat', 8.2), 'c': ('tn_roan_coat', 5.0), 'w': ('tn_roan_ridge', 3.6),
            'p': ('tn_roan_ridge', 0.2)}


def tent(T, x, foot, art, lamp):
    """The tent with its left end at x; lamp 0..1 warms the cloth from within."""
    rows = TENT[art]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'g':
                T.dot(x + i, foot - len(rows) + 1 + j, 'tn_roan_grass', 1.6)
            elif ch in TENT_INK:
                up = {'d': 0.7, 'f': 1.3, 'e': 1.0, 'k': 0.8}.get(ch, 1.6)
                T.dot(x + i, foot - len(rows) + 1 + j, 'tn_lamp', TENT_INK[ch] + up * lamp)


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 5.0), (6, 6.0), (12, 7.4), (18, 9.0), (24, 9.8)], glow=(9, 19, 15, 1.2),
        clouds=[(52, 8, 19, 2.6, 6.2), (13, 12, 16, 2.2, 7.0), (24, 4, 13, 1.9, 5.6)],
        ridges=[([(0, 20), (12, 21.4), (24, 19.6), (36, 21), (50, 20), (64, 21)], 8.5),
                ([(0, 24), (9, 22.6), (20, 24.4), (34, 23), (50, 22.6), (64, 22)], 7.0),
                ([(0, 26.6), (14, 28), (26, 26), (40, 28), (54, 24.4), (64, 23.6)], 5.5),
                ([(0, 32), (8, 30.4), (22, 32.6), (40, 30), (50, 27.6), (57, 25.8), (64, 26.6)], 4.0),
                ([(0, 36), (12, 38), (28, 36), (50, 40), (58, 38.4), (64, 37)], 2.5),
                ([(0, 43), (12, 44), (50, 46), (58, 44.4), (64, 43)], 1.0)],
        beyond=dict(line=[(-2, 64), (36, 41), (46, 33.4), (50, 31), (54, 29.5), (58, 29), (62, 29.9), (66, 32)],
                    spine=[(58.5, 29), (54.5, 35), (50, 44)], turn=9, tones=(6.2, 4.4), fall=0.25, wide=12, deep=0.4, sink=0.2, rag=0.5),
        far=dict(line=[(-2, 53), (6, 45.8), (13, 39), (19, 33.8), (24, 31.2), (29, 29.2), (34, 28), (39, 27.6), (43, 27.9),
                       (47, 28.9), (51, 30.7), (55, 32.9), (59, 35.2), (66, 39.2)],
                 spine=[(40.6, 25), (40.8, 31), (39, 37), (36, 43), (31, 52)], turn=11, tones=(7.3, 3.6), fall=0.28,
                 wide=11, deep=0.8, sink=0.4, rag=0.5),
        near=dict(line=[(-2, 51), (6, 45), (15, 41), (26, 39.6), (36, 41), (46, 44.6), (56, 49.6), (66, 55)],
                  spine=[(33, 38), (32, 45), (30, 51), (29, 58), (30, 66)], turn=15, tones=(7.4, 2.6), fall=0.32,
                  wide=10, deep=1.1, sink=1.2),
        beyond_trail=[(60.4, 29, 2), (53.2, 34, 2)],
        far_trail=[(40.6, 28, 1), (40.8, 31, 1.3), (39.6, 35, 1.6), (37.6, 42, 2.0)],
        near_trail=[(34, 40, 2), (32, 45, 2.6), (29.6, 51, 3.4), (28, 58, 4.2), (27.4, 65, 5.2)],
        tent=(10, 43), walkers=[('stand', 25, 43), ('sit', 19, 50)], front=(64, 27)),
    False: dict(
        sky=[(0, 6.3), (10, 6.9), (20, 8.0), (28, 9.2), (34, 9.8)], glow=(6, 31, 10, 0.8), clouds=[],
        ridges=[([(0, 31), (12, 32.4), (24, 31), (36, 32), (50, 31), (64, 32)], 8.5),
                ([(0, 35), (9, 33.6), (20, 35), (34, 34), (50, 33.2), (64, 32.6)], 7.0),
                ([(0, 37), (14, 38.4), (26, 37), (40, 38), (54, 34.8), (64, 34.2)], 5.5),
                ([(0, 41.4), (8, 40), (22, 42), (40, 39), (50, 37.4), (57, 36), (64, 36.6)], 4.0),
                ([(0, 45), (12, 46), (28, 45), (50, 47), (58, 45.4), (64, 44)], 2.5),
                ([(0, 50), (12, 51), (50, 52), (58, 50), (64, 49)], 1.0)],
        beyond=dict(line=[(-2, 64), (36, 47), (46, 40.6), (50, 38.2), (54, 36.7), (58, 36.2), (62, 37.1), (66, 39.2)],
                    spine=[(58.5, 36), (54.5, 42), (50, 50)], turn=9, tones=(6.2, 4.4), fall=0.25, wide=12, deep=0.4, sink=0.2, rag=0.5),
        far=dict(line=[(-2, 59), (6, 52.4), (13, 46.4), (19, 41.2), (24, 38.4), (29, 36.4), (34, 35.2), (39, 34.8), (43, 35.1),
                       (47, 36.1), (51, 37.9), (55, 40.1), (59, 42.4), (66, 46.4)],
                 spine=[(40.6, 33), (41, 38), (40, 43), (37, 49), (32, 56)], turn=10, tones=(7.3, 3.6), fall=0.28,
                 wide=10, deep=0.8, sink=0.4, rag=0.5),
        near=dict(line=[(-2, 56), (6, 51), (15, 48), (26, 47), (36, 48.4), (46, 51), (56, 55), (66, 59)],
                  spine=[(33, 46), (32, 51), (30, 56), (29, 61), (30, 66)], turn=14, tones=(7.4, 2.6), fall=0.32,
                  wide=9, deep=1.0, sink=1.0),
        beyond_trail=[(60.4, 36, 2), (53.2, 41, 2)],
        far_trail=[(40.6, 35, 1), (41, 38, 1.2), (40.2, 42, 1.5), (38.4, 49, 1.9)],
        near_trail=[(34, 47.6, 2), (32.4, 51, 2.5), (30, 56, 3.2), (28.6, 64, 4.2)],
        tent=(12, 50), walkers=[('stand', 26, 50)], front=(64, 34)),
}


def shade_at(p, P):
    """How far the cloud's shade covers each pixel, 0..1: it comes in at our feet and passes up the crest."""
    low, high = P['front']
    s = (low - YY) / (low - high) + 0.10 * (XX - 32) / 32      # 0 at our feet, 1 on the far bald's top
    return ease((p - 4 - 7 * s) / 6.0) * (1 - ease((p - 16 - 6.5 * s) / 5.5))


def lamp_at(p):
    """The tent's lamp, 0..1."""
    return float(ease((p - 6) / 6.0) * (1 - ease((p - 20) / 6.0)))


def wind(p):
    """One slow breath of wind over the grass, as steps to add: a broad hump that crosses from left to right."""
    c = -26 + 5.6 * (p - 8)
    d = (XX + 0.35 * (YY - 40) - c + 5 * (vn(XX, YY, 13, 90) - 0.5)) / 20.0
    return 1.5 * np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(math.pi * np.clip(d, -1, 1)), 0)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        S, G = Tones(), Tones()
        dusk_sky(S, P['sky'], P['glow'], P['clouds'])
        ridges(S, P['ridges'])
        on = bald(G, P['beyond'], 7, P['far']['line'])
        trail(G, P['beyond_trail'], on, 1.4)
        on = bald(G, P['far'], 11, P['near']['line'])
        trail(G, P['far_trail'], on, 0.6)
        on = bald(G, P['near'], 3)
        trail(G, P['near_trail'], on)
        _STILL[art] = S, G
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    S, G = still(art)
    im = np.zeros((N, N, 3))
    S.lay(im)
    dim, lamp = shade_at(p, P), lamp_at(p)
    sunny = np.clip((G.step - 2.0) / 5.0, 0, 1)
    x, foot = P['tent']
    wide = len(TENT[art][0])
    near = YY >= np.round(curve(P['near']['line'], XX))
    pool = np.exp(-((XX - x - 0.36 * wide) / (0.75 * wide)) ** 2 - ((YY - foot - 1) / 4.2) ** 2)
    lift = -2.9 * dim * sunny - 0.5 * dim + wind(p) * (0.4 + 0.6 * sunny) + 3.4 * lamp * pool * near
    G.lay(im, lift)
    F = Tones()
    tent(F, x, foot, art, lamp)
    for kind, wx, wf in P['walkers']:
        F.sprite(WALKERS[kind], wx, wf, WALK_INK)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'balds')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('tn_dusk', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
