"""delicate-arch-snow: Delicate Arch, the opener of the Utah series.

The picture. Late afternoon in winter, from the near side of the slickrock bowl. One freestanding arch of red-orange
sandstone stands huge on the bowl's rim. Its left leg is slim: a bulging foot, a narrow waist a little under half-way
up, then the shoulder. Its right leg is broad, slopes outward all the way down and ends in a wide stepped base. A flat
slab lies across the top like a cap and overhangs at the right, and the opening is a leaning, pointed oval. The sun is
low on the right, so every edge that faces it is gold and the left sides turn to violet. Level beds and a few dark
joints cross the rock. Snow lies in broken runs on the slab, on the ledges and on the stepped base, and in drifts on the
salmon slickrock, warm white in the sun and blue in the shade. Under a deep blue sky the snowy La Sal Mountains stand
beside the arch and framed in its opening, behind a low line of red mesas, and one snow-capped juniper holds the near
corner.

Something alive. A raven comes over the mountains from the left, goes behind the slim leg, appears in the opening, and
leaves in front of the broad leg, nearer and larger: it has flown through. While it is away, warmer light climbs the
arch and eases, spindrift streams off the summit in the opening, and a pinch of snow slides from a ledge of the broad
leg down to its base and later gathers again.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the raven in the opening, against the sky.

The face. The arch is drawn again for the lower half, whole, its top at row 28, and the clock and the date sit on
still sky. The art version fills the panel with it.

The series' ramps are the ut_ ones below. Behind the text (rows 4-25) the sky stays at or under SKY_TEXT_MAX of
ut_sky, or DAWN_TEXT_MAX of ut_dawn, which keeps both text colours at 4.5:1 or better.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'delicate-arch-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Delicate Arch", "category": "nature",
        "description": "Snow rests on the ledges of Delicate Arch, the white La Sal Mountains shine behind it, and a "
                       "raven flies right through. #utah #delicatearch #pixelart"}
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
    # snow: blue-violet in shade (2-5), lilac at the edge (6), warm white in the sun (8-10)
    'ut_snow': pk.make_ramp(['#363C80', '#5A68B4', '#8698D8', '#BCC4EC', '#F0DEE4', '#FFF2E0', '#FFFCF2']),
    # juniper and pinyon: blue-green dark to olive in the sun
    'ut_juniper': pk.make_ramp(['#0A1E2C', '#14363A', '#235040', '#447048', '#7E9A54', '#C0C878']),
    # a desert river: bottle green to a pale jade shine
    'ut_water': pk.make_ramp(['#0A2C3C', '#10504C', '#1E7860', '#4CA47C', '#98D0A0', '#E4F4C8']),
    # distance: violet-blue hills to pale lilac haze
    'ut_far': pk.make_ramp(['#2A2C6C', '#444A94', '#6A70B4', '#9498CC', '#BCBCE0', '#E4DCEE']),
})
# The highest steps allowed behind the text for 4.5:1 (checked in __main__).
SKY_TEXT_MAX, DAWN_TEXT_MAX = 4.4, 3.6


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
        return [(0, ramp('ut_sky', 0.8)), (10, ramp('ut_sky', 1.4)), (18, ramp('ut_sky', 3.1)), (25, ramp('ut_sky', 5.0)),
                (34, ramp('ut_sky', 6.0)), (42, ramp('ut_sky', 7.4)), (63, ramp('ut_sky', 8))]
    return [(0, ramp('ut_sky', 1.0)), (14, ramp('ut_sky', 2.2)), (25, ramp('ut_sky', 3.5)), (34, ramp('ut_sky', 5)),
            (46, ramp('ut_sky', 7.2)), (63, ramp('ut_sky', 8))]


# ---- the La Sal Mountains and the red mesas before them

SUMMITS = {True: [(-3, 35), (5, 31.5), (11, 35), (20, 35), (30, 31), (37, 35), (44, 33), (52, 32.5), (58, 29.5), (66, 34)],
           False: [(-2, 43), (6, 39.5), (13, 43), (22, 46), (30, 45), (37, 46.5), (48, 43.5), (56, 38.5), (63, 42)]}
MOUNT_FOOT = {True: 44, False: 51}


def mountains(im, art):
    """A jagged range from its summits: sunlit right faces, blue left ones, spurs that fan out below."""
    s, foot = SUMMITS[art], MOUNT_FOOT[art]
    for x in range(N):
        def crest(m):
            away = abs(x - m[0])
            rough = 1.7 * (float(vn(x, m[0], 1.5, 4)) - 0.4) if away >= 2 else 0
            return m[1] + away * (0.78 if x > m[0] else 0.95) + rough
        own = min(s, key=crest)
        top = int(round(crest(own)))
        for y in range(max(0, top), foot + 1):
            down = y - own[1]
            # the main ridge wanders down from the summit, toward us and a little to the left
            ridge = own[0] + 1.3 * math.sin(down * 0.8 + own[0]) * min(1, down / 4) - 0.10 * down
            side = x + 0.5 - ridge
            bearing = side / (down + 3.0)                       # constant along a spur
            spur = float(vn(bearing * 7.5 + 1.7 * own[0], down * 0.16, 1.0, 7))
            if side >= 0:
                st = 9.2 if spur > 0.52 else 6.2 if spur > 0.42 else 3.4
            else:
                st = 2.4 if spur < 0.44 else 3.8 if spur < 0.72 else 8.0
            haze = 0.55 * float(ease((y - foot + 4) / 5))
            im[y, x] = arr(ramp('ut_snow', st)) * (1 - haze) + arr(ramp('ut_far', 3.0)) * haze


MESAS = {True: [(0, 44), (5, 44), (6, 43), (13, 43), (14, 45), (23, 45), (24, 44), (33, 44), (34, 45), (41, 45),
                (42, 43), (55, 43), (56, 42), (61, 42), (62, 44), (64, 44)],
         False: [(0, 51), (4, 51), (5, 50), (12, 50), (13, 52), (25, 52), (26, 51), (33, 51), (34, 52), (49, 52),
                 (50, 50), (58, 50), (59, 51), (64, 51)]}


def mesas(im, art):
    """A low band of red cliffs between the mountains and the bowl: a pale cap, a lit wall, a violet foot."""
    p = MESAS[art]
    for x in range(N):
        top = int(round(np.interp(x, [a for a, _ in p], [b for _, b in p])))
        for j in range(0, 14):
            if top + j >= N:
                break
            wall = 5.2 + 1.3 * (float(vn(x, 0, 2.3, 21)) > 0.5) if j else 7.4
            st = wall if j < 3 else 2.6 if j < 5 else 3.6
            im[top + j, x] = arr(ramp('ut_rock', st)) * 0.72 + arr(ramp('ut_far', 2.4)) * 0.28


# ---- the arch

# its outline, clockwise from the foot of the left leg: outer edge up and over, then the opening back down. The left leg
# is slim, a bulging foot under a narrow waist; the right one is broad and slopes outward to a stepped base; a flat slab
# lies on the shoulder between them and overhangs at the right.
OUTER = {True: [(7.6, 48.6), (6.4, 45.4), (6.2, 41), (6.8, 37), (8.8, 33.4), (11, 30.4), (10.8, 27.4), (9.8, 24),
                (11, 19.6), (13.4, 15), (16.8, 10.6), (19.6, 7.4), (19, 3.8), (19.8, 2.8), (27, 2), (35, 3.2),
                (41.6, 4.4), (42.2, 5.2), (41.8, 8.2), (39.8, 9.2), (42.8, 13), (44.2, 17), (48.2, 19.4),
                (50.8, 23.5), (51.6, 28), (53, 32.8), (55.4, 35), (56.4, 42), (56.4, 46), (59.6, 46.4),
                (59.8, 49.6), (62.2, 50.2), (62.6, 55)],
         False: [(14.1, 56.4), (13.3, 54.4), (13.2, 51.8), (13.6, 49.4), (15.4, 47.2), (16.9, 45.4), (16.7, 43.6),
                 (16.1, 41.6), (16.9, 39), (18.5, 36.2), (20.7, 33.6), (22.6, 31.6), (22.2, 29.5), (22.7, 28.9),
                 (27.9, 28.4), (33.2, 29.1), (37.6, 29.8), (38, 30.3), (37.7, 32.1), (36.4, 32.7), (38.4, 35),
                 (39.3, 37.4), (41.6, 38.8), (43.3, 41.3), (43.9, 44), (44.8, 46.9), (46.4, 48.2), (47.1, 52.4),
                 (47.1, 54.8), (49.2, 55), (49.3, 57), (50.9, 57.3), (51.2, 60.2)]}
INNER = {True: [(31.6, 55), (32.2, 51.6), (34.4, 50.4), (34.4, 46), (36, 41), (37.4, 35), (38, 30), (37.2, 25.5),
                (35.2, 21), (32.4, 17), (29, 14.8), (25.6, 15.6), (22.4, 19), (20, 23.4), (17.8, 27), (17, 29.8),
                (17.6, 32), (19.6, 35), (20.6, 39), (20, 43.6), (20.2, 49)],
         False: [(31, 60.2), (31.4, 58.2), (32.8, 57.4), (32.8, 54.8), (33.9, 51.8), (34.8, 48.2), (35.2, 45.2),
                 (34.7, 42.5), (33.4, 39.8), (31.5, 37.4), (29.2, 36.1), (27, 36.6), (24.8, 38.6), (22.8, 41.2),
                 (21.4, 43.4), (20.9, 45.1), (21.2, 46.4), (23.6, 48.2), (24.2, 50.6), (23.8, 53.4), (24, 56.6)]}
# the joints that cross it, as lines of dark: under the slab, at the waist, across the broad leg, above its base
JOINTS = {True: [[(19, 7), (27, 7), (35, 8), (40, 9)], [(11, 30), (16, 29)], [(36, 22), (41, 20), (47, 20)],
                 [(37, 34), (45, 33), (53, 34)], [(34, 46), (45, 46), (57, 47)]],
          False: [[(22, 31), (30, 32), (36, 32)], [(17, 45), (20, 45)], [(34, 40), (40, 39)], [(35, 47), (44, 47)],
                  [(33, 55), (47, 55)]]}
FEET = {True: ((26, 46), (64, 52)), False: ((27, 55), (64, 58.5))}     # up to which column, from which row it meets the ground
SUN = np.array([0.80, -0.36, 0.48])             # toward the sun: low on the right, a little behind us


def spline(pts, n=8):
    """A smooth line through points (Catmull-Rom)."""
    p = np.array([pts[0]] + pts + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


def inside(px, py, ring):
    got = np.zeros(px.shape, bool)
    for (ax, ay), (bx, by) in zip(ring, np.roll(ring, -1, axis=0)):
        if ay != by:
            got ^= ((ay > py) != (by > py)) & (px < ax + (bx - ax) * (py - ay) / (by - ay))
    return got


def beds(x, y, art):
    """The level beds of the rock: which bed each place is in (-1..1, hard to soft), and how near its lower seam."""
    z = 1.0 if art else 0.66
    h = (y + 0.07 * x + 1.2 * z * (vn(x, y, 9 * z, 31) - 0.5)) / z
    edges = np.array([-9, 6.4, 8.2, 12.6, 16.8, 19.2, 24.6, 27.0, 31.8, 36.2, 38.4, 43.6, 46.2, 50.8, 99])
    if not art:
        edges = np.array([-9, 46.6, 50.4, 55.6, 58.6, 65.2, 68.4, 75.0, 80.0, 84.6, 88.4, 99])
    i = np.clip(np.searchsorted(edges, h.ravel()) - 1, 0, len(edges) - 2).reshape(h.shape)
    soft = _hash(i.astype(float), 0.0, 33) * 2 - 1
    return soft, edges[i + 1] - h


def arch(art, sub=4):
    """The arch's tone per pixel: {on, step}. A solid lit by its own edges: gold where it faces the sun, violet where
    it turns away, its beds level across it."""
    o = (np.arange(N * sub) + 0.5) / sub
    px, py = np.meshgrid(o, o)
    ring = np.vstack([spline(OUTER[art]), spline(INNER[art])])
    # harder beds jut, softer ones are cut back: shift the sampled place sideways, away from the limb's middle
    soft, seam = beds(px, py, art)
    z = 1.0 if art else 0.7
    jx = (0.75 * (vn(px * 0.3, py, 1.5 * z, 35) - 0.5) * 2 - 0.45 * soft * np.sign(px - 30)) * z
    jy = 0.5 * z * (vn(px, py * 0.3, 2.2 * z, 36) - 0.5) * 2
    on = inside(px + jx, py + jy, ring)
    best = np.full(px.shape, 1e9)
    nx, ny = np.zeros(px.shape), np.zeros(px.shape)
    dense = np.vstack([ring + (np.roll(ring, -1, axis=0) - ring) * t for t in (0, 0.5)])
    (split, left), (_, right) = FEET[art]                       # the feet are no edge: they meet the rock
    dense = dense[dense[:, 1] < np.where(dense[:, 0] < split, left, right)]
    for qx, qy in dense:
        d = (px - qx) ** 2 + (py - qy) ** 2
        m = d < best
        best = np.where(m, d, best)
        nx, ny = np.where(m, qx - px, nx), np.where(m, qy - py, ny)
    d = np.sqrt(best) + 1e-6
    out_of = ~inside(px, py, ring)                              # a jutting bed faces outward too
    nx, ny = np.where(out_of, -nx, nx), np.where(out_of, -ny, ny)
    roll = np.clip(1 - d / (5.0 * z), 0, 1) ** 0.8
    nx, ny = nx / d * roll, ny / d * roll
    # broad hollows and bosses, so that no limb is a smooth tube
    g = 0.6
    b = lambda x, y: 2.6 * vn(x, y * 1.3, 5.0 * z, 41) + 1.1 * vn(x, y, 2.4 * z, 42)      # noqa: E731
    nx = nx - 0.34 * (b(px + g, py) - b(px - g, py)) / (2 * g)
    ny = ny - 0.30 * (b(px, py + g) - b(px, py - g)) / (2 * g)
    nz = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0.05, 1))
    ln = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    lit = (nx * SUN[0] + ny * SUN[1] + nz * SUN[2]) / ln / np.linalg.norm(SUN)
    step = 1.8 + 6.9 * np.clip(lit, -0.12, 1) + 0.95 * soft
    step = np.where(seam < 0.8, step - 1.9, step)
    out_on, out = np.zeros((N, N), bool), np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            m = on[y * sub:y * sub + sub, x * sub:x * sub + sub]
            out_on[y, x] = m.mean() >= 0.5
            if out_on[y, x]:
                out[y, x] = step[y * sub:y * sub + sub, x * sub:x * sub + sub][m].mean()
    for y in range(N - 1):                                      # no lone pixel stands up from the top
        for x in range(1, N - 1):
            if out_on[y, x] and not (out_on[y, x - 1] or out_on[y, x + 1]):
                out_on[y, x] = False
    for path in JOINTS[art]:
        for a, b in zip(path, path[1:]):
            for x, y in pk.line(*a, *b):
                if out_on[y, x]:
                    out[y, x] = min(out[y, x], max(1.6, out[y, x] - 1.9))
    return out_on, whole(np.clip(out, 0.8, 9.4))


# ---- the slickrock bowl

RIM = {True: [(-1, 49.5), (8, 48.6), (16, 49.6), (27, 51.4), (38, 52.0), (47, 50.8), (56, 49.8), (64, 47.6)],
       False: [(-1, 56.4), (8, 55.4), (16, 56.0), (26, 57.6), (37, 58.0), (46, 57.0), (55, 56.4), (64, 54.6)]}


def rim_row(art, x):
    return np.interp(x, [p[0] for p in RIM[art]], [p[1] for p in RIM[art]])


# the slickrock's lips: long curves that sweep from the right down into the bowl on the left, each the edge of a swell
LIPS = {True: [[(64, 50.6), (54, 53.6), (42, 56.4), (28, 58.6), (14, 60.6), (0, 64)],
               [(64, 80), (27, 64), (19, 61.6), (10, 59.4), (0, 57.6)]],
        False: [[(64, 57.0), (54, 59.6), (42, 61.4), (28, 62.6), (14, 64.4), (0, 67)]]}
# the snow in the lee of the rim and of each lip: which edge (0 the rim), from, to, how deep
DRIFTS = {True: [(0, -3, 8, 2.6), (0, 28, 40, 1.8), (0, 57, 66, 1.6), (1, 29, 46, 3.2), (1, 52, 60, 1.4), (2, 0, 10, 2.4)],
          False: [(0, -3, 12, 2.4), (0, 28, 37, 1.5), (0, 50, 60, 1.6), (1, 24, 46, 2.2), (1, 55, 66, 2.6)]}
# where the feet throw their shadows: the right edge of each, its length to the left
SHADOWS = {True: [(35, 14), (8, 10)], False: [(33, 10), (15, 12)]}


def ground(im, art):
    """The near rock: smooth salmon swells that sweep down into the bowl, each with a sunlit lip and a rosier slope
    under it, the feet's violet shadows, and drifts of snow in the lee of the lips."""
    rim = np.round(rim_row(art, XX))
    edges = [rim] + [np.round(np.interp(XX, [a for a, _ in lip[::-1]], [b for _, b in lip[::-1]])
                              + 1.2 * (vn(XX, 0 * XX, 6, 54 + i) - 0.5)) for i, lip in enumerate(LIPS[art])]
    on = YY >= rim
    s = np.zeros((N, N))
    for i, e in enumerate(edges):
        down = YY - e
        slope = 5.3 - 0.3 * i - 0.36 * np.minimum(down, 7) + 0.9 * (vn(XX + 2 * YY, 3 * YY, 10, 51 + i) - 0.5)
        slope = np.where(down < 1, 7.2, slope)
        s = np.where(down >= 0, slope, s)
    for right, long in SHADOWS[art]:
        u = (right - XX) / long
        dark = (u > -0.1) & (u < 1) & (np.abs(YY - rim - 1.0 - 1.2 * (1 - u)) < 1.7 * (1 - 0.6 * np.clip(u, 0, 1)))
        s = np.where(dark, 2.6, s)
    im[on] = colours('ut_pink', whole(s))[on]
    for which, x0, x1, deep in DRIFTS[art]:
        down = YY - edges[which]
        t = np.clip((XX - x0) / (x1 - x0), 0, 1)
        thick = deep * np.sqrt(np.sin(math.pi * t)) * (0.72 + 0.6 * vn(XX, 0 * XX, 2.6, 60 + int(x1)))
        for i in range(which + 1, len(edges)):                  # a nearer swell hides it
            down = np.where(YY >= edges[i], -1, down)
        lie = on & (XX >= x0) & (XX <= x1) & (down >= 0) & (down < np.round(thick))
        st = np.where((down >= 1) & (down >= np.round(thick) - 1), 4.6, 8.8)
        im[lie] = colours('ut_snow', st)[lie]
    return on


