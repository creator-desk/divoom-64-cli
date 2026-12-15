"""horseshoe-bend: Horseshoe Bend, a design of the Arizona series.

The picture. Bright mid-morning, from the cliff's edge high above the Colorado. One great loop of emerald river comes
in from the right, turns close below us and goes away again on the left, wrapped round a huge butte of orange-red
sandstone: a broad, uneven dome whose thin beds swirl round it, gold on the sunny left, violet in the folds and on the
right, and joined by its neck to the tableland behind. The river is deep green in the middle and runs to lime over
the shoals inside the bend. On its outer side stand sheer canyon walls, the left one in violet shade and casting its
shadow on the water, the right one in full sun. Beyond, a flat, hazy tableland runs to a level horizon under a clear
blue sky. Along the foot lies the near rim: pale slickrock with a bright lip, a ledge and a few cracks, and a sliver
of the shaded cliff under it.

The land is a small relief model (`land`): heights on a plan, seen along one ray a pixel part (`cast`), so the
river's width, the walls and the butte keep true perspective, in a lower view for the face and a closer one for the
art version. Its tones are whole steps of a few ramps, so the shapes stay crisp.

Something alive. A tiny raft drifts round the near side of the bend with a short pale wake: it comes out from behind
the raven and goes in behind the rock at the left. The raven stands on the rim, hand-drawn in four poses: it ruffles
its feathers, hops once, and cocks its head as the raft passes below. A cloud's shadow slides over the tableland and
the butte, and soft glints come and go along the river.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the raft in the open at the middle of the bend, the
butte in full light. The raft travels RAFT_PACE pixels a pose and is back in its place as the loop ends.

The face. The horizon is at row 28, so the clock and the date sit on still sky and nothing changes above it. The art
version raises the horizon to row 18 and comes closer.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'horseshoe-bend'
FRAMES, SPEED = 48, 200
META = {"title": "Horseshoe Bend", "category": "nature",
        "description": "The Colorado River curls round Horseshoe Bend in emerald green, far below the rim: a tiny raft "
                       "drifts by and a raven looks on. #arizona #horseshoebend #pixelart"}
# the series' pair: a warm white clock and a soft apricot-gold date
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # shared with the series: the desert day's sky, red sandstone, bare ground, leaves
    'az_sky': pk.make_ramp(['#0A2060', '#103480', '#1846A0', '#2A60BC', '#5A90D8', '#9CB8E4', '#DCCCDC', '#FADCC0',
                            '#FFECC4']),
    'az_rock': pk.make_ramp(['#321634', '#5C2440', '#8E3640', '#BE5040', '#E07448', '#F69E62', '#FFCE92']),
    'az_sand': pk.make_ramp(['#523A56', '#805A68', '#AE8070', '#D2A47C', '#EAC492', '#F8DEB0', '#FFF2D2']),
    'az_scrub': pk.make_ramp(['#122A34', '#1E423E', '#346046', '#588250', '#8AA660', '#BCC67C', '#E6E2A4']),
    # the river: deep emerald, bright green, then turquoise-lime over the sandbars
    'az_bend_river': pk.make_ramp(['#04324A', '#065650', '#0A7E58', '#14A462', '#3CC474', '#86E08C', '#DCF8B4']),
    # the butte and the walls: violet in shade, brick, orange-red, apricot
    'az_bend_butte': pk.make_ramp(['#38205A', '#5E2E66', '#8E3C58', '#C2523E', '#E87840', '#FCA45C', '#FFD694']),
    # the tableland beyond, hazier: mauve, rose, peach
    'az_bend_far': pk.make_ramp(['#5A3C70', '#80507A', '#AA6878', '#CE8470', '#E8A67C', '#F8C89C', '#FFE4C0']),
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


YY, XX = np.mgrid[0:N, 0:N].astype(float)
MATS = ['az_bend_river', 'az_bend_butte', 'az_bend_far', 'az_sand', 'az_scrub']
RIVER, BUTTE, FAR, SAND, SCRUB = range(5)
_TABLE = np.array([[rgb(c) for c in pk.paint_kit.RAMPS[m]] for m in MATS], float)


def colours(mat, step):
    """The colour of each material at its step, as an array."""
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    t = (s - i)[..., None]
    return _TABLE[mat, i] * (1 - t) + _TABLE[mat, i + 1] * t


# ---- the land, as a plan seen from above: x to the right, z away from us, heights in canyon depths
# (the plateau at 0, the river at -1). The eye stands a little above the rim.

EYE = 0.27
SUN = np.array([-0.76, 0.55, -0.34])           # toward the sun: from the left, a little behind us
# horizon row, focal length in pixels, the column straight ahead
VIEW = {True: (18.0, 41.0, 31.0), False: (28.0, 37.5, 31.5)}
# the river's middle line: in from the far right, round the near side of the butte, away to the far left
RIVER_LINE = [(4.8, 5.9), (3.3, 5.3), (2.35, 4.6), (1.93, 3.7), (1.84, 2.95), (1.52, 2.25), (0.95, 1.86),
              (0.2, 1.70), (-0.6, 1.80), (-1.28, 2.16), (-1.72, 2.8), (-1.80, 3.6), (-2.02, 4.6), (-2.9, 5.5),
              (-4.6, 6.1)]
HALF = 0.31


def spline(pts, n=24):
    """A smooth line through points (Catmull-Rom)."""
    p = np.array([pts[0]] + pts + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


LINE = spline(RIVER_LINE)


def across(x, z):
    """Signed distance from the river's middle: negative on the butte's side."""
    best = np.full(np.shape(x), 99.0)
    for px, pz in LINE[::2]:
        best = np.minimum(best, (x - px) ** 2 + (z - pz) ** 2)
    inside = np.zeros(np.shape(x), bool)                      # even-odd, round the land the river bends about
    ring = np.vstack([LINE, [(-4.6, 30), (4.6, 30)]])
    for (ax, az), (bx, bz) in zip(ring, np.roll(ring, -1, axis=0)):
        if az != bz:
            inside ^= ((az > z) != (bz > z)) & (x < ax + (bx - ax) * (z - az) / (bz - az))
    return np.where(inside, -1, 1) * np.sqrt(best)


_G = 0.02
_GX, _GZ = np.arange(-9, 9, _G), np.arange(0.2, 14, _G)


def land():
    """Heights, the distance across the river and whether the sun reaches each place, on a grid."""
    gx, gz = np.meshgrid(_GX, _GZ)
    d = across(gx, gz)
    n = vn(gx, gz, 0.55, 3) - 0.5
    n2 = vn(gx, gz, 0.2, 4) - 0.5
    # the butte: a skirt, a steep band, then a broad dome, highest left of its middle, scored by gullies that run
    # down from the top, and joined to the plateau at the back by its neck
    s = -d - HALF + 0.26 * n + 0.03 * n2
    turn = np.arctan2(gz - 3.5, gx + 0.2)
    gully = np.maximum(0, vn(turn * 5 + 0.8 * s, 0 * s, 1.1, 6) - 0.5) * ease(s / 0.2) * ease((1.1 - s) / 0.5)
    dome = 0.10 * ease(s / 0.14) + 0.30 * ease((s - 0.10) / 0.26) + 0.12 * ease((s - 0.42) / 0.14)
    dome += 0.22 * ease((s - 0.50) / 0.8) * (1 - 0.35 * ease((gx + 0.1) / 1.2)) - 0.26 * gully
    dome += 0.28 * ease((gz - 4.4) / 1.6) * ease(s / 0.5)
    # the outer walls: sheer, with a ledge half-way; the ground under our own feet is drawn apart
    q = d - HALF + 0.26 * n + 0.05 * n2
    wall = 0.06 * ease(q / 0.05) + 0.44 * ease((q - 0.04) / 0.07) + 0.5 * ease((q - 0.16) / 0.08)
    wall *= ease((gz - 2.0) / 0.4)
    h = -1 + np.where(np.abs(d) < HALF, 0, np.where(d < 0, dome, wall))
    # shadows: look from each place toward the sun
    shade, flat = np.zeros(h.shape), math.hypot(SUN[0], SUN[2])
    for k in range(2, 100, 2):
        dx, dz = int(round(k * SUN[0] / flat)), int(round(k * SUN[2] / flat))
        over = np.roll(h, (-dz, -dx), (0, 1)) - (h + k * _G * SUN[1] / flat)
        shade = np.maximum(shade, np.clip(over / 0.05, 0, 1))
    return h, d, shade


def cast(art, sub=3):
    """What each pixel sees, from a march along its ray: height, distance, place, and the ground's slope."""
    hor, f, cx = VIEW[art]
    h, d, shade = land()
    sx, sz = np.gradient(h, _G, axis=1), np.gradient(h, _G, axis=0)
    o = (np.arange(N * sub) + 0.5) / sub
    px, py = np.meshgrid(o, o)
    ax, ay = (px - cx) / f, (py - hor) / f
    hit = np.full(px.shape, -1.0)
    live = ay > 0.012
    for z in np.geomspace(0.9, 13.5, 1500):
        ix = np.clip(((ax * z - _GX[0]) / _G).astype(int), 0, len(_GX) - 1)
        iz = min(len(_GZ) - 1, int((z - _GZ[0]) / _G))
        now = live & (EYE - ay * z <= h[iz, ix])
        hit[now] = z
        live &= ~now
    z = np.where(hit > 0, hit, 13.5)
    x = ax * z
    ix = np.clip(((x - _GX[0]) / _G).astype(int), 0, len(_GX) - 1)
    iz = np.clip(((z - _GZ[0]) / _G).astype(int), 0, len(_GZ) - 1)
    return dict(x=x, z=z, h=np.where(hit > 0, np.clip(EYE - ay * z, -1, 0), 0), top=h[iz, ix], d=d[iz, ix],
                sx=sx[iz, ix], sz=sz[iz, ix], shade=shade[iz, ix], ground=py > hor)


