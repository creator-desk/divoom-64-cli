"""The Ring Nebula: a knotted oval ring of glowing gas thrown off by an old star, blue-green inside, then green-gold, amber and deep red, with the star itself one white point in the middle. Part of the Galaxies and Nebulae series.

The picture: we look down the open end of a thick barrel of gas. Its two long sides are bright, one tight, the other wide and torn into threads; its two ends are thinner and dimmer, and there the blue-green of the inside leans out into the gold. The inside is full: long veils of blue-green and blue lie along the ring's axis. Dark knots cut the barrel along lines that point at the star. Outside, a faint rose halo of loops and torn sheets runs off the panel. Every shape here is there to keep an oval with a star in it from being an eye: no even band, no plain disc, no glow round the star.

The story, one a loop: a slow brightening starts in the veils to one side of the star, spreads through the inside, passes into the barrel's near side and then along to the far one, goes out into the halo and dies away. The star never changes.

Facts: the ring's half axes are 44 and 30 arcseconds, its north-east end a little narrower; it is brightest across its short axis. Oxygen glows blue-green inside, nitrogen and hydrogen red at the rim; the dark knots gather towards the ring's outer edge and point at the star; fainter streaks lie on both sides of the star along the long axis; the inner halo is a tangle of loops out to a little over an arcminute. The star is a very hot white dwarf. The sky is turned about 98 degrees clockwise from north up in the art and never mirrored. Bent: the colours are stronger than the eye sees, the yellow between green and red is a blend and no single gas, the knots are drawn far larger than they are, the star brighter, and the real gas does not change in ten seconds.

Helpers of its own: gas (blue, blue-green, green-gold, amber, red and rose in one scale), Sky (places in arcseconds along and across the ring), BARREL (the ring by bearing), KNOTS, LOOPS.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ring-nebula'
FRAMES, SPEED = 48, 200
META = {"title": "The Ring Nebula", "category": "nature",
        "description": "The Ring Nebula: a knotted oval ring of gas thrown off by an old star, blue-green inside, then gold, amber and red, with one tiny white star in the middle, as a slow glow passes through it. #nebula #space #pixelart"}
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
    # this nebula's own, from the inside of the ring outward. Where blue-green turns to gold: ink blue (0-1), slate blue (2-3), sea green (4-5), spring green gold (6-7), pale gold (8-9)
    'gx_ring_mid': pk.make_ramp(['#161640', '#28406E', '#489080', '#A6CC70', '#F2EA94', '#FFFCE0']),
    # amber: plum (0-1), mauve red (2-3), burnt orange (4-5), amber (6-7), yellow gold (8-9)
    'gx_ring_gold': pk.make_ramp(['#201444', '#5C2C54', '#BC5E3C', '#F0A038', '#FFDA74', '#FFF8DA']),
    # deep red: wine (0-2), crimson (3-4), red (5-6), coral (7-8)
    'gx_ring_red': pk.make_ramp(['#22103E', '#5E1844', '#A82848', '#E0504A', '#FF9A76', '#FFE4CC']),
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


HUES = ('gx_arm', 'gx_teal', 'gx_ring_mid', 'gx_ring_gold', 'gx_ring_red', 'gx_rose')


def gas(step, hue):
    """The colour of glowing gas: step 0..10 is how bright it is; hue runs -1 blue, 0 blue-green, 1 green-gold, 2 amber, 3 red, 4 rose."""
    h = np.clip(hue + 1, 0, 4.9999)
    i, out = np.floor(h).astype(int), np.zeros(h.shape + (3,))
    f = (h - i)[..., None]
    for n in range(5):
        out += np.where((i == n)[..., None], colours(HUES[n], step) * (1 - f) + colours(HUES[n + 1], step) * f, 0)
    return out


LONG, SHORT = 44.0, 30.0              # the ring's half axes on the sky, in arcseconds
PLAN = {
    True: dict(at=(31.5, 32.5), slant=52, scale=25 / 44, stars=((6, 9, 7.4, 'v'), (10, 57, 5.0, ''), (57, 53, 6.4, 'h'), (47, 60, 3.8, ''))),
    False: dict(at=(31.5, 48.5), slant=41, scale=23.5 / 44, stars=((4, 12, 7.4, 'v'), (60, 17, 5.4, ''), (57, 4, 3.8, ''), (5, 36, 4.4, ''))),
}
# The barrel by bearing (degrees round the ring from its pointed end): where its inner wall starts and its outer edge lies, as shares of the ring's edge, and how bright it is. The two long sides are bright, the two ends open.
BARREL = ((0, .72, 1.03, .5), (28, .72, 1.05, 1.3), (55, .69, 1.10, 2.4), (90, .66, 1.24, 2.6), (118, .64, 1.26, 2.4), (146, .70, 1.16, 1.8), (164, .80, 1.10, .7), (180, .84, 1.10, .2), (198, .85, 1.10, .5), (216, .83, 1.08, 1.6), (238, .80, 1.07, 3.2), (268, .82, 1.10, 4.0), (300, .79, 1.10, 3.2), (332, .76, 1.06, 1.5))
# Dark knots in the barrel: (bearing, distance as a share of the ring's edge, length and width in arcseconds, how deep)
KNOTS = ((47, .92, 12, 2.8, 2.6), (69, 1.02, 9, 2.8, 1.4), (91, .98, 12, 3.4, 2.0), (128, .98, 9, 3.6, 2.0), (222, .94, 10, 3.0, 2.0), (258, 1.0, 11, 2.4, 2.4), (286, .80, 7, 2.6, 1.0), (312, 1.0, 10, 3.2, 2.6))
# Loops of the halo: (u, v of the middle in arcseconds, half length outward, half width, brightness)
LOOPS = ((22, 40, 24, 20, 1.0), (-22, 42, 20, 24, .8), (-50, 22, 22, 18, .6), (-26, -40, 21, 22, 1.0), (16, -42, 18, 17, .25), (54, 20, 18, 16, .5))
# Where the slow light starts, in arcseconds from the star, and the way it mostly goes
SOURCE, TOWARD = (-17.0, -5.0), (0.35, 0.94)


class Sky:
    """Each sample's place: x and y in art pixels from the star; u along the ring's long axis, v across it, in arcseconds; rho, the share of the way to the ring's edge; phi, the bearing round it."""

    def __init__(self, art):
        P = PLAN[art]
        cx, cy = P['at']
        k = P['scale']
        o = (np.arange(N * FINE) + 0.5) / FINE
        px, py = np.meshgrid(o - cx - 0.5, o - cy - 0.5)
        t = math.radians(P['slant'])
        self.u, self.v = (px * math.cos(t) - py * math.sin(t)) / k, (-px * math.sin(t) - py * math.cos(t)) / k
        m = 27 / 44
        self.x, self.y = self.u * m, self.v * m     # noise is laid in the ring's own frame, so both versions show the same ring
        self.d = 1 / FINE / k * m
        self.gx = (math.cos(t), -math.sin(t))
        self.gy = (-math.sin(t), -math.cos(t))
        self.py = py + cy + 0.5
        self.px = px + cx + 0.5