# ---- snow on the arch

# broken runs along its top: first and last column, how deep
CAPS = {True: [(20, 27, 2), (30, 36, 2), (39, 41, 1), (46, 47, 1), (57, 59, 1), (60, 61, 1)],
        False: [(23, 27, 1), (30, 34, 1), (41, 42, 1), (47, 48, 1)]}
# runs on its ledges, as the row of each column from the first on; a ledge tilts, steps and thins out
LEDGES = {True: [(39, [20, 20, 21, 21, 21, 22], 2), (15, [34, 34, 35, 35], 1),
                 (38, [48, 48, 47, 47, 47, 47, 48, 48, 48, 49], 2), (52, [47, 47, 48, 48, 48], 1)],
          False: [(36, [40, 40, 41, 41], 1), (20, [48, 48, 49], 1), (37, [56, 56, 56, 57, 57, 57], 1)]}
SLIDE = {True: (39, 44, 21), False: (36, 39, 41)}               # the ledge that lets go: columns, row


def snow_on(L, art):
    """Where the arch's snow lies, {(x, y): (step of ut_snow, belongs to the ledge that lets go)}; the rock under each
    run is darkened, as the shade of a ledge."""
    on, step, out = L['arch'], L['step'], {}
    for x0, x1, deep in CAPS[art]:
        for x in range(x0, x1 + 1):
            top = int(np.argmax(on[:, x]))
            d = deep if x0 < x < x1 else 1
            for j in range(d):
                out[(x, top + j)] = (9.2 if j == 0 else 5.2, False)
            step[top + d, x] = max(1.0, step[top + d, x] - 1.5)
    for x0, rows, deep in LEDGES[art]:
        for i, row in enumerate(rows):
            x = x0 + i
            if not on[row, x]:
                continue
            sun = step[row, x] > 3.6
            d = deep if 0 < i < len(rows) - 1 else 1
            for j in range(d):
                if on[row + j, x]:
                    out[(x, row + j)] = ((9.2 if sun else 4.4) if j == 0 else 5.2, x0 == SLIDE[art][0])
            if on[row + d, x]:
                step[row + d, x] = max(1.0, step[row + d, x] - 2.6)
    return out


