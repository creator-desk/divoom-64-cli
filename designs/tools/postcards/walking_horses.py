"""walking-horses: Walking Horse Country, in the Tennessee series.

The picture. Golden hour over a rolling Middle Tennessee pasture. Two long soft swells of grass, gold on the side toward
the sun and deep green in the hollows, under a plain honey-coloured sky with low wooded hills in the haze. On the far swell,
right of the middle, a red barn with a plain gable roof and a pale door stands in front of one big tree, and both throw long
shadows down the grass. A white board fence climbs over the swells behind the horses, smaller and smaller, to the left.

Something alive. Two mares and two foals cross the near swell in file toward the sun: a bay with a light chestnut foal,
and a black mare with a gold edge along her back and a bay foal. Swallows skim low over the grass the other way.

The story, once a loop (48 frames at 200 ms). Frame 0: all four on the panel, heads up. They walk on. The last foal
stops and puts its nose down to the grass; the black mare halts and turns her head to look back; the foal looks up, and
canters after her. One breath of wind crosses the grass. Each horse leaves at the left edge and comes in again at the right
within the loop, a lap longer than the panel and the horse together, so nobody appears or vanishes in the open and all are
back in their places when the loop ends.

The walk. Each body is one fixed hand-drawn shape that goes three pixels a step, its head nodding. The four legs take
turns, three on the ground and one in the air, and a hoof on the ground keeps its own pixels while the body passes over
it (`leg`). Each horse steps on two frames of every three, the mares on different ones from each other and from the foals
(`slot`), so little of the picture changes at once.

The face. The scene is drawn again with a lower horizon and smaller horses, barn and tree; the clock and the date sit on
open sky, and nothing at x 10-54 above row 28 changes.

The tn_* ramps, the text pair and the small helpers are the series' own, from smokies_wildflowers.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'walking-horses'
FRAMES, SPEED = 48, 200
META = {"title": "Walking Horse Country", "category": "nature",
        "description": "Mares and foals cross a rolling Tennessee pasture at golden hour, past a white fence and a red barn, "
                       "with swallows low over the grass. #tennessee #horses #pixelart"}
# the series' day pair, dark on pale: a hemlock-green clock and a russet date
TEXT = ('#06302E', '#581A08')

pk.register_ramps({
    # the series' hills in haze: near blue-green (0-2), middle (3-5), far soft green (6-8), sunlit haze (9-10)
    'tn_haze': pk.make_ramp(['#1C4E5E', '#34767A', '#5A9C88', '#8ABE94', '#BAD8A2', '#E6ECBA']),
    # the series' pasture: hemlock shade (0-2), moss (3-5), sunlit (6-8), glow (9-10)
    'tn_moss': pk.make_ramp(['#0C2E38', '#1C5240', '#447C34', '#82A834', '#C0CC4C', '#F2EC94']),
    # the series' barn red: maroon (0-2), red (3-5), orange (6-7), peach (8-10)
    'tn_rust': pk.make_ramp(['#3A1238', '#7A1E34', '#C03A28', '#EE6A30', '#FFA45C', '#FFDCA4']),
    # the series' white paint: blue-violet shade (0-3), lilac (4-5), soft white (6-8), cream (9-10)
    'tn_petal': pk.make_ramp(['#4A4C92', '#7C82C0', '#AAB6DC', '#D2DEF0', '#F0F2DA', '#FFFAE4']),
    # the series' timber and horses: plum-brown (0-2), chestnut (3-5), honey (6-7), sunlit (8-10)
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    # this design's sky: soft green-gold high up (0-3), honey (4-7), pale gold by the sun (8-10); every step is safe
    # behind the text
    'tn_horses_sky': pk.make_ramp(['#A0BA92', '#BEC48A', '#DACA7C', '#EFCC74', '#FBDA88', '#FFEDB4']),
    # and its swallows: blue-black, dusk blue, rust-cream breast
    'tn_horses_wing': pk.make_ramp(['#14204C', '#22386C', '#4A5C8C', '#F0D0A0']),
})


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name == 'tn_horses_sky' else 2))[on]


# ---- sky, hills and swells

def sky(T, P):
    """Plain honey light, palest round the sun, which is just off the panel on the left."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r, up = P['sun']
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.5 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(P['clouds']):       # long thin clouds, lit along their lower edge
        u = (XX - cx) / half
        y0 = cy + 0.05 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.75 + 0.5 * vn(XX, 0 * XX, 7, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.2 + 1.4 * (YY >= np.round(y0)), s)
    T.put(YY < N, 'tn_horses_sky', whole(s, 4))


