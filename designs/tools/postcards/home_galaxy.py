"""Home: the Milky Way as it might look from outside, a barred spiral with a long golden bar, blue arms and one small warm point where our Sun is. The last of the Galaxies and Nebulae series.

No one has seen this view. We live inside the disc, and nothing we have sent out has come near to leaving it: this is a drawing made from measurements, not from any picture.

The picture: a long uneven bar of old gold stars lies aslant through the disc, a dark lane along the leading edge of each half. Its frayed ends run into two strong arms, unlike in length and brightness; two weaker arms run between them, broken into patches. Short feathers of stars, a few blue-white clusters and rose clouds of glowing hydrogen are strung along them, and thin dust lies on their inner sides. On a short spur between two arms, a bit over half way out, four warm white pixels in a calmer patch are the Sun's place.

The story, one a loop: stillness, while the Sun's place swells and sinks slowly; then a soft light comes in from the outer ends of the arms and runs inward along them; the Sun's place answers with a fuller glow as it goes by; the light reaches the bar, and the whole bar warms and settles. The galaxy does not turn.

Facts, from written sources: the bar is long and thin, about five kiloparsecs to each side, and its near end lies some 28 to 30 degrees ahead of the Sun in the sense of the disc's turning. The Sun is 8.15 kiloparsecs from the centre, on the Local arm, a short arm between the Sagittarius and the Perseus arms. From the galaxy's north, as here, the disc turns clockwise and the arms trail, so outward they wind anticlockwise. The Scutum-Centaurus arm leaves the near end of the bar and the Perseus arm the far end; both are taken as the main ones, with Sagittarius and Norma weaker. Perseus is poor in young stars over a length inside the Sun's bearing, and is faint there. Bent: the arms are opened wider than the measured 9 to 14 degrees, and moved by up to about a kiloparsec, so that they stay apart on the panel; the inner parts of Sagittarius and Norma are left out; whether there are two main arms or four is not settled; gaps, colours and rose clouds are far stronger than real ones; the Sun could not be seen from here at all, and no light runs along an arm like this.

The gx_ ramps, the text pairs, SAFE and SAFE_LIGHT, and beat, vn, ease, colours, quant, over, bell, clean and down come from Andromeda (andromeda_galaxy.py), smooth_arm, blend and the way of working along an arm from The Whirlpool (whirlpool_galaxy.py). New here: Disc (a tilted plane with the arms' own coordinates), place, bar_place, bar, crest, lift_at, warmth, sun_light, marker and galaxy.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'home-galaxy'
FRAMES, SPEED = 48, 200
META = {"title": "Home", "category": "nature",
        "description": "The Milky Way imagined from outside: a barred spiral with a golden bar and blue arms. Light drifts in along the arms, and one small warm point, our Sun's place, glows as it passes. #galaxy #space #pixelart"}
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


# ---- the galaxy in its own plane, in kiloparsecs

FINE = 3                              # each pixel is the mean of FINE x FINE samples
TILT = math.radians(38)               # how far the disc is tipped from face on

# A bearing is the angle at the galaxy's centre from the Sun's direction, seen from the galaxy's north, counted anticlockwise in degrees: the galaxy turns clockwise from there, and its arms trail, so a bearing grows outward along every arm.
# Each arm by hand: name, how strong it is, its half width, and (bearing, distance from the centre) from the inside out.
ARMS = (
    ('norma', 0.36, 0.75, ((30, 5.4), (90, 7.3), (150, 9.4), (200, 10.9), (250, 12.3), (310, 14.0))),
    ('sagittarius', 0.52, 0.66, ((-74, 6.2), (-24, 6.5), (0, 6.9), (33, 9.2), (90, 12.6), (130, 15.0))),
    ('perseus', 0.92, 1.0, ((-211, 4.4), (-190, 5.6), (-150, 7.4), (-100, 8.9), (-50, 10.1), (0, 11.5), (50, 13.4), (90, 15.2))),
    ('scutum', 1.0, 1.0, ((-31, 4.4), (-10, 5.4), (33, 7.4), (90, 10.4), (150, 13.8), (180, 15.4))),
    ('local', 0.80, 1.05, ((-30, 7.9), (-9, 8.3), (0, 8.7), (30, 10.6))),
)
# lengths where an arm is thin and faint: (arm, bearing, how wide in degrees, how much is lost)
FAINT = (('perseus', -88, 26, 0.72), ('scutum', 78, 15, 0.45), ('scutum', -2, 9, 0.30), ('perseus', 34, 14, 0.40), ('norma', 128, 16, 0.6))
NAMES = tuple(a[0] for a in ARMS)
BAR, HALF = -29.0, 5.0                # the bearing of the bar's near end, and half the bar's length
SUN = (0.0, 8.15)


def smooth_arm(nodes, n=420):
    """The arm as (bearing in radians, distance), n points, its corners rounded."""
    b = np.linspace(nodes[0][0], nodes[-1][0], n)
    r = np.interp(b, [q[0] for q in nodes], np.log([q[1] for q in nodes]))
    w = np.exp(-(np.arange(-40, 41) / 20.0) ** 2)
    pad = np.concatenate([2 * r[0] - r[40:0:-1], r, 2 * r[-1] - r[-2:-42:-1]])
    return np.radians(b), np.exp(np.convolve(pad, w / w.sum(), 'valid'))


PATHS = [smooth_arm(a[3]) for a in ARMS]


def flat(b, r):
    """The place in the plane, x and y (y down, the Sun's direction up), of a bearing in radians and a distance."""
    return -r * np.sin(b), -r * np.cos(b)


def place(name, deg, off=0.0):
    """The place `off` kiloparsecs outside the ridge of an arm at the bearing `deg`."""
    b, r = PATHS[NAMES.index(name)]
    return flat(math.radians(deg), float(np.interp(math.radians(deg), b, r)) + off)


class Disc:
    """The galaxy's disc seen at a tilt, from its north side, never mirrored. (cx, cy): its centre in pixels; slant: how far the long axis' right end stands above level, in degrees; axis: the bearing of that end; scale: pixels to a kiloparsec. For every sample: x, y and r, its place in the disc's own plane; v, how far down the panel side of the long axis it lies (the near side is down); and for each arm: b, the bearing of the nearest point, way, the length along the arm to it, d, the distance from the ridge, positive outside, and the arm's whole length."""

    def __init__(self, cx, cy, slant, axis, scale):
        o = (np.arange(N * FINE) + 0.5) / FINE
        self.px, self.py = np.meshgrid(o, o)
        px, py = (self.px - cx) / scale, (self.py - cy) / scale
        self.cx, self.cy, self.scale, self.s, self.k = cx, cy, scale, math.radians(slant), math.radians(axis)
        u = px * math.cos(self.s) - py * math.sin(self.s)
        self.v = px * math.sin(self.s) + py * math.cos(self.s)
        w = self.v / math.cos(TILT)
        # u runs along the bearing `axis`, w a quarter turn clockwise from it
        (ux, uy), (wx, wy) = flat(self.k, 1.0), flat(self.k - math.pi / 2, 1.0)
        self.x, self.y = u * ux + w * wx, u * uy + w * wy
        self.r = np.hypot(self.x, self.y)
        self.arms = [self.along(a) for a in PATHS]

    def spot(self, x, y):
        """The panel point of a place in the plane."""
        (ux, uy), (wx, wy) = flat(self.k, 1.0), flat(self.k - math.pi / 2, 1.0)
        u, v = x * ux + y * uy, (x * wx + y * wy) * math.cos(TILT)
        c, s = math.cos(self.s), math.sin(self.s)
        return self.cx + self.scale * (u * c + v * s), self.cy + self.scale * (v * c - u * s)

    def along(self, path):
        b, r = path
        ax, ay = flat(b, r)
        run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(ax), np.diff(ay)))])
        best, at = np.full(self.x.shape, 1e9), np.zeros(self.x.shape, int)
        for i in range(0, len(b), 2):
            q = np.hypot(self.x - ax[i], self.y - ay[i])
            near = q < best
            best[near], at[near] = q[near], i
        return b[at], run[at], np.where(self.r > r[at], best, -best), run[-1]


