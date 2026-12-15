"""bryce-hoodoos-snow: Bryce Canyon, in the Utah series.

The picture. First light in winter, from the rim of the amphitheatre. A tall fin of joined hoodoos stands close at the
left and steps down into the bowl; behind it slim spires crowd in ranks, each rank a wall whose crest breaks into
knobbly columns and whose foot spreads into a fluted skirt. The sun is low on the right: crowns and right sides are
orange and gold, and the sides turned away are hot pink, lit by the next wall, down to plum in the cracks. Fresh snow
lies on the crowns and near ledges and fills the gullies, blue in the shade with a few warm streaks. Dark snowy pines
give the scale. Beyond is a level line of pink and white cliffs under a dawn sky: gold and rose below, deep blue above.

Something alive. A loose flock of eight pinyon jays crosses once from left to right, out from behind the near fin and
over the far cliffs, each with its own wingbeat. While they are away the sunlight moves down the ranks from the
farthest to the nearest and eases back, a dusting of snow slips off one spire and later gathers again, and thin mist
drifts in the gullies.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the flock in the middle of the picture.

How the rock is made. A fin is a list of spires (FINS). Each is solved as a turned column with knobs and necks that
widens downward until it meets its neighbours (`fin`); the column's own roundness gives the tone, in whole half steps,
so the shapes stay crisp. The near fin's spires follow drawn outlines (OUTLINES).

The face. The ranks are drawn again for the lower half, the far cliffs' top at row 28, with tall spires only in the
side columns, and the clock and the date sit on still sky. The flock keeps below row 28 there.

The ut_ ramps are the series'; ut_bryce_ ones are this design's.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bryce-hoodoos-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Bryce Canyon", "category": "nature",
        "description": "First light sets Bryce Canyon's snow-dusted hoodoos glowing orange and pink as a flock of "
                       "pinyon jays crosses. #utah #brycecanyon #pixelart"}
# the series' pair: a warm white clock and a honey-gold date
TEXT = ('#FFFAF0', '#FFD884')

pk.register_ramps({
    # the series' ramps, as the opener sets them
    'ut_sky': pk.make_ramp(['#0A1C5C', '#10348A', '#1C54B4', '#3C84D8', '#80B8F0', '#CCE4FA']),
    'ut_dawn': pk.make_ramp(['#1E1650', '#42257A', '#843C8C', '#D05C84', '#F8906C', '#FFC874', '#FFEDB4']),
    'ut_snow': pk.make_ramp(['#363C80', '#5A68B4', '#8698D8', '#BCC4EC', '#F0DEE4', '#FFF2E0', '#FFFCF2']),
    'ut_juniper': pk.make_ramp(['#0A1E2C', '#14363A', '#235040', '#447048', '#7E9A54', '#C0C878']),
    'ut_far': pk.make_ramp(['#2A2C6C', '#444A94', '#6A70B4', '#9498CC', '#BCBCE0', '#E4DCEE']),
    # the hoodoos' orange beds: plum in the deepest cracks, hot pink where light bounces, coral, orange, gold in the sun
    'ut_bryce_rock': pk.make_ramp(['#3C1650', '#84245E', '#CC3C6A', '#EC5C48', '#FA8030', '#FFB850', '#FFEAB0']),
    # their pale limestone beds: mauve, rose, peach, cream
    'ut_bryce_pale': pk.make_ramp(['#5A2C6C', '#A04C84', '#DC7890', '#F8A48C', '#FFCC9C', '#FFE8C4', '#FFF8EA']),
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


def sky_stops(art):
    """Deep blue overhead, violet, rose, then peach and gold at the horizon."""
    if art:
        return [(0, ramp('ut_sky', 1.0)), (5, ramp('ut_sky', 1.9)), (9, ramp('ut_dawn', 1.5)), (13, ramp('ut_dawn', 3.3)),
                (16, ramp('ut_dawn', 5.4)), (19, ramp('ut_dawn', 7.2)), (63, ramp('ut_dawn', 9))]
    return [(0, ramp('ut_sky', 1.0)), (10, ramp('ut_sky', 1.9)), (18, ramp('ut_dawn', 1.8)), (25, ramp('ut_dawn', 3.5)),
            (28, ramp('ut_dawn', 5.8)), (31, ramp('ut_dawn', 7.4)), (63, ramp('ut_dawn', 8.6))]


# ---- the far cliffs

FAR = {True: [(0, 18), (8, 17), (21, 17), (23, 16), (33, 16), (36, 17), (44, 17), (47, 15), (58, 15), (61, 16), (64, 16)],
       False: [(0, 30), (9, 30), (12, 29), (24, 29), (27, 30), (37, 30), (41, 28), (55, 28), (59, 29), (64, 29)]}


def far_cliffs(im, art):
    """The plateau across the valley: a level line of pink and white cliffs, snow on its top, soft with distance."""
    p = FAR[art]
    for x in range(N):
        top = int(round(np.interp(x, [a for a, _ in p], [b for _, b in p])))
        gully = float(vn(x, 0, 2.6, 12))
        for j in range(0, 14):
            y = top + j
            if y >= N:
                break
            if j == 0:
                c = arr(ramp('ut_snow', 8.4))
            elif j < 4:
                c = arr(ramp('ut_bryce_pale', 6.4 if gully > 0.5 else 4.8))
            elif j < 6:
                c = arr(ramp('ut_bryce_pale', 4.0 if gully > 0.36 else 3.2))
            else:
                c = arr(ramp('ut_snow', 4.4 if vn(x, y * 2, 4, 14) > 0.4 else 3.6))
            im[y, x] = c * 0.62 + arr(ramp('ut_dawn', 3.8)) * 0.38


# ---- the hoodoos

# One fin is a wall of joined spires: (middle column, top row, half width) each, the row its foot stands on at the
# left and the right panel edge, how far each spire's skirt spreads (px), its tone, and how much distance hazes it.
# Back to front.
FINS = {
    True: [
        dict(s=[(18.6, 24.5, 1.1), (21.6, 27, 1.0), (24.6, 22.5, 1.2), (27.6, 25.5, 1.0), (31, 24, 1.1), (34, 27.5, 1.0),
                (37.2, 25, 1.1), (40.2, 28.5, 1.0), (43, 27, 1.0), (48, 22.5, 1.2),
                (51.4, 24, 1.1), (54.8, 21, 1.3), (58, 23.5, 1.0), (61, 21.5, 1.2), (64.2, 24, 1.1)],
             foot=(33, 32), flare=1.4, tone=.2, haze=.22, seed=1),
        dict(s=[(19.6, 32.5, 1.4), (44.6, 33.5, 1.2), (48.2, 30.5, 1.4), (52.2, 27.5, 1.5), (56, 30, 1.3),
                (59.8, 26.5, 1.5), (63.8, 29, 1.4)], foot=(43, 42), flare=1.9, tone=.1, haze=.08, seed=2),
        dict(s=[(26.6, 42, 1.2), (30, 37.5, 1.5), (34, 33.5, 1.6), (38.2, 30, 1.8), (42.4, 34.5, 1.5), (46, 38.5, 1.5), (49.4, 43, 1.2)],
             foot=(51, 48), flare=2.2, tone=.1, haze=.03, seed=3),
        dict(s=[(50.4, 50, 1.4), (54, 45, 1.7), (58.2, 39.5, 1.9), (62.8, 34, 2.1)], foot=(61, 57), flare=2.3,
             tone=.1, haze=0, seed=4),
        dict(s=[(1.4, 12, 3.0, 3), (7.4, 3.6, 3.1, 1), (13.6, 10, 2.5, 2), (18.6, 26, 2.4, 1), (23.4, 38, 2.2, 3), (28, 48, 2.0, 2),
                (32, 56, 1.7, 1)], foot=(78, 70), flare=2.6, tone=-.1, haze=0, seed=6)],
    False: [
        dict(s=[(12, 38, 1.1), (15, 40, 1.0), (18.2, 35.5, 1.2), (21.2, 38.5, 1.0), (24.2, 37, 1.1), (27.2, 40.5, 1.0), (30.2, 39, 1.0),
                (33.4, 35.5, 1.2), (36.4, 38, 1.0), (39.4, 40.5, 1.0), (42, 39, 1.0), (44.6, 36.5, 1.1),
                (47.2, 34.5, 1.2), (50.4, 36.5, 1.0), (53.6, 35, 1.2)], foot=(46, 45), flare=1.4, tone=.2, haze=.2,
             seed=1),
        dict(s=[(12, 45, 1.2), (15.8, 42, 1.3), (19.4, 45, 1.2), (28.6, 46.5, 1.2), (32.2, 42.5, 1.4), (36, 39.5, 1.6), (40, 42.5, 1.4),
                (43.6, 46.5, 1.2)], foot=(54, 52), flare=1.9, tone=.1, haze=.05, seed=2),
        dict(s=[(41.6, 57, 1.4), (45, 52, 1.6), (48.8, 46, 1.7), (52.8, 39.5, 1.8), (57.2, 31.5, 2.0), (62, 23, 2.2)],
             foot=(66, 61), flare=2.2, tone=.1, haze=0, seed=4),
        dict(s=[(-0.4, 19, 2.3, 3), (3.0, 14, 1.8, 2), (6.5, 9.4, 2.2, 1), (10.4, 29, 2.2, 2), (14.8, 41, 2.1, 1),
                (19, 50, 1.9, 3), (22.8, 57, 1.7, 2)],
             foot=(77, 70), flare=2.4, tone=.1, haze=0, seed=6)],
}
# the near spires' own outlines: (rows below the top, left half width, right half width), in parts of the half width
OUTLINES = {
    1: [(0, .5, .1), (1, .9, .45), (2.6, .85, .8), (4.2, 1.0, .75), (5.4, .85, .95), (7, .75, 1.15), (9, 1.1, 1.2), (10.4, 1.15, .85),
        (12, .85, .8), (14, 1.2, 1.2), (16, 1.35, 1.2), (17.4, .95, .95), (20, 1.1, 1.3), (22, 1.35, 1.3), (23.4, 1.05, 1.05), (26, 1.3, 1.3),
        (99, 1.3, 1.3)],
    2: [(0, .8, .1), (1, 1.0, .4), (2.4, .9, .9), (3.6, .55, 1.0), (4.8, .6, .6), (6, 1.0, .75), (8, 1.25, 1.2), (9, 1.0, 1.0), (10, .7, .8),
        (12, 1.2, 1.1), (14, 1.3, 1.4), (15.4, .9, 1.0), (18, 1.25, 1.2), (99, 1.3, 1.3)],
    3: [(0, .1, .5), (1.2, .4, 1.0), (2.6, .8, 1.1), (3.8, .9, .6), (5, .6, .65), (6.6, 1.1, 1.0), (8.4, 1.2, 1.3), (9.6, .8, .9),
        (12, 1.0, 1.25), (14, 1.3, 1.2), (15.2, 1.0, .9), (18, 1.25, 1.3), (99, 1.3, 1.3)]}


def fin(f, sub=4):
    """One fin's spires, solved pixel by pixel as turned columns that widen downward until they join: which pixels are
    rock, the tone, the bed (pale or orange), and the depth below its spire's top (0..1)."""
    o = (np.arange(N * sub) + 0.5) / sub
    px, py = np.meshgrid(o, o)
    foot = f['foot'][0] + (f['foot'][1] - f['foot'][0]) * px / N
    best = np.full(px.shape, -1e9)
    nx, down, over, idx = (np.zeros(px.shape) for _ in range(4))
    for i, (cx, top, w, *own) in enumerate(f['s']):
        seed = f['seed'] * 10 + i
        long = max(foot.mean() - top, 5)

        def width(y):
            """Half width at row y: knobs and necks that are this spire's own, then the spreading skirt."""
            d = y - top
            u = np.clip(d / long, 0, 1.2)
            knob = vn(0 * y + 5, y, 0.9 + 0.55 * w, seed) - 0.5
            shaft = w * (1 + 1.05 * knob * (1 - 0.5 * u)) * (0.86 + 0.5 * u)
            skirt = f['flare'] * np.clip((u - 0.42) / 0.45, 0, 1.6) ** 1.25
            return (shaft + skirt) * np.sqrt(np.clip((d + 0.3) / (0.6 * w), 0, 1)), u

        def edge(y):
            """Half width to the side the pixel is on: a near spire follows its drawn outline."""
            wide, u = width(y)
            if own:
                line = np.array(OUTLINES[own[0]])
                d = (y - top) * 2.7 / w
                wide = np.where(px < cx, np.interp(d, line[:, 0], line[:, 1]), np.interp(d, line[:, 0], line[:, 2])) * w
                wide = wide + f['flare'] * np.clip((u - 0.3) / 0.5, 0, 1.6) ** 1.25
            return wide, u

        wide, u = edge(py)
        above, _ = edge(py - 0.9)
        lean = 0 if own else (0.9 * (vn(0 * py + 2, py, 2.4 * w, seed + 50) - 0.5) + 0.9 * (_hash(i, 3, f['seed']) - 0.5)) * (1 - u) * w * 0.5
        n = (px - cx - lean) / np.maximum(wide, 0.05)
        ok = (np.abs(n) < 1) & (py > top)
        z = np.where(ok, np.sqrt(np.clip(1 - n * n, 0, 1)) * wide, -1e9)
        m = z > best
        best = np.where(m, z, best)
        nx, down, idx = np.where(m, n, nx), np.where(m, u, down), np.where(m, i, idx)
        over = np.where(m, (above - wide) / w, over)                # above 0: under a bulge; below 0: on a ledge
    ragged = foot + 2.6 * (vn(px, 0 * px, 1.3, 60 + f['seed']) - 0.6)
    on = (best > -1e8) & (py < ragged)
    # the rock is knobbly: the edge of the light steps in and out from bed to bed
    nx = nx + (0.62 if f['seed'] == 6 else 0.3) * (vn(px * 0.55 + 7 * idx, py, 1.5, 90 + f['seed']) - 0.5)
    tone = np.select([nx < -0.74, nx < -0.28, nx < 0.14, nx < 0.60], [1.5, 2.7, 4.0, 5.6], 8.0)
    tone = tone - 7.0 * np.clip(over, 0, 0.34) - 2.6 * over * (over < 0) + f['tone'] + 0.15
    # the sun reaches the crowns; lower down only light thrown back from the next wall, coral and pink
    tone = tone - 3.8 * ease((down - 0.18) / 0.8) * (0.45 + 0.55 * (nx > -0.4))
    # thin dark seams between the beds, level across the fin and broken here and there
    seam = vn(0 * px, py + 0.12 * px + 0.8 * vn(px, py, 6, 9), 1.25, 100 + f['seed'])
    tone = np.where((seam < 0.24) & (vn(px, py, 3.0, 110 + f['seed']) > 0.36) & (down > 0.12), tone - 1.5, tone)
    bed = py + 0.10 * px + 1.6 * vn(px, py, 5, 8) + 11.0 * _hash(idx, 7, f['seed'])
    pale = np.maximum(vn(0 * px + 3, bed, 2.6, 40 + f['seed']), 0)
    out = {k: np.zeros((N, N)) for k in ('tone', 'pale', 'down', 'nx', 'over')}
    keep = np.zeros((N, N), bool)
    for y in range(N):
        for x in range(N):
            q = (slice(y * sub, y * sub + sub), slice(x * sub, x * sub + sub))
            m = on[q]
            if m.mean() >= 0.5:
                keep[y, x] = True
                for k, v in (('tone', tone), ('pale', pale), ('down', down), ('nx', nx), ('over', over)):
                    out[k][y, x] = np.median(v[q][m])
    for y in range(N - 1):                                      # no lone pixel stands up from a crown
        for x in range(1, N - 1):
            if keep[y, x] and not (keep[y - 1, x] or keep[y, x - 1] or keep[y, x + 1]):
                keep[y, x] = False
    out['on'] = keep
    return out