def hills(T, layers):
    """Low wooded hills in the haze, far to near: (line, step, depth of the crowns)."""
    for i, (line, step, rag) in enumerate(layers):
        top = np.round(curve(line, XX) - rag * np.abs(np.sin(XX / 3.1 + 2.6 * vn(XX, 0 * XX, 6, 30 + i))))
        d = YY - top
        T.put(d >= 0, 'tn_haze', whole(step + 0.8 * (d < 1) + 0.16 * np.clip(d, 0, 6) - 0.012 * XX, 2))


def swell(T, B, seed):
    """One long swell of pasture. B: its skyline, the light along it (column, step), how far the light falls toward the
    hollow, and how deep the fine upright grass shows."""
    top = np.round(curve(B['line'], XX))
    on = YY >= top
    d = YY - top
    lean = XX + B['lean'] * d
    s = curve(B['light'], lean) - B['fall'] * ease(d / B['deep'])
    s = s + 0.9 * np.sin((lean + 9 * vn(XX, YY, 17, seed)) / B['roll']) * ease(d / 5)
    s = s + B['grass'] * (vn(XX + 0.3 * YY, YY * 0.36, 1.35, seed + 1) - 0.5) * ease(d / 9)
    s = s + 0.8 * (d < 1)
    T.put(on, 'tn_moss', whole(np.clip(s, 1.5, 9.2), 1))
    return on


# ---- the fence, the barn and the tree

def fence(T, F):
    """White boards on posts, in level panels that step down a row at a post, as they come nearer. F: (column of the
    panel's left post, row of the ground, height). The posts stand behind the boards, in shade."""
    ends = [q[0] for q in F[1:]] + [N + 2]
    for (x0, foot, high), x1 in zip(F, ends):
        for x in range(x0, x1):
            boards = (high, high - 2, high - 4) if high >= 6 else (high, high - 2) if high >= 3 else (high,)
            for i, r in enumerate(boards):
                T.dot(x, foot - r, 'tn_petal', 9.4 - 1.3 * i)
            T.dot(x, foot + 1, 'tn_moss', 3.4)
    for x0, foot, high in F:
        for r in range(high):
            if T.name[foot - r, max(0, x0)] != T.index('tn_petal'):
                T.dot(x0, foot - r, 'tn_petal', 5.4)


# r: roof, R its lit ridge, t: the pale trim along the gable, w: the sunny end wall, W its edge in full sun, s: the long wall
# in half shade, k: shade under the eaves, d: the pale door, D its shaded side, g: the dark line at the foot
BARN = {
    True: ['....tRRRRRRRRRRR...',
           '...twtrrrrrrrrrrr..',
           '..twwwtrrrrrrrrrrr.',
           '.twwwwwtrrrrrrrrrrr',
           'twwwwwwwtrrrrrrrrrr',
           '.Wwwwwwwkkkkkkkkkk.',
           '.Wwwwwwwssssssssss.',
           '.WwdddDwssssssssss.',
           '.WwdddDwssssssssss.',
           '.WwdddDwssssssssss.',
           '.WwdddDwssssssssss.',
           '.gggggggggggggggggg'],
    False: ['...tRRRRRRRRR..',
            '..twtrrrrrrrrr.',
            '.twwwtrrrrrrrrr',
            'twwwwwtrrrrrrrr',
            '.Wwwwwkkkkkkkk.',
            '.Wwwwwssssssss.',
            '.WddDwssssssss.',
            '.WddDwssssssss.',
            '.WddDwssssssss.',
            '.gggggggggggggg'],
}
BARN_INK = {'r': ('tn_timber', 5.2), 'R': ('tn_timber', 8.0), 't': ('tn_petal', 9.0), 'w': ('tn_rust', 4.8), 'W': ('tn_rust', 6.0),
            's': ('tn_rust', 2.9), 'k': ('tn_rust', 1.2), 'd': ('tn_petal', 8.4), 'D': ('tn_petal', 5.0), 'g': ('tn_moss', 1.8)}


