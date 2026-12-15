"""tallulah-gorge: Tallulah Gorge, a footbridge high over a small white river, in the Georgia series.

The picture. Early morning on the rim of Tallulah Gorge in spring. Two near walls of quartzite stand at the sides, dark
and crisp, in broken ledges with iron stains running down them: the left one catches the low sun in slate, rust and peach,
the right one is in plum-blue shade. Pines stand on the rims and bushes in fresh leaf cling to the ledges. Between the
walls hangs a slim footbridge on two sagging cables, larger at the near end. Under it the gorge drops away: wooded
spurs with bare cliffs cross behind each other, each paler, into a pool of peach and lilac haze, and at the very bottom
a small white river comes out of the haze, bends round a spur and runs off below, white water over blue-green pools.

Something alive. A red-tailed hawk turns one full circle below the bridge, between the walls, in eight fixed hand-drawn
views. Two walkers, one in red and one in blue, take a few steps along the bridge, stop and look down at it, and
stroll back. While they stand there the bridge sways twice by a single pixel, as one piece. Glints run down the river.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the hawk with both wings spread over the haze.

The face. The scene is drawn again lower: the clock and the date sit on open morning sky, the walls rise in the side
columns, the bridge hangs below row 28, and hawk and river lie under it. The art version lifts the bridge and lets the
gorge fall further.

How it is drawn. A slope is its skyline (slope()): tree heads lit from the upper right, broken cliff faces near its
top, then the haze. The two nearest slopes run down to the river's own line, so the water always lies in the bottom of
the V. A near wall (wall()) is a pile of tilted beds that jut or step back by hand-set amounts, each with a lit lip.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tallulah-gorge'
FRAMES, SPEED = 48, 200
META = {"title": "Tallulah Gorge", "category": "nature",
        "description": "A suspension footbridge sways high above Tallulah Gorge, the white river far below and a hawk "
                       "turning between the walls. #georgia #tallulahgorge #pixelart"}
TEXT = ('#17103C', '#4A0A38')          # the Georgia series' pair, for open morning skies

# The Georgia series' ramps (savannah_azaleas.py sets them), and this design's own.
pk.register_ramps({
    'ga_sky': pk.make_ramp(['#38489A', '#5C7CC6', '#8CB2E4', '#C2C6E4', '#F4C2BE', '#FFD0A6', '#FFEBC6']),
    'ga_leaf': pk.make_ramp(['#0C2A3A', '#14483E', '#2A7040', '#5CA044', '#A6CE56', '#E8F2A0']),
    'ga_oak': pk.make_ramp(['#0E1C32', '#15323E', '#225040', '#42723E', '#869C48', '#DCCC7C']),
    'ga_marsh': pk.make_ramp(['#0A2A42', '#125064', '#2A7E86', '#62AEA8', '#B0D8C4', '#FAECD0']),
    'ga_clay': pk.make_ramp(['#46223E', '#843C48', '#BC604C', '#DE8C66', '#F4BC92', '#FFE8C8']),
    'ga_stone': pk.make_ramp(['#3C3862', '#6A6892', '#A09EB6', '#D4CAC8', '#F6E8D8', '#FFFCF2']),
    'ga_wood': pk.make_ramp(['#1A1028', '#341F38', '#583842', '#885C54', '#C08E76', '#F2CCA6']),
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
    # quartzite: plum-blue shade, slate, warm grey, a peach-lit face
    'ga_tallulah_rock': pk.make_ramp(['#1E1A3A', '#3A3456', '#5E5470', '#8E7C86', '#C4A898', '#F8DCBC']),
    # the same rock where iron has stained it
    'ga_tallulah_rust': pk.make_ramp(['#2C183A', '#58304A', '#8C4A4A', '#BE6E50', '#E69C6C', '#FFD2A0']),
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
SUN = (0.64, -0.77)                   # toward the sun: upper right


def curve(pts, x):
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[int(y), int(x)] += (arr(c) - im[int(y), int(x)]) * a


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 3.6), (7, 5.0), (14, 7.0), (20, 8.4), (30, 9.4), (63, 9.4)],
        # skylines, far to near: [(column, row)]; haze 0..1; lit, whether the sun is on it; cliff, its rock's depth in rows.
        # rough: the seed of the river's broken water. bound: the river parts the two nearest, so that each runs down to the water
        range=[(0, 33), (20, 34), (25, 33), (28, 33.8), (32, 36), (36, 35), (39, 33), (42, 32.6), (46, 34), (64, 34)],
        ranks=[dict(line=[(0, 25), (15, 26.4), (21, 29), (25, 33), (30, 38), (36, 43), (42, 70)], haze=.72, lit=1, cliff=7),
               dict(line=[(26, 70), (33, 44), (38, 38), (42, 33), (47, 29.6), (53, 27.6), (64, 26)], haze=.60, lit=0, cliff=6),
               dict(line=[(0, 26), (14, 29), (19, 34), (23, 40), (28, 44), (34, 47), (64, 49)], haze=.34, lit=1, cliff=7,
                    bound=1),
               dict(line=[(0, 53), (34, 49), (38, 47), (42, 43), (45, 37), (49, 32), (64, 30)], haze=.18, lit=0, cliff=9,
                    bound=-1)],
        river=[(37, 47, 1.0), (34, 50, 1.4), (28, 52, 1.6), (25, 55, 2.2), (27, 59, 3.0), (33, 62, 4.0), (36, 67, 5.0)],
        rough=71, mist=(33, 37, 15, 7),
        left=[(0, 12), (12, 13), (20, 15), (24, 12), (34, 14), (46, 15), (56, 18), (64, 18)], left_top=15,
        right=[(0, 55), (17, 55), (23, 53), (30, 55), (38, 52), (50, 50), (58, 46), (64, 45)], right_top=17,
        beds=[12, 15.4, 20, 22.4, 28.6, 32, 36.4, 42.6, 45, 51, 54, 60, 66],
        # bushes and trees that cling to the walls: (column, row, radius, how lit, ramp)
        bushes=[(1, 15, 3.6, 0, 'ga_oak'), (6, 13.6, 3.2, .6, 'ga_oak'), (10, 16, 2.2, 1, 'ga_leaf'),
                (3, 27.5, 2.6, .4, 'ga_leaf'), (12.6, 33, 2.2, .8, 'ga_leaf'), (1, 41, 2.8, 0, 'ga_oak'),
                (13.6, 46.4, 2.0, .4, 'ga_oak'), (5, 53, 2.8, .6, 'ga_leaf'), (16, 59, 2.6, .6, 'ga_leaf'),
                (0, 62, 3.4, .4, 'ga_leaf'), (9, 63, 2.6, .2, 'ga_oak'),
                (63, 16, 4.0, .2, 'ga_oak'), (58.6, 17.4, 2.6, .8, 'ga_oak'), (62, 30, 2.8, -.2, 'ga_oak'),
                (55, 31, 2.0, 0, 'ga_oak'), (59, 42, 2.8, -.4, 'ga_oak'), (51.6, 51, 2.2, -.2, 'ga_oak'),
                (62, 53, 2.8, -.4, 'ga_oak'), (54, 61, 3.0, -.4, 'ga_oak'), (46, 63, 2.6, 0, 'ga_oak'),
                (62, 63, 3.2, -.6, 'ga_oak')],
        pines=[('tall', -1, 13), ('broad', 54, 14)],
        bridge=dict(x0=14, x1=54, deck=[(14, 21), (34, 27.6), (54, 23.6)], cable=[(14, 12.6), (34, 20.6), (54, 15.6)],
                    hangers=[(19, .26), (27, .16), (33, .24), (41, .15), (48, .22)]),
        walkers=(22, 28), hawk=(31, 37.2, 8.4, 3.6)),
    False: dict(
        sky=[(0, 4.0), (9, 5.2), (19, 7.0), (28, 8.6), (36, 9.4), (63, 9.4)],
        range=[(0, 42), (20, 43), (25, 42), (28, 42.6), (32, 44.6), (36, 43.6), (39, 42), (42, 41.6), (46, 43), (64, 43)],
        ranks=[dict(line=[(0, 36), (14, 37.4), (20, 40), (24, 43), (30, 47), (36, 50), (42, 70)], haze=.72, lit=1, cliff=6),
               dict(line=[(26, 70), (33, 51), (38, 46), (43, 41.6), (48, 39), (54, 37.6), (64, 36)], haze=.60, lit=0, cliff=5),
               dict(line=[(0, 38), (13, 40), (18, 44), (22, 48), (28, 51), (34, 53), (64, 55)], haze=.34, lit=1, cliff=6,
                    bound=1),
               dict(line=[(0, 57), (34, 54), (38, 52), (43, 48), (47, 43), (52, 40), (64, 38)], haze=.18, lit=0, cliff=7,
                    bound=-1)],
        river=[(37, 52, 1.0), (33, 54.4, 1.4), (27, 56, 1.8), (24, 58.6, 2.4), (28, 61.6, 3.2), (34, 66, 4.4)],
        rough=93, mist=(33, 44, 15, 5),
        left=[(0, 6), (12, 7), (24, 8), (30, 11), (42, 12), (52, 14), (64, 16)], left_top=12,
        right=[(0, 59), (14, 58), (26, 57), (36, 55), (48, 52), (58, 48), (64, 46)], right_top=14,
        beds=[8, 12.4, 17, 19.6, 25, 28, 33.4, 39, 41.6, 48, 51, 57, 66],
        bushes=[(0, 12, 3.4, 0, 'ga_oak'), (4, 11, 2.6, .6, 'ga_oak'), (1, 23.5, 2.4, .4, 'ga_leaf'),
                (9, 30, 1.8, .8, 'ga_leaf'), (1, 37, 2.6, 0, 'ga_oak'), (11, 43, 1.8, .4, 'ga_oak'),
                (4, 49, 2.6, .6, 'ga_leaf'), (13.6, 56, 2.4, .6, 'ga_leaf'), (0, 61, 3.2, .4, 'ga_leaf'),
                (8, 62, 2.8, .2, 'ga_oak'), (14.6, 62.6, 2.6, .5, 'ga_leaf'),
                (63.6, 13, 3.2, .2, 'ga_oak'), (60.6, 15, 2, .8, 'ga_oak'), (63, 27, 2.4, -.2, 'ga_oak'),
                (57.4, 38.4, 1.8, 0, 'ga_oak'), (61, 43, 2.6, -.4, 'ga_oak'), (53.6, 50, 2, -.2, 'ga_oak'),
                (62, 55, 2.6, -.4, 'ga_oak'), (54, 61, 2.8, -.4, 'ga_oak'), (47, 63, 2.4, 0, 'ga_oak')],
        pines=[('small', 0, 10), ('slim', 59, 12)],
        bridge=dict(x0=11, x1=56, deck=[(11, 32), (34, 37.4), (56, 34)], cable=[(11, 28), (34, 31.8), (56, 28.6)],
                    hangers=[(16, .24), (25, .15), (34, .22), (43, .14), (50, .20)]),
        walkers=(20, 26), hawk=(31, 45.6, 8.4, 2.2)),
}


# ---- the far gorge

def river_at(P):
    """The river's middle at each row, for the slopes that meet along it."""
    q = spline(P['river'])
    return np.interp(YY, q[:, 1], q[:, 0])