def lay_fin(im, f, light=0.0, loose=1.0):
    """Paint a fin. light: the steps the dawn lifts each pixel; loose: how much of the snow lies on the crown that
    lets go (SLIDE)."""
    r = f.setdefault('solid', fin(f))
    on = r['on']
    t = np.clip(np.round(np.clip(r['tone'], 0.8, 8.8) * 2) / 2 + light, 0.8, 9.6)
    white = (r['pale'] > (0.78 if f['seed'] == 6 else 0.84)) & (r['down'] < 0.5)
    c = np.where(white[..., None], colours('ut_bryce_pale', t - 0.6), colours('ut_bryce_rock', t))
    # snow: a dusting on the crowns, a few patches on the near ledges, and blue banks in the creases of the skirt
    crown = on & ~np.vstack([np.zeros((1, N), bool), on[:-1]]) & np.vstack([on[1:], on[-1:]]) & (r['down'] < 0.34)
    bare = vn(XX, YY, 1.6, 70 + f['seed']) < 0.2
    near = f['seed'] == 6
    give = np.ones((N, N))
    if near:
        x0, x1, row = SLIDE[f is FINS[True][-1]]
        give = np.where((XX >= x0) & (XX <= x1) & (YY >= row - 1) & (YY <= row + 5), loose, 1.0)
    ledge = near & on & ~crown & (r['over'] < -0.2) & (r['down'] < 0.8) & (vn(XX, YY, 1.9, 75 + f['seed']) > 0.6)
    crease = on & ~crown & (r['down'] > 0.74) & (r['nx'] < -0.5) & (vn(XX, YY * 0.5, 1.8, 80 + f['seed']) > 0.25)
    for where, step in ((crown & ~bare, np.where(r['nx'] < -0.4, 5.2, 9.0)), (ledge, np.where(r['nx'] < -0.2, 4.6, 8.4)),
                        (crease, 2.2 + 0.8 * (r['down'] < 0.8))):
        snow = c * (1 - give[..., None]) + colours('ut_snow', step) * give[..., None]
        c = np.where(where[..., None], snow, c)
    c = c * (1 - f['haze']) + arr(ramp('ut_dawn', 4.0)) * f['haze']
    im[on] = c[on]


