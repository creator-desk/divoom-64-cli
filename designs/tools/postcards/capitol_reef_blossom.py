"""capitol-reef-blossom: Fruita Orchards, the old orchards under Capitol Reef in flower.

The picture. A spring morning. The great wall of Capitol Reef fills the back of the picture in its own layers, from the
foot up: a chocolate-red slope of thin ledges, a grey-green and purple band, a sheer orange-red wall cut by upright
cracks and streaked with dark varnish, and a few broad pale domes on top, under a deep blue sky. Below it lie the
orchards: rows of small trees, and near us big old fruit trees, low and gnarled, in full pink and cream flower over
fresh grass. The sun comes from the upper right, so the right of each clump and of each buttress is lit.

Something alive. Three mule deer graze between the trees: a doe near us, another by the far tree and a young one
further off. The doe lowers her head to the grass, feeds, lifts it again and flicks an ear; the second takes two steps
and goes on feeding; the young one looks up for a while. A breath of wind crosses the crowns from the right and shakes
petals loose, which come down one or two at a time, and the light on the cliff warms and eases.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the doe with her head up.

The face. The scene is drawn again for the lower half, the cliff's top below row 28. The near tree rises beside the
clock in the left column, and keeps still there. The art version fills the panel.

The sky and the rock are the Utah series' own ramps (ut_sky, ut_rock, ut_pink, ut_juniper); ut_reef_* belong to this design.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'capitol-reef-blossom'
FRAMES, SPEED = 48, 200
META = {"title": "Fruita Orchards", "category": "nature",
        "description": "The old orchards of Fruita in blossom beneath Capitol Reef's red cliffs, petals drifting down "
                       "as mule deer graze. #utah #capitolreef #pixelart"}
# the series' pair: a warm white clock and a honey-gold date
TEXT = ('#FFFAF0', '#FFD884')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # deep clean blue by day: 0-3 overhead, 5-8 down to a pale, clear horizon (never grey)
    'ut_sky': pk.make_ramp(['#0A1C5C', '#10348A', '#1C54B4', '#3C84D8', '#80B8F0', '#CCE4FA']),
    # sunrise and sunset: 0-3 violet overhead, 4-6 rose, 7-10 coral to gold at the horizon
    'ut_dawn': pk.make_ramp(['#1E1650', '#42257A', '#843C8C', '#D05C84', '#F8906C', '#FFC874', '#FFEDB4']),
    # red-orange sandstone: violet in shade, brick, red-orange, gold in full sun
    'ut_rock': pk.make_ramp(['#34183E', '#642444', '#9C3438', '#D0502C', '#F0782C', '#FFA848', '#FFDC90']),
    # pink and salmon sandstone: plum in shade, rose, salmon, pale peach
    'ut_pink': pk.make_ramp(['#48264E', '#82405A', '#C0605C', '#E68A6A', '#F8B088', '#FFD0AC', '#FFECD4']),
    # juniper and cottonwood at the cliff's foot
    'ut_juniper': pk.make_ramp(['#0A1E2C', '#14363A', '#235040', '#447048', '#7E9A54', '#C0C878']),
    # blossom: plum in shade, rose, pale pink, warm white in the sun
    'ut_reef_pink': pk.make_ramp(['#54285A', '#8E4678', '#CC7698', '#F0A4B4', '#FFD0D0', '#FFF2E6']),
    # apple and pear blossom: violet in shade to cream
    'ut_reef_cream': pk.make_ramp(['#50386A', '#86688E', '#C49CAA', '#ECCFC0', '#FFEED2', '#FFFCEC']),
    # spring grass: blue-green in shade to yellow-green in the sun
    'ut_reef_grass': pk.make_ramp(['#0C3034', '#16543A', '#2E8038', '#62AC3C', '#A0D450', '#DCF090']),
    # the ledgy slope at the cliff's foot: chocolate red
    'ut_reef_foot': pk.make_ramp(['#2E1230', '#561E34', '#80302E', '#A84832', '#D07048', '#F0A070']),
    # the soft band above it: purple below, grey-green above
    'ut_reef_purple': pk.make_ramp(['#2E1E48', '#54386A', '#7E5680', '#A87C90', '#D0AAA4']),
    'ut_reef_green': pk.make_ramp(['#2A3A50', '#4A6464', '#74907C', '#A2B894', '#D4DCB0']),
    # old bark
    'ut_reef_bark': pk.make_ramp(['#1E1228', '#3A2234', '#5E3C40', '#94665A', '#CE9C7C']),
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
        return [(0, ramp('ut_sky', 1.0)), (6, ramp('ut_sky', 2.0)), (12, ramp('ut_sky', 3.4)),
                (20, ramp('ut_sky', 5.0)), (63, ramp('ut_sky', 6))]
    return [(0, ramp('ut_sky', 1.2)), (14, ramp('ut_sky', 2.7)), (25, ramp('ut_sky', 4.1)), (34, ramp('ut_sky', 5.6)),
            (63, ramp('ut_sky', 6))]


def curve(pts, x):
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the cliff

# the rim of the sheer wall, the wall's foot and the top of the grey-green band's lower edge, and the slope's foot
RIM = {True: [(0, 9), (7, 8.4), (16, 8.8), (17, 10), (30, 10.4), (31, 12.2), (41, 12.6),
             (43, 15), (52, 15.6), (54, 17), (64, 18)],
       False: [(0, 31), (14, 30.6), (15, 31.4), (28, 31.6), (29, 33), (41, 33.2), (43, 34.6), (54, 35), (64, 36)]}
WALL_FOOT = {True: [(0, 26), (12, 27), (20, 25.4), (29, 26.8), (36, 27.2), (45, 29.2), (54, 28.6), (64, 30)],
             False: [(0, 40), (12, 40.6), (20, 39.4), (29, 41.4), (36, 40.2), (46, 42), (54, 41), (64, 42.4)]}
SLOPE_FOOT = {True: 40, False: 49}
BAND = {True: (2.6, 2.4), False: (1.5, 1.5)}                    # how deep the grey-green and the purple beds are
# the pale domes standing back on top: middle, half width left and right, height over the rim
DOMES = {True: [(22, 12, 7, 4.4), (33.4, 4, 9, 2.8), (3, 9, 6, 3.0)],
         False: [(23, 9, 6, 2.4), (33, 4, 8, 1.8)]}


def cliff(im, art):
    """The reef: {cells, ramp name per cell, step}. Painted by `paint_cliff`, so that its light can change."""
    z = 1.0 if art else 0.75
    rim, foot = np.round(curve(RIM[art], XX)), curve(WALL_FOOT[art], XX)
    foot = np.round(foot + 1.2 * z * (vn(XX, 0 * XX, 4.6, 12) - 0.5))
    which, step = np.full((N, N), '', dtype=object), np.zeros((N, N))

    # domes of pale sandstone, behind the rim
    for mx, wl, wr, high in DOMES[art]:
        u = (XX - mx) / np.where(XX < mx, wl, wr)
        top = np.round(curve(RIM[art], mx) - high * np.sqrt(np.clip(1 - np.abs(u) ** 2.4, 0, 1)) + 0.8)
        on = (np.abs(u) < 1) & (YY >= top) & (YY < rim)
        which[on] = 'ut_pink'
        bed = np.where(np.round(YY + 0.12 * XX) % 3 == 0, -1.3, 0)
        step[on] = (6.6 + 1.9 * u - 0.5 * (YY - top) + bed)[on]

    # the wall: buttresses and cracks as a plan of depths; what faces the sun (right) is lit
    def plan(x, y):
        x = x + 1.6 * (vn(x * 0.3, y, 7, 15) - 0.5)
        return 5.2 * vn(x, 0 * x, 9 * z, 16) + 2.4 * vn(x, 0 * x, 4.2 * z, 17) + 1.1 * vn(x, y * 0.12, 2.0, 18)
    face = (YY >= rim) & (YY < foot)
    tilt = (plan(XX - 0.6, YY) - plan(XX + 0.6, YY)) / 1.2
    s = 4.6 + 2.5 * np.clip(tilt, -1.4, 1.3)
    s += 0.9 * (vn(XX * 0.4, YY, 3.0, 19) - 0.5)
    # dark varnish hangs from the rim in streaks of unlike length
    streak = vn(XX, 0 * XX, 1.9, 20)
    long = (foot - rim) * (0.35 + 0.65 * vn(XX, 0 * XX, 2.6, 21))
    s = np.where((streak > 0.66) & (YY - rim < long) & (YY - rim > 1), s - 1.9, s)
    # cracks: thin, dark, a little crooked, each from its own row to its own row
    for x0, a, b, seed in CRACKS[art]:
        for y in range(N):
            x = int(round(x0 + 3.2 * (float(vn(y, 5 * seed, 9.0, 22)) - 0.5) - 0.06 * (y - a)))
            if 0 <= x < N and face[y, x] and a <= y <= b:
                s[y, x] = 1.4 + 1.2 * float(vn(y, seed, 2.0, 27))
    # thin ledgy beds along the rim, and a shelf part-way down
    ledge = vn(XX, 0 * XX, 4.5, 28)
    s = np.where(YY == rim, np.where(ledge > 0.36, 7.4, 4.6), s)
    s = np.where((YY == rim + 1) & (ledge > 0.36), 3.6, s)
    s = np.where((YY == rim + 2) & (ledge > 0.52), 5.8, s)
    which[face], step[face] = 'ut_rock', s[face]

    # the soft beds and the ledgy slope below, in spurs that fan down
    g, p = BAND[art]
    low = (YY >= foot) & (YY < SLOPE_FOOT[art] + 4)
    down = YY - foot
    spur = vn(XX + 0.35 * down * np.sign(vn(XX, 0 * XX, 11, 24) - 0.5), 0.3 * down, 3.4, 23)
    s = 2.6 + 4.6 * spur
    edge = 0.8 * (vn(XX, 0 * XX, 2.4, 25) - 0.5)
    green = low & (down < g + edge)
    purple = low & ~green & (down < g + p + edge)
    red = low & ~green & ~purple
    which[green], step[green] = 'ut_reef_green', (s + 0.9)[green]
    which[purple], step[purple] = 'ut_reef_purple', s[purple]
    beds = (np.round(YY - 0.05 * XX + 1.2 * vn(XX, 0 * XX, 8, 26)) % 3 == 0)
    s = np.where(beds, s + 1.6, s - 0.5)
    which[red], step[red] = 'ut_reef_foot', s[red]
    return which, whole(np.clip(step, 0.6, 9.2))


CRACKS = {True: [(13, 8, 22, 1), (22.5, 10, 30, 2), (29, 13, 24, 3), (34.5, 12, 30, 4),
                (41, 15, 27, 5), (49, 16, 30, 6)],
          False: [(16, 31, 39, 1), (25, 31, 42, 2), (34, 33, 42, 4), (41, 35, 41, 5), (49, 34, 42, 6)]}


def paint_cliff(im, art, warm):
    which, step = still(art)['cliff']
    for name in ('ut_pink', 'ut_rock', 'ut_reef_green', 'ut_reef_purple', 'ut_reef_foot'):
        m = which == name
        im[m] = colours(name, np.minimum(step + warm * (1.0 if name == 'ut_rock' else 0.6), 9.6))[m]


# ---- the meadow

GRASS = {True: [(0, 41), (20, 40), (40, 40.6), (64, 41.4)], False: [(0, 48), (20, 47), (40, 47.6), (64, 48.6)]}
# sunny clearings, where the deer stand out: middle, half width, half height
SUNNY = {True: [(30, 54, 24, 10), (46, 48, 16, 5), (32, 45, 10, 4)],
         False: [(27, 57, 14, 7), (46, 54, 9, 4), (36, 51, 7, 3)]}
# the shade under the near trees, to the left of each: middle, half width, half height
SHADE = {True: [(7, 57, 18, 3.6), (56, 54, 10, 2.0)], False: [(5, 59.4, 15, 2.8), (57, 58.6, 9, 1.7)]}


def meadow(im, art):
    top = np.round(curve(GRASS[art], XX))
    on = YY >= top
    near = (YY - top) / (63 - top)
    s = 5.2 + 0.4 * near + 1.5 * (vn(XX + 1.5 * YY, 3.2 * YY, 11, 41) - 0.5)
    s = s + 0.9 * (vn(XX, 2 * YY, 3, 42) - 0.5)
    s = np.where(YY - top < 2, s - 1.4, s)
    for mx, my, w, h in SUNNY[art]:
        s += (0.9 if art else 1.6) * ease(1.7 - 1.7 * np.hypot((XX - mx) / w, (YY - my) / h))
    if art:                                                     # the near edge lies under a tree behind us
        s = s - 1.6 * ease((YY - 58.5 - 2.5 * vn(XX, 0 * XX, 9, 45)) / 2.5)
    for mx, my, w, h in SHADE[art]:
        d = np.hypot((XX - mx) / w, (YY - my) / h) + 0.45 * (vn(XX, 2 * YY, 2.6, 43) - 0.5)
        s = np.where(d < 1, 2.6 + 1.6 * np.clip(d - 0.55, 0, 1) + 1.4 * (vn(XX, 2 * YY, 2.2, 44) > 0.74), s)
    im[on] = colours('ut_reef_grass', whole(s))[on]


# ---- trees

# Each tree: where its trunk meets the grass; its boughs, as lines from the trunk with their first and last width; and
# the seed of its blossom; none hangs below row `low`; the holes where cliff and twigs show through.
TREES = {
    True: [
        dict(ramp='ut_reef_cream', low=44, seed=7, holes=[(52.6, 33, 1.4)],
             wood=[([(57, 52), (56.2, 48), (57.4, 44.6), (54, 40), (49, 36.4), (46, 35)], 4, 1),
                   ([(57.4, 45), (60, 40), (60.4, 33), (58, 27)], 2.6, 1), ([(60, 40), (64, 37)], 2, 1),
                   ([(54, 40), (54, 34), (51, 28)], 1.6, 1)]),
        dict(ramp='ut_reef_pink', low=43, seed=11, holes=[(16.4, 34, 1.6)],
             wood=[([(9, 57), (10, 54), (9.2, 50), (11.6, 45), (13.6, 41), (18, 38), (21, 36.6), (24, 36)], 5, 1),
                   ([(9.4, 50), (5, 43), (4, 34), (7, 26)], 3, 1), ([(13, 42), (12, 37), (15, 31), (14, 23)], 2.4, 1),
                   ([(5, 42), (0, 38)], 2, 1), ([(18, 38), (20, 33), (20, 27)], 1.6, 1)])],
    False: [
        dict(ramp='ut_reef_cream', low=49, seed=7, holes=[],
             wood=[([(58, 56), (57.4, 53), (58, 50.6), (55, 47), (51, 44.6)], 3, 1),
                   ([(58, 51), (60, 46), (58.6, 40)], 2, 1), ([(60, 47), (64, 44)], 1.4, 1)]),
        dict(ramp='ut_reef_pink', low=50, seed=11, holes=[(11, 35, 1.7), (11.4, 41, 1.5), (3.4, 44.4, 1.3)],
             top=[(-1, 25.4, 2.8, .5), (3, 23.8, 2.7, .8), (6.4, 27, 2.6, .7), (2, 27.6, 2.6, 1), (8.6, 30.6, 2.5, .9)],
             wood=[([(6, 60), (6.6, 57), (5.6, 54), (7, 50.6), (12, 46.4), (16, 44)], 4, 1),
                   ([(6, 53), (3, 47), (2.4, 38), (3, 30)], 2.6, 1), ([(7, 50.6), (8, 44), (9, 35)], 2, 1),
                   ([(3, 47), (-1, 43)], 1.6, 1), ([(2.4, 38), (-2, 32)], 1.6, 1),
                   ([(2.6, 37), (6, 34), (7.4, 32)], 1.4, 1)])]}


def along(pts, t):
    p = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    return np.interp(t * d[-1], d, p[:, 0]), np.interp(t * d[-1], d, p[:, 1]), d[-1]


def fan(tree, art):
    """Blossom along the outer part of every bough: a shaded clump behind it, sunny ones before it, gaps between."""
    out, rnd = list(tree.get('top', ())), np.random.RandomState(tree['seed'])
    z = 1.0 if art else 0.85
    for pts, w0, _ in tree['wood']:
        long = along(pts, 1)[2]
        start = 0.5 if w0 >= 3 else 0.3
        for t in np.arange(start, 1.001, 3.6 * z / long):
            x, y, _ = along(pts, t)
            for side, depth in ((-1, 0.0), (1, 0.55), (-0.4, 1.0)):
                r = (2.1 + 1.6 * rnd.rand()) * z * (1.1 if depth == 0 else 0.95)
                a = rnd.rand() * 2 * math.pi
                out.append((x + 2.1 * z * side + 1.6 * z * math.cos(a),
                            y - 0.8 + 1.8 * z * math.sin(a) - 1.2 * depth, r, depth))
    return sorted((c for c in out if c[1] + c[2] < tree['low']), key=lambda c: c[3])


def wood(im, tree):
    for pts, w0, w1 in tree['wood']:
        long = along(pts, 1)[2]
        for t in np.arange(0, 1.0001, 0.5 / long):
            x, y, _ = along(pts, t)
            w = w0 + (w1 - w0) * t ** 0.7
            for i in range(int(math.ceil(w))):
                px, py = int(round(x - w / 2 + i)), int(round(y))
                if 0 <= px < N and 0 <= py < N:
                    st = 5.4 if i == int(math.ceil(w)) - 1 and w > 1.6 else 1.6 + 1.0 * float(vn(px, py, 1.6, 51))
                    im[py, px] = arr(ramp('ut_reef_bark', st))


def crown(im, tree, gust, lo, hi):
    """The clumps of depth lo..hi: ragged rounds of small flowers, lit from the upper right. gust(x, y) is how hard the
    wind blows there, 0..1: a clump leans a pixel with it and shows more of its pale side."""
    gap = np.zeros((N, N), bool)
    for hx, hy, hr in tree['holes']:
        gap |= np.hypot(XX - hx, YY - hy) < hr * (0.7 + 0.5 * _hash(XX, YY, 63.0))
    mx, my = (np.mean([c[i] for c in tree['_clumps']]) for i in (0, 1))
    for i, (cx, cy, r, depth) in enumerate(tree['_clumps']):
        if not lo <= depth <= hi:
            continue
        g = gust(cx, cy)
        dx = -1 if g > 0.5 + 0.3 * _hash(float(i), 0.0, 61) else 0
        ux, uy = XX - cx - dx, YY - cy
        far = np.hypot(ux, uy * 1.12)
        key = (np.round(ux + cx), np.round(uy + cy))            # the flowers go with their clump
        rag = _hash(key[0], key[1], 62.0 + tree['seed'])
        on = (far < r * (0.78 + 0.42 * rag)) & ~gap
        s = 2.8 + 2.6 * depth + 3.0 * (ux * 0.62 - uy * 0.78) / r + 1.0 * (rag - 0.5) + 0.4 * g
        s = s + 0.09 * ((XX - mx) * 0.62 - (YY - my) * 0.78)    # the whole crown is round, too
        im[on] = colours(tree['ramp'], whole(np.clip(s, 0.8, 9.8)))[on]


# the rows of young trees at the cliff's foot: middle, foot row, half width, colour
ROWS = {True: [(24.4, 41.4, 2.4, 1), (29.6, 41, 2.2, 0), (34.6, 41.2, 2.5, 1), (40.4, 41, 2.2, 1), (45, 41.4, 2.4, 0),
               (51, 41.4, 2.4, 1), (25.4, 43.2, 2.8, 0), (39.6, 43.4, 3.0, 1), (46.6, 44.2, 3.3, 0)],
        False: [(19.4, 45.8, 1.9, 0), (24.4, 45.6, 2.1, 1), (28.8, 47.4, 1.9, 0), (32.6, 47.4, 1.8, 1),
                (36.8, 47.6, 2.0, 0),
                (41.4, 47.8, 1.8, 1), (45.4, 48, 2.0, 1), (50, 48.2, 1.9, 0),
                (43, 50.4, 2.8, 1)]}


def rows(im, art):
    top = curve(GRASS[art], XX)
    tall = 1.2 + 2.0 * vn(XX, 0 * XX, 3, 31)
    if not art:                                                 # low behind the doe's ears
        tall = np.where((XX > 16) & (XX < 28), 0.4, tall)
    hedge = (YY >= top - tall) & (YY < top + (1 if art else 0.5))
    im[hedge] = colours('ut_juniper', whole(2.0 + 2.6 * vn(XX, YY, 2, 32)))[hedge]
    for i, (mx, fy, w, pink) in enumerate(ROWS[art]):
        d = np.hypot((XX - mx + 1.2) / (w + 1), (YY - fy) / 1.0)
        shade = (d < 1) & (YY >= top)
        im[shade] = arr(ramp('ut_reef_grass', 3.0))
        for y in (int(fy), int(fy) - 1):
            im[y, int(round(mx))] = arr(ramp('ut_reef_bark', 1.8))
        # three touching rounds of unlike size: a low, wide, uneven crown
        s = np.full((N, N), -1.0)
        for dx, dy, q, lift in ((-0.45, 0.15, 0.62, -1.0), (0.55, 0.05, 0.56, 0.2), (0.02, -0.28, 0.66, 0.6)):
            dx = dx * (1 if i % 2 else -0.8)
            u, v = (XX - mx - dx * w) / (q * w), (YY - fy + 0.55 * w + 1.4 - dy * w) / (q * w * 0.86)
            on = np.hypot(u, v) < 0.9 + 0.3 * _hash(XX, YY, 33.0 + i)
            s = np.where(on, 5.2 + lift + 1.7 * (u * 0.62 - v * 0.78), s)
        on = s > 0
        im[on] = colours('ut_reef_pink' if pink else 'ut_reef_cream', whole(np.clip(s, 1.5, 8.4)))[on]


# ---- the deer

# b coat, l its sunny back, d its shade, r pale rump, t white tail, T its black tip, g near legs, G far legs, e ear,
# E inside of the ear, k eye, n nose, w pale muzzle and throat
DOE = {
    'up': ['..e....e...........',
           '..ee..ee...........',
           '...eEEe............',
           '...hhhh............',
           '..hkhhh............',
           '.nwhhhb............',
           '..wwhbb............',
           '....wbbbllllllll...',
           '....bbbbbbbbbbbrr..',
           '.....bbbbbbbbbbrrt.',
           '.....bbbbbbbbbbbrT.',
           '.....bbdddd.bbbb...',
           '.....g.G.....bbG...',
           '.....g.G.....g.G...',
           '.....g.G.....g.G...',
           '.....g.G.....g.G...'],
    'flick': ['.......e...........',
              '......ee...........',
              '.eeeEEe............',
              '...hhhh............',
              '..hkhhh............',
              '.nwhhhb............',
              '..wwhbb............',
              '....wbbbllllllll...',
              '....bbbbbbbbbbbrr..',
              '.....bbbbbbbbbbrrt.',
              '.....bbbbbbbbbbbrT.',
              '.....bbdddd.bbbb...',
              '.....g.G.....bbG...',
              '.....g.G.....g.G...',
              '.....g.G.....g.G...',
              '.....g.G.....g.G...'],
    'mid': ['...................',
            '...................',
            '...................',
            '...................',
            '...................',
            '...................',
            '..ee.e.............',
            '...eEe..llllllll...',
            '..hhhbbbbbbbbbbrr..',
            '.hkhhbbbbbbbbbbrrt.',
            '.hhwbbbbbbbbbbbbrT.',
            'nww..bbdddd.bbbb...',
            '.....g.G.....bbG...',
            '.....g.G.....g.G...',
            '.....g.G.....g.G...',
            '.....g.G.....g.G...'],
    'down': ['...................',
             '...................',
             '...................',
             '...................',
             '...................',
             '...................',
             '...................',
             '........llllllll...',
             '......bbbbbbbbbrr..',
             '.....bbbbbbbbbbrrt.',
             '.e..bbbbbbbbbbbbrT.',
             'ee.bbbbdddd.bbbb...',
             '.eEhbg.G.....bbG...',
             '.hhh.g.G.....g.G...',
             '.hkh.g.G.....g.G...',
             '.nww.g.G.....g.G...']}
SECOND = {
    'down': ['....lllllll..',
             '...bbbbbbbrr.',
             '..bbbbbbbbrrT',
             'e.bbbddd.bb..',
             'ehbb.gG..gG..',
             '.hhb.gG..gG..',
             '.nw..gG..gG..'],
    'step': ['....lllllll..',
             '...bbbbbbbrr.',
             '..bbbbbbbbrrT',
             'e.bbbdddbbb..',
             'ehbbgG..gbG..',
             '.hhbg.G.g.G..',
             '.nw.g.G.g.G..'],
    'up': ['e..e.........',
           'ee.e.........',
           '.hhh.........',
           'nhhbb........',
           '.wbblllllll..',
           '...bbbbbbbrr.',
           '...bbbbbbbrrT',
           '...bbdddbbb..',
           '...gG....gG..',
           '...gG....gG..',
           '...gG....gG..'],
    'turn': ['..e..e.......',
             '..ee.e.......',
             '...hhh.......',
             '..nhhb.......',
             '...wbblll....',
             '....bbbbrr...',
             '....bbbbrr...',
             '....bddbb....',
             '....gG.gG....',
             '....gG.gG....',
             '....gG.gG....']}
YOUNG = {
    'down': ['...llll.',
             '..bbbbbr',
             'ebbbbbbr',
             'hb.g..g.',
             'nh.g..g.'],
    'up': ['e.e.....',
           '.hh.....',
           'nhbllll.',
           '..bbbbbr',
           '..bbbbbr',
           '..g...g.',
           '..g...g.']}
COAT = {'b': '#5A3E32', 'l': '#A88262', 'd': '#422C2E', 'h': '#644638', 'r': '#F0DCC0', 't': '#FFF6E6', 'T': '#1C1424',
        'g': '#54382F', 'G': '#38262C', 'e': '#4A3234', 'E': '#CC9E88', 'k': '#140E1C', 'n': '#1C1424', 'w': '#E0CCB6'}
# where the feet of each stand: left column, row of the feet
PLACE = {True: {'doe': (19, 61), 'second': (42, 52), 'young': (29, 47)},
         False: {'doe': (18, 62), 'second': (42, 58), 'young': (30, 52)}}


def put(im, rows_, x0, foot, flip=False):
    for j, row in enumerate(rows_):
        for i, ch in enumerate(row[::-1] if flip else row):
            x, y = x0 + i, foot - len(rows_) + 1 + j
            if ch in COAT and 0 <= x < N and 0 <= y < N:
                im[y, x] = arr(COAT[ch])


def doe_at(p):
    """The doe: up, an ear flicks, down to feed, and up again."""
    if p == 3 or p == 27:
        return 'flick'
    return 'up' if p < 7 or p >= 23 else 'mid' if p in (7, 8, 21, 22) else 'down'


def second_at(p):
    """The second deer: (pose, columns moved, turned). Two steps to the left, feeds; turns, two steps back, feeds."""
    if p in (5, 7):
        return 'step', -1 if p == 5 else -3, False
    if p in (19, 21):
        return 'step', -2 if p == 19 else 0, True
    if p in (15, 16, 17):
        return ('turn' if p == 16 else 'up'), -3, p == 17
    if p in (29, 30, 31):
        return ('turn' if p == 30 else 'up'), 0, p != 31
    return 'down', 0 if p < 5 else -2 if p == 6 else -3 if p < 19 else -1 if p == 20 else 0, 17 < p < 29


def young_at(p):
    return 'up' if 9 <= p <= 14 or 24 <= p <= 26 else 'down'


# ---- wind, petals, light

def gust(p, art):
    """The breath of wind at pose p: one soft band that crosses from the right; none above row 30 on the face."""
    mid = 78 - 5.2 * (p - 4)

    def at(x, y):
        u = (x - mid + 0.3 * y) / 15.0
        g = math.cos(u * math.pi / 2) ** 2 if abs(u) < 1 else 0.0
        return g if art else g * float(ease((y - 31) / 5))
    return at


# each petal: the pose it lets go, where, the row it lands on, and the phase of its sway
PETALS = {True: [(8, 45, 37, 55, .4), (13, 19, 40, 58, 2.2), (17, 38, 41, 57, 1.2), (23, 16, 40, 55, 3.1),
                 (29, 46, 38, 54, 4.0)],
          False: [(8, 48, 45, 59, .4), (12, 14, 46, 60, 2.2), (18, 37, 46, 58, 1.2), (24, 15, 45, 58, 3.1),
                  (29, 50, 45, 57, 4.0)]}


def petals(im, art, p):
    for p0, x0, y0, land, ph in PETALS[art]:
        t = (p - p0) % BEATS
        y = y0 + 1.15 * t + 0.6 * math.sin(0.8 * t + ph)
        fall = min(range(BEATS), key=lambda i: abs(y0 + 1.15 * i - land))
        if t > fall + 3:
            continue
        u = min(t, fall)
        y = min(land, y0 + 1.15 * u + 0.6 * math.sin(0.8 * u + ph))
        x = x0 - 0.22 * u + 1.5 * math.sin(0.62 * u + ph) - 1.5 * math.sin(ph)
        q = int(round(y)), int(round(x))
        if 0 <= q[1] < N:
            a = 1.0 if t <= fall + 1 else 0.5
            im[q] += (arr('#FFDCDC') - im[q]) * a


def warm(p):
    """The light on the cliff: it warms from the right and eases again, in steps of a whole tone here and there."""
    u = (p - 6 - (63 - XX) / 12.0) / 19.0
    return 1.5 * np.where((u > 0) & (u < 1), 0.5 - 0.5 * np.cos(2 * math.pi * u), 0)


_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        _STILL[art] = dict(sky=im, cliff=cliff(im, art))
        ground = np.zeros((N, N, 3))
        meadow(ground, art)
        _STILL[art]['meadow'] = ground
        for t in TREES[art]:
            t['_clumps'] = fan(t, art)
    return _STILL[art]


def frame_at(p, art):
    L = still(art)
    im = L['sky'].copy()
    paint_cliff(im, art, warm(p))
    g = L['meadow']
    im = np.where(g.any(axis=2, keepdims=True), g, im)
    rows(im, art)
    at, wind = PLACE[art], gust(p, art)
    petals(im, art, p)
    put(im, YOUNG[young_at(p)], *at['young'])
    pose, dx, turned = second_at(p)
    put(im, SECOND[pose], at['second'][0] + dx, at['second'][1], turned)
    for t in TREES[art]:
        crown(im, t, wind, 0, 0.3)
        wood(im, t)
        crown(im, t, wind, 0.31, 1)
    put(im, DOE[doe_at(p)], *at['doe'])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'orchard')


if __name__ == '__main__':
    skies = {'morning': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
