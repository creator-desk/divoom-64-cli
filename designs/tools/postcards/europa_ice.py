"""Europa: a plain of cracked white ice crossed by rust-red lines on Jupiter's moon Europa, plates tilted, Jupiter huge and still in a black sky. A spare of The Solar System series.

The picture: we stand on Europa's icy plain and look along it through a long lens, so the plain runs flat to a level horizon and Jupiter stands huge over it. The ice is white in the sun, pale blue-grey nearer us. Bands of reddish-brown material cross it, fading out unevenly at their edges, each with a low double ridge of cleaner ice down its middle: a broad one sweeps up from the lower left, a narrower one lies across the middle distance and a thin one near the horizon, where a few low far ridges break the skyline. On the right, nearer us, the plain is broken into chaos terrain: plates of the older crust stand tilted at unlike angles in a rubbly, browner matrix that has wiped out the band running into it. Each plate is wider than it is tall; its top, tilted toward or away from the Sun, is white or grey-blue, its near edge dimly lit, its right side in deep shade, and it throws a long hard shadow to the right. One plate still carries a reddish streak of an older ridge. There is no air: the sky is black, the far ground as crisp as the near, and the shadows have no skylight to fill them. Jupiter hangs to the upper right, a gibbous globe lit on its upper left limb, toward the Sun (low behind us on the left), its night side lost in the black. Seen from Europa, which orbits in Jupiter's equatorial plane, its belts and zones run straight across the disc, tilted along the line through the Sun. The Great Red Spot is a small brick-red oval in the southern bands, left of the middle. A few faint stars.

The story, one a loop: Jupiter does not move, so only its light changes: the belts and zones slide slowly past each other, neighbouring bands in opposite directions as Jupiter's jets run, a texture that drifts and renews itself (on the face only where the globe is clear of the clock). Far off beyond the horizon on the left a faint plume of vapour climbs, spreads into a thin canopy and fades away; then the plain is quiet again, back at frame 0.

Facts, and where they are bent: Europa's crust is water ice, white to pale blue-grey, crossed by lineae: long ridges, many of them double with a central trough, and bands whose reddish-brown margins are thought to be salts or other material from below, altered by radiation. Chaos terrain is crust broken into plates that have shifted and tilted in a hummocky matrix, and it cuts across older lineae. Europa has essentially no atmosphere: a black sky and hard shadows. It is tidally locked, so from any one place Jupiter stays at the same spot in the sky; it is about 12 degrees across, drawn true to the long lens's field (about 28 degrees across the panel), and it shows phases: with the Sun about 125 degrees from it in the sky, it is gibbous. Jupiter turns once in about ten hours, which would carry its clouds and the Red Spot across the disc; that turn is left out and only the jets' slow drift is shown. The Red Spot is drawn at about its present size. Plumes of water vapour above Europa have been reported from Hubble Space Telescope observations, but the detections are tentative and unconfirmed; the plume here is that possibility, drawn faint and far, and it rises and falls far faster than a real one would. The ridges, bands and plates are scaled down so that several fit in one view.

Built on the opener's shared ss_ ramps, text pairs and helpers (sun_prominence.py), with Jupiter's ramps and globe from jupiter_storm.py, and Europa's own ramps: ss_europa_ice (the ice, from hard shadow to sunlit white), ss_europa_linea (the reddish-brown material of the lineae and the matrix) and ss_europa_plume (faint vapour lit over black). Helpers: beat, ease, vn, colours, quant, over; sphere, light_step, bands, great_spot, jupiter (Jupiter seen edge-on to its equator, with a roll); ray, curve, lineae, chaos, lommel, skyline, plain (the ground traced from the eye); poly_cover, hull, plates (tilted slabs and their shadows drawn on the panel), lowered (the same plates for a lower eye); plume.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'europa-ice'
FRAMES, SPEED = 48, 200
META = {"title": "Europa", "category": "nature",
        "description": "On Jupiter's moon Europa: a plain of cracked white ice crossed by rust-red ridges, broken plates tilted, and Jupiter huge and still in a black sky while its cloud bands slide. #europa #jupiter #space #pixelart"}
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
# Jupiter's ramps (set by jupiter_storm.py): one step scale for light, so a zone and a belt under the same light sit at the same step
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
# Europa's own ramps
pk.register_ramps({
    # Europa's ice: hard shadow with no sky to fill it, deep navy (0-1), shadow blue (2-3), blue grey (4-5), pale blue grey (6-7), white (8-9), sunlit warm white (10)
    'ss_europa_ice': pk.make_ramp(['#0A1024', '#26324E', '#56688A', '#97A6BE', '#D6DCE2', '#FBF8F0']),
    # the reddish-brown material of the lineae and the chaos matrix, under the same light as the ice: shadow (0-1), maroon brown (2-3), rust brown (4-5), red tan (6-7), tan (8-9), pale tan (10)
    'ss_europa_linea': pk.make_ramp(['#0E0C1C', '#3A1A1E', '#70302A', '#A4503A', '#C87A5C', '#E4AA90']),
    # faint water vapour lit by the Sun over black: space (0-1), dim slate (2-4), blue grey (5-7), pale (8-10)
    'ss_europa_plume': pk.make_ramp(['#04060E', '#1A2238', '#4A5878', '#8C9AB4', '#D4DCE6']),
})
SS = ('ss_space', 'ss_star', 'ss_rim', 'ss_photosphere', 'ss_prominence', 'ss_sun_spot', 'ss_sun_glow',
      'ss_jupiter_zone', 'ss_jupiter_belt', 'ss_jupiter_spot', 'ss_jupiter_io',
      'ss_europa_ice', 'ss_europa_linea', 'ss_europa_plume')
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None,
        'ss_jupiter_zone': 5.9, 'ss_jupiter_belt': 8.3, 'ss_jupiter_spot': 7.7, 'ss_jupiter_io': 5.3,
        'ss_europa_ice': 5.2, 'ss_europa_linea': 7.9, 'ss_europa_plume': 7.0}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9,
              'ss_jupiter_zone': 3.8, 'ss_jupiter_belt': 5.6, 'ss_jupiter_spot': 4.5, 'ss_jupiter_io': 3.3,
              'ss_europa_ice': 3.2, 'ss_europa_linea': 4.9, 'ss_europa_plume': 4.8}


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


# ---- Jupiter (from jupiter_storm.py, with a roll: seen from Europa its equator runs along the line toward the Sun)

def sun_dir(phase):
    """Sunlight from the globe's west limb, `phase` degrees round toward the far side: (x along the equator, y north, z toward us)."""
    a = math.radians(phase)
    return np.array([-math.sin(a), 0.0, math.cos(a)])