# the beds of the rock, from the river up: how much paler or darker each is
BEDS = [0.2, -0.9, 0.5, 0.9, -0.2, -1.0, 0.3, 1.0, -0.7, 0.1, 0.8, -0.9]


def scene(art):
    """The still land: (material, step, on) per pixel."""
    sub = 3
    c = cast(art, sub)
    x, z, h, d = c['x'], c['z'], c['h'], c['d']
    ln = np.sqrt(c['sx'] ** 2 + c['sz'] ** 2 + 1)
    lit = (-c['sx'] * SUN[0] + SUN[1] - c['sz'] * SUN[2]) / ln
    lit = np.maximum(lit, 0) * (1 - c['shade'])
    haze = ease((z - 3.6) / 4)
    # strata: thin beds that swirl, some pale, some dark, at unlike heights
    swirl = h + 0.16 * (vn(x, z, 1.1, 8) - 0.5) + 0.05 * np.sin(2.3 * x + 1.4 * z)
    i = np.floor((swirl + 1.2) * 15.0).astype(int)
    band = np.array(BEDS)[i % len(BEDS)]
    river = np.abs(d) < HALF
    inner = d < 0
    step = np.minimum(1.4 + 5.9 * lit + (0.9 + 1.5 * lit) * band, 8.4 - 1.4 * ease((z - 2.5) / 0.6))
    top = ~river & ~inner & (c['top'] > -0.06)
    flat = (4.0 if art else 4.5) + 2.4 * (vn(x, z * 2.2, 1.3, 12) - 0.5) + 1.2 * ease((z - 5) / 6)
    step = np.where(top, flat, step)
    e = np.where(inner, 1 - np.abs(d) / HALF, (1 - np.abs(d) / HALF) * 1.7)       # 0 at the banks; shoals inside
    shoal = 0.26 + 0.40 * vn(x, z, 0.7, 15)
    water = 4.9 + 4.2 * ease(1 - e / shoal) - 1.0 * ease((e - 0.6) / 0.5) + 1.4 * (vn(x * 1.3, z, 0.35, 14) - 0.5)
    water -= 2.0 * c['shade']
    mat = np.where(river, RIVER, np.where((haze > 0.5) | top, FAR, BUTTE))
    step = np.where(river, water, step)
    bush = inner & ~river & (np.abs(d) < HALF + 0.09) & (vn(x, z, 0.22, 17) > 0.70)
    mat, step = np.where(bush, SCRUB, mat), np.where(bush, 2.6 + 2 * lit, step)
    foot = ~river & ~inner & (z < 2.3)                          # the cliff under our own rim, in its shade
    step = np.where(foot, 2.1 + 1.0 * band, step)
    out_m, out_s = np.zeros((N, N), int), np.zeros((N, N))
    for y in range(N):
        for xx in range(N):
            m = mat[y * sub:y * sub + sub, xx * sub:xx * sub + sub]
            v = step[y * sub:y * sub + sub, xx * sub:xx * sub + sub]
            k = np.bincount(m.ravel()).argmax()
            out_m[y, xx], out_s[y, xx] = k, np.round(v[m == k].mean() * 1.6) / 1.6
    mid = (slice(1, None, sub), slice(1, None, sub))
    return dict(mat=out_m, step=out_s, on=YY >= round(VIEW[art][0]), x=x[mid], z=z[mid], d=d[mid])


