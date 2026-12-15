"""peach-blossom-orchard: Peach Blossom, rows of peach trees in flower over red clay, for the Georgia series.

The picture. Sunrise in a peach orchard. Low, open-centred trees, each a short dark trunk that forks into four spreading
limbs like a vase, stand in straight rows that run away to a point right of the middle. They are in full flower, a
warm deep pink. Between the rows lie alleys of red Georgia clay, with a strip of spring grass under each row, and
the low sun, off to the right, lays the trees' long violet shade across them. Where the nearest alley ends an old
blue-green farm pickup is parked side on, with crates in its bed; behind it a hazy line of woods.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Three bees, drawn larger than life, work the nearest tree and the
clover at its foot: each hovers at a bloom, dips to one, moves on to another, and comes back to its first. A few
petals let go and fall on the clay. Meanwhile the sunlight creeps along the rows, from the far trees to the near ones,
and eases off again. Frame 0: the bees at their blooms.

How it is drawn. The orchard is a small world in metres (`Cam`): each pixel of ground takes its colour from where it
lies, so the strips, the alleys and the shade all run to the same point. Each tree is one drawing in units of its own
height (`LIMBS`), printed at its distance. `Canvas` keeps a material, a step on its ramp and a share of haze for each
pixel, so that the creeping light only moves steps.

The face. The same orchard from a little farther back: the crowns lie below row 28 except in the side columns, and the
clock and the date sit on open sky. The art version comes closer, under the nearest tree.

The ga_ ramps, the text's colours and the first helpers are Savannah Square's, the opener of the series; the ga_peach_
ramps are this design's own (blossom, clay).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'peach-blossom-orchard'
FRAMES, SPEED = 48, 200
META = {"title": "Peach Blossom", "category": "nature",
        "description": "Rows of peach trees in pink blossom over red Georgia clay at sunrise, bees at work and an old "
                       "farm truck parked at the row's end. #georgia #peachblossom #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date, for open morning skies
TEXT = ('#17103C', '#4A0A38')
SKY_TEXT_MIN = 2.5                    # the lowest step of ga_sky allowed behind the text for 4.5:1

# The series' ramps that this picture uses: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # morning sky: 0-2 dusk blue, 3-4 morning blue, 5-6 lilac to rose, 7-8 peach, 9-10 pale gold
    'ga_sky': pk.make_ramp(['#38489A', '#5C7CC6', '#8CB2E4', '#C2C6E4', '#F4C2BE', '#FFD0A6', '#FFEBC6']),
    # fresh spring green: lawns, new leaves, crops
    'ga_leaf': pk.make_ramp(['#0C2A3A', '#14483E', '#2A7040', '#5CA044', '#A6CE56', '#E8F2A0']),
    # dark wood and bark: plum-black to a peach-lit edge
    'ga_wood': pk.make_ramp(['#1A1028', '#341F38', '#583842', '#885C54', '#C08E76', '#F2CCA6']),
    # distance: blue hills, lilac trees, peach haze
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
    # peach blossom: plum shade, deep rose, warm pink, shell pink in the sun
    'ga_peach_bloom': pk.make_ramp(['#571A4C', '#A02C62', '#DC4C7C', '#F8809A', '#FFB0B4', '#FFE2D4']),
    # Georgia's red clay: violet shade, brick red, orange red, peach where the sun rakes it
    'ga_peach_clay': pk.make_ramp(['#43204E', '#6C2C54', '#AC3A3C', '#D65C3A', '#F08E5A', '#FFC494']),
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
SUN = (0.80, -0.60)                   # toward the sun: low on the right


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


# ---- the picture as materials

MATS = ('ga_sky', 'ga_leaf', 'ga_wood', 'ga_haze', 'ga_peach_bloom', 'ga_peach_clay')


class Canvas:
    """For each pixel: its material, its step on that ramp, how far off it is (the light finds it by that), how much the
    creeping light lifts it, and how far it melts into the haze."""

    def __init__(self):
        self.mat = np.zeros((N, N), int)
        self.step, self.far, self.recv, self.haze = (np.zeros((N, N)) for _ in range(4))

    def lay(self, on, name, step, far=99.0, recv=0.0, haze=0.0):
        self.mat[on] = MATS.index(name)
        for plane, value in ((self.step, step), (self.far, far), (self.recv, recv), (self.haze, haze)):
            plane[on] = np.broadcast_to(value, (N, N))[on]

    def colour(self, light):
        s = self.step + light * self.recv
        im = np.zeros((N, N, 3))
        for i, name in enumerate(MATS):
            on = self.mat == i
            im[on] = colours(name, np.where(i in (0, 3), s, whole(s)))[on]
        return im + (arr(ramp('ga_haze', 7.2)) - im) * self.haze[..., None]


# ---- the orchard, in metres

class Cam:
    """Where we stand: the vanishing point (vx, vy), the lens f, the height of the eye."""

    def __init__(self, vx, vy, f, eye):
        self.vx, self.vy, self.f, self.eye = vx, vy, f, eye

    def at(self, x, z):
        """The column and row of a spot on the ground, and how many pixels a metre is there."""
        return self.vx + self.f * x / z, self.vy + self.f * self.eye / z, self.f / z

    def ground(self):
        """The world place each pixel of ground shows."""
        z = self.f * self.eye / np.maximum(YY + 0.5 - self.vy, 0.3)
        return (XX + 0.5 - self.vx) * z / self.f, z


TALL = 3.6                            # a tree's height
GAP = 7.0                             # from row to row
ROWS = (-25.1, -18.1, -11.1, -4.1, 2.9, 9.9)
# cam: where we stand. first, step, last: the trees along each row, in metres. truck: its left column and its wheels'
# row, and how far off it is.
PLAN = {
    True: dict(cam=Cam(51, 29, 60, 2.9), first=6.2, step=5.8, last=24,
               truck=(43, 39, 17), sky=[(0, 2.2), (7, 3.4), (14, 5.2), (22, 7.2), (29, 8.8)]),
    False: dict(cam=Cam(50, 37, 50, 3.0), first=6.5, step=5.8, last=25,
                truck=(42, 46, 16), sky=[(0, 2.7), (10, 3.8), (19, 5.3), (28, 7.2), (36, 8.8)]),
}

# A peach tree pruned to an open vase, in units of its height: from a short trunk four limbs spread at unlike angles.
# (along, up, width); the middle one, of no width, only carries flowers that close the crown.
LIMBS = [
    ((0, 0, .085), (-.01, .14, .075), (-.15, .33, .055), (-.28, .52, .04), (-.42, .74, .02)),
    ((-.01, .13, .06), (-.08, .36, .045), (-.16, .62, .035), (-.21, .86, .02)),
    ((.0, .15, 0), (.02, .4, 0), (.0, .62, 0), (.04, .84, 0)),
    ((.0, .16, .06), (.1, .4, .045), (.17, .66, .035), (.24, .93, .02)),
    ((.0, .12, .065), (.16, .3, .05), (.31, .5, .04), (.45, .70, .02)),
]


# the crown of a farther tree, in the same units: (along, up, radius, depth)
BOWL = [(-.30, .50, .15, 0), (.26, .50, .16, 0), (-.04, .60, .20, 0), (-.38, .68, .15, .7), (-.19, .80, .15, .8),
        (.04, .86, .16, .8), (.24, .80, .16, .9), (.39, .66, .15, 1), (.08, .66, .14, 1), (-.16, .62, .12, .9)]


def sky_stops(art):
    return [(y, ramp('ga_sky', s)) for y, s in PLAN[art]['sky']]


def sky(cv, P):
    """The sunrise: the sky warms toward the right, where the sun is about to clear the woods."""
    s = np.interp(YY, [a for a, _ in P['sky']], [b for _, b in P['sky']])
    warm = np.clip(1 - np.hypot((XX - 70) / 46, (YY - P['cam'].vy + 4) / 26), 0, 1)
    cv.lay(np.ones((N, N), bool), 'ga_sky', np.minimum(s + 1.8 * warm, 9.9))


def woods(cv, P):
    """A low hazy line of woods behind the orchard, in unlike rounded heads."""
    vy = P['cam'].vy
    for lift, step, seed, wide in ((3.2, 6.0, 3, 4.4), (1.2, 4.2, 9, 3.4)):
        head = np.abs(np.sin(XX / wide + 2.6 * vn(XX, 0 * XX, 11.0, seed)))
        top = vy - lift - 2.2 * head - 1.6 * vn(XX, 0 * XX, 9.0, seed + 1) + 1.0
        cv.lay((YY >= np.round(top)) & (YY <= vy + 2), 'ga_haze', whole(step + .5 * (YY - top), 2))


def spots(P):
    """Every tree as (x, z, seed), far to near."""
    out = []
    for i, x in enumerate(ROWS):
        z, j = P['first'], 0
        while z < P['last']:
            out.append((x + 0.3 * (float(_hash(i, j, 4)) - .5), z, 10 * i + j))
            z, j = z + P['step'], j + 1
    return sorted(out, key=lambda t: (-t[1], abs(t[0])))


def ground(cv, P):
    """Red clay, a strip of grass along each row, and the trees' long violet shade across both."""
    gx, gz = P['cam'].ground()
    on = YY >= P['cam'].vy
    off = (gx - ROWS[0] + GAP / 2) % GAP - GAP / 2          # how far from the nearest row
    rough = vn(gx * 3, gz * 3, 1.6, 21)
    inside = gz < P['last'] + 1.5
    shade = np.zeros((N, N))
    for x, z, seed in spots(P):                                  # the shade falls to the left and a little toward us
        ux, uz = x - gx, gz - z + 0.42 * (x - gx)
        wob = 0.9 + 0.35 * vn(gx * 2 + seed, gz * 2, 1.5, 23)
        shade = np.maximum(shade, np.hypot((ux - 3.6) / 2.7, uz / 1.15) < wob)
        shade = np.maximum(shade, (ux > 0) & (ux < 2) & (np.abs(uz) < .16))
    clay = 5.4 + 1.5 * (rough - .5) + 1.2 * np.clip((gz - 8) / 20, 0, 1)
    clay = np.where(np.abs(np.abs(off) - 1.9) < .28, clay - 1.0, clay)      # the wheel tracks
    clay = np.where(shade > 0, 1.9 + 1.2 * (rough - .5), clay)
    haze = np.clip((gz - 8) / 60, 0, .4)
    cv.lay(on, 'ga_peach_clay', clay, gz, .5, haze)
    grass = on & ((np.abs(off) < .75 + .5 * (rough - .5)) | ~inside)
    g = np.where(shade > 0, 2.6, 6.0) + 1.6 * (vn(gx * 4, gz * 2.5, 1.3, 25) - .5)
    cv.lay(grass, 'ga_leaf', g, gz, .5, haze)


