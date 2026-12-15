"""st-augustine-fort: St. Augustine, a design of the Florida series.

The picture. Dawn at the old Spanish fort on the bay at St. Augustine, a public national monument built of coquina,
a pale stone of pressed seashells. We look from just above the water. One great pointed bastion comes toward us: two
sloping walls meeting at a sharp corner, a rounded string course (the cordon) running round them below a thick
parapet with a few gun openings, and a small round sentry turret with a low dome on the point. The first sun, low on
the left, lies cream and soft gold on the upper part of the left wall and fades to mauve at its foot; the right wall
is in lilac-grey shade. The stone is stained softly and unevenly, with no courses and no bricks. Beyond the shaded
wall the curtain wall runs back to the next bastion. A grassy bank and a low sea wall lie along the fort's foot, with
a few cabbage palms. The sky is deep blue overhead, then periwinkle, rose and soft gold above a far low shore. The
calm bay mirrors it all, the bastion's reflection reaching toward us. On the left two old posts stand in the near
water with a brown pelican on each. No flags, no people, no cannon, no signs and no lettering.

Something alive. The mirror ripples, in pairs of rows; a broad soft warmth crosses the sunlit stone; a small sailboat
drifts along the far water on the left and passes behind the fort; the palms and the grass stir; the pelicans turn
their bills, and some fly.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: a pelican on each post, the boat by the palm. Two more
pelicans glide in from the left in a loose line, low over the bay, and pass before the bastion. The one on the second
post opens its wings and follows them out to the right. A last one comes in over the first post and settles where it
stood, and the bay is quiet again until the loop closes. The pelicans are hand-drawn sprites at whole pixels, never
turned; they keep low over the water, the bank's edge at most, and never cross the fort's walls.

How it is drawn. The fort is a small model in metres seen from 2 m above the bay: every wall is a plane that leans
back as it rises (`wall_hit` gives the distance, the place along the wall and the height at each point of the panel),
a bastion is two such walls, each cut off by the other, and four by four points a pixel settle the edges. The turret
is a hand-drawn sprite set on the model's corner. The water mirrors each column at its own water's edge, shortened to
about a half, with the stone a little deeper and rosier, or cream over blue would turn grey.

The face. The clock and the date, in the series' pair (TEXT), sit on the still deep blue sky, no box. The fort stands
farther off and lower, its turret's top at row 29, so that nothing but sky lies above it; only a palm rises higher, in
the right-hand column. The art version brings the bastion close, its corner over most of the panel's height.

Ramps: fl_palm and fl_bark from the series (manatee_spring.py), and this design's own: fl_coquina_sun and
fl_coquina_shade (the stone in the sun and in the shade), fl_coquina_dawn (the sky), fl_coquina_bay (the water),
fl_coquina_grass and fl_coquina_pelican.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, hexc, rgb, smoothstep  # noqa: E402

SLUG = 'st-augustine-fort'
FRAMES, SPEED = 48, 200
META = {"title": "St. Augustine", "category": "creative",
        "description": "First light on the pale coquina walls of the old Spanish fort at St. Augustine, mirrored in "
                       "the calm bay, with pelicans on the posts. #florida #staugustine #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

# ---- the Florida series' shared ramps this picture uses (from manatee_spring.py)

pk.register_ramps({
    # cabbage palm and saw palmetto: a dark shaded green to a silvery lit green
    'fl_palm': pk.make_ramp(['#0A1A14', '#132E20', '#1E462C', '#2E623A', '#467E48', '#66A05C', '#98C47E']),
    # cypress bark and driftwood: dark wet brown, grey-brown, a silvered pale grey
    'fl_bark': pk.make_ramp(['#1E1612', '#3A2C24', '#5C4A3C', '#7E6A58', '#A08C78', '#C2B2A0', '#E0D6C8']),
})

# ---- this picture's materials

pk.register_ramps({
    # coquina in the first sun: lilac-grey, warm grey, shell-cream, a pale gold where the light lies fullest
    'fl_coquina_sun': pk.make_ramp(['#5E5476', '#87728A', '#AC9090', '#CBAC94', '#E2C6A0', '#F4DCB2', '#FFF0D0']),
    # coquina in the shade: slate-violet, lilac-grey, a cool pale grey lit by the sky
    'fl_coquina_shade': pk.make_ramp(['#2E2C54', '#403E68', '#54527C', '#6C6A92', '#8886A8',
                                      '#A8A4BC']),
    # the dawn sky: deep blue overhead, clear blue, periwinkle, pale rose, soft gold, cream
    'fl_coquina_dawn': pk.make_ramp(['#0E2876', '#173E94', '#2858AE', '#5E7CC4', '#9486BE', '#D294AE', '#F2AE92',
                                     '#FFD09A']),
    # the calm bay: deep aqua-blue near us to a pale rose-gold under the low sky
    'fl_coquina_bay': pk.make_ramp(['#0A2C66', '#104684', '#1C649E', '#3C86B2', '#7098BE', '#B49ABA', '#E8AEA2']),
    # the bank's grass: blue-green shade to a sunlit yellow-green
    'fl_coquina_grass': pk.make_ramp(['#16383A', '#22543E', '#3A7444', '#689650', '#A0B862', '#D6D488']),
    # brown pelicans: dark slate-brown wings to a grey-brown back
    'fl_coquina_pelican': pk.make_ramp(['#1E1A2C', '#352E40', '#544A56', '#7C6E70', '#A89890']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop

YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


def sstep(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * np.asarray(t)[..., None]


def ramp_img(name, steps):
    """A ramp sampled at an array of fractional steps."""
    r = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(steps, 0, len(r) - 1.0001)
    i = np.floor(s).astype(int)
    return lerp(r[i], r[i + 1], s - i)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def sprite(im, x0, y0, rows, key):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in key:
                put(im, x0 + i, y0 + j, key[ch])


# ---- the view: an eye just above the water. H: the horizon's row; cx: the column straight ahead; f: pixels to one
# unit at one unit's distance. A point (X right, Y ahead, Z up) in metres lands at cx + f X / Y, H - f (Z - EYE) / Y.

EYE = 2.0
VIEW = {True: dict(H=40.0, cx=33.5, f=74.0, sal=(1.9, 23.0), left=(-11.6, 15.0), right=(10.5, 19.0), top=10.2,
                   shore=47, turret=(7, 10), posts=((6, 57), (19, 59))),
        False: dict(H=47.0, cx=31.0, f=68.0, sal=(5.6, 37.0), left=(-21.0, 21.0), right=(13.5, 24.0), top=10.0,
                    shore=51, turret=(5, 6), posts=((5, 59), (17, 61)))}
BATTER = 0.16                         # how far the walls lean back for each metre they rise
CORDON = 2.3                          # the cordon, the rounded string course, runs this far below the wall's top


def shore_row(art, x):
    """The first row of water under the sea wall at column x: level before the bastion, running up to the horizon on
    the left, where the bank turns away from us."""
    V = VIEW[art]
    x = np.asarray(x, float)
    tip = 6.0 if art else 5.0
    return V['H'] + 0.6 + (V['shore'] - V['H'] - 0.6) * sstep((x - tip) / 17.0) ** 0.8


# ---- the sky


def sky_stops(art):
    if art:
        return [(0, ramp('fl_coquina_dawn', 0.4)), (9, ramp('fl_coquina_dawn', 1.8)),
                (18, ramp('fl_coquina_dawn', 3.5)), (26, ramp('fl_coquina_dawn', 5.4)),
                (33, ramp('fl_coquina_dawn', 7.6)), (40, ramp('fl_coquina_dawn', 9.4)),
                (63, ramp('fl_coquina_dawn', 9.4))]
    return [(0, ramp('fl_coquina_dawn', 0.5)), (12, ramp('fl_coquina_dawn', 1.5)), (25, ramp('fl_coquina_dawn', 2.65)),
            (31, ramp('fl_coquina_dawn', 4.4)), (37, ramp('fl_coquina_dawn', 6.2)), (43, ramp('fl_coquina_dawn', 8.0)),
            (48, ramp('fl_coquina_dawn', 9.4)), (63, ramp('fl_coquina_dawn', 9.4))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# level drifts of thin dawn cloud, lit from below: (middle column, row, half length, tone of the lower edge)
CLOUDS = {True: ((5, 21, 12, 7.2), (14, 30, 10, 9.0), (57, 23, 9, 6.8)),
          False: ((4, 33, 12, 6.8), (24, 31, 8, 6.2), (61, 35, 8, 7.6))}


def clouds(im, art):
    for cx, cy, half, tone in CLOUDS[art]:
        for x in range(cx - half, cx + half + 1):
            u = abs(x - cx) / half
            h = 1.9 * (1 - u * u) * (0.5 + 0.9 * float(vn(x, cy, 3.5, 11)))
            for j in range(3):
                a = min(1.0, max(0.0, h - j + 0.3))
                put(im, x, cy - j, ramp('fl_coquina_dawn', tone - 0.9 * j), 0.75 * a)


# ---- the fort: upright geometry in metres, every wall a sloping plane


def wall_hit(art, A, D, SX, SY):
    """Where the eye's ray through each screen point (SX, SY) meets the sloping wall that runs from A along D (metres,
    the wall's top line): (distance, along the wall 0..1, height)."""
    V = VIEW[art]
    s, t = (SX - V['cx']) / V['f'], (SY - V['H']) / V['f']
    ln = math.hypot(*D)
    nx, ny = D[1] / ln, -D[0] / ln
    if nx * A[0] + ny * A[1] > 0:      # the outward side faces the eye
        nx, ny = -nx, -ny
    # X = Ax + u Dx + nx b (top - Z) = s Y;  Y = Ay + u Dy + ny b (top - Z);  Z = EYE - t Y
    c = BATTER * (V['top'] - EYE)
    # top - Z = top - EYE + t Y, so Y (1 - ny b t) = Ay + u Dy + ny c and s Y = Ax + u Dx + nx c + nx b t Y
    k1, k2 = 1 - ny * BATTER * t, s - nx * BATTER * t
    det = D[0] * k1 - D[1] * k2
    det = np.where(np.abs(det) < 1e-9, 1e-9, det)
    ax, ay = A[0] + nx * c, A[1] + ny * c
    u = (ay * k2 - ax * k1) / det
    Y = (ay + u * D[1]) / k1
    return Y, u, EYE - t * Y