AXIS = {True: (40, 46), False: (28, 35)}                        # where the gully runs: its column at the top and the bottom


def snow_floor(im, f, art):
    """The snowy slope a fin stands on: swells that run down into the gully from both sides, warm where the sun slips
    between the fins, blue in their shade."""
    foot = f['foot'][0] + (f['foot'][1] - f['foot'][0]) * XX / N
    a, b = AXIS[art]
    mid = a + (b - a) * (YY - 32) / 32 + 2.0 * np.sin(YY * 0.35)
    side = np.where(XX < mid, XX - 0.95 * YY, XX + 0.95 * YY)
    along = np.where(XX < mid, XX + YY, XX - YY)
    v = vn(side, along * 0.25, 4.6, 90 + f['seed'])
    s = np.select([v < 0.40, v < 0.68, v < 0.76], [2.1, 3.1, 4.8], 6.9)
    s = np.where(np.abs(XX - mid) < 1.2, 2.2, s)
    if f['seed'] < 4:                                           # the far gullies lie in shade
        s = np.minimum(s, 3.8)
    c = colours('ut_snow', s)
    c = c * (1 - f['haze']) + arr(ramp('ut_far', 4.0)) * f['haze']
    on = YY >= foot - 4
    im[on] = c[on]


# ---- pines

