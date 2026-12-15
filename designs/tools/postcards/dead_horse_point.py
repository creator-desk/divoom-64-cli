"""dead-horse-point: the canyon under Dead Horse Point at sunset, third of the Utah series.

The picture. From the rim, the land falls away bench after bench. Far tablelands stand against a sky of violet, rose
and gold; below them a long headland of red rock catches the last sun on the sides that face it, low on the left; and
under the line where the sun stops, cliff and slope go down by turns through plum into blue-violet. At the bottom, in a
cut of its own, the Colorado River comes out from behind a butte, thin and far, bends back round a low point of land and
leaves behind our own ledge: a narrow mirror of the evening sky, lavender and rose with one touch of gold. In the near
corner a ledge of pale sandstone, with a little snow left on it and a twisted juniper leaning over the gulf.

Something alive. A golden eagle sails once round its circle in a loop: across the near side, away to the right, small
along the far side, and back toward us. Meanwhile the shadow creeps up the headland and eases back, a gleam slides down
the river, and a breath of wind leans the juniper's clumps, one and then the other.

The canyon is a small height model (`land`): the height of each place follows from how near it is to the valley's lowest
line, by a stair of cliffs and slopes of unlike height, with side canyons from smooth noise. `look` finds what each third
of a pixel sees of it from the rim, and `canyon` gives each pixel the one thing it shows most of, in a whole step of a
ramp, so that the edges stay crisp. The river is laid over it by hand (`COURSE`), with the cut it lies in.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the eagle over the headland, wings spread, coming round.

The face. The horizon sits lower, at row 40, so that the clock and the date have still violet sky and the eagle, drawn
smaller, circles under them against the bright band of the sunset.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dead-horse-point'
FRAMES, SPEED = 48, 200
META = {"title": "Dead Horse Point", "category": "nature",
        "description": "A golden eagle circles over the canyon at Dead Horse Point as the sun goes down and the Colorado "
                       "River shines far below. #utah #deadhorsepoint #pixelart"}
TEXT = ('#FFFAF0', '#FFD884')               # the series' pair

# The series' ramps (from delicate_arch_snow.py), and this canyon's own shade: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'ut_dawn': pk.make_ramp(['#1E1650', '#42257A', '#843C8C', '#D05C84', '#F8906C', '#FFC874', '#FFEDB4']),
    'ut_rock': pk.make_ramp(['#34183E', '#642444', '#9C3438', '#D0502C', '#F0782C', '#FFA848', '#FFDC90']),
    'ut_pink': pk.make_ramp(['#48264E', '#82405A', '#C0605C', '#E68A6A', '#F8B088', '#FFD0AC', '#FFECD4']),
    'ut_snow': pk.make_ramp(['#363C80', '#5A68B4', '#8698D8', '#BCC4EC', '#F0DEE4', '#FFF2E0', '#FFFCF2']),
    'ut_juniper': pk.make_ramp(['#0A1E2C', '#14363A', '#235040', '#447048', '#7E9A54', '#C0C878']),
    'ut_far': pk.make_ramp(['#2A2C6C', '#444A94', '#6A70B4', '#9498CC', '#BCBCE0', '#E4DCEE']),
    # this canyon in shade: blue-violet at the bottom, plum on the cliffs, mauve where the sky lights a bench
    # the river in shade, a mirror of the evening sky: lavender-blue, pale rose, and gold where it faces the sunset
    'ut_river': pk.make_ramp(['#5C54A0', '#7C74C0', '#A498D8', '#CCB0DC', '#ECC4D0', '#FFD8A8', '#FFE9B4']),
    'ut_gulf': pk.make_ramp(['#1E1848', '#33245E', '#4E3272', '#704482', '#965C92', '#BC7C9E']),
})
DAWN_TEXT_MAX = 3.6                         # behind the text the sky stays at or under this step of ut_dawn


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


def along(pts, x):
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


YY, XX = np.mgrid[0:N, 0:N].astype(float)

# ---- the sky


def sky(art):
    """Violet overhead, rose, coral, and gold low on the left where the sun is going down."""
    s = ([(0, 3.6), (5, 5.0), (12, 6.2), (18, 7.3), (23, 8.4), (63, 8.8)] if art else
         [(0, 0.8), (14, 2.2), (25, 3.5), (28, 4.9), (32, 6.0), (37, 7.4), (43, 8.6), (63, 8.6)])
    st = np.interp(YY, [a for a, _ in s], [b for _, b in s])
    lean = -0.018 * (XX - 24) * np.clip(YY / 20, 0, 1) if art else -0.02 * (XX - 24) * np.clip((YY - 26) / 5, 0, 1)
    return colours('ut_dawn', np.round((st + lean) * 3) / 3)


# ---- the canyon: a small height model, seen from the rim

# from where it is seen: the row of the horizon, the column ahead, the focal length in pixels, how deep the gulf is drawn
VIEW = {True: (22.0, 31.0, 62.0, 1.0), False: (40.5, 32.0, 54.0, 0.60)}
EYE = 1.0
# the valley's lowest line over the plan, (x, z): it swings round the foot of a long headland (the water itself: COURSE)
VALLEY = [(70, 70), (40, 52), (24, 43), (12, 36), (5, 31), (-1, 27.6), (-5.6, 26.4), (-9, 27.8), (-12.5, 32), (-17, 38),
         (-34, 43), (-60, 45)]
# the land's height by its nearness to that line: cliff and slope by turns, no two alike
STAIR = [(0, -15), (0.7, -14.8), (1.7, -13.8), (1.8, -12.2), (3.4, -11.9), (4.9, -10.2), (5.0, -7.6), (7.0, -7.2),
         (8.8, -5.2), (8.9, -4.2), (10.2, -4.0), (11.8, -2.6), (11.95, 0.2), (18, 0.4), (20, 1.4), (20.2, 4.0), (300, 4.2)]
# the tablelands that stand up behind: from and to (x, z), half as wide as, their tops
TABLES = [((14, 66), (70, 72), 7.0, 8.4), ((-34, 74), (-30, 75), 2.6, 6.0), ((-70, 84), (-52, 84), 6.0, 4.0)]
SUN = (-0.90, -0.43)                        # toward the sun over the plan: low on the left, a little behind us
DUSK = -6.6                                 # the height below which the canyon lies in shadow
BUTTE = (5.4, 23.0)                         # where a near butte stands
SEED = 59
GRID, SUB = 0.125, 3


def spline(pts, n=10):
    """A smooth line through points (Catmull-Rom)."""
    p = np.array([pts[0]] + pts + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


def land():
    """The plan: {h: height, face: 1 where the ground falls toward the sun, steep, butte: 1 on the near butte}."""
    gx, gz = np.arange(-70, 70, GRID), np.arange(6, 120, GRID)
    x, z = np.meshgrid(gx, gz)
    d = np.full(x.shape, 1e9)
    way = spline(VALLEY)
    for (ax, az), (bx, bz) in zip(way, way[1:]):
        dx, dz = bx - ax, bz - az
        t = np.clip(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz + 1e-9), 0, 1)
        d = np.minimum(d, (x - ax - t * dx) ** 2 + (z - az - t * dz) ** 2)
    d = np.sqrt(d)
    # side canyons and spurs wander the walls away from the river
    o = d + np.clip(d / 5, 0, 1) * (10 * (vn(x, z, 12, SEED) - .5) + 5 * (vn(x, z, 5, SEED + 1) - .5)
                                    + 1.25 * (vn(x, z, 2, SEED + 2) - .5))
    o = np.where(d < 1.0, d, np.maximum(o, .85))
    near = (np.interp(z, [0, 12, 17, 21, 24, 26, 28], [7.0, 5.4, 3.8, 2.2, -1.5, -1.2, 60])     # our side stays low
            + 2.4 * (vn(x, z, 4, 95) - .5) + 0.8 * (vn(x, z, 1.5, 78) - .5))
    # but for one butte on it, behind which the river comes out
    butte = 7.2 - 1.25 * np.hypot((x - BUTTE[0]) / 1.7, z - BUTTE[1]) + 1.6 * (vn(x, z, 2.6, 97) - .5)
    butte = np.where(z < 28, butte, -9)
    o = np.minimum(o, near)
    stands = butte > np.maximum(o, .8)
    o = np.maximum(o, butte)
    h = np.interp(o, [a for a, _ in STAIR], [b for _, b in STAIR])
    for (ax, az), (bx, bz), half, tall in TABLES:
        t = np.clip((x - ax) / (bx - ax), 0, 1)
        away = np.hypot(x - ax - t * (bx - ax), z - az - t * (bz - az)) + 4.0 * (vn(x, z, 6, 80) - .5) - half
        h = np.maximum(h, np.interp(away, [-.5, 0, .4, 4, 4.1], [tall, tall - .2, 1.6 + .2 * tall, -1, -99]))
        o = np.where(away < 4, np.minimum(o, 60 - away), o)
    dz, dx = np.gradient(o, GRID)
    face = (-dx * SUN[0] - dz * SUN[1]) / (np.hypot(dx, dz) + 1e-6)
    hz, hx = np.gradient(h, GRID)
    return gx, gz, dict(h=h, face=face, steep=np.hypot(hx, hz), butte=stands * 1.0)


_LAND = []


def look(art):
    """What each third of a pixel sees of the land: its fields, its distance z, and whether it sees any."""
    if not _LAND:
        _LAND.append(land())
    gx, gz, fields = _LAND[0]
    row0, col0, f, deep = VIEW[art]
    c = (np.arange(N * SUB) + .5) / SUB
    cc, rr = np.meshgrid(c, c)
    g = {k: np.zeros(cc.shape) for k in (*fields, 'z', 'x')}
    hit, z = np.zeros(cc.shape, bool), 8.0
    while z < 118:
        x, y = (cc - col0) / f * z, EYE - (rr - row0) / f * z / deep
        i = min(int((z - gz[0]) / GRID), len(gz) - 1)
        j = np.clip(((x - gx[0]) / GRID).astype(int), 0, len(gx) - 1)
        new = ~hit & (fields['h'][i][j] >= y)
        for k, m in fields.items():
            g[k][new] = m[i][j][new]
        g['z'][new], g['x'][new] = z, x[new]
        hit |= new
        z += max(.06, z * .0025)
    g['hit'] = hit
    return g


def canyon(art, g, climb=0.0):
    """The canyon's colours when the shadow has climbed by `climb`: (where it is, where the near butte is, im).
    Each pixel takes the one thing it shows most of (cliff, slope or bench, in the sun or not), in a whole step."""
    h, face = g['h'], g['face']
    kind = np.select([~g['hit'], g['steep'] > 2.2, g['steep'] > .35], [0, 2, 3], 4)               # 2 cliff, 3 slope, 4 bench
    line = DUSK + climb + 1.0 * (vn(g['x'], g['z'], 6, 9) - .5)
    line = line + 30 * ((g['z'] < 26.5) | ((g['x'] < -13) & (g['z'] < 40)))           # our own rim shades our side
    sun = ((h > line) & (face > 0.12) & (kind > 1) & (kind < 4)) | ((kind == 4) & (h > line + 1.2))
    rose = ~sun & (kind > 1) & (kind < 4) & (h > line - 0.7) & (face > 0.3)
    up = (h + 15) / 16
    code = kind * 3 + np.where(sun, 2, np.where(rose, 1, 0))
    tone = np.choose(np.minimum(code, 14), [
        0 * h, 0 * h, 0 * h, 0 * h, 0 * h, 0 * h,
        0.4 + 3.6 * up + 1.3 * face, 1.6 + 1.6 * face, 4.8 + 3.4 * face,
        1.8 + 4.4 * up + 1.4 * face, 1.4 + 1.6 * face, 3.6 + 3.0 * face,
        3.6 + 4.6 * up, 3.6 + 4.6 * up, 5.0 + 0 * h])
    cut = lambda a: a.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, SUB * SUB)        # noqa: E731
    code, tone, z = cut(code), cut(tone), cut(g['z'])
    count = np.stack([(code == k).sum(-1) for k in range(15)], -1)
    k = count.argmax(-1)
    same = code == k[..., None]
    tone, z = (tone * same).sum(-1) / same.sum(-1), (z * same).sum(-1) / same.sum(-1)
    im = colours('ut_gulf', np.round(tone * 2) / 2)
    for codes, name in (((8,), 'ut_rock'), ((7, 10, 11, 14), 'ut_pink')):
        m = np.isin(k, codes)
        im[m] = colours(name, np.round(tone))[m]
    half = k % 3 == 1                                           # the sun's edge: rose, on its way to violet
    im[half] = im[half] * .7 + arr(ramp('ut_gulf', 3)) * .3
    haze = arr(ramp('ut_dawn', 5.6)) * .55 + arr(ramp('ut_far', 6)) * .45
    a = np.clip((z - 30) / 75, 0, .62)
    im = im * (1 - a[..., None]) + haze * a[..., None]
    return k >= 3, cut(g['butte']).mean(-1) > .5, im


# ---- the river at the bottom of it

# its way over the picture, (column, row, how wide): thin and flat where it comes out from behind the near butte, round the
# foot of a low point of land on the left, then wider toward us until our own ledge hides it
COURSE = {True: [(44, 45.4, .9), (37, 46.0, .9), (32, 47.8, 1.0), (27, 48.0, 1.0), (21, 50.4, 1.0), (15.5, 50.4, 1.2),
                 (10, 52.6, 1.5), (8.4, 55.6, 1.9), (12, 57.6, 1.7), (18, 57.8, 1.8), (23, 59.4, 2.1), (29, 59.6, 2.1),
                 (34, 61.4, 2.4), (44, 62.8, 2.5)],
          False: [(41, 52.6, .9), (36, 52.8, .9), (31, 54.4, 1.0), (26, 54.4, 1.0), (20, 55.5, 1.0), (15, 55.5, 1.1),
                  (9.6, 57.4, 1.5), (9.4, 59.4, 1.8), (14, 60.6, 1.6), (20, 60.4, 1.7), (26, 61.6, 2.0), (33, 61.8, 2.0),
                  (46, 63.8, 2.2)]}
# a knoll on the point of land, which hides a little of the far arm: the top row of each column, from the first on
KNOLL = {True: (21, [49, 48, 48, 47, 48, 48]), False: (22, [54, 53, 53, 54, 54])}
BANK = '#2C4652'


def river(art, butte):
    """{water: how far along it each of its pixels lies (0..1), under: the cut it lies in, (column, row) to colour}."""
    way = spline(COURSE[art], 24)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(way[:, :2], axis=0).T))])
    run /= run[-1]
    sub = (np.arange(5) + .5) / 5
    at = np.full((N, N), -1.0)
    for y in range(44, N):
        for x in range(N):
            px, py = np.meshgrid(x + sub, y + sub)
            d = np.hypot(px[..., None] - way[:, 0], py[..., None] - way[:, 1])
            best = (d - way[:, 2] / 2).argmin(-1)
            inside = np.take_along_axis(d - way[:, 2] / 2, best[..., None], -1)[..., 0] < 0
            if inside.mean() >= .42:
                at[y, x] = run[int(np.median(best[inside]))]
    x0, tops = KNOLL[art]
    knoll = {(x0 + i, y): 5.6 if y == top else 3.6 if i < 2 else 1.8
             for i, top in enumerate(tops) for y in range(top, max(tops) + 3)}
    for x, y in knoll:
        at[y, x] = -1
    turn = run[int(way[:, 0].argmin())]                         # where the bend is: the far arm before it, the near one after
    at[(at >= 0) & (at < turn) & butte] = -1
    water, under = at >= 0, {}
    for y, x in zip(*np.nonzero(water)):
        far = at[y, x] < turn
        # above it the wall of the cut: on the far arm a dark cliff; on the near one the point's bank, cliff and rim
        for up, c in enumerate([0.0] if far else [BANK, BANK if x < 17 else 0.2, 0.2], 1):
            if not water[y - up, x]:
                under.setdefault((x, y - up), c)
            else:
                break
        if y + 1 < N and not water[y + 1, x]:
            under[(x, y + 1)] = 5.0 if far else 4.6            # below it the point's flat top, or the brow of our side
    for y, x in zip(*np.nonzero(water)):                        # and the outer wall of the bend
        if x < 14 and not water[y, :x].any():
            under[(x - 1, y)], under[(x - 2, y)] = 0.0, 0.8
    for x, y in list(under):                                    # the butte stands in front of the far arm's cut
        near = max(at[min(N - 1, y + 1), x], at[y - 1, x]) >= turn
        if water[y, x] or (butte[y, x] and not near):
            del under[x, y]
    under.update(knoll)
    return dict(water=at, under=under)


# ---- our rim: a ledge of pale sandstone in the near corner, with a twisted juniper leaning out over the gulf

LEDGE = {True: [(35, 64), (37, 61.6), (41, 60.4), (43, 58), (49, 57.2), (52, 55.6), (58, 55.2), (64, 54)],
         False: [(38, 64), (40, 62), (44, 61.4), (46, 59.6), (51, 59), (54, 57.4), (59, 57), (64, 56)]}
# d, m, l, g the foliage from shade to the sun's side; t, w, p the trunk, dark, weathered and sunlit; s, u snow
JUNIPER = {True: [
    '.........gg.ll.......',
    '..w.....glmlmmd......',
    '..w....glmmdmmmd.....',
    '.gl.w..lmmdmmdmmd....',
    'glmlw.glmdmmddmdd....',
    'lmmmdlmmddmdwddd.ll..',
    'mmdmmd.ddd.dwt..glmd.',
    '.ddmddw...wwt..glmmmd',
    '..dd..pw..wt.glmmdmdd',
    '.......ppwwt..dmmddd.',
    '...gl...pwwtt..dtdd..',
    '..lmmd..ppwt..wt.....',
    '...ddwwppwtt.wt......',
    '......pwpwwtwt.......',
    '........pwtwt........',
    '........ppwt.........',
    '.......ppwwt.........',
    '.......pwwttt........',
    '......ppwwwttt.......'], False: [
    '......gl.l.....',
    '.w...glmmmd....',
    '.gl.glmmdmmd...',
    'glmmlmmdmddd...',
    'mmdmdddwtd.gl..',
    '.dd.w.wt..lmmd.',
    '.....wpwt.mmddd',
    '......pwt..wd..',
    '..gl..pwt.wt...',
    '..mmdwpwtwt....',
    '......pwtt.....',
    '.....ppwt......',
    '.....pwwtt.....']}
# the snow that is left on the ledge: from which column, how deep in each
SNOW = {True: [(44, [1, 2, 2, 2, 1]), (57, [1, 2, 3, 3, 3, 2, 2])], False: [(46, [1, 2, 2, 1]), (59, [1, 2, 2, 2, 2])]}
ROOT = {True: (43, 38), False: (49, 46)}                   # the sprite's left column and top row
INKS = {'d': ('ut_juniper', 1.0), 'm': ('ut_juniper', 3.2), 'l': ('ut_juniper', 6.2), 'g': ('ut_juniper', 9.0),
        't': ('ut_rock', 0.6), 'w': ('ut_pink', 1.8), 'p': ('ut_pink', 6.0)}


def rim(im, art):
    """The ledge: a sunlit brow, then thick beds with a dark seam between them, each step's left face in the sun."""
    tops = [int(round(float(along(LEDGE[art], x)))) for x in range(N + 1)]
    for x in range(LEDGE[art][0][0], N):
        for y in range(tops[x], N):
            d = y - tops[x]
            seam = y - (LEDGE[art][0][1] - 3.5 - 0.07 * (x - 40) + 1.4 * float(vn(x, 0, 5, 91)))
            st = 5.0 - 0.3 * d + 1.6 * (float(vn(x, 2.2 * y, 4.5, 90)) - .5)
            if d == 0:
                st = 7.6
            elif y <= tops[x - 1]:
                st = 6.4
            elif 0 <= seam < 1:
                st = 1.4
            elif -1 <= seam < 0:
                st -= 1
            im[y, x] = arr(ramp('ut_pink', round(st)))
    for x0, depths in SNOW[art]:
        for x, deep in enumerate(depths, x0):
            for d in range(deep):
                im[tops[x] + d, x] = arr(ramp('ut_snow', 8.6 if d == 0 else 4.6 if d == deep - 1 else 6.8))


