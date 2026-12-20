"""Venus: a cracked plain of flat dark rock under a thick orange sky, a broad volcano, thick yellow haze, no Sun visible, the far ground rippling in the heat. Second of The Solar System series.

The picture: we stand on Venus's surface. A plain of flat dark basalt runs to a close, hazy horizon, broken into flat polygon plates of unlike size and tone by straight dark cracks, some joints closed so slabs merge; each plate has a lit left edge and a shaded right one, and a few cells are darker fine soil. The near third is sharp; the far plates shrink and fade into the haze. Low broken ridges lie far off along the horizon, and the hot air just over the far plain shows bright pools of sky. Out on the plain stands a broad, low shield volcano, far wider than it is tall, with a crisp skyline: its left flank lit and its right in shade, a shaded caldera just inside the summit, and dark lobed lava flows of unlike length fanning out from the summit down the flanks and onto the plain. The sky is a thick, even overcast of deep orange, paler and yellower toward the horizon, with no Sun to be seen and faint level layers in the cloud deck: the light is dim and diffuse, a little stronger on the left. Thin bands of thick yellow haze, with clear upper edges, lie over the volcano's foot and the far plain.

The story, one a loop: the haze bands drift slowly, the lower one one way and the upper one the other; a line of fresh lava wanders down the middle of one dark flow on the left flank, dull red at rest, swelling to orange and fading again; while it glows the far ridges and the heat pools ripple more strongly, then calm. Quiet before and after, back at frame 0.

Facts, and where they are bent: Venus's lowlands are basalt lava plains, and tesserae are ridged, broken terrain; landers saw flat, platy dark rock with fine soil between the plates. The thick atmosphere passes mostly orange and yellow light, so the sky and the ground look orange and the light at the surface is dim; the Sun's disc cannot be seen through the clouds. Shield volcanoes such as Maat Mons are hundreds of kilometres wide and only a few kilometres high; this one is drawn much steeper than life so that it shows, and much nearer. A glow on a flow is a guess at recent activity (radar has seen a vent at Maat Mons change shape); molten rock would glow only faintly in daylight, so it is kept dim. The heat ripple is a picture of the heat, not something a camera there has recorded.

Ramps: the series' shared ss_ ramps and pairs, copied from sun_prominence.py, and this scene's own: ss_venus_sky (the orange overcast), ss_venus_haze (yellow haze), ss_venus_basalt (the dark rock and soil, warm in the orange light) and ss_venus_flow (a dim glow of molten rock). The clock uses TEXT, the dark pair, on the orange sky.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'venus-surface'
FRAMES, SPEED = 48, 200
META = {"title": "Venus", "category": "nature",
        "description": "On the surface of Venus: a plain of flat dark rock plates runs under a thick orange sky to a broad volcano, yellow haze drifts and the far ground ripples in the heat. #venus #space #pixelart"}
# the series' light pair, for dark space: a clock in warm white and a date in pale sky blue
TEXT_LIGHT = ('#FFF4E4', '#A6CCFF')
# the series' dark pair, for a bright field (a sunlit sky, a lit plain): a clock in ink navy and a date in deep wine
TEXT = ('#0A0C2E', '#4A0A26')

# The series' ramps (from sun_prominence.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'ss_space': pk.make_ramp(['#020308', '#070A1A', '#0E1430', '#1A2450', '#304078', '#5A6CA8']),
    'ss_star': pk.make_ramp(['#141A34', '#3A4670', '#8090BC', '#D4DCF0', '#FFFAEE']),
    'ss_rim': pk.make_ramp(['#0C1030', '#2E3C6C', '#7C8CB4', '#DCDAD4', '#FFF6E2']),
    'ss_photosphere': pk.make_ramp(['#5C1010', '#B83A16', '#F2801E', '#FFC24C', '#FFF0BC']),
    'ss_prominence': pk.make_ramp(['#22060E', '#5E0C18', '#AA2018', '#E8541E', '#FFA444', '#FFEEC0']),
    'ss_sun_spot': pk.make_ramp(['#120406', '#38100C', '#6A2412', '#A8461C', '#D87630']),
    'ss_sun_glow': pk.make_ramp(['#070A1A', '#1E1022', '#3E1620', '#6E2618', '#A8461C']),
})
# This scene's ramps.
pk.register_ramps({
    # Venus's overcast sky: deep rust (0-1), burnt orange (2-4), orange (5-6), amber (7-8), pale yellow haze (9-10). The art's sky runs 3.8 overhead to 7.2 at the horizon; behind the face's clock it stays at 4.8 or more
    'ss_venus_sky': pk.make_ramp(['#3C160E', '#86341A', '#C85E22', '#E8913A', '#F6BE5E', '#FFE29E']),
    # thick yellow haze laid over the sky and the far ground: ochre (0-2), mustard (3-5), yellow (6-8), pale cream (9-10)
    'ss_venus_haze': pk.make_ramp(['#6E4A1E', '#B08234', '#DEAE4C', '#F2CC6E', '#FCE6A6']),
    # basalt in orange light: near-black brown cracks (0-1), soil (1.5-2.5), plates (2.5-4.5), lit lips and the volcano's flanks (5-7), pale ochre (8-10)
    'ss_venus_basalt': pk.make_ramp(['#110B09', '#251913', '#3D2B20', '#5A412E', '#80603E', '#AC8452']),
    # a dim glow of molten rock: ink maroon (0-1), dull red (2-4), red orange (5-7), orange (8-10)
    'ss_venus_flow': pk.make_ramp(['#200806', '#561408', '#93260C', '#C84616', '#F07A26']),
})
SAFE = {'ss_space': None, 'ss_star': 4.9, 'ss_rim': 5.0, 'ss_photosphere': 4.2, 'ss_prominence': 6.3, 'ss_sun_spot': 9.8, 'ss_sun_glow': None,
        'ss_venus_sky': 4.8, 'ss_venus_haze': 2.7, 'ss_venus_basalt': None, 'ss_venus_flow': 9.2}
SAFE_LIGHT = {'ss_space': 8.7, 'ss_star': 2.9, 'ss_rim': 3.2, 'ss_photosphere': 1.7, 'ss_prominence': 3.8, 'ss_sun_spot': 6.5, 'ss_sun_glow': 8.9,
              'ss_venus_sky': 2.2, 'ss_venus_haze': 0.1, 'ss_venus_basalt': 6.9, 'ss_venus_flow': 5.4}


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS
YY, XX = np.mgrid[0:N, 0:N].astype(float)
S = 4                                  # supersampling of the still picture, each way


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


# ---- the plan of each version

PLAN = {
    True: dict(
        hz=35.0,                                        # the horizon's row
        sky=[(0, 3.8), (14, 4.4), (26, 5.4), (35, 7.2)],
        volcano=(40.0, 12.5, 54.0, 44.0),               # summit column, height in rows, half width to the left and to the right
        # dark lava flows fanning out from the summit, down the flanks and out onto the plain:
        # (start column off the summit, end column, end row, bend, width at the end, darkness, seed)
        flows=((-2.0, 6.0, 38.5, -3.0, 2.8, 2.6, 1), (-1.0, 21.0, 41.0, -2.0, 3.2, 2.2, 2),
               (0.5, 33.0, 39.0, 1.0, 2.2, 1.7, 3), (1.5, 50.0, 40.0, 1.5, 2.8, 2.4, 4),
               (2.5, 62.0, 37.5, 2.5, 2.2, 1.9, 5), (0.0, 44.0, 36.8, 0.5, 1.5, 1.5, 6)),
        glow=1,                                         # the flow that carries the fresh lava
        haze=((33.0, 1.5, 0.6, 1), (40.0, 1.3, 0.3, -1)),   # bands: centre row, half depth, strength, drift
        plates=(105.0, 1.6),                            # ground: depth scale, columns per world unit at the foot
        ridges=((-8.0, 19.0, 2.8), (52.0, 74.0, 2.2)),     # low far ridges on the horizon: from column, to column, height in rows
    ),
    False: dict(
        hz=44.0,
        sky=[(0, 5.2), (20, 5.4), (34, 6.3), (44, 7.7)],
        volcano=(37.0, 9.5, 44.0, 36.0),
        flows=((-1.5, 8.0, 46.5, -2.0, 2.2, 2.4, 1), (-0.5, 22.0, 48.5, -1.5, 2.6, 2.0, 2),
               (1.0, 44.0, 47.5, 1.0, 2.4, 2.2, 4), (2.0, 58.0, 45.5, 2.0, 2.0, 1.8, 5),
               (0.0, 33.0, 46.0, 0.5, 1.4, 1.5, 3)),
        glow=1,
        haze=((42.0, 1.4, 0.6, 1), (48.6, 1.2, 0.3, -1)),
        plates=(60.0, 1.5),
        ridges=((-7.0, 17.0, 2.2), (52.0, 72.0, 1.7)),
    ),
}


def envelope(p):
    """The story's swell, 0..1: quiet, rising over poses 5-12, held, falling over 19-27, quiet."""
    return float(np.interp(p, [0, 5, 12, 19, 27, 32], [0, 0, 1, 1, 0, 0]))