def tree(T, P):
    """One big spreading tree: a short trunk, then overlapping ragged tufts, low ones first, shaded as one round form with
    the sun on its left."""
    cx, cy, size, foot = P['tree']
    for y in range(int(cy), foot + 1):
        half = 1.0 + 1.0 * ease((y - foot + 3) / 3.0)
        for x in range(int(round(cx - half)), int(round(cx + half)) + 1):
            T.dot(x, y, 'tn_timber', 4.0 if x < cx - 0.5 else 1.6)
    for n, (u, v, r) in enumerate(TUFTS):
        x, y, q = cx + u * size, cy + v * size, r * size
        a = np.arctan2(YY - y, XX - x)
        d = np.hypot(XX - x, (YY - y) * 1.3) / (q * (1 + 0.55 * (vn(4 + 3 * np.cos(a), 4 + 3 * np.sin(a), 1.0, 40 + n) - 0.5)))
        light = -0.62 * (XX - x) / q - 0.8 * (YY - y) / q
        s = 3.9 - 2.0 * u - 1.5 * v + 1.6 * light + 1.3 * (vn(XX, YY, 1.7, 81 + n) - 0.5)
        T.put(d <= 1, 'tn_moss', whole(np.clip(s, 1.0, 7.6), 1))


# the tree's tufts, low ones first: (right of the trunk, below the crown's middle, radius), all in crown radii
TUFTS = [(-0.62, 0.42, 0.36), (0.66, 0.46, 0.36), (0.05, 0.40, 0.40), (-0.86, 0.10, 0.32), (0.88, 0.06, 0.34), (-0.36, 0.14, 0.40),
         (0.42, 0.10, 0.42), (-0.62, -0.28, 0.34), (0.64, -0.32, 0.36), (0.02, -0.18, 0.42), (-0.24, -0.58, 0.34), (0.34, -0.60, 0.32),
         (0.02, -0.80, 0.26)]


def long_shade(P):
    """The long shadow of the barn and the tree on the far swell, as steps to add."""
    x0, x1, y, slope, deep = P['shade']
    u = (XX - x0) / (x1 - x0)
    d = YY - y - slope * (XX - x0)
    return -2.2 * ease(1.6 - np.abs(d) / (deep * (1 - 0.35 * np.clip(u, 0, 1)))) * (XX >= x0) * ease((1.15 - u) * 4)


# ---- the horses

# Drawn by hand, facing right (they are mirrored to walk left), without legs and tail. B coat, L back in the light, H head,
# h muzzle, e ear, m mane, D belly in shade. hind, fore: the near legs' hips; tail: its root; legs: rows below the belly.
MARE = dict(w=18, hind=3, fore=11, legs=5, tail=(1, 1, 7), heads={
    'up': ['..............e...', '...........mmHH...', '..........mmBHHH..', '.........mmBBHHHH.', '.........mBBBB.Hhh',
           '..LLLLLLmBBBB...h.', '.LBBBBBBBBBBB.....', '.BBBBBBBBBBBB.....', '.BBBBBBBBBBB......', '.BBBDDDDDBBB......'],
    'nod': ['..................', '..............e...', '...........mmHH...', '.........mmmBHHH..', '........mmBBBHHHH.',
            '..LLLLLLmBBBB.Hhh.', '.LBBBBBBBBBBB...h.', '.BBBBBBBBBBBB.....', '.BBBBBBBBBBB......', '.BBBDDDDDBBB......'],
    'back': ['..........me......', '........HHHmm.....', '......hHHHBBmm....', '......hhHHBBBm....', '..........BBBBm...',
             '.........BBBBBm...', '..LLLLLLLBBBBB....', '.LBBBBBBBBBBB.....', '.BBBBBBBBBBBB.....', '.BBBBBBBBBBB......',
             '.BBBDDDDDBBB......']})
