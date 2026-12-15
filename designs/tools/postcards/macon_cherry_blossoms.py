"""macon-cherry-blossoms: Cherry Blossom Creek, the second of the Georgia series.

The picture. A spring morning in a Macon park. Yoshino cherries in full bloom, nearly white pink with rose in their
shade, lean on dark forked trunks over a small creek: a large one on the left bank, one across from it, and three more
that shrink and pale into the haze, with sky between the boughs. The creek winds down from the far lawn, slides under
a plain little red footbridge that carries the sandy park path, and opens toward the viewer, blue-green with a peach
shine, the blossom mirrored in soft pink bars and fallen petals gathered in loose lines along its bank. A mallard drake
and a brown hen sit low on the near water.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. A breath of wind crosses the crowns from the right and a dozen
petals come loose; they sway down to the water and the slow current draws them up the creek and in under the bridge.
Meanwhile the two ducks paddle to the right, each with its small wake, turn, and paddle back to where they began.
Frame 0: the quiet before it, both ducks in clear view.

The face. The scene is drawn again, lower: the far crowns stay below the date, the two near trees rise only in the
side columns, and the clock and the date sit on open morning sky. The art version comes closer, under the crowns.

The ga_ ramps, the text's colours and the first helpers are Savannah Square's, the opener of the series; the
ga_macon_ ramps are this design's own (blossom, far blossom, its mirror in the creek, the bridge's red paint).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'macon-cherry-blossoms'
FRAMES, SPEED = 48, 200
META = {"title": "Cherry Blossom Creek", "category": "nature",
        "description": "Yoshino cherries in full bloom line a small creek in Macon, petals drifting under a little red "
                       "footbridge as ducks paddle past. #georgia #cherryblossom #pixelart"}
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
    # red clay (2-4), brick (5-6) and warm sand (7-10)
    'ga_clay': pk.make_ramp(['#46223E', '#843C48', '#BC604C', '#DE8C66', '#F4BC92', '#FFE8C8']),
    # pale stone, white paint, foam: violet in shade, cream in the sun
    'ga_stone': pk.make_ramp(['#3C3862', '#6A6892', '#A09EB6', '#D4CAC8', '#F6E8D8', '#FFFCF2']),
    # Spanish moss, lichen, bleached driftwood
    'ga_moss': pk.make_ramp(['#2A3C46', '#48605F', '#70887A', '#9CB098', '#CCD6B8', '#F4F0D4']),
    # dark wood and bark: plum-black to a peach-lit edge
    'ga_wood': pk.make_ramp(['#1A1028', '#341F38', '#583842', '#885C54', '#C08E76', '#F2CCA6']),
    # distance: blue hills, lilac trees, peach haze
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
    # Yoshino cherry: rose-mauve shade, dusty rose, pale pink, nearly white in the sun
    'ga_macon_bloom': pk.make_ramp(['#7C4C78', '#B0809E', '#D9AAC2', '#F2CEDB', '#FCE6E9', '#FFFAF4']),
    # the far cherries in the morning haze
    'ga_macon_far': pk.make_ramp(['#9484AC', '#B89CBC', '#D6B4CA', '#ECCCD6', '#F8E0E0', '#FFF0E8']),
    # blossom mirrored in the creek: blue-green shade, mauve, soft pink
    'ga_macon_mirror': pk.make_ramp(['#1F5F72', '#5A7F94', '#957FA2', '#C493B0', '#E6B4C4', '#FAD8D8']),
    # the footbridge's red paint
    'ga_macon_red': pk.make_ramp(['#4A1030', '#861830', '#C22430', '#E84638', '#FF7C58', '#FFC09C']),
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


def far_trees(im, line, foot, step=6.0, seed=0, name='ga_haze', scale=5.0, name_low=None):
    """A soft far row of trees in rounded unlike heads: line is its skyline [(x, row)], faded toward its foot."""
    top = curve(line, XX) - 2.6 * np.abs(np.sin(XX / scale + 3 * vn(XX, 0 * XX, 2.2 * scale, seed))) \
        - 1.0 * vn(XX, 0 * XX, 2.0, seed + 1)
    on = (YY >= np.round(top)) & (YY <= foot)
    down = (YY - top) / np.maximum(1, foot - top)
    s = step + 0.8 - 1.8 * (vn(XX, YY * 1.4, 3.2, seed + 2)) + 1.2 * down
    im[on] = colours(name, whole(s, 2))[on]
    return on


def layer(draw):
    """What draw(im) paints, as (picture, mask), to lay over each pose."""
    im = np.full((N, N, 3), -1.0)
    draw(im)
    return im, im[..., 0] >= 0


# ---- the picture's plan, for the art version and the face

def sky_stops(art):
    if art:
        return [(0, ramp('ga_sky', 2.0)), (10, ramp('ga_sky', 2.8)), (20, ramp('ga_sky', 4.6)),
                (28, ramp('ga_sky', 6.8)),
                (34, ramp('ga_sky', 9.0)), (63, ramp('ga_sky', 9.0))]
    return [(0, ramp('ga_sky', 2.6)), (10, ramp('ga_sky', 3.2)), (20, ramp('ga_sky', 4.8)), (30, ramp('ga_sky', 7.2)),
            (40, ramp('ga_sky', 9.2)), (63, ramp('ga_sky', 9.2))]


# horizon: where the lawn starts. creek: (row, left edge, right edge). trees, far to near: ramp, the row nothing hangs
# below, seed, size of a flower clump, and the wood as ([(x, y) ...], first width, last width).
PLAN = {
    True: dict(
        horizon=31,
        hills=[(0, 27), (16, 26), (30, 28), (46, 27), (64, 25)],
        creek=[(32, 36, 39), (33, 37, 43), (34, 41, 48), (35, 45, 50), (36, 42, 50), (37, 36, 48), (38, 31, 43),
               (40, 28, 41), (43, 27, 43),
               (46, 25, 45), (49, 17, 47), (52, 7, 47), (55, -2, 46), (59, -6, 43), (63, -9, 39)],
        bridge=dict(x=(20, 47), foot=46, rail=5),
        path=[[(46, 43, 2.2), (54, 41.4, 2), (66, 41.6, 2)], [(26, 46, 2), (16, 45, 2), (-2, 44, 1.6)]],
        trees=[
            dict(ramp='ga_macon_far', low=34, seed=3, z=.6, lift=0, wood=[
                ([(34, 33), (34.4, 30), (32, 27), (31, 24)], 1.4, 1), ([(34.4, 30), (37, 26), (37, 23)], 1, 1)]),
            dict(ramp='ga_macon_far', low=34, seed=5, z=.62, lift=.3, wood=[
                ([(50, 34), (49.6, 31), (52, 27), (53, 23)], 1.6, 1), ([(49.6, 31), (47, 27), (45, 25)], 1, 1)]),
            dict(ramp='ga_macon_bloom', low=36, seed=8, z=.76, lift=-.5, wood=[
                ([(24, 38), (24.6, 34), (22, 29), (19, 25)], 2, 1), ([(24.6, 34), (28, 29), (29.6, 24)], 1.6, 1)]),
            dict(ramp='ga_macon_bloom', low=38, seed=21, z=1.0, lift=.2, wood=[
                ([(59, 51), (58.2, 45), (59.6, 39), (56, 32), (51, 26), (47, 22)], 3.4, 1),
                ([(59.6, 39), (62, 30), (61, 21), (58, 13)], 2.4, 1), ([(56, 32), (55, 24), (52, 16)], 1.8, 1),
                ([(62, 30), (66, 25)], 1.6, 1)]),
            dict(ramp='ga_macon_bloom', low=38, seed=14, z=1.14, lift=.5,
                 more=[(37.6, 11, 2.2, .5), (41, 12.6, 1.8, .3), (24, 6, 2.6, .3), (28.6, 5, 2.1, .5)], wood=[
                ([(7, 51), (7.4, 45), (8, 39), (11, 32), (16, 25), (24, 18), (32, 13), (40, 11)], 4.6, 1),
                ([(8, 39), (4, 31), (2, 21), (5, 10)], 3, 1), ([(12.4, 30), (11.6, 20), (14.6, 10), (12, 0)], 2, 1),
                ([(2.4, 24), (-3, 17)], 1.8, 1), ([(20, 21), (24, 10), (27, 2)], 1.8, 1),
                ([(24, 18), (30, 20), (34, 22)], 1.4, 1)])],
        drake=(9, 59), hen=(26, 57)),
    False: dict(
        horizon=37,
        hills=[(0, 32), (16, 32), (30, 34), (46, 33), (64, 31)],
        creek=[(38, 37, 40), (39, 39, 45), (40, 44, 49), (41, 41, 49), (42, 35, 47), (43, 30, 43), (45, 28, 41),
               (48, 28, 43),
               (50, 25, 45), (53, 14, 47), (56, 2, 47), (59, -5, 45), (63, -9, 41)],
        bridge=dict(x=(20, 47), foot=50, rail=5),
        path=[[(46, 47, 2), (54, 45.6, 2), (66, 45.8, 2)], [(26, 50, 2), (16, 49, 2), (-2, 48, 1.6)]],
        trees=[
            dict(ramp='ga_macon_far', low=40, seed=3, z=.56, lift=0, wood=[
                ([(34, 39), (34.4, 37), (32, 34), (31, 32)], 1.4, 1), ([(34.4, 37), (37, 34), (37, 32)], 1, 1)]),
            dict(ramp='ga_macon_far', low=40, seed=5, z=.6, lift=.3, wood=[
                ([(50, 40), (49.6, 37), (52, 34), (53, 31)], 1.6, 1), ([(49.6, 37), (47, 34), (45, 32)], 1, 1)]),
            dict(ramp='ga_macon_bloom', low=42, seed=8, z=.7, lift=-.5, wood=[
                ([(24, 44), (24.6, 40), (22, 36), (19, 33)], 2, 1), ([(24.6, 40), (28, 36), (28.6, 33)], 1.6, 1)]),
            dict(ramp='ga_macon_bloom', low=42, seed=21, z=.9, lift=.2, wood=[
                ([(59, 54), (58.2, 49), (59.6, 43), (56, 37), (52, 33)], 3, 1),
                ([(58, 40), (56.6, 33), (52.6, 28.4)], 1.6, 1),
                ([(59.6, 43), (61.6, 34), (60.6, 25), (61.4, 16)], 2.2, 1), ([(61.6, 33), (66, 27)], 1.6, 1)]),
            dict(ramp='ga_macon_bloom', low=43, seed=14, z=1.0, lift=.5,
                 more=[(6.4, 34, 2, 0), (8.6, 34, 2, .5), (10.4, 37, 1.7, .5), (9.8, 39.2, 1.9, .5)], wood=[
                ([(7, 54), (7.4, 49), (7.6, 44), (10, 39), (15, 34.6), (21, 31.6)], 4.2, 1),
                ([(13, 36), (16, 32), (20, 28.6)], 1.4, 1), ([(7.6, 44), (4.4, 35), (3, 25), (5, 12)], 2.8, 1),
                ([(3, 26), (-2, 18)], 1.8, 1),
                ([(3.2, 30), (7, 23)], 1.4, 1)])],
        drake=(9, 62), hen=(26, 60)),
}


def edges(P):
    """The creek's left and right edge on every row, a little uneven."""
    r = P['creek']
    k = [q[0] for q in r]
    lo, hi = np.interp(YY, k, [q[1] for q in r]), np.interp(YY, k, [q[2] for q in r])
    near = np.clip((YY - k[0]) / 14, 0, 1)
    lo = lo + near * 2.2 * (vn(YY * 1.0, 0 * YY, 2.6, 81) - 0.5)
    hi = hi + near * 2.2 * (vn(YY * 1.0, 0 * YY, 2.6, 86) - 0.5)
    return np.round(lo), np.round(hi), YY >= k[0]


