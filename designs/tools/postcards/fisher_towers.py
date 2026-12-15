"""fisher-towers: the Fisher Towers at sunset, in the Utah series.

The picture. A family of colossal fins of dark red mudstone stands on one broad foot above the Colorado River, the last
sun raking across them from the left. The tallest narrows by ragged steps to a thin summit, with a broken shoulder and a
pinnacle on its shaded side; a lower, blocky fin with a split top and a third, farther one stand beside it, each with a
cap of its own. Muddy flutes run down every face like melted wax, branching as they widen, and broken beds of harder,
paler rock cross them at heights of their own. Where a face looks at the sun it burns rust and orange, and where it
turns away it is maroon. Below are ledges, skirts of red talus with a little snow in their shade, and the river, deep
jade with the towers' red broken in it, bending past bare cottonwoods. The sky is violet-blue overhead and rose to gold
along the far mesas.

Something alive. One climber in a turquoise jacket stands on the highest summit against plain sky, six pixels tall. They
pull in their rope hand over hand, raise one arm for a moment and lower it. Meanwhile the shadow of the far rim climbs
the towers from the foot, until only the tops still burn, and then eases back; the gleam slides along the river; a raven
crosses far off.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the towers in full light, the climber standing.

The face. The towers are drawn again: the tallest rises in the right-hand column, clear of the clock, with the climber
on top of it, and the others step down to the left below row 28. The art version brings them closer.

The ut_sky .. ut_far ramps are the series' own, from its opener (delicate_arch_snow.py); ut_tower_* are this design's.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fisher-towers'
FRAMES, SPEED = 48, 200
META = {"title": "Fisher Towers", "category": "nature",
        "description": "A tiny climber stands on the highest of Utah's Fisher Towers as the last sun burns on the red "
                       "rock and the Colorado River runs green below. #utah #climbing #pixelart"}
# the series' pair: a warm white clock and a honey-gold date
TEXT = ('#FFFAF0', '#FFD884')

pk.register_ramps({
    # the series' ramps
    'ut_sky': pk.make_ramp(['#0A1C5C', '#10348A', '#1C54B4', '#3C84D8', '#80B8F0', '#CCE4FA']),
    'ut_dawn': pk.make_ramp(['#1E1650', '#42257A', '#843C8C', '#D05C84', '#F8906C', '#FFC874', '#FFEDB4']),
    'ut_rock': pk.make_ramp(['#34183E', '#642444', '#9C3438', '#D0502C', '#F0782C', '#FFA848', '#FFDC90']),
    'ut_snow': pk.make_ramp(['#363C80', '#5A68B4', '#8698D8', '#BCC4EC', '#F0DEE4', '#FFF2E0', '#FFFCF2']),
    'ut_water': pk.make_ramp(['#0A2C3C', '#10504C', '#1E7860', '#4CA47C', '#98D0A0', '#E4F4C8']),
    'ut_far': pk.make_ramp(['#2A2C6C', '#444A94', '#6A70B4', '#9498CC', '#BCBCE0', '#E4DCEE']),
    # the towers' mudstone: plum and maroon in shade (0-3), dark rust, rust red, a burning orange edge (8-10)
    'ut_tower_red': pk.make_ramp(['#2C1238', '#561A3C', '#862636', '#B83A2C', '#E45E2E', '#FC9644', '#FFD284']),
    # the harder cap beds: the same light on a paler, pinker rock
    'ut_tower_cap': pk.make_ramp(['#40204C', '#743650', '#AC5450', '#DC7C58', '#F8A870', '#FFD29C', '#FFEEC8']),
    # the river at dusk: blue-black, deep jade, blue-green, then the sky's violet and rose far off
    'ut_tower_river': pk.make_ramp(['#0A2238', '#0F3C4C', '#17595C', '#2C7672', '#6C7CA0', '#C486AC']),
    # bare cottonwoods: mauve twigs to gold in the sun
    'ut_tower_tree': pk.make_ramp(['#2E1C3C', '#5C3C50', '#946C5C', '#D0A068', '#FFDC94']),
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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


# ---- sky and distance

def sky_stops(art):
    """Violet-blue overhead, rose and gold low down. On the face it stays dark enough for the text to row 26."""
    if art:
        return [(0, '#25297E'), (12, '#403A9C'), (22, '#7650AC'), (30, '#B862A0'), (38, '#EC8484'), (45, '#FFBC7C'),
                (63, '#FFD490')]
    return [(0, '#25297E'), (12, '#39368F'), (25, '#63479F'), (32, '#A65CA0'), (40, '#E67C86'), (48, '#FFBC7C'),
            (63, '#FFD490')]


# far mesas: (column, top row) of one long uneven wall
FAR = {True: [(0, 41), (5, 41), (6, 42), (15, 42), (17, 44), (24, 44), (26, 43), (40, 43), (64, 43)],
       False: [(0, 46), (7, 46), (9, 47.4), (17, 47.4), (19, 49), (27, 49), (64, 49)]}


def far_mesas(im, art):
    p = FAR[art]
    for x in range(N):
        top = int(round(np.interp(x, [a for a, _ in p], [b for _, b in p])))
        for y in range(top, N):
            j = y - top
            st = 5.6 if j == 0 else (4.2 if vn(x, 0, 2.6, 3) > 0.45 else 3.4) if j < 4 else 3.0
            im[y, x] = arr(ramp('ut_rock', st)) * 0.5 + arr(ramp('ut_far', 4.2)) * 0.5


# ---- the towers

# Each fin, back to front: its left and right edges and the ridge between its sunlit and its shaded face, as
# (row, column); `flutes`, the creases of each face as shares of its width, with the row each one starts at; `beds`, the
# rows of its harder beds; how far it is hazed; and its cap's depth.
FINS = {
    True: [
        dict(name='right', haze=0.20, cap=2, seed=5,
             left=[(31, 58.6), (34, 58), (35, 57), (50, 55)],
             right=[(31, 66), (50, 70)],
             ridge=[(31, 61.4), (50, 61)],
             lit=[(0.55, 36)], dark=[(0.45, 33)], beds=[45]),
        dict(name='left', haze=0.07, cap=2, seed=8,
             left=[(20, 4.4), (24, 4), (33, 2.4), (44, 0), (52, -3)],
             right=[(20, 8.6), (22.9, 9.4), (23, 13), (26, 14.4), (26.1, 16.4), (36, 17.6), (37, 19), (52, 22)],
             ridge=[(20, 7.6), (25, 9.8), (34, 9.2), (43, 10.4), (52, 10)],
             lit=[(0.45, 23), (0.74, 33)], dark=[(0.42, 25), (0.74, 31)],
             beds=[29, 37, 44]),
        dict(name='buttress', haze=0.05, cap=2, seed=14,
             left=[(22, 43.6), (52, 40)],
             right=[(22, 46), (24.9, 46.6), (25, 49), (29, 50), (30, 51.6), (40, 53), (52, 57)],
             ridge=[(22, 45.2), (30, 46.4), (40, 47.6), (52, 49)],
             lit=[(0.6, 30)], dark=[(0.5, 27), (0.78, 36)], beds=[33, 41]),
        dict(name='tall', haze=0.0, cap=3, seed=11,
             left=[(10, 31.8), (15, 31.4), (26, 30.2), (36, 28.6), (44, 26.4), (52, 23)],
             right=[(10, 38), (12.9, 38.6), (13, 39.6), (18, 40.2), (19, 41.2), (32, 42.6), (42, 44.6), (52, 48)],
             ridge=[(10, 36.4), (16, 36.4), (24, 37.2), (32, 36.6), (40, 38), (52, 38)],
             lit=[(0.5, 12), (0.78, 22), (0.24, 34)], dark=[(0.5, 17), (0.76, 33)],
             beds=[20, 29, 39]),
    ],
    False: [
        dict(name='right', haze=0.20, cap=2, seed=5,
             left=[(39, 4), (43, 3.4), (57, 1)],
             right=[(39, 6.6), (41.9, 7.4), (42, 9.6), (45, 10), (46, 11.6), (57, 14)],
             ridge=[(39, 5.8), (57, 6.4)],
             lit=[(0.5, 42)], dark=[(0.5, 43)], beds=[47]),
        dict(name='left', haze=0.06, cap=2, seed=8,
             left=[(29, 22.4), (33, 22), (42, 20.2), (50, 17.8), (57, 15)],
             right=[(29, 26.6), (31.9, 27.4), (32, 31), (35, 32.4), (35.1, 34.4), (44, 35.6), (45, 37), (57, 41)],
             ridge=[(29, 25.6), (33, 27.6), (41, 27), (49, 28.2), (57, 28)],
             lit=[(0.45, 32), (0.74, 41)], dark=[(0.42, 34), (0.74, 39)],
             beds=[37, 45, 51]),
        dict(name='buttress', haze=0.05, cap=2, seed=14,
             left=[(27, 60), (58, 56)], right=[(27, 66), (58, 68)], ridge=[(27, 64), (58, 63)],
             lit=[(0.6, 34)], dark=[], beds=[38, 46]),
        dict(name='tall', haze=0.0, cap=3, seed=11,
             left=[(13, 56), (16, 55.6), (17, 55), (28, 54.6), (30, 54.2), (31, 52.4), (41, 51.2), (48, 49), (58, 45)],
             right=[(13, 60), (15.9, 60.4), (16, 62), (21, 62.6), (22, 64), (58, 68)],
             ridge=[(13, 59), (19, 59.2), (28, 60), (36, 59.2), (44, 60), (58, 59)],
             lit=[(0.5, 15), (0.78, 27), (0.24, 39)], dark=[(0.5, 24)], beds=[23, 33, 43]),
    ]}
FOOT = {True: [(0, 46), (12, 46.6), (22, 45.4), (30, 46.4), (44, 47), (54, 46), (64, 45)],
        False: [(0, 51.6), (10, 52), (18, 51), (30, 52), (42, 51), (52, 52), (64, 51)]}


def along(pts, y):
    return np.interp(y, [a for a, _ in pts], [b for _, b in pts])


def fin(step, cap, haze, art, f):
    """Lay one fin into the tone map: step (of ut_tower_red), cap (how much of the paler rock), haze."""
    top, sd = int(f['left'][0][0]), f['seed']
    for y in range(top, N):
        # each bed has weathered back by its own amount, so the outline is ragged
        g = int((y + sd) // 2)
        jl, jr = (_hash(g, 1, sd) - 0.5) * 1.1, (_hash(g, 2, sd) - 0.5) * 1.3
        a0, b0 = along(f['left'], y), along(f['right'], y)
        le, re, ri = a0 + jl * (y > top + 3), b0 + jr * (y > top + 1), along(f['ridge'], y)
        ri += 1.1 * (vn(y, 0, 4, sd + 3) - 0.5)
        for x in range(max(0, round(le)), min(N, round(re) + 1)):
            lit = x < ri
            a, b, cr = (a0, ri, f['lit']) if lit else (ri, b0, f['dark'])
            u = (x - a) / max(1.0, b - a)
            edges = sorted([0.0, 1.0] + [c + 0.06 * (vn(y, c * 40, 9, sd) - 0.5) * 2 for c, r0 in cr if y >= r0])
            i = max(j for j in range(len(edges) - 1) if u >= edges[j] or j == 0)
            w = (edges[i + 1] - edges[i]) * max(1.0, b - a)
            d = (u - edges[i]) * max(1.0, b - a)                # pixels from this flute's sunward side
            own = (_hash(i + len(edges), 5, sd) - 0.5) * 0.9    # no two flutes alike
            if lit:
                st = 7.5 if d < 1 else 6.0 if d < w - 1 else 3.6 if w > 1.9 else 4.8
                st += own - 0.6 * u
            else:
                st = 3.4 if d < 1 else 2.4 if d < w - 1 else 1.0 if w > 1.9 else 2.0
                st += own * 0.7
            c = 0.0
            # harder beds: a broken pale lip that wanders, with its shade under it
            for n, bed in enumerate(f['beds']):
                row = bed + round(1.6 * (vn(x, n, 4.0, sd + 7) - 0.5) * 2)
                there = vn(x, n * 9, 4.5, sd + 9) > 0.45
                if there and y == row and y > top + 5:
                    st, c = st + 0.9, 0.55
                elif there and y == row + 1 and y > top + 5:
                    st -= 1.7
            deep = f['cap'] + round(1.6 * (vn(x, 0, 2.2, sd + 13) - 0.5) * 2)
            if y < top + deep + (3 if f['name'] != 'tall' and x > along(f['right'], top) else 0):
                c = 1.0
            elif c == 0 and y - top - deep in (0,):
                st -= 1.4
            step[y, x], cap[y, x], haze[y, x] = max(0.6, st), c, f['haze']


def skirts(step, cap, haze, art):
    """The towers' one foot: two broken ledges of unlike length, then talus fanning down."""
    top = np.round(along(FOOT[art], XX) + 1.4 * (vn(XX, 0 * XX, 7, 21) - 0.5) * 2)
    down = YY - top
    on = down >= 0
    fan = vn(XX + 0.7 * (YY - 50) * np.sign(XX - 38), YY * 0.35, 2.6, 27)
    st = 3.6 + 2.6 * (fan - 0.42) + 0.10 * down
    cp = np.full((N, N), 0.15)
    for n, (off, long) in enumerate(((0, 7.0), (3.4, 9.0))):
        e = np.round(off + 1.2 * (vn(XX, n * 7, 12, 43) - 0.5) * 2)
        there = vn(XX, n * 11, long, 45) > 0.40
        st = np.where(there & (down == e), 6.4, np.where(there & (down == e + 1), 2.8, np.where(
            there & (down == e + 2), 2.2, st)))
        cp = np.where(there & (down == e), 0.4, cp)
    step[on], cap[on], haze[on] = st[on], cp[on], 0.04


