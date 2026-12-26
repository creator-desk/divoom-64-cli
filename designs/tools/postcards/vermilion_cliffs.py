"""vermilion-cliffs: The Wave, a design of the Arizona series.

The picture. Late afternoon in the Vermilion Cliffs. A smooth trough of sandstone sweeps through the whole panel like
a frozen wave: a near wall on the left in soft violet shade, a near wall on the right in full sun, the floor between
them, and a paler far wall across the end, under the series' clean deep blue sky. Bands of cream, peach, coral, rose
and deep red follow every curve, bunching together on the steep places and opening out on the flat ones. A few fine
cracks cut across the beds, and a small level pool of rain, rimmed with sand, holds the sky in the trough's floor.
A broad flat floor of sand lies between the slopes, crossed by low steps of banded rock, and the slopes end at it in
steps; three boulders and a spill of slabs lie on it, one from each side, so that it winds. In the cloud's shadow it
turns the dusky violet of the shaded slope (`FLOOR_SHADE`). Broken level ledges, each with a shadow under it, cross the bands of both (`Rock.floor`, `Rock.ledges`). They
keep the two smooth slopes from meeting in one fold, which can be read as a body. A small juniper stands on the
skyline of the sunlit slope, away from the floor.

How the rock is made. `height` is one smooth surface over a ground plan, and `bed` says which bed of the stone a place
lies in: its height, with a dip and slow folds. `look` marches a ray through each pixel to the surface, so the bands
are what level beds look like where a hollow is cut through them, and cannot cross or break. Where the beds are
thinner than a pixel, `beds_seen` takes their mean, so far stripes soften instead of shimmering. Beds dip to one side:
with no dip they close into rings on the floor, which read as eyes. Three tones of one stone (violet shade, a rose
half-shade, sun) and warm light thrown back into the foot of the shaded wall make the trough read as a hollow.

Something alive. A desert bighorn ram, grey-brown with a white rump and muzzle and heavy horns curled in a C, walks
along a ledge of the far wall. A cloud's soft shadow slides over the stripes, a wisp of sand streams off the sunlit
crest across the dip in the skyline, and the light on the stone warms and eases.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the ram standing whole on the far wall. It takes a few
steps, stops, turns its head to look out at us, and goes on behind the sunlit wall; the wisp and the shadow pass; then
it comes out from behind the shaded wall and walks to its first place. It walks LAP columns a loop, its body a fixed
hand-drawn sprite moved by whole pixels over four legs, the two far ones a tone darker, that step as far as it goes:
near hind leg and far foreleg together, then the other two, a passing pose between, and a hoof that is down stays on
its pixel (`gait`, `tread`). The cloud's shadow follows where the ram is not, so the ram always stands on
bright stone.

The face. The clock and the date sit on still blue sky. The skyline is a long curve at row 28 or lower at x 10-54, the
near walls climb only in the side columns, and nothing changes at x 10-54 above row 28. The art version raises the
rock and looks down into the trough from a little higher.

Its own ramps, beside the series' az_sky: az_wave_shade, az_wave_mid, az_wave_lit and az_wave_warm (the bands, from the
palest to the deepest red, in each light) and az_wave_sand.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'vermilion-cliffs'
FRAMES, SPEED = 48, 200
META = {"title": "The Wave", "category": "nature",
        "description": "Bands of cream, coral and deep red sandstone sweep through a trough of rock in the Vermilion "
                       "Cliffs, while a desert bighorn ram walks along a stripe. #arizona #bighorn #pixelart"}
# the series' pair: a warm white clock and a soft apricot-gold date
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # the series' clear desert sky: deep blue overhead, periwinkle, a breath of rose, a warm pale horizon
    'az_sky': pk.make_ramp(['#0A2060', '#103480', '#1846A0', '#2A60BC', '#5A90D8', '#9CB8E4', '#DCCCDC', '#FADCC0',
                            '#FFECC4']),
    # The Wave's sandstone, band by band from the palest to the deepest red: in soft violet shade, in the afternoon
    # sun, and as the sun warms it
    'az_wave_shade': pk.make_ramp(['#B48CB0', '#A0709E', '#88588E', '#70427A', '#5A3066', '#462250'], 6),
    'az_wave_mid': pk.make_ramp(['#E4AC9C', '#D08C88', '#BA6C7A', '#A05068', '#823A5A', '#662A4E'], 6),
    'az_wave_lit': pk.make_ramp(['#FFE0B4', '#F8BC88', '#EA9064', '#D46A4E', '#B24844', '#8C343E'], 6),
    'az_wave_warm': pk.make_ramp(['#FFE2A8', '#FFBE78', '#F89450', '#E66A40', '#C84838', '#A0323A'], 6),
    # sand blown into the hollows
    'az_wave_sand': pk.make_ramp(['#7A5078', '#A87488', '#D8A488', '#F4CC9C', '#FFE8BC'], 6),
})


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def tone(ramp, step):
    return arr(pk.shade(ramp, step))


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def sky_stops(art):
    """Top to bottom: deep blue overhead and behind the clock and date, paling a little toward the rock."""
    S = [(0, 0.8), (8, 1.8), (14, 3.2), (20, 4.6), (63, 5.6)] if art else \
        [(0, 1.0), (10, 1.5), (19, 2.1), (25, 2.8), (29, 3.8), (34, 5.0), (63, 6.0)]
    return [(y, pk.shade('az_sky', s)) for y, s in S]


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def bowl(v, steep):
    """A hollow wall: flat at the floor, ever steeper up to `steep` from it, then easing over to a crest."""
    v = np.maximum(v, 0)
    return v * v / (1 + (v / steep) ** 2)


# ---- the rock: one smooth surface, and the level beds it cuts through

VIEW = {True: dict(eye=4.3, row=22.0, lens=50.0), False: dict(eye=3.7, row=35.8, lens=50.0)}


def axis(y):
    """Where the trough's floor runs, left to right, at distance y."""
    return 0.9 * np.sin(y * 0.34 - 1.2) - 0.1