def sphere(cx, cy, R, roll, phase):
    """For every pixel's centre: the globe's cover of the pixel, its latitude and longitude in degrees, mu (how far it faces us) and its sunlight. roll: degrees the equator rises to the right on the panel. Seen from Europa we sit in Jupiter's equatorial plane, so the bands run straight across."""
    X0, Y0 = (XX + 0.5 - cx) / R, (cy - YY - 0.5) / R
    c, s = math.cos(math.radians(roll)), math.sin(math.radians(roll))
    X, Y = X0 * c + Y0 * s, -X0 * s + Y0 * c
    r = np.hypot(X, Y)
    cover = np.clip((1 - r) * R + 0.5, 0, 1)
    Z = np.sqrt(np.clip(1 - X * X - Y * Y, 0, 1))
    lat = np.degrees(np.arcsin(np.clip(Y, -1, 1)))
    lon = np.degrees(np.arctan2(X, Z))
    sd = sun_dir(phase)
    lit = X * sd[0] + Y * sd[1] + Z * sd[2]
    return cover, lat, lon, Z, lit


def light_step(Z, lit):
    """The globe's light as a ramp step: Minnaert limb darkening, a terminator that reddens and fades over a few pixels, the night side just above space."""
    soft = ease((lit + 0.04) / 0.30)
    b = np.clip(lit, 0, 1) ** 0.85 * np.clip(Z, 0.05, 1) ** 0.18
    return 0.7 + soft * (0.9 + 8.1 * np.clip(b, 0, 1) ** 0.8)


