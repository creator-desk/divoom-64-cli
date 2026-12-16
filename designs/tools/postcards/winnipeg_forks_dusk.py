"""winnipeg-forks-dusk: the two rivers meet at Winnipeg at dusk below a lit footbridge with one tall white mast, for the Manitoba series on a 64x64 LED panel.

The picture. One very tall, slender white mast leans a little over a level lit walkway and holds it with a fan of thin cables, longer on the left than on the right. It is lit warm white from below against a sky that runs from
deep blue through violet and rose to a thin band of gold. Behind the bridge stands a low, plain row of unlike buildings with some windows lit, dark elms along the banks, and a lower road bridge as one dark line. One river comes
from under the bridge with the last pink and gold on it; the other comes in deep blue past a dark wooded point on the left, and the two join in front of it. The mast's light lies on the water in level pieces.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The bridge stands fully lit; its light sinks a little, then swells up the mast from the foot and settles, and the cables follow. A small riverboat
comes in at the right, passes under the walkway and goes behind the wooded point. A canoe glides a short way and drifts back. Two goldeyes leap at different places and times, each leaving a ring. A few windows come on and go off.

The face. The mast stands in the right side column and the cables fall away below the date, so the text has plain dusk sky. Nothing at x 10-54 above row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'winnipeg-forks-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Winnipeg at the Forks", "category": "creative",
        "description": "Two rivers meet at Winnipeg at dusk below a footbridge with one tall white mast, its light climbing the cables while a riverboat and canoes go by and goldeyes jump. "
                       "#manitoba #winnipeg #pixelart"}
# the series' light pair: a clock in warm white and a date in canola yellow
TEXT = ('#FFF9E2', '#FFDC5E')

# The ramps: shadow .. full light, 11 steps (0-10). The first group is the series' own, as the opener sets it.
pk.register_ramps({
    'mb_cloud': pk.make_ramp(['#182054', '#2E3874', '#4C5292', '#7876B0', '#ACA2CC', '#E6D4E2']),
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    'mb_lamp': pk.make_ramp(['#1A2060', '#5A2E6C', '#C05054', '#FF9030', '#FFD05C', '#FFF6CC']),
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    'mb_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    'mb_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # this design's own
    # dusk sky: deep blue (0-2), blue violet (3-4), violet rose (5-6), coral rose (7-8), gold (9-10)
    'mb_forks_sky': pk.make_ramp(['#17256A', '#2B3A8C', '#584FA4', '#B464AC', '#F98A90', '#FFCE7C']),
    # the same sky lying on the rivers: deep blue (0-2), blue (3-4), violet (5), rose (6-7), coral (8), gold (9-10)
    'mb_forks_water': pk.make_ramp(['#101C56', '#1C3478', '#3F55A6', '#A866B2', '#F58E9A', '#FFD28A']),
    # the mast, the walkway and the cables in their lamps: violet (0-2), mauve (3-4), rose (5), peach (6-7), warm white (8-10)
    'mb_forks_mast': pk.make_ramp(['#3A3684', '#7862AC', '#C290BC', '#F6C2B4', '#FFEACC', '#FFFCF0']),
    # the mast's light on the water: blue (0-1), violet (2-3), rose (4-5), peach (6-7), cream (8-10)
    'mb_forks_gleam': pk.make_ramp(['#1C3478', '#6A4C9C', '#CC6C9C', '#FAA486', '#FFDA98', '#FFF6DA']),
    # elms at dusk: ink blue (0-2), blue green (3-5), leaf in the last light (6-8), rose tip (9-10)
    'mb_forks_elm': pk.make_ramp(['#0A1440', '#0E2650', '#154458', '#2A6A5C', '#5E8C66', '#C89C84']),
    # a goldeye: blue back (0-3), silver (4-7), gold (8-10)
    'mb_forks_fish': pk.make_ramp(['#24407C', '#5C82B4', '#A8C6DC', '#E8F0EC', '#FFEBA6', '#FFD048']),
})
FINE = ('mb_forks_sky',)          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='mb_storm'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the picture

# Everything by hand. foot: the mast's left column at the walkway; left, right: the cables as (row on the mast, column where each meets the walkway's row); blocks: the skyline as (first column, width, top row, tone);
# windows: (column, row, the poses between which it is off, or None for always lit); elms: far crowns as (column, row, radius across, radius up); join: the line where the pink river meets the blue one; bank and crowns: the
# wooded point's foot as (column, row) and its trees; gleams: the mast's light on the water as (rows below the shore, column beside the foot, length, tone); boat: how many poses into its trip the riverboat is at frame 0;
# canoes: (column, lowest row, drawing, look); fish: (column, row, way, pose) of each leap.
PLAN = {
    True: dict(
        sky=[(0, 0.75), (8, 1.5), (14, 2.5), (19, 4.0), (23, 5.5), (27, 7.0), (30, 8.25), (33, 9.5)], deck=34, foot=39, top=1, shore=40,
        left=[(8, 4), (12, 13), (16, 23), (21, 31)], right=[(10, 69), (15, 57), (20, 50)],
        blocks=[(-1, 6, 28, 1.6), (5, 4, 25, 2.8), (9, 5, 29, 1.8), (14, 4, 31, 2.6), (18, 4, 24, 2.2), (22, 5, 30, 1.6), (27, 4, 27, 2.8), (31, 6, 31, 1.8), (37, 5, 29, 2.4), (45, 4, 31, 1.8), (49, 4, 26, 2.8), (53, 5, 30, 1.8),
                (58, 6, 28, 2.4)],
        windows=[(6, 27, None), (7, 30, (6, 17)), (19, 26, None), (20, 29, (12, 27)), (19, 32, None), (28, 29, (20, 30)), (28, 32, None), (50, 28, None), (51, 31, (9, 22)), (60, 30, None), (59, 32, (3, 13)), (46, 33, None), (10, 32, None)],
        elms=[(19, 35, 4, 3.4), (25, 36, 4, 2.6), (30, 37, 4, 2.0), (51, 36, 3.6, 2.6), (56, 34, 4, 4.4), (62, 35, 4.4, 5.2)],
        join=[(0, 44), (21, 48), (40, 52), (63, 58)],
        bank=[(0, 49), (8, 49), (15, 48), (20, 47), (24, 46)],
        crowns=[(3, 33, 5.4, 5.0), (-2, 37, 5, 5), (13.5, 40, 4.4, 4.2), (7.5, 41.5, 4, 3.6), (1, 43, 5, 4), (19, 44.4, 3, 2.2), (10, 45, 4, 2.6), (15.5, 45.4, 3.4, 2), (4, 46.4, 5, 2.4), (22.6, 45.6, 2, 1.1)],
        gleams=[(5, -2, 6, 8.5), (6, 0, 3, 6.5), (7, -1, 5, 8.0), (9, 1, 4, 6.5), (10, -2, 3, 5.0), (12, -1, 5, 7.5), (14, 1, 3, 5.5), (15, -2, 4, 7.0), (17, 0, 4, 5.5), (19, -1, 3, 6.5), (21, 1, 3, 4.5)],
        boat=8, canoes=[(46, 55, 'big', 0), (6, 54, 'small', 1)], fish=[(21, 59, 1, 30), (29, 62, -1, 12)],
    ),
    False: dict(
        sky=[(0, 0.75), (10, 1.5), (18, 2.5), (24, 3.5), (27, 4.75), (30, 6.5), (33, 8.0), (36, 9.5)], deck=38, foot=54, top=2, shore=44,
        left=[(15, 33), (19, 40), (24, 46)], right=[(13, 69), (20, 62)],
        blocks=[(-1, 6, 31, 1.6), (5, 4, 29, 2.8), (9, 5, 33, 1.8), (14, 4, 35, 2.6), (18, 4, 30, 2.2), (22, 5, 34, 1.6), (27, 4, 32, 2.8), (31, 6, 35, 1.8), (37, 5, 33, 2.4), (42, 4, 35, 1.8), (46, 4, 32, 2.8), (50, 5, 35, 1.8),
                (58, 6, 33, 2.4)],
        windows=[(6, 31, None), (7, 34, (6, 17)), (19, 32, None), (20, 35, (12, 27)), (28, 34, (20, 30)), (28, 36, None), (47, 34, None), (16, 37, (9, 22)), (60, 35, None), (10, 36, None), (39, 35, None)],
        elms=[(19, 39, 4, 3.4), (25, 40, 4, 2.6), (30, 41, 4, 2.0), (43, 40, 3.4, 2.4), (62, 39, 4.2, 4.6)],
        join=[(0, 46), (21, 50), (40, 54), (63, 60)],
        bank=[(0, 52), (8, 52), (15, 51), (20, 50), (24, 49)],
        crowns=[(3, 36.5, 5.4, 4.8), (-2, 40, 5, 5), (13.5, 44, 4.4, 3.8), (7.5, 44.5, 4, 3.6), (1, 46, 5, 4), (19, 47.6, 3, 2.2), (10, 48, 4, 2.6), (15.5, 48.4, 3.4, 2), (4, 49.4, 5, 2.4), (22.6, 48.6, 2, 1.1)],
        gleams=[(5, -2, 6, 8.5), (6, 0, 3, 6.5), (7, -1, 5, 8.0), (9, 1, 4, 6.5), (10, -2, 3, 5.0), (12, -1, 5, 7.5), (14, 1, 3, 5.5), (15, -2, 4, 7.0), (17, 0, 4, 5.5), (19, -1, 3, 6.5)],
        boat=17, canoes=[(34, 57, 'big', 0), (4, 57, 'small', 1)], fish=[(18, 61, 1, 30), (28, 62, -1, 12)],
    ),
}


def level(p, share):
    """How far the bridge's light is down, 0 (fully lit) to 1, at pose p and `share` of the way up the mast: it sinks everywhere at once, then swells up from the foot and settles before the loop joins."""
    return ease((p - 8) / 6.0) * (1 - ease((p - 17 - 7.0 * share) / 4.0))


