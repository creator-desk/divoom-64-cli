"""The Crab Nebula: the wreck of an exploded star, a ragged cloud of short torn threads of rose, ember and teal-green gas about a soft blue light, with a tiny star swelling and fading near its middle. Part of the Galaxies and Nebulae series.

The picture: light with structure in it, and no outline. Some ninety short curved filaments lie end over end along loose loops, some on the near side and some behind the light. Each is thickest in the middle, fades at both ends, carries a bright knot or two and has a dim haze of its own colour on one side; none runs from the middle to the edge, and none forks. Folded, torn gas in the same colours fills the space between them unevenly. The light is brightest to the upper left of the star and falls through blue and violet to nothing well inside the outer threads, so the outer third is threads over dark space. The two ends of the long axis run out in wisps, each long side has a bay, and a few pieces have come away. Red is kept for a few hot spots, and green lies mostly on one side. In any pixel the strongest colour takes nearly all, because half-way between rose and green is brown.

The story, one a loop: three faint arcs of light leave the star one after another, drift outward through the blue towards the upper left, and light every thread and fold of gas they reach; then all is quiet. Only the light moves. The star swells and fades four times a loop, a little under two and a half seconds each time, and an arc leaves as it brightens. The real star, a pulsar, flashes about thirty times a second, far too fast to show or to look at in comfort: the slow swell stands for it.

Facts: the cloud is about seven arcminutes by nearly five. Its long axis runs from south-east to north-west; here the sky is turned about 106 degrees anticlockwise from north up in the art, some twenty more in the face, and never mirrored, so the north-west end is at the upper left and the south-west side at the upper right. The star stands twelve or thirteen arcseconds north-west of the point the threads fly away from, which is under two pixels here. The wisps near it are elliptical ripples, seen most to the north-west, that move out at up to half the speed of light. The blue glow is light from fast electrons in a magnetic field and reaches further to the north-west than to the south-east; its edge is dented by two bays, the one in the east the clearer. The threads are the star's own torn outer layers, mostly hydrogen and helium with oxygen, nitrogen and sulphur; oxygen reaches further out across the short axis, so most of the green is on the south-west side. Bent: the colours are stronger than the eye sees; the threads are drawn far thicker and fewer than they are; the wisps are larger and quicker than the real ones, which take months, and the threads do not light up as a wisp goes by.

Helpers of its own: filaments (LOOPS broken into pieces by dice that always fall the same way, and LOOSE by hand), Cloud (the slant), sheet (one side's filaments as three layers: folded gas, haze and thread), spread (a soft blur), still, lay, wisps. ridge and thread are the series'.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'crab-nebula'
FRAMES, SPEED = 48, 200
META = {"title": "The Crab Nebula", "category": "nature",
        "description": "The Crab Nebula: the wreck of an exploded star, torn threads of rose, ember and green gas around a soft blue light, where arcs of light drift out from a tiny pulsing star. #nebula #space #pixelart"}
# the series' light pair, for dark space: a clock in warm cream and a date in pale rose
TEXT_LIGHT = ('#FFF3DC', '#F6BFD6')
# the series' dark pair, for a bright field (a wall of glowing gas): a clock in violet ink and a date in deep wine
TEXT = ('#0C0A2C', '#460A2C')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # open space: violet black (0-1), deep violet blue (2-5), violet haze (6-8), pale haze (9-10)
    'gx_space': pk.make_ramp(['#07061A', '#120F33', '#1E1A4C', '#302A6C', '#4C4694', '#7C78BE']),
    # stars: dim violet grey (0-2), lilac grey (3-5), white (6-8), warm white (9-10)
    'gx_star': pk.make_ramp(['#221E4C', '#544E88', '#9690C4', '#DCDAF2', '#FFF8EA']),
    # old stars, a galaxy's core: plum (0-1), mauve brown (2-3), amber (4-5), gold (6-7), pale gold (8-9), cream (10)
    'gx_gold': pk.make_ramp(['#2A1B48', '#5E3A58', '#A8643E', '#E09C46', '#FFD27E', '#FFF6D8']),
    # young stars, a spiral arm: violet blue (0-2), blue (3-5), light blue (6-8), blue white (9-10)
    'gx_arm': pk.make_ramp(['#1E1A4C', '#2C3A86', '#4468C0', '#7CA4EA', '#B8D6FC', '#F0F8FF']),
    # glowing hydrogen: wine (0-1), deep rose (2-4), rose (5-7), pale rose (8-9), blush white (10)
    'gx_rose': pk.make_ramp(['#2A123C', '#661E56', '#B0386E', '#EC6C90', '#FFAEBC', '#FFEAE8']),
    # glowing oxygen: ink teal (0-1), deep teal (2-4), teal (5-7), pale teal (8-9), mint white (10)
    'gx_teal': pk.make_ramp(['#0E1A3C', '#12485E', '#1E8088', '#54BCB2', '#A4E6D4', '#EAFFF4']),
    # dust in front of light: violet black (0-2), umber plum (3-5), rust brown (6-8), lit tan (9-10)
    'gx_dust': pk.make_ramp(['#0C081E', '#1E1230', '#3A2038', '#643A3E', '#9C6448', '#D6A270']),
    # this nebula's own threads. Dusty ember: plum (0-1), brown rose (2-3), burnt orange (4-5), amber (6-7), pale gold (8-9)
    'gx_crab_ember': pk.make_ramp(['#24143E', '#5E2E4C', '#AE5A46', '#E49A58', '#FACF92', '#FFF4DE']),
    # the few hot spots of clear red: wine (0-1), crimson (2-3), red (4-5), coral (6-7), pale coral (8-9)
    'gx_crab_red': pk.make_ramp(['#28123E', '#6A1E4A', '#C03A50', '#F46C62', '#FFB09A', '#FFEADA']),
    # teal-green: ink (0-1), deep sea green (2-3), sea green (4-5), pale jade (6-7), mint (8-9)
    'gx_crab_green': pk.make_ramp(['#121C40', '#1C4C5E', '#2E8A80', '#6CC4A2', '#BCEBC4', '#F2FFEA']),
    # the glow: space violet (0-1), violet (2-3), blue violet (4-5), blue (6-7), blue white (8-9)
    'gx_crab_glow': pk.make_ramp(['#1E1A4C', '#34307E', '#4A56B4', '#6E92E0', '#B4D2FA', '#F2F8FF']),
})
GX = ('gx_space', 'gx_star', 'gx_gold', 'gx_arm', 'gx_rose', 'gx_teal', 'gx_dust')
# the lowest step of each ramp that may lie behind TEXT, and the highest that may lie behind TEXT_LIGHT, at 4.55:1 or better (None: no step may)
SAFE = {'gx_space': None, 'gx_star': 4.6, 'gx_gold': 4.9, 'gx_arm': 5.2, 'gx_rose': 5.6, 'gx_teal': 4.9, 'gx_dust': 8.9}
SAFE_LIGHT = {'gx_space': 8.3, 'gx_star': 2.5, 'gx_gold': 2.7, 'gx_arm': 3.0, 'gx_rose': 3.3, 'gx_teal': 2.8, 'gx_dust': 6.8}


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix) * 127.1 + np.asarray(iy) * 311.7 + seed * 74.7) * 43758.5453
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
    """The colour of a ramp at an array of steps, as float RGB."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def quant(v, per=4):
    """Round to 1/per: quarter steps for wide smooth fields keep the palette small and every change gentle."""
    return np.round(np.asarray(v) * per) / per