def towers(art):
    """{on, step, cap, haze} for the whole group."""
    step, cap, haze = np.full((N, N), -1.0), np.zeros((N, N)), np.zeros((N, N))
    for f in FINS[art]:
        fin(step, cap, haze, art, f)
    skirts(step, cap, haze, art)
    return dict(on=step > -0.9, step=np.clip(np.round(step * 2) / 2, 0.6, 9.2), cap=cap, haze=haze)


# ---- the low ground, the river and its cottonwoods

# the river's middle line and half-width, from far to near: (column, row, half-width in rows). It comes out from behind
# the talus, bends against the panel's left edge and leaves, wide, by the lower one.
RIVER = {True: [(46, 52.2, 0.8), (34, 52.8, 0.9), (22, 53.0, 1.0), (11, 53.8, 1.3), (3, 55.6, 1.9), (2, 58.4, 2.6),
                (10, 62.0, 4.0), (24, 66.4, 5.4), (38, 72, 6.4)],
         False: [(44, 55.4, 0.7), (33, 56.0, 0.8), (21, 56.2, 0.9), (10, 56.8, 1.1), (3, 58.2, 1.5), (2, 60.2, 2.0),
                 (10, 63.0, 3.2), (24, 66.8, 4.4), (38, 71, 5.2)]}
