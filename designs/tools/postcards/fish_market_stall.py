"""fish-market-stall: Fish Market, the fifth of the Washington series.

The picture. A rainy spring morning at a market stall. Under a fir-green and cream awning and a row of warm bulbs, a
bank of crushed ice slopes toward us with big salmon laid in tidy rows, a heap of orange crabs, lemon halves and
ribbons of kelp. Two fishmongers in rubber boots stand at its ends, one in an orange waterproof apron, one in a yellow
one. Outside the light everything is pale mist, with blue hills and wet firs, and the paving shines. There is no sign,
price tag or lettering anywhere, and the stall is no real market's.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): the fishmonger at the left swings
a salmon back, throws it over the ice, and the one at the right catches it in a sheet of paper held open like a sling, carries it to the gap in
the middle of the ice and lays it down. All is quiet for a while; then the first one picks the same salmon up again. A
gull on the end of the awning follows the fish with its head. Frame 0: the salmon at the top of its arc.

The face. The same stall, smaller and lower: the awning starts under the date, so that the clock stands on plain mist,
and the salmon's arc stays under the bulbs. The art version comes closer.

How it is drawn. The people and the fish are hand-set poses of simple solids (`Solids`): every pixel goes whole to the
solid that covers most of it, so edges stay crisp and the salmon keeps one shape at every slant.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fish-market-stall'
FRAMES, SPEED = 48, 200
META = {"title": "Fish Market", "category": "creative",
        "description": "Two fishmongers toss a salmon over a market stall of crushed ice, salmon and crab under warm "
                       "bulbs on a rainy morning, while a gull watches. #washington #market #pixelart"}
# the Washington series' pair, for pale mist and sky
TEXT = ('#0A2440', '#520832')

# Shadow .. full light, 11 steps (0-10). The wa_ ramps are the series' own (skagit_tulips.py).
pk.register_ramps({
    'wa_mist': pk.make_ramp(['#2E5674', '#4E7E98', '#7FAABE', '#AFCFDA', '#DAE8E8', '#FBF3E0']),
    'wa_fir': pk.make_ramp(['#0A1E34', '#0F3442', '#174E4C', '#2C7052', '#5E9A58', '#B4CC74']),
    'wa_grass': pk.make_ramp(['#0E3440', '#17563F', '#2C8046', '#62AE48', '#A8D45E', '#E8F29C']),
    'wa_water': pk.make_ramp(['#12304E', '#1F5874', '#4488A0', '#84B8C8', '#C4DEE4', '#FAF6E2']),
    'wa_tulip_yellow': pk.make_ramp(['#7A4420', '#B8741C', '#ECA81C', '#FFD02C', '#FFE668', '#FFF8BE']),
    'wa_wood': pk.make_ramp(['#221C34', '#44384C', '#6E5F6A', '#9C8F90', '#C8BDB2', '#F0E6D2']),
    'wa_skin': pk.make_ramp(['#3A1E2C', '#6A3A34', '#96583E', '#C2825A', '#E8B088', '#FFDCBC']),
    # crushed ice: blue shade (0-3), pale blue (4-7), white with a little lamplight (9-10)
    'wa_market_ice': pk.make_ramp(['#3C5C96', '#6C92C6', '#A0C2E4', '#CBE2F2', '#EAF6FA', '#FFFDF2']),
    # a salmon's back and sides: blue slate (0-3), steel (4-6), bright silver (8-10)
    'wa_market_salmon': pk.make_ramp(['#16243E', '#2E4468', '#5F7C9E', '#A4BCD0', '#DCE8F0', '#FFFFFF']),
    # its flank, rose (4-6) to pale pink (8-10)
    'wa_market_flank': pk.make_ramp(['#7A2C4C', '#B84C62', '#EE7E80', '#FFA79C', '#FFD2C6']),
    # boiled crab: deep rust (0-2), orange-red (4-6), pale orange (8-10)
    'wa_market_crab': pk.make_ramp(['#5A1626', '#A02A1E', '#E2481C', '#FF7A30', '#FFB46A', '#FFE2B4']),
    # the stall's back boards in lamplight: plum dark (0-2), warm brown (4-6), honey (8-10)
    'wa_market_wall': pk.make_ramp(['#1E1430', '#38203A', '#5E3340', '#925240', '#CE8446', '#FFC870']),
    # orange oilcloth
    'wa_market_oilskin': pk.make_ramp(['#6A2420', '#B0441A', '#F0701C', '#FF9A3C', '#FFC884']),
    # awning canvas, cream: lilac in shade, warm in the light
    'wa_market_canvas': pk.make_ramp(['#6C6A90', '#A09EBC', '#D2CCD4', '#F4EADA', '#FFFBEC']),
    # knitwear and caps: navy to blue
    'wa_market_knit': pk.make_ramp(['#141C3C', '#243A68', '#3A609A', '#6C98C8', '#B4D2E8']),
})


def ramp(name, step):
    return pk.shade(name, step)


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
    return np.round(np.asarray(step, float) * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def put(im, on, name, step):
    im[on] = colours(name, np.broadcast_to(whole(step, 2), (N, N)))[on]


def sprite(im, rows, x0, y0, legend):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend and 0 <= x0 + i < N and 0 <= y0 + j < N:
                im[y0 + j, x0 + i] = rgb(ramp(*legend[ch]))


# ---- solids: people and fish

FINE = 6
SY, SX = (np.mgrid[0:N * FINE, 0:N * FINE] + 0.5) / FINE - 0.5


class Solids:
    """Simple shapes laid back to front on a fine grid; show() gives each panel pixel whole to the shape that covers most
    of it. Each shape has a ramp and a step and belongs to a part ('apron', 'sleeve'): the pixels along a part's upper
    and left edge are lit, those along its lower and right edge shaded."""

    def __init__(self):
        self.top = np.full(SX.shape, -1)
        self.kind = []
        self.dots = []                # single pixels printed last, on the figure only: (x, y, ramp, step)

    def add(self, on, name, step, part, rim=1.0):
        self.top[on] = len(self.kind)
        self.kind.append((name, step, part, rim))

    def limb(self, pts, r0, r1, *kind):
        """A limb through pts, its radius going from r0 to r1."""
        on = np.zeros(SX.shape, bool)
        for i, ((ax, ay), (bx, by)) in enumerate(zip(pts, pts[1:])):
            dx, dy = bx - ax, by - ay
            t = np.clip(((SX - ax) * dx + (SY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
            u = (i + t) / (len(pts) - 1)
            on |= np.hypot(SX - ax - t * dx, SY - ay - t * dy) <= r0 + (r1 - r0) * u
        self.add(on, *kind)

    def shape(self, pts, *kind):
        """A filled polygon."""
        on = np.zeros(SX.shape, bool)
        for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
            if ay == by:
                continue
            cross = ax + (SY - ay) * (bx - ax) / (by - ay)
            on ^= ((ay > SY) != (by > SY)) & (SX < cross)
        self.add(on, *kind)

    def show(self, im, need=0.5, rim=None):
        """Print onto im. rim: (ramp, step) for a one-pixel dark edge around everything."""
        n = len(self.kind)
        cells = self.top.reshape(N, FINE, N, FINE).transpose(0, 2, 1, 3).reshape(N, N, -1)
        votes = np.stack([(cells == i).sum(-1) for i in range(n)])
        on = votes.sum(0) >= need * FINE * FINE
        win = np.argmax(votes, 0)
        parts = sorted({k[2] for k in self.kind})
        part = np.where(on, np.array([parts.index(k[2]) for k in self.kind])[win], -1)
        wide = np.pad(part, 1, constant_values=-1)
        up, left = wide[:-2, 1:-1] != part, wide[1:-1, :-2] != part
        down, right = wide[2:, 1:-1] != part, wide[1:-1, 2:] != part
        edge = np.where(up | left, 1.0, 0.0) - np.where((down | right) & ~up, 1.4, 0.0)
        if rim:
            solid = np.pad(on, 1)
            ring = (solid[:-2, 1:-1] | solid[2:, 1:-1] | solid[1:-1, :-2] | solid[1:-1, 2:]) & ~on
            put(im, ring, *rim)
        for i, (name, step, _, r) in enumerate(self.kind):
            put(im, on & (win == i), name, step + r * edge)
        for x, y, name, step in self.dots:
            x, y = int(round(x)), int(round(y))
            if 0 <= x < N and 0 <= y < N and on[y, x]:
                im[y, x] = rgb(ramp(name, step))
        return on


def salmon(s, x, y, slant, long, light=0.0, wrap=False, rim=False):
    """One big salmon, its middle at (x, y), head to the right, nose up by `slant` degrees: dark slate back, bright side,
    rose flank, white belly, forked tail. wrap: a sheet of paper folded up round its middle; rim: a dark edge, to part it from
    what lies behind."""
    a = math.radians(slant)
    u = (SX - x) * math.cos(a) - (SY - y) * math.sin(a)
    v = -(SX - x) * math.sin(a) - (SY - y) * math.cos(a)
    t = u / (long / 2)
    deep = np.interp(t, [-1, -.72, -.45, 0, .35, .62, .82, .94, 1.0], [.05, .06, .11, .165, .170, .145, .095, .055, .02]) * long
    body = (np.abs(t) <= 1) & (np.abs(v) <= deep) & (t > -.80)
    tail = (t <= -.66) & (t >= -1.06) & (np.abs(v) <= (.06 + .50 * (-.66 - t)) * long) & (np.abs(v) >= (-.86 - t) * .60 * long)
    fin = (t > -.10) & (t < .20) & (v > 0) & (v <= deep + (.20 - t) * .30 * long)
    w = v / np.maximum(deep, 1e-6)
    if rim:
        out = np.interp(np.abs(u) - .5 * long, [0, 1], [1, 0])
        s.add((np.abs(v) <= deep + .9) & (t > -.76) & (out > 0), 'wa_market_wall', .6, 'rim', 0)
    s.add(fin, 'wa_market_salmon', 2 + light, 'fish', 0)
    s.add(tail, 'wa_market_salmon', 3.4 + light, 'fish', 0)
    s.add(body, 'wa_market_salmon', 2.4 + light, 'fish', 0)
    s.add(body & (w < .40), 'wa_market_salmon', 7.6 + light, 'fish', 0)
    s.add(body & (w < .06) & (t < .58), 'wa_market_flank', 5.8 + light, 'fish', 0)
    s.add(body & (w < -.42), 'wa_market_salmon', 9.2 + light, 'fish', 0)
    s.add(body & (t > .60) & (w < .40) & (w > -.50), 'wa_market_salmon', 5.4 + light, 'fish', 0)
    ex, ey = .37 * long, .035 * long
    s.dots.append((x + ex * math.cos(a) - ey * math.sin(a), y - ex * math.sin(a) - ey * math.cos(a), 'wa_market_salmon', 0))
    if wrap:
        q = np.abs(t) / .60
        fold = (q < 1) & (v < .30 * deep) & (v > -(deep + .07 * long) * np.sqrt(np.clip(1 - q ** 4, 0, 1)))
        s.add(fold, 'wa_market_canvas', 7.8, 'paper', 1.3)


def elbow(a, b, one, two, side):
    """The joint between a and b for two lengths, bent to `side` (1 or -1)."""
    d = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / max(1e-6, d), (b[1] - a[1]) / max(1e-6, d)
    d = min(max(d, 1e-6), one + two - 1e-3)
    along = (one * one - two * two + d * d) / (2 * d)
    off = math.sqrt(max(0, one * one - along * along))
    return a[0] + ux * along - side * uy * off, a[1] + uy * along + side * ux * off


# A pose: hip, chest and head (x forward, y up from the ground), then the near and the far hand, and the two feet.
# Units are the art version's pixels.
POSES = {
    'rest':    ((0, 14.5), (0, 24.5), (0.6, 30.8), (4.2, 15.0), (5.4, 16.4), (-2.2, 2.4)),
    'wait':    ((0, 14.5), (0, 24.5), (0.6, 30.8), (4.6, 16.2), (11.4, 16.4), (-2.2, 2.4)),
    'ready':   ((-.4, 14.2), (0.2, 24.2), (1.0, 30.4), (5.6, 18.6), (12.6, 18.9), (-3.0, 3.0)),
    'reach':   ((0.4, 14.0), (1.2, 23.8), (2.4, 30.0), (6.0, 19.4), (13.0, 20.0), (-3.2, 3.8)),
    'stretch': ((0.8, 14.0), (2.0, 23.8), (3.4, 29.8), (6.6, 19.8), (13.8, 20.6), (-3.2, 4.2)),
    'caught':  ((-1.0, 12.6), (-1.2, 22.4), (-.2, 28.6), (5.0, 18.0), (10.6, 19.6), (-3.4, 3.6)),
    'hold':    ((-.5, 14.2), (-.4, 24.2), (0.2, 30.4), (5.0, 21.6), (10.4, 23.0), (-2.8, 2.8)),
    'lean':    ((1.8, 13.6), (4.6, 22.4), (7.0, 28.2), (11.4, 14.4), (15.4, 15.6), (-2.2, 5.0)),
    'down':    ((3.4, 12.6), (8.0, 20.2), (11.2, 25.4), (15.2, 10.8), (18.4, 12.0), (-2.2, 6.4)),
    'low':     ((-1.8, 11.2), (-1.4, 20.8), (0.0, 27.0), (1.4, 14.6), (7.0, 17.2), (-3.4, 3.6)),
    'throw':   ((1.2, 14.6), (2.6, 24.6), (3.8, 30.8), (10.2, 22.4), (13.4, 24.6), (-3.2, 4.0)),
    'follow':  ((1.4, 15.0), (2.8, 25.0), (4.0, 31.2), (13.0, 27.0), (13.2, 29.6), (-3.0, 4.2)),
    'settle':  ((0.8, 14.6), (1.4, 24.6), (2.2, 30.8), (9.8, 20.2), (10.6, 21.8), (-2.6, 3.4)),
}

# a held salmon's middle and slant (nose up toward the side its carrier faces) for each pose
HELD = {'down': (23.6, 11.4, -2), 'lean': (17.4, 17.0, 6), 'hold': (7.2, 24.4, 12), 'caught': (7.0, 21.0, 12),
        'low': (4.0, 17.8, 24), 'throw': (12.6, 27.0, 32)}

WHO = {
    'thrower': dict(apron=('wa_market_oilskin', 5.2), sleeve=('wa_market_knit', 4.4), cap=('wa_fir', 4.2), skin=7.6,
                    hair=('wa_skin', 1.0), boot=('wa_wood', 1.6)),
    'catcher': dict(apron=('wa_tulip_yellow', 5.4), sleeve=('wa_grass', 2.6), cap=None, skin=4.6,
                    hair=('wa_wood', 0.4), boot=('wa_wood', 1.6)),
}


def pose_of(pose):
    """A pose by name, or (a, b, t): the way from a to b, t of 1."""
    if isinstance(pose, str):
        return POSES[pose]
    a, b, t = pose
    return tuple(tuple(p + (q - p) * t for p, q in zip(u, w)) for u, w in zip(POSES[a], POSES[b]))


def held_of(pose):
    """The same for a held salmon."""
    if isinstance(pose, str):
        return HELD[pose]
    a, b, t = pose
    return tuple(p + (q - p) * t for p, q in zip(HELD[a], HELD[b]))


class Person:
    """One fishmonger: `who`, standing at x with feet on row `foot`, facing right (1) or left (-1), at a size."""

    def __init__(self, who, x, foot, face, size):
        self.who, self.x, self.foot, self.face, self.size = WHO[who], x, foot, face, size

    def at(self, p):
        return self.x + self.face * p[0] * self.size, self.foot - p[1] * self.size

    def draw(self, s, pose, item=None):
        """pose: a name or a (a, b) pair to blend; item(s): what is held, drawn between the two arms."""
        hip, chest, head, near, far, feet = pose_of(pose)
        w, z, at = self.who, self.size, self.at
        low = (hip[0] * .3, 9)
        for foot_x, dim in ((feet[1], -1.0), (feet[0], 0.0)):
            hip_x = hip[0] + (0.9 if foot_x > hip[0] else -0.9)
            knee = elbow(at((hip_x, hip[1])), at((foot_x, 1.6)), 6.8 * z, 6.8 * z, -self.face)
            s.limb([at((hip_x, hip[1])), knee, at((foot_x, 3))], 2.2 * z, 1.8 * z, 'wa_market_knit', 1.6 + dim, 'leg%g' % dim)
            mid = tuple(.55 * k + .45 * g for k, g in zip(knee, at((foot_x, 1.6))))
            s.limb([mid, at((foot_x, 1.6))], 2.0 * z, 1.9 * z, w['boot'][0], w['boot'][1] + dim * .6, 'boot%g' % dim)
            s.limb([at((foot_x, 1.0)), at((foot_x + 2.2, 0.8))], 1.4 * z, 1.2 * z, w['boot'][0], w['boot'][1] + dim * .6, 'boot%g' % dim)
        name, step = w['sleeve']
        sh = (chest[0] + .4, chest[1] - .6)
        bend = self.face
        e = elbow(at((sh[0] + .8, sh[1])), at(far), 6.6 * z, 6.6 * z, bend)
        s.limb([at((sh[0] + .8, sh[1])), e, at(far)], 1.7 * z, 1.3 * z, name, step - 1.6, 'far')
        s.limb([at(far), at((far[0] + .2, far[1]))], 1.5 * z, 1.5 * z, 'wa_skin', w['skin'] - 1, 'farhand')
        s.limb([at(hip), at(chest)], 3.5 * z, 3.8 * z, name, step, 'body')
        # the apron: bib, waist and skirt, hanging straight down from the hips
        bib, waist = (chest[0] + 1.0, chest[1] + 1.4), (hip[0] + .8, hip[1] + 2)
        s.shape([at((bib[0] - 2.2, bib[1])), at((bib[0] + 2.2, bib[1])), at((waist[0] + 3.6, waist[1])),
                 at((low[0] + hip[0] * .4 + 4.8, 6.4)), at((low[0] + hip[0] * .4 - 2.8, 6.0)), at((waist[0] - 3.4, waist[1]))],
                w['apron'][0], w['apron'][1], 'apron', 1.2)
        # the head: hair at the back, a cap or a bun, and no features
        hx, hy = head
        s.limb([at((hx - .2, hy - 3.6)), at((hx, hy))], 1.5 * z, 1.5 * z, 'wa_skin', w['skin'] - 1.4, 'neck', 0)
        s.limb([at((hx, hy)), at((hx + .5, hy - .4))], 3.0 * z, 2.7 * z, 'wa_skin', w['skin'], 'head', .7)
        ax, ay = at((hx, hy))
        f = (SX - ax) * self.face / z
        g = -(SY - ay) / z
        r = np.hypot(f, g)
        s.add((r < 3.35) & ((f < -.9) | (g > 1.3)) & (g > -2.4), *w['hair'], 'hair', .8)
        if w['cap']:
            s.add((np.hypot(f, g - .5) < 3.6) & (g > .6 - .12 * f), *w['cap'], 'cap', 1.2)
            s.add((r < 3.8) & (g > .5 - .12 * f) & (g < 1.9 - .12 * f), w['cap'][0], w['cap'][1] + 2, 'cap', 0)
        else:
            s.limb([at((hx - 3.2, hy - .8)), at((hx - 3.5, hy - 1.2))], 1.6 * z, 1.5 * z, *w['hair'], 'hair', .8)
        if item:
            item(s)
        e = elbow(at((sh[0] - .4, sh[1])), at(near), 6.6 * z, 6.6 * z, bend)
        s.limb([at((sh[0] - .4, sh[1])), e, at(near)], 1.9 * z, 1.4 * z, name, step + .6, 'near', 1.1)
        s.limb([at(near), at((near[0] + .3, near[1]))], 1.6 * z, 1.6 * z, 'wa_skin', w['skin'] + .4, 'hand', .5)


# ---- the story

# who does what at each of the 32 poses; pose 0 has the salmon at the top of its arc
THROWER = ['follow', 'follow'] + [('follow', 'settle', .5)] * 3 + [('follow', 'settle', .65)] * 6 + [
    'settle'] * 4 + [('settle', 'rest', .5), 'rest'] + [
    ('rest', 'lean', .5), 'lean', ('lean', 'down', .5), 'down', ('down', 'lean', .35), ('down', 'lean', .67), 'lean', ('lean', 'hold', .24),
    ('lean', 'hold', .56), 'hold', ('hold', 'low', .6), ('low', 'throw', .38), ('low', 'throw', .74), 'throw', 'follow']
CATCHER = ['reach', 'stretch', 'stretch', ('stretch', 'caught', .45), 'caught', ('caught', 'lean', .27), ('caught', 'lean', .54),
           ('caught', 'lean', .81), ('lean', 'down', .18), ('lean', 'down', .62), 'down', 'down', ('down', 'lean', .85),
           ('lean', 'wait', .48)] + ['wait'] * 14 + ['ready'] * 4

PLAN = {
    False: dict(size=.77, foot=62, thrower=7, catcher=56, long=14.5,
                awning=(26, 31, 8, 55, 4, 59), bulbs=34, wall=32, ice=(46, 60), bank=(10, 52, 8, 55), gull=(55, 25), post=(59, 26),
                laid=[(20, 47.8, 4), (21, 52.4, 4)], spot=(32, 57.2, 2),
                crabs=[('face', 30, 42), ('face-back', 34, 51), ('face-back', 41, 50)],
                lemons=[(19, 56), (42, 57), (47, 56)], kelp=[[(13, 46), (18, 45), (24, 46.4), (31, 45), (36, 46.6)]],
                hills=[(0, 17), (5, 19), (11, 23), (18, 27), (30, 29), (42, 29), (50, 29), (57, 30), (64, 30)],
                firs=[(0, 19, 3), (4, 21, 3), (8, 24, 2)],
                fly=[(22, 39.8, 26), (27, 38.2, 12), (32, 37.8, 0), (37.4, 39.2, -16), (42, 42.4, -30), (46.4, 44.6, -20)]),
    True: dict(size=.93, foot=62, thrower=8, catcher=56, long=18,
               awning=(10, 17, 5, 58, 0, 63), bulbs=21, wall=18, ice=(40, 58), bank=(9, 54, 6, 57), gull=(44, 9), post=None,
               laid=[(21, 42.4, 4), (22.5, 48, 4)], spot=(32, 54.4, 2),
               crabs=[('art', 29, 35), ('art-back', 33, 47), ('art-back', 41, 46)],
               lemons=[(17, 53), (43, 53), (48, 51)], kelp=[[(13, 40), (19, 38.6), (26, 40.4), (34, 38.6), (40, 40.4)]],
               hills=[(0, 2), (8, 4), (18, 7), (28, 8), (38, 6), (48, 2), (56, 0), (64, 1)],
               firs=[(1, 3, 3), (6, 5, 3), (58, 2, 3), (62, 0, 4)],
               fly=[(23, 30.2, 28), (27.5, 27.4, 14), (32, 26.4, 0), (37.5, 28.2, -18), (42.2, 32, -30), (45.3, 36.0, -23)]),
}
FLY = {30: 0, 31: 1, 0: 2, 1: 3, 2: 4, 3: 5}


# ---- the still parts

def mist_at(art):
    """The pale morning behind the stall: mist, paler low down, with blue hills and wet firs at the sides."""
    im = np.zeros((N, N, 3))
    top, low = (5.4, 8.6) if not art else (6.4, 8.8)
    s = top + (low - top) * np.clip(YY / (30 if not art else 16), 0, 1)
    if not art:                       # a bluer bank of mist at the right, plain, for the white gull to stand against
        s = s - 2.6 * ease((XX - 42) / 18) * ease((YY + 4) / 22)
    im[:] = colours('wa_mist', whole(s, 3))
    return im


def awning(im, P):
    y0, y1, a0, a1, b0, b1 = P['awning']
    bands = 9
    for y in range(y0, y1 + 1):
        t = (y - y0) / (y1 - y0)
        left, right = a0 + (b0 - a0) * t, a1 + (b1 - a1) * t
        for x in range(int(round(left)), int(round(right)) + 1):
            u = (x - left + .5) / (right - left + 1)
            band = int(u * bands)
            s = 1.2 - 1.8 * t
            stripe(im, x, y, band, s)
    for x in range(b0, b1 + 1):             # the valance, scalloped, in its own shade
        u = (x - b0 + .5) / (b1 - b0 + 1) * bands
        band, f = int(u), u % 1
        deep = 2 if .22 < f < .78 else 1
        for j in range(deep):
            stripe(im, x, y1 + 1 + j, band, -1.6 - .8 * j)


def stripe(im, x, y, band, s):
    if 0 <= x < N:
        im[y, x] = rgb(ramp('wa_fir', 5.0 + s) if band % 2 == 0 else ramp('wa_market_canvas', 8.0 + s))


CRAB = {                              # one whole crab on top, pincers turned inward, and the backs of the others under it
    'art': ['.hhhh...........hhhh.',
            'ohoooho.......ohoooho',
            'ooo...............ooo',
            'ooo.ooo.......ooo.ooo',
            'oooooo..ooooo..oooooo',
            '.ooo..oHHHHHHHo..ooo.',
            '..ooooohHHHHHhooooo..',
            '.ooo..hhhhhhhhh..ooo.',
            'oo..ooohhhhhhhooo..oo',
            'o..oo...ooooo...oo..o'],
    'art-back': ['..ooooo..',
                 '.ohHHHho.',
                 'ohhhhhhho',
                 '.oohhhoo.',
                 'o.o...o.o'],
    'face': ['.hhhh.......hhhh.',
             'oooooo.....oooooo',
             'oo.............oo',
             'oooo.........oooo',
             '.oo...ooooo...oo.',
             '..ooohHHHHHhooo..',
             '.oo..hhhhhhh..oo.',
             'oo.ooohhhhhooo.oo',
             'o..o.........o..o'],
    'face-back': ['..ooo..',
                  '.oHHHo.',
                  'ohhhhho',
                  'o.o.o.o'],
}
CRAB_TONES = {'o': ('wa_market_crab', 3.8), 'h': ('wa_market_crab', 5.8), 'H': ('wa_market_crab', 7.6)}
LEMON = {'art': ['.yyyy.', 'ywwwwy', 'ywwwcy', 'yywcyy', '.YYYY.'], 'face': ['.yyy.', 'ywwcy', 'ycwwy', '.YYY.']}
LEMON_TONES = {'y': ('wa_tulip_yellow', 5.6), 'w': ('wa_tulip_yellow', 9.8), 'c': ('wa_tulip_yellow', 7.6), 'Y': ('wa_tulip_yellow', 4)}


def curve(pts, x):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    xs, ys = np.array(xs, float), np.array(ys, float)
    return ys[i] + (ys[i + 1] - ys[i]) * ease((x - xs[i]) / (xs[i + 1] - xs[i]))


def far(im, P):
    """Blue hills and wet firs in the rain, sinking into pale mist."""
    top = np.round(curve(P['hills'], XX) + 1.2 * (vn(XX, 0 * XX, 2.2, 4) - .5) * 2)
    on = YY >= top
    put(im, on, 'wa_mist', np.minimum(8, 4.4 + .42 * (YY - top)))
    for i, (x, t, half) in enumerate(P['firs']):
        for y in range(t, min(N, t + 20)):
            u = (y - t) / 12
            for sd in (-1, 1):
                w = min(half, half * u ** .8) * (.6 + .5 * ((y - t + (2 if sd > 0 else 0)) % 4) / 3) + .2
                for k in range(0 if sd < 0 else 1, int(round(w)) + 1):
                    if 0 <= x + sd * k < N and 0 <= y < N:
                        im[y, x + sd * k] = rgb(ramp('wa_mist', min(8, 1.6 + (.8 if sd < 0 and k else 0) + .40 * max(0, y - t - 3))))


def display(im, P, art, spot):
    """What lies on the ice: kelp, salmon in rows, lemon halves, the heap of crabs, and the gap in the middle for the
    salmon that flies (spot: it lies there now)."""
    kind = 'art' if art else 'face'
    for pts in P['kelp']:
        for x in range(int(pts[0][0]), int(pts[-1][0]) + 1):
            y = int(round(float(curve(pts, x))))
            for j, st in enumerate((4.8, 3.0, 1.8)):
                if 0 <= y + j < N:
                    im[y + j, x] = rgb(ramp('wa_grass', st + (1 if x % 5 == 0 else 0)))
    cx, cy, slant = P['spot']
    d = np.hypot((XX - cx) / (.52 * P['long']), (YY - cy - .5) / (.19 * P['long']))
    put(im, d < 1, 'wa_market_ice', 3.6 + 1.6 * np.clip(YY - cy + 1, 0, 2) / 2)
    for x, y, a in P['laid'] + ([P['spot']] if spot else []):
        s = Solids()
        salmon(s, x, y + 1, a, P['long'])
        under = covers(s)
        put(im, under, 'wa_market_ice', 2.6)
        s = Solids()
        salmon(s, x, y, a, P['long'])
        s.show(im)
    for x, y in P['lemons']:
        rows = LEMON[kind]
        sprite(im, ['.' + 's' * (len(rows[0]) - 1)], x, y + len(rows), {'s': ('wa_market_ice', 3)})
        sprite(im, rows, x, y, LEMON_TONES)
    for which, x, y in P['crabs'][::-1]:              # the top crab last, its legs over the others
        rows = CRAB[which]
        for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1)):
            sprite(im, rows, x + dx, y + dy, {c: ('wa_market_crab', .4) for c in 'ohH'})
        under = 1.5 if 'back' in which else -.6           # the ones beneath lie in its shade
        sprite(im, rows, x, y, {c: (name, st - under) for c, (name, st) in CRAB_TONES.items()})


def covers(s):
    """The pixels a set of solids would cover."""
    return (s.top >= 0).reshape(N, FINE, N, FINE).mean((1, 3)) >= .5


# the gull, standing, facing left toward the fish: its head high, level or bent down
GULL_TONES = {'w': ('wa_market_salmon', 9.6), 'v': ('wa_market_salmon', 7.2), 'g': ('wa_market_salmon', 5), 'G': ('wa_market_salmon', 4.2), 'k': ('wa_market_salmon', .6),
              'b': ('wa_tulip_yellow', 5), 'l': ('wa_market_flank', 5.4)}
GULL = {
    'face': (['.wwGGG..', '.wwwGGGk', '..vvvGkk', '...l.l..', '...l.l..'],
             {'high': ['..ww....', 'bwkw....', '..ww....'], 'mid': ['..ww....', '.wkw....', 'b.ww....'], 'low': ['........', '.www....', 'bwkw....']}),
    'art': (['...wwggg...', '..wwwgggg..', '..wwwggggkk', '...vwwgkk..', '....l.l....', '....l.l....'],
            {'high': ['...www.....', 'bbwkww.....', '...www.....'], 'mid': ['...www.....', '..wkww.....', 'bb.www.....'],
             'low': ['...........', '..www......', 'bwkwww.....'] }),
}


def gull(im, P, art, head):
    body, heads = GULL['art' if art else 'face']
    x, foot = P['gull']
    rows = heads[head] + body
    sprite(im, rows, x, foot - len(rows) + 1, GULL_TONES)


def wall(im, P):
    """The stall's back boards, lit from above by the bulbs."""
    y0, y1 = P['wall'], P['ice'][0] + 2
    b0, b1 = P['awning'][4] + 3, P['awning'][5] - 3
    on = (YY >= y0) & (YY <= y1) & (XX >= b0) & (XX <= b1)
    depth = (YY - y0) / (y1 - y0)
    s = 4.6 - 2.8 * depth
    board = (XX - b0) % 7 == 0
    s = s - np.where(board, .7, 0)
    put(im, on, 'wa_market_wall', s)