def sky_steps(P, x, y):
    """The overcast's ramp step at (x, y): brighter low down and a little on the left, with faint level layers in the cloud deck."""
    base = np.interp(y, [q[0] for q in P['sky']], [q[1] for q in P['sky']])
    deck = 0.6 * (vn(x * 0.28 + 3.0 * np.sin(y * 0.27), y * 1.4, 5.0, 3) - 0.5) + 0.22 * (vn(x * 0.5 + 40, y * 2.4, 3.0, 8) - 0.5)
    return base + 0.5 * (1 - x / N) + deck


def volcano_top(P, x):
    """The volcano's outline: the row of its top at column x (float), or a row below the horizon where it is not."""
    cx, H, wl, wr = P['volcano']
    u = (x - cx) / np.where(x < cx, wl, wr)
    # a shield: a broad rounded top, long gentle flanks flaring out at the foot
    h = H * np.clip(1 - u * u, 0, None) ** 2
    h = h - 0.45 * np.exp(-((x - cx - 0.5) / 5.0) ** 2)  # a broad summit, a little flattened over its caldera
    h = h * (1 + 0.035 * np.sin(13 * u + 1.3) + 0.02 * np.sin(29 * u + 0.4))   # lobes of old flows on the outline
    return P['hz'] - h


def ground_steps(P, x, y):
    """The plain at (x, y), y below the horizon: (basalt step, depth). Plates are cells on the ground plane, seen in perspective, angular and of unlike size; cracks run between them, thinner and fainter with distance, with a lit lip on each plate edge that faces the light on the left; some cells are dark soil, and the flat tops take a sheen of the bright sky toward the horizon."""
    hz = P['hz']
    K, cols = P['plates']
    d = np.maximum(y - hz, 0.25)
    Z = K / d
    X = (x - N / 2) * cols * K / (N * d) / 1.3
    # warped a little, so that the cracks wander and the plates are of unlike size
    ga = X / 1.25
    gb = Z / 1.05
    ia, ib = np.floor(ga), np.floor(gb)
    f1 = np.full(x.shape, 9.0)
    f2 = np.full(x.shape, 9.0)
    own = np.zeros(x.shape)
    tilt = np.zeros(x.shape)
    sx1 = np.zeros(x.shape)
    sx2 = np.zeros(x.shape)
    id1 = np.zeros(x.shape)
    id2 = np.zeros(x.shape)
    for da in (-1, 0, 1):
        for db in (-1, 0, 1):
            ca, cb = ia + da, ib + db
            h1, h2, h3, h4 = (_hash(ca, cb, 46 + j) for j in range(4))
            sa = ca + 0.1 + 0.8 * h1
            sb = cb + 0.1 + 0.8 * h2
            # plain distance to each seed: plate edges are straight lines that meet at angles
            dd = np.hypot(ga - sa, gb - sb)
            nearer = dd < f1
            second = (~nearer) & (dd < f2)
            f2 = np.where(nearer, f1, np.where(second, dd, f2))
            sx2 = np.where(nearer, sx1, np.where(second, sa, sx2))
            id2 = np.where(nearer, id1, np.where(second, ca * 7 + cb * 13, id2))
            id1 = np.where(nearer, ca * 7 + cb * 13, id1)
            own = np.where(nearer, h3, own)
            tilt = np.where(nearer, h4, tilt)
            sx1 = np.where(nearer, sa, sx1)
            f1 = np.where(nearer, dd, f1)
    gap = f2 - f1
    near = ease((d - 3.0) / 10.0)                      # cracks show from a little below the horizon, sharp in the near third
    # cracks about a pixel wide at every distance: the gap measured in pixels, from the ground's scale across and down
    per_px = np.sqrt(cols * K / (N * d * 1.3 * 1.25) * K / (d * d * 1.05))
    px_gap = gap / per_px
    # some joints are closed, so cracks break off and plates join into larger slabs
    closed = _hash(id1 + id2, id1 * id2 * 0.001, 90) < 0.22
    crack = ease((0.8 - px_gap) / 0.35) * near * ~closed
    lip = ease((1.7 - px_gap) / 0.45) * (1 - crack) * (sx2 < sx1) * near * ~closed
    shade = ease((1.7 - px_gap) / 0.45) * (1 - crack) * (sx2 > sx1) * near * ~closed
    soil = own < 0.07
    plate = 3.8 + 2.2 * (own - 0.5) + 0.6 * (tilt - 0.5) + 0.45 * (vn(X * 3, Z * 3, 1.0, 5) - 0.5)
    step = np.where(soil, 2.8 + 0.5 * vn(X * 6, Z * 6, 1.0, 9), plate)
    sheen = 1.6 * np.exp(-d / 10.0) * ~soil
    step = step + sheen
    step = step - (step - 0.9) * 0.85 * crack + 1.6 * lip - 0.5 * shade
    step = step + 0.6 * (1 - x / N) * near            # the light is a little stronger on the left
    return step, d


