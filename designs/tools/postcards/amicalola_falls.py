"""amicalola-falls: Amicalola Falls, for the Georgia series.

The picture. Early on a spring morning, the falls come over their lip high on a wooded mountainside and tumble down it
in steps, no two alike: a fan of water over broken beds, narrow at the top and wide at its foot; a jog to the right
along a tilted ledge; a steep slide that widens as it bends back to the left; and, under the footbridge, a broad
ragged apron that breaks over the rock into a small green pool between boulders. Wet brown rock shows through. The
woods stand close on both sides, pale with haze high up and deep and clear near us: new green leaf, dark hemlocks, two
redbuds in pink and a dogwood in white. Behind is the next mountain, lilac in the haze, under the series' blue, rose
and peach sky.

The footbridge is a plain wooden walkway. It crosses low down, climbs to the right, starts behind leaves on the left,
and meets the water where the falls are widest and bend, so that bridge and water never make a cross.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): the water slides down all the
while in soft broken dashes; two hikers on the bridge walk on four steps, stop to look up at the falls, and stroll
back to where they were, while a third stands by the bank; on the art version a red-tailed hawk soars across the
valley; the mist over the pool swells and thins. Frame 0: the hikers before the white water.

The face. The scene is drawn again, with a longer, slanting course: the falls start as a pale thread high on the right
slope, beside the date, and step down to the left and back in four unlike tiers. The clock and the date sit on open
sky, the water above row 29 stands still, and the hawk stays away, since the sky is the clock's. The art version comes
closer: the falls fill it from top to foot.

How the water is drawn. Each strand is a smooth run of points with a width (`strands`); a pixel knows how far across
its strand it lies (`flow`), which gives threads that fan and narrow with the water, and the dashes slide down the
threads (`falls`). `ledges` whiten the row where the water breaks and shade the row under it; `gaps` are beds of rock
that show through, and `islands` the leafy rocks the water parts round.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'amicalola-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Amicalola Falls", "category": "nature",
        "description": "Amicalola Falls tumbles in steps down a wooded mountainside in new green leaf, hikers tiny on "
                       "the footbridge across it. #georgia #waterfall #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date, for open morning skies
TEXT = ('#17103C', '#4A0A38')
SKY_TEXT_MIN = 2.5                    # the lowest step of ga_sky allowed behind the text for 4.5:1

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # morning sky: 0-2 dusk blue, 3-4 morning blue, 5-6 lilac to rose, 7-8 peach, 9-10 pale gold
    'ga_sky': pk.make_ramp(['#38489A', '#5C7CC6', '#8CB2E4', '#C2C6E4', '#F4C2BE', '#FFD0A6', '#FFEBC6']),
    # azalea, cherry and peach blossom: violet shade, rose, pink, palest pink
    'ga_pink': pk.make_ramp(['#3C1650', '#841C64', '#CE3480', '#F2669E', '#FFA2C2', '#FFE2E4']),
    # fresh spring green: lawns, new leaves, crops
    'ga_leaf': pk.make_ramp(['#0C2A3A', '#14483E', '#2A7040', '#5CA044', '#A6CE56', '#E8F2A0']),
    # evergreen: live oak, pine, cypress, palmetto
    'ga_oak': pk.make_ramp(['#0E1C32', '#15323E', '#225040', '#42723E', '#869C48', '#DCCC7C']),
    # marsh, creek and sea: deep blue-green to a peach-lit shine
    'ga_marsh': pk.make_ramp(['#0A2A42', '#125064', '#2A7E86', '#62AEA8', '#B0D8C4', '#FAECD0']),
    # pale stone, white paint, foam: violet in shade, cream in the sun
    'ga_stone': pk.make_ramp(['#3C3862', '#6A6892', '#A09EB6', '#D4CAC8', '#F6E8D8', '#FFFCF2']),
    # dark wood and bark: plum-black to a peach-lit edge
    'ga_wood': pk.make_ramp(['#1A1028', '#341F38', '#583842', '#885C54', '#C08E76', '#F2CCA6']),
    # distance: blue hills, lilac trees, peach haze
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
})


# ---- helpers the series shares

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
SUN = (0.64, -0.77)                   # toward the sun: upper right


def curve(pts, x):
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[int(y), int(x)] += (arr(c) - im[int(y), int(x)]) * a


pk.register_ramps({
    # falling water: slate blue where the rock shows through, ice blue, morning cream
    'ga_amicalola_water': pk.make_ramp(['#3A4A70', '#6888AE', '#A2C0D6', '#D6E6EA', '#F8F6EE', '#FFFDF4']),
    # wet dark rock: plum-black to a warm lit edge
    'ga_amicalola_rock': pk.make_ramp(['#1E1A30', '#382C40', '#584650', '#80685E', '#AE917A', '#E0C49E']),
})


# ---- the layout of each version

# skyline: the treetops against the sky, (x, row). rock: the bare wet face, (row, left, right). strands: the water,
# each a smooth run of (x, row, width), back to front. ledges: where it breaks, (x0, row, x1, row). bridge: its deck's
# ends. gaps: beds of rock that show through, as the ledges. islands: leafy rocks the water parts round. trees: the
# hand-placed ones, (kind, x, row of its middle or tip, radius or height; for blossom 1 large, 0 small).
PLAN = {
    True: dict(
        sky=[(0, 3.8), (5, 5.0), (10, 6.8), (15, 8.4), (63, 8.4)],
        ridge=[(0, 9), (20, 10), (30, 8), (44, 9), (64, 9)],
        skyline=[(0, 3), (6, 4), (13, 7), (21, 9.6), (28, 9), (34, 8.4), (41, 8), (47, 5), (54, 1), (64, -3)],
        rock=[(10, 32, 39), (12, 29, 41), (15, 25, 43), (22, 20, 47), (28, 22, 49), (34, 23, 50), (40, 21, 51),
              (47, 16, 48), (53, 9, 48),
              (60, 5, 50)],
        strands=[[(32.4, 11.4, 1.6), (32, 15, 2.2), (31, 19, 3.6), (30, 23, 5)],
                 [(28.6, 12.6, 1.6), (27.6, 16, 2.6), (27, 19, 3.6), (26.6, 22.6, 4.4), (27.4, 26, 2.6),
                  (27, 29, 1.6)],
                 [(35.6, 9.6, 4.6), (36.2, 14, 5.6), (36.4, 19, 7.4), (35.6, 23.4, 10)],
                 [(27, 22.8, 2), (30, 24.2, 2.4), (36, 25.2, 3.2), (42, 27, 4)],
                 [(35, 25, 3), (35, 28, 3), (35.4, 32, 3.4), (34, 36, 4)],
                 [(40, 25.6, 8), (40.6, 29, 7), (40, 34, 9.6), (38, 39, 13), (34.6, 44.6, 17), (30.6, 49, 15),
                  (27.6, 53.6, 19),
                  (25, 58.5, 25)]],
        ledges=[(34, 16, 39, 15), (24, 18, 26, 18), (33, 20, 37, 20), (26, 23, 31, 24), (40, 31, 44, 30),
                (37, 36, 41, 36),
                (42, 39, 46, 38), (33, 42, 37, 42), (23, 50, 30, 51), (33, 53, 38, 52), (17, 55, 23, 56)],
        islands=[(33.2, 30.4, 2.6)], gaps=[(38, 20, 42, 19), (28, 19, 30, 19), (41, 31, 45, 30), (35, 36, 38, 36),
                 (42, 39, 47, 38),
              (20, 54, 24, 54), (34, 50, 41, 49), (29, 56, 33, 55)],
        trees=[('fir', 9, 10, 15), ('fir', 56, 3, 14), ('fir', 49.4, 10, 12), ('ga_pink', 15, 22.4, 0),
               ('ga_leaf', 18.6, 29.6, 3.6), ('fir', 3.4, 23, 19), ('fir', 61, 20, 17), ('ga_pink', 56.6, 34, 1),
               ('ga_stone', 53, 23.4, 0), ('ga_leaf', 51.6, 38, 3.2),
               ('ga_leaf', 26, 11.4, 2.5), ('ga_leaf', 22.4, 16, 2.6), ('ga_leaf', 44, 13, 3.0),
               ('ga_oak', 46, 18, 2.6),
               ('ga_leaf', 25, 30.6, 2.9), ('ga_leaf', 23.6, 33.4, 3.2), ('ga_leaf', 27.4, 38, 2.4)],
        bridge=((4, 48), (58, 42.6)), pool=57, lip=11, crest=11, bird=(1, 0.7)),
    False: dict(
        sky=[(0, 3.8), (8, 5.0), (17, 6.6), (26, 8.2), (63, 8.2)],
        ridge=[(0, 25), (14, 27), (22, 25.4), (28, 23.6), (34, 24.6), (42, 26.6), (52, 25.6), (64, 25)],
        skyline=[(0, 13), (5, 18), (10, 24.6), (18, 28), (30, 28.6), (39, 27.6), (44, 24.4), (48, 20), (52, 17),
                 (57, 14.6), (64, 12)],
        rock=[(20, 50, 53), (23, 48, 55), (27, 41, 55), (31, 38, 53), (35, 31, 49), (40, 28, 46), (44, 28, 49),
              (48, 20, 50), (54, 13, 48), (61, 8, 50)],
        strands=[[(51, 18.6, 3.6), (51, 22, 4.6), (49.8, 27, 6)],
                 [(50, 27, 2), (46, 28, 2.4), (43, 29, 2.6)],
                 [(43.6, 28.4, 6), (43.2, 31, 6.6), (41.8, 35.4, 9)],
                 [(41, 35.6, 2), (37.4, 36.4, 2.2), (34.4, 37.4, 2.6)],
                 [(34.4, 36.8, 5.6), (34.2, 40, 7), (34.8, 43.4, 8.6)],
                 [(35, 43.6, 2.2), (39, 44.6, 2.4), (42, 45.6, 2.4)],
                 [(39.6, 44.6, 8), (38.6, 47.4, 11), (35.6, 50.4, 14), (32, 53.4, 15), (28, 57, 18), (26, 60.5, 22)]],
        ledges=[(48, 23, 50, 23), (44, 30, 47, 29), (41, 33, 44, 32), (38, 35, 40, 35), (31, 40, 34, 40),
                (24, 55, 30, 56), (34, 56, 37, 55)],
        islands=[], gaps=[(34, 52, 39, 51), (22, 57, 25, 57)],
        trees=[('fir', 5, 20, 14), ('fir', 60, 18, 15), ('ga_pink', 15, 35, 0), ('ga_leaf', 18.6, 42, 3.0),
               ('fir', 11, 36, 14), ('ga_leaf', 55.4, 20.6, 2.2), ('ga_leaf', 56, 25, 2.6),
               ('ga_leaf', 45.4, 25.4, 2.0),
               ('ga_stone', 56.4, 33.6, 0),
               ('ga_leaf', 51.4, 33, 2.6), ('ga_leaf', 36.6, 31.6, 2.6), ('ga_leaf', 46.8, 39.6, 2.5),
               ('ga_pink', 55.6, 42.4, 1), ('ga_leaf', 27.6, 37.6, 2.6), ('ga_leaf', 26.6, 43.6, 2.6)],
        bridge=((5, 53.4), (58, 48.4)), pool=59, lip=30, crest=18, bird=None),
}


# ---- the sky and the woods

def sky_stops(art):
    return [(y, ramp('ga_sky', s)) for y, s in PLAN[art]['sky']]


def crown(im, name, x, y, r, seed, haze, more=0.0, tall=1.0):
    """One tree's head: overlapping ragged clumps lit from the upper right, melted `haze` into the morning haze."""
    rnd = np.random.RandomState(seed)
    parts = [(0, 0.25, 0.78)] + [(0.62 * math.cos(a), 0.55 * math.sin(a), 0.5 + 0.14 * rnd.rand())
                                 for a in (2.4, 0.6, 3.6, 5.6, 4.6)]
    low, gain, top = {'ga_leaf': (4.3, 2.3, 8.2), 'ga_oak': (2.6, 2.0, 5.6)}[name]
    for i, (dx, dy, k) in enumerate(parts):
        cx, cy, cr = x + dx * r, y + dy * r * tall, k * r
        ux, uy = XX - cx, (YY - cy) / tall
        g = _hash(XX, YY, seed % 97 + 3.0 * i)
        on = np.hypot(ux, uy) < cr * (0.83 + 0.34 * g)
        form = ((XX - x) * SUN[0] + (YY - y) * SUN[1]) / r
        s = low + more + 0.9 * gain * (ux * SUN[0] + uy * SUN[1]) / cr + 0.7 * gain * form + 0.7 * (g - 0.5)
        c = colours(name, whole(np.clip(s, 1.2, top)))
        mist = arr(ramp('ga_haze', 7.0)) * 0.62 + arr(ramp('ga_leaf', 8)) * 0.38
        im[on] = (c + (mist - c) * haze)[on]


