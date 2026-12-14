"""kaskawulsh-ski-plane: Over the Icefield, a design of the Yukon series.

The picture. Late winter in Kluane, seen from the air. A huge glacier sweeps through a valley below: its surface is
white ice, a cool blue on white where the mountains' shadow lies, with faint paler and bluer flow-bands, striped along
its length by long dark grey-brown bands of moraine, the rock debris the ice carries down from the ridges, ragged at
their edges and speckled with stones. Two rivers of ice meet in the middle distance: a broad one from the far
icefield to the right and a narrower one from the left, round the toe of the ridge between them. Where they join,
the debris along their touching edges becomes one dark stripe down the merged glacier, and the stripes of both run
on side by side, curving, of unequal widths, toward the viewer. Short, curved dark blue crevasses break the ice in
clusters near its edges, where it bends and below the junction, and it breaks into seracs where the arms meet. Dark
rock walls with snow in patches rise on both sides; the low sun from the left leaves pink only on the high snow, and
a range of jagged peaks closes the far distance under a sky that runs from pale gold and rose at the horizon to deep
twilight blue overhead.

Something alive. A small ski plane, in colours of our own (a cream fuselage with a deep teal stripe, a red tail, a
small dark windscreen behind a rounded nose, skis on short struts, its propeller only a faint pale blur), flies in
from the left and banks gently away across the glacier, its small soft shadow sliding over the ice below it at an
offset. Its high wing is a thin plank lying along the top of the cabin at a gentle slant, with a darker underside;
nothing crosses the body, so no pose makes a plus. A soft dark-blue edge keeps the cream plane clear on white ice.
Wisps of cloud drift past a peak, and the pink light on the peaks deepens a little and fades back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the glacier quiet, the plane's nose just in at the left
edge. The plane crosses in clean steps, 4 px a pose, through two hand-drawn bank poses (never rotated), its shadow
keeping pace on the ice, and leaves at the right; the pink on the peaks swells while it crosses and eases back; a
wisp of cloud drifts past a peak. Then a quiet stretch with the glacier alone returns to frame 0.

How it is drawn. The glacier is three ruled bands (the merged trunk, the main arm and the tributary), each between two
edge curves; every point across a band has a flow line (psi) that is the same in the trunk and in the arm it came
from, so the moraines (dark rubble at fixed psi, with widths that wander along the flow) run unbroken through the
junction. Bands are rasterised forward at 4x4 samples a pixel. The mountain sides are spurs: each a tent whose two
flanks fall away from its ridge line, the ground taking the highest tent, lit by how squarely it faces the low sun:
dark rock with snow in patches, the pink only on the high snow and the valley in twilight blue. The far range's
summits each have a lit face and a shaded one parted by a wandering ridge, with a warm rim of the last sun along
their lit crests. The Yukon series' shared ramps and warm_snow() come from aurora_tent.py; this picture adds
yk_kaskawulsh_ice, yk_kaskawulsh_moraine, yk_kaskawulsh_cream, yk_kaskawulsh_teal and yk_kaskawulsh_red.

The face. The clock and the date sit on the still twilight sky in the series' cream and pale gold pair. The tall
peaks stand only in the side columns above row 28; the plane flies below row 28, and nothing at x 10-54 above it
changes. The art version raises the horizon and shows more of the glacier and the far range.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'kaskawulsh-ski-plane'
FRAMES, SPEED = 48, 200
META = {"title": "Over the Icefield", "category": "nature",
        "description": "A small ski plane banks over a vast Yukon glacier striped with dark moraines, pink peaks "
                       "on either side in the low winter sun. #yukon #glacier #pixelart"}
TEXT = ('#FFF6E2', '#FFD596')

# ---- the Yukon series' light: blue polar twilight, pink low sun on snow, the aurora's green (from aurora_tent.py)

pk.register_ramps({
    'yk_twilight': pk.make_ramp(['#050A26', '#0A1540', '#14245E', '#26387E', '#4A4C96', '#86609E', '#D48AA4',
                                 '#FFC0A6']),
    'yk_snow': pk.make_ramp(['#0E1648', '#1E2C72', '#3A50A0', '#6E80C6', '#A8AADC', '#DCC6E4', '#FFE6E8',
                             '#FFF8F4']),
    'yk_aurora': pk.make_ramp(['#071C34', '#0A3448', '#0E5A5A', '#16886A', '#2EB878', '#7CE89A', '#D8FFD0']),
    'yk_pink_sun': pk.make_ramp(['#3E2058', '#7A3A78', '#C0608E', '#F090A4', '#FFC4BC', '#FFEEDC']),
    'yk_spruce': pk.make_ramp(['#03070F', '#06101C', '#0A1A28', '#102634', '#1A3644', '#2C4E5A']),
    'yk_window': pk.make_ramp(['#3A1430', '#7A2836', '#BC4E34', '#E8823A', '#FFB452', '#FFDC8C', '#FFF6D4']),
    'yk_ice': pk.make_ramp(['#08183C', '#0E2E5C', '#1A507E', '#3A82A4', '#7EBCC8', '#D4F2EE']),
    'yk_rock': pk.make_ramp(['#060A22', '#0C1434', '#162048', '#222E5C', '#344274', '#4C5A8C']),
    'yk_wood': pk.make_ramp(['#140C1C', '#2E1A26', '#52302E', '#7E4E3C', '#AC7654', '#DCA87C']),
    'yk_smoke': pk.make_ramp(['#262C5C', '#464E84', '#7278AA', '#A4A6CA', '#D4D2E6', '#F2EEF4']),
})

# ---- this picture's materials

pk.register_ramps({
    # the moraines' rock debris on the ice: dark grey-brown, a little warmer where the low sun catches it
    'yk_kaskawulsh_moraine': pk.make_ramp(['#141418', '#26241F', '#3A3630', '#524B42', '#6E6558', '#8C8272']),
    # glacier ice: cool blue-grey in shadow to white in the light, never lilac
    'yk_kaskawulsh_ice': pk.make_ramp(['#2A3A66', '#4A5E8C', '#7288B2', '#9EB2CE', '#C8D6E6', '#E8EFF5',
                                       '#FAFCFD']),
    # the plane's cream fuselage and wing, from its shaded belly to its sunlit top
    'yk_kaskawulsh_cream': pk.make_ramp(['#3A3450', '#6E6276', '#A89AA4', '#DCCCC4', '#F6EAD8', '#FFF8EC']),
    # the deep teal stripe along the fuselage
    'yk_kaskawulsh_teal': pk.make_ramp(['#04161E', '#082A32', '#0E4448', '#17605E', '#2A807A', '#4CA49A']),
    # the red tail
    'yk_kaskawulsh_red': pk.make_ramp(['#2A0A1A', '#561226', '#8C1C2E', '#BC2E36', '#DE5244', '#F48468']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def warm_snow(level):
    """Snow in warm light, from lilac through the low sun's rose to a pale amber: never olive (aurora_tent.py)."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