def height(x, y):
    """The rock's height over the ground plan: two near walls, the floor between them, and the far wall across."""
    u = x - axis(y)
    left = 0.62 * bowl(-u, 4.0) * (0.06 + 0.94 * (1 - ease((y - 5.5) / 6.5)))
    right = 0.95 * bowl(u, 4.4) * (0.04 + 0.96 * (1 - ease((y - 6.5) / 4.5)))
    yy = y - 1.2 * np.sin(x * 0.25 + 0.4)
    far = (4.6 + 0.7 * np.sin(x * 0.42 + 2.2) + 0.35 * np.sin(x * 0.9)) * ease((yy - 11.5) / 6)
    return left + right + 0.05 * y + far - 0.4 * np.maximum(y - 19.5, 0)


def bed(x, y, z):
    """Which bed of the stone a place lies in: the height, with a dip to one side and slow folds. Being one smooth
    function of the place, it can never let two bands cross or break."""
    return (z + 0.25 * np.minimum(y, 14) + 0.26 * x + 0.25 * np.sin(0.5 * x + 0.25 * y + 0.8)
            + 0.25 * np.sin(0.9 * z - 0.25 * x))


# the beds in order: (colour, 0 the palest to 5 the deepest red; thickness)
BEDS = [(0, 2), (1, 2), (2, 2), (1, 1), (3, 2), (2, 2), (4, 2), (3, 3), (2, 2), (0, 3), (1, 1), (3, 2), (4, 2), (5, 2),
        (4, 1), (2, 3), (1, 2), (3, 2), (0, 1), (2, 2)]
PERIOD = 2.7
SUN = np.array([-.75, -.35, .55]) / math.sqrt(.75 ** 2 + .35 ** 2 + .55 ** 2)
OVER = 4                                  # samples a pixel, each way


def look(art):
    """March a ray from the eye through each pixel to the rock. Returns, a pixel each: the bed's colour step, the
    sun on it (0 shade .. 1 full), its distance, and whether it is sky."""
    P, m = VIEW[art], N * OVER
    px = (np.arange(m) + 0.5) / OVER
    X, Y = np.meshgrid(px, px)
    dx, dz = (X - 32) / P['lens'], (P['row'] - Y) / P['lens']
    at = np.full((m, m), np.nan)
    d, gap, last = 1.2, None, 1.2
    while d < 30:
        g = P['eye'] + dz * d - height(dx * d, d)
        if gap is None:
            gap = g
        new = np.isnan(at) & (g < 0)
        at[new] = (last + gap / (gap - g + 1e-9) * (d - last))[new]
        gap, last = g, d
        d += 0.03 * (1 + d * 0.12)
    sky = np.isnan(at)
    y = np.nan_to_num(at, nan=20.0)
    x = dx * y
    z = height(x, y)
    e = 0.02
    nx = -(height(x + e, y) - height(x - e, y)) / (2 * e)
    ny = -(height(x, y + e) - height(x, y - e)) / (2 * e)
    light = np.clip((nx * SUN[0] + ny * SUN[1] + SUN[2]) / np.sqrt(nx * nx + ny * ny + 1), 0, 1)
    t = bed(x, y, z)

    def pool(a):
        return a.reshape(N, OVER, N, OVER).mean((1, 3))
    t1, sky1 = pool(t), pool(sky.astype(float)) > 0.5
    # how much of the stack of beds one pixel takes in, so that thin far beds melt together instead of shimmering
    gy, gx = np.gradient(t)
    span = np.median(np.minimum(np.hypot(gx, gy), 0.5).reshape(N, OVER, N, OVER).transpose(0, 2, 1, 3)
                     .reshape(N, N, -1), axis=2) * OVER * 1.35
    return dict(v=beds_seen(t1, span), light=pool(light), far=pool(y), sky=sky1, bed=t1, x=pool(x), z=pool(z))