# sprays of blossom, hand-drawn: small open clusters on rising twigs, B the sunniest, c in shade
SPRAYS = [['......aB...',
           '..aB.abb.aB',
           '.abb..c.abb',
           'ab.c.aB..c.',
           'c..abbb.aB.',
           '..c.cb.cb..',
           '.....c.....'],
          ['....aB..',
           '.aB.bb..',
           'abb...aB',
           '.c.aB.bb',
           'ab.bbb.c',
           '.c..c...']]
PETAL = {'B': 1.3, 'a': 0.5, 'b': -0.4, 'c': -1.7}


def blossom(im, name, x, y, size, seed, haze):
    """A redbud or a dogwood in flower: a leafy head, and over it one open spray, so that
    green shows through."""
    crown(im, 'ga_leaf', x, y + 0.6, 4.0 if size else 3.2, seed, haze, -1.2)
    rows = SPRAYS[0 if size else 1]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in PETAL:
                c = arr(ramp(name, (7.2 if name == 'ga_pink' else 8.4) + PETAL[ch]))
                dot(im, round(x - len(row) / 2) + i, round(y - len(rows) / 2) + j,
                    c + (arr(ramp('ga_haze', 7)) - c) * haze)


def evergreen(im, x, y, h, seed, haze):
    """A hemlock: a narrow dark spire of drooping boughs, unlike on its left and right."""
    mist = arr(ramp('ga_haze', 5.0))
    for j in range(h):
        left = 0.16 * j + (1.5 if j % 4 == 2 else 0.7 if j % 4 == 3 else 0) * min(1, j / 5)
        right = 0.16 * j + (1.5 if j % 5 == 4 else 0.7 if j % 5 == 0 else 0) * min(1, j / 5)
        for px in range(int(round(x - left)), int(round(x + right)) + 1):
            s = 1.9 + 2.0 * (px > x) * (j % 5 in (2, 3, 4)) + 0.9 * (px == round(x - left)) * (j % 4 == 2)
            c = arr(ramp('ga_oak', s))
            dot(im, px, y + j, c + (mist - c) * haze)


