"""Uranus: the pale blue-green globe tipped right over on its side, its thin dark rings standing nearly upright round it, its five main moons rising and falling beside it. Part of The Solar System series.

The picture: Uranus, smooth and almost featureless, fills the middle of deep blue-black space, lit from the left. Its axis lies nearly level: the north pole points left, toward the Sun, and a faint darker collar round the pale polar cap near the left limb shows where it points; the right side falls through a soft terminator to a night side a shade above space. The rings lie in the planet's equator, so they stand up as a tall, narrow ellipse running off the panel's top and bottom: a faint grey band of the eight inner rings and outside it the narrow epsilon ring, the brightest. The ellipse's near half crosses in front of the globe on the right, laying a thin dark line and its shadow across the disc; its far half passes behind the globe on the left. Small grey-brown moons, warmer than the blue-white stars, slide out from behind the globe's limb and climb or sink away along their own upright paths: Miranda the smallest, Ariel the brightest, dark Umbriel, then Titania and Oberon, the largest, each lit on its left with a darker right side. The face shows the planet low on the right under the clock, turned a little, with four moons (Ariel left out) below and to the left of it.

The story, one a loop: each moon comes out from behind the globe on the far side of its path and moves off the panel, the inner ones faster; then, out of sight, it starts again behind the globe, so the loop closes where no one sees it.

Facts, and where they are bent: Uranus's axis is tipped 98 degrees. This is the equinox-era geometry, seen from near the planet's equatorial plane (the line of sight 14 degrees north of it), as Earth saw it around the 2007 equinox or a passing craft would: not the October 2027 view from Earth, which looks down 79 degrees onto the north pole and shows the rings as near circles. The Sun stands high over the northern hemisphere (68 degrees over the ring plane here, 57 on the face; 77 in 2027, by JPL Horizons), so the north pole is the lit one. The bright north polar collar near latitude 60 is from Keck and Hubble images, drawn faint. The rings are drawn at their true radii: the inner eight 1.64 to 1.89 planet radii from the centre, the epsilon ring at 2.00 (eccentricity 0.008, 20 to 96 km wide); in life they are a few kilometres wide and as dark as coal, so they are drawn far brighter and wider. The moons orbit in the equatorial plane (Miranda tilted four degrees, drawn flat), with periods of 1.41 (Miranda), 2.52 (Ariel), 4.14 (Umbriel), 8.71 (Titania) and 13.46 (Oberon) days and true speeds of 6.7, 5.5, 4.7, 3.6 and 3.2 km/s. Bent: their paths are drawn far closer in than they are (Miranda's lies five planet radii out, Oberon's twenty-three; here 2.25 to 3.22), the moons many times larger, and they move many thousands of times faster than they do. The inner three keep their true speeds beside each other; Titania and Oberon are drawn a little quicker (1.00 and 0.96 against Miranda's 1.45, where truth is 0.79 and 0.69) so each crosses its stretch within one loop.

Uses the series' ss_ ramps, TEXT_LIGHT, SAFE, SAFE_LIGHT and helpers from the opener (sun_prominence.py), and adds ss_uranus_globe, ss_uranus_cap, ss_uranus_ring and ss_uranus_moon. Helpers: beat, vn, ease, colours, quant, over, basis, hit_globe, ring_at, render, orbit, hidden, moon_pass, moon_at, moon_cells, check_layout.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'uranus-tilt'
FRAMES, SPEED = 48, 200
META = {"title": "Uranus", "category": "nature",
        "description": "Uranus tipped right over on its side, seen from near its equator: a pale blue-green globe with its north pole toward the Sun, its thin dark rings standing upright round it, and small moons rising out from behind it. #uranus #space #pixelart"}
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
pk.register_ramps({
    # Uranus's clouds from the night side to full light: night navy (0-1), deep teal (2-3), teal (4-5), sea green blue (6-7), pale cyan (8-9), ice (10)
    'ss_uranus_globe': pk.make_ramp(['#060C16', '#102A36', '#22525C', '#3E7E86', '#68AAB0', '#98CED0', '#C2E8E6']),
    # the north polar cap's paler haze, the same light a little whiter: night (0-1), grey teal (2-4), pale sea green (5-7), near white (8-10)
    'ss_uranus_cap': pk.make_ramp(['#080E16', '#1A3038', '#3E6468', '#76A2A2', '#A8CCC8', '#D2ECE6', '#ECFAF4']),
    # the rings, dark as coal: space (0-1), ink grey (2-3), slate (4-5), dim grey (6-8), pale grey (9-10)
    'ss_uranus_ring': pk.make_ramp(['#05070E', '#0E121C', '#1C222C', '#2C333C', '#40474E', '#5A6066']),
    # the moons' grey-brown ice and dust, warmer than the stars: night (0-1), umber grey (2-3), taupe (4-6), pale taupe (7-8), cream grey (9-10)
    'ss_uranus_moon': pk.make_ramp(['#0E0A0A', '#30281E', '#62543F', '#94826A', '#C0B09A', '#E2D6C4']),
})
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None,
        'ss_uranus_globe': 6.0, 'ss_uranus_cap': 4.7, 'ss_uranus_ring': None, 'ss_uranus_moon': 6.3}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9,
              'ss_uranus_globe': 3.6, 'ss_uranus_cap': 3.0, 'ss_uranus_ring': 9.1, 'ss_uranus_moon': 3.9}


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


# ---- Uranus in three dimensions
# Uranus's frame: the centre at the origin, the equatorial radius 1, the rings and the moons' paths in the plane z = 0, the north pole at +z.
# The view is the equinox-era one, from near the planet's equatorial plane: the line of sight runs 14 degrees north of the equator, so the rings
# and the moons' paths stand up as tall, narrow ellipses, and the axis lies nearly level with the north pole on the left, toward the Sun.
SUB_VIEW = math.radians(14.0)
POLAR = 0.977                        # polar radius / equatorial radius
VIEW = np.array([math.cos(SUB_VIEW), 0.0, math.sin(SUB_VIEW)])     # from Uranus toward us
POLE = np.array([0.0, 0.0, 1.0])
_PP = POLE - (POLE @ VIEW) * VIEW
_PP /= np.linalg.norm(_PP)            # the pole's direction across the sky
AXIS_TILT = math.radians(8.0)        # the axis lies this far from level, the north pole a little up on the left
EX = -(math.cos(AXIS_TILT) * _PP + math.sin(AXIS_TILT) * np.cross(VIEW, _PP))   # the screen's right
EUP = np.cross(VIEW, EX)             # the screen's up
SUN_AZ = math.radians(55.0)          # the Sun set 55 degrees round to our left, on the north pole's side


def basis(P):
    """The screen's right and up in Uranus's frame, the whole system turned P['roll'] degrees on the panel (clockwise), and the Sun, always from the panel's left."""
    c, s = math.cos(math.radians(P['roll'])), math.sin(math.radians(P['roll']))
    right, up = c * EX - s * EUP, s * EX + c * EUP
    return right, up, math.cos(SUN_AZ) * VIEW - math.sin(SUN_AZ) * right