def slope(im, r, seed, P):
    """One rank of the gorge's side: a wooded slope with a broken grey cliff below its skyline, melting into the haze."""
    top = curve(r['line'], XX) - 0.9 * vn(XX, 0 * XX, 2.6, seed) + 0.4
    on = YY >= np.round(top)
    if 'bound' in r:
        low = YY >= P['river'][0][1]
        on = np.where(low, (XX - river_at(P)) * r['bound'] < 0, on & (YY < P['river'][0][1]))
    down = YY - top
    near = 1 - r['haze']
    # trees: small heads, each lit on its sunward side
    size = 1.7 + 1.3 * near
    row = np.floor(YY / size)
    gx = XX / (size * 1.25) + 0.5 * (row % 2) + 0.6 * _hash(row, 0 * row, seed + 1)
    cell = np.floor(gx)
    h = _hash(cell, row, seed + 2)
    u, v = gx - cell - 0.5, YY / size - row - 0.5
    s = (5.4 if r['lit'] else 3.0) + 1.8 * (h - 0.5) + 1.6 * (u * .7 - v) + 1.4 * (vn(XX, YY, 8, seed + 3) - 0.5)
    s -= 0.05 * np.clip(down, 0, 20)
    col = colours('ga_oak', whole(np.clip(s, 0.6, 8)))
    young = vn(XX, YY * 1.3, 5, seed + 4) > 0.60
    col = np.where(young[..., None], colours('ga_leaf', whole(np.clip(s - 0.2, 0.6, 8))), col)
    # the cliff: upright broken faces under the rim trees
    face = np.floor((XX + 1.6 * vn(XX, YY, 5, seed + 5)) / 2.4)
    deep = r['cliff'] * (0.55 + 0.9 * vn(XX, 0 * XX, 6, seed + 6))
    rock = (down > 2.2) & (down < 2.2 + deep) & (vn(XX, YY * 1.6, 4.5, seed + 7) > 0.34)
    t = (6.4 if r['lit'] else 3.2) + 2.6 * (_hash(face, 0 * face, seed + 8) - 0.5) - 1.2 * (vn(XX, YY, 2.4, seed + 9) > 0.66)
    name = np.where((vn(face, 0 * face, 1.5, seed + 10) > 0.55)[..., None],
                    colours('ga_tallulah_rust', whole(t)), colours('ga_tallulah_rock', whole(t)))
    col = np.where(rock[..., None], name, col)
    pale = colours('ga_haze', 5.0 + 2.2 * r['lit'] + 0 * XX)
    col = col + (pale - col) * r['haze']
    im[on] = col[on]
    return on