def rock_edges(P):
    """The wet rock face's left and right edges for every row."""
    return [np.interp(YY[:, 0], [r[0] for r in P['rock']], [r[i] for r in P['rock']]) for i in (1, 2)]


def ridge(im, art):
    """The next mountain, far off in the haze."""
    top = np.round(curve(PLAN[art]['ridge'], XX) + 0.8 * vn(XX, 0 * XX, 3.0, 71))
    on = YY >= top
    im[on] = colours('ga_haze', 5.0 + 0.25 * (YY - top))[on]


def woods(im, art):
    """The steep slopes either side of the falls: crowns small and pale high up, large and clear near us."""
    P = PLAN[art]
    lo, hi = rock_edges(P)
    top = P['lip']
    rnd = np.random.RandomState(11 if art else 12)
    floor = YY > np.round(curve(P['skyline'], XX) + 1.5)
    near = np.clip((YY - top + 6) / (60 - top), 0, 1)
    base = colours('ga_oak', 2.0 + 1.5 * (1 - near))
    im[floor] = (base + (arr(ramp('ga_haze', 4.6)) - base) * 0.5 * (1 - near)[..., None])[floor]
    y, i = min(p[1] for p in P['skyline']) - 1.0, 0
    while y < 66:
        near = float(np.clip((y - top + 6) / (60 - top), 0, 1))
        r, x = 2.4 + 2.4 * near, -3.0 + 3 * rnd.rand()
        while x < 67:
            i += 1
            cx, cy, cr = x + rnd.rand(), y + 2.2 * (rnd.rand() - 0.5), r * (0.85 + 0.45 * rnd.rand())
            row = int(np.clip(cy, 0, 63))
            inside = lo[row] + 0.1 * cr < cx < hi[row] - 0.1 * cr and cy > P['crest'] + 1
            tone = 1.5 * (rnd.rand() - 0.6)
            dark = rnd.rand() < 0.24
            if cy - cr * 0.7 > float(curve(P['skyline'], cx)) and not inside:
                crown(im, 'ga_oak' if dark else 'ga_leaf', cx, cy, cr, i, 0.6 * (1 - near) ** 1.2,
                      0.5 if dark else tone)
            x += r * 1.7
        y += r * 1.0


