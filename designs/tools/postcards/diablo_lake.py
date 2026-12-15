"""diablo-lake: Diablo Lake, for the Washington series.

The picture. Late on a clear spring morning we stand high on a wooded slope in the North Cascades and look down on Diablo
Lake. Rock ground to flour by the glaciers hangs in the water and makes it glow a milky turquoise: pale green over the
shallows round the islands, blue-green in the middle, dark under the steep bank. The lake comes out from behind the great
fir slope on the right, bends round its foot and opens wide below us. Two small islands stand in it, firs on a rim of pale
rock. Jagged ridges of blue-violet rock and cream snow close the valley, and the pointed crowns of near firs frame the
bottom corners at unlike heights.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, 32 poses in all. A red canoe with two paddlers comes out from behind the larger island and
draws its line across the open water, a pale V that widens and fades behind it, until it slips behind the firs at the
right. The last of the wake melts away before the canoe comes round the island again. Meanwhile one cloud's shadow slides
over the water and up the fir slope. Frame 0: the canoe in the middle of its crossing with the wake long behind it.

The face. The same lake, lower: the peaks keep below the date, only the slopes at the sides rise higher, and nothing at
x 10-54 above row 28 moves. The art version comes closer, with the peaks at their full height.

Text and the `wa_*` ramps are the series' own, from the opener (skagit_tulips.py). Added here: `wa_diablo_water`, the
milky turquoise, and `wa_diablo_rock`, the peaks' blue-violet rock going through lilac to cream snow.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'diablo-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Diablo Lake", "category": "nature",
        "description": "A red canoe draws a long pale wake across the milky turquoise water of Diablo Lake, between dark "
                       "firs and the snowy peaks of the North Cascades. #washington #mountains #pixelart"}
TEXT = ('#0A2440', '#520832')         # the series' pair
TEXT_MIN_LUMA = 0.275                 # the lowest relative luminance behind it

pk.register_ramps({
    'wa_sky': pk.make_ramp(['#39508E', '#5580BE', '#82B0DC', '#B2D2EA', '#DCE8E6', '#FAEDC6', '#FFE39C']),
    'wa_cloud': pk.make_ramp(['#3A3868', '#5C5C94', '#8486BA', '#AEB0D8', '#D6D2E6', '#F8EADC', '#FFF8E8']),
    'wa_mist': pk.make_ramp(['#2E5674', '#4E7E98', '#7FAABE', '#AFCFDA', '#DAE8E8', '#FBF3E0']),
    'wa_fir': pk.make_ramp(['#0A1E34', '#0F3442', '#174E4C', '#2C7052', '#5E9A58', '#B4CC74']),
    'wa_soil': pk.make_ramp(['#1E1630', '#36243E', '#573A4A', '#82605E', '#B59480', '#E4CBAA']),
    'wa_tulip_red': pk.make_ramp(['#52103A', '#981638', '#D8202E', '#F6403A', '#FF7A64', '#FFC2AE']),
    # glacial water: deep blue-green in shade (0-2), turquoise (4-6), milky green shallows (7-8), foam (10)
    'wa_diablo_water': pk.make_ramp(['#0B4A62', '#0E7288', '#1BA0A8', '#3CC8BE', '#7EE0CC', '#BCF2DC', '#F6FFF0']),
    # the peaks: blue-violet rock (0-3), blue-lilac snow in shade (4-6), cream snow in the sun (8-10)
    'wa_diablo_rock': pk.make_ramp(['#39406F', '#545C93', '#747FB4', '#9DAFDC', '#C9D4F0', '#FBEFE2', '#FFFDF4']),
})
WATER, ROCK, FIR, SOIL, MIST = 'wa_diablo_water', 'wa_diablo_rock', 'wa_fir', 'wa_soil', 'wa_mist'


# ---- helpers from the opener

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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel, so that a cloud's shadow can be laid on afterwards along each
    material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lay(self, im, lift=0.0):
        """Colour it over im; lift: steps added per pixel."""
        s = np.clip(whole(self.step + lift, 2), 0, 10)
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, s)[on]


# ---- the picture's plan, for the art version and the face
# slopes: a skyline and a shoreline, each (x, row); lake: rows below the far shore are water unless land covers them

PLAN = {
    True: dict(
        sky=[(0, 2.5), (8, 3.6), (16, 5.2), (22, 6.4)],
        line=[(0, 12), (3, 9), (5, 10), (8, 5.4), (9, 5.4), (12, 8), (14, 8.6), (17, 13), (20, 11), (23, 14), (27, 9), (30, 7), (33, 2.6), (34, 2.6), (36, 5),
              (38, 5.4), (41, 10), (43, 9), (47, 13), (51, 10), (54, 12), (58, 7), (63, 12)],
        spurs=[[(9, 5), (10, 11), (7, 24)], [(10, 10), (15, 17), (17, 24)], [(3, 10), (1, 24)], [(20, 11), (21, 24)], [(33, 2), (32, 9), (34, 24)],
               [(37, 5), (40, 13), (43, 24)], [(31, 9), (27, 16), (26, 24)], [(27, 8), (25, 14), (22, 22)], [(43, 8), (46, 16), (47, 24)],
               [(51, 10), (52, 24)], [(58, 7), (58, 24)]],
        foot=26,
        far=[(0, 24), (8, 21), (15, 22.5), (24, 19), (31, 21.5), (38, 19), (47, 16), (64, 13)], shore=26,
        left=dict(line=[(-1, 12), (4, 14), (9, 18.5), (14, 22), (19, 26), (22, 28.5)], shore=[(-1, 37), (6, 35), (13, 31.5), (22, 28.5)]),
        right=dict(line=[(29, 31), (33, 28), (38, 25.5), (44, 20), (50, 16.5), (56, 11), (64, 7)],
                   shore=[(29, 31), (36, 33), (45, 34.5), (54, 38), (64, 40)]),
        islands=[dict(x=17, y=44, rx=9.5, ry=2.6, trees=[(18, 7), (9, 3), (12, 7), (25, 4), (15, 10), (21, 8)]),
                 dict(x=39, y=38.6, rx=6.2, ry=1.5, trees=[(42, 4), (39, 4), (35, 2), (40, 6), (37, 4), (44, 2)])],
        path=[(16, 42.4), (72, 52)],
        near=[(1, 30, (6, 9), 0.6), (63, 26, (3, 13), 0.6), (8, 42, (), 0), (56, 38, (9,), 0), (15, 53, (4, 8), 0.5), (49, 51, (6, 10), 0.5)]),
    False: dict(
        sky=[(0, 2.6), (12, 3.5), (22, 4.8), (30, 6.4)],
        line=[(0, 20), (2, 16), (3, 16), (5, 19), (7, 20), (9, 25), (13, 29), (17, 27.4), (22, 30.5), (27, 29), (33, 26), (34, 26), (37, 28),
              (40, 28.4), (45, 31), (50, 28), (54, 23), (56, 22), (59, 14.6), (60, 14.6), (64, 19)],
        spurs=[[(3, 16), (3, 25), (1, 34)], [(5, 19), (9, 28), (11, 35)], [(17, 27), (18, 35)], [(34, 26), (33, 30), (35, 35)],
               [(27, 29), (24, 35)], [(50, 28), (48, 35)], [(60, 14), (59, 22), (61, 35)], [(58, 18), (53, 28), (52, 35)]],
        foot=36, rock=0.16,
        far=[(0, 31), (8, 32), (15, 33.5), (24, 32), (31, 33.2), (38, 32), (47, 30), (64, 27)], shore=36,
        left=dict(line=[(-1, 24), (4, 26.5), (9, 30), (14, 33), (19, 35.5), (22, 37)], shore=[(-1, 43), (6, 41.5), (13, 39), (22, 37)]),
        right=dict(line=[(31, 39), (36, 36.5), (42, 34.5), (48, 32), (54, 28), (59, 26.5), (64, 23)],
                   shore=[(31, 39), (38, 40.5), (46, 41.5), (54, 43.5), (64, 45)]),
        islands=[dict(x=17, y=48.5, rx=9.0, ry=2.0, trees=[(18, 5), (9, 3), (12, 6), (25, 3), (15, 8), (21, 7)]),
                 dict(x=40, y=44.2, rx=5.6, ry=1.3, trees=[(43, 3), (39, 3), (36, 2), (41, 5), (38, 4)])],
        path=[(16, 47), (72, 55.5)],
        near=[(1, 37, (6, 9), 0.6), (63, 33, (3, 13), 0.6), (8, 47, (), 0), (56, 43, (9,), 0), (15, 56, (4, 8), 0.5), (49, 54, (6, 10), 0.5)]),
}


# ---- the land

def peaks(T, P):
    """Jagged ridges: a hand-placed skyline and ridges fanning down from the summits. Snow left of a ridge is cream in the
    sun, right of it blue in shade; rock ribs break through where it is steep and take over lower down."""
    xs, ys = zip(*P['line'])
    top = np.round(np.interp(XX, xs, ys))
    foot = P['foot']
    on = (YY >= top) & (YY <= foot)
    best, side = np.full((N, N), 99.0), np.zeros((N, N))
    for i, pts in enumerate(P['spurs']):
        rows = [p[1] for p in pts]
        sx = np.interp(YY, rows, [p[0] for p in pts]) + 1.2 * (vn(YY, 0 * YY + i, 2.3, 5 + i) - 0.5) * 2
        d = XX - np.round(sx)
        near = np.abs(d) + np.where((YY < rows[0]) | (YY > rows[-1] + 1), 40, 0)
        take = near < best
        best, side = np.where(take, near, best), np.where(take, d, side)
    lit = side <= 0
    deep = YY - top
    s = np.where(lit, 9.2 - 0.25 * best, 5.0 + 0.1 * best)
    # rock: slanting ribs that leave the crest snowy in the sun, and more of it low down
    rib = vn(1.5 * XX + np.where(lit, 0.9, -0.9) * YY, 0.55 * YY, 2.3, 33)
    stone = rib < np.where(lit, 0.18, 0.30) + P.get('rock', 0) + 0.028 * deep
    stone &= deep > np.where(lit, 1.5, 0.5)
    s = np.where(stone, np.where(lit, 3.2, 1.4), s)
    T.put(on, ROCK, whole(s))


def forest(T, on, light, tall=3, seed=1, name=FIR, gap=2.0):
    """A slope covered in firs seen from far off: small crowns in staggered ranks, back to front, each with a pale tip on
    the sun's side and a dark skirt, on tones from `light` (an array of steps)."""
    T.put(on, name, whole(light - 0.9))
    y, rank = -2.0, 0
    while y < N + tall:
        for j in range(int(N / gap) + 2):
            x = (j + 0.5 * (rank % 2)) * gap + 1.5 * float(_hash(j, rank, seed))
            yy = y + 1.3 * float(_hash(j, rank, seed + 1))
            xi, yi = int(round(x)), int(round(yy))
            if not (0 <= xi < N and 0 <= yi < N and on[yi, xi]):
                continue
            more = 1.5 * (float(_hash(j, rank, seed + 2)) - 0.5)
            for k in range(tall):
                for dx in ((0,) if k == 0 else (0, 1)):
                    px, py = xi + dx, yi + k
                    if 0 <= px < N and 0 <= py < N and on[py, px]:
                        tone = 1.1 if k == 0 else 0.7 - 0.4 * k if dx == 0 else -0.9
                        T.dot(px, py, name, whole(light[py, px] + more + tone))
        y += tall - 0.6
        rank += 1