_FINE = 1080
_EDGES = np.cumsum([w for _, w in BEDS]) / sum(w for _, w in BEDS)
_STACK = np.array([c for c, _ in BEDS], float)[np.searchsorted(_EDGES, (np.arange(_FINE) + 0.5) / _FINE)]


def beds_seen(t, span):
    """The mean colour step of the beds between t - span / 2 and t + span / 2."""
    total = np.concatenate([[0], np.cumsum(np.tile(_STACK, 5))])
    half = np.clip(span * 0.5 / PERIOD, 0.002, 0.9) * _FINE
    mid = ((t / PERIOD) % 1 + 2) * _FINE
    lo, hi = np.round(mid - half).astype(int), np.round(mid + half).astype(int)
    return (total[hi] - total[lo]) / np.maximum(hi - lo, 1)


# the ledge the ram walks along, tread by tread: (first column, the row its hooves stand on)
TREADS = {True: [(0, 31), (24, 32), (36, 33), (47, 34)], False: [(0, 44), (22, 45), (36, 46), (47, 47)]}


def tread(art, x):
    """The row a hoof stands on in column x: the ledge's lip is the row under it."""
    return [y for x0, y in TREADS[art] if x0 <= max(0, x)][-1]


# The trough's floor of blown sand, from the far ledge to our feet: (first row, first column, last column), each
# holding until the next, so the slopes end at it in steps. And the steps of banded rock across it: (row of the lip,
# first column, last column).
FLOOR = {True: [(36, 31, 42), (38, 30, 43), (40, 29, 43), (42, 28, 45), (44, 26, 45), (45, 27, 46), (48, 25, 46),
                (50, 24, 48), (52, 22, 48), (53, 21, 50), (56, 22, 51), (58, 19, 51), (61, 17, 53)],
         False: [(49, 31, 42), (51, 30, 43), (53, 28, 44), (54, 26, 45), (56, 25, 47), (58, 22, 47), (59, 21, 49),
                 (61, 18, 50)]}
RISERS = {True: [(41, 36, 43), (42, 28, 35), (49, 25, 30), (50, 31, 43)],
          False: [(52, 30, 36), (53, 37, 42), (55, 37, 45), (56, 26, 36)]}
# What lies on the floor and breaks its two edges: three angular boulders against the sunlit slope, and higher up a
# spill of flat slabs from the shaded one. T a lit top, L a side, s the side away from the sun.
BOULDERS = ['....TTTT..',
            '...TTTTTs.',
            '...LLLLss.',
            '.TTLLLLsss',
            'TTTTsLLsss',
            'LLLssTTTTs',
            'LLLssLLLss',
            '.sssssssss']
SLABS = ['TTTTTT...',
         'LLLLLLs..',
         '.ssTTTTTT',
         'TTTLLLLLs',
         'LLLsssss.']
ON_FLOOR = {True: [(41, 42, BOULDERS), (26, 37, SLABS)], False: [(40, 51, BOULDERS), (27, 50, SLABS)]}
BOULDER_ROW = {art: ON_FLOOR[art][0][1] for art in ON_FLOOR}
STONE = {'T': 0.5, 'L': 3.0, 's': 4.5}                 # the bed's colour step
# The floor and its stones in the cloud's shadow, by colour step: two half steps at its edge, and its middle. A dusky
# mauve of the shaded slope's own violet: the rock's half-shade is a pink here that reads as skin.
FLOOR_SHADE = {0.5: ('#EAC4A0', '#D6B8B0', '#C8A8BE'), 1.0: ('#DEB292', '#C6A49E', '#B48EA8'),
               1.5: ('#D0A082', '#B8948E', '#A47E9A'), 3.0: ('#AE6A60', '#926468', '#845E82'),
               4.5: ('#76344E', '#6A3A58', '#5C3E66')}
# Broken ledges across the bands of both slopes: (row of the lip, first column, last column).
LEDGES = {True: [(28, 0, 4), (29, 5, 11), (40, 10, 12), (41, 13, 21), (50, 0, 9), (51, 10, 13), (52, 14, 16),
                 (25, 58, 63), (35, 54, 57), (36, 58, 63), (46, 51, 53), (47, 54, 61), (57, 57, 63)],
          False: [(36, 0, 3), (37, 4, 9), (46, 10, 13), (47, 14, 21), (55, 0, 8), (56, 9, 12), (57, 13, 15),
                  (33, 59, 63), (42, 55, 58), (43, 59, 63), (51, 52, 54), (52, 55, 61), (60, 57, 63)]}
# A small juniper on the skyline of the sunlit slope, its trunk at the foot of the drawing: g, G, k its green from the
# sunny side in, t and u its bare wood.
JUNIPER = ['...gG....',
           '..gGGk.gG',
           '.gGGGkgGk',
           'gGGkGGGk.',
           '.kGGkkut.',
           '..kut.ut.',
           '....tut..',
           '....ut...',
           '...ttut..']