def placed(im, art):
    """The trees set by hand: hemlocks, a redbud or two, a dogwood."""
    P = PLAN[art]
    top = P['lip']
    for i, (kind, x, y, r) in enumerate(P['trees']):
        haze = 0.5 * (1 - float(np.clip((y + (r if kind == 'fir' else 0) - top + 4) / (46 - top), 0, 1)))
        if kind == 'fir':
            evergreen(im, x, y, r, 5 + i, haze)
        elif kind in ('ga_leaf', 'ga_oak'):
            crown(im, kind, x, y, r, 200 + i, haze * 0.5)
        else:
            blossom(im, kind, x, y, r, 200 + i, haze * 0.4)


# ---- the rock

def rock(im, art):
    """The wet dark face the falls run over: tilted broken beds, each with a lit lip, darker under it."""
    P = PLAN[art]
    lo, hi = rock_edges(P)
    rag = 5.0 * (vn(YY, 0 * YY, 3.0, 5) - 0.5)
    rag2 = 5.0 * (vn(YY, 0 * YY, 3.0, 9) - 0.5)
    on = (YY >= P['rock'][0][0]) & (XX >= lo[:, None] + rag) & (XX <= hi[:, None] + rag2)
    bed = YY - 0.3 * XX + 5.0 * vn(XX, YY, 8.0, 21)
    n = np.floor(bed / 3.4)
    f = bed / 3.4 - n
    chip = _hash(np.floor((XX + 5 * _hash(n, 1.0, 6) + 0.4 * YY) / (3.6 + 2 * _hash(n, 2.0, 6))), n, 31)
    s = 2.9 + 3.0 * (chip - 0.4) + 1.9 * (f < 0.3) * (chip > 0.35) - 0.8 * (f > 0.7) + 1.0 * (XX / 63 - 0.4)
    im[on] = colours('ga_amicalola_rock', whole(np.clip(s, 0.6, 6.4)))[on]
    return on


