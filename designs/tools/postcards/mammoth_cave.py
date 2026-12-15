"""mammoth-cave: Mammoth Cave, a design of the Kentucky series.

The picture. One of the great dry passages of Mammoth Cave: a broad tunnel with a nearly flat ceiling, whose limestone walls
step up in long level ledges and sweep away round a bend into the dark. A line of tiny visitors in jackets of four colours
walks along a pale path on its floor. Every fourth one carries a lantern, and each lantern throws a warm pool on the near wall
that climbs it ledge by ledge. A last small glow lies on the far bend, where the line has gone. Dark near rock at the sides
and overhead puts us inside the passage.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat. Frame 0: the line on the path. It walks on, and
the light moves along the wall with it. One visitor stops and lifts a lantern, the others wait, and the high ledges light
up; a bat crosses in front of the lit wall. The lantern comes down and the line walks on. Each visitor ends at the
place of the fourth one ahead, who wears the same colours, so the loop closes while everyone walks one way.

The face. The same passage from further back and lower down: the dark plain ceiling is behind the clock, and the light lies
under it; nothing at x 10-54 above row 28 changes.

The text pair and the helpers vn, ease, colours, whole, curve and beat come from the series' opener (bluegrass_foals.py); the
ky_mammoth_* ramps belong to this design.

Helpers to copy:
- Passage: a tunnel in metres (a plan that bends, a cross-section of beds that jut out unlike distances), one ray per sample;
  it keeps where each sample lands and which way the rock faces, so that light is cheap to lay for every pose;
- light: lamps in metres, laid as steps of the rock's own ramp, with a place of their own beside the wall (`beside`);
- near_rock: a dark uneven arch of near rock, without which lit ledges under a plain ceiling read as a sunset sky;
- visitor: a five-row figure, two columns wide in every row, with a lantern held low or high.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mammoth-cave'
FRAMES, SPEED = 48, 200
META = {"title": "Mammoth Cave", "category": "nature",
        "description": "A line of tiny visitors walks through a vast passage of Mammoth Cave, their lanterns lighting the "
                       "limestone ledges as a bat crosses. #kentucky #cave #pixelart"}
# the series' pair for dusk, night and indoor scenes, light on dark: a silver-mint clock and a gold date
TEXT_DARK = ('#E2F6E2', '#FFD45E')
TEXT_DARK_MAX_LUMA = 0.114

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # limestone under a lantern: slate violet (0-3), mauve and rose (4-5), terracotta rose (6), amber (7-8), pale gold (9-10)
    'ky_mammoth_rock': pk.make_ramp(['#221E3A', '#403C5A', '#685C7C', '#AE6A72', '#EC9C58', '#FFE4A0']),
    # the trodden earth of the floor: plum (0-3), russet (4-6), ochre (7-8), gold (9-10)
    'ky_mammoth_floor': pk.make_ramp(['#26203C', '#443A5C', '#704C68', '#AE685C', '#E29A50', '#FFDA90']),
    # the path: dusty lilac (0-3), rose sand (4-6), cream (7-10)
    'ky_mammoth_path': pk.make_ramp(['#56507A', '#82709A', '#B88E9C', '#E6B48C', '#FFDC9C', '#FFF2CC']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)
S = 4                                 # samples a pixel each way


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


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


# ---- the plan

# the beds of the walls, from the floor up: (height of the bed's foot in metres, distance of its face from the middle of the
# passage, its own tone in steps, how much of a lantern's light it takes, the length of its blocks). Thick beds stand out;
# the thin ones between them are cut back and stay dark. The higher beds jut out further over the floor.
LOW_BEDS = [(0.0, 10.4, -0.2, 0.9, 3.4), (2.3, 11.6, -1.8, 0.16, 5.0), (2.8, 9.7, 0.3, 1.0, 4.2), (4.9, 10.9, -1.8, 0.16, 5.0),
            (5.4, 8.6, 0.1, 1.0, 5.2), (7.0, 9.8, -1.7, 0.16, 5.0), (7.5, 7.2, 0.4, 1.0, 6.0), (9.0, 5.4, 0.0, 0.9, 7.0)]
HIGH_BEDS = [(0.0, 10.4, -0.2, 0.9, 3.4), (2.3, 11.6, -1.8, 0.16, 5.0), (2.8, 9.9, 0.3, 1.0, 4.2), (5.2, 11.2, -1.8, 0.16, 5.0),
             (5.8, 9.2, 0.1, 1.0, 5.2), (7.6, 10.2, -1.7, 0.16, 5.0), (8.1, 8.6, 0.4, 1.0, 4.4), (10.6, 9.6, -1.7, 0.16, 5.0),
             (11.1, 7.4, 0.1, 1.0, 6.0), (12.9, 5.6, 0.2, 0.9, 7.0)]

SEAMS = 250                           # which of the blocks' upright seams show: none runs on through a joint into a cross

# rocks: boulders on the floor, (sprite, left column, foot row, flipped), far to near
PLAN = {
    True: dict(cracks=[(-2.2, 2.0, 91), (3.4, 2.4, 92)], eye=(1.8, 4.8), focal=46.0, vp=(39.0, 39.0), bend=(15.0, 0.030), top=14.2, beds=HIGH_BEDS, wall=4.0, roof=3.0, floor=3.4,
               path=[(-6, 55.0), (4, 54.6), (14, 53.0), (24, 51.6), (34, 49.0), (42, 46.4), (48, 44.6), (54, 43.4)],
               width=[(0, 3.2), (30, 2.4), (46, 1.5), (56, 1.0)], first=15, gap=7, near=6.8, sizes=(34, 50), far=(51, 43.6, 5.0, 6.5), clear=None, bat=[(0, 30), (20, 24), (40, 26), (64, 33)],
               rocks=[('mid', 57, 49, 0), ('small', 49, 55, 0), ('big', 51, 62, 0), ('small', 45, 63, 0), ('crag', -2, 61, 1), ('small', 8, 63, 1)]),
    False: dict(cracks=[], eye=(1.8, 4.2), focal=40.0, vp=(39.0, 44.0), bend=(15.0, 0.030), top=10.4, beds=LOW_BEDS, wall=4.0, roof=3.0, floor=3.4,
                path=[(-6, 57.6), (4, 57.2), (14, 56.0), (24, 54.8), (34, 52.6), (42, 50.4), (48, 48.8), (54, 47.8)],
                width=[(0, 3.0), (30, 2.4), (46, 1.5), (56, 1.0)], first=15, gap=7, near=6.8, sizes=(34, 50), far=(51, 48.2, 3.4, 5.0), clear=28, bat=[(0, 37), (20, 33), (40, 34), (64, 39)],
                rocks=[('mid', 57, 53, 0), ('big', 53, 62, 0), ('small', 47, 61, 0), ('crag', -3, 63, 1)]),
}


# ---- the passage

class Passage:
    """The tunnel seen by one camera. For every sample of the panel: where its ray lands (p), which way the rock faces (n),
    how far away (t), and whether it is floor, wall or ceiling, with the rock's own tone there."""

    def __init__(self, art):
        P = self.P = PLAN[art]
        g = (np.arange(N * S) + 0.5) / S - 0.5
        sx, sy = np.meshgrid(g, g)
        d = np.stack([(sx - P['vp'][0]) / P['focal'], -(sy - P['vp'][1]) / P['focal'], np.ones_like(sx)], -1).reshape(-1, 3)
        o = np.array([P['eye'][0], P['eye'][1], 0.0])
        t = np.full(len(d), 4.0)
        go, far = np.arange(len(d)), 110.0
        while len(go):                                    # walk every ray until it is inside the rock
            on = t[go] + 0.05 + 0.005 * t[go]
            free = self.solid(o + d[go] * on[:, None]) <= 0
            t[go[free]] = on[free]
            go = go[free & (on < far)]
        a, b = t, t + 0.05 + 0.005 * t
        for _ in range(8):
            m = (a + b) / 2
            s = self.solid(o + d * m[..., None]) > 0
            a, b = np.where(s, a, m), np.where(s, m, b)
        self.t = a.reshape(sx.shape)
        self.p = (o + d * a[..., None]).reshape(sx.shape + (3,))
        e = 0.10
        n = np.stack([self.solid(self.p - np.eye(3)[i] * e) - self.solid(self.p + np.eye(3)[i] * e) for i in range(3)], -1)
        self.n = n / (np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9)
        h, u = self.p[..., 1], self.p[..., 0] - self.mid(self.p[..., 2])
        z = self.p[..., 2]
        wide, self.tone, self.take = self.half(h, u, z)
        self.kind = np.stack([self.low(u, z) - h, np.abs(u) - wide, h - self.high(u, z)]).argmax(0)    # floor, wall, ceiling
        self.kind = np.where((self.kind == 1) & (h > self.P['top'] - 0.5), 2, self.kind)
        self.u = u

    def mid(self, z):
        z0, k = self.P['bend']
        x = np.clip(z - z0, 0, None)
        return np.where(x < 25, k * x ** 2, k * 25 * (2 * x - 25))

    def low(self, u, z):
        """The floor: level in the middle, heaped with fallen rock against the walls."""
        return 1.3 * ease((np.abs(u) - 7.4) / 2.6) * (0.4 + vn(z, u, 2.2, 5))

    def high(self, u, z):
        return self.P['top'] + 0.25 * vn(u, z, 7, 3)

    def half(self, h, u, z):
        """How far the wall's face is from the middle at height h, the tone of the bed there and how much light it takes."""
        side = np.where(u < 0, 0, 40)
        beds = self.P['beds']
        out, tone, take = np.full(h.shape, beds[0][1]), np.zeros(h.shape), np.ones(h.shape)
        for i, (foot, wide, own, gets, long) in enumerate(beds):
            run = z / long + 0.8 * vn(z, side, 5.0, 60 + i) + 0.37 * i
            block = np.floor(run)                         # blocks of unlike length
            w = wide + 1.7 * (_hash(block, side, 20 + i) - 0.5) + 0.6 * (vn(z, side, 8.0, 40 + i) - 0.5)
            f = np.clip((h - foot - 0.25 * (vn(z, side, 6.0, 80 + i) - 0.5)) / 0.12 + 0.5, 0, 1) if i else np.ones(h.shape)
            out = out + (w - out) * f
            seam = ((run - block) * long < 0.16 + 0.010 * z) & (_hash(block, side, SEAMS + i) < 0.55) & (i + 1 < len(beds))
            if i == len(beds) - 3:                        # a dark joint high on both sides makes a pair of eyes: only on the left
                own, gets = np.where(u < 0, own, 0), np.where(u < 0, gets, 1)
            tone = np.where(f >= 0.5, own + 1.5 * (_hash(block, side, 30 + i) - 0.5) - 1.8 * seam, tone)
            take = np.where(f >= 0.5, gets, take)
        return out, tone, take

    def solid(self, q):
        """Above 0 inside the rock."""
        h, z = q[..., 1], q[..., 2]
        u = q[..., 0] - self.mid(z)
        return np.maximum(np.maximum(self.low(u, z) - h, np.abs(u) - self.half(h, u, z)[0]), h - self.high(u, z))

    def spot(self, x, y, up=0.0):
        """The place in metres on the level floor that shows at (x, y), raised by `up`."""
        P = self.P
        z = P['eye'][1] * P['focal'] / (y - P['vp'][1])
        return np.array([P['eye'][0] + (x - P['vp'][0]) * z / P['focal'], up, z])

    def beside(self, x, up):
        """The place 3 metres in front of the left wall that shows at column x, at the height `up`."""
        P = self.P
        z = np.arange(8.0, 60.0, 0.25)
        side = self.mid(z) - P['near']
        z = float(np.interp(x, P['vp'][0] + P['focal'] * (side - P['eye'][0]) / z, z))
        return np.array([float(self.mid(np.array(z))) - P['near'], up, z])

    def light(self, lamps):
        """Steps of light from lamps of (place for the floor, place for the walls, strength, reach in metres). The walls have
        their own place, beside the wall just behind the lantern, so that each pool climbs the rock above its visitor."""
        e = np.zeros(self.t.shape)
        for ground, wall, strong, reach in lamps:
            v = np.where((self.kind == 0)[..., None], ground, wall) - self.p
            d = np.linalg.norm(v, axis=-1) + 1e-6
            face = np.clip((v * self.n).sum(-1) / d, 0, 1)
            e += strong * (0.30 + 0.70 * face) / (1 + (d / reach) ** 2) ** 1.5
        take = np.choose(self.kind, [0.72 + 0 * e, self.take * np.where(self.u > 0, 0.55, 1), 0.35 + 0 * e])
        return 7.2 * (1 - np.exp(-e)) * take


