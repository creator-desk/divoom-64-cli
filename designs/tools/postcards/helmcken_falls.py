"""helmcken-falls: Helmcken Falls, in the British Columbia series.

The picture. A clear late morning in early May in Wells Gray, seen from the rim across from the fall. A flat plateau, dark with
pointed spruce to a low blue range, breaks off in a deep round bowl. One tall white plume leaves a notch in the rim and drops
clear of the wall without a break. Behind it the lava lies in level flows, grey basalt over rust with thin baked ochre beds,
and the beds bend round the bowl toward us on both sides. The sun stands high on the right: it fills the left half of the bowl,
and the right half lies in blue-violet shade. A pale cloud of spray fills the floor between fans of rubble and green, and a
small river runs out of it toward us. Near spruce stand at both sides.

The story, once a loop (48 frames at 200 ms), on the series' shared three-frame beat (`beat`), so there are 32 poses. Heavier
water comes over the lip and falls (`pulse`). When it lands, the spray swells, leans across the sunlit wall and thins
(`swell`). All the while six swifts sweep once round a wide ring about the plume, behind it and then in front over the spray,
and come back to their places.

How it is drawn. The canyon is a small height model in metres (`out`, `ground`): a round bowl open toward us, with a stair of
three flows and fans of fallen rock. `look` sends 16 rays a pixel into it, and `canyon` colours by bed, column and light; each
pixel takes the one material it shows most of. The shadow of the right rim climbs round the back wall (`shade`). `fall` is a
bent, widening plume with two files of long arrows sliding down it two pixels a pose, out of step. `spray` is six soft puffs
over one low bank. The swifts are sickles drawn by hand, dark on spray and sunlit rock and pale lilac on the shaded wall.

The face. The same bowl, wider and lower: the rim is at row 34, so plain sky lies behind the clock and the date, and only the
near spruce climb in the side columns. Nothing at x 10-54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'helmcken-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Helmcken Falls", "category": "nature",
        "description": "Helmcken Falls plunges off a forested plateau into a deep round canyon of spray in Wells Gray, British "
                       "Columbia, as swifts circle below the rim. #waterfall #canada #pixelart"}
# the series' day pair, dark on pale: a deep spruce clock and an arbutus-red date
TEXT = ('#06332C', '#5E1020')

# The series' ramps used here (from stanley_park_seawall.py and gulf_islands_ferry.py) and the place's own (bc_helmcken_*),
# 11 steps, shadow (0) to full light (10).
pk.register_ramps({
    'bc_cedar': pk.make_ramp(['#0A1C36', '#0E3442', '#1A504A', '#387656', '#7CA462', '#E0D48C']),
    'bc_leaf': pk.make_ramp(['#12363E', '#1C5E4A', '#428A42', '#88B640', '#C8DA5C', '#FAF2A6']),
    'bc_mount': pk.make_ramp(['#20304E', '#3A5274', '#627E9E', '#96A6C2', '#CCBED0', '#F8D6CA']),
    'bc_pass_sky': pk.make_ramp(['#5C9CDC', '#7CB6E8', '#9CCCF0', '#BCDFF4', '#DCEEF2', '#FAF4E0']),
    # the rusty flows and baked beds: blue-violet shade (0-3), rose-rust half shade (4), rust (5-6), ochre (7-8), pale gold (9-10)
    'bc_helmcken_rust': pk.make_ramp(['#1C1E46', '#3A3468', '#70485F', '#A66446', '#D6A066', '#F8DEAE']),
    # grey basalt: blue-black shade (0-2), violet grey (3-4), warm grey (5-6), sunlit buff (7-10)
    'bc_helmcken_basalt': pk.make_ramp(['#161C3C', '#2C3460', '#565478', '#92787A', '#CCA884', '#F2DCAE']),
    # fallen water and spray: blue shade (0-3), pale blue (4-6), white (7-10)
    'bc_helmcken_water': pk.make_ramp(['#3C5E96', '#6088BC', '#90B4D8', '#C0D8EA', '#E8F2F4', '#FFFCF0']),
    # the river: deep blue-green (0-3), jade (4-6), foam (7-10)
    'bc_helmcken_river': pk.make_ramp(['#123250', '#1E5C74', '#3E8E9C', '#80C0C4', '#C4E4E2', '#FAFCF2']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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
    return np.round(np.asarray(step, float) * per) / per


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along each
    material's own ramp and never turns grey. A step of -1: nothing."""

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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name == 'bc_pass_sky' else 2))[on]