def juniper(im, art, stir=0):
    """The tree; a breath of wind (stir 1, then 2) leans its left clump, then its crown, one pixel to the right."""
    x0, y0 = ROOT[art]
    split = 9 if art else 7
    for j, row in enumerate(JUNIPER[art]):
        for i in reversed(range(len(row))):
            ch = row[i]
            if ch in 'dmlg' and (stir == 1 and i < split or stir == 2 and i >= split and j < 5):
                i += 1
            if ch in INKS and 0 <= x0 + i < N and y0 + j < N:
                im[y0 + j, x0 + i] = arr(ramp(*INKS[ch]))


# ---- the golden eagle

# Its sixteen poses round one circle, seen a little from above, drawn row by row ('/' ends a row): from the near left
# (0) across the near side, away on the right, small along the far side, and back toward us (15). b, t the dark body and
# tail, f the wing, n the paler flight feathers, h the golden nape, k the bill. 'small' is the face's eagle.
EAGLE = {
    'near': [
        '................nn/...............nnf/..............nnnf/.............nnnff/.............nnff./.........'
        '...nnfff./......tt...nnnff../.....tttt.fnnfff../.....tttbbfffff.../.......bbbbfff..../.......fbbbbb.....'
        '/.....nnnfbbbbh..../....nnnfffbbhh..../..nnnnfff....k..../.nnnffff........../nnffff............',
        '..............nn/.............nnn/............nnnf/............nnnf/...........nnnff/..........nnnfff/..'
        '........nnnff./.....t...nnnfff./....ttt..nnfff../...tttbbbffff.../....ttbbbbbff.../......fbbbbb..../....'
        '.nnfbbbbhh../....nnnfffbbhk../...nnnfff....k../.nnnnfff......../nnnnfff........./nnfff...........',
        '..........nnn/.........nnnf/.........nnnf/.........nnff/........nnnff/.......nnnfff/.......nnnff./......'
        'nnnfff./..tt..fnnfff./.tttbbfffff../.tttbbbbbf.../....bbbbbbb../...nffbbbbhh./...nnnffbbhhk/..nnnfff....'
        './.nnnfff....../nnnfff.......',
        'nn.........../nnf........../nnff........./nnnff......../nnnff......../.nnfff......./.nnnfff....../.nnnff'
        'f....../..nnnff....../..nnnffbbhhk./...ffbbbbbh../...bbbbbbb.../tttbbbbbff.../tttbbbfnfff../.tt...nnnfff'
        './......nnnnfff/.......nnnnff',
        '.n................/nnf.............../nnnf............../nnnff............./.nnnff............/..nnfff..'
        '........./..nnnfff........../...nnfff........../...nnnfff..hk...../....nnnffbbhh...../.....nfbbbbb......'
        '/......bbbbb......./....tbbbbbfff...../...ttbbbfnnfff..../...tttt.nnnnfff.../....tt....nnnfff../........'
        '...nnnnff./.............nnnnn',
        'n................../nf................./nnf................/nnnff............../.nnfff............./..nn'
        'fff............/...nnfff..hh......./...nnnffbbhh......./....nnffbbb......../.....ffbbbff......./......bb'
        'bbfffff..../....ttbbbfnnffff.../....tttt..nnnnnfff./.....tt.....nnnnnnn/................nn.',
        'nf.................../.nff................./.nnfff.............../..nnnff..hh........../...nnnfffbh.....'
        '...../.....nnfbbb........../......nfbbbffffff..../........bbbfnffffffff/........bb.nnnnnnnnnn/.......ttt'
        '........n../........tt...........',
        'n................../.nff...hh........../..nfff.hh........../...nnffbbbffffffffn/.....nnbbbfffnnnnnn/....'
        '...bbbfnnnnn.../........bb........./........ttt........',
        '....h......fffnn/f...hh..ffffnnn./.nffbbbfffnnnn../..nnnbbbfnnn..../.....bbbb......./.......bbt....../..'
        '......tt......',
        '........fnn/.....fffnn./kh..fffnn../hbbbfnnn.../fbbbbfn..../..bbbbt..../....bbtt...',
        '.......fn/......fnn/....fffnn/h..fffnn./hbbbfnn../fbbbbb.../..bbbbtt./......tt.',
        'nn......../fnn......./ffnnn...../.ffnnn..tt/..fffbbbb./...bbbbbn./..hbbbb...',
        '.n.........../fnnn........./.fnnn......../..ffnnn..ttt./...fffnbbbnnn/....ffbbbbf../....hhbbb..../....kh'
        'b......',
        'fnnnn.....ttt.../.ffnnnnn..btt.nn/...fffnnfbbbnnf./....ffffbbbff.../.......hbbb...../.......hh......./..'
        '.....k........',
        '...........tt....nn/..........ttt..nnf./nnn.......bbnnnnf../nnnnnnnnnfbbffff.../.ffffffffbbbff...../....'
        'fffffbbb......./.........hh......../.........k.........',
        '................n..n/.................nnn/................nnnf/.........tttt.nnnff./.........ttt.nnnff..'
        '/.........tbbfnfff.../........nfbbbfff..../....nnnnnfbbbf....../nnnnnnnfffbbb......./.nnffffff.bhh......'
        './nn.........hk.......',
    ],
    'small': [
        '...........nn/..........nnf/..........nff/.........nnf./.....t..nnff./....tttfnff../....tbbbff.../.....f'
        'bbb..../...nnnfbbh.../..nnfff..h.../nnnfff......./.f...........',
        '..........nn/.........nnf/........nnf./........nnf./.......nnff./...t..nnff../..ttt.fnff../..ttbbbff.../'
        '....bbbbb.../...nnfbbhh../..nnff..hk../nnnfff....../nnff........',
        '.......nnf/.......nnf/......nnff/......nnf./.....nnff./.....nnff./.tt.fnff../.ttbbbff../...bbbbb../..nnf'
        'bbhh./..nnff..../.nnff...../nnff......',
        '.nf......../nnf......../.nnf......./.nnff....../.nnff....../..nnff...../..nnff..h../...ffbbbh../...bbbbb'
        '.../.ttbbbff.../.ttb.nnff../......nnff./.......nnff',
        'n.........../nf........../nff........./nnff......../.nfff......./.nnff......./..nnff.hk.../..nnfbbh..../'
        '...fbbbf..../.ttbbbfff.../..tt.nnnff../......nnnff./........nnnf',
        'nf............/nnf.........../.nnf........../..nff........./..nnff.hh...../...nnfbb....../....fbbbf.....'
        '/....tbbffff.../...ttb.nnnnff./....tt....nnnn',
        'nf............./.nff.........../.nnff.hh......./...nnfbb......./....nbbfffff.../.....bbfnnnnfnn/.....tt.'
        '.nnnnn./......t........',
        'nff.hh......./.nnfbb.fffffn/...nbbffnnnnn/.....bbnn..../.....tt......',
        '...h...fffn/nffbbfffnn./.nnbbbnn.../....bb...../.....tt....',
        '......fn/....ffn./hbbfnn../fbbbn.../..bbtt..',
        '....fnn/...ffn./hbffnn./fbbbn../..bbbt.',
        '.n....../fnn...../.fnn..../..fnnbtt/..hbbbb./..hbb...',
        'nnn....../.fnn...t./..ffnbbtn/...fbbbf./...hbb...',
        'fnnn...tt../.ffnnnbbnnn/...fffbbf../.....hb....',
        '........t...n/.......tt.nnf/nnnnnnfbbnff./.ffffffbbf.../......hb...../......hh.....',
        '.............nn/............nnf/.......tt..nnf./......tttnnff../.......bbfff.../...nnnnbbb...../nnnnffff'
        'bb...../..ffff..hh.....',
    ],
}
PLUME = {'b': '#22121F', 't': '#2C1826', 'f': '#321C28', 'n': '#482A30', 'h': '#E8A444', 'k': '#22121F',
         'a': '#B4602C'}                                        # the nape on the face, against a golden sky