def down(a):
    """Samples to pixels: the mean of each FINE x FINE block."""
    return a.reshape(N, FINE, N, FINE).mean(axis=(1, 3))


def clean(a, low=0.09):
    """Cut the faint tail off an alpha, so that a glow ends on plain space and leaves no blotches there."""
    return np.clip((np.asarray(a) - low) / (1 - low), 0, 1)


def bell(x, w):
    return np.exp(-(x / w) ** 2)


# Pink star clouds: (arm, bearing, distance off the ridge, size in pixels, strength), unevenly strung
PINK = (('scutum', 2, 0.05, 1.0, 0.85), ('scutum', 22, 0.10, 0.8, 0.75), ('scutum', 52, 0.00, 1.3, 1.0), ('scutum', 84, 0.12, 0.9, 0.8), ('scutum', 128, 0.05, 1.2, 0.95), ('scutum', 146, 0.20, 0.7, 0.7),
        ('perseus', -150, 0.05, 1.3, 1.0), ('perseus', -112, 0.15, 0.8, 0.75), ('perseus', -84, 0.00, 1.15, 0.9), ('perseus', -28, 0.10, 1.25, 0.95), ('perseus', 24, 0.0, 0.9, 0.8),
        ('sagittarius', -40, 0.0, 0.7, 0.65), ('sagittarius', 24, 0.0, 0.8, 0.75), ('sagittarius', 58, 0.05, 1.0, 0.85),
        ('norma', 74, 0.0, 0.7, 0.65), ('norma', 205, 0.0, 0.9, 0.75))