def stone(u, z, length, seed, art):
    """The coquina's tone, uneven and soft: broad stains, streaks of rain below the cordon, no courses."""
    top = VIEW[art]['top']
    m = u * length
    broad = vn(m, z, 4.2, seed) - 0.5
    fine = vn(m, z * 0.8, 1.5, seed + 1) - 0.5
    streak = vn(m, z * 0.22, 1.1, seed + 2)
    run = np.clip((top - CORDON - z) / 1.2, 0, 1) * np.clip((z - 2.0) / 5.0, 0, 1)
    return 3.4 * broad + 2.0 * fine - 1.0 * np.clip(streak - 0.58, 0, 1) * 2.2 * run


SS = 4
_FORT = {}


def fort(art):
    """The fort from its model: the great bastion, and beyond it on the right the curtain wall and the next bastion.
    Returns (colour step, which wall: 1 sunlit, 2 shaded, coverage), each N x N, with the sun side and the shade side
    kept apart so that their light can move."""
    if art in _FORT:
        return _FORT[art]
    V = VIEW[art]
    o = (np.arange(N * SS) + 0.5) / SS
    SX, SY = np.meshgrid(o, o)
    S, L, R = V['sal'], V['left'], V['right']
    top = V['top']
    best = np.full(SX.shape, 1e9)
    step = np.zeros(SX.shape)
    kind = np.zeros(SX.shape, int)

    def lay(A, D, sun, seed, notches=(), clip=None):
        Y, u, z = wall_hit(art, A, D, SX, SY)
        ln = math.hypot(*D)
        ok = (Y > 1) & (u <= 1) & (z <= top) & (z >= 0.9) & (Y < best)
        if clip is not None:
            ok &= clip(Y, u, z)
        else:
            ok &= u >= 0
        for a, b in notches:
            ok &= ~((u > a) & (u < b) & (z > top - 1.35))
        low = sstep((top - 1.5 - z) / (top - 2.0))          # the first sun lies fullest on the upper wall
        st = (7.3 - 4.0 * low if sun else 4.5 - 1.0 * low) + stone(u, z, ln, seed, art) * (0.8 if sun else 0.6)
        zc = top - CORDON
        st = np.where(np.abs(z - zc) < 0.32, st + (1.5 if sun else 1.7), st)                 # the cordon, lit
        st = np.where((z < zc - 0.32) & (z > zc - 0.85), st - (2.2 if sun else 1.5), st)     # its shadow
        st = np.where(z > top - 0.32, st + 1.0, st)
        st = np.where(z < 2.6, st - 0.5 * (2.6 - z), st)                                   # damp at the foot
        best[ok], step[ok], kind[ok] = Y[ok], st[ok], 1 if sun else 2

    # the great bastion: two faces that meet at the salient, each cut off by the other's plane
    def behind(A, D):
        def test(Y, u, z):
            x = (SX - V['cx']) / V['f'] * Y
            ln = math.hypot(*D)
            nx, ny = D[1] / ln, -D[0] / ln
            if nx * A[0] + ny * A[1] > 0:
                nx, ny = -nx, -ny
            return nx * (x - A[0]) + ny * (Y - A[1]) - BATTER * (top - z) <= 1e-6
        return test
    if art:
        nl, nr = ((0.24, 0.30), (0.60, 0.67)), ((0.30, 0.38), (0.66, 0.76))
    else:
        nl, nr = ((0.22, 0.28), (0.56, 0.63)), ((0.32, 0.42), (0.68, 0.79))
    lay(S, L, True, 21, nl, behind(S, R))
    lay(S, R, False, 31, nr, behind(S, L))
    # beyond: the curtain wall, then the next bastion's sunlit face and its shaded one
    e = (S[0] + R[0], S[1] + R[1])
    c0 = (e[0] - 5.0, e[1] + 5.0)
    if art:
        b = (e[0] + 15.5, e[1] + 4.0)
    else:
        b = (e[0] + 17.0, e[1] + 6.0)
    lay(c0, (30.0, 16.0), False, 41)
    lay(b, (-9.0, 16.0), True, 51, (), behind(b, (14.0, 14.0)))
    lay(b, (14.0, 14.0), False, 61, (), behind(b, (-9.0, 16.0)))
    cells = lambda a: a.reshape(N, SS, N, SS).transpose(0, 2, 1, 3).reshape(N, N, SS * SS)  # noqa: E731
    k, st = cells(kind), cells(step)
    cov = (k > 0).mean(axis=2)
    sun = (k == 1).sum(axis=2) >= (k == 2).sum(axis=2)
    which = np.where(cov > 0, np.where(sun, 1, 2), 0)
    pick = k == which[..., None]
    tone = np.where(cov > 0, (st * pick).sum(axis=2) / np.maximum(pick.sum(axis=2), 1), 0)
    cov = np.where(cov > 0.8, 1.0, np.where(cov < 0.2, 0.0, np.round(cov * 2) / 2))      # one soft step on slopes
    _FORT[art] = (tone, which, cov, b)
    return _FORT[art]