# ---- layout: the horizon's row, and the glacier drawn in (x, v) with v 0 at the horizon and 1 at the bottom

def horizon(art):
    return 19.0 if art else 31.0


def to_y(v, art):
    h = horizon(art)
    return h + v * (N - h)


def bez(p, t):
    """A cubic Bezier through control points p (4 x 2) at t (an array): an array len(t) x 2."""
    p = np.asarray(p, float)
    t = np.asarray(t, float)[:, None]
    u = 1 - t
    return u ** 3 * p[0] + 3 * u * u * t * p[1] + 3 * u * t * t * p[2] + t ** 3 * p[3]


# junction: the trunk's two banks there, and where the two arms meet between them
JL, JR = (24.0, 0.27), (57.0, 0.42)
A = 0.40                                   # the share of the trunk that the tributary fills, from its left bank
JM = (JL[0] + A * (JR[0] - JL[0]), JL[1] + A * (JR[1] - JL[1]))

# each band: (left bank, right bank) control points from its downstream end (t 0) to its upstream end (t 1), and the
# psi range it carries in the trunk. The trunk bends from the junction down to the lower left; the main arm comes
# from the far icefield up to the right, the tributary from the left.
BANDS = {
    'trunk': ([(-16.0, 0.72), (-2.0, 0.50), (12.0, 0.33), JL],
              [(26.0, 1.18), (44.0, 0.90), (56.0, 0.64), JR], (0.0, 1.0)),
    'main': ([JM, (37.5, 0.20), (38.0, 0.08), (37.0, -0.01)],
             [JR, (64.0, 0.25), (72.0, 0.08), (78.0, -0.01)], (A, 1.0)),
    'tributary': ([JL, (14.0, 0.17), (2.0, 0.10), (-12.0, 0.05)],
                  [JM, (30.0, 0.17), (22.0, 0.07), (16.0, -0.01)], (0.0, A)),
}
ORDER = ('tributary', 'main', 'trunk')

# the moraines, by psi across the trunk: (psi, width in psi, darkness 0..1, seed). The two at the banks are the
# lateral moraines; the one at A forms where the arms meet; the rest come down the main arm from further up.
MORAINES = [(0.012, 0.030, 0.70, 1), (A, 0.085, 1.00, 3), (0.62, 0.050, 0.90, 5), (0.79, 0.020, 0.55, 6),
            (0.988, 0.028, 0.70, 7)]