SMALL = dict(w=16, hind=3, fore=9, legs=5, tail=(1, 1, 6), heads={
    'up': ['...........e....', '.........mmHH...', '........mmBHHH..', '.......mmBBHHHH.', '..LLLLLmBBB..hh.', '.LBBBBBBBBB.....',
           '.BBBBBBBBBB.....', '.BBBBBBBBB......', '.BBDDDDBBB......'],
    'nod': ['................', '...........e....', '.........mmHH...', '.......mmmBHHH..', '..LLLLLmmBBHHHH.', '.LBBBBBBBBB..hh.',
            '.BBBBBBBBBB.....', '.BBBBBBBBB......', '.BBDDDDBBB......'],
    'back': ['.........me.....', '.......HHHmm....', '.....hHHHBBm....', '.....hhHBBBBm...', '........BBBBm...', '..LLLLLLBBBB....',
             '.LBBBBBBBBB.....', '.BBBBBBBBBB.....', '.BBBBBBBBB......', '.BBDDDDBBB......']})
FOAL = dict(w=12, hind=2, fore=7, legs=5, tail=(0, 1, 3), heads={
    'up': ['........e...', '......mmHH..', '......mBHHh.', '......mBB.h.', '.LLLLLBBB...', '.BBBBBBBB...', '.BBDDDBB....'],
    'nod': ['............', '........e...', '......mmHH..', '.....mmBHHh.', '.LLLLmBBB.h.', '.BBBBBBBB...', '.BBDDDBB....'],
    'half': ['............', '............', '............', '........me..', '.LLLLLmmHHH.', '.BBBBBBBBHHh', '.BBDDDBB..h.'],
    'low': ['............', '............', '............', '............', '.LLLLLmm....', '.BBBBBBBm...', '.BBDDDBBBe..', '........BHH.',
            '.........HHh', '..........h.']})
TINY = dict(w=11, hind=2, fore=6, legs=4, tail=(0, 1, 3), heads={
    'up': ['.......e...', '.....mmHH..', '.....mBHHh.', '.LLLLBB....', '.BBBBBBB...', '.BBDDBB....'],
    'nod': ['...........', '.......e...', '.....mmHH..', '.LLLmBBHHh.', '.BBBBBBB...', '.BBDDBB....'],
    'half': ['...........', '...........', '.......me..', '.LLLLmmHH..', '.BBBBBBBHHh', '.BBDDBB..h.'],
    'low': ['...........', '...........', '...........', '.LLLLmm....', '.BBBBBBm...', '.BBDDBBBe..', '.......HH..', '........Hh.']})

COAT = {
    'bay': dict(B='#8C4424', L='#BC7A44', H='#8C4424', h='#3A1C2A', m='#2E1A2C', e='#5A2A2A', D='#5E2E2C', K='#3A1E2C', F='#664038'),
    'chestnut': dict(B='#C06A30', L='#F2B066', H='#C06A30', h='#B05E30', m='#7E3C28', e='#8A4428', D='#8A4630', K='#8A4630',
                     F='#A07040'),
    'black': dict(B='#33263E', L='#7E6258', H='#33263E', h='#1E1628', m='#1E1628', e='#1E1628', D='#221A32', K='#221A32', F='#444250'),
    'sorrel': dict(B='#9A4E28', L='#E09C54', H='#9A4E28', h='#8A4228', m='#3E1E2C', e='#6A3028', D='#6A3430', K='#5E2C2C', F='#84583A'),
}

STEP = 3
PHASE = ('fwd', 'under', 'back', 'lift')