TREE_AT = {True: (53, 5), False: (54, 12)}
TREE = {'g': '#6C8450', 'G': '#34563A', 'k': '#1C3428', 't': '#3A222C', 'u': '#76564A'}


class Rock:
    """The still rock, a pixel each: its bed's colour step, the sun on it (0 violet shade, 0.5 the warm half-shade, 1
    full sun), and which pixels belong to the near walls."""

    def __init__(self, art):
        self.__dict__.update(look(art))
        self.near = self.far < 11.5
        back = ~self.near & ~self.sky
        # far beds paler and closer in colour; the art version, with more rock, a step deeper all over
        v = np.where(back, (0.35 if art else 0.15) + 0.46 * self.v, self.v + (0.85 if art else 0.15))
        light = ease((self.light - 0.10) / 0.60)
        light = np.where(back, 0.62 + 0.34 * light, light)     # and a little hazy
        # sunlit stone opposite throws warm light back into the foot of the shaded wall: it reads as a hollow
        floor = 0.05 * self.far
        bounce = 0.42 * ease(1 - (self.z - floor) / 1.9)
        light = np.where(back, light, np.maximum(light, bounce))
        self.cracks(v)
        self.step = np.round(v * 2) / 2
        self.lit = np.round(light * 24) / 24
        self.ledges(art)
        self.floor(art)
        self.puddle(art)
        x, y = TREE_AT[art]
        self.tree = {(x + i, y + j): ch for j, row in enumerate(JUNIPER) for i, ch in enumerate(row) if ch in TREE}

    def cracks(self, v):
        """A few fine cracks that run up the walls across the beds, wandering, each broken in places."""
        u = self.x - axis(self.far)
        for side, at, lo, hi, seed in CRACKS:
            g = self.far - at - 0.35 * np.sin(2.1 * self.z + seed) - 0.12 * np.sin(6.0 * self.z + 2 * seed)
            cut = np.zeros((N, N), bool)
            cut[:, :-1] = np.sign(g[:, :-1]) != np.sign(g[:, 1:])
            cut &= self.near & (u * side > 0) & (self.z > lo) & (self.z < hi) & (np.sin(5 * self.z + 3 * seed) > -0.75)
            v[cut] = np.minimum(5.0, v[cut] + 1.6)

    def ledges(self, art):
        """Two hard edges across the smooth stone: a sunlit lip and the shadow of the step under it."""
        for x in range(N):
            y = tread(art, x) + 1
            for dy, step, lit in ((0, 0.5, 1.0), (1, 4.5, 0.4), (2, 3.0, 0.5)):
                if not self.near[y + dy, x]:
                    self.step[y + dy, x], self.lit[y + dy, x] = step, lit
        for y, x0, x1 in LEDGES[art]:
            shade = self.lit[y, x0:x1 + 1].mean() < 0.4
            self.edge(y, x0, x1, 0.08 if shade else 0.95, 0.0 if shade else 0.62)

    def edge(self, y, x0, x1, sun, shadow):
        """One level run of an edge: the lip, the shadow line under it, and a softer row below."""
        for dy, step, lit in ((0, 0.5, sun), (1, 4.5, shadow), (2, 3.0, shadow)):
            self.step[y + dy, x0 + (dy > 1):x1 + 1 - 2 * (dy > 1)], self.lit[y + dy, x0 + (dy > 1):x1 + 1 - 2 * (dy > 1)] = step, lit

    def floor(self, art):
        """The broad level floor between the slopes, in the sun, with a few faint ripples, and the steps across it."""
        for y in range(FLOOR[art][0][0], N):
            _, x0, x1 = [f for f in FLOOR[art] if f[0] <= y][-1]
            self.step[y, x0:x1 + 1], self.lit[y, x0:x1 + 1] = 1.0, 0.9
            for x in range(x0, x1 + 1):
                if (x + 5 * y) % 17 < 6 and y % 2:
                    self.step[y, x] = 1.5
        for y, x0, x1 in RISERS[art]:
            self.edge(y, x0, x1, 1.0, 0.6)
        self.ground = np.zeros((N, N), bool)
        for y in range(FLOOR[art][0][0], N):
            _, x0, x1 = [f for f in FLOOR[art] if f[0] <= y][-1]
            self.ground[y, x0:x1 + (4 if y < BOULDER_ROW[art] else 1)] = True     # with the slope's foot beside it
        for x, y, rows in ON_FLOOR[art]:
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch in STONE:
                        self.step[y + j, x + i], self.lit[y + j, x + i] = STONE[ch], 0.62 if ch == 's' else 0.95
                        self.ground[y + j, x + i] = True

    def puddle(self, art):
        """Rain left in the trough's floor: a small level pool that holds the sky, with a rim of blown sand."""
        self.water = np.zeros((N, N), bool)
        for y, x0, x1 in POOL[art]:
            self.water[y, x0:x1 + 1] = True
        w = np.pad(self.water, 1)
        self.sand = (w[2:, 1:-1] | w[:-2, 1:-1] | w[1:-1, 2:] | w[1:-1, :-2]) & ~self.water
        # it mirrors the sky, deeper toward us, and the sunlit wall along its far shore
        self.sky_in = 5.2 - 0.35 * (YY - POOL[art][0][0])
        self.mirror = self.water & ~np.roll(self.water, 1, 0)


