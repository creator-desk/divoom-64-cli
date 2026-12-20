"""Pluto: Pluto with its wide pale heart of nitrogen ice, dark red highlands, thin blue haze at the edge, grey Charon beyond. The Solar System series.

The picture: Pluto large in deep blue-black space, sunlit from the left, so its left limb is bright and the terminator crosses its right side. We look at it from a little north of its equator. Tombaugh Regio, the pale heart, sits a little left of the middle: its western lobe, Sputnik Planitia, is a smooth plain of cream-white nitrogen ice with faint cells and a step or two of tone, its western rim straighter, a bulge to the north-east and a narrower southern tail that bends west; its eastern lobe is rougher, a pitted pale upland joined to Sputnik along their shared edge and fraying into the ground, and the terminator runs across it. The two lobes are unlike in size, shape and texture, and the heart has no point at its foot. West of the heart, along the equator, lies the long dark maroon-brown belt once called Cthulhu Macula (now Belton Regio), soft-edged, its blunt western end over the left limb, breaking into a chain of dark patches as it nears the heart. Muted uplands fill the rest, cream-yellow, tan and grey in patches, paler and cooler toward the north pole. A thin blue haze hangs in layers over the sunlit limb only. Grey Charon, a disc about a third of Pluto's width in the art (smaller on the face), lies beyond on the upper right, lit from the same side, its dark reddish north polar cap (Mordor Macula) tipped toward us.

The story, one a loop: the two worlds are locked face to face, so little moves. A slow shimmer travels along the haze layers, the light on the limb and the terminator shift a little and settle back, and Charon drifts a short way along its path and back. Frame 0 is the start of the quiet.

Facts, and where they are bent: Tombaugh Regio is about 1,590 km across; Sputnik Planitia, its smoother western lobe, is a basin of nitrogen ice with methane and carbon monoxide, broken into convection cells some 16 to 48 km across. Belton Regio (Cthulhu) is a dark tholin-stained belt along the equator some 3,000 km long, west of the heart. The haze holds about twenty thin layers up to 200 km and more above the ground, blue in light scattered by small particles; it shows best when backlit, and is drawn here brighter than it would be in this light. Charon's mean radius is 0.51 of Pluto's; its grey water-ice surface has a reddish-brown north polar cap. Pluto and Charon are mutually tidally locked, Charon's orbit lies in Pluto's equatorial plane, and the heart lies near the point opposite Charon, so Charon sits behind Pluto as seen from in front of the heart: here it is shown up and to the right, behind and beyond, drawn far closer in than it is (its true distance is about sixteen Pluto radii) and smaller than its true half of Pluto's width, as if seen from much farther behind. The planet is seen half lit, as from a passing craft, where from Earth it is always nearly full.

Built on the opener's shared ss_ ramps, text pairs and helpers (sun_prominence.py), with Pluto's own: ss_pluto_ice, ss_pluto_ground, ss_pluto_dark, ss_pluto_haze, ss_charon and ss_charon_cap. Helpers: beat, ease, vn, colours, quant, over, sphere, light_step, heart, belt, cells, haze, charon.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pluto-heart'
FRAMES, SPEED = 48, 200
META = {"title": "Pluto", "category": "nature",
        "description": "Pluto with its wide pale heart of nitrogen ice, the dark red belt along its equator, thin blue haze over the sunlit edge and grey Charon beyond. #pluto #space #pixelart"}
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
# Pluto's and Charon's own ramps: one step scale for light, so ice, ground and the dark belt under the same light sit at the same step
pk.register_ramps({
    # the heart's nitrogen ice: night (0-1), dusk grey blue (2-3), grey (4-5), pale stone (6-7), cream (8-9), cream white (10)
    'ss_pluto_ice': pk.make_ramp(['#0A0C1C', '#262838', '#5E5C68', '#A69E9C', '#DCD2C6', '#F8F0E4']),
    # the uplands, a muted tan: night (0-1), dusk brown (2-3), dun (4-5), tan (6-7), sand (8-9), pale cream (10)
    'ss_pluto_ground': pk.make_ramp(['#0A0C1C', '#24201F', '#504234', '#867056', '#B49C7C', '#D6C4A4']),
    # the dark reddish-brown belt (Belton Regio, once Cthulhu): night (0-1), maroon black (2-3), maroon brown (4-5), red brown (6-7), umber (8-9), pale umber (10)
    'ss_pluto_dark': pk.make_ramp(['#0A0C1C', '#1A0E10', '#321814', '#4E261C', '#6A3A2A', '#88543E']),
    # the haze layers over the limb: space (0-1), ink blue (2-3), blue (4-5), clear blue (6-7), pale blue (8-10)
    'ss_pluto_haze': pk.make_ramp(['#070A1A', '#0E1A3A', '#1E3A74', '#3A66AC', '#6C9AD6', '#A8CCF2']),
    # Charon's grey water ice: night (0-1), slate (2-3), grey (4-5), pale grey (6-7), light grey (8-10)
    'ss_charon': pk.make_ramp(['#0A0C1C', '#24262E', '#4C4E56', '#7C7E84', '#A8A8AC', '#D0CECA']),
    # Charon's reddish north polar cap (Mordor Macula): night (0-1), brown black (2-3), umber (4-5), red brown (6-7), tan (8-10)
    'ss_charon_cap': pk.make_ramp(['#0A0C1C', '#1E1210', '#3C2218', '#5C3626', '#7A4C38', '#96644C']),
})
SS = ('ss_space', 'ss_star', 'ss_rim', 'ss_photosphere', 'ss_prominence', 'ss_sun_spot', 'ss_sun_glow',
      'ss_pluto_ice', 'ss_pluto_ground', 'ss_pluto_dark', 'ss_pluto_haze', 'ss_charon', 'ss_charon_cap')
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None,
        'ss_pluto_ice': 5.4, 'ss_pluto_ground': 7.1, 'ss_pluto_dark': None, 'ss_pluto_haze': 7.6, 'ss_charon': 6.7, 'ss_charon_cap': None}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9,
              'ss_pluto_ice': 3.6, 'ss_pluto_ground': 4.6, 'ss_pluto_dark': 9.0, 'ss_pluto_haze': 5.1, 'ss_charon': 4.2, 'ss_charon_cap': 7.7}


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
    """For the panel points (x, y) (default: every pixel's centre): the globe's cover of the pixel, its latitude and longitude in degrees (east to the right, 0 facing us), mu (how far it faces us), its sunlight (Lambert) and its distance from the centre in radii. tilt: the latitude we look from."""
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
    return cover, lat, lon, Z, lit, r


def light_step(Z, lit):
    """The light as a ramp step: an icy world darkens little toward its limb; the terminator fades over a few pixels to a night side just above space."""
    soft = ease((lit + 0.03) / 0.24)
    b = np.clip(lit, 0, 1) ** 0.7 * np.clip(Z, 0.05, 1) ** 0.10
    return 0.7 + soft * (0.9 + 8.2 * np.clip(b, 0, 1) ** 0.75)


# ---- Pluto's surface, in degrees from the heart's reference point (u east along the latitude, v north)

def heart(u, v):
    """Tombaugh Regio: (Sputnik Planitia's cover, the eastern lobe's cover, the eastern lobe's mottling 0..1). Sputnik is an uneven oval leaning so its southern end lies west of its northern one, with a crisp edge; the eastern lobe is a ragged union of pale patches that frays into the ground. The two are unlike; the heart's foot is the round southern end of Sputnik, west of the middle, never a point."""
    su = (u + 8.0 - 0.30 * (v - 2.0)) / 16.5
    sv = (v - 2.0) / 27.0
    # narrower toward the southern tail; the western rim flatter (a higher power on that side)
    su = su * (1 + 0.55 * ease(-sv / 0.9))
    power = np.where(su < 0, 3.4, 2.0)
    rho = (np.abs(su) ** power + np.abs(sv * (1 + 0.10 * (sv < 0))) ** 2) ** 0.5
    # a bulge to the north-east
    rho = np.minimum(rho, np.hypot((u - 5.0) / 9.5, (v - 20.0) / 10.0))
    rho = rho + 0.14 * (vn(u, v, 5.0, 21) - 0.5) + 0.06 * (vn(u, v, 2.5, 22) - 0.5)
    sput = ease((1.0 - rho) / 0.10 + 0.5)
    field = np.full(u.shape, -1.0)
    for bu, bv, br in ((18.0, 14.0, 17.0), (31.0, 22.0, 13.0), (11.0, 2.0, 12.0), (29.0, 5.0, 11.0), (22.0, 32.0, 9.0), (10.0, 20.0, 11.0)):
        field = np.maximum(field, 1 - np.hypot(u - bu, v - bv) / br)
    rough = vn(u, v, 4.5, 31) - 0.5
    field = field + 0.26 * rough + 0.18 * (vn(u, v, 12.0, 32) - 0.5)
    east = ease((field + 0.02) / 0.30)
    mottle = ease((vn(u, v, 6.0, 33) - 0.2) / 0.6)
    return sput, east, mottle


def belt(u, v):
    """The dark belt along the equator west of the heart (Belton Regio, once Cthulhu): long, blunt at its western end, its tail thinning toward the heart's south-west edge, its edges ragged."""
    mid = -19.0 + 3.0 * np.sin(np.radians(u * 2.2 + 40)) + 3.0 * (vn(u, 0, 18.0, 43) - 0.5)
    half = 13.5 * ease((u + 150.0) / 22.0) * (0.40 + 0.60 * ease((-u - 20.0) / 22.0))
    edge = half - np.abs(v - mid) + 8.0 * (vn(u, v, 7.0, 41) - 0.5)
    tail = ease((-u - 14.0) / 10.0)
    # nearer the heart it breaks into a chain of dark patches along the equator
    chain = ease((vn(u, v * 0.6, 8.0, 44) - 0.34) / 0.2)
    near = ease((u + 50.0) / 30.0)
    return ease(edge / 6.0) * tail * (1 - near + near * chain)


def cells(u, v, seed=51):
    """Sputnik's faint convection cells: the ridged margins between cells about 6 degrees across, as a field 0..1 that is 1 on a margin."""
    cs = 6.0
    gu, gv = u / cs, v / cs
    d1 = np.full(u.shape, 9.0)
    d2 = np.full(u.shape, 9.0)
    for du in (-1, 0, 1):
        for dv in (-1, 0, 1):
            iu, iv = np.floor(gu) + du, np.floor(gv) + dv
            pu = iu + 0.15 + 0.7 * _hash(iu, iv, seed)
            pv = iv + 0.15 + 0.7 * _hash(iu, iv, seed + 1)
            d = np.hypot(gu - pu, gv - pv)
            d2 = np.where(d < d1, d1, np.minimum(d2, d))
            d1 = np.minimum(d1, d)
    return ease(1 - (d2 - d1) / 0.22)


def surface(lat, lon, P):
    """Each pixel's ground: weights of ice, ground and dark belt, and a tone offset in steps."""
    h_lat, h_lon = P['heart']
    v = lat - h_lat
    u = ((lon - h_lon + 180) % 360) - 180
    u = u * np.cos(np.radians(np.clip(lat, -80, 80))) / math.cos(math.radians(h_lat))
    sput, east, mottle = heart(u, v)
    dark = belt(u, v) * (1 - sput)
    ice = np.maximum(sput, east * (0.80 + 0.18 * mottle) * (1 - sput))
    dark = dark * (1 - ice)
    # the tone: tan ground with streaky patches, the north polar region paler and greyer
    tone = 0.7 * (vn(lon * 0.5, lat, 6.0, 61) - 0.5) + 0.4 * (vn(lon, lat, 3.0, 62) - 0.5)
    polar = ease((lat - 42) / 26)
    # a darker ring of ground round the paler north polar cap, and darker streaks in the far south
    tone = tone + 0.5 * polar - 0.7 * np.exp(-((lat - 50) / 8) ** 2) * (0.6 + 0.8 * vn(lon * 0.4, lat, 5.0, 63)) - 0.5 * ease((-lat - 28) / 14)
    # Sputnik: smooth, its cells' margins a little darker, a thin darker rim of broken hills along its western edge
    cm = cells(u, v) * ease((sput - 0.6) / 0.3)
    rim = ease((0.95 - np.abs(sput - 0.5) * 2) / 0.4) * ease((-u - 8.0 + 0.3 * (v - 2.0)) / 4.0)
    inner = 1.3 * (vn(u, v, 9.0, 24) - 0.5) + 0.5 * ease(v / 30)
    pits = 1.2 * (vn(u, v, 2.8, 34) - 0.5)
    ice_tone = 0.1 + sput * inner - 0.7 * cm - 0.8 * rim + (1 - sput) * (pits - 0.9 * (1 - mottle))
    grey = 0.45 * ease((vn(lon * 0.45, lat * 0.8, 7.0, 64) - 0.56) / 0.2) * (1 - polar)
    cream = 0.5 * ease((vn(lon * 0.5, lat * 0.9, 6.0, 65) - 0.58) / 0.2)
    return ice, dark, tone, ice_tone, polar, grey, cream


# ---- the haze and Charon

def haze(r, X, Y, R, p, art):
    """The thin blue layers over the sunlit limb only, as ramp steps of ss_pluto_haze outside the disc. Three layers about a pixel apart, fading outward and toward the night side; a slow brightening travels along them and round again."""
    d = (r - 1) * R                         # pixels above the ground
    ang = np.arctan2(Y, X)                  # 0 to the right, pi on the left (the Sun's side)
    side = ease((-X / np.maximum(r, 1e-6) - 0.30) / 0.55)
    layers = np.exp(-((d - 0.5) / 0.55) ** 2) * 1.0 + np.exp(-((d - 1.8) / 0.45) ** 2) * 0.55
    wave = 0.82 + 0.18 * np.cos(3 * ang - TURN * p) + 0.06 * np.cos(5 * ang + 2 * TURN * p + 1.0)
    return quant((4.8 if art else 4.4) * layers * side * wave, 4) * (d > -0.2)


def charon(im, cx, cy, r, phase, tilt):
    """Charon at (cx, cy), radius r px, lit from the same side as Pluto: grey water ice, darker toward its poles, a dark reddish cap over its north pole, tipped toward us by `tilt`."""
    X, Y = (XX + 0.5 - cx) / r, (cy - YY - 0.5) / r
    d = np.hypot(X, Y)
    cover = np.clip((1 - d) * r + 0.5, 0, 1)
    Z = np.sqrt(np.clip(1 - X * X - Y * Y, 0, 1))
    s = sun_dir(phase)
    lit = X * s[0] + Y * s[1] + Z * s[2]
    L = 0.8 * light_step(Z, lit) - 0.4 - 0.8 * ease((0.45 - lit) / 0.45) * (lit > -0.05)
    t = math.radians(tilt)
    north = Y * math.cos(t) + Z * math.sin(t)
    lat = np.degrees(np.arcsin(np.clip(north, -1, 1)))
    lon = np.degrees(np.arctan2(X, -Y * math.sin(t) + Z * math.cos(t)))
    patch = vn(lon * 0.12, lat * 0.12, 1.6, 72) - 0.5
    grey = colours('ss_charon', quant(L - 0.6 * ease((np.abs(lat) - 30) / 40) + 1.4 * patch * (L > 3), 2))
    cap = 0.8 * ease((lat - 46 + 22 * (vn(lon * 0.08, lat * 0.08, 1.4, 71) - 0.5)) / 20)
    capc = colours('ss_charon_cap', quant(L * 0.85, 2))
    col = grey * (1 - cap[..., None]) + capc * cap[..., None]
    over(im, col, quant(cover, 4))


# ---- the plan of each version

PLAN = {
    True: dict(
        globe=(28.0, 37.5, 26.5), tilt=24.0, phase=45.0, heart=(20.0, -13.0),
        space=[(0, 1.3), (30, 1.9), (63, 2.4)],
        stars=((4, 4, 6.2, 'h'), (60, 30, 5.4, ''), (40, 2, 5.0, ''), (61, 58, 5.8, 'v'), (34, 6, 5.2, '')),
        charon=dict(at=(54.5, 11.5), r=8.2, drift=(1.4, 0.5)),
    ),
    False: dict(
        globe=(32.0, 56.0, 28.0), tilt=6.0, phase=45.0, heart=(20.0, -14.0),
        space=[(0, 1.3), (30, 1.9), (63, 2.4)],
        stars=((4, 6, 5.6, 'h'), (3, 40, 5.0, ''), (61, 44, 5.4, 'v')),
        charon=dict(at=(59.0, 32.5), r=4.2, drift=(0.9, 0.3)),
    ),
}


def charon_at(P, p):
    """Charon's centre at pose p: a short drift along its path and back, eased so it rests at both ends."""
    (x, y), (dx, dy) = P['charon']['at'], P['charon']['drift']
    s = 0.5 - 0.5 * math.cos(TURN * p)
    return x + dx * s, y + dy * s


_STILL = {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    cx, cy, R = P['globe']
    sp = np.interp(YY, [q[0] for q in P['space']], [q[1] for q in P['space']])
    im = colours('ss_space', quant(sp))
    for x, y, s, side in P['stars']:
        im[y, x] = colours('ss_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('ss_star', np.array(s - 2.5))
    # Charon beyond, drawn first: Pluto is nearer
    chx, chy = charon_at(P, p)
    charon(im, chx, chy, P['charon']['r'], P['phase'], P['tilt'])
    # the light on the limb shifts a little and settles back
    phase = P['phase'] + 2.4 * (0.5 - 0.5 * math.cos(TURN * p)) ** 1.5
    cover, lat, lon, Z, lit, r = sphere(cx, cy, R, P['tilt'], phase)
    X, Y = (XX + 0.5 - cx) / R, (cy - YY - 0.5) / R
    # the haze, over space beside the lit limb
    hz = haze(r, X, Y, R, p, art)
    hcol = colours('ss_pluto_haze', hz)
    over(im, hcol, ease(hz / 1.2) * (1 - cover))
    L = light_step(Z, lit)
    ice, dark, tone, ice_tone, polar, grey, cream = surface(lat, lon, P)
    g = colours('ss_pluto_ground', quant(L * (0.88 + 0.08 * tone) + 0.75 * tone - 0.2, 4))
    # greyer patches, pale cream-yellow patches, and a paler, cooler north
    gr = colours('ss_charon', quant(L * 0.86 + 0.2 * tone, 4))
    g = g * (1 - grey[..., None]) + gr * grey[..., None]
    cr = colours('ss_pluto_ice', quant(L * 0.80 + 0.3 * tone, 4)) * np.array([1.0, 0.98, 0.88])
    g = g * (1 - cream[..., None]) + cr * cream[..., None]
    pg = colours('ss_pluto_ice', quant(L * 0.84, 4)) * np.array([0.97, 0.99, 1.03])
    g = g * (1 - 0.6 * polar[..., None]) + pg * 0.6 * polar[..., None]
    dvar = vn(lon * 0.6, lat, 5.0, 45) - 0.5
    dk = colours('ss_pluto_dark', quant(L * 0.80 + 1.2 * dvar, 4))
    ic = colours('ss_pluto_ice', quant(L * 0.99 + ice_tone, 4))
    glob = g * (1 - dark[..., None]) + dk * dark[..., None]
    glob = glob * (1 - ice[..., None]) + ic * ice[..., None]
    # the sunlit edge: a thin lift toward cream, and the haze's blue laid over the ground's last pixel
    rim = ease((1 - Z - 0.82) / 0.18) * ease((lit - 0.15) / 0.3)
    over(glob, colours('ss_rim', np.array(7.4)), quant(0.26 * rim, 8))
    over(glob, colours('ss_pluto_haze', np.array(6.0)), quant(0.22 * rim * ease((r - 0.94) / 0.05), 8))
    over(im, glob, cover)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'pluto')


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
    """Charon never sits level with Pluto's middle (two discs side by side at one height are a pair of eyes), and it keeps clear of the globe's limb."""
    for art, P in PLAN.items():
        cx, cy, R = P['globe']
        for p in range(BEATS):
            x, y = charon_at(P, p)
            assert cy - y > 0.8 * R, (art, p, 'Charon level with Pluto')
            assert math.hypot(x - cx, y - cy) > R + P['charon']['r'] + 1.5, (art, p, 'Charon touching Pluto')


if __name__ == '__main__':
    check_pairs()
    check_apart()
    space = [(y, pk.shade('ss_space', float(np.interp(y, [q[0] for q in PLAN[False]['space']], [q[1] for q in PLAN[False]['space']])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], '#8E6A48']})
    moments()
    pk.finish(problems, code)