# ---- what moves

# The raven, flying to the right, seen a little from below: k blue-black, b the gloss on a wing, n the heavy bill.
RAVEN = {
    'near': {
        'up': ['kk.....kk..',
               'kkk...kkk..',
               '.kkk..kkk..',
               '..kkbkkk...',
               '..kkkkkkkk.',
               'k..kkkkkknn',
               'kkkkkkkk.n.',
               '.kk........'],
        'half': ['k..........',
                 'kkk........',
                 '.kkkk..kk..',
                 '..kkkbkkkk.',
                 '...kkkkkknn',
                 '.kkkkkkk.n.',
                 'kkk.kkk....',
                 '.....kk....'],
        'down': ['......kkk..',
                 'kk..kkkkknn',
                 '.kkkkkkkkn.',
                 '...kkkkkk..',
                 '...kkbk.k..',
                 '..kkk......',
                 '..kk.......',
                 '.k.........']},
    'far': {
        'up': ['kk...k...',
               '.kk.kkk..',
               '.kkbkk...',
               '..kkkkkk.',
               'k.kkkkknn',
               'kkkkkk...'],
        'half': ['kk.......',
                 '.kkk.kk..',
                 '..kbkkkk.',
                 '..kkkkknn',
                 'kkkkkk...',
                 'k..kk....']}}
