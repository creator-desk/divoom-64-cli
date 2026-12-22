"""The Antennae: two spiral galaxies colliding, a small gold core in each, pink and blue star clouds where they meet, and two long faint tails of stars curving away. From the Galaxies and Nebulae series.

The picture: two tilted spiral discs of unlike size, tilt and brightness lie across the panel on a shallow slant and run into each other. The larger, NGC 4038, is seen more nearly face on: two arms wind out from a soft gold core, blue-white on the far side, broken into patches with dust along their inner edges. The smaller, NGC 4039, is steeper and dimmer, its core half behind dust. Where the discs overlap their arms are torn, and a crooked belt of separate star clouds, pink and blue, crosses the shorter way between black shreds of dust. The tails are wide, soft and dimmer than the discs: a violet one goes up and away from the left end, a blue one goes off at the lower right. A few unlike stars stand clear.

The story, one a loop: stillness; then the clouds of the belt light one after another from one end to the other, and a rose glow spreads from them into both galaxies; it holds a moment, dims, and all is still again. Neither galaxy turns or moves, and the tails keep still.

Facts: NGC 4038 is the northern and the larger one; the hearts lie 1.13 arcminutes apart, and their distance and direction are kept. The sky is turned 75 degrees anticlockwise and never mirrored. The belt is the overlap region between the hearts, where most of the youngest star clusters are. The southern tail belongs to NGC 4038, passes behind the pair and is the longer, brighter and bluer one; the northern tail belongs to NGC 4039 and is shorter, dimmer and redder. Each disc's arms wind the way its tail curves. Bent: the tails really leave on the eastern side, the lower one here, and reach many times farther; here they start at the pair's two ends and only their beginnings show. The arms are far more regular than the real ones, the colours stronger and the star clouds far larger; no light runs along the belt like this.

The gx_ ramps, the text pairs, SAFE and SAFE_LIGHT, and beat, vn, ease, colours, quant, over, bell, clean and down come from Andromeda (andromeda_galaxy.py), blend from The Whirlpool (whirlpool_galaxy.py). New here: smooth, place and Sky (paths by hand and each sample's place along them), tail (a tidal tail in patches), spiral, Disc and disc (a tilted spiral with arms by hand in its own plane, torn where told), blob, pair, and front, lit_at and glow for the story.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'antennae-galaxies'
FRAMES, SPEED = 48, 200
META = {"title": "The Antennae", "category": "nature",
        "description": "The Antennae: two galaxies colliding, gold cores close together, pink and blue star clouds lighting one after another where they meet, two long faint tails of stars curving away. #galaxy #space #pixelart"}
# The series' text pairs and ramps, copied from andromeda_galaxy.py. The light pair, for dark space: a clock in warm cream and a date in pale rose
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
})
GX = ('gx_space', 'gx_star', 'gx_gold', 'gx_arm', 'gx_rose', 'gx_teal', 'gx_dust')
# the lowest step of each ramp that may lie behind TEXT, and the highest that may lie behind TEXT_LIGHT, at 4.55:1 or better (None: no step may)
SAFE = {'gx_space': None, 'gx_star': 4.6, 'gx_gold': 4.9, 'gx_arm': 5.2, 'gx_rose': 5.6, 'gx_teal': 4.9, 'gx_dust': 8.9}
SAFE_LIGHT = {'gx_space': 8.3, 'gx_star': 2.5, 'gx_gold': 2.7, 'gx_arm': 3.0, 'gx_rose': 3.3, 'gx_teal': 2.8, 'gx_dust': 6.8}


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds; 32 poses a loop."""
    return k // 3 * 2 + min(k % 3, 1)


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


# ---- the pair on the sky

FINE = 3                              # each pixel is the mean of FINE x FINE samples

