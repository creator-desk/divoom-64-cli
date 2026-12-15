"""flaming-gorge: the red cliffs of Flaming Gorge over the frozen reservoir at sunset, last of the Utah series.

The picture. One long ridge of rock fills the left and sweeps down to the right. Its beds are the subject: nearly level
on the height, then bending over and plunging together into the ice, pale buff on top, then salmon, red and orange. The
last sun comes in low from the right, so each spur has a blazing face and a plum one, and from the foot a violet shadow
is climbing. Below lies the reservoir in cold blue and lilac: plates of ice with a few long cracks, snow blown over
them, and one ragged lead of calm navy water that holds the cliff in short level dashes, darker than the rock. From the
near corner rises a silver-grey snag, and a bald eagle sits on its long bough against the evening sky.

Something alive. The eagle turns its head, looks down at the open water, ruffles its feathers, half opens its wings to
find its balance and folds them again. Meanwhile the shadow climbs the cliff row by row and eases back, the dashes in
the lead slide a pixel and back, and a thin veil of snow drifts over the ice.

The cliff is drawn from one set of beds (`BEDS`), measured down from a bent line (`FOLD`): a place's colour is its bed,
and its tone comes from the spur it stands on (`SPURS`). The eagle's poses are drawn by hand.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the eagle at rest, in profile.

The face. The ridge is drawn lower, its top at row 29, with still blue sky behind the clock and the date; the eagle,
drawn smaller, sits under them at the right.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'flaming-gorge'
FRAMES, SPEED = 48, 200
META = {"title": "Flaming Gorge", "category": "nature",
        "description": "The last sun sets the cliffs of Flaming Gorge ablaze above the frozen reservoir while a bald "
                       "eagle watches from a snag. #utah #flaminggorge #pixelart"}
TEXT = ('#FFFAF0', '#FFD884')               # the series' pair

# The series' ramps (from delicate_arch_snow.py) and the gorge's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'ut_rock': pk.make_ramp(['#34183E', '#642444', '#9C3438', '#D0502C', '#F0782C', '#FFA848', '#FFDC90']),
    'ut_pink': pk.make_ramp(['#48264E', '#82405A', '#C0605C', '#E68A6A', '#F8B088', '#FFD0AC', '#FFECD4']),
    'ut_snow': pk.make_ramp(['#363C80', '#5A68B4', '#8698D8', '#BCC4EC', '#F0DEE4', '#FFF2E0', '#FFFCF2']),
    'ut_juniper': pk.make_ramp(['#0A1E2C', '#14363A', '#235040', '#447048', '#7E9A54', '#C0C878']),
    # the sky away from the sun: the series' deep blue overhead, through periwinkle to a band of rose
    'ut_gorge_sky': pk.make_ramp(['#0A1C5C', '#14348C', '#2650AC', '#5470C4', '#8C80C8', '#C48CBC', '#EEA0A8']),
    # the red beds: plum, crimson, scarlet, orange
    'ut_gorge_red': pk.make_ramp(['#30153E', '#5C1C46', '#94233C', '#CC352C', '#EE5A28', '#FF8838', '#FFC068']),
    # the pale beds on top: mauve, dun, buff, cream
    'ut_gorge_buff': pk.make_ramp(['#43305C', '#6E4A6A', '#A47068', '#D09C70', '#F0C488', '#FFE0A8', '#FFF2CC']),
    # open water between the plates
    'ut_gorge_lead': pk.make_ramp(['#0A1238', '#101C4C', '#1A2C64', '#2C4680', '#4A68A0', '#7C98C4']),
    # weathered wood
    'ut_gorge_snag': pk.make_ramp(['#2C2846', '#4C4866', '#78768E', '#A8A6B6', '#D8D0CE', '#FFEAD0']),
})
SKY_TEXT_MAX = 3.6                          # behind the text the sky stays at or under this step of ut_gorge_sky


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


def curve(pts, x):
    """A smooth curve through points, read at x (monotone between them)."""
    px, py = np.array(pts, float).T
    s = np.diff(py) / np.diff(px)
    m = np.concatenate([[s[0]], np.where(s[1:] * s[:-1] > 0, 2 * s[1:] * s[:-1] / (s[1:] + s[:-1] + 1e-9), 0), [s[-1]]])
    i = np.clip(np.searchsorted(px, x, 'right') - 1, 0, len(px) - 2)
    h = px[i + 1] - px[i]
    t = np.clip((x - px[i]) / h, 0, 1)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * py[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * py[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


YY, XX = np.mgrid[0:N, 0:N].astype(float)

# ---- the sky

SKY = {True: [(0, 0.8), (6, 2.6), (11, 4.8), (22, 5.5), (29, 6.8), (36, 8.0), (63, 10)],
       False: [(0, 0.6), (14, 2.0), (25, 3.4), (31, 5.4), (38, 7.6), (46, 9.6), (63, 10)]}


def sky_stops(art):
    return [(r, ramp('ut_gorge_sky', s)) for r, s in SKY[art]]


# ---- the cliff

# the fold: the row of the topmost bed across the picture: it has been worn away on the height, where it would stand over
# the skyline, and it plunges to the ice and eases out there
FOLD = {True: [(-6, -7), (8, -0.5), (17, 5.5), (27, 15.5), (37, 25.5), (47, 32.6), (58, 36.2), (70, 38)],
        False: [(-6, 22.6), (8, 26.2), (17, 30), (27, 35.8), (37, 41.4), (47, 45.4), (58, 47.4), (70, 48)]}
# the skyline that cuts across them
CREST = {True: [(-6, 5.4), (3, 4.6), (10, 6.4), (17, 9.0), (24, 14.0), (31, 20.6), (38, 27), (47, 33), (58, 36.4), (70, 38)],
         False: [(-6, 30.2), (3, 29.8), (10, 31), (17, 32.6), (24, 35.4), (31, 38.8), (38, 42.2), (47, 45.6), (58, 47.5), (70, 48)]}
# the blocks of the skyline: from and to which column, and how far each drops from its steep left edge to its right end
BLOCKS = {True: [(-2, 6, 2.2), (6, 16, 3.4), (16, 22, 2.0), (22, 34, 3.6), (34, 45, 2.2)],
          False: [(-2, 5, 1.2), (5, 15, 2.2), (15, 21, 1.2), (21, 33, 2.2)]}
# how thick the beds look across the picture: the ridge runs away from us to the right
THICK = {True: [(-6, 1.06), (20, 1.0), (45, 0.66), (70, 0.5)], False: [(-6, 0.64), (20, 0.6), (45, 0.44), (70, 0.36)]}
SHORE = {True: [(-6, 48), (14, 46.6), (30, 43), (46, 39), (58, 36.6), (70, 35.6)],
         False: [(-6, 52.6), (14, 52), (30, 50.2), (46, 48.2), (58, 47), (70, 46.4)]}
# the beds from the top down: to what depth, which ramp, how bright
BEDS = [(4.0, 'b', 6.8), (5.8, 'b', 3.6), (9.8, 'b', 5.6), (11.4, 'p', 2.8),
        (14.0, 'p', 5.4), (17.0, 'r', 5.0), (18.8, 'b', 7.6), (20.2, 'r', 2.8), (23.8, 'r', 5.4), (25.4, 'r', 3.4),
        (28.6, 'o', 6.0), (30.2, 'b', 6.8), (33.6, 'r', 4.8), (34.8, 'r', 2.8), (38.4, 'r', 6.2), (99, 'r', 4.8)]
INKS = {'b': 'ut_gorge_buff', 'p': 'ut_pink', 'r': 'ut_gorge_red', 'o': 'ut_rock'}
# the spurs: (gully on its left, its crest), by the column where each leaves the top; unlike widths
SPURS = [(-9, -6), (-1, 2), (7, 12), (17, 19.5), (27, 30.5), (37, 39), (44, 46), (51, 53), (58, 60), (66, 69)]


def cliff(art):
    """{on, depth, ink, tone (in the sun), up: how high over the shore}."""
    fold, thick, shore = curve(FOLD[art], XX), curve(THICK[art], XX), curve(SHORE[art], XX)
    z = 1.0 if art else 0.62
    crest = np.round(curve(CREST[art], XX))
    for x0, x1, drop in BLOCKS[art]:
        fall = drop * np.clip((XX - x0) / (x1 - x0), 0, 1) ** 1.5 - 0.5
        crest = np.where((XX >= x0) & (XX < x1), np.round(curve(CREST[art], XX) + fall), crest)
    edge = np.pad(crest[0], 1, 'edge')                          # no column stands up alone
    crest = np.broadcast_to(np.maximum(crest[0], np.minimum(edge[:-2], edge[2:])), (N, N))
    # spurs run down from the crest and lean with the fold
    run = YY - crest
    u = XX + 0.42 * run / z + 2.0 * (vn(XX, YY, 7 * z, 12) - 0.5)
    tone, rise = np.zeros((N, N)), np.zeros((N, N))
    for (g, c), (g2, _) in zip(SPURS, SPURS[1:]):
        left, right = (u >= g) & (u < c), (u >= c) & (u < g2)
        rise = np.where(left, (u - g) / (c - g), np.where(right, (g2 - u) / (g2 - c), rise))
        tone = np.where(left, -2.2, np.where(right, 0.7, tone))
    wide = np.interp(run / z, [0, 4, 9], [0.0, 0.5, 1.0])           # the top is a sheer wall, with only a few joints
    depth = (YY - fold) / thick - 1.5 * (rise - 0.5) * np.interp(run / z, [0, 5, 12], [0.0, 0.6, 1.0])
    i = np.searchsorted([b[0] for b in BEDS], depth.ravel(), 'right').reshape(depth.shape)
    ink = np.array([b[1] for b in BEDS])[i]
    on = (YY >= crest) & (depth >= 0) & (YY < np.round(shore))
    joint = (ink == 'b') & (depth < 10) & (_hash(np.floor((XX + 0.8 * YY) / 2), i, 23) < 0.12)
    step = np.array([b[2] for b in BEDS])[i] + tone * wide - 2.6 * joint
    step = step + 0.8 * (vn(XX + YY, YY, 5, 15) - 0.5)
    # loose fans of red scree at the foot
    up = shore - YY
    fan = up < (3.2 + 3.4 * vn(XX, 0 * XX, 5.5, 18)) * z * np.interp(XX, [0, 40, 60], [1.15, 0.8, 0.2])
    ink = np.where(fan, 'r', ink)
    step = np.where(fan, 5.2 + 0.45 * tone + 1.2 * (vn(XX, YY, 2.5, 19) - 0.5), step)
    return dict(on=on, depth=depth, ink=ink, step=step, up=up, fold=fold)


CLIMB = {True: (11.5, 6), False: (4.0, 4)}                       # the shadow's height over the shore at rest, and its climb


def shadow_rise(p):
    """How far the shadow has climbed at pose p, 0..1: up slowly, then back."""
    return float(ease((p - 1) / 15) * (1 - ease((p - 18) / 13)))


def paint_cliff(im, art, L, p):
    base, more = CLIMB[art]
    line = base + round(more * shadow_rise(p)) + 2.4 * (1 if art else .6) * (vn(XX, 0 * XX, 7, 25) - 0.5)
    line = line * np.interp(XX, [0, 36, 58], [1.15, 0.85, 0.35])
    over = L['up'] - line                                       # rows above the shadow's edge
    sun, half = over >= 1, (over >= 0) & (over < 1)
    for k, name in INKS.items():
        m = L['on'] & (L['ink'] == k)
        lit = colours(name, np.round(np.clip(L['step'], 1.2, 9.6)))
        dim = colours(name, np.round(np.clip(0.42 * L['step'] - 0.1, 0.2, 3.6) * 2) / 2)
        dim = dim * 0.60 + arr('#30246A') * 0.40
        c = np.where(sun[..., None], lit, np.where(half[..., None], lit * 0.45 + dim * 0.55, dim))
        im[m] = c[m]
    for (x, y), (kind, st) in L['extras'].items():
        s = st if sun[y, x] else st * 0.45
        im[y, x] = arr(ramp(kind, s))


# dark junipers and pines along the soft benches, (column, depth, shape), and the snow left on ledges (from, to, depth)
TREES = {True: [(4, 13.2, 1), (7, 13.0, 0), (24, 12.8, 0), (26, 13.2, 1), (12, 25.0, 1), (29, 24.8, 0), (2, 34.6, 0), (19, 34.4, 1),
                (21, 35, 0), (38, 12.8, 0)],
         False: [(5, 13.2, 1), (8, 13.2, 0), (22, 13, 0), (12, 25.2, 0), (24, 25, 1)]}
SHAPES = ['ml/dm', '.ml/dmm']
LEDGES = {True: [(9, 17, 10.4), (27, 33, 10.4), (40, 45, 6.4), (2, 8, 25.0), (20, 25, 25.0)], False: [(11, 17, 10.4), (28, 33, 10.4)]}


def extras(art, L):
    """What lies on the benches: {(x, y): (ramp, step)}."""
    out = {}
    for x0, x1, d in LEDGES[art]:
        for x in range(x0, x1):
            col = np.nonzero(L['on'][:, x] & (L['depth'][:, x] >= d))[0]
            if len(col) and float(vn(x, d, 1.7, 61)) > 0.22:
                out[(x, int(col[0]))] = ('ut_snow', 8.6)
    for x, d, s in TREES[art]:
        col = np.nonzero(L['on'][:, x] & (L['depth'][:, x] >= d))[0]
        if not len(col):
            continue
        rows = SHAPES[s].split('/')
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                q = (x + i - 1, int(col[0]) - len(rows) + 1 + j)
                if ch != '.' and 0 <= q[0] < N and L['on'][q[1], q[0]]:
                    out[q] = ('ut_juniper', {'d': 0.6, 'm': 2.2, 'l': 5.0}[ch])
    return out


# ---- a lower ridge of the same beds, far off at the right

FAR = {True: [(38, 35), (42, 31.6), (47, 30.4), (54, 30.6), (59, 32.4), (70, 35)],
       False: [(38, 47), (42, 44.2), (47, 43), (54, 43.2), (59, 44.6), (70, 46.6)]}


def far_ridge(im, art):
    top, shore = curve(FAR[art], XX), curve(SHORE[art], XX)
    on = (YY >= np.round(top)) & (YY < np.round(shore) + 1) & (XX >= 38)
    d = (YY - top) + 0.34 * (XX - 46) * 0.5
    st = np.where(d < 1.3, 6.4, np.where(d < 2.6, 4.2, 5.4)) - 1.4 * (vn(XX + 0.6 * YY, YY * 0.4, 2.6, 71) > 0.56)
    im[on] = (colours('ut_pink', st) * 0.62 + arr('#8C6CB4') * 0.38)[on]


# ---- the ice

# the long cracks: lines of (column, row); the first of each starts at the shore or at the lead
CRACKS = {True: [[(63, 41), (55, 42), (47, 44.4), (44, 47)], [(47, 44.4), (50, 48), (48.5, 52), (52, 57)],
                 [(47, 44.4), (41, 42.4)], [(34, 60), (40, 58.6), (45, 60), (48.5, 63)], [(40, 58.6), (43, 55.4), (48.5, 52)]],
          False: [[(63, 50), (54, 50.6), (46, 52), (37, 52.6), (31, 54)], [(46, 52), (48, 55), (46, 58), (49, 62)],
                  [(34, 61.6), (40, 60.4), (46, 58)]]}
# the lead's two banks, left to right
LEAD = {True: ([(0, 49), (4, 48.4), (5, 49.6), (11, 49.4), (13, 48), (18, 48.2), (20, 47), (26, 47.4), (28, 46.4),
                (33, 46.2), (38, 47.4), (41, 47), (44, 48)],
               [(0, 60.6), (5, 61.4), (8, 60), (13, 60.6), (16, 58.4), (22, 59), (25, 56.4),
                (30, 56.8), (33, 53.6), (38, 52.6), (41, 50), (44, 48.6)]),
        False: ([(0, 54.4), (6, 54), (8, 55), (14, 53.8), (20, 54), (22, 53.2), (29, 53.4), (33, 54.6)],
                [(0, 61.4), (6, 62), (9, 60.6), (14, 61), (17, 59.4), (22, 59.8), (25, 57.6), (30, 57), (33, 55.2)])}


def steps(pts, x):
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


def ice(im, art):
    """The frozen reservoir; gives (where the ice is, where the open water is)."""
    shore = np.round(np.minimum(curve(SHORE[art], XX), N))
    on = YY >= shore
    z = 1.0 if art else 0.7
    far = np.clip((YY - shore) / (N - shore), 0, 1)
    st = 1.5 + 0.8 * (1 - far)                                  # paler toward the far end
    # plates: which side of the long cracks, each in its own tone
    cell = np.zeros((N, N))
    for i, path in enumerate(CRACKS[art][:2]):
        (ax, ay), (bx, by) = path[0], path[-1]
        cell += (((bx - ax) * (YY - ay) - (by - ay) * (XX - ax)) > 0) * (0.5 if i else -0.5)
    st = st + cell
    # snow blown across it, in long ragged patches that thin out downwind
    drift = vn(XX + 1.8 * YY, YY * 2.6, 11 * z, 81) * 0.65 + vn(XX + 1.5 * YY, YY * 2.4, 4.5 * z, 82) * 0.35
    st = np.where(drift > 0.64, 5.6, np.where(drift > 0.57, 4.2, st))
    im[on] = colours('ut_snow', np.round(st * 2) / 2)[on]
    for i, path in enumerate(CRACKS[art]):
        for a, b in zip(path, path[1:]):
            for x, y in pk.line(*[int(round(v)) for v in (*a, *b)]):
                if 0 <= x < N and 0 <= y < N and on[y, x]:
                    im[y, x] = arr(ramp('ut_snow', 0.0 if i < 2 else 0.6))
                    if y + 1 < N and float(vn(x, y, 3, 88)) > 0.45:
                        im[y + 1, x] = arr(ramp('ut_snow', 5.4))
    top, foot = (np.round(steps(e, XX)) for e in LEAD[art])
    water = (YY >= top) & (YY < foot) & (XX <= LEAD[art][0][-1][0])
    for x in range(N):                                          # the ice has an edge: a blue side above the water
        rows = np.nonzero(water[:, x])[0]
        if len(rows):
            im[rows[0], x] = arr(ramp('ut_snow', 1.0))
            if rows[-1] + 1 < N:
                im[rows[-1] + 1, x] = arr(ramp('ut_snow', 7.0))
            water[rows[0], x] = False
    return on, water


# the reflections on the water, level dashes on every second row: (row, the row of the rock it mirrors, [(column, length)]),
# shorter and sparser toward us; and at the open right-hand end a few of the sky's: (column, row, length)
DASHES = {True: [(50, 31, [(13, 5), (21, 6), (30, 3)]), (52, 27, [(3, 6), (11, 4), (17, 5), (25, 4)]),
                 (54, 21, [(1, 4), (8, 6), (16, 4), (23, 3)]), (56, 14, [(4, 4), (11, 4), (18, 2)]), (58, 9, [(2, 3), (8, 2)])],
          False: [(57, 41, [(1, 4), (7, 5), (14, 4), (20, 3)]), (59, 33, [(3, 3), (8, 3), (13, 2)])]}
GLEAMS = {True: [(38, 48, 4), (36, 50, 4), (32, 52, 3)], False: [(25, 55, 4), (25, 57, 3)]}


def lead(im, art, L, p):
    """Calm open water in three close blues, with the cliff and the sky in level dashes. Each dash takes one colour from
    the rock straight above it, darker and nearer to plum, and slides by a pixel and back once a loop."""
    water, seen = L['water'], im.copy()
    tone = vn(XX + 23 * _hash(YY, 0, 7), YY * 3.7, 8, 91) + 0.012 * (XX - 16)       # paler toward the open sky
    im[water] = colours('ut_gorge_lead', np.where(tone > 0.66, 5.8, np.where(tone > 0.40, 4.6, 3.4)))[water]

    def dash(x, y, long, c):
        x += math.sin(2 * math.pi * (p / BEATS + _hash(x, y, 93))) > 0
        for i in range(x, x + long):
            if water[y, i]:
                im[y, i] = c
    for y, src, row in DASHES[art]:
        for x, long in row:
            rock = sorted((seen[src, i] for i in range(x, x + long) if (i, src) not in L['extras']),
                          key=lambda q: q @ [.299, .587, .114])
            dash(x, y, long, rock[len(rock) * 2 // 3] * 0.70 * 0.74 + arr('#4A2858') * 0.26)
    for x, y, long in GLEAMS[art]:
        dash(x, y, long, arr(ramp('ut_gorge_lead', 9.4)) * 0.6 + arr('#B4A4DC') * 0.4)


def veil(im, L, p):
    """A thin veil of blown snow over the ice, drifting to the left, once across a loop."""
    u = XX + 1.5 * YY + 64 * p / BEATS
    phase = vn(0 * XX + 3, YY, 1.7, 95)                         # each row has its own, so that it trails in streaks
    a = sum(w * np.cos(2 * math.pi * (u / per + k * phase)) for per, w, k in ((64, 0.5, 0.2), (32, 0.3, 0.7), (64 / 3, 0.2, 1.3)))
    a = 0.42 * np.clip((a - 0.25) / 0.6, 0, 1) * L['ice'] * ~L['water']
    im[:] = im + (arr('#E8E4F8') - im) * a[..., None]


# ---- the snag and the near bank

# its limbs: (points, width at the first and the last)
SNAG = {True: [([(63, 64), (61, 57), (61.6, 50), (59.4, 42), (60.6, 35), (58.8, 28), (60.2, 21), (59.4, 15.6)], 5.4, 1.2),
               ([(60.4, 35), (56, 29.4), (49, 25.6), (43.6, 24.4)], 2.6, 1.1), ([(50, 26.4), (46.6, 29)], 1.0, 0.8),
               ([(59.8, 43), (63.8, 38)], 1.8, 1.0), ([(61.4, 52), (57, 49.4), (54.6, 46)], 1.8, 0.8),
               ([(60, 22), (62.4, 18.6)], 1.2, 0.8)],
        False: [([(62.6, 64), (61.2, 58), (61.8, 52), (60.2, 46), (61, 39), (59.8, 33), (60.6, 27)], 4.2, 1.1),
                ([(60.6, 47), (57, 43.6), (51, 41.2), (45.2, 40.8)], 2.1, 1.0), ([(50, 41.8), (48, 43.8)], 0.9, 0.8),
                ([(61.2, 54), (57.6, 51.8), (56, 49)], 1.4, 0.8)]}
BANK = {True: [(46, 64), (50, 61.6), (54, 60.6), (59, 59), (64, 58.4)], False: [(50, 64), (54, 62.4), (59, 61.4), (64, 60.8)]}


def snag(im, art):
    top = np.round(steps(BANK[art], XX))
    on = (YY >= top) & (XX >= BANK[art][0][0])
    d = YY - top
    im[on] = np.where((d < 2)[..., None], colours('ut_snow', np.where(d < 1, 8.2, 5.4)),
                      colours('ut_gorge_red', 1.4 + 1.6 * (vn(XX, YY, 2.4, 41) > .5)))[on]
    for pts, w0, w1 in SNAG[art]:
        length = np.concatenate([[0], np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])])])
        best, side = np.full((N, N), 9.0), np.zeros((N, N))
        for t in np.linspace(0, length[-1], 260):
            cx, cy = (np.interp(t, length, [q[i] for q in pts]) for i in (0, 1))
            w = (w0 + (w1 - w0) * t / length[-1]) / 2
            e = np.hypot(XX + .5 - cx, YY + .5 - cy) - w
            m = e < best
            best, side = np.where(m, e, best), np.where(m, ((XX + .5 - cx) - 0.55 * (YY + .5 - cy)) / max(w, .7), side)
        wood = best < 0.18
        st = 4.7 + 2.9 * np.clip(side, -1, 1) + 1.6 * (vn(XX * 2.2, YY * 0.5, 2, 44) - 0.5)
        im[wood] = colours('ut_gorge_snag', np.round(st))[wood]


# ---- the bald eagle

# It faces the water. k the darkest brown, b brown, l a paler feather edge, w white, s white in shade, e the eye,
# y the yellow bill and feet, o the bill's hook. Each pose: how far its first row lies from the seat, then its rows.
# The feet stay in one place; only the head, the plumage and the wing on our side move.
EAGLE = {
    'near': {
        'rest': (0, """
