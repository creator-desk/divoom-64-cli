"""The Whirlpool: the Whirlpool Galaxy nearly face on, two long arms wound round a small gold core, pink star clouds strung along them, and its small yellow companion at the tip of one arm. From the Galaxies and Nebulae series.

The picture: the core is a small cream and gold heart from which two amber arms start; they turn blue within half a turn. The arms are unlike. One is the heavier along its middle, then thins to a faint bridge that runs past the edge of the companion. The other is looser and longer, and frays out off the panel. Each has a crisp, broken dark lane of dust just inside its bright ridge, ragged feathers of stars leaning back off its outer side, a few blue-white clusters, and pink clouds of glowing hydrogen in unlike sizes at uneven distances. Between the arms the disc is only a little lighter than space, so the spiral reads small. The companion is compact and yellow, with a faint brown halo. A few unlike stars stand in the corners.

The story, one a loop: stillness; then the pink clouds along the companion's arm light one after another, from the core outward, and the arm brightens as the light passes; some of it stays. When it has crossed the bridge the companion swells and glows in answer, and all of it settles together. The other arm keeps still, and the galaxy does not turn.

Facts: with north up both arms unwind clockwise, and the companion, NGC 5195, lies 4.25 arcminutes north and 1.17 east of the core; both are kept, and the whole sky is turned anticlockwise, by 45 degrees in the art and 58 in the face, never mirrored. The northern arm is the one that reaches the companion, passing in front of its eastern side. The arms' pitch is about 17 to 20 degrees on the inside, and they leave an even spiral farther out. The disc is tipped only some 20 degrees from face on. Bent: the arms are smoother, the gaps darker, the colours stronger and the pink clouds far larger than the real ones; the companion's own faint streams of stars are left out; no light runs along an arm like this.

The gx_ ramps, the text pairs, SAFE and SAFE_LIGHT, and beat, vn, ease, colours, quant, over, bell, clean and down come from Andromeda (andromeda_galaxy.py). New here: smooth_arm (an arm by hand from bearings and distances), Sky (each sample's place on the turned sky and along each arm), place, bearing, crest, blend, lift_at, answer, galaxy and companion.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'whirlpool-galaxy'
FRAMES, SPEED = 48, 200
META = {"title": "The Whirlpool", "category": "nature",
        "description": "The Whirlpool Galaxy face on, two long arms dotted with pink star clouds that light one after another, out to its small yellow companion at the tip of one arm. #galaxy #space #pixelart"}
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


# ---- the galaxy on the sky

FINE = 3                              # each pixel is the mean of FINE x FINE samples

# Each arm by hand: (bearing in degrees, distance from the core in arcminutes). A bearing runs from north through west, south and east, which is clockwise on a sky with north up, and grows along the arm: both arms unwind clockwise. ONE ends on the companion; TWO is the longer and looser one and frays out in the south.
ONE = ((-100, 0.42), (0, 0.86), (90, 1.52), (180, 2.18), (262, 2.82), (306, 3.36), (324, 3.78), (335, 4.16), (341, 4.60), (344, 5.05))
TWO = ((80, 0.42), (180, 0.90), (270, 1.62), (360, 2.42), (450, 3.36), (520, 4.35), (575, 5.4))
COMPANION = (344.6, 4.41)             # NGC 5195: 4.25 arcminutes north and 1.17 east of the core


def smooth_arm(nodes, n=420):
    """The arm as (bearing in radians, distance), n points, its corners rounded."""
    b = np.linspace(nodes[0][0], nodes[-1][0], n)
    r = np.interp(b, [q[0] for q in nodes], np.log([q[1] for q in nodes]))
    w = np.exp(-(np.arange(-40, 41) / 20.0) ** 2)
    pad = np.concatenate([2 * r[0] - r[40:0:-1], r, 2 * r[-1] - r[-2:-42:-1]])
    return np.radians(b), np.exp(np.convolve(pad, w / w.sum(), 'valid'))


PATHS = [smooth_arm(a) for a in (ONE, TWO)]


def bearing(i, at):
    """The bearing, in radians, of the place `at` (0..1) on arm i."""
    return PATHS[i][0][int(at * (len(PATHS[i][0]) - 1))]


def place(i, at, off=0.0):
    """The sky place (x, y) `off` arcminutes outside the ridge of arm i at `at`."""
    b, q = bearing(i, at), PATHS[i][1][int(at * (len(PATHS[i][1]) - 1))] + off
    return q * math.sin(b), -q * math.cos(b)


class Sky:
    """The sky round the galaxy. (cx, cy): the core in pixels; turn: how far the whole sky is turned, in degrees clockwise from north up (it is never mirrored); scale: pixels to an arcminute. For every sample: x, y, its place in arcminutes with north up and east left, r, and for each arm: s, how far along the arm the nearest point lies (0..1), way, that length in arcminutes, and d, the distance from the arm's ridge in arcminutes, positive on its outer side."""

    def __init__(self, cx, cy, turn, scale):
        o = (np.arange(N * FINE) + 0.5) / FINE
        px, py = np.meshgrid((o - cx) / scale, (o - cy) / scale)
        self.cx, self.cy, self.scale, self.t = cx, cy, scale, math.radians(turn)
        c, s = math.cos(self.t), math.sin(self.t)
        self.x, self.y = px * c + py * s, py * c - px * s
        self.r = np.hypot(self.x, self.y)
        self.arms = [self.along(a) for a in PATHS]

    def along(self, path):
        b, r = path
        ax, ay = r * np.sin(b), -r * np.cos(b)
        run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(ax), np.diff(ay)))])
        best, at = np.full(self.x.shape, 1e9), np.zeros(self.x.shape, int)
        for i in range(0, len(b), 2):
            q = np.hypot(self.x - ax[i], self.y - ay[i])
            near = q < best
            best[near], at[near] = q[near], i
        return at / (len(b) - 1.0), run[at], np.where(self.r > r[at], best, -best), run[-1]