# Places are (x, y) in arcminutes from the middle of the pair, north up: x grows to the west, y to the south.
ONE, TWO = (0.06, -0.55), (-0.14, 0.58)        # the hearts of NGC 4038 (the larger, north) and NGC 4039
# Paths by hand, corner by corner; along each: s (0..1), way (arcminutes) and d (arcminutes off the ridge)
PATHS = {
    # the belt where the two meet, crooked, across the shorter way
    'belt': ((-0.63, -0.24), (-0.45, -0.14), (-0.24, -0.14), (-0.1, 0.03), (0.1, -0.0), (0.28, 0.08), (0.45, 0.14), (0.59, 0.26)),
    # the tails: the long southern one comes out from behind; the short northern one leaves the other end
    'south': ((-0.29, 0.65), (-0.43, 1.0), (-0.5, 1.32), (-0.46, 1.68), (-0.27, 1.99), (-0.02, 2.23)),
    'north': ((-0.11, -0.8), (-0.03, -1.08), (0.21, -1.35), (0.51, -1.59), (0.85, -1.83), (1.26, -2.05)),
}


def smooth(nodes, n=260):
    """The path as n points at even steps, its corners rounded."""
    q = np.array(nodes, float)
    far = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    t = np.linspace(0, far[-1], n)
    w = np.exp(-(np.arange(-30, 31) / 14.0) ** 2)
    out = []
    for c in q.T:
        a = np.interp(t, far, c)
        out.append(np.convolve(np.concatenate([2 * a[0] - a[30:0:-1], a, 2 * a[-1] - a[-2:-32:-1]]), w / w.sum(), 'valid'))
    return out


LINES = {k: smooth(v) for k, v in PATHS.items()}


def place(name, at, off=0.0):
    """The sky place `off` arcminutes to the right of the path at `at` (0..1), and the path's heading there."""
    ax, ay = LINES[name]
    i = min(int(at * (len(ax) - 1)), len(ax) - 2)
    a = math.atan2(ay[i + 1] - ay[i], ax[i + 1] - ax[i])
    return ax[i] - off * math.sin(a), ay[i] + off * math.cos(a), a


class Sky:
    """The sky round the pair. (cx, cy): the middle of the pair in pixels; turn: how far the whole sky is turned, in degrees clockwise from north up (it is never mirrored); scale: pixels to an arcminute. For every sample: x, y in arcminutes, and for each path (s, way, d): how far along it the nearest point lies (0..1), that length in arcminutes, and the distance off its ridge."""

    def __init__(self, cx, cy, turn, scale):
        o = (np.arange(N * FINE) + 0.5) / FINE
        px, py = np.meshgrid((o - cx) / scale, (o - cy) / scale)
        self.cx, self.cy, self.scale, self.t = cx, cy, scale, math.radians(turn)
        c, s = math.cos(self.t), math.sin(self.t)
        self.x, self.y = px * c + py * s, py * c - px * s
        self.lines = {k: self.along(*v) for k, v in LINES.items()}

    def along(self, ax, ay):
        run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(ax), np.diff(ay)))])
        best, at = np.full(self.x.shape, 1e9), np.zeros(self.x.shape, int)
        for i in range(0, len(ax), 2):
            q = np.hypot(self.x - ax[i], self.y - ay[i])
            near = q < best
            best[near], at[near] = q[near], i
        j = np.clip(at, 0, len(ax) - 2)
        side = np.diff(ax)[j] * (self.y - ay[at]) - np.diff(ay)[j] * (self.x - ax[at])
        return at / (len(ax) - 1.0), run[at], np.where(side >= 0, best, -best)


def down(a):
    """Samples to pixels: the mean of each FINE x FINE block."""
    return a.reshape(N, FINE, N, FINE).mean(axis=(1, 3))


def clean(a, low=0.09):
    """Cut the faint tail off an alpha, so that a glow ends on plain space and leaves no blotches there."""
    return np.clip((np.asarray(a) - low) / (1 - low), 0, 1)


def bell(x, w):
    return np.exp(-(x / w) ** 2)


# The clouds of the belt, in the order in which they light: (place along it, distance off its ridge, size in arcminutes, pink or blue, strength)
CLOUDS = ((0.04, 0.02, 0.055, 'rose', 0.8), (0.16, -0.05, 0.075, 'blue', 0.9), (0.27, 0.10, 0.060, 'rose', 0.9), (0.36, -0.08, 0.085, 'rose', 1.0), (0.48, 0.07, 0.080, 'blue', 0.9),
          (0.57, -0.13, 0.050, 'blue', 0.8), (0.66, 0.05, 0.090, 'rose', 1.0), (0.81, -0.07, 0.070, 'blue', 0.9), (0.95, 0.05, 0.060, 'rose', 0.8))