.....www
....wwwww
...ywewwww
..yyywwwww
..o..wwwsb
.....bwwbbb
....kbbbbblb
....kbbbbbbbb
....kbbbblbbb
....kkbbbbblb
.....kbbbblbbk
.....kkbbbbbkk
......kkbbkkkk
.....yyykkkkk
.......y..wwk
...........www
...........ssw
............s"""),
        'turn': (0, """
......www
.....wwwww
.....wwwewy
.....wwwwyyy
.....bwwws.o
.....bbwwbb
....kbbbbblb
....kbbbbbbbb
....kbbbblbbb
....kkbbbbblb
.....kbbbblbbk
.....kkbbbbbkk
......kkbbkkkk
.....yyykkkkk
.......y..wwk
...........www
...........ssw
............s"""),
        'down': (2, """
....www
...wwwwwb
..wwwwwwbb
..wewwwsbbb
..yywwwbbblb
..yy.kbbbbbbb
..o..kbbblbbb
....kkbbbbblb
.....kbbbblbbk
.....kkbbbbbkk
......kkbbkkkk
.....yyykkkkk
.......y..wwk
...........www
...........ssw
............s"""),
        'ruffle': (0, """
.....www
....wwwww
...ywewwww
..yyywwwwww
..o.wwwwwsbb
...wbwwwbbbbb
...kblwbbblbb
..kbbbblbbbblb
...kblbbbbbbbbb
..kkbbbblbbblbb
...kkbblbbbbbbk
....kkbbbblbkkk
.....kkkbbkkkkk
.....yyykkkkk
.......y..wwk
...........www
...........ssw
............s"""),
        'half': (-1, """