# (side: -1 left or 1 right; distance; lowest and highest place on the wall; its own wander)
CRACKS = [(1, 4.2, 1.7, 3.4, 1.0), (1, 6.0, 1.9, 4.6, 2.6), (-1, 5.2, 0.8, 3.2, 4.1), (-1, 8.0, 1.2, 3.6, 5.3)]
# the pool, row by row: (row, first column, last column)
POOL = {True: [(55, 28, 33), (56, 26, 39), (57, 24, 40), (58, 24, 37), (59, 31, 35)],
        False: [(58, 27, 32), (59, 25, 37), (60, 23, 38), (61, 24, 35), (62, 29, 33)]}
GLINT = {True: (58, 32, 34), False: (61, 30, 32)}       # one short glint on it: (row, first column, last column)


_T = {n: np.array([rgb(c) for c in pk.paint_kit.RAMPS['az_wave_' + n]], float) for n in ('shade', 'mid', 'lit', 'warm')}


def pick(name, s):
    s = np.clip(s, 0, 4.9999)
    i = np.floor(s).astype(int)
    return _T[name][i] + (_T[name][i + 1] - _T[name][i]) * (s - i)[..., None]


_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = Rock(art)
    return _STILL[art]


# ---- the ram

RAM = {
    'walk': ['........oooo...',
             '.......oHHHob..',
             '.......HHoobbb.',
             '.lllllbHobbebbW',
             'WbbbbbbHHoHobWW',
             'WbbbbbbbHHHob..',
             'WbbbbbbbbbBD...',
             '.BbbbwwbbbB....'],
    'look': ['.......oo...oo.',
             '......oHHbbHHHo',
             '......HHbbbb.HH',
             '.llllbHobebbeHH',
             'WbbbbbHHobbboHo',
             'WbbbbbbHobWWoH.',
             'WbbbbbbbbbWW...',
             '.BbbbwwbbbB....'],
}
FUR = {'l': '#A88870', 'b': '#76564A', 'B': '#664A44', 'D': '#5E4240', 'd': '#624642', 'W': '#FFF0D8', 'w': '#D8B89C',
       'H': '#F2D6A4', 'o': '#5A3A38', 'e': '#1E141E', 'F': '#4A302E', 'f': '#4A302E'}
LAP, STRIDE = 60, 3
START = 24
REST = {0: 'stand', 1: 'stand', 5: 'stand', 6: 'look', 7: 'look', 8: 'look', 9: 'look', 10: 'look', 11: 'stand',
        29: 'stand', 30: 'stand', 31: 'stand'}


def walked(p):
    """The ram's left column and its steps so far at pose p: a few steps, a long look out at us, and on behind the
    rock."""
    n = sum(1 for q in range(1, p + 1) if q not in REST)
    return (START + STRIDE * n + 8) % LAP - 8, n


# The four legs in the order they are painted, the far ones first: (name, the column under its hip or shoulder, its
# two tones, upper and lower leg). The near hind leg and the far foreleg step together (pair 0), then the other two.
LEGS = [('far hind', 1, 'Ff', 1), ('far fore', 9, 'Ff', 0), ('near hind', 1, 'Bd', 0), ('near fore', 9, 'Bd', 1)]
# where a hoof can be, in columns ahead of its hip, and the leg's columns from the belly down, row by row; a lifted
# leg bends at the knee and hangs straight down from it
LEG = {
    3: [(0, 1), (1, 2), (2, 3), (3, 3)],
    2: [(0, 1), (1, 2), (2, 2), (2, 2)],
    0: [(0, 1), (0, 1), (0, 0), (0, 0)],
    -1: [(0, 1), (-1, 0), (-1, -1), (-1, -1)],
    -3: [(-1, 0), (-2, -1), (-3, -2), (-3, -3)],
    'off': [(-1, 0), (-1, 0), (-1, -1)],           # just off the ground behind
    'passing': [(1, 2), (2, 2), (2, 2)],           # swinging past the leg it stands on
}
HIDDEN = 10                                        # behind the rock: the gait changes feet there, unseen


def gait(p):
    """Where the two pairs of legs are at pose p (keys of LEG). A pair lands three columns ahead, stands while the
    body goes on over it, three columns a pose, and swings forward while the other pair stands."""
    n = walked(p)[1]
    if p in REST:
        return 0, 2
    if n in (1, 4):                                # from standing: the pair that is behind steps first
        return 'passing', -1
    if n in (2, 5):
        return 3, 'off'
    if n == 3:                                     # the last step before the long look
        return 0, 'passing'
    return [(3, -3), (0, 'passing'), (-3, 3), ('passing', 0)][(n - (5 if n < HIDDEN else 19)) % 4]