def over(im, colour, alpha):
    """Lay colour (an array or one RGB) over im by alpha (an array), in place."""
    a = np.clip(alpha, 0, 1)[..., None]
    im[:] = im * (1 - a) + np.asarray(colour, float) * a


FINE = 3                              # each pixel is the mean of FINE x FINE samples


def down(a):
    """Samples to pixels: the mean of each FINE x FINE block."""
    return a.reshape(N, FINE, N, FINE).mean(axis=(1, 3))


def clean(a, low=0.09):
    """Cut the faint tail off an alpha, so that a glow ends on plain space and leaves no blotches there."""
    return np.clip((np.asarray(a) - low) / (1 - low), 0, 1)


def bell(x, w):
    return np.exp(-(x / w) ** 2)


def ridge(x, y, scale, seed):
    """Ridged noise in 0..1: sharp crests with soft hollows between, bent by a wider noise so that no crest runs straight."""
    bx = x + 0.9 * scale * (vn(x, y, scale * 1.7, seed + 50) - 0.5)
    by = y + 0.9 * scale * (vn(x, y, scale * 1.7, seed + 51) - 0.5)
    return 1 - np.abs(2 * vn(bx, by, scale, seed) - 1)


def thread(x, y, scale, seed, width):
    """Fine threads: the level line of a bent noise, a hair wide, 0..1."""
    bx = x + 1.2 * scale * (vn(x, y, scale * 0.8, seed + 60) - 0.5)
    by = y + 1.2 * scale * (vn(x, y, scale * 0.8, seed + 61) - 0.5)
    n = vn(bx, by, scale, seed)
    gy, gx = np.gradient(n, y[1, 0] - y[0, 0], x[0, 1] - x[0, 0])
    return bell((n - 0.5) / np.maximum(np.hypot(gx, gy), 0.02), width)