# ---- the ground

def lawn(im, P):
    on = YY >= P['horizon']
    near = (YY - P['horizon']) / (63 - P['horizon'])
    s = 6.8 - 1.7 * near + 1.2 * (vn(XX, 2.6 * YY, 6, 41) - 0.5)
    shade = vn(XX + 0.7 * YY, 2.6 * YY, 8, 47)
    s = np.where(shade > 0.56, s - 1.8, s)
    for t in P['trees']:                                        # the soft shade under each tree
        (x, y), w = t['wood'][0][0][0], 9 * t['z']
        s = s - 1.8 * (np.hypot((XX - x + 2) / w, (YY - y) / (0.28 * w)) < 1)
    im[on] = colours('ga_leaf', whole(np.clip(s, 2.2, 9)))[on]


def creek(im, P):
    """The creek: a peach shine far off and down its middle, deepening blue-green toward the banks, with the cherries'
    blossom mirrored in soft broken bars along both sides."""
    lo, hi, on = edges(P)
    wet = on & (XX >= lo) & (XX <= hi)
    u = (XX - (lo + hi) / 2) / np.maximum(1, (hi - lo) / 2)     # -1 at the left bank, 1 at the right
    down = (YY - P['creek'][0][0]) / (63.0 - P['creek'][0][0])
    bar = vn(XX * 0.3 + 9 * _hash(0 * XX, YY, 31), YY * 1.0, 1.6, 33)
    s = 7.4 - 1.3 * down - 1.2 * np.abs(u - 0.15) ** 1.8 + 1.8 * (bar - 0.5)
    shine = (np.abs(u - 0.15) < 0.55) & (YY % 2 == 1) & (bar > 0.42 + 0.14 * down)     # the peach sky
    s = np.where(shine, 8.6 - 0.6 * down, s)
    im[wet] = colours('ga_marsh', whole(np.clip(s, 3.6, 9.2)))[wet]
    # blossom in the water: long soft bars under the crowns, with blue between
    cloud = vn(XX + 3, YY * 1.7, 8.0, 36) + 0.5 * np.abs(u) - 0.28
    mir = wet & (cloud + 0.9 * (bar - 0.5) > 0.55) & (down > 0.12) & ((YY % 2 == 0) | (bar > 0.66))
    im[mir] = colours('ga_macon_mirror', whole(np.clip(6.6 + 3.4 * (bar - 0.5) - 0.8 * down, 2, 8.6)))[mir]
    # the banks: a lip of bright grass, and here and there its dark wet foot
    for x in (lo - 1, hi + 1):
        lip = on & (XX == x)
        im[lip] = colours('ga_leaf', whole(8.0 - 2.4 * vn(XX, YY, 2, 38)))[lip]
    sky = np.clip(1.1 - 4.4 * down, 0, 0.75)[..., None]          # far off it mirrors the blue of the sky
    im[wet] = (im + (colours('ga_sky', whole(3.2 + 1.4 * (bar > 0.5))) - im) * sky)[wet]
    foot = wet & (down > 0.2) & ((XX == lo) | (XX == hi)) & (vn(XX, YY, 2.4, 39) < 0.62)
    im[foot] = colours('ga_marsh', whole(2.2 + 0 * XX))[foot]
    return wet


