"""Neptune: pale blue Neptune over the pink, pitted ice of its moon Triton, dark plumes of gas rising and bending in thin wind, white streaks of cloud on the planet, the Sun just a bright star. Part of The Solar System series.

The picture: we stand on Triton. Its ground fills the lower part of the panel: pinkish nitrogen ice pitted with the dimples and low ridges of the "cantaloupe" terrain, each dimple shaded on the side away from the Sun and lit on the side facing it, the pits shrinking and flattening toward a gently curved horizon. Dark streaks of dust lie on the ice downwind of the vents. Neptune hangs large over the horizon, its lower edge hidden behind the ground: a deep, rich blue globe, lit from the left with a soft terminator on its right, faint darker and paler bands, a pale haze along its lit edge, and thin white streaks of high cloud along its latitudes. The Sun is far away: only a very bright star at the left with a faint round glow, no disc. Two plumes of smoky grey-brown dust stand in front of the planet's lit side, the second shorter and fainter than the first: each rises from a soft foot at a vent on the ice, widening steadily, then the thin wind turns it over a long, gentle curve and it drifts off to the right as a long, faint, widening smear that breaks into a few soft puffs at its far end, paler the further it goes. Their trails lie at different heights.

The story, one a loop: the two plumes rise a little taller and bend further over in the wind, then settle, the gas in their trails drifting along them; a third vent between them puffs a short wisp that leans over at once and fades away; the white cloud streaks slide slowly round the planet, each latitude at its own speed (a streak pattern that repeats round the planet moves one repeat a loop, so the loop closes).

Facts, and where they are bent: Triton's south polar cap is nitrogen ice, pale and pinkish; its geyser plumes rise as dark columns about eight kilometres high and then trail downwind for over a hundred kilometres, leaving dark streaks on the ice; its oldest ground, the cantaloupe terrain, is dimpled with depressions thirty to forty kilometres wide between ridges. Triton keeps one face to Neptune, so from that face Neptune stands still in the sky, about eight degrees across. Neptune is a deeper blue than Uranus, with white high cirrus streaks; from Neptune's distance the Sun is a very bright star, not a disc. Bent: the plumes rise mostly over the polar cap, near the cantaloupe terrain only at its border; here they stand on dimpled ground so both show at once. Neptune is drawn larger than its eight degrees, the plumes and dimples larger than life, and the clouds move far faster than they do. Neptune's dark spots come and go; none is drawn, so the globe never reads as an eye.

Uses the series' ss_ ramps, TEXT_LIGHT, SAFE, SAFE_LIGHT and helpers from the opener (sun_prominence.py), and adds ss_neptune, ss_neptune_cloud, ss_triton and ss_plume.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'neptune-triton'
FRAMES, SPEED = 48, 200
META = {"title": "Neptune", "category": "nature",
        "description": "Neptune hangs blue and huge over the pink, pitted ice of its moon Triton: dark plumes of gas rise and bend in the thin wind, white cloud streaks slide round the planet, and the Sun is only a bright star. #neptune #triton #space #pixelart"}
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
# Neptune and Triton's own
pk.register_ramps({
    # Neptune's clouds from the night side to the lit haze: night ink (0-1), navy (2-3), cobalt (4-5), azure (6-7), pale blue (8-9), ice blue (10)
    'ss_neptune': pk.make_ramp(['#04061A', '#101C44', '#1E3A74', '#3060A4', '#4C82C6', '#88B0E0', '#C8DEF4']),
    # Neptune's high white cirrus, by the light on it: night (0-1), slate (2-3), blue grey (4-6), white (7-10)
    'ss_neptune_cloud': pk.make_ramp(['#060A20', '#22345E', '#5A78A8', '#A6C0E0', '#E2EEFA', '#FAFCFF']),
    # Triton's nitrogen ice: shadow violet (0-1), mauve (2-3), dusky rose (4-5), pale pink (6-7), cream pink (8-9), frost white (10)
    'ss_triton': pk.make_ramp(['#100A16', '#3E2634', '#764C56', '#B07C7C', '#D6A89C', '#ECCCBA', '#FCECDE']),
    # the plumes' dark dust and gas: near black (0-1), umber grey (2-4), grey (5-7), sunlit pale grey (8-10)
    'ss_plume': pk.make_ramp(['#060508', '#16121A', '#2A2428', '#463C3C', '#6C6260', '#9C948E']),
})
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None,
        'ss_neptune': 7.1, 'ss_neptune_cloud': 4.6, 'ss_triton': 5.1, 'ss_plume': 9.7}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9,
              'ss_neptune': 4.4, 'ss_neptune_cloud': 2.9, 'ss_triton': 3.1, 'ss_plume': 7.1}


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


# ---- Neptune

VLAT = math.radians(-18.0)            # we see Neptune from 18 degrees south of its equator (Triton's orbit is tilted about 23 degrees to it)
NORTH = np.array([0.0, math.cos(VLAT), math.sin(VLAT)])
FRONT = np.array([0.0, -math.sin(VLAT), math.cos(VLAT)])

# White cirrus by latitude band: (latitude, repeats round the planet, direction of drift, width in degrees, [(start in the repeat, length, brightness, tilt in degrees)])
# Each band's pattern repeats `repeats` times round, and the band drifts one repeat a loop, so the loop closes; unlike repeats give each latitude its own speed.
CIRRUS = (
    (-27.0, 4, 1, 2.4, ((0.05, 0.42, 1.00, 2.0), (0.60, 0.22, 0.70, -1.0))),
    (-42.0, 5, -1, 1.9, ((0.20, 0.36, 0.85, -1.5),)),
    (21.0, 3, 1, 2.2, ((0.10, 0.30, 0.75, 1.0), (0.55, 0.16, 0.55, 0.0))),
    (-8.0, 6, -1, 1.6, ((0.35, 0.25, 0.45, 0.5),)),
)


def cirrus(lat, lon, p):
    """How much white cloud lies at each (latitude, longitude) at pose p, 0..1."""
    d = np.degrees(lat)
    out = np.zeros(lat.shape)
    for lat0, rep, way, w, pieces in CIRRUS:
        u = ((lon - way * (2 * math.pi / rep) * (p / BEATS)) * rep / (2 * math.pi)) % 1.0
        for u0, ln, br, tilt in pieces:
            a = (u - u0) % 1.0
            inside = a < ln
            t = np.clip(a / ln, 0, 1)
            along = np.sin(math.pi * t) ** 0.8 * (0.75 + 0.25 * np.sin(2 * math.pi * t * 1.7 + u0 * 9))
            centre = lat0 + tilt * (t - 0.5)
            across = np.exp(-((d - centre) / w) ** 2)
            out = np.maximum(out, np.where(inside, br * along * across, 0.0))
    return out


def bands(lat, seed):
    """The cloud step by latitude: a dark band round the high south, the pale polar haze beyond it, a slightly dimmer north, faint thin bands."""
    d = np.degrees(lat)
    b = (7.0
         - 0.75 * ease((-d - 40) / 6) * (1 - ease((-d - 60) / 6))
         + 0.45 * ease((-d - 66) / 6)
         - 0.35 * ease((d - 25) / 12)
         + 0.4 * (vn(d * 1.3, 0 * d, 1.0, seed) - 0.5))
    return b


def neptune(P, p):
    """Neptune at pose p over space: float RGB and its cover (0..1)."""
    cx, cy, R = P['neptune']
    psi = P['psi']
    sun = np.asarray(P['sun_dir'], float)
    sun = sun / np.linalg.norm(sun)
    ss = 4
    off = (np.arange(ss) + 0.5) / ss
    acc = np.zeros((N, N, 3))
    cov = np.zeros((N, N))
    c, s = math.cos(psi), math.sin(psi)
    for oy in off:
        for ox in off:
            X = (XX + ox - cx) / R
            Y = -(YY + oy - cy) / R
            q = X * X + Y * Y
            hit = q < 1
            Z = np.sqrt(np.clip(1 - q, 0, 1))
            n = np.stack([X, Y, Z], -1)
            mu0 = n @ sun
            # into Neptune's own frame: undo the turn on the panel, then the view's latitude
            Xp, Yp = c * X + s * Y, -s * X + c * Y
            npl = np.stack([Xp, Yp, Z], -1)
            lat = np.arcsin(np.clip(npl @ NORTH, -1, 1))
            lon = np.arctan2(Xp, npl @ FRONT)
            lit = np.clip(mu0, 0, 1) ** 0.75 * ease((mu0 + 0.06) / 0.2)
            limb = np.clip(Z, 0.02, 1) ** 0.22
            band = bands(lat, P['seed'])
            haze = 1.3 * (1 - Z) ** 2.5 * ease(mu0 / 0.4)
            step = 0.7 + (band - 0.7) * lit * limb + haze
            globe = colours('ss_neptune', step)
            cl = cirrus(lat, lon, p) * ease((mu0 + 0.02) / 0.15) * P['quiet']
            cstep = 1.0 + 8.6 * np.clip(mu0, 0, 1) ** 0.5
            globe = globe * (1 - 0.92 * cl[..., None]) + colours('ss_neptune_cloud', cstep) * (0.92 * cl[..., None])
            acc += np.where(hit[..., None], globe, 0.0)
            cov += hit
    cov /= ss * ss
    col = acc / (ss * ss) / np.maximum(cov, 1e-6)[..., None]
    return col, cov


# ---- Triton's ground, in perspective: X across, Z away from us, the eye one unit over the ice

def dimples(X, Z, seed):
    """The cantaloupe ground's height: round dimples of unlike size on a jittered grid, each with a low raised rim, and two long low ridges."""
    cell = 1.0
    gx, gz = X / cell, Z / cell
    ix, iz = np.floor(gx), np.floor(gz)
    H = np.zeros(X.shape)
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            cx_, cz_ = ix + dx, iz + dz
            h1, h2, h3 = (_hash(cx_, cz_, seed + j) for j in range(3))
            sx = cx_ + 0.15 + 0.7 * h1
            sz = cz_ + 0.15 + 0.7 * h2
            r = 0.42 + 0.34 * h3
            d = np.hypot(gx - sx, (gz - sz) * 1.15) / r
            H += np.where(d < 1, -(1 - d * d), 0.0) * (0.55 + 0.45 * h3) + 0.35 * np.exp(-((d - 1.0) / 0.13) ** 2)
    H *= 0.09
    for a, b, wv, ph in ((0.55, -1.2, 0.35, 0.3), (-0.38, 1.6, 0.25, 2.0)):
        u = Z - (a * X + b) + wv * np.sin(X * 1.3 + ph)
        H += 0.05 * np.exp(-(u / 0.12) ** 2)
    return H