def project(art, X, Y, Z):
    V = VIEW[art]
    return V['cx'] + V['f'] * X / Y, V['H'] - V['f'] * (Z - EYE) / Y


# the sentry turret on the salient: a round drum on a tapering corbel, a level cornice, a low dome and one narrow loop
TURRET = {
    7: ["..dde..",
        ".dddee.",
        "CCcceee",
        ".aabgh.",
        ".akbgh.",
        ".akbgh.",
        ".akbgh.",
        ".aabgh.",
        ".CCcee.",
        "..abg.."],
    5: [".dde.",              # the face's: a stout drum with no overhang, which at this size made a cross
        "CCcee",
        "aabgh",
        "aabgh",
        "aabgh"],
    3: ["dde",
        "abh",
        "abh"]}
TURRET_KEY = {'a': ('fl_coquina_sun', 8.4), 'b': ('fl_coquina_sun', 5.4), 'g': ('fl_coquina_shade', 5.6),
              'h': ('fl_coquina_shade', 3.6), 'C': ('fl_coquina_sun', 9.6), 'c': ('fl_coquina_sun', 6.8),
              'd': ('fl_coquina_sun', 7.4), 'e': ('fl_coquina_shade', 8.0), 'k': ('fl_coquina_sun', 1.6)}


def turret(im, art, w, sx, sy, dim=0.0):
    rows = TURRET[w]
    key = {c: ramp(n, s - dim) for c, (n, s) in TURRET_KEY.items()}
    x0 = int(round(sx - w / 2))
    sprite(im, x0, int(round(sy)) - len(rows) + (2 if w >= 5 else 0), rows, key)