# Spurs: short feathers of stars that leave an arm's outer side and lean back: (arm, bearing, length, half width, strength)
SPURS = (('scutum', 40, 1.9, 0.22, 0.7), ('scutum', 75, 2.3, 0.26, 0.85), ('scutum', 118, 2.4, 0.28, 0.8), ('perseus', -160, 1.8, 0.22, 0.7), ('perseus', -100, 2.2, 0.26, 0.85), ('perseus', -62, 1.6, 0.20, 0.6), ('perseus', 14, 2.0, 0.24, 0.7))
# Bright young clusters, single blue-white points: (arm, bearing, distance off the ridge)
KNOTS = (('scutum', 8, 0.1), ('scutum', 66, 0.2), ('scutum', 104, 0.0), ('perseus', -168, 0.2), ('perseus', -8, 0.2), ('sagittarius', 40, 0.1), ('norma', 110, 0.0))

PLAN = {
    True: dict(disc=(27.0, 34.0, 26.0, 26.0, 3.3), sun=(52, 30), space=[(0, 3.5), (63, 4.5)],
               stars=((8, 1, 7.4, 'v'), (57, 58, 7.8, 'h'), (46, 61, 4.4, ''), (62, 50, 4.8, ''))),
    False: dict(disc=(28.0, 52.0, 19.0, 26.0, 2.46), sun=(47, 51), space=[(0, 3.5), (63, 4.5)],
                stars=((4, 9, 7.4, 'v'), (59, 16, 4.8, ''), (6, 19, 4.2, ''), (61, 60, 5.6, ''))),
}


def crest(p):
    """The story's light: the bearing it has come to on the arms round the Sun (it runs inward, so the bearing falls), and how much of it there is, 0..1."""
    return float(np.interp(p, [3, 11, 19], [115, 0, -205])), float(np.interp(p, [0, 3, 5, 18, 21, 32], [0, 0, 1, 1, 0, 0]))


# where the light stands on each arm when it stands at bearing 0 on Perseus, and how fast it runs there
LAG = {'norma': (60, 0.8, 0.6), 'sagittarius': (0, 0.95, 0.8), 'perseus': (0, 1.0, 1.0), 'scutum': (75, 0.62, 1.0), 'local': (0, 0.55, 0.8)}