SUN_G = np.array([-0.80, 0.36, 0.48])     # toward the Sun from the ice: low on the left, a little beyond
SUN_G = SUN_G / np.linalg.norm(SUN_G)


def ground(P):
    """Triton's ice, still all loop: float RGB and its cover (0..1), with the dark streaks downwind of the vents."""
    F, HF = 60.0, 36.0
    ss = 3
    off = (np.arange(ss) + 0.5) / ss
    acc = np.zeros((N, N, 3))
    cov = np.zeros((N, N))
    vents = []
    for bx, by in P['vents']:
        r = by + 0.5 - horizon_at(P, bx + 0.5)
        Zb = HF / r
        vents.append(((bx + 0.5 - 32) * Zb / F, Zb))
    for oy in off:
        for ox in off:
            x, y = XX + ox, YY + oy
            hz = horizon_at(P, x)
            r = y - hz
            on = r > 0
            r = np.maximum(r, 0.05)
            Z = HF / r
            X = (x - 32) * Z / F
            e = 0.004
            fade = ease((10 - Z) / 6)                 # far off the pits are smaller than a pixel: let them go smooth
            H = dimples(X, Z, P['seed']) * fade
            Hx = (dimples(X + e, Z, P['seed']) * fade - H) / e
            Hz = (dimples(X, Z + e, P['seed']) * fade - H) / e
            n = np.stack([-Hx, np.ones_like(Hx), -Hz], -1)
            n /= np.linalg.norm(n, axis=-1, keepdims=True)
            light = n @ SUN_G - SUN_G[1]
            alb = 0.25 * (vn(X * 3, Z * 3, 1.0, 7) - 0.5) + 0.6 * (vn(X * 0.6, Z * 0.6, 1.0, 9) - 0.5)
            step = P['ice'] + 0.35 * ease((Z - 4) / 20) + 5.5 * light + alb
            # dark dust streaks, laid downwind (to the right) of each vent and of a few older ones
            dark = np.zeros(X.shape)
            for (vx, vz), (ln, wd, slant) in zip(vents + list(P['old_vents']), P['streaks']):
                along = X - vx
                acr = (Z - vz) - slant * along
                f = ease(along / 0.3) * (1 - ease((along - ln * 0.5) / (ln * 0.5)))
                w = wd * (0.5 + 0.7 * np.clip(along / ln, 0, 1))
                dark = np.maximum(dark, f * np.exp(-(acr / w) ** 2) * (0.7 + 0.3 * vn(along * 4, acr * 10, 1.0, 3)))
            step = step - 2.2 * dark
            col = colours('ss_triton', np.clip(step, 1.4, 9.4))
            col = col * (1 - 0.25 * dark[..., None]) + colours('ss_plume', np.full(dark.shape, 3.4)) * (0.25 * dark[..., None])
            acc += np.where(on[..., None], col, 0.0)
            cov += on
    cov /= ss * ss
    return acc / (ss * ss) / np.maximum(cov, 1e-6)[..., None], cov