HUES = ('gx_rose', 'gx_crab_ember', 'gx_crab_green', 'gx_crab_red')
ROSE, EMBER, GREEN, RED = range(4)
PLAN = {
    True: dict(at=(32.0, 32.0), slant=38, scale=1.0, stars=((55, 8, 7.4, 'v'), (7, 55, 5.4, ''), (47, 3, 3.8, ''), (17, 61, 6.4, 'h'))),
    False: dict(at=(32.0, 46.5), slant=20, scale=0.95, stars=((4, 9, 7.4, 'v'), (60, 15, 5.4, ''), (57, 4, 3.8, ''), (3, 61, 4.6, ''))),
}
STAR = (1.7, 0.4)                     # the star, a little to the north-west of the middle of the cloud: (u, v)
# Loose loops that the filaments follow, unevenly: (middle u, v; half axes; turn in degrees; 1 near us or 0 on the far side; share of its pieces left out)
LOOPS = (
    (8, 6, 10, 6.5, 24, 1, .12), (11, -6, 9, 6, -20, 1, .15), (-7, 7, 9, 6, -30, 1, .15), (-10, -5, 9.5, 6, 15, 1, .12),
    (0, -1, 14, 9, 70, 1, .30), (19, 1, 7, 8, 10, 1, .25), (-19, 1, 8, 7, 40, 1, .20),
    (3, 9, 13, 5, 5, 0, .25), (-3, -9, 14, 5, -8, 0, .25), (14, 2, 9, 9, 0, 0, .3), (-14, 3, 9, 8, 0, 0, .3), (0, 0, 7, 12, 20, 0, .4),
)
# Pieces laid by hand: long wisps at the two ends, and torn pieces that have come away: (u, v of the middle, bearing in degrees, length, colour)
LOOSE = (
    (20, 1, 62, 9, EMBER), (18, -1.5, 15, 7, ROSE),          # these two cross the gap at the north-west end, which is a round eye without them
    (25, 4, 12, 11, ROSE), (26, -4, -20, 10, EMBER), (23, 9, 38, 8, GREEN), (30, 2, 8, 9, ROSE), (22, -9, -42, 7, ROSE),
    (-25, -3, 10, 12, EMBER), (-26, 4, -16, 11, ROSE), (-29, 0, 2, 9, EMBER), (-23, 9, -38, 8, GREEN), (-24, -8, 35, 8, ROSE),
    (10, 18, 70, 6, GREEN), (17, -14, -48, 6, ROSE), (-18, 14, -40, 6, GREEN),
    (-31, 8, -22, 4, GREEN),
)
SEED = 14
LEFT_OUT = (13, 19, 25, 46, 64)                   # pieces the dice laid where they closed a shape
RECOLOUR = {22: EMBER, 36: GREEN, 62: EMBER}                         # pieces that take another colour
NUDGE = {2: (0.6, 0.0)}               # and one moved a little, off a crossing that made a plus sign


class Dice:
    """Repeatable numbers from 0 to 1."""

    def __init__(self, seed):
        self.i, self.seed = 0, seed

    def __call__(self, a=0.0, b=1.0):
        self.i += 1
        return a + (b - a) * float(_hash(self.i, 3.7 * self.i, self.seed))