def base_row(art, x):
    """The row of the ground under the ram whose left column is x."""
    return tread(art, x + 5)


def leg(at, rows):
    """A leg's columns, belly to hoof, `rows` high: bent where the ledge is a row nearer the body, and straighter where
    it is a row further off."""
    cols = LEG[at]
    if isinstance(at, str) or rows == len(cols):
        return cols
    return cols[:1] + cols[1 + len(cols) - rows:] if rows < len(cols) else cols + cols[-1:]


def ram(im, art, p, rock):
    x = walked(p)[0]
    rows = RAM['look' if REST.get(p) == 'look' else 'walk']
    ground = base_row(art, x)
    top = ground - 3 - len(rows)
    for q in range(max(0, x), min(N, x + 14)):                 # its shadow on the ledge
        y = tread(art, q) + 1
        if not rock.near[y, q]:
            im[y, q] += (tone('az_wave_mid', 3.5) - im[y, q]) * 0.7
    put = [(x + i, top + j, ch) for j, row in enumerate(rows) for i, ch in enumerate(row)]
    belly = ground - 3
    for _, hip, (upper, lower), pair in LEGS:
        at = gait(p)[pair]
        if at == 'passing' and hip == 9 and rock.near[ground, max(0, x + hip)]:
            at = 2                                  # the leg it stands on is behind the rock: this one is down too
        cols = leg(at, 0 if isinstance(at, str) else tread(art, x + hip + at) - belly + 1)
        put += [(x + hip + c, belly + j, upper if j < 2 else lower)
                for j, (a, b) in enumerate(cols) for c in range(a, b + 1)]
    for q, y, ch in put:
        if ch in FUR and 0 <= q < N and 0 <= y < N and not rock.near[y, q]:
            im[y, q] = arr(FUR[ch])


# ---- the light and the air

def warmth(p):
    """How far the low sun has warmed the lit stone: one slow rise and fall a loop."""
    return 0.15 + 0.75 * (0.5 - 0.5 * math.cos(2 * math.pi * (p / BEATS - 0.12)))


PUFFS = [(0, 0, 13, 8), (-13, 3, 10, 6), (11, -3, 9, 6)]


def cloud(art, p):
    """The soft shadow of a cloud we never see, sliding over the stripes once a loop: 0 no shadow .. 1."""
    if not 5 <= p <= 29:
        return np.zeros((N, N))
    cx, cy = round(-26 + 4.75 * (p - 5)), (47 if not art else 40)
    d = np.zeros((N, N))
    for dx, dy, rx, ry in PUFFS:
        y0 = cy + dy + 0.12 * (XX - 32)
        d = np.maximum(d, 1 - np.hypot((XX - cx - dx) / (rx * 1.35), (YY - y0) / (ry * 1.7)))
    return ease(d / 0.55)


# strands of blown sand: (column, row, how many poses after the first, how thick), from the crest
STRANDS = [(0, 0, 0.0, 1.0), (-1, 1, 1.0, 0.75), (1, 2, 0.5, 0.9), (-2, 3, 2.0, 0.6)]
CREST = {True: (56, 14), False: (53, 28)}


def blown(im, art, p, rock):
    """A wisp of sand that a breath of wind lifts off the sunlit wall's crest: thin strands that stream out level
    across the dip in the skyline, sink a little and fade."""
    t = p - 14
    if not 0 <= t < 11:
        return
    x0, y0 = CREST[art]
    for dx, dy, late, much in STRANDS:
        head = 3.6 * (t - late)
        for i in range(0, 24):
            back = head - i                                    # how long since the strand's head went by
            a = ease(back / 4.0) * ease((16 - back) / 11.0) * ease((24 - i) / 15.0) * 0.8 * much
            x, y = x0 + dx - i, int(round(y0 + dy + 0.07 * i + 0.7 * math.sin(i / 4.5 + 1.9 * dy)))
            if a > 0.02 and 0 <= x < N and (art or y >= 28) and not rock.near[y, x]:
                im[y, x] += (arr('#FFE4C4') - im[y, x]) * a