# ---- the canyon, in metres: x to the right, z away from us, the canyon's floor at height 0

HIGH = 141.0                          # the plateau's height over the floor
# the wall's stair: (metres in from the lip, share of the height): three flows of lava with narrow ledges between
STAIR = [(-900, 1.0), (0, 1.0), (1.5, .78), (5, .765), (7, .50), (10, .485), (12, .10), (14, 0), (3000, 0)]
# the beds, from the rim down: (share of the height where each begins, its ramp, steps lighter or darker)
BEDS = [(1.02, 'g', 1.2), (.965, 'g', -0.6), (.80, 'r', 1.2), (.755, 'r', -2.2), (.725, 'r', -0.5), (.63, 'r', 0.3), (.56, 'r', -0.7),
        (.50, 'r', 1.7), (.465, 'r', -2.2), (.43, 'g', -0.3), (.33, 'r', -0.1), (.26, 'g', -0.7)]


def out(x, z, P):
    """How many metres a place stands in from the cliff's lip (below 0: on the plateau). A round bowl, open toward us."""
    d = P['round'] - np.hypot(x - P['mid'], np.maximum(0, z - P['away']))
    return d + 5 * (vn(x, z, 26, 3) - 0.5) + 1.6 * (vn(x, z, 8, 4) - 0.5)


def turn(x, z, P):
    """The turn round the bowl in degrees: 0 due left, 90 at the back, 180 due right; beyond them toward us."""
    a = np.degrees(np.arctan2(np.maximum(0, z - P['away']), P['mid'] - x))
    return np.where(z < P['away'], np.where(x < P['mid'], (z - P['away']) / 1.6, 180 - (z - P['away']) / 1.6), a)


def heap(x, z, d, P):
    """The height of the fallen rock against the wall: unlike fans, each rising to a point."""
    t = turn(x, z, P)
    top = np.full(np.shape(x), 0.10)
    for at, share in P['fans']:
        top = np.maximum(top, share - 0.0075 * (np.hypot(t - at, 5) - 5))
    return HIGH * top - 0.72 * np.maximum(0, d - 12)


def ground(x, z, P):
    d = out(x, z, P)
    return np.maximum(HIGH * np.interp(d, *zip(*STAIR)), np.where(d > 8, heap(x, z, d, P), 0)), d


FINE = 4                              # rays a pixel side


def look(P):
    """Where each ray meets the land: its x and z (z = inf: over the plateau)."""
    s = (np.arange(N * FINE) + 0.5) / FINE
    X, Y = np.meshgrid(s, s)
    dx, dy = (X - P['vx']) / P['f'], (P['vy'] - Y) / P['f']
    Z = np.full(X.shape, np.inf)
    open_ = np.ones(X.shape, bool)
    z = P['from']
    while z < P['away'] + P['round'] + 12:
        hit = open_ & (ground(dx * z, z, P)[0] >= P['eye'] + dy * z)
        Z[hit] = z
        open_ &= ~hit
        z *= 1.0016
    return dx * np.where(np.isfinite(Z), Z, 0), Z


SKY, GREY, RUST, SCREE, GREEN = range(5)