# ---- the near rim: pale slickrock, higher at the right where the raven stands, and a knob at the left

RIM = {True: [(-2, 47.0), (8, 47.8), (12, 49.8), (16, 52.8), (21, 54.8), (28, 55.8), (36, 56.0), (44, 55.8),
              (51, 55.0), (58, 53.4), (66, 50.4)],
       False: [(-2, 51.4), (7, 52.0), (11, 53.6), (15, 57.0), (20, 60.2), (27, 62.4), (36, 62.4), (43, 60.8),
               (50, 59.4), (58, 58.2), (66, 55.6)]}
CRACKS = {True: [[(7, 64), (9, 58), (6, 52)], [(29, 64), (33, 61), (34, 58)], [(63, 58), (59, 60), (56, 64)]],
          False: [[(5, 64), (7, 60), (4, 56)], [(63, 61), (58, 62), (55, 64)]]}


def rim_row(art, x):
    x = np.asarray(x, float)
    return np.interp(x, [p[0] for p in RIM[art]], [p[1] for p in RIM[art]]) + 0.8 * (vn(x, 0 * x, 3.0, 51) - 0.5)


def rim(L, art):
    """The slickrock at our feet: a pale sunlit lip, soft level swirls, a few cracks."""
    r = np.round(rim_row(art, XX))
    on = YY >= r
    depth = YY - r
    s = (5.4 if art else 5.6) - 0.17 * np.minimum(depth, 10) + 1.3 * (vn(XX * 0.45, YY + 0.2 * XX, 2.2, 52) - 0.5)
    # a ledge part-way down, where the rock steps toward us: a shaded line, then a second lit lip
    ledge = np.round(r + 5.4 + 1.8 * np.sin(XX / 8.5 + 0.6))
    s = np.where(YY == ledge, 4.2, np.where(YY == ledge + 1, 7.6, s))
    s = np.where(depth < 1, 8.6, s)
    L['mat'] = np.where(on, SAND, L['mat'])
    L['step'] = np.where(on, np.round(s * 1.6) / 1.6, L['step'])
    L['rim'] = on
    for path in CRACKS[art]:
        for a, b in zip(path, path[1:]):
            for x, y in pk.line(*a, *b):
                if 0 <= x < N and 0 <= y < N and on[y, x] and depth[y, x] >= 1:
                    L['step'][y, x] = 3.4


