"""Saturn: the globe and its rings open about thirteen degrees, as they look from Earth in October 2027, lit from the left, with orange Titan and small moons. Part of The Solar System series.

The picture: Saturn's pale gold globe, banded, lies across the middle with its rings tilted thirteen degrees toward us, so their thin ellipse runs from one side of the panel to the other. We see the rings' south face, the face the Sun lights now. The near half of the rings crosses in front of the globe's northern half as a band of light; the far half passes behind the globe and shows only beyond its edges. The rings are drawn from their real radii: the faint grey C ring next to the globe, the broad bright B ring, the dark Cassini Division, then the greyer A ring. Sunlight comes from the left: the globe has a lit left limb and a dark terminator on its right, the rings cast their shadow on the northern half of the globe, traced from the Sun's place: seen from so near the Sun's own direction it lies mostly hidden behind the near rings and shows as a dark band along their upper edge that widens toward the terminator; the globe casts its own shadow across the rings behind it on the right. Titan, orange-tan in its thick haze, stands off the rings on the upper right; small pale moons lie near the ring plane.

The story, one a loop: the cloud bands drift slowly round with the planet's spin (a gentle wave in the belts slides to the right and repeats a sixth of a turn later, so the loop closes); Mimas, a small pale dot, slides away from the globe along its path, low beside the rings, and leaves the panel; then it comes out again from behind the globe's left edge and slides out to where the loop began. Titan and Dione drift a little along their paths and back.

Facts, and where they are bent: the rings' opening from Earth is 13.4 degrees on 1 October 2027, 13.1 on 10 October and 12.5 at the month's end (south face, lit from the south at 13.0 to 13.3 degrees). Ring radii in units of the globe's equatorial radius: C ring 1.24 to 1.53, B ring 1.53 to 1.95, Cassini Division 1.95 to 2.03, A ring 2.03 to 2.27. The globe's polar radius is 0.902 of its equatorial one. Bent: from Earth Saturn is seen almost full (phase under six degrees), so no shadows show; here the Sun is set some sixty degrees to the left so that the series' light falls from the left and the shadows read. The moons are drawn far closer in than they are (Titan's true path would lie a panel's width away), and larger than life (Titan as a disc of about four pixels, the small moons a pixel). The moons and the clouds move many thousands of times faster than they do.

Uses the series' ss_ ramps, TEXT_LIGHT, SAFE, SAFE_LIGHT and helpers from the opener (sun_prominence.py), and adds ss_saturn_globe, ss_saturn_pole, ss_saturn_ring and ss_titan.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'saturn-rings'
FRAMES, SPEED = 48, 200
META = {"title": "Saturn", "category": "nature",
        "description": "Saturn with its rings open thirteen degrees, as they look from Earth in October 2027: the dark Cassini Division, the rings' shadow on the globe, orange Titan and a small moon sliding out from behind the planet. #saturn #space #pixelart"}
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
# Saturn's own: the globe's clouds from the night side to the lit equatorial zone: night brown (0-1), umber (2-3), ochre (4-5), butterscotch (6-7), pale gold (8-9), cream (10)
pk.register_ramps({
    'ss_saturn_globe': pk.make_ramp(['#120C0C', '#3A2618', '#7A5634', '#B48A54', '#D8B478', '#EED6A2', '#FFF0CE']),
    # the south polar cap's duller haze: night (0-1), olive grey (2-5), grey gold (6-8), pale (9-10)
    'ss_saturn_pole': pk.make_ramp(['#100E10', '#2E2C2A', '#5C5A4E', '#8C8670', '#B4AC8E', '#D4CCB0']),
    # the rings' particles, lit on the face we see: ring shadow (0-1), dun (2-3), taupe (4-5), beige (6-7), cream (8-10)
    'ss_saturn_ring': pk.make_ramp(['#0A0A10', '#2C2824', '#5C5246', '#908270', '#BCAE94', '#DED2B6', '#F6EEDA']),
    # Titan's orange haze: night (0-1), rust brown (2-3), orange (4-6), tan (7-8), pale tan (9-10)
    'ss_titan': pk.make_ramp(['#120804', '#3E1C0A', '#7E4016', '#B86C28', '#D8964A', '#ECBC78', '#FADCA8']),
})
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None,
        'ss_saturn_globe': 4.9, 'ss_saturn_pole': 6.3, 'ss_saturn_ring': 5.3, 'ss_titan': 5.6}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9,
              'ss_saturn_globe': 3.0, 'ss_saturn_pole': 3.7, 'ss_saturn_ring': 3.3, 'ss_titan': 3.4}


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


def blur(a, r=2.0):
    """A soft glow of a field: a separable gaussian of radius r."""
    k = np.exp(-(np.arange(-6, 7) / r) ** 2)
    k /= k.sum()
    out = np.apply_along_axis(lambda v: np.convolve(v, k, mode='same'), 0, a)
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode='same'), 1, out)


# ---- Saturn in three dimensions
# Saturn's frame: the centre at the origin, the equatorial radius 1, the rings in the plane z = 0, north at +z.
# We look from 13.2 degrees south of the ring plane (Earth, early October 2027), so we see the rings' south face.
OPEN = math.radians(13.2)
POLAR = 0.902                        # polar radius / equatorial radius
VIEW = np.array([0.0, -math.cos(OPEN), -math.sin(OPEN)])     # from Saturn toward us
EX = np.array([1.0, 0.0, 0.0])                                # the screen's right
EU = np.array([0.0, -math.sin(OPEN), math.cos(OPEN)])        # the screen's up: the near half of the rings lies above the centre
SUN_OPEN = math.radians(13.1)        # the Sun lights the south face from 13.1 degrees
SUN_AZ = math.radians(60.0)          # how far round to our left the Sun is set (the bend: the phase seen from Earth is under six degrees)
SUN = np.array([-math.sin(SUN_AZ) * math.cos(SUN_OPEN), -math.cos(SUN_AZ) * math.cos(SUN_OPEN), -math.sin(SUN_OPEN)])

# The rings by radius: (inner, outer, opacity, lit step on ss_saturn_ring)
RINGS = (
    (1.239, 1.527, 0.16, 4.2),       # C ring: faint, grey
    (1.527, 1.640, 0.80, 6.6),       # inner B ring
    (1.640, 1.951, 0.98, 8.8),       # B ring: the brightest, nearly opaque
    (1.951, 2.027, 0.10, 2.6),       # the Cassini Division: nearly empty
    (2.027, 2.269, 0.72, 6.9),       # A ring: greyer
)
RING_OUT = 2.269
ENCKE = 2.2166


def ring_at(r):
    """Opacity and lit step of the rings at radius r (arrays), with fine ringlets in the B and A rings."""
    op, st = np.zeros_like(r), np.zeros_like(r)
    for r0, r1, o, s in RINGS:
        inside = (r >= r0) & (r < r1)
        op, st = np.where(inside, o, op), np.where(inside, s, st)
    rip = vn(r * 60.0, 0 * r, 1.6, 41) - 0.5
    b = (r >= 1.527) & (r < 1.951)
    st = st + np.where(b, 1.1 * rip, 0.0) + np.where((r >= 1.527) & (r < 1.7), -0.8 * (1.7 - r) / 0.17, 0.0)
    a = (r >= 2.027) & (r < RING_OUT)
    st = st + np.where(a, -1.4 * (r - 2.027) / 0.24 + 0.6 * rip, 0.0)
    enc = a & (np.abs(r - ENCKE) < 0.012)
    op = np.where(enc, 0.35, op)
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


def screen_basis(psi):
    """The screen's right and up in Saturn's frame, with the whole system turned psi radians on the panel."""
    c, s = math.cos(psi), math.sin(psi)
    return c * EX - s * EU, s * EX + c * EU


def to_screen(P, M):
    """A point M in Saturn's frame to panel pixels (x, y) and its depth toward us."""
    right, up = screen_basis(P['psi'])
    cx, cy, R = P['saturn']
    return cx + R * float(M @ right), cy - R * float(M @ up), float(M @ VIEW)