def horizon_at(P, x):
    """The horizon's row at column x: a small world's gentle curve with a few low swells."""
    x = np.asarray(x, float)
    return P['horizon'] + 0.0014 * (x - P['crest']) ** 2 - 1.1 * ease(1 - np.abs(x - P['swell'][0]) / P['swell'][1]) + 0.5 * (vn(x, 0 * x, 7.0, 4) - 0.5)


# ---- the plumes

def plume(bx, by, h, trail, end, bend, opacity, flow, w0=0.75, spread=0.11, puffs=1.0, start=90.0):
    """A plume's density and how dark it is along its length, over the panel. The gas is followed from the vent along one smooth path: it rises straight for about `h` pixels, then the wind turns it over a long, gentle curve (`bend` pixels of path) until it heads right at `end` degrees above level, and drifts on for the rest of `trail`. It widens steadily all the way, its darkness fades as it goes, so the top is lighter than the base, and near its far end it breaks into two or three soft puffs that drift along it. No corner, no knot, no bar."""
    D = np.zeros((N, N))
    S = np.zeros((N, N))
    total = h + trail
    n = max(int(total * 5), 10)
    x, y = bx, by
    dd = total / (n - 1)
    head0, head1 = math.radians(start), math.radians(end)
    for i in range(n):
        d = i * dd
        t = d / total
        head = head0 + (head1 - head0) * float(ease((d - h) / bend))
        w = w0 + spread * d
        lump = 0.5 + 0.5 * math.cos(d * 0.75 - flow)
        brk = float(ease((t - 0.55) / 0.3)) * puffs
        a = opacity * (0.55 + 0.45 * float(ease(d / 4.0))) * max(0.0, 1 - t) ** 0.45 * (0.9 - 0.3 * float(ease((d - h * 0.6) / (bend + 2)))) * ((1 - brk) + brk * lump ** 1.6)
        g = a * np.exp(-((XX + 0.5 - x) ** 2 + (YY + 0.5 - y) ** 2) / (2 * w * w))
        take = g > D
        D = np.where(take, g, D)
        S = np.where(take, t, S)
        x += dd * math.cos(head)
        y -= dd * math.sin(head)
    return D, S