def spline(pts, n=24):
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


def river(im, P, p):
    """The small white river: broken white water over deep blue-green, brighter toward us, its glints running down."""
    q = spline(P['river'])
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T))])
    d = np.full((N, N), 99.0)
    at = np.zeros((N, N))
    half = np.ones((N, N))
    for (x, y, w), r in zip(q, run):
        e = np.hypot(XX - x, YY - y)
        on = e < d
        d, at, half = np.where(on, e, d), np.where(on, r, at), np.where(on, w / 2, half)
    far = (1 - ease(at / 9.0))[..., None]                        # it comes out of the haze
    bank = (d < half + 1.0) & (at > 2.5)
    im[bank] = im[bank] * .5 + arr(ramp('ga_marsh', 1.2)) * .5
    on = d < np.maximum(half, 0.62)
    rough = vn(at * 0.9, XX * 0.7, 1.3, P['rough'])
    glint = np.cos(2 * math.pi * (at / 6.0 + 0.9 * vn(XX, YY, 2.0, 72) - 2 * p / BEATS))       # two glints a loop
    s = 7.8 + 1.2 * glint + np.where(rough > 0.4, 0.8, -0.8)
    foam = colours('ga_stone', whole(s, 2))
    im[on] = (foam + (arr(ramp('ga_haze', 7.0)) - foam) * 0.7 * far)[on]
    pool = on & (rough <= 0.42) & (half > 0.75)
    im[pool] = colours('ga_marsh', whole(5.4 + 1.4 * glint, 2))[pool]