def bay(u, v):
    """How deep a place lies in one of the two bays that cut into the long sides, 0..1: the east one, below, is the deeper."""
    return np.maximum(bell(np.hypot((u + 4) / 1.3, v + 20), 7.5), 0.85 * bell(np.hypot((u - 3) / 1.2, v - 19), 6.0))


def filaments():
    """Every filament as (points u v, colour, brightness, half width, 1 near or 0 far, the side its haze lies on, knots along it, own number)."""
    d = Dice(SEED)
    out = []

    def hue(u, v, far):
        q, r = d(), d()
        green = 0.06 + 0.36 * float(ease((v + 3) / 10)) + 0.10 * far
        if q < green:
            return GREEN
        return RED if r > 0.86 else ROSE if r < 0.55 else EMBER

    def lay(u, v, way, length, bend, colour, bright, wide, near):
        t = np.linspace(-0.5, 0.5, max(int(length * 1.6), 6))
        a = math.radians(way) + bend * t + 0.5 * (vn(t * length, 0 * t + 9.1 * len(out), 3.0, 270) - 0.5)
        step = length / (len(t) - 1)
        p = np.cumsum(np.stack([np.cos(a), np.sin(a)], -1) * step, 0)
        p = p - p[len(p) // 2] + (u, v)
        n = np.array([-math.sin(math.radians(way)), math.cos(math.radians(way))])
        side = 1 if n @ (u, v) > 0 else -1
        out.append((p, colour, bright, wide, near, side * n, (d(.25, .5), d(.5, .8)), len(out)))

    for cu, cv, a, b, turn, near, gone in LOOPS:
        t = math.radians(turn)
        around = math.pi * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b)))
        go = 0.0
        start = d(0, 2 * math.pi)
        while go < around:
            length = d(5, 12)
            th = start + 2 * math.pi * (go + length / 2) / around
            go += length * d(.50, .85)                        # neighbours overlap end to end
            x, y = a * math.cos(th) + d(-1.3, 1.3), b * math.sin(th) + d(-1.3, 1.3)
            u, v = cu + x * math.cos(t) - y * math.sin(t), cv + x * math.sin(t) + y * math.cos(t)
            way = math.degrees(math.atan2(b * math.cos(th), -a * math.sin(th))) + turn + d(-24, 24)
            c, br, w, skip = hue(u, v, not near), 3.0 + 4.6 * d() ** 1.5, d(.34, .62), d()
            br = br + 0.9 - 0.075 * math.hypot(u, v)            # brighter towards the middle
            bent = length / math.sqrt(a * b) * d(.4, 1.7)
            if skip < gone + 1.1 * float(bay(np.array(u), np.array(v))) or math.hypot(u - STAR[0], v - STAR[1]) < 3.5:
                continue
            lay(u, v, way, length, bent, c, br if near else br - 1.8, w if near else 1.15 * w, near)
    for u, v, way, length, c in LOOSE:
        lay(u, v, way, length, d(-.7, .7), c, d(2.7, 4.2), d(.55, .9), 1)
    return [(p + NUDGE.get(f[-1], (0, 0)), RECOLOUR.get(f[-1], h), *f) for p, h, *f in out if f[-1] not in LEFT_OUT]


class Cloud:
    """Places in one version's picture: u runs along the cloud to the north-west (up and left), v across it to the south-west (up and right), in the art's pixels."""

    def __init__(self, art):
        P = PLAN[art]
        t = math.radians(P['slant'])
        self.P, self.k = P, P['scale']
        self.cu, self.cv = (-math.cos(t), -math.sin(t)), (math.sin(t), -math.cos(t))
        o = (np.arange(N * FINE) + 0.5) / FINE
        self.px, self.py = np.meshgrid(o, o)
        x, y = (self.px - P['at'][0]) / self.k, (self.py - P['at'][1]) / self.k
        self.u, self.v = x * self.cu[0] + y * self.cu[1], x * self.cv[0] + y * self.cv[1]

    def panel(self, u, v):
        return self.P['at'][0] + self.k * (u * self.cu[0] + v * self.cv[0]), self.P['at'][1] + self.k * (u * self.cu[1] + v * self.cv[1])