def band_samples(name, art, nu=260, nt=520):
    """Sample a band densely: screen points (x, y), its psi in the trunk, its flow distance s (in ground units, 0 at
    the junction, growing upstream and negative downstream), and the screen scale there."""
    lb, rb, (p0, p1) = BANDS[name]
    t = np.linspace(0, 1, nt)
    L, R = bez(lb, t), bez(rb, t)
    u = np.linspace(0, 1, nu)
    P = L[None, :, :] * (1 - u)[:, None, None] + R[None, :, :] * u[:, None, None]     # nu x nt x 2
    psi = p0 + (p1 - p0) * np.repeat(u[:, None], nt, axis=1)
    # ground length along the flow: the screen step at mid-band over the perspective scale (v + 0.18)
    mid = (L + R) / 2
    step = np.hypot(np.diff(mid[:, 0]), np.diff(mid[:, 1]) * (N - horizon(art)) * 0.55)
    scale = mid[:, 1] + 0.18
    ds = step / ((scale[1:] + scale[:-1]) / 2)
    s = np.concatenate([[0], np.cumsum(ds)])
    if name == 'trunk':
        s = s - s[-1]                       # 0 at the junction, negative toward the viewer
    S = np.repeat(s[None, :], nu, axis=0)
    xs = P[..., 0]
    ys = to_y(P[..., 1], art)
    sc = np.repeat(scale[None, :], nu, axis=0)
    return xs, ys, psi, S, sc


def moraine_cover(psi, s, sc):
    """How much rubble covers a sample: each moraine's width wanders along the flow, and it thins where it fades."""
    out = np.zeros_like(psi)
    for m0, w, dark, seed in MORAINES:
        wob = _wob(s / 9.0, seed)
        ww = w * (0.6 + 0.8 * wob)
        drift = (_wob(s / 22.0 + 3.0, seed + 20) - 0.5) * 0.03
        rag = (_wob(s / 0.9, seed + 60) - 0.5) * 0.4 * ww + (_wob(s / 0.45, seed + 70) - 0.5) * 0.2 * ww
        side = np.sign(psi - m0 - drift)
        rag = rag * (0.6 + 0.8 * (_wob(s / 0.7 + side * 4.0, seed + 80)))    # each edge ragged on its own
        d = np.abs(psi - m0 - drift)
        cov = np.clip((ww / 2 + rag - d) / 0.003 + 0.5, 0, 1)
        brk = _wob(s / 5.0 + 2.0, seed + 90)                                 # here and there it breaks up
        fade = (0.7 + 0.3 * _wob(s / 14.0 + 9.0, seed + 40)) * np.where(brk > 0.93, 0.6, 1.0)
        out = np.maximum(out, cov * dark * fade)
    return out


def _wob(s, seed):
    """Smooth 1-D noise in 0..1 along the flow distance s."""
    a = s * 1.0 + seed * 13.7
    i = np.floor(a)
    f = a - i
    h0 = (np.sin(i * 127.1 + seed * 311.7) * 43758.5453) % 1.0
    h1 = (np.sin((i + 1) * 127.1 + seed * 311.7) * 43758.5453) % 1.0
    f = f * f * (3 - 2 * f)
    return h0 + (h1 - h0) * f


def _hash(x, y, seed):
    """Per-cell noise in 0..1 for integer arrays x, y."""
    return (np.sin(x * 12.9898 + y * 78.233 + seed * 37.719) * 43758.5453) % 1.0


def ice_colour(psi, s, sc, xs, ys, art):
    """The glacier's own surface: white in the light, a cool blue on white in the mountains' shadow, with a faint
    flow-banding of paler and bluer streaks along its length."""
    vs = (ys - horizon(art)) / (N - horizon(art))
    light = np.clip((0.42 if art else 0.6) + 0.15 * psi + 0.3 * (1 - vs), 0, 1)
    # the long shadow of the left wall's ridges across the near ice, its edge ragged with their spurs
    edge = (0.22 if art else 0.36) + 0.30 * xs / N + 0.07 * (_wob(xs / 5.0, 31) - 0.5)
    shadow = np.clip((vs - edge) / 0.06 + 0.5, 0, 1)
    light = light * (1 - 0.72 * shadow)
    streak = _wob(psi * 26.0 + 0.4 * np.sin(s / 7.0), 77)          # flow-banding: paler and bluer streaks
    lv = np.clip(light + 0.16 * (streak - 0.5), 0, 1)
    step = 2.6 + 6.6 * lv                                            # shadow ~ step 4-5, light ~ step 8-9
    keys = np.array([rgb(c) for c in pk.paint_kit.RAMPS['yk_kaskawulsh_ice']], float)
    i = np.clip(np.floor(step).astype(int), 0, len(keys) - 2)
    f = (step - i)[..., None]
    out = keys[i] * (1 - f) + keys[i + 1] * f
    return out, lv


