"""antelope-island-bison: Antelope Island, bison on the winter shore of the Great Salt Lake.

The picture. Late on a clear winter afternoon, from a grassy rise on the island. Three layers, one behind the other: a
slope of gold and russet grass with a band of dark, shaggy bison on it; the Great Salt Lake as a wide bright sheet,
silver at the sides and gold where the light falls on it, broken by small ripples; and beyond the lake the Wasatch as
one long, high, jagged wall of snow, pink and cream where the sun reaches it and blue-violet where it does not. The sky
is deep blue overhead and turns to lilac and rose behind the summits. Sagebrush, a few pale boulders and a little snow
in the hollows lie on the slope, which meets the water in a ragged shore with one small bay.

Something alive. The nearest bison lifts its head out of the grass, its breath steams in the cold, and it lowers the head
again. Another walks a few steps along the slope, stops to graze, and later comes back; its calf looks on, then trots to
catch up, both ways. A tail flicks. The gold on the water shifts in small slow steps, one long wave of wind bends the
grass, and the light on the mountains warms and eases.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the nearest bison grazing, the
cow and her calf at rest.

The face. The scene is drawn again for the lower half, the summits at or below row 28 between x 10 and 54, and the clock
and the date sit on still sky. The art version fills the panel.

The sky is the Utah series' own (ut_sky); the ut_island_* ramps belong to this design.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'antelope-island-bison'
FRAMES, SPEED = 48, 200
META = {"title": "Antelope Island", "category": "nature",
        "description": "Bison graze on the shore of Antelope Island, the Great Salt Lake shining behind them and the "
                       "Wasatch white with snow. #utah #bison #pixelart"}
# the series' pair: a warm white clock and a honey-gold date
TEXT = ('#FFFAF0', '#FFD884')

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # the series' sky: deep clean blue by day
    'ut_sky': pk.make_ramp(['#0A1C5C', '#10348A', '#1C54B4', '#3C84D8', '#80B8F0', '#CCE4FA']),
    # the low sky opposite the sun: blue through lilac to rose
    'ut_island_dusk': pk.make_ramp(['#1C54B4', '#4C6CC8', '#8C84D0', '#C898CC', '#F0AEBC', '#FFCDB8']),
    # snow in the last sun: blue-violet shade, lilac-rose edge, pink, cream
    'ut_island_snow': pk.make_ramp(['#34347C', '#5054A4', '#7C78C4', '#BE88BC', '#F4A0A4', '#FFC8AC', '#FFEED4']),
    # the lake: blue-violet, steel, silver-lilac, pale gold, gold-white
    'ut_island_lake': pk.make_ramp(['#3C4C9C', '#6078BC', '#94A0D0', '#D0B4C4', '#FAC88C', '#FFE298', '#FFF8D8']),
    # winter grass: plum shade, russet, gold, straw
    'ut_island_grass': pk.make_ramp(['#3A1E38', '#642E38', '#8E4A30', '#B8702E', '#DC9C3C', '#F6C860', '#FFE89C']),
    # sagebrush: slate to silver-green
    'ut_island_sage': pk.make_ramp(['#28304C', '#3E505C', '#62785E', '#94A272', '#CCCC94']),
    # boulders: violet shade to warm cream
    'ut_island_stone': pk.make_ramp(['#4A3658', '#7A5C74', '#B08C88', '#E0BC9C', '#FFE4BC']),
})


def ramp(name, step):
    return pk.shade(name, step)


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


def sky_stops(art):
    if art:
        return [(0, ramp('ut_sky', 0.6)), (6, ramp('ut_sky', 2.4)), (11, ramp('ut_island_dusk', 1.6)),
                (16, ramp('ut_island_dusk', 4.6)), (22, ramp('ut_island_dusk', 7)), (63, ramp('ut_island_dusk', 8))]
    return [(0, ramp('ut_sky', 0.6)), (14, ramp('ut_sky', 2.0)), (24, ramp('ut_sky', 3.6)),
            (28, ramp('ut_island_dusk', 1.8)), (33, ramp('ut_island_dusk', 5.2)), (38, ramp('ut_island_dusk', 7)),
            (63, ramp('ut_island_dusk', 8))]


# ---- the Wasatch

# its summits, left to right: column, row, how steep it falls away
PEAKS = {True: [(-3, 11.5, 0.8), (10, 8.0, 0.8), (21, 13.4, 1.0), (31, 11.4, 0.72), (48, 6.0, 0.74), (60, 11.4, 0.9),
                (68, 9, 0.8)],
         False: [(-3, 25, 0.8), (5, 25.6, 0.95), (14, 30.4, 0.9), (25, 29.0, 0.8), (33, 31.2, 1.0), (43, 29.2, 0.86),
                 (50, 31, 0.9), (59, 24.6, 0.85), (67, 28, 0.8)]}
WATER = {True: 25, False: 39}                                   # the lake's farthest row
SUN = np.array([0.88, 0.36, -0.22])                             # low on the right, a little behind us (x, up, away)


def range_steps(art, sub=4):
    """The snow's tone per pixel, nan above the skyline: a height model of summits whose spurs fan out toward us, seen
    from the front and lit from the right."""
    foot = WATER[art]
    xs = (np.arange(N * sub) + 0.5) / sub
    zs = np.arange(-22, 5, 0.25)                                # toward us is negative
    X, Z = np.meshgrid(xs, zs)

    def height(x, z):
        wx = x + 1.6 * (vn(x, z, 3.4, 11) - 0.5)
        wz = z + 1.6 * (vn(x, z, 3.4, 12) - 0.5)
        h = np.full(x.shape, -5.0)
        for i, (px, py, k) in enumerate(PEAKS[art]):
            dx, dz = wx - px, wz
            r, a = np.hypot(dx, dz), np.arctan2(dz, dx)
            turn = 1.75 + 0.22 * math.sin(2.4 * i) - 0.035 * r    # a main spur comes toward us, a little to the left
            fan = 1 - 0.20 * np.cos(5 * (a + turn)) + 0.05 * np.cos(11 * a + 1.3 * i)
            h = np.maximum(h, foot - py - k * r * fan)
        return h + 1.1 * (vn(x, z, 2.0, 13) - 0.5)
    g = 0.2
    H = height(X, Z)
    nx = -(height(X + g, Z) - height(X - g, Z)) / (2 * g)
    nz = -(height(X, Z + g) - height(X, Z - g)) / (2 * g)
    lit = (nx * SUN[0] + SUN[1] + nz * SUN[2]) / np.sqrt(nx ** 2 + nz ** 2 + 1) / np.linalg.norm(SUN)
    rows = (np.arange(N * sub) + 0.5) / sub
    out = np.full((N * sub, N * sub), np.nan)
    for i in range(len(zs)):                                    # from the nearest slope to the farthest
        new = np.isnan(out) & (rows[:, None] >= foot - H[i][None, :]) & (rows[:, None] < foot + 1)
        out = np.where(new, lit[i][None, :], out)
    cell = out.reshape(N, sub, N, sub).transpose(0, 2, 1, 3).reshape(N, N, sub * sub)
    n = (~np.isnan(cell)).sum(axis=2)
    mean = np.where(n > 0, np.nansum(cell, axis=2) / np.maximum(n, 1), np.nan)
    return np.where(n >= sub * sub / 2, mean, np.nan)


def mountain_tone(lit, warm):
    """Steps of the snow ramp for a light value: broad flat tones, shade, half-shade, sun."""
    edges = np.array([0.10, 0.34, 0.48, 0.64, 0.84])
    steps = np.array([1.5, 2.4, 3.9, 5.6, 7.0, 8.3])
    i = np.searchsorted(edges, np.nan_to_num(lit, nan=0).ravel()).reshape(lit.shape)
    st = steps[i]
    return st + warm * np.where(st >= 4, 0.7, 0.25)


# ---- the lake and the shore

SHORE = {True: [(-1, 37.6), (5, 37), (11, 38.4), (17, 37.4), (24, 37), (31, 37.4), (38, 38), (43, 39.4), (47, 41.4),
                (51, 40.6), (55, 39), (60, 37.2), (64, 36.4)],
         False: [(-1, 47.4), (6, 46.8), (12, 48), (19, 47.2), (26, 46.8), (33, 46.4), (38, 46.8), (42, 48.6), (48, 49.4),
                 (53, 47.8), (58, 46.8), (64, 46)]}
GOLD = {True: (36, 5.0, 1.25), False: (34, 5.0, 1.5)}           # the sun's path: column, half width, widening a row


def shore_row(art):
    p = SHORE[art]
    x = np.arange(N)
    return np.round(np.interp(x, [a for a, _ in p], [b for _, b in p]) + 1.3 * (vn(x, 0 * x, 1.8, 21) - 0.5)).astype(int)


def lake_steps(art, p):
    """The water's tone at pose p: level ripples in broken dashes, gold in the sun's path and silver beside it. Each dash
    brightens and dims once a loop, in its own time."""
    top = WATER[art]
    cx, w0, w1 = GOLD[art]
    down = YY - top
    path = np.exp(-((XX - cx - 0.25 * down) / (w0 + w1 * np.maximum(down, 0))) ** 2)
    size = 2.6 + 0.22 * down                                    # dashes lengthen toward us
    cell = np.floor((XX + 7 * _hash(0 * YY, YY, 23)) / size)
    own, phase = _hash(cell, YY, 24), _hash(cell, YY, 25)
    slow = np.cos(2 * math.pi * (p / BEATS + phase))
    shade = (down == 0) & (path < 0.3) & (vn(XX, YY, 4.0, 43) > 0.45)           # the hills' foot in the water
    base = np.where(shade, -1.2, 2.0 if art else 2.5) + 3.0 * path + 1.3 * np.exp(-down / 1.6) - 0.5 * (YY % 2)
    glint = np.where(own < 0.22 + 0.48 * path, 1.6 + 1.8 * path + 1.1 * slow, np.where(own > 0.80, -1.0, 0))
    return whole(np.clip(base + glint, 1.2, 9.8))


# ---- the slope

def grass_steps(art):
    """The slope's still tone: long swells that fall to the left, gold on their sunny sides, russet in the hollows, plum
    toward our feet, with fine upright blades."""
    edge = shore_row(art)[None, :] * np.ones((N, 1))
    down = YY - edge
    z = 1.0 if art else 0.8
    lean = YY - 0.20 * (XX - 32)
    swell = vn(XX * 0.45 + 4 * z, lean, 6.5 * z, 31)
    drift = vn(XX + 1.5 * YY, 2.2 * YY, 13 * z, 32)
    blade = vn(XX + 0.3 * YY, YY * 0.6, 1.25, 33) - 0.5
    st = 5.1 + 2.4 * (swell - 0.5) + 2.2 * (drift - 0.5) + 1.1 * blade
    st = st - 0.9 * ease((YY - 50) / 14.0)
    return np.where(down == 0, 2.6, st), down >= 0


# what lies on the slope: s, m, l shade, middle and light of the thing itself
SAGE = [['..mml..', '.smmlll', 'ssmmsml', '.ssssm.'], ['.mll.', 'smmll', 'ssmsm'], ['.ml.', 'smml', '.ss.']]
ROCKS = [['..mll..', '.mmlll.', 'ssmmmll', 'ssssmm.'], ['.ll.', 'smml', 'sssm'], ['.ml', 'ssm']]
SAGES = {True: [(0, 1, 56), (1, 29, 57), (2, 60, 50), (2, 38, 45)],
         False: [(2, 60, 54), (2, 32, 61)]}
STONES = {True: [(0, 13, 57), (1, 20, 61), (2, 62, 41), (2, 1, 40)],
          False: [(1, 12, 61), (2, 1, 50)]}
# snow left in the hollows, ragged and thin: w lit, v its violet edge
SNOW = [['...www.', 'wwwwwwv', '.vvv...'], ['.www.', 'wwwvv']]
SNOWS = {True: [(0, 7, 60), (1, 1, 43), (0, 22, 60), (0, 58, 61)], False: [(0, 14, 61), (1, 59, 60)]}


def lay(im, rows, x0, y0, ink):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink and 0 <= x0 + i < N and 0 <= y0 + j < N:
                im[y0 + j, x0 + i] = arr(ink[ch])


def things(im, art):
    for k, x, y in SNOWS[art]:
        lay(im, SNOW[k], x, y, {'w': '#D8C0CC', 'v': '#9A80A8'})
    for k, x, y in STONES[art]:
        lay(im, ROCKS[k], x, y, {'s': ramp('ut_island_stone', 2), 'm': ramp('ut_island_stone', 4.6),
                                'l': ramp('ut_island_stone', 7.4)})
    for k, x, y in SAGES[art]:
        lay(im, SAGE[k], x, y, {'s': ramp('ut_island_sage', 1.4), 'm': ramp('ut_island_sage', 3.8),
                               'l': ramp('ut_island_sage', 6.4)})


# ---- the bison, all drawn facing left: o the sun's rim along the back, c the woolly cape, w its dark skirt, k head and
# beard, h horn, b the smoother hindquarters, d belly, l legs, t tail, j a calf's
# coat, n a far animal's horn
HIDE = {'o': '#BC6C3C', 'c': '#42211C', 'w': '#2C161C', 'k': '#1E0F1A', 'h': '#A88C80', 'b': '#573022', 'd': '#40221F',
        'l': '#2C1820', 't': '#341C20', 'j': '#562D1E', 'n': '#6E5650'}
BISON = {
    'big': {
        'up': ['.....oooo...........',
               '...ooccccoo.........',
               '..occccccccoo.......',
               '.kkcccccccccco......',
               'kkkkhcccccccccoooo..',
               'kkkhhkccccccccbbbbo.',
               'kkkhkkcccccccbbbbbbo',
               'kkkkkkkccccccbbbbbbt',
               '.kkkkkkwcccccbbbbbbt',
               '..kkkkwwwccccbbbbb.t',
               '..kkk.wwwwww..bbbb.t',
               '...kk..www.....bbb..',
               '...k...ll.l....bl.l.',
               '.......ll.l...ll..l.',
               '.......l..l...l...l.'],
        'half': ['.....oooo...........',
                 '...ooccccoo.........',
                 '..occccccccoo.......',
                 '..cccccccccccco.....',
                 '.kkcccccccccccoooo..',
                 '.kkkhcccccccccbbbbo.',
                 'kkkhhkcccccccbbbbbbo',
                 'kkkhkkkccccccbbbbbbt',
                 'kkkkkkkwcccccbbbbbbt',
                 'kkkkkkwwwccccbbbbb.t',
                 '.kkkkkwwwwww..bbbb.t',
                 '..kkkk.www.....bbb..',
                 '..kkk..ll.l....bl.l.',
                 '...k...ll.l...ll..l.',
                 '.......l..l...l...l.'],
        'down': ['.....oooo...........',
                 '...ooccccoo.........',
                 '..occccccccoo.......',
                 '..cccccccccccco.....',
                 '..ccccccccccccoooo..',
                 '..ccccccccccccbbbbo.',
                 '.kkkcccccccccbbbbbbo',
                 '.kkkkhcccccccbbbbbbt',
                 'kkkkhhkwcccccbbbbbbt',
                 'kkkkhkwwwccccbbbbb.t',
                 'kkkkkkwwwwww..bbbb.t',
                 'kkkkkk.www.....bbb..',
                 '.kkkkk.ll.l....bl.l.',
                 '.kkkk..ll.l...ll..l.',
                 '..kk...l..l...l...l.']},
    'mid': {
        'up': ['...ooo.........',
               '.oocccoo.......',
               '.kcccccco......',
               'kkkcccccco.....',
               'kkhkccccccoooo.',
               'khkkcccccbbbbbo',
               'kkkkwccccbbbbbt',
               '.kkkwwwccbbbb.t',
               '..kk.www..bbb..',
               '..k..l.l...l.l.',
               '.....l.l...l.l.'],
        'step': ['...ooo.........',
                 '.oocccoo.......',
                 '.kcccccco......',
                 'kkkcccccco.....',
                 'kkhkccccccoooo.',
                 'khkkcccccbbbbbo',
                 'kkkkwccccbbbbbt',
                 '.kkkwwwccbbbb.t',
                 '..kk.www..bbb..',
                 '..k.l..l..l.l..',
                 '....l..l..l..l.'],
        'down': ['...ooo.........',
                 '.oocccoo.......',
                 '.occccccco.....',
                 '.cccccccccoooo.',
                 '.kkccccccbbbbo.',
                 'kkkkcccccbbbbbo',
                 'kkhkkccccbbbbbt',
                 'khkkwwwccbbbb.t',
                 'kkkk.www..bbb..',
                 '.kkk.l.l...l.l.',
                 '.kk..l.l...l.l.'],
        'turn': ['..ooo...',
                 '.occco..',
                 'kkccccoo',
                 'kkkccccb',
                 'khkcccbb',
                 'kkkkccbb',
                 'kkkwwcbb',
                 '.kkwwbb.',
                 '.kk.w.b.',
                 '...l.l.l',
                 '...l.l.l']},
    'small': {
        'up': ['..ooo......',
               '.occcoo....',
               'kkccccco...',
               'knkccccooo.',
               'kkkkcccbbbo',
               '.kkwwccbbbt',
               '.k.ww...b.t',
               '...l.l..l.l',
               '...l.l..l.l'],
        'down': ['..ooo......',
                 '.occcoo....',
                 '.ccccccooo.',
                 'kkcccccbbbo',
                 'knkkcccbbbt',
                 'kkkwwccbb.t',
                 'kk.ww...b..',
                 '.k.l.l..l.l',
                 '...l.l..l.l']},
    'far': {
        'up': ['..oo.....',
               '.occoo...',
               'kkccccoo.',
               'knkcccbbo',
               'kkwwcbbbt',
               '.k.w..b..',
               '...l.l.l.'],
        'down': ['..oo.....',
                 '.occoo...',
                 '.ccccooo.',
                 'kkcccbbbo',
                 'knkwcbbbt',
                 'kk.w..b..',
                 '...l.l.l.']},
    'calf': {
        'up': ['...oo....',
               '..jjjoo..',
               'kkjjjjjo.',
               'kkkjjjjjt',
               '.kkjjjjjt',
               '..djjdjj.',
               '..ll..ll.',
               '..l...l..'],
        'trot': ['...oo....',
                 '..jjjoo..',
                 'kkjjjjjo.',
                 'kkkjjjjjt',
                 '.kkjjjjjt',
                 '..djjdjj.',
                 '..l.ll.l.',
                 '.l..l...l'],
        'turn': ['..oo.',
                 '.jjjo',
                 'kkjjj',
                 'kkkjj',
                 '.kkjj',
                 '.djd.',
                 '.l.l.',
                 '.l.l.']}}


def bison(im, size, pose, x, foot, right=False, tail=False):
    """One bison: its left column, the row of its hooves, which way it faces, and whether its tail is off its side."""
    rows = BISON[size][pose]
    wide = len(rows[0])
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 't' and tail and j > 7:                    # the tail swings out behind
                continue
            if ch not in HIDE:
                continue
            xx, yy = x + (wide - 1 - i if right else i), foot - len(rows) + 1 + j
            if 0 <= xx < N and 0 <= yy < N:
                im[yy, xx] = arr(HIDE[ch])


def shadow(im, on, x0, x1, foot, long):
    """The long low shadow on the grass, falling to the left and a little toward us."""
    for x in range(x0 - long, x1):
        back = max(0, x0 - x) / long
        for y in (foot, foot + 1):
            yy = y + (1 if back > 0.55 else 0)
            if 0 <= x < N and yy < N and on[yy, x] and not (y == foot + 1 and (back > 0.75 or x > x1 - 3)):
                im[yy, x] = im[yy, x] * np.array([0.60, 0.56, 0.74])


# ---- the story, in poses

BIG = {True: (39, 60), False: (38, 62)}
WALK = {True: (10, 50), False: (10, 58)}                          # the walking cow at rest: her left column, hooves
CALF = {True: (0, 52), False: (0, 60)}
OTHERS = {True: [('small', 'up', 51, 43, False), ('small', 'down', 33, 41, True), ('far', 'up', 5, 40, False)],
          False: [('small', 'up', 53, 50, False), ('far', 'up', 31, 48, True)]}


def walker(p):
    """The cow: (pose, pixels from her rest, facing right)."""
    if p < 4:
        return 'up', 0, True
    if p < 10:
        return ('step' if p % 2 == 0 else 'up'), p - 3, True
    if p < 12:
        return 'up', 6, True
    if p < 20:
        return 'down', 6, True
    if p < 21:
        return 'up', 6, True
    if p < 22:
        return 'turn', 9, False
    if p < 28:
        return ('step' if p % 2 == 0 else 'up'), 6 - (p - 21), False
    if p < 30:
        return 'up', 0, False
    if p < 31:
        return 'turn', 3, True
    return 'up', 0, True


def calf(p):
    if p < 9:
        return 'up', 0, True
    if p < 12:
        return ('trot' if p % 2 else 'up'), 2 * (p - 8), True
    if p < 22:
        return 'up', 6, True
    if p < 23:
        return 'turn', 8, False
    if p < 26:
        return ('trot' if p % 2 == 0 else 'up'), 6 - 2 * (p - 22), False
    if p < 28:
        return 'up', 0, False
    if p < 29:
        return 'turn', 2, True
    return 'up', 0, True


def head(p):
    return 'half' if p in (7, 20) else 'up' if 7 < p < 20 else 'down'


PUFF = [(0, 0, 1.0), (-1, 0, 0.9), (-1, -1, 0.8), (-2, -1, 0.7), (0, -1, 0.6), (-2, 0, 0.6), (-3, -1, 0.45), (-2, -2, 0.4),
        (-1, 1, 0.4), (-3, 0, 0.35), (-1, -2, 0.35)]


def breath(im, x, y, age):
    """A soft cloud of breath that drifts off to the left, rises and thins."""
    if not 0 <= age < 5:
        return
    a = (0.5, 0.75, 0.62, 0.42, 0.2)[age]
    for dx, dy, s in PUFF[:(3, 8, 11, 11, 11)[age]]:
        xx, yy = x - age + dx, y - age // 2 + dy
        if 0 <= xx < N and 0 <= yy < N:
            im[yy, xx] += (arr('#F6E8F0') - im[yy, xx]) * a * s


_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        grass, on = grass_steps(art)
        _STILL[art] = dict(sky=im, lit=range_steps(art), grass=grass, on=on)
    return _STILL[art]


def frame_at(p, art):
    L = still(art)
    im = L['sky'].copy()
    glow = 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)
    warm = glow * (np.ones((N, N)) if art else np.clip((YY - 27) / 4, 0, 1))     # still beside the clock and the date
    peak = ~np.isnan(L['lit'])
    im[peak] = colours('ut_island_snow', mountain_tone(L['lit'], warm))[peak]
    top = WATER[art]
    for x in range(N):                                          # the far shore: low dark hills at the mountains' foot
        h = 1 + int(vn(x, 0, 5.0, 41) > 0.45) + int(vn(x, 0, 9.0, 42) > 0.72)
        for j in range(h):
            im[top - 1 - j, x] = arr(ramp('ut_island_snow', 0.8 if j == 0 else 1.4))
    wet = (YY >= top) & ~L['on']
    im[wet] = colours('ut_island_lake', lake_steps(art, p))[wet]
    # one long wave of wind crosses the slope once a loop, from the right
    u = ((XX + 0.5 * YY) / 96.0 + p / BEATS) % 1.0
    wind = np.where(u < 0.45, 0.5 - 0.5 * np.cos(2 * math.pi * u / 0.45), 0)
    lean = np.roll(L['grass'], -1, axis=1)
    g = L['grass'] * (1 - 0.6 * wind) + lean * 0.6 * wind + 0.9 * wind
    im[L['on']] = colours('ut_island_grass', whole(g, 2))[L['on']]
    things(im, art)

    on = L['on']
    bx, bf = BIG[art]
    wx, wf = WALK[art]
    cx, cf = CALF[art]
    pose, dx, right = walker(p)
    cp, cdx, cr = calf(p)
    for size, how, x, foot, r in OTHERS[art]:
        shadow(im, on, x + 2, x + len(BISON[size][how][0]) - 1, foot, 4)
        bison(im, size, how, x, foot, r)
    shadow(im, on, wx + dx + 2, wx + dx + len(BISON['mid'][pose][0]) - 2, wf, 5)
    bison(im, 'mid', pose, wx + dx, wf, right)
    shadow(im, on, cx + cdx + 1, cx + cdx + len(BISON['calf'][cp][0]) - 2, cf, 3)
    bison(im, 'calf', cp, cx + cdx, cf, cr)
    shadow(im, on, bx + 4, bx + 17, bf, 9)
    flick = p in (23, 24, 27, 28)
    bison(im, 'big', head(p), bx, bf, tail=flick)
    if flick:
        for dx, dy in ((20, 8), (21, 9), (22, 9), (22, 10)):
            im[bf - 14 + dy, bx + dx] = arr(HIDE['t'])
    for start in (9, 15):
        breath(im, bx - 1, bf - 6, p - start)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'herd')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'late afternoon': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