def mast_at(P, y):
    """The mast's left column and width at a row: a needle with one nearly sheer side, so that it leans; one pixel at its tip and four at the walkway."""
    u = (P['deck'] - y) / (P['deck'] - P['top'])
    w = 1 if u > 0.80 else 2 if u > 0.50 else 3 if u > 0.22 else 4
    return P['foot'] + 4 - w, w


def bridge(T, P, p, art):
    """The walkway, its cables and the mast, with their light at pose p."""
    deck, foot = P['deck'], P['foot']
    for r, x1 in P['left'] + P['right']:                           # the cables: straight thin lines from the mast down to the walkway, each in one tone that brightens toward the lamps
        x, w = mast_at(P, r)
        x0 = math.floor(x) - 1 if x1 < foot else math.floor(x) + w
        pts = list(pk.line(x0, r, x1, deck - 1))
        for i, (a, b) in enumerate(pts):
            u = i / len(pts)
            still = not art and 8 <= a <= 54 and b <= 28
            T.dot(a, b, 'mb_forks_mast', 4.2 + 1.8 * u - (0 if still else 1.8 * level(p, 1 - u)))
    for x in range(N):                                             # the walkway: one lit row over one dark row
        T.dot(x, deck, 'mb_forks_mast', 8.4 - 0.9 * (x % 9 == 4) - 1.6 * level(p, 0))
        T.dot(x, deck + 1, 'mb_cloud', 1.0)
    for y in range(P['top'], deck + 1):
        x, w = mast_at(P, y)
        share = (deck - y) / (deck - P['top'])
        lit = 9.4 - 1.8 * share - 3.4 * level(p, share)
        for i in range(w):
            T.dot(math.floor(x) + i, y, 'mb_forks_mast', lit - (0 if w == 1 else ([0, 1.6], [0, 0.4, 2.6], [0, 0, 1.6, 3.2])[w - 2][i]))


