"""Mars: a small white Sun sets in a blue glow over rust-red dunes and a crater rim, dust devils far off, our own small rover's wheel tracks. Third of The Solar System series.

The picture: we stand on the floor of a dune field at dusk, looking back along the tracks our own small rover has left, toward the setting Sun. The sky is a dusky tan-pink, butterscotch low down and dark plum-brown overhead; round the small white Sun lies the Martian sunset's blue glow, pale blue-white close to the disc and fading through grey-blue into the tan. Across the horizon runs the far wall of a crater: a low, worn rim, dark against the glow. A big dune rises on the left, its sunward flank lit rust along its crest and its face toward us in dark basaltic shade; a lower dune lies on the right, and between them runs the dune field's floor. Two wheel tracks come in from the bottom of the panel, ribbed by the wheels' treads, curve away up the floor, drop out of sight behind a low swell of sand and show again beyond it before they pass behind the big dune. Far off, beyond the right-hand dune, two dust devils stand on the plain under the rim: thin, pale, tilted columns.

The story, one a loop: the Sun slides slowly down its slanting path through the blue glow and sinks behind the crater rim; while it is down the glow dims a little; it comes back into view from behind the big dune's flank, as a low Sun on a slanting path does, and the glow brightens again. A dust devil rises off the plain, drifts slowly to the right and dies away, and a fainter, farther one does the same half a loop later.

Facts, and where they are bent: the blue glow is real: the fine dust in Mars's air scatters blue light forward, close round the Sun, while the rest of the sky stays butterscotch or dusky tan-pink (the rover Curiosity filmed it in Gale Crater in 2015). Mars is about 1.52 times as far from the Sun as Earth, so the Sun looks about two-thirds as wide; that is under a pixel at this view, and it is drawn about three pixels wide. The Sun sets here on a path slanting 25 to 30 degrees from the horizon, as it does at a high latitude; nearer the equator it sets more steeply. Martian dunes are dark basaltic sand, rust-brown where the dust lies on them; crater rims are low and worn. Dust devils are common, thin, pale and bent downwind. The rover that made the tracks is our own: it stays behind us, off the panel.

Shared with the series (copied from sun_prominence.py on solar-a): TEXT_LIGHT and TEXT, the ss_ ramps, beat, ease, vn, colours, quant, over, blur. Mars's own ramps: ss_mars_sky, ss_mars_glow, ss_mars_rim, ss_mars_sand, ss_mars_dust.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mars-blue-sunset'
FRAMES, SPEED = 48, 200
META = {"title": "Mars", "category": "nature",
        "description": "Dusk on Mars: a small white Sun sinks in a blue glow behind a crater rim, over dark rust dunes, far dust devils and our own rover's wheel tracks. #mars #space #pixelart"}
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
# Mars at dusk
pk.register_ramps({
    # the dusk sky: dark plum brown overhead (0-2), dusky mauve (3-4), tan pink (5-6), butterscotch (7-8), pale tan at the horizon (9-10)
    'ss_mars_sky': pk.make_ramp(['#1C121E', '#382230', '#5C3A40', '#8A5E54', '#B48868', '#D6AE86']),
    # the blue glow round the setting Sun, laid over the sky: grey mauve (0-1), slate blue (2-4), blue (5-6), pale blue (7-8), blue white (9-10)
    'ss_mars_glow': pk.make_ramp(['#6A5862', '#66728E', '#7896C4', '#AEC8EC', '#EEF4FC']),
    # the far crater rim against the glow: ink (0-1), dusky plum (2-4), mauve brown (5-7), hazy tan (8-10)
    'ss_mars_rim': pk.make_ramp(['#140E18', '#2A1C28', '#46303A', '#664646', '#8E6A60']),
    # dune sand: basalt black (0-1), dark basaltic grey (2-3), umber (4-5), rust brown (6-7), rust (8), lit rust orange (9-10)
    'ss_mars_sand': pk.make_ramp(['#120E14', '#2A2128', '#462F2C', '#6C3C2A', '#9A5430', '#C87C48']),
    # dust in a dust devil: dusky rose (0-2), dun (3-5), pale tan (6-8), cream (9-10)
    'ss_mars_dust': pk.make_ramp(['#4E3A3C', '#7E5E56', '#AA8A74', '#D2B696', '#EEDCC0']),
})
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None,
        'ss_mars_sky': 7.8, 'ss_mars_glow': 4.4, 'ss_mars_rim': None, 'ss_mars_sand': 9.9, 'ss_mars_dust': 4.8}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9,
              'ss_mars_sky': 4.9, 'ss_mars_glow': None, 'ss_mars_rim': 7.9, 'ss_mars_sand': 6.7, 'ss_mars_dust': 1.4}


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


# ---- shapes

SS = 4          # supersampling for outlines


def smooth_line(pts, per=8):
    """A Catmull-Rom curve through the points, as a dense list."""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = (np.array(q, float) for q in p[i - 1:i + 3])
        for t in np.linspace(0, 1, per, endpoint=False):
            out.append(tuple(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                                    + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)))
    out.append(tuple(map(float, pts[-1])))
    return out


def cover(outline):
    """How much of each pixel a closed outline (panel coordinates) covers, 0..1."""
    im = Image.new('L', (N * SS, N * SS), 0)
    ImageDraw.Draw(im).polygon([(x * SS, y * SS) for x, y in outline], fill=255)
    a = np.asarray(im, float).reshape(N, SS, N, SS).mean(axis=(1, 3))
    return a / 255.0


def edge_rows(line):
    """The row of a smooth curve at each column's centre (the curve runs left to right)."""
    xs, ys = zip(*line)
    order = np.argsort(xs, kind='stable')
    return np.interp(np.arange(N) + 0.5, np.array(xs)[order], np.array(ys)[order])