CIRCLE = {True: ('near', 33.0, 8.4, 17.0, 1.0), False: ('small', 31.0, 35.2, 16.0, 1.2)}    # its middle, its half axes


def eagle(im, art, p):
    """One turn of the circle in a loop, a pose every second beat, whole pixels all the way."""
    size, cx, cy, rx, ry = CIRCLE[art]
    turn = 270 + 360 * p / BEATS                                # 0 is the near side, flying right
    rows = EAGLE[size][int((turn + 67.5) // 22.5) % 16].split('/')
    body = [(i, j) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch == 'b']
    x0 = int(round(cx + rx * math.sin(math.radians(turn)) - np.mean([i for i, _ in body])))
    y0 = int(round(cy + ry * math.cos(math.radians(turn)) - np.mean([j for _, j in body])))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in PLUME and 0 <= x0 + i < N and 0 <= y0 + j < N:
                im[y0 + j, x0 + i] = arr(PLUME['a' if ch == 'h' and not art else ch])


# ---- what changes

CLIMB, LEVELS = 2.4, 8                                          # how far the shadow climbs, and in how many drawings


def shadow(p):
    """How far up the shadow has climbed at pose p, 0..1: it creeps up, holds and eases back."""
    return float(ease((p - 5) / 9.0) * (1 - ease((p - 19) / 10.0)))


def shine(at, p):
    """The river's tone at the places `at` along it: lavender far off, rose nearer, and one short gleam of gold, which
    starts on the bend, slides down the near arm, and comes round again along the far one."""
    g = (0.62 + 1.4 * float(ease(p / BEATS))) % 1.4 - .2
    return 2.6 + 2.2 * at + 4.4 * np.exp(-((at - g) / .075) ** 2)


STIR = {10: 1, 11: 1, 12: 1, 17: 2, 18: 2, 19: 2}              # the poses when a breath of wind leans a clump


_STILL = {}


def stills(art):
    if art not in _STILL:
        g = look(art)
        views = [canyon(art, g, CLIMB * i / (LEVELS - 1)) for i in range(LEVELS)]
        _STILL[art] = views, river(art, views[0][1])
    return _STILL[art]


def frame_at(p, art):
    im = sky(art)
    u = shadow(p) * (LEVELS - 1)
    i = min(int(u), LEVELS - 2)
    views, cut = stills(art)
    (on, _, a), (_, _, b) = views[i], views[i + 1]
    c = a + (b - a) * (u - i)
    im[on] = c[on]
    for (x, y), tone in cut['under'].items():
        im[y, x] = arr(tone if isinstance(tone, str) else ramp('ut_gulf', tone))
    wet = cut['water'] >= 0
    im[wet] = colours('ut_river', shine(cut['water'], p))[wet]
    rim(im, art)
    juniper(im, art, STIR.get(p, 0))
    eagle(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'canyon')


if __name__ == '__main__':
    rows = [(y, hexc(sky(False)[y, 30])) for y in range(0, 28)]
    skies = {'dusk': rows[:26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies,
                                 keep={c for _, c in rows[::2]} | {PLUME['h'], PLUME['a']})
    pk.finish(problems, code)