def lift_at(name, b, p):
    """The lift on an arm at the bearing b (degrees): a soft front, and a longer tail behind it."""
    at, left = crest(p)
    zero, pace, much = LAG[name]
    d = b - (zero + pace * at)
    return left * much * np.where(d < 0, bell(d, 20.0), bell(d, 44.0))


def warmth(p):
    """The bar's glow, after the light has come in."""
    return float(ease(np.interp(p, [15, 21, 24, 31], [0, 1, 1, 0])))


def sun_light(p):
    """The Sun's place: three slow swells a loop, 3.2 seconds each, and a fuller one as the light passes."""
    return 0.42 * (0.5 + 0.5 * math.cos(2 * math.pi * 3 * (p - 11) / 32)) + 0.58 * float(ease(np.interp(p, [6.5, 11, 12, 18], [0, 1, 1, 0])))


def blend(blue, gold, w):
    """From blue to gold through plum: mixed straight, the half-way tones go olive."""
    mid = np.clip(4 * w * (1 - w), 0, 1)[..., None] * 0.26
    w = w[..., None]
    return (blue * (1 - w) + gold * w) * (1 - mid) + mid * colours('gx_rose', 0.6 + 0.012 * (blue.mean(-1) + gold.mean(-1)))


def bar_place(g):
    """Every sample's place along the bar (positive towards the near end) and across it (positive clockwise, the way the bar turns), with the ends bent back into the arms."""
    (ex, ey), (fx, fy) = flat(math.radians(BAR), 1.0), flat(math.radians(BAR - 90), 1.0)
    e, f = g.x * ex + g.y * ey, g.x * fx + g.y * fy
    return e, f + np.sign(e) * np.where(e > 0, 0.10, 0.17) * np.clip(np.abs(e) - 2.6, 0, 3) ** 2


