"""cathedral-rock: Cathedral Rock, a design of the Arizona series.

The picture. Sunset at a still bend of Oak Creek, below Sedona's Cathedral Rock. The low sun is behind us, so the
whole formation is lit: a great mass of red sandstone, two broad, blocky buttresses of unlike height with a pair of
slim spires standing close together in the gap between them, and stepped shoulders that fall away unevenly to both
sides onto a wide, ledged foot dotted with dark green juniper. Pale cream beds run level through the red and orange
ones, and cracks run down the cliffs and wander. Behind it the sky goes from deep blue through violet to a warm band
low down. The rock stands again in the creek, darker and broken by the ripples. Cottonwoods and sycamores in fresh
spring green frame the right bank, and flat red slickrock with a few round stones lies at the near edge.

Something alive. A great blue heron stands in the shallows on the left, against the bright water: a long level slate
body with a drooping tail, a pale S of a neck, a white head with a thin dark plume, long thin legs set close. It takes
one slow step, waits, strikes once at the water, and a small ring spreads; then it draws back and stands as before.
The reflection wavers, a few soft level breaks opening and closing in it, never two in neighbouring rows. The red on
the rock deepens toward sunset and eases. The cottonwood leaves stir in one passing breath of air, and a single leaf
drifts across the water from behind one stone to behind another.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the heron standing, the rock at its full glow.

The formation is drawn by hand, column by column (`PANELS`), once for each version; nothing in it is symmetrical and
it has no level row of teeth and no dark squares, so that it stays a rock. The heron is a set of hand-drawn sprites.
It must never stand against the rock's red mirror, where its pale neck is lost and it reads as a person: the mirror's
left half is narrowed and begins beyond the bird's reach (`bay`), and no ripple is drawn behind it.

The face. The clock and the date, the Arizona series' warm white and apricot gold, sit on still blue and violet sky.
The formation's top stays at row 28 or lower, the cottonwood keeps to the right-hand side column above that, and
nothing changes at x 10-54 above row 28. The art version raises the formation to fill the sky.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'cathedral-rock'
FRAMES, SPEED = 48, 200
META = {"title": "Cathedral Rock", "category": "nature",
        "description": "Sedona's Cathedral Rock glows red at sunset, mirrored in Oak Creek, while a great blue heron "
                       "fishes in the shallows. #arizona #sedona #pixelart"}
TEXT = ('#FFFAF0', '#FFD092')             # the Arizona series' pair

pk.register_ramps({
    # the evening sky away from the sun: deep blue, violet, rose, a warm band low down
    'az_cathedral_sky': pk.make_ramp(['#151E66', '#2A2A80', '#463694', '#7048A2', '#A862A8', '#E08A9C', '#FFB48C',
                                      '#FFD29C']),
    # red sandstone in the last sun: plum shade, crimson, red, glowing orange, gold
    'az_cathedral_rock': pk.make_ramp(['#3A1238', '#6A1C3C', '#9C2C38', '#CC4430', '#EE6A34', '#FF9448', '#FFC478']),
    # the same stone as the sun goes: the light turns from orange to deep red
    'az_cathedral_ember': pk.make_ramp(['#32103A', '#5C163E', '#8C203A', '#B82E34', '#DC4432', '#F46A40', '#FF9C62']),
    # the pale limestone beds
    'az_cathedral_cream': pk.make_ramp(['#6A3850', '#9C5C5C', '#CC8A6C', '#F0B888', '#FFDCAA', '#FFF0CC']),
    # river stones: plum shade, mauve-brown, a warm lit top
    'az_cathedral_stone': pk.make_ramp(['#33203E', '#5A4058', '#86666C', '#B48E80', '#E4BE9C']),
    # juniper: blue-green shade, dull green, an olive lit side
    'az_cathedral_juniper': pk.make_ramp(['#10262E', '#1A3C38', '#2C5640', '#4E7446', '#8C9850', '#C8BC6C']),
    # cottonwood and sycamore leaves in spring: teal shade, clear green, yellow-green
    'az_cathedral_leaf': pk.make_ramp(['#0E3038', '#175044', '#2C7844', '#58A048', '#98C850', '#D4E46C', '#F8F4A4']),
    # bark, pale and warm on the lit side
    'az_cathedral_bark': pk.make_ramp(['#2E1C34', '#523644', '#80605A', '#B89478', '#ECD0A4']),
})


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def tone(ramp, step):
    return arr(pk.shade(ramp, step))


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = math.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - math.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1, features about `scale` pixels across."""
    fx, fy = x / scale, y / scale
    x0, y0 = math.floor(fx), math.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the sky