...........kk
.....www..kbbk
....wwwww.kblbk
...ywewwwwbbbbbk
..yyywwwwwbblbbk
..o..wwwsbbbbbblk
.....bwwbbbblbb.k
....kbbbbblbbbk
....kbbbbbbbbbk
....kbbbblbbbb
....kkbbbbblb
.....kbbbblbbk
.....kkbbbbbkk
......kkbbkkkk
.....yyykkkkk
.......y..wwk
...........www
...........ssw
............s"""),
        'open': (-5, """
..............kk..k
............kkbbk.kk
...........kbbblbkbk
..........kbbblbbbbbk
.........kkbbbblbblbk
.....www.kbbblbbblbbk
....wwwwwkbbbblbbblkk
...ywewwwbbbbbblbbb.k
..yyywwwwbbbbbbblbkk
..o..wwwsbbbbbbbb.k
.....bwwbbbblbbbk
....kbbbbblbbbk
....kbbbbbbbbb
....kbbbblbbb
....kkbbbbblb
.....kbbbblbbk
.....kkbbbbbkk
......kkbbkkkk
.....yyykkkkk
.......y..wwwk
...........wwww
...........ssww
............s.s""")},
    'far': {
        'rest': (0, """
....www
...ywewww
..yywwwww
..o.wwsbb
....bbbblb
....kbbbbbb
....kbbblbb
....kkbbbbbk
.....kbbbbkk
....yykbkkk
......y.wwk
.........ws
.........s"""),
        'turn': (0, """