PLAN = {
    True: dict(sky=(32.6, 31.2, -75.0, 20.0), space=[(0, 3.5), (63, 4.5)],
               stars=((40, 5, 7.6, 'v'), (57, 11, 4.6, ''), (9, 54, 7.0, 'h'), (24, 60, 4.4, ''), (17, 3, 4.2, ''))),
    False: dict(sky=(31.3, 44.4, -75.0, 18.0), space=[(0, 3.5), (63, 4.5)],
                stars=((4, 8, 7.4, 'v'), (59, 18, 4.8, ''), (6, 60, 4.4, ''))),
}


def front(p):
    """The story: how far along the belt the lighting has run, and how much of the light is left. Quiet, along the belt over poses 3 to 17, a hold, then a slow fade."""
    return float(np.interp(p, [3, 17], [-0.12, 1.1])), float(1 - ease(np.interp(p, [21, 30], [0, 1])))


def lit_at(s, p):
    """How far the cloud at the place s is alight, 0..1."""
    at, left = front(p)
    return float(left * ease((at - s) / 0.20 + 0.4)) if p > 3 else 0.0


def glow(p):
    """The rose glow that the belt spreads into both galaxies: it follows the clouds and goes with them."""
    return float(ease(np.interp(p, [6, 19], [0, 1])) * (1 - ease(np.interp(p, [21, 31], [0, 1]))))


def blend(blue, gold, w):
    """From blue to gold through plum: mixed straight, the half-way tones go olive."""
    mid = np.clip(4 * w * (1 - w), 0, 1)[..., None] * 0.26
    w = w[..., None]
    return (blue * (1 - w) + gold * w) * (1 - mid) + mid * colours('gx_rose', 0.6 + 0.012 * (blue.mean(-1) + gold.mean(-1)))


def tail(im, g, name, strong, half, warm, fade, seed):
    """A tidal tail: a faint wide skirt with patches of stars strung along it, brightest where it leaves, wider, dimmer and more broken with distance."""
    s, way, d = g.lines[name]
    d = d + 0.22 * (vn(way, 0 * way, 0.9, seed) - 0.5) * ease(s / 0.2)
    wide = half * (0.85 + 0.55 * s)
    ends, left = ease(s / 0.04) * ease((1.02 - s) / 0.20), 1 - 0.55 * s
    fine = 0.6 * vn(way - 1.1 * d, 1.5 * d, 0.30, seed + 2) + 0.4 * vn(way - 0.8 * d, 1.6 * d, 0.16, seed + 3)
    gaps = 0.40 + 0.60 * ease((vn(way, 0.7 * d, 0.55, seed + 4) - 0.14 - 0.26 * s) / 0.26 + 0.6 * (1 - s))
    a = bell(d, wide * (0.65 + 0.75 * fine)) * ends * gaps
    bright = ease((fine - 0.36 - 0.04 * s) / 0.34) * bell(d, 0.72 * wide)
    step = 2.5 + left * strong * (0.48 + 0.50 * bright)
    tone = colours('gx_arm', step) * (1 - warm) + warm * colours('gx_rose', step - 0.4)
    over(im, tone, clean(fade * a * (0.50 + 0.75 * bright) * (0.45 + 0.55 * left), 0.07))


# The discs. at: the heart; axis: the long axis' direction on the sky in degrees; tilt from face on; size in arcminutes; gold: the brightest step of the heart; arms: by hand, (bearing in the disc's plane in degrees, distance from the heart as a part of the size), pink clouds: (arm, place along it, distance off the ridge, size in arcminutes)
DISCS = {
    'one': dict(at=ONE, axis=57.0, tilt=35.0, size=0.98, gold=8.6, seed=711,
                arms=(((20, 0.10), (-70, 0.24), (-160, 0.43), (-250, 0.66), (-325, 0.88), (-370, 1.05)),
                      ((200, 0.10), (110, 0.24), (20, 0.42), (-70, 0.64), (-150, 0.84), (-215, 1.04))),
                pink=((0, 0.36, 0.02, 0.055), (0, 0.55, 0.03, 0.045), (0, 0.71, 0.0, 0.06), (1, 0.60, 0.02, 0.05), (1, 0.83, 0.02, 0.055))),
    'two': dict(at=TWO, axis=127.0, tilt=54.0, size=1.00, gold=7.2, seed=621,
                arms=(((170, 0.10), (260, 0.28), (345, 0.52), (420, 0.80), (470, 1.05)),
                      ((-10, 0.10), (80, 0.28), (165, 0.50), (240, 0.76), (300, 1.02))),
                pink=((0, 0.52, 0.02, 0.05), (0, 0.74, 0.02, 0.04), (1, 0.80, 0.0, 0.05))),
}


