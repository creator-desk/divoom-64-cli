"""Seagrass Meadow: a dugong grazes a sunny seagrass meadow in shallow water, a pale feeding trail winding behind it, small golden fish round its head, and near us a seahorse holding a blade. Eighth of the Below the Surface series, set in the Calamian Islands, Palawan, the Philippines.

The picture: bright turquoise shallows under a rippling surface, and a meadow that goes from pale blue-green far off to separate ribbons near us. The dugong (Dugong dugon) is seen from the side, heading right: a long plump warm grey-brown spindle, highest at the shoulders, shaded in four broad bands that follow its spine, with a small eye, one paddle flipper, a broad muzzle turned down on to the bed, and a forked tail like a dolphin's. Sand hangs at its muzzle. The path it has grazed runs back from there toward us in loose bends, widening as it comes, and leaves at the left: bare sand with ragged grass edges, cropped stems and a few tufts left standing. Five young golden trevally (Gnathanodon speciosus), deep yellow with dark bars, keep by its head. At the right a yellow seahorse (Hippocampus kuda) holds a tall blade with its tail.

Scale: an eye 1.5 to 2 m above the bed and a focal length of 78 px, so things show 78 px to the metre at 1 m. The dugong is 5.6 m away, 14 px to the metre: 41 px along its spine, 2.9 m. The seahorse is about 1 m away, 75 px to the metre: 21 px, 28 cm, near the largest its kind grows. The fish swim a little nearer than the dugong, 7 px, about 40 cm. The path is drawn about 4 px deep at the muzzle, 25 to 30 cm, and up to 8 px near us; real ones are 10 to 25 cm wide, so it is drawn wider than life to show.

The story, one a loop: the dugong grazes in its cloud of sand; it lifts its head, breathes out three bubbles while the sand settles, and bends down to the same place, and the sand rises again. The fish dart away from the head as it comes up and gather again. The tail beats slowly, the meadow bows once in a swell, and the seahorse leans with its blade. The dugong keeps its place, so every mover ends in the drawing and at the place it began with: the loop closes by construction, with no second animal, no lengthening trail and nothing to swap at the seam.

The motion: the head, the tail, the sand, the fish and three groups of plants each move on their own frame of every three (`tick`). Neighbouring ribbons are within about 20 L* of each other, so the swaying meadow passes the flash limit.

The face: the meadow starts at row 27 and the dugong below it; the seahorse stands in the right column, x 55 to 63. The surface is still above the clock, and nothing moves at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'seagrass-meadow'
FRAMES, SPEED = 48, 200
META = {"title": "Seagrass Meadow", "category": "nature",
        "description": "A dugong grazes a bright seagrass meadow in shallow water, leaving a sandy trail, with small golden fish riding along and a seahorse holding on to a blade. #dugong #ocean #pixelart"}
# the series' dark pair, for sunlit water
TEXT = ('#06164A', '#4A0840')

pk.register_ramps({
    # ---- the series' ramps, unchanged
    'uw_surface': pk.make_ramp(['#2488CC', '#4CB6EC', '#8CDCFA', '#CCF4FC', '#FFFFF0']),
    'uw_shallow': pk.make_ramp(['#0A5A96', '#1490B8', '#34C2CC', '#86E6DC', '#E8FFF0']),
    'uw_sand': pk.make_ramp(['#284880', '#5484A8', '#94B4B8', '#D2D2B4', '#F4EACA', '#FFFBE8']),
    'uw_seagrass': pk.make_ramp(['#0A3858', '#12645E', '#2C9458', '#74C05C', '#C0E284', '#F4FCCC']),
    'uw_gold_fish': pk.make_ramp(['#24486C', '#8A6048', '#DCA430', '#FFD040', '#FFEC90', '#FFFDDC']),
    'uw_white': pk.make_ramp(['#3C6CB4', '#7CA8D8', '#B8D4EC', '#E8ECE8', '#FFF8E6', '#FFFFFC']),
    # ---- this picture's own
    # the dugong: violet brown in shade (0-3), warm grey-brown (4-6), sunlit tan (7-8), bent light on its back (9-10)
    'uw_seagrass_dugong': pk.make_ramp(['#2C2850', '#594C66', '#8A7670', '#B89C84', '#E2C8A2', '#FFF4D4']),
    # the meadow far off, paled by the water: turquoise (0-3) to soft green (4-8)
    'uw_seagrass_far': pk.make_ramp(['#1C7490', '#2E9494', '#48AE90', '#74C898', '#B4E4B0']),
    # the seahorse: plum shade (0-2), rust (3-4), orange (5-7), apricot (8-10)
    'uw_seagrass_horse': pk.make_ramp(['#4C1C48', '#9C3440', '#E06430', '#FC9A3C', '#FFD07C', '#FFF4CC']),
})
FINE = ('uw_surface', 'uw_shallow')   # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def tick(k, slot):
    """The moves made by the frame k by a group that moves on the frame `slot` (0, 1 or 2) of every three: -1 to 15, where -1 is the last move of the loop before."""
    return (k - slot) // 3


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
    """Round tones to whole steps (per=2: half steps, 4: quarter steps), so that shapes stay crisp."""
    return np.round(step * per) / per


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, bent light) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, y0, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def surface(T, depth=3, p=0, seed=9, ramp='uw_surface', strong=1.0):
    """The surface seen from below along the panel's top: `depth` rows of bright water broken by long level lenses of blue, smaller toward its lower edge, which is ragged. Each lens swells and fades once a loop in its own time."""
    edge = depth - 1 + 1.9 * vn(XX, 0 * XX, 5.0, seed)
    lens = vn(XX / (2.6 - 0.35 * YY).clip(1.2), YY * 1.35, 2.0, seed + 1)
    own = 2 * math.pi * vn(XX, YY * 3, 9.0, seed + 2)
    s = 7.6 - 1.1 * YY + 3.4 * (lens - 0.42) + 0.55 * np.sin(TURN * p + own)
    T.put(YY <= edge, ramp, whole(s * strong, 2))