# d, m, l: dark, middle and sunlit green; s snow, u its blue shade; t the trunk
PINES = {
    'near': ['...m...',
             '..dms..',
             '..dml..',
             '.uddm..',
             '..dmms.',
             '.dddml.',
             'uuddm..',
             '.dddmss',
             'dddmml.',
             '.uuddml',
             '.ddddm.',
             '...t...'],
    'mid': ['..m..',
            '.dms.',
            '.ddl.',
            'uddm.',
            '.ddms',
            'ddddm',
            '..t..'],
    'far': ['.m.',
            '.dm',
            'udm',
            'ddm',
            '.t.']}
GROVE = {True: [('far', 41, 47), ('far', 52, 40), ('mid', 37, 48), ('mid', 44, 51), ('near', 53, 51), ('mid', 60, 57)],
         False: [('far', 24, 45), ('far', 47, 43), ('mid', 25, 53), ('far', 38, 54), ('near', 30, 51)]}


def pine(im, size, x0, y0):
    ink = {'d': ramp('ut_juniper', 1.2), 'm': ramp('ut_juniper', 3.2), 'l': ramp('ut_juniper', 6.0),
           's': ramp('ut_snow', 8.8), 'u': ramp('ut_snow', 3.6), 't': ramp('ut_bryce_rock', 0.6)}
    for j, row in enumerate(PINES[size]):
        for i, ch in enumerate(row):
            if ch in ink and 0 <= x0 + i < N and 0 <= y0 + j < N:
                im[y0 + j, x0 + i] = arr(ink[ch])