def mist(im, P):
    cx, cy, rx, ry = P['mist']
    a = np.exp(-((XX - cx) / rx) ** 2 - ((YY - cy) / ry) ** 2)
    a = 0.72 * whole(a * (0.8 + 0.4 * vn(XX, YY * 2, 7, 33)), 8)
    c = colours('ga_haze', 8.2 - 0.05 * (YY - cy))
    im += (c - im) * np.clip(a, 0, 1)[..., None]


# ---- the near walls

def wall(im, P, side, seed):
    """A near wall of quartzite in broken ledges: each bed juts or steps back, its lip lit, its foot in shade, with
    iron stains running down its faces."""
    left = side == 'left'
    beds = [b + (0 if left else 1.5) for b in P['beds']]
    jut = [(0, 1, 0, 1, -1, 1, 0, 2, 0, 1, -1, 2, 0)[(n + (0 if left else 5)) % 13] for n in range(len(beds))]
    yy = YY + (0.16 if left else -0.22) * (XX - (8 if left else 56)) + 0.8 * vn(XX, 0 * XX, 4, seed)
    i = np.clip(np.searchsorted(beds, yy, side='right') - 1, 0, len(beds) - 1)
    b0 = np.array(beds)[i]
    edge = curve(P[side], YY) + (1 if left else -1) * np.array(jut)[i]
    inn = (edge - XX) if left else (XX - edge)
    top = P[side + '_top'] + 1.4 * vn(XX, 0 * XX, 3.2, seed + 1)
    on = (inn >= 0) & (YY >= top)
    face = np.floor((XX + 3.1 * _hash(i, 0 * i, seed + 2) * 3 + 0.8 * vn(XX, YY, 3, seed)) / (2.6 + 1.6 * _hash(i, 1 + 0 * i, seed)))
    g = _hash(face, i, seed + 3)
    s = (4.6 if left else 2.5) + 2.2 * (g - 0.5)
    s += np.where(inn < 1.6, 1.8 if left else -0.6, 0)
    s = np.where(yy - b0 < 1, s + (2.0 if left else 1.9), s)
    nxt = np.array(beds + [99])[i + 1]
    s = np.where(nxt - yy < 1, s - 1.7, s)
    rust = vn(XX + 0.3 * YY, YY * 0.35, 3.4, seed + 5) > 0.54
    col = np.where(rust[..., None], colours('ga_tallulah_rust', whole(np.clip(s, .4, 9))),
                   colours('ga_tallulah_rock', whole(np.clip(s, .4, 9))))
    im[on] = col[on]
    return on