def belts(lat, lon, p, seed):
    """The globe's cloud step by latitude (planetographic, radians) and longitude: a pale equatorial zone, tan belts, a dimmer high north, with a gentle wave in the belts that slides with the spin. The wave repeats six times round, and the planet turns a sixth of a turn a loop, so the loop closes."""
    d = np.degrees(lat)
    spin = lon - (2 * math.pi / 6) * (p / BEATS)
    wave = 1.3 * np.sin(6 * spin + 0.8) + 0.7 * np.sin(12 * spin + 2.1 + 0.3 * d)
    dd = d + wave * (np.abs(d) > 8) * (np.abs(d) < 48)
    band = (9.0
            - 1.0 * ease((np.abs(dd) - 9) / 4) * (1 - ease((np.abs(dd) - 21) / 4))          # the equatorial belts
            - 0.55 * ease((np.abs(dd) - 30) / 3) * (1 - ease((np.abs(dd) - 38) / 3))         # the next belts
            - 0.7 * ease((np.abs(dd) - 50) / 8))                                              # the dimmer high latitudes
    band = band + 0.35 * ease((5 - np.abs(dd)) / 3)                                            # the pale equator itself
    band = band + 0.45 * (vn(d * 1.6, 0 * d, 1.0, seed) - 0.5)                                 # thin unlike bands
    return band