def path(im, P):
    """The sandy park path that meets the bridge at both ends."""
    for pts in P['path']:
        for x, y, w in spline(pts, 40):
            for i in range(int(round(w))):
                r = int(round(y - w / 2 + i))
                dot(im, int(round(x)), r, ramp('ga_clay', 8 if i == 0 else 7))


# ---- the cherries

def along(pts, t):
    p = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    return np.interp(t * d[-1], d, p[:, 0]), np.interp(t * d[-1], d, p[:, 1]), d[-1]


def smooth(pts):
    return [(x, y) for x, y, _ in spline([(x, y, 1) for x, y in pts], 8)]


def wood(im, tree):
    """A cherry's dark forking wood: a lit edge toward the sun, rough bark in two tones."""
    haze = 0.45 if tree['ramp'] == 'ga_macon_far' else 0.0
    for pts, w0, w1 in tree['wood']:
        line = smooth(pts)
        long = along(line, 1)[2]
        for t in np.arange(0, 1.0001 if w0 >= 4 or tree['z'] < .7 else 0.86, 0.4 / long):
            x, y, _ = along(line, t)
            w = w0 + (w1 - w0) * t ** 0.7 + (1.4 * max(0, 1 - t * long / 3) if w0 > 2.8 else 0)
            n = int(math.ceil(w - 0.2))
            for i in range(n):
                px, py = int(round(x - w / 2 + i)), int(round(y))
                if 0 <= px < N and 0 <= py < N:
                    st = 5.0 if i == n - 1 and n > 2 else 1.4 + 1.2 * float(vn(px, py * .6, 1.6, 51))
                    st = max(st, 3.4 - 0.7 * w) if w < 2.6 else st
                    c = arr(ramp('ga_wood', round(st * 2) / 2))
                    im[py, px] = c + (arr(ramp('ga_haze', 3)) - c) * haze