def dune(top, foot, base, flank, seed, glow_x, near):
    """A dune drawn in screen space: `top` its skyline from left to right, `foot` the line where it meets the floor (back toward the start). Its face toward us lies in basaltic shade, darker toward its foot; the flank that faces the Sun is lit rust in a band under the skyline, `flank` pixels deep at most; the very crest catches a thin bright rim, strongest toward the Sun. Returns (cover, steps)."""
    sky_line = smooth_line(top)
    c = cover(sky_line + smooth_line(foot))
    crest = edge_rows(sky_line)
    d = YY + 0.5 - crest[None, :]                     # rows under the skyline
    slope = np.gradient(crest)[None, :]                # >0 where the skyline falls to the right, toward the Sun's side
    lit = ease(np.clip(slope, 0, 1.4) / 1.0) if near else ease(-np.clip(slope, -1.0, 0) / 0.25 + 0.3)
    band = np.exp(-np.clip(d, 0, None) / flank) * lit
    sun_side = np.exp(-((XX + 0.5 - glow_x) / 26.0) ** 2)
    rim = np.exp(-np.clip(d - 0.3, 0, None) / 0.6) * (0.25 + 1.0 * sun_side) * (0.7 + 0.6 * vn(XX, 0 * XX, 5.0, seed + 1))
    shade = base - 0.03 * np.clip(d, 0, 30) + 0.4 * (vn(XX, YY * 1.6, 9.0, seed) - 0.5)
    steps = shade + 4.0 * band + 1.5 * rim
    return c, steps


# ---- the floor of the dune field, with the tracks, traced as ground in perspective

