"""grand-canyon-snow: Snow on the Rim, a design of the Arizona series.

The picture. Late morning on the Grand Canyon's south rim, the sky just cleared after a storm. In the near corner stands
the rim itself: a block of cream limestone under deep fresh snow, a drift before it, and a twisted juniper holding
snow on every bough, its shadow blue on the white. Beyond the edge the canyon drops away in four planes, each paler
and bluer than the one before it: the white rim; a flat-topped butte in strong red and cream, its nose in full sun
and its side in crimson shade; rose buttes across the gulf; and the violet-blue far rim, its top level under the sky.
Thin broken lengths of snow lie along the ledges. Blue air fills the depths.

Something alive. A California condor soars below us on the updraft, facing up the canyon: it slides left on banked
wings, levels them, comes round and slides back right, once a loop, its small soft shadow on the slope far beneath. We
see its back, so it is one black shape with a thin grey line along each wing, fingered tips, a short wedge of a tail
and a small orange head. It keeps to the open violet depths, which sunlit haze lightens a little under its path. A
cloud's shadow slides over the buttes from left to right; a scarf of mist in the side canyon behind the near butte
thins away and later gathers again; and a small clump of snow slips off the juniper's long bough and drops past the
rim.

The loop, 48 frames at 200 ms, is told in 32 poses on the shared three-frame beat (`beat`): of every three frames two
may change and the third holds. Frame 0: the condor below the sunlit butte, the mist lying, no cloud.

How it is drawn. The canyon is a small landscape seen in perspective (`land`, `cast`): each butte is a flat summit
whose sides go down one stair of cliffs and slopes shared by the whole canyon (`BEDS`), so the same beds run through
every butte at the same height, and smooth noise pushes the walls out and in to make promontories and alcoves. The sun
stands behind us to the left, and rock it cannot reach is in shadow. `canyon` takes one crisp tone a pixel, the
commonest of sixteen samples; `canyon_colour` lays the distance and the blue air over it. Everything near is drawn in
screen space: the rim (`rim`), the juniper (`limb`, `bough`) and the condor, two fixed sprites for each version moved
by whole pixels and mirrored for the other way. The cloud's shadow is laid on the canyon's own ground, so it bends
down the walls.

The face. The clock and the date sit on still deep-blue sky; the far rim's top is at row 29, the juniper's crown keeps
to columns 0-9, and everything that moves stays below row 28. The art version raises the far rim to row 17 and brings
the juniper and the butte up with it.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'grand-canyon-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Snow on the Rim", "category": "nature",
        "description": "Fresh snow lies on the Grand Canyon's south rim above clear red buttes, while a California "
                       "condor rides the updraft. #arizona #grandcanyon #pixelart"}
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    'az_sky': pk.make_ramp(['#0A2060', '#103480', '#1846A0', '#2A60BC', '#5A90D8', '#9CB8E4', '#DCCCDC', '#FADCC0',
                            '#FFECC4']),
    # the canyon's red beds: violet in shade, crimson, strong orange-red, apricot
    'az_canyon_red': pk.make_ramp(['#34184A', '#5A2256', '#8A2E50', '#BC4242', '#E2603C', '#F48A50', '#FFBE84']),
    # its pale limestone and sandstone: violet-rose in shade, buff, cream
    'az_canyon_cream': pk.make_ramp(['#54386E', '#7E5484', '#AE7C88', '#D8A684', '#F2CC98', '#FFE6BC', '#FFF4DC']),
    # the long skirts of fallen rock
    'az_canyon_skirt': pk.make_ramp(['#3A2254', '#5E305E', '#8C4660', '#B8625A', '#D6805C', '#ECA270', '#FFCA98']),
    # snow: blue in shade, periwinkle, a breath of rose, warm white
    'az_canyon_snow': pk.make_ramp(['#2C4698', '#4A68BC', '#7492D8', '#A2B8EA', '#CED8F4', '#F2ECF0', '#FFF8E8']),
    # the canyon's deep floor, in blue air: indigo, violet, mauve
    'az_canyon_gulf': pk.make_ramp(['#2C2464', '#3C3480', '#544698', '#7258A4', '#946CA8', '#B887A8']),
    # juniper: blue-green shade, deep green, a sunlit olive
    'az_canyon_juniper': pk.make_ramp(['#0C2238', '#123A44', '#1E5448', '#3C7448', '#74984A', '#B4C06A']),
    # its twisted grey-brown wood
    'az_canyon_wood': pk.make_ramp(['#24162E', '#442A3C', '#6E4844', '#9E7052', '#CEA070', '#F4D4A0']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def table(name):
    return np.array([arr(ramp(name, i / 20)) for i in range(201)])


def beat(k):
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1


def sky_stops(art):
    if art:
        return [(0, ramp('az_sky', 0.8)), (6, ramp('az_sky', 1.6)), (11, ramp('az_sky', 2.9)),
                (14, ramp('az_sky', 4.4)),
                (17, ramp('az_sky', 6.4)), (63, ramp('az_sky', 6.6))]
    return [(0, ramp('az_sky', 1.2)), (10, ramp('az_sky', 1.8)), (19, ramp('az_sky', 2.5)), (25, ramp('az_sky', 3.2)),
            (28, ramp('az_sky', 5.4)), (30, ramp('az_sky', 6.4)), (63, ramp('az_sky', 6.6))]


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the canyon's rock: (elevation of the bed's foot, material, 'cliff' or 'slope'), from the rim down
CREAM, RED, SKIRT, SNOW, GULF = range(5)
MATS = ['az_canyon_cream', 'az_canyon_red', 'az_canyon_skirt', 'az_canyon_snow', 'az_canyon_gulf']
BEDS = [(-1.0, CREAM, 'cliff'), (-1.7, SKIRT, 'slope'), (-3.1, CREAM, 'cliff'), (-4.3, SKIRT, 'slope'),
        (-5.2, RED, 'cliff'), (-5.8, SKIRT, 'slope'), (-6.5, RED, 'cliff'), (-7.2, SKIRT, 'slope'),
        (-9.6, RED, 'cliff'), (-11.6, SKIRT, 'slope'), (-12.2, RED, 'cliff'), (-14.0, SKIRT, 'slope')]


def _profile():
    """Points (distance out, elevation) down the canyon's stair of cliffs and slopes."""
    pts, d, z = [(0.0, 0.0)], 0.0, 0.0
    for foot, _, kind in BEDS:
        if kind == 'cliff':
            d += 0.30                                  # a ledge at the cliff's top
            pts.append((d, z - 0.04))
            d += 0.10 * (z - foot)
        else:
            d += 1.25 * (z - foot)
        z = foot
        pts.append((d, z))
    return np.array(pts).T