def shrubs(im, art):
    """Fresh leaves that creep in over the rock's edges and on its ledges, so that it has no hard outline."""
    P = PLAN[art]
    lo, hi = rock_edges(P)
    rnd = np.random.RandomState(31)
    for i, y in enumerate(np.arange(P['crest'] + 3, 60, 4.4)):
        near = (y - 10) / 54
        r = 1.8 + 1.2 * near
        for k, edge in enumerate((lo, hi)):
            if rnd.rand() < 0.75:
                crown(im, 'ga_leaf', edge[int(y)] + (1.6 - 3.2 * k) * rnd.rand(), y + 2 * rnd.rand(), r,
                      400 + 2 * i + k, 0.3 * (1 - near), 1.2 * (rnd.rand() - 0.4))


def boulder(im, x, y, rx, ry, seed, tone=4.6):
    """A rounded boulder with a flat-cut, sunlit top and a dark foot."""
    ux, uy = (XX - x) / rx, (YY - y) / ry
    a = np.arctan2(uy, ux)
    on = (np.hypot(ux, uy) < 0.95 + 0.16 * (vn(a * 1.7 + 6, seed, 1.0, seed) - 0.5)) & (uy < 0.72)
    s = tone + 2.5 * (ux * SUN[0] + uy * SUN[1]) + 1.2 * (vn(XX, YY, 2.0, seed) - 0.5)
    im[on] = colours('ga_amicalola_rock', whole(np.clip(s, 0.8, 8.4)))[on]
    moss = on & (uy < -0.45) & (ux < 0.25) & (_hash(XX, YY, seed) < 0.75)
    im[moss] = colours('ga_leaf', whole(4.6 + 1.4 * ux))[moss]