def crevasses(psi, s, sc, xs, ys):
    """Crevasses: short, slightly curved dark blue cracks across the flow, in clusters near the banks, where the ice
    bends and below the junction. Returns how dark each sample is, 0..1."""
    edge = np.maximum(np.clip((0.16 - psi) / 0.08, 0, 1), np.clip((psi - 0.84) / 0.08, 0, 1))
    below = np.clip(1 - np.abs(s + 7.0) / 7.0, 0, 1) * np.clip(np.abs(psi - A) / 0.08, 0, 1)
    bend = np.clip(1 - np.abs(s + 22.0) / 6.0, 0, 1) * np.clip((psi - 0.55) / 0.2, 0, 1)
    field = np.maximum(np.maximum(edge, below), bend)
    clump = _wob(psi * 9.0 + np.floor(s / 6.0) * 3.1, 19)          # clusters, not an even pattern
    t = np.clip((clump - 0.3) / 0.3, 0, 1)
    field = field * t * t * (3 - 2 * t)
    spacing = 2.2 / np.maximum(sc, 0.3)                              # about 2 px apart on screen
    wav = (s / spacing + 0.9 * np.sin(psi * 14.0) ** 2 + 0.4 * _wob(psi * 18, 9)) % 1.0
    crack = np.clip(1 - np.abs(wav - 0.5) / (0.18 / np.maximum(sc, 0.5) + 0.08), 0, 1)
    cut = _wob(psi * 30.0 + np.floor(s / spacing) * 5.3, 11)      # each crack short
    return field * crack * (cut > 0.4)


def seracs(psi, s, xs, ys):
    """Broken ice where the arms meet: blocks of unlike brightness with blue gaps. Returns (amount, block tone)."""
    zone = np.clip(1 - np.abs(s + 2.0) / 5.0, 0, 1) * np.clip(1 - np.abs(psi - A) / 0.16, 0, 1)
    bx, by = np.floor(xs / 1.6), np.floor(ys / 1.3)
    tone = _hash(bx, by, 5)
    gap = ((xs / 1.6) % 1 < 0.28) | ((ys / 1.3) % 1 < 0.3)
    return zone * (_hash(bx, by, 9) < 0.75), tone, gap


_GLACIER = {}


def glacier(art):
    """The glacier rasterised at 4x4 samples a pixel: (colour N x N x 3, coverage N x N, light N x N)."""
    if art in _GLACIER:
        return _GLACIER[art]
    SS = 4
    acc = np.zeros((N * SS, N * SS, 3))
    got = np.zeros((N * SS, N * SS))
    lit = np.zeros((N * SS, N * SS))
    for name in ORDER:
        xs, ys, psi, s, sc = band_samples(name, art)
        col, lv = ice_colour(psi, s, sc, xs, ys, art)
        sr, tone, gap = seracs(psi, s, xs, ys)
        block = arr(ramp('yk_kaskawulsh_ice', 5.0))[None, None] * (1 - tone[..., None]) + \
            arr(ramp('yk_kaskawulsh_ice', 9.2))[None, None] * tone[..., None]
        block = np.where(gap[..., None], arr(ramp('yk_ice', 3.0))[None, None], block)
        col = col * (1 - sr[..., None]) + block * sr[..., None]
        cr = np.clip(crevasses(psi, s, sc, xs, ys), 0, 1)[..., None]
        col = col * (1 - 0.85 * cr) + arr(ramp('yk_ice', 2.2)) * 0.85 * cr
        mo = moraine_cover(psi, s, sc)
        speck = _hash(np.floor(xs), np.floor(ys), 3)                        # loose stones in the debris
        rub_t = 2.6 + 2.6 * lv + np.where(speck > 0.8, 1.6, 0) - np.where(speck < 0.15, 1.0, 0)
        mk = np.array([rgb(c) for c in pk.paint_kit.RAMPS['yk_kaskawulsh_moraine']], float)
        ri = np.clip(np.floor(rub_t).astype(int), 0, len(mk) - 2)
        rf = (rub_t - ri)[..., None]
        rub = mk[ri] * (1 - rf) + mk[ri + 1] * rf
        # a few stones scattered just beside each band
        stray = (speck > 0.93) & (moraine_cover(psi * 0.985 + 0.0075, s, sc) > 0.3) & (mo < 0.3)
        mo = np.where(stray, 0.8, mo)
        col = col * (1 - mo[..., None]) + rub * mo[..., None]
        ix = np.floor(xs * SS).astype(int)
        iy = np.floor(ys * SS).astype(int)
        ok = (ix >= 0) & (ix < N * SS) & (iy >= 0) & (iy < N * SS)
        ix, iy, c, l = ix[ok], iy[ok], col[ok], lv[ok]
        # later bands paint over earlier ones; within a band, the last sample in a cell wins
        acc[iy, ix] = c
        got[iy, ix] = 1
        lit[iy, ix] = l
    cov = got.reshape(N, SS, N, SS).mean(axis=(1, 3))
    colour = (acc * got[..., None]).reshape(N, SS, N, SS, 3).sum(axis=(1, 3)) / \
        np.maximum(got.reshape(N, SS, N, SS).sum(axis=(1, 3)), 1)[..., None]
    light = lit.reshape(N, SS, N, SS).sum(axis=(1, 3)) / np.maximum(got.reshape(N, SS, N, SS).sum(axis=(1, 3)), 1)
    _GLACIER[art] = (colour, cov, light)
    return _GLACIER[art]


# ---- sky