def flow_path(P, f, n=90):
    """One lava flow's centre line on the panel and its half width along it: from just under the summit, down the flank's face and out onto the plain toward us."""
    cx, H = P['volcano'][:2]
    hz = P['hz']
    x0, xe, ye, bend, we, _, seed = f
    t = np.linspace(0, 1, n)
    xs = cx + x0 + (xe - cx - x0) * t ** 0.85 + bend * np.sin(math.pi * t)
    y0 = hz - H + 1.6
    ys = y0 + (ye - y0) * t ** 1.15
    ys = np.maximum(ys, volcano_top(P, xs) + 1.1)
    # lobed: the tongue swells and pinches along its length, widest near its end, with a rounded snout
    w = (0.45 + we * t ** 1.3) * (1 + 0.32 * np.sin(t * 17 + seed) + 0.18 * np.sin(t * 29 + 2 * seed)) * np.sqrt(np.clip((1 - t) / 0.08, 0, 1))
    return xs, ys, np.maximum(w, 0.3), t


def flow_dark(P, x, y):
    """How many ramp steps darker each point is for the dark lava flows over it."""
    out = np.zeros(x.shape)
    for f in P['flows']:
        xs, ys, w, _ = flow_path(P, f)
        best = np.full(x.shape, 9.0)
        for i in range(0, len(xs)):
            best = np.minimum(best, np.hypot(x - xs[i], (y - ys[i]) * 1.4) - w[i])
        out = np.maximum(out, f[5] * ease(0.5 - best / 0.6))
    return out