def galaxy(im, g, p):
    """Lay the galaxy over im (fine samples, float RGB) at pose p."""
    x, y, r = g.x, g.y, g.r
    grain = 0.55 * vn(x, y, 1.1, 21) + 0.45 * vn(x, y, 0.62, 22)
    e, f = bar_place(g)
    # the disc's own faint light, so that the gaps are dark but not empty
    haze = ease((12.6 + 4.5 * (vn(x, y, 3.4, 5) - 0.5) - r) / 6.0)
    warm = ease((5.2 + 1.8 * (vn(x, y, 2.2, 14) - 0.5) - np.hypot(0.80 * e, 1.25 * f)) / 3.4)
    tone = blend(colours('gx_arm', 1.3 + 2.0 * vn(x, y, 2.0, 3) * haze), colours('gx_gold', 0.8 + 2.0 * warm), 0.9 * warm)
    over(im, tone, clean(0.72 * haze * (0.50 + 0.75 * vn(x, y, 1.6, 9)), 0.05))
    # short feathers of stars all through the disc, wound the way the arms are
    turn = np.arctan2(-x, -y) - 4.0 * np.log(np.maximum(r, 0.5))
    wisp = np.clip(2.6 * vn(3.4 * np.cos(turn) + 20, 3.4 * np.sin(turn) + 7.7 * np.log(np.maximum(r, 0.5)), 0.62, 88) - 1.25, 0, 1) * ease((r - 3.6) / 1.6) * ease((12.5 - r) / 4.0) * np.clip(2.2 * vn(x, y, 2.6, 91) - 0.45, 0.1, 1)
    over(im, colours('gx_arm', 2.6 + 2.4 * wisp), clean(0.62 * wisp * (0.4 + 0.9 * grain), 0.06))
    for name, deg, long, half, strong in SPURS:
        (qx, qy), (ex, ey) = place(name, deg, 0.25), place(name, deg)
        lean = math.atan2(qy - ey, qx - ex) - 0.95                  # out from the arm and back along it
        dx, dy = x - qx, y - qy
        t = (dx * math.cos(lean) + dy * math.sin(lean)) / long
        off = dy * math.cos(lean) - dx * math.sin(lean) + 0.4 * t * t
        a = strong * ease((t + 0.1) / 0.2) * ease((1.05 - t) / 0.8) * bell(off, half * (1.15 - 0.5 * np.clip(t, 0, 1))) * (0.45 + 0.8 * vn(x, y, 0.8, 77))
        over(im, colours('gx_arm', 3.0 + 1.9 * a), clean(0.9 * a, 0.1))
    calm = bell(np.hypot(x - SUN_AT[0], y - SUN_AT[1]), 1.0)
    for i, (name, strong, half, _) in enumerate(ARMS):
        b, way, d, total = g.arms[i]
        deg = np.degrees(b)
        lift = lift_at(name, deg, p)
        s = way / total
        first = 0.02 if name in ('scutum', 'perseus') else 0.10
        ends = ease((way / total + first) / 0.10) * ease((1.0 - s) / (0.34 if name != 'local' else 0.40))
        back = way - 1.1 * np.clip(d, -1.2, 2.2)                 # places on the outer side belong to a point farther back: patches slant
        d = d + 0.42 * (vn(way, 0 * way, 2.0, 71 + i) - 0.5) * ease(way / 4.0)
        patch = np.clip(2.0 * vn(back, 0 * way, 2.3, 31 + i) - 0.45, 0.0, 1.0)
        wide = half * (0.55 + 0.80 * vn(back, 0 * way, 2.7, 51 + i)) * (0.62 + 0.38 * ease(way / 7.0))
        thin = np.ones(r.shape)
        for who, at, span, lost in FAINT:
            if who == name:
                thin = thin * (1 - lost * bell(deg - at, span))
        patch = patch * thin
        body = thin * np.where(d < 0, bell(d, 0.75 * wide), bell(d, wide * (0.50 + 1.15 * grain) * 1.1)) * ends
        inside = ease((5.5 + 1.8 * (vn(x, y, 1.2, 15) - 0.5) - r) / 1.8) * ease((6.5 - way) / 4.0)
        lit = body ** 1.2 * (0.45 + 0.95 * grain)
        if name == 'local':
            lit, lift = lit * (1 - 0.45 * calm), lift * (1 - 0.7 * calm)
        step = 1.8 + lit * (1.9 + 0.9 * strong + (1.4 + 2.2 * strong) * patch) + 4.8 * lift * body * (0.5 + 0.8 * grain)
        gold = 2.6 + 3.8 * lit * strong + 1.4 * lift * body
        tone = blend(colours('gx_arm', step), colours('gx_gold', gold), inside)
        over(im, tone, clean((0.8 + 0.7 * strong) * body * (0.72 + 0.5 * grain) * (1 - (0.75 - 0.6 * strong) * (1 - patch)), 0.12))
        # the dust lane just inside the ridge: dark, sharp and broken; sharper on the near side
        lane = bell(d + 0.62 * wide + 0.12, 0.22 + 0.010 * r)
        gaps = np.clip(2.8 * vn(way, 0 * way + 3, 2.2, 61 + i) - 0.35, 0.15, 1) * np.where(g.v > 0, 1.0, 0.8)
        over(im, colours('gx_dust', 1.2 + 0 * r), (0.55 + 0.4 * strong if name != 'local' else 0.45) * clean(lane * gaps * ends * ease((r - 4.4) / 1.0), 0.12))
    for name, deg, off in KNOTS:
        qx, qy = g.spot(*place(name, deg, off))
        k = np.hypot(g.px - qx, g.py - qy)
        up = float(lift_at(name, np.array(float(deg)), p))
        over(im, colours('gx_arm', np.full(r.shape, 8.0 + 1.4 * up)), np.clip(1.3 - (k / 0.8) ** 2, 0, 1) * 0.85)
    for name, deg, off, size, strong in PINK:
        qx, qy = g.spot(*place(name, deg, off))
        (ax, ay), (bx, by) = g.spot(*place(name, deg - 2, off)), g.spot(*place(name, deg + 2, off))
        a = math.atan2(by - ay, bx - ax)
        up = float(lift_at(name, np.array(float(deg)), p))
        dx, dy = g.px - qx, g.py - qy
        k = np.hypot(dx * math.cos(a) + dy * math.sin(a), 1.4 * (dy * math.cos(a) - dx * math.sin(a)))
        over(im, colours('gx_rose', 4.4 + 2.2 * strong * np.clip(1.3 - k / (2 * size), 0, 1) + 2.4 * up), np.clip(1.4 - (k / (size * (1.2 + 0.5 * up))) ** 2, 0, 1) * 0.9)
    bar(im, g, e, f, grain, warmth(p))