def bubbles(T, strings, p, ramp='uw_white'):
    """Short strings of bubbles that climb hand-laid paths: (first pose, [(column, row), ...] from the bottom up, how many, poses to climb). Two to four single dots, 3 to 4 rows apart, each growing paler as it rises; a string starts and ends out of sight, or
    under whatever lets it go."""
    for start, path, many, long in strings:
        ys = [q[1] for q in path]
        for i in range(many):
            u = (p - start) % BEATS / long - i * 3.5 / (ys[0] - ys[-1])
            if 0 <= u <= 1:
                y = ys[0] + (ys[-1] - ys[0]) * u
                T.dot(np.interp(-y, [-r for r in ys], [q[0] for q in path]) + (0.5 if i % 2 else 0), y, ramp, 5.0 + 3.5 * u - 0.6 * i)


def bent_light(p, top, seed=3, strong=2.2):
    """The steps that bent light adds to a sandy bottom below the row `top`: wide, nearly level meshes, small far off and large near us, that slide one mesh sideways a loop. Add it to uw_sand, uw_rock or a back in the shallows with Tones.lay(lift=...)."""
    deep = np.clip(YY - top, 0, None) + 1.5
    u, v = (XX - 31.5) / deep ** 0.55 * 0.62, 5.0 * np.log(deep)
    ph = TURN * p
    a = np.sin(u + 0.9 * np.sin(v * 1.3 + ph) + 0.6 * np.sin(0.53 * u - v))
    b = np.sin(0.83 * u - 1.1 * np.sin(v * 1.1 - ph + 1.7) + 1.3 * v + seed)
    line = np.exp(-((a + b) / 0.42) ** 2)
    return np.where(YY >= top, strong * line, 0.0)