def sky_stops(art):
    if art:
        return [(0, ramp('az_sky', 0.9)), (10, ramp('az_sky', 2.0)), (14, ramp('az_sky', 3.6)),
                (16, ramp('az_sky', 5.6)), (18, ramp('az_sky', 8.0)), (63, ramp('az_sky', 8.4))]
    return [(0, ramp('az_sky', 1.0)), (10, ramp('az_sky', 1.6)), (19, ramp('az_sky', 2.4)), (24, ramp('az_sky', 3.2)),
            (26, ramp('az_sky', 5.2)), (28, ramp('az_sky', 7.8)), (63, ramp('az_sky', 8.4))]


# ---- what moves

CLOUD = (3, 29)                      # poses in which the cloud's shadow crosses


def cloud_shade(L, p):
    """0..1: how deep in the cloud's shadow each place of the butte and the tableland lies at pose p."""
    if not CLOUD[0] <= p < CLOUD[1]:
        return np.zeros((N, N))
    c = -7.0 + 14.0 * (p - CLOUD[0] + 1) / (CLOUD[1] - CLOUD[0] + 1)
    dist = np.hypot((L['x'] - c) / 2.3, (L['z'] - 5.6) / 2.6) + 0.35 * (vn(L['x'] - c, L['z'], 1.2, 61) - 0.5)
    return np.where(L['rim'] | ~L['on'], 0, ease((1.25 - dist) / 0.75))