def lay_plume(im, DS):
    """Smoky grey-brown dust over whatever is behind, darkest at the vent and paler along the trail; the column's sunward side a little lighter."""
    D, S = DS
    left = np.zeros_like(D)
    left[:, 1:] = D[:, :-1]
    edge = np.clip((D - left) * 2, 0, 1) * (1 - S)
    step = 2.8 + 2.0 * S + 1.2 * edge
    over(im, colours('ss_plume', quant(step, 4)), quant(np.clip(D, 0, 0.82), 16))


# ---- the plan of each version

PLAN = {
    True: dict(
        neptune=(40.0, 28.0, 22.5),
        psi=math.radians(24.0),
        sun_dir=(-0.72, 0.22, 0.66),
        horizon=43.0, crest=30.0, swell=(10.0, 12.0), ice=5.9,
        space=[(0, 1.3), (43, 2.4)],
        sun=(6, 11),
        stars=((14, 3, 5.6, 'h'), (3, 30, 5.0, ''), (60, 4, 5.3, 'v'), (28, 2, 4.8, '')),
        vents=((24, 44), (41, 45), (33, 44)),
        old_vents=((-2.6, 3.4), (1.2, 2.2)),
        streaks=((3.2, 0.10, 0.06), (2.4, 0.08, -0.04), (1.4, 0.06, 0.0), (2.6, 0.09, 0.05), (1.8, 0.07, -0.03)),
        plumes=((24.0, 44.5, 11.0, 26.0, 14.0, 13.0, 0.0),      # vent x, y, straight rise, trail, end heading in degrees, length of the bend, phase
                (41.0, 45.0, 6.0, 15.0, 4.0, 9.0, 1.4)),
        puff=(33.0, 44.5, 6.0),
        quiet=1.0,
        spread=0.10,
        second_start=90.0,
        seed=5,
    ),
    False: dict(
        neptune=(60.0, 50.0, 28.0),
        psi=math.radians(24.0),
        sun_dir=(-0.72, 0.22, 0.66),
        horizon=47.0, crest=44.0, swell=(14.0, 14.0), ice=5.9,
        space=[(0, 1.3), (28, 1.9), (47, 2.4)],
        sun=(5, 33),
        stars=((4, 8, 5.4, 'h'), (58, 6, 5.2, ''), (9, 52, 4.8, ''), (61, 17, 5.0, 'v')),
        vents=((38, 48), (60, 48), (48, 48)),
        old_vents=((-3.0, 3.0),),
        streaks=((3.0, 0.10, 0.06), (2.0, 0.08, -0.04), (1.2, 0.06, 0.0), (2.4, 0.09, 0.05)),
        plumes=((38.0, 48.5, 8.0, 24.0, 12.0, 11.0, 0.0),
                (58.0, 48.5, 2.0, 12.0, 6.0, 7.0, 1.4)),
        puff=(49.0, 48.5, 5.0),
        spread=0.09,
        second_start=55.0,
        quiet=1 - ease((58 - XX) / 3) * ease((32 - YY) / 3),     # the clouds thin out before they reach the still field beside the clock
        seed=5,
    ),
}