YY, XX = np.mgrid[0:N, 0:N].astype(float)
BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS            # one turn a loop, a pose at a time
TICKS = FRAMES // 3                   # 16 moves a loop for each group that moves on its own frame of every three


# ---- the dugong, 41 px along its spine and so 2.9 m at 14 px to the metre, heading right. Everything is laid out by hand in its own small plan and looked at with 6 x 6 samples to a pixel

SUB = 6


def chain(points, many=60):
    """A smooth row of circles (x, y, radius) through hand-laid ones."""
    q = np.array(points, float)
    s = np.arange(len(q))
    u = np.linspace(0, len(q) - 1, many)
    i = np.clip(np.floor(u).astype(int), 0, len(q) - 2)
    f = (u - i)[:, None]
    a, b, c, d = q[np.clip(i - 1, 0, s[-1])], q[i], q[i + 1], q[np.clip(i + 2, 0, s[-1])]
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def inside(poly, x, y):
    """Which samples lie inside a polygon."""
    on = np.zeros(x.shape, bool)
    for (x0, y0), (x1, y1) in zip(poly, tuple(poly[1:]) + tuple(poly[:1])):
        if y0 != y1:
            on ^= ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / (y1 - y0) + x0)
    return on


def curve(points, many=6):
    """A closed smooth outline through hand-laid corners."""
    q = np.array(points, float)
    out = []
    for i in range(len(q)):
        a, b, c, d = (q[(i + j) % len(q)] for j in (-1, 0, 1, 2))
        for f in np.arange(many) / many:
            out.append(tuple(0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)))
    return out


# head: down with the muzzle pressed into the grass, half lifted, and lifted: the circles from the shoulder to the muzzle, then the eye, the nostril and the crease of the mouth
HEADS = {
    0: (((27.0, 10.6, 6.2), (31.0, 11.8, 5.7), (34.2, 14.0, 4.8), (36.0, 16.8, 4.4), (36.6, 18.6, 4.0)), (37, 13), (40, 17), ((33, 19), (34, 19), (35, 20))),
    1: (((27.0, 10.5, 6.2), (31.4, 11.0, 5.7), (35.0, 12.4, 4.8), (37.1, 15.0, 4.4), (38.0, 16.8, 4.1)), (38, 11), (42, 15), ((34, 18), (35, 18), (36, 19))),
    2: (((27.0, 10.3, 6.2), (31.8, 10.5, 5.7), (35.8, 11.0, 4.8), (38.5, 12.9, 4.4), (39.6, 14.6, 4.1)), (39, 9), (43, 13), ((36, 17), (37, 17), (38, 18))),
}
# the broad flat muzzle, a little wider than the head
MUZZLE = {0: ((32.4, 19.4), (41.0, 18.6), (41.8, 22.4), (32.2, 23.0)), 1: ((34.0, 18.2), (42.2, 16.4), (43.4, 20.2), (34.6, 21.8)), 2: ((36.2, 16.4), (43.8, 13.8), (45.0, 17.8), (37.4, 20.2))}
# tail: raised, level, lowered: the rows the tail's stem moves, and its flukes
TAILS = {0: -1.6, 1: 0.0, 2: 1.8}