def bar(im, g, e, f, grain, up):
    """The golden bar: a long uneven body, brightest in the middle, frayed at both ends, with a dark lane along the leading edge of each half."""
    q = np.abs(e) / HALF
    side = np.sign(e) * f                                       # positive on the leading edge, which dust keeps sharp; the other side is soft
    ragged = 0.76 + 0.50 * vn(0.7 * e, 0.7 * f, 0.95, 341)
    width = (1.28 - 0.30 * q) * ragged * np.where(side > 0, 0.95, 1.30)
    body = bell(f, width) * ease((np.where(e > 0, 1.22, 1.16) + 0.55 * (vn(0.45 * e, f, 0.55, 343) - 0.5) - q) / 0.46)
    glow = bell(np.hypot(f, 0.42 * e), 2.0)
    over(im, colours('gx_gold', 1.0 + 1.8 * glow + 1.7 * up), clean((0.70 + 0.22 * up) * glow, 0.10))
    core = np.exp(-np.hypot(0.62 * e, 1.05 * f) ** 1.3)
    clump = np.clip(1.7 * vn(e, f, 0.75, 347) - 0.35, 0, 1)                # star clouds and thin dust: the bar is mottled, never smooth
    step = 2.2 + body * (1.9 + 1.6 * grain + 1.3 * clump) + 3.8 * core + 2.3 * up * body
    over(im, colours('gx_gold', step), clean(1.7 * body, 0.10))
    lane = bell(side - 0.86 + 0.13 * np.abs(e), 0.20) * ease((np.abs(e) - 0.5) / 0.7) * ease((4.5 - np.abs(e)) / 1.4)
    over(im, colours('gx_dust', 2.0 + 0.8 * grain), 0.85 * clean(lane * np.clip(2.2 * vn(e, 0 * e, 1.6, 63) + 0.2, 0.72, 1), 0.12))


SUN_AT = flat(math.radians(SUN[0]), SUN[1])


def marker(im, at, p):
    """The Sun's place: four warm white pixels in a square, in a soft uneven glow that swells and sinks."""
    x, y = at
    up = sun_light(p)
    k = np.hypot(XX - x - 0.5, YY - y - 0.5)
    # the glow leans to rose: plain gold over blue goes khaki
    over(im, 0.55 * colours('gx_gold', 6.0 + 2.6 * up + 0 * k) + 0.45 * colours('gx_rose', 6.0 + 2.2 * up + 0 * k), clean((0.26 + 0.56 * up) * bell(k, 1.45 + 1.15 * up), 0.06) * (k > 0.8))
    over(im, colours('gx_gold', 9.1 + 0.9 * up + 0 * k), 0.96 * (k < 0.8))


_STILL, _DISC = {}, {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    if art not in _DISC:
        _DISC[art] = Disc(*P['disc'])
    g = _DISC[art]
    big = np.zeros((N * FINE, N * FINE, 3))
    big[:] = colours('gx_space', quant(np.interp(g.py, [q[0] for q in P['space']], [q[1] for q in P['space']])))
    space = big.copy()
    galaxy(big, g, p)
    if not art:                       # the outermost wisps thin out under the date
        a = ease((g.py - 25.5 - 1.6 * vn(g.px, 0 * g.px, 5.0, 12) + 5.0 * ease((g.px - 55) / 5)) / 3.5)[..., None]
        big = space * (1 - a) + big * a
    im = np.stack([down(big[..., c]) for c in range(3)], axis=-1)
    marker(im, P['sun'], p)
    for x, y, s, side in P['stars']:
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