def bulbs(im, P):
    y, b0, b1 = P['bulbs'], P['awning'][4], P['awning'][5]
    xs = np.linspace(b0 + 8, b1 - 8, 6)
    wallish = (YY >= P['wall'] + 1) & (YY < P['ice'][0])
    for x in xs:
        x = int(round(x))
        d = np.hypot(XX - x - .5, YY - y - .5)
        a = np.round(.75 * np.clip(1 - d / 6.5, 0, 1) ** 1.5 * 6) / 6
        a = np.where(wallish, a, 0)[..., None]
        im[:] = im * (1 - a) + np.array(rgb('#F0A04A'), float) * a
    for x in xs:
        x = int(round(x))
        im[y - 2, x] = rgb(ramp('wa_market_wall', 1))
        im[y - 1, x:x + 2] = rgb('#FFD070')
        im[y:y + 2, x:x + 2] = rgb('#FFF6D0')
        im[y + 1, x + 1] = rgb('#FFE090')


def bank(im, P):
    """The sloping bank of crushed ice in its wooden tray."""
    y0, y1 = P['ice']
    a0, a1, b0, b1 = P['bank']
    t = np.clip((YY - y0) / (y1 - y0), 0, 1)
    left, right = a0 + (b0 - a0) * t, a1 + (b1 - a1) * t
    crest = y0 + np.round(1.3 * (vn(XX, 0 * XX, 4, 5) - .5) * 2)
    mid = P['crabs'][0][1] + len(CRAB[P['crabs'][0][0]][0]) // 2
    crest = np.where(np.abs(XX - mid) <= 5, y0 + 3, crest)          # a hollow, so that the claws stand against the dark boards
    on = (YY >= crest) & (YY <= y1) & (XX >= np.round(left)) & (XX <= np.round(right))
    chip = _hash(XX // 2 + YY * 3, YY, 11)
    s = 7.4 + 1.0 * (vn(XX, YY * 1.6, 5, 3) - .5) * 2 + np.where(chip > .80, 1.6, np.where(chip < .14, -1.8, 0))
    put(im, on, 'wa_market_ice', s)
    warm = np.where(on, np.clip(1 - (YY - y0) / 5, 0, 1), 0)[..., None]
    im[:] = im * (1 - warm * (1 - np.array([1.0, .95, .84])))
    for j, st in enumerate((4.4, 3.2, 2.2)):
        lip = (YY == y1 + 1 + j) & (XX >= b0 - 1) & (XX <= b1 + 1)
        put(im, lip & (YY < N), 'wa_wood', st + np.where(_hash(XX // 5, YY, 8) > .6, .6, 0))


def paving(im, P):
    y = P['ice'][1] + 1
    on = YY >= y - 2
    s = 5.4 + 1.4 * (vn(XX, YY * 3, 7, 9) - .5) * 2
    put(im, on, 'wa_mist', s - 1.2)
    for x, y, w in ((1, 62, 3), (15, 63, 4), (26, 63, 5), (40, 63, 4), (53, 63, 3), (61, 61, 2)):
        im[y, x:x + w] = rgb(ramp('wa_mist', 6.6))            # a shine on the wet stone


def post(im, P):
    if P['post']:
        x, y = P['post']
        fill = (XX >= x) & (XX <= x + 1) & (YY >= y) & (YY <= P['foot'])
        put(im, fill, 'wa_wood', np.where(XX == x, 4.6, 2.6))


_STILL = {}


def still(art, spot):
    """Everything that does not move, with the thrown salmon lying on the ice or not."""
    if (art, spot) not in _STILL:
        P = PLAN[art]
        im = mist_at(art)
        far(im, P)
        paving(im, P)
        post(im, P)
        wall(im, P)
        bank(im, P)
        display(im, P, art, spot)
        awning(im, P)
        bulbs(im, P)
        _STILL[art, spot] = im
    return _STILL[art, spot].copy()


PICKED, LAID = 21, 10                  # the poses at which the salmon leaves the ice and comes to lie on it
HAS = {'thrower': range(PICKED, 30), 'catcher': range(4, LAID + 1)}


def paper(s, m, pose):
    """The catcher's sheet of paper, a broad soft sling hanging open between two hands: wider than it is deep, its ends
    rounded over the hands and its lower edge drooping."""
    (ax, ay), (bx, by) = pose_of(pose)[3:5]
    x, y, half = (ax + bx) / 2, (ay + by) / 2, max(5.4, (bx - ax) / 2 + 2)
    tilt = max(-.1, min(.1, (by - ay) / max(4, bx - ax)))
    f = ((SX - m.x) * m.face / m.size - x) / half
    g = (m.foot - SY) / m.size - y - tilt * f * half
    lip = .9 * f * f - .5                               # the near edge, slack in the middle
    hem = -(.62 * half + 1.2) * np.sqrt(np.clip(1 - f ** 4, 0, 1))
    wide = np.abs(f) < 1
    ring = (np.abs(f) < 1 + .9 / half) & (g < lip - 1) & (g > hem - .9)
    s.add(ring, 'wa_market_canvas', 2.4, 'ring', 0)     # a thin lilac shade, so that it parts from the ice
    s.add(wide & (g < lip + 1.5) & (g > hem), 'wa_market_canvas', 4.6, 'fold', 0)
    s.add(wide & (g < lip) & (g > hem), 'wa_market_canvas', 8.0, 'paper', 1.2)
    ex, ey = x + .84 * half, y + .84 * half * tilt + .4          # the far hand's fingers over the outer end
    s.limb([m.at((ex, ey + .5)), m.at((ex, ey - .5))], 1.3 * m.size, 1.2 * m.size, 'wa_skin', m.who['skin'] - .4, 'farhand', .5)


def frame_at(p, art):
    P = PLAN[art]
    im = still(art, LAID < p < PICKED)
    gull(im, P, art, 'high' if p in range(21, 32) else 'mid' if p in (0, 1, 18, 19, 20) else 'low' if p in range(2, 13) else 'high')
    for who, x, face, acts in (('thrower', P['thrower'], 1, THROWER), ('catcher', P['catcher'], -1, CATCHER)):
        m, s, pose = Person(who, x, P['foot'], face, P['size']), Solids(), acts[p]
        item = None
        if p in HAS[who]:
            hx, hy, a = held_of(pose)
            (fx, fy) = m.at((hx, hy))
            if pose == 'down':
                fx, fy, _ = P['spot']
                fy -= 1
            item = lambda s_, q=(fx, fy, a * face): salmon(s_, *q, P['long'], wrap=who == 'catcher', rim=pose != 'down')
        elif who == 'catcher':
            item = lambda s_: paper(s_, m, pose)
        m.draw(s, pose, item)
        s.show(im)
    if p in FLY:
        s = Solids()
        x, y, a = P['fly'][FLY[p]]
        salmon(s, x, y, a, P['long'])
        s.show(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'market')


if __name__ == '__main__':
    ground = [(y, hexc(mist_at(False)[y, 32])) for y in range(0, 26)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'mist': ground},
                                 keep={c for _, c in ground})
    pk.finish(problems, code)