# The rings by radius in planet radii. The nine narrow rings are far thinner than a pixel: the inner eight (6, 5, 4, alpha, beta, eta, gamma, delta, 1.64 to 1.89) are drawn as one faint band, a little brighter where alpha and beta and the outer three lie, and the epsilon ring as one clear line.
INNER = (1.630, 1.900)
EPS_A, EPS_E = 2.001, 0.0079         # the epsilon ring: radius and eccentricity (it is narrowest near its nearest point, widest and brightest at its farthest)
EPS_PERI = math.radians(200.0)       # where its nearest point lies round the ring


def ring_at(r, phi):
    """Opacity and lit step of the rings at radius r and angle phi round the planet (arrays)."""
    r0, r1 = INNER
    band = ease((r - r0) / 0.05) * ease((r1 - r) / 0.04)
    groups = 0.6 + 0.4 * np.exp(-((r - 1.77) / 0.035) ** 2) + 0.5 * np.exp(-((r - 1.865) / 0.03) ** 2)
    op = 0.42 * band * groups
    st = np.full(r.shape, 5.0)
    c = np.cos(phi - EPS_PERI)
    re = EPS_A * (1 - EPS_E * EPS_E) / (1 + EPS_E * c)
    half = 0.024 + 0.016 * (1 - c) / 2
    w = ease((half + 0.028 - np.abs(r - re)) / 0.056)
    op = np.maximum(op, w)
    st = np.where(w > 0.01, 7.4 + 1.4 * (1 - c) / 2, st)
    return op, st


