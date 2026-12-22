"""Black Hole: a black circle on violet space with hot gas round it, seen from a little above the gas, on a steep slope, one side much brighter. Seventh of the Galaxies and Nebulae series.

The picture: the disc is seen 14 degrees above its own plane, so it is a long band of streams that slopes down to the right and leaves the panel at both edges. Its near side passes in front of the hole and hides the lowest quarter or so of the shadow; what is left is a black dome over a bright band. The far side, which would be hidden behind the hole, is lifted over the top as a hoop that rises steeply from the band close beside the shadow, with a thin dark gap between. A thin ring of light runs round the shadow's edge. The right side turns toward us and is cream and gold, and the band is broader there; the left turns away and is ember; the outer streams are rose and break into threads. The shadow is the darkest thing in the picture. Stars near the hole (four in the art, three on the face) are drawn out into thin arcs that curve round it; the others are plain points.

The story, one a loop: a clump of gas brightens at the right, drifts along the near side to the left, reddening as it turns away, passes behind, and shows a moment later as a bright stretch on the hoop; it runs up over the top, fades, and all is still again. The rest of the disc does not turn.

How it is made: no picture was looked at. The program follows light bent by a hole that does not spin (u'' = 3u^2 - u, u = 1/r, by Runge and Kutta) back from each point of the panel to the disc's plane, and paints an invented disc there. The hoop, the band's crossing and the brighter side follow from that.

Facts: the shadow's edge is where light aimed nearer than the square root of 27 (5.2 in units of GM/c2) falls in; steady circling ends at 6, so the disc begins there on the far side. Gas moving toward us looks brighter and bluer. Bent: behind the hole only the innermost gas is drawn, so that the hoop stands clear of the band; the disc's underside, a faint arc under the hole, is left out below the band, where it closed the picture like an eyelid; toward its two ends the band's streams run along it; the difference in brightness is softened from the true one; the glowing colours are chosen for the panel; the shadow is very slightly flattened on its bright side, as a spinning hole's is; the smeared stars are placed by hand; the clump takes seconds where a real one takes minutes to weeks, by the hole's size.

From the series' opener: TEXT_LIGHT, TEXT, SAFE, SAFE_LIGHT, the gx_ ramps, beat, vn, ease, colours, quant, over, bell, clean, down. New here: gx_hole_gas, and Hole (the bent places of a disc behind a hole), ring_noise (noise that closes round a circle), turn_to, clump_at, gas.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'black-hole-glow'
FRAMES, SPEED = 48, 200
META = {"title": "Black Hole", "category": "nature",
        "description": "A black hole ringed with hot orange gas, seen on a slant: gravity bends the far side of the disc up over the top, one side glows brighter, and nearby stars smear into arcs. #blackhole #space #pixelart"}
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
})
GX = ('gx_space', 'gx_star', 'gx_gold', 'gx_arm', 'gx_rose', 'gx_teal', 'gx_dust')
# the lowest step of each ramp that may lie behind TEXT, and the highest that may lie behind TEXT_LIGHT, at 4.55:1 or better (None: no step may)
SAFE = {'gx_space': None, 'gx_star': 4.6, 'gx_gold': 4.9, 'gx_arm': 5.2, 'gx_rose': 5.6, 'gx_teal': 4.9, 'gx_dust': 8.9, 'gx_hole_gas': 5.8}
SAFE_LIGHT = {'gx_space': 8.3, 'gx_star': 2.5, 'gx_gold': 2.7, 'gx_arm': 3.0, 'gx_rose': 3.3, 'gx_teal': 2.8, 'gx_dust': 6.8, 'gx_hole_gas': 3.5}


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


def down(a):
    """Samples to pixels: the mean of each FINE x FINE block."""
    return a.reshape(N, FINE, N, FINE).mean(axis=(1, 3))


def clean(a, low=0.09):
    """Cut the faint tail off an alpha, so that a glow ends on plain space and leaves no blotches there."""
    return np.clip((np.asarray(a) - low) / (1 - low), 0, 1)


def bell(x, w):
    return np.exp(-(x / w) ** 2)


_STILL, _HOLES = {}, {}

# the disc's hot gas: violet plum (0-1), deep ember (2-3), ember orange (4-5), orange gold (6-7), pale gold (8), cream (9-10)
pk.register_ramps({'gx_hole_gas': pk.make_ramp(['#24103A', '#5E1C3C', '#A83A34', '#E8742E', '#FFBC62', '#FFF4D2'])})
SHADOW = '#030209'                    # darker than any step of gx_space

FINE = 4                              # each pixel is the mean of FINE x FINE samples


# ---- light round the hole, in units of the hole's mass (GM/c2)

EDGE = math.sqrt(27.0)                # rays aimed nearer than this never come back: the shadow's radius
_DB, _DP, _BMAX = 0.02, 0.01, 60.0


def _paths():
    """How far from the hole a ray is, as 1/r, by its aim b (rows) and the angle it has turned about the hole (columns): u'' = 3u^2 - u from u = 0, u' = 1/b, by Runge and Kutta. A ray that has gone away again is -1, one that has fallen in 9."""
    b = np.arange(1, int(_BMAX / _DB)) * _DB
    u, w = np.zeros_like(b), 1.0 / b
    out = []

    def f(v):
        return 3 * v * v - v
    for _ in range(int(3 * math.pi / _DP) + 2):
        out.append(u.copy())
        with np.errstate(over='ignore', invalid='ignore'):
            k1, l1 = w, f(u)
            k2, l2 = w + _DP / 2 * l1, f(u + _DP / 2 * k1)
            k3, l3 = w + _DP / 2 * l2, f(u + _DP / 2 * k2)
            k4, l4 = w + _DP * l3, f(u + _DP * k3)
            nu = u + _DP / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            nw = w + _DP / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
        gone, fell = (nu < 0) | (u == -1), (nu > 0.6) | (u == 9)
        u = np.where(gone, -1.0, np.where(fell, 9.0, nu))
        w = np.where(gone | fell, 0.0, nw)
    return np.stack(out, axis=1)


