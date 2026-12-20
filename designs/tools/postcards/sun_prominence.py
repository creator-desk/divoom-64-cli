"""The Sun: the Sun's edge fills the lower half, its grains of light boiling, a dark sunspot pair, a loop of glowing gas arching up, and Mercury crossing as a tiny black dot. Opener of The Solar System series.

The picture: we are close to the Sun, so its edge is a wide arc across the panel, highest on the left and falling to the right, with deep blue-black space above. The disc darkens and reddens toward its edge (limb darkening): pale gold where we see it face on, orange, then deep red at the very rim. Its whole face is grained with convection cells, bright in the middle with darker lanes between, squeezed flat near the edge, where they also fade. A thin ragged red rim (the chromosphere) and a faint warm haze lie just above the edge. Low on the disc to the left sits a sunspot pair of unlike sizes, tilted along the limb: each a dark umbra in a lighter, streaked penumbra, with a few small pores between and bright faculae round the group. Over the limb on the right, a loop of glowing gas stands on the magnetic field: one arch of ragged threads of unlike brightness, with gaps, that all follow its curve from foot to foot, as bundled field lines do; a branch peels off the left leg, another off the right, a faint wisp rides above the top, and each foot flares a little into the red rim, with a soft glow under it.

The story, one a loop: the grains boil all the time, each cell slowly brightening and dimming in its own time; the loop swells up a few pixels and brightens, then settles, while knots of gas drain down both legs to the surface; Mercury, a small round black dot, slides in over the limb and crosses the lower disc and off the panel's edge.

Facts, and where they are bent: granules are about 1,500 km across, far smaller than a pixel at this scale; they are drawn many times larger so that they show, and they boil much faster than their 8 to 20 minutes. Mercury's dot is about 1/160 of the Sun's width: at this scale about 1.3 px, drawn 2 px. A white-light disc and a glowing red prominence are seen together here; in life the prominence needs a filter or an eclipse.

For the series: TEXT_LIGHT (for dark space) and TEXT (for a bright field such as a sunlit sky), and the shared ss_ ramps: ss_space, ss_star, ss_rim (a world's sunlit edge), ss_photosphere, ss_prominence, ss_sun_spot and ss_sun_glow. SAFE holds the lowest step of each ramp that may lie behind TEXT at 4.5:1, SAFE_LIGHT the highest that may lie behind TEXT_LIGHT (None: no step may). Helpers: beat, ease, vn, colours, quant, over, disc_geometry, surface_at, granules, spot, strand, loop_light, blur.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sun-prominence'
FRAMES, SPEED = 48, 200
META = {"title": "The Sun", "category": "nature",
        "description": "Close to the Sun: its grains of light boil, a sunspot pair sits dark on the disc, a ragged loop of glowing gas rises over the edge, and Mercury crosses as a tiny black dot. #sun #space #pixelart"}
# the series' light pair, for dark space: a clock in warm white and a date in pale sky blue
TEXT_LIGHT = ('#FFF4E4', '#A6CCFF')
# the series' dark pair, for a bright field (a sunlit sky, a lit plain): a clock in ink navy and a date in deep wine
TEXT = ('#0A0C2E', '#4A0A26')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # space: blue black (0-2), midnight (3-5), dim blue (6-8), haze (9-10). Open space sits at 1-2.5
    'ss_space': pk.make_ramp(['#020308', '#070A1A', '#0E1430', '#1A2450', '#304078', '#5A6CA8']),
    # stars: dim blue grey (0-2), cool grey (3-5), white (6-8), warm white (9-10). A star is one pixel at 5-10, its dimmer neighbour on one axis 2-3 steps lower
    'ss_star': pk.make_ramp(['#141A34', '#3A4670', '#8090BC', '#D4DCF0', '#FFFAEE']),
    # a world's sunlit edge, from the night side through the terminator to the lit rim: ink blue (0-2), slate blue (3-4), pale grey blue (5-6), cream (7-8), warm white (9-10)
    'ss_rim': pk.make_ramp(['#0C1030', '#2E3C6C', '#7C8CB4', '#DCDAD4', '#FFF6E2']),
    # the Sun's photosphere in white light: deep red at the very limb (0-1), red orange (2-3), orange (4-5), gold (6-7), pale gold (8-9), cream (10)
    'ss_photosphere': pk.make_ramp(['#5C1010', '#B83A16', '#F2801E', '#FFC24C', '#FFF0BC']),
    # glowing gas over space (prominences, a chromosphere's rim, a comet's glow if red): ink crimson (0-1), crimson (2-3), red (4-5), orange (6-7), gold (8-9), cream (10)
    'ss_prominence': pk.make_ramp(['#22060E', '#5E0C18', '#AA2018', '#E8541E', '#FFA444', '#FFEEC0']),
    # sunspots: near-black maroon umbra (0-2), brown (3-4), rust penumbra (5-7), orange (8-10) to meet the photosphere
    'ss_sun_spot': pk.make_ramp(['#120406', '#38100C', '#6A2412', '#A8461C', '#D87630']),
    # the Sun's warm haze laid over space near it: space (0-1), plum (2-4), maroon (5-7), rust (8-10)
    'ss_sun_glow': pk.make_ramp(['#070A1A', '#1E1022', '#3E1620', '#6E2618', '#A8461C']),
})
SS = ('ss_space', 'ss_star', 'ss_rim', 'ss_photosphere', 'ss_prominence', 'ss_sun_spot', 'ss_sun_glow')
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9}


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


# ---- the disc

def disc_geometry(cx, cy, R):
    """For every pixel: distance from the disc's centre r, how far it faces us mu (1 face on, 0 at the limb), how much of it the disc covers, and its place on the surface (a: along the radius, b: along the limb), in pixels, so that marks drawn there foreshorten toward the limb."""
    dx, dy = XX + 0.5 - cx, YY + 0.5 - cy
    r = np.hypot(dx, dy)
    q = np.clip(r / R, 0, 1)
    mu = np.sqrt(1 - q * q)
    cover = np.clip(R - r + 0.5, 0, 1)
    a = R * np.arcsin(q)
    b = r * np.arctan2(dx, -dy)
    return r, mu, cover, a, b