def hit_globe(o, d):
    """Where rays o + s d meet the globe: (hit mask, s of the nearer hit along d, s of the farther). o, d: (..., 3)."""
    w = np.array([1.0, 1.0, 1.0 / POLAR ** 2])
    A = (d * d * w).sum(-1)
    B = 2 * (o * d * w).sum(-1)
    C = (o * o * w).sum(-1) - 1
    disc = B * B - 4 * A * C
    hit = disc > 0
    q = np.sqrt(np.clip(disc, 0, None))
    return hit, (-B + q) / (2 * A), (-B - q) / (2 * A)


def render(P):
    """The planet and its rings: float RGB, with the space behind (the moons and stars go on after), and how much of each pixel the globe covers. Nothing here moves."""
    cx, cy, R = P['uranus']
    EX, EUP, SUN = basis(P)
    ss = 4
    off = (np.arange(ss) + 0.5) / ss
    acc = np.zeros((N, N, 3))
    cover = np.zeros((N, N))
    sp = np.interp(YY, [q[0] for q in P['space']], [q[1] for q in P['space']])
    space = colours('ss_space', quant(sp, 8))
    for oy in off:
        for ox in off:
            X = (XX + ox - cx) / R
            Y = -(YY + oy - cy) / R
            o = X[..., None] * EX + Y[..., None] * EUP
            d = np.broadcast_to(VIEW, o.shape)
            hit, s_near, _ = hit_globe(o, d)
            Pg = o + s_near[..., None] * VIEW
            n = Pg * np.array([1.0, 1.0, 1.0 / POLAR ** 2])
            n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
            mu0, mu = n @ SUN, np.clip(n @ VIEW, 0.02, 1)
            lat = np.degrees(np.arcsin(np.clip(n[..., 2], -1, 1)))
            # light: a soft terminator and a gentle darkening toward the limb
            lit = np.clip(mu0, 0, 1) ** 0.7 * (0.7 + 0.3 * mu ** 0.5) * ease((mu0 + 0.05) / 0.22)
            # the rings' shadow on the globe, traced toward the Sun
            t = -Pg[..., 2] / SUN[2]
            Q = Pg + t[..., None] * SUN
            op_s, _ = ring_at(np.hypot(Q[..., 0], Q[..., 1]), np.arctan2(Q[..., 1], Q[..., 0]))
            lit = lit * np.where(t > 0, 1 - 0.6 * op_s, 1.0)
            band = 9.6 + 0.25 * (vn(lat * 0.8, 0 * lat, 1.0, 3) - 0.5)
            # the bright collar round the sunlit north pole (Keck and Hubble show it near latitude 60), which marks where the axis points
            band = band - P['cap'] * (1.6 * np.exp(-((lat - 47) / 6.0) ** 2) + 0.7 * ease((lat - 70) / 12) - 0.3 * np.exp(-((lat - 62) / 5.0) ** 2))
            step = 1.0 + (band - 1.0) * lit ** 0.38
            cap = ease((lat - 50) / 24) * P['cap']
            globe = colours('ss_uranus_globe', step) * (1 - cap[..., None]) + colours('ss_uranus_cap', step) * cap[..., None]
            # the rings, where the ray crosses their plane
            s_r = -o[..., 2] / VIEW[2]
            Pr = o + s_r[..., None] * VIEW
            r = np.hypot(Pr[..., 0], Pr[..., 1])
            phi = np.arctan2(Pr[..., 1], Pr[..., 0])
            op, rstep = ring_at(r, phi)
            shadowed, sa, _ = hit_globe(Pr, np.broadcast_to(SUN, Pr.shape))
            shadowed = shadowed & (sa > 0)
            ring = colours('ss_uranus_ring', np.where(shadowed, 1.2, rstep))
            col = np.where(hit[..., None], globe, space)
            shown = (~hit) | (s_r > s_near)          # off the disc, or crossing in front of it
            a = np.where(shown, op, 0.0)[..., None]
            col = col * (1 - a) + ring * a
            acc += col
            cover += hit
    return acc / (ss * ss), cover / (ss * ss)


# ---- the moons: (name, path radius as drawn in planet radii, size in pixels, brightness step, speed along the path in pixels a pose)
# The inner moons go faster, as they do (their true speeds are 6.7, 5.5, 4.7, 3.6 and 3.2 km/s); the outer ones are drawn quicker than that so each crosses its stretch in one loop.
MOONS = (
    ('miranda', 2.25, 1, 6.6, 1.45),
    ('ariel', 2.50, 2, 8.2, 1.25),
    ('umbriel', 2.72, 2, 5.4, 1.10),
    ('titania', 2.98, 3, 7.2, 1.00),
    ('oberon', 3.22, 3, 6.8, 0.96),
)