PATHS = _paths()


class Hole:
    """A black hole and its disc on the panel. (cx, cy): the hole; scale: pixels to a unit of its mass; height: the eye's angle above the disc's plane; slope: the disc's long axis below level at the right, both in degrees. For every sample: b and al, its distance and bearing from the hole on the sky; and for each of the disc's three images (0 the disc itself, its far side lifted over the top; 1 its underside, bent round below; 2 the thin ring at the shadow's edge) the place in the disc's plane that the bent ray reaches: r, th (0 right, falling through the near side to -pi at the left)."""

    def __init__(self, cx, cy, scale, height, slope):
        o = (np.arange(N * FINE) + 0.5) / FINE
        x, y = np.meshgrid(o - cx, o - cy)
        self.cx, self.cy, self.scale = cx, cy, scale
        self.h, s = math.radians(height), math.radians(slope)
        self.X = (x * math.cos(s) + y * math.sin(s)) / scale
        self.Y = (x * math.sin(s) - y * math.cos(s)) / scale
        self.al = np.arctan2(self.Y, self.X)
        # the shadow is a little flattened on the side that turns toward us, as a spinning hole's is
        self.b = np.hypot(self.X, self.Y) * (1 + 0.05 * bell(self.al, 0.9) - 0.015 * np.cos(2 * self.al + 1.0))
        sh, ch = math.sin(self.h), math.cos(self.h)
        first = np.arctan2(sh, -np.sin(self.al) * ch)
        self.image = []
        for order in range(3):
            phi = first + order * math.pi
            fb = np.clip(self.b / _DB - 1, 0, PATHS.shape[0] - 1.001)
            fp = np.clip(phi / _DP, 0, PATHS.shape[1] - 1.001)
            i, j = fb.astype(int), fp.astype(int)
            s, t = fb - i, fp - j
            four = [PATHS[i, j], PATHS[i + 1, j], PATHS[i, j + 1], PATHS[i + 1, j + 1]]
            u = (four[0] * (1 - s) + four[1] * s) * (1 - t) + (four[2] * (1 - s) + four[3] * s) * t
            bad = (np.minimum.reduce(four) < 0) | (np.maximum.reduce(four) > 1)
            r = np.where(bad | (u <= 1e-3), 1e3, 1 / np.maximum(u, 1e-3))
            px = np.sin(phi) * np.cos(self.al)
            py = -np.cos(phi) * ch + np.sin(phi) * np.sin(self.al) * sh
            self.image.append((r, np.arctan2(py, px)))
        # how much the gas's own speed brightens (over 1) or dims its light, by the place it leaves
        self.speed = [np.sqrt(np.clip(1 - 3 / r, 0.2, 1)) / np.maximum(1 - r ** -1.5 * self.b * np.cos(self.al) * ch, 0.4) for r, _ in self.image]


def ring_noise(a, around, along, seed):
    """Smooth noise that closes round a circle: a is an angle, `around` whole patches to a turn; along runs across."""
    f = np.asarray(a) / (2 * math.pi) * around
    i = np.floor(f)
    t = f - i
    t = t * t * (3 - 2 * t)
    g = np.asarray(along, float)
    j = np.floor(g)
    q = g - j
    q = q * q * (3 - 2 * q)
    i0, i1 = np.mod(i, around), np.mod(i + 1, around)
    return (_hash(i0, j, seed) * (1 - t) + _hash(i1, j, seed) * t) * (1 - q) + (_hash(i0, j + 1, seed) * (1 - t) + _hash(i1, j + 1, seed) * t) * q