def skyline(T, P, p):
    """The town: one low, plain row of unlike blocks, each with a paler side toward the last light on the left, and a few windows."""
    for x, w, top, tone in P['blocks']:
        T.put((XX >= x) & (XX < x + w) & (YY >= top) & (YY <= P['shore']), 'mb_cloud', tone)
        T.put((XX == x) & (YY >= top) & (YY <= P['shore']), 'mb_cloud', tone + 1.6)
    for x, y, off in P['windows']:
        dark = 0.0 if off is None else float(ease((p - off[0]) / 3.0) * (1 - ease((p - off[1]) / 3.0)))
        T.dot(x, y, 'mb_lamp', 7.6 - 5.6 * dark)


def crowns(T, clumps, light=0.0, seed=4):
    """Elms against the last light: round overlapping crowns with ragged edges, dark, with a little leaf colour on their tops and a rose tip here and there."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.45 * (_hash(XX, YY, seed + k) - 0.5) * (np.hypot(u, v) > 0.6)
        own = 0.30 * u - 0.95 * v
        T.put(d < 1, 'mb_forks_elm', whole(light + np.select([own > 0.62, own > 0.1, own > -0.45], [5.6, 4.0, 2.6], 1.4), 1))


def rivers(T, P):
    """Two rivers in level pieces: the one from under the bridge still holds the pink and gold of the sky, the one past the point is deep blue, and where they join the colours lie side by side in long broken bands."""
    shore = P['shore']
    line = np.interp(XX, *zip(*P['join']))
    gap = (YY - line) / 2.6 + 2.4 * (vn(XX / 9.0, YY, 1.0, 8) - 0.5)
    pink = 8.8 - 0.22 * (YY - shore) - 0.9 * (vn(XX / 8.0, YY * 0.9, 1.0, 5) > 0.62)
    blue = 2.6 - 0.05 * (YY - shore) + 0.9 * (vn(XX / 8.0, YY * 0.9, 1.0, 12) > 0.66)
    s = np.select([gap < -0.9, gap < 0.0, gap < 0.9], [pink, pink - 1.6, np.full((N, N), 4.4)], blue)
    T.put(YY >= shore, 'mb_forks_water', whole(s, 2))


RIVERBOAT = ['...PPP..........', '...dwPPPPPPPP...', '..PdwwdwwdwwdP..', '.rrrrrrrrrrrrrr.', 'hhhhhhhhhhhhhhh.', '.kkkkkkkkkkkkk..']
CANOES = {'big': ['...t.....t...', '...s.....s...', '..cc....cc...', '.bcc....ccb..', 'oocc....ccboo', '.ooooooooooo.', '..uuuuuuuuu..'],
          'small': ['..t...t..', '..s...s..', '.cc..ccb.', 'occ..cc.o', '.ooooooo.', '..uuuuu..']}
# a goldeye leaping to the right: t tail, b back, w silver side, g gold belly, e eye
FISH = {'rise': ['...bb.', 't.bwew', '.twgg.', 't.g...'], 'top': ['t.bbb.', '.twwew', 't.ggg.'], 'fall': ['t.b...', '.twbb.', 't.gwew', '...gg.']}
LEAP = [('rise', 0, 1), ('rise', 2, 4), ('top', 4, 6), ('top', 6, 6), ('fall', 8, 4), ('fall', 9, 1)]          # drawing, columns on, rows up


def wet(T, x, y, long, step):
    for q in range(x, x + long):
        if 0 <= q < N and 0 <= y < N and T.step[y, q] >= 0:
            T.dot(q, y, 'mb_forks_water', step)


def ring(T, x, y, age):
    """The ring a fish leaves: a near and a far arc, open at the sides, wider and fainter with each pose."""
    half, tone = [(2, 6.0), (3, 5.0), (4, 3.5), (4, 2.0)][age]
    for q in range(1 - half, half - 1):                            # the far arc, shorter and to one side
        T.dot(x + q, y - 1 - (age > 1), 'mb_forks_fish', tone - 1.5)
    for q in range(-half, half + 1):                               # the near arc, its ends a row higher
        T.dot(x + q, y + (abs(q) < half), 'mb_forks_fish', tone - 1.5 * (abs(q) == half))


def leap(T, x, y, way, p, start):
    """One goldeye: out of the water at (x, y), a low arc, and a ring where it lands."""
    t = (p - start) % BEATS
    if t < 3:
        wet(T, x - 1, y + 1, 4, 5.0 - t)
    if t < len(LEAP):
        kind, on, up = LEAP[t]
        rows = FISH[kind]
        T.sprite(rows, x + (on if way > 0 else -on - len(rows[0]) + 4), y - up, dict(t=('mb_forks_fish', 4.6), b=('mb_forks_fish', 4.2), w=('mb_forks_fish', 6.4), g=('mb_forks_fish', 9.4), e=('mb_wood', 2.6)), flip=way < 0)
    elif t < len(LEAP) + 4:
        ring(T, x + way * 12 + (2 if way < 0 else 0), y, t - len(LEAP))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    deck, foot, shore = P['deck'], P['foot'], P['shore']
    sky(T, P['sky'], ramp='mb_forks_sky')
    skyline(T, P, p)
    crowns(T, P['elms'], 0.2)
    T.put((YY > deck + 2) & (YY < shore), 'mb_forks_elm', whole(1.6 + 1.2 * (vn(XX, YY * 1.6, 3.0, 6) > 0.6), 1))      # the far bank in shade, and before it the road bridge, one low plain line
    T.put(YY == deck + 2, 'mb_cloud', 3.2)
    rivers(T, P)
    for row, x, long, step in P['gleams']:
        y = shore + row
        dim = 2.2 * level(p, min(1, row / 22.0))
        for q in range(foot + 1 + x, foot + 1 + x + long):
            T.dot(q, y, 'mb_forks_gleam', step - dim)
    uncross(T)
    return T


def frame_at(p, art):
    P = PLAN[art]
    T = scene(art, p)
    deck, foot, shore = P['deck'], P['foot'], P['shore']
    x = 64 - 2 * ((p + P['boat']) % BEATS)                                                                                # the riverboat: in at the right, under the walkway, gone behind the point
    ink = dict(P=('mb_forks_mast', 6.0), w=('mb_lamp', 7.8), d=('mb_cloud', 2.6), r=('mb_forks_mast', 5.0), h=('mb_cool', 3.2), k=('mb_forks_elm', 0.6))
    cut = max(0, 14 - x)                                                                          # nothing of it shows through the gaps in the trees, and no scrap of it at either end of its trip
    if 5 < x < 61:
        T.sprite([row[cut:] for row in RIVERBOAT], x + cut, shore + 2, ink)
    for c, w in ((foot - 1, 6),):                                          # piers, in shade
        T.put((XX >= c) & (XX < c + w) & (YY > deck + 1) & (YY <= shore + 4), 'mb_cloud', np.where(XX < c + w / 2, 3.4, 1.8))
    bridge(T, P, p, art)
    # the wooded point
    last = np.round(np.interp(XX, *zip(*P['bank'])))
    tip = P['bank'][-1][0]
    crowns(T, P['crowns'])
    leaf = T.name == T.index('mb_forks_elm')
    leaf &= np.any([np.hypot((XX - x) / a, (YY - y) / b) < 1 for x, y, a, b in P['crowns']], axis=0)
    T.put((XX <= tip) & (YY <= last) & (YY >= 24) & np.maximum.accumulate(leaf, axis=0) & ~leaf, 'mb_forks_elm', 1.0)      # no holes under the crowns
    T.put((XX <= tip) & (YY <= last) & (YY >= last - 1), 'mb_forks_elm', 1.0)
    for j, (q, long) in enumerate(((20, 22), (14, 20), (10, 9))):
        wet(T, 0, int(P['bank'][0][1]) + 1 + j, long - 2 * j, 0.6 + 0.5 * j)
    # canoes
    for x, y, size, look in P['canoes']:
        x += int(round((4 if size == 'big' else 5) * math.sin(math.pi * ((p + 9 * look) % BEATS) / BEATS) ** 2))
        legend = dict(t=('mb_bison', 3.6), s=('mb_skin', 7.6), c=('mb_warm', 4.0) if look == 0 else ('mb_cool', 6.4), b=('mb_wood', 7.0), o=('mb_forks_fish', 9.0) if look == 0 else ('mb_warm', 3.6), u=('mb_wood', 2.0))
        T.sprite(CANOES[size], x, y, legend)
    for x, y, way, start in P['fish']:
        leap(T, x, y, way, p, start)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'rivers')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('mb_forks_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