def to_screen(P, M):
    """A point M in Uranus's frame to panel pixels (x, y) and its depth toward us."""
    cx, cy, R = P['uranus']
    right, up, _ = basis(P)
    return cx + R * float(M @ right), cy - R * float(M @ up), float(M @ VIEW)


def orbit(a, t):
    return np.array([a * math.cos(t), a * math.sin(t), 0.0])


def hidden(P, a, t):
    """Whether a moon's centre at angle t on its path is out of sight: behind the globe, or two pixels beyond the panel's edge."""
    x, y, depth = to_screen(P, orbit(a, t))
    cx, cy, R = P['uranus']
    behind = depth < 0 and math.hypot(x - cx, y - cy) < R - 0.5
    return behind or not (-2 <= x <= N + 1 and -2 <= y <= N + 1)


_PASS = {}


def moon_pass(P, i):
    """Moon i's stretch of path in sight: on the far side (P['sides'] +1 above the globe, -1 below), from where it slides out past the limb to where it leaves the panel; on the near side (0), from the panel's edge across the globe's face to the other edge. Its two ends in angle, and the share of the loop it takes at its speed."""
    key = (id(P), i)
    if key not in _PASS:
        name, a, size, step, speed = MOONS[i]
        side = P['sides'][i]                     # +1: the stretch above the globe, -1: below it
        ts = np.linspace(0, 4 * math.pi, 7201)       # two turns, so a stretch across angle zero stays whole
        far = [to_screen(P, orbit(a, t))[2] < 0 for t in ts]
        up = basis(P)[1]
        lift = [-float(orbit(a, t) @ up) for t in ts]           # below the planet's middle in the turned frame when positive
        if side:
            ok = [f and not hidden(P, a, t) and (h < 0 if side > 0 else h > 0) for t, h, f in zip(ts, lift, far)]
        else:
            ok = [not f and not hidden(P, a, t) for t, f in zip(ts, far)]
        best, cur = (0, 0), None
        for j, o in enumerate(ok):
            if o and cur is None:
                cur = j
            if (not o or j == len(ok) - 1) and cur is not None:
                if j - cur > best[1] - best[0]:
                    best = (cur, j)
                cur = None
        t0, t1 = ts[best[0]], ts[best[1] - 1]
        length = a * P['uranus'][2] * (t1 - t0)
        _PASS[key] = (t1, t0, length / (speed * P['pace']) / BEATS)    # the moons go clockwise seen from the north: the angle falls
    return _PASS[key]


def moon_at(P, i, p):
    """Moon i's place (x, y, depth) at pose p, or None while it is out of sight."""
    t_in, t_out, share = moon_pass(P, i)
    u = (p / BEATS + P['phase'][i]) % 1.0
    if u >= share:
        return None
    return to_screen(P, orbit(MOONS[i][1], t_in + (t_out - t_in) * u / share))


def moon_cells(P, i, p):
    """The pixels moon i lights at pose p, each with its brightness step: lit on the left, toward the Sun, with a darker right side."""
    at = moon_at(P, i, p)
    if at is None:
        return []
    x, y, _ = at
    size, step = MOONS[i][2], MOONS[i][3]
    ix, iy = int(math.floor(x)), int(math.floor(y))
    if size == 1:
        cells = ((0, 0, step, 1.0), (1, 0, step - 2.6, 1.0))
    elif size == 2:
        cells = ((0, 0, step, 1.0), (0, 1, step - 0.6, 1.0), (1, 0, step - 2.4, 1.0), (1, 1, step - 3.0, 1.0))
    else:
        cells = ((0, 0, step - 0.5, 0.8), (1, 0, step - 0.3, 1.0), (2, 0, step - 3.2, 0.45),
                 (0, 1, step, 1.0), (1, 1, step - 0.9, 1.0), (2, 1, step - 3.0, 1.0),
                 (0, 2, step - 1.0, 0.8), (1, 2, step - 1.5, 1.0), (2, 2, step - 3.8, 0.45))
    return [(ix + dx, iy + dy, s, w) for dx, dy, s, w in cells]


# ---- the plan of each version