def glints(art, L):
    """Short level dashes of light on the river: (phase per pixel), each lit once a loop."""
    ph = np.full((N, N), -1.0)
    rnd = np.random.RandomState(5)
    for y in range(N):
        x = rnd.randint(0, 5)
        while x < N:
            n = rnd.randint(2, 5) if y > 44 else rnd.randint(1, 3)
            if rnd.rand() < 0.42 and all(x + i < N and L['mat'][y, x + i] == RIVER for i in range(n)):
                ph[y, x:x + n] = (x / 40.0 + 0.6 * rnd.rand()) % 1.0
            x += n + rnd.randint(3, 8)
    return ph


def glint_light(ph, p):
    u = (p / BEATS - ph) % 1.0
    return np.where((ph >= 0) & (u < 0.38), 0.5 - 0.5 * np.cos(2 * math.pi * u / 0.38), 0)


RAFT_PACE = 1.5                      # pixels a pose along its way, so a loop is 48 pixels


def raft_way(art):
    """The raft's way, pixel by pixel: on the outer side of the river, out from behind the rim at the right and in
    behind it at the left."""
    hor, f, cx = VIEW[art]
    off = np.gradient(LINE, axis=0)
    off = np.stack([-off[:, 1], off[:, 0]], 1) / np.hypot(*off.T)[:, None]
    # on the art version it edges in to the near bank at the left, to slip under the rock there
    edge = (0.16 if art else 0.0) * ease((0.1 - LINE[:, :1]) / 1.0)
    p = LINE + off * (RAFT_OFF[art] + edge)
    sx, sy = cx + f * p[:, 0] / p[:, 1], hor + f * (1 + EYE) / p[:, 1]
    far = np.concatenate([[0], np.cumsum(np.hypot(np.diff(sx), np.diff(sy)))])
    at = far[np.argmin(np.where(LINE[:, 1] < 2.6, np.abs(sx - RAFT_START[art]), 99))]
    return lambda u: (float(np.interp(at + u, far, sx)), float(np.interp(at + u, far, sy)))


RAFT_OFF = {True: 0.19, False: 0.17}
RAFT_START = {True: 30.0, False: 30.0}          # its column at frame 0
RAFT_LEFT = 25                                  # pixels from there until it is well behind the left knob


def raft(im, art, p, hide):
    """The raft and its short wake. It goes in behind the rock at the left and comes out from behind the raven."""
    u = p * RAFT_PACE
    if u > RAFT_LEFT:
        u -= BEATS * RAFT_PACE
    x, y = raft_way(art)(u)
    x, y = int(round(x)), int(round(y))
    for dx, dy, c, a in ((0, 0, '#FFF2C0', 1), (1, 0, '#FF5A4A', 1), (2, 0, '#FFF2C0', 1), (3, 0, '#FFD23C', 1),
                         (0, 1, '#FFB02C', 1), (1, 1, '#FFC83C', 1), (2, 1, '#F08A28', 1),
                         (4, 1, '#E8FFE0', 0.8), (5, 1, '#E8FFE0', 0.55), (6, 1, '#E8FFE0', 0.4),
                         (7, 1, '#E8FFE0', 0.25)):
        q = (y + dy, x + dx)
        if 0 <= q[1] < min(N, PERCH[art][0] + 8) and q[0] < N and not hide[q]:
            im[q] += (arr(c) - im[q]) * a