INK = {'k': '#16132E', 'b': '#38427E', 'n': '#0E0C20'}
BEAT_OF_WINGS = {'near': ['half', 'up', 'half', 'down'], 'far': ['half', 'up', 'half', 'up']}
BODY = {'near': {'up': 5, 'half': 4, 'down': 2}, 'far': {'up': 4, 'half': 3}}       # the body's row
# its way, pose by pose from frame 0: (pose, column of its middle, row of its body)
WAY = {True: [(-9, -7, 28), (0, 27, 26), (11, 72, 25)],
       False: [(-9, -7, 42), (0, 28, 43), (4, 43, 42), (12, 72, 38)]}


def raven(im, art, p, front):
    """The raven at pose p: behind the arch until the middle of the opening, before it from there on."""
    u = p if p <= 15 else p - BEATS
    w = WAY[art]
    if not w[0][0] <= u <= w[-1][0] or front != (u >= 1):
        return
    x = int(round(np.interp(u, [a[0] for a in w], [a[1] for a in w])))
    y = int(round(np.interp(u, [a[0] for a in w], [a[2] for a in w])))
    size = ('far' if u < -3 else 'near') if art else ('far' if u < 3 else 'near')
    act = BEAT_OF_WINGS[size][u % 4]
    rows = RAVEN[size][act]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            yy, xx = y - BODY[size][act] + j, x - len(row) // 2 + i
            if ch in INK and 0 <= xx < N and 0 <= yy < N:
                im[yy, xx] = arr(INK[ch])