BANK = {True: [(0, 50.6), (12, 51), (22, 52), (32, 54), (40, 57), (50, 60.4), (64, 63)],
        False: [(0, 55.2), (12, 55.4), (24, 56), (34, 57.4), (44, 59.4), (54, 61.6), (64, 63)]}


def spline(pts, n=14):
    """A smooth line through points (Catmull-Rom)."""
    p = np.array([pts[0]] + pts + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


# the sun path, on the bend: (row, first column, length) of each dash, and how far the whole path slides
GLEAM = {True: ([(55, 5, 3), (57, 2, 5), (59, 5, 4), (61, 9, 5)], 4),
         False: ([(57, 8, 2), (59, 2, 4), (61, 5, 5), (63, 10, 3)], 4)}
# the towers in the water, as broken red dashes, and the dark of the trees under the far bank: (row, column, length)
REDS = {True: [(60, 12, 3), (61, 15, 4), (62, 18, 3), (63, 14, 5), (63, 23, 3)],
        False: [(61, 12, 3), (62, 14, 5), (63, 18, 4)]}
DARKS = {True: [(53, 13, 3), (54, 10, 2), (53, 19, 2), (52, 27, 3)], False: [(56, 12, 3), (57, 9, 2), (56, 25, 3)]}


def valley(im, art):
    """The low ground and the river, with its ripples, its banks and what it mirrors. Returns the river's mask."""
    low = YY >= np.round(along(BANK[art], XX) + 1.2 * (vn(XX, 0 * XX, 4, 31) - 0.5))
    g = 4.4 + 2.2 * (vn(XX, YY * 2.2, 6, 33) - 0.5) - 0.05 * (YY - 50)
    im[low] = (colours('ut_tower_cap', np.round(g * 2) / 2) * 0.8 + arr('#6A3E6C') * 0.2)[low]
    best = np.full((N, N), 9e9)
    for cx, cy, h in spline(RIVER[art]):
        best = np.minimum(best, np.hypot((XX - cx) / 2.6, YY - cy) / h)
    wet = (best <= 1.0) & low
    far, near = (53, 59) if art else (57, 61)
    st = np.interp(YY, [far, far + 2, near, 63], [8.9, 6.8, 4.6, 3.6])
    for y in range(N):                                          # level ripples, longer toward us
        long = 3.0 + 0.6 * max(0, y - far)
        v = vn(XX[y], y * 13.7, long, 47)
        st[y] += np.where(v > 0.68, 0.9, np.where(v < 0.30, -0.9, 0))
    im[wet] = colours('ut_tower_river', st)[wet]
    for dashes, c, a in ((REDS[art], '#A03C48', 0.85), (DARKS[art], '#1A2444', 0.75)):
        for y, x, n in dashes:
            for i in range(x, x + n):
                if wet[y, i]:
                    im[y, i] = im[y, i] * (1 - a) + arr(c) * a
    # banks: a dark cut bank round the outside of the bend, a pale bar of sand on the inside
    up, down = np.roll(wet, 1, 0), np.roll(wet, -1, 0)          # water just above, just below
    left, right = np.roll(wet, 1, 1), np.roll(wet, -1, 1)
    mid = (56.5, 59.0)[not art]                                 # the row that parts the far reach from the near one
    dry = low & ~wet
    cut = dry & ((down & (YY < mid)) | (up & (YY > mid)))
    im[cut] = arr(ramp('ut_tower_red', 1.6))
    reach = 26 if art else 24
    inner = (up & (YY < mid + 1)) | ((down & (YY > mid) | left) & (YY < mid + 3))
    bar = dry & ~cut & inner & (XX < reach)
    im[bar] = arr('#E0AE98')
    return wet


def gleam(im, art, p, wet):
    """One narrow sun path of level dashes on the bend, sliding slowly downstream and back."""
    dashes, slide = GLEAM[art]
    for n, (y, x, long) in enumerate(dashes):
        u = 0.5 - 0.5 * math.cos(2 * math.pi * (p - 0.5 * (n % 3)) / BEATS)
        x += int(round(slide * u)) * (-1 if n == 0 else 1)
        for i in range(x, x + long):
            if wet[y, i]:
                im[y, i] = arr('#FFC890')


# bare cottonwoods: g gold twigs in the sun, t tan, b a bare fork, m mauve, d the dark middle, w a pale trunk
TREES = [['b..b..b',
          '.bb..b.',
          '..ggw..',
          '.gtgg..',
          'gtttmtg',
          'ttmtmmt',
          '.tmmdm.',
          '..mwd..',
          '...w...',
          '...w...'],
         ['b..b.',
          '.bb..',
          '.gg..',
          'gttg.',
          'ttmtt',
          '.mdm.',
          '..w..',
          '..w..'],
         ['.gg.',
          'gttm',
          '.md.',
          '.w..']]
WOODS = {True: [(1, 13, 44), (0, -2, 42), (2, 9, 47), (1, 4, 43), (1, 29, 48), (0, 33, 47), (1, 39, 50), (0, 53, 53)],
         False: [(2, 14, 52), (1, -1, 47), (2, 4, 52), (2, 9, 51), (1, 29, 52), (1, 33, 51), (1, 44, 57)]}


def cottonwoods(im, art):
    ink = {'g': 8.6, 't': 6.2, 'm': 4.0, 'd': 2.0, 'w': 7.2, 'b': 7.4}
    for which, x0, y0 in WOODS[art]:
        for j, row in enumerate(TREES[which]):
            for i, ch in enumerate(row):
                if ch in ink and 0 <= x0 + i < N and 0 <= y0 + j < N:
                    im[y0 + j, x0 + i] = arr(ramp('ut_tower_tree', ink[ch]))


# drifts of snow left in the shade of the ledges and the talus, down the slope: (first column, row, length, fall to the
# right in rows, depth)
SNOW = {True: [(39, 49, 14, 2, 2.4), (56, 52, 10, 2, 2.0), (19, 48, 8, 1, 1.5)],
        False: [(40, 54, 11, 1, 1.8), (56, 56, 10, 2, 2.0), (20, 54, 7, 1, 1.4)]}


def snow(im, art, sun):
    for x0, y0, n, fall, deep in SNOW[art]:
        for x in range(x0, min(N, x0 + n)):
            t = (x - x0 + 0.5) / n
            d = int(round(deep * math.sin(math.pi * t) ** 0.6 * (0.6 + 0.8 * float(vn(x, y0, 2.2, 61)))))
            y = y0 + int(round(fall * t + 0.8 * float(vn(x, y0, 3.5, 63)) - 0.4))
            for j in range(d):
                st = (4.6 if j == 0 else 3.0) + 1.0 * sun[y + j, x] * (j == 0)
                im[y + j, x] = arr(ramp('ut_snow', st))


# ---- what moves

# The climber: h pale helmet, s face, j turquoise jacket, o its shaded side, l trousers.
CLIMBER = {
    'stand': ['.hh.',
              '.ss.',
              '.joo',
              '.jo.',
              '.ll.',
              'l.l.'],
    'reach': ['.hh.',
              '.ss.',
              '.jo.',
              '.joo',
              '.ll.',
              'l.l.'],
    'up': ['o...',
           'ohh.',
           'oss.',
           '.jo.',
           '.jo.',
           '.ll.',
           'l.l.'],
}
PEOPLE = {'h': '#FFF9DE', 's': '#DC9470', 'j': '#5CF4E4', 'o': '#2CD0D4', 'l': '#8A8EC0'}
ROPE = '#E4A890'
STANDS = {True: (32, 10), False: (56, 13)}                      # the sprite's left column, the row under the boots


def act_at(p):
    if 4 <= p < 14:
        return 'reach' if (p - 4) // 2 % 2 == 0 else 'stand'
    return 'up' if 17 <= p < 22 else 'stand'


def rope(im, art, p):
    """The rope a little way down the shaded face; it shortens as it is pulled in."""
    x0, foot = STANDS[art]
    long = 10 - 1.4 * ((min(max(p, 4), 14) - 4) // 2) + 7 * float(ease((p - 22) / 6))
    for j in range(int(round(long))):
        im[foot + j, x0 + (5 if art else 4)] = arr(ROPE)


def climber(im, art, p):
    rows = CLIMBER[act_at(p)]
    x0, foot = STANDS[art]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in PEOPLE:
                im[foot - len(rows) + j, x0 + i] = arr(PEOPLE[ch])


# the far raven, flying left to right: two wings unlike each other, a body, a tail
RAVEN = [['.k.....',
          '.kk..kk',
          '..kkkk.',
          '.kkk...',
          'k......'],
         ['.......',
          'kkk..kk',
          '..kkkk.',
          '.kkk...',
          'k......']]
WAY = {True: (21, 31, 33, 13), False: (22, 31, 25, 34)}   # poses from, to; its last column; row


def raven(im, art, p):
    a, b, x1, y0 = WAY[art]
    if not a <= p <= b:
        return
    t = (p - a) / (b - a)
    x, y = int(round(-7 + (x1 + 7) * t)), y0 - int(round(2 * t))
    for j, row in enumerate(RAVEN[p // 2 % 2]):
        for i, ch in enumerate(row):
            if ch == 'k' and 0 <= x + i < N:
                im[y + j, x + i] = arr('#1E1840')


def shadow_line(p, art):
    """The row the shadow has climbed to at pose p: the foot at frame 0, high on the towers at its height."""
    up = float(ease((p - 5) / 13.0) - ease((p - 20) / 11.0))
    low, high = (55, 27) if art else (59, 33)
    return low + (high - low) * up


_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        far_mesas(im, art)
        _STILL[art] = dict(im=im, t=towers(art))
    return _STILL[art]


def frame_at(p, art):
    L = still(art)
    im, t = L['im'].copy(), L['t']
    raven(im, art, p)
    # the shadow's edge is soft, and slants a little across the group
    sun = ease((shadow_line(p, art) + 0.10 * (XX - 32) - YY) / 7.0 + 0.5)
    st = t['step'] * (0.50 + 0.50 * sun) + 0.2 * (1 - sun)
    c = colours('ut_tower_red', st) * (1 - t['cap'][..., None]) + colours('ut_tower_cap', st) * t['cap'][..., None]
    h = t['haze'][..., None]
    c = c * (1 - h) + arr('#A0508C') * h
    im[t['on']] = c[t['on']]
    snow(im, art, sun)
    wet = valley(im, art)
    gleam(im, art, p, wet)
    cottonwoods(im, art)
    rope(im, art, p)
    climber(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'towers')


if __name__ == '__main__':
    skies = {'sunset': sky_stops(False)[:3]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)} | set(PEOPLE.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
