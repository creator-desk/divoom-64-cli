"""miles-canyon: Miles Canyon, a design of the Yukon series.

The picture. Late winter at Miles Canyon on the Yukon River, near Whitehorse, at the low sun of a short day. We
look up the canyon from three quarters of the way up its walls: a deep, narrow gash of dark columnar basalt runs
away from us and bends right to a far end wall, where the rock and the sky behind it glow pink with the low sun.
Each wall is a heap of big irregular crag masses of basalt in three or four tones, lit faces warm rust and rose
from the low sun, shaded faces deep violet-grey, dark cracks between them and a few vertical fractures of unlike
length inside each: the left wall faces the low sun, the right one stands in shade. Thick caps of snow lie on the
level crag tops at different heights and along each rim's edge, with icicles under it in two places. At the foot
the river runs fast and open, jade-green and deepest in its middle, paler toward the banks, with pale riffles and
thin white water lines, the lit wall's rust wavering in it, between thick white and blue ice shelves that overhang
the water; it narrows and bends into the distance. Dark spruce line the rims, with a bare birch on each near rim.
High across the canyon a light suspension footbridge hangs between two plain posts: a thin dark deck, two cables
sagging above it from the posts' tops, and short hanger ticks below the cables. No crossbar, and no hanger crosses
a cable.

Something alive. The river's riffles run toward us; ice pans drift down it from the far bend, growing as they come
and turning slowly; frost smoke rises off the open water in the cold and drifts; a tiny walker in a red parka
crosses the bridge; a raven flies down the canyon under the bridge and out over the bottom of the picture; the pink
light on the canyon's far end warms and fades a little.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`pose_of`): of every three frames
two may change and the third holds, so there are 32 poses. Frame 0: the river running, the pans drifting, smoke on
the water, the bridge empty. The pink light on the far end warms (GLOW); the walker steps out from behind the near
left wall and crosses the bridge, moving once a beat through a half-way blend (WALK); while the walker is over the
middle a raven comes down the canyon from the far bend, under the bridge, and out over the bottom of the picture
(RAVEN_PATH). The walker goes behind the near right wall, the light fades back, and everything is as in frame 0.
The riffles move three of their periods a loop; each pan travels the river in three loops, with three pans of the
same shape a third of the way apart, so the pans at the loop's end stand where the pans at its start stood.

How it is drawn. The canyon is a corridor in perspective, in units of the eye's height above the water: each
pixel's ray is walked up the canyon from near to far (`geometry`) until it meets a wall, the water or the far end
wall, so each wall pixel knows its depth and height. The walls' outlines come from masses along their depth (each
its own jut and rim height); inside them the crags (after montmorency_falls.py) are cells around seeds laid along
each wall's depth and height, large near and small far, each pixel belonging to its nearest seed in a noise-warped
panel space, with snow only on a crag's level top. The water is a riffle pattern in the river's own depth and
width, moving toward us; the ice pans are small broken sheets laid flat on that plane, drawn as polygons, white on
top with a blue edge toward us. The frost smoke is the kit's veil, each pixel thickening and thinning once a loop.
The walker and the raven are fixed hand-drawn sprites, never rotated.

The face. The clock and the date sit on the still blue twilight sky in pale lilac-white and pink. The horizon lies
at row 36; the rims and trees stay below row 26 at x 12-52 (the near rims rise higher only in the side columns), the
cable runs at row 25 or below, and everything that moves (water, pans, smoke, raven, walker, the far end's light) is
at row 28 or below between x 10 and 54. The art version raises the horizon to row 30 and the rims higher, so the
walls drop further and the river is longer, under a few stars.

The yk_miles_ ramps are this picture's share of the Yukon series' light (blue polar twilight, pink low sun on snow):
the basalt in shade, the basalt where the low sun reaches it, the jade river, and the pink haze of the far end.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'miles-canyon'
FRAMES, SPEED = 48, 200
META = {"title": "Miles Canyon", "category": "nature",
        "description": "The jade-green Yukon River runs fast between snowy basalt walls and shelves of ice in Miles "
                       "Canyon, ice pans drifting, a footbridge high across. #yukon #canyon #pixelart"}
TEXT = ('#FAF8FF', '#FFDCE6')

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
    # columnar basalt in shade: charcoal, purple-grey
    'yk_miles_basalt': pk.make_ramp(['#16163A', '#26264C', '#38345A', '#4E446C', '#685A80', '#8A7A9A']),
    # basalt where the low sun reaches it: rust-brown to a warm rose
    'yk_miles_rust': pk.make_ramp(['#24142C', '#442034', '#6A3238', '#90483C', '#B6644A', '#D88A66', '#F4B892']),
    # the river: deep jade pools to pale green riffles
    'yk_miles_river': pk.make_ramp(['#03201E', '#053A34', '#08584A', '#0E7A5E', '#1CA174', '#4CC890', '#A6EEC4',
                                    '#E6FFF0']),
    # the far end's pink haze over rock and snow
    'yk_miles_haze': pk.make_ramp(['#3A2A64', '#5E3E7C', '#8C5488', '#C07494', '#E89CA4', '#FFC6B8']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def pose_of(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


POSES = pose_of(FRAMES - 1) + 1          # 32 poses a loop


def warm_snow(level):
    """Snow in warm light, from the lake's lilac through the low sun's rose to a pale amber: never olive (from
    aurora_tent.py)."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


# ---- polygons with smooth edges (as in aurora_tent.py)

SS = 4
_G = (np.arange(N * SS) + 0.5) / SS


def cover(pts):
    """How much of each pixel the polygon pts [(x, y)] covers, as an N x N array."""
    px, py = np.meshgrid(_G, _G)
    inside = np.zeros(px.shape, bool)
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        if y0 == y1:
            continue
        cross = ((y0 <= py) & (py < y1)) | ((y1 <= py) & (py < y0))
        xi = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
        inside ^= cross & (px < xi)
    return inside.reshape(N, SS, N, SS).mean(axis=(1, 3))


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