def floor(P):
    """The floor between the dunes as seen from the camera: flat ground with one low swell of sand across it and the two wheel tracks running away along a curve. Traced column by column at 4x. Returns (steps, haze 0..1, covered 0..1) per pixel."""
    Hz, F, hc, cx = P['horizon'], P['focal'], P['eye'], P['centre']
    W = N * SS
    cols = (np.arange(W) + 0.5) / SS
    lat = (cols - cx) / F                              # sideways metres per metre ahead
    step_img = np.zeros((W, W))
    haze_img = np.zeros((W, W))
    got = np.zeros((W, W), bool)
    lowest = np.full(W, float(W))                      # the highest row drawn so far in each column (rows grow down)
    zs = np.concatenate([np.arange(1.0, 12.0, 0.004), np.arange(12.0, 80.0, 0.03)])
    sw_z, sw_h, sw_tilt = P['swell']
    g0, g1, gauge, half_w = P['track']
    for z in zs:
        X = lat * z
        zc = sw_z + sw_tilt * X
        dz = z - zc
        hump = np.exp(-((X - P['swell_x']) / 2.4) ** 2)
        h = sw_h * hump * np.where(dz < 0, np.exp(-(dz / 1.1) ** 2), np.exp(-(dz / 0.55) ** 2))
        # the slope along the view: rising (facing us, away from the Sun) is shaded, falling (facing the Sun) is lit
        dh = sw_h * hump * np.where(dz < 0, -2 * dz / 1.1 ** 2 * np.exp(-(dz / 1.1) ** 2), -2 * dz / 0.55 ** 2 * np.exp(-(dz / 0.55) ** 2))
        row = (Hz + F * (hc - h) / z) * SS
        top = np.maximum(row, 0)
        fill = top < lowest
        if not fill.any():
            continue
        sheen = np.exp(-((cols - P['glow']['at'][0]) / 16.0) ** 2) * np.clip(z / 12.0, 0, 1)
        s = 4.3 - 1.4 * np.clip(dh, 0, 1.0) + 3.0 * np.clip(-dh, 0, 0.8) + 1.5 * (h / sw_h) ** 6 + 0.6 * (vn(X * 3.0, z * 2.0, 1.0, 5) - 0.5) + 1.0 * sheen
        # the tracks: two grooves either side of a curving centre line, ribbed by the treads, with low berms beside them
        mid = g0 + g1[0] * z + g1[1] * z * z
        for side in (-0.5, 0.5):
            u = np.abs(X - (mid + side * gauge))
            groove = u < half_w
            berm = (u >= half_w) & (u < half_w * 1.8)
            rib = ease((np.cos(2 * math.pi * z / 0.34) - 0.2) / 0.5)
            near = ease((14.0 - z) / 6.0)
            s = np.where(groove, s - (2.1 - 1.5 * rib * near) * (0.5 + 0.5 * near), s)
            s = np.where(berm, s + 1.3 * (0.4 + 0.6 * near), s)
        haze = np.clip((z - 6.0) / 40.0, 0, 1) ** 0.7
        for c in np.nonzero(fill)[0]:
            a, b = int(math.ceil(top[c] - 0.5)), int(lowest[c])
            a = max(a, 0)
            if a < b:
                step_img[a:b, c] = s[c]
                haze_img[a:b, c] = haze
                got[a:b, c] = True
        lowest = np.where(fill, np.minimum(lowest, np.ceil(top - 0.5)), lowest)
    shrink = lambda m: m.reshape(N, SS, N, SS).mean(axis=(1, 3))  # noqa: E731
    cov = shrink(got.astype(float))
    return shrink(step_img) / np.maximum(cov, 1e-6), shrink(haze_img) / np.maximum(cov, 1e-6), cov


# ---- the plan of each version