def sprays(tree):
    """Where the blossom sits: small clusters strung along the outer part of every bough, a shaded one behind, sunny
    ones before it, with air between the boughs. (x, y, radius, depth 0..1)."""
    out, rnd, z = list(tree.get('more', ())), np.random.RandomState(tree['seed']), tree['z']
    for pts, w0, _ in tree['wood']:
        line = smooth(pts)
        long = along(line, 1)[2]
        for t in np.arange(0.46 if w0 >= 3 else 0.3, 1.04, 2.9 * z / long):
            x, y, _ = along(line, t)
            for side, depth in ((-1, 0.0), (1, 0.4), (-0.6, 0.7), (0.3, 1.0)):
                a, r = rnd.rand() * 2 * math.pi, (1.25 + 1.0 * rnd.rand()) * z * (1.25 if depth == 0 else 1)
                out.append((x + (2.5 * side + 1.4 * math.cos(a)) * z, y + (1.5 * math.sin(a) - 1.5 * depth) * z, r,
                            depth))
    return sorted((c for c in out if c[1] + c[2] < tree['low']), key=lambda c: c[3])


def crown(im, tree, wind, near):
    """Its clusters, behind the wood (near False) or before it: ragged small rounds, rose in shade and nearly white in
    the sun. wind(x, y), 0..1: a cluster leans a pixel with the breath and shows its pale side."""
    cs = tree['_sprays']
    my = np.mean([c[1] for c in cs])
    mx = np.mean([c[0] for c in cs])
    for i, (cx, cy, r, depth) in enumerate(cs):
        if (depth > 0.1) != near:
            continue
        g = wind(cx, cy)
        dx = -1 if g > 0.45 + 0.3 * _hash(float(i), 0.0, 61) else 0
        ux, uy = XX - cx - dx, YY - cy
        rag = _hash(np.round(ux + cx), np.round(uy + cy), 62.0 + tree['seed'])
        on = np.hypot(ux, uy * 1.1) < r * (0.72 + 0.5 * rag)
        s = 3.9 + 2.9 * depth + tree['lift'] + 2.2 * (ux * 0.62 - uy * 0.78) / max(r, 1) + 0.8 * (rag - 0.5)
        s = s + 0.08 * ((XX - mx) * 0.5 - (YY - my) * 0.86) / tree['z']
        im[on] = colours(tree['ramp'], whole(np.clip(s, 1.2, 10)))[on]