def spiral(nodes, n=360):
    """An arm by hand as n points in the disc's plane, evenly spaced in bearing, its corners rounded."""
    b = np.linspace(nodes[0][0], nodes[-1][0], n)
    up = nodes[-1][0] > nodes[0][0]
    at = [q[0] for q in nodes] if up else [-q[0] for q in nodes]
    r = np.interp(b if up else -b, at, np.log([q[1] for q in nodes]))
    w = np.exp(-(np.arange(-40, 41) / 20.0) ** 2)
    r = np.exp(np.convolve(np.concatenate([2 * r[0] - r[40:0:-1], r, 2 * r[-1] - r[-2:-42:-1]]), w / w.sum(), 'valid'))
    return r * np.cos(np.radians(b)), r * np.sin(np.radians(b)), r


class Disc:
    """A tilted spiral disc. For every sample: u, w, r, the place in the disc's own plane (1 is its size), so that arms and patches foreshorten by themselves; for each arm: s (0..1), way and d (positive on its outer side) in the same measure."""

    def __init__(self, g, at, axis, tilt, size, arms, seed, **rest):
        a = math.radians(axis)
        self.at, self.a, self.size, self.flat = at, a, size, math.cos(math.radians(tilt))
        x, y = g.x - at[0] + 0.10 * (vn(g.x, g.y, 0.50, seed) - 0.5), g.y - at[1] + 0.10 * (vn(g.x, g.y, 0.50, seed + 1) - 0.5)
        self.u, self.w = (x * math.cos(a) + y * math.sin(a)) / size, (y * math.cos(a) - x * math.sin(a)) / size / self.flat
        self.r = np.hypot(self.u, self.w)
        self.paths, self.arms = [spiral(q) for q in arms], []
        for ax, ay, ar in self.paths:
            run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(ax), np.diff(ay)))])
            best, i = np.full(x.shape, 1e9), np.zeros(x.shape, int)
            for j in range(0, len(ax), 2):
                q = np.hypot(self.u - ax[j], self.w - ay[j])
                near = q < best
                best[near], i[near] = q[near], j
            self.arms.append((i / (len(ax) - 1.0), run[i], np.where(self.r > ar[i], best, -best)))

    def spot(self, arm, s, off):
        """The sky place `off` outside the ridge of an arm at s."""
        ax, ay, ar = self.paths[arm]
        i = int(s * (len(ax) - 1))
        u, w = ax[i] * (1 + off / ar[i]), ay[i] * (1 + off / ar[i]) * self.flat
        return self.at[0] + self.size * (u * math.cos(self.a) - w * math.sin(self.a)), self.at[1] + self.size * (u * math.sin(self.a) + w * math.cos(self.a))