def down(a):
    return a.reshape(N, S, N, S).mean((1, 3))


_P = {}


def passage(art):
    if art not in _P:
        _P[art] = Passage(art)
    return _P[art]


def cave(art, lamps):
    """The passage lit by lamps, as a picture."""
    G, P = passage(art), PLAN[art]
    n, z = G.n, G.t
    u, far = G.u, G.p[..., 2]
    ground = P['floor'] + 0.7 * (vn(u, 0.4 * far, 1.8, 12) - 0.5)
    roof = P['roof'] + 0 * z
    for at, sway, seed in P['cracks']:                            # long joints in the ceiling, running along the passage
        roof = np.where(np.abs(u - at - sway * (vn(far, 0 * far, 7, seed) - 0.5)) < 0.18 + 0.008 * z, roof - 1.2, roof)
    base = np.choose(G.kind, [ground, P['wall'] + G.tone, roof])
    base = base + np.where(G.kind == 1, 0.5 * n[..., 0] - 0.9 * np.clip(-n[..., 1], 0, 1) + 0.6 * np.clip(n[..., 1], 0, 1), 0)
    base = base - 3.0 * ease((z - 30) / 26)                       # into the dark
    lit = G.light(lamps)
    if P['clear'] is not None:
        soft = np.maximum(ease((YY - P['clear']) / 8), ease((np.abs(XX - 32) - 22) / 9) * ease((YY - 8) / 20))
        lit = lit * np.repeat(np.repeat(soft, S, 0), S, 1)
    s = np.where(G.kind == 0, base + lit, np.minimum(base + lit, 9.0))      # rock never goes as pale as the lanterns
    im = np.zeros((N, N, 3))
    kinds = np.stack([down(G.kind == i) for i in range(3)]).argmax(0)
    floor = np.repeat(np.repeat(kinds == 0, S, 0), S, 1)
    same = (G.kind == 0) == floor                                 # each pixel takes the material it shows most of
    tone = down(np.where(same, s, 0)) / np.maximum(down(same), 1e-6)
    tone = whole(tone)
    near = np.stack([np.roll(tone, q, (0, 1)) for q in ((0, 1), (0, -1), (1, 0), (-1, 0))])
    lone = (near < tone).all(0) & (kinds > 0)                     # no speckle: a lone bright pixel takes its neighbours' tone,
    lone |= (near != tone).all(0) & (kinds > 0) & (XX > P['vp'][0] + 8) & (YY < P['vp'][1] - 8)     # and any on the right wall
    tone = np.where(lone, whole(np.median(near, 0)), tone)
    im[:] = colours('ky_mammoth_rock', tone)
    on = kinds == 0
    im[on] = colours('ky_mammoth_floor', tone)[on]
    row, wide = curve(P['path'], XX), curve(P['width'], XX)
    on = (np.abs(YY - row + 0.4 * (vn(XX, 0 * XX, 3, 9) - 0.5)) <= wide / 2) & (kinds == 0)
    im[on] = colours('ky_mammoth_path', whole(tone + 0.3))[on]
    return im, down(lit)