# ---- the light on the stone: one broad soft warmth that crosses the sunlit face once a loop


def creep(p):
    u = (XX + 0.35 * YY) / 70.0
    d = (u - p / BEATS + 0.25) % 1.0
    return 0.5 + 0.5 * np.cos(2 * math.pi * d)


def draw_fort(im, art, p, mirror=0.0):
    tone, which, cov, b = fort(art)
    g = creep(p)
    sun = ramp_img('fl_coquina_sun', tone + 1.1 * (g - 0.4) - mirror)
    shade = ramp_img('fl_coquina_shade', tone + 0.5 * (g - 0.5) - 0.4 * mirror)
    im[:] = lerp(im, np.where((which == 1)[..., None], sun, shade), cov)
    V = VIEW[art]
    sx, sy = project(art, *b, V['top'])
    turret(im, art, 3, sx, sy, 0.8)
    sx, sy = project(art, *V['sal'], V['top'])
    turret(im, art, V['turret'][0], sx, sy)


# ---- palms: full rounded crowns of arching fronds on trunks two pixels wide or more
# (foot column, foot row, crown column, crown row, frond length, phase)

PALMS = {True: ((9, 43, 8, 25, 7.0, 0.0), (61, 47, 60, 33, 5.0, 0.6)),
         False: ((8, 48, 7, 34, 6.0, 0.0), (62, 51, 61, 18, 5.4, 0.6))}