# the raven, facing the bend. k black, b blue gloss, B the pale edge of its back, n bill, N bill's lit ridge, t the
# shaggy throat, g the glint of its eye, l legs
RAVEN = {
    'stand': ['...bbbb.....',
              '..bkkkkb....',
              'NNNkgkkk....',
              'nnnkkkkkB...',
              '..ttkkkkbB..',
              '..t.tkkbkbB.',
              '....kkkkbkbB',
              '....kkkkkbkkk',
              '.....kkkk.kkkk',
              '......l.l...kk',
              '.....ll.ll....'],
    # the head cocked: the bill lifted, the crown tipped back
    'tilt': ['NN.bbbb.....',
             'nNNkgkkb....',
             '.nnkkkkk....',
             '...kkkkkB...',
             '..ttkkkkbB..',
             '..t.tkkbkbB.',
             '....kkkkbkbB',
             '....kkkkkbkkk',
             '.....kkkk.kkkk',
             '......l.l...kk',
             '.....ll.ll....'],
    # every feather on end: fuller, with a ragged pale edge
    'ruffle': ['...bbbb.....',
               '..bkkkkb....',
               'NNNkgkkkB...',
               'nnnkkkkkbB..',
               '.tttkkkkbbB.',
               '.t.ttkbkbkbB',
               '..tkkkkbkbkB',
               '...tkkkkkbkbB.',
               '....tkkkkbkkkk',
               '......l.l..bkk',
               '.....ll.ll....'],
    # off the ground: legs tucked, tail down
    'hop': ['...bbbb.....',
            '..bkkkkb....',
            'NNNkgkkk....',
            'nnnkkkkkB...',
            '..ttkkkkbBB.',
            '..t.tkkbkkbB',
            '....kkkkbkkb',
            '....kkkkkbkk.',
            '.....lkkk.kkk',
            '......l.l..kkk',
            '............k.'],
}
# pose: the first pose of each act
ACTS = [(5, 'ruffle'), (8, 'stand'), (13, 'hop'), (14, 'stand'), (20, 'tilt'), (25, 'stand')]
BIRD = {'k': '#1A1838', 'b': '#3C4C94', 'B': '#8CA4E0', 'n': '#2C2C48', 'N': '#6C7498', 't': '#2A2A58',
        'g': '#A8B8E8', 'l': '#2C2438'}
PERCH = {True: (45, 58), False: (46, 61)}         # its left column and its feet's row


def raven(im, art, p):
    x, foot = PERCH[art]
    act = 'stand'
    for a, name in ACTS:
        if p >= a:
            act = name
    rows = RAVEN[act]
    foot -= 2 if act == 'hop' else 0
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            yy, xx = foot - len(rows) + 1 + j, x + i
            if ch in BIRD and 0 <= xx < N and 0 <= yy < N:
                im[yy, xx] = arr(BIRD[ch])


_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        L = scene(art)
        L['ph'] = glints(art, L)
        rim(L, art)
        L['sky'] = sky
        _STILL[art] = L
    return _STILL[art]


def frame_at(p, art):
    L = still(art)
    dark = np.where(L['mat'] == RIVER, 1.5, 3.2) * cloud_shade(L, p)
    s = L['step'] - dark * np.clip(L['step'] / 5, 0.3, 1) + np.where(L['rim'], 0, 2.0 * glint_light(L['ph'], p))
    im = np.where(L['on'][..., None], colours(L['mat'], s), L['sky'])
    raft(im, art, p, L['rim'])
    raven(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'bend')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'day': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