PD, PZ = _profile()


def prof(d):
    return np.interp(d, PD, PZ)


def out_to(z):
    return float(np.interp(-z, -PZ, PD))


# buttes: (X, Y, half-length, half-depth, turn, summit, which plane, seed)
BUTTES = [
    (12.4, 30.0, 5.0, 0.5, 0.35, -1.7, 1, 3),
    (4.6, 26.0, 1.6, 0.3, 0.5, -4.3, 1, 5),
    (-3.5, 46.0, 2.2, 1.2, -0.2, -1.7, 2, 7),
    (-13.5, 40.0, 2.0, 1.2, 0.2, -4.3, 2, 8),
    (23.0, 50.0, 3.0, 1.2, 0.1, -4.3, 2, 11),
]
RIM_Y = 92.0


def land(X, Y):
    """(height, plane) of the canyon at world places X (right), Y (away)."""
    # the floor: low broken hills between side canyons, and the river's gorge winding through them
    hills = 1 - 2 * np.abs(vn(X, Y, 7.0, 40) - 0.5)
    gorge = np.abs(Y - 33 - 3.0 * np.sin(X / 4.0) + 0.35 * X)
    best = -13.6 + 4.2 * (1 - hills) * np.clip((Y - 18) / 10, 0, 1) - 0.9 * vn(X, Y, 1.6, 41)
    best = best - 2.2 * np.clip(1.4 - gorge, 0, 1)
    plane = np.full(np.shape(X), 2)
    plane = np.where(Y < 34, 1, plane)
    w = 4.6 * (vn(X, Y, 3.0, 30.1) - 0.5) + 1.5 * (vn(X, Y, 1.2, 31.1) - 0.5)
    for bx, by, a, b, turn, top, pl, sd in BUTTES:
        dx, dy = X - bx, Y - by
        u, v = dx * math.cos(turn) + dy * math.sin(turn), -dx * math.sin(turn) + dy * math.cos(turn)
        q = np.hypot(np.maximum(np.abs(u) - a, 0), np.maximum(np.abs(v) - b, 0))
        d = np.maximum(q + w * (0.35 + 0.65 * np.clip(q / 3, 0, 1)), 0)
        h = prof(out_to(top) + d) + 0.0
        m = h > best
        best, plane = np.where(m, h, best), np.where(m, pl, plane)
    d = RIM_Y + 14 * (vn(X, 0, 13.0, 31) - 0.5) + 5 * (vn(X, Y, 4.5, 32) - 0.5) - Y
    h = prof(np.maximum(d, 0) * 0.8)
    m = h > best
    return np.where(m, h, best), np.where(m, 3, plane)


