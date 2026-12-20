"""Two Tails: a comet's icy dark nucleus venting bright jets, a straight blue tail of gas pointing away from the Sun and a broad curved cream tail of dust. A spare of The Solar System series.

The picture: a near view of a comet's head with the roots of both its tails. The Sun is off the panel to the left, so everything streams to the right. On the left floats the nucleus, a dark, irregular body of two lobes joined by a narrow neck, the small lobe riding up and to the right of the big one; its sunlit left side is a dusty grey with a pale rim, its night side nearly black against the glow behind it. From the sunlit side two bright jets of gas and dust burst toward the Sun, rooted apart on the lit limb, a long one up and a short one low, each a soft fan that widens away from the other and bends back a little as sunlight pushes it. Round the head lies the coma, a soft glowing cloud, brighter on the sunward side. Out of it run the two tails, unlike in every way: the ion tail is a narrow, straight band of blue glow, fine streamers of unlike brightness inside it, widening a little and fading as it points straight away from the Sun; the dust tail is a broad cream fan that curves away below it, brightest just behind the coma and fading as it widens, soft along both edges, with faint streaks along its length. Deep blue-black space between and around, a few stars.

The story, one a loop: quiet first; then the biggest jet puffs up, brightens and fades, and the clump of dust it threw drifts out into the dust tail; a soft bend with a brighter knot forms in the ion tail near the head and drifts slowly out along it to the panel's edge, as the solar wind shakes it; all loop long the dust tail's faint streaks drift outward; quiet again, and the loop closes on frame 0.

Facts, and where they are bent: a comet's nucleus is one of the darkest things in the Solar System, reflecting only a few per cent of the light that falls on it (about 4%); it is irregular and often two-lobed (as 67P, which Rosetta visited). Gas and dust burst from its sunlit side in jets; the coma is the glowing cloud of gas and dust round it. The ion tail glows blue (carbon monoxide ions), is straight and narrow and points directly away from the Sun, and it kinks and ripples in the solar wind; the dust tail is broad, whitish yellow, and curves behind along the comet's orbit. Bent: the nucleus is a few kilometres across and the coma hundreds of thousands, and the tails millions of kilometres long; here the nucleus is drawn hugely larger than the coma round it so that its shape and jets show, and the tails start close by. The dark nucleus is lit brighter than its true 4% so it reads against the glow. The jets puff and the tail ripples far faster than in life.

Uses the series' ss_ ramps, TEXT_LIGHT, SAFE, SAFE_LIGHT and helpers from the opener (sun_prominence.py), and adds ss_comet_nucleus, ss_comet_ion, ss_comet_dust and ss_comet_coma.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'comet-tails'
FRAMES, SPEED = 48, 200
META = {"title": "Two Tails", "category": "nature",
        "description": "A comet's dark two-lobed nucleus vents bright jets toward the Sun, a straight blue tail of gas ripples away from it and a broad cream tail of dust curves behind. #comet #space #pixelart"}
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
# The comet's own.
pk.register_ramps({
    # the nucleus, a very dark dusty crust: night black (0-1), charcoal (2-3), umber grey (4-5), dusty grey (6-7), pale lit grey (8-10)
    'ss_comet_nucleus': pk.make_ramp(['#05060A', '#16161C', '#302D2E', '#5A5450', '#968E84', '#D2CABC']),
    # the ion tail's blue glow: ink (0-1), deep blue (2-4), blue (5-6), pale blue (7-8), ice white (9-10)
    'ss_comet_ion': pk.make_ramp(['#060A1E', '#0E1E5A', '#1E46A8', '#4C86E8', '#9CC4FF', '#E4F0FF']),
    # the dust tail lit by the Sun: ink (0-1), dusky taupe (2-3), tan (4-5), cream (6-8), warm white (9-10)
    'ss_comet_dust': pk.make_ramp(['#08091A', '#2A2634', '#5E5450', '#A69478', '#E2D2A8', '#FFF4DA']),
    # the coma and the jets: space (0-1), dusky blue (2-4), pale blue grey (5-6), cream (7-8), white (9-10)
    'ss_comet_coma': pk.make_ramp(['#070A1A', '#1C2644', '#4A5A7C', '#9CA6B4', '#E8E4D4', '#FFFDF4']),
})
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None,
        'ss_comet_nucleus': 7.9, 'ss_comet_ion': 6.2, 'ss_comet_dust': 5.7, 'ss_comet_coma': 5.4}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9,
              'ss_comet_nucleus': 5.9, 'ss_comet_ion': 4.2, 'ss_comet_dust': 3.9, 'ss_comet_coma': 3.7}


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS
YY, XX = np.mgrid[0:N, 0:N].astype(float)
PX, PY = XX + 0.5, YY + 0.5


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


# ---- the comet's parts

def nearest(pts, s):
    """For every pixel: the nearest point of a sampled path (pts n x 2, s its length along it): (s there, signed distance, positive to the path's left as it runs)."""
    pix = np.stack([PX.ravel(), PY.ravel()], axis=1)
    d2 = ((pix[:, None, :] - pts[None, :, :]) ** 2).sum(-1)
    j = np.argmin(d2, axis=1)
    tang = np.gradient(pts, axis=0)
    tang /= np.hypot(tang[:, 0], tang[:, 1])[:, None]
    rel = pix - pts[j]
    cross = rel[:, 1] * tang[j, 0] - rel[:, 0] * tang[j, 1]   # >0 below the path when it runs right (rows grow downward)
    side = np.where(cross < 0, -1.0, 1.0) * np.hypot(rel[:, 0], rel[:, 1])   # past either end, the full distance
    return s[j].reshape(N, N), side.reshape(N, N)


def lobes(P):
    """The nucleus: two ellipsoids joined by a narrow neck. Returns (cover 0..1, light step) for every pixel. The light falls from the left, a little from above and toward us; the step is the nucleus ramp's."""
    cx, cy, sc = P['head']
    best_z = np.full((N, N), -9.0)
    lam = np.zeros((N, N))
    inside = np.full((N, N), -9.0)
    sun = np.array([-0.9, -0.2, 0.3])
    sun /= np.linalg.norm(sun)
    for (ox, oy, rx, ry, rz, tilt) in P['lobes']:
        x0, y0 = cx + ox * sc, cy + oy * sc
        ct, st = math.cos(tilt), math.sin(tilt)
        u = ((PX - x0) * ct + (PY - y0) * st) / (rx * sc)
        v = (-(PX - x0) * st + (PY - y0) * ct) / (ry * sc)
        # a lumpy outline: the radius wanders with the angle round the lobe
        ang = np.arctan2(v, u)
        rough = 1 + 0.08 * np.sin(3 * ang + ox) + 0.06 * np.sin(5 * ang + 2 * oy) + 0.04 * np.sin(7 * ang + 1.3 * rx)
        q = (u * u + v * v) / rough ** 2
        z = np.sqrt(np.clip(1 - q, 0, 1))
        # the surface normal of the ellipsoid, back in panel axes
        nu, nv, nz = u / rx, v / ry, z / rz
        nx, ny = nu * ct - nv * st, nu * st + nv * ct
        nn = np.sqrt(nx * nx + ny * ny + nz * nz) + 1e-9
        l = np.clip((nx * sun[0] + ny * sun[1] + nz * sun[2]) / nn, 0, 1)
        zz = z * rz + oy * 0.0
        front = (q < 1) & (zz > best_z)
        lam = np.where(front, l, lam)
        best_z = np.where(front, zz, best_z)
        inside = np.maximum(inside, 1 - q)
    cover = ease(inside * (P['lobes'][0][2] * sc) / 1.2 + 0.5)
    # the neck: a narrow waist in shadow between the lobes
    nx0, ny0, nr = P['neck']
    neck = np.exp(-((PX - cx - nx0 * sc) ** 2 + (PY - cy - ny0 * sc) ** 2) / (nr * sc) ** 2)
    crust = vn(PX * 1.3, PY * 1.3, 2.4, 41) - 0.5
    step = 0.6 + 9.4 * lam ** 1.2 - 1.0 * neck + 1.4 * crust * (lam > 0.05)
    # the lit limb: a pale rim where the surface turns away on the Sun's side
    rim = (inside < 0.25) & (lam > 0.3)
    step = np.where(rim, step + 1.6, step)
    return cover, np.clip(step, 0.4, 9.4)


def limb(P, theta):
    """A point on the big lobe's outline, at the angle theta round its centre (in the lobe's own axes), in panel pixels."""
    cx, cy, sc = P['head']
    ox, oy, rx, ry, _, tilt = P['lobes'][0]
    u, v = 0.92 * rx * math.cos(theta), 0.92 * ry * math.sin(theta)
    return (cx + (ox + u * math.cos(tilt) - v * math.sin(tilt)) * sc,
            cy + (oy + u * math.sin(tilt) + v * math.cos(tilt)) * sc)


def jet(P, j, strength, p):
    """One jet as light 0..1: a soft fan rooted on the sunlit limb, widening out toward the Sun, then bent back a little toward the tails by sunlight. j: (place on the limb as an angle, heading, length, spread, bend, seed)."""
    theta, head, length, spread, bend, seed = j
    x0, y0 = limb(P, theta)
    L = length * (0.8 + 0.35 * strength)
    t = np.linspace(0, 1, 120)
    d = t * L
    pts = np.stack([x0 + d * math.cos(head) + bend * d * d / L,
                    y0 + d * math.sin(head)], axis=1)
    s, side = nearest(pts, t)
    w = 0.9 + spread * s * L
    clumps = 0.75 + 0.35 * vn(s * 9 - 0.5 * p / BEATS * 9, 0 * s + seed, 1.6, seed)
    fall = (1 - s) ** 0.9 * ease(s / 0.08 + 0.3)
    end = ease((1 - s) / 0.15)
    return strength * clumps * fall * end * np.exp(-(side / w) ** 2)


def ion_tail(P, p):
    """The ion tail: a narrow glowing band pointing straight away from the Sun, widening a little and fading with distance, with fine streamers of unlike brightness inside it, nearly parallel. A gentle bend with a brighter knot drifts outward along it; a slower ripple runs the whole length. Returns light 0..1."""
    cx, cy, sc = P['head']
    x0, y0 = cx + P['ion'][0] * sc, cy + P['ion'][1] * sc
    ang = P['ion'][2]
    ca, sa = math.cos(ang), math.sin(ang)
    along = (PX - x0) * ca + (PY - y0) * sa
    across = -(PX - x0) * sa + (PY - y0) * ca
    a = np.clip(along, 0, None)
    # the kink: one soft bend that drifts outward on the solar wind, the gas a little brighter in it
    u = kink_at(p)
    front = P['kink_from'] + u * P['kink_run']
    pack = np.exp(-((a - front) / P['kink_len']) ** 2) * math.sin(math.pi * u)
    bend = P['kink_amp'] * pack
    ripple = 0.3 * np.sin(2 * math.pi * (a / 30.0 - p / BEATS)) * ease(a / 18.0)
    off = (bend + ripple) * ease(a / 8.0)
    w = P['ion_w'][0] + P['ion_w'][1] * a / 50.0
    fade = ease(a / 3.0) * (0.3 + 0.7 * np.exp(-a / 40.0)) * (1 + 0.3 * pack)
    x = across - off
    band = 0.32 * np.exp(-(x / w) ** 2)
    # streamers inside the band: (place across in band widths, brightness, how far they spread apart with distance)
    rays = 0.0
    for k, (at, bright, apart) in enumerate(P['rays']):
        c = at * w + apart * a
        ray = bright * np.exp(-((x - c) / (0.55 + 0.006 * a)) ** 2)
        rays = rays + ray * (0.8 + 0.3 * vn(a, 0 * a + 5.0 * k, 7.0, 23 + k))
    return np.clip(fade * (band + rays), 0, 1.0), along


def kink_at(p):
    """How far out the kink has run, 0..1, over the loop: quiet, out over poses 6-28, gone."""
    return float(np.interp(p, [0, 6, 28, 32], [0, 0, 1, 1]))


def dust_tail(P, p):
    """The dust tail: a broad cream fan curving away below the ion tail, brightest just behind the coma and fading as it widens outward, soft along both edges and darker toward the ion tail, with faint streaks that drift outward. Returns (light 0..1, s along it, the place across it in widths)."""
    cx, cy, sc = P['head']
    x0, y0 = cx + P['dust'][0] * sc, cy + P['dust'][1] * sc
    h0, turn, L = P['dust'][2], P['dust'][3], P['dust'][4]
    t = np.linspace(0, 1, 220)
    head = h0 + turn * t ** 1.3
    step = L / (len(t) - 1)
    xs = x0 + np.concatenate([[0], np.cumsum(np.cos(head[:-1]) * step)])
    ys = y0 + np.concatenate([[0], np.cumsum(np.sin(head[:-1]) * step)])
    s, side = nearest(np.stack([xs, ys], axis=1), t * L)
    w = P['dust_w'][0] + P['dust_w'][1] * s
    # soft along both edges, falling off sooner toward the ion tail
    up = np.clip(-side, 0, None) / (0.55 * w)
    down = np.clip(side, 0, None) / (0.75 * w)
    prof = np.exp(-(up ** 2)) * np.exp(-(down ** 1.8)) * (1 - 0.25 * ease(np.abs(side) / w))
    # faint streaks along the tail, fanning a little from the head, and a slow swell drifting outward: whole periods a loop so the loop closes
    streak = 0.06 * np.sin(2 * math.pi * 1.4 * side / w + 0.8) + 0.04 * np.sin(2 * math.pi * 2.6 * side / w + 2.1)
    drift = 0.05 * np.sin(2 * math.pi * (s / 32.0 - p / BEATS))
    stri = 0.92 + streak * ease(s / 10.0) + drift
    fade = ease(s / 7.0) * (0.25 + 0.75 * np.exp(-np.clip(s - 8.0, 0, None) / 24.0))   # brightest just behind the coma
    return np.clip(prof * fade * stri, 0, 1), s, side / w


def story(p):
    """The main jet's puff, 0..1: quiet, up over poses 4-11, fading by 22, quiet."""
    return float(np.interp(p, [0, 4, 11, 22, 32], [0, 0, 1, 0, 0]))


# ---- the plan of each version

PLAN = {
    True: dict(
        head=(17.0, 35.0, 1.15),
        # lobes: (centre x, y from the head, radius x, y, depth, tilt in radians)
        lobes=((0.0, 1.0, 6.4, 4.1, 3.8, 0.30), (5.5, -2.1, 4.3, 3.2, 3.0, 0.05)),
        neck=(3.6, -0.6, 1.4),
        coma=(1.5, -0.5, 17.5),
        # jets: (place on the big lobe's limb as an angle, heading, length, spread, bend, seed), rooted apart and fanning away from each other; the first one puffs
        jets=((-2.15, math.radians(-138), 12.0, 0.36, 0.16, 1.0),
              (2.62, math.radians(166), 9.0, 0.42, 0.22, 2.0)),
        jet_base=(0.70, 0.85),
        ion=(6.0, -1.5, math.radians(-12.0)),
        ion_w=(1.3, 1.1),
        rays=((-0.45, 0.5, -0.022), (0.1, 0.85, 0.0), (0.6, 0.35, 0.026)),
        kink_from=8.0, kink_run=52.0, kink_len=9.0, kink_amp=1.0,
        dust=(5.0, 1.5, math.radians(9.0), math.radians(56.0), 72.0),
        dust_w=(3.6, 0.54),
        space=[(0, 1.4), (30, 2.0), (63, 2.6)],
        stars=((4, 4, 6.5, 'h'), (40, 8, 5.6, ''), (58, 15, 7.4, 'v'), (27, 18, 5.2, ''), (5, 57, 6.0, 'h'), (20, 61, 5.0, ''), (2, 22, 5.4, '')),
    ),
    False: dict(
        head=(13.0, 45.0, 0.85),
        lobes=((0.0, 1.0, 6.4, 4.1, 3.8, 0.30), (5.5, -2.1, 4.3, 3.2, 3.0, 0.05)),
        neck=(3.6, -0.6, 1.4),
        coma=(1.5, -0.5, 15.0),
        jets=((-2.15, math.radians(-140), 9.5, 0.34, 0.16, 1.0),
              (2.62, math.radians(166), 7.0, 0.40, 0.22, 2.0)),
        jet_base=(0.70, 0.85),
        ion=(6.0, -1.5, math.radians(-11.0)),
        ion_w=(1.1, 0.95),
        rays=((-0.45, 0.5, -0.018), (0.1, 0.85, 0.0), (0.6, 0.35, 0.022)),
        kink_from=7.0, kink_run=48.0, kink_len=8.0, kink_amp=0.85,
        dust=(5.0, 1.5, math.radians(8.0), math.radians(50.0), 66.0),
        dust_w=(3.8, 0.66),
        space=[(0, 1.3), (30, 1.8), (63, 2.3)],
        stars=((3, 5, 6.0, 'h'), (60, 9, 7.0, 'v'), (6, 24, 5.0, ''), (58, 22, 5.4, ''), (36, 61, 5.0, ''), (3, 61, 5.6, 'h')),
    ),
}

_STILL = {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    cx, cy, sc = P['head']
    sp = np.interp(YY, [q[0] for q in P['space']], [q[1] for q in P['space']])
    im = colours('ss_space', quant(sp))
    # the dust tail, under everything else; the clump the puff threw drifts out along it
    dust, ds, side_d = dust_tail(P, p)
    u = float(np.interp(p, [0, 9, 31, 32], [0, 0, 1, 1]))
    clump = 0.5 * math.sin(math.pi * u) * np.exp(-((ds - (4.0 + 34.0 * u)) / (4.0 + 5.0 * u)) ** 2) * dust * ease(side_d / 0.3 + 1.0)
    dl = np.clip(dust + clump, 0, 1)
    over(im, colours('ss_comet_dust', quant(2.6 + 7.2 * dl ** 0.8, 8)), quant(np.clip(1.6 * dl, 0, 0.95), 16))
    # the ion tail over it
    ion, along = ion_tail(P, p)
    glow = blur(ion, 2.8)                 # a faint outer glow round the band
    over(im, colours('ss_comet_ion', quant(2.5 + 2.4 * glow, 4)), quant(np.clip(1.8 * glow, 0, 0.5), 8))
    over(im, colours('ss_comet_ion', quant(3.0 + 5.0 * ion ** 0.85, 4)), quant(np.clip(1.4 * ion, 0, 0.9), 8))
    # stars, a pixel each, some with a dimmer neighbour on one axis only, only on open space
    for x, y, s, side in P['stars']:
        if dl[y, x] > 0.04 or ion[y, x] > 0.04:
            continue
        im[y, x] = colours('ss_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('ss_star', np.array(s - 2.5))
    # the coma: a soft cloud round the head, brighter toward the Sun
    ox, oy, rc = P['coma']
    dx, dy = PX - cx - ox * sc, PY - cy - oy * sc
    r = np.hypot(np.where(dx > 0, dx / 1.7, dx), dy)
    sunward = 1 + 0.3 * np.clip(-dx / (np.hypot(dx, dy) + 1e-6), -1, 1)
    coma = np.exp(-(r / (rc * sc * 0.8)) ** 1.4) * sunward * (1.0 + 0.08 * story(p))
    over(im, colours('ss_comet_coma', quant(2.5 + 4.4 * np.clip(coma, 0, 1), 8)), quant(np.clip(1.25 * coma, 0, 0.9), 16))
    # the jets: soft bright fans from two places on the sunlit limb, the first one puffing
    light = np.zeros((N, N))
    puff = story(p)
    for i, j in enumerate(P['jets']):
        base = P['jet_base'][i]
        strength = base + (0.55 * puff if i == 0 else 0.06 * math.sin(TURN * p + 1.7 * i))
        light = 1 - (1 - light) * (1 - np.clip(jet(P, j, strength, p), 0, 0.97))
    halo = blur(light, 1.8)
    over(im, colours('ss_comet_coma', quant(3.0 + 3.0 * halo, 4)), quant(np.clip(0.9 * halo, 0, 0.6), 8))
    over(im, colours('ss_comet_coma', quant(4.5 + 4.5 * light, 4)), quant(np.clip(1.2 * light, 0, 0.9), 8))
    # the nucleus, solid in front
    cover, step = lobes(P)
    over(im, colours('ss_comet_nucleus', quant(step, 2)), quant(cover, 4))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'comet')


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
    # the subject at 8x: the head with its jets and the tails' roots
    fr = pk._frames(SLUG, 'art')
    crop = Image.fromarray(fr[0][18:54, 0:36].astype('uint8')).resize((36 * 8, 36 * 8), Image.NEAREST)
    crop.save(os.path.join(folder, 'zoom-subject.png'))
    pk.panel_view(SLUG, frames=(0, 21), name='panel.png')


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
                                 skies={'space': space}, background={'gradient': [space[0][1], '#2A2634']})
    moments()
    pk.finish(problems, code)