def climb(p, art):
    """Warmer light climbing the arch while the raven is away: how many steps it lifts each row at pose p."""
    top, foot = (3, 55) if art else (28, 60)
    late = 5.0 * (foot - YY) / (foot - top)                    # poses later, the higher the row
    u = (p - 9 - late) / 14.0
    return 1.15 * np.where((u > 0) & (u < 1), 0.5 - 0.5 * np.cos(2 * math.pi * u), 0)


SUMMIT = {True: (30, 31), False: (30, 45)}


def spindrift(im, art, p, hide):
    """A thin plume off the summit in the opening, streaming to the left and up, thickening and thinning once a loop."""
    sx, sy = SUMMIT[art]
    z = 1.0 if art else 0.75
    for x in range(sx - 9, sx + 1):
        far = (sx - x) / z
        for y in range(sy - 5, sy + 2):
            off = (sy - 0.24 * far - y) / (0.55 + 0.13 * far)
            a = 0.75 * math.exp(-off * off) * max(0, 1 - far / 9.5)
            u = (p - 8 - 0.55 * far) / 15.0
            a *= 0.5 - 0.5 * math.cos(2 * math.pi * u) if 0 < u < 1 else 0
            if a > 0.05 and not hide[y, x]:
                im[y, x] += (arr('#F4F6FF') - im[y, x]) * a