def clumps(im, name, blobs, seed=0, base=3.0, lift=2.8, rag=0.42, top=9.6, low=0.8):
    """Leaves as overlapping ragged rounds, back to front, each lit from the upper right: (x, y, radius, brighter by)."""
    for i, (cx, cy, r, more) in enumerate(blobs):
        ux, uy = XX - cx, YY - cy
        g = _hash(XX, YY, seed + 13.0 * (i % 7))
        on = np.hypot(ux, uy * 1.1) < r * (1 - rag / 2 + rag * g)
        s = base + more + lift * (ux * SUN[0] + uy * SUN[1]) / r + 1.1 * (g - 0.5)
        im[on] = colours(name, whole(np.clip(s, low, top)))[on]


# Rim pines: flat unlike tufts on a leaning trunk (d m l dark to lit needles, k trunk)
PINES = {
    'tall': ['....mmll....',
             '..dmmmmmll..',
             '.ddmmmmmmm..',
             '...dddkdd...',
             '......k..mll',
             '......kdmmmm',
             '......kkddd.',
             '.mmll.k.....',
             'dmmmmkk.....',
             '.ddddk......',
             '.....k......',
             '....kk......'],
    'broad': ['..mmll....',
              'dmmmmmll..',
              '.dddmmmm..',
              '....kdd...',
              '.mll.k....',
              'dmmmmk....',
              '.dddkk.mll',
              '....kkmmmm',
              '....k.ddd.',
              '....k.....'],
    'small': ['...mll...',
              '.dmmmmll.',
              'ddmmmmmm.',
              'mdkdddmll',
              'mmkddmmmm',
              'mmmkkddd.',
              '.dddk....'],
    'slim': ['..mll',
             'dmmmm',
             '.ddkd',
             '.mdkk',
             'dmmkk',
             'mmmmk',
             '.ddkk'],
}


def pine(im, kind, x0, foot):
    ink = {'d': ramp('ga_oak', 1.6), 'm': ramp('ga_oak', 3.4), 'l': ramp('ga_oak', 6.0), 'k': ramp('ga_wood', 1.8)}
    rows = PINES[kind]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                dot(im, x0 + i, foot - len(rows) + 1 + j, ink[ch])