PLAN = {
    True: dict(
        sky=[(0, 1.9), (10, 3.0), (20, 4.7), (28, 6.5), (34, 8.0), (38, 8.5)],
        stars=((5, 4, 5.4, 'h'), (52, 2, 6.0, ''), (31, 9, 4.6, '')),
        rim=[(-2, 34.6), (6, 34.0), (14, 34.8), (22, 35.4), (30, 35.0), (36, 34.4), (42, 33.9), (48, 34.1), (55, 34.5), (66, 34.2)],
        horizon=37.4, focal=60.0, eye=1.2, centre=32.0,
        swell=(4.6, 0.30, -0.3), swell_x=0.6,
        track=(0.411, (0.1576, -0.02832), 0.8, 0.075),
        # the Sun: (x, y) where it slides out from behind the big dune, the slope of its path, its speed in px a pose, the pose it is there, and the strength of the ring round its core
        sun=dict(start=(9.0, 22.6), slope=0.58, speed=0.72, at=18, r=0.5),
        glow=dict(at=(22.0, 34.5), rx=15.0, ry=10.0, halo=3.4),
        left=dict(top=[(-2, 17.5), (2, 16.6), (5, 17.4), (8, 19.6), (11, 23.0), (14, 27.4), (17, 31.6), (20, 34.6), (23, 36.4), (26, 38.6), (28.5, 42.0), (30.5, 46.4)],
                  foot=[(31, 46.6), (29, 51.0), (25, 57.0), (20, 65.0), (-2, 65.0)], base=4.0, flank=7.5),
        right=dict(top=[(30, 46.2), (35, 43.8), (40, 41.9), (46, 40.7), (52, 40.2), (58, 40.5), (66, 41.2)],
                   foot=[(66, 45.6), (56, 45.3), (46, 45.0), (38, 45.4), (30, 46.2)], base=3.7, flank=3.5),
        # dust devils: (base x at birth, base row, height, lean px a row, drift px over its life, strength, life offset)
        devils=((41.5, 39.6, 14.0, 0.36, 7.0, 1.0, 0.45), (54.5, 38.8, 10.0, 0.3, 5.0, 0.65, 0.95)),
    ),
    False: dict(
        sky=[(0, 1.6), (12, 2.4), (22, 3.6), (27, 4.4), (34, 7.0), (41, 8.4), (44, 8.6)],
        stars=((4, 6, 5.2, 'h'), (60, 3, 5.8, ''), (59, 21, 4.6, '')),
        rim=[(-2, 40.8), (6, 40.3), (14, 40.9), (22, 41.4), (30, 41.1), (36, 40.6), (42, 40.2), (48, 40.3), (55, 40.6), (66, 40.3)],
        horizon=43.0, focal=48.0, eye=1.2, centre=32.0,
        swell=(4.4, 0.26, -0.3), swell_x=0.6,
        track=(0.458, (0.2271, -0.03702), 0.8, 0.075),
        sun=dict(start=(9.5, 33.0), slope=0.45, speed=0.55, at=15, r=0.4),
        glow=dict(at=(19.0, 41.0), rx=12.0, ry=7.0, halo=2.9),
        left=dict(top=[(-2, 27.2), (2, 26.6), (5, 27.4), (8, 29.4), (11, 32.4), (14, 35.6), (17, 39.0), (20, 41.4), (23, 42.8), (26, 44.6), (28.5, 47.6), (30.5, 51.2)],
                  foot=[(31, 51.4), (29, 55.0), (25, 60.0), (21, 65.0), (-2, 65.0)], base=4.0, flank=6.5),
        right=dict(top=[(30, 51.3), (34, 49.2), (39, 47.6), (45, 46.5), (52, 46.1), (58, 46.4), (66, 47.0)],
                   foot=[(66, 50.5), (56, 50.3), (46, 50.0), (38, 50.4), (30, 51.3)], base=3.7, flank=3.0),
        devils=((41.5, 45.0, 12.0, 0.34, 6.0, 1.0, 0.45), (54.5, 44.4, 8.5, 0.28, 4.0, 0.65, 0.95)),
    ),
}


def sun_at(P, p):
    """The Sun's centre at pose p: it moves at one speed along its slanting path, out from behind the big dune and down behind the rim; while it is hidden it is carried back."""
    S = P['sun']
    t = (p - S['at']) % BEATS
    x = S['start'][0] + S['speed'] * t
    return x, S['start'][1] + S['slope'] * (x - S['start'][0])