PLAN = {
    True: dict(
        uranus=(30.0, 32.0, 15.5),
        roll=0.0,
        pace=1.0,                                    # the moons' speeds, as a share of those in MOONS
        space=[(0, 3.3), (63, 4.6)],
        cap=0.55,
        stars=((3, 4, 6.2, 'h'), (9, 55, 5.2, ''), (58, 37, 5.6, 'v'), (5, 30, 5.0, ''), (55, 6, 5.4, '')),
        moons=(0, 1, 2, 3, 4),                       # which moons this version shows
        sides=(1, 1, 1, -1, -1),                     # which are seen above the globe (+1), which below (-1)
        phase=(0.375, 0.6875, 0.15625, 0.125, 0.78125),   # how far through its pass each moon is at the loop's start
    ),
    False: dict(
        uranus=(40.0, 48.0, 15.0),
        roll=-20.0,
        pace=1.0,
        space=[(0, 1.8), (30, 3.2), (63, 5.6)],
        cap=0.55,
        stars=((3, 5, 5.6, 'h'), (8, 40, 6.0, 'v'), (5, 22, 5.0, '')),
        moons=(0, 2, 3, 4),                          # Ariel stays off the face: below the clock there is room for four
        sides=(-1, -1, -1, -1, -1),
        phase=(0.1875, 0.0, 0.84375, 0.46875, 0.15625),
    ),
}

_STILL = {}


def back(art):
    if ('back', art) not in _STILL:
        _STILL[('back', art)] = render(PLAN[art])
    return _STILL[('back', art)]


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    ground, cover = back(art)
    im = ground.copy()
    for x, y, s, side in P['stars']:
        im[y, x] = colours('ss_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('ss_star', np.array(s - 2.5))
    for i in P['moons']:
        at = moon_at(P, i, p)
        far = at is not None and at[2] < 0
        for x, y, s, w in moon_cells(P, i, p):
            if 0 <= x < N and 0 <= y < N and not (far and cover[y, x] >= 0.5):     # on the far side the limb hides it as it slides out
                over(im[y:y + 1, x:x + 1], colours('ss_uranus_moon', np.array(s)), np.array([[w]]))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'uranus')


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


def check_layout():
    """Every moon's pass fits in the loop; moons keep three pixels apart and never stand level in a pair at the loop's start; on the face none comes near the clock's field; every star sits on open space four pixels from any moon."""
    found = []
    for art in (True, False):
        P, tag = PLAN[art], 'art' if art else 'face'
        lum = back(art)[0] @ np.array([0.299, 0.587, 0.114])
        for i in P['moons']:
            if moon_pass(P, i)[2] > 0.97:
                found.append(f'{tag}: {MOONS[i][0]} cannot cross its stretch in one loop')
        cells = [[[(x, y) for x, y, s, w in moon_cells(P, i, p)] for p in range(BEATS)] for i in range(len(MOONS))]
        for i in range(len(MOONS)):
            if i not in P['moons']:
                cells[i] = [[] for _ in range(BEATS)]
        for p in range(BEATS):
            for i in range(len(MOONS)):
                cs = cells[i][p]
                if not art and any(8 <= x <= 56 and y <= 29 for x, y in cs):
                    found.append(f'{tag}: {MOONS[i][0]} near the clock at pose {p}')
                for j in range(i + 1, len(MOONS)):
                    if cs and cells[j][p] and min(max(abs(x - u), abs(y - v)) for x, y in cs for u, v in cells[j][p]) < 3:
                        found.append(f'{tag}: {MOONS[i][0]} touches {MOONS[j][0]} at pose {p}')
        seen = [moon_at(P, i, 0) if i in P['moons'] else None for i in range(len(MOONS))]
        for i in range(len(MOONS)):
            for j in range(i + 1, len(MOONS)):
                if seen[i] and seen[j] and abs(seen[i][1] - seen[j][1]) < 1.5:
                    found.append(f'{tag}: {MOONS[i][0]} and {MOONS[j][0]} stand level at the start')
        every = [c for path in cells for cs in path for c in cs]
        for x, y, s, side in P['stars']:
            if lum[y, x] > 40:
                found.append(f'{tag}: the star at {x},{y} is not on open space')
            if every and min(max(abs(x - u), abs(y - v)) for u, v in every) < 4:
                found.append(f'{tag}: the star at {x},{y} is near a moon')
    return found


if __name__ == '__main__':
    check_pairs()
    laid = check_layout()
    print('layout:', laid or 'clean')
    space = [(y, pk.shade('ss_space', float(np.interp(y, [q[0] for q in PLAN[False]['space']], [q[1] for q in PLAN[False]['space']])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], '#22525C']})
    moments()
    pk.finish(problems + laid, code)