# ---- what moves

# A pinyon jay flying to the right, 5 px long: b its blue, h the paler head and belly, d the dark wingtip.
JAY = {'up': ['.d...',
              '.bb..',
              'bbbbh',
              '..hb.'],
       'half': ['dbb..',
                'bbbbh',
                '..hb.'],
       'down': ['...bh',
                'bbbb.',
                '.bb..',
                'd....']}
JAY_ROW = {'up': 2, 'half': 1, 'down': 1}                        # the body's row
WINGS = ['up', 'half', 'down', 'half']
JAY_INK = {'b': '#2458D4', 'h': '#4C86F0', 'd': '#141E6C'}
# the flock: columns behind (-) or ahead (+) of its middle, the row of each body, the phase of its wings
FLOCK = {True: [(18, 13, 1), (11, 18, 0), (4, 13, 2), (0, 20, 3), (-6, 16, 0), (-13, 21, 1), (-17, 14, 2), (-24, 18, 0)],
         False: [(17, 34, 1), (11, 30, 0), (5, 35, 2), (-1, 31, 3), (-8, 34, 0), (-14, 30, 1), (-21, 33, 2), (-28, 31, 0)]}
OPEN = {True: (16, N), False: (11, 57)}                         # the columns the near spires leave open to the flock
MIDDLE, SPEED_PX = {True: 41, False: 33}, 5