# ---- the footbridge

# where the deck steps, in columns from its left end, and how far it then stands above that end: it rises evenly to a
# long middle and falls again, a pixel at a time, each step between two pickets
RISE = [(0, 0), (5, 1), (11, 2), (23, 1)]


def deck(B, x):
    """The row of the deck's edge at column x."""
    return B['foot'] - [up for start, up in RISE if start <= max(x - B['x'][0], 0)][-1]


def bridge(im, B):
    """A low park footbridge at a slight slant: the sandy path runs straight on over its planks, between a slim beam
    in shade and one unbroken red rail on close, darker pickets, all of one height. The creek and the lawn show through
    the rail and daylight lies under the deck: a solid side, wide framed gaps or a dark inside read as a red tram or as
    lettering. Nothing crosses a picket, so no gap makes a cross."""
    x0, x1 = B['x']
    for x in range(x0 - 1, x1 + 2):
        y = deck(B, x)
        dot(im, x, y - 2, ramp('ga_clay', 8.6))
        dot(im, x, y - 1, ramp('ga_clay', 7.0))
        dot(im, x, y, ramp('ga_macon_red', 2.4))
    for x in range(x0, x1 + 1):
        y = deck(B, x)
        if (x - x0) % 3 == 0:
            for j in range(1, B['rail']):
                dot(im, x, y - j, ramp('ga_macon_red', 3.6))
        dot(im, x, y - B['rail'], ramp('ga_macon_red', 6.4))
    for (start, up), (_, was) in zip(RISE[1:], RISE):           # softer red beside each step: the rail stays one line
        high, low = B['foot'] - max(up, was) - B['rail'], B['foot'] - min(up, was) - B['rail']
        side = 1 if up > was else -1                            # toward the higher length
        edge = x0 + start - (0 if side > 0 else 1)              # the first column of the higher length
        for n, a in ((0, .85), (1, .45)):
            dot(im, edge + side * n, low, ramp('ga_macon_red', 5.0), a)
            dot(im, edge - side * (n + 1), high, ramp('ga_macon_red', 5.0), a)