.....www
....wwwewy
....wwwwyy
....bwwwbo
....bbbblb
....kbbbbbb
....kbbblbb
....kkbbbbbk
.....kbbbbkk
....yykbkkk
......y.wwk
.........ws
.........s"""),
        'down': (1, """
...www
..wwwwwb
..wewwsbb
..yywwbblb
..yykbbbbbb
..o.kbbblbb
....kkbbbbbk
.....kbbbbkk
....yykbkkk
......y.wwk
.........ws
.........s"""),
        'ruffle': (0, """
....www
...ywewww
..yywwwwww
..owwwwsbbb
...kbwbbblbb
...kbbblbbbb
..kkbbbbblbb
...kkbbbbbbk
....kkbbbkkk
....yykbkkk
......y.wwk
.........ws
.........s"""),
        'half': (-1, """
.........kk
....www.kbbk
...ywewwwbbbk
..yywwwwwbblk
..o.wwsbbbbbbk
....bbbbbbbb.k
....kbbbbbbk
....kbbblbbb
....kkbbbbbk
.....kbbbbkk
....yykbkkk
......y.wwk
.........ws
.........s"""),
        'open': (-2, """
...........kk.k
.........kkbbkbk
........kbblbblbk
....wwwwkbbblbbblk
...ywewwwbbbblbbk
..yywwwwwbbbbbl.k
..o.wwsbbbbbbbk
....bbbbbbbb
....kbbbbbbk
....kbbblbb
....kkbbbbbk
.....kbbbbkk
....yykbkkk
......y.www
.........wws
.........s""")}}
COAT = {'k': '#180F1E', 'b': '#301C28', 'l': '#664238', 'w': '#FFFCF4', 's': '#C4BCDC', 'e': '#1A1020', 'y': '#FFC42C', 'o': '#E88C1C'}
SEAT = {True: (43, 10), False: (44, 30)}                        # the sprite's left column and top row


# what it does, by the pose from which each begins
ACTS = [(0, 'rest'), (6, 'turn'), (9, 'rest'), (10, 'down'), (16, 'ruffle'), (18, 'half'), (19, 'open'), (23, 'half'),
        (24, 'ruffle'), (26, 'rest')]


def eagle(im, art, p):
    x0, y0 = SEAT[art]
    up, rows = EAGLE['near' if art else 'far'][[name for start, name in ACTS if start <= p][-1]]
    for j, row in enumerate(rows.strip('\n').split('\n'), y0 + up):
        for i, ch in enumerate(row, x0):
            if ch in COAT and 0 <= j < N and 0 <= i < N:
                im[j, i] = arr(COAT[ch])


_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        far_ridge(im, art)
        L = cliff(art)
        L['ice'], L['water'] = ice(im, art)
        L['extras'] = extras(art, L)
        L['im'] = im
        _STILL[art] = L
    return _STILL[art]


def frame_at(p, art):
    L = still(art)
    im = L['im'].copy()
    paint_cliff(im, art, L, p)
    lead(im, art, L, p)
    veil(im, L, p)
    snag(im, art)
    eagle(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'gorge')


if __name__ == '__main__':
    skies = {'evening': sky_stops(False)[:3],
             'ut_gorge_sky up to its limit': [(0, ramp('ut_gorge_sky', 0)), (25, ramp('ut_gorge_sky', SKY_TEXT_MAX)),
                                              (63, ramp('ut_gorge_sky', 4))]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)} | {COAT[c] for c in 'kbwy'}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