VIEW = {True: dict(row=16.6, f=64.0, cx=31.0, cam=0.6), False: dict(row=28.8, f=58.0, cx=31.0, cam=0.6)}
SUN = np.array([-0.74, -0.36, 0.57])
SS = 4


def cast(art):
    """Look at the canyon from the rim: per sub-pixel the place seen, its plane and its light."""
    V = VIEW[art]
    c = (np.arange(N * SS) + 0.5) / SS
    px, py = np.meshgrid(c, c)
    rx, rz = (px - V['cx']) / V['f'], -(py - V['row']) / V['f']
    hitY = np.full(px.shape, np.nan)
    live = np.ones(px.shape, bool)
    y = 13.0
    while y < 118 and live.any():
        i = np.nonzero(live)
        X, z = rx[i] * y, V['cam'] + rz[i] * y
        h, _ = land(X, np.full(X.shape, y))
        under = z <= h
        j = (i[0][under], i[1][under])
        hitY[j] = y
        live[j] = False
        y += 0.035 + 0.0012 * y
    X, Y = rx * hitY, hitY
    ok = ~np.isnan(hitY)
    X, Y = np.where(ok, X, 0), np.where(ok, Y, 50)
    Z = V['cam'] + rz * Y
    h, plane = land(X, Y)
    e = 0.12 + 0.004 * Y
    gx = (land(X + e, Y)[0] - land(X - e, Y)[0]) / (2 * e)
    gy = (land(X, Y + e)[0] - land(X, Y - e)[0]) / (2 * e)
    n = np.stack([-gx, -gy, np.ones_like(gx)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    lit = n @ SUN
    shadow = np.zeros(px.shape, bool)
    for t in np.arange(0.4, 12, 0.3):
        hh, _ = land(X + SUN[0] * t, Y + SUN[1] * t)
        shadow |= hh > np.maximum(Z, h) + 0.12 + SUN[2] * t
    return dict(ok=ok, X=X, Y=Y, Z=np.minimum(Z, 0.2), plane=plane, lit=lit, shadow=shadow, steep=np.hypot(gx, gy))


HAZE = {1: ('#8C5C9C', 0.04), 2: ('#B894D4', 0.36), 3: ('#6A7CC8', 0.76)}


def canyon(art):
    """The canyon as a picture: (colour steps, material, haze plane, world place), one crisp tone a pixel."""
    G = cast(art)
    Z, X, Y = G['Z'], G['X'], G['Y']
    feet = np.array([b[0] for b in BEDS])
    zz = Z + 0.25 * (vn(X, Y, 2.5, 51) - 0.5)
    bed = np.clip(np.searchsorted(-feet, -zz), 0, len(BEDS) - 1)
    mat = np.array([b[1] for b in BEDS])[bed]
    cliff = np.array([b[2] == 'cliff' for b in BEDS])[bed]
    lit = np.where(G['shadow'], 0.0, np.clip(G['lit'], 0, 1))
    s = np.where(cliff, 2.9 + 6.0 * lit, 2.6 + 4.2 * lit)
    s += np.where(cliff, 0, 1.6 * (vn(X * 1.0, Y * 1.0, 0.9, 52) - 0.5))
    s += 0.9 * (_hash(bed, 3, 5) - 0.5)
    # snow lies at the foot of each slope, on the ledge over the next cliff, and on the summits, in broken lengths
    up = zz - feet[bed]
    ledge = ~cliff & (up < 0.10 + 0.010 * Y) & (zz > -7.4)
    ledge |= G['steep'] < 0.5
    broken = vn(X, Y * 0.7, 1.1 + 0.03 * Y, 61) > 0.46
    snow = ledge & broken & (Z > -10.5)
    mat = np.where(snow, SNOW, mat)
    s = np.where(snow, np.where(G['shadow'], 3.4, 6.4 + 3.0 * lit), s)
    step = np.full((N, N), 0.0)
    M, P = np.zeros((N, N), int), np.zeros((N, N), int)
    WX, WY, WZ = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    on = np.zeros((N, N), bool)
    for y in range(N):
        for x in range(N):
            b = (slice(y * SS, y * SS + SS), slice(x * SS, x * SS + SS))
            ok = G['ok'][b]
            if ok.mean() < 0.5:
                continue
            on[y, x] = True
            key = G['plane'][b] * 10 + mat[b]
            v, c = np.unique(key[ok], return_counts=True)
            k = v[np.argmax(c)]
            m = ok & (key == k)
            P[y, x], M[y, x] = k // 10, k % 10
            step[y, x] = np.median(s[b][m])
            WX[y, x], WY[y, x], WZ[y, x] = X[b][m].mean(), Y[b][m].mean(), Z[b][m].mean()
    thin_snow(M, P, step)
    return dict(on=on, step=step, mat=M, plane=P, X=WX, Y=WY, Z=WZ)


def thin_snow(M, P, step):
    """Keep the ledges' snow in thin lengths: at most two rows deep, no lone specks. What goes takes the rock
    beneath."""
    near = (M == SNOW) & (P == 1)
    cut = near.copy()
    cut[2:] &= near[1:-1] & near[:-2]
    cut[:2] = False
    for y in range(N):
        x = 0
        while x < N:
            e = x
            while e < N and near[y, e] and not cut[y, e]:
                e += 1
            if 0 < e - x < 3:
                cut[y, x:e] = True
            x = max(e, x + 1)
    for y in range(N - 2, -1, -1):
        for x in np.nonzero(cut[y])[0]:
            M[y, x], step[y, x] = (M[y + 1, x], step[y + 1, x]) if M[y + 1, x] != SNOW else (RED, 6.0)


TAB = np.stack([table(m) for m in MATS])
_STILL = {}


# sunlit haze over the depths under the condor, so that the black bird stands clear: (column, row, half-sizes)
GLOW = {True: (46, 53, 24, 11), False: (43, 58, 29, 10)}


def canyon_colour(C, art, shade=0.0):
    s = np.round((C['step'] + 0.45 * (C['plane'] == 2) - shade) * 2) / 2
    im = TAB[C['mat'], np.clip(s * 20, 0, 200).astype(int)]
    for p, (h, a) in HAZE.items():
        m = C['plane'] == p
        im[m] += (arr(h) - im[m]) * a
    # blue air fills the canyon: the deeper the rock, the more of it lies over it
    d = np.round(np.clip((-C['Z'] - 8.4) / 3.6, 0, 1) * 5) / 5 * np.where(C['plane'] == 1, 0.84, 0.74)
    im += (arr('#48409C') - im) * d[..., None]
    cx, cy, rx, ry = GLOW[art]
    w = np.clip(1.35 - np.hypot((XX - cx) / rx, (YY - cy) / ry), 0, 1)
    im += (arr('#9084D0') - im) * (0.46 * np.round(w * 8) / 8 * np.clip(d * 2.2, 0, 1))[..., None]
    return im


# ---- the near corner: a snowy limestone block of the rim, a drift before it, and a juniper

# S the bright top of the snow, s its soft middle, b its blue underside; g sunlit green, G green, d dark; . nothing
BOUGH = {
    'wide': ['...SSSS......', '.SSSSSSSs....', 'SSSSsssSSSsb.', 'gSsbGgsbbSsbb', '.gGGgGGdGGbGd', '..dGddGGddGd.',
             '....d..dd.d..'],
    'top': ['...SSS...', '.SSSSSs..', '.SSsSSssb', 'SssbgsbGb', 'gGgGGGdGd', '.GdGGddd.', '...d.dd..'],
    'side': ['..SSSs...', '.SSSSSsb.', 'SSsbsSsbb', 'gGbgGbbGd', '.GGdGGdd.', '..d..d...'],
    'small': ['.SSs..', 'SSSssb', 'gsbGbd', '.GGdd.', '..d...'],
}
BOUGH_INK = {'S': ('az_canyon_snow', 9.4), 's': ('az_canyon_snow', 7.2), 'b': ('az_canyon_snow', 4.2),
             'g': ('az_canyon_juniper', 7.4), 'G': ('az_canyon_juniper', 4.6), 'd': ('az_canyon_juniper', 2.0)}

NEAR = {
    True: dict(
        # the block's snowy top (its far edge), the foot of that snow, and the drift closest to us
        far=[(-1, 44), (5, 43.4), (11, 44.6), (16, 45.4), (20, 47.6), (23, 50)],
        edge=[(-1, 51), (6, 50), (11, 51.4), (16, 50), (20, 51.4), (23, 51)],
        side=[(43, 24), (50, 24.0), (55, 22.4), (58, 24), (64, 25.5)],
        drift=[(-1, 57), (6, 56.4), (14, 58), (22, 60), (30, 61.4), (37, 64)],
        wood=[([(8, 47), (10.4, 42), (8.2, 37.5), (10.6, 32), (10.0, 26), (12.6, 20)], 2.1, 0.8),
              ([(9.4, 39), (13.5, 36.6), (18, 36)], 1.1, 0.6), ([(9.2, 35), (5, 31.4), (2, 30)], 1.1, 0.6),
              ([(10.4, 29), (15, 26), (18, 25.4)], 0.9, 0.5), ([(12.2, 23), (15, 21), (17.6, 18)], 0.8, 0.5),
              ([(11, 25), (8.6, 22.6), (7.4, 20)], 0.8, 0.5)],
        shade=[(9, 47), (17, 48.6), (26, 50.6)], cracks=((4, 1), (11, 3), (17, 1), (20, 4)),
        boughs=[('side', 14, 15), ('top', 8, 10), ('small', 5, 17), ('side', 15, 22), ('side', -2, 24),
                ('wide', 12, 30)]),
    False: dict(
        far=[(-1, 49), (4, 48.4), (9, 49.4), (13, 50.6), (17, 53)],
        edge=[(-1, 55), (5, 54), (10, 55.4), (14, 54.4), (17, 54)],
        side=[(48, 17), (54, 17.6), (59, 16), (64, 18)],
        drift=[(-1, 60), (6, 59.4), (14, 60.6), (22, 62), (28, 64)],
        wood=[([(3.6, 51), (6.2, 46.5), (3.6, 41), (6.6, 35.5), (5.6, 31), (3.8, 27), (4.6, 20)], 1.9, 0.8),
              ([(5.2, 42), (9, 39.6), (12, 38)], 1.0, 0.6)],
        shade=[(4, 51.4), (11, 53), (18, 54.6)], cracks=((3, 1), (8, 2.4), (13, 1)),
        boughs=[('top', 0, 15), ('side', -4, 21), ('small', 4, 22), ('side', -3, 29), ('side', 6, 32)]),
}


def line_at(pts, x):
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def rim(im, on, art):
    """The rim's block of cream limestone under deep snow, and the drift closest to us."""
    L = NEAR[art]
    for y in range(N):
        wide = line_at(L['side'], y)                         # the block's right-hand edge at this row
        for x in range(N):
            far, edge, drift = (line_at(L[k], x) for k in ('far', 'edge', 'drift'))
            if y >= drift:
                d = y - drift
                s = 7.5 - 0.35 * d - 2.4 * smoothstep((x - 8 - 1.6 * d) / 16.0) + 0.9 * (vn(x, y * 2, 7.0, 81) - 0.5)
                im[y, x], on[y, x] = ramp2('az_canyon_snow', s), True
            elif far <= y < edge and x <= L['far'][-1][0]:
                s = 8.9 - 2.6 * smoothstep((y - edge + 2.6) / 2.2) - 1.4 * smoothstep((x - 13) / 9)
                im[y, x], on[y, x] = ramp2('az_canyon_snow', s), True
            elif y >= edge and x < wide:
                d = y - edge
                tier = 5.2 + 1.6 * vn(x, 0, 5.0, 86)         # a second ledge part-way down, set forward
                face = 1.0 if x < 0.60 * wide + (1.5 if d > tier else 0) else 0.0
                s = 2.6 + 2.5 * face + 1.8 * (vn(x * 0.6, y * 2.0, 2.6, 83) - 0.5) - 0.10 * d
                if any(x == c and d0 <= d < d0 + 2.6 for c, d0 in L['cracks']):
                    s -= 1.5                                 # short upright cracks, each at its own height
                if d < 1 or tier <= d - 1 < 1:
                    s -= 2.0                                 # the shade under a lip of snow or rock
                c = ramp2('az_canyon_cream', s)
                if tier <= d < tier + 1 and vn(x, 3, 2.6, 87) > 0.42:
                    c = ramp2('az_canyon_snow', 8.4 if face else 5.0)
                im[y, x], on[y, x] = c, True
    # the juniper's shadow, blue across the snow
    for x in range(N):
        c = line_at(L['shade'], x)
        if not L['shade'][0][0] <= x <= L['shade'][-1][0]:
            continue
        for y in range(N):
            deep = abs(y + 0.5 - c) < 0.8 + 0.9 * (vn(x, 0, 2.2, 88) > 0.5)
            if deep and line_at(L['far'], x) <= y < line_at(L['edge'], x):
                if x <= L['far'][-1][0]:
                    im[y, x] = ramp2('az_canyon_snow', 5.2)


def ramp2(name, s):
    """A crisp tone: the ramp at half steps."""
    return arr(ramp(name, round(max(0.0, min(10.0, s)) * 2) / 2))


def limb(im, path, r0, r1):
    """One limb of the juniper, lit from the left, its grain winding round it."""
    pts = []
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        for i in range(24):
            pts.append((x0 + (x1 - x0) * i / 24, y0 + (y1 - y0) * i / 24, x1 - x0, y1 - y0))
    for y in range(N):
        for x in range(N):
            best = None
            for i, (px, py, tx, ty) in enumerate(pts):
                r = r0 + (r1 - r0) * i / len(pts)
                dx, dy = x + 0.5 - px, y + 0.5 - py
                q = math.hypot(dx, dy) / r
                if q <= 1 and (best is None or q < best[0]):
                    ln = math.hypot(tx, ty)
                    best = (q, (dx * -ty + dy * tx) / ln / r, i)
            if best:
                c = best[1]
                im[y, x] = ramp2('az_canyon_wood', 4.0 - 3.2 * c + (1.0 if (best[2] // 9) % 2 else -0.4))


def bough(im, name, x0, y0):
    for j, row in enumerate(BOUGH[name]):
        for i, ch in enumerate(row):
            if ch in BOUGH_INK and 0 <= x0 + i < N and 0 <= y0 + j < N:
                im[y0 + j, x0 + i] = ramp2(*BOUGH_INK[ch])


def near_corner(im, art):
    on = np.zeros((N, N), bool)
    rim(im, on, art)
    for path, r0, r1 in NEAR[art]['wood'][::-1]:
        limb(im, path, r0, r1)
    for b in NEAR[art]['boughs']:
        bough(im, *b)


# ---- the condor: hand-drawn sprites, moved by whole pixels, mirrored for the other way, never turned

# We look down on its back as it faces up the canyon. k black, g a thin grey line along the wing, o the small bare head
CONDOR = {
    True: {'glide': ['..............k.', '............kk.k', '.......oo.kkkkk.', '.......okkkggkk.', '....kkkkkkkkk...',
                     '..kkggkkkkkk....', 'kkkkkkkkkk......', '.kkkk..kkkk.....', 'k.k.....kkkk....', '.........kk.....'],
           'level': ['..............k.', '.k.....oo...kk.k', 'k.kk...okkkkkkk.', '.kkkkkkkkkggkk..', '..kkggkkkkkk....',
                     '....kkkkkkk.....', '.......kkk......', '.......kkkk.....', '........kk......']},
    False: {'glide': ['...........k.', '..........kk.', '.....oo.kkkkk', '...kkokkkkk..', 'kkkkkkkgkk...',
                      '.kkkgkkkk....', 'k....kkkk....', '......kkk....', '.......k.....'],
            'level': ['...........k.', '.k...oo..kk.k', 'k.kk.okkkkkk.', '.kkkkkkkkgk..', '..kgkkkkk....', '.....kkk.....',
                      '.....kkkk....', '......kk.....']},
}
CONDOR_INK = {'k': '#14121F', 'g': '#5C5870', 'o': '#F4946A'}

# its beat to and fro in the updraft: (middle column, middle row, half-width, half-height, where the loop starts)
BEAT_PATH = {True: (45, 52.0, 9.6, 1.8, 0.21), False: (43, 57.6, 12.0, 1.0, 0.21)}


def flight(art, p):
    """(column, row, pose, whether it heads right) at pose p. It soars facing up the canyon, as birds do in wind that
    rises at a cliff: it slides left, levels its wings, comes round and slides back right, once a loop."""
    cx, cy, rx, ry, start = BEAT_PATH[art]
    u = (start + p / BEATS) % 1.0                            # 0 the right end, 0.5 the left end
    a = 2 * math.pi * u
    pose = 'level' if min(abs(u - 0.5), u, 1 - u) < 0.085 else 'glide'
    return int(round(cx + rx * math.cos(a))), int(round(cy + ry * math.sin(2 * a))), pose, u >= 0.5


def bird(im, C, art, p):
    """The condor, and far below it a small soft shadow on the slope."""
    cx, cy, pose, flip = flight(art, p)
    far = np.hypot((XX - cx - 3) / 6.0, (YY - cy - (9 if art else 6)) / 1.6)
    under = np.where(C['on'], 0.34 * np.clip((1.2 - far) / 0.6, 0, 1), 0)
    im += (arr('#30246C') - im) * under[..., None]
    rows = CONDOR[art][pose]
    w = len(rows[0])
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            x, y = cx - w // 2 + i, cy - len(rows) // 2 + j
            if ch in CONDOR_INK and 0 <= x < N and 0 <= y < N:
                im[y, x] = arr(CONDOR_INK[ch])


# ---- a cloud's shadow, a scarf of mist, and snow let go by a bough

def cloud_shadow(C, p):
    """How deep the cloud's shadow lies on each place of the canyon at pose p: three rounds joined, sliding over the
    buttes from left to right in the canyon's own ground, so it bends down the walls and shrinks with distance."""
    t = (p - 4) / 25.0
    if not 0 < t < 1:
        return np.zeros((N, N))
    X, Y = C['X'] - (-42 + 86 * t) + 0.5 * C['Z'], C['Y']
    d = np.minimum(np.hypot(X / 8.0, (Y - 40) / 13.0), np.hypot((X + 7) / 6.0, (Y - 31) / 8.0))
    d = np.minimum(d, np.hypot((X - 6) / 6.5, (Y - 52) / 12.0))
    return np.clip((1.25 - d) / 0.6, 0, 1)


MIST = {True: (25.5, 41.0, 12.0, 2.6), False: (23.0, 49.5, 12.0, 2.3)}


def mist(im, C, art, p):
    """A scarf of mist lying in the side canyon behind the near butte: it thins out, and later gathers again."""
    cx, cy, rx, ry = MIST[art]
    e = 1 - pk.hold(p, BEATS, (2, 13), (19, 31))
    if e <= 0:
        return
    bend = cy + 1.6 * np.sin((XX - cx) / 5.0) - 0.10 * (XX - cx)
    body = 1 - np.hypot((XX - cx) / rx, (YY - bend) / (ry * (0.7 + 0.7 * vn(XX, 0, 4.0, 91))))
    body = body + 0.5 * (vn(XX, YY * 2.2, 4.5, 92) - 0.5)
    a = 0.72 * np.clip((body - 0.75 * (1 - e)) / 0.45, 0, 1) * min(1, 2 * e)
    a = np.where(C['on'] & (C['plane'] != 1) | (C['Z'] < -12.4), a, 0)
    im += (arr('#DDD2F0') - im) * a[..., None]


DROP = {True: (21, 31, 48), False: (12, 33, 52)}      # (column, the bough's row, the row it lands on)
FALL = (16, 22)                                          # poses


def let_go(im, art, p):
    """A small clump of snow slides off the wide bough's tip, falls past the rim's edge and is gone; the bough's
    green tip shows, and whitens again bit by bit."""
    x, y, foot = DROP[art]
    bare = [(x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x + 1, y + 1)]
    for n, (i, j) in enumerate(bare):
        if FALL[0] <= p < 26 + n:
            im[j, i] = ramp2('az_canyon_juniper', 6.4 if j == y else 4.0)
    q = p - FALL[0]
    if 0 <= q < FALL[1] - FALL[0]:
        yy = y + 3 + int(round((foot - y - 3) * ((q + 0.4) / (FALL[1] - FALL[0] - 0.6)) ** 1.5))
        for i, j, c in ((0, 0, 8.8), (1, 0, 7.6), (2, 0, 5.6), (0, 1, 7.0), (1, 1, 5.0)):
            if yy + j < N:
                im[yy + j, x + i] = ramp2('az_canyon_snow', c)


# ---- one pose

YY, XX = np.mgrid[0:N, 0:N].astype(float)
_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        near = np.full((N, N, 3), -1.0)
        near_corner(near, art)
        _STILL[art] = (sky, canyon(art), near)
    return _STILL[art]


def frame_at(p, art):
    sky, C, near = still(art)
    im = sky.copy()
    shade = cloud_shadow(C, p)
    c = canyon_colour(C, art, 2.1 * shade)
    c += (arr('#4A3C94') - c) * (0.22 * shade)[..., None]
    im[C['on']] = c[C['on']]
    mist(im, C, art, p)
    bird(im, C, art, p)
    m = near[..., 0] >= 0
    im[m] = near[m]
    let_go(im, art, p)
    return im


def film(art):
    poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
    return np.stack([poses[beat(k)] for k in range(FRAMES)])


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'condor')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'day': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