def disc(im, g, D, torn, gold, seed, pink, **rest):
    """Lay a disc over im: a faint broken ground, arms that go from gold to blue, dust inside each ridge, a soft heart. torn: where the other galaxy pulls it apart, 0..1."""
    u, w, r = D.u, D.w, D.r
    cloud = 0.55 * vn(u, w, 0.24, seed + 2) + 0.45 * vn(u, w, 0.12, seed + 3)
    end = 0.98 + 0.40 * (vn(u, w, 0.45, seed + 4) - 0.5)
    ground = ease((end - r) / 0.45)
    warm = ease((0.36 + 0.22 * (cloud - 0.5) - r) / 0.40)
    tone = blend(colours('gx_arm', 1.7 + 1.9 * cloud * ground), colours('gx_gold', 1.2 + 2.6 * warm), warm)
    over(im, tone, clean(0.86 * ground * (0.55 + 0.6 * cloud), 0.08))
    for i, (s, way, d) in enumerate(D.arms):
        d = d + 0.07 * (vn(way, 0 * way, 0.34, seed + 30 + i) - 0.5) * ease(s / 0.3) + 0.22 * torn * (vn(u, w, 0.22, seed + 40) - 0.5)
        ends = ease(s / 0.08) * ease((1.0 - s) / 0.20)
        back = way - 1.1 * np.clip(d, -0.15, 0.3)
        patch = np.clip(2.5 * vn(back, 0.6 * d, 0.27, seed + 31 + i) - 0.60, 0.10, 1.0)
        wide = (0.080 + 0.085 * s) * (0.72 + 0.6 * vn(back, 0 * way, 0.33, seed + 51 + i))
        body = np.where(d < 0, bell(d, 0.75 * wide), bell(d, wide * (0.35 + 1.55 * cloud))) * ends
        body = body * (1 - 0.75 * torn * ease((vn(u, w, 0.17, seed + 41) - 0.38) / 0.2))
        inside = ease((0.50 - r) / 0.28)
        lit = body ** 1.2 * (0.40 + 0.95 * cloud)
        step = 2.0 + lit * (2.6 + 4.0 * patch) * (1 - 0.25 * ease((s - 0.75) / 0.2))
        tone = blend(colours('gx_arm', step), colours('gx_gold', 2.0 + 3.6 * lit), inside)
        over(im, tone, clean(1.5 * body * (0.35 + 0.65 * patch) * (0.7 + 0.5 * cloud), 0.10))
        lane = bell(d + 0.66 * wide + 0.026, 0.040 + 0.012 * s)
        gaps = np.clip(2.8 * vn(way, 0 * way + 3, 0.24, seed + 61 + i) - 0.45, 0.05, 1)
        over(im, colours('gx_dust', 1.0 + 2.0 * bell(r, 0.4)), 0.92 * clean(lane * gaps * ends * ease((r - 0.17) / 0.14) * ground, 0.12))
    k = np.hypot(u, w * (0.55 + 0.45 * D.flat))
    core = np.exp(-(k / 0.115) ** 1.0)
    over(im, colours('gx_gold', 2.6 + (gold - 2.6) * core), clean(1.45 * core, 0.10))
    for i, s, off, size in pink:
        qx, qy = D.spot(i, s, off)
        blob(im, g, qx, qy, D.a, size, 'rose', 0.7, 0.0)


# Dust in front of the light where the two meet; the last one runs over the smaller heart
DUST = (smooth(((-0.5, -0.33), (-0.22, -0.25), (-0.0, -0.21), (0.23, -0.11), (0.48, -0.13))),
        smooth(((-0.56, 0.05), (-0.33, 0.14), (-0.06, 0.17), (0.16, 0.22), (0.36, 0.37))),
        smooth(((-0.38, 0.31), (-0.19, 0.46), (-0.04, 0.63), (-0.05, 0.79))))
DUST_LOOK = ((0.065, 1.0, 101), (0.060, 1.0, 111), (0.055, 0.9, 121))