def dugong(head, tail):
    """The dugong in one pose: {(x, y): (ramp step)} from its own corner."""
    n, m = 50, 32
    y, x = (np.mgrid[0:m * SUB, 0:n * SUB] + 0.5) / SUB
    t = TAILS[tail]
    front, eye, nose, mouth = HEADS[head]
    body = chain(((5.4, 9.0 + t, 1.3), (8.6, 9.0 + 0.6 * t, 2.1), (12.4, 9.2 + 0.25 * t, 3.6), (17.0, 9.8, 5.0), (22.0, 10.3, 5.9)) + front)
    tone, deep = np.full(x.shape, -1.0), np.full(x.shape, -9.0)
    along = np.gradient(body[:, :2], axis=0)
    for (cx, cy, r), (ax, ay) in zip(body, along / np.hypot(*along.T)[:, None]):
        dx, dy = (x - cx) / r, (y - cy) / r
        d = dx * dx + dy * dy
        z = np.sqrt(np.clip(1 - d, 0, 1)) * r
        on = (d < 1) & (z > deep)
        across = 0.75 * (dy * ax - dx * ay) + 0.25 * dy          # -1 along the back, 1 along the belly, bending with the spine
        tone[on], deep[on] = across[on], z[on]
    out = {}

    def lay(on, value, bands=None):
        share = on.reshape(m, SUB, n, SUB).mean((1, 3))
        v = np.where(on, value, 0).reshape(m, SUB, n, SUB).mean((1, 3)) / np.maximum(share, 1e-9)
        for j, i in zip(*np.nonzero(share >= 0.5)):
            out[int(i), int(j)] = float(np.round(v[j, i])) if bands is None else next(step for end, step in bands if v[j, i] < end)
    # the far fluke, then the body, then the near fluke, which comes toward us, the broad flat muzzle and the near flipper
    fy = 9.0 + t * 1.25
    lay(inside(curve(((8.6, fy - 1.0), (6.4, fy - 2.2), (3.6, fy - 4.6), (0.8, fy - 5.8), (0.4, fy - 4.2), (2.2, fy - 1.8), (3.8, fy + 0.2))), x, y), 4.0 + 0.25 * (fy - y))
    lay(deep > -9, tone, ((-0.52, 7.5), (0.02, 6.0), (0.5, 4.5), (9, 3.0)))
    lay(inside(MUZZLE[head], x, y), 6.0 - 0.45 * (y - MUZZLE[head][0][1]))
    lay(inside(curve(((7.4, fy - 1.0), (6.0, fy - 1.0), (4.0, fy - 0.4), (1.8, fy + 1.6), (0.0, fy + 5.0), (1.6, fy + 5.6), (4.8, fy + 4.4), (7.0, fy + 1.9), (8.0, fy + 0.7))), x, y), 7.4 - 0.45 * (y - fy + 1))
    paddle = curve(((28.8, 12.6), (26.0, 13.0), (23.2, 15.4), (20.8, 18.0), (19.8, 20.4), (20.8, 22.0), (23.2, 21.8), (26.2, 19.6), (29.0, 16.0)))
    lay(inside(paddle, x, y), 4.0)
    lay(inside(paddle, x, y) & ~inside([(a + 1.1, b + 1.1) for a, b in paddle], x, y) & (x + y < 42), 6.5)
    out[eye] = 0.0
    out[nose] = 2.0
    for q in mouth:
        if q in out:
            out[q] = 2.0
    return out


DUGONG = {(h, t): dugong(h, t) for h in HEADS for t in TAILS}


def lay_dugong(T, x, y, head, tail):
    for (i, j), s in DUGONG[head, tail].items():
        T.dot(x + i, y + j, 'uw_seagrass_dugong', s)


# ---- the golden trevally, 7 px: deep yellow, a paler belly, a dark bar through the eye and one behind it, a forked tail. y back, w belly, k bar, n its upper end, t tail, e eye

TREVALLY = {
    'a': ['t.ynyn.',
          '.tykyey',
          't.wkww.'],
    'b': ['..ynyn.',
          'ttykyey',
          't.wkww.']}
GOLD = dict(y=('uw_gold_fish', 6.5), w=('uw_gold_fish', 8.0), k=('uw_gold_fish', 2.5), n=('uw_gold_fish', 5.0), t=('uw_gold_fish', 5.0), e=('uw_gold_fish', 0.5))

# ---- the seahorse, 21 px high and so 27 cm along its upright body at 75 px to the metre, about 1 m from us. It faces left and leans away from the blade its tail holds

