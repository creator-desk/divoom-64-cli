"""zion-narrows: The Narrows, where the Virgin River fills the floor of Zion's canyon from wall to wall.

The picture. Late winter, from the middle of the river. Two walls of unlike colour stand over it and lean together far
overhead. The near one, on the left, is in deep shade, violet and plum, with old snow along a ledge and ferns hanging
from a wet seam. The other, on the right, has no sun on it either but glows orange, lit by light that bounces down
between the walls. The canyon is built of overlapping curtains of rock, each turning behind the last: the shaded wall, a
rust-red one behind it, two orange ones on the right, and at the far bend a wall the sun itself reaches, cut by a
slanting edge of shadow, the brightest place in the picture. A crooked strip of blue sky shows between the rims. Every
wall is smooth and fluted, crossed by a few broken ledges with dark varnish running down from them, and undercut at the
water. The river is clear green-turquoise over round stones, with the lit wall lying on it in broken orange dashes, and
it breaks white round a boulder. Two hikers with packs wade thigh-deep, under 9 px tall: a yellow jacket and a pole in
front, a pale blue jacket behind.

Something alive. The hikers wade a few steps toward the light, stop and tip their heads back to look up at the walls,
turn, wade back and turn again to where they began. The sunlight on the bend swells and eases once a loop. Ripples run
toward us with the current, light off the water plays along the undercut, and drops fall one after another from the
ferns and leave small rings.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses.

The face. The shaded wall leans out over the river and fills the top, calm and dark behind the clock and date; the
glowing wall runs the panel's full height at the right and the bend opens under the overhang. Nothing there moves. The art
version stands back from the wall and shows the whole height, up to the sky.

How a wall is drawn. A curtain is its free edge and its foot. Inside it a smooth relief (relief()) is lit from the
glowing bend, a ledge adds a lit lip, a dark seam and the stains below it, and tones are rounded to whole ramp steps.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'zion-narrows'
FRAMES, SPEED = 48, 200
META = {"title": "The Narrows", "category": "nature",
        "description": "Two hikers wade the Virgin River through the Narrows of Zion, tiny between a wall in deep "
                       "shade and a wall glowing orange with bounced sunlight. #utah #zion #pixelart"}
TEXT = ('#FFFAF0', '#FFD884')

pk.register_ramps({
    'ut_sky': pk.make_ramp(['#0A1C5C', '#10348A', '#1C54B4', '#3C84D8', '#80B8F0', '#CCE4FA']),
    'ut_rock': pk.make_ramp(['#34183E', '#642444', '#9C3438', '#D0502C', '#F0782C', '#FFA848', '#FFDC90']),
    'ut_snow': pk.make_ramp(['#363C80', '#5A68B4', '#8698D8', '#BCC4EC', '#F0DEE4', '#FFF2E0', '#FFFCF2']),
    'ut_juniper': pk.make_ramp(['#0A1E2C', '#14363A', '#235040', '#447048', '#7E9A54', '#C0C878']),
    'ut_water': pk.make_ramp(['#0A2C3C', '#10504C', '#1E7860', '#4CA47C', '#98D0A0', '#E4F4C8']),
    # this design's own: the wall in deep shade, violet through plum to a warm brown where light bounces on it
    'ut_narrows_shade': pk.make_ramp(['#1A1238', '#2E1E50', '#4A2E62', '#70425E', '#A05A50', '#D88650']),
    # the stream: ut_water a little bluer, so that it never reads as grass
    'ut_narrows_stream': pk.make_ramp(['#0A2A46', '#0C4C60', '#16787C', '#44A698', '#98D6BC', '#ECFAE4']),
    # the lit wall lying on the water: rust over bottle green to honey
    'ut_narrows_shine': pk.make_ramp(['#123E50', '#5A4A4C', '#B05C34', '#F08C3C', '#FFC468', '#FFF0B8']),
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
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def along(pts, v):
    return np.interp(v, [p[0] for p in pts], [p[1] for p in pts])

# Each curtain, far to near: name, side it hangs from, its free edge as (row, column), its foot as (column, row),
# its ramp, its middle step, how strongly its hollows show.
CURTAINS = {
    'art': [
        ('far', 'R', [(0, 45), (2, 44), (3, 42), (6, 41), (7, 39), (9, 38), (11, 34), (12, 20), (64, 18)],
         [(0, 41), (26, 41), (38, 43), (64, 43)], 'ut_rock', 7.0, 0.8),
        ('R2', 'R', [(0, 46), (3, 44), (7, 46), (10, 45), (13, 41), (18, 40), (21, 41), (23, 45), (30, 46), (32, 44),
                     (36, 45), (38, 47), (44, 47)], [(40, 42), (64, 45)], 'ut_rock', 5.2, 1.2),
        ('L2', 'L', [(0, 37), (4, 38), (7, 35), (10, 35), (12, 31), (18, 30), (21, 32), (27, 31), (29, 27), (34, 26),
                     (36, 23), (44, 23)], [(0, 46), (30, 43)], 'ut_rock', 3.0, 1.2),
        ('R1', 'R', [(0, 54), (5, 51), (10, 52), (14, 56), (22, 55), (27, 51), (33, 51), (36, 54), (43, 55), (46, 58),
                     (64, 58)], [(50, 47), (64, 51)], 'ut_rock', 4.8, 1.4),
        ('L1', 'L', [(0, 29), (3, 31), (9, 29), (12, 25), (18, 24), (21, 19), (28, 18), (31, 20), (36, 17), (41, 12),
                     (46, 11), (64, 11)], [(0, 55), (16, 49)], 'ut_narrows_shade', 3.6, 1.3)],
    'face': [
        ('far', 'R', [(0, 27), (64, 18)], [(0, 46), (32, 46), (44, 48), (64, 48)], 'ut_rock', 7.0, 0.8),
        ('R2', 'R', [(0, 49), (20, 50), (28, 46), (33, 49), (36, 49), (38, 47), (42, 50), (64, 50)],
         [(40, 47), (64, 49)], 'ut_rock', 5.4, 1.0),
        ('L2', 'L', [(0, 50), (28, 44), (31, 37), (35, 36), (38, 31), (43, 31), (46, 29), (64, 29)],
         [(0, 51), (34, 47)], 'ut_rock', 3.2, 1.0),
        ('R1', 'R', [(0, 58), (9, 60), (18, 57), (27, 59), (34, 57), (44, 58), (47, 61), (64, 61)],
         [(50, 51), (64, 53)], 'ut_rock', 4.8, 1.2),
        ('L1', 'L', [(0, 56), (6, 57), (13, 55), (20, 56), (25, 53), (28, 46), (30, 38), (32, 29), (36, 23), (42, 19),
                     (47, 14), (52, 14), (64, 14)],
         [(0, 58), (18, 53)], 'ut_narrows_shade', 3.75, 0.6)],
}
GLOW = {'art': (35, 33), 'face': (41, 40)}
# Ledges, by curtain: a line of (column, row) whose lip catches the light, with varnish running down from under it.
LEDGES = {
    'art': {'R1': [[(51, 29), (56, 27), (60, 27), (64, 24)], [(52, 9), (57, 11), (64, 10)]],
            'R2': [[(40, 20), (44, 21), (48, 19), (55, 20)]],
            'L2': [[(18, 31), (22, 30), (27, 31)]],
            'far': [[(28, 23), (33, 22), (37, 24)], [(34, 33), (38, 32), (44, 34)]],
            'L1': [[(0, 18), (6, 17), (12, 20), (19, 20)], [(5, 36), (11, 35), (16, 37)]]},
    'face': {'R1': [[(58, 19), (64, 17)], [(57, 35), (64, 33)]],
             'R2': [[(50, 12), (54, 13), (59, 11)], [(48, 37), (53, 36), (58, 38)]],
             'L2': [[(26, 41), (31, 40)]],
             'far': [[(40, 40), (44, 39), (48, 41)]],
             'L1': [[(0, 38), (7, 37), (13, 39), (19, 38)]]},
}


def key(art):
    return 'art' if art else 'face'


def relief(x, y, seed, z=1.0):
    """A water-carved wall's hollows: broad upright flutes that wander, and scoops that cut across them."""
    w = x + 4.0 * (vn(x * 0.3, y, 12 * z, seed + 1) - 0.5) + 0.12 * y
    return (3.6 * vn(w, y * 0.24, 6.5 * z, seed) + 4.2 * vn(x + 0.5 * y, y * 0.8 - 0.3 * x, 9.0 * z, seed + 2))