def surface_at(cx, cy, R, x, y):
    """The surface place (a, b) of the panel point (x, y)."""
    dx, dy = x - cx, y - cy
    r = math.hypot(dx, dy)
    return R * math.asin(min(1.0, r / R)), r * math.atan2(dx, -dy)


def granules(a, b, p, size=3.2, seed=11):
    """Convection cells on the surface coordinates (a, b): returns (cell light, lane depth), each 0..1-ish. Each cell is a jittered seed; its light swells and fades once a loop in its own time, and its seed wanders about a third of a pixel and back, so the lanes shift softly and nothing blinks."""
    ga, gb = a / size, b / size
    ia, ib = np.floor(ga), np.floor(gb)
    f1 = np.full(a.shape, 9.0)
    f2 = np.full(a.shape, 9.0)
    lit = np.zeros(a.shape)
    for da in (-1, 0, 1):
        for db in (-1, 0, 1):
            ca, cb = ia + da, ib + db
            h1, h2, h3, h4 = (_hash(ca, cb, seed + j) for j in range(4))
            wob = TURN * p + 2 * math.pi * h4
            sa = ca + 0.15 + 0.7 * h1 + 0.11 * np.cos(wob)
            sb = cb + 0.15 + 0.7 * h2 + 0.11 * np.sin(wob)
            d = np.hypot(ga - sa, gb - sb)
            own = 0.55 * (h3 - 0.5) + 0.42 * np.sin(TURN * p + 2 * math.pi * _hash(ca, cb, seed + 7))
            nearer = d < f1
            f2 = np.where(nearer, f1, np.minimum(f2, d))
            lit = np.where(nearer, own, lit)
            f1 = np.where(nearer, d, f1)
    lane = np.exp(-((f2 - f1) / 0.22) ** 2)
    core = np.clip(1 - f1 / 0.75, 0, 1)
    return lit + 0.25 * core, lane