def sun_up(P, p):
    """How much of the Sun is above the rim and clear of the dune, 0..1, smoothed: the glow follows it."""
    vis = 0.0
    for d in (-1.0, -0.5, 0.0, 0.5, 1.0):
        x, y = sun_at(P, (p + d) % BEATS)
        rim = np.interp(x, *zip(*P['rim']))
        dl = edge_rows(smooth_line(P['left']['top']))
        left = np.interp(x, np.arange(N) + 0.5, dl)
        vis += float(np.clip((rim - y) / 2.0, 0, 1) * np.clip((left - y) / 2.0, 0, 1))
    return vis / 5.0


_STATIC = {}


def static(art):
    """Everything that does not move: sky ramp steps, the rim, the floor, the dunes."""
    if art in _STATIC:
        return _STATIC[art]
    P = PLAN[art]
    sky = np.interp(YY + 0.5, [q[0] for q in P['sky']], [q[1] for q in P['sky']])
    rim_line = smooth_line(P['rim'])
    rim_c = cover(rim_line + [(66, 66), (-2, 66)])
    rim_top = edge_rows(rim_line)
    rd = YY + 0.5 - rim_top[None, :]
    gx, gy = P['glow']['at']
    # the rim is dark against the glow, a little lighter (hazier) toward its foot, with a faint lit lip near the Sun
    near_sun = np.exp(-((XX + 0.5 - gx) / 14.0) ** 2)
    rim_s = 3.2 + 0.25 * np.clip(rd, 0, 6) - 0.9 * near_sun + 2.4 * np.exp(-np.clip(rd, 0, None) / 0.6) * near_sun \
        + 0.5 * (vn(XX, YY * 2, 5.0, 3) - 0.5)
    fl_s, fl_h, fl_c = floor(P)
    L = P['left']
    R = P['right']
    left_c, left_s = dune(L['top'], L['foot'], L['base'], L['flank'], 7, gx, True)
    right_c, right_s = dune(R['top'], R['foot'], R['base'], R['flank'], 9, gx, False)
    _STATIC[art] = dict(sky=sky, rim_c=rim_c, rim_s=rim_s, fl_s=fl_s, fl_h=fl_h, fl_c=fl_c,
                        left_c=left_c, left_s=left_s, right_c=right_c, right_s=right_s)
    return _STATIC[art]