FRONDS = ((-2.9, 1.00), (-0.25, 1.00), (-2.45, 1.0), (-0.75, 1.0), (-1.95, 0.85), (-1.2, 0.85), (-3.3, 0.85),
          (0.2, 0.85), (-1.57, 0.7), (-3.75, 0.75), (0.6, 0.75), (-4.1, 0.6), (0.95, 0.6))


def palm(im, P, p, trunk=True):
    """One palm. In the water's mirror the left one leaves its trunk out: a bird passing low over it made a cross."""
    fx, fy, cx, cy, r, ph = P
    for y in range(cy, fy + 1 if trunk else cy):
        t = (y - cy) / (fy - cy)
        x = cx + (fx - cx) * t ** 1.5
        x0 = int(round(x - 0.5))
        put(im, x0, y, ramp('fl_bark', 6.4 + 0.8 * (y % 3 == 0)))
        put(im, x0 + 1, y, ramp('fl_bark', 2.8))
    sway = math.sin(2 * math.pi * (p / 16.0 + ph))
    for y in range(int(cy - 0.35 * r), int(cy + 0.45 * r) + 1):        # the crown's dark heart
        for x in range(int(cx - 0.6 * r), int(cx + 0.6 * r) + 2):
            if ((x - cx) / (0.6 * r)) ** 2 + ((y - cy) / (0.42 * r)) ** 2 < 1:
                put(im, x, y, ramp('fl_palm', 1.4))
    for n, (a, ln) in enumerate(FRONDS):
        L = r * ln
        last = None
        for q in range(int(L * 3) + 1):
            t = q / (L * 3)
            x = cx + 0.5 + math.cos(a) * L * t + 0.8 * sway * t * t
            y = cy + math.sin(a) * L * 0.8 * t + 0.62 * L * t * t * (0.55 + 0.45 * abs(math.cos(a)))
            q2 = (int(math.floor(x)), int(round(y)))
            if q2 == last:
                continue
            last = q2
            lit = 5.6 - 2.2 * (math.cos(a) > 0) + 1.2 * (math.sin(a) < -0.6) - 1.6 * (a < -3.1 or a > 0)
            put(im, q2[0], q2[1], ramp('fl_palm', lit))
            if 0.2 < t < 0.92 and (q2[0] + n) % 3:         # leaflets hang from the lower side, in clumps
                put(im, q2[0], q2[1] + 1, ramp('fl_palm', lit - 2.4))


# ---- the far side of the bay, the bank and the low sea wall


def far_shore(im, art):
    H = int(VIEW[art]['H'])
    for x in range(0, 30):
        h = 1.2 + 1.3 * float(vn(x, 0, 5.0, 17))
        for j in range(3):
            put(im, x, H - 1 - j, '#7C82A8' if j else '#6A769C', min(1.0, max(0.0, h - j)))