# (latitude, how zone-like: 1 pale cream zone, 0 dark rust belt) from north to south, as in the Jupiter design
BAND_KNOTS = [(90, 0.42), (52, 0.42), (48, 0.62), (42, 0.62), (40, 0.36), (36, 0.36), (34, 0.78), (30, 0.74),
              (28, 0.32), (25, 0.30), (23, 0.86), (19, 0.88), (17, 0.10), (9, 0.04), (7, 0.92), (-6, 0.96),
              (-8, 0.16), (-11, 0.30), (-13, 0.10), (-17, 0.20), (-19, 0.96), (-25, 0.94), (-27, 0.30), (-31, 0.34),
              (-33, 0.78), (-38, 0.74), (-40, 0.38), (-44, 0.40), (-47, 0.62), (-51, 0.44), (-90, 0.42)]
# how far each latitude's clouds slide in a loop, degrees of longitude: neighbouring bands run opposite ways, as the jets do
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


def bands(lat, lon, p, still=None):
    """How zone-like (0..1) each pixel's clouds are at pose p. The texture slides by FLOW in a loop and renews itself: two copies a loop apart, cross-faded, so the loop closes with no jump. still: 0..1 for each pixel, how far it keeps the first pose's clouds (the face holds them beside the clock)."""
    flow = 1.2 * _knots(FLOW_KNOTS, lat)
    t = p / BEATS
    norm = math.sqrt((1 - t) ** 2 + t ** 2)
    parts = [cloud_texture(lon - flow * (t - lag), lat, 3) for lag in (0.0, 1.0)]
    moving = [((1 - t) * a + t * b) / norm for a, b in zip(*parts)]
    if still is not None:
        held = cloud_texture(lon, lat, 3)
        moving = [m * (1 - still) + h * still for m, h in zip(moving, held)]
    long_, short, edge = moving
    lat_wavy = lat + 3.2 * edge
    z = _knots(BAND_KNOTS, lat_wavy)
    beltness = 1 - z
    z = z + 0.30 * long_ + (0.12 + 0.26 * beltness) * short
    return np.clip(z, 0, 1)


def great_spot(lat, lon, at, size):
    """The Red Spot's cover (0..1), its ramp step and its pale collar (0..1). at: (lat, lon) of its centre; size: (half width, half height) in degrees. Small at this distance, so it is drawn still: a brick oval, salmon toward its middle, never dark there (a dark middle is a pupil)."""
    (la0, lo0), (a, b) = at, size
    dx = (lon - lo0) * math.cos(math.radians(la0)) / a
    dy = (lat - la0) / b
    rho = np.hypot(dx, dy)
    inside = ease((1 - rho) / 0.3 + 0.5)
    step = 7.4 - 1.2 * ease((rho - 0.2) / 0.7)
    collar = 0.6 * ease((rho - 0.9) / 0.15) * ease((1.5 - rho) / 0.3)
    return inside, step, collar


def jupiter(P, p, still=None):
    """Jupiter's colour and cover at pose p."""
    cx, cy, R = P['globe']
    cover, lat, lon, Z, lit = sphere(cx, cy, R, P['roll'], P['phase'])
    L = light_step(Z, lit)
    z = bands(lat, lon, p, still)
    inside, sstep, collar = great_spot(lat, lon, *P['spot'])
    z = z * (1 - 0.7 * collar) + 0.93 * 0.7 * collar
    zq = quant(z, 8)
    belt = colours('ss_jupiter_belt', quant(L * (0.82 + 0.12 * zq), 4))
    zone = colours('ss_jupiter_zone', quant(L * (0.90 + 0.10 * zq), 4))
    glob = belt * (1 - zq[..., None]) + zone * zq[..., None]
    pole = ease((np.abs(lat) - 48) / 14)[..., None]
    grey = glob.mean(-1, keepdims=True) * np.array([0.98, 0.98, 1.04])
    glob = glob * (1 - 0.45 * pole) + grey * 0.45 * pole
    spot = colours('ss_jupiter_spot', quant(sstep - 0.85 * (9.0 - L), 4))
    over(glob, spot, quant(inside, 4))
    # the sunlit edge: a thin lift toward cream on the lit limb only
    rim = ease((1 - Z - 0.80) / 0.2) * ease((lit - 0.15) / 0.3) * (np.abs(lat) < 70)
    over(glob, colours('ss_rim', np.array(7.6)), quant(0.32 * rim, 8))
    return glob, cover