def sky_stops(art):
    """Deep twilight blue overhead, paling through blue and violet to rose and pale gold at the horizon."""
    h = horizon(art)
    if art:
        return [(0, ramp('yk_twilight', 2.2)), (6, ramp('yk_twilight', 3.3)), (11, ramp('yk_twilight', 4.8)),
                (14, ramp('yk_twilight', 6.6)), (h, ramp('yk_twilight', 8.4)), (63, ramp('yk_twilight', 8.4))]
    return [(0, ramp('yk_twilight', 2.2)), (12, ramp('yk_twilight', 3.2)), (22, ramp('yk_twilight', 4.2)),
            (26, ramp('yk_twilight', 5.2)), (29, ramp('yk_twilight', 6.8)), (h, ramp('yk_twilight', 8.4)),
            (63, ramp('yk_twilight', 8.4))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    # the low sun's glow, off the panel to the left, warming the horizon there: pale gold, no disc
    h = horizon(art)
    for y in range(int(h) - 8, int(h) + 1):
        for x in range(N):
            g = math.exp(-((x + 6) / 26.0) ** 2) * smoothstep((y - (h - 8)) / 8.0)
            if not art and 10 <= x <= 54 and y <= 27:
                continue
            put(im, x, y, ramp('yk_window', 8.3), 0.45 * g)


# ---- mountains: spurs whose two sides take the low sun or the shade

def calm_zone(x, y):
    return 10 <= x <= 54 and y <= 27


# the far range's summits: (x, row, slope to the left, slope to the right); on the face only the side columns rise
# above row 28, and the peaks between are low behind the icefield
SUMMITS = {
    True: [(-4, 5, 1.0, 0.9), (8, 9, 1.3, 0.6), (19, 5, 0.7, 1.5), (29, 11, 1.2, 0.8), (39, 4, 0.8, 1.1),
           (49, 9, 1.4, 0.7), (58, 2, 0.9, 1.2), (68, 6, 1.0, 1.0)],
    False: [(-1, 5, 2.6, 2.6), (5, 13, 2.6, 2.4), (16, 28.4, 0.5, 0.5), (26, 29.4, 0.5, 0.5), (36, 28.6, 0.5, 0.5),
            (46, 29.0, 0.5, 0.5), (59, 9, 2.4, 2.6), (65, 4, 2.6, 2.6)],
}


def range_crest(x, art):
    """The far range's skyline at column x and the summit that holds it there."""
    best, own = 99.0, None
    for sx, sy, sl, sr in SUMMITS[art]:
        c = sy + (sx - x) * sl if x < sx else sy + (x - sx) * sr
        c += (2.0 if art or sl > 1 else 0.8) * (vnoise(x * 1.0, sx, 1.7, 31) - 0.45) * (x != sx)
        if c < best:
            best, own = c, (sx, sy)
    if not art and 10 <= x <= 54:
        best = max(best, 28.4)
    return best, own


def peak_colour(x, y, top, summit, pink):
    """A mountain pixel: the face left of its summit's wandering ridge in the low sun's pink, the right in blue
    shade, with rock along the gullies."""
    sx, sy = summit
    down = y - sy
    ridge = sx + (vnoise(down * 1.0, sx, 3.0, 13) - 0.45) * min(5.0, 0.6 * max(0, down))
    lit = x <= ridge
    rib = vnoise(x + 0.75 * down * (1 if lit else -1), y * 0.25, 2.1, 15)
    bare = vnoise(x + 0.75 * down * (1 if lit else -1), y * 0.4, 1.9, 19)
    if bare > 0.66 and y > top + 1:
        return mix(ramp('yk_rock', 6.0 if lit else 4.2), ramp('yk_pink_sun', 2.4), 0.35 if lit else 0.0)
    if lit:
        c = mix(ramp('yk_snow', 4.2), ramp('yk_pink_sun', 5.4 + 1.6 * rib), 0.55 + 0.35 * pink)
        # the last sun along the crest: a warm rim, never olive
        return mix(c, warm_snow(0.72), (0.3 + 0.25 * pink) * (1 - smoothstep(y - top - 0.5)))
    return ramp('yk_snow', 2.2 + 1.2 * rib)


# the ridges beside and between the ice: (x, v, height) from crest to toe. Each is a tent whose two flanks fall away
# from it; the ground takes the highest tent, so ridges are crisp and gullies form where two flanks meet.
SPURS = [
    [(-8, 0.33, 9.0), (8, 0.34, 6.5), (JL[0] - 0.5, JL[1] + 0.012, 1.0)],      # between the tributary and the trunk
    [(2, 0.36, 7.4), (6, 0.50, 2.5), (5, 0.56, 0.5)],                          # a spur down to the trunk
    [(-6, 0.50, 7.0), (-4, 0.62, 2.0)],
    [(8, 0.0, 9.0), (12, 0.08, 4.0), (14, 0.12, 1.0)],                         # over the tributary's far bank
    [(40, -0.05, 12.0), (37, 0.15, 6.0), (JM[0], JM[1] - 0.012, 1.0)],         # the ridge between the arms
    [(36, 0.06, 8.0), (30, 0.11, 3.5), (26, 0.15, 1.0)],
    [(72, 0.20, 13.0), (66, 0.55, 10.0), (54, 0.92, 7.0), (44, 1.15, 6.0)],    # the right wall's crest
    [(70, 0.34, 12.0), (61, 0.44, 5.0)],
    [(68, 0.50, 11.0), (58, 0.57, 4.5)],
    [(66, 0.68, 10.0), (54, 0.75, 4.0)],
    [(62, 0.82, 9.0), (50, 0.88, 3.5)],
    [(58, 0.98, 8.0), (42, 1.04, 3.0)],
    [(72, 0.02, 10.0), (63, 0.08, 4.0), (60, 0.14, 1.0)],
]
SUN = (-1.0, -0.35)                       # toward the low sun: left, and a little beyond


_TERRAIN = {}


def terrain_field(art):
    """For each pixel: its ground height, and the gradient of the tent that holds it."""
    if art in _TERRAIN:
        return _TERRAIN[art]
    hz = horizon(art)
    sy = (N - hz)
    segs = []
    for sp in SPURS:
        pts = [(x, to_y(v, art), z) for x, v, z in sp]
        segs += list(zip(pts, pts[1:]))
    SS = 2
    g = (np.arange(N * SS) + 0.5) / SS
    X, Y = np.meshgrid(g, g)
    best = np.full(X.shape, -1e9)
    gx = np.zeros(X.shape)
    gy = np.zeros(X.shape)
    perp = np.zeros(X.shape)
    along = np.zeros(X.shape)
    k = 0.95                                # the flanks' fall, per pixel across the ridge
    for (x0, y0, z0), (x1, y1, z1) in segs:
        dx, dy = x1 - x0, y1 - y0
        ll = dx * dx + dy * dy
        t = np.clip(((X - x0) * dx + (Y - y0) * dy) / ll, 0, 1)
        px, py = x0 + t * dx, y0 + t * dy
        d = np.hypot(X - px, Y - py) + 1e-6
        z = z0 + (z1 - z0) * t - k * d
        take = z > best
        best = np.where(take, z, best)
        # the gradient: away from the ridge line, plus the fall along it
        fall = (z1 - z0) / ll
        gxi = -k * (X - px) / d + fall * dx * ((t > 0) & (t < 1))
        gyi = -k * (Y - py) / d + fall * dy * ((t > 0) & (t < 1))
        gx = np.where(take, gxi, gx)
        gy = np.where(take, gyi, gy)
        perp = np.where(take, d, perp)
        along = np.where(take, t * math.sqrt(ll) + x0 * 0.37, along)
    _TERRAIN[art] = (best, gx, gy, perp, along, SS)
    return _TERRAIN[art]


def slope_colour(lam, crest, rib, pink, high, bare):
    """A pixel of the valley walls by how squarely it faces the low sun (lam -1..1): dark rock with snow lying in
    patches and gullies, the high snow still pink in the sun (high 0..1), the valley in the twilight's blue."""
    lam = lam + 0.6 * (rib - 0.5)
    if (crest < 0.7 and lam < 0.2) or bare > 0.5 - 0.25 * high:
        return mix(ramp('yk_rock', 3.6 + 2.6 * max(0.0, lam)), ramp('yk_pink_sun', 2.0), 0.25 * high * max(0, lam))
    if lam > 0.4:
        return mix(ramp('yk_snow', 4.2), ramp('yk_pink_sun', 6.0 + 0.6 * rib), (0.65 + 0.3 * pink) * high)
    if lam > 0.0:
        return mix(ramp('yk_snow', 3.5), ramp('yk_pink_sun', 5.0 + 0.6 * rib), (0.4 + 0.25 * pink) * high)
    if lam > -0.4:
        return ramp('yk_snow', 2.7)
    return ramp('yk_snow', 2.0)


def terrain(im, art, pink):
    """The mountain slopes below the horizon, lit by the low sun from the left and a little from beyond."""
    h, gx, gy, perp, along, SS = terrain_field(art)
    hz = horizon(art)
    sx, sy = SUN
    norm = math.hypot(sx, sy)
    lam = -(gx * sx + gy * sy) / norm / np.maximum(np.hypot(gx, gy), 0.3)
    acc = np.zeros(h.shape + (3,))
    for j in range(h.shape[0]):
        for i in range(h.shape[1]):
            x, y = i / SS, j / SS
            rib = vnoise(along[j, i] * 1.0, perp[j, i] * 0.25, 2.2, 23)
            high = smoothstep((h[j, i] - 3.0) / 5.0)
            bare = vnoise(along[j, i] * 0.8 + 11, perp[j, i] * 0.7, 1.8, 29)
            acc[j, i] = arr(slope_colour(lam[j, i], perp[j, i], rib, pink, high, bare))
    px = acc.reshape(N, SS, N, SS, 3).mean(axis=(1, 3))
    for y in range(int(hz) - 1, N):
        for x in range(N):
            put(im, x, y, px[y, x])


def far_range(im, art, pink):
    h = horizon(art)
    for x in range(N):
        top, summit = range_crest(x, art)
        # the range's foot: the icefield reaches up into the valleys between the summits
        foot = h + 2.5 - 4.0 * smoothstep(abs(x - summit[0]) / 7.0) - 1.5 * vnoise(x * 1.0, 3.0, 2.5, 71)
        if not art:
            # on the face the low range's spurs run down over the icefield's far edge, so it has no straight line
            foot = h + 0.5 + 3.2 * (1 - smoothstep(abs(x - summit[0]) / 5.0)) + 1.4 * vnoise(x * 1.0, 7.0, 2.0, 73)
        for y in range(max(0, int(math.floor(top))), int(round(foot)) + 1):
            a = min(1.0, (y + 1) - top)
            c = peak_colour(x, y, top, summit, pink)
            # the far range hazes toward the sky's violet near the horizon
            c = mix(c, sky_colour(art, h - 1), 0.15 if art or not 8 <= x <= 56 else 0.4)
            put(im, x, y, c, a)


# ---- the plane: hand-drawn bank poses, flying right; letters only

# legend: R red tail, r its shade, C cream lit, c cream shade, o the belly's shade, W the wing's lit edge, w its
# underside, T teal stripe, G the single band of cabin glass, S skis, s struts, P the propeller's faint blur
LEGEND = {
    'R': ('yk_kaskawulsh_red', 6.8), 'r': ('yk_kaskawulsh_red', 4.2),
    'C': ('yk_kaskawulsh_cream', 7.0), 'c': ('yk_kaskawulsh_cream', 4.6),
    'W': ('yk_kaskawulsh_cream', 9.8), 'u': ('yk_kaskawulsh_cream', 3.4),
    'T': ('yk_kaskawulsh_teal', 5.4), 'G': ('yk_ice', 1.4),
    'S': ('yk_rock', 7.0), 's': ('yk_rock', 9.0),
}
PROP = ('yk_smoke', 9.4, 0.55)

# two bank poses, nose to the right, seen from the side and a little above. The high wing is a thin plank, 2 px
# with a dark underside line, lying along the top of the cabin at a gentle slant; as the plane banks away it settles
# flat along the cabin's top. Nothing crosses the body, so no pose makes a plus. The nose is rounded, with a small
# dark windscreen behind it and the propeller's blur just in front.
POSES = {
    'level': ['R.....................',
              'RR.....WWWWW..........',
              'RRR....uuWWWWWW.......',
              'RRR......uuCCCCCC.....',
              'RRRRCCCCCCCCCCCCCGGC..',
              'rrTTTTTTTTTTTTTTTTTCC.',
              '..cccccccccccccccccc..',
              '.............s...s....',
              '...........SSSSSSSS.S.'],
    'bank': ['R.....................',
             'RR....................',
             'RRR....WWWWWW.........',
             'RRR....uuuuWWWWWWC....',
             'RRRRCCCCCCCCCCCCCGGC..',
             'rrTTTTTTTTTTTTTTTTTCC.',
             '..cccccccccccccccccc..',
             '.............s...s....',
             '...........SSSSSSSS.S.'],
}
PROP_ROWS = (3, 7)                        # the propeller disc's faint blur, taller than the cowling

# the flight, by pose: the sprite's top-left corner moves 4 px a pose from just in at the left edge to gone at the
# right, rising as the plane banks away up the glacier; then the glacier is quiet
STEP = 4
FIRST_X = -15
LAST_POSE = 21


def bank_of(p):
    if p <= 6 or p >= 16:
        return 'level'
    return 'bank'


def plane_at(p, art):
    """(pose name, x, y) of the plane at pose p, or None when it is out of the picture."""
    if p > LAST_POSE:
        return None
    x = FIRST_X + STEP * p
    y0, y1 = (44, 28) if art else (46, 33)
    y = round(y0 + (y1 - y0) * smoothstep(p / LAST_POSE * 1.1))
    return bank_of(p), x, y


def draw_plane(im, p, art):
    at = plane_at(p, art)
    if at is None:
        return
    name, x0, y0 = at
    rows = POSES[name]
    # a soft dark-blue edge round the plane, so cream reads on white ice
    body = {(i, j) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in LEGEND}
    ring = {(i + di, j + dj) for i, j in body for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1))} - body
    for i, j in ring:
        put(im, x0 + i, y0 + j, ramp('yk_ice', 1.2), 0.45)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in LEGEND:
                put(im, x0 + i, y0 + j, ramp(*LEGEND[ch]))
    # the propeller: a faint pale disc seen edge-on at the nose, densest at the hub
    px = x0 + len(rows[0]) - 1
    hub = 5.0
    for j in range(PROP_ROWS[0], PROP_ROWS[1] + 1):
        a = PROP[2] * (1.0 if abs(j - hub) < 1.6 else 0.55)
        put(im, px, y0 + j, ramp(PROP[0], PROP[1]), a)