LET_GO, GROW = 13, (23, 30)                                     # the poses in which the ledge's snow falls and returns


def slide(im, art, p):
    """A pinch of snow slips off its ledge, falls down the leg in three loose crumbs and bursts softly at the foot."""
    x0, x1, row = SLIDE[art]
    u = p - LET_GO
    foot = 46 if art else 55
    if u < 0:
        return
    y = row + 1 + (1.2 if art else 1.0) * u + 0.55 * u * u
    mid = (x0 + x1) // 2 + 1
    if y < foot - 1:
        for dx, dy, c in ((0, 0, 9.4), (1, 0, 8.6), (0, 1, 8.8), (1, 1, 7.4), (-1, -2, 7.0), (1, -3, 6.4)):
            yy = int(round(y)) + dy
            if row + 1 < yy < foot + 1:
                im[yy, mid + dx] = arr(ramp('ut_snow', c))
        return
    v = next(i for i in range(40) if row + 1 + (1.2 if art else 1.0) * (u - i) + 0.55 * (u - i) ** 2 < foot - 1) - 1
    if v < 5:
        for dx, dy in ((-2, 1), (-1, 0), (0, 1), (0, 0), (1, 0), (1, 1), (2, 1), (3, 1), (1, -1)):
            q = (foot + dy, mid + dx)
            im[q] += (arr(ramp('ut_snow', 8.4)) - im[q]) * max(0, 0.85 - 0.2 * v - 0.08 * abs(dx))