def leg(n, phase, hind, hock=False):
    """The columns of a leg of n rows, top to hoof (None: off the ground). As the body goes one step on, a standing hoof's
    place moves one step back, so it keeps to the same ground."""
    if phase == 'lift':
        return ([0, 0, 1, 0, 0, None] if hind else [0, 1, 1, 1, None])[-n:] if n > 4 else [0, 1, 1, None]
    end = {'fwd': STEP, 'under': 0, 'back': -STEP}[phase]
    out = [int(round(end * j / (n - 1))) for j in range(n)]
    if hock and hind and phase == 'under':
        out[n // 2] -= 1
    return out


# a canter's two poses: the columns of the near and far legs, hind then fore, gathered under the body and stretched out
CANTER = {'gather': ((0, 1, 2, 3), (0, 0, 1, 1), (0, 0, -1, -2), (0, 1, 1, 0)),
          'reach': ((0, -1, -2, -3), (0, -1, -1, -2), (0, 1, 2, 3), (0, 1, 2, 2))}


def slot(k, lag):
    """The number of steps' time gone by at frame k: a horse may step on two frames of every three; lag says which."""
    return sum((q + lag) % 3 != 2 for q in range(1, k + 1))


def plan(x0, w, lap, acts):
    """A horse's place and pose at each of the 33 steps' times. acts: (what, how many): 'walk', 'stand', 'canter' or a
    pose of the head to stand with. Returns (column, kind of step, count of steps walked, head)."""
    x, t, out = x0, 0, []
    out.append((x, 'walk', t, 'up'))
    for what, n in acts:
        for i in range(n):
            kind = 'stand'
            head = what
            if what == 'walk':
                x, t, kind, head = x - STEP, t + 1, 'walk', None
            elif what == 'canter':
                x, kind, head = x - 2 * STEP, ('gather', 'reach')[i % 2], 'up'
            if x <= -w and x + lap >= N:
                x, t = x + lap, t - sum(m for a, m in acts if a == 'walk')                 # it comes in again at the right
            out.append((x, kind, t, head))
    assert len(out) == 33 and x == x0, (len(out), x, x0)
    return out


def horse(S, coat, at, ground, down, first):
    """One horse: {(column, row): colour}. ground: the row of the grass at each column; down: rows nearer to us."""
    x, kind, t, head = at
    pal, n, w = COAT[coat], S['legs'], S['w']
    t = t + first
    if head is None:
        head = 'nod' if t % 2 else 'up'
    rows = S['heads'].get(head) or S['heads']['up']
    tall = len(S['heads']['up']) if head == 'low' else len(rows)  # a low head hangs below the belly
    centre = int(np.clip(x + w // 2, 0, N - 1))
    base = int(ground[centre]) + down
    lift = 1 if kind == 'reach' else 0
    px = {}

    def put(i, y, c):
        px[x + w - 1 - i, y] = c                                 # mirrored: forward is to the left

    h, f = S['hind'], S['fore']
    for j, (at_, off, hind, near) in enumerate(((h + 1, 2, True, False), (f - 1, 3, False, False), (h, 0, True, True), (f, 1, False, True))):
        if kind in CANTER:
            cols = list(CANTER[kind][(1, 3, 0, 2)[j]])
            cols = cols + [cols[-1]] * (n - len(cols)) if kind == 'gather' else cols
        else:
            phase = PHASE[(t - off) % 4]
            cols = leg(n, 'under' if kind == 'stand' else phase, hind, w > 16)
        up = 0                                                   # a hoof on the ground keeps to that column's own row
        if kind not in CANTER and cols[-1] is not None:
            hoof = int(np.clip(x + w - 1 - at_ - cols[-1], 0, N - 1))
            up = base - (int(ground[hoof]) + down)
        for q, dx in enumerate(cols):
            if dx is None or q == len(cols) - 1 - up and up > 0:
                continue
            c = pal['F'] if not near else pal['D'] if q < 1 else pal['K']
            last = q == len(cols) - 1
            y = base - n + 1 + q - lift - (up if last else 0)
            put(at_ + dx, y, c)
            for r in range(1, 1 - up if last else 1):            # a leg that reaches down the slope is a row longer
                put(at_ + dx, y - r, c)
            if q == 0 and S['w'] > 12:
                put(at_ + dx + (-1 if hind else 1), y, c)
    top = base - n - tall + 1 - lift
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                put(i, top + j, pal[ch])
    tx, ty, tn = S['tail']
    root = top + next(j for j, r in enumerate(rows) if 'L' in r) + ty
    flow = (0, -1, -2, -3) if kind in CANTER else (0, 0, -1, -1, -1, -1, 0)
    for j in range(min(tn, len(flow))):
        put(tx + flow[j], root + j, pal['m'])
        if 1 < j < tn - 1 and tn > 4:
            put(tx + flow[j] + 1, root + j, pal['m'])
    return px


# (sprite, coat, column at frame 0, rows nearer to us, lap, which frames it steps on, first phase of its walk, what it does)
BAND = [('mare', 'bay', 1, 0, 84, 0, 2, [('walk', 7), ('stand', 4), ('walk', 21)]),
        ('foal', 'chestnut', 19, 1, 78, 1, 0, [('walk', 11), ('stand', 6), ('walk', 15)]),
        ('mare', 'black', 31, 0, 84, 2, 0, [('walk', 5), ('back', 4), ('walk', 23)]),
        ('foal', 'sorrel', 51, 1, 78, 1, 2, [('walk', 4), ('half', 1), ('low', 4), ('half', 1), ('up', 3), ('canter', 4), ('walk', 10),
                                           ('stand', 1), ('walk', 4)])]


def band(art, k, ground):
    """Every horse at frame k, far to near: its pixels and the row of its hooves."""
    out = []
    for size, coat, x0, down, lap, lag, first, acts in BAND:
        S = {('mare', True): MARE, ('foal', True): FOAL, ('mare', False): SMALL, ('foal', False): TINY}[size, art]
        key = (size, coat, art)
        if key not in _PLANS:
            _PLANS[key] = plan(x0, S['w'], lap, acts)
        out.append((horse(S, coat, _PLANS[key][slot(k, lag)], ground, down, first), down))
    return out


_PLANS = {}


# ---- swallows

# Seen from the side, flying right, dark blue above. w: wing, b: body, p: pale breast
SWALLOW = {'up': ['w....', '.ww..', 'bbbbp', '.b...'], 'glide': ['bb...', '.bbbp', '.ww..', 'w....'], 'climb': ['...bp', 'wwwb.', '.bw..', 'b....']}
WING = {'w': ('tn_horses_wing', 2.4), 'b': ('tn_horses_wing', 0.8), 'p': ('tn_horses_wing', 9.0)}


def swallows(T, P, k):
    """They chase round one long flat circuit, low over the grass to the right, up in a turn, and back to the left higher up
    and past the edge of the panel; a step every second frame, or a frame later where all four horses are stepping."""
    cx, rx, high, low = P['circuit']
    for start, off, steps in SWALLOWS:
        n = sum(q < k for q in steps)
        u = (start + n / len(steps)) % 1.0
        # u 0..0.42: low, to the right; ..0.5: the climbing turn; ..0.92: back, higher; ..1: the far turn, off the panel
        if u < 0.42:
            x, y, pose, flip = cx - rx + 2 * rx * u / 0.42, low - 2.2 * ease((u - 0.30) / 0.12) + off, 'glide', False
        elif u < 0.5:
            f = (u - 0.42) / 0.08
            x, y, pose, flip = cx + rx + 3 * math.sin(math.pi * f), low - 2.2 + off + (high - low + 2.2) * f, 'climb', f > 0.5
        else:
            f = min(1.0, (u - 0.5) / 0.42)
            x, y, pose, flip = cx + rx - 2 * rx * f, high + off + 1.5 * math.sin(math.pi * f), 'glide', True
        if pose == 'glide' and n % 4 < 2:
            pose = 'up'
        T.sprite(SWALLOW[pose], int(round(x)), int(round(y)), WING, flip)


# (how far round the circuit at frame 0, rows lower, the frames after which it has moved on)
SWALLOWS = [(0.30, 0, [q + (q == 45) for q in range(1, FRAMES, 2)]), (0.70, 0, [q + (q in (0, 32, 42)) for q in range(0, FRAMES, 2)])]


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 2.0), (8, 3.4), (16, 5.6), (24, 7.6)], sun=(2, 21, 22, 1.8),
        clouds=[(16, 9, 18, 3.4), (45, 5, 14, 2.8)],
        hills=[([(0, 20), (14, 18.6), (30, 20), (46, 18.4), (64, 19.6)], 7.6, 1.2),
               ([(0, 23.4), (12, 24), (26, 22.2), (40, 23.4), (64, 22)], 5.8, 1.8)],
        far=dict(line=[(0, 29.6), (10, 28.6), (22, 27.4), (34, 26.6), (46, 26.4), (56, 27), (64, 28.2)],
                 light=[(-10, 8.0), (12, 7.6), (30, 7.0), (46, 6.2), (64, 5.0), (90, 4)], fall=2.4, deep=16, lean=0.8, roll=8.0, grass=0.7),
        near=dict(line=[(0, 40.4), (12, 39), (24, 39.4), (36, 41.4), (50, 43.4), (64, 44)],
                  light=[(-10, 8.0), (10, 7.8), (26, 7.0), (40, 6.2), (54, 5.8), (70, 5.4), (100, 5)], fall=1.6, deep=24, lean=-0.7, roll=9.0, grass=1.6),
        fence=[(-3, 31, 2), (2, 31, 2), (7, 31, 2), (12, 32, 3), (18, 33, 3), (24, 34, 4), (31, 35, 4), (38, 37, 5), (46, 39, 6), (55, 41, 7)],
        barn=(36, 32), tree=(56, 18.5, 11.5, 33), shade=(47, 70, 33, 0.10, 2.6),
        ground=[(0, 58), (16, 57), (32, 58), (48, 59), (64, 60)], circuit=(1, 22, 22, 37)),
    False: dict(
        sky=[(0, 0.8), (10, 1.8), (22, 3.8), (34, 7.2)], sun=(2, 32, 20, 1.6), clouds=[],
        hills=[([(0, 32), (14, 30.6), (30, 32), (46, 30.4), (64, 31.6)], 7.6, 1.2),
               ([(0, 35), (12, 35.6), (26, 34), (40, 35), (64, 33.6)], 5.8, 1.5)],
        far=dict(line=[(0, 39.6), (10, 38.8), (22, 37.8), (34, 37), (46, 36.8), (56, 37.4), (64, 38.4)],
                 light=[(-10, 8.0), (12, 7.6), (30, 7.0), (46, 6.2), (64, 5.0), (90, 4)], fall=2.4, deep=14, lean=0.8, roll=8.0, grass=0.7),
        near=dict(line=[(0, 47), (12, 46), (24, 46.2), (36, 47.6), (50, 49.2), (64, 49.8)],
                  light=[(-10, 8.0), (10, 7.8), (26, 7.0), (40, 6.2), (54, 5.8), (70, 5.4), (100, 5)], fall=1.6, deep=20, lean=-0.7, roll=9.0, grass=1.6),
        fence=[(-3, 41, 2), (2, 41, 2), (7, 41, 2), (12, 41, 2), (17, 42, 3), (23, 42, 3), (30, 43, 3), (37, 44, 4), (45, 45, 4), (54, 47, 5)],
        barn=(38, 41), tree=(55, 32, 8.8, 41), shade=(47, 70, 41, 0.10, 2.2),
        ground=[(0, 60), (16, 59), (32, 60), (48, 61), (64, 61.4)], circuit=(1, 22, 31, 45)),
}