# ---- the canyon in perspective

DFAR = 6.0           # the depth scale of the far bend's end wall
VX = 32.0            # the vanishing point's column
FZ = 40.0            # depth along the river: c = FZ / d
QK = 6.4             # columns a doubling of depth holds, over ln 2: q = QK ln d
SETBACK = 0.02       # how far the upper colonnade stands back from the lower


def ctr(c):
    """The canyon's middle across, at depth c: straight near us, bending right toward the far end."""
    return 0.05 * max(0.0, c - 0.6) ** 2 - 0.05 * max(0.0, 1.6 - c) ** 2


def layout(art):
    """The eye looks up the canyon from three quarters of the way up its walls. Units: the eye's height above the
    water. hz: the horizon's row; w0: the walls' half-width; t0: the rims' height."""
    if art:
        return dict(art=True, hz=30, w0=0.667, t0=1.48, near_t=0.30)
    return dict(art=False, hz=36, w0=0.667, t0=1.31, near_t=0.26)


def _masses(side):
    """The crag masses along one wall, in q: (q0, q1, jut, rise, ledge depth, material, tone, seed). The
    sunlit left wall is mostly rust-brown, the shaded right one charcoal and purple-grey."""
    rnd = random.Random(500 + side)
    if side < 0:
        mats = [('rust', 3.2), ('purple', 3.4), ('rust', 2.6), ('rust', 3.6), ('charcoal', 2.4), ('rust', 3.0),
                ('purple', 3.0), ('rust', 2.8)]
    else:
        mats = [('charcoal', 2.6), ('purple', 3.4), ('rust', 2.8), ('charcoal', 2.2), ('purple', 3.0),
                ('charcoal', 2.8), ('rust', 3.2), ('purple', 3.6)]
    out = []
    q = 9.0
    i = 0
    while q < 42:
        w = rnd.uniform(4.0, 7.5)
        ledge = rnd.uniform(0.18, 0.34)
        out.append((q, q + w, rnd.uniform(-0.14, 0.1), rnd.uniform(-0.1, 0.1), ledge,
                    mats[i % len(mats)][0], mats[i % len(mats)][1], rnd.randint(0, 999)))
        q += w
        i += 1
    return out


MASSES = {-1: _masses(-1), 1: _masses(1)}


def mass_at(side, q):
    for m in MASSES[side]:
        if m[0] <= q < m[1]:
            return m
    return MASSES[side][-1]


def wall_at(L, side, d):
    """A wall's half-width W, rim height T, the top of its lower colonnade Y1, and the mass, at depth scale d."""
    q = QK * math.log(d)
    m = mass_at(side, q)
    q0, q1, jut, rise, ledge, mat, tone, seed = m
    w = L['w0'] + jut
    near = smoothstep((d - 33) / 14)                   # the near walls rise high in the side columns
    t = L['t0'] + rise + L['near_t'] * near * (0.7 + 0.3 * noise(int(q0), 1, seed))
    qq = q + 0.45 * (vnoise(q * 1.3, 0, 1.0, seed) - 0.5)
    ci = math.floor(qq)
    y1 = t * (1 - ledge) + 0.07 * t * (noise(ci, 4, seed) - 0.5) + 0.06 * t * (qq - q0) / max(1.0, q1 - q0)
    t -= 0.06 * noise(ci, 6, seed) * smoothstep((d - 12) / 10)          # broken column tops along the rim
    if not L['art'] and w * d < 20.5:                     # on the face, the rims stay below the clock's space
        t = min(t, 1 + (L['hz'] - 26.4) / d)
    return w, t, y1, m


def far_top(L):
    return L['t0'] - 0.04


_GEO = {}


def geometry(L):
    """What each pixel sees, found by walking its ray up the canyon from near to far: kind (0 sky, 1 left wall,
    2 right wall, 3 water or shelf, 4 the far end wall), the depth scale d where it hits, the point's across-place
    X and height Y, and the face it hits (0 side, 1 a ledge's top, 2 an end facing us)."""
    if L['art'] in _GEO:
        return _GEO[L['art']]
    hz = L['hz']
    xs = (np.arange(N) + 0.5)[None, :].repeat(N, 0)
    ys = (np.arange(N) + 0.5)[:, None].repeat(N, 1)
    kind = np.zeros((N, N), int)
    D = np.zeros((N, N))
    HX = np.zeros((N, N))
    HY = np.zeros((N, N))
    FACE = np.zeros((N, N), int)
    open_ = np.ones((N, N), bool)
    prev = None
    d = 420.0
    while d > DFAR:
        X = (xs - VX) / d - ctr(FZ / d)
        Y = 1 - (ys - hz) / d
        rock = {}
        for side in (-1, 1):
            w, t, y1, _ = wall_at(L, side, d)
            lat = np.where(Y > y1, w + SETBACK, w)
            rock[side] = (X * side >= lat) & (Y >= 0) & (Y <= t)
        floor = Y < 0
        for code, hit in ((1, rock[-1]), (2, rock[1]), (3, floor & ~rock[-1] & ~rock[1])):
            new = hit & open_
            if new.any():
                kind[new], D[new], HX[new], HY[new] = code, d, X[new], Y[new]
                if prev is not None and code < 3:
                    side = -1 if code == 1 else 1
                    pw, pt, py1, pm = prev[side]
                    pX, pY = prev['X'] * side, prev['Y']
                    _, _, y1, m = wall_at(L, side, d)
                    up = Y > y1
                    ledge = (pY > py1) & (pm is m)
                    face = np.where(up, np.where(pX < pw + SETBACK, 0, 2),
                                    np.where(pX < pw, 0, np.where(ledge, 1, 2)))
                    FACE[new] = face[new]
                open_ &= ~new
        prev = {-1: wall_at(L, -1, d), 1: wall_at(L, 1, d), 'X': X, 'Y': Y}
        d *= 0.992
    X = (xs - VX) / DFAR - ctr(FZ / DFAR)
    Y = 1 - (ys - hz) / DFAR
    far = open_ & (Y <= far_top(L)) & (Y >= 0)
    kind[far], D[far], HX[far], HY[far] = 4, DFAR, X[far], Y[far]
    fl = open_ & (Y < 0)
    kind[fl], D[fl] = 3, ys[fl] - hz
    HX[fl] = (xs[fl] - VX) / D[fl] - np.array([ctr(FZ / v) for v in D[fl]])
    floor = kind == 3
    D[floor] = ys[floor] - hz
    HX[floor] = (xs[floor] - VX) / D[floor] - np.array([ctr(FZ / v) for v in D[floor]])
    _GEO[L['art']] = (kind, D, HX, HY, FACE)
    return _GEO[L['art']]