# ---- the water

_FLOW = {}


def spline(pts, n=24):
    """A smooth line through (x, y, width) points (Catmull-Rom), as n rows a span."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


def flow(art):
    """Where the water runs: for every pixel its place across its strand (-1 .. 1), the strand, and the mask."""
    P = PLAN[art]
    best, side, who = np.full((N, N), 9.0), np.zeros((N, N)), np.zeros((N, N), int)
    for i, pts in enumerate(P['strands']):
        near, at = np.full((N, N), 9.0), np.zeros((N, N))
        for x, y, w in spline(pts):
            # a run along a ledge is measured up and down, not across
            level = abs(pts[-1][0] - pts[0][0]) > abs(pts[-1][1] - pts[0][1])
            d = (YY - y if level else XX - x) / (w / 2)
            far = np.maximum(np.abs(d), np.abs(XX - x if level else YY - y) / 0.6)
            at = np.where(far < near, d, at)
            near = np.minimum(near, far)
        on = near <= 1.0 + 0.34 * (vn(XX, YY, 2.0, 41 + i) - 0.5) * 2
        best, side, who = np.where(on, near, best), np.where(on, at, side), np.where(on, i, who)
    on = (best < 8) & (YY <= P['pool'] + 1)
    full = np.pad(on, 1, mode='edge').astype(int)             # no lone drops beside the run, no pinholes in it
    beside = full[:-2, 1:-1] + full[2:, 1:-1] + full[1:-1, :-2] + full[1:-1, 2:]
    on = (on & (beside >= 2)) | (beside >= 3)
    for x0, y0, x1, y1 in P['gaps']:                          # thin tilted beds of rock, most of them in from an edge
        row = np.round(y0 + (y1 - y0) * (XX - x0) / (x1 - x0))
        on &= ~((XX >= x0) & (XX <= x1) & ((YY == row) | ((YY == row + 1) & (XX > x0) & (XX < x1 - 1))))
    return side, who, on


def falls(art, p):
    """The falls at pose p, as (tone, mask): threads that fan with each strand, soft broken dashes sliding down two
    pixels a pose, slate where the rock shows through, and white where a ledge breaks the water."""
    P = PLAN[art]
    if art not in _FLOW:
        _FLOW[art] = flow(art)
    side, who, on = _FLOW[art]
    if not art:
        p = np.where(YY < 29, 0, p)                           # beside the clock the far water stands still
    wide = np.array([max(q[2] for q in pts) for pts in P['strands']])[who]
    thread = np.floor((side + 1) / 2 * np.maximum(2, wide * 0.62) + 0.9 * vn(XX, YY, 5, 3)) + 17 * who
    s = 6.9 + 4.6 * (vn(thread * 5.0, YY + 9 * _hash(thread, 3.0, 5), 6.0, 51) - 0.5)
    ph = 16 * _hash(thread, 2.0, 57)
    s = s + 1.5 * np.cos(2 * np.pi * (YY - 2 * p + ph) / 16)
    s = s + 1.0 * side - 1.0 * (side < -0.75)
    for x0, r0, x1, r1 in P['ledges']:
        row = np.round(r0 + (r1 - r0) * (XX - x0) / max(1, x1 - x0))
        at = (XX >= x0) & (XX <= x1)
        s = np.where(at & (YY == row), 9.4, s)
        s = np.where(at & (YY == row + 1) & (_hash(XX, 1.0, x0) > 0.2), 2.8, s)
        s = np.where(at & (YY == row + 2) & (_hash(XX, 2.0, x0) > 0.5), np.minimum(s, 5.0), s)
    return np.clip(s, 2.6, 9.4), on


def pool(im, art, p):
    P = PLAN[art]
    on = YY > P['pool']
    down = YY - P['pool']
    s = 4.4 - 0.28 * down + 1.8 * (vn(XX, YY * 3.4, 6.0, 61) - 0.5)
    ring = np.cos(2 * np.pi * (0.16 * np.hypot(XX - 24, 2.6 * down) - p / 16.0))
    s = s + 0.8 * (ring > 0.55)
    im[on] = colours('ga_marsh', whole(np.clip(s, 1.5, 7), 2))[on]


def mist(im, art, p):
    """Mist that breathes over the pool and beside the lower falls: soft, uneven, thickest at the water's foot."""
    P = PLAN[art]
    b = 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)
    foot = P['pool'] + 1.0
    for x, up, r, k in ((12, 1, 6.5, .7), (21, 0.6, 8, .8), (33, 1.0, 7, .7), (42, 2.4, 6, .55)):
        d = np.hypot((XX - x) / r, (YY - foot + up + 0.8 * b) / (r * (0.42 + 0.10 * b)))
        a = k * (0.72 + 0.28 * b) * np.clip(1 - d, 0, 1) ** 0.8 * (0.7 + 0.6 * vn(XX, YY, 6.0, int(x)))
        im += (arr(ramp('ga_amicalola_water', 8.6)) - im) * np.clip(a, 0, 1)[..., None]