def canyon(P):
    """The canyon as one material and one step for each pixel."""
    x, Z = look(P)
    seen = np.isfinite(Z)
    z = np.where(seen, Z, 999.0)
    h, d = ground(x, z, P)
    share, t = h / HIGH, turn(x, z, P)
    way = t * P['round'] / 57.3                                           # metres round the wall: columns run straight down
    # the sun stands high on the right: it fills the left of the bowl, and the shadow of the right rim climbs round the back
    edge = np.interp(t, *zip(*P['shade'])) + 0.10 * (vn(way, 0 * way, 11, 6) - 0.5) + 0.05 * (vn(way, 0 * way, 4, 7) - 0.5)
    sun = ease((share - edge) / 0.05 + 0.5)
    facing = np.interp(t, [-40, 20, 60, 100, 140, 180, 220], [0.75, 1.0, 1.0, 0.72, 0.5, 0.5, 0.5])
    sun = sun * facing
    sky = np.interp(t, [60, 110, 150, 180, 230], [0.0, 0.3, 1.1, 1.5, 0.4])       # blue light from the sky on the shaded side
    kind, step = np.full(x.shape, SKY), np.zeros(x.shape)
    loose = heap(x, z, d, P)
    heaped = seen & (d > 8) & (loose >= h - 0.5)
    wall = seen & ~heaped
    dip = share + 0.05 * (vn(way, 0 * way, 48, 8) - 0.5) + 0.016 * (vn(way, 0 * way, 17, 9) - 0.5)
    col = (vn(way, 0 * way, 9, 21) - 0.5) * 1.5 + (vn(way, 2.2 * share, 4.2, 22) - 0.5) * 1.3
    for top, ramp, tone in BEDS:
        on = wall & (dip <= top)
        if tone > 1.1 and top < 1:                                        # the baked beds crop out here and there only
            tone = np.where(vn(way, 0 * way, 22, 40 + round(100 * top)) > 0.42, tone, -0.2)
        s = tone + col * (0.75 if ramp == 'g' else 0.55)
        kind = np.where(on, GREY if ramp == 'g' else RUST, kind)
        step = np.where(on, s + np.where(ramp == 'g', 1.9 + sky + 4.2 * sun, 2.1 + sky + 4.7 * sun), step)
    # the fans of rubble, lit on top, with green climbing from the floor
    fall = loose / HIGH
    up = np.clip(fall / 0.30, 0, 1)
    s = 2.0 + 0.7 * sky + 4.0 * sun + 2.2 * (vn(way, 0.4 * d, 7, 31) - 0.5) + 1.4 * (vn(way, d, 3, 32) - 0.5)
    kind, step = np.where(heaped, SCREE, kind), np.where(heaped, s, step)
    grass = heaped & (vn(way, 0.5 * d, 12, 33) + 0.35 * (vn(x, z, 4, 34) - 0.5) > 0.30 + 0.62 * up)
    s = 1.5 + 0.5 * sky + 3.3 * sun + 1.9 * (vn(way, 0.5 * d, 6, 35) - 0.5) + 1.3 * (vn(x, z, 2.6, 36) - 0.5)
    kind, step = np.where(grass, GREEN, kind), np.where(grass, s, step)
    cell = lambda a: a.reshape(N, FINE, N, FINE).transpose(0, 2, 1, 3).reshape(N, N, -1)
    K, S = cell(kind), cell(step)
    votes = np.stack([(K == i).sum(-1) for i in range(5)], -1)
    main = votes.argmax(-1)
    mine = K == main[..., None]
    tone = (S * mine).sum(-1) / mine.sum(-1)
    round_ = [(1, 0), (-1, 0), (1, 1), (-1, 1)]
    for _ in range(2):                                                    # no lone crumb of another rock or light on the wall
        K4 = np.stack([np.roll(main, *q) for q in round_]), np.stack([np.roll(tone, *q) for q in round_])
        lone = (main <= RUST) & (main > SKY) & ((K4[0] != main).all(0) | (np.abs(K4[1] - tone) > 1.6).all(0)) & (YY > 0) & (XX > 0) & (XX < N - 1)
        pick = np.abs(K4[1] - np.median(K4[1], 0)).argmin(0)[None]
        main = np.where(lone, np.take_along_axis(K4[0], pick, 0)[0], main)
        tone = np.where(lone, np.take_along_axis(K4[1], pick, 0)[0], tone)
    for a, b in ((RUST, GREY), (GREY, RUST)):                             # and no single column poking out of a bed
        poke = (main == a) & (np.roll(main, 1, 0) == b) & (np.roll(main, 1, 1) == b) & (np.roll(main, -1, 1) == b)
        main, tone = np.where(poke, b, main), np.where(poke, np.roll(tone, 1, 0), tone)
    return main, tone


# ---- forest