def under(im, B, wet):
    """The bridge's thin shade on the creek and, below open water, its reflection in broken red bars."""
    x0, x1 = B['x']
    for x in range(x0, x1 + 1):
        y = deck(B, x) + 1
        if wet[y, x]:
            dot(im, x, y, ramp('ga_marsh', 2.0))
            dot(im, x, y + 1, ramp('ga_marsh', 4.2))
        for j, (gap, st) in enumerate(((.34, 4.6), (1, 0), (.5, 5.6))):
            q = y + 3 + j
            if wet[q, x] and float(vn(x * .5 + 7 * j, 3.0 * j, 1.5, 71)) > gap:
                dot(im, x, q, ramp('ga_macon_red', st), .7)


# ---- the mallards: g G green head, y bill, k eye, w ring, c chest, b grey flank, B its shade, t tail, d dark back

DRAKE = {
    'swim': ['......gg..',
             '.....gkgyy',
             '.....GGG..',
             't....www..',
             'dtbbbbccc.',
             '.dbbbbbcc.',
             '..BBBBBB..'],
    'turn': ['..gg..',
             '.gkgy.',
             '.GGG..',
             '.www..',
             'dbccc.',
             'dbbcc.',
             '.BBB..'],
}
HEN = {
    'swim': ['.....hh..',
             '....hkhoo',
             '....hll..',
             's...mm...',
             'ssnmnmmm.',
             '.snnmnmm.',
             '..SSSSS..'],
    'turn': ['.hh..',
             'hkho.',
             'hll..',
             '.mm..',
             'snmmm',
             'snnmm',
             '.SSS.'],
}
COAT = {'g': '#1C8A5C', 'G': '#0E5A48', 'k': '#0A1020', 'y': '#F4C23C', 'w': '#FFF8EC', 'c': '#6E3A34', 'b': '#CBC6CC',
        'B': '#7C7E92', 't': '#FFF8EC', 'd': '#2A2438',
        'h': '#8A5E40', 'l': '#D8B088', 'o': '#E8903C', 'm': '#A87850', 'n': '#704830', 's': '#5A3A2C', 'S': '#4E3A3C'}


def track(p, go, out, stay):
    """(columns moved, facing left, turning) at pose p: rest, out a pixel a pose, turn, rest, back, turn."""
    a = p - go
    if a < 0:
        return 0, False, False
    if a <= out:
        return a, False, False
    a -= out
    if a == 1:
        return out, True, True
    if a <= stay:
        return out, True, False
    a -= stay
    if a < out:
        return out - a, True, False
    return 0, False, a == out


