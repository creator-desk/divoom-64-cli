"""hanalei-taro: Hanalei Taro, a design of the Hawaii series.

The picture. Late afternoon in Hanalei Valley on Kauaʻi, seen from a little above the valley floor. Behind, the green
mountains stand tall: a long fluted wall across the back with a pointed peak at the right and a nearer spur at the left,
all pleated into velvet flutes that the low gold sun, behind us and to the left, catches on their crests. Thin white
waterfalls thread down the wall, and wisps of mist lie along the flanks. In front of them the flat valley floor is a
patchwork of flooded taro fields, separated by low grassy banks lit gold: some are just planted, bare water that
mirrors the mountains and the sky, some are full of taro in different greens, and the river winds between them. In
the nearest field, rows of big heart-shaped taro leaves stand on long stems in still water that mirrors the green
mountains and the gold sky, and two nēnē wade between them. A white cattle egret stands on a bank.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the fields mirror the mountains, the nēnē among the leaves. A
breath of wind crosses the valley from the left (poses 6-22): the far fields pale as their leaves turn, the near leaves
nod one after another and show their paler undersides, and the mirror breaks into slow ripples that settle behind it.
Meanwhile the nearer nēnē dips its head to the water and comes up with a drip, and the other wades a step forward and,
later, settles back. A wisp of mist drifts along the flanks and the waterfalls shimmer slowly all the while. The last
poses are quiet, so the loop joins.

How it is drawn. The mountains are `napali_coast.py`'s fluted ridges (on `islands-c`), in the same ramp. The valley
floor is one ground plane in perspective (`ground`): every pixel below the mountains' foot has a depth and a place
across, and the fields, the banks and the river are drawn in those ground coordinates, so they narrow into the
distance. All the water lies at one level, so it is one mirror: the reflection of what stands above the valley floor
about the floor's far edge (`mirror`), shown wherever water is, darkened and blued. Each taro leaf is drawn from its
own plane (`leaf`): a pointed blade with two rounded basal lobes and a notch where the stem joins, a pale midrib and
veins, turned and foreshortened by its own angles. The wind is one cosine hump that crosses the panel once a loop
(`gust`), and every pixel it touches changes once each way.

The face. The clock and the date sit on the still afternoon sky. The mountain wall stays below row 28 between the
side columns; the spur rises in the left-hand column and the peak in the right-hand one. The mist and everything
that moves keep below row 28 there.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'hanalei-taro'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Hanalei Taro", "category": "nature",
        "description": "Flooded taro fields in Hanalei Valley on Kauaʻi mirror the green fluted mountains in the "
                       "late gold light, while two nēnē wade between the big leaves. #kauai #hawaii #pixelart"}

pk.register_ramps({
    # the mountains, as on the Nā Pali coast: deep blue-green grooves, moss, warm yellow-green and gold-olive faces,
    # apricot where the low sun catches a knife edge
    'hi_hanalei_ridge': pk.make_ramp(['#071A30', '#0C2E46', '#11494C', '#24663E', '#4E8634', '#8AA032', '#C8B048',
                                      '#F0C27A', '#FFD8A8'], 13),
    # taro leaves, their upper side: deep blue-green shade, emerald, lit yellow-green, the gold rim
    'hi_hanalei_taro': pk.make_ramp(['#0A2A2C', '#0F4038', '#17593C', '#237440', '#3A9040', '#62AC40', '#94C448',
                                     '#C8D866', '#F0E89A'], 13),
    # their underside: pale, silvery and cool
    'hi_hanalei_under': pk.make_ramp(['#2C4C4C', '#4A6E66', '#6C9282', '#92B29C', '#B6CCB0', '#D6E2C6',
                                      '#F0F2DC'], 13),
    # grass on the banks between the fields
    'hi_hanalei_bank': pk.make_ramp(['#142A24', '#1E4430', '#2E6034', '#4C7E34', '#7A9C38', '#AEB844', '#DCCC64',
                                     '#F6DE94'], 13),
    # the water's own colour under the mirror: deep teal
    'hi_hanalei_water': pk.make_ramp(['#061C2C', '#0A2E40', '#104452', '#1C5C66', '#307A7E', '#5A9C98',
                                      '#9CC4B8'], 13),
})

# soft blue above, through a faint rose, to warm pale gold at the horizon (the Nā Pali sky)
SKY = [(0, '#70A2DA'), (10, '#8CB2DC'), (20, '#B8C2D6'), (28, '#DCCAC4'), (36, '#F2D2B0'), (46, '#FADAA2'),
       (63, '#FCE0AA')]
HAZE = '#5A78AE'
GOLD = '#FFD27A'
MIST = '#FFF2E0'
WATER_TINT = '#5CA8C0'                                             # keeps reflected gold sky from turning khaki


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    xs = [p[0] for p in points]
    if x <= xs[0]:
        return points[0][1] + (x - xs[0]) * (points[1][1] - points[0][1]) / (xs[1] - xs[0])
    if x >= xs[-1]:
        return points[-1][1] + (x - xs[-1]) * (points[-1][1] - points[-2][1]) / (xs[-1] - xs[-2])
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return points[-1][1]


# ---- the layout of each version

ART = dict(
    ridges=[dict(name='wall', crest=[(-6, 12), (2, 11), (8, 13), (14, 12), (20, 14), (26, 13), (32, 15), (38, 14),
                                     (44, 16), (50, 15), (58, 17), (70, 18)], peak=26, apex=16, foot=35, haze=0.36,
                 sun=0.5, seed=21, spacing=0.3),
            dict(name='peak', crest=[(28, 40), (34, 30), (39, 20), (43, 12), (46, 7), (49, 3), (51, 2), (54, 5),
                                     (58, 9), (63, 12), (72, 16)], peak=50, apex=14, foot=35, haze=0.2, sun=0.85,
                 seed=22, spacing=0.13),
            dict(name='spur', crest=[(-10, 2), (-2, 6), (3, 10), (8, 16), (12, 22), (16, 28), (21, 34), (25, 38)],
                 peak=-4, apex=14, foot=36, haze=0.04, sun=1.0, seed=23, spacing=0.12)],
    foot=35, horizon=29, falls=[(21, 17, 31), (30, 18, 31), (45, 13, 26)],
    mist=[(21, 26, 0, 17, 0.5), (15, 19, 50, 63, 0.45), (31, 34, 0, 63, 0.4)], clouds=[(4, 6, 1.0), (31, 4, 0.8)],
    near=1.62, egret=(47, 43),
    leaves=[  # (base x, base y, width, lean (deg, + tip to the right), stem clear of the water, tilt 0..1, seed)
        (11, 51, 7, -25, 2, 0.75, 2), (20, 52, 8, -15, 2, 0.8, 1), (46, 52, 8, 25, 2, 0.8, 3), (55, 51, 6, -8, 2, 0.7, 4),
        (13, 59, 10, -10, 3, 0.85, 5), (49, 59, 10, 30, 3, 0.85, 6),
        (3, 67, 14, 32, 4, 0.9, 7), (59, 67, 12, -12, 4, 0.75, 8)],
    geese=[(24, 59), (35, 55)])

FACE = dict(
    ridges=[dict(name='wall', crest=[(-6, 31), (4, 30), (10, 31), (16, 30), (22, 32), (28, 31), (34, 33), (40, 32),
                                     (46, 33), (52, 32), (60, 34), (70, 35)], peak=28, apex=12, foot=43, haze=0.5,
                 sun=0.4, seed=21, spacing=0.34),
            dict(name='peak', crest=[(36, 46), (42, 39), (47, 34), (51, 30), (54, 28), (56, 18), (58, 9), (60, 2),
                                     (64, -4), (70, -10)], peak=62, apex=14, foot=43, haze=0.2, sun=0.85, seed=22,
                 spacing=0.11),
            dict(name='spur', crest=[(-10, -10), (-2, -2), (3, 4), (6, 12), (8, 20), (10, 28), (14, 34), (19, 40),
                                     (23, 45)], peak=-4, apex=12, foot=44, haze=0.04, sun=1.0, seed=23,
                 spacing=0.11)],
    foot=43, horizon=37, falls=[(31, 34, 40), (4, 14, 28)],
    mist=[(34, 38, 38, 63, 0.45), (29, 33, 0, 12, 0.45), (40, 42, 0, 63, 0.35)], clouds=[],
    near=1.62, egret=(39, 51),
    leaves=[
        (11, 55, 5, -25, 2, 0.75, 2), (20, 55, 6, -15, 2, 0.8, 1), (46, 55, 6, 25, 2, 0.8, 3), (55, 54, 5, -8, 2, 0.7, 4),
        (13, 61, 8, -10, 3, 0.85, 5), (49, 61, 8, 30, 3, 0.85, 6),
        (3, 68, 12, 32, 4, 0.9, 7), (59, 68, 10, -12, 4, 0.75, 8)],
    geese=[(24, 62), (35, 58)])


# ---- the mountains (napali_coast.py's fluted ridges)

def crest_at(R, x):
    return interp(R['crest'], x)


def across(R, x, y):
    ay = crest_at(R, R['peak']) - R['apex']
    u = (x - R['peak']) / max(4.0, y - ay) / R['spacing'] * 1.25
    return u + 0.35 * (vnoise(x * 0.25, y * 0.1, 3.0, R['seed']) - 0.5)


def flute(R, u, scale=1.0, seed=0):
    sd = R['seed'] + seed
    u = u / scale

    def edge(j):
        return j + 0.6 * (noise(j, 1, sd) - 0.5)
    j = math.floor(u)
    while u < edge(j):
        j -= 1
    while u >= edge(j + 1):
        j += 1
    return j, (u - edge(j)) / max(1e-6, edge(j + 1) - edge(j))


def fold(R, j):
    return 0.5 + 0.5 * math.sin(2 * math.pi * j / 2.7 + R['seed']) * (0.6 + 0.4 * noise(j, 3, R['seed']))


def which(R, x, y, depth):
    u = across(R, x, y)
    J, F = flute(R, u, 2.0, 50)
    if depth > 0.22 + 0.6 * noise(J, 5, R['seed']):
        return 1000 + J, F
    return flute(R, u)


def ridge(land, R):
    """One ridge into land {(x, y): (step, haze, name)}: velvet flutes, lit on the side turned to the low sun."""
    for x in range(N):
        top = crest_at(R, x)
        if top >= R['foot']:
            continue
        j, f = flute(R, across(R, x + 0.5, max(top, -30)))
        top = top + 2.8 * (1 - min(1, 2 * min(f, 1 - f) / 0.9)) ** 1.2 * (1.0 - 0.5 * fold(R, j))
        for y in range(max(0, int(math.ceil(top))), min(N, R['foot'] + 1)):
            depth = (y - top) / max(1.0, R['foot'] - top)
            j, f = which(R, x + 0.5, y + 0.5, depth)
            left = x < R['peak']
            sun = R['sun'] * (1.0 if left else 0.55)
            c = (0.6 if left else 0.45) + 0.12 * (noise(j, 9, R['seed']) - 0.5)
            fo = fold(R, j)
            if f < c:
                s = 5.2 + 1.8 * sun + 0.9 * f / c + 1.0 * fo
                if f > c - 0.22 and noise(j, 7, R['seed']) < 0.36:
                    s += 1.3 + 0.6 * sun
            else:
                g = (f - c) / (1 - c)
                s = 2.9 - 1.6 * g + 0.6 * sun + 0.7 * fo
                if j >= 1000:
                    s += 0.9 * g
            soft = 1 - 0.35 * smoothstep((depth - 0.25) / 0.6)
            s = 4.8 + (s - 4.8) * soft
            s += 0.8 * (1 - depth) - 1.0 * smoothstep((depth - 0.78) / 0.22)
            s += (0.5 + 0.5 * depth) * (vnoise(x, y, 1.6, R['seed'] + 5) - 0.5)
            land[(x, y)] = (s, R['haze'], R['name'])


def build_land(L, art):
    land = {}
    for R in L['ridges']:
        ridge(land, R)
    for x in range(N):                                             # the forest at the mountains' foot
        for y in range(L['foot'] - 2, L['foot'] + 1):
            s = 3.6 + 1.4 * vnoise(x, y, 1.7, 41) - 0.4 * (y - L['foot'] + 2)
            land[(x, y)] = (s, 0.1, 'forest')
    if not art:
        land = {p: v for p, v in land.items() if not (10 <= p[0] <= 54 and p[1] <= 27)}
    return land


def land_colour(v):
    s, haze, _ = v
    return mix(shade('hi_hanalei_ridge', round(s * 2) / 2), HAZE, haze)


# ---- the ground: depth and place across for every pixel of the valley floor

def ground(L, x, y):
    """(X, z) on the valley floor seen at pixel (x, y): z the depth (1 at the panel's foot), X across, in the same
    units."""
    K = N - 0.5 - L['horizon']
    z = K / (y + 0.5 - L['horizon'])
    return (x + 0.5 - 32) * z / 32, z


# fields, far to near: rows of depth bands, each cut across into fields of its own widths, banks leaning a little
BANDS = [(1.62, 2.1), (2.1, 2.8), (2.8, 3.8), (3.8, 6.5)]
KINDS = ['full', 'mirror', 'young', 'full2', 'mirror', 'full3', 'mirror', 'young']
RIVER = [(-6, 1.9), (-2.4, 2.05), (-0.6, 2.4), (-0.4, 2.9), (-1.5, 3.4), (-0.8, 4.1), (1.6, 4.6), (4.5, 5.2), (9, 5.8)]


def field_at(L, X, z):
    """Which field (band, column) a ground point lies in, and its kind."""
    for b, (z0, z1) in enumerate(BANDS):
        if z0 <= z < z1:
            break
    else:
        return (len(BANDS), 0), 'full'
    w = 1.3 + 0.5 * noise(b, 7, 3)
    sh = noise(b, 8, 3) * w + 0.35 * (z - z0)                    # the banks across lean
    col = math.floor((X + sh) / w)
    kind = KINDS[int(noise(b, col, 9) * len(KINDS))]
    return (b, col), kind


def river_dist(X, z):
    best = 9.0
    for (x0, z0), (x1, z1) in zip(RIVER, RIVER[1:]):
        dx, dz = x1 - x0, z1 - z0
        t = max(0.0, min(1.0, ((X - x0) * dx + (z - z0) * dz) / (dx * dx + dz * dz)))
        best = min(best, math.hypot(X - x0 - t * dx, (z - z0 - t * dz) * 1.6))
    return best


# ---- the sky and what stands above the floor: drawn per frame, and mirrored

def cloud(f, L):
    for (cx, cy, size) in L['clouds']:
        for y in range(cy - 4, cy + 2):
            for x in range(cx - 14, cx + 16):
                d = 0.0
                for bx, by, r in ((-6, 0.5, 2.6), (-2, -0.6, 3.4), (3, -0.2, 3.0), (7, 0.6, 2.2)):
                    q = math.hypot((x - cx - bx * size) / (r * size), (y - cy - by) / (r * 0.75))
                    d = max(d, 1 - q)
                if d > 0 and y <= cy + 1:
                    up = cy + 1 - y
                    c = mix('#F2C27A', '#C4AEC0', smoothstep(up - 0.5)) if up < 1.5 else \
                        mix('#C4AEC0', '#FFF2D8', smoothstep((up - 1.5) / 2.0))
                    f[(x, y)] = mix(f[(x, y)], c, min(1.0, d * 3)) if (x, y) in f else c


def waterfalls(f, L, t, land):
    for (x0, top, bottom) in L['falls']:
        for y in range(top, bottom + 1):
            x = x0 + (1 if (y - top) > (bottom - top) * 0.55 else 0)
            if (x, y) not in land:
                continue
            sh = 0.5 + 0.5 * math.cos(2 * math.pi * (y / 7.0 - 3 * t))
            hidden = vnoise(x0, y, 2.5, 61) < 0.22                # a fold of the flutes hides the thread
            c = mix('#C8D0D8', '#FFF8EE', 0.35 + 0.65 * sh)
            f[(x, y)] = mix(f[(x, y)], c, 0.45 if hidden else 0.92)
        f[(x0 + 1, bottom + 1)] = mix(f.get((x0 + 1, bottom + 1), '#2A5A44'), '#E8F0F0', 0.45)


def mist_alpha(L, art, t):
    """Wisps of mist lying along the flanks: each band a soft streak that drifts right, one wavelength a loop, so each
    pixel thickens once and thins once."""
    out = {}
    for (y0, y1, x0, x1, a) in L['mist']:
        mid, half = (y0 + y1) / 2, (y1 - y0) / 2 + 0.5
        for y in range(y0 - 1, y1 + 2):
            for x in range(x0, x1 + 1):
                if not art and 10 <= x <= 54 and y <= 28:
                    continue
                wob = 2.4 * (vnoise(x, 3, 7.0, 71) - 0.5) + 1.2 * (vnoise(x, 5, 3.0, 74) - 0.5)
                body = smoothstep(1 - abs(y - mid - wob) / half)
                body *= smoothstep((x - x0 + 1) / 8.0) if x0 > 0 else 1.0     # thinning out at its ends
                body *= smoothstep((x1 + 1 - x) / 8.0) if x1 < N - 1 else 1.0
                if body <= 0:
                    continue
                ph = -x / 64.0 + 0.25 * vnoise(x * 0.3, y, 3.0, 72)
                w = pk.bump(t - ph, 0.55) * (0.55 + 0.45 * vnoise(x, y, 6.0, 73))
                al = a * body * w
                if al > 0.03:
                    out[(x, y)] = al
    return out


def upper(L, land, art, t):
    """Everything above the valley floor in this pose: sky, clouds, mountains, waterfalls, mist."""
    f = {}
    for y in range(N):
        for x in range(N):
            f[(x, y)] = pk.stops_colour(SKY, y)
    if art:
        cloud(f, L)
    for p, v in land.items():
        f[p] = land_colour(v)
    waterfalls(f, L, t, land)
    for p, a in mist_alpha(L, art, t).items():
        if p in f:
            f[p] = mix(f[p], MIST if p in land else '#FFF8EC', round(min(1, a) * 4) / 4)
    return f


# ---- the wind

def gust(x, P):
    """The breath of wind at column x and pose P: a cosine hump 44 px wide crossing from left to right over poses 5
    to 23, about 4.6 px a frame. 0..1."""
    c = -24 + (P - 5) * (64 + 48) / 18.0
    d = (x - c) / 22.0
    return 0.5 + 0.5 * math.cos(math.pi * d) if abs(d) < 1 else 0.0


def ruffle(x, P):
    """How broken the mirror is: it breaks as the wind arrives and settles more slowly behind it."""
    c = -24 + (P - 5) * (64 + 48) / 18.0
    d = c - x
    if d < -22:
        return 0.0
    if d < 0:
        return smoothstep((d + 22) / 22)
    return 1.0 - smoothstep(d / 52.0)


# ---- the floor, its fields, banks, river and the mirror

def floor_plan(L):
    """Each floor pixel's (kind, z, field): kind 'bank', 'face' (a bank's shaded front), 'river', 'mirror', 'young'
    or a planted field 'full', 'full2', 'full3'. Banks are 1 px lines where the field changes: along the row above,
    or the column to the left (2 px near by)."""
    foot = L['foot']
    raw = {}
    for y in range(foot + 1, N):
        for x in range(-2, N):
            X, z = ground(L, x, y)
            if z < L['near']:
                raw[(x, y)] = ('mirror', z, ('near', 0))
            elif river_dist(X, z) < 0.22:
                raw[(x, y)] = ('river', z, ('river', 0))
            else:
                fi, kind = field_at(L, X, z)
                raw[(x, y)] = (kind, z, fi)
    plan = {}
    for y in range(foot + 1, N):
        for x in range(N):
            kind, z, fi = raw[(x, y)]
            above = raw.get((x, y - 1))
            left = raw[(x - 1, y)]
            if above is not None and above[2] != fi and not (fi[0] == 'river' and above[2][0] == 'river'):
                kind = 'bank'
            elif left[2] != fi or (z < 2.3 and raw[(x - 2, y)][2] != fi):
                kind = 'bank'
            elif fi == ('near', 0) and raw.get((x, y - 2), (0, 0, fi))[2] != fi:
                kind = 'face'
            plan[(x, y)] = (kind, z, fi)
    return plan


def floor(f, L, up, P, art):
    foot = L['foot']
    plan = setup_plan(L, art)
    land = setup_land(L, art)
    water = {}
    for (x, y), (kind, z, field) in plan.items():
        X = ground(L, x, y)[0]
        g = gust(x, P)
        if kind in ('bank', 'face'):
            lit = 7.5 + 1.0 * vnoise(X * 6, z * 6, 1.0, 81) - 0.35 * (z - 1.5)
            f[(x, y)] = shade('hi_hanalei_bank', lit if kind == 'bank' else lit - 2.6)
            continue
        if kind.startswith('full'):
            base = {'full': 4.4, 'full2': 3.4, 'full3': 5.3}[kind] + 0.8 * (noise(*field, 85) - 0.5)
            tex = vnoise(X * 8, z * 10, 1.0, 83)
            s = base + 0.9 * (tex - 0.5) + 0.5 * (1 - z / 6)
            if plan.get((x, y - 1), ('',))[0] == 'bank':
                s -= 1.2                                           # the shade of the bank beyond
            c = shade('hi_hanalei_taro', round(s * 2) / 2)
            if g > 0.05:                                           # the wind turns their pale undersides up
                c = mix(c, shade('hi_hanalei_under', 6.0), round(0.5 * g * 4) / 4)
            f[(x, y)] = mix(c, HAZE, 0.1 + 0.16 * smoothstep((z - 2.0) / 3))
            continue
        water[(x, y)] = (kind, z)
    # the mirror: one reflection about the floor's far edge, seen wherever there is water
    for (x, y), (kind, z) in water.items():
        r = ruffle(x, P) * (1.0 if z < L['near'] else 0.6)
        sy = max(0, 2 * foot + 1 - y)
        pair = (y - foot) // 2
        dx = int(round(r * (1.6 if pair % 2 else -1.4) * (0.5 + 0.5 * noise(pair, 3, 91))))
        sx = min(N - 1, max(0, x + dx))
        row = [up[(min(N - 1, max(0, sx + i)), sy)] for i in (-2, -1, 0, 1, 2)]
        c = mix(mix(mix(row[0], row[4], 0.5), mix(row[1], row[3], 0.5), 0.7), row[2], 0.55)
        if (sx, sy) in land:
            c = mix(c, '#9CC2CC', 0.3)                             # mountains in the water: a little paler and bluer
        else:
            c = mix(c, WATER_TINT, 0.22 + 0.2 * smoothstep((y - foot) / (N - foot)))
        if kind == 'river':
            c = mix(c, shade('hi_hanalei_water', 4), 0.35)
        # the ruffled water: still level dashes, brightened as the wind passes
        if r > 0.02:
            dash = noise(x // 3 + pair * 7, y, 93) < 0.45 and x % 3 != 2
            c = mix(c, shade('hi_hanalei_water', 8.5 if dash else 5), round(r * (0.5 if dash else 0.3) * 4) / 4)
        if kind == 'young' and (y - foot) % 2 == 0 and (x + (y - foot) // 2 * 2) % 3 == 0:
            c = mix(c, shade('hi_hanalei_taro', 5.5 + 1.5 * gust(x, P)), 0.7)     # rows of young plants
        f[(x, y)] = c
    return water


def X_of(L, x, y):
    return ground(L, x, y)[0]


def near_or_far(z, L):
    return z < L['near']


# ---- the taro leaves

def leaf_px(cx, cy, W, lean, tilt, nod, seed):
    """A taro leaf's blade hung from its notch at (cx, cy), the stem's top: {(x, y): (a, b, edge)}, a across it
    (-1..1), b along it (0 at the notch, 1 at the tip), edge how many of its four neighbours lie outside it. W: its
    width; lean: its midrib's angle from straight down, degrees, + to the right; tilt: how square-on it faces us (1)
    or edge-on (0); nod: the wind lifting and turning it."""
    Lb = 1.0 * W                                                   # notch to tip
    ang = math.radians(lean + (22 if lean >= 0 else -22) * nod)
    ka = max(0.3, tilt * (1 - 0.4 * nod))                         # it turns toward edge-on as it nods
    kb = 0.78 + 0.08 * noise(seed, 1, 5)
    ca, sa = math.cos(ang), math.sin(ang)
    lob = 0.27 + 0.04 * noise(seed, 2, 5)                          # the basal lobes' size, a little unequal
    inside = {}
    R = int(Lb + W)
    for py in range(int(cy) - R, int(cy) + R + 1):
        for px in range(int(cx) - R, int(cx) + R + 1):
            hits, acc = 0, None
            for sx, sy in ((0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75), (0.5, 0.5)):
                vx, vy = px + sx - cx, py + sy - cy
                b = (vx * sa + vy * ca) / kb                         # down the midrib
                a = (vx * ca - vy * sa) / ka                         # across it
                ok = False
                if 0 <= b <= Lb:
                    t = b / Lb
                    hw = 0.5 * W * (1 - t) ** 0.8 * (1 + 0.55 * t)
                    ok = abs(a) <= hw
                if not ok and b < 0.1 * W:
                    for side in (-1, 1):                          # the two rounded basal lobes, and the notch between
                        r = (lob + (0.02 if side > 0 else 0)) * W
                        if math.hypot(a - side * 0.25 * W, b) <= r:
                            ok = True
                if ok:
                    hits += 1
                    acc = (a / (0.5 * W), b / Lb)
            if hits >= 3:
                inside[(px, py)] = acc
    res = {}
    for q, (a, b) in inside.items():
        edge = sum((q[0] + dx, q[1] + dy) not in inside for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        res[q] = (a, b, edge)
    return res


def draw_leaf(f, base, W, lean, vis, tilt, nod, seed):
    """A taro leaf on its long stem: the stem rises `vis` rows clear of the water at base, then on under the blade to
    its notch; the blade hangs from the notch, tip down and out."""
    bx, by = base
    side = 1 if lean > 0 else -1
    hang = 1.0 * W * 0.8 * math.cos(math.radians(lean))          # how far the blade reaches down
    tx = bx + side * (0.35 * W) * (0.5 + 0.5 * noise(seed, 4, 5))
    ty = by - vis - hang
    tx += side * 0.7 * nod
    tone = 0.7 * (noise(seed, 6, 5) - 0.5)
    for i in range(0, 61):                                         # the stem, bending a little
        u = i / 60
        x = bx + (tx - bx) * u - side * 0.9 * math.sin(math.pi * u)
        y = by + (ty - by) * u
        q = (int(round(x)), int(round(y)))
        if 0 <= q[0] < N and 0 <= q[1] < N and q[1] < by:
            f[q] = shade('hi_hanalei_taro', 5.0 + 1.6 * u + tone)
    px = leaf_px(tx, ty, W, lean, tilt, nod, seed)
    for q, (a, b, edge) in px.items():
        if not (0 <= q[0] < N and 0 <= q[1] < N):
            continue
        # the sun is low on the left: the blade's left side brighter, its tip and right side in shade
        lit = 7.0 + tone + 0.8 * (-(q[0] - tx) / max(3.0, W * 0.55)) - 1.4 * max(0.0, b - 0.6)
        lit -= 0.8 * smoothstep(1 - abs(b) / 0.15) * smoothstep(1 - abs(a) / 0.3)   # the dip at the notch
        if W >= 7 and abs(a) < 0.08 + 0.5 / W and 0.05 < b < 0.92:
            lit += 2.0                                             # the midrib
        elif W >= 10:
            for v0 in (0.12, 0.38, 0.64):                          # the main veins, sweeping out toward the tip
                if abs(b - (v0 + 0.42 * abs(a))) < 0.05 and 0.18 < abs(a) < 0.85:
                    lit += 1.1
        if edge:
            left = (q[0] - 1, q[1]) not in px or (q[0], q[1] - 1) not in px
            lit = lit + 1.4 if left and q[0] <= tx + 1 else lit - 2.2   # a gold rim on the sun side, dark on the other
        c = shade('hi_hanalei_taro', round(lit * 2) / 2)
        if nod > 0.05:                                             # the wind shows the pale underside
            c = mix(c, shade('hi_hanalei_under', round((lit - 0.3) * 2) / 2), round(0.8 * nod * 4) / 4)
        f[q] = c


# ---- the nēnē (haleakala_sunrise.py's, smaller and wading)

# facing left; K black head and face, C buff cheek, N buff neck, n its dark furrows, B grey-brown body, D dark bars,
# W pale edges, G grey belly, T black tail, k bill, w the waterline
GOOSE = {
    'stand': [".KK.......",
              "kKC.......",
              "..Nn......",
              "..Nn......",
              ".NnBBBBT..",
              ".NBDBBDBT.",
              "..GBDBBDWW",
              "..wwwwwww."],
    'wade':  ["..KK......",
              ".kKC......",
              "...Nn.....",
              "...Nn.....",
              "..NnBBBBT.",
              "..NBDBBDBT",
              "...GBDBBDW",
              "...wwwwww."],
    'low':   [".........",
              ".........",
              ".........",
              ".KK.......",
              "kKCNnBBBT.",
              "..NnBDBBDT",
              "...GBDBBDW",
              "..wwwwwww."],
    'dip':   [".........",
              ".........",
              ".........",
              ".........",
              "..NnBBBBT.",
              ".NnBDBBDBT",
              "KKNGBDBBDW",
              "kCwwwwwww."],
}
GCOL = {'K': '#16121C', 'C': '#E8C48C', 'N': '#DCC294', 'n': '#7E6252', 'B': '#7A6A62', 'D': '#3E323A',
        'W': '#C4B09A', 'G': '#A89888', 'T': '#1E1824', 'k': '#16121C'}


def goose_plan(P, who):
    """(column offset, pose name) for goose `who`: 0 the near one, which dips; 1 the far one, which wades a step."""
    if who == 0:
        if 8 <= P <= 9 or 16 <= P <= 17:
            return 0, 'low'
        if 10 <= P <= 15:
            return 0, 'dip'
        return 0, 'stand'
    if 19 <= P <= 20:
        return -1, 'wade'
    if 21 <= P <= 26:
        return -2, 'stand'
    if 27 <= P <= 28:
        return -1, 'wade'
    return 0, 'stand'


def drip_and_rings(f, L, P, water):
    """The dipping goose's drip as it comes up, and the rings: where its bill met the water, and where the drop
    falls."""
    gx, gy = L['geese'][0]
    bill = (gx, gy)
    out = {}
    if P in (16, 17, 18):
        # the drop falls from the raised bill back to the water
        y = gy - 3 + (P - 16) * 1.5
        q = (gx, int(round(y)))
        if P < 18:
            f[q] = '#F4FCFF'
    for start, (cx, cy) in ((10, bill), (18, (gx, gy))):
        age = P - start
        if 0 <= age < 6:
            r = 1.0 + 1.2 * age
            a = 0.6 * (1 - age / 6)
            for ang in range(0, 360, 6):
                q = (int(round(cx + r * math.cos(math.radians(ang)))),
                     int(round(cy + 0.35 * r * math.sin(math.radians(ang)))))
                if q in water:
                    out[q] = max(out.get(q, 0), a)
    for q, a in out.items():
        f[q] = mix(f[q], '#E6F2EE', round(a * 4) / 4)


def egret(f, L):
    ex, ey = L['egret']
    rows = [".cW...",
            "yWW...",
            "..W...",
            "..WWWW",
            "...bbb",
            "...l.l"]
    col = {'W': '#FFFBF0', 'c': '#F2D49A', 'b': '#9CA8C4', 'y': '#F2B640', 'l': '#3C3A4A'}
    pk.sprite(f, ex, ey - len(rows) + 1, rows, col)


# ---- composing

_CACHE = {}


def setup_land(L, art):
    if art not in _CACHE:
        _CACHE[art] = build_land(L, art)
    return _CACHE[art]


def setup_plan(L, art):
    if ('plan', art) not in _CACHE:
        _CACHE[('plan', art)] = floor_plan(L)
    return _CACHE[('plan', art)]


def frame(k, art):
    P = pose(k)
    t = P / POSES
    L = ART if art else FACE
    land = setup_land(L, art)
    up = upper(L, land, art, t)
    f = dict(up)
    water = floor(f, L, up, P, art)
    egret(f, L)
    drip_and_rings(f, L, P, water)
    # leaves and geese, back to front by where they stand in the water
    things = [(by, 'leaf', i) for i, (bx, by, *_r) in enumerate(L['leaves'])]
    things += [(L['geese'][w][1], 'goose', w) for w in (0, 1)]
    for _, kind, i in sorted(things):
        if kind == 'leaf':
            bx, by, W, lean, stem, tilt, seed = L['leaves'][i]
            nod = gust(bx, P)
            draw_leaf(f, (bx, by), W, lean, stem, tilt, nod, seed)
        else:
            geese_one(f, L, P, water, i)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def geese_one(f, L, P, water, who):
    gx, gy = L['geese'][who]
    dx, kind = goose_plan(P, who)
    rows = GOOSE[kind]
    x0, y0 = gx + dx, gy - len(rows) + 1
    for i in range(2, 8):                                          # the body's reflection, short and dark
        for j in (1, 2):
            q = (x0 + i, gy + j)
            if q in water and q in f:
                f[q] = mix(f[q], '#2A3036', 0.35 if j == 1 else 0.18)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = (x0 + i, y0 + j)
            if not (0 <= q[0] < N and 0 <= q[1] < N):
                continue
            if ch == 'w':
                if q in f:
                    f[q] = mix(f[q], '#3E4A52', 0.45)
            elif ch in GCOL:
                f[q] = GCOL[ch]


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'valley')


KEYS = [0, 9, 13, 18, 22, 27, 31, 37]


def moments():
    """Eight moments of each version, at 8x, and at 1x and 2x together."""
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        folder = os.path.join(pk.DESIGNS, SLUG)
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))


KEEP = [pk.stops_colour(SKY, y) for y in range(30)]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS[:4]
        sheet = Image.new('RGB', (len(ks) * 520 + len(ks) * 140, 520 * 2), (30, 30, 30))
        for col, k in enumerate(ks):
            for row, art in enumerate((True, False)):
                im = Image.new('RGB', (N, N))
                for p, c in frame(k, art).items():
                    im.putpixel(p, tuple(int(v) for v in pk.rgb(c)))
                sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
                sheet.paste(im, (len(ks) * 520 + col * 140, row * 520))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (len(ks) * 520 + col * 140, row * 520 + 200))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, skies={'clear afternoon': SKY}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