def down(a):
    """Samples to pixels: the mean of each FINE x FINE block."""
    return a.reshape(N, FINE, N, FINE).mean(axis=(1, 3))


def clean(a, low=0.09):
    """Cut the faint tail off an alpha, so that a glow ends on plain space and leaves no blotches there."""
    return np.clip((np.asarray(a) - low) / (1 - low), 0, 1)


def bell(x, w):
    return np.exp(-(x / w) ** 2)


# Pink star clouds: (arm, place along it 0..1, distance off the ridge in arcminutes, size in pixels, strength), unevenly strung
PINK = ((0, 0.34, 0.02, 0.9, 0.75), (0, 0.45, 0.10, 1.25, 1.0), (0, 0.51, -0.02, 0.7, 0.7), (0, 0.63, 0.08, 1.35, 1.0), (0, 0.70, 0.16, 0.8, 0.75), (0, 0.80, 0.02, 1.15, 0.95), (0, 0.90, 0.02, 0.85, 0.8),
        (1, 0.26, 0.04, 0.8, 0.75), (1, 0.36, 0.10, 1.2, 0.95), (1, 0.41, 0.00, 0.75, 0.7), (1, 0.55, 0.12, 1.3, 1.0), (1, 0.64, 0.02, 0.8, 0.8), (1, 0.69, 0.14, 1.05, 0.9), (1, 0.82, 0.05, 0.9, 0.8))

# Spurs: short feathers of stars that leave an arm's outer side and lean back: (arm, place, length in arcminutes, half width, strength)
SPURS = ((0, 0.40, 0.95, 0.10, 0.75), (0, 0.55, 0.80, 0.12, 0.9), (0, 0.66, 0.60, 0.09, 0.6), (0, 0.83, 0.70, 0.11, 0.7), (1, 0.30, 0.75, 0.09, 0.7), (1, 0.45, 0.90, 0.12, 0.9), (1, 0.53, 0.60, 0.08, 0.6), (1, 0.63, 0.85, 0.12, 0.85))
# Bright young clusters, single blue-white points: (arm, place, distance off the ridge)
KNOTS = ((0, 0.38, 0.12), (0, 0.48, -0.05), (0, 0.57, 0.16), (0, 0.76, 0.06), (1, 0.32, 0.10), (1, 0.47, 0.02), (1, 0.60, 0.20), (1, 0.74, 0.08))