def turn_to(a, b):
    """The signed way from angle b to angle a, in -pi..pi."""
    return np.mod(np.asarray(a) - b + math.pi, 2 * math.pi) - math.pi


def clump_at(p):
    """The story: the bright clump's angle in the disc and its strength, 0..1, at pose p. It wakes at the right, crosses the near side to the left, goes behind and fades past the top of the hoop."""
    return float(np.interp(p, [3, 29], [0.15, -5.0])), float(np.interp(p, [0, 3, 7, 25, 30, 32], [0, 0, 1, 1, 0, 0]))


# Brighter knots of gas that stay where they are: (angle in the disc in degrees, below 0 on the near side; distance from the hole; length and width there; ramp steps added)
KNOTS = ((-40, 14.5, 4.2, 1.6, 1.8), (-100, 15.0, 4.0, 1.6, 1.6), (-138, 18.0, 5.0, 1.8, 2.0), (-160, 12.0, 3.4, 1.2, 1.4), (74, 7.8, 2.2, 0.9, 1.0))


def gas(r, th, g, p):
    """The disc's gas at a place in its plane: (ramp step, share of rose, alpha)."""
    lr = np.log(np.maximum(r, 1.0))
    wind = th + 1.9 * lr                       # streams trail behind the turning gas
    broad = ring_noise(wind, 5, lr * 3.0 + 0.3, 11)
    streak = ring_noise(wind, 7, lr * 7.0 + 1.6 * broad, 12)
    fine = ring_noise(wind, 17, lr * 21.0, 13)
    # toward the band's two ends the streams run on along it, instead of turning across it
    ends = ease((np.abs(np.cos(th)) - 0.72) / 0.2) * ease((r - 9.0) / 4.0)
    run = vn(r * np.cos(th) + 40, r * np.sin(th) * 4.6 + 0.35 * r * np.cos(th), 22.0, 21)
    streak = streak * (1 - ends) + run * ends
    fine = fine * (1 - ends) + run * ends
    thick = 0.48 * streak + 0.32 * broad + 0.20 * fine
    near, far = np.clip(-np.sin(th), 0, 1), np.clip(np.sin(th), 0, 1)
    across, away = r * np.cos(th), r * np.sin(th)
    # the inner edge: on the near side it passes in front of the shadow's lower part
    inner = 6.3 + 2.2 * near
    # the outer end: ragged, the band broader on the bright side
    outer = 28.0 + 6.0 * bell(th + 0.45, 0.6) + 15.0 * (ring_noise(wind, 5, 0 * r + 7, 15) - 0.5)
    t = np.clip((r - inner) / np.maximum(outer - inner, 4.0), 0, 1)
    band = ease((outer - r) / 5.0)
    torn = np.clip(3.0 * (0.55 * streak + 0.45 * fine) - 0.75, 0, 1)      # threads, where the disc thins out
    band = band * np.clip(2.0 - 4.0 * t * (1 - thick), 0, 1) * (1 - ease((t - 0.22) / 0.35) * (1 - torn))
    # behind the hole the gas thins to its innermost streams, which the bent light lifts into a hoop; beyond the hoop only the band's own back edge is left
    hoop = ease((8.0 + 2.0 * far + 0.9 * (broad - 0.5) - r) / 1.1)
    back = ease((3.4 + 2.6 * (streak - 0.5) - 0.06 * np.abs(across) - away) / 2.0)
    alpha = ease((r - inner + 0.35) / 0.7) * np.where(away > 0, np.maximum(hoop, band * back), band)
    turned = np.log(np.clip(g, 0.3, 2.2))
    step = 6.9 - 2.7 * t ** 0.8 + 0.5 * far + (6.0 + 5.0 * ease(t / 0.3)) * (thick - 0.48) + 6.6 * turned - 1.6 * ease((t - 0.45) / 0.4) * bell(th, 1.0) + 1.0 * bell(th + 0.8, 0.8) * (1 - t)
    for deg, at_r, long, wide, up in KNOTS:
        d = turn_to(th, math.radians(deg)) * at_r
        step = step + up * np.clip(1.3 * bell(d, long) * bell(r - at_r - 0.12 * d, wide), 0, 1)
    at, strong = clump_at(p)
    if strong:
        d = turn_to(th, at)
        blob = strong * bell(d, 0.40 + 0.12 * far) * bell(r - 12.2 + 4.2 * ease(far / 0.5), 3.0 - 1.0 * far)
        step = step + 4.8 * blob * np.clip(1.5 * alpha, 0, 1)
    rose = np.clip(2.6 * t + 1.0 * (broad - 0.5) - 0.55, 0, 0.95)
    return step, rose, alpha


