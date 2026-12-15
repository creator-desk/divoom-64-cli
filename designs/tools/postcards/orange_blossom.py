"""orange-blossom: Orange Blossom, a grove of the Florida series.

The picture. A warm, clear March morning in a Florida orange grove. We look down a pale sandy lane between two rows
of orange trees that run together toward a low horizon. The trees are dense round crowns nearly down to the weeds,
each in the shade of the one before it and hazier with distance, flecked with blossom and fruit. The sun is low on
the left: the right row's lane side is lit, the left row's is in shade, and the left row's long soft shadows lie
across the lane, broken by gaps and dappled through the leaves. Under the right row stands a line of beehives,
stacked boxes in old paint (aqua, white, butter, rose), each with a flat pale lid and a low dark slot. One near
branch reaches in from the left, heavy with oranges half hidden by glossy leaves and with white five-petalled
blossom. Fallen petals lie on the sand. No people, no signs, no lettering.

Something alive. The near branch dips and rises, more at its tip; petals let go and swing down to the sand; the
light on the lane and the trees shifts with the same breath of wind; bees work the flowers; and before the hives
amber specks come and go on slow loops of their own.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the branch at rest, a bee at each end of it. A breath of
wind sinks the branch (DIP) and lets the petals go (PETALS); the outer bee leaves its flower for the hives, another
comes from the hives to take its place, and the inner bee visits the next flower and comes back (`bees_at`). Then
everything is as in frame 0. The branch's leaves, fruit and flowers are fixed crisp shapes (`stamp`) that move by
whole rows; nothing turns. A flower's heart is an uneven 2 x 2, because a round one this small is a plus sign, and a
bee sits on a flower's outer edge, because over the heart it makes a face.

The ground plan is in metres (`spot`), so trees, hives and shadows share one perspective. The series' sky, bark and
text pair are Manatee Spring's; this picture adds the fl_grove_ ramps.

The face. The clock and the date sit on the still morning sky; the branch comes in below row 26, the tall near tree
keeps to the right, and nothing changes at x 10-54 above row 28. The art version raises the lane and lets a larger
branch cross the sky.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'orange-blossom'
FRAMES, SPEED = 48, 200
META = {"title": "Orange Blossom", "category": "nature",
        "description": "A sandy lane runs between rows of orange trees in white blossom, bees working the flowers of "
                       "a near branch heavy with fruit, a row of beehives under the trees. "
                       "#florida #oranges #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

pk.register_ramps({
    # the series' clear morning sky: deep azure overhead, a strong clear blue, paling to a soft aqua-white low down
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    # the series' bark: dark wet brown, grey-brown, a silvered pale grey
    'fl_bark': pk.make_ramp(['#1E1612', '#3A2C24', '#5C4A3C', '#7E6A58', '#A08C78', '#C2B2A0', '#E0D6C8']),
    # citrus leaves: deep glossy blue-green shade, a full green, a sunlit yellow-green
    'fl_grove_leaf': pk.make_ramp(['#06201C', '#0C3424', '#124A2A', '#1E6630', '#348436', '#5CA63E', '#92C650',
                                   '#CCE47C']),
    # oranges: russet in shade, a full warm orange, a golden lit side
    'fl_grove_orange': pk.make_ramp(['#7A2A10', '#B4440E', '#E0640C', '#F8860E', '#FFA426', '#FFC650', '#FFE89C']),
    # orange blossom: grey-green shade, cream, warm white
    'fl_grove_bloom': pk.make_ramp(['#7C8C74', '#AAB494', '#D2D4B4', '#EEEACE', '#FCF6E2', '#FFFEF6']),
    # the grove's pale sand: mauve-brown shade, warm buff, cream in the sun
    'fl_grove_sand': pk.make_ramp(['#5E4850', '#826866', '#AC8E80', '#D2B492', '#E8D2AA', '#F8E8C6', '#FFF8E4']),
    # the weeds and fallen leaves under the trees
    'fl_grove_turf': pk.make_ramp(['#16301E', '#2A4A26', '#4A6A30', '#78903E', '#AEBA5C', '#DCDC8C']),
    # the hives' old paint
    'fl_grove_aqua': pk.make_ramp(['#2C5A68', '#4A8A94', '#78BCBC', '#AEE0D8', '#E0F8F0']),
    'fl_grove_butter': pk.make_ramp(['#7A5A34', '#B48C48', '#E4BE68', '#FADE96', '#FFF4CC']),
    'fl_grove_white': pk.make_ramp(['#6A6C84', '#9A9CAC', '#CCCCCE', '#F0ECE0', '#FFFCF2']),
    'fl_grove_rose': pk.make_ramp(['#7A3A40', '#B4605C', '#E08E80', '#F6BCA8', '#FFE4D6']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- noise and arrays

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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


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
    x, y = int(x), int(y)
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


# ---- the ground plan, in metres: the eye EYE above the sand, the lane running away along z

EYE, FOCAL = 1.7, 50.0
ROW_X = 4.1                                   # the two rows of trees, left and right of the lane's middle
LAY = {True: dict(vx=29.0, hz=29.0), False: dict(vx=29.0, hz=36.0)}


def spot(art, x, h, z):
    """Where a point x to the right, h above the sand and z away falls on the panel."""
    L = LAY[art]
    s = FOCAL / z
    return L['vx'] + x * s, L['hz'] + (EYE - h) * s, s


def sky_stops(art):
    if art:
        return [(0, ramp('fl_sky', 2.0)), (9, ramp('fl_sky', 2.8)), (18, ramp('fl_sky', 4.6)),
                (25, ramp('fl_sky', 7.8)), (29, '#FFF0D2'), (63, '#FFF0D2')]
    return [(0, ramp('fl_sky', 1.5)), (8, ramp('fl_sky', 2.0)), (16, ramp('fl_sky', 2.6)), (25, ramp('fl_sky', 3.2)),
            (30, ramp('fl_sky', 6.2)), (34, ramp('fl_sky', 8.8)), (37, '#FFF0D2'), (63, '#FFF0D2')]


# ---- the trees

def tree(im, leafy, art, side, z, seed):
    """One orange tree: a dense round-topped crown nearly down to the sand, a dark body under some forty overlapping
    billows of leaves lit from the left, with fruit and blossom in uneven clusters, half hidden among the leaves."""
    rnd = np.random.RandomState(seed)
    cx, cy, s = spot(art, side * (ROW_X + rnd.uniform(-0.15, 0.15)), 1.75, z)
    rx, ry = 1.75 * s * rnd.uniform(0.94, 1.08), 1.62 * s * rnd.uniform(0.86, 1.12)
    cy += 1.62 * s - ry
    haze = min(0.55, 0.018 * max(0.0, z - 5))
    air = arr('#B4D4C4')
    sunny = 1.1 if side > 0 else -0.5                  # the right row's lane side faces the sun

    def lay(x, y, c, a=1.0):
        put(im, x, y, arr(c) + (air - arr(c)) * haze, a)

    base = 2.1 + 0.5 * sunny
    x0, x1 = int(cx - rx - 2), int(cx + rx + 2)
    y0, y1 = int(cy - ry - 2), int(cy + ry + 2)
    xs, ys = np.arange(max(0, x0), min(N, x1 + 1)), np.arange(max(0, y0), min(N, y1 + 1))
    if not len(xs):
        return
    lumps = [(cx, cy, rx * 0.84, ry * 0.86)]
    for k in range(46):
        a, q = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.uniform(0, 1))
        if k < 14:                                     # the crown's own edge, scalloped and uneven
            a, q = 2 * math.pi * (k + rnd.uniform(-0.3, 0.3)) / 14, 1.0
        r = rnd.uniform(0.17, 0.32)
        lumps.append((cx + math.cos(a) * q * rx * 0.82, cy + math.sin(a) * q * ry * 0.82, r * rx, r * ry))
    lumps[1:] = sorted(lumps[1:], key=lambda t: t[1])
    for y in ys:                                       # the crowns behind lie in this one's shade
        for x in xs:
            d = math.hypot((x + 0.5 - cx) / (rx + 1.5 + 0.12 * s), (y + 0.5 - cy) / (ry + 1.5 + 0.12 * s))
            if leafy[y, x] and d < 1.05:
                im[y, x] *= 0.62 + 0.3 * min(1.0, max(0.0, (z - 6) / 12.0))
    for y in ys:
        for x in xs:
            best = None
            for i, (bx, by, bw, bh) in enumerate(lumps):
                dx, dy = (x + 0.5 - bx) / bw, (y + 0.5 - by) / bh
                d = dx * dx + dy * dy
                if d < 1:
                    best = (i, dx, dy, d)
            if best is None:
                continue
            i, dx, dy, d = best
            gx, gy = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
            lit = -0.80 * gx - 0.70 * gy
            st = base + 2.9 * lit
            if i:
                st += 2.1 * (-0.6 * dx - 0.75 * dy) - 0.7 * d
            else:
                st -= 1.0
            st += 0.7 * (float(_hash(x, y, seed)) - 0.5)
            st -= 1.2 * max(0.0, gy - 0.5)
            lay(x, y, ramp('fl_grove_leaf', max(0.4, min(8.6, st))))
            leafy[y, x] = True
    def clear(x, y):
        """Away from the hives, so that nothing seems to sit on a lid."""
        return not any(x0 - 2 <= x <= x1 + 2 and y0 - 4 <= y <= y1
                       for x0, y0, x1, y1 in (hive_box(art, h[0]) for h in HIVES))

    def inside(x, y, most):
        return ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 < most and clear(x, y)

    taken = set()
    # the fruit, in twos and threes at uneven distances
    for _ in range(9 if s > 3 else 3):
        a, q = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.uniform(0.02, 0.75))
        bx, by = cx + math.cos(a) * q * rx, cy + math.sin(a) * q * ry
        for _ in range(rnd.randint(1, 4)):
            x, y = int(bx + rnd.normal(0, 0.34) * s), int(by + rnd.normal(0, 0.26) * s)
            near = {(x + i, y + j) for i in (-1, 0, 1, 2) for j in (-1, 0, 1, 2)}
            if not inside(x, y, 0.8) or near & taken:
                continue
            t = 5.4 + 1.2 * sunny
            spots = ((0, 0, 1.6), (1, 0, 0), (0, 1, -0.6), (1, 1, -2.4)) if s > 6.5 else ((0, 0, 0.6), (1, 0, -1.4))
            for n, (ox, oy, d) in enumerate(spots if s > 3.4 else spots[:1]):
                if n == 0 or rnd.rand() < 0.85:            # a leaf hides a corner of some
                    taken.add((x + ox, y + oy))
                    lay(x + ox, y + oy, ramp('fl_grove_orange', t + d), 1.0 if s > 3.4 else 0.6)
    # blossom: uneven drifts of small flecks, one to three pixels each, leaves showing between them
    for _ in range(20 if s > 3 else 6):
        a, q = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.uniform(0.05, 0.85))
        bx, by = cx + math.cos(a) * q * rx, cy + math.sin(a) * q * ry
        for _ in range(rnd.randint(2, 8) if s > 3 else 2):
            x, y = int(bx + rnd.normal(0, 0.34) * s), int(by + rnd.normal(0, 0.22) * s)
            near = {(x + i, y + j) for i in (-1, 0, 1, 2) for j in (-1, 0, 1)}
            if near & taken:
                continue
            fleck = [(x, y)]
            if s > 6 and rnd.rand() < 0.65:                # near: a flower of three pixels, its corner turned any way
                i, j = rnd.choice([-1, 1]), rnd.choice([0, 1])
                fleck = [(x, y), (x + i, y), (x + i * j, y + 1)]
            elif s > 4 and rnd.rand() < 0.5:
                fleck.append((x + 1, y))
            for fx, fy in fleck:
                if inside(fx, fy, 0.88):
                    taken.add((fx, fy))
                    g = -0.5 * (fx - cx) / rx - 0.6 * (fy - cy) / ry - 0.9 * (fy > y)
                    lay(fx, fy, ramp('fl_grove_bloom', 6.0 + 2.0 * g + 0.8 * sunny), 1.0 if s > 3 else 0.5)


SEED = 444
TREES_Z = [6.0, 9.6, 13.4, 17.4, 21.8, 26.8, 32.6, 40.0, 50.0]


def rows_of_trees(im, art):
    leafy = np.zeros((N, N), bool)
    for i, z in reversed(list(enumerate(TREES_Z))):
        for side in (-1, 1):
            tree(im, leafy, art, side, z + (0.5 if side < 0 else 0), SEED + 7 * i + (side > 0))
    return leafy


# ---- the sand, and the light on it

def ground_xz(art):
    L = LAY[art]
    s = np.maximum(YY + 0.5 - L['hz'], 0.25) / EYE
    return (XX + 0.5 - L['vx']) / s, FOCAL / s, s


def sun_on_sand(art, sway):
    """How much sun each point of the ground gets, 0..1: the left row's long soft shadows lie across the lane toward
    us, broken by the gaps between the crowns and dappled by the light that comes through the leaves."""
    gx, gz, s = ground_xz(art)
    u = gz + 0.42 * gx + 0.10 * sway              # constant along a shadow
    gap = np.sin(2 * math.pi * (u - 0.7) / 2.95) - (0.6 if art else 0.3)
    ragged = vn(gx * 1.3 + 0.16 * sway, gz * 1.1, 1.0, 21) - 0.5
    fine = vn(gx + 0.1 * sway, gz * 0.6, 0.3, 27) - 0.5
    field = gap + 2.0 * ragged + 0.9 * fine + 0.10 * (gx + 1)
    sun = sstep((field + 0.22) / 0.4)
    return sun + (0.62 - sun) * sstep((gz - 8) / 14.0)        # far off, shade and sun run together


def ground(art, sway):
    gx, gz, s = ground_xz(art)
    sun = sun_on_sand(art, sway)
    grain = vn(gx, gz * 0.7, 0.5, 22) - 0.5
    # two faint wheel tracks in the lane
    track = np.exp(-((np.abs(gx + 0.1 * np.sin(gz * 0.6)) - 0.75) / 0.17) ** 2)
    st = (1.9 if art else 2.7) + (4.3 if art else 4.5) * sun + (0.3 + 0.5 * sun) * grain - 0.8 * track
    sand = ramp_img('fl_grove_sand', np.round(st * 2) / 2)
    edge = 1.35 if art else 1.6                                  # the weeds' ragged edge along the lane
    edge = edge + 0.7 * (vn(np.sign(gx) * 5, gz, 0.8, 23) - 0.5) + 0.35 * (vn(gx, gz, 0.25, 24) - 0.5)
    turf = np.round(2 * sstep((np.abs(gx) - edge) / 0.16)) / 2
    tst = 1.7 + (3.0 if art else 3.6) * sun + 2.2 * (vn(gx, gz * 0.6, 0.22, 25) - 0.5)
    img = lerp(sand, ramp_img('fl_grove_turf', np.round(tst * 2) / 2), turf)
    img = lerp(img, arr('#F4E4C0'), 0.5 * sstep((gz - 18) / 40.0))
    return img


# ---- the hives

HIVES = [(5.2, 'fl_grove_aqua'), (7.3, 'fl_grove_white'), (9.9, 'fl_grove_butter'), (13.2, 'fl_grove_rose')]
HIVE_X, HIVE_W, HIVE_H = 2.55, 0.82, 0.98


def hive_box(art, z):
    x0, y1, s = spot(art, HIVE_X, 0.0, z)
    x1, _, _ = spot(art, HIVE_X + HIVE_W, 0.0, z)
    _, y0, _ = spot(art, 0, HIVE_H, z)
    return int(round(x0)), int(round(y0)), max(int(round(x1)) - 1, int(round(x0)) + 1), int(round(y1)) - 1


def hives(im, art):
    """The beehives: stacked painted boxes on a low stand, each with a flat pale lid that juts out, a seam between
    its two boxes and a low dark slot for the bees, sunlit on the side toward the lane."""
    for z, name in reversed(HIVES):
        x0, y0, x1, y1 = hive_box(art, z)
        h, w = y1 - y0 + 1, x1 - x0 + 1
        for x in range(x0 + 1, x1 + 3):                       # its shadow on the turf, to the right
            put(im, x, y1 + 1, '#1C3020', 0.55)
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                st = 8.6 if x < x0 + max(1, w // 4) else 5.9
                put(im, x, y, ramp(name, st))
        if h >= 6:
            for x in range(x0, x1 + 1):                       # the seam between the boxes
                put(im, x, y0 + (h + 1) // 2, ramp(name, 3.4))
                put(im, x, y0 + 1, ramp(name, 4.0))
        for x in range(x0 - (1 if w > 4 else 0), x1 + (2 if w > 5 else 1)):      # the lid
            put(im, x, y0, ramp('fl_grove_white', 9.0 if x < x0 + w / 2 else 7.6))
        if w > 4:                                             # the slot and the stand
            for x in range(x0 + 1, x0 + 1 + (w + 1) // 2):
                put(im, x, y1 - 1, '#2A1C1C')
            for x in range(x0, x1 + 1):
                put(im, x, y1, ramp('fl_bark', 2.6))
        elif w > 2:
            put(im, x0 + 1, y1, '#3A2824')


# ---- the near branch: every leaf, orange and flower a fixed crisp shape, placed by whole pixels

_STAMPS = {}


def stamp(kind, *q):
    """A near shape as {(dx, dy): colour} about its own place, sampled 5 x 5 a pixel and kept crisp."""
    key = (kind,) + q
    if key in _STAMPS:
        return _STAMPS[key]
    out, ss = {}, 5
    R = {'leaf': lambda: q[1] / 2, 'fruit': lambda: q[0], 'flower': lambda: q[0]}[kind]() + 2
    for j in range(-int(R) - 1, int(R) + 2):
        for i in range(-int(R) - 1, int(R) + 2):
            hits = []
            for a in range(ss):
                for b in range(ss):
                    x, y = i + (a + 0.5) / ss - 0.5, j + (b + 0.5) / ss - 0.5
                    c = SHAPES[kind](x, y, *q)
                    if c is not None:
                        hits.append(c)
            if len(hits) >= ss * ss * 0.46:
                name = max({h[0] for h in hits}, key=lambda n: sum(h[0] == n for h in hits))
                st = [h[1] for h in hits if h[0] == name]
                out[(i, j)] = ramp(name, sum(st) / len(st))
    _STAMPS[key] = out
    return out


def leaf_at(x, y, ang, ln, tone):
    """A glossy pointed leaf, its middle at (0, 0): one half lit, the other in shade, a paler rib between."""
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    u, v = (x * c + y * s) / (ln / 2), -x * s + y * c
    v += 0.06 * ln * (1 - u * u) - 0.03 * ln
    if abs(u) >= 1:
        return None
    w = ln * 0.25 * (1 - abs(u) ** 2.2) ** 0.8 * (1 - 0.25 * u)
    if abs(v) > w:
        return None
    up = -v if c >= 0 else v                         # + the half that faces the sky
    st = tone + (1.5 if up > 0 else -0.9) + 0.5 * (1 - abs(u))
    if abs(v) < 0.34 and abs(u) < 0.8 and ln > 6:
        st = tone + 2.0
    return 'fl_grove_leaf', st


def fruit_at(x, y, r, tone):
    """An orange: a golden lit side up and left, russet low on the right, a soft bounce along its lowest edge."""
    d = math.hypot(x, y) / r
    if d >= 1:
        return None
    nz = math.sqrt(1 - d * d)
    lit = -0.52 * x / r - 0.58 * y / r + 0.62 * nz
    st = tone + 2.6 + 5.6 * max(-0.1, lit)
    if math.hypot(x + 0.36 * r, y + 0.40 * r) < 0.24 * r:
        st = 9.6
    return 'fl_grove_orange', st


def flower_at(x, y, r, turn, tone):
    """An orange blossom: five broad waxy petals round a small yellow heart, the lower ones a little shaded."""
    if -0.5 < x < 1.5 and -0.5 < y < 1.5:
        return ('fl_grove_orange', 7.6 if y < 0.5 else 5.4) if x < 0.5 or y > 0.5 else ('fl_grove_bloom', 6.4)
    x, y = x - 0.3, y - 0.3
    best = None
    for k in range(5):
        a = math.radians(turn + 72 * k)
        u, v = x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)
        e = ((u - 0.56 * r) / (0.47 * r)) ** 2 + (v / (0.31 * r)) ** 2
        if e < 1 and (best is None or e < best[0]):
            best = (e, tone + 0.9 * (-math.sin(a)) - 0.5 * math.cos(a) - (1.3 if v > 0.1 * r else 0))
    return best and ('fl_grove_bloom', best[1])


SHAPES = {'leaf': leaf_at, 'fruit': fruit_at, 'flower': flower_at}

# the branch's line, then what it carries, back to front: (kind, x, y, ...)
BOUGH = {
    True: [(-3, 5), (8, 7), (20, 10), (31, 12), (41, 16), (47, 21)],
    False: [(-3, 33), (5, 32), (12, 34), (19, 37), (25, 42), (28, 47)],
}
HANG = {
    True: [
        ('leaf', 3, 1, 200, 11, 4), ('leaf', 11, 1, 250, 9, 2.5), ('leaf', 4, 14, 120, 11, 2),
        ('leaf', 17, 2, 305, 10, 4),
        ('leaf', 31, 5, 290, 10, 3.5), ('leaf', 14, 16, 70, 11, 1.5), ('leaf', 37, 8, 325, 11, 4),
        ('leaf', 26, 18, 70, 11, 2), ('leaf', 37, 22, 100, 11, 2), ('leaf', 48, 18, 350, 10, 4),
        ('leaf', 50, 25, 50, 9, 3), ('leaf', 44, 25, 110, 9, 2), ('leaf', 1, 22, 80, 11, 1.5),
        ('fruit', 17, 22, 5.45, -0.7), ('fruit', 7, 27, 6.45, 0), ('fruit', 41, 25, 4.45, -0.6),
        ('fruit', 33, 24, 5.45, 0),
        ('leaf', 2, 14, 50, 12, 4), ('leaf', 12, 14, 35, 13, 5), ('leaf', 24, 15, 150, 11, 4),
        ('leaf', 34, 17, 35, 12, 5),
        ('leaf', 20, 25, 75, 10, 3.5), ('leaf', 27, 20, 115, 10, 4), ('leaf', 42, 20, 60, 9, 4.5),
        ('flower', 19, 11, 4.4, 250, 8.4), ('flower', 25, 7, 3.9, 290, 8.7), ('flower', 2, 7, 4.2, 265, 8.2),
        ('flower', 42, 15, 4.4, 280, 8.6), ('flower', 48, 20, 3.7, 262, 8.2)],
    False: [
        ('leaf', 2, 27, 220, 9, 4), ('leaf', 9, 30, 300, 9, 3), ('leaf', 3, 41, 110, 9, 1.5),
        ('leaf', 18, 33, 320, 9, 4),
        ('leaf', 12, 42, 80, 10, 1.5), ('leaf', 24, 38, 335, 9, 4), ('leaf', 21, 46, 100, 9, 2),
        ('leaf', 31, 45, 15, 9, 4),
        ('leaf', 31, 52, 65, 9, 3), ('leaf', 25, 51, 110, 9, 2),
        ('fruit', 14, 46, 4.45, -0.7), ('fruit', 6, 49, 5.45, 0), ('fruit', 27, 56, 4.45, 0),
        ('leaf', 2, 39, 45, 11, 4), ('leaf', 11, 39, 40, 11, 5), ('leaf', 17, 47, 65, 9, 3.5),
        ('leaf', 28, 50, 65, 10, 5),
        ('flower', 12, 34, 3.9, 260, 8.6), ('flower', 2, 32, 3.7, 280, 8.2), ('flower', 24, 42, 3.9, 275, 8.6),
        ('flower', 18, 37, 3.6, 250, 8.0)],
}

# ---- the story, by pose (32 a loop)

DIP = (5, 11, 15, 25)                         # a breath of wind: the branch sinks, rests low, and comes back


def dip(p):
    a, b, c, d = DIP
    return smoothstep((p - a) / (b - a)) * (1 - smoothstep((p - c) / (d - c)))


def drop_of(art, x, p):
    """How many whole rows a thing at column x on the branch has sunk at pose p: more toward the tip."""
    tip = BOUGH[art][-1][0]
    return int(round((2.6 if art else 2.0) * max(0.0, min(1.0, x / tip)) ** 1.3 * dip(p)))


def branch(im, art, p):
    pts = BOUGH[art]

    def wood():
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            n = 24
            for i in range(n + 1):
                x, y = xa + (xb - xa) * i / n, ya + (yb - ya) * i / n + drop_of(art, xa + (xb - xa) * i / n, p)
                w = (2.6 if art else 2.0) * (1 - 0.65 * max(0, x) / pts[-1][0])
                for o in range(int(round(w)) + 1):
                    put(im, round(x), round(y - w / 2) + o, ramp('fl_bark', 5.4 - 3.2 * o / max(1.0, w)))
    done = False
    for item in HANG[art]:
        kind, x, y = item[:3]
        if kind == 'fruit' and not done:
            wood()
            done = True
        d = drop_of(art, x, p)
        if kind == 'fruit':                           # its stalk, up to the branch
            r = item[3]
            for yy in range(int(y - r) - 3, int(y - r) + 1):
                put(im, x, yy + d, ramp('fl_grove_leaf', 3.0))
        for (i, j), c in stamp(kind, *item[3:]).items():
            put(im, x + i, y + j + d, c)


# ---- what flies: the bees and the petals

def perch(art, n, p):
    """Where a bee sits on the n-th flower of the branch at pose p, riding it as the branch dips."""
    f = [q for q in HANG[art] if q[0] == 'flower'][n]
    return f[1] + 4, f[2] - 2 + drop_of(art, f[1], p)


def hive_door(art, i):
    x0, _, _, y1 = hive_box(art, HIVES[i][0])
    return x0, y1 - 2


def curve(a, b, t, lift):
    t = max(0.0, min(1.0, t))
    return (int(round(a[0] + (b[0] - a[0]) * t)), int(round(a[1] + (b[1] - a[1]) * t - lift * 4 * t * (1 - t))))


def bees_at(art, p):
    """The bees at pose p, as (x, y, facing, near). One works the flowers at the branch's root and comes back to its
    first; one leaves the outer flower for the hives while another comes from the hives to take its place."""
    out = []
    a, b = (0, 1) if art else (0, 3)
    if p < 4 or p >= 29:
        out.append((*perch(art, a, p), 1, True))
    elif p < 7:
        out.append((*curve(perch(art, a, p), perch(art, b, p), (p - 3) / 4, 3), 1, True))
    elif p < 25:
        out.append((*perch(art, b, p), -1, True))
    else:
        out.append((*curve(perch(art, b, p), perch(art, a, p), (p - 24) / 5, 3), -1, True))
    tip = 3 if art else 2
    door = hive_door(art, 1)
    if p < 12:
        out.append((*perch(art, tip, p), 1, True))
    elif p < 20:
        out.append((*curve(perch(art, tip, p), door, (p - 11) / 8, 2), 1, p < 17))
    if p >= 22:
        out.append((*curve(door, perch(art, tip, p), (p - 21) / 10, 6), -1, p > 24))
    return out


def draw_bee(im, x, y, face, near):
    """A bee: a gold body and a dark head end, one pale wing above its back; far off, a single amber speck."""
    if not near:
        put(im, x, y, '#5A3208')
        return
    put(im, x, y, '#F2A818')
    put(im, x + face, y, '#3A1E10')
    put(im, x - (face > 0), y - 1, '#E4F0F4')


def hive_bees(im, art, p):
    """Bees coming and going at the hives: amber specks on slow loops of their own over the weeds before the doors."""
    for i, (hive, rx, ry, ph) in enumerate(((0, 4.0, 1.6, 0.0), (0, 2.4, 2.2, 0.45), (1, 3.4, 1.4, 0.7))):
        x, y = hive_door(art, hive)
        a = 2 * math.pi * ((p // 2) / 16.0 * (1 if i % 2 else -1) + ph)
        put(im, round(x - 2 + rx * math.cos(a)), round(y + 4 + ry * math.sin(a)), '#F0B030')


# (flower it leaves, pose, rows a pose, drift to the right a pose, how far it falls)
PETALS = {True: [(1, 8, 2.1, 0.6, 39), (3, 9, 1.9, -0.5, 34), (0, 10, 2.5, 0.8, 42), (4, 12, 1.9, -0.4, 28)],
          False: [(0, 8, 1.4, 0.9, 24), (2, 10, 1.2, 0.6, 18), (3, 12, 1.5, 1.0, 22)]}
assert all(math.ceil(q[4] / q[2]) + q[1] + 4 <= BEATS for v in PETALS.values() for q in v)      # gone by the join


def petals(im, art, p):
    """A few petals let go as the branch sinks, swing down to the sand and lie there a moment before they fade."""
    for n, (f, start, vy, vx, deep) in enumerate(PETALS[art]):
        t = p - start
        if t < 0:
            continue
        x0, y0 = perch(art, f, start)
        land = math.ceil(deep / vy)
        u = min(t, land)
        x = round(x0 + 2 + vx * u + 1.3 * math.sin(0.8 * u + n))
        y = round(y0 + 3 + vy * u)
        a = 1.0 if t <= land else max(0.0, 1 - (t - land) / 4)
        put(im, x, y, '#FFFDF0', a)
        put(im, x + 1, y, '#EADFC6', a)


LITTER = {True: [(14, 52), (16, 53), (19, 51), (24, 57), (25, 57), (41, 60), (37, 54), (9, 57), (46, 55),
                 (47, 55), (30, 49)],
          False: [(9, 61), (12, 60), (13, 60), (22, 62), (39, 58), (41, 57), (47, 61), (48, 61), (35, 62), (36, 50)]}


def litter(im, art):
    """Fallen petals in a loose scatter on the lane, and two windfall oranges in the weeds."""
    for x, y in LITTER[art]:
        put(im, x, y, '#FFF8EA', 0.8)
    for x, y in (((3, 49), (58, 56)) if art else ((60, 60),)):
        for dx, dy, st in ((0, 0, 7.5), (1, 0, 5.5), (0, 1, 4.5), (1, 1, 2.6)):
            put(im, x + dx, y + dy, ramp('fl_grove_orange', st))


# ---- one pose

_STILL = {}


def still(art, sway):
    key = (art, round(sway, 2))
    if key not in _STILL:
        hz = LAY[art]['hz']
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        g = ground(art, sway)
        im[int(hz):] = g[int(hz):]
        litter(im, art)
        if (art, 'up') not in _STILL:
            lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
            for q in (lo, hi):
                leafy = rows_of_trees(q, art)
                hives(q, art)
            for x0, y0, x1, y1 in (hive_box(art, h[0]) for h in HIVES):
                leafy[y0 - 1:y1 + 2, max(0, x0 - 1):x1 + 2] = False
            mask = np.clip(1 - (hi - lo).mean(axis=2) / 255.0, 0, 1)
            _STILL[(art, 'up')] = lo / np.maximum(mask, 1e-6)[..., None], mask, leafy
        up, mask, _ = _STILL[(art, 'up')]
        _STILL[key] = im + (up - im) * mask[..., None]
    return _STILL[key]


def frame_at(p, art):
    im = still(art, dip(p)).copy()
    # the same breath of wind on the trees: a soft band of light passes over the leaves
    u = (XX + 0.4 * YY - (p - 3) * 6.0) / 22.0
    gust = np.where(np.abs(u) < 1, 0.5 + 0.5 * np.cos(math.pi * np.clip(u, -1, 1)), 0) * _STILL[(art, 'up')][2]
    if not art:
        gust = gust * sstep(np.maximum(np.maximum(9 - XX, XX - 55), YY - 28) / 4.0)
    im = im * (1 + 0.14 * np.round(4 * gust) / 4)[..., None]
    hive_bees(im, art, p)
    petals(im, art, p)            # behind the branch: a fleck on an orange gives it an eye
    branch(im, art, p)
    for bee in bees_at(art, p):
        draw_bee(im, *bee)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'grove')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 34, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