def spot(a, b, at, pen, umb, seed, tilt=0.0):
    """A sunspot centred at the surface place `at`: (penumbra 0..1 weight, umbra 0..1 weight, streak -1..1). pen and umb: the radii in surface pixels. The outline is uneven, and the umbra sits a little off centre."""
    da, db = a - at[0], b - at[1]
    ang = np.arctan2(da, db) + tilt
    d = np.hypot(da, db)
    wob = 1 + 0.16 * np.sin(3 * ang + seed) + 0.10 * np.sin(5 * ang + 2 * seed) + 0.07 * np.sin(2 * ang - seed)
    pw = ease((pen * wob - d) / 0.9 + 0.5)
    du, dv = a - at[0] + 0.35 * umb, b - at[1] - 0.2 * umb
    uw = ease((umb * (1 + 0.14 * np.sin(2 * np.arctan2(du, dv) + seed)) - np.hypot(du, dv)) / 0.8 + 0.5)
    streak = np.sin(9 * ang + seed)
    return pw, uw, streak


# ---- the loop of gas

def strand(cx, cy, R, th0, th1, h, lean, wig, ph, n=160):
    """The path of one thread of the loop: from the limb at angle th0 to the limb at th1 (radians round the disc's centre, 0 straight up), rising to h pixels over the limb, its top shifted toward one foot by `lean`, with a slow wiggle of `wig` px. Returns (points n x 2, s along it 0..1)."""
    s = np.linspace(0, 1, n)
    u = s + lean * np.sin(math.pi * s)
    th = th0 + (th1 - th0) * u
    up = h * np.sin(math.pi * s) ** 0.8 + wig * np.sin(2 * math.pi * s + ph) * np.sin(math.pi * s)
    rr = R - 0.6 + up
    return np.stack([cx + rr * np.sin(th), cy - rr * np.cos(th)], axis=1), s


def loop_light(cx, cy, R, threads, p, rise, swell):
    """How bright the loop is at each pixel, 0..1. threads: (foot angle, foot angle, height, lean, width, strength, wiggle, seed[, first and last share of its length drawn]). rise: 0..1, how far the loop has swollen; swell: the share of its height it then gains. Knots of gas run down both legs from the top, each once a loop in its own time."""
    pix = np.stack([XX.ravel() + 0.5, YY.ravel() + 0.5], axis=1)
    acc = np.ones(N * N)
    for i, (t0, t1, h, lean, w, strong, wig, seed, *part) in enumerate(threads):
        s0, s1 = part or (0.0, 1.0)
        pts, s = strand(cx, cy, R, t0, t1, h * (1 + swell * rise), lean, wig, seed)
        d2 = ((pix[:, None, :] - pts[None, :, :]) ** 2).sum(-1)
        j = np.argmin(d2, axis=1)
        d = np.sqrt(d2[np.arange(N * N), j])
        sj = s[j]
        # uneven along its length: clumps and thin gaps, fixed on the thread
        along = np.clip(1.8 * vn(sj * 40.0, 0 * sj + i * 7.0, 3.0, seed) - 0.4, 0.05, 1.1)
        # a thread may be only a part of a loop: a wisp over the top, a branch peeling off a leg, fading at its loose ends
        along = along * ease((sj - s0) / 0.08 + (s0 == 0) * 9) * ease((s1 - sj) / 0.08 + (s1 == 1) * 9)
        # knots draining down both legs: each starts at the top and slides to a foot
        knots = 0.0
        for kk in range(3):
            u = (p / BEATS + _hash(float(i), float(kk), seed + 3) + kk / 3.0) % 1.0
            leg = 0.5 - 0.5 * u if kk % 2 == 0 else 0.5 + 0.5 * u
            knots = knots + 0.55 * math.sin(math.pi * u) * np.exp(-((sj - leg) / 0.05) ** 2)
        feet = ease(np.minimum(sj, 1 - sj) / 0.10)
        light = strong * (along + knots) * (0.75 + 0.25 * rise)
        flare = w * (1.0 + 0.7 * (1 - feet))          # each foot widens a little into the chromosphere
        acc *= 1 - np.clip(light * np.exp(-(d / flare) ** 2), 0, 0.97)
    return (1 - acc).reshape(N, N)


def blur(a, r=2.0):
    """A soft glow of a field: a separable gaussian of radius r."""
    k = np.exp(-(np.arange(-6, 7) / r) ** 2)
    k /= k.sum()
    out = np.apply_along_axis(lambda v: np.convolve(v, k, mode='same'), 0, a)
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode='same'), 1, out)


# ---- the plan of each version