def wind(k):
    """One slow breath of wind over the grass, as steps to add: a broad soft band that crosses once, from the sun's side."""
    c = -20 + 7.0 * (k - 7)
    d = (XX + 0.5 * (YY - 45) - c) / 19.0
    return 1.1 * np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(math.pi * np.clip(d, -1, 1)), 0)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        S, G, B = Tones(), Tones(), Tones()
        sky(S, P)
        hills(S, P['hills'])
        swell(G, P['far'], 11)
        tree(B, P)
        B.sprite(BARN[art], P['barn'][0], P['barn'][1], BARN_INK)
        fence(B, P['fence'])
        near = Tones()
        on = swell(near, P['near'], 23)
        G.put(on, 'tn_moss', near.step)
        B.step[on] = B.name[on] = -1                             # the near swell stands in front of the dip
        _STILL[art] = S, G, B, on
    return _STILL[art]


def frame_at(k, art):
    P = PLAN[art]
    S, G, B, near = still(art)
    ground = np.round(curve(P['ground'], XX[0]))
    im = np.zeros((N, N, 3))
    S.lay(im)
    herd = band(art, k, ground)
    dark = np.zeros((N, N))
    for px, down in herd:                                        # long soft shadows, away from the sun
        for x, y in px:
            g = ground[int(np.clip(x, 0, N - 1))] + down
            if g - y < 5:                                        # the body's shade only; the legs' are too thin to see
                continue
            xx, yy = int(x + 1 + round(0.9 * (g - y))), int(g + round(0.2 * (g - y)) - 1)
            if 0 <= xx < N and 0 <= yy < N:
                dark[yy, xx] = -1.2
    beat_k = k // 3 * 3 + (k % 3 > 0)
    G.lay(im, long_shade(P) * ~near + dark + wind(beat_k))
    B.lay(im)
    F = Tones()
    swallows(F, P, k)
    F.lay(im)
    for px, _ in herd:
        for (x, y), c in px.items():
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = rgb(c)
    return im