# The face and the art: the hole's place and size, open space, plain stars (x, y, step, dimmer neighbour) and smeared ones (distance from the hole in px, bearing in degrees anticlockwise from the right, length in px, step)
PLAN = {
    True: dict(hole=(28.0, 29.5, 1.9, 14.0, 24.0), space=[(0, 3.5), (63, 4.7)],
               stars=((6, 6, 8.2, 'v'), (57, 8, 5.2, ''), (30, 58, 5.0, ''), (4, 46, 4.6, ''), (43, 5, 4.4, ''), (58, 23, 4.0, '')),
               arcs=((25.0, 42, 7, 7.2), (26.5, 122, 4, 5.8), (24.5, 236, 8, 7.4), (30.0, 258, 5, 6.0))),
    False: dict(hole=(29.0, 44.5, 1.6, 14.0, 21.0), space=[(0, 3.5), (63, 4.7)],
                stars=((4, 9, 7.6, 'v'), (60, 16, 4.6, ''), (6, 28, 4.2, '')),
                arcs=((25.0, 25, 5, 6.6), (26.0, 205, 4, 5.8), (19.6, 243, 5, 7.0))),
}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    H = _HOLES.setdefault(art, Hole(*P['hole']))
    fy = np.arange(N * FINE)[:, None] / FINE + 0 * H.b
    big = np.zeros(H.b.shape + (3,))
    big[:] = colours('gx_space', quant(np.interp(fy, [q[0] for q in P['space']], [q[1] for q in P['space']])))
    # the shadow, then the ring at its edge, the underside and the disc itself, the farthest first
    above = H.Y > -3.0                 # below its crossing the band hides both, though its gas is thin there: a dark belly under it made a second lid
    over(big, rgb(SHADOW), (H.b < EDGE + 0.1) * above * 1.0)
    glowing = 4.9 + 2.5 * np.cos(H.al + 0.3)
    over(big, colours('gx_hole_gas', np.clip(glowing, 1.5, 9.4)), bell(H.b - EDGE - 0.42, 0.34) * np.clip(glowing / 5.0, 0.45, 1) * above)
    for order, dim in ((1, -2.6), (0, 0.0)):
        r, th = H.image[order]
        step, rose, alpha = gas(r, th, H.speed[order], p)
        step = np.clip(step + dim, 0.6, 9.6)
        if order:                     # the underside shows only above the band: below it, it made a second lid
            alpha = alpha * ease((np.sin(H.al) + 0.25) / 0.3)
        tone = colours('gx_hole_gas', step) * (1 - rose[..., None]) + colours('gx_rose', np.minimum(step * 0.85, 5.2)) * rose[..., None]
        over(big, tone, clean(alpha, 0.08))
    im = np.stack([down(big[..., c]) for c in range(3)], axis=-1)
    # stars near the hole, drawn out along circles round it: one pixel thick, unlike in length, brightest off their middle
    for away, deg, long, s in P['arcs']:
        seen = []
        for i in range(8 * long + 1):
            q = i / (8 * long)
            a = math.radians(deg) + (q - 0.5) * long / away
            x, y = math.floor(H.cx + away * math.cos(a)), math.floor(H.cy - away * math.sin(a))
            if (x, y) not in seen and 0 <= x < N and 0 <= y < N:
                # a stair's inner corner is left out, so the line stays thin
                if len(seen) > 1 and abs(seen[-2][0] - x) == 1 and abs(seen[-2][1] - y) == 1:
                    seen.pop()
                seen.append((x, y))
        for i, (x, y) in enumerate(seen):
            q = i / max(len(seen) - 1, 1)
            im[y, x] = colours('gx_star', np.array(s - 9.0 * (q - 0.4) ** 2))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hole')


KEYS = [0, 12, 18, 24, 27, 33, 38, 45]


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
    # the rose threads, whole and half over space: without them the colour fit turns them tan
    ROSES = [hexc(np.array(rgb(pk.shade('gx_rose', i / 2))) * a + np.array(rgb(pk.shade('gx_space', 4.25))) * (1 - a)) for i in range(5, 12) for a in (1.0, 0.7, 0.4)]
    stops = PLAN[False]['space']
    space = [(y, pk.shade('gx_space', float(np.interp(y, [q[0] for q in stops], [q[1] for q in stops])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], space[-1][1]]},
                                 keep=[SHADOW] + [pk.shade('gx_space', i / 4) for i in range(14, 20)] + [pk.shade('gx_hole_gas', i / 2) for i in range(6, 20)] + ROSES)
    moments()
    pk.finish(problems, code)