def pair(im, g, p):
    """Lay the two galaxies and their tails over im (fine samples, float RGB) at pose p."""
    x, y = g.x, g.y
    rose = glow(p)
    s, way, d = g.lines['belt']
    torn = np.exp(-(np.abs(d) / 0.27) ** 2)
    tail(im, g, 'south', 2.4, 0.27, 0.0, 1.05, 271)
    tail(im, g, 'north', 3.2, 0.22, 0.30, 1.45, 231)
    for name in ('one', 'two'):
        disc(im, g, g.discs[name], torn, **{k: v for k, v in DISCS[name].items() if k in ('gold', 'seed', 'pink')})
    # the belt's own light, under its clouds
    grain = 0.5 * vn(x, y, 0.20, 71) + 0.5 * vn(x, y, 0.11, 72)
    ends = ease(s / 0.10) * ease((1 - s) / 0.12)
    a = bell(d, 0.06 + 0.12 * grain) * ends
    mix = ease((vn(way, d, 0.24, 73) - 0.3) / 0.4)[..., None]
    base = colours('gx_arm', 2.6 + 3.0 * a * grain + 0.3 * rose) * (1 - mix) + colours('gx_rose', 1.7 + 2.4 * a * grain + 0.4 * rose) * mix
    over(im, base, clean(1.15 * a * (0.35 + 0.9 * grain), 0.10))
    # the glow it spreads into both
    if rose:
        wash = np.exp(-(np.abs(d) / 0.46) ** 1.5) * ease((1.3 - np.abs(s - 0.5) * 2) / 0.6) * (0.45 + 0.85 * vn(x, y, 0.3, 81))
        lum = im @ np.array([0.299, 0.587, 0.114])
        over(im, colours('gx_rose', np.clip(2.2 + lum / 30.0, 0, 8)), 0.80 * rose * clean(wash, 0.10) * ease((lum - 34) / 40))
    for line, (half, depth, seed) in zip(g.dust, DUST_LOOK):
        s, way, d = line
        d = d + 0.12 * (vn(way, 0 * way, 0.20, seed) - 0.5)
        gaps = np.clip(3.0 * vn(way, 0 * way + 3, 0.22, seed + 1) - 0.45, 0.0, 1)
        lane = bell(d, half * (0.6 + 0.9 * vn(x, y, 0.15, seed + 2))) * gaps * ease(s / 0.1) * ease((1 - s) / 0.1)
        over(im, colours('gx_dust', 1.4 + 1.6 * vn(x, y, 0.2, seed + 3)), 0.96 * clean(1.25 * depth * lane, 0.12))
    for at, off, size, kind, strong in CLOUDS:
        qx, qy, turn = place('belt', at, off)
        blob(im, g, qx, qy, turn, size, kind, strong, lit_at(at, p))


def blob(im, g, qx, qy, turn, size, kind, strong, up):
    """A star cloud: an uneven oval that grows a little and pales as it lights."""
    dx, dy = g.x - qx, g.y - qy
    k = np.hypot(dx * math.cos(turn) + dy * math.sin(turn), 1.3 * (dy * math.cos(turn) - dx * math.sin(turn))) / (size * (1.0 + 0.12 * up))
    k = k + 0.5 * (vn(g.x, g.y, 0.10, 91) - 0.5)
    ramp, base, more = ('gx_rose', 4.2, 3.3) if kind == 'rose' else ('gx_arm', 5.4, 3.6)
    over(im, colours(ramp, base + 1.4 * strong * np.clip(1.2 - k, 0, 1) + more * up), np.clip(1.5 - k ** 2, 0, 1) * (0.86 + 0.14 * up))


_STILL, _SKY = {}, {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    if art not in _SKY:
        _SKY[art] = g = Sky(*P['sky'])
        g.dust = [g.along(*q) for q in DUST]
        g.discs = {q: Disc(g, **DISCS[q]) for q in ('one', 'two')}
    g = _SKY[art]
    fy = np.arange(N * FINE)[:, None] / FINE + 0 * g.x
    big = np.zeros((N * FINE, N * FINE, 3))
    big[:] = colours('gx_space', quant(np.interp(fy, [q[0] for q in P['space']], [q[1] for q in P['space']])))
    pair(big, g, p)
    im = np.stack([down(big[..., c]) for c in range(3)], axis=-1)
    for i, (x, y, s, side) in enumerate(P['stars']):
        im[y, x] = colours('gx_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('gx_star', np.array(s - 3.0))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'galaxy')


KEYS = [0, 9, 15, 21, 27, 33, 39, 45]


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
    """Each pair at 4.55:1 or more on every step its SAFE table allows, and every gx_ ramp in both tables."""
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('gx_')}
    for pair, table, lit in ((TEXT, SAFE, True), (TEXT_LIGHT, SAFE_LIGHT, False)):
        for name, v in table.items():
            if v is None:
                continue
            steps = range(round(v * 10), 101) if lit else range(round(v * 10) + 1)
            low = min(pk.contrast(rgb(t), rgb(pk.shade(name, i / 10))) for t in pair for i in steps)
            assert low >= 4.55, (pair, name, low)


if __name__ == '__main__':
    check_pairs()
    stops = PLAN[False]['space']
    space = [(y, pk.shade('gx_space', float(np.interp(y, [q[0] for q in stops], [q[1] for q in stops])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], space[-1][1]]},
                                 keep=[pk.shade('gx_space', i / 4) for i in range(14, 20)] + [pk.shade('gx_arm', i / 2) for i in range(8, 21)])
    moments()
    pk.finish(problems, code)