def duck(im, wet, sprites, at, p, go, out, stay):
    dx, left, turning = track(p, go, out, stay)
    rows = sprites['turn' if turning else 'swim']
    wide = len(sprites['swim'][0])
    x0, foot = at[0] + dx + (wide - len(rows[0])) // 2, at[1]
    moving = not turning and 0 < dx < out
    s = -1 if left else 1
    tail = at[0] + dx + (wide - 1 if left else 0)
    # the water under it and its small wake, opening behind
    for i in range(2, wide - 2):
        dot(im, at[0] + dx + i, foot + 1, ramp('ga_marsh', 3.4), .8)
    for i, j in ((-1, 0), (-2, 0), (-4, 1), (-5, 1)) + (((-3, -1), (-7, 1)) if moving else ()):
        x, y = tail + s * i, foot + j
        if 0 <= x < N and y < N and wet[y, x]:
            dot(im, x, y, ramp('ga_stone', 9.4), .9 if i > -4 else .65)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if left else row):
            if ch in COAT:
                dot(im, x0 + i, foot - len(rows) + 1 + j, COAT[ch])


# ---- petals and the breath of wind

def breath(p, art):
    """One soft band that crosses from the right, early in the loop; on the face nothing above row 30 stirs."""
    mid = 76 - 6.2 * (p - 3)

    def at(x, y):
        u = (x - mid + 0.3 * y) / 13.0
        g = math.cos(u * math.pi / 2) ** 2 if abs(u) < 1 else 0.0
        return g if art else g * float(ease((y - 31) / 4))
    return at


def rafts(P):
    """Petals at rest on the water, gathered in loose lines that follow the creek's bends."""
    lo, hi, _ = edges(P)
    out, rnd, top = [], np.random.RandomState(9), P['creek'][0][0]
    for f, a, b, some in ((.92, 17, 31, .42), (.8, 20, 31, .36), (.66, 26, 31, .4), (.16, 22, 28, .45)):
        for j in range(a, b):
            y = top + j
            if y < N and rnd.rand() < some:
                w = hi[y, 0] - lo[y, 0]
                x = int(round(lo[y, 0] + f * w + 2.0 * math.sin(j * .7 + f * 9)))
                out.append((x, y))
                if rnd.rand() < .5:
                    out.append((x + 1, y))
    return out


# each loosened petal: the pose it lets go, where, and the row and share of the creek's width where it lands
LOOSE = {True: [(5, 46, 25, 53, .74), (6, 44, 21, 50, .6), (7, 41, 16, 56, .62), (8, 49, 31, 57, .78),
                (9, 38, 18, 52, .5),
                (10, 33, 22, 49, .42), (11, 43, 13, 58, .7), (12, 28, 24, 54, .4), (12, 37, 25, 51, .68),
                (13, 20, 27, 51, .3),
                (14, 33, 20, 57, .52), (15, 16, 29, 55, .24)],
         False: [(5, 50, 31, 56, .76), (6, 47, 34, 54, .62), (7, 44, 32, 59, .66), (8, 51, 35, 60, .82),
                 (9, 39, 31, 55, .5),
                 (10, 31, 33, 53, .44), (11, 36, 32, 60, .6), (12, 24, 31, 57, .42), (13, 20, 33, 54, .3),
                 (14, 28, 33, 59, .52),
                 (15, 15, 35, 58, .26)]}
# petals at rest on the grass under the near trees: middle, reach, how many
STREWN = {True: [(58, 53, 6, 14), (50, 60, 6, 9), (6, 48.5, 6, 7)], False: [(58, 56, 6, 12), (52, 62, 6, 7),
                                                                            (6, 52, 6, 6)]}