def frame_at(p, art):
    R = still(art)
    s = cloud(art, p)
    lit = np.where(R.lit > 0.3, R.lit + (0.36 - R.lit) * 0.75 * s, R.lit)[..., None]
    w = warmth(p)
    sun = pick('lit', R.step) * (1 - w) + pick('warm', R.step) * w
    half = pick('mid', R.step)
    im = np.where(lit < 0.5, pick('shade', R.step) * (1 - 2 * lit) + half * 2 * lit,
                  half * (2 - 2 * lit) + sun * (2 * lit - 1))
    for y, x in zip(*np.nonzero(R.ground & (s > 0.12))):
        step = min(FLOOR_SHADE, key=lambda q: abs(q - R.step[y, x]))
        im[y, x] = arr(FLOOR_SHADE[step][int(s[y, x] > 0.4) + int(s[y, x] > 0.7)])
    here = lit[R.sand]
    im[R.sand] = (im[R.sand] + 2 * (tone('az_wave_sand', 1.0) * (1 - here) + tone('az_wave_sand', 3.6) * here)) / 3
    for y in range(N):
        for x in np.nonzero(R.water[y])[0]:
            im[y, x] = tone('az_sky', R.sky_in[y, x])
            if R.mirror[y, x]:
                im[y, x] = im[y, x] * 0.45 + tone('az_wave_mid', 1.0) * 0.55
    y, x0, x1 = GLINT[art]
    im[y, x0:x1 + 1] = arr(FUR['W'])
    for y in range(N):
        im[y, R.sky[y]] = arr(pk.stops_colour(sky_stops(art), y))
    ram(im, art, p, R)
    for (x, y), ch in R.tree.items():
        im[y, x] = arr(TREE[ch])
    blown(im, art, p, R)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