def still(art):
    """The still picture at S times the panel, averaged down the rows: float RGB, N rows by N*S columns, ready to be slid row by row."""
    P = PLAN[art]
    hz = P['hz']
    yy, xx = np.mgrid[0:N * S, 0:N * S].astype(float)
    y, x = (yy + 0.5) / S, (xx + 0.5) / S
    # the sky
    im = colours('ss_venus_sky', sky_steps(P, x, y))
    # the volcano: basalt hazed toward the sky, its left flank lit, flows fanning out from the summit
    cx, H = P['volcano'][:2]
    top = volcano_top(P, x)
    # the light from the left: the left flank lit, the right in shade, turning over the summit
    side = np.tanh((cx - x) / 7.0)
    fan = (x - cx) / (y - (hz - H) + 2.5)
    grain = vn(fan * 14 + 30, 0 * fan, 1.3, 17) - 0.5
    # the summit caldera: a shaded hollow just inside the outline, its far (right) wall lit
    cald = np.exp(-((x - cx) / 3.4) ** 4 - ((y - (hz - H + 1.2)) / 0.75) ** 2)
    rim = np.exp(-((x - cx - 2.6) / 1.6) ** 2 - ((y - (hz - H + 1.2)) / 0.6) ** 2)
    vstep = 4.9 + 1.6 * side + 0.25 * grain - 2.0 * cald + 0.8 * rim - 0.05 * (y - top)
    vstep = vstep + 0.7 * ease(1.0 - (y - top) / 1.2) * (side > -0.2)      # a lit skyline edge on the sunny side
    dark = flow_dark(P, x, y)
    vol = colours('ss_venus_basalt', vstep - dark)
    hazed = colours('ss_venus_sky', sky_steps(P, x, np.full(x.shape, hz)) - 0.4)
    veil = 0.10 + 0.50 * ease((y - (hz - 3.5)) / 3.5)        # haze softens only the foot
    vol = vol * (1 - veil[..., None]) + hazed * veil[..., None]
    inside = (y >= top) & (y < hz)
    im[inside] = vol[inside]
    # the plain
    below = y >= hz
    gs, d = ground_steps(P, x[below], y[below])
    gs = gs - dark[below] * ease((d - 0.5) / 2.0)
    gr = colours('ss_venus_basalt', gs)
    fog = np.clip(0.85 * np.exp(-d / 6.5) + 0.03, 0, 1)
    hz_col = colours('ss_venus_sky', sky_steps(P, x[below], np.full(d.shape, hz)) - 0.3)
    im[below] = gr * (1 - fog[:, None]) + hz_col * fog[:, None]
    # heat pools on the far plain: the bright sky seen in the hot air just over the ground, in patches
    pool = ease((vn(x * 0.45, y * 0.0, 2.6, 71) - 0.42) / 0.14) * np.exp(-((y - hz - 1.4) / 1.0) ** 4) * below
    sky_lo = colours('ss_venus_sky', sky_steps(P, x, np.full(x.shape, hz)) + 0.2)
    im = im * (1 - 0.85 * pool[..., None]) + sky_lo * 0.85 * pool[..., None]
    # low broken ridges far off along the horizon, dark against the haze
    ridge = np.zeros(x.shape)
    for x0, x1, h in P['ridges']:
        u = np.clip((x - x0) / (x1 - x0), 0, 1)
        ridge = np.maximum(ridge, h * np.sin(math.pi * u) ** 1.3 * (0.35 + 1.1 * vn(x, 0 * x, 3.4, 77 + x0)))
    on_ridge = (y >= hz - ridge) & (y < hz + 0.4) & (ridge > 0.15)
    rc = colours('ss_venus_basalt', 3.6 + 0.8 * (1 - x / N))
    rc = rc * 0.78 + colours('ss_venus_sky', sky_steps(P, x, np.full(x.shape, hz)) - 0.5) * 0.22
    im[on_ridge] = rc[on_ridge]
    return im.reshape(N, S, N * S, 3).mean(axis=1)