def petals(im, P, art, p):
    """Loosened petals: they sway down to the water, then the slow current draws them up the creek and in under the
    bridge."""
    lo, hi, _ = edges(P)
    for i, (p0, x0, y0, land, f) in enumerate(LOOSE[art]):
        t = p - p0
        if t < 0:
            continue
        lx = lo[land, 0] + f * (hi[land, 0] - lo[land, 0])
        fall = (land - y0) / 2.3
        if t < fall:
            k = t / fall
            x, y = x0 + (lx - x0) * k + 2.2 * math.sin(.7 * t + i) * math.sin(math.pi * k), y0 + 2.3 * t
        else:
            y = land - 1.25 * (t - fall)
            if y < P['creek'][0][0] + 3:
                continue
            r = int(round(y))
            x = lo[r, 0] + f * (hi[r, 0] - lo[r, 0])
        dot(im, int(round(x)), int(round(y)), ramp('ga_macon_bloom', 9.6))


def loose(on, foot):
    """The pixels of on that do not hang together with the trunk's foot (x, y)."""
    x, y = int(round(foot[0])), int(round(foot[1]))
    joined = np.zeros((N, N), bool)
    joined[y - 2:y + 1, x - 2:x + 3] = on[y - 2:y + 1, x - 2:x + 3]
    while True:
        wide = np.pad(joined, 1)
        wide = sum(np.roll(np.roll(wide, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1))[1:-1, 1:-1] > 0
        if (wide & on == joined).all():
            return on & ~joined
        joined = wide & on


def bark(tree):
    """The wood that shows, as (picture, mask): the trunk and every bough joined to it, with the crown at rest. A dark
    piece alone in a crown reads as a bird or a hole, so the blossom covers it."""
    im, on = layer(lambda f: wood(f, tree))
    on &= ~layer(lambda f: crown(f, tree, lambda x, y: 0.0, True))[1]
    return im, on & ~loose(on, tree['wood'][0][0][0])


def cherry(im, tree, wind):
    """One tree: the clusters, a soft shade where boughs run hidden among them, and the bark, which never stirs."""
    crown(im, tree, wind, False)
    im[tree['_hidden']] = arr(ramp(tree['ramp'], 4.0))
    crown(im, tree, wind, True)
    im[tree['_bark'][1]] = tree['_bark'][0][tree['_bark'][1]]


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        far_trees(im, P['hills'], P['horizon'] + 1, step=5.4, seed=3)
        far_trees(im, [(x, y + 3) for x, y in P['hills']], P['horizon'] + 1, step=4.0, seed=8, name='ga_leaf', scale=4)
        lawn(im, P)
        path(im, P)
        wet = creek(im, P)
        under(im, P['bridge'], wet)
        for x, y in rafts(P):
            if 0 <= x < N and wet[y, x]:
                dot(im, x, y, ramp('ga_macon_bloom', 9.0 if (x + y) % 3 else 7.0))
        rnd = np.random.RandomState(4)
        for cx, cy, reach, many in STREWN[art]:
            for _ in range(many):
                a, d = rnd.rand() * 2 * math.pi, reach * rnd.rand() ** .6
                x, y = int(round(cx + d * math.cos(a))), int(round(cy + .42 * d * math.sin(a)))
                if 0 <= x < N and y < N and not wet[y, x]:
                    dot(im, x, y, ramp('ga_macon_bloom', 4.0 + 4 * rnd.rand()), .9)
        for t in P['trees']:
            t['_sprays'] = sprays(t)
            t['_bark'], t['_hidden'] = bark(t), layer(lambda f: wood(f, t))[1]
        _STILL[art] = dict(ground=im, wet=wet)
    return _STILL[art]


def frame_at(p, art):
    P, L = PLAN[art], still(art)
    im, wind = L['ground'].copy(), breath(p, art)
    for t in P['trees'][:3]:
        cherry(im, t, wind)
    petals(im, P, art, p)
    bridge(im, P['bridge'])
    duck(im, L['wet'], DRAKE, P['drake'], p, 3, 11, 4)
    duck(im, L['wet'], HEN, P['hen'], p, 5, 8, 6)
    for t in P['trees'][3:]:
        cherry(im, t, wind)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'cherries')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('ga_sky', SKY_TEXT_MIN + i / 10))) for t in TEXT for i in range(75)) >= 4.5
    skies = {'morning': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