def held(fr):
    """Where one horse's tail leaves a pixel just before the next one's nose reaches it, the pixel would blink: it keeps
    the colour of the frame before instead, for one or two frames, until it changes slowly enough (never in frame 0). It comes to some
    30 such moments on the face and 70 in the art version."""
    bad = pk._flickers(fr @ np.array([0.299, 0.587, 0.114]), SPEED / 1000.0, pk.FLICKER_DELTA, pk.FLICKER_SECONDS)
    L = pk.lightness(fr)
    count = 0
    for y in range(N):
        for x in range(N):
            for _ in range(12):
                if not (quick(L[:, y, x]) or (x, y) in bad):
                    break
                best = min((cost(L[:, y, x], k, n) + (k, n) for k in range(1, FRAMES) for n in (1, 2)
                            if k + n <= FRAMES), key=lambda q: q[:2])
                k, n = best[2:]
                for j in range(n):
                    fr[(k + j) % FRAMES, y, x] = fr[k - 1, y, x]
                    L[(k + j) % FRAMES, y, x] = L[k - 1, y, x]
                count += n
                lum = fr[:, y:y + 1, x:x + 1] @ np.array([0.299, 0.587, 0.114])
                if not pk._flickers(lum, SPEED / 1000.0, pk.FLICKER_DELTA, pk.FLICKER_SECONDS):
                    bad.pop((x, y), None)
    print('held:', count, 'pixel-frames')
    return fr


def quick(seq):
    """How many times a pixel brightens twice within two frames."""
    p = pk._peaks(seq, 8.0)
    return sum(b - a < 3 for a, b in zip(p, p[1:] + [p[0] + FRAMES])) if len(p) > 1 else 0


def cost(seq, k, n):
    """What is left of the blinking if frames k to k + n - 1 keep the tone of frame k - 1, and how far they change."""
    new = seq.copy()
    for j in range(n):
        new[(k + j) % FRAMES] = seq[k - 1]
    d = np.roll(new, -1) - new
    turns = [(i, np.sign(v)) for i, v in enumerate(d) if abs(v) >= 5]
    turns = [t for i, t in enumerate(turns) if t[1] != turns[i - 1][1]]
    ks = [t[0] for t in turns] + [t[0] + FRAMES for t in turns]
    short = sum(ks[i + 2] - ks[i] < 3 for i in range(len(turns))) if len(turns) > 2 else 0
    moved = float(np.abs(new - seq).sum())
    return 2 * quick(new) + short, moved if moved > 0 else 1e9


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = held(np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)]))
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'pasture')


if __name__ == '__main__':
    skies = {'honey': [(y, pk.shade('tn_horses_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {c for pal in COAT.values() for c in pal.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