def bank(im, art, p):
    """The grassy bank and the sea wall, drawn over the fort's foot."""
    V = VIEW[art]
    wall = 2.0
    for x in range(N):
        s = float(shore_row(art, x))
        near = min(1.0, max(0.0, (s - V['H'] - 0.6) / (V['shore'] - V['H'] - 0.6)))
        if near <= 0.02:
            continue
        g_top = s - (1.0 + (4.0 if art else 3.2) * near) - 0.7 * float(vn(x, 0, 5.0, 19)) * near
        w_top = s - wall * near
        breeze = 0.8 * math.cos(2 * math.pi * (x / 44.0 - p / BEATS))
        sun_side = 1 - sstep((x - V['cx'] - 10) / 14.0)
        for y in range(int(g_top) - 1, int(round(s))):
            if y >= round(w_top):
                st = 6.2 * sun_side + 4.4 * (1 - sun_side) + 1.2 * (y < round(w_top) + 1)
                st += 1.2 * (float(vn(x, y, 3, 23)) - 0.5)
                c = ramp('fl_coquina_sun', st - 1.2)
            else:
                st = 3.0 + 3.6 * float(sun_side) + 2.0 * (float(vn(x, y * 2.0, 2.6, 25)) - 0.5) + breeze
                c = ramp('fl_coquina_grass', st - 1.0 * (y > g_top + 2))
            put(im, x, y, c, min(1.0, y + 1 - g_top))


# ---- the sailboat: cream sails on a low hull, no yards


SAIL = ["..W...",
        "..WW..",
        ".wWW..",
        ".wWWW.",
        "wwWWW.",
        "wwWWWW",
        ".hhhh."]
SAIL_KEY = {'W': '#FFF6E0', 'w': '#A98AB6', 'h': '#2E2A50'}


def draw_boat(im, art, p):
    x = -6 + (p + 7) % BEATS
    y = int(VIEW[art]['H'])
    sprite(im, x, y - len(SAIL) + 1, SAIL, SAIL_KEY)


# ---- the water


def water_base(art):
    V = VIEW[art]
    v = (YY - V['H']) / (63 - V['H'])
    left = 1 - sstep(XX / 40.0)
    st = 9.4 - 9.2 * np.clip(v, 0, 1) ** 0.62 + 1.0 * left * (1 - np.clip(v, 0, 1))
    return ramp_img('fl_coquina_bay', st)


MIRROR = np.array([1.04, 0.86, 0.90])        # a little rose, so that cream over blue turns mauve and never grey
RATIO = {True: 1.9, False: 2.1}


def water(im, up, art, p):
    """The calm bay: each column mirrored at its own water's edge and shortened, rows slid in pairs by a slow
    ripple, the mirror giving way to the water's own blue toward us."""
    V = VIEW[art]
    H = int(V['H'])
    base = water_base(art)
    edge = np.round(shore_row(art, np.arange(N))).astype(int)
    r = RATIO[art]
    for y in range(H + 1, N):
        pair = (y - H) // 2
        amp = 0.4 + 1.5 * (y - H) / (63 - H)
        dx = int(round(amp * math.sin(2 * math.pi * (p / 16.0 + pair * 0.31)) + 0.9 * amp * math.sin(pair * 2.4)))
        for x in range(N):
            if y < edge[x]:
                continue
            xs = min(N - 1, max(0, x + dx))
            e = edge[xs] if edge[xs] > H + 1 else H + 1
            j = max(0, y - e)
            a = e - 1 - j * r
            lo, hi = int(max(0, math.floor(a - r))), int(max(0, math.floor(a)))
            c = (up[lo:hi + 1, xs].mean(axis=0) if hi >= lo else up[0, xs]) * MIRROR
            fade = 0.84 - 0.34 * (y - H) / (63 - H)
            im[y, x] = base[y, x] + (c - base[y, x]) * fade
            if y == edge[x] and edge[x] > H + 2:
                im[y, x] += (arr('#FFE9D0') - im[y, x]) * 0.35
    # long soft ripples: each brightens once a loop
    for n, (rx, ry, ln, ph) in enumerate(RIPPLES[art]):
        a = 0.34 * smoothstep(0.5 + 0.5 * math.cos(2 * math.pi * (p / BEATS - ph)))
        for i in range(ln):
            put(im, rx + i, ry, '#CFE0EA', a * min(1.0, (min(i, ln - 1 - i) + 1) / 3.0))


RIPPLES = {True: ((24, 51, 13, 0.1), (42, 54, 15, 0.5), (27, 58, 16, 0.75), (47, 61, 14, 0.25), (1, 47, 9, 0.6)),
           False: ((27, 56, 12, 0.1), (44, 58, 14, 0.5), (28, 61, 15, 0.75), (2, 52, 8, 0.6))}


# ---- the posts and the pelicans