def lit(c, z):
    """How squarely the surface of height z faces the star, 0..1."""
    gyy, gxx = np.gradient(z, c.d, c.d)
    gx, gy = gxx * c.gx[0] + gyy * c.gx[1], gxx * c.gy[0] + gyy * c.gy[1]
    lx, ly, lz = -c.x, -c.y, 5.0
    return np.clip(((-gx * lx - gy * ly + lz) / np.sqrt(lx ** 2 + ly ** 2 + lz ** 2) / np.sqrt(gx ** 2 + gy ** 2 + 1) + 0.3) / 1.3, 0, 1)


_STILL = {}


def still(art):
    """Everything that does not change: ring and halo as steps, hues and cover, the space behind, and when the slow light comes to each place."""
    if art in _STILL:
        return _STILL[art]
    c = Sky(art)
    x, y, u, v = c.x, c.y, c.u, c.v
    wide = SHORT * (1 - 0.10 * np.clip(u / LONG, 0, 1.3) ** 2)
    rho0 = np.hypot(u / LONG, v / wide)
    phi = np.arctan2(v / wide, u / LONG)
    deg = np.degrees(phi) % 360
    rho = rho0 + 0.10 * (vn(x, y, 10, 301) - 0.5) + 0.10 * (vn(x, y, 4.5, 302) - 0.5) + 0.04 * (vn(x, y, 2, 303) - 0.5)
    B = np.array(BARREL + ((360,) + BARREL[0][1:],)).T
    start, stop, amp = (np.interp(deg, B[0], B[i]) for i in (1, 2, 3))
    side = np.clip(amp / 3.0, 0, 1)
    t = (rho - start) / (stop - start)                                             # 0 at the barrel's inner wall, 1 at its outer edge
    a, b = 0.80 * x + 0.60 * y + 3 * (vn(x, y, 8, 81) - 0.5), 0.80 * y - 0.60 * x + 3 * (vn(x, y, 8, 82) - 0.5)       # noise axes turned and bent away from the ring's own
    form = lit(c, 3.4 * ridge(a, b, 9, 5) + 1.8 * ridge(a, b, 5, 6) + 0.7 * ridge(a, b, 2.6, 7))
    patch = 0.6 * vn(a, b, 12, 11) + 0.4 * vn(a, b, 5.5, 12)
    along = np.sin(phi) * 14, np.cos(phi) * 14
    strand = np.maximum(bell(t - 0.22 - 0.30 * vn(*along, 6, 61), 0.13) * np.clip(2.4 * vn(*along, 4, 62) - 0.4, 0, 1),
                        bell(t - 0.55 - 0.35 * vn(*along, 7, 63), 0.11) * np.clip(2.4 * vn(*along, 4.6, 74) - 0.4, 0, 1))      # bright threads that run round the barrel, rise and dip, and break
    ring = ease((t + 0.35) / 0.5) * ease((1.35 - t) / 0.75)
    bow = y - 0.018 * x * x + 0.22 * x + 5 * (vn(x, y, 10, 83) - 0.5)
    streak = ridge(0.34 * x, bow, 4.4, 21)                                  # long veils along the ring's axis
    fine = ridge(0.45 * x, bow, 2.3, 22)
    step = 2.4 + 3.0 * (streak - 0.55) + 1.2 * (fine - 0.5) + 3.4 * (patch - 0.5) + 1.8 * bell(np.abs(v + 0.12 * u) - 8, 4) * bell(u, 30) * np.where(v > 0, 1, 0.6)
    step = step * (1 - 0.35 * ring) + ring * (0.8 + amp + 2.6 * strand * (0.4 + 0.6 * side)) + 3.0 * (form - 0.62)
    step = step - np.clip(t - 0.75, 0, 2) * (1.3 + 0.8 * side)
    hue = np.interp(t, [-.9, -.30, 0.02, .28, .58, .95, 1.4], [-0.05, 0.05, 0.95, 1.8, 2.5, 3.1, 3.6]) + (1.1 * (vn(x, y, 6, 31) - 0.5) + 0.5 * (vn(x, y, 3, 32) - 0.5)) * np.clip(1.4 - np.abs(t - 0.5), 0.3, 1)
    gap = ease((0.62 - side) / 0.5) * np.where(u < 0, 1.0, 0.7) * (0.45 + 0.55 * ease(2.6 * vn(np.cos(phi) * 9, np.sin(phi) * 9 + 0.8 * rho, 1.3, 48) - 0.7))      # fingers of amber between
    hue = hue - 1.8 * gap * ease(1.6 * vn(x, y, 6, 33) - 0.1) * ease((1.1 - t) / 0.6)
    step = step - 2.4 * gap * ease((t - 0.2) / 0.6)          # at the ends the blue-green runs on through
    for at, r, ln, wd, deep in KNOTS:
        a = math.radians(at)
        uu, vv = LONG * r * math.cos(a), SHORT * r * math.sin(a)
        q = math.hypot(uu, vv)
        du, dv = uu / q, vv / q
        al = (u - uu) * du + (v - vv) * dv + 2.5 * (vn(x, y, 3, 401) - 0.5)
        ac = -(u - uu) * dv + (v - vv) * du + 3.0 * (vn(x, y, 3.5, 402) - 0.5)
        k = np.exp(-(ac / (wd / 2 * (1 + 0.03 * al))) ** 2) * ease((al + ln / 2) / 2.0) * ease((ln * 0.8 - al) / (ln * 0.6))
        step = step - deep * k
        hue = hue + 0.7 * k * (hue > 0.8)
        step = step + 1.0 * bell(al + ln / 2 + 0.8, 1.3) * bell(ac, wd / 2)       # the end that faces the star glows
    hollow = bell(np.hypot(u - 41, v - 21), 9)                                     # a hole here would make the sheet a hanging loop: fill it
    step = step + 2.0 * hollow * ease((t - 0.9) / 0.4)
    step = step + 0.9 * bell(np.hypot(u - 28, v + 3), 9)                             # one hollow of the veils is too square and dark without this
    # the halo's loops
    arc, r = np.zeros(x.shape), np.hypot(u, v)
    for i, (lu, lv, ln, wd, b) in enumerate(LOOPS):
        q = math.hypot(lu, lv)
        al, ac = ((u - lu) * lu + (v - lv) * lv) / q, (-(u - lu) * lv + (v - lv) * lu) / q
        e = np.hypot(al / ln, ac / wd) + 0.36 * (vn(x, y, 9, 500 + i) - 0.5)
        arc = np.maximum(arc, b * bell((e - 1) * wd, 2.6) * np.clip(2.4 * vn(x, y, 9, 540 + i) - 0.45, 0, 1) * ease((al / ln + 0.6) / 0.8))
    reach = r + 46 * (vn(x, y, 12, 71) - 0.5) + 12 * (vn(x, y, 5, 72) - 0.5) - 20 * bell(np.hypot((u - 14) * 0.6, v - 42), 20)      # a broad torn sheet along the wide side
    haze = np.clip((64 - reach) / 42, 0, 1)
    h_step = 0.2 + 1.7 * hollow + 2.9 * haze + 2.2 * arc + 2.6 * (patch - 0.5) + 1.4 * (form - 0.6)
    h_alpha = clean(np.clip(1.3 * haze + 0.45 * arc * np.clip(1.9 - r / 50, 0, 1), 0, 0.95), 0.10)
    h_hue = np.interp(rho0, [0.9, 1.5], [3.3, 4.0])
    body = ease((1.38 + 0.25 * (1 - side) + 0.16 * gap - t - 0.4 * (vn(phi * 6, rho0 * 2, 1, 44) - 0.5) - (0.3 + 1.0 * gap * ease((t - 0.6) / 0.4)) * (vn(x, y, 3.4, 45) - 0.5)) / (0.55 + 1.0 * gap))
    if not art:
        h_alpha = h_alpha * ease((c.py - 25 - 5 * vn(x, y, 8, 43)) / 5)
    # the story: when the slow light reaches each place, in poses, and how much of it that place takes up
    far = np.hypot(u - SOURCE[0], v - SOURCE[1])
    when = 3.0 + (far + 20 * (vn(x, y, 8, 95) - 0.5) * np.clip(2.1 - rho0, 0.25, 1)) / 4.2
    toward = ((u - SOURCE[0]) * TOWARD[0] + (v - SOURCE[1]) * TOWARD[1]) / np.maximum(far, 1)
    heed = (0.30 + 0.70 * ease((toward + 0.75) / 1.1)) * np.maximum(0.55 + 0.9 * vn(x, y, 7, 96), 0.75 * hollow) * ease((96 - far) / 40) * (1 - 0.5 * bell(r, 11))        # less beside the star, which stays plain to see
    space = colours('gx_space', quant(np.interp(c.py, [0, 63], [3.5, 4.7])))
    hue = np.maximum(hue, -0.45)
    step = np.where(step < 3.3, 3.3 - 0.72 * ease((3.3 - step) / 3.4) * 1.9, step)                # no hollow goes black
    gold = bell(hue - 1.4, 0.9) * (1 - gap) * ease((1.1 - t) / 0.4)
    step = np.where(step < 6, step + 0.75 * gold * (6 - step), step)          # dim gold goes khaki: keep it lit
    _STILL[art] = c, dict(step=np.clip(step - 0.9 * np.clip(hue - 2.3, 0, 1), 0.3, 9.4), hue=hue, body=body, h_step=np.clip(h_step, 0.3, 7), h_hue=h_hue, h_alpha=h_alpha, space=space, when=when, heed=heed, own=9.0 * vn(x, y, 12, 91))
    return _STILL[art]


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    c, s = still(art)
    late = p - s['when']
    lift = 3.2 * s['heed'] * ease((late + 1) / 5.0) * ease((11.0 - late) / 8.5) * ease((31 - p) / 3)
    lift = lift + 0.4 * (np.sin(TURN * p + s['own']) - np.sin(s['own']))
    big = s['space'].copy()
    over(big, gas(np.clip(s['h_step'] + 1.15 * lift * (0.25 + 0.75 * s['h_alpha']), 0.3, 7), s['h_hue']), s['h_alpha'])
    ring = s['step'] + lift * np.clip((10.6 - s['step']) / 4.5, 0.3, 1)
    ring = ring - 0.40 * np.clip(ring - 6.6, 0, 9) * ease((s['hue'] - 1.6) / 0.8)       # red light stays red at its brightest
    over(big, gas(np.clip(ring, 0.3, 9.4), s['hue'] + 0.14 * np.clip(lift, 0, 3) * ease((s['hue'] - 1.2) / 0.8)), s['body'])
    im = np.stack([down(big[..., i]) for i in range(3)], axis=-1)
    i, j = int(P['at'][0] + 0.5), int(P['at'][1] + 0.5)
    im[j, i] = (255, 255, 255)
    for i, j, v, sd in P['stars']:
        im[j, i] = colours('gx_star', np.array(v))
        if sd:
            im[(j, i + 1) if sd == 'h' else (j + 1, i)] = colours('gx_star', np.array(v - 3.0))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ring')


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