HORSE = ['...c....',
         '..hcc...',
         '.hhohc..',
         '.hehoo..',
         'hhooood.',
         'o...ood.',
         'o...hod.',
         '...hood.',
         '..hhoodf',
         '..hkoodf',
         '..hhkodf',
         '..hkoodf',
         '..hhkod.',
         '...hkod.',
         '...hhod.',
         '....hod.',
         '....hood',
         '.....hod',
         '....o..d',
         '....oo.d',
         '.....ood']
WARM = dict(c=('uw_seagrass_horse', 8.5), h=('uw_seagrass_horse', 7.5), o=('uw_seagrass_horse', 6.0), d=('uw_seagrass_horse', 3.5), k=('uw_seagrass_horse', 4.5), e=('uw_seagrass_horse', 0.0), f=('uw_seagrass_horse', 8.5))


# ---- the meadow

def path_mask(path):
    """The feeding trail: a hand-laid ribbon of (column, row, half its depth in rows)."""
    q = chain(path, 160)
    on = np.zeros((N, N), bool)
    for x, y, r in q:
        on |= ((XX - x) / (r * 1.5)) ** 2 + ((YY - y) / r) ** 2 < 0.65 + 0.7 * vn(XX, YY, 1.7, 31)
    return on


def clump(x, y, tall, broad, tone, seed, lean=0.0, crisp=1.0):
    """One plant of seagrass: flat ribbons rising from one foot, unlike in height, parting and bowing as they rise; the ones at the back first. (column, row of the foot, height, how far the tip stands from the foot, tone); crisp: how far its light and dark ribbons part"""
    out, n = [], max(3, int(round(broad * 1.15)))
    for i in range(n):
        a = (i * 7 % n + 0.5) / n          # out of order across the foot, so that light and dark ribbons lie side by side
        r = _hash(float(i), 2.0, seed)
        t = tall * (0.55 + 0.45 * _hash(float(i), 5.0, seed)) * (1 - 0.5 * abs(a - 0.5))
        out.append((x + (a - 0.5) * broad * 0.7, y + (0 if i < n - 2 else 1), t, lean + (a - 0.5) * broad * 0.55 + 0.10 * t * (r - 0.3), tone + crisp * ((-1.8 if i < n // 3 else 0.0 if i < 2 * n // 3 else 1.5) + 0.7 * (0.5 - a))))
    return out


def blades(T, plants, p):
    """The swell bows every ribbon the same way and back, more toward the tip. plants: (its ribbons, haze, time)."""
    for ribbons, haze, late in plants:
        for x, y, tall, lean, tone, *wide in ribbons:
            bow = lean + tall * 0.14 * math.sin(TURN * p - late)
            for j in range(max(1, int(round(tall)))):
                u = (j + 0.5) / max(tall, 1)
                at, s = math.floor(x + bow * u ** 1.7 + 0.5), tone - 1.3 + 2.0 * u
                T.dot(at, y - j, 'uw_seagrass_far' if haze else 'uw_seagrass', s)
                if wide and j < round(tall) - 1:
                    T.dot(at + 1, y - j, 'uw_seagrass', s - 1.5)


def meadow(P, seed=2):
    """Every plant of the meadow, farthest first, on rows that open toward us: clumps of unlike height and breadth with sand between them, none rooted in the trail, and none standing in front of the trail by more than a tip."""
    out = []
    bare = path_mask(P['trail'])
    y, i = P['edge'] + 0.8, 0
    while y < N + 12:
        near = y - P['edge']
        x = -6 + 5 * _hash(float(i), 1.0, seed)
        n = 0
        while x < N + 5:
            h1, h2, h3 = (_hash(float(n), float(i), seed + j) for j in (1, 2, 3))
            broad = (2.2 + 0.15 * near) * (0.7 + 0.8 * h1)
            tall = (1.0 + 0.29 * near) * (0.75 + 0.65 * float(vn(x, y * 2.0, 5.0 + 0.25 * near, seed)) * (0.7 + 0.6 * h2))
            r = int(round(y))
            made = []
            for bx, by, t, lean, tone in clump(x, r, tall, broad, 2.9 + 2.9 * float(vn(x, y * 2.2, 7.0 + 0.35 * near, seed + 5)), float(seed * 100 + i * 31 + n), crisp=min(1.0, 0.25 + 0.022 * near)):
                a, b = sorted((bx, bx + lean))
                over = bare[:min(by, N - 1) + 1, int(np.clip(a - 1, 0, N - 1)):int(np.clip(b + 2, 1, N))]
                if over.any():          # it may overlap the trail's near edge by a tip
                    t = min(t, by - int(np.nonzero(over.any(1))[0][-1]) + 1.6 * _hash(bx, float(by), seed))
                if t >= 1:
                    made.append((bx, by, t, lean, tone))
            if made:
                out.append((made, near < P['haze'], 0.05 * x + 0.10 * y))
            x += broad * (0.80 + 0.5 * h3)
            n += 1
        y += 0.8 + 0.12 * near
        i += 1
    return out


# the grazed path, from the sand cloud back toward us and out at the left: (column, row below the meadow's far edge, half its depth); the face has fewer rows, so there it leaves sooner
TRAIL = {True: ((39, 23.5, 1.8), (32, 26, 2.1), (24, 26.8, 2.4), (15, 28.5, 2.8), (10.5, 32, 3.1), (13, 36, 3.5), (8, 40, 4.0), (-6, 42, 4.3)),
         False: ((39, 23.5, 1.8), (32, 26.2, 2.0), (24, 26.6, 2.4), (17, 27.8, 2.9), (12, 30.2, 3.3), (4, 31.6, 3.8), (-8, 32, 4.2))}
# tufts left standing in it: (column, row below the far edge, height)
TUFTS = {True: ((25, 27, 2.6), (12, 32, 4), (9, 41, 5)), False: ((25, 27, 2.6), (5, 34, 3.0))}
# the near plants along the bottom edge, 2 px ribbons: (column, height, how far the tip leans, tone)
NEAR = (((31, 12, -3, 3.0), (34, 15, 1, 3.0), (30, 16, -2, 6.4), (33, 20, 1, 7.0), (36, 13, 3, 5.4), (38, 8, 4, 6.4)),
        ((20, 7, -3, 3.2), (24, 11, 1, 3.0), (21, 10, -2, 5.8), (25, 13, 2, 6.6), (23, 14, 0, 6.8)),
        ((47, 9, -4, 3.2), (52, 15, 1, 3.0), (49, 14, -3, 6.4), (54, 19, -1, 7.0), (56, 11, 1, 5.4)))


# the fish, by turns of the story: (column, row below the meadow's far edge) while the dugong grazes, and where each darts when the head comes up; the frame of three it moves on, how many moves late it goes
FISH = (((45, 5), (51, 15), 2, 1), ((50, 12), (42, 25), 1, 1), ((46, 18), (51, 28), 1, 1), ((50, 24), (31, 28), 1, 1), ((42, 28), (40, 32), 1, 1))          # found by a search in which no two come within a pixel of each other, or of the dugong, in any frame


def plan(art, edge, dugong, horse, water, bubbles, short):
    return dict(short=short, edge=edge, haze=6, depth=5, water=water, trail=tuple((x, edge + y, r) for x, y, r in TRAIL[art]), dugong=dugong, horse=horse, bubbles=bubbles)


PLAN = {
    True: plan(True, 18, (2, 17), (53, 9), [(0, 5.5), (6, 4.25), (12, 3.5), (18, 4.5)], 7, (0.8, 0.8, 1.0)),
    False: plan(False, 27, (2, 26), (55, 12), [(0, 5.5), (6, 4.25), (14, 3.5), (20, 3.75), (27, 4.75)], 29, (0.35, 0.35, 0.8)),
}
# the story, move by move (16 a loop): the head's pose, the tail's, and how much sand hangs at the muzzle
HEAD = (0, 0, 0, 0, 1, 2, 2, 2, 2, 2, 2, 1, 0, 0, 0, 0)
TAIL = (1, 0, 0, 1, 1, 2, 2, 1, 1, 0, 0, 1, 1, 2, 2, 1)
SAND = (1.0, 1.0, 1.0, 0.95, 0.85, 0.65, 0.5, 0.35, 0.2, 0.1, 0.0, 0.0, 0.2, 0.5, 0.8, 0.95)
PUFFS = ((-3.5, 0.5, 2.6), (0.5, 1.2, 3.0), (4.5, 0.2, 2.5), (-6.5, 1.5, 1.8), (7.5, 1.6, 1.7), (2.5, -1.8, 2.0))          # (columns, rows from the middle of the muzzle's foot, radius)
_STILL = {}


def out_and_back(t):
    """How far a fish has darted from its place by the mouth at the move t, 0 to 1: away as the head comes up, back as it bends down."""
    return float(np.interp(t % TICKS, [3, 5, 10, 13], [0, 1, 1, 0]))


def fish_at(home, away, t, edge):
    """The corner of a fish's drawing at the move t."""
    u = out_and_back(t)
    return int(round(home[0] + (away[0] - home[0]) * u)), edge + int(round(home[1] + (away[1] - home[1]) * u))


def lay_horse(T, hx, hy, p):
    """The seahorse and its blade, leaning together by a pixel: the blade's foot and the tail stay, the head goes furthest."""
    s = 0.75 + 0.75 * math.sin(TURN * p - 0.6)
    for y in range(N - 1, hy - 6, -1):
        x = hx + 6 + int(s * min(1.0, (N - y) / (N - hy)) + (0.5 if y > hy + 14 else 0.0)) - (y < hy - 3)
        tone = 6.5 if y < hy + 24 else 5.5
        T.dot(x, y, 'uw_seagrass', tone)
        T.dot(x + 1, y, 'uw_seagrass', tone - 2.0)
    for j, row in enumerate(HORSE):
        T.sprite([row], hx + int(s * (1 - j / len(HORSE)) + 0.5), hy + j, WARM)


def sand_cloud(im, x, y, much, p):
    """Sand raised by the muzzle: a few unlike soft balls, lit on top, that swell out of the bed and settle into it."""
    if much <= 0:
        return
    thick, lit = np.zeros((N, N)), np.full((N, N), 6.0)
    for i, (dx, dy, r) in enumerate(PUFFS):
        r = r * (0.35 + 0.65 * much)
        d = np.hypot((XX - x - dx * (0.5 + 0.5 * much)) / 1.25, YY - y - dy * much) / r
        a = np.clip((1.25 - d) / 0.6, 0, 1)
        lit = np.where(a > thick, 6.6 - 1.5 * (YY - y - dy) / r, lit)
        thick = np.maximum(thick, a)
    a = np.round(thick * 4) / 4 * (0.25 + 0.6 * much)
    im[:] = im * (1 - a[..., None]) + colours('uw_sand', whole(np.clip(lit, 4.5, 8.0), 1)) * a[..., None]


def breath(im, x, y, top, p):
    """Three bubbles from the nostril while the head is up, each fading into the bright water."""
    for i, (late, side) in enumerate(((11, 0), (13, 1), (16, 0))):
        u = (p - late) / 10
        if 0 <= u <= 1:
            j, c = int(round(y + (top - y) * u)), x + side + (1 if 0.35 < u < 0.75 else 0)
            a = 0.9 * min(1.0, (1 - u) * 3 + 0.15)
            im[j, c] = im[j, c] * (1 - a) + colours('uw_white', np.array(7.5)) * a


def still(art):
    """What never moves, once: the water, the ground with its trail, the far meadow, and the plants of the near meadow."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY < N, 'uw_shallow', np.interp(YY, [r for r, _ in P['water']], [v for _, v in P['water']]) + 0.5 * (vn(XX, YY * 2.2, 13.0, 4) - 0.5))
        surface(T, P['depth'], 0)
        ground = YY >= P['edge']
        T.put(ground, 'uw_seagrass', 2.7 + 2.6 * vn(XX + 0.2 * YY, YY * 0.45, 1.6, 12))
        T.put(ground & (YY < P['edge'] + P['haze']), 'uw_seagrass_far', np.where(YY < P['edge'] + 2, 4.0, 5.0))          # its far edge keeps to one row
        trail = path_mask(P['trail'])
        T.put(trail & ground, 'uw_sand', 6.25)
        T.put(trail & ground & ~np.roll(trail, 1, 0), 'uw_sand', 4.5)          # the furrow's far lip, in shade
        plants = meadow(P)
        blades(T, [q for q in plants if q[1]], 0)
        stubble(T, trail, art)
        _STILL[art] = T, [q for q in plants if not q[1]]
    return _STILL[art]


def stubble(T, trail, art):
    """What the grazing left: cropped stems two pixels high, thinly strewn over the sand on a jittered lattice, and a few whole tufts."""
    edge = PLAN[art]['edge']
    for j in range(N // 3):
        for i in range(N // 5):
            x, y = 5 * i + 2 * (j % 2) + int(2.9 * _hash(float(i), float(j), 17)), 3 * j + int(1.9 * _hash(float(i), float(j), 18))
            if 0 < y < N and x < N - 1 and trail[y - 1:y + 2, max(0, x - 1):x + 2].all() and _hash(float(i), float(j), 19) < 0.6:
                T.dot(x, y, 'uw_seagrass', 5.5)
                T.dot(x, y - 1, 'uw_seagrass', 7.0)
    for i, (x, y, tall) in enumerate(TUFTS[art]):
        blades(T, [(clump(x, edge + y, tall, 3.0, 6.0, 40.0 + i, crisp=0.6), False, 0.0)], 0)


def copy(T):
    U = Tones()
    U.step, U.name, U.names = T.step.copy(), T.name.copy(), list(T.names)
    return U


def scene(art, k=0):
    """One frame as a picture."""
    P, p = PLAN[art], beat(k)
    base, plants = still(art)
    T = copy(base)
    moved = copy(base)
    surface(moved, P['depth'], p)
    on = (YY < 8) & (art | (XX < 10) | (XX > 54))          # on the face the surface is still above the clock
    T.step[on], T.name[on] = moved.step[on], moved.name[on]
    x, y = P['dugong']
    foot = y + 23
    swell = [2 * tick(k, j) for j in range(3)]          # the near plants sway in three groups, each on its own frame
    near = [(q, swell[i % 3]) for i, q in enumerate(plants)]
    for q, w in near:
        if q[0][0][1] <= foot:
            blades(T, [q], w)
    head = HEAD[tick(k, 0) % TICKS]
    lay_dugong(T, x, y, head, TAIL[tick(k, 1) % TICKS])
    for q, w in near:
        if q[0][0][1] > foot:
            blades(T, [q], w)
    for i, plant in enumerate(NEAR):
        blades(T, [([(c, 63, tall * P['short'][i], lean, tone, 2) for c, tall, lean, tone in plant], False, 0.8 * i)], swell[i])
    for i, (home, away, slot, late) in enumerate(FISH):
        t = tick(k, slot)
        T.sprite(TREVALLY['ab'[t % 2]], *fish_at(home, away, t - late, P['edge']), GOLD)
    lay_horse(T, *P['horse'], p)
    im = np.zeros((N, N, 3))
    T.lay(im, bent_light(p, P['edge'] + 2, strong=1.5), only=('uw_sand',))
    sand_cloud(im, x + 37, foot, SAND[tick(k, 2) % TICKS], p)
    breath(im, x + 45, y + 11, P['bubbles'], p)
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'meadow')


if __name__ == '__main__':
    skies = {'shallow water': [(y, pk.shade('uw_shallow', s)) for y, s in PLAN[False]['water'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