def slope_mask(S):
    xs, ys = zip(*S['line'])
    sx, sy = zip(*S['shore'])
    top, low = np.interp(XX, xs, ys), np.interp(XX, sx, sy) + 0.5 * np.sin(XX * 1.1)
    inside = (XX >= max(xs[0], sx[0])) & (XX <= min(xs[-1], sx[-1]))
    return inside & (YY >= np.round(top)) & (YY <= np.round(low)), top, np.round(low)


def island_mask(I):
    wob = 0.5 * np.sin(XX * 0.9 + 0.4) + 0.4 * np.sin(XX * 0.43 + 2) - 0.05 * (XX - I['x'])
    return ((XX - I['x']) / I['rx']) ** 2 + ((YY - I['y'] + wob) / I['ry']) ** 2 < 1


def crown(T, x, top, foot, half, base, lit, seed, name=FIR):
    """One near fir: a pointed crown, drooping boughs on unlike rows left and right, the sun's side lighter."""
    h = max(1, foot - top)
    for y in range(int(top), int(foot) + 1):
        u = (y - top) / h
        for sd in (-1, 1):
            tier = ((y - top + (2 if sd > 0 else 0)) % 4) / 3.0
            w = half * min(1.0, u * 1.15) ** 0.8 * (0.60 + 0.5 * tier) + 0.1
            for k in range(0 if sd < 0 else 1, int(round(w)) + 1):
                s = base + (lit if sd < 0 and k >= w - 1.2 and u > 0.06 else 0) - 0.7 * (sd > 0 and k > 0)
                s += 0.5 * (float(_hash(x * 3 + sd * k, y // 2, seed)) - 0.5)
                T.dot(x + sd * k, y, name, whole(max(0, s)))


# a near fir by hand: boughs droop left and right by turns; a sunlit, b body, c and d shade
NEAR_FIR = ['.....b.....',
            '.....b.....',
            '....ab.....',
            '....abc....',
            '...aabc....',
            '....bbcc...',
            '...abdb....',
            '..aabbcc...',
            '..abbbdcc..',
            '....bbbc...',
            '..aabdbcc..',
            '.aabbbbccc.',
            '.abbbddbcc.',
            '...bbbbc...',
            '..aabbdbcc.',
            'aaabbbbbccc',
            'aabbdbbdccc',
            '..bbbbbbc..',
            '.aabbdbbcc.',
            'aaabbbbbccc',
            'abbbbdbbbcc',
            '.abbbbbdcc.',
            '.aabbdbbcc.']


def near_fir(T, x, top, skip, light):
    """A fir close to us, running off the bottom edge. skip: rows of the drawing left out, so no two are alike; light:
    steps added to the whole tree, so that each stands apart from its neighbour."""
    rows = [row for i, row in enumerate(NEAR_FIR) if i not in skip]
    while top + len(rows) < N:
        rows = rows + NEAR_FIR[-6:]
    tone = {'a': 4.8, 'b': 1.8, 'c': 1.0, 'd': 1.0}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in tone:
                T.dot(x - 5 + i, top + j, FIR, whole(tone[ch] + light, 2))


def lake(P, land, steep, shoals):
    """The water's steps: pale green over the shoals, blue-green and deeper in the middle, dark under the steep bank, with
    a few long soft bands of wind that lie level and narrow with distance."""
    y0 = P['shore']
    deep = (YY - y0) / (N - y0)                       # 0 at the far shore, 1 at our feet
    s = 4.6 - 1.3 * np.exp(-((YY - (y0 + 0.62 * (N - y0))) / 9.0) ** 2) * np.exp(-((XX - 40) / 26) ** 2)
    s = s + 0.8 * (1 - deep)
    flat = 0.8 + 1.0 * deep                          # a pixel row covers less ground near us
    wind = vn(XX / 5.5 + 0.12 * YY, YY / flat, 1.7, 74)
    s = s + 1.2 * ease((wind - 0.55) / 0.2) - 1.0 * ease((0.42 - wind) / 0.2)
    for x, y, rx, ry, up in shoals:
        d = np.hypot((XX - x) / rx, (YY - y) / ry) + 0.25 * (vn(XX, 2 * YY, 4, 19) - 0.5)
        s = np.maximum(s, 5.2 + up * ease(1.5 - d))
    # the steep bank's dark reflection, ragged, a few rows deep
    for low, rows in steep:
        under = (YY - low) / rows
        edge = under + 0.6 * (vn(XX, 0 * XX, 2.4, 23) - 0.5)
        s = np.where((under > 0) & (edge < 1), s - 3.2 * (1 - np.clip(edge, 0, 1) ** 2), s)
    s = s + 0.9 * ease((vn(XX / 7 - 0.2 * YY, YY / 2.2, 1.6, 90) - 0.5) / 0.3) * (deep > 0.45)
    return whole(np.clip(s, 0.5, 8.6), 2)


_STILL = {}


def still(art):
    """The painting that never moves: what lies behind the canoe, and what stands in front of it."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    im[:] = colours('wa_sky', whole(np.interp(YY, *zip(*P['sky'])), 5))
    T = Tones()
    peaks(T, P)
    # the far valley side: firs in blue haze
    xs, ys = zip(*P['far'])
    far = (YY >= np.round(np.interp(XX, xs, ys) + 1.4 * (vn(XX, 0 * XX, 2.2, 4) - 0.5))) & (YY <= P['shore'])
    fold = vn(XX + 0.9 * YY, 0.3 * YY, 5.5, 6)          # wooded ribs running down to the water, the sun's side paler
    T.put(far, MIST, whole(0.6 + 1.5 * ease((fold - 0.35) / 0.3) + 0.5 * (YY > P['shore'] - 2)))
    water = (YY > P['shore'])
    lm, lt, ll = slope_mask(P['left'])
    rm, rt, rl = slope_mask(P['right'])
    main, small = P['islands']
    shoals = [(main['x'] + 2, main['y'] + 1, main['rx'] + 3, main['ry'] + 2.4, 2.4),
              (small['x'], small['y'] + 0.5, small['rx'] + 4, small['ry'] + 2, 2.2),
              (9, ll[0, 6] + 2, 11, 3.0, 1.9), (28, N + 1, 13, 4, 1.4)]
    left_low = np.where(XX <= P['left']['shore'][-1][0], ll, 99)
    right_low = np.where(XX >= P['right']['shore'][0][0], rl, 99)
    T.put(water, WATER, lake(P, lm | rm, [(right_low, 5.5 if art else 4.5), (left_low, 1.5)], shoals))
    forest(T, lm, 3.9 + 1.4 * (vn(XX - 0.8 * YY, 0.35 * YY, 5, 13) - 0.5), 4, 2, gap=2.7)
    sunny = 3.2 + 2.4 * ease((vn(XX + 1.1 * YY, 0.35 * YY, 6.5, 15) - 0.3) / 0.4)  # ribs running down, sun on one side
    forest(T, rm, sunny, 4, 28, gap=2.7)
    # a broken line of pale rock where the slopes meet the water
    for m, low in ((lm, ll), (rm, rl)):
        rim = m & (YY == low) & (vn(XX, 0 * XX, 2.6, 41) > 0.42) & (XX < 50)
        T.put(rim, SOIL, whole(7.6 + 2 * (_hash(XX, YY, 3) - 0.5)))
    F = Tones()                                        # in front of the canoe
    for i, I in enumerate(P['islands']):
        on = island_mask(I)
        low = np.where(on, YY, -1).max(0)[None, :] * np.ones((N, 1))
        F.put(on, FIR, 1.5)
        F.put(on & (YY >= low - (0.5 if i else 1) * (vn(XX, 0 * XX, 1.9, 61) > 0.45)) & ((i == 0) | (XX < I['x'] - 1) | (XX > I['x'] + 3)), SOIL, whole(8.4 - 1.6 * (YY == low) + 3.4 * (vn(XX, 3 * YY, 1.5, 5) - 0.5)))
        for down, step, share in ((1, 1.6, 0.0), (2, 2.8, 0.34), (3, 3.6, 0.62))[:3 - i]:
            mark = (YY == low + down) & (low >= 0) & (np.abs(XX - I['x']) < I['rx'] - down) & (vn(XX, 0 * XX + down, 2.0, 63) >= share)
            T.put(mark & (T.name == T.index(WATER)), WATER, step)
        for j, (tx, h) in enumerate(I['trees']):
            foot = I['y'] + (0.6 if j % 2 else -0.4)
            crown(F, int(round(tx)), int(round(foot - h)), int(round(foot)), 1.8 if i == 0 else 1.0, 2.5, 3.0, 50 + j)
    for x, top, skip, light in P['near']:
        near_fir(F, x, top, skip, light)
    gaps = F.step < 0                                  # specks of water between the boughs close up; the crowns stay free
    seen = np.zeros((N, N), bool)
    for y, x in zip(*np.nonzero(gaps)):
        if seen[y, x]:
            continue
        group, todo = [], [(y, x)]
        seen[y, x] = True
        while todo:
            a, b = todo.pop()
            group.append((a, b))
            for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= c < N and 0 <= d < N and gaps[c, d] and not seen[c, d]:
                    seen[c, d] = True
                    todo.append((c, d))
        if len(group) <= 6:
            for a, b in group:
                F.dot(b, a, FIR, 1.2)
    _STILL[art] = im, T, F
    return _STILL[art]


# ---- the canoe and its wake

CANOE = ['..h.......',
         '..y...h...',
         'RRy...b...',
         '.DRRRRbRRR',
         '...DDDRRr.']
# both paddles reach forward to the water beyond the far side, at a slant that crosses neither hull nor body
DIP = ['..........',
       '...p...p..',
       '....p...p.',
       '..........',
       '..........']
PAINT = {'h': '#4A2C2E', 'y': '#FFD86A', 'b': '#FFF3DC', 'R': '#E8362E', 'r': '#FF6A4A', 'D': '#8E1A34', 'p': '#A06A3C'}
CROSS = 25.0                          # poses the canoe takes from the island to off the panel's edge
START = 12.0                          # poses into its crossing at frame 0


def place(P, t):
    """Where the canoe's middle is, t poses after it set out."""
    (x0, y0), (x1, y1) = P['path']
    u = t / CROSS
    return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u


WAKE = 17.0                           # poses the wake lives


def wake(P, p):
    """The wake's brightness 0..1 at pose p: each point of the path sends out two low ripples that part from each other,
    foreshortened by our high view, and fade; a thin bright thread lies right behind the stern."""
    a = np.zeros((N, N))
    (x0, y0), (x1, y1) = P['path']
    for lap in (0, 1):
        t = (p + START) % BEATS + lap * BEATS
        for i in range(int(CROSS * 8)):
            s = i / 8
            age = t - s - 1.6
            if not 0 <= age < WAKE:
                continue
            x, y = place(P, s)
            gone = age / WAKE
            spread = 0.34 * age + 0.2
            for sd in (-1, 1):
                px, py = x - 0.25 * sd * spread, y + sd * spread
                b = (0.95 if sd > 0 else 0.75) * (1 - gone) ** 0.8
                r = int(round(py))
                c = int(round(px))
                if 0 <= r < N and 0 <= c < N:
                    a[r, c] = max(a[r, c], b)
            if age < 3:
                r, c = int(round(y)), int(round(x))
                if 0 <= r < N and 0 <= c < N:
                    a[r, c] = max(a[r, c], 1.0 - 0.2 * age)
    return whole(a, 6)


def shadow(P, p, art):
    """One cloud's shadow, 0..1: three soft rounds in one, flattened on the water, sliding from left to right once a loop."""
    lap = 132.0
    cx = (120 + lap * p / BEATS) % lap - 34
    hor = P['shore']
    cy = hor + (14 if art else 11) - 0.10 * (cx - 32)
    d = np.full((N, N), 9.0)
    for dx, dy, rx, ry in ((0, 0, 17, 6), (-13, 2.2, 12, 4), (12, -2.5, 12, 4.5)):
        d = np.minimum(d, np.hypot((XX - cx - dx) / rx, (YY - cy - dy) / ry))
    return ease((1.15 - d) / 0.5)


def frame_at(p, art):
    P = PLAN[art]
    back, T, F = still(art)
    im = back.copy()
    sh = shadow(P, p, art)
    on_water = T.name == T.index(WATER)
    dim = np.where(on_water, 2.2, np.where(T.name == T.index(ROCK), 0, 1.6)) * sh
    T2 = Tones()
    T2.step, T2.name, T2.names = T.step.copy(), T.name, T.names
    w = wake(P, p) * on_water
    T2.step = np.where(w > 0, T2.step + (9.8 - T2.step) * w, T2.step)
    T2.lay(im, -dim * (1 - 0.5 * w))
    t = (p + START) % BEATS
    if t <= CROSS:
        x, y = place(P, t)
        x, y = int(round(x)) - 5, int(round(y)) - 3
        for rows in ((CANOE, DIP) if int(p) % 4 < 2 else (CANOE,)):
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch in PAINT and 0 <= x + i < N and 0 <= y + j < N:
                        im[y + j, x + i] = arr(PAINT[ch])
    F.lay(im, np.where(YY < P['islands'][0]['y'] + 4, -1.2, 0) * sh)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canoe')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('wa_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in film(False)[0][0:26, 32]} | set(PAINT.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