PLAN = {
    True: dict(
        disc=(8.0, 132.0, 106.0),
        space=[(0, 1.3), (30, 2.0), (63, 2.4)],
        stars=((4, 5, 6.5, 'h'), (57, 3, 8.0, 'v'), (21, 13, 5.2, ''), (40, 2, 5.6, ''), (61, 21, 5.0, ''), (2, 17, 5.4, '')),
        # (foot angle, foot angle, height, lean, width, strength, wiggle, seed): the loop over the limb on the right: one arch of bundled threads that follow its curve from foot to foot
        threads=((0.198, 0.434, 13.5, 0.01, 1.10, 0.85, 1.4, 1.0),
                 (0.207, 0.425, 12.0, 0.00, 0.90, 0.80, 1.2, 2.6),
                 (0.191, 0.442, 15.0, 0.02, 0.80, 0.60, 1.6, 4.4),
                 (0.214, 0.418, 10.5, -0.01, 0.90, 0.55, 1.0, 5.3),
                 (0.186, 0.447, 16.5, 0.03, 0.60, 0.40, 1.5, 0.2),
                 (0.196, 0.440, 19.5, 0.02, 0.60, 0.32, 1.0, 3.5, 0.28, 0.72),
                 (0.186, 0.400, 8.5, 0.00, 0.55, 0.45, 0.6, 8.1, 0.0, 0.33),
                 (0.210, 0.452, 12.5, 0.04, 0.55, 0.40, 0.8, 9.2, 0.62, 1.0)),
        swell=0.16,
        spots=(((14.0, 53.0), 3.8, 1.8, 1.0), ((27.0, 45.5), 2.6, 1.15, 2.5)),
        pores=((21.0, 50.5),),
        mercury=((61.0, 36.0), (38.0, 68.0)),
    ),
    False: dict(
        disc=(4.0, 150.0, 122.0),
        space=[(0, 1.3), (30, 2.0), (63, 2.4)],
        stars=((3, 6, 6.0, 'h'), (60, 11, 7.0, 'v'), (6, 23, 5.0, '')),
        threads=((0.345, 0.490, 8.6, 0.01, 1.10, 0.85, 0.9, 1.0),
                 (0.352, 0.483, 7.8, 0.00, 0.90, 0.80, 0.8, 2.6),
                 (0.339, 0.497, 9.6, 0.02, 0.75, 0.55, 1.0, 4.4),
                 (0.357, 0.477, 6.6, -0.01, 0.85, 0.55, 0.6, 5.3),
                 (0.343, 0.495, 11.2, 0.02, 0.55, 0.32, 0.6, 3.5, 0.28, 0.72),
                 (0.335, 0.470, 5.6, 0.00, 0.55, 0.45, 0.3, 8.1, 0.0, 0.34)),
        swell=0.07,
        spots=(((13.0, 50.0), 3.6, 1.7, 1.0), ((25.5, 43.5), 2.5, 1.1, 2.5)),
        pores=((19.5, 47.5),),
        mercury=((63.0, 37.0), (40.0, 68.0)),
    ),
}

# Mercury, a 2 x 2 dot on whole pixels, along its path at each pose: it enters over space (unseen against the dark), crosses the limb and the disc, and leaves the panel; it jumps back only while it is off the panel
MERCURY_LEAD = 0.33


def rise_at(p):
    """The loop's swell, 0..1: quiet, up over poses 6-14, held, settling over 20-29, quiet."""
    return float(np.interp(p, [0, 6, 14, 20, 29, 32], [0, 0, 1, 1, 0, 0]))