PLAN = {
    True: dict(sky=(39.0, 35.0, -45.0, 7.9), space=[(0, 3.5), (63, 4.5)],
               stars=((26, 4, 7.6, 'v'), (4, 40, 5.4, ''), (9, 57, 7.8, 'h'), (59, 6, 4.6, ''), (22, 60, 4.0, ''))),
    False: dict(sky=(37.0, 47.5, -58.0, 5.8), space=[(0, 3.5), (63, 4.5)],
                stars=((4, 8, 7.4, 'v'), (59, 17, 4.8, ''), (7, 27, 4.2, ''), (3, 58, 5.4, ''))),
}


def crest(p):
    """The story's light: how far along arm ONE it has run (0..1.1), and how much of it is left, 0..1. Quiet, out along the arm over poses 4 to 20, a hold while the companion answers, then a slow fade."""
    return float(np.interp(p, [4, 20], [0.08, 1.1])), float(np.interp(p, [0, 4, 6, 23, 30, 32], [0, 0, 1, 1, 0, 0]))


def lift_at(s, p):
    """The lift on arm ONE at the place s: a bright soft front, and behind it a part of the light stays until the end."""
    at, left = crest(p)
    d = s - at
    return left * np.where(d > 0, bell(d, 0.09), 0.42 + 0.58 * bell(d, 0.17))


def answer(p):
    """The companion's glow, after the light has reached it."""
    return float(ease(np.interp(p, [17, 22, 25, 31], [0, 1, 1, 0])))


def blend(blue, gold, w):
    """From blue to gold through plum: mixed straight, the half-way tones go olive."""
    mid = np.clip(4 * w * (1 - w), 0, 1)[..., None] * 0.26
    w = w[..., None]
    return (blue * (1 - w) + gold * w) * (1 - mid) + mid * colours('gx_rose', 0.6 + 0.012 * (blue.mean(-1) + gold.mean(-1)))