BODY = {'far': 2.6, 'R2': 1.5, 'L2': 1.8, 'R1': 1.4, 'L1': 0.9}              # how much the glow lifts each wall near it
FOOT = {'far': (1, 1.6), 'R2': (2, 2.2), 'L2': (3, 1.6), 'R1': (4, 2.6), 'L1': (4, 1.6)}     # undercut: rows, how dark


def wall(which, i, c):
    """One curtain: {on, step}."""
    name, side, edge, foot, _, mid, flute = c
    sign = 1 if side == 'R' else -1
    inn = (XX + 0.5 - along(edge, YY)) * sign
    down = np.round(along(foot, XX)) - YY
    on = (inn >= 0) & (down > 0)
    z = 1.0 if which == 'art' else 0.72
    seed = 10 * i + 11
    dx = relief(XX + 0.6, YY, seed, z) - relief(XX - 0.6, YY, seed, z)
    dy = relief(XX, YY + 0.6, seed, z) - relief(XX, YY - 0.6, seed, z)
    gx, gy = GLOW[which]
    s = mid + flute * np.clip(1.3 * dx * np.sign(gx - XX) - 1.3 * dy, -1.8, 1.8)
    d = np.hypot(XX - gx, (YY - gy) * 0.62)
    s += BODY[name] * (1 - np.clip(d / (24 * z), 0, 2))
    if name == 'far':                                           # the sun comes in on a slant and lights the near part
        sun = (YY - gy) + 0.9 * (XX - gx) + 3.0 * (vn(XX, YY, 4, 5) - 0.5)
        line = -9.0 if which == 'art' else -8.0
        s = np.where(sun > line, 8.9, 6.6) + 0.5 * (vn(XX, YY, 5 * z, 7) > 0.55)
        stain = vn(XX + 0.10 * YY, 0.05 * YY, 2.3, 9)           # long rusty stains, broad and few
        s += np.where(stain > 0.72, -1.2, 0)
        s += np.where((sun > line + 5) & (stain < 0.5) & (YY > gy - 6 * z), 0.8, 0)       # its heart, low on the wall
    for n, led in enumerate(LEDGES[which].get(name, [])):
        a, b = led[0][0], led[-1][0]
        r = np.round(along(led, XX) + 0.8 * (vn(XX, 0 * XX, 4.5, seed + n) - 0.5))
        under = YY - r
        here = (XX >= a) & (XX <= b)
        s = np.where(here & (under == -1), s + 1.1, s)
        s = np.where(here & (under == 0), s - 2.3, s)
        run = (3 + 13 * vn(XX, 0 * XX, 1.6, seed + 40 + n) ** 1.6) * z
        streak = vn(XX, 0 * XX, 2.0, seed + 60 + n) > 0.52
        s = np.where(here & streak & (under > 0) & (under < run), s - (1.5 if name != 'L1' else 0.8), s)
    if side == 'R' and name != 'far':                           # the free edge turns away from us
        s = np.where(inn < 1.2, s - 1.9, np.where(inn < 2.4, s - 0.8, s))
    if name == 'L2':
        s = np.where(inn < 1.2, np.maximum(s + 1.6, 5.0), s)
    if name == 'L1':
        near = np.clip(1 - np.hypot(XX - gx, YY - gy) / (26 * z), 0, 1)        # the glow creeps round its edge
        s = np.where(inn < 1.0, s + 1.6 + 2.0 * near, np.where(inn < 3.2, s + 2.2 * near, s))
    rows, dark = FOOT[name]
    s = np.where(down <= rows, s - dark, s)
    return on, s