# ---- the sky and the far hills

def sky_stops(art):
    t = lambda s: ramp('yk_twilight', s)
    if art:
        return [(0, t(5.3)), (8, t(5.7)), (16, t(6.0)), (21, t(6.3)), (25, t(6.1)), (28, t(6.8)), (30, t(7.4)),
                (63, t(7.4))]
    return [(0, t(5.1)), (8, t(5.35)), (16, t(5.55)), (22, t(5.7)), (25, t(5.85)), (28, t(6.0)), (31, t(6.6)),
            (34, t(7.2)), (36, t(7.8)), (63, t(7.8))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


STARS = [(3, 2, .7), (12, 5, .5), (21, 1, .6), (29, 6, .45), (38, 2, .6), (46, 7, .4), (53, 1, .65), (60, 5, .5),
         (25, 11, .35), (40, 12, .3)]


def sky(im, L):
    art, hz = L['art'], L['hz']
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    # the low sun's glow beyond the far bend, a little right: broad and soft, no disc
    for y in range(hz - 14, hz + 2):
        for x in range(N):
            g = math.exp(-((x - 37) / 16.0) ** 2) * smoothstep((y - (hz - 13)) / 11.0)
            if not art and 12 <= x <= 52:
                g *= smoothstep((y - 24.0) / 3.0)
            put(im, x, y, ramp('yk_pink_sun', 3.2 + 1.6 * smoothstep((y - hz + 6) / 6)), 0.65 * g)
    if art:
        for x, y, a in STARS:
            put(im, x, y, '#E8ECFF', a)


def hills(im, L):
    """Low snowy hills beyond the far bend on the horizon, rose on their tops, hazed blue-violet."""
    hz = L['hz']
    for x in range(N):
        h = 0.8 + 1.4 * vnoise(x, 0, 7.0, 61) + 1.0 * vnoise(x, 1, 3.0, 62)
        top = hz - h
        for y in range(int(top), hz + 1):
            a = max(0.0, min(1.0, y + 1 - top))
            c = mix(ramp('yk_miles_haze', 4.6 - 0.8 * (y - top)), ramp('yk_twilight', 5.6), 0.35)
            put(im, x, y, c, a)


# ---- trees on the rims, seen from below the rims: only their tops show over the rock

def far_spruce(im, cx, foot, height, width, seed, haze=0.0):
    for y in range(int(foot - height), int(foot) + 1):
        t = (y - (foot - height)) / max(1.0, height)
        w = width * (0.15 + 0.85 * t) * (0.8 + 0.4 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if a <= 0:
                continue
            s = 2.0 + 0.8 * (noise(x, y, seed) - 0.5) - 0.5 * t
            put(im, x, y, mix(ramp('yk_spruce', s), ramp('yk_miles_haze', 2.6), haze), a)
            if x + 0.5 > cx and noise(x, y, seed + 3) > 0.6 and y % 2 == seed % 2:
                put(im, x, y, mix(warm_snow(0.3), ramp('yk_miles_haze', 4.0), haze), 0.6 * a)


def tall_spruce(im, cx, foot, height, width, seed, lit_side=1):
    """A near spruce on the rim at the panel's edge (after aurora_tent.py): a narrow spire whose boughs hang in uneven
    clumps, the low sun's pink on its sun side, and lumps of snow on bough tops."""
    top = foot - height
    widths = {}
    for y in range(int(top), int(foot) + 1):
        t = (y - top) / height
        clump = vnoise(0, y, 2.3, seed) * 0.7 + 0.3 * noise(y, seed, 62)
        club = 0.9 * math.exp(-((y - top - 2.5) / 1.6) ** 2)
        base = width * (0.08 + 0.92 * t ** 0.9)
        wl = base * (0.45 + 0.8 * clump) + club
        wr = base * (0.45 + 0.8 * vnoise(1, y, 2.1, seed + 9)) + club
        widths[y] = (wl, wr)
    for y, (wl, wr) in widths.items():
        for x in range(int(cx - wl - 1), int(cx + wr + 2)):
            dx = x + 0.5 - cx
            w = wl if dx < 0 else wr
            a = max(0.0, min(1.0, w + 0.5 - abs(dx)))
            if a <= 0:
                continue
            s = 1.9 + 0.8 * (noise(x, y, seed) - 0.5) - 0.6 * (y - top) / height
            put(im, x, y, ramp('yk_spruce', s), a)
            if abs(dx) > w - 1.0 and dx * lit_side > 0:
                put(im, x, y, ramp('yk_pink_sun', 1.6), 0.45 * a)
        above = widths.get(y - 1, (0, 0))
        for x in range(int(cx - wl), int(cx + wr) + 1):
            dx = x + 0.5 - cx
            if abs(dx) > (above[0] if dx < 0 else above[1]) + 0.6 and abs(dx) < (wl if dx < 0 else wr) - 0.2:
                if noise(x, y, seed + 5) > 0.45:
                    put(im, x, y, warm_snow(0.4) if dx * lit_side > 0 else ramp('yk_snow', 4.4), 0.8)


def birch(im, cx, foot, height, seed):
    """A bare birch: a pale trunk with a few dark marks under a soft haze of fine twigs, no separate twigs."""
    top = foot - height
    for y in range(int(top), int(top + height * 0.6)):
        for x in range(int(cx) - 3, int(cx) + 4):
            r = math.hypot((x + 0.5 - cx) / 2.4, (y + 0.5 - top - height * 0.28) / (height * 0.3))
            a = 0.5 * smoothstep((1 - r) / 0.5) * (0.6 + 0.4 * vnoise(x, y, 1.5, seed))
            put(im, x, y, ramp('yk_miles_haze', 1.4), a)
    for y in range(int(top + 2), int(foot) + 1):
        c = warm_snow(0.6) if noise(int(cx), y, seed) > 0.25 else ramp('yk_miles_basalt', 1.0)
        put(im, int(cx), y, c)


def rim_row(L, side, d):
    w, t, _, _ = wall_at(L, side, d)
    return L['hz'] + (1 - t) * d, w


def trees(im, L):
    """Stands of spruce set back from both rims, small along the far rims (their tops held below row 26 between the
    side columns on the face), and on the near rims at the panel's sides two tall spruce and a birch."""
    art = L['art']
    rnd = random.Random(90)
    stands = []
    for side in (-1, 1):
        d = DFAR + 1.0
        while d < 60:
            foot, w = rim_row(L, side, d)
            X = w + 0.02 + 0.14 * rnd.random()
            x = VX + side * X * d
            h = (0.16 + 0.12 * rnd.random()) * d * (0.5 + vnoise(d, side, 3.0, 91))
            stands.append((d, x, foot + 0.04 * d, h, rnd.randint(0, 999)))
            d *= 1.025 + 0.04 * rnd.random()
    for d, x, foot, h, sd in sorted(stands, key=lambda t: t[0]):
        if not (-3 <= x <= 66):
            continue
        top = foot - h
        if not art and 10 <= x <= 54:
            top = max(top, 26.4)
        if foot - top < 1.0:
            continue
        haze = 0.55 * (1 - smoothstep((d - DFAR) / 26))
        far_spruce(im, x, foot, foot - top, 0.45 + 0.14 * (foot - top), sd, haze=haze)
    kind = geometry(L)[0]

    def top_rock(x):
        return next(y for y in range(N) if kind[y, x] != 0)
    lf, rf = top_rock(2), top_rock(61)
    birch(im, 5.5, top_rock(5) + 1, 11 + (3 if art else 0), 95)
    birch(im, 59.0, top_rock(59) + 1, 10 + (3 if art else 0), 96)
    tall_spruce(im, 2.5, lf + 3, lf + 3, 4.4, 7, lit_side=1)
    tall_spruce(im, 61.5, rf + 3, rf + 1, 4.0, 3, lit_side=-1)


# ---- the walls: crag masses of basalt (after montmorency_falls.py)

_CRAGS = {}


def crags(L):
    """The crag masses of both walls: seeds laid along each wall's depth and height, so they are large near and small
    far, and each wall pixel belongs to its nearest seed (measured in a noise-warped panel space). Returns the cell
    map (N x N, -1 off the walls) and the seeds: (x, y, side, d, material, tone, snowy, seed, fractures)."""
    if L['art'] in _CRAGS:
        return _CRAGS[L['art']]
    kind, D = geometry(L)[:2]
    hz = L['hz']
    rnd = random.Random(700)
    seeds = []
    mats = {-1: ['rust', 'rose', 'rust', 'violet', 'rust', 'rose', 'charcoal'],
            1: ['violet', 'charcoal', 'violet', 'rose', 'charcoal', 'violet']}
    for side in (-1, 1):
        q = QK * math.log(DFAR) + 0.5
        k = 0
        while q < 30:
            d = math.exp(q / QK)
            w, t, _, _ = wall_at(L, side, d)
            tiers = 3 if d < 14 else 4
            off = rnd.random()
            for j in range(tiers):
                h = (j + 0.25 + 0.5 * off + 0.3 * (rnd.random() - 0.5)) / tiers
                Y = t * (1 - min(0.97, h))
                x = VX + side * (w + ctr(FZ / d)) * d
                y = hz + (1 - Y) * d
                if -8 <= x <= N + 8 and y < N + 6:
                    ms = mats[side]
                    nf = rnd.randint(1, 2)
                    fr = [(rnd.uniform(-0.45, 0.45), rnd.uniform(0.1, 0.5), rnd.uniform(0.55, 1.0))
                          for _ in range(nf)]
                    seeds.append((x, y, side, d, ms[(k + j) % len(ms)], rnd.uniform(-0.5, 0.5),
                                  rnd.random() < 0.62, rnd.randint(0, 999), fr))
                k += 1
            q += rnd.uniform(1.6, 2.5)
    cell = -np.ones((N, N), int)
    sx = np.array([s[0] for s in seeds])
    sy = np.array([s[1] for s in seeds])
    sside = np.array([s[2] for s in seeds])
    for y in range(N):
        for x in range(N):
            kk = kind[y, x]
            if kk not in (1, 2):
                continue
            side = -1 if kk == 1 else 1
            sc = max(1.0, D[y, x] / 22.0)
            wx = 2.6 * sc * (vnoise(x, y, 4.0 * sc, 720) - 0.5)
            wy = 2.0 * sc * (vnoise(x, y, 4.0 * sc, 721) - 0.5)
            dd = ((x + wx - sx) / 1.0) ** 2 + ((y + wy - sy) / 1.25) ** 2
            dd = np.where(sside == side, dd, 1e9)
            cell[y, x] = int(np.argmin(dd))
    _CRAGS[L['art']] = (cell, seeds)
    return _CRAGS[L['art']]


def wall_colour(L, x, y, glow):
    """A wall pixel in its crag: a lit face of warm rust or rose from the low sun, a shaded face of deep violet-grey,
    a thick cap of snow on most crags' tops, a dark crack under each crag and between some, and a few vertical
    fractures of unlike length inside it. The left wall faces the low sun; the right one stands in shade."""
    cell, seeds = crags(L)
    kind, D = geometry(L)[:2]
    i = cell[y, x]
    sx, sy, side, sd, mat, tone, snowy, seed, fr = seeds[i]
    d = D[y, x]

    def same(xx, yy):
        return 0 <= xx < N and 0 <= yy < N and cell[yy, xx] == i
    dt = 0
    while dt < 30 and same(x, y - dt - 1):
        dt += 1
    db = 0
    while db < 30 and same(x, y + db + 1):
        db += 1
    height = dt + db + 1
    open_above = y - dt - 1 < 0 or kind[y - dt - 1, x] == 0 or cell[y - dt - 1, x] != i
    far = 1 - smoothstep((d - DFAR) / 26.0)
    deep = 0.7 * smoothstep((y - L['hz'] - 2) / 24.0)              # lower in the canyon, further from the sun
    cap = 1 if d < 16 else (2 if d < 32 else 3)
    if side < 0:
        snow_c = warm_snow(0.55 + 0.25 * noise(x, i, 3) - 0.2 * deep)
    else:
        snow_c = ramp('yk_snow', 5.6 + 0.6 * noise(x, i, 3) - 0.8 * deep)
    haze = lambda c: mix(c, ramp('yk_miles_haze', 4.4 + 0.8 * glow), 0.55 * far)
    def top_of(xx):
        if not same(xx, y):
            return None
        yy = y
        while same(xx, yy - 1):
            yy -= 1
        return yy
    ty = y - dt
    tl, tr = top_of(x - 1), top_of(x + 1)
    flat = all(v is None or v == ty for v in (tl, tr))     # snow lies only where the top is level
    if open_above and dt < cap and snowy and height > cap + 1 and flat:
        return haze(snow_c)
    # the crag's lit flank faces the canyon's middle and the low sun up it; its other flank is in shade
    rel = (x + 0.5 - sx) * (-side) + 1.6 * (vnoise(x * 0.7, y * 0.3, 2.0, seed) - 0.5)
    lit_side = rel > -0.5
    top = dt <= (cap if snowy else 0)
    s = 4.7 + tone - 1.0 * smoothstep(dt / max(3.0, height))
    if mat == 'rust':
        lit = ramp('yk_miles_rust', s + 2.4 - 1.4 * deep)
    elif mat == 'rose':
        lit = mix(ramp('yk_miles_rust', s + 2.6 - 1.4 * deep), ramp('yk_miles_haze', s + 1.6), 0.45)
    elif mat == 'violet':
        lit = ramp('yk_miles_haze', s + 0.6 - 1.2 * deep)
    else:
        lit = ramp('yk_miles_basalt', s + 1.4 - 1.0 * deep)
    shade_c = mix(ramp('yk_miles_basalt', s + 0.2 - 0.8 * deep), ramp('yk_snow', 3.0), 0.25)
    if side > 0:
        lit = mix(lit, shade_c, 0.35)
    c = lit if lit_side else shade_c
    if dt == 0 and open_above and not top:
        c = mix(c, warm_snow(0.8) if side < 0 else ramp('yk_snow', 5.0), 0.45)   # a lit edge on its top
    for off, a, b in fr:                                      # a few vertical fractures, of unlike length
        fx = int(round(sx + off * max(3.0, d / 5.0)))
        if x == fx and a * height <= dt <= b * height:
            c = mix(c, ramp('yk_miles_basalt', 0.8), 0.6)
    below = y + 1 < N and kind[y + 1, x] in (1, 2) and cell[y + 1, x] != i
    beside = any(0 <= x + dx < N and kind[y, x + dx] in (1, 2) and cell[y, x + dx] != i for dx in (-1, 1))
    if below or (beside and vnoise(i, y * 0.3, 1.0, 7) > 0.65):
        c = ramp('yk_miles_basalt', 0.4)                        # the crack under or beside the crag
    return haze(c)


def far_colour(L, x, y, X, Y, glow):
    """The far bend's end wall, facing us and lit pink-gold by the low sun: a few crags, snow on its top."""
    t = far_top(L)
    h = (t - Y) / t
    n = vnoise(x * 0.6, y * 0.5, 2.0, 300)
    lit = smoothstep((0.95 - h) / 0.7)
    c = mix(ramp('yk_miles_haze', 3.4 + 1.2 * n), ramp('yk_window', 4.6 + 0.6 * n), 0.25 * lit)
    c = mix(c, ramp('yk_miles_haze', 5.4 + 0.6 * glow), 0.45 * lit + 0.15 * glow)
    if n < 0.25:
        c = mix(c, ramp('yk_miles_basalt', 3.0), 0.4)
    if h < 0.12:
        c = warm_snow(0.75 + 0.25 * glow)
    return c


def shelf_w(c, side):
    """The width of the ice shelf along a bank at depth c (eye heights), broken along its edge."""
    seed = 31 if side < 0 else 37
    w = 0.13 + 0.12 * vnoise(c * 3.0, 0, 1.0, seed) + 0.06 * vnoise(c * 9.0, 1, 1.0, seed + 1)
    return w * (1.1 if side < 0 else 1.0)


def bank(L, d, side):
    return wall_at(L, side, d)[0]


def floor_static(L, x, y, d, X):
    """The ice shelves along both banks, thick and overhanging the water: snow on top, white and blue ice along the
    edge. A colour, or None for open water."""
    c = FZ / d
    wl, wr = bank(L, d, -1) - shelf_w(c, -1), bank(L, d, 1) - shelf_w(c, 1)
    if -wl <= X <= wr:
        return None
    side = -1 if X < 0 else 1
    edge = (abs(X) - (wl if side < 0 else wr)) * d
    foot = (bank(L, d, side) - abs(X)) * d
    if side < 0:
        top = warm_snow(0.45 + 0.35 * vnoise(x, y, 2.0, 80))
    else:
        top = ramp('yk_snow', 5.6 + 1.0 * vnoise(x, y, 2.0, 81))
    if 2.5 < edge and vnoise(c * 14.0, X * 30.0, 1.0, 82) > 0.7:
        top = mix(top, ramp('yk_ice', 4.4), 0.55)               # clear blue ice showing through the snow
    if foot < 1.3:
        top = mix(top, ramp('yk_snow', 3.2), 0.6)               # blue shade at the wall's foot
    thick = 1.0 + 1.2 * smoothstep((d - 12) / 16)
    if edge < thick:
        top = ramp('yk_ice', 4.9) if edge > thick - 0.8 else ramp('yk_ice', 3.6)   # the white lip, its blue face
    far = 1 - smoothstep((d - DFAR) / 26.0)
    return mix(top, ramp('yk_miles_haze', 4.6), 0.45 * far)


def cornice(im, L, kind):
    """A lip of snow along each rim's edge where the rock meets the sky, with icicles under it in two places."""
    for x in range(N):
        for y in range(1, N):
            if kind[y, x] in (1, 2, 4) and kind[y - 1, x] == 0:
                side = -1 if x < VX else 1
                put(im, x, y, warm_snow(0.8) if side < 0 else ramp('yk_snow', 6.0), 0.95)
                if kind[min(N - 1, y + 1), x] in (1, 2) and noise(x, 0, 77) > 0.4:
                    put(im, x, y + 1, warm_snow(0.6) if side < 0 else ramp('yk_snow', 5.0), 0.75)
                break
    for x, ln in ((4, 3), (5, 2), (59, 3)):
        for y in range(1, N):
            if kind[y, x] in (1, 2) and kind[y - 1, x] == 0:
                for j in range(ln):
                    put(im, x, y + 2 + j, ramp('yk_ice', 4.8 - 2.0 * j / ln), 0.9 if j < ln - 1 else 0.5)
                break


# ---- the footbridge

def bridge_geom(L):
    if L['art']:
        B = dict(x0=7, x1=56, top=15.0, sag1=7.0, sag2=5.0, deck=25.0, deck_sag=2.0)
    else:
        B = dict(x0=7, x1=56, top=25.0, sag1=6.0, sag2=4.5, deck=34.0, deck_sag=2.0)
    # the bridge's depth: just nearer than the walls its posts stand against, so that rock nearer still hides its ends
    kind, D = geometry(L)[:2]
    row = int(B['deck']) - 2
    B['d'] = max(D[row, B['x0']], D[row, B['x1']]) + 0.5
    return B


def arch(u):
    return 1 - (2 * u - 1) ** 2


def _sag(B, x, base, sag):
    u = (x - B['x0']) / (B['x1'] - B['x0'])
    return base + sag * arch(max(0.0, min(1.0, u)))


def deck_row(B, x):
    return _sag(B, x, B['deck'], B['deck_sag'])


def bridge_layer(L):
    """A light suspension footbridge, seen from below and in front: a thin dark deck, two cables sagging above it from
    the tops of two plain posts (the near cable deeper), and short hanger ticks below the cables that touch
    neither cable. No crossbar, so nothing crosses. Rock nearer than the bridge hides its ends."""
    B = bridge_geom(L)
    kind, D, _, _, _ = geometry(L)
    out = []

    def aa_line(im, yfun, colour, strength, xs):
        for x in xs:
            yy = yfun(x + 0.5)
            y = int(math.floor(yy))
            f = yy - y
            put(im, x, y, colour, strength * (1 - f) + 0.1)
            if f > 0.25:
                put(im, x, y + 1, colour, strength * f)
    for ground in (0.0, 255.0):
        im = np.full((N, N, 3), ground)
        x0, x1 = B['x0'], B['x1']
        dark = ramp('yk_wood', 0.6)
        aa_line(im, lambda x: deck_row(B, x), dark, 0.95, range(x0 - 4, x1 + 5))
        aa_line(im, lambda x: _sag(B, x, B['top'], B['sag1']), dark, 0.85, range(x0 + 1, x1 + 1))
        aa_line(im, lambda x: _sag(B, x, B['top'], B['sag2']), ramp('yk_wood', 1.2), 0.6, range(x0 + 1, x1 + 1))
        for x in range(x0 + 6, x1 - 4, 9):                    # hangers: short ticks hung below the lower cable
            c2 = _sag(B, x + 0.5, B['top'], B['sag1'])
            dk = deck_row(B, x + 0.5)
            y = int(math.floor(c2)) + 2
            while y < dk - 1.2 and y < c2 + 4:
                put(im, x, y, dark, 0.4)
                y += 1
        for tx in (x0, x1):
            foot = int(deck_row(B, tx + 0.5)) + 1
            for y in range(int(B['top']), foot + 1):
                put(im, tx, y, ramp('yk_wood', 1.0))
            put(im, tx, int(B['top']) - 1, warm_snow(0.7))
        out.append(im)
    black, white = out
    cov = np.clip(1 - (white - black).mean(axis=2, keepdims=True) / 255.0, 0, 1)
    hidden = ((kind != 0) & (D > B['d']))[:, :, None]
    cov = np.where(hidden, 0.0, cov)
    col = np.where(cov > 1e-3, black / np.maximum(cov, 1e-3), 0)
    return col, cov


# ---- still pictures

_STILL = {}


def still(art, glow):
    key = (art, glow)
    if key not in _STILL:
        L = layout(art)
        kind, D, HX, HY, FACE = geometry(L)
        im = np.zeros((N, N, 3))
        sky(im, L)
        hills(im, L)
        trees(im, L)
        water = {}
        for y in range(N):
            for x in range(N):
                k = kind[y, x]
                if k in (1, 2):
                    put(im, x, y, wall_colour(L, x, y, glow))
                elif k == 4:
                    put(im, x, y, far_colour(L, x, y, HX[y, x], HY[y, x], glow))
                elif k == 3:
                    c = floor_static(L, x, y, D[y, x], HX[y, x])
                    if c is None:
                        water[(x, y)] = (D[y, x], HX[y, x])
                    else:
                        put(im, x, y, c)
        cornice(im, L, kind)
        _STILL[key] = (im, water)
    return _STILL[key]


# ---- the river

def water_colour(L, x, y, d, X, p, glow):
    """Open water at depth scale d and across-place X, pose p: jade, darkest and deepest in the middle, paler toward the
    banks; pale riffles and thin white water lines running toward us (three of their periods a loop); the lit left
    wall's rust wavering in it along that bank; a dark line where the ice shelves overhang; the far end's pink in its
    sheen."""
    c = FZ / d
    t = p / POSES
    wl, wr = bank(L, d, -1) - shelf_w(c, -1), bank(L, d, 1) - shelf_w(c, 1)
    v = (X + wl) / (wl + wr)                                # 0 at the left shelf .. 1 at the right
    el, er = (X + wl) * d, (wr - X) * d                     # pixels from each shelf's edge
    rows_per = d * d / FZ
    detail = smoothstep((rows_per * 0.3 - 1.0) / 2.5)
    ph1 = 1.2 * vnoise(X * 14.0, 0, 1.0, 140)
    ph2 = 1.0 * vnoise(X * 26.0, 1, 1.0, 141)
    r1 = math.cos(2 * math.pi * (c / 0.32 + 3 * t + ph1))
    r2 = math.cos(2 * math.pi * (c / 0.16 + 6 * t + ph2))
    strand = vnoise(X * 24.0, 2, 1.0, 142)
    mid = 1 - abs(2 * v - 1)                                # 1 in the channel's middle
    s = 6.2 - 2.0 * mid ** 0.8 + 0.6 * (vnoise(X * 5.0, c * 2.0, 1.0, 143) - 0.5)
    s += detail * (0.3 * r1 + 0.12 * r2) * (0.3 + 0.9 * strand)
    far = 1 - smoothstep((d - DFAR) / 16.0)
    s += 0.6 * far
    col = ramp('yk_miles_river', s)
    line = smoothstep((vnoise(X * 40.0, 3, 1.0, 144) - 0.72) / 0.1)       # thin white water lines along the flow
    run = 0.5 + 0.5 * math.cos(2 * math.pi * (c / 0.9 + 3 * t + 2.0 * vnoise(X * 40.0, 4, 1.0, 145)))
    if detail > 0.2 and line > 0 and run > 0.35:
        col = mix(col, ramp('yk_miles_river', 6.8), 0.6 * line * detail * smoothstep((run - 0.35) / 0.3))
    refl = smoothstep((0.38 - v) / 0.3) * (0.6 + 0.2 * r1)   # the lit left wall, wavering along its bank
    col = mix(col, ramp('yk_miles_rust', 4.6), 0.45 * refl)
    if min(el, er) < 1.0:
        col = mix(col, ramp('yk_miles_river', 0.6), 0.7)        # the shadow under the overhanging ice
    return mix(col, ramp('yk_miles_haze', 4.2 + glow), (0.3 + 0.12 * glow) * far)


# ---- ice pans

LOOPS = 3                               # loops a pan takes to come down the river
PANS = [  # (across-place, first place along the river 0..1/LOOPS, size, seed)
    (-0.12, 0.00, 1.00, 1),
    (0.14, 0.15, 0.85, 2),
]


def pan_shape(seed, size):
    rnd = random.Random(seed * 17 + 5)
    n = 5
    pts = []
    for i in range(n):
        a = 2 * math.pi * (i + 0.35 * rnd.random()) / n
        r = (0.09 + 0.08 * rnd.random()) * size
        pts.append((r * math.cos(a) * 1.3, r * math.sin(a) * 0.85))
    return pts


def pan_polys(L, p):
    """Every pan's top as a screen polygon at pose p, farthest first: (corners, depth scale, place along 0..1)."""
    out = []
    hz = L['hz']
    for X0, u0, size, seed in PANS:
        shape = pan_shape(seed, size)
        for j in range(LOOPS):
            u = (u0 + j / LOOPS + p / (POSES * LOOPS)) % 1.0
            c = 5.6 - 4.6 * u
            X = X0 + 0.04 * math.sin(2 * math.pi * (u * 1.3 + seed * 0.3))
            ang = seed * 1.7 + 1.0 * math.pi * u
            ca, sa = math.cos(ang), math.sin(ang)
            pts = []
            for (a, b) in shape:
                px_, pc = X + a * ca - b * sa, c + a * sa + b * ca
                d = FZ / pc
                pts.append((VX + (px_ + ctr(pc)) * d, hz + d))
            out.append((pts, FZ / c, u))
    return sorted(out, key=lambda t: t[1])


def pans(im, L, p, water):
    mask = np.zeros((N, N))
    for (x, y) in water:
        mask[y, x] = 1.0
    for pts, d, u in pan_polys(L, p):
        if d < DFAR + 1:
            continue
        fade = smoothstep((d - DFAR - 1) / 3.0)
        drop = max(0.6, d / 28.0)
        low = [(x, y + drop) for (x, y) in pts]
        side = cover(low) * mask * fade
        top = cover(pts) * mask * fade
        far = 1 - smoothstep((d - DFAR) / 16.0)
        side_c = mix(ramp('yk_ice', 3.2), ramp('yk_miles_haze', 3.0), far * 0.5)
        ys, xs = np.nonzero(side > 0.05)
        for y, x in zip(ys, xs):
            put(im, x, y, side_c, round(side[y, x] * 2) / 2)
        ys, xs = np.nonzero(top > 0.05)
        for y, x in zip(ys, xs):
            lit = mix('#EEF2FA', warm_snow(0.4), 0.35 * noise(x, y, 7))
            put(im, x, y, mix(lit, ramp('yk_miles_haze', 4.6), far * 0.5), round(top[y, x] * 2) / 2)


# ---- frost smoke

_SMOKE = {}


def smoke_alphas(L):
    """Frost smoke off the open water: low wisps over the river and the shelves' edges, rising a few rows, each pixel
    thickening and thinning once a loop as the wisps rise and drift."""
    art = L['art']
    if art in _SMOKE:
        return _SMOKE[art]
    _, water = still(art, 0.0)
    tops = {}
    for (x, y) in water:
        tops[x] = min(tops.get(x, N), y)
    cells, alpha = [], {}
    for x, top in tops.items():
        for y in range(top - 6, N):
            d = y - L['hz']
            if d < DFAR + 2:
                continue
            over = (x, y) in water
            above = max(0, top - y)
            a = (0.75 if over else 0.6) * (1 - above / 7.0)
            a *= 0.2 + 0.8 * vnoise(x * 1.3, y * 0.45, 2.0, 150) ** 1.5
            a *= 0.6 + 0.4 * smoothstep((d - DFAR - 2) / 6)
            if a > 0.03:
                cells.append((x, y))
                alpha[(x, y)] = a

    def phase(x, y):
        return -y / 9.0 + x / 50.0 + 0.6 * vnoise(x * 0.5, y * 0.7, 3.0, 151)
    _SMOKE[art] = pk.veil_alpha(POSES, cells, lambda x, y: alpha[(x, y)], phase, width=0.55)
    return _SMOKE[art]


def smoke(im, L, p):
    for (x, y), a in smoke_alphas(L)[p].items():
        c = mix('#F6F4FC', warm_snow(0.6), 0.25)
        put(im, x, y, c, round(min(0.65, a) * 12) / 12)


# ---- the raven, coming down the canyon: hand-drawn, facing right, never rotated

RAVEN = {   # coming toward us, three-quarters from above: an uneven V of wings over a heavy body, small while far
    'small_up': ['K...K',
                 '.K.K.',
                 '..K..'],
    'small_down': ['.KKKK',
                   'KK...'],
    'up': ['K........',
           '.KK.....K',
           '..KK..KK.',
           '...KKKK..',
           '....KK...'],
    'down': ['.KKK..KK.',
             'K..KKKK.K',
             '....KK...'],
}
RAVEN_COL = {'K': '#0A0A18', 'B': '#22223A'}
# (pose, sprite, left column, top row) on the face; the art version is six rows higher
RAVEN_PATH = [(13, 'small_up', 33, 41), (14, 'small_down', 34, 44), (15, 'small_up', 35, 44),
              (16, 'small_down', 36, 47), (17, 'up', 36, 46), (18, 'down', 37, 51), (19, 'up', 38, 51),
              (20, 'down', 39, 56), (21, 'up', 40, 56), (22, 'down', 41, 61), (23, 'up', 42, 61)]


def raven(im, L, p):
    for q, pose, x0, y0 in RAVEN_PATH:
        if q != p:
            continue
        if L['art']:
            y0 -= 6 - max(0, p - 17)
        for j, row in enumerate(RAVEN[pose]):
            for i, ch in enumerate(row):
                if ch in RAVEN_COL:
                    put(im, x0 + i, y0 + j, RAVEN_COL[ch])


# ---- the walker on the bridge: a red parka, from the side, two pixels wide

WALKER = {0: ['RR', 'Pp', 'LL', 'L.'], 1: ['RR', 'Pp', 'LL', '.L']}
WALKER_COL = {'R': '#E8DCE8', 'P': '#D8343C', 'p': '#8E1E34', 'L': '#1C1A34'}
WALK = (1, 15)          # the beats the walk takes, from behind the left wall's edge to behind the right


def walker_px(L, j):
    a, b = WALK
    if not a <= j <= b:
        return {}
    x0 = int(round(3 + (59 - 3) * (j - a) / (b - a)))
    B = bridge_geom(L)
    foot = int(math.floor(deck_row(B, x0 + 1)))
    rows = WALKER[j % 2]
    out = {}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in WALKER_COL:
                out[(x0 + c, foot - len(rows) + r)] = WALKER_COL[ch]
    return out


def lay_walker(im, L, p):
    """On a beat's first pose half-way between the last beat's place and this one's, then whole; hidden by rock
    nearer than the bridge."""
    kind, D, _, _, _ = geometry(L)
    B = bridge_geom(L)
    j = p // 2
    now = walker_px(L, j)
    states = [(now, 1.0)] if p % 2 == 1 else [(walker_px(L, j - 1), 0.5), (now, 0.5)]
    base = im.copy()
    acc = {}
    for st, w in states:
        for q, c in st.items():
            e = acc.setdefault(q, [np.zeros(3), 0.0])
            e[0] += arr(c) * w
            e[1] += w
    for (x, y), (c, w) in acc.items():
        if 0 <= x < N and 0 <= y < N and not (kind[y, x] != 0 and D[y, x] > B['d']):
            im[y, x] = base[y, x] * (1 - w) + c


# ---- the story

GLOW = ((3, 13), (19, 29))


def frame_at(p, art):
    L = layout(art)
    g = pk.hold(p, POSES, *GLOW)
    base0, water = still(art, 0.0)
    base1, _ = still(art, 1.0)
    im = base0 + (base1 - base0) * g
    if not art:
        for y in range(N):
            for x in range(N):
                z = calm_zone(x, y)
                if z > 0:
                    im[y, x] = base0[y, x] + (im[y, x] - base0[y, x]) * (1 - z)
    for (x, y), (d, X) in water.items():
        put(im, x, y, water_colour(L, x, y, d, X, p, g))
    pans(im, L, p, water)
    smoke(im, L, p)
    raven(im, L, p)
    col, cov = bridge_layer(L)
    im = im * (1 - cov) + col * cov
    lay_walker(im, L, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(POSES)}
        _CACHE[art] = np.stack([poses[pose_of(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canyon')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'twilight': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