_STILL = {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    cx, cy, R = P['disc']
    r, mu, cover, a, b = disc_geometry(cx, cy, R)
    out = r - R
    # space, with the Sun's warm haze close over its edge
    sp = np.interp(YY, [q[0] for q in P['space']], [q[1] for q in P['space']])
    im = colours('ss_space', quant(sp))
    haze = np.clip(np.exp(-np.clip(out, 0, None) / 3.0) * (out > -1), 0, 1)
    glow_step = quant(1.0 + 4.0 * haze)
    over(im, colours('ss_sun_glow', glow_step), quant(0.7 * haze, 8))
    # stars, a pixel each, some with a dimmer neighbour on one axis only
    for x, y, s, side in P['stars']:
        im[y, x] = colours('ss_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('ss_star', np.array(s - 2.5))
    # the chromosphere: a thin ragged red rim just over the limb, with short spicules
    ang = np.arctan2(XX + 0.5 - cx, -(YY + 0.5 - cy)) * R
    spic = 0.8 + 1.6 * vn(ang, 0 * ang, 1.7, 21) ** 2
    rim = np.exp(-np.clip(out, 0, None) / (0.55 * spic)) * (out > -1.0)
    over(im, colours('ss_prominence', quant(2.0 + 2.5 * rim, 2)), quant(np.clip(1.25 * rim, 0, 1), 8))
    # the loop: a soft glow under ragged threads
    light = loop_light(cx, cy, R, P['threads'], p, rise_at(p), P['swell'])
    halo = blur(light, 2.2)
    over(im, colours('ss_prominence', quant(1.5 + 3.0 * halo, 2)), quant(np.clip(1.6 * halo, 0, 0.75), 8))
    over(im, colours('ss_prominence', quant(2.5 + 6.2 * light ** 0.8, 2)), quant(np.clip(1.5 * light, 0, 1), 8))
    # the photosphere: limb darkening, then the grains
    base = np.minimum(1.2 + 10.5 * mu ** 0.75, 9.6)
    lit, lane = granules(a, b, p)
    contrast = 0.25 + 0.75 * mu ** 0.7
    step = base + contrast * (0.5 * lit - 0.9 * lane)
    # faculae: bright patches round the spot group, plainest toward the limb
    ga, gb = surface_at(cx, cy, R, *P['spots'][0][0])
    ha, hb = surface_at(cx, cy, R, *P['spots'][1][0])
    ma, mb = (ga + ha) / 2, (gb + hb) / 2
    dfac = np.hypot((a - ma) / 1.3, b - mb)
    fac = ease((12.0 - dfac) / 4.0) * ease((dfac - 4.0) / 2.0) * (vn(a, b, 2.2, 31) > 0.55)
    step = step + fac * (0.6 + 0.8 * (1 - mu))
    sun = colours('ss_photosphere', quant(step))
    # the sunspots: penumbra with faint streaks, umbra, and small pores between
    pen_all, umb_all, streaks = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    for (sx, sy), pen, umb, seed in P['spots']:
        at = surface_at(cx, cy, R, sx + 0.5, sy + 0.5)
        pw, uw, st = spot(a, b, at, pen, umb, seed)
        streaks = np.where(pw > pen_all, st, streaks)
        pen_all, umb_all = np.maximum(pen_all, pw), np.maximum(umb_all, uw)
    for i, (sx, sy) in enumerate(P['pores']):
        at = surface_at(cx, cy, R, sx + 0.5, sy + 0.5)
        pw = ease((0.75 + 0.25 * (i % 2) - np.hypot(a - at[0], b - at[1])) / 0.7 + 0.5)
        pen_all = np.maximum(pen_all, 0.75 * pw)
    spot_step = quant(5.8 + 0.5 * streaks - 4.6 * umb_all, 2)
    over(sun, colours('ss_sun_spot', spot_step), quant(pen_all, 4))
    over(im, sun, cover)
    # Mercury: a small round black dot
    (x0, y0), (x1, y1) = P['mercury']
    u = (p / BEATS + MERCURY_LEAD) % 1.0
    mx, my = math.floor(x0 + (x1 - x0) * u), math.floor(y0 + (y1 - y0) * u)
    dot = (XX >= mx) & (XX <= mx + 1) & (YY >= my) & (YY <= my + 1)
    im[dot] = colours('ss_space', np.array(0.0))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sun')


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
    """Each pair at 4.55:1 or more on every step its SAFE table allows, and every ss_ ramp in both tables."""
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('ss_')}
    for pair, table, lit in ((TEXT, SAFE, True), (TEXT_LIGHT, SAFE_LIGHT, False)):
        for name, v in table.items():
            if v is None:
                continue
            steps = range(round(v * 10), 101) if lit else range(round(v * 10) + 1)
            low = min(pk.contrast(rgb(t), rgb(pk.shade(name, i / 10))) for t in pair for i in steps)
            assert low >= 4.55, (pair, name, low)


if __name__ == '__main__':
    check_pairs()
    space = [(y, pk.shade('ss_space', float(np.interp(y, [q[0] for q in PLAN[False]['space']], [q[1] for q in PLAN[False]['space']])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], '#A8461C']})
    moments()
    pk.finish(problems, code)
