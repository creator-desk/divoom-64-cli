"""Jupiter: Jupiter's cream and rust belts slide past each other, the Great Red Spot turning anticlockwise in the south, orange Io crossing with its round shadow on the clouds. The Solar System series.

The picture: Jupiter large in deep blue-black space, sunlit from the left, so its left limb is bright and a darker terminator crosses its right side. We look at it from a little south of its equator, so the bands curve gently over the globe and the southern hemisphere, with the Great Red Spot, faces us. Pale cream zones alternate with rust-brown belts: the dark North Equatorial Belt, the cream Equatorial Zone, the South Equatorial Belt, then the pale South Tropical Zone that holds the spot, and narrower belts and zones toward the greyer poles. The band edges are ragged and streaked along their length. The Great Red Spot sits in the south, right of the middle: an oval storm, a little wider than tall, brick red at its rim and salmon toward its middle, its spiral arms and wavy edge set in a pale collar of cloud. Io, a small yellow-orange moon with darker spots and its own terminator, crosses in front of the northern clouds, and its shadow, a small round black disc, crosses the bright Equatorial Zone below and to the right of it, on the side away from the Sun.

The story, one a loop: the belts and zones slide past each other, each in its own direction and speed (neighbouring bands in opposite directions, as Jupiter's jets run), as a texture that drifts and renews itself; the spot's spiral turns slowly anticlockwise; Io and its shadow cross from left to right, leave the panel's right edge and come in again from the left.

Facts, and where they are bent: zones are pale and belts dark; neighbouring bands flow east and west in opposite directions; the Great Red Spot is an anticyclone about 22 degrees south, turning anticlockwise in about four and a half days, now rounder and smaller than in older images (drawn here about a third larger than it is, and turned half round in ten seconds). Io is about a fortieth of Jupiter's width and orbits nearly six Jupiter radii out; it is drawn several times larger and much nearer, so it crosses the disc with its shadow close beside it. The shadow lies away from the Sun, on the clouds, as in a real shadow transit. Jupiter is seen here half lit at the right edge, as from a passing craft; from Earth it is always nearly full.

Built on the opener's shared ss_ ramps, text pairs and helpers (sun_prominence.py), with Jupiter's own: ss_jupiter_zone, ss_jupiter_belt, ss_jupiter_spot and ss_jupiter_io. Helpers: beat, ease, vn, colours, quant, over, sphere, project, bands, great_spot, io_disc.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jupiter-storm'
FRAMES, SPEED = 48, 200
META = {"title": "Jupiter", "category": "nature",
        "description": "Jupiter's cream and rust belts slide past each other, the Great Red Spot turns in the south, and orange Io crosses with its round black shadow on the clouds. #jupiter #space #pixelart"}
# the series' light pair, for dark space: a clock in warm white and a date in pale sky blue
TEXT_LIGHT = ('#FFF4E4', '#A6CCFF')
# the series' dark pair, for a bright field (a sunlit sky, a lit plain): a clock in ink navy and a date in deep wine
TEXT = ('#0A0C2E', '#4A0A26')

# The series' ramps (set by the opener, sun_prominence.py): shadow .. full light, 11 steps (0-10).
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
# Jupiter's own ramps: one step scale for light, so a zone and a belt under the same light sit at the same step
pk.register_ramps({
    # Jupiter's pale zones: night (0-1), dusk brown grey (2-3), khaki (4-5), sand (6-7), cream (8-9), pale cream (10)
    'ss_jupiter_zone': pk.make_ramp(['#0A0C1C', '#2A2430', '#62544C', '#A48C70', '#D8C4A0', '#F6EAD0']),
    # Jupiter's rust-brown belts: night (0-1), maroon brown (2-3), brown (4-5), rust (6-7), tan (8-9), peach (10)
    'ss_jupiter_belt': pk.make_ramp(['#0A0C1C', '#28161C', '#54281E', '#8A4A2E', '#B87650', '#DCA47A']),
    # the Great Red Spot: dark maroon (0-2), brick red (3-5), red orange (6-7), salmon (8-10)
    'ss_jupiter_spot': pk.make_ramp(['#120810', '#40161A', '#7E2C22', '#B05038', '#D47A58', '#ECAA88']),
    # Io: night (0-1), dark ochre (2-3), ochre (4-5), yellow orange (6-7), sulphur yellow (8-10)
    'ss_jupiter_io': pk.make_ramp(['#100C0C', '#3C2812', '#8A5E1C', '#D29A30', '#F0C454', '#FCE896']),
})
SS = ('ss_space', 'ss_star', 'ss_rim', 'ss_photosphere', 'ss_prominence', 'ss_sun_spot', 'ss_sun_glow',
      'ss_jupiter_zone', 'ss_jupiter_belt', 'ss_jupiter_spot', 'ss_jupiter_io')
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None,
        'ss_jupiter_zone': 5.9, 'ss_jupiter_belt': 8.3, 'ss_jupiter_spot': 7.7, 'ss_jupiter_io': 5.3}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9,
              'ss_jupiter_zone': 3.8, 'ss_jupiter_belt': 5.6, 'ss_jupiter_spot': 4.5, 'ss_jupiter_io': 3.3}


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


# ---- the globe

def sun_dir(phase):
    """Sunlight from the left, `phase` degrees round toward the far side: (x right, y up, z toward us)."""
    a = math.radians(phase)
    return np.array([-math.sin(a), 0.0, math.cos(a)])


def sphere(cx, cy, R, tilt, phase, x=None, y=None):
    """For the panel points (x, y) (default: every pixel's centre): the globe's cover of the pixel, its latitude and longitude in degrees (east to the right), mu (how far it faces us) and its sunlight (Lambert, with a soft terminator). tilt: the latitude we look from (negative: from the south)."""
    x = XX + 0.5 if x is None else np.asarray(x, float)
    y = YY + 0.5 if y is None else np.asarray(y, float)
    X, Y = (x - cx) / R, (cy - y) / R
    r = np.hypot(X, Y)
    cover = np.clip((1 - r) * R + 0.5, 0, 1)
    Z = np.sqrt(np.clip(1 - X * X - Y * Y, 0, 1))
    t = math.radians(tilt)
    north = Y * math.cos(t) + Z * math.sin(t)
    front = -Y * math.sin(t) + Z * math.cos(t)
    lat = np.degrees(np.arcsin(np.clip(north, -1, 1)))
    lon = np.degrees(np.arctan2(X, front))
    s = sun_dir(phase)
    lit = X * s[0] + Y * s[1] + Z * s[2]
    return cover, lat, lon, Z, lit


def project(cx, cy, R, tilt, lat, lon):
    """The panel point of a place on the globe (lat, lon in degrees), and whether it faces us."""
    la, lo, t = math.radians(lat), math.radians(lon), math.radians(tilt)
    X = math.cos(la) * math.sin(lo)
    north, front = math.sin(la), math.cos(la) * math.cos(lo)
    Y = north * math.cos(t) - front * math.sin(t)
    Z = north * math.sin(t) + front * math.cos(t)
    return cx + X * R, cy - Y * R, Z > 0


def light_step(Z, lit):
    """The globe's light as a ramp step: Minnaert limb darkening, a terminator that reddens and fades over a few pixels, the night side just above space."""
    soft = ease((lit + 0.04) / 0.30)
    b = np.clip(lit, 0, 1) ** 0.85 * np.clip(Z, 0.05, 1) ** 0.18
    return 0.7 + soft * (0.9 + 8.1 * np.clip(b, 0, 1) ** 0.8)


# (latitude, how zone-like: 1 pale cream zone, 0 dark rust belt) from north to south
BAND_KNOTS = [(90, 0.42), (52, 0.42), (48, 0.62), (42, 0.62), (40, 0.36), (36, 0.36), (34, 0.78), (30, 0.74),
              (28, 0.32), (25, 0.30), (23, 0.86), (19, 0.88), (17, 0.10), (9, 0.04), (7, 0.92), (-6, 0.96),
              (-8, 0.16), (-11, 0.30), (-13, 0.10), (-17, 0.20), (-19, 0.96), (-25, 0.94), (-27, 0.30), (-31, 0.34),
              (-33, 0.78), (-38, 0.74), (-40, 0.38), (-44, 0.40), (-47, 0.62), (-51, 0.44), (-90, 0.42)]
# how far each latitude's clouds slide in a loop, degrees of longitude (east, to the right, positive): neighbouring bands run opposite ways, as the jets do
FLOW_KNOTS = [(90, 3), (50, 4), (44, -8), (38, 10), (31, -8), (23, 22), (17, -8), (8, 18), (0, 8), (-7, 16),
              (-14, 2), (-17, -18), (-22, 0), (-26, 18), (-32, -10), (-38, 10), (-44, -8), (-50, 4), (-90, 3)]


def _knots(knots, lat):
    k = knots[::-1]
    return np.interp(lat, [q[0] for q in k], [q[1] for q in k])


def cloud_texture(lon, lat, seed):
    """The streaky texture of the clouds at a place, about -0.5..0.5: long wisps along the bands, shorter knots in the belts."""
    long_ = vn(lon * 0.55, lat * 3.0, 6.0, seed) - 0.5
    short = vn(lon * 0.9, lat * 2.6, 3.0, seed + 5) - 0.5
    edge = vn(lon * 0.7, lat * 0.6, 3.5, seed + 9) - 0.5
    return long_, short, edge


def bands(lat, lon, p):
    """How zone-like (0..1) each pixel's clouds are at pose p. The texture slides by FLOW in a loop and renews itself: two copies a loop apart, cross-faded, so the loop closes with no jump."""
    flow = 1.4 * _knots(FLOW_KNOTS, lat)
    t = p / BEATS
    w = t
    norm = math.sqrt((1 - w) ** 2 + w ** 2)
    parts = []
    for lag in (0.0, 1.0):
        parts.append(cloud_texture(lon - flow * (t - lag), lat, 3 + 0 * lag))
    long_, short, edge = ((1 - w) * a + w * b for a, b in zip(*parts))
    long_, short, edge = long_ / norm, short / norm, edge / norm
    lat_wavy = lat + 3.2 * edge
    z = _knots(BAND_KNOTS, lat_wavy)
    beltness = 1 - z
    z = z + 0.30 * long_ + (0.12 + 0.26 * beltness) * short
    return np.clip(z, 0, 1)


# ---- the Great Red Spot

def great_spot(lat, lon, p, at, size):
    """The spot's cover (0..1), its own ramp step offset and its pale collar (0..1). at: (lat, lon) of its centre; size: (half width, half height) in degrees. Its spiral arms and wavy edge turn anticlockwise by half a turn a loop, which closes since the pattern has two-fold symmetry."""
    (la0, lo0), (a, b) = at, size
    dx = (lon - lo0) * math.cos(math.radians(la0)) / a
    dy = (lat - la0) / b
    rho = np.hypot(dx, dy)
    th = np.arctan2(dy, dx) - math.pi * p / BEATS        # anticlockwise as seen with north up
    edge = 1 + 0.07 * np.sin(2 * th + 0.6) + 0.05 * np.sin(4 * th + 1.9)
    inside = ease((edge - rho) / 0.22 + 0.5)
    arms = np.sin(2 * th + 5.0 * rho)
    # brick at the rim, salmon toward the middle, a quieter core (never dark: a dark middle is an eye's pupil); the arms run from the middle out through the rim
    step = 7.7 - 1.6 * ease((rho - 0.3) / 0.6) + 0.8 * arms * ease(rho / 0.35) + 0.3 * ease((0.3 - rho) / 0.3)
    # the pale hollow round it, broken by the arms where they peel off into the bands, widest on the south side
    reach = 1.45 + 0.25 * np.sin(2 * th - 0.8) - 0.15 * (dy > 0)
    collar = ease((rho - 0.92) / 0.12) * ease((reach - rho) / 0.3) * (0.55 + 0.45 * arms)
    return inside, step, collar, arms


# ---- Io

def io_disc(cx, cy, r, phase, seed=2):
    """Io at (cx, cy), radius r px: (cover, colour). Lit from the left like Jupiter, with darker volcanic spots and slightly redder poles."""
    X, Y = (XX + 0.5 - cx) / r, (cy - YY - 0.5) / r
    d = np.hypot(X, Y)
    cover = np.clip((1 - d) * r + 0.5, 0, 1)
    Z = np.sqrt(np.clip(1 - X * X - Y * Y, 0, 1))
    s = sun_dir(phase)
    lit = X * s[0] + Y * s[1] + Z * s[2]
    step = 1.2 + ease((lit + 0.05) / 0.35) * 7.6 * np.clip(lit, 0, 1) ** 0.6
    # spots fixed on its surface (Io always shows Jupiter the same face)
    u, v = np.arcsin(np.clip(X, -1, 1)) * 4, np.arcsin(np.clip(Y, -1, 1)) * 4
    spots = (vn(u + 7, v + 3, 1.2, seed) > 0.72) * 1.0
    step = step - 1.9 * spots * (lit > 0.15) - 0.8 * ease((np.abs(Y) - 0.6) / 0.3)
    return cover, colours('ss_jupiter_io', quant(step, 2))


# ---- the plan of each version

PLAN = {
    True: dict(
        globe=(36.0, 37.0, 34.5), tilt=-14.0, phase=56.0,
        space=[(0, 1.3), (30, 1.9), (63, 2.4)],
        stars=((3, 4, 6.5, 'h'), (60, 3, 5.2, ''), (2, 57, 5.6, 'v'), (2, 41, 5.0, '')),
        spot=((-22.0, 9.0), (9.3, 7.2)),
        io=dict(r=3.4, y=18.5, x0=-6.0, x1=76.0, lead=0.22, shadow=6, lat=1.5, dx=13.0),
    ),
    False: dict(
        globe=(34.0, 56.0, 27.5), tilt=-21.0, phase=52.0,
        space=[(0, 1.3), (30, 1.9), (63, 2.4)],
        stars=((5, 9, 6.0, 'h'), (58, 21, 5.2, ''), (13, 4, 5.4, ''), (2, 50, 5.0, '')),
        spot=((-22.0, 8.0), (9.3, 7.2)),
        io=dict(r=2.6, y=35.0, x0=-5.0, x1=73.0, lead=0.20, shadow=5, lat=4.0, dx=10.0),
    ),
}


def io_at(P, p):
    """Io's centre at pose p: a steady crossing from left to right, a whole loop for one pass, so it jumps back only while it is off the panel."""
    q = P['io']
    u = (p / BEATS + q['lead']) % 1.0
    return q['x0'] + (q['x1'] - q['x0']) * u, q['y']


def shadow_at(P, p):
    """The centre of Io's shadow on the panel at pose p: on the Equatorial Zone, `dx` px right of Io (away from the Sun), following the zone's curve over the globe; past the limb it runs on level, so it slides in and out over the edge. Snapped to a pixel's centre (an odd width) or corner (an even one), so the round dot keeps one shape."""
    cx, cy, R = P['globe']
    q = P['io']
    x, _ = io_at(P, p)
    sx = x + q['dx']
    u = float(np.clip((sx - cx) / (R * math.cos(math.radians(q['lat']))), -0.999, 0.999))
    _, sy, _ = project(cx, cy, R, P['tilt'], q['lat'], math.degrees(math.asin(u)))
    if q['shadow'] % 2:
        return math.floor(sx) + 0.5, math.floor(sy) + 0.5
    return float(round(sx)), float(round(sy))


def shadow_shows(P, p):
    """Whether the shadow's centre lies on the lit globe."""
    cx, cy, R = P['globe']
    sx, sy = shadow_at(P, p)
    cover, _, _, _, lit = sphere(cx, cy, R, P['tilt'], P['phase'], sx, sy)
    return cover > 0.99 and lit > 0.02


def shadow_mask(P, p):
    """The pixels Io's shadow darkens: a round dot `shadow` px wide, crisp on whole pixels."""
    sx, sy = shadow_at(P, p)
    r = {5: 2.45, 6: 3.0}[P['io']['shadow']]
    return (XX + 0.5 - sx) ** 2 + (YY + 0.5 - sy) ** 2 < r * r


_STILL = {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    cx, cy, R = P['globe']
    # space and a few stars, a pixel each, some with a dimmer neighbour on one axis only
    sp = np.interp(YY, [q[0] for q in P['space']], [q[1] for q in P['space']])
    im = colours('ss_space', quant(sp))
    for x, y, s, side in P['stars']:
        im[y, x] = colours('ss_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('ss_star', np.array(s - 2.5))
    # the globe: light, bands, the spot
    cover, lat, lon, Z, lit = sphere(cx, cy, R, P['tilt'], P['phase'])
    L = light_step(Z, lit)
    z = bands(lat, lon, p)
    inside, sstep, collar, arms = great_spot(lat, lon, p, *P['spot'])
    # the pale collar round the spot (its hollow in the South Tropical Zone), its streaks swept round it
    z = z * (1 - 0.75 * collar) + (0.93 + 0.05 * arms) * 0.75 * collar
    zq = quant(z, 8)
    belt = colours('ss_jupiter_belt', quant(L * (0.82 + 0.12 * zq), 4))
    zone = colours('ss_jupiter_zone', quant(L * (0.90 + 0.10 * zq), 4))
    glob = belt * (1 - zq[..., None]) + zone * zq[..., None]
    # greyer, cooler poles
    pole = ease((np.abs(lat) - 48) / 14)[..., None]
    grey = glob.mean(-1, keepdims=True) * np.array([0.98, 0.98, 1.04])
    glob = glob * (1 - 0.45 * pole) + grey * 0.45 * pole
    spot = colours('ss_jupiter_spot', quant(sstep - 0.85 * (9.0 - L), 4))
    over(glob, spot, quant(inside, 4))
    # the sunlit edge: a thin lift toward cream on the left limb only
    rim = ease((1 - Z - 0.80) / 0.2) * ease((lit - 0.15) / 0.3) * (lat < 70)
    over(glob, colours('ss_rim', np.array(7.6)), quant(0.32 * rim, 8))
    # Io's shadow: a small round black disc on the clouds, crisp on whole pixels
    # it takes the night side's own colour, so it melts into the dark past the terminator; at the limb the disc's edge cuts it
    glob[shadow_mask(P, p)] = colours('ss_jupiter_belt', np.array(0.6))
    over(im, glob, cover)
    # Io, in front of everything
    ix, iy = io_at(P, p)
    icov, icol = io_disc(ix, iy, P['io']['r'], P['phase'])
    over(im, icol, quant(icov, 4))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'jupiter')


KEYS = [0, 6, 12, 18, 24, 30, 36, 42]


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
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('ss_')} == set(SS)
    for pair, table, lit in ((TEXT, SAFE, True), (TEXT_LIGHT, SAFE_LIGHT, False)):
        for name, v in table.items():
            if v is None:
                continue
            steps = range(round(v * 10), 101) if lit else range(round(v * 10) + 1)
            low = min(pk.contrast(rgb(t), rgb(pk.shade(name, i / 10))) for t in pair for i in steps)
            assert low >= 4.55, (pair, name, low)


def check_apart():
    """The spot stays clear of Io and of the shadow in every pose, and the shadow is never level with it: a spot and a dark dot side by side are a pair of eyes."""
    for art, P in PLAN.items():
        cx, cy, R = P['globe']
        gx, gy, _ = project(cx, cy, R, P['tilt'], *P['spot'][0])
        for p in range(BEATS):
            ix, iy = io_at(P, p)
            assert math.hypot(ix - gx, iy - gy) > 10, (art, p, 'io')
            sh = shadow_at(P, p)
            if shadow_shows(P, p):
                assert abs(sh[1] - gy) > 8 or abs(sh[0] - gx) > 26, (art, p, 'shadow level with the spot')


if __name__ == '__main__':
    check_pairs()
    check_apart()
    space = [(y, pk.shade('ss_space', float(np.interp(y, [q[0] for q in PLAN[False]['space']], [q[1] for q in PLAN[False]['space']])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], '#8A4A2E']})
    moments()
    pk.finish(problems, code)