SHADOW_OFF = {True: (7, 12), False: (6, 9)}


def draw_shadow(im, p, art):
    """The plane's small soft shadow on the ice, below and to the right of it: a blurred lozenge, never its cross."""
    at = plane_at(p, art)
    if at is None:
        return
    _, x0, y0 = at
    cx, cy = x0 + 11 + SHADOW_OFF[art][0], y0 + 5 + SHADOW_OFF[art][1]
    for y in range(cy - 3, cy + 4):
        for x in range(cx - 9, cx + 10):
            if not (0 <= x < N and 0 <= y < N):
                continue
            dx, dy = (x - cx) / 7.0, (y - cy) / (1.6 + 0.6 * max(0.0, 1 - abs(x - cx - 1) / 3.0))
            a = 1 - smoothstep(math.hypot(dx, dy) - 0.35)
            if a > 0.05:
                im[y, x] *= 1 - 0.38 * round(a * 4) / 4


# ---- clouds: wisps that drift past a peak, thickening and thinning once a loop

WISPS = {
    True: [(52.0, 9.0, -9.0, 7.5, 2.4, 0.7, 0), (14.0, 12.0, 7.0, 6.0, 2.0, 0.6, 16)],
    False: [(62.0, 15.0, -5.0, 4.5, 2.0, 0.65, 0), (4.0, 17.0, 3.0, 4.0, 1.8, 0.55, 16)],
}