# ---- boulders

# T the top, L the face toward the lanterns, D the face toward us, d its darkest part
ROCKS = {'crag': ["...TTTT...",
                  "..TTTTTT..",
                  ".LTTTTTTD.",
                  ".LLTTTTDDD",
                  "LLLLTTDDDD",
                  "LLLLLDDDDD",
                  "LLLLDDDDDD",
                  ".LLLDDDDDd",
                  ".LLLDDDDdd",
                  "LLLLDDDDdd",
                  "LLLDDDDddd"],
         'big': ["....TTTTT...",
                 "..TTTTTTTTT.",
                 ".LTTTTTTTTDD",
                 "LLLTTTTTDDDD",
                 "LLLLTDDDDDDD",
                 "LLLLDDDDDDDd",
                 ".LLLDDDDDddd",
                 ".LLLDDDddddd"],
         'mid': ["..TTTT..",
                 ".TTTTTT.",
                 "LLTTTDDD",
                 "LLLDDDDd",
                 ".LLDDddd"],
         'small': [".TTT.",
                   "LLTDD",
                   "LLDDd"]}


def boulder(im, lit, kind, x, foot, flip):
    """A fallen block in three flat faces, lit as the ground at its foot is."""
    rows = ROCKS[kind]
    cx = min(N - 1, max(0, x + len(rows[0]) // 2))
    e = float(lit[min(N - 1, foot - 1), cx]) / 0.72
    tone = {'T': 4.4 + 0.5 * e, 'L': 4.8 + 0.4 * e, 'D': 2.2 + 0.2 * e, 'd': 1.2}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            px, y = x + i, foot - len(rows) + 1 + j
            if ch in tone and 0 <= px < N and 0 <= y < N:
                im[y, px] = colours('ky_mammoth_rock', whole(np.array(tone[ch])))


# the near rock we look past, as its edge: the first free column on the left and the last on the right, by row, and how deep it
# hangs at the top, by column
NEAR = {True: dict(left=[(0, 17), (4, 12), (9, 9), (12, 8), (13, 5), (22, 4), (29, 3), (30, 1), (38, 0), (64, 0)],
                   right=[(0, 49), (3, 53), (8, 55), (9, 57), (18, 58), (19, 60), (30, 61), (38, 63), (64, 64)],
                   top=[(0, 9), (12, 5), (18, 4), (19, 2), (30, 3), (31, 2), (40, 1), (46, 2), (52, 5), (64, 9)]),
        False: dict(left=[(0, 9), (5, 8), (6, 6), (14, 5), (15, 4), (24, 3), (25, 2), (34, 1), (42, 0), (64, 0)],
                    right=[(0, 55), (6, 56), (7, 58), (16, 59), (17, 60), (27, 61), (36, 62), (44, 64), (64, 64)],
                    top=[(0, 13), (6, 8), (9, 5), (14, 3), (30, 2), (31, 1), (44, 2), (50, 4), (57, 9), (64, 15)])}


def near_rock(im, art):
    """A dark ledge of the near wall on each side and overhead, in two flat tones, so that we stand inside the passage."""
    def edge(pts, at):
        return np.interp(at, [q[0] for q in pts], [q[1] for q in pts])
    P = NEAR[art]
    left, right = np.round(edge(P['left'], YY)), np.round(edge(P['right'], YY))
    top = np.round(edge(P['top'], XX))
    for deep, tone in ((0, 2.0), (3, 1.0)):
        on = (XX < left - deep) | (XX > right + deep) | (YY < top - deep)
        im[on] = colours('ky_mammoth_rock', np.array(tone))


# ---- the visitors

# head: hair and skin; jacket: shade and light; trousers: shade and light. Four looks, repeated along the line.
LOOKS = [('#4A2A34', '#F0B080', '#A82C48', '#F0584C', '#2C2C58', '#4E4E80'),
         ('#2A2038', '#B87452', '#1E7C88', '#48C4B4', '#3A2C40', '#6A4A58'),
         ('#5C3428', '#FFD0A0', '#4448A0', '#7C8CE4', '#33284C', '#5E4C70'),
         ('#2A2038', '#D89468', '#C88A28', '#FFD458', '#2C3058', '#50588C')]
LANTERNS = (0,)                       # which looks carry one


BAT = [["b.....b",              # wings up, level and down; the ears are the two single pixels of the last
        "bb.b.bb",
        ".bbBbb.",
        "..bBb.."],
       ["..b.b..",
        "bbbBbbb",
        "bb.B.bb",
        "......."],
       ["..b.b..",
        ".bbBbb.",
        "bb.B.bb",
        "b.....b"]]
FLAP = [0, 1, 2, 1]


def hand(x, foot, lift):
    """Where a lantern's upper pixel is."""
    return x + 2, foot - (2, 4, 6)[lift]


def visitor(im, depth, look, x, foot, tall, stride, lift):
    """One visitor walking right, two columns wide in every row: feet on row `foot`, `tall` rows high (5, 4 or 3). lift: 0 the
    lantern hangs low, 1 it is level with the face, 2 overhead. Rock nearer than the visitor hides it."""
    hair, skin, d, c, t0, t1 = LOOKS[look]
    feet = (t0, t1) if stride == 0 else (None, t1)
    rows = {5: [(hair, skin), (d, c), (d, c), (t0, t1), feet], 4: [(hair, skin), (d, c), (d, c), feet],
            3: [(hair, skin), (d, c), (t0, t1)]}[tall]
    px = {(x + i, foot - tall + 1 + j): col for j, row in enumerate(rows) for i, col in enumerate(row) if col}
    if look in LANTERNS:
        lx, ly = hand(x, foot, lift)
        if tall > 3:
            px[lx, ly] = '#FFF4C8'
        px[lx, ly + 1] = '#FFB444'
        if lift == 2:
            px[lx, ly + 2] = c
    for (i, j), col in px.items():
        if 0 <= i < N and depth[j, i]:
            im[j, i] = rgb(col)


# how far the line walks in each pose, and how high the lantern is: it walks, waits while one looks up, and walks on
STEPS = [1, 1, 2, 1, 1, 2, 1, 2, 1, 2] + [0] * 11 + [2, 1, 1, 2, 1, 1, 2, 1, 1, 1, 1]
WALK = [sum(STEPS[:p]) for p in range(BEATS)]
LIFT = [0] * 10 + [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1] + [0] * 11


def line(art, p):
    """Every visitor at pose p: (look, column, foot row, height, stride, lift), far to near. Those who are off the panel
    count too, for their light comes round the corner before them."""
    P = PLAN[art]
    out = []
    for i in range(-9, 9):
        x = P['first'] + i * P['gap'] + WALK[p]
        foot = int(round(float(curve(P['path'], min(x + 0.5, 64)))))
        tall = 5 if x < P['sizes'][0] else 4 if x < P['sizes'][1] else 3
        out.append((-i % 4, x, foot, tall, WALK[p] % 2 if i % 2 else 1 - WALK[p] % 2, LIFT[p] if i == 0 else 0))
    return out[::-1]


def bat_at(art, p):
    """The bat's pose and place, or None: it comes out of the dark bend and crosses to the left."""
    q = p - 8
    if not 0 <= q < 11:                   # it is left out once only a sliver of wing would show
        return None
    x = 60 - 6 * q
    return BAT[FLAP[q % 4]], x, int(round(float(curve(PLAN[art]['bat'], x + 3))))


def frame_at(p, art):
    G, P = passage(art), PLAN[art]
    people = line(art, p)
    fx, fy, strong, reach = P['far']
    lamps = [(G.spot(fx, fy, 1.5), G.spot(fx, fy, 1.5), strong, reach)]
    for look, x, foot, _, _, lift in people:
        if look in LANTERNS:
            on = float(ease((x + 26) / 12) * ease((60 - x) / 12))          # its light comes and goes out of sight
            if on:
                up = (2.0, 3.6, 5.2)[lift]
                lamps.append((G.spot(x + 2, foot, (1.1, 2.0, 2.8)[lift]), G.beside(x + 2, up), (2.9, 3.0, 3.1)[lift] * on, (4.1, 4.8, 5.6)[lift]))
    im, lit = cave(art, lamps)
    z = G.t[S // 2::S, S // 2::S]
    for v in people:
        if -3 < v[1] < N:
            visitor(im, z >= G.spot(v[1], v[2])[2] - 3, *v)
    near_rock(im, art)
    for rock in P['rocks']:
        boulder(im, lit, *rock)
    bat = bat_at(art, p)
    if bat:
        rows, x, y = bat
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.' and 0 <= x + i < N:
                    im[y + j, x + i] = rgb('#17122E' if ch == 'b' else '#3A2848')
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lanterns')


if __name__ == '__main__':
    colour = hexc(colours('ky_mammoth_rock', np.array(whole(PLAN[False]['roof']))))
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK,
                                 skies={'ceiling': [(0, colour), (63, colour)]})
    pk.finish(problems, code)