def puff_at(p):
    """The third vent's puff: quiet, then a short column that grows and leans over poses 8 to 16, then fades by pose 24, quiet again."""
    grow = float(ease((p - 8) / 8))
    fade = 1 - float(ease((p - 15) / 9))
    return grow, fade


_STILL = {}
_GROUND = {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    sp = np.interp(YY, [q[0] for q in P['space']], [q[1] for q in P['space']])
    im = colours('ss_space', quant(sp))
    for x, y, s, side in P['stars']:
        im[y, x] = colours('ss_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('ss_star', np.array(s - 2.5))
    # the Sun: one very bright pixel with a faint round glow
    sx, sy = P['sun']
    d = np.hypot(XX - sx, YY - sy)
    over(im, colours('ss_star', np.full(d.shape, 7.0)), quant(0.16 * np.exp(-(d / 1.9) ** 2) * (d > 0), 32))
    im[sy, sx] = colours('ss_star', np.array(9.9))
    col, cov = neptune(P, p)
    over(im, col, cov)
    if art not in _GROUND:
        _GROUND[art] = ground(P)
    gcol, gcov = _GROUND[art]
    over(im, gcol, gcov)
    # the plumes stand on the ice in front of Neptune
    s = 0.5 - 0.5 * math.cos(TURN * p)
    for bx, by, h, trail, end, bend, ph in P['plumes']:
        sw = 0.5 - 0.5 * math.cos(TURN * p - 0.35 * ph) if ph else s
        op, start = (1.0, 90.0) if ph == 0 else (0.85, P['second_start'])
        lay_plume(im, plume(bx, by, h + 1.5 * sw, trail + 2.5 * sw, end - 5.0 * sw, bend + 1.5 * sw, op, TURN * p * 2, spread=P['spread'], start=start))
    grow, fade = puff_at(p)
    if grow * fade > 0.02:
        bx, by, h = P['puff']
        lay_plume(im, plume(bx, by, 0.4 * h * grow, 1.5 + 0.9 * h * grow, 30.0, 0.5 * h, 0.75 * fade * ease(grow / 0.6),
                            TURN * p * 2, w0=0.7, spread=0.16, puffs=0.6, start=58.0))
    im = np.clip(im, 0, 255).round()
    if not art:                       # nothing changes beside the clock: there the face keeps its first frame
        if k == 0:
            _STILL['face0'] = im.copy()
        elif 'face0' not in _STILL:
            scene(False, 0)
        calm = (XX >= 9) & (XX <= 55) & (YY <= 28)
        im[calm] = _STILL['face0'][calm]
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([scene(art, k) for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'neptune')


KEYS = [0, 9, 15, 21, 27, 33, 39, 45]


def moments():
    """Eight moments of each version at 8x, and at 1x and 2x together, every frame at 2x, and the subject at 8x."""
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
        box = (12, 4, 64, 60) if version == 'art' else (24, 22, 64, 62)
        Image.fromarray(fr[0].astype('uint8')).crop(box).resize(((box[2] - box[0]) * 8, (box[3] - box[1]) * 8), Image.NEAREST).save(
            os.path.join(folder, f'zoom-subject-{version}.png'))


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
                                 skies={'space': space}, background={'gradient': [space[0][1], '#94727E']})
    moments()
    pk.finish(problems, code)