def render(P, p):
    """The planet and its rings at pose p: float RGB, with the space behind (the moons go on after)."""
    cx, cy, R = P['saturn']
    right, up = screen_basis(P['psi'])
    ss = 4
    off = (np.arange(ss) + 0.5) / ss
    acc = np.zeros((N, N, 3))
    sp = np.interp(YY, [q[0] for q in P['space']], [q[1] for q in P['space']])
    space = colours('ss_space', quant(sp))
    for oy in off:
        for ox in off:
            X = (XX + ox - cx) / R
            Y = -(YY + oy - cy) / R
            o = X[..., None] * right + Y[..., None] * up
            d = np.broadcast_to(VIEW, o.shape)
            # the globe
            hit, s_near, _ = hit_globe(o, d)
            Pg = o + s_near[..., None] * VIEW
            n = Pg * np.array([1.0, 1.0, 1.0 / POLAR ** 2])
            n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
            mu0, mu = n @ SUN, np.clip(n @ VIEW, 0.02, 1)
            lat = np.arcsin(np.clip(n[..., 2], -1, 1))
            lon = np.arctan2(Pg[..., 1], Pg[..., 0])
            lit = np.clip(mu0, 0, 1) ** 0.95 * mu ** -0.05 * ease((mu0 + 0.04) / 0.16)
            # the rings' shadow on the northern half
            t = -Pg[..., 2] / SUN[2]
            Q = Pg + t[..., None] * SUN
            rq = np.hypot(Q[..., 0], Q[..., 1])
            op_s, _ = ring_at(rq)
            north = Pg[..., 2] > 0
            lit = lit * np.where(north & (t > 0), 1 - 0.97 * op_s, 1.0)
            band = belts(lat, lon, p, P['seed'])
            step = 1.3 + (band - 1.3) * lit ** 0.5
            globe = colours('ss_saturn_globe', step)
            cap = ease((-np.degrees(lat) - 62) / 10)
            globe = globe * (1 - cap[..., None]) + colours('ss_saturn_pole', step - 0.6) * cap[..., None]
            # the rings, where the ray crosses their plane
            s_r = -o[..., 2] / VIEW[2]
            Pr = o + s_r[..., None] * VIEW
            r = np.hypot(Pr[..., 0], Pr[..., 1])
            op, rstep = ring_at(r)
            shadowed, sa, sb = hit_globe(Pr, np.broadcast_to(SUN, Pr.shape))
            shadowed = shadowed & (sa > 0)
            ring = colours('ss_saturn_ring', np.where(shadowed, 0.9 + 0.1 * rstep, rstep))
            # lay it together: space, the far rings, the globe, the near rings
            col = space.copy()
            behind = (~hit) | (s_r > s_near)
            col = np.where(hit[..., None], globe, col)
            a = np.where(behind, op, 0.0)[..., None]
            col = col * (1 - a) + ring * a
            acc += col
    return acc / (ss * ss)


def moon_at(P, M):
    """How much of a small moon at M shows (0 hidden behind the globe, 1 clear) and how lit it is (0 in Saturn's shadow)."""
    x, y, depth = to_screen(P, M)
    right, up = screen_basis(P['psi'])
    cx, cy, R = P['saturn']
    o = ((x - cx) / R) * right + (-(y - cy) / R) * up
    hit, s_near, _ = hit_globe(o[None], VIEW[None])
    hidden = bool(hit[0]) and depth < s_near[0]
    sh, sa, _ = hit_globe(M[None], SUN[None])
    return (0.0 if hidden else 1.0), (0.1 if (sh[0] and sa[0] > 0) else 1.0)


def orbit(a, t):
    return np.array([a * math.cos(t), a * math.sin(t), 0.0])