# ---- the footbridge and its hikers

def deck_row(P, x):
    (x0, y0), (x1, y1) = P['bridge']
    return int(round(y0 + (y1 - y0) * (x - x0) / (x1 - x0)))


def bridge(im, art):
    """A plain wooden walkway, climbing to the right: planks with a lit edge, a beam under them, a thin handrail."""
    P = PLAN[art]
    (x0, _), (x1, _) = P['bridge']
    for x in range(x0, x1 + 1):
        y = deck_row(P, x)
        dot(im, x, y, ramp('ga_wood', 8.0))
        dot(im, x, y + 1, ramp('ga_wood', 2.6))
        if art:
            dot(im, x, y + 2, ramp('ga_wood', 1.4), 0.75)
    posts = range(x0 + 2, x1, 7 if art else 6)
    for x in posts:
        for j in (1, 2):
            dot(im, x, deck_row(P, x) - j, ramp('ga_wood', 3.6))
    for x in range(x0, x1 + 1):
        dot(im, x, deck_row(P, x) - 3, ramp('ga_wood', 5.4))


# each hiker: coat, trousers, hair or hat, pack
HIKERS = [('#E23A34', '#2A3464', '#3A2430', '#F2B43C'), ('#2468D0', '#4A3A50', '#E8C070', None),
          ('#F4B020', '#2C5A5C', '#4A2A28', '#7A3A8A')]
SKIN = '#E8A888'


def hiker(im, x, foot, who, step, small):
    """A tiny walker, two pixels wide: hair, face, coat, legs; a pack on the back (they walk to the left)."""
    coat, legs, hair, pack = HIKERS[who]
    tall = 2 if small else 3
    dot(im, x, foot, legs)
    dot(im, x + 1, foot, legs, 1.0 if not step else 0.35)
    if not small:
        dot(im, x, foot - 1, legs)
        dot(im, x + 1, foot - 1, legs)
    base = foot - (1 if small else 2)
    for j in range(tall):
        dot(im, x, base - j, coat)
        dot(im, x + 1, base - j, coat)
    if pack:
        dot(im, x + 2, base - tall + 1, pack)
        dot(im, x + 2, base - tall + 2, pack)
    dot(im, x, base - tall, SKIN)
    dot(im, x + 1, base - tall, hair)
    dot(im, x, base - tall - 1, hair)
    dot(im, x + 1, base - tall - 1, hair)


def walk(p):
    """How many pixels along the bridge the hikers stand from their looking place: they come on a few steps, look at
    the falls, go on a few steps, and later stroll back."""
    xs = [(0, 0), (6, 0), (7, -1), (8, -2), (9, -3), (10, -4), (20, -4), (21, -3), (22, -2), (23, -1), (24, 0),
          (32, 0)]
    return int(round(np.interp(p, [a for a, _ in xs], [b for _, b in xs])))