def sky_stops(art):
    S = [(0, 0.0), (8, 1.4), (16, 3.2), (24, 5.4), (30, 7.2), (36, 8.4), (63, 8.8)] if art else \
        [(0, 0.0), (12, 1.0), (25, 2.6), (31, 4.8), (37, 7.0), (43, 8.8), (63, 9.4)]
    return [(y, pk.shade('az_cathedral_sky', s)) for y, s in S]


# ---- the formation

WATER = {True: 38, False: 45}                # the creek's first row

# Cliffs, far to near: (left column, the top row of each column, foot row, how its light falls, how many rows its beds
# lie lower). A cliff's light is one digit a column, 0 a deep crack to 9 the brightest edge;
# a great cliff has a second set for below its upper bed, so that no crack runs straight through a bed (a cross).
PANELS = {
    True: [
        # the saddle between the buttresses, and the slim pair that stands in it
        (28, [19, 20, 19, 20, 20, 19, 20, 20, 19, 20, 19, 18, 18], 28, '456545' '6546544', 0),
        (32, [16, 13, 13], 22, '783', 0),
        (35, [14, 10, 9, 12, 17], 22, '48742', 0),
        # the left buttress: lower, broad, its flat top broken by a notch
        (9, [24, 23, 23, 23, 23], 28, '86754', 1),
        (14, [18, 17, 17, 17], 28, '8763', 0),
        (18, [10, 9, 9, 9, 8, 8], 27, '887764/864788', 1),
        (24, [8, 8, 9, 9, 13, 14], 27, '887653/776643', 1),
        # the right buttress: the greatest mass, stepping down to the right
        (54, [15, 15, 16, 20, 20], 28, '65432', 1),
        (39, [17, 12, 11, 11], 27, '4873', 1),
        (43, [6, 5, 5, 5, 5], 27, '88877/87648', 0),
        (48, [5, 6, 6, 6, 10, 10, 11], 27, '4776543/8765433', 0),
        # the shoulders' lower steps
        (3, [29, 28, 28, 28, 28, 28], 31, '865664', 0),
        (57, [23, 23, 24, 26, 26, 27, 27], 31, '6545332', 0),
    ],
    False: [
        (27, [35, 36, 35, 36, 36, 35, 36, 35, 35], 41, '45654' '5654', 0),
        (28, [33, 31, 32], 37, '583', 0),
        (31, [33, 30, 29, 32], 37, '4852', 0),
        (10, [38, 37, 37, 37], 41, '7653', 1),
        (14, [34, 33, 33, 33], 40, '8763', 0),
        (18, [30, 29, 29, 29], 40, '8874/8647', 1),
        (22, [29, 29, 30, 30, 33, 34], 40, '786542/876432', 1),
        (47, [33, 33, 34, 37], 41, '5432', 1),
        (35, [34, 31, 31], 40, '483', 1),
        (38, [29, 28, 28, 28], 40, '8887/8648', 0),
        (42, [28, 28, 29, 31, 31], 40, '47654/87643', 0),
        (7, [40, 39, 39, 39], 43, '7654', 1),
        (51, [38, 38, 39, 40, 40, 40], 43, '654332', 0),
    ],
}
# the pale beds and the dark seams by row: level through every cliff, a row lower in some (a panel's last number)
BEDS = {True: {13: 'c', 14: 'd', 17: 'd', 21: 'c', 22: 'd', 25: 'l', 26: 'd'},
        False: {33: 'l', 34: 'd', 37: 'c', 38: 'd'}}
# the foot: the row its ledges reach at each column
FOOT = {True: [(-2, 32.5), (7, 30), (14, 27), (22, 25.5), (34, 26), (46, 25), (54, 27), (60, 29.5), (66, 31)],
        False: [(-2, 46), (5, 44), (9, 41.5), (14, 39.8), (24, 39), (34, 39.5), (44, 38.8), (52, 40), (60, 42),
                (66, 42.5)]}