# a small wind-bent juniper at the bowl's edge: d, m, l its dark, middle and sunlit green, s snow, u its blue shade,
# t the twisted trunk
JUNIPER = ['.....sss....',
           '...usssml...',
           '..dmmmmlls..',
           '.usssdmmssl.',
           'dmmmmddmmmll',
           'ddmmdddmmml.',
           '.dddd.ddmm..',
           '...dtt.dd...',
           '....ttd.....',
           '....dtt.....']
BUSH = {True: (1, 53), False: (0, 54)}                         # its left column and top row


def juniper(im, art):
    ink = {'d': ramp('ut_juniper', 1.6), 'm': ramp('ut_juniper', 4.0), 'l': ramp('ut_juniper', 7.0),
           's': ramp('ut_snow', 9.0), 'u': ramp('ut_snow', 4.4), 't': ramp('ut_rock', 1.6)}
    x0, y0 = BUSH[art]
    for j, row in enumerate(JUNIPER):
        for i, ch in enumerate(row):
            if ch in ink and x0 + i < N and y0 + j < N:
                im[y0 + j, x0 + i] = arr(ink[ch])


_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        mountains(im, art)
        mesas(im, art)
        ground(im, art)
        juniper(im, art)
        on, step = arch(art)
        L = dict(im=im, arch=on, step=step)
        L['snow'] = snow_on(L, art)
        _STILL[art] = L
    return _STILL[art]


def frame_at(p, art):
    L = still(art)
    im = L['im'].copy()
    spindrift(im, art, p, np.zeros((N, N), bool))
    raven(im, art, p, False)
    up = climb(p, art)
    im[L['arch']] = colours('ut_rock', np.minimum(L['step'] + up, 9.6))[L['arch']]
    for (x, y), (st, loose) in L['snow'].items():
        c = arr(ramp('ut_snow', st))
        if loose and p >= LET_GO:                               # bare, then whitening again
            back = float(ease((p - GROW[0]) / (GROW[1] - GROW[0])))
            c = im[y, x] * (1 - back) + c * back
        im[y, x] = c
    slide(im, art, p)
    raven(im, art, p, True)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'arch')


if __name__ == '__main__':
    skies = {'day': sky_stops(False)[:4],                       # and the series' limits, for the designs that follow
             'ut_sky up to its limit': [(0, ramp('ut_sky', 0)), (25, ramp('ut_sky', SKY_TEXT_MAX)), (63, ramp('ut_sky', 4))],
             'ut_dawn up to its limit': [(0, ramp('ut_dawn', 0)), (25, ramp('ut_dawn', DAWN_TEXT_MAX)),
                                         (63, ramp('ut_dawn', 4))]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