def hikers(im, art, p):
    P = PLAN[art]
    d = walk(p)
    for who, x in enumerate((30, 35, 49) if art else (30, 35, 46)):
        dx = d if who < 2 else 0
        moving = walk(p) != walk((p + 1) % BEATS)
        hiker(im, x + dx, deck_row(P, x + dx) - 1, who, moving and (p + who) % 2, not art)


# ---- the bird

# a red-tailed hawk, seen a little from above as it banks to the right: solid body, short tail, its far wing held up and
# back, its near wing longer and swept down
HAWK = {'glide': ['..dd.....',
                  '...dBB...',
                  'tt..BBb..',
                  '.tbbBBBhk',
                  '...wBB...',
                  '..wBd....',
                  '.dd......'],
        'raised': ['...d.....',
                   '...dBd...',
                   'tt..BBb..',
                   '.tbbBBBhk',
                   '...wBd...',
                   '..dd.....'],
        'spread': ['...ddB...',
                   'tt..BBb..',
                   '.tbbBBBhk',
                   '...wBB...',
                   '...wBd...',
                   '..dB.....',
                   '..d......']}
PLUMAGE = {'d': '#2A1C30', 'B': '#4E3432', 'b': '#6E4C3E', 'w': '#A87C5C', 't': '#B45C38', 'h': '#7C5844',
           'k': '#2A1C30'}
BEAT = ('glide', 'glide', 'glide', 'raised', 'spread', 'glide', 'glide', 'glide', 'glide', 'raised', 'spread', 'glide',
        'glide')


def bird(im, art, p):
    """A hawk crosses the valley once, from the left, soaring, with two slow wingbeats. It has the art version's sky; on
    the face the sky belongs to the clock, so there is none."""
    t = p - 11
    if PLAN[art]['bird'] is None or not 0 <= t < len(BEAT):
        return
    y0, dip = PLAN[art]['bird']
    body = {'glide': 3, 'raised': 3, 'spread': 2}             # the body keeps its line while the wings beat
    for j, row in enumerate(HAWK[BEAT[t]]):
        for i, ch in enumerate(row):
            if ch in PLUMAGE:
                dot(im, -5 + 6 * t + i, round(y0 + dip * math.sin(t / 4.0)) + 3 - body[BEAT[t]] + j, PLUMAGE[ch])


_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        ridge(im, art)
        woods(im, art)
        rock(im, art)
        shrubs(im, art)
        placed(im, art)
        _STILL[art] = im
    return _STILL[art]


def front(im, art):
    """What stands nearest: boulders in the pool, and the leaves that hide the bridge's left end."""
    for b in ((8, 60, 5, 4, 1), (20, 61.6, 3.4, 2.6, 2), (47, 59.6, 6, 4.6, 3), (39, 62, 4, 2.6, 4)):
        boulder(im, *b)
    by = PLAN[art]['bridge'][0][1]
    for i, (name, x, y, r) in enumerate((('ga_oak', 2, by + 9, 5.4), ('ga_leaf', 9, by + 2, 4.6),
('ga_leaf', 2, by - 1, 6.4),
                                         ('ga_oak', 62, by + 8, 6), ('ga_leaf', 60, by - 1, 5),
                                         ('ga_leaf', 56, by + 7, 4))):
        crown(im, name, x, y, r, 300 + i, 0.0)


def frame_at(p, art):
    im = still(art).copy()
    pool(im, art, p)
    s, on = falls(art, p)
    im[on] = colours('ga_amicalola_water', whole(s, 2))[on]
    for i, (x, y, r) in enumerate(PLAN[art]['islands']):
        boulder(im, x + 0.3, y + 0.8 * r, 1.25 * r, r, 60 + i, 3.0)
        crown(im, 'ga_leaf', x, y, r, 80 + i, 0.0)
    mist(im, art, p)
    bridge(im, art)
    hikers(im, art, p)
    front(im, art)
    bird(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'falls')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t),
rgb(ramp('ga_sky', SKY_TEXT_MIN + i / 10))) for t in TEXT for i in range(75)) >= 4.5
    skies = {'morning': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