# ---- the plain: a ray from the eye for every sample onto the flat ice; the plates drawn on the panel as tilted slabs

SUN = np.array([-0.78, 0.28, -0.56])
SUN = SUN / np.linalg.norm(SUN)                     # low on the left, a little behind us: shadows fall right and away
SS_N = 3                                            # samples a side in each pixel


def ray(P, x, y):
    """The direction from the eye through panel points (x, y), for a long lens of focal length f px over a horizon at row H."""
    f, H = P['f'], P['horizon']
    d = np.stack([(x - 32.0) / f, (H - y) / f, np.ones_like(x)], -1)
    return d / np.linalg.norm(d, axis=-1, keepdims=True)


def curve(kind, a0, a1, slope, bend, X, Z):
    """A gently curving line on the ground: X = a0 + slope * (Z - a1) + bend * (Z - a1)^2 ('along'), or Z as such a function of X ('across'). Returns (signed distance across it, unit across direction x and z, place along it)."""
    if kind == 'along':
        u = Z - a1
        c = a0 + slope * u + bend * u * u
        dc = slope + 2 * bend * u
        k = 1 / np.sqrt(1 + dc ** 2)
        return (X - c) * k, k, -dc * k, Z
    u = X - a0
    c = a1 + slope * u + bend * u * u
    dc = slope + 2 * bend * u
    k = 1 / np.sqrt(1 + dc ** 2)
    return (Z - c) * k, -dc * k, k, X


def lineae(P, X, Z):
    """The lineae at ground places (X across, Z away): (reddish tint 0..1, the slope of the ground in x and z). Each is a broad band of reddish material fading out unevenly at its edges, and down its middle a low double ridge of cleaner ice, two crests with a narrow trough between."""
    tint = np.zeros_like(X)
    gx = np.zeros_like(X)
    gz = np.zeros_like(X)
    for i, (kind, a0, a1, slope, bend, half, ridge, strength, start, end) in enumerate(P['lineae']):
        dist, nx, nz, at = curve(kind, a0, a1, slope, bend, X, Z)
        # the band's width and strength wander slowly along it, never in dashes, and it breaks and fades toward its ends
        w = half * (0.6 + 0.8 * vn(at * 0.9, 0 * at + i * 9.0, 2.0, 41 + i))
        reach = (end - start) * 0.18
        strength = strength * ease((at - start) / reach) * ease((end - at) / reach) * (0.55 + 0.6 * vn(at * 0.7, 0 * at + i * 4.0, 2.0, 47 + i))
        q = np.abs(dist) / w
        edge = 0.75 + 0.5 * vn(at * 2.5 + np.sign(dist) * 4.0, 0 * at + i * 5.0, 2.0, 51 + i)
        fade = ease((edge - q) / 0.5)
        crest = np.exp(-(q / 0.22) ** 2)
        tint = np.maximum(tint, strength * fade * (1 - 0.6 * crest) * (0.9 + 0.2 * vn(at * 2.0, q * 2.0, 1.0, 55 + i)))
        # the double ridge's slope across the band: up the outer flank of each crest, down into the trough
        dh = ridge * (-2 * q / 0.22 * np.exp(-(q / 0.22) ** 2)) * np.sign(dist) * ease(strength / 0.3)
        take = np.abs(dh) > np.hypot(gx, gz)
        gx = np.where(take, dh * nx, gx)
        gz = np.where(take, dh * nz, gz)
    return tint, gx, gz


def chaos(P, X, Z):
    """How far a ground place lies in the chaos patch's matrix, 0..1: an uneven lobed outline."""
    (x0, z0), (rx, rz) = P['chaos']
    u, v = (X - x0) / rx, (Z - z0) / rz
    ang = np.arctan2(v, u)
    edge = 1 + 0.22 * np.sin(3 * ang + 1.1) + 0.14 * np.sin(5 * ang + 0.4)
    return ease((edge - np.hypot(u, v)) / 0.25 + 0.5)


def lommel(mu0, mu):
    """How bright a dusty, airless ice surface is: Lommel-Seeliger, so a plain lit at a low angle stays bright, a slope to the Sun brighter, one turned away darker."""
    mu0 = np.clip(mu0, 0, 1)
    return mu0 / (mu0 + np.clip(mu, 0.02, 1)) * (1 + 0.6 * mu0)