def floor_row(which):
    """The first row of water in each column."""
    feet = np.zeros(N)
    for name, side, edge, foot, *_ in CURTAINS[which]:
        r = np.round(along(foot, np.arange(N)))
        for x in range(N):
            if (x + 0.5 - along(edge, r[x] - 1)) * (1 if side == 'R' else -1) >= 0:
                feet[x] = max(feet[x], r[x])
    return feet


_STILL = {}


def still(art):
    which = key(art)
    if which not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(ramp('ut_sky', 3.4 + 0.14 * y))
        whose = np.full((N, N), -1)
        step = np.zeros((N, N))
        for i, c in enumerate(CURTAINS[which]):
            on, s = wall(which, i, c)
            whose[on] = i
            step[on] = s[on]
        _STILL[which] = dict(im=im, whose=whose, step=step, water=floor_row(which))
        led = LEDGES[which]['L1'][0]
        _STILL[which]['lip'] = np.round(along(led, XX[0]) + 0.8 * (vn(XX[0], 0 * XX[0], 4.5, 51) - 0.5))
        _STILL[which]['stream'] = stream(which, _STILL[which])
    return _STILL[which]


def stream(which, L):
    """The river's still part: how warm each place is with the lit wall's reflection, its depth of tone, and the
    phase of the ripples that run over it with the current."""
    top = L['water'][None, :]
    on = YY >= top
    d = YY - min(L['water']) + 1.0
    row = YY.astype(int)
    long = 2.2 + 0.28 * d                                       # dashes: longer toward us
    off = _hash(row, 0 * XX, 81) * 9
    v = vn(XX / long + off, row * 5.31, 1.0, 82)
    v2 = vn(XX / long + off * 1.7, row * 3.77, 1.0, 83)
    # the wall above, mirrored, slid a little from row to row
    j = YY - top
    sx = np.clip(np.round(XX + 2.4 * (_hash(row // 2, 0 * XX, 84) - 0.5)), 0, N - 1).astype(int)
    t = np.round(top - 2 - 0.9 * j)
    sy = np.clip(t[row, sx], 0, N - 1).astype(int)
    who, st = L['whose'][sy, sx], L['step'][sy, sx]
    names = [c[0] for c in CURTAINS[which]]
    lit = np.where(np.isin(who, [names.index('far'), names.index('R2')]), np.clip((st - 5.6) / 3.0, 0, 1), 0)
    lit *= np.clip(1.15 - j / 17, 0, 1)
    shade = np.isin(who, [names.index('L1'), names.index('L2')])
    soft = np.stack([np.roll(shade.astype(float), i, axis=1) for i in range(-5, 6)]).mean(axis=0) + 0.5 * (v - 0.5)
    tone = 4.4 - 1.8 * np.clip(soft, 0, 1) + 0.05 * d + np.where(v2 > 0.66, 0.9, np.where(v2 < 0.3, -0.8, 0))
    warm = on & (lit > 0.3) & (v > 0.36 + 0.012 * d)
    (lead, base), _ = START[which]
    warm &= (XX >= lead + 9) | (YY < base - 8)                  # plain cool water behind the hikers
    side = np.roll(warm, 1, axis=1) & np.roll(warm, -1, axis=1)                 # only dashes of three pixels or more
    warm = warm & (side | np.roll(side, 1, axis=1) | np.roll(side, -1, axis=1))
    return dict(on=on, tone=tone, warm=warm, lit=lit, ph=0.31 * row + 1.2 * v, v=v, shade=shade)


def water(im, which, L, p):
    w = L['stream']
    cr = np.cos(2 * math.pi * (w['ph'] - 2 * p / BEATS))
    add = np.where(cr > 0.72, 1.7, np.where(cr < -0.8, -0.8, 0))
    cool = colours('ut_narrows_stream', np.clip(w['tone'] + add, 0, 9))
    gold = colours('ut_narrows_shine', whole(3.2 + 4.2 * w['lit'] + 0.8 * add))
    im[w['on']] = np.where(w['warm'][..., None], gold, cool)[w['on']]


# ---- what stands in the river and on the walls

# boulders, by their bottom left corner: s snow, l m lit and middle, d k the shaded side and its foot
BOULDER = ['...sss.....',
           '..ssSlmm...',
           '.lllmmmdd..',
           '.llmmmddkd.',
           'llmmmmddkkd',
           '.mmdddkkkk.']
STONE = ['.lm..',
         'llmd.',
         'mmddk']
ROCKS = {'art': [(BOULDER, 47, 54), (STONE, 37, 45)], 'face': [(BOULDER, 50, 58), (STONE, 46, 50)]}
COBBLES = {'art': [(2, 60), (7, 62), (12, 60), (17, 62), (53, 61), (58, 59), (48, 62), (61, 62), (23, 61)],
           'face': [(3, 62), (9, 61), (15, 62), (56, 62), (61, 61)]}
# snow that never melts down here: along the shaded wall's ledge, (first column, how deep in each column)
SNOW = {'art': (0, [2, 2, 2, 2, 2, 2, 2, 1, 1, 1]), 'face': (0, [2, 2, 2, 2, 1, 1])}
# small plants: a shrub at the far wall's foot, ferns that hang from a wet ledge (g dark, G mid, l lit)
SHRUB = ['..lG..',
         '.lGGg.',
         'GlGgGG',
         '.GgGg.',
         '..g...']
FERN = ['GlGG.lG',
        'gGgGGg.',
        'g.g.Gg.',
        '..g..g.',
        '.....g.']
PLANTS = {'art': [(SHRUB, 39, 38), (FERN, 12, 21), (FERN[:3], 57, 28)], 'face': [(SHRUB, 43, 43), (FERN[:4], 5, 39)]}


def boulders(im, which):
    ink = {'s': ramp('ut_snow', 7.0), 'S': ramp('ut_snow', 4.6), 'l': '#B4695C', 'm': '#7E4660',
           'd': '#54305A', 'k': '#30204A'}
    for rows, x0, base in ROCKS[which]:
        stamp(im, rows, ink, x0, base - len(rows))


def foam(im, which, p):
    """White water where the stream parts round the boulder: two broken tongues that lengthen and shorten in turn."""
    _, x0, base = ROCKS[which][0]
    for i, (dx, dy, n) in enumerate(((-2, -1, 3), (-3, 0, 5), (1, 0, 4), (6, 0, 4), (9, -1, 3), (-2, 1, 4), (4, 1, 3),
                                     (9, 0, 3), (-4, 2, 3), (1, 2, 4))):
        grow = 0.5 + 0.5 * math.cos(2 * math.pi * (2 * p / BEATS + 0.23 * i))
        for j in range(n - (1 if grow < 0.4 else 0)):
            x, y = x0 + dx + j, base + dy
            if 0 <= x < N and y < N:
                im[y, x] = arr(ramp('ut_narrows_stream', (9.6 if dy < 1 else 8.2) - (1.2 if j in (0, n - 1) else 0)))


def cobbles(im, which):
    """Round stones on the bed, seen through the shallow water nearest to us."""
    for x0, y0 in COBBLES[which]:
        for dx, dy, c, a in ((0, 0, '#B08C74', 0.5), (1, 0, '#C09A7C', 0.55), (2, 0, '#8A6C6C', 0.5),
                             (-1, 1, '#6A5664', 0.5), (0, 1, '#8A6C6C', 0.5), (1, 1, '#6A5664', 0.55),
                             (2, 1, '#3C3450', 0.6), (3, 1, '#2C2A48', 0.5)):
            x, y = x0 + dx, y0 + dy
            if 0 <= x < N and y < N:
                im[y, x] += (arr(c) - im[y, x]) * a


def snow(im, which, L):
    x0, deep = SNOW[which]
    for i, d in enumerate(deep):
        row = int(L['lip'][x0 + i])
        for j in range(d):
            im[row - d + j, x0 + i] = arr(ramp('ut_snow', 6.0 if j == 0 and d > 1 else 4.0))


def stamp(im, rows, ink, x0, y0):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink and 0 <= x0 + i < N and 0 <= y0 + j < N:
                im[y0 + j, x0 + i] = arr(ink[ch])


def plants(im, which):
    ink = {'g': ramp('ut_juniper', 3.0), 'G': ramp('ut_juniper', 5.4), 'l': ramp('ut_juniper', 8.0)}
    for rows, x0, y0 in PLANTS[which]:
        stamp(im, rows, ink, x0, y0)


# The hikers, facing right: h hair, f the side of a face or a hand, j J the jacket lit and in shade, p P the pack,
# t trousers, s the pole. Two strides and a look up at the walls.
HIKER = {'lead': {'a': ['..hh....',
                        '..hf....',
                        '.pjj....',
                        'pPjjj.s.',
                        'pPjjjfs.',
                        '.pJjj.s.',
                        '..tt..s.',
                        '..tt...s'],
                  'b': ['..hh....',
                        '..hf....',
                        '.pjj....',
                        'pPjjj.s.',
                        'pPjjjfs.',
                        '.pJjj.s.',
                        '..tt.s..',
                        '.t.t.s..'],
                  'up': ['..hf....',
                         '.hhh....',
                         '.pjj....',
                         'pPjjj.s.',
                         'pPjjjfs.',
                         '.pJjj.s.',
                         '..tt..s.',
                         '..tt...s']},
         'second': {'a': ['..hh..',
                          '..hf..',
                          '.pjj..',
                          'pPjjj.',
                          'pPJjf.',
                          '..tt..',
                          '..tt..'],
                    'b': ['..hh..',
                          '..hf..',
                          '.pjj..',
                          'pPjjj.',
                          'pPJjf.',
                          '..tt..',
                          '.t.t..'],
                    'up': ['..hf..',
                           '.hhh..',
                           '.pjj..',
                           'pPjjj.',
                           'pPJjf.',
                           '..tt..',
                           '..tt..']}}
COATS = {'lead': {'j': '#FFD43A', 'J': '#E09A28', 'p': '#7A2E4C', 'P': '#B8425A', 'h': '#3A2038', 'f': '#F0B088',
                  't': '#2C2850', 's': '#D8C8A8'},
         'second': {'j': '#A8B4F0', 'J': '#7480C8', 'p': '#4A2850', 'P': '#7A4468', 'h': '#5A3030', 'f': '#E0A080',
                    't': '#2C2850'}}
# the left column and the water's row of each: the one in front, the one behind
START = {'art': ((25, 53), (16, 54)), 'face': ((28, 57), (19, 58))}
# the poses in which they set out, look up, turn, wade back and turn again
OUT, UP, TURN, BACK, ROUND = 3, 12, 18, 20, 30
STEPS = 5


def wading(p, late):
    """One hiker's place and pose at pose p: (columns from the start, act, facing right)."""
    u = p - late
    if u < OUT:
        return 0, 'a', True
    if u < UP:
        n = min(STEPS, (u - OUT) // 2 + 1)
        return n, 'ab'[n % 2] if n < STEPS else 'a', True
    if u < TURN:
        return STEPS, 'up' if u < TURN - 1 else 'a', True
    if u < BACK:
        return STEPS, 'a', False
    n = min(STEPS, (u - BACK) // 2 + 1)
    return STEPS - n, 'ab'[n % 2] if n < STEPS else 'a', u >= ROUND


def hikers(im, which, p):
    for late, name in ((1, 'second'), (0, 'lead')):
        x0, base = START[which][1 if name == 'second' else 0]
        dx, act, right = wading(p, late)
        rows = HIKER[name][act]
        if not right:
            rows = [row[:5][::-1].rjust(5) if name == 'second' else row[::-1] for row in rows]
        x = x0 + dx - (0 if right else (3 if name == 'lead' else 0))
        body = x + (0 if right else (3 if name == 'lead' else 0))
        ink = COATS[name]
        h = len(rows)
        for j, st in ((0, 0.75), (1, 0.6), (2, 0.5), (3, 0.3)):                 # the reflection, short and broken
            row = rows[h - 3 - j]
            for i, ch in enumerate(row):
                xx, yy = x + i + (j % 2), base + 1 + j
                if ch in ink and ch != 's' and yy < N and xx < N:
                    im[yy, xx] += (arr(ink[ch]) * 0.8 - im[yy, xx]) * st
        stamp(im, rows, ink, x, base - h)
        for i, st in ((0, 7.6), (1, 9.0), (4, 9.0), (5, 7.6)):                  # the water parts round the legs
            im[base, body + i] = arr(ramp('ut_narrows_stream', st))


DRIP = {'art': (15, 26, 50), 'face': (8, 43, 55)}             # column, first row, the water's row


def drips(im, which, p):
    """Drops that let go from the ferns one after another, fall faster and faster, and leave a small ring."""
    x, y0, y1 = DRIP[which]
    for go in (2, 13, 24):
        u = (p - go) % BEATS
        y = y0 + int(round(0.8 * u + 0.42 * u * u))
        if y < y1:
            im[y, x] = arr(ramp('ut_snow', 6.4))
            if u > 2:
                im[y - 1, x] = arr(ramp('ut_snow', 3.4))
        else:
            v = u - next(i for i in range(40) if y0 + int(round(0.8 * i + 0.42 * i * i)) >= y1)
            if v < 3:
                for dx in (-1 - v, 1 + v):
                    if 0 <= x + dx < N:
                        im[y1 + 1, x + dx] = arr(ramp('ut_narrows_stream', 8.0 - v))


def swell(p):
    """How far the sunlight on the bend has grown at pose p, 0..1: once a loop."""
    u = (p - 5) / 24.0
    return 0.5 - 0.5 * math.cos(2 * math.pi * u) if 0 < u < 1 else 0.0


GAIN = {'far': 0.9, 'R2': 0.9, 'L2': 0.8, 'R1': 0.4, 'L1': 0.0}


def frame_at(p, art):
    which = key(art)
    L = still(art)
    im = L['im'].copy()
    gx, gy = GLOW[which]
    near = np.clip(1.25 - np.hypot(XX - gx, YY - gy) / 30, 0, 1)
    if not art:                                                 # still beside the clock and date
        near = near * np.clip((YY - 27) / 5, 0, 1)
    run = np.cos(2 * math.pi * (0.07 * XX + 0.22 * YY + 0.7 * vn(XX, YY, 7, 91) - p / BEATS))
    for i, c in enumerate(CURTAINS[which]):
        m = L['whose'] == i
        st = whole(np.clip(L['step'], 0.5, 9.6)) + whole(GAIN[c[0]] * swell(p) * near, 4)
        if c[0] in ('L1', 'L2', 'R1'):                          # light thrown up off the ripples plays on the undercut
            low = (L['water'][None, :] - YY <= FOOT[c[0]][0] + 1) & (YY >= 28)
            st = st + np.where(low, np.where(run > 0.75, 1.6, np.where(run > 0.45, 0.8, 0)), 0)
        im[m] = colours(c[4], st)[m]
    snow(im, which, L)
    water(im, which, L, p)
    cobbles(im, which)
    boulders(im, which)
    foam(im, which, p)
    plants(im, which)
    drips(im, which, p)
    hikers(im, which, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'river')


if __name__ == '__main__':
    wall_tone = {'the wall in shade, its lightest step behind the text': [(0, ramp('ut_narrows_shade', 4)),
                                                                          (63, ramp('ut_narrows_shade', 4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=wall_tone)
    pk.finish(problems, code)
