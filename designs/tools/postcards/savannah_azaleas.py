"""savannah-azaleas: Savannah Square, the opener of the Georgia series.

The picture. An early spring morning in one of Savannah's squares. Two live oaks, old, thick and low, reach in from both
sides and their limbs pass at unlike heights over the square: a broad dark canopy above, fresh fern green along the
limbs' tops, and grey-green Spanish moss hanging from them in tapering drapes, no two the same length. A plain stone
fountain stands right of the middle, two shallow bowls on a slim stem over a broad round basin, pale cream where the sun
is on it and violet in the shade. Banks of azaleas in full flower, pink over deep green, close round the basin and
along a path of warm brick. Behind, in peach haze, stand soft trees and the faint pale fronts of two row houses. The
sun is low at the upper right, under a sky that goes from morning blue through rose to peach.

Something alive. A small grey squirrel sits up on the path and nibbles. It drops to its feet, hurries back to the left
and in under the azaleas. While it is away a light breath of wind crosses the moss from the right, each drape leaning
a pixel in its turn, then a fainter one, and two petals come down. Then the squirrel scampers out again, stops half-way
to look, comes on and sits up where it was. The water falls in thin threads all the while, and the leaf shade on the
path stirs a little.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the squirrel sitting up.

The face. The scene is drawn again: the fountain, the azaleas and the squirrel lie below row 28, the canopy keeps to the
top edge and the upper corners, and the clock and the date sit on open sky. The art version comes closer: a larger
fountain under the arching limbs.

For the rest of the series.

Text: TEXT, a deep indigo clock and a deep plum date, on open sky. Most of the Georgia designs have a broad morning
or evening sky (a lighthouse, two beaches, a marsh, an orchard, fields, a skyline), so dark text serves them all and no
canopy needs to darken a picture. Keep every pixel behind the text at TEXT_MIN_LUMA or lighter in relative luminance:
on ga_sky that is step SKY_TEXT_MIN and above (checked in __main__).

Ramps, shadow (0) to full light (10):
- ga_sky: the sky, dusk blue (0-2), morning blue (3-4), lilac to rose (5-6), peach (7-8), pale gold (9-10);
- ga_pink: blossom (azalea, cherry, peach), violet shade to palest pink;
- ga_leaf: fresh spring green (lawns, new leaves, crops);
- ga_oak: evergreen (live oak, pine, cypress, palmetto), blue-black to olive gold;
- ga_marsh: marsh water, creeks, waterfalls' pools and the sea, deep blue-green to a peach shine;
- ga_clay: red clay (2-4), brick (5-6), warm sand (7-10);
- ga_stone: pale stone, white paint, foam and falling water, violet in shade to cream;
- ga_moss: Spanish moss, lichen, bleached driftwood;
- ga_wood: bark, trunks, planks and dark animals, plum-black to a peach-lit edge;
- ga_haze: distance, blue hills (0-3), lilac trees (4-6), peach haze (7-10).

Helpers: spline and oak_limb (a trunk or limb as a tapering tube), clumps (leaves or blossom as lit ragged rounds),
moss (one drape, with its lean), far_trees (a hazy rounded skyline), bank (a mound of azaleas), canopy (a leaf roof
above a line), layer and close_pinholes (still layers), breeze (when each drape leans).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'savannah-azaleas'
FRAMES, SPEED = 48, 200
META = {"title": "Savannah Square", "category": "nature",
        "description": "Live oaks hung with moss arch over a Savannah square, pink azaleas in full bloom around a "
                       "stone fountain, and a squirrel on the path. #georgia #savannah #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date, for open morning skies
TEXT = ('#17103C', '#4A0A38')
# the lowest relative luminance, and the lowest step of ga_sky, allowed behind the text for 4.5:1
TEXT_MIN_LUMA, SKY_TEXT_MIN = 0.265, 2.5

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


def oak_limb(im, pts, seed=0, fern=0.0, haze=0.0):
    """A live oak's trunk or limb: a tapering tube through pts (x, y, width), its upper and sunward side lit, its
    underside dark, the bark in soft lengths along it. fern: how much fresh green grows along its top, 0..1.
    haze: how far it melts into the morning haze. Returns its mask."""
    q = spline(pts)
    d = np.gradient(q[:, :2], axis=0)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T))])
    best, tone = np.full((N, N), 9.0), np.zeros((N, N))
    along = np.zeros((N, N))
    up = np.zeros((N, N))
    for (x, y, w), (dx, dy), r in zip(q, d, run):
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln                              # the normal, turned to point up or sunward
        if nx * SUN[0] + ny * SUN[1] < 0:
            nx, ny = -nx, -ny
        half = w / 2 * (0.82 + 0.42 * float(vn(r, seed, 4.2, 5)))
        ux, uy = XX - x, YY - y
        far = np.hypot(ux, uy) / half
        on = far < best
        best = np.where(on, far, best)
        side = (ux * nx + uy * ny) / half
        tone = np.where(on, side * (0.55 + 0.45 * (nx * SUN[0] + ny * SUN[1])), tone)
        along = np.where(on, r, along)
        up = np.where(on, side * -ny, up)
    mask = best < 1.0
    s = 2.2 + 2.3 * tone + 1.5 * (vn(along * 0.45, tone * 2.4, 1.0, seed + 8) - 0.5)
    s = np.where(tone > 0.62, s + 1.0, s)
    col = colours('ga_wood', whole(np.clip(s, 0.4, 6.4)))
    if fern:
        green = mask & (up > 0.35) & (vn(along, 0 * along, 3.4, seed + 9) < fern)
        col = np.where(green[..., None], colours('ga_leaf', whole(3.4 + 2.6 * up)), col)
    if haze:
        col = col + (arr(ramp('ga_haze', 4.0)) - col) * haze
    im[mask] = col[mask]
    return mask


def clumps(im, name, blobs, seed=0, base=3.0, lift=2.8, rag=0.42, top=9.6, crown=0.0, low=0.8, flat=1.1):
    """Leaves or blossom as overlapping ragged rounds, back to front, each lit from the upper right. blobs:
    (x, y, radius, brighter by). crown > 0 also shades the whole group as one round form."""
    mx, my = np.mean([b[0] for b in blobs]), np.mean([b[1] for b in blobs])
    for i, (cx, cy, r, more) in enumerate(blobs):
        ux, uy = XX - cx, YY - cy
        g = _hash(XX, YY, seed + 13.0 * (i % 7))
        on = np.hypot(ux, uy * flat) < r * (1 - rag / 2 + rag * g)
        s = base + more + lift * (ux * SUN[0] + uy * SUN[1]) / r + 1.1 * (g - 0.5)
        s = s + crown * ((XX - mx) * SUN[0] + (YY - my) * SUN[1])
        im[on] = colours(name, whole(np.clip(s, low, top)))[on]


def moss(im, x, y, length, width, seed=0, sway=0, light=0.0, haze=0.0):
    """One drape of Spanish moss, hung from (x, y): a soft body `width` wide that narrows unevenly, wisp by wisp, to a
    single end, pale on the sunward side. sway: the breeze, -1..1: its tip, then its lower
    half, leans a pixel."""
    rnd = np.random.RandomState(seed)
    main = rnd.randint(width // 3, max(width // 3 + 1, width - width // 3))      # the longest wisp, near the middle
    long = [length if i == main else length * (0.72 - 0.2 * abs(i - main) + 0.3 * (rnd.rand() - 0.3)) for i in range(width)]
    drift, at = [], 0
    for j in range(length):
        if j > 2 and j % 3 == seed % 3 and rnd.rand() < 0.45:
            at += 1 if rnd.rand() < 0.5 else -1
            at = max(-1, min(1, at))
        drift.append(at)
    tone = [2.4 * (rnd.rand() - 0.5) for _ in range(width)]

    def lean(j):
        return int(math.copysign(1, sway)) if sway and j > (0.8 - 0.45 * abs(sway)) * length else 0
    for i in range(width):
        n = max(2, int(round(long[i])))
        for j in range(n):
            px = int(round(x)) - width // 2 + i + drift[j] + lean(j)
            s = 4.2 + 2.6 * ((i + 0.5) / width - 0.5) + tone[i] - 1.3 * j / length
            s += 0.9 * (float(_hash(i, j // 3, seed)) - 0.5) - (1.2 if j == 0 else 0)
            c = arr(ramp('ga_moss', round(min(8, max(1, s + light)))))
            dot(im, px, int(round(y)) + j, c + (arr(ramp('ga_haze', 6)) - c) * haze)


def far_trees(im, line, foot, step=6.0, seed=0, name='ga_haze', scale=5.0, name_low=None):
    """A soft far row of trees in rounded unlike heads: line is its skyline [(x, row)], faded toward its foot."""
    top = curve(line, XX) - 2.6 * np.abs(np.sin(XX / scale + 3 * vn(XX, 0 * XX, 2.2 * scale, seed))) \
        - 1.0 * vn(XX, 0 * XX, 2.0, seed + 1)
    on = (YY >= np.round(top)) & (YY <= foot)
    down = (YY - top) / np.maximum(1, foot - top)
    s = step + 0.8 - 1.8 * (vn(XX, YY * 1.4, 3.2, seed + 2)) + 1.2 * down
    im[on] = colours(name, whole(s, 2))[on]
    return on


# ---- the picture's plan, for the art version and the face

def sky_stops(art):
    if art:
        return [(0, ramp('ga_sky', 3.6)), (12, ramp('ga_sky', 5.0)), (22, ramp('ga_sky', 7.0)), (32, ramp('ga_sky', 8.4)),
                (40, ramp('ga_sky', 9.6)), (63, ramp('ga_sky', 9.6))]
    return [(0, ramp('ga_sky', 4.0)), (10, ramp('ga_sky', 5.2)), (20, ramp('ga_sky', 6.8)), (30, ramp('ga_sky', 8.4)),
            (40, ramp('ga_sky', 9.6)), (63, ramp('ga_sky', 9.6))]


PLAN = {
    True: dict(
        horizon=43,
        trees=[(0, 34), (14, 33), (24, 36), (40, 38), (52, 35), (64, 33)],
        house=(17, 32, 30, 43),
        fountain=dict(cx=39, basin=(47, 15, 3, 5), bowls=[(37, 8, 3), (29, 5, 2)], jet=[(-2, 2), (-1, 1), (0,)]),
        path=[(44, 22, 50), (50, 19, 52), (54, 14, 50), (57, 9, 48), (59, 3, 47), (63, -1, 45)],
        back=[(24, 45, 3.6), (28, 45.6, 2.8), (19, 45, 3.4), (52, 44.4, 3.6), (57, 44, 4.2), (62, 43, 4.4)],
        left=[(1, 46, 5.2), (8, 46.4, 4.8), (14, 48.4, 4.2), (4, 51, 5.4), (10, 52, 4), (1, 54, 4.4)],
        right=[(60, 49, 5.4), (54, 53, 4.6), (62, 55, 5.6), (56, 59, 5.6), (49, 60.4, 4.4), (63, 62, 5)],
        limbs=[([(63, 48, 8), (61, 42, 6.6), (63, 33, 6.4), (58, 25.6, 5.6), (51, 21.6, 4), (44, 22, 2.8), (39, 20.6, 1.4)],
                3, .4, .12),
               ([(5, 50, 14), (5.5, 44, 12), (4.6, 35, 12), (9, 26, 9), (17, 19, 7.6), (25, 15.6, 6), (34, 15, 5),
                 (42, 11.4, 4),
                 (51, 12.4, 2.6), (57, 11, 1.4)], 1, .5, 0),
               ([(6, 35, 10), (1, 26, 9), (-4, 18, 7)], 2, .4, 0),
               ([(17, 18.6, 5), (22, 11, 4), (28, 7, 2.6), (31, 1, 2)], 4, .3, 0)],
        canopy=[(0, 18), (7, 14), (14, 8), (22, 6), (31, 9), (37, 9), (43, 8), (48, 10), (54, 11), (64, 20)],
        # sprigs of leaves along the limbs: middle, radius
        sprigs=[(18.4, 3.6, 2.2), (12, 5.6, 2), (44.5, 7, 2.6), (39, 7.4, 2.4), (41, 5, 2.2), (55, 10.6, 3),
                (59, 12.6, 2.6), (50, 9.6, 2.4), (40, 19.4, 2.2), (44, 19, 2.6), (36, 11, 2.4), (25, 11.6, 2.4),
                (57, 21.4, 2.6), (13, 17, 3)],
        # moss: where it hangs, its length and width, its seed
        moss=[(13, 27, 16, 5, 3), (18, 20, 13, 4, 5), (25, 16, 22, 5, 9), (31, 15, 13, 4, 2), (21.6, 20, 9, 3, 14),
              (46, 12, 7, 3, 4), (55, 24, 17, 4, 7), (49, 21, 12, 4, 8), (43, 22, 6, 3, 1), (8, 15, 9, 3, 6),
              (53, 12, 5, 2, 21)],
        front=[(-0.5, 62, 4.8)], animal=(17, 60)),
    False: dict(
        horizon=47,
        trees=[(0, 39), (14, 38), (24, 40), (40, 42), (52, 40), (64, 38)],
        house=(17, 31, 36, 47),
        fountain=dict(cx=39, basin=(51, 12, 2.4, 4), bowls=[(43, 6, 3), (37, 3, 2)], jet=[(-1, 1), (0,)]),
        path=[(48, 24, 48), (54, 20, 50), (57, 14, 48), (60, 5, 46), (63, -1, 44)],
        back=[(24, 49, 3.0), (28, 49.4, 2.4), (20, 48.6, 3), (50, 48.4, 3), (54, 48, 3.6), (60, 47, 4)],
        left=[(1, 49, 4.6), (7, 50, 4.2), (13, 52, 3.8), (3, 54, 4.6), (8.6, 55.6, 3.6), (0, 57, 4)], front=[(-1, 63, 4.4)],
        right=[(60, 52, 4.6), (54, 55, 4), (62, 57, 5), (56, 60, 4.8), (50, 61.6, 3.6), (63, 63, 4.4)],
        limbs=[([(68, 15, 6), (62, 11, 5), (56, 8, 4), (52, 4, 3), (49, 0, 2)], 3, .4, 0),
               ([(68, 39, 6), (62, 33, 5), (56, 31, 3.6), (51, 30, 2.4), (47, 31.4, 1.2)], 5, .6, 0),
               ([(5, 49, 11), (5, 45, 9), (4, 37, 9), (2, 26, 8), (6, 15, 7), (9, 7, 6), (16, 2, 5), (27, 1, 3.6),
                 (36, -1, 2)], 1, .5, 0),
               ([(4, 40, 7), (9, 33, 5.6), (16, 31.4, 4), (23, 29.4, 3), (29, 31, 1.4)], 2, .6, 0)],
        canopy=[(0, 22), (4, 16), (9, 9), (15, 5), (22, 3), (32, 1.4), (42, 1), (48, 4), (53, 8), (59, 12), (64, 14)],
        sprigs=[(12, 8, 2.4), (14.4, 4, 2), (53.6, 5, 2.2), (59, 29.6, 2.6), (49, 29.6, 2), (28, 29.4, 1.8), (2, 20, 2.6)],
        moss=[(11, 10, 16, 4, 3), (15, 5, 9, 3, 22), (12, 33, 13, 4, 9), (18, 31, 9, 3, 5), (25, 30, 10, 3, 12),
              (60, 11, 14, 4, 7),
              (58, 32, 13, 4, 8), (52, 30, 8, 3, 1), (2, 18, 10, 4, 2), (56, 9, 7, 2, 15)],
        animal=(17, 62)),
}


# ---- the square behind

def house(im, box):
    """The faint pale fronts of two row houses across the square, in the haze: unlike heights, small shuttered windows."""
    x0, x1, y0, y1 = box
    mid = x0 + 6
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            top = y0 + 4 if x < mid else y0
            if y < top:
                continue
            st = 8.0 if x < mid else 9.2 if x < x1 - 2 else 6.8
            st = min(10, st + 0.8) if y == top else st
            tint = 'ga_clay' if x < mid else 'ga_pink'
            im[y, x] = arr(ramp('ga_haze', st)) * .78 + arr(ramp(tint, 8.4)) * .22
    for wx, wy in ((mid + 1, y0 + 3), (mid + 3, y0 + 3), (mid + 5, y0 + 3), (mid + 5, y0 + 7), (x0 + 3, y0 + 6)):
        im[wy:wy + 2, wx] = arr(ramp('ga_haze', 4.4))
    im[y0 - 2:y0, x1 - 3:x1 - 1] = arr(ramp('ga_haze', 6.4))


def lawn(im, P):
    on = YY >= P['horizon']
    near = (YY - P['horizon']) / (63 - P['horizon'])
    s = 6.8 - 1.4 * near + 1.4 * (vn(XX, 2.6 * YY, 6, 41) - 0.5)
    shade = vn(XX + 0.7 * YY, 2.4 * YY, 7.5, 44)
    s = np.where(shade > 0.52, s - 2.2, s)
    im[on] = colours('ga_leaf', whole(s))[on]


def dapple(p):
    """Leaf shade on the path: 0 in the sun, 1 in the shade, its soft edge stirring a little as the moss sways."""
    d = vn(XX + 0.8 * YY + 1.2 * math.sin(2 * math.pi * p / BEATS), 2.3 * YY, 8.0, 52)
    return ease((d - 0.44) / 0.14)


def path(im, P, p):
    """Brick, laid in courses that bend toward the fountain, with soft leaf shade across it."""
    rows = P['path']
    lo = np.interp(YY, [r[0] for r in rows], [r[1] for r in rows])
    hi = np.interp(YY, [r[0] for r in rows], [r[2] for r in rows])
    on = (YY >= rows[0][0]) & (XX >= np.round(lo)) & (XX <= np.round(hi))
    course = np.floor(YY / 2)
    brick = np.floor((XX + 2 * (course % 2) + np.floor(3 * _hash(course, 1.0, 55))) / 4)
    s = 7.5 + 1.3 * (_hash(brick, course, 54) - 0.5)
    shade = dapple(p)
    ax, ay = P['animal']
    shade = shade * ease((np.hypot((XX - ax - 2) / 17, (YY - ay + 3) / 7.5) - 0.8) / 0.3)     # sun where the squirrel sits
    s = s - 2.3 * shade
    edge = (XX - np.round(lo) < 1) | (np.round(hi) - XX < 1)
    s = np.where(edge, 4.6, s)
    im[on] = colours('ga_clay', whole(np.clip(s, 3, 9), 2))[on]


# ---- the fountain

def ring(cx, row, rx, ry):
    return np.hypot((XX - cx) / (rx + 0.3), (YY - row) / (ry + 0.3)) <= 1


def stone(u, step=6.6, gain=2.6):
    """The tone of round stone at u (-1 left .. 1 right): violet on the left, cream toward the sun."""
    return step + gain * np.clip(u, -1, 0.75) - 1.2 * (u > 0.88)


def fountain(im, F, p):
    """Two wide shallow bowls on a slim stem over a broad round basin; thin falling water."""
    cx = F['cx']
    row, rx, ry, wall = F['basin']
    u = (XX - cx) / rx
    # the basin: its wall, its foot, its rim, the water inside
    body = np.zeros((N, N), bool)
    for j in range(wall + 1):
        body |= ring(cx, row + j, rx - (0.4 * j if j else 0), ry)
    im[body] = colours('ga_stone', whole(np.clip(stone(u, 5.0, 3.0), 1.6, 7.4)))[body]
    foot = ring(cx, row + wall, rx - 0.4 * wall, ry) & ~ring(cx, row + wall - 1, rx - 0.4 * wall, ry)
    im[foot] = colours('ga_stone', whole(stone(u, 3.6, 2.2)))[foot]
    lip = ring(cx, row + 1, rx, ry) & ~ring(cx, row, rx, ry)
    im[lip] = colours('ga_stone', whole(stone(u, 6.4, 2.6)))[lip]
    rim = ring(cx, row, rx, ry)
    im[rim] = colours('ga_stone', whole(stone(u, 8.6, 1.2)))[rim]
    pool = ring(cx, row, rx - 1.6, ry - 0.9)
    wave = (np.hypot(XX - cx, 4 * (YY - row)) * 0.5 - p / 2.0) % 4 < 1.0
    im[pool] = colours('ga_marsh', whole(4.4 + 1.6 * u + 1.2 * wave))[pool]
    bowls = F['bowls']
    for i, (br, brx, deep) in enumerate(bowls):                  # the stem, swelling toward its foot
        under = row + 1 if i == 0 else bowls[0][0]
        for y in range(br + 1, under):
            half = (1.5 if y < under - 2 else 2.5) if i == 0 else 1.0
            for x in range(N):
                if abs(x - cx) <= half:
                    dot(im, x, y, ramp('ga_stone', float(whole(5.6 + 3.0 * (x - cx) / (half + 0.5)))))
    for br, brx, deep in bowls:
        for j in range(deep + 1):
            w = brx * (1 - (j / (deep + 1)) ** 1.1) if j else brx
            for x in range(int(math.ceil(cx - w)), int(cx + w) + 1):
                v = (x - cx) / brx
                st = stone(v, 8.8, 1.2) if j == 0 else stone(v, 5.4 - 0.7 * (j - 1), 3.0)
                dot(im, x, br + j, ramp('ga_stone', float(whole(min(9.8, st)))))
        w = int(brx - 1)
        for x in range(cx - w, cx + w + 1):
            c = ramp('ga_stone', 8) if abs(x - cx) == w else ramp('ga_marsh', 6.0 + (x > cx + 1) * 1.0)
            dot(im, x, br - 1, c)
    # water: a low jet, and threads that leave each rim and fall straight
    (b0, r0, _), (b1, r1, _) = bowls
    threads = [(cx + int(round(f * r1)) - (f == -1), b1 + 1, b0 - 2, ph) for f, ph in ((-1, 0), (0.45, 3))]
    threads += [(cx + int(round(f * r0)) + (f == 1) - (f == -1), b0 + 1, row - 1 + (abs(f) < 0.9), ph)
                for f, ph in ((-1, 2), (-0.5, 5), (0.5, 0), (1, 3))]
    for x, a, b, ph in threads:
        for y in range(int(a), int(b) + 1):
            bright = ((y - p + ph) % 8) < 4 or y == a
            dot(im, x, y, ramp('ga_stone', 9.6), 0.85 if bright else 0.36)
        dot(im, x + 1, b + 1, ramp('ga_stone', 9.6), 0.45)
    # the jet: a low spray that falls open, each row wider than the one above, or it makes a cross or a steeple
    for dy, cells in enumerate(F['jet']):
        for dx in cells:
            dot(im, cx + dx, b1 - 2 - dy, ramp('ga_stone', 9.6), 0.9 if abs(dx) < 2 else 0.7)


# ---- azaleas

def bank(im, mounds, seed=0, zoom=1.0):
    """A bank of azaleas: rounded mounds, back to front, each a deep green-violet shrub under many small flower
    clusters, palest on top, that thin toward its foot, where dark leaves show."""
    rnd = np.random.RandomState(seed)
    for i, (cx, cy, r) in enumerate(mounds):
        clumps(im, 'ga_oak', [(cx, cy + 0.5, r * 1.08, 0)], seed + i, base=1.8, lift=0.9, rag=0.3, top=3.4)
        flowers = []
        for _ in range(int(10 + 4.2 * r)):
            a, d = rnd.rand() * 2 * math.pi, r * 0.9 * math.sqrt(rnd.rand())
            x, y = cx + d * math.cos(a), cy + d * 0.9 * math.sin(a) - 0.4
            h = ((x - cx) * SUN[0] + (y - cy) * SUN[1]) / r
            if y - cy > 0.3 * r and rnd.rand() < 0.62:
                continue
            flowers.append((x, y, (0.95 + 0.6 * rnd.rand()) * zoom, 3.0 * h + 1.6 * (rnd.rand() - 0.5)))
        flowers.sort(key=lambda f: f[3])
        clumps(im, 'ga_pink', flowers, seed + 31 * i, base=4.8 + 0.5 * (i % 2), lift=1.0, rag=0.4, top=9.4, low=1.8)


# ---- the oaks' canopy

def canopy(im, edge, seed=0, see=0.0):
    """The broad dark roof of leaves above the line edge [(x, row)], in many overlapping clumps, its sunward heads
    catching olive light, with a ragged hem."""
    rnd = np.random.RandomState(seed)
    blobs = []
    for gy in np.arange(-3, 26, 2.6):
        for gx in np.arange(-3, 68, 3.4):
            x, y = gx + 2.4 * (rnd.rand() - 0.5) + (gy % 2), gy + 1.8 * (rnd.rand() - 0.5)
            r = 2.2 + 1.3 * rnd.rand()
            if y + r * 0.7 < float(curve(edge, x)) + 1.6 * (rnd.rand() - 0.5):
                hem = float(ease(1 - (curve(edge, x) - y) / 7.0))
                blobs.append((x, y, r, 2.0 * (float(vn(x, y, 9, seed + 3)) - 0.5) + hem * (0.2 + 1.1 * x / N)))
    clumps(im, 'ga_oak', blobs, seed, base=2.3, lift=2.2, rag=0.5, top=7.2, low=0.6)


def limbs(im, P):
    """The limbs, and the sprigs of leaves that sit on them."""
    for pts, seed, fern, hz in P['limbs']:
        oak_limb(im, pts, seed, fern, hz)
    for i, (x, y, r) in enumerate(P['sprigs']):
        clumps(im, 'ga_oak', [(x - r * .7, y + .5, r * .8, 0), (x + r * .7, y, r * .9, .6), (x, y - r * .4, r, .8)], 70 + i,
               base=3.0, lift=2.2, rag=.5, top=7)


def layer(draw):
    """What draw(im) paints, as (picture, mask), to lay over each pose."""
    im = np.full((N, N, 3), -1.0)
    draw(im)
    return im, im[..., 0] >= 0


def close_pinholes(front, roof):
    """Fill the specks of sky left inside the leaves: one lone pale pixel reads as a fault."""
    im, on = front[0].copy(), front[1].copy()
    for _ in range(2):
        gap = ~(on | roof[1])
        full = np.pad(~gap, 1, mode='edge').astype(int)
        around = sum(np.roll(np.roll(full, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1))[1:-1, 1:-1]
        for y, x in np.argwhere(gap & (around >= 6) & (YY < 30)):
            im[y, x], on[y, x] = arr(ramp('ga_oak', 2)), True
    return im, on


# ---- the squirrel

SQUIRREL = {
    'sit': ['.tt......',
            'tTTt..e..',
            'tTTt.hhh.',
            'tTT..hkhn',
            '.TTbbhhh.',
            '.tTbbbwp.',
            '..Tbbbw..',
            '..TbbbwT.',
            '...bbbff.'],
    'eat': ['.tt......',
            'tTTt.....',
            'tTTt..e..',
            'tTT..hhh.',
            '.TTbbhkhn',
            '.tTbbbhp.',
            '..Tbbbwp.',
            '..TbbbwT.',
            '...bbbff.'],
    'stop': ['.tt.......',
             'tTTt......',
             'tTTt...e..',
             '.TTt..hhh.',
             '.tTbbbhkhn',
             '..bbbbbhh.',
             '..bbbbbw..',
             '..ff..ff..'],
    'reach': ['.ttt.........',
              'tTTTTt....e..',
              '..tTTbbbbhhh.',
              '....bbbbbhkhn',
              '...bbbbbwwh..',
              '..ff......ff.'],
    'gather': ['..ttt.......',
               '.tTTTbbb.e..',
               '.tT.bbbbhhh.',
               '....bbbbhkhn',
               '....bbbwwh..',
               '.....fff....'],
}
COAT = {'t': '#A89484', 'T': '#6E5850', 'b': '#5E4640', 'h': '#6A5048', 'e': '#3A2A30', 'k': '#140E1C', 'n': '#2A1C26',
        'w': '#E6D8C8', 'p': '#4A3630', 'f': '#4A3630'}


def put(im, rows, x0, foot, flip=False):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in COAT:
                dot(im, x0 + i, foot - len(rows) + 1 + j, COAT[ch])


# where the squirrel is from pose 8 to pose 31: (pose name, columns from its sitting place, facing left), None: gone
RUN = {8: ('stop', 0, 1), 9: ('reach', -5, 1), 10: ('gather', -11, 1), 11: ('reach', -18, 1), 12: ('gather', -25, 1),
       22: ('gather', -25, 0), 23: ('reach', -20, 0), 24: ('gather', -13, 0), 25: ('stop', -9, 0), 26: ('stop', -9, 0),
       27: ('stop', -9, 0), 28: ('reach', -7, 0), 29: ('gather', -2, 0), 30: ('stop', 0, 0), 31: ('sit', 0, 0)}


def squirrel(im, p, at):
    """It sits up on the path, nibbles, hurries back under the azaleas, and later scampers out again, stops half-way to
    look, comes on and sits up."""
    if 12 < p < 22:
        return
    pose, dx, left = RUN.get(p) or ('eat' if p in (3, 5) else 'sit', 0, 0)
    put(im, SQUIRREL[pose], at[0] + dx, at[1], bool(left))


# ---- the breeze and the petals

def breeze(p, x):
    """How a drape at column x leans at pose p: two light breaths cross from the right, the second fainter."""
    out = 0.0
    for start, strong in ((9, 1.0), (21, 0.6)):
        t = p - start - (N - x) / 13.0
        if 0 <= t < 5:
            out = strong if 1 <= t < 4 else strong * 0.5
    return -out


def free(art, x, y, width):
    """True where a drape may move: on the face, nothing beside the clock does."""
    return art or y >= 28 or x + width < 9 or x - width > 55


# each petal: the pose it lets go, where, the row it lands on, the phase of its sway
PETALS = {True: [(12, 49, 46, 59, .4), (17, 22, 48, 56, 2.2)], False: [(12, 49, 50, 61, .4), (17, 22, 52, 60, 2.2)]}
FALLEN = {True: [(44, 62), (31, 59), (17, 55), (41, 59)], False: [(42, 62), (33, 60), (19, 57)]}


def petals(im, art, p):
    for x, y in FALLEN[art]:
        dot(im, x, y, ramp('ga_pink', 7.4))
    for p0, x0, y0, land, ph in PETALS[art]:
        t = (p - p0) % BEATS
        y = y0 + 1.3 * t
        if y > land + 4:
            continue
        x = x0 + (-0.5 if x0 > 32 else 0.4) * min(t, (land - y0) / 1.3) + 1.2 * math.sin(0.7 * t + ph)
        dot(im, round(x), round(min(y, land)), ramp('ga_pink', 8.4), 1.0 if y <= land + 2 else 0.5)


_STILL = {}


def still(art):
    """What never changes, in layers: the square behind, the canopy, the limbs before the moss, the near azaleas."""
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        far_trees(im, P['trees'], P['horizon'] + 1, step=6.4, seed=3)
        house(im, P['house'])
        far_trees(im, [(x, y + 5) for x, y in P['trees']], P['horizon'] + 1, step=3.6, seed=8, name='ga_leaf', scale=4)
        lawn(im, P)
        roof = layer(lambda f: canopy(f, P['canopy'], 2))
        _STILL[art] = dict(
            ground=im, back=layer(lambda f: bank(f, P['back'], 5, 0.85)), roof=roof,
            limbs=close_pinholes(layer(lambda f: limbs(f, P)), roof),
            near=layer(lambda f: (bank(f, P['left'], 7), bank(f, P['right'], 9))),
            front=layer(lambda f: bank(f, P['front'], 12)))
    return _STILL[art]


def frame_at(p, art):
    P, L = PLAN[art], still(art)
    im = L['ground'].copy()

    def lay(name):
        im[L[name][1]] = L[name][0][L[name][1]]
    path(im, P, p)
    lay('back')
    fountain(im, P['fountain'], p)
    lay('roof')
    for x, y, long, wide, seed in P['moss']:
        moss(im, x, y, long, wide, seed, breeze(p, x) if free(art, x, y, wide) else 0)
    lay('limbs')
    lay('near')
    petals(im, art, p)
    squirrel(im, p, P['animal'])
    lay('front')
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'square')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('ga_sky', SKY_TEXT_MIN + i / 10))) for t in TEXT for i in range(75)) >= 4.5
    skies = {'morning': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
