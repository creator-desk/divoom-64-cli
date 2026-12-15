"""wasatch-powder: Wasatch Powder, in the Utah series.

The picture. Early morning in deep winter, the sun low at the right and a little behind the scene. One steep slope
of untouched powder fills the panel and falls from the upper left to the lower right: blue and violet in the shade,
with soft rolls whose crests glow peach and gold where the sun rakes them, and the long shadows of firs across it. One
jagged Wasatch ridge gleams gold and pink behind it under a deep blue sky, and three narrow, snow-loaded firs of unlike
heights stand at the right.

The subject. A skier in a red jacket and a dark helmet carves linked turns down the slope and throws up a rooster tail
of powder: a fan that rises from the outside of the turn, hangs in the sun and settles, gold-white at its thin edges
and lilac in its depth. One clean S-shaped line stays behind in the snow.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the best carve, with the biggest plume. The skier swings
away to the right and passes behind the near fir; the plume drifts down; blowing snow softens the line until the slope
is whole again, while spindrift streams off the ridge and a clump of snow drops from the fir. Then the skier comes over
the top of the slope again.

The face. The slope, the ridge and the firs are drawn again for the lower half, at or below row 28 but for the near
fir's top in the right column, under plain sky.

Ramps: the series' ut_ ones it uses, copied from the opener, and its own ut_wasatch_ ones.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wasatch-powder'
FRAMES, SPEED = 48, 200
META = {"title": "Wasatch Powder", "category": "nature",
        "description": "A skier carves through deep powder in Utah's Wasatch Range, a plume of snow glittering behind "
                       "in the low sun. #utah #skiing #pixelart"}
# the series' pair: a warm white clock and a honey-gold date
TEXT = ('#FFFAF0', '#FFD884')

pk.register_ramps({
    # the series' sky and juniper (see delicate_arch_snow.py)
    'ut_sky': pk.make_ramp(['#0A1C5C', '#10348A', '#1C54B4', '#3C84D8', '#80B8F0', '#CCE4FA']),
    'ut_juniper': pk.make_ramp(['#0A1E2C', '#14363A', '#235040', '#447048', '#7E9A54', '#C0C878']),
    # powder: 0-4 blue shade, 5 lilac, 6-7 rose and peach, 8-10 warm cream in full sun
    'ut_wasatch_snow': pk.make_ramp(['#20266C', '#33429C', '#4A62BC', '#7284D4', '#B49CD4', '#F4B4AC', '#FFDCB0',
                                     '#FFF0D2']),
    # the ridge at sunrise: violet-blue shade, plum, rose, gold, pale gold
    'ut_wasatch_ridge': pk.make_ramp(['#2C2C74', '#4A4A9C', '#8264AC', '#DC7C98', '#FFAC7C', '#FFD690', '#FFF0C4']),
    # powder in the air: lilac in its depth, gold-white where it is thin
    'ut_wasatch_plume': pk.make_ramp(['#8C92D8', '#B4AAE0', '#E4BCD4', '#FFD4B4', '#FFEABC', '#FFF9E2']),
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


def whole(step, per=2.0):
    """Round tones to half steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def spline(pts, n=14):
    """A smooth line through points (Catmull-Rom)."""
    p = np.array([pts[0]] + pts + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


def curve(pts):
    """A smooth line's row at every column."""
    s = spline(pts)
    return np.interp(XX, s[:, 0], s[:, 1])


def sky_stops(art):
    if art:
        return [(0, ramp('ut_sky', 0.8)), (10, ramp('ut_sky', 1.9)), (18, ramp('ut_sky', 3.4)), (30, ramp('ut_sky', 5.4)),
                (63, ramp('ut_sky', 6))]
    return [(0, ramp('ut_sky', 1.0)), (14, ramp('ut_sky', 2.2)), (25, ramp('ut_sky', 3.5)), (36, ramp('ut_sky', 5.4)),
            (63, ramp('ut_sky', 6))]


# ---- the ridge

# its crest, corner by corner: (column, row, is it a summit)
RIDGE = {True: [(8, 21, 0), (15, 14.5, 0), (18, 14.8, 0), (25, 7, 1), (29, 11.4, 0), (31, 11, 0), (34, 13.6, 0), (40, 9.6, 1),
                (45, 14.6, 0), (50, 13, 0), (57, 5.4, 1), (66, 13, 0)],
         False: [(6, 36, 0), (15, 32.4, 0), (22, 28, 1), (31, 33.6, 0), (38, 29.4, 1),
                 (45, 33.4, 0), (56, 28.6, 1), (66, 33, 0)]}


def ridge(im, art):
    """One jagged ridge, its right sides in the sun up to the summits, its left sides in violet shade, spurs fanning
    down from the tops."""
    pts = RIDGE[art]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    tops = [p for p in pts if p[2]]
    z = 1.0 if art else 0.62
    foot = 40 if art else 46
    for x in range(int(xs[0]), N):
        top = int(round(float(np.interp(x, xs, ys)) + (0.9 if art else 0.3) * (float(vn(x, 0, 1.4, 5)) - 0.5)))
        for y in range(max(0, top), foot):
            own = min(tops, key=lambda t: abs(x - t[0]) - 0.15 * t[1])
            down = (y - own[1]) / z
            edge = own[0] + z * (1.6 * math.sin(down * 0.55 + own[0]) * min(1, down / 5) - 0.18 * down)
            side = (x + 0.5 - edge) / z
            spur = float(vn(side / (down + 5.0) * (9 if art else 4.6) + own[0], down * 0.05, 1.0, 7))
            if side >= 0:
                st = (8.8 if down < 5 else 7.6) if spur > 0.5 else 6.0 if spur > 0.34 else 3.0
            else:
                st = 1.8 if spur < 0.62 else 3.0 if spur < 0.78 else 6.6
            haze = 0.5 * float(ease((down - 9) / 9))
            im[y, x] = arr(ramp('ut_wasatch_ridge', st)) * (1 - haze) + arr('#7C7CCC') * haze


# ---- the slope

TOP = {True: [(-4, 16), (4, 16.4), (14, 18.6), (24, 22.6), (34, 25.4), (44, 28.6), (54, 33), (68, 37)],
       False: [(-4, 31), (4, 31.2), (14, 32.8), (24, 35.6), (34, 37.4), (44, 39.4), (54, 42.4), (68, 45)]}
# the crests of its rolls, from the top down: each is sunlit along its crest and falls into shade below it
ROLLS = {True: [[(-4, 25), (8, 25), (20, 28.5), (32, 33), (46, 36), (56, 41), (68, 44)],
                [(-4, 39), (8, 41), (20, 44.6), (31, 47), (42, 48), (54, 52.5), (68, 55)],
                [(-4, 55), (10, 55.5), (24, 59), (38, 63), (50, 68), (68, 74)]],
         False: [[(-4, 37.5), (8, 37.5), (20, 40), (32, 43), (46, 45), (56, 48.4), (68, 50)],
                 [(-4, 47), (8, 48.4), (20, 50.6), (31, 52.4), (42, 53), (54, 56.4), (68, 58)],
                 [(-4, 58), (10, 58.6), (24, 61), (38, 64), (50, 68), (68, 74)]]}


def slope(art):
    """The slope's tone per pixel, and where it is."""
    top = np.round(curve(TOP[art]))
    on = YY >= top
    z = 1.0 if art else 0.72
    tone = np.zeros((N, N))
    lines = [curve(TOP[art])] + [curve(r) + 1.6 * z * (vn(XX, 0 * XX, 9, 40 + i) - 0.5) for i, r in enumerate(ROLLS[art])]
    lines.append(lines[-1] + 16)
    for i, (a, b) in enumerate(zip(lines, lines[1:])):
        u = np.clip((YY - a) / (b - a), 0, 1)
        sun = 0.55 + 0.75 * vn(XX + 9 * i, YY * 0.3, 17, 60 + i)            # each crest glows more here, less there
        carve = np.exp(-((XX - 38) / 13) ** 2) if i == 1 else 0.0           # full sun behind the big carve
        sun = sun + 0.6 * carve
        warm = ease((u - 0.56 + 0.2 * carve) / 0.4) * np.clip(sun, 0, 1)
        dim = 2.1 + 0.9 * u + 0.7 * (vn(XX - 1.2 * YY, YY * 1.6, 9, 63 + i) - 0.5)
        comb = vn(XX * 0.35 - 0.2 * YY, YY * 1.0 - 0.42 * XX, 1.5, 66)
        dim = dim + np.where((comb > 0.66) & (vn(XX, YY, 14, 67) > 0.45), 0.8, 0.0)           # faint wind ridges
        if i == 0:                                                     # the very top catches the sun too
            dim = dim + 3.6 * np.exp(-(YY - top) / (1.3 * z))
        here = (YY >= (top if i == 0 else a)) & (YY < b)
        tone = np.where(here, dim + (8.6 - dim) * warm, tone)
    return on, tone


# ---- the firs

# each: the stem's column, the tip's row, the foot's row, half its width at the foot, how big its tiers are
FIRS = {True: [(47, 16, 35, 3.6, 4.0), (52.4, 22, 39, 3.4, 4.0), (59, 2, 61, 6.6, 6.0)],
        False: [(47, 30, 44, 2.8, 3.6), (52.6, 34, 48, 2.8, 3.6), (60, 10, 63, 5.0, 5.4)]}


def fir(im, spec, seed):
    """A tall, narrow fir under snow: drooping boughs, left and right by turns and of unlike length, each a cushion of
    snow that thins to its tip over a ragged fringe of dark needles."""
    cx, tip, foot, half, tier = spec
    deep, mid = arr(ramp('ut_juniper', 1.2)), arr(ramp('ut_juniper', 3.4))

    def put(x, y, c):
        if 0 <= x < N and 0 <= y < N:
            im[y, x] = c
    for y in range(int(tip) + 2, int(foot)):                     # the dark body, so that no sky shows through
        w = (y - tip) / (foot - tip) * half * 0.6
        for x in range(int(round(cx - w)), int(round(cx + w)) + 1):
            put(x, y, deep)
    boughs = []
    for side in (-1, 1):
        y, i = tip + (1.5 if side < 0 else 2.6), 0
        while y < foot - 1:
            t = (y - tip) / (foot - tip)
            h = float(_hash(i, side, seed))
            boughs.append((y, side, max(1.0, half * (0.2 + 0.9 * t ** 0.75) * (0.62 + 0.62 * h)), h))
            y += tier * (0.5 + 0.45 * t + 0.4 * float(_hash(i, side, seed + 5)))
            i += 1
    for by, side, long, h in sorted(boughs):
        for k in range(-1, int(round(long)) + 1):
            x = int(round(cx + side * k))
            q = max(0, k) / max(1.5, long)
            y0 = int(round(by + (0.36 + 0.3 * h) * long * q ** 1.5))
            thick = max(1, int(round((0.42 * tier if tier > 5 else 1.7) * (1.08 - 0.75 * q * q))))
            sun = 8.6 if side > 0 and k > -1 else 5.2 if k < 3 else 4.6
            for j in range(thick):
                put(x, y0 + j, arr(ramp('ut_wasatch_snow', sun - (1.8 if j and j == thick - 1 else 0))))
            put(x, y0 + thick, mid if side > 0 else deep)
            if (x * 3 + int(by)) % 4 < 2:
                put(x, y0 + thick + 1, deep)
    put(int(round(cx)), int(tip), arr(ramp('ut_wasatch_snow', 8)))
    put(int(round(cx)), int(tip) + 1, arr(ramp('ut_wasatch_snow', 6)))


# the firs' long shadows: foot, the far end, half the width at the foot
SHADOWS = {True: [((46, 35), (17, 43), 2.2), ((51, 39), (34, 42.6), 1.8), ((56, 58), (20, 70), 4.0)],
           False: [((46, 44), (20, 49), 1.5), ((52, 47), (37, 49.6), 1.3), ((57, 61), (30, 68), 3.0)]}


def shade(art, tone):
    """Lay the firs' shadows over the slope's tones."""
    for (ax, ay), (bx, by), half in SHADOWS[art]:
        dx, dy = bx - ax, by - ay
        ln = math.hypot(dx, dy)
        t = ((XX - ax) * dx + (YY - ay) * dy) / ln ** 2
        off = np.abs((XX - ax) * dy - (YY - ay) * dx) / ln
        w = half * (1 - 0.85 * t) * (0.72 + 0.5 * vn(t * ln, 0 * t, 2.6, 71))
        hit = (t > -0.02) & (t < 1) & (off < w)
        tone = np.where(hit, np.minimum(tone, 2.7 + 0.5 * t), tone)
    return tone


# ---- the skier's way down

# where the skis are at each pose: the biggest carve from -3 to 2
WAY = {True: [(-13, -1, 13), (-12, 6, 16.5), (-11, 13, 20), (-10, 20, 23), (-9, 27, 25.6), (-8, 34, 27.6), (-7, 40, 30),
              (-6, 43.4, 32.8), (-5, 42.4, 35.8), (-4, 38, 38), (-3, 33, 40), (-2, 30, 43.2), (-1, 29.4, 46), (0, 30.6, 48.6),
              (1, 33.8, 50.6), (2, 37.6, 52.2), (3, 42, 53.6), (4, 46.6, 54.9), (5, 51.4, 56.2), (6, 56.4, 57.6), (7, 61.6, 59.2),
              (8, 67, 60.8), (9, 73, 63)],
       False: [(-13, 0, 28.6), (-12, 6, 31.4), (-11, 12, 34), (-10, 18, 36.4), (-9, 24, 38.4), (-8, 30, 40.2), (-7, 35, 42),
               (-6, 38, 44.2), (-5, 37.4, 46.4), (-4, 34.4, 48), (-3, 31, 49.6), (-2, 28.6, 51.4), (-1, 28.2, 53.6),
               (0, 30, 56), (1, 32.8, 57.5), (2, 36.2, 58.7), (3, 40.2, 59.7), (4, 44.4, 60.5), (5, 48.8, 61.3), (6, 53.4, 62.1),
               (7, 58.4, 63), (8, 64, 64.2), (9, 71, 66)]}
FIRST, LAST = -12, 8                        # the poses in which the skier shows


def place(art, u):
    w = WAY[art]
    u = np.clip(u, w[0][0], w[-1][0])
    return np.interp(u, [a for a, _, _ in w], [b for _, b, _ in w]), np.interp(u, [a for a, _, _ in w], [c for _, _, c in w])


def far(art, y):
    """How near a place on the slope is, 0.4 at its top to 1 at the bottom."""
    a, b = (16, 50) if art else (31, 56)
    return float(np.clip(0.45 + 0.55 * (y - a) / (b - a), 0.45, 1.05))


INK = {'h': '#1A1E4A', 'H': '#4A58A0', 'v': '#FFC860', 'r': '#CE241E', 'R': '#EE4A28', 'd': '#90182E', 't': '#1A1A3E',
       'T': '#34386C', 'g': '#16163A', 'k': '#12122E', 'p': '#20204C', 's': ('ut_wasatch_plume', 6.2)}
# The poses, by hand. Each: rows, and the skis' middle in them. FAR and MIDDLE: the first traverse. carve: the left-hand turn, the
# body leaning to the right, into the hill. away: heading right, more upright. The right-hand turn and the way back to the
# left are drawn facing left (`facing_left`). h helmet, v goggles, r R d jacket, t T trousers, g gloves, k skis, p poles,
# s the powder round the knees
FAR = (['..hh...',
        '..hv...',
        '.rRR...',
        'drrRg..',
        '..tT.p.',
        '.tt.T..',
        'kkkkkkk'], (3, 6))
MIDDLE = (['...hh....',
           '..hhv....',
           '..rrR....',
           '.drrRRg..',
           '.drrR.p..',
           'g.tTT..p.',
           '..t.TT...',
           '.tts.TT..',
           'kkkkssTs.',
           '..sskkkkk'], (4, 8))
SMALL = {
    'carve': (['......hh....',
               '.....hhvH...',
               '.....rhh....',
               '...drrRR....',
               '..ddrrRRRg..',
               '.r.drrR..p..',
               'gp.ttTTT.p..',
               '...tt.TT..p.',
               '.s.tt..TTs..',
               '.kkttssTTs..',
               '..skkkksskkk',
               '....sskkk...'], (4, 10)),
    'away': (['.....hh.....',
              '....hhvH....',
              '....rhh.....',
              '..drrRR.....',
              '.ddrrRRRg...',
              'r..drrR.p...',
              'gp.ttTT..p..',
              '...tt.TT....',
              '...tt..TT...',
              'kssttssTTss.',
              '.kkkkksskkkk',
              '...sskkk....'], (4, 10)),
}
LARGE = {
    'carve': (['........hhh.....',
               '.......hhhHH....',
               '.......hhvvH....',
               '......rrhh......',
               '....drrrRR......',
               '...ddrrrRRRRg...',
               '..rddrrRR...p...',
               '.g.ddrrRR....p..',
               '.p..tttTTT...p..',
               'p...ttt.TTT.....',
               'ks.ttt...TT.s...',
               '.kktts.ssTTss...',
               '..skkkkkssTkk...',
               '....sskkkksskkkk'], (6, 12)),
    'away': (['......hhh......',
              '.....hhhHH.....',
              '.....hhvvH.....',
              '.....rhh.......',
              '...drrrRR......',
              '..ddrrrRRRRg...',
              '.r.drrrR...p...',
              'g..drrrR....p..',
              'p..tttTTT...p..',
              '.p.ttt.TTT.....',
              '...ttt..TT.....',
              'kssttss.TTss...',
              '.kkkkkkssTkks..',
              '...sskkkkskkkkk'], (6, 12)),
}


def facing_left(pose):
    rows, (mx, my) = pose
    turn = str.maketrans('dRtT', 'RdTt')                        # the sun stays at the right
    return [row[::-1].translate(turn) for row in rows], (len(rows[0]) - 1 - mx, my)


def drawing(art, u):
    """Which drawing the skier wears at pose u: larger as it comes nearer."""
    if u <= -10:
        return FAR
    if u <= -7:
        return MIDDLE
    if u <= -5:
        return facing_left(SMALL['carve'])
    if u <= -3:
        return facing_left(SMALL['away'])
    return (LARGE if art else SMALL)['carve' if u <= 2 else 'away']


def when(p):
    """The pose counted from the turn's middle: -12 as the skier comes in, 2 at frame 0, 8 as it leaves, up to 19 after."""
    u = p + 2
    return u if u < BEATS + FIRST else u - BEATS


def skier(im, art, u, L):
    if not FIRST <= u <= LAST:
        return
    rows, (mx, my) = drawing(art, u)
    x, y = place(art, u)
    x0, y0 = int(round(x)) - mx, int(round(y)) - my
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = (x0 + i, y0 + j)
            if ch in INK and 0 <= q[0] < FIRS[art][2][0] and 0 <= q[1] < N:
                im[q[1], q[0]] = arr(ramp(*INK[ch]) if isinstance(INK[ch], tuple) else INK[ch])


# ---- the line in the snow

def line_in(art):
    """The S-shaped line: for each pixel near it, when the skis pass, how far off its middle, and which side."""
    us = np.arange(-13, 9.01, 0.05)
    px, py = place(art, us)
    best, at, side = np.full((N, N), 1e9), np.zeros((N, N)), np.zeros((N, N))
    for u, x, y in zip(us, px, py):
        d = np.hypot(XX - x, (YY - y) * 1.25)
        m = d < best
        best, at, side = np.where(m, d, best), np.where(m, u, at), np.where(m, XX - x + 0.5 * (YY - y), side)
    wide = np.clip(0.55 + 0.75 * (YY - (16 if art else 31)) / (36 if art else 26), 0.55, 1.3)
    return dict(d=best / wide, at=at, side=side, wide=wide)


SOFT = 10                                   # the pose from which the blowing snow fills the line


def lay_line(tone, art, u, L):
    ln = L['line']
    there = L['on'] & (ln['at'] <= u + 0.1)
    left = 1 - ease((u - SOFT - 3.5 * L['when']) / 5.0)
    left = np.round(left * 4) / 4
    core = there & (ln['d'] < 1.0)
    lip = there & (ln['d'] >= 1.0) & (ln['d'] < 1.9) & (ln['side'] < 0) & (ln['wide'] > 0.75)
    tone = np.where(core, tone + (np.where(tone > 5, 3.2, 0.9) - tone) * left, tone)
    return np.where(lip, tone + (np.maximum(tone, 5.6) - tone) * left, tone)


# ---- the plume

def strength(u):
    """How much snow the skis throw at each moment, and to which side (-1 left, +1 right)."""
    big = 0.95 * math.exp(-((u + 1.9) / 1.6) ** 2)
    first = 0.3 * math.exp(-((u + 6.6) / 1.3) ** 2)
    out = 0.1 * math.exp(-((u - 5.5) / 2.0) ** 2)
    return 0.05 + big + first + out, 1 if u < -4.6 or u > 4 else -1


def grains(art):
    """Everything the skis throw up, as puffs: when, where from, which way, how far, how much."""
    out = []
    z = 1.0 if art else 0.68
    for u in np.arange(-12, 8.5, 0.16):
        s, side = strength(u)
        x, y = place(art, u)
        r = 18.0 * z * far(art, y) * (0.28 + 0.72 * min(1, s))
        for i in range(14):
            h = [float(_hash(round(u * 25), i, 81 + j)) for j in range(2)]
            turn = 0.35 + 1.35 * (i + h[0]) / 14                 # the fan opens from low outward to straight up
            ray = float(vn(turn * 6.5 + 0.35 * u, 0, 1.0, 84))   # long bright rays and short dim ones
            t = h[1] ** 0.55 * (0.45 + 0.8 * ray)
            out.append((u, x + 0.5 * side, y - 0.5, side, r * t, turn, s ** 0.6 * (0.3 + ray) * (0.75 if s > 0.15 else 0.4), ray))
    return np.array(out)


# the loose grains: when each is thrown, and how hard
SPRAY = [(-2.9 + 0.17 * i, 0.8 + 0.25 * ((i * 5) % 7) / 6) for i in range(17)] + [(-7.2 + 0.25 * i, 0.55) for i in range(6)]


def plume(art, u, L):
    """The powder in the air at pose u: how thick it is at each pixel, and how bright the rays there are."""
    thick, glow = np.zeros((N, N)), np.zeros((N, N))
    z = 1.0 if art else 0.72
    for born, x, y, side, reach, turn, much, ray in L['grains']:
        age = u - born
        if age < 0 or age > 13:
            continue
        go = 1 - math.exp(-age / 1.6)
        fall = 0.16 * max(0, age - 2.2) ** 1.5
        rise = max(-1.0, reach * 1.15 * math.sin(turn) * go - fall * z)
        px = x + side * reach * 1.25 * math.cos(turn) * go - 0.35 * age
        py = y - rise
        px += side * 3.4 * z * (reach / (15 * z)) ** 2 * ease((age - 0.8) / 2.5)      # the crest curls outward
        r = (0.8 + 0.13 * age) * z ** 0.5
        a = much * math.exp(-(age / (2.9 + 2.9 * min(1, much) if born > -4.6 else 2.1)) ** 1.6)
        if a > 0.01:
            puff = a * np.exp(-((XX - px) ** 2 + (YY - py) ** 2) / (2 * r * r)) / r ** 1.2
            thick += puff
            glow += puff * ray
    return thick, glow / np.maximum(thick, 1e-6)


def lay_plume(im, art, u, L):
    if u > 18:
        return
    thick, glow = plume(art, u, L)
    rough = thick * (0.15 + 1.7 * vn(XX + 0.6 * u, YY - 0.3 * u, 1.5, 90)) * (0.5 + glow)
    # how much powder the light has come through, from the upper right
    depth = np.zeros((N, N))
    for j in range(1, 8):
        sy, sx = np.clip(YY - round(0.75 * j), 0, N - 1).astype(int), np.clip(XX + round(0.65 * j), 0, N - 1).astype(int)
        depth += thick[sy, sx]
    st = 0.6 + 8.4 * np.exp(-0.17 * depth) + 9.0 * (glow - 0.52) + 1.6 * (vn(XX + 0.6 * u, YY - 0.3 * u, 1.8, 91) - 0.5)
    if 2 < u < 14:                                              # as it settles it sinks out of the sun
        st = st - 0.75 * min(u - 2, 5) * ease((46 - XX) / 8)
    st = np.clip(np.round(st / 1.9) * 1.9, 0, 9.5)
    cover = np.where(rough > 0.5, 1.0, np.where(rough > 0.3, 0.55, 0.0))
    for _ in range(3):                                          # no pinholes, no lone specks
        full = (cover == 1).astype(int)
        near = np.roll(full, 1, 0) + np.roll(full, -1, 0) + np.roll(full, 1, 1) + np.roll(full, -1, 1)
        ring = near + sum(np.roll(np.roll(full, a, 0), b, 1) for a in (-1, 1) for b in (-1, 1))
        cover = np.where((near >= 3) | (ring >= 5), 1.0, np.where((near == 0) & (cover < 1), 0.0, cover))
    # where powder has only just arrived and is still thin, it starts as a soft lilac edge
    cover = np.where((rough < 1.8) & (plume(art, u - 1, L)[0] < 0.12), np.minimum(cover, 0.55), cover)
    c = colours('ut_wasatch_plume', np.where(cover < 1, np.minimum(st, 1.9), st))        # a lilac edge, never grey
    a = cover[..., None] * 0.96
    im[...] = im * (1 - a) + c * a
    z = 1.0 if art else 0.68
    for i, (born, much) in enumerate(SPRAY):                    # single grains thrown clear of the fan
        age = u - born
        if not 0.4 < age < 3.6:
            continue
        x, y = place(art, born)
        side = strength(born)[1]
        go = 1 - math.exp(-age / 1.0)
        h = [float(_hash(i, j, 101)) for j in range(2)]
        gx = int(round(x + side * z * much * (9 + 15 * h[0]) * go - 0.4 * age))
        gy = int(round(y - z * much * (14 + 13 * h[1]) * go + 0.5 * age ** 2))
        if 0 <= gx < N and 0 <= gy < N and thick[gy, gx] < 0.25:
            im[gy, gx] = im[gy, gx] * 0.25 + arr('#FFF0CC') * 0.75


# ---- the rest of the living things

def spindrift(im, art, u, L):
    """Snow blown off the ridge's two right summits to the left, while the skier is away."""
    g = float(ease((u - 5) / 4.0) * ease((19 - u) / 4.0))
    if g <= 0:
        return
    z = 1.0 if art else 0.62
    for (tx, ty, top) in RIDGE[art]:
        if not top or tx < 30:
            continue
        for y in range(int(ty) - 3, int(ty) + 4):
            for i in range(1, int(13 * z) + 1):
                x = int(tx) - i
                off = abs(y - (ty - 0.10 * i)) / (0.8 + 0.14 * i)
                if not (0 <= x < N and 0 <= y < N) or off > 1 or L['part'][y, x] != 0:
                    continue
                w = float(vn(x + 1.4 * u, y, 3.2, 95))
                a = g * 0.8 * (1 - off ** 2) * (1 - i / (13 * z + 1)) * float(ease((w - 0.15) / 0.5 + max(0, 1 - i / 5)))
                im[y, x] += (arr('#BCC0F4') - im[y, x]) * a


CLUMP = {True: (52, 33, 12), False: (54, 38, 12)}             # from where a clump drops, and at which pose


def clump(im, art, u, L):
    """A clump of snow slips off a bough of the near fir, falls through the tree's shade and bursts into dust."""
    x, y, at = CLUMP[art]
    k = u - at
    if not 0 <= k <= 7:
        return
    fall = [0, 2, 7, 14, 20][min(k, 4)] * (1 if art else 0.8)
    if k <= 4:
        bits = [(0, 0), (1, 0), (0, 1), (1, 1), (-1, 1)] if k < 3 else [(0, 0), (1, 1), (-1, 0), (0, 1), (-1, -2), (1, -3)]
        for dx, dy in bits:
            yy = int(round(y + fall + dy))
            if 0 <= yy < N:
                im[yy, x - k // 2 + dx] = arr(ramp('ut_wasatch_snow', 7.4 if dy <= 0 else 5.4))
    if k >= 3:
        cx, cy = x - 2 - 0.5 * k, y + [0, 0, 0, 12, 20, 21, 21, 21][k] * (1 if art else 0.8)
        a = {3: 0.4, 4: 0.75, 5: 0.65, 6: 0.4, 7: 0.2}[k]
        r = ((XX - cx) / (1.5 + 0.7 * (k - 2))) ** 2 + ((YY - cy) / (1.3 + 0.2 * k)) ** 2
        m = (a * np.clip(1.2 - r, 0, 1) * (0.6 + 0.6 * vn(XX, YY, 1.8, 99)))[..., None]
        im[...] = im * (1 - m) + arr(ramp('ut_wasatch_plume', 2.0)) * m


# ice crystals in the air: column, row, the pose each glints at
GLINTS = {True: [(6, 30, 12), (18, 35, 17), (36, 38, 14), (11, 48, 19), (30, 30, 10), (47, 45, 18), (22, 53, 15), (3, 41, 16)],
          False: [(6, 43, 12), (17, 45, 17), (34, 46, 14), (11, 54, 19), (45, 51, 18), (22, 57, 15)]}


def glints(im, art, u):
    for x, y, at in GLINTS[art]:
        a = max(0.0, 1 - abs(u - at) / 2.5)
        if a:
            im[y, x] += (arr('#FFF6DC') - im[y, x]) * a


def land(art):
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
    before = im.copy()
    ridge(im, art)
    on, tone = slope(art)
    tone = shade(art, tone)
    part = np.any(im != before, axis=2).astype(int)
    part[on] = 2
    return dict(im=im, on=on, tone=tone, part=part, line=line_in(art), grains=grains(art), when=vn(XX, YY, 5, 33))


_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = land(art)
    return _STILL[art]


def frame_at(p, art):
    L = still(art)
    u = when(p % BEATS)
    im = L['im'].copy()
    spindrift(im, art, u, L)
    tone = lay_line(L['tone'], art, u, L)
    im[L['on']] = colours('ut_wasatch_snow', whole(tone))[L['on']]
    for i, spec in enumerate(FIRS[art][:2]):
        fir(im, spec, 11 + i)
    behind = im.copy()
    lay_plume(im, art, u, L)
    skier(im, art, u, L)
    top = np.round(curve(TOP[art]))
    if u == FIRST:                                              # coming over the top: hidden below its edge
        im[~L['on']] = np.where((YY < top - 6)[~L['on']][:, None], behind[~L['on']], im[~L['on']])
    glints(im, art, u)
    fir(im, FIRS[art][2], 21)
    clump(im, art, u, L)
    if not art:                                                 # the clock's space stays still
        calm = (XX >= 9) & (XX <= 55) & (YY <= 28)
        im[calm] = L['im'][calm]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'powder')


if __name__ == '__main__':
    skies = {'morning': sky_stops(False)[:3]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