def wisps(im, p, art):
    """Each wisp: a soft long cloud centred at (x, y), drifting dx over the loop, half-lengths (rx, ry), its strength
    and the pose its life starts at. Its top is lumpy and its base flatter, broken with noise; it is pale lilac,
    lit pink from below, and it thickens and thins once a loop."""
    for x0, y0, dx, rx, ry, k, start in WISPS[art]:
        q = ((p - start) % BEATS) / BEATS
        env = math.sin(math.pi * q) ** 2
        cx = x0 + dx * q
        for x in range(int(cx - rx - 2), int(cx + rx + 3)):
            u = (x - cx) / rx
            if abs(u) >= 1.2:
                continue
            lump = vnoise((x - cx) * 1.0 + 30, 5.0, 2.2, 61)
            top = y0 - ry * (0.4 + 0.9 * lump) * (1 - u * u)
            base = y0 + ry * 0.5 * (1 - 0.5 * u * u)
            for y in range(int(top) - 1, int(base) + 2):
                if not (0 <= x < N and 0 <= y < N) or (not art and calm_zone(x, y)):
                    continue
                inside = min(y + 0.5 - top, base - (y + 0.5)) / 1.2
                a = smoothstep(inside + 0.5) * smoothstep((1.15 - abs(u)) / 0.5) * env * k
                if a > 0.04:
                    c = mix(ramp('yk_smoke', 9.0), ramp('yk_pink_sun', 7.6), 0.45 if y > y0 else 0.15)
                    put(im, x, y, c, round(a * 8) / 8)