def skyline(P, x):
    """How many rows the far ridges and blocks raise the horizon at column x: a few low, broad, uneven bumps."""
    up = np.zeros_like(x)
    for x0, half, h in P['skyline']:
        u = (x - x0) / half
        up = np.maximum(up, h * np.clip(1 - u * u, 0, 1) ** 0.7 * (1 + 0.25 * np.sin(5 * u)))
    return up


def plain(P):
    """The still plain as float RGB (step and tint as well) and a mask of the ground, traced at SS_N x SS_N samples a pixel: the pixel is ground if most of its samples are, so the horizon stays crisp, and takes their average light."""
    s = (np.arange(SS_N) + 0.5) / SS_N
    sx, sy = np.meshgrid(s, s)
    px = (XX[..., None, None] + sx).reshape(-1)
    py = (YY[..., None, None] + sy).reshape(-1)
    d = ray(P, px, py)
    eye = P['eye']
    t = np.where(d[:, 1] < -1e-6, -eye / np.minimum(d[:, 1], -1e-6), 1e4)
    X, Z = d[:, 0] * t, d[:, 2] * t
    # far bumps on the skyline: ice like the far plain, a darker right flank
    bump = skyline(P, px)
    hump = (py > P['horizon'] - bump) & (d[:, 1] >= -1e-6)
    ground = (d[:, 1] < -1e-6) | hump
    tint, gx, gz = lineae(P, X, Z)
    mat = chaos(P, X, Z)
    hx = (vn(X * 11.0, Z * 11.0, 1.0, 61) - 0.5) * 2.4 * mat
    hz = (vn(X * 11.0 + 5, Z * 11.0, 1.0, 62) - 0.5) * 2.4 * mat
    nrm = np.stack([-(gx + hx), np.ones_like(X), -(gz + hz)], -1)
    nrm /= np.linalg.norm(nrm, axis=-1, keepdims=True)
    mu0 = nrm @ SUN
    mu = -(nrm * d).sum(-1)
    lit = lommel(mu0, mu)
    flat = lommel(np.full_like(mu, SUN[1]), np.clip(-d[:, 1], 0, 1))
    # pale ice, a little brighter toward the horizon as the light grazes it, lifted or lowered by its slopes, softly blotched
    step = P['ice'] + 1.2 * ease((Z - 6) / 40) + 5.0 * (lit - flat) + 0.5 * (vn(X * 2.2, Z * 2.2, 1.0, 71) - 0.5)
    step = step - 0.5 * ease((Z - 60) / 120)
    right = skyline(P, px + 0.4) < skyline(P, px - 0.4)
    step = np.where(hump, P['ice'] + 1.0 - 2.6 * right, step)
    # the chaos matrix broke up the older lineae: inside it only its own rubbly brownish ice
    tint = tint * (1 - mat) + 0.55 * mat * (0.6 + 0.6 * vn(X * 9, Z * 9, 1.0, 91))
    step = step - 1.5 * mat
    tint = np.where(hump, 0.15, np.clip(tint, 0, 0.9))
    step = quant(np.clip(step, 0.4, 9.6), 4)
    tint = quant(tint, 8)
    col = colours('ss_europa_ice', step) * (1 - tint[:, None]) + colours('ss_europa_linea', step - 0.3) * tint[:, None]
    g = ground.reshape(N, N, SS_N * SS_N)
    mask = g.sum(-1) * 2 > SS_N * SS_N
    sel = (g == mask[..., None]).astype(float)
    cnt = np.maximum(sel.sum(-1), 1)
    out = (col.reshape(N, N, -1, 3) * sel[..., None]).sum(2) / cnt[..., None]
    tavg = (tint.reshape(N, N, -1) * sel).sum(-1) / cnt
    return out, mask, tavg


# ---- the tilted plates of the chaos patch, drawn on the panel

def poly_cover(pts):
    """Which pixels a polygon covers, crisp: a pixel is in when most of its 3 x 3 samples are."""
    s = (np.arange(3) + 0.5) / 3
    sx, sy = np.meshgrid(s, s)
    px = (XX[..., None, None] + sx)
    py = (YY[..., None, None] + sy)
    inside = np.zeros(px.shape, bool)
    n = len(pts)
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        if y1 == y2:
            continue
        cross = ((y1 > py) != (y2 > py)) & (px < (x2 - x1) * (py - y1) / (y2 - y1) + x1)
        inside ^= cross
    return inside.reshape(N, N, 9).sum(-1) >= 5