def sheet(c, near):
    """The filaments of one side as two layers, haze and thread: for each, the share of every colour in a pixel, its brightness and its cover."""
    size = N * FINE
    shape = (2, len(HUES), size, size)
    much, light, clear = np.zeros(shape), np.zeros(shape), np.ones((2, size, size))
    grain = vn(c.u, c.v, 2.2, 280)
    for p, hue, bright, wide, side_near, out, knots, own in FILAMENTS:
        if side_near != near:
            continue
        x, y = c.panel(p[:, 0], p[:, 1])
        i0, i1 = max(int((x.min() - 5) * FINE), 0), min(int((x.max() + 5) * FINE), size)
        j0, j1 = max(int((y.min() - 5) * FINE), 0), min(int((y.max() + 5) * FINE), size)
        if i0 >= i1 or j0 >= j1:
            continue
        box = (slice(j0, j1), slice(i0, i1))
        gx, gy = c.px[box], c.py[box]
        best, along = np.full(gx.shape, 1e9), np.zeros(gx.shape)
        for i in range(len(p) - 1):
            dx, dy = x[i + 1] - x[i], y[i + 1] - y[i]
            t = np.clip(((gx - x[i]) * dx + (gy - y[i]) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
            q = np.hypot(gx - x[i] - t * dx, gy - y[i] - t * dy)
            along = np.where(q < best, (i + t) / (len(p) - 1), along)
            best = np.minimum(best, q)
        ox, oy = out[0] * c.cu[0] + out[1] * c.cv[0], out[0] * c.cu[1] + out[1] * c.cv[1]
        mid = len(p) // 2
        beside = (gx - x[mid]) * ox + (gy - y[mid]) * oy             # which side of the thread
        swell = np.sin(math.pi * np.clip(along, 0, 1)) ** 0.7          # thickest in the middle, fading at both ends
        w = wide * (0.45 + 0.75 * swell)
        uneven = 0.70 + 0.6 * vn(along * 8, 0 * along + 5.3 * own, 1.6, 281)
        st = bright + 2.6 * (uneven - 1.0) * 1.6 + sum(1.9 * bell(along - k, 0.09) for k in knots) - 1.8 * (1 - swell)
        a = bell(best, w) * np.clip(1.15 * swell * uneven, 0, 1)
        h = np.exp(-best / np.where(beside > 0, 1.9, 0.6)) * swell * (0.35 + 0.5 * grain[box])
        for n, (cover, s) in enumerate(((0.62 * h, 0.42 * bright + 1.2 * h), (a, st))):
            much[n, hue][box] += cover
            light[n, hue][box] += cover * s
            clear[n][box] *= 1 - np.clip(cover, 0, 0.97)
    out = []
    for n in range(2):
        m = np.stack([down(q) for q in much[n]])
        s = np.stack([down(q) for q in light[n]]).sum(0) / np.maximum(m.sum(0), 1e-6)
        part = m ** 3 / np.maximum((m ** 3).sum(0), 1e-9)              # the strongest colour takes most of a pixel: rose over green stays clean
        many = np.clip(m.sum(0) - 1.0, 0, 1)
        if n:                                                          # thin gas about the threads, in their own colours, folded and torn
            near_by = np.stack([spread(q) for q in m])
            total = near_by.sum(0)
            x, y = c.u + 3.0 * (vn(c.u, c.v, 6, 294) - 0.5), c.v + 3.0 * (vn(c.u, c.v, 6, 295) - 0.5)
            broad, slim = ridge(x, y, 7.5, 290 + near), ridge(x, y, 3.8, 296 + near)
            fold = down(0.6 * broad + 0.4 * slim)
            crest = down(np.clip((broad - 0.84) / 0.16, 0, 1) + 0.9 * thread(c.u, c.v, 6.0, 300 + near, 0.40) + 0.7 * thread(c.u, c.v, 4.0, 304 + near, 0.36))      # the folds' sharp edges, thin threads themselves
            open_ = down(bell(np.hypot((c.u - 4) / 1.25, c.v - 0.5), 9.5))                                 # little of it in front of the light
            thick = np.clip(3.2 * total, 0, 1.25)
            veil = (near_by ** 2.5 / np.maximum((near_by ** 2.5).sum(0), 1e-9), 0.2 + 1.7 * thick * (0.2 + fold) + 3.4 * crest * thick, clean(np.clip(1.9 * thick * (fold - 0.26) + 0.45 * crest * thick, 0, 0.76) * (1 - near * 0.65 * open_), 0.06))
        out.append((part, s + (1.4 if n else 0.5) * many, clean(1 - down(clear[n]), 0.05)))
    return [veil] + out


def spread(a):
    """A soft blur, about four pixels to each side."""
    w = np.exp(-(np.arange(-7, 8) / 3.8) ** 2)
    w = w / w.sum()
    for axis in (0, 1):
        b = np.pad(a, [(7, 7) if q == axis else (0, 0) for q in (0, 1)])
        a = sum(k * np.take(b, range(i, i + N), axis) for i, k in enumerate(w))
    return a


FILAMENTS = filaments()
_STILL = {}


def still(art):
    """Everything that does not change: the glow, the two sides of the net, the space behind."""
    if art in _STILL:
        return _STILL[art]
    c = Cloud(art)
    u, v = c.u, c.v
    du, dv = u - STAR[0], v - STAR[1]
    # the glow: brightest beside the star to the north-west, gone well before the outer filaments, with holes
    lean = np.hypot(np.where(u > 3, 0.72, 0.95) * (u - 6.0), 1.08 * (v - 1.0)) + 7.0 * (vn(u, v, 8, 230) - 0.5) + 3.5 * (vn(u, v, 3.4, 231) - 0.5)
    fold = ridge(u, v, 9, 232)
    glow = 9.0 * np.exp(-(np.clip(lean, 0, 99) / 12.5) ** 1.5) + 1.7 * (fold - 0.55) + 1.0 * (ridge(u, v, 4.5, 233) - 0.5) + 0.8
    hole = ease((vn(u, v, 6.0, 234) - 0.56) / 0.16) * ease((lean - 4) / 6) * (1 - bell(np.hypot(u - 19, v), 6.0))
    haze = np.clip(1.25 * np.exp(-(np.clip(lean, 0, 99) / 13.5) ** 2.0), 0, 0.96) * (1 - 0.75 * hole)
    glow = glow - 1.6 * hole - 2.0 * bell(np.hypot(du * 1.2 + 0.6, dv + 0.6), 3.6)          # deeper blue about the star, so that it shows
    fine_ = thread(u, v, 7, 235, 0.42) * np.clip(2.4 * vn(u, v, 6, 236) - 0.9, 0, 1) * np.exp(-(np.clip(lean, 0, 99) / 17.0) ** 4)      # hair-thin streaks within the light
    space = colours('gx_space', quant(np.interp(YY, [0, 63], [3.5, 4.7])))
    dn = {k: down(q) for k, q in dict(u=u, v=v, du=du, dv=dv, glow=glow + 1.3 * fine_, haze=np.clip(haze + 0.22 * fine_, 0, 0.97), own=9.0 * vn(u, v, 10, 240), ragged=3.0 * (vn(u, v, 5, 241) - 0.5), patchy=np.clip(0.5 + 1.0 * vn(u, v, 4.2, 242), 0, 1.15)).items()}
    dn['haze'] = clean(dn['haze'], 0.07)
    _STILL[art] = dict(dn, c=c, far=sheet(c, 0), near=sheet(c, 1), space=space)
    return _STILL[art]


def lay(im, layer, gain, lift, cap=9.6, cover=1.0):
    part, step, a = layer
    s = np.clip(step * gain + lift, 0.4, cap)
    over(im, sum(part[h][..., None] * colours(HUES[h], s) for h in range(len(HUES))), a * cover)


WISPS = (2.0, 10.0, 18.0)             # the poses at which an arc of light leaves the star


def wisps(s, p, front, tail):
    """How much light the arcs lay on each pixel at pose p, with a front and a tail so many pixels long."""
    du, dv = s['du'], s['dv']
    r = np.hypot(du / 0.66, dv) + s['ragged']                    # flat, uneven arcs: a smooth round one beside the star is an iris
    way = ease((du / np.maximum(np.hypot(du, dv), 1) + 0.55) / 0.9)            # they go north-west; hardly any the other way
    out = np.zeros(r.shape)
    for t0 in WISPS:
        t = (p - t0) % BEATS
        if t < 13:
            q = r - 2.3 * t
            out += np.where(q > 0, bell(q, front), bell(q, tail)) * np.interp(t, [0, 1.5, 9.5, 13], [0, 1, .95, 0]) * way
    return out * s['patchy']


def scene(art, k=0):
    """One frame as float RGB."""
    P, p, s = PLAN[art], beat(k), still(art)
    light, wide = wisps(s, p, 1.6, 2.8), wisps(s, p, 3.2, 5.5)
    inside = light * ease((s['haze'] - 0.08) / 0.35)            # an arc shows only where there is gas to light
    breath = 0.3 * (np.sin(TURN * p + s['own']) - np.sin(s['own']))
    im = s['space'].copy()
    lay(im, s['far'][0], 1.0, 1.3 * wide, 6.5)
    lay(im, s['far'][1], 0.9, 1.4 * wide, 7.5)
    lay(im, s['far'][2], 0.85, 2.4 * wide, 8.5, 0.8)
    over(im, colours('gx_crab_glow', np.clip(s['glow'] + breath + 4.4 * inside, 0.3, 9.8)), np.clip(s['haze'] * (1 + 0.5 * inside), 0, 0.97))
    lay(im, s['near'][0], 1.0, 2.2 * wide, 7.5, 0.8)
    lay(im, s['near'][1], 1.0, 2.2 * wide, 8.0, 0.8)
    lay(im, s['near'][2], 1.0, 4.4 * wide)
    if not art:                                               # plain space under the date
        im = s['space'] + (im - s['space']) * ease((YY - 24) / 3)[..., None]
    x, y = s['c'].panel(*STAR)
    i, j = int(x), int(y)
    swell = 0.5 - 0.5 * math.cos(4 * TURN * p)
    im[j, i] = colours('gx_star', np.array(8.6 + 1.4 * swell))
    im[j + 1, i] = im[j + 1, i] * (0.8 - 0.55 * swell) + colours('gx_star', np.array(8.6)) * (0.2 + 0.55 * swell)
    for i, j, v, side in P['stars']:
        im[j, i] = colours('gx_star', np.array(v))
        if side:
            im[(j, i + 1) if side == 'h' else (j + 1, i)] = colours('gx_star', np.array(v - 3.0))
    im = np.clip(im, 0, 255).round()
    if not art:                       # nothing changes beside the clock: there the face keeps its first frame
        if k == 0:
            _STILL['face0'] = im.copy()
        elif 'face0' not in _STILL:
            scene(False, 0)
        calm = (XX >= 10) & (XX <= 54) & (YY <= 27)
        im[calm] = _STILL['face0'][calm]
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([scene(art, k) for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'threads')


KEYS = [0, 7, 12, 18, 24, 31, 38, 45]


def moments():
    """Eight moments of each version at 8x, and at 1x and 2x together, and every frame at 2x."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))
        sheet = Image.new('RGB', (8 * 132, 6 * 132), (36, 36, 36))
        for k, im in enumerate(fr):
            sheet.paste(Image.fromarray(im.astype('uint8')).resize((128, 128), Image.NEAREST), (k % 8 * 132, k // 8 * 132))
        sheet.save(os.path.join(folder, f'sheet2x-{version}.png'))


def check_pairs():
    """The clock's pair at 4.55:1 or more on every step its SAFE_LIGHT table allows."""
    for name, v in SAFE_LIGHT.items():
        low = min(pk.contrast(rgb(t), rgb(pk.shade(name, i / 10))) for t in TEXT_LIGHT for i in range(round(v * 10) + 1))
        assert low >= 4.55, (name, low)


if __name__ == '__main__':
    check_pairs()
    space = [(y, pk.shade('gx_space', float(np.interp(y, [0, 63], [3.5, 4.7])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], space[-1][1]]},
                                 keep=[pk.shade('gx_space', i / 4) for i in range(14, 20)])
    moments()
    pk.finish(problems, code)