def tree(cv, P, x, z, seed):
    """One peach tree at (x, z): the shaded flowers at its back, its dark vase of limbs, then flowers strung along each
    limb, palest on the side toward the sun."""
    px, py, m = P['cam'].at(x, z)
    H = TALL * m
    rnd = np.random.RandomState(seed)
    flip = -1 if rnd.rand() < .5 else 1
    haze = float(np.clip((z - 7) / 70, 0, .3))
    limbs = []
    for pts in LIMBS:
        lean, rise = 1 + .3 * (rnd.rand() - .5), 1 + .14 * (rnd.rand() - .5)
        limbs.append(spline([(px + flip * a * lean * H, py - b * rise * H, w * H) for a, b, w in pts], 14))
    big = H > 24
    size = .058 * H
    sprays = []                                                  # (x, y, radius, depth 0 back .. 1 front)
    for q in limbs:
        n = len(q)
        for t in np.arange(.46, 1.02, .10):
            a, b, _ = q[min(n - 1, int(t * n))]
            for depth in (0, .35, .7, 1) if t > .66 else (0, .35):
                ang, d = rnd.rand() * 2 * math.pi, (.085 + .03 * (depth < .5)) * H * math.sqrt(rnd.rand())
                sprays.append((a + d * math.cos(ang), b + .8 * d * math.sin(ang) - .02 * H,
                               size * (.75 + .6 * rnd.rand()) * (1.3 if depth == 0 else 1), depth))
    if not big:                                                  # farther off: a few clumps in the same open bowl
        sprays = [(px + flip * a * H, py - b * H, r * H * (.92 + .16 * rnd.rand()), d) for a, b, r, d in BOWL]
    sprays.sort(key=lambda s: s[3])
    my = py - .68 * H

    def flowers(front):
        for i, (cx, cy, r, depth) in enumerate(sprays):
            if (depth > .5) != front:
                continue
            ux, uy = XX - cx, YY - cy
            rag = _hash(XX, YY, seed + 1.0 * (i % 5)) if big else .5
            on = np.hypot(ux, uy * 1.1) < r * (.8 + .3 * rag)
            s = (3.6 + 2.0 * depth if big else 4.5) + 1.7 * (ux * SUN[0] + uy * SUN[1]) / max(r, 1) + .8 * (rag - .5)
            s = s + (5.0 if big else 9.0) * ((XX - px) * SUN[0] + (YY - my) * SUN[1]) / H
            cv.lay(on, 'ga_peach_bloom', np.clip(s, .8 if big else 2.4, 9.6), z, 1.0, haze)
    before = cv.mat.copy()
    flowers(False)
    wood = np.zeros((N, N), int)
    for q in limbs:
        for a, b, w in q[:int(len(q) * (.86 if big else .6))] if q[0][2] else ():
            n = max(1, int(round(w)))
            for i in range(n):
                c, r = int(round(a - w / 2 + i + .01)), int(round(b))
                if 0 <= c < N and 0 <= r < N:
                    wood[r, c] = 2 if n > 1 and i == n - 1 else max(1, wood[r, c])
    # only the wood that still joins the trunk shows between the flowers: a loose dark speck reads as a bird
    open_ = (wood > 0) & ~blooms(sprays, True, seed, big)
    seen = open_ & (YY > py - .2 * H)
    for _ in range(40):
        near = np.pad(seen, 1)
        near = sum(np.roll(np.roll(near, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1))[1:-1, 1:-1] > 0
        seen = near & open_
    cv.lay(seen, 'ga_wood', np.where(wood == 2, 5.4, 1.4), z, np.where(wood == 2, .6, 0), haze)
    flowers(True)
    # the crown's own shade on whatever flowers stand behind it keeps tree from tree
    crown = blooms(sprays, False, seed, big) | blooms(sprays, True, seed, big)
    edge = np.pad(crown, 1)
    edge = (edge | np.roll(edge, 1, 0) | np.roll(edge, -1, 0) | np.roll(edge, 1, 1) | np.roll(edge, -1, 1))[1:-1, 1:-1]
    rim = edge & ~crown & ~seen & (before == MATS.index('ga_peach_bloom'))
    cv.step[rim] = np.maximum(cv.step[rim] - 2.6, .6)


def blooms(sprays, front, seed, big):
    """Where a tree's flowers lie, at its back or its front."""
    on = np.zeros((N, N), bool)
    for i, (cx, cy, r, depth) in enumerate(sprays):
        if (depth > .5) == front:
            on |= np.hypot(XX - cx, (YY - cy) * 1.1) < r * (
                .8 + .3 * (_hash(XX, YY, seed + 1.0 * (i % 5)) if big else .5))
    return on


# ---- the farm truck: an old plain pickup, side on, its nose to the left

TRUCK = ['....cccc......',
         '...cggggc.o.o.',
         '...cggggcoOoOo',
         'hhhccccccbbbbb',
         'hhhccccdcbbbbb',
         'HHHCCCCCCBBBBB',
         'HkkkCCCCCBkkkB',
         '.kwk......kwk.']
PAINT = {'c': '#6FB4AC', 'h': '#86C4B6', 'b': '#5C9E9C', 'C': '#42808A', 'H': '#4A8C92', 'B': '#38707E', 'd': '#356C7A',
         'g': '#2C4468', 'k': '#1C1430', 'w': '#B8A8A8', 'o': '#F0C080', 'O': '#A8643C'}


def truck(im, P, cv):
    x0, foot, z = P['truck']
    near = (cv.far < z) & ((cv.mat == MATS.index('ga_peach_bloom')) | (cv.mat == MATS.index('ga_wood')))
    for j, row in enumerate(TRUCK):
        for i, ch in enumerate(row):
            x, y = x0 + i, foot - len(TRUCK) + 1 + j
            if ch in PAINT and not near[y, x]:                   # the nearer trees stand before it
                dot(im, x, y, PAINT[ch])


# ---- the bees: g gold, G its shade, k the dark band, h the head, W and w the pale wings

BEE = {
    'hover': ['..wWW..',
              '...WWw.',
              '.gkgk..',
              'kgkgkhh',
              '.GkGk..'],
    'sway': ['.wWW...',
             '..WWw..',
             '.gkgk..',
             'kgkgkhh',
             '.GkGk..'],
    'dip': ['...WW.',
            '..wWW.',
            '.gkW..',
            'kgkgk.',
            '.Gkgkh',
            '...Ghh'],
    'fly': ['wWW....',
            '.wWWW..',
            '.gkgkg.',
            'kGkGkhh'],
}
FUR = {'g': '#FFC930', 'G': '#D8882A', 'k': '#2C1634', 'h': '#2C1634', 'W': '#FFFDF6', 'w': '#D8D2EC'}

# each bee's round: (pose it starts, what it does, where its sprite's corner is, facing left)
ROUND = {
    True: [
        [(0, 'hover', 27, 20, 1), (3, 'sway', 27, 20, 1), (5, 'dip', 26, 20, 1), (9, 'hover', 27, 20, 1),
         (11, 'fly', 34, 27, 0), (12, 'fly', 30, 35, 1), (13, 'hover', 25, 42, 1), (15, 'dip', 24, 41, 1),
         (19, 'hover', 25, 42, 1), (21, 'fly', 32, 36, 0), (22, 'fly', 34, 27, 1), (23, 'hover', 27, 20, 1)],
        [(0, 'dip', 5, 17, 0), (4, 'hover', 4, 15, 0), (8, 'fly', 11, 11, 0), (9, 'hover', 18, 15, 0),
         (12, 'dip', 19, 16, 0), (16, 'hover', 18, 15, 0), (18, 'fly', 11, 11, 1), (19, 'hover', 4, 15, 0),
         (25, 'dip', 5, 17, 0)],
        [(0, 'hover', 25, 45, 1), (4, 'sway', 25, 45, 1), (8, 'hover', 25, 45, 1), (10, 'fly', 32, 50, 0),
         (11, 'hover', 24, 53, 1), (14, 'dip', 23, 53, 1), (21, 'hover', 24, 53, 1), (24, 'fly', 32, 50, 1),
         (25, 'hover', 25, 45, 1)],
    ],
    False: [
        [(0, 'hover', 29, 31, 1), (3, 'sway', 29, 31, 1), (5, 'dip', 28, 31, 1), (9, 'hover', 29, 31, 1),
         (11, 'fly', 35, 38, 0), (12, 'fly', 32, 44, 1), (13, 'hover', 28, 50, 1), (15, 'dip', 27, 49, 1),
         (19, 'hover', 28, 50, 1), (21, 'fly', 33, 44, 0), (22, 'fly', 35, 38, 1), (23, 'hover', 29, 31, 1)],
        [(0, 'dip', 6, 30, 0), (4, 'hover', 5, 28, 0), (9, 'fly', 12, 28, 0), (10, 'hover', 19, 28, 1),
         (18, 'fly', 12, 28, 1), (19, 'hover', 5, 28, 0), (25, 'dip', 6, 30, 0)],
        [(0, 'hover', 29, 51, 1), (4, 'sway', 29, 51, 1), (8, 'hover', 29, 51, 1), (10, 'fly', 36, 55, 0),
         (11, 'hover', 27, 58, 1), (14, 'dip', 26, 57, 1), (21, 'hover', 27, 58, 1), (24, 'fly', 36, 55, 1),
         (25, 'hover', 29, 51, 1)],
    ],
}


def bees(im, art, p):
    for way in ROUND[art]:
        _, pose, x0, y0, left = [w for w in way if w[0] <= p][-1]
        for j, row in enumerate(BEE[pose]):
            for i, ch in enumerate(row[::-1] if left else row):
                if ch in FUR:
                    dot(im, x0 + i, y0 + j, FUR[ch])


# ---- petals, and the light that creeps along the rows

# each petal: the pose it lets go, where, the row it lands on, the phase of its sway
PETALS = {True: [(8, 24, 38, 56, .4), (12, 29, 33, 59, 2.0), (15, 20, 40, 53, 3.4), (18, 31, 36, 50, 5.0)],
          False: [(8, 25, 44, 58, .4), (12, 30, 40, 61, 2.0), (15, 21, 46, 56, 3.4), (18, 32, 42, 54, 5.0)]}


def petals(im, art, p):
    for p0, x0, y0, land, ph in PETALS[art]:
        t = (p - p0) % BEATS
        y = y0 + 1.6 * t
        if y > land + 10:
            continue
        x = x0 + .8 * min(t, (land - y0) / 1.6) + 1.3 * math.sin(.8 * min(t, (land - y0) / 1.6) + ph)
        dot(im, round(x), round(min(y, land)), ramp('ga_peach_bloom', 8.8), 1.0 if y <= land + 6 else .5)


def creep(P, p, far):
    """How far the sunlight lifts each place at pose p: a soft swell that runs from the far trees to the near ones."""
    t = (p - 6 - 8 * np.clip((30 - far) / 24, 0, 1)) / 14.0
    return np.where((t > 0) & (t < 1), 1.5 * np.sin(math.pi * np.clip(t, 0, 1)) ** 2, 0.0)


# petals that fell before, as (column, row), and the clover in the grass
FALLEN = {True: [(7, 58), (10, 60), (19, 57), (5, 61), (22, 52), (26, 58), (31, 55), (2, 59), (14, 60), (28, 62),
                 (33, 50), (36, 60)],
          False: [(15, 61), (25, 60), (12, 62), (29, 60), (34, 58), (37, 62), (30, 55), (22, 62)]}


CLOVER = {True: [(21, 57), (22, 58), (20, 59), (17, 60), (18, 60)],
          False: [(24, 61), (25, 62), (22, 62), (20, 63), (21, 63)]}


def fallen(im, art):
    for x, y in CLOVER[art]:
        dot(im, x, y, '#FFF4E2')
    for i, (x, y) in enumerate(FALLEN[art]):
        dot(im, x, y, ramp('ga_peach_bloom', 6.0 + 1.2 * (i % 3)))


def clouds(cv):
    """Two thin drifts of morning cloud, rose below and peach above, in the art version's open sky."""
    for cx, cy, half, seed in ((50, 9.5, 17, 5), (20, 4.5, 11, 8)):
        u = (XX - cx) / half
        thick = 1.7 * np.sqrt(np.clip(1 - u * u, 0, 1)) * (.5 + vn(XX, 0 * XX, 4.5, seed))
        v = YY - cy - .9 * u
        on = (v > -thick) & (v < .7 * thick)
        cv.lay(on, 'ga_sky', np.where(v < -.2 * thick, 7.4, 5.9))


_STILL = {}


def still(art):
    if art not in _STILL:
        P, cv = PLAN[art], Canvas()
        sky(cv, P)
        if art:
            clouds(cv)
        woods(cv, P)
        ground(cv, P)
        for x, z, seed in spots(P):
            if P['cam'].at(x, z)[0] < 70:                        # beyond the edge, but for its shade
                tree(cv, P, x, z, seed)
        if not art:                                              # on the face nothing beside the clock changes
            cv.recv[YY < 28] = 0
        _STILL[art] = cv
    return _STILL[art]


def frame_at(p, art):
    P, cv = PLAN[art], still(art)
    im = cv.colour(creep(P, p, cv.far))
    truck(im, P, cv)
    fallen(im, art)
    petals(im, art, p)
    bees(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'orchard')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('ga_sky', SKY_TEXT_MIN + i / 10))) for t in TEXT for i in range(75)) >= 4.5
    skies = {'sunrise': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