# junipers: (column, row, size)
TREES = {True: [(9, 31, 1), (15, 30, 2), (18, 32, 1), (25, 29, 1), (29, 31, 2), (33, 30, 1), (40, 32, 2), (43, 29, 1),
                (48, 31, 1), (22, 33, 2), (51, 33, 2), (4, 33, 2), (36, 34, 1)],
         False: [(10, 41, 1), (17, 41, 2), (27, 41, 1), (31, 42, 1), (39, 41, 1), (45, 42, 2), (22, 42, 1),
                 (50, 42, 1)]}


UPPER = {True: 13, False: 33}                # the upper bed's row


class Rock:
    """The land above the water: each pixel a ramp and a step; `glow` is how far the sunset's red changes it."""

    def __init__(self):
        self.px = {}

    def put(self, x, y, ramp, step, glow=0.0):
        if 0 <= x < N and 0 <= y < N:
            self.px[(x, y)] = (ramp, max(0.0, min(10.0, step)), glow)


def rock(R, art):
    w = WATER[art]
    beds = BEDS[art]
    for n, (x0, tops, foot, light, drop) in enumerate(PANELS[art]):
        for i, t in enumerate(tops):
            x = x0 + i
            for y in range(t, foot + 1):
                L = int(light.split('/')[-1 if y >= UPPER[art] + drop else 0][i])
                s = 1.6 + 0.82 * L + 1.0 * (vn(x * 0.9, y * 0.5, 2.4, 3) - 0.5)
                bed = beds.get(y - drop)
                if bed == 'c' and (vn(x, y, 3.2, 60 + n // 2) < 0.42 or n in (1, 2)):
                    bed = 'l'                                   # the pale beds are broken
                if y == t and L >= 4:
                    s += 1.0
                if bed == 'c' and L > 2:
                    R.put(x, y, 'az_cathedral_cream', s - 0.4, 0.7)
                    continue
                if bed == 'l':
                    s += 1.0
                elif bed == 'd' and vn(x, y, 3.6, 71) > 0.38:
                    s -= 1.4
                R.put(x, y, 'az_cathedral_rock', s, 1.0)
    f = FOOT[art]
    for x in range(N):
        t = float(np.interp(x, [p[0] for p in f], [p[1] for p in f])) + 1.6 * (vn(x, 5, 4.0, 11) - 0.5)
        for y in range(int(round(t)), w):
            d = (y - t) / (w - t)
            led = (y + 2.2 * vn(x, y * 0.3, 7.0, 13)) % 3.4            # ledges: a lit step over its shade
            s = 6.6 - 2.2 * d + (1.3 if led < 1.2 else -1.5 if led > 2.4 else 0)
            s += 1.8 * (vn(x * 0.8, y, 5.0, 17) - 0.5) - 0.9 * smoothstep((x - 30) / 34)
            R.put(x, y, 'az_cathedral_rock', s, 0.9)
    for x, y, n in TREES[art]:
        rows = {1: ['lm', 'md'], 2: ['.lm.', 'lmmd', 'mddd']}[n]
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != '.':
                    R.put(x + i, y + j, 'az_cathedral_juniper', {'l': 6.4, 'm': 4.0, 'd': 1.8}[ch], 0)


def bank(R, art):
    """The far bank: willows and cottonwoods in low rounded clumps of unlike size, along a thin red shore."""
    w = WATER[art]
    for cx, h, r in ([(-1, 5, 5), (5, 3, 3), (13, 2.4, 3), (20, 1.8, 3), (44, 2.2, 3), (50, 3.4, 4), (57, 4.6, 5),
                      (64, 6, 5)] if art else
                     [(-1, 4.4, 4), (4, 3, 3), (10, 2, 3), (46, 1.8, 3), (51, 2.8, 3), (57, 4, 5), (64, 5, 5)]):
        for x in range(int(cx - r), int(cx + r) + 1):
            e = 1 - ((x - cx) / (r + 0.3)) ** 2
            if e <= 0:
                continue
            t = w - 1 - h * math.sqrt(e) + 0.7 * (vn(x, cx, 1.6, 19) - 0.5)
            for y in range(int(round(t)), w - 1):
                u = (y - t) / (h + 0.1)
                s = 6.2 - 4.0 * u - 1.4 * (x - cx) / r + 1.6 * (vn(x, y, 1.7, 23) - 0.5)
                R.put(x, y, 'az_cathedral_leaf', max(1.0, s - 0.8), 0)
    for x in range(N):
        R.put(x, w - 1, 'az_cathedral_rock', 3.6 + 5.0 * (vn(x, 1, 3.4, 29) - 0.5), 0.4)


# ---- the near cottonwood, on the right

# billows: (column, row, radius), back to front
CROWN = {True: [(66, 3, 8), (58, 6, 5), (64, 13, 7), (57, 14, 4.2), (61, 8, 5), (65, 21, 6), (59, 21, 3.8),
                (63, 17, 4.4), (64, 27, 4)],
         False: [(67, 13, 7), (61, 16, 4.6), (66, 22, 6), (60, 24, 4), (63, 19, 4), (66, 30, 5), (60, 31, 3.6),
                 (64, 27, 3.8)]}
TRUNK = {True: [(63, 20), (62.2, 30), (60.8, 38), (60.4, 46), (61.2, 55)],
         False: [(63, 28), (62.4, 36), (61, 43), (60.6, 49), (61.4, 57)]}


def cottonwood(art):
    """{(x, y): (ramp, step, sway)}: a trunk, then a dark crown body and billows lit from the left."""
    out = {}
    pts = TRUNK[art]
    ys = [p[1] for p in pts]
    for y in range(pts[0][1], pts[-1][1] + 1):
        c = float(np.interp(y, ys, [p[0] for p in pts]))
        r = 0.9 + 0.9 * ((y - ys[0]) / (ys[-1] - ys[0])) ** 2
        for x in range(int(math.ceil(c - r)), int(math.floor(c + r)) + 1):
            s = 7.2 - 5.4 * (x - c + r) / (2 * r) + 2.0 * (vn(x * 2, y, 2.2, 37) - 0.5)
            out[(x, y)] = ('az_cathedral_bark', s, 0.0)
    for n, (cx, cy, r) in enumerate(CROWN[art]):
        for y in range(int(cy - r - 1), int(cy + r + 2)):
            for x in range(int(cx - r - 1), N):
                dx, dy = x - cx, y - cy
                d = math.hypot(dx, dy * 1.12) / r + 0.42 * (vn(x, y, 1.9, 31 + n) - 0.5)
                if d > 1 or y < 0:
                    continue
                if not art and y < 28 and x < 56:
                    continue
                s = 5.4 - 2.5 * (dx * 0.75 + dy) / r + 2.4 * (vn(x, y, 1.7, 41 + n) - 0.5)
                if d > 0.82 and dx + dy > 0:
                    s = 1.4
                out[(x, y)] = ('az_cathedral_leaf', max(1.0, min(8.8, s)), 1.0)
    return {q: v for q, v in out.items() if 0 <= q[0] < N}


# ---- the near edge: slickrock and stones

EDGE = {True: [(-2, 60.5), (8, 61), (18, 62), (27, 61), (36, 59.4), (44, 59.8), (52, 57), (58, 55), (66, 52)],
        False: [(-2, 62.2), (8, 62.4), (18, 62.6), (27, 62), (36, 60.8), (44, 61), (52, 59), (58, 57.4), (66, 55)]}
STONES = {True: [(33.4, 56.6, 2.6, 1.7), (23, 61, 2.2, 1.4), (49, 54, 3.3, 2.2), (55, 56, 2.2, 1.5)],
          False: [(33.4, 58.4, 2.6, 1.6), (23, 62, 2.2, 1.3), (49, 56, 3.2, 2.0), (55, 58, 2.2, 1.4)]}


def shore(art):
    """{(x, y): (ramp, step)}: flat red slickrock in two worn shelves, and round river stones."""
    out = {}
    e = EDGE[art]
    for x in range(N):
        t = float(np.interp(x, [p[0] for p in e], [p[1] for p in e])) + 0.8 * (vn(x, 2, 5.0, 51) - 0.5)
        for y in range(int(round(t)), N):
            d = y - t
            s = 6.6 if d < 1 else 5.0
            if 2.6 + 1.5 * vn(x, 0, 6.0, 53) < d < 3.6 + 1.5 * vn(x, 0, 6.0, 53):
                s = 2.6
            elif d > 4:
                s = 5.6 - 0.2 * d
            out[(x, y)] = ('az_cathedral_rock', s + 1.2 * (vn(x * 0.6, y, 3.0, 55) - 0.5))
    for cx, cy, rx, ry in STONES[art]:
        for y in range(int(cy - ry - 1), int(cy + ry + 2)):
            for x in range(int(cx - rx - 1), int(cx + rx + 2)):
                dx, dy = (x - cx) / rx, (y - cy) / ry
                if dx * dx + dy * dy <= 1.02:
                    out[(x, y)] = ('az_cathedral_stone', 4.8 - 2.2 * dx - 2.8 * dy)
    return {q: v for q, v in out.items() if 0 <= q[0] < N and 0 <= q[1] < N}


# ---- the creek

SQUASH = {True: 0.62, False: 1.0}            # rows of water to a row of rock


def breaks(art):
    """The ripples: [(row, left, length, first pose, poses)]: level dashes of sky light in the mirror, each opening and
    closing once a loop, on every second row only, so that no two touch."""
    out = []
    w = WATER[art]
    rnd = np.random.RandomState(8)
    for y in range(w + 2, 62, 2):
        near = (y - w) / (62 - w)
        x = rnd.randint(0, 9)
        while x < N:
            ln = int(round(3 + 5 * near + rnd.randint(0, 4)))
            out.append((y, x, ln, rnd.randint(0, BEATS), rnd.randint(16, 25)))
            x += ln + rnd.randint(7, 14)
    return out


_BREAKS = {a: breaks(a) for a in (True, False)}


def slide(y, p, w):
    """How far a pair of the mirror's rows is slid: 0 or 1 pixel one way or the other, out and back once a loop."""
    j = (y - w) // 2
    return int(round(1.15 * math.sin(2 * math.pi * (p // 2 * 2 / BEATS + j * 0.21))))


def mirror_sky(art, y):
    """The sky as the creek shows it: the warm band near the far bank, violet toward us."""
    w = WATER[art]
    return tone('az_cathedral_sky', float(np.interp(y, [w, w + 8, 56, 63], [8.2, 6.3, 4.7, 3.6])))


BAY = {True: 20, False: 18}                  # how far the open water the heron stands against reaches
PIVOT, SQUEEZE = 37, 1.3


def bay(art, y):
    """The column where the rock's mirror may begin at row y: it draws back over the first rows from the bank, in uneven
    steps, so that the whole heron stands against bright water."""
    j = y - WATER[art]
    return BAY[art] * min(1.0, (j + (1 if art else 4)) / 6.0) + 2.4 * vn(0, j // 2 * 2, 3.0, 91) if j else 0.0


def creek(im, art, p, land):
    w = WATER[art]
    src = im.copy()
    for y in range(w, N):
        sy = w - 2 - (y - w) / SQUASH[art]
        row, n = np.zeros((N, 3)), 0
        for q in {int(round(sy)), int(round(sy - 0.6 / SQUASH[art]))}:
            m = land[q][:, None] if q >= 0 else np.zeros((N, 1), bool)
            # the rock in the water: a step or two darker, its blues held back so that it still glows
            r = src[max(q, 0)]
            r = (np.roll(r, 1, 0) + 2 * r + np.roll(r, -1, 0)) / 4
            row += np.where(m, r * np.array([0.86, 0.70, 0.84]) + np.array([2, 2, 12]), mirror_sky(art, y))
            n += 1
        # seen from low on the near bank, the left half of the mirror is narrowed toward the middle
        at = np.arange(N) + slide(y, p, w)
        at = np.where(at < PIVOT, PIVOT - (PIVOT - at) * (SQUEEZE if y > w else 1), at)
        idx = np.clip(np.round(at).astype(int), 0, N - 1)
        im[y] = row[idx] / n
        q = int(round(w - 2 - (y - w) / SQUASH[art]))
        e = bay(art, y)                                        # pink to lavender water, deeper than the peach beyond
        rose = tone('az_cathedral_sky', float(np.interp(y, [w + 2, 62], [6.5, 4.9])))
        for x in range(0, 36 if y > w else 0):
            a = 1.0 if x < e - 1 else 0.5 if x < e else 0.0
            if q < 0 or not land[q, idx[x]]:
                a = max(a, min(1.0, (36 - x) / 16.0))
            im[y, x] += (rose - im[y, x]) * a
    im[w] += (arr('#FFC89C') - im[w]) * 0.35                   # the pale line where the water meets the bank
    for y, x0, ln, a, n in _BREAKS[art]:
        u = ((p - a) % BEATS) / n
        if u >= 1:
            continue
        up = smoothstep(1.6 * math.sin(math.pi * u))
        for x in range(max(0, x0), min(N, x0 + ln)):
            if x < BAY[art] + 2:
                continue                                       # no bar behind the heron: it would cross the legs
            end = 0.55 if x in (x0, x0 + ln - 1) else 1.0
            lum = im[y, x] @ np.array([0.299, 0.587, 0.114])
            c = arr('#FFC2A0') if lum > 120 else arr('#A878C0')
            if lum > 165:
                c = arr('#8A66B4')
            im[y, x] += (c - im[y, x]) * 0.42 * up * end


# ---- the heron

# Hand-drawn, facing right. k the thin dark plume, w white head, b and B the bill and its tip, n the pale neck, s the
# lit upper edge of the back, S slate, d the dark drooping tail, l and L the near and the far leg
HERON = {
    'stand': ['.......kkwwbbB..',
              '......k..ww.....',
              '........nn......',
              '........n.......',
              '........nn......',
              '.........nn.....',
              '..sssssssnn.....',
              '.sSSSSSSSSn.....',
              'dSSSSSSSS.......',
              'dd...SS.........',
              '.....l.L........',
              '.....l.L........',
              '....l.L.........',
              '....l.L.........'],
    'lift': ['........kkwwbbB.',
             '.......k..ww....',
             '.........nn.....',
             '........nn......',
             '........nn......',
             '.........nn.....',
             '..sssssssnn.....',
             '.sSSSSSSSSn.....',
             'dSSSSSSSS.......',
             'dd...SS.........',
             '.....l.L........',
             '.....l..L.......',
             '....l..L........',
             '....l...........'],
    'step': ['........kkwwbbB.',
             '.......k..ww....',
             '.........nn.....',
             '.........n......',
             '.........nn.....',
             '..........nn....',
             '...sssssssnn....',
             '..sSSSSSSSSn....',
             '.dSSSSSSSS......',
             '.dd...SS........',
             '......l.L.......',
             '.....l..L.......',
             '.....l.L........',
             '....l..L........'],
    'aim': ['................',
            '................',
            '................',
            '........kkwwb...',
            '.......k..nwbB..',
            '.........nnn....',
            '...sssssssnn....',
            '..sSSSSSSSSn....',
            '.dSSSSSSSS......',
            '.dd...SS........',
            '......l.L.......',
            '.....l..L.......',
            '.....l.L........',
            '....l..L........'],
    'strike': ['................',
               '................',
               '................',
               '................',
               '................',
               '................',
               '...sssssssnnn...',
               '..sSSSSSSSnnnn..',
               '.dSSSSSSSS..nn..',
               '.dd...SS...knn..',
               '......l.L..kww..',
               '.....l..L...wb..',
               '.....l.L.....b..',
               '....l..L.....B..'],
}
BIRD = {'k': '#342C56', 'w': '#FFFCF6', 'b': '#D0B868', 'B': '#8C7C5C', 'n': '#E2DEEC', 's': '#A4B6DC', 'S': '#4E639E',
        'd': '#34406E', 'l': '#4C3A50', 'L': '#6C5472'}
PLACE = {True: (3, 57), False: (1, 60)}                # its left column and the row its feet stand in
STORY = [(0, 'stand'), (8, 'lift'), (10, 'step'), (13, 'aim'), (16, 'strike'), (18, 'aim'), (20, 'step'), (25, 'lift'),
         (27, 'stand')]


def heron(im, art, p):
    name = [s for a, s in STORY if p >= a][-1]
    rows = HERON[name]
    x0, foot = PLACE[art]
    for i in (3, 4, 5, 6):                             # a dash of its own dark mirror, below the feet
        im[foot + 1, x0 + i] += (arr('#5A4C90') - im[foot + 1, x0 + i]) * 0.4
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in BIRD:
                im[foot - len(rows) + 1 + j, x0 + i] = arr(BIRD[ch])


def ring(im, art, p):
    """The ring that spreads from the strike: near and far arcs, fading as they widen."""
    u = p - 17
    if not 0 <= u < 9:
        return
    x0, foot = PLACE[art]
    cx, cy = x0 + 15, foot
    r, h, a = RINGS[u]
    if h == 0:
        cells = {(cx + i, cy): a for i in range(-r, r + 1)}
    else:                                              # the near arc longer and brighter than the far one
        cells = {(cx + i, cy - h): 0.6 * a for i in range(-r + h + 1, r - h)}
        cells.update({(cx + i, cy + h): a for i in range(-r + h, r - h + 1)})
        cells.update({(cx + e * (r - abs(d)), cy + d): 0.8 * a for e in (-1, 1) for d in range(-h + 1, h)})
    for (x, y), b in cells.items():
        if 0 <= x < N and WATER[art] < y < N:
            im[y, x] += (arr('#FFDCD8') - im[y, x]) * b


# the ring at each pose: half its width, half its height, its strength
RINGS = [(1, 0, 0.5), (2, 1, 0.6), (3, 1, 0.6), (3, 1, 0.5), (4, 1, 0.45), (4, 1, 0.38), (5, 1, 0.30), (5, 1, 0.20),
         (6, 1, 0.10)]


LEAF = {True: (49, 33, 56), False: (49, 33, 58)}       # from behind one stone to behind another, along a row
DRIFT = (3, 30)


def drifting(im, art, p):
    a, b = DRIFT
    if not a <= p < b:
        return
    x0, x1, y = LEAF[art]
    x = int(round(x0 + (x1 - x0) * (p - a) / (b - 1 - a)))
    im[y, x], im[y, x + 1] = arr('#F4F08C'), arr('#9CC850')


# ---- slow light

def sunset(p):
    """How far the red has deepened, 0..1: once a loop, up and eased, in steps of an eighth."""
    return round(8 * smoothstep(0.5 - 0.5 * math.cos(2 * math.pi * (p // 2 * 2) / BEATS))) / 8


def air(x, y, p):
    """The breath of air through the leaves: one wave from the right, once a loop."""
    c = 84 - 4.2 * (p - 4)
    d = (x + 0.5 * (y - 20) - c) / 15.0
    return 1.2 * (0.5 + 0.5 * math.cos(math.pi * d)) if abs(d) < 1 else 0.0


_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        R = Rock()
        rock(R, art)
        bank(R, art)
        _STILL[art] = (sky, R, cottonwood(art), shore(art))
    return _STILL[art]


def frame_at(p, art):
    sky, R, tree, near = still(art)
    im = sky.copy()
    g = sunset(p)
    for (x, y), (ramp, s, glow) in R.px.items():
        c = tone(ramp, s)
        if glow and g:
            c = c + (tone('az_cathedral_ember', s if ramp == 'az_cathedral_rock' else s + 1.2) - c) * 0.85 * g * glow
        im[y, x] = c
    land = np.zeros((N, N), bool)
    for x, y in list(R.px) + list(tree):
        land[y, x] = True
    leaves = [((x, y), tone(ramp, s + sway * air(x, y, p))) for (x, y), (ramp, s, sway) in tree.items()]
    w = WATER[art]
    for (x, y), c in leaves:
        if y < w:
            im[y, x] = c
    creek(im, art, p, land)
    drifting(im, art, p)
    ring(im, art, p)
    for (x, y), (ramp, s) in near.items():
        im[y, x] = tone(ramp, s)
    for (x, y), c in leaves:
        if y >= w:
            im[y, x] = c
    heron(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'creekside')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 44, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'sunset': sky_stops(False)[:3]}, keep=keep)
    pk.finish(problems, code)