def spruces(T, line, tall, step, seed, gap=2.6, lit=2.0):
    """A rank of dark pointed spruce along the rim: one mass of narrow cones, unlike in height and spacing, each with a 1 px
    tip and its sunny side on the right. line: the ground (column, row); tall: (least, most) rows."""
    rnd = np.random.RandomState(seed)
    x, end = line[0][0] - 1.0, line[-1][0]
    while x <= end + 1:
        q = rnd.uniform(0, 1)
        h = tall[0] + (tall[1] - tall[0]) * q ** 1.5
        foot = float(np.interp(x, *zip(*line)))
        c = round(x)
        d = YY - round(foot - h)
        half = np.where(d < 2, 0, 0.3 + 0.27 * d + 0.75 * (_hash(XX > c, YY // 2, seed + c) - 0.45))
        on = (d >= 0) & (YY <= round(foot)) & (np.abs(XX - c) <= half) & (XX >= line[0][0]) & (XX <= end)
        s = step + lit * (XX > c) + 0.5 * lit * (d < 2) - 0.10 * d + 1.0 * (_hash(XX, YY // 2, seed) - 0.5)
        T.put(on, 'bc_cedar', whole(np.clip(s, 0.4, 7.5)))
        x += gap * rnd.uniform(0.6, 1.5)


def spruce(T, x, foot, tall, wide, seed, lit=0.0):
    """One near spruce: a narrow spire with short drooping boughs of its own on each side, dark beneath, the sun on its right."""
    rnd = np.random.RandomState(seed)
    top = foot - tall
    boughs = []
    for side in (-1, 1):
        h = 2.2 + 0.05 * tall + 1.2 * (side > 0)
        while h < tall:
            f = h / tall
            boughs.append((h, side, (0.7 + wide * f ** 0.8) * rnd.uniform(0.62, 1.15)))
            h += rnd.uniform(2.3, 3.5) + 0.9 * f
    for y in range(int(top), int(foot) + 1):
        T.dot(x, y, 'bc_cedar', 2.4 + lit)
    for h, side, reach in sorted(boughs):                # the lower boughs lie over the ones above them
        thick = 2.0 + 2.2 * h / tall
        n = int(round(reach))
        for i in range(0, n + 1):
            u = i / max(1, n)
            for j in range(int(round(thick * (1 - 0.6 * u) + 0.4))):
                y = top + h + 0.55 * i * (0.6 + 0.5 * u) + j
                if y <= foot:
                    s = (1.5 if side < 0 else 2.4) + (3.0 * (u > 0.3) * (j == 0) if side > 0 else 1.0 * (u > 0.6) * (j == 0)) - 0.7 * j
                    T.dot(x + side * i, y, 'bc_cedar', min(7.0, max(0.5, round(s + lit))))


# ---- the fall, the spray, the river

def pulse(p):
    """The heavier water on its way down at pose p: how far its middle has fallen, as a share of the height (None: no pulse)."""
    return (p - 5) / 13.0 if 1 <= p <= 22 else None


def swell(p):
    """How much the spray has swelled at pose p, 0..1, after the heavier water lands."""
    return float(ease((p - 13) / 8.0) * ease((32 - p) / 11.0))


def fall(p, P):
    """One unbroken plume from the notch. It keeps to its middle line, widens as it falls, and long soft arrows of water slide
    down it two pixels a pose: each is a pale point with a tail that spreads to both edges."""
    T = Tones()
    top, foot = P['lip'], P['foot']
    v = np.clip((YY - top) / (foot - top), 0, 1)
    c = P['fall'] + P['lean'] * v ** 0.75
    wide = P['wide'][0] + (P['wide'][1] - P['wide'][0]) * v ** 0.8
    q = pulse(p)
    near = np.exp(-((v - q) / 0.17) ** 2) if q is not None else 0 * v
    left = np.round(c - wide / 2 - 0.35 * near + 0.9 * (vn(0 * YY, YY - 2 * p * 0, 5, 70) - 0.5) * v)
    right = np.round(c + wide / 2 + 0.75 * near + 1.1 * (vn(0 * YY, YY, 4, 71) - 0.5) * v)
    on = (XX >= left) & (XX < right) & (YY >= top) & (YY <= foot)
    u = (XX + 0.5 - c) / (wide / 2)
    slide = YY - 2 * p
    at, lag = np.where(u < 0, -0.45, 0.42), np.where(u < 0, 0, 8)          # two files of arrows, out of step: a bright point,
    k = np.mod(slide + lag + 3.4 * np.abs(u - at) * (1 + v), 16) / 16      # then a tail that fades upward, spreading to the edge
    s = 9.3 + 0.5 * u - (0.8 + 4.2 * np.sqrt(v)) * ease((1 - k) / 0.95) - 1.2 * (u < -0.6) + 1.2 * near
    s = s + 0.8 * (YY <= top + 1)
    T.put(on, 'bc_helmcken_water', whole(np.clip(s, 3.0, 9.9)))
    return T


def spray(p, P):
    """The cloud at the foot at pose p: how thick it is, 0..1 in fifths, and its tone. It breathes out when the heavier water
    lands, leans across to the sunlit wall on the left, and thins."""
    g = swell(p)
    w = 2 * math.pi * p / BEATS
    amount, tone = np.zeros((N, N)), np.full((N, N), 5.0)
    for i, (cx, cy, rx, ry, a, drift, rise) in enumerate(P['puffs']):
        x0 = cx - drift * g + 0.8 * math.sin(w + 1.7 * i)
        y0 = cy - rise * g + 0.5 * math.cos(w + 1.7 * i)
        x, y = (XX - x0) / (rx * (1 + 0.14 * g)), (YY - y0) / (ry * (1 + 0.22 * g))
        ang = np.arctan2(y, x)
        r = np.hypot(x, y) / (1 + 0.36 * (vn(3 + 2.2 * np.cos(ang), 3 + 2.2 * np.sin(ang), 1.0, 80 + i) - 0.5))
        k = np.clip(1.75 * (1 - r), 0, 1) * a
        lit = 7.4 - 2.4 * ease((y + 0.7) / 1.3) + 1.0 * np.clip((P['fall'] - XX) / 18, -0.9, 0.9)
        tone = np.where(k > amount * 0.85, lit, tone)
        amount = np.maximum(amount, k)
    return whole(np.clip(amount, 0, 0.95), 6), whole(np.clip(tone, 3.5, 9.4))


def river(T, p, P):
    """The small river that runs out of the spray toward us: a bent ribbon, white where it drops over stones."""
    rows, lefts, rights = zip(*P['river'])
    a = np.interp(YY, rows, lefts) + 0.8 * (vn(0 * XX, YY, 2.2, 60) - 0.5)
    b = np.interp(YY, rows, rights) + 0.8 * (vn(0 * XX, YY, 2.2, 61) - 0.5)
    on = (YY >= rows[0]) & (XX >= np.round(a)) & (XX <= np.round(b))
    u = (XX - a) / np.maximum(1, b - a)
    s = 4.4 + 2.2 * u + 2.4 * (vn(XX * 0.7, YY, 1.3, 62) - 0.5)
    for y, _, _ in P['drops']:
        s = np.where(YY == y, 8.6, s)
    bar = np.mod(YY + np.round(1.5 * u) - p // 2, 8)
    s = s + 1.1 * (bar < 2)
    T.put(on, 'bc_helmcken_river', whole(np.clip(s, 2, 9.6)))
    bank = (YY >= rows[0] + 1) & ((XX == np.round(a) - 1))
    T.put(bank, 'bc_helmcken_basalt', 1.0)


# ---- the swifts

# hand-drawn sickles, two long narrow wings swept back from a small head; by heading, the far ones smaller
SWIFTS = {('near', 'bank'): ['xx..', '..x.', '...x'], ('near', 'level'): ['.xx.', 'x..x'], ('far', 'bank'): ['xx.', '..x'],
          ('far', 'level'): ['.x.', 'x.x']}              # a bank climbs to the right; it is turned over for the other ways


def swifts(p, P):
    """Every swift at pose p, far ones first: (rows, x, y, whether behind the plume). They sweep once round a wide ring about
    the plume, left to right in front, all at one speed; each has a lane of its own."""
    out_ = []
    R = P['ring']
    for begin, lane, dy in P['flock']:
        a = begin + 2 * math.pi * p / BEATS
        x = R[0] + R[2] * lane * math.cos(a)
        y = R[1] - R[3] * lane * math.sin(a) + dy
        dx, down = -R[2] * math.sin(a), -R[3] * math.cos(a)
        size = 'near' if math.sin(a) < 0.15 else 'far'
        bank = abs(down) > 0.13 * abs(dx)
        rows = SWIFTS[size, 'bank' if bank else 'level'][::-1 if down > 0 and bank else 1]
        rows = [q[::-1] if dx < 0 else q for q in rows]
        out_.append((rows, int(round(x)), int(round(y)), math.sin(a) > 0))
    return sorted(out_, key=lambda q: not q[3])


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        vx=32.0, vy=5.0, f=76.0, eye=176.0, mid=0.0, away=240.0, round=85.0, **{'from': 150.0},
        fans=[(-20, .30), (14, .36), (38, .24), (62, .33), (112, .30), (136, .22), (160, .36), (196, .30)],
        shade=[(-60, -.2), (40, -.2), (70, .10), (92, .42), (106, .78), (118, 1.2), (240, 1.2)],
        sky=[(0, 2.0), (4, 4.2), (9, 7.0)],
        hills=[(0, 5.4), (9, 3.6), (19, 2.6), (28, 3.8), (40, 5.0), (52, 4.4), (64, 5.6)],
        far=7, rim=14, tall=(3.5, 8.5), behind=(3, 6), wood=42,
        near=[(53, 65, 12, 3.4, 5, 0), (61, 66, 22, 5.2, 6, -.4), (9, 66, 13, 3.8, 8, .2), (2, 67, 24, 5.4, 9, 0)],
        fall=28.5, lean=2.5, wide=(3.4, 7.0), lip=12, foot=50,
        puffs=[(31, 51, 24, 6.5, 1.0, 2, 1), (22, 47, 12, 7, 0.9, 6, 4), (41, 48, 12, 6.5, 0.85, 2, 2), (31, 44, 9, 7, 0.8, 5, 6), (13, 50, 10, 4.5, 0.7, 6, 3), (50, 51, 10, 4, 0.7, 0, 1)],
        river=[(54, 31, 34), (57, 32, 37), (60, 31, 38), (63, 28, 38)], drops=[(57, 0, 0), (61, 0, 0)],
        ring=(32, 41, 21, 8), flock=[(1.95, 0.58, -3), (3.03, 1.14, -4), (3.88, 1.06, -4), (4.7, 1.14, -2), (5.58, 1.14, 0), (6.77, 1.14, 1)]),
    False: dict(
        vx=32.0, vy=28.5, f=48.0, eye=178.0, mid=0.0, away=205.0, round=108.0, **{'from': 110.0},
        fans=[(-20, .30), (14, .36), (38, .24), (62, .33), (112, .30), (136, .22), (160, .36), (196, .30)],
        shade=[(-60, -.2), (40, -.2), (70, .10), (92, .42), (106, .78), (118, 1.2), (240, 1.2)],
        sky=[(0, 1.5), (12, 2.2), (24, 3.8), (31, 6.4)],
        hills=[(0, 26.4), (9, 28.6), (20, 29), (40, 29), (53, 29), (64, 26.4)],
        far=31, rim=34, tall=(3, 4.4), behind=(1.5, 3), wood=42,
        near=[(9, 68, 15, 3.6, 8, .2), (1, 66, 48, 5.6, 9, 0), (56, 67, 12, 3.2, 5, 0), (62, 66, 27, 4.8, 6, -.4)],
        fall=28.5, lean=2.2, wide=(3.2, 5.8), lip=33, foot=54,
        puffs=[(31, 55, 21, 4.4, 1.0, 2, 1), (22, 52.5, 10, 4.8, 0.9, 5, 3), (40, 53, 10, 4.4, 0.85, 2, 1.5), (31, 50, 7, 5, 0.8, 4, 4), (14, 54, 8, 3.4, 0.7, 5, 2), (48, 55, 8, 3, 0.7, 0, 1)],
        river=[(57, 31, 33), (59, 32, 36), (61, 31, 37), (63, 29, 37)], drops=[(60, 0, 0)],
        ring=(32, 48, 19, 6), flock=[(1.95, 0.58, -3), (3.03, 1.14, -4), (3.88, 1.06, -4), (4.7, 1.14, -2), (5.58, 1.14, 0), (6.77, 1.14, 1)]),
}


_STILL = {}


def still(art):
    """The parts that never change."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        s = np.interp(YY, *zip(*P['sky']))
        T.put(YY < N, 'bc_pass_sky', whole(s, 4))
        hill = np.round(np.interp(XX, *zip(*P['hills'])) + 0.8 * (vn(XX, 0 * XX, 4, 12) - 0.5))
        T.put((YY >= hill) & (YY <= P['rim']), 'bc_mount', whole(4.8 + 0.5 * (YY - hill) + 0.8 * (vn(XX + YY, YY, 4, 13) - 0.5), 2))
        kind, step = canyon(P)
        top = np.argmax(kind != SKY, axis=0)
        line = [(x, int(np.median(top[max(0, x - 2):x + 3]))) for x in range(N)]
        rim = np.array([y for _, y in line])
        for x in range(N):                                 # the lip: one clean line
            for y in range(rim[x], top[x]):
                kind[y, x], step[y, x] = kind[top[x], x], step[top[x], x]
            kind[:rim[x], x] = SKY
            for y in range(rim[x] + 1, N):                 # and nothing open below it
                if kind[y, x] == SKY:
                    kind[y, x], step[y, x] = kind[y - 1, x], step[y - 1, x]
        far = np.round(P['far'] + 1.6 * vn(XX, 0 * XX, 3.2, 14))
        T.put((YY >= far) & (YY <= rim[None, :]), 'bc_cedar', whole(5.0 - 0.45 * (YY - far) + 0.8 * (vn(XX, YY, 2.2, 15) - 0.5), 2))
        spruces(T, [(x, y - 2) for x, y in line], P['behind'], 3.2, 41, gap=4.0, lit=1.2)
        spruces(T, line, P['tall'], 1.0, P['wood'], gap=3.6, lit=2.6)
        for k, name in ((GREY, 'bc_helmcken_basalt'), (RUST, 'bc_helmcken_rust'), (SCREE, 'bc_helmcken_basalt'), (GREEN, 'bc_leaf')):
            T.put(kind == k, name, whole(np.clip(step, 0.3, 9.4), 2))
        B = Tones()
        for t in P['near']:
            spruce(B, *t)
        open_ = np.zeros((N, N), bool)                      # no crumbs of ground between the boughs: what the open ground
        open_[:, N // 2] = True                            # does not reach is tree
        for _ in range(3 * N):
            grown = np.pad(open_, 1)
            grown = open_ | grown[2:, 1:-1] | grown[:-2, 1:-1] | grown[1:-1, 2:] | grown[1:-1, :-2]
            open_ = grown & (B.name < 0)
        B.put(~open_ & (B.name < 0), 'bc_cedar', 1.6)
        _STILL[art] = T, B
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    ground_, trees = still(art)
    ground_.lay(im)
    R = Tones()
    river(R, p, P)
    R.lay(im)
    birds = swifts(p, P)

    def fly(far):
        for rows, x, y, behind in birds:
            at = [(x + i, y + j) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch == 'x']
            at = [(i, j) for i, j in at if 0 <= i < N and 0 <= j < N]
            if behind == far and at:
                light = np.mean([im[j, i] @ (0.299, 0.587, 0.114) for i, j in at])
                for i, j in at:                          # dark on spray and sunlit rock, pale lilac on the shaded wall
                    im[j, i] = rgb('#1C2248' if light > 104 else '#A4AEDC')

    fly(True)
    amount, tone = spray(p, P)
    back = amount * 0.8
    fall(p, P).lay(im)
    white = colours('bc_helmcken_water', tone)
    im[:] = im * (1 - amount[..., None]) + white * amount[..., None]
    fly(False)
    trees.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canyon')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('bc_pass_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