def galaxy(im, g, p):
    """Lay the galaxy over im (fine samples, float RGB) at pose p."""
    x, y, r = g.x, g.y, g.r
    core = np.exp(-(r / 0.40) ** 1.15)
    # the disc's own faint light, so that the gaps are dark but not empty
    haze = ease((3.0 + 1.1 * (vn(x, y, 1.1, 5) - 0.5) - r) / 1.7)
    warm = ease((1.75 + 0.5 * (vn(x, y, 0.8, 14) - 0.5) - r) / 1.3)
    tone = blend(colours('gx_arm', 1.6 + 1.9 * vn(x, y, 0.7, 3) * haze), colours('gx_gold', 0.8 + 2.6 * warm), warm)
    over(im, tone, clean(0.70 * haze * (0.55 + 0.75 * vn(x, y, 0.55, 9)), 0.05))
    for i, at, long, half, strong in SPURS:
        (qx, qy), (ex, ey) = place(i, at, 0.10), place(i, at)
        # out from the arm and back along it, a little bent
        ux, uy = qx - ex, qy - ey
        lean = math.atan2(uy, ux) + 0.95
        dx, dy = x - qx, y - qy
        t = (dx * math.cos(lean) + dy * math.sin(lean)) / long
        off = dy * math.cos(lean) - dx * math.sin(lean) - 0.16 * t * t
        a = strong * ease((t + 0.1) / 0.2) * ease((1.05 - t) / 0.8) * bell(off, half * (1.15 - 0.5 * np.clip(t, 0, 1))) * (0.45 + 0.8 * vn(x, y, 0.3, 77))
        over(im, colours('gx_arm', 3.2 + 1.9 * a), clean(0.95 * a, 0.1))
    companion(im, g, p)
    grain = 0.55 * vn(x, y, 0.42, 21) + 0.45 * vn(x, y, 0.23, 22)
    for i, (s, way, d, total) in enumerate(g.arms):
        lift = lift_at(s, p) if i == 0 else 0 * s
        ends = ease(s / 0.10) * (ease((total - way) / 0.75) if i == 0 else ease((1.0 - s) / 0.34))
        back = way - 1.1 * np.clip(d, -0.4, 0.8)                 # places on the outer side belong to a point farther back: patches slant
        d = d + 0.16 * (vn(way, 0 * way, 0.7, 71 + i) - 0.5) * ease(s / 0.3)
        # long patches along the arm, and grain across it
        patch = np.clip(1.8 * vn(back, 0 * way, 0.8, 31 + i) - 0.30, 0.10, 1.0)
        wide = (0.17 + 0.33 * ease(s / 0.55)) * (0.72 + 0.6 * vn(back, 0 * way, 0.95, 51 + i)) * (1.0 if i == 0 else 0.92)
        if i == 0:
            wide = wide * (1 - 0.26 * ease((s - 0.70) / 0.2))
        rag = 0.50 + 1.15 * grain
        inner, outer = bell(d, 0.72 * wide), bell(d, wide * rag * 1.05)
        body = np.where(d < 0, inner, outer) * ends
        inside = ease((1.35 - r) / 0.8)
        faint = 1 - (0.56 if i == 0 else 0.0) * ease((s - 0.78) / 0.18)
        lit = body ** 1.25 * (0.40 + 0.95 * grain)
        step = 2.0 + lit * faint * (3.4 + 3.7 * patch) + 3.9 * lift * body * (0.5 + 0.8 * grain)
        gold = 2.2 + 4.4 * lit + 1.2 * lift * body
        tone = blend(colours('gx_arm', step), colours('gx_gold', gold), inside)
        over(im, tone, clean(1.5 * body * (0.72 + 0.5 * grain), 0.12))
        # the dust lane just inside the ridge: dark, sharp, broken, with a little light left on its inner side
        lane = bell(d + 0.50 * wide + 0.02, 0.115 + 0.035 * s)
        gaps = np.clip(2.8 * vn(way, 0 * way + 3, 0.7, 61 + i) - 0.35, 0.15, 1)
        over(im, colours('gx_dust', 1.0 + 1.8 * bell(r, 1.0)), 0.95 * clean(lane * gaps * ends * ease((r - 0.35) / 0.4), 0.12))
    for i, at, off in KNOTS:
        qx, qy = place(i, at, off)
        k = np.hypot(x - qx, y - qy) * g.scale
        up = float(lift_at(np.array(at), p)) if i == 0 else 0.0
        over(im, colours('gx_arm', np.full(r.shape, 8.4 + 1.2 * up)), np.clip(1.3 - (k / 0.8) ** 2, 0, 1) * 0.9)
    over(im, colours('gx_gold', 3.2 + 6.8 * core), clean(1.7 * core))
    for i, at, off, size, strong in PINK:
        (qx, qy), a = place(i, at, off), bearing(i, at) + 0.35
        up = float(lift_at(np.array(at), p)) if i == 0 else 0.0
        dx, dy = (x - qx) * g.scale, (y - qy) * g.scale
        k = np.hypot(dx * math.cos(a) + dy * math.sin(a), 1.4 * (dy * math.cos(a) - dx * math.sin(a)))
        over(im, colours('gx_rose', 4.4 + 2.2 * strong * np.clip(1.3 - k / (2 * size), 0, 1) + 2.8 * up), np.clip(1.4 - (k / (size * (1.3 + 0.75 * up))) ** 2, 0, 1) * (0.9 + 0.1 * up))


def companion(im, g, p):
    """The small yellow galaxy: a compact heart, longer than wide, in a ragged faint halo. It lies behind the arm, which is laid over its eastern side afterwards."""
    b, q = math.radians(COMPANION[0]), COMPANION[1]
    x, y, up = g.x - q * math.sin(b), g.y + q * math.cos(b), answer(p)
    halo = np.exp(-(np.hypot(x * 0.95 - 0.08, y * 0.95 + 0.10) / (0.70 + 0.14 * up)) ** 2) * (0.75 + 0.5 * vn(x, y, 0.5, 90))
    over(im, colours('gx_gold', 1.6 + 1.9 * halo + 1.3 * up), clean(0.75 * halo, 0.16))
    k = np.hypot(x * 0.90 + y * 0.15, (y - 0.15 * x) * 1.12)
    light = np.exp(-(k / (0.38 + 0.09 * up)) ** 1.5)
    over(im, colours('gx_gold', 3.6 + (5.0 + 1.4 * up) * light + 0.9 * up), clean((1.7 + 0.3 * up) * light, 0.12))


_STILL, _SKY = {}, {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    if art not in _SKY:
        _SKY[art] = Sky(*P['sky'])
    g = _SKY[art]
    fy = np.arange(N * FINE)[:, None] / FINE + 0 * g.x
    big = np.zeros((N * FINE, N * FINE, 3))
    big[:] = colours('gx_space', quant(np.interp(fy, [q[0] for q in P['space']], [q[1] for q in P['space']])))
    galaxy(big, g, p)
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