def jays(im, art, p):
    """The flock, once across from left to right: round the near fin, over the far cliffs, and away."""
    u = p if p <= BEATS // 2 else p - BEATS
    for i, (dx, row, ph) in enumerate(FLOCK[art]):
        x = MIDDLE[art] + dx + SPEED_PX * u
        act = WINGS[(u + ph) % 4]
        y = row + int(round(0.9 * math.sin(0.45 * u + 1.7 * i)))
        for j, line in enumerate(JAY[act]):
            for k, ch in enumerate(line):
                yy, xx = y - JAY_ROW[act] + j, x - 2 + k
                if ch in JAY_INK and OPEN[art][0] <= xx < OPEN[art][1] and 0 <= yy < N and (art or yy >= 28):
                    im[yy, xx] = arr(JAY_INK[ch])


def dawn(p, i, art):
    """How many steps the sun lifts rank i at pose p: it comes to the far ranks first, moves down to the near ones,
    and eases back."""
    u = (p - 7 - 1.6 * i - (YY - 28) / 14.0) / 15.0
    up = 1.1 * np.where((u > 0) & (u < 1), 0.5 - 0.5 * np.cos(2 * math.pi * u), 0)
    return up if art else np.where(YY < 28, 0, up)


SLIDE = {True: (21, 26, 39), False: (13, 17, 42)}                # the crown that lets go: columns, row
LET_GO, GROW = 12, (22, 30)