def put_dot(im, x, y, colour, alpha=1.0):
    """A small moon of one pixel at a sub-pixel place: its light shared between two pixels along x only (never four arms)."""
    ix = math.floor(x)
    fx = x - ix
    iy = int(round(y))
    for xx, w in ((ix, 1 - fx), (ix + 1, fx)):
        if 0 <= xx < N and 0 <= iy < N and w > 0:
            over(im[iy:iy + 1, xx:xx + 1], np.asarray(colour, float), np.array([[alpha * w]]))


def titan(im, x, y, rad, glow):
    """Titan: an orange-tan disc in its thick haze, lit from the left, a faint rim of haze beyond its edge."""
    dx, dy = XX + 0.5 - x, YY + 0.5 - y
    d = np.hypot(dx, dy)
    cover = np.clip(rad - d + 0.5, 0, 1)
    side = np.clip(-dx / rad, -1, 1)
    step = 6.3 + 1.6 * side - 1.2 * (d / rad) ** 2
    over(im, colours('ss_titan', quant(step, 2)), quant(cover, 4))
    haze = np.exp(-np.clip(d - rad, 0, None) / 0.6) * (d > rad - 0.3) * (1 - cover)
    over(im, colours('ss_titan', np.full(d.shape, 3.0)), quant(glow * haze, 4))


# ---- the plan of each version

PLAN = {
    True: dict(
        saturn=(32.0, 32.0, 17.5),
        psi=math.radians(-24.0),
        space=[(0, 2.2), (63, 3.0)],
        stars=((5, 6, 6.0, 'h'), (55, 59, 5.4, ''), (47, 3, 5.2, ''), (12, 58, 6.8, 'v'), (62, 30, 5.0, '')),
        titan=(55.0, 13.0, 1.9),
        mimas=(3.08, 1.62, 2.24, 0.12),   # orbit radius, angle where it leaves the globe's edge, angle where it is off the panel, the share of the loop it is hidden
        dione=(4.1, 1.17),                 # orbit radius, angle (it drifts a little and back)
        seed=5,
    ),
    False: dict(
        saturn=(32.0, 48.5, 15.6),
        psi=math.radians(-14.0),
        space=[(0, 1.6), (30, 2.3), (63, 2.9)],
        stars=((3, 5, 5.6, 'h'), (60, 12, 6.4, 'v'), (5, 22, 5.0, '')),
        titan=(58.5, 37.5, 1.9),
        mimas=(3.08, 1.62, 2.36, 0.12),
        dione=(4.2, -2.0),
        seed=5,
    ),
}


def mimas_angle(P, p):
    """Mimas's place on its orbit at pose p: hidden behind the globe for a share of the loop, it comes out at the globe's left edge and slides out to the panel's edge; the jump back is made while it is off the panel and behind the globe."""
    a, t0, t1, hid = P['mimas']
    u = (p / BEATS + MIMAS_LEAD) % 1.0
    if u < hid:
        return t0 - 0.12 + 0.12 * u / hid
    return t0 + (t1 - t0) * (u - hid) / (1 - hid)


MIMAS_LEAD = 0.45                    # at the loop's start Mimas is already out, partway along

_STILL = {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    im = render(P, p)
    for x, y, s, side in P['stars']:
        if im[y, x].max() > 60:       # a star only on open space, never over the rings
            continue
        im[y, x] = colours('ss_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('ss_star', np.array(s - 2.5))
    # Dione: a pale dot on the far side, drifting a little along its path and back
    a, t = P['dione']
    td = t + 0.035 * math.sin(TURN * p)
    x, y, _ = to_screen(P, orbit(a, td))
    show, lit = moon_at(P, orbit(a, td))
    put_dot(im, x, y, colours('ss_star', np.array(6.6)), show * lit)
    # Mimas: out from behind the globe and away
    a = P['mimas'][0]
    M = orbit(a, mimas_angle(P, p))
    x, y, _ = to_screen(P, M)
    show, lit = moon_at(P, M)
    if show:
        put_dot(im, x, y, colours('ss_star', np.array(7.4)), lit)
    # Titan: drifting a little along its path and back
    tx, ty, tr = P['titan']
    drift = 0.6 * math.sin(TURN * p)
    right, _ = screen_basis(P['psi'])
    titan(im, tx + drift * right[0], ty - drift * float(right @ EU), tr, 0.5)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'saturn')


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
                                 skies={'space': space}, background={'gradient': [space[0][1], '#3A2618']})
    moments()
    pk.finish(problems, code)