def post(im, x, top):
    for y in range(top, N):
        put(im, x, y, ramp('fl_bark', 5.6 if y > top else 8.0))
        put(im, x + 1, y, ramp('fl_bark', 3.2 if y > top else 6.4))
        put(im, x + 2, y, ramp('fl_bark', 1.2 if y > top else 4.0))


PEL = {'H': '#FBEBD0', 'Y': '#EED9A0', 'K': '#B89C84', 'k': '#6A5660', 'N': ramp('fl_coquina_pelican', 2.4),
       'W': ramp('fl_coquina_pelican', 7.4), 'B': ramp('fl_coquina_pelican', 4.8), 'b': ramp('fl_coquina_pelican', 2.8),
       'P': ramp('fl_coquina_pelican', 0.6)}
# perched, in profile: a long low body, a short neck, a pale head and the long bill forward. The foot is the last row.
PERCH = ["....YH.....",
         "....HHKKKKK",
         "....NHkkk..",
         ".WBBBN.....",
         "PBBBBb.....",
         "PPbbb......",
         "...kk......"]
LOOK = ["....YH.....",              # the bill laid down along the breast
        "....HHK....",
        "....NHkKK..",
        ".WBBBN.kK..",
        "PBBBBb..k..",
        "PPbbb......",
        "...kk......"]
OPEN = ["P........P.",               # wings up, ready to go, or settling
        "Pb..YH..bP.",
        ".bN.HHKKKKK",
        "..NNNHkkk..",
        "..BBBb.....",
        ".PbbB......",
        "...kk......"]
GLIDE = ["....HKKK.",
         ".bNBBBNb.",
         "P..bbb..P"]
UP = ["Pb.....bP",
      ".bNHKKNb.",
      "...BBB...",
      "...bb...."]
DOWN = ["....HKKK.",
        "..NBBBN..",
        ".Pb...bP."]


def draw_birds(im, art, p):
    V = VIEW[art]
    (ax, at), (bx, bt) = V['posts']
    for x, t in V['posts']:
        post(im, x, t)
    sprite(im, ax - 3, at - 7, LOOK if 12 <= p < 20 else PERCH, PEL)
    lane = V['shore'] + (2 if art else 0)

    def fly(x, y, q):
        if p < 18 and x < bx - 4:                      # in over the first post, then down to the lane
            y -= (4.5 if art else 2.5) * (1 - smoothstep((x - 6) / 28.0))
        spr = {0: UP, 1: DOWN}.get(q, GLIDE)
        sprite(im, int(x), int(round(y)) - (1 if spr is UP else 0), spr, PEL)
    # two come by in a loose line
    for start, dy, flap in ((2, 0, 10), (6, 0, 12)):
        q = p - start
        if 0 <= q and -9 + 4 * q < N:
            fly(-9 + 4 * q, lane + dy, q - flap)
    # the one on the second post lets them pass, then follows
    if p < 16 or p >= 27:
        sprite(im, bx - 3, bt - 7, LOOK if p < 5 or p >= 29 else PERCH, PEL)
    elif p in (16, 26):
        sprite(im, bx - 3, bt - 7, OPEN, PEL)
    else:
        q = p - 17
        fly(bx + 1 + 4 * q, max(lane, bt - 8 - q), {0: 1, 1: 0, 2: 1}.get(q, 9))
    # and a last one comes in over the first post and settles there
    if 21 <= p < 26:
        dx = (-19, -14, -9, -5, -2)[p - 21]
        dy = ((-15, -14, -12, -11, -9) if art else (-12, -12, -12, -11, -9))[p - 21]
        fly(bx + dx, bt + dy, 9 if p < 25 else 0)


# ---- a whole frame

_STILL = {}


def backdrop(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y] = arr(sky_colour(art, y))
        clouds(im, art)
        far_shore(im, art)
        _STILL[art] = im
    return _STILL[art].copy()


def frame_at(p, art):
    im = backdrop(art)
    draw_boat(im, art, p)
    up = im.copy()                    # what the water mirrors: the same scene, its stone a little deeper
    palm(im, PALMS[art][0], p)
    palm(up, PALMS[art][0], p, trunk=False)
    for layer, mirror in ((im, 0.0), (up, 1.5)):
        draw_fort(layer, art, p, mirror)
        palm(layer, PALMS[art][1], p)
        bank(layer, art, p)
    water(im, up, art, p)
    draw_birds(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'bay')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 48, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dawn': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