def devil(P, spec, p):
    """A dust devil far off: a thin pale column leaning downwind, widening and thinning as it rises, its dust drawn up in faint bands. It rises, drifts and dies away once a loop in its own time. Returns its alpha per pixel."""
    x0, yb, h, lean, drift, strong, off = spec
    u = (p / BEATS + off) % 1.0
    life = ease((u - 0.06) / 0.22) * ease((0.86 - u) / 0.22)
    if life <= 0:
        return np.zeros((N, N))
    xb = x0 + drift * u
    up = np.clip(yb - (YY + 0.5), 0, None)              # rows above the base
    grow = h * (0.55 + 0.45 * ease((u - 0.04) / 0.3))   # it rises as it is born
    xc = xb + lean * up + 0.5 * math.sin(2 * math.pi * u * 2) * (up / h) ** 2
    w = 0.6 + 0.14 * up
    across = np.exp(-((XX + 0.5 - xc) / w) ** 2)
    height = ease((grow - up) / (0.6 * grow)) * (YY + 0.5 <= yb + 0.6)
    bands = 0.8 + 0.2 * np.cos(2 * math.pi * (up / 3.0 - u * 3.0))
    dense = (1.0 - 0.55 * up / h) * bands / (1 + 0.12 * up)
    return np.clip(strong * life * across * height * dense * 0.85, 0, 0.8)


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    S = static(art)
    im = colours('ss_mars_sky', quant(S['sky']))
    # stars, a pixel each, high in the dark part of the sky
    for x, y, s, side in P['stars']:
        im[y, x] = colours('ss_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('ss_star', np.array(s - 2.5))
    # the blue glow: a broad soft dome over the place the Sun sets, and a tighter halo that goes with the Sun
    G = P['glow']
    gx, gy = G['at']
    up = sun_up(P, p)
    sx, sy = sun_at(P, p)
    broad = np.exp(-(((XX + 0.5 - gx) / G['rx']) ** 2 + ((YY + 0.5 - gy) / G['ry']) ** 2) ** 0.75)
    broad *= 1 + 0.2 * np.clip((XX + 0.5 - gx) / G['rx'], -1, 1)          # it spreads a little further along the sunward side of the rim
    near = np.exp(-(np.hypot(XX + 0.5 - sx, (YY + 0.5 - sy) * 1.15) / G['halo']) ** 1.3)
    change = 0.22 * (up - 1) * broad + 0.38 * (0.35 + 0.65 * up) * near
    if not art:            # beside the clock the face's sky stays as it is: the glow's change keeps below row 28 there
        change *= ease((YY + 0.5 - 28.0) / 3.5)
    g = 0.72 * broad ** 1.2 + 0.3 * broad ** 0.5 + change
    over(im, colours('ss_mars_glow', quant(0.6 + 7.8 * np.clip(g, 0, 1.0) ** 1.1, 6)), quant(np.clip(0.95 * g ** 0.8, 0, 0.9), 16))
    # the Sun: a small white disc on whole pixels, a 2 x 2 core in a softer ring (a disc drawn at sub-pixel places turns into a plus)
    cx0, cy0 = math.floor(sx - 0.5), math.floor(sy - 0.5)
    ox, oy = np.abs(XX - cx0 - 0.5), np.abs(YY - cy0 - 0.5)
    disc = np.where((ox < 1) & (oy < 1), 1.0, np.where((ox < 2) & (oy < 2), np.where((ox > 1) & (oy > 1), 0.15, P['sun']['r']), 0.0))
    over(im, colours('ss_mars_glow', np.array(9.8)), quant(disc, 4))
    # the crater rim, then the floor, the far dust devils, and the dunes in front
    rim = colours('ss_mars_rim', quant(S['rim_s']))
    over(im, rim, S['rim_c'])
    floor_c = colours('ss_mars_sand', quant(S['fl_s']))
    over(floor_c, colours('ss_mars_rim', quant(4.6 + 0 * S['fl_h'])), np.clip(S['fl_h'], 0, 0.85))
    over(im, floor_c, S['fl_c'])
    for spec in P['devils']:
        a = devil(P, spec, p)
        # pale against the dark rim, a dusky column against the brighter sky above it
        tone = np.where(S['rim_c'] > 0.5, 4.5 + 3.5 * np.clip(a / 0.5, 0, 1), 2.5)
        over(im, colours('ss_mars_dust', quant(tone, 2)), quant(a * np.where(S['rim_c'] > 0.5, 1.0, 0.8), 8))
    over(im, colours('ss_mars_sand', quant(S['right_s'])), S['right_c'])
    over(im, colours('ss_mars_sand', quant(S['left_s'])), S['left_c'])
    im = np.clip(im, 0, 255).round()
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        fr = np.stack([scene(art, k) for k in range(FRAMES)])
        if not art:                   # nothing changes beside the clock: there the face keeps its first frame
            calm = (XX >= 10) & (XX <= 54) & (YY <= 27)
            fr[:, calm] = fr[0][calm]
        _FILM[art] = fr
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dusk')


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
    sky = PLAN[False]['sky']
    ground = [(y, pk.shade('ss_mars_sky', float(np.interp(y + 0.5, [q[0] for q in sky], [q[1] for q in sky])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'dusk': ground}, background={'gradient': [ground[0][1], '#2A2128']})
    moments()
    pk.finish(problems, code)