def hull(pts):
    """The convex hull of points, anticlockwise (Andrew's monotone chain, in a fixed order)."""
    pts = sorted(pts)
    if len(pts) < 3:
        return pts

    def turn(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for q in pts:
        while len(lo) >= 2 and turn(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(hi) >= 2 and turn(hi[-2], hi[-1], q) <= 0:
            hi.pop()
        hi.append(q)
    return lo[:-1] + hi[:-1]


# a shadow's reach on the panel for each row of height: right and a little away (up), from the Sun's low angle on the left
SHADOW = (2.8, -0.34)


def plates(P, im, tint, ground):
    """Lay the plates over the plain, far ones first: each a slab whose top (A far left, B far right, C near right, D near left) is tilted, so its exposed edges stand higher at some corners than others (thickness per corner, in rows). The top's light says how squarely it faces the Sun; the near face is dimly lit, the right face in shade, and the left face, where it shows, bright. Each first throws a hard shadow to the right on the ice. Returns the picture and a mask of the plates."""
    order = sorted(P['plates'], key=lambda q: max(c[1] for c in q['top']))
    shade = np.zeros((N, N), bool)
    for q in order:
        feet = [(x, y + t) for (x, y), t in zip(q['top'], q['t'])]
        tips = [(x + t * SHADOW[0], y + t * SHADOW[1]) for (x, y), t in zip(feet, q['t'])]
        shade |= poly_cover(hull(list(q['top']) + feet + tips))
    shade &= ground
    out = im.copy()
    sh = quant(2.0 + 0.4 * vn(XX, YY, 2.0, 131), 4)
    out[shade] = (colours('ss_europa_ice', sh) * (1 - tint[..., None]) + colours('ss_europa_linea', sh - 0.3) * tint[..., None])[shade]
    steps = np.full((N, N), -1.0)
    tints = np.zeros((N, N))
    for q in order:
        A, B, C, D = q['top']
        tA, tB, tC, tD = q['t']
        top = poly_cover((A, B, C, D))
        faces = [((D, C, (C[0], C[1] + tC), (D[0], D[1] + tD)), q.get('near', 5.6)),
                 ((B, C, (C[0], C[1] + tC), (B[0], B[1] + tB)), 2.6)]
        if q.get('left'):
            faces.append(((A, D, (D[0], D[1] + tD), (A[0], A[1] + tA)), 9.0))
        for pts, st in faces:
            m = poly_cover(pts) & ~top
            steps[m] = st
            tints[m] = 0.0
        steps[top] = q['lit']
        tints[top] = 0.0
        # a crisp lit rim along the top's sunward edges
        rim = (poly_cover((A, B, (B[0], B[1] + 1.0), (A[0], A[1] + 1.0))) | poly_cover((A, D, (D[0] + 1.0, D[1]), (A[0] + 1.0, A[1])))) & top
        steps[rim] = np.minimum(q['lit'] + 0.7, 9.8)
        # older ridges carried along on some plates: a faint reddish streak across the top
        if q.get('streak'):
            (u0, v0), (u1, v1), wd = q['streak']
            seg = poly_cover(((u0, v0), (u1, v1), (u1, v1 + wd), (u0, v0 + wd))) & top
            tints[seg] = 0.35
            steps[seg] = q['lit'] - 0.6
    on = steps >= 0
    st = quant(np.clip(steps, 0, 9.8), 4)
    col = colours('ss_europa_ice', st) * (1 - tints[..., None]) + colours('ss_europa_linea', st - 0.3) * tints[..., None]
    out[on] = col[on]
    # a lone dark pixel at a slab's thin corner reads as a speck: give it its lighter neighbours' colour
    dark = (shade & ~on) | (on & (steps < 3.2))
    pad = np.pad(dark, 1)
    near = sum(pad[1 + dy:N + 1 + dy, 1 + dx:N + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx)
    for y, x in zip(*np.nonzero(dark & (near <= 1))):
        nb = [out[y + dy, x + dx] for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))
              if 0 <= y + dy < N and 0 <= x + dx < N and not dark[y + dy, x + dx]]
        if nb:
            out[y, x] = np.mean(nb, axis=0)
    return out, on | ground


def plume(P, p):
    """The faint far plume's alpha at pose p: vapour and ice grains thrown up from beyond the horizon, a narrow stem spreading into a broad, thin canopy as it climbs (there is no wind to bend it), then thinning away from the stem up. Quiet before and after."""
    x0, base, top, spread = P['plume'][:4]
    show = float(np.interp(p, [0, 5, 12, 18, 27, 32], [0, 0, 1, 1, 0, 0]))
    climb = float(np.interp(p, [0, 5, 14, 32], [0, 0.3, 1, 1]))
    if show <= 0:
        return np.zeros((N, N))
    h = (base - (YY + 0.5)) / (base - top)                 # 0 at the horizon, 1 at its full height
    hc = np.clip(h, 0, 1.2)
    width = 0.9 + spread * hc ** 1.6
    across = np.exp(-((XX + 0.5 - x0) / width) ** 2)
    # densest low in the stem and in the canopy's rim, thinning toward its top and as it widens
    up = ease(h / 0.12) * ease((climb - h) / 0.3 + 0.3)
    thin = 1.0 / (0.6 + 0.4 * width / 0.9) ** 0.5
    grain = 0.85 + 0.3 * vn(XX * 1.2, YY * 0.7, 2.5, 101)
    a = 0.26 * show * across * up * thin * grain * (YY + 0.5 < base)
    if len(P['plume']) > 4:                                # the face keeps it in the side column, clear of the clock
        a = a * ease((P['plume'][4] - XX - 0.5) / 2.5)
    return quant(np.clip(a, 0, 0.3), 16)


# the plain, shared by both versions: (kind, a0, a1, slope, bend, half width, ridge, strength) for each linea,
# and the chaos patch's middle and radii, in units of the art's eye height (about 30 m)
GROUND = dict(
    # (kind, a0, a1, slope, bend, half width, ridge, strength, first and last place along it)
    lineae=(('along', -1.25, 4.0, 1.35, -0.16, 0.55, 0.5, 1.0, 2.5, 10.0),
            ('across', 0.0, 13.0, 0.75, 0.06, 2.0, 0.4, 0.9, -4.2, 3.4),
            ('along', 2.0, 25.0, -0.55, 0.004, 1.8, 0.3, 0.75, 18.0, 62.0),
            ('across', -6.0, 42.0, -0.9, 0.0, 3.5, 0.3, 0.45, -11.0, -1.5)),
    chaos=((1.15, 6.3), (1.45, 2.5)),
    ice=6.8,
)
# the plates on the art, in panel pixels: top corners A B C D (far left, far right, near right, near left), the rows each corner's
# edge stands over the matrix, the top's light, and optionally a bright left face and a streak of older ridge across the top.
# Few, large and low, lying in the matrix apart from each other, each tilted one way; tops a little dimmer than the whitest ice
PLATES = (
    dict(top=((30, 49), (43, 47.5), (45, 50.5), (32, 52.5)), t=(0.5, 1.5, 2.0, 0.5), lit=8.3),
    dict(top=((50, 46.5), (62, 46), (63, 48.5), (51, 49.5)), t=(1.5, 0.5, 0.5, 1.5), lit=6.8, left=True),
    dict(top=((36, 56), (52, 54), (55, 58.5), (38, 61)), t=(0.5, 2.0, 2.5, 1.0), lit=8.5, streak=((37, 57.5), (53, 55.5), 1.0)),
    dict(top=((58, 54), (66, 53), (67, 57), (59, 58.5)), t=(2.0, 0.5, 0.5, 1.5), lit=7.2, left=True),
)


def lowered(plates, h0, h1, k):
    """The plates for a view whose eye stands k times as high, its horizon at h1 instead of h0: every row below the horizon moves k times as far from it."""
    out = []
    for q in plates:
        r = dict(q)
        r['top'] = tuple((x, h1 + (y - h0) * k) for x, y in q['top'])
        r['t'] = tuple(t * k for t in q['t'])
        if 'streak' in q:
            (u0, v0), (u1, v1), wd = q['streak']
            r['streak'] = ((u0, h1 + (v0 - h0) * k), (u1, h1 + (v1 - h0) * k), wd * k)
        out.append(r)
    return tuple(out)


PLAN = {
    True: dict(GROUND,
               f=128.0, horizon=31.5, eye=1.0, plates=PLATES,
               skyline=((14.0, 6.0, 1.2), (40.0, 9.0, 1.6), (58.0, 4.0, 0.9)),
               globe=(44.5, 15.0, 13.6), roll=-26.0, phase=54.0,
               spot=((-22.0, -38.0), (7.0, 5.0)),
               space=[(0, 1.0), (31, 1.5)],
               stars=((5, 5, 6.2, 'h'), (21, 2, 5.2, ''), (61, 27, 5.4, ''), (3, 23, 5.0, 'v')),
               plume=(13.0, 31.5, 13.0, 5.5)),
    False: dict(GROUND,
                f=128.0, horizon=35.5, eye=0.875, plates=lowered(PLATES, 31.5, 35.5, 0.875),
                skyline=((14.0, 6.0, 1.0), (40.0, 9.0, 1.4), (58.0, 4.0, 0.8)),
                globe=(61.0, 15.5, 13.0), roll=-26.0, phase=54.0,
                spot=((-22.0, -38.0), (7.0, 5.0)),
                space=[(0, 1.0), (35, 1.5)],
                stars=((4, 3, 6.0, 'h'), (52, 31, 5.0, '')),
                plume=(2.5, 35.5, 19.0, 3.6, 9.5)),
}

_STILL = {}


def still(art):
    """What never moves: the black sky with its stars, and the plain."""
    if art not in _STILL:
        P = PLAN[art]
        sp = np.interp(YY, [q[0] for q in P['space']], [q[1] for q in P['space']])
        im = colours('ss_space', quant(sp))
        for x, y, s, side in P['stars']:
            im[y, x] = colours('ss_star', np.array(s))
            if side:
                q = (y, x + 1) if side == 'h' else (y + 1, x)
                im[q] = colours('ss_star', np.array(s - 2.5))
        ground, mask, tint = plain(P)
        im[mask] = ground[mask]
        im, mask = plates(P, im, tint, mask)
        _STILL[art] = (im, mask)
    return _STILL[art]


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    back, ground = still(art)
    im = back.copy()
    # the plume, far off over the horizon, behind Jupiter and the ground
    a = plume(P, p) * ~ground
    over(im, colours('ss_europa_plume', quant(5.0 + 3.0 * a / 0.3, 2)), a)
    # Jupiter; on the face its clouds hold still beside the clock
    hold = None if art else 1 - ease((XX + 0.5 - 55.0) / 4.0)
    glob, cover = jupiter(P, p, hold)
    over(im, glob, quant(cover * ~ground, 4))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'europa')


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
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('ss_')} == set(SS)
    for pair, table, lit in ((TEXT, SAFE, True), (TEXT_LIGHT, SAFE_LIGHT, False)):
        for name, v in table.items():
            if v is None:
                continue
            steps = range(round(v * 10), 101) if lit else range(round(v * 10) + 1)
            low = min(pk.contrast(rgb(t), rgb(pk.shade(name, i / 10))) for t in pair for i in steps)
            assert low >= 4.55, (pair, name, low)


def check_clear():
    """On the face, Jupiter, the plume and the stars stay at least 2 px from every pixel the clock and date can light (x 19-43, rows 6-22)."""
    P = PLAN[False]
    cx, cy, R = P['globe']
    assert cx - R >= 46, 'Jupiter too near the clock'
    for x, y, _, side in P['stars']:
        assert not (17 <= x <= 46 and 4 <= y <= 25), ('star near the clock', x, y)
    for p in range(BEATS):
        a = plume(P, p)
        assert not a[4:25, 17:46].any(), ('plume near the clock', p)


if __name__ == '__main__':
    check_pairs()
    check_clear()
    space = [(y, pk.shade('ss_space', float(np.interp(y, [q[0] for q in PLAN[False]['space']], [q[1] for q in PLAN[False]['space']])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], '#97A6BE']})
    moments()
    pk.finish(problems, code)