def growth(im, P):
    for kind, x0, foot in P['pines']:
        pine(im, kind, x0, foot)
    for i, (x, y, r, more, name) in enumerate(P['bushes']):
        dark = 1.2 if x > 40 else 0
        clumps(im, name, [(x - r * .5, y + .6, r * .7, more - .5), (x + r * .5, y + .2, r * .72, more),
                          (x, y - r * .3, r * .75, more + .5)], 90 + i, base=3.5 - dark, lift=2.2, rag=.5, top=7.4)


# ---- the bridge

def parabola(pts, x):
    """A hanging line through its left end, its lowest place and its right end, each side its own curve."""
    (xa, ya), (xm, ym), (xb, yb) = pts
    x = np.asarray(x, float)
    return np.where(x < xm, ym + (ya - ym) * ((xm - x) / (xm - xa)) ** 2, ym + (yb - ym) * ((x - xm) / (xb - xm)) ** 2)


def bridge(im, B, dy):
    """The footbridge: a thin deck with one lit edge, two sagging cables, a few faint hangers, a short post at each end."""
    x0, x1 = B['x0'], B['x1']
    deck = np.round(parabola(B['deck'], XX[0]) + dy).astype(int)
    cable = np.round(parabola(B['cable'], XX[0]) + dy).astype(int)
    for c, strong in B['hangers']:                              # a few wires, some catching less light than others
        for y in range(cable[c] + 1, deck[c]):
            dot(im, c, y, ramp('ga_wood', 3.0), strong)
    for c in range(x0, x1 + 1):
        dot(im, c, cable[c], ramp('ga_wood', 1.6), .9)
        if c and abs(cable[c] - cable[c - 1]) > 1:
            dot(im, c, cable[c] + (1 if cable[c - 1] > cable[c] else -1), ramp('ga_wood', 1.6), .6)
        dot(im, c, deck[c], ramp('ga_clay', 3.4))
        dot(im, c, deck[c] + 1, ramp('ga_wood', 1.0))
    return deck


def posts(im, B):
    for c, w in ((B['x0'], 2), (B['x1'], 1)):
        a, b = int(round(float(parabola(B['cable'], c)))), int(round(float(parabola(B['deck'], c))))
        for y in range(a, b + 4):
            for i in range(w):
                dot(im, c - i if w > 1 else c, y, ramp('ga_wood', 3.6 if i == 0 else 1.4))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        stops = sky_stops(art)
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(stops, y))
        top = np.round(curve(P['range'], XX) - 1.2 * vn(XX, 0 * XX, 6.0, 3))
        im[YY >= top] = colours('ga_haze', whole(5.2 + 0.14 * (YY - top), 2))[YY >= top]
        for i, r in enumerate(P['ranks']):
            slope(im, r, 20 + 12 * i, P)
            if i == 1:
                mist(im, P)
        river(im, P, 0)                                         # its bed and banks; its water moves
        front = np.full((N, N, 3), -1.0)
        wall(front, P, 'left', 4)
        wall(front, P, 'right', 9)
        growth(front, P)
        _STILL[art] = im, front, front[..., 0] >= 0
    return _STILL[art]


def sky_stops(art):
    return [(y, ramp('ga_sky', s)) for y, s in PLAN[art]['sky']]


# ---- the walkers and the hawk

# two present-day walkers, facing right: h hair, f a face, j jacket, p pack, t trousers
WALK = {'stand': ['.hf', '.jj', '.jj', '.tt', '.tt'],
        'step': ['.hf', '.jj', '.jj', '.tt', '.t.'],
        'look': ['..hf', '.jj', '.jj', '.tt', '.tt']}
WALKERS = [{'h': '#3A2030', 'f': '#E0A080', 'j': '#E8503C', 't': '#2C3466'},
           {'h': '#20162C', 'f': '#8A5444', 'j': '#1F6FA8', 't': '#33304E'}]
STEPS = {True: 6, False: 5}