# ---- the story

PINK = ((2, 10), (20, 30))            # the peaks' pink deepens while the plane crosses and eases back


def pink_at(p):
    return 0.6 * pk.hold(p, BEATS, *PINK)


_STILL = {}


def still_parts(art):
    """The scene without its light's swell, at no extra pink and at full: frames blend the two."""
    if art not in _STILL:
        out = []
        for pink in (0.0, 1.0):
            im = np.zeros((N, N, 3))
            sky(im, art)
            terrain(im, art, pink)
            col, cov, _ = glacier(art)
            im = im * (1 - cov[..., None]) + col * cov[..., None]
            far_range(im, art, pink)
            out.append(im)
        _STILL[art] = out
    return _STILL[art]


def still_scene(art, pink=0.0):
    a, b = still_parts(art)
    return a * (1 - pink) + b * pink


def frame_at(p, art):
    pink = round(pink_at(p) * 6) / 6          # in a few steps, so the light moves on the beat
    im = still_scene(art, pink)
    wisps(im, p, art)
    draw_shadow(im, p, art)
    draw_plane(im, p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'flight')


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'look':
    from PIL import Image
    out = os.path.expanduser('~/.cache/pixoo-designs/kaskawulsh-ski-plane/')
    os.makedirs(out, exist_ok=True)
    pose = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    ims = [np.clip(frame_at(pose, a), 0, 255).round().astype('uint8') for a in (False, True)]
    sheet = Image.new('RGB', (2 * 520 + 2 * 72 + 8, 520), (30, 30, 30))
    for i, a in enumerate(ims):
        sheet.paste(Image.fromarray(a).resize((512, 512), 0), (i * 520, 0))
        sheet.paste(Image.fromarray(a), (1040 + i * 72, 0))
        sheet.paste(Image.fromarray(a).resize((128, 128), 0), (1040, 80 + i * 136))
    sheet.save(out + 'look.png')
    for i, a in enumerate(ims):
        print('mean luma', ['face', 'art'][i], round(float((a.astype(float) @ [0.299, 0.587, 0.114]).mean()), 1))


if __name__ == '__main__' and len(sys.argv) == 1:
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'twilight': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