KEEP = sorted({pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)})
# The approved picture's palette: the middle of each of its colours (red, green, blue), beside the sky tones kept exact.
# Every colour goes to the nearest, as the fit that found them did, so a change to the ram leaves the rock as it was; the
# juniper's few colours are kept beside it.
PALETTE = """
118.0 86.0 74.0, 255.0 240.0 216.0, 236.4 144.9 96.5, 42.0 92.0 181.0, 198.8 88.7 70.4, 30.0 20.0 30.0, 242.4 213.8
164.2, 160.7 112.4 157.6, 104.2 42.1 77.0, 253.6 189.6 123.2, 147.8 50.9 60.6, 14.5 46.0 118.5, 162.8 81.0 102.3,
168.0 136.0 112.0, 210.0 151.3 149.5, 112.0 66.0 122.0, 227.3 106.0 66.0, 178.0 104.9 125.1, 232.4 168.2 133.4, 90.0
58.0 56.0, 133.2 58.9 88.7, 62.0 114.0 196.9, 136.0 88.0 142.0, 249.8 168.6 102.7, 226.1 125.1 85.4, 220.3 145.0
120.6, 181.8 71.8 65.9, 199.6 126.3 127.7, 24.6 68.5 154.0, 70.1 34.0 80.0, 216.0 184.0 156.0, 244.4 194.7 146.8, 90.8
48.3 101.7, 239.4 162.8 114.9, 102.0 74.0 68.0, 180.9 140.6 175.6, 215.5 105.8 75.2, 255.0 224.6 176.6, 147.9 69.9
95.8, 245.6 147.3 83.2, 118.4 144.1 191.0, 236.0 126.6 75.2, 215.4 128.6 105.3, 163.7 61.8 63.3, 160.9 89.9 118.0,
212.2 89.0 61.9, 197.1 72.0 57.6, 246.3 184.3 132.6, 175.6 95.1 111.3, 118.4 50.2 82.9, 184.1 117.7 134.4, 209.4 141.8
135.3, 181.7 182.8 193.1, 194.8 132.4 142.2, 124.5 77.1 131.8, 48.1 100.4 187.3, 229.8 175.6 157.2, 18.3 56.5 136.0,
203.2 110.6 96.0, 252.4 206.6 154.1, 148.3 100.2 149.8, 227.4 150.0 114.2, 152.5 78.0 106.9, 176.3 61.0 58.4, 238.5
173.0 127.4, 188.6 110.0 120.1, 101.7 57.2 111.8, 225.4 136.2 101.2, 237.7 185.4 152.0, 31.9 80.9 170.1, 225.1 209.5
194.7, 184.6 90.3 90.5, 171.2 126.7 166.5, 81.2 41.2 90.6, 245.1 167.1 110.8, 132.9 65.7 101.2, 152.1 166.1 194.7,
217.5 165.2 160.2, 218.0 156.8 146.1, 55.4 108.2 192.8, 231.1 138.0 93.4, 239.9 145.7 90.7, 196.3 95.2 84.3, 134.2
47.2 66.5, 90.6 125.4 187.9, 121.3 55.9 92.6, 189.4 71.9 61.8, 221.7 155.4 131.9, 239.1 176.4 133.4, 251.4 189.0
128.1, 169.2 101.1 128.9, 246.1 181.0 125.2, 203.5 88.9 67.4, 232.0 156.0 117.3, 202.8 119.3 111.4, 236.5 157.3 110.1,
219.1 105.9 72.6, 157.1 50.0 58.7, 223.6 168.3 145.1, 207.9 134.0 123.5, 193.3 104.9 101.3, 155.0 95.5 134.5, 156.3
63.9 77.4, 143.7 51.7 61.1, 170.0 76.9 84.2, 201.2 194.6 193.5, 196.2 143.6 140.9, 232.6 125.9 78.8, 94.0 66.0 64.0,
143.7 84.2 124.2, 254.1 207.4 147.6, 76.2 130.2 207.8, 234.6 168.8 128.6, 16.1 51.0 126.6, 140.4 127.4 163.8, 146.2
75.7 109.1, 254.8 225.1 170.7, 98.0 70.0 66.0, 244.0 194.0 152.0, 187.6 133.0 122.7, 129.2 71.3 115.5, 210.5 150.0
123.5, 35.6 85.8 176.4, 183.6 125.8 147.2, 212.1 115.4 90.8, 188.9 83.6 74.6, 224.6 149.0 119.5, 172.8 112.2 139.5,
249.6 185.4 124.3, 187.4 136.9 159.3, 221.2 131.7 99.9, 243.2 166.7 114.3, 152.8 139.7 170.8, 123.6 45.7 70.1, 21.0
62.6 145.4, 173.7 85.4 96.5, 158.9 105.4 145.1, 144.6 61.1 82.9, 240.6 187.4 139.7, 242.4 177.0 126.1, 205.0 147.6
151.6, 200.9 141.8 125.1, 245.0 164.8 105.4, 249.4 188.4 132.5, 116.1 61.1 106.8, 206.1 127.8 113.4, 215.0 148.4
133.9, 236.0 172.4 132.6, 128.6 52.4 78.7, 194.9 113.9 116.4, 27.4 72.5 159.4, 131.2 116.8 154.8, 242.3 180.3 133.0,
230.4 164.8 129.0, 163.8 171.5 191.9, 235.5 181.2 146.5, 170.3 61.3 60.6, 235.2 158.6 115.1, 250.0 201.6 147.4, 207.0
99.7 78.3, 208.3 89.0 64.2, 66.9 110.1 185.4, 240.2 160.8 108.4, 79.2 122.2 193.2, 232.1 141.3 97.8, 220.3 119.6 86.1,
173.7 103.0 127.0, 165.2 91.1 115.9, 101.9 134.9 192.2, 190.8 137.0 139.0, 65.4 118.3 200.0, 158.9 73.3 89.8, 182.6
99.0 107.4, 195.9 123.3 129.4, 162.5 113.0 121.2, 138.4 156.9 193.1, 199.9 135.0 140.0, 238.8 185.9 147.0, 223.7 105.9
68.8, 247.8 185.0 128.4, 242.6 146.0 87.2, 226.6 135.2 96.4, 103.6 50.8 97.1, 236.9 142.0 90.3, 138.7 67.2 99.5, 171.2
67.3 70.3, 241.0 190.0 151.7, 228.3 162.8 132.8, 241.7 197.7 163.4, 184.8 107.5 122.5, 171.0 118.6 152.7, 142.9 55.1
72.6, 249.5 202.3 153.4, 111.9 43.6 74.5, 240.6 177.0 129.7, 244.2 181.0 129.3, 219.4 131.7 103.8, 142.7 90.9 139.1,
188.8 119.9 132.1, 29.5 77.0 165.4, 210.4 125.0 108.0, 185.0 71.9 64.2, 161.0 98.0 132.0, 179.8 80.4 79.3, 117.6 67.4
119.6, 223.2 146.0 116.3, 242.5 164.0 110.1, 134.2 80.6 127.9, 241.6 190.3 146.7, 229.0 125.9 82.4, 246.7 198.3 152.2,
238.2 144.8 94.0, 157.1 88.2 119.1, 214.3 139.3 121.3, 231.8 153.6 112.4, 247.8 168.0 106.2, 206.0 138.7 136.7, 193.6
72.0 59.3, 202.9 117.6 104.8, 198.7 152.3 168.3, 235.2 181.0 150.1, 197.7 113.5 106.9, 230.3 174.1 146.7, 228.2 152.6
118.4, 153.0 51.0 59.6
"""
# the few colours halfway between two of them, which the figures above round to the other
HALFWAY = {'#F6B882': '#F6B885', '#F7BB84': '#F6B885'}


def fitted(frames):
    """Frames in the approved palette."""
    inks = np.array([[float(a) for a in c.split()] for c in PALETTE.split(',')])
    exact = dict(HALFWAY, **{c.upper(): c for c in KEEP + sorted(TREE.values())
                             + [c for q, row in FLOOR_SHADE.items() for c in (row if 0.5 < q < 2 else row[2:] if q < 2 else ())]})
    seen, back = np.unique(frames.reshape(-1, 3), axis=0, return_inverse=True)
    near = np.round(inks[[np.argmin(((inks - c) ** 2).sum(1)) for c in seen]])
    for i, c in enumerate(seen):
        if hexc(c) in exact:
            near[i] = rgb(exact[hexc(c)])
    return near[back.reshape(-1)].reshape(frames.shape)


def paint_version(v):
    fr = fitted(film(v.art))
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'wave')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'day': sky_stops(False)[:4]}, keep=KEEP)
    pk.finish(problems, code)