def walk(p, n):
    """Where the walkers are at pose p: (columns from where they began, pose, facing left). They take n steps along the
    bridge, stop and look down, and stroll back."""
    if p < 4:
        return 0, 'stand', False
    if p < 4 + n:
        return p - 3, 'step' if p % 2 else 'stand', False
    if p < 23:
        return n, 'look' if 11 <= p < 21 else 'stand', False
    if p < 23 + n:
        return n - (p - 22), 'step' if p % 2 else 'stand', True
    return 0, 'stand', p < 30


def walkers(im, P, art, p, deck):
    dx, pose, back = walk(p, STEPS[art])
    for x0, ink in zip(P['walkers'], WALKERS):
        rows = WALK[pose] if art else WALK[pose][:2] + WALK[pose][3:]
        foot = deck[x0 + dx + 1] - 1
        for j, row in enumerate(rows):
            row = row.ljust(4, '.')
            for i, ch in enumerate(row):
                if ch in ink:
                    dot(im, x0 + dx + (3 - i if back else i), foot - len(rows) + 1 + j, ink[ch])


# the hawk seen from the rim, banking as it turns, by the way it flies (R right, D toward us, L left, U away):
# w dark wing, W wing, b body, h head, t the red tail
HAWK = {
    'R': ['ww.......', '.wWWw....', '..WWWw...', 'ttbbbbbbh', '.t.bWWw..', '...ww....'],
    'DR': ['......ww', '....wWW.', '.t.WWW..', '.ttWbb..', '..WWbbh.', '.wW.....', '.w......'],
    'D': ['.........ww', 'ww..ttwWWw.', '.wWWbbWW...', '...WWbb....', '.....h.....'],
    'DL': ['wW.......', '.WWWtt...', '..WWWt...', '..bbWWW..', '..h..WWww'],
    'L': ['....ww..', '...WWw..', '..WWW...', 'hbbbbbtt', '...WWwt.', '.....ww.'],
    'UL': ['.......w', '..h..WWw', '..bbWWW.', '..WWbtt.', '.WWW..t.', 'ww......'],
    'U': ['ww.........', '.wWW.h.....', '..wWWbbWw..', '....WbbWWww', '.....tt....'],
    'UR': ['.ww......', '..WWw....', '...WWbbh.', '..tWWWW..', '..tt.WWw.'],
}
TURN = ['D', 'DL', 'L', 'UL', 'U', 'UR', 'R', 'DR']          # clockwise from the right of its circle
PLUME = {'w': '#2A1C34', 'W': '#5A3C40', 'b': '#4A3038', 'h': '#8A6450', 't': '#B4502C'}


def hawk(im, P, p):
    """One full circle a loop, four poses to each of its eight views."""
    cx, cy, rx, ry = P['hawk']
    rows = HAWK[TURN[(p + 1) // 4 % 8]]
    a = 2 * math.pi * (p - 0.5) / BEATS
    x0 = int(round(cx + rx * math.cos(a) - len(rows[0]) / 2))
    y0 = int(round(cy + ry * math.sin(a) - len(rows) / 2))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in PLUME:
                dot(im, x0 + i, y0 + j, PLUME[ch])


# how far the bridge has swayed down at each pose, in pixels: two slow swings while the walkers stand still
SWAY = {10: .5, 11: 1, 12: 1, 13: 1, 14: .5, 18: .5, 19: 1, 20: 1, 21: 1, 22: .5}


def frame_at(p, art):
    P = PLAN[art]
    back, front, on = still(art)
    im = back.copy()
    river(im, P, p)
    im[on] = front[on]
    hawk(im, P, p)

    s = SWAY.get(p, 0)
    low = im.copy()
    deck = bridge(im, P['bridge'], math.floor(s))
    if 0 < s < 1:                                               # half-way between two pixels: the cables soften,
        bridge(low, P['bridge'], 1)                             # the walkers stay whole
        im = (im + low) / 2
    walkers(im, P, art, p, deck)
    posts(im, P['bridge'])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'gorge')


if __name__ == '__main__':
    stops = sky_stops(False)
    keep = {pk.stops_colour(stops, y) for y in range(0, 28, 2)} | set(PLUME.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': stops[:4]}, keep=keep)
    pk.finish(problems, code)