_STILL = {}


def shimmer(art, p):
    """How far each row slides, in columns, at pose p: a heat ripple on the far ground and the volcano's foot, running up the rows, faint at rest and strongest in the story."""
    hz = PLAN[art]['hz']
    rows = np.arange(N) + 0.5
    reach = np.exp(-np.abs(rows - (hz + 1.0)) / 2.6) * (rows > hz - 5)
    amp = 0.35 + 1.15 * envelope(p)
    return amp * reach * np.sin(2 * math.pi * rows / 3.6 + 3 * TURN * p) \
        + 0.3 * amp * reach * np.sin(2 * math.pi * rows / 2.3 - 2 * TURN * p + 1.0)


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    if art not in _STILL:
        _STILL[art] = still(art)
    hi = _STILL[art]
    # the heat ripple: slide each row of the fine still picture, then average to the panel
    shift = shimmer(art, p)
    xs = (np.arange(N * S) + 0.5)
    im = np.zeros((N, N, 3))
    for y in range(N):
        src = np.clip(xs - shift[y] * S, 0.5, N * S - 0.5) - 0.5
        row = np.stack([np.interp(src, np.arange(N * S), hi[y, :, c]) for c in range(3)], axis=1)
        im[y] = row.reshape(N, S, 3).mean(axis=1)
    # fresh lava: a thin dull-red to orange line wandering down the middle of one dark flow, swelling and fading in the story
    xs, ys, w, t = flow_path(P, P['flows'][P['glow']], 240)
    keep = (t > 0.12) & (t < 0.8)
    xs, ys, t = xs[keep], ys[keep], t[keep]
    xs = xs + 0.9 * np.sin(t * 9.0 + 1.0) + 0.35 * np.sin(t * 17.0)      # it wanders from side to side of its flow
    dist = np.hypot(XX[..., None] + 0.5 - xs, YY[..., None] + 0.5 - ys)
    j = dist.argmin(axis=-1)
    dmin = np.take_along_axis(dist, j[..., None], -1)[..., 0]
    s = t[j]
    strength = ease((s - 0.12) / 0.1) * ease((0.8 - s) / 0.15) * (1.0 - 0.35 * (s - 0.12)) * (YY + 0.5 < P['hz'] + 0.5)
    core = np.exp(-(dmin / 0.6) ** 2) * strength
    halo = np.exp(-(dmin / 1.8) ** 2) * strength
    g = 0.3 + 0.7 * float(np.interp(p, [0, 6, 13, 20, 28, 32], [0, 0, 1, 1, 0, 0]))
    over(im, colours('ss_venus_flow', quant(2.5 + 2.0 * g, 2)), quant(np.clip(0.35 * halo * g * (1 - core), 0, 1), 8))
    over(im, colours('ss_venus_flow', quant(3.0 + 4.0 * g * core, 2)), quant(np.clip(1.15 * core * (0.45 + 0.55 * g), 0, 0.95), 8))
    # the haze: soft bands along the horizon, thicker and thinner along their length, drifting one band each way
    for i, (row, half, strong, way) in enumerate(P['haze']):
        yy = YY + 0.5 - row
        prof = ease((yy + half) / 0.9) * np.exp(-np.clip(yy, 0, None) ** 2 / (2 * half * half))   # a clear upper edge, thinning downward
        ph = 2 * math.pi * (XX + 0.5) / N - way * TURN * p
        body = 0.62 + 0.22 * np.cos(ph + 1.7 * i) + 0.16 * np.cos(2 * ph + 0.6 + i)
        a = quant(np.clip(strong * prof * body, 0, 0.9), 12)
        over(im, colours('ss_venus_haze', quant(6.4 + 0.8 * body - 0.4 * i, 4)), a)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'heat')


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
    # the subject at 8x: the volcano and the plain in front of it, art version, frame 0 and the story's height
    fr = pk._frames(SLUG, 'art')
    box = (4, 16, 63, 50)
    w, h = (box[2] - box[0] + 1) * 8, (box[3] - box[1] + 1) * 8
    sheet = Image.new('RGB', (2 * w + 8, h), (36, 36, 36))
    for i, k in enumerate((0, 24)):
        crop = Image.fromarray(fr[k][box[1]:box[3] + 1, box[0]:box[2] + 1].astype('uint8'))
        sheet.paste(crop.resize((w, h), Image.NEAREST), (i * (w + 8), 0))
    sheet.save(os.path.join(folder, 'zoom-subject.png'))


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
    face0 = scene(False, 0)
    # the ground behind the clock: the face's sky down column 54, its darkest side
    sky = [(y, hexc(face0[y, 54])) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'sky': sky}, background={'gradient': [sky[0][1], '#3D2B20']})
    moments()
    pk.finish(problems, code)