def slide(im, art, p):
    """The dusting slips off one spire, falls down its sunny side in loose crumbs and bursts softly on a lower one."""
    x0, x1, row = SLIDE[art]
    u = p - LET_GO
    if u < 0:
        return
    foot, mid = row + (17 if art else 14), x1 + 1
    y = row + 1 + 1.3 * u + 0.5 * u * u
    if y < foot:
        for dx, dy, st in ((0, 0, 9.2), (1, 0, 8.0), (0, 1, 8.8), (1, 1, 6.4), (-1, -2, 7.4), (1, -3, 6.6)):
            yy, xx = int(round(y)) + dy, mid + dx + u // 3
            if row < yy <= foot + 1:
                im[yy, xx] = arr(ramp('ut_snow', st))
        return
    v = u - 5
    if 0 <= v < 5:
        for dx, dy in ((-2, 1), (-1, 0), (0, 1), (0, 0), (1, 0), (1, 1), (2, 1), (3, 1), (1, -1)):
            q = (min(N - 1, foot + dy), mid + 1 + dx)
            im[q] += (arr(ramp('ut_snow', 8.2)) - im[q]) * max(0, 0.8 - 0.18 * v - 0.08 * abs(dx))


# thin mist lying in the gullies: (after which fin, its row at the left and the right edge, its depth, its strength)
MIST = {True: [(1, 33, 33, 1.3, .4), (2, 43, 42, 1.3, .34), (3, 51, 49, 1.5, .4)],
        False: [(0, 46, 45, 1.2, .4), (1, 54, 52, 1.5, .4)]}


def mist(im, art, p, after):
    for n, (i, a, b, deep, strong) in enumerate(MIST[art]):
        if i != after:
            continue
        way = 1 if n % 2 else -1
        row = a + (b - a) * XX / N + 0.8 * np.sin(XX * 0.21 + n)
        lie = np.exp(-((YY - row) / deep) ** 2)
        thick = 0.5 + 0.5 * np.cos(2 * math.pi * (XX / 41.0 - way * p / BEATS + 0.31 * n))
        al = (strong * lie * (0.25 + 0.75 * thick))[..., None]
        al = np.where(al < 0.05, 0, al)
        im += (arr(ramp('ut_snow', 6.0)) - im) * al


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
    far_cliffs(im, art)
    fins = FINS[art]
    back = float(ease((p - GROW[0]) / (GROW[1] - GROW[0])))
    for i, f in enumerate(fins):
        if i == (len(fins) - 1 if art else len(fins) - 2):      # on the face the right-hand fin hides them too
            jays(im, art, p)
        if i == len(fins) - 1:
            for size, x, y in GROVE[art]:
                pine(im, size, x, y)
        snow_floor(im, f, art) if i < len(fins) - 1 else None
        lay_fin(im, f, dawn(p, i, art), 1.0 if p < LET_GO else back)
        mist(im, art, p, i)
    slide(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'hoodoos')


if __name__ == '__main__':
    skies = {'dawn': sky_stops(False)[:4] + [(63, ramp('ut_dawn', 3.5))]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)} | set(JAY_INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
