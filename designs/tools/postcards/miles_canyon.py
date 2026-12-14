"""miles-canyon: Miles Canyon, a design of the Yukon series.

The picture. Late winter at Miles Canyon on the Yukon River, near Whitehorse, at the low sun of a short day. We
stand high on the canyon's left rim and look down and along it. Across the river the far wall stands broadside: a
tall, continuous cliff of columnar basalt lit pink-gold by the low sun up the canyon, shaded in long vertical bands
of unlike width and tone with a few long, uneven shadow lines fading downward, deep violet at its foot, snow along
its top edge and on a few ledges, dark spruce along its rim. Below it the river runs fast and open, jade-green,
deepest in its middle and paler toward the banks, the sunlit cliff's rose wavering in it, between thick white and
blue ice shelves that overhang the water; it is one continuous ribbon, curving from the lower left up and away to
the right and narrowing as it goes behind the far wall's end, where a soft violet shadow closes the view. Its near
bank is a gently curving snowy shore along the panel's foot; our own rim shows only as a dark, snowy edge in the
bottom-left corner with two spruce. High across the canyon's turn, against the pink sky, a slender suspension
footbridge spans from the far rim to a short stretch of rim at the right edge: a dark deck two pixels deep with a
gentle sag between two tiny plain posts, and one cable above it, sagging with it. The sky above the far rim is open and wide, blue overhead, pink low over the bend.

Something alive. The riffles and thin white water lines run down the river toward the lower left; ice pans drift
down it from the bend, growing as they come and turning slowly; frost smoke rises off the open water in soft white
wisps; a tiny walker in a red parka crosses the bridge; a raven flies down the canyon below the rim; the pink-gold
light on the cliff and the bend warms and fades a little.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`pose_of`): of every three frames
two may change and the third holds, so there are 32 poses. Frame 0: the river running, the pans drifting, smoke on
the water, the bridge empty. The light on the cliff's top and the bend warms (GLOW); the walker steps onto the
bridge at the far wall's post and crosses it, moving once a beat through a half-way blend, and walks off the
picture's edge (WALK); while the walker is on the bridge a raven comes down the canyon from the bend below the rim
and out at the left (RAVEN_PATH). The light fades back, and everything is as in frame 0. The riffles move three of
their periods a loop; each pan travels the river in three loops, with three pans of the same shape a third of the
way apart, so the pans at the loop's end stand where the pans at its start stood.

How it is drawn. The scene is laid out on the panel: the far wall between its rim and its foot, the river's middle
as a path from the bend to past the panel's foot, between the cliff's foot and the near shore (each river pixel knows how far along and across it lies, so the
water's pattern flows along the river and widens as it comes near), the ice shelves along both banks, and the
near rim's corner. The cliff is shaded column by column in bands, never in outlined cells. The ice pans are small
broken sheets drawn as polygons on the river's path; the frost smoke is the kit's veil, each pixel thickening and
thinning once a loop; the walker and the raven are fixed hand-drawn sprites, never rotated.

The face. The clock and the date sit on the still blue twilight sky in pale lilac-white and pink. The far rim lies
at about row 30, its spruce held below row 26 between the side columns, and everything that moves (water, pans,
smoke, raven, walker, the light) is at row 28 or below between x 10 and 54. The art version lifts the far rim to
about row 22, so the cliff is taller, under a few stars.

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



# ---- trees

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


# ---- the layout: from high on the left rim, looking down and along the canyon

BEND_X = 46           # from here the river turns away up the canyon, a narrow ribbon toward the far bend


def layout(art):
    """rim: the far wall's top edge (row) between the side columns; the art version lifts it, so the cliff is taller."""
    return dict(art=art, rim=22.0 if art else 30.0)


def rim_row(L, x):
    """The far wall's top edge at column x: nearly level, a little broken, dipping a little up the canyon."""
    r = L['rim'] + 1.6 * (vnoise(x, 0, 7.0, 801) - 0.5) + 0.8 * (vnoise(x, 1, 2.5, 802) - 0.5)
    r += 1.5 * smoothstep((x - 44) / 8.0) + 6.0 * smoothstep((x - 51) / 8.0)   # the wall falls away at the bend
    if not L['art'] and 10 <= x <= 54:
        r = max(r, 28.6)
    return r


def ribbon(L, x):
    """The river's middle row and half-width where it runs away up the canyon (x from BEND_X to the panel's edge)."""
    u = max(0.0, min(1.0, (x - BEND_X) / (64 - BEND_X)))
    y0 = 54.0 - 10.0 * BEND_X / 55.0 + 3.0
    y1 = L['rim'] + 6.5
    return y0 + (y1 - y0) * (1 - (1 - u) ** 1.6) + 2.2 * math.sin(math.pi * u) ** 2, 4.0 - 2.6 * u


def foot_row(L, x):
    """The far wall's foot, where it meets the river: low and near on the left, rising along the ribbon to the right."""
    if x >= BEND_X:
        c, hw = ribbon(L, x)
        return c - hw
    return 54.0 - 10.0 * (x / 55.0) + 1.2 * (vnoise(x, 2, 5.0, 803) - 0.5)


def shore_row(L, x):
    """The river's near bank: a gently curving snowy shore along the panel's foot, rising to the right with the river
    as it narrows up the canyon."""
    c, hw = ribbon(L, max(x, BEND_X))
    near = c + hw + 0.6
    return N + 1.0 - (N + 1.0 - near) * smoothstep((x - 14) / (64 - 14)) ** 0.8


RIGHT_RIM = 4.0       # rows below the far rim where the canyon's near rim shows at the right edge, beyond the turn


# the river's middle, from the far bend (upper right) to past the panel's foot (lower left), and its half-width
PATH = [(66.0, 0.0, 1.2), (60.0, 0.0, 2.5), (55.0, 0.0, 4.5), (46.0, 0.0, 9.0), (34.0, 0.0, 12.0),
        (20.0, 0.0, 15.0), (6.0, 0.0, 18.0), (-8.0, 0.0, 22.0)]


def _path_rows(L):
    """The river's middle row at each path point: under the far wall's foot on the left, rising to the bend."""
    out = []
    for x, _, hw in PATH:
        if x > BEND_X:
            y = ribbon(L, x)[0]
        else:
            y = foot_row(L, max(0.0, min(BEND_X, x))) + hw * 0.95 + 0.5
        out.append((x, y, hw))
    return out


_SAMPLES = {}


def path_samples(L):
    """The river's middle sampled every half pixel: (x, y, half-width, distance along from the bend, flow phase)."""
    if L['art'] in _SAMPLES:
        return _SAMPLES[L['art']]
    pts = _path_rows(L)
    out = []
    s = phase = 0.0
    prev = None
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(math.hypot(x1 - x0, y1 - y0) * 2) + 1
        for i in range(n):
            u = i / n
            u2 = u * u * (3 - 2 * u)
            x = x0 + (x1 - x0) * u
            y = y0 + (y1 - y0) * u2
            hw = w0 + (w1 - w0) * u
            if prev:
                ds = math.hypot(x - prev[0], y - prev[1])
                s += ds
                phase += ds / (3.0 + 0.55 * hw)          # riffles larger as the river comes near
            out.append((x, y, hw, s, phase))
            prev = (x, y)
    _SAMPLES[L['art']] = np.array(out)
    return _SAMPLES[L['art']]


def near_rim(x, y):
    """The near (left) rim's edge in the bottom-left corner: 1 inside it, with its snowy top edge's distance."""
    edge = 46.0 + 0.55 * x + 0.035 * x * x + 1.2 * (vnoise(x, 5, 3.0, 804) - 0.5)
    return y >= edge, y - edge


_MAP = {}


def scene_map(L):
    """What each pixel shows: 0 sky, 1 the far wall, 2 the distant walls beyond the bend, 3 water or shelf, 4 the near
    rim. And for river pixels, (distance along, flow phase, across -1 far bank .. 1 near bank, half-width)."""
    if L['art'] in _MAP:
        return _MAP[L['art']]
    kind = np.zeros((N, N), int)
    riv = {}
    P = path_samples(L)
    for y in range(N):
        for x in range(N):
            px, py = x + 0.5, y + 0.5
            inside, _ = near_rim(px, py)
            if inside:
                kind[y, x] = 4
                continue
            d2 = (P[:, 0] - px) ** 2 + (P[:, 1] - py) ** 2
            i = int(np.argmin(d2))
            hx, hy, hw, s, ph = P[i]
            across = (py - hy) / max(1.0, hw)
            if py < rim_row(L, x):
                continue
            if py < foot_row(L, x):
                kind[y, x] = 1
                continue
            if py >= shore_row(L, x):
                kind[y, x] = 2                              # the near shore
                continue
            kind[y, x] = 3
            riv[(x, y)] = (s, ph, max(-1.0, min(1.0, across)), hw)
    _MAP[L['art']] = (kind, riv)
    return _MAP[L['art']]


# ---- the sky

def sky_stops(art):
    t = lambda s: ramp('yk_twilight', s)
    if art:
        return [(0, t(5.0)), (8, t(5.4)), (14, t(5.8)), (18, t(6.4)), (22, t(7.2)), (63, t(7.4))]
    return [(0, t(5.1)), (8, t(5.35)), (16, t(5.55)), (22, t(5.7)), (25, t(5.85)), (28, t(6.6)), (31, t(7.3)),
            (63, t(7.4))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


STARS = [(3, 2, .6), (12, 5, .45), (21, 1, .5), (29, 6, .4), (38, 2, .5), (46, 7, .35), (53, 1, .55), (60, 5, .4)]


def sky(im, L):
    art = L['art']
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    R = L['rim']
    # the low sun's glow beyond the far bend, up the canyon to the right: broad and soft, no disc
    for y in range(int(R) - 12, int(R) + 8):
        for x in range(N):
            g = math.exp(-((x - 56) / 18.0) ** 2) * smoothstep((y - (R - 12)) / 12.0)
            if not art:
                g *= smoothstep((y - 22.0) / 5.0)
            put(im, x, y, mix(ramp('yk_pink_sun', 4.0), ramp('yk_window', 5.4), 0.3), 0.55 * g)
    if art:
        for x, y, a in STARS:
            put(im, x, y, '#EEF0FF', a)


# ---- the far wall: a sunlit cliff of columnar basalt, broadside

def _bands():
    """The cliff's vertical bands from left to right: (x0, x1, tone, shadow line's top and foot as shares of the
    cliff's height, or None). Wide near on the left, narrower toward the bend; no two alike."""
    rnd = random.Random(810)
    out = []
    x = -1.0
    while x < N + 1:
        w = rnd.uniform(2.2, 6.0) * (1.0 - 0.5 * x / N)
        line = None
        if rnd.random() < 0.6:
            a = rnd.choice((0.0, 0.0, rnd.uniform(0.15, 0.45)))
            line = (a, min(1.0, a + rnd.uniform(0.25, 0.7)))
        out.append((x, x + w, rnd.uniform(-0.7, 0.7), line))
        x += w
    return out


BANDS = _bands()
# a few ledges with snow on them, at different heights: (first column, last column, height as a share, slant)
LEDGES = [(2, 11, 0.38, 0.05), (17, 29, 0.58, -0.04), (34, 42, 0.3, 0.06), (24, 28, 0.18, 0.0)]


def band_at(x):
    for b in BANDS:
        if b[0] <= x < b[1]:
            return b
    return BANDS[-1]


def cliff_colour(L, x, y, glow):
    """A pixel of the far wall: long vertical bands of unlike width and tone, pink-gold from the low sun at the top
    fading to violet shade at the foot, a few long, uneven shadow lines fading downward, snow along the top edge and
    on a few ledges, hazed toward the bend."""
    top, foot = rim_row(L, x), foot_row(L, x)
    h = (y + 0.5 - top) / max(1.0, foot - top)
    x0, x1, tone, line = band_at(x + 0.5)
    lit = (1 - h) ** 0.9
    sun = lit * (1 + 0.25 * glow)
    c_lit = mix(ramp('yk_miles_rust', 4.0 + 1.8 * sun + 1.3 * tone), ramp('yk_window', 4.8 + 0.6 * glow), 0.22 * sun)
    c_shade = mix(ramp('yk_miles_basalt', 3.2 + 1.3 * tone), ramp('yk_twilight', 3.4), 0.3)
    c = mix(c_shade, c_lit, smoothstep(lit * 1.25))
    if x + 0.5 - x0 < 1.0 and x1 - x0 > 2.5:
        c = mix(c, warm_snow(0.8), 0.18 * lit)                      # a column's lit edge, faint
    if line and line[0] <= h <= line[1] and x1 - (x + 0.5) < 1.0:
        k = 1 - (h - line[0]) / max(0.05, line[1] - line[0])
        c = mix(c, ramp('yk_miles_basalt', 0.8), 0.65 * k)          # a long shadow line, fading downward
    rows = 1.0 / max(1.0, foot - top)
    for lx0, lx1, lh, slant in LEDGES:
        if lx0 <= x <= lx1:
            ly = lh + slant * (x - lx0) / max(1, lx1 - lx0)
            if ly - 1.5 * rows < h <= ly:
                c = warm_snow(0.75 * lit + 0.25) if h > ly - 0.9 * rows else mix(warm_snow(0.6), c, 0.4)
            elif ly < h <= ly + 1.0 * rows:
                c = mix(c, ramp('yk_miles_basalt', 1.2), 0.6)       # the shadow under the ledge
    if y + 0.5 - top < 1.2:
        c = warm_snow(0.85 + 0.15 * glow)                          # snow along the top edge
    far = smoothstep((x - 30) / 30.0)
    return mix(c, ramp('yk_miles_haze', 4.6 + glow), 0.3 * far)


def shore_colour(L, x, y):
    """The near shore along the panel's foot: snow in soft drifts, lilac in the canyon's shade, bluer along the edge
    where it meets the water."""
    e = y + 0.5 - shore_row(L, x)
    n = vnoise(x * 0.7, y * 0.9, 3.0, 880)
    c = ramp('yk_snow', 5.2 + 1.2 * n - 0.3 * smoothstep((x - 40) / 20))
    if e < 1.0:
        c = ramp('yk_ice', 4.2)
    elif e < 3.0:
        c = mix(c, ramp('yk_snow', 3.8), 0.5 * (1 - (e - 1.0) / 2.0))   # blue shade along the bank's edge
    return mix(c, ramp('yk_miles_haze', 4.6), 0.3 * smoothstep((x - 44) / 18))


def near_rim_colour(x, y):
    """The near rim: dark rock in shade, its edge under thick snow, a few snow patches."""
    _, de = near_rim(x + 0.5, y + 0.5)
    if de < 2.0:
        return warm_snow(0.55 - 0.1 * de)
    if de < 3.0:
        return ramp('yk_snow', 3.4)
    n = vnoise(x * 0.8, y * 0.8, 3.0, 830)
    c = mix(ramp('yk_miles_basalt', 1.6 + 1.2 * n), ramp('yk_twilight', 2.4), 0.3)
    if n > 0.68:
        c = ramp('yk_snow', 4.4 + 1.2 * (n - 0.68) * 3)
    return c


# ---- the river's still parts: the ice shelves

def shelf(L, x, y, s, across, hw):
    """The thick ice shelves along both banks, overhanging the water: snow on top, a white lip and a blue face on the
    water's side. Returns a colour, or None for open water."""
    far_w = (1.6 + 0.12 * hw) * (0.7 + 0.6 * vnoise(s * 0.4, 0, 1.0, 840))
    near_w = 1.2 + 2.4 * vnoise(x, 1, 9.0, 841)
    py = y + 0.5
    e_far = py - foot_row(L, x)                                  # pixels below the far wall's foot
    _, de = near_rim(x + 0.5, py)
    e_near = min(N - py, -de)
    e_near = min(e_near, shore_row(L, x) - py)
    near_w = min(near_w, 1.0 + 0.1 * (shore_row(L, x) - foot_row(L, x)))
    if x >= BEND_X:
        k = smoothstep((x - BEND_X) / 6.0)
        far_w = far_w * (1 - k) + 1.0 * k
    if e_far < far_w:
        lip = far_w - e_far
        c = ramp('yk_snow', 5.6 + 0.8 * vnoise(x, y, 2.0, 842)) if e_far < far_w - 1.2 else ramp('yk_ice', 4.9)
        if lip < 0.6:
            c = ramp('yk_ice', 3.4)
        if e_far < 0.8:
            c = mix(c, ramp('yk_snow', 3.2), 0.5)                  # blue shade at the cliff's foot
        return mix(c, ramp('yk_miles_haze', 4.6), 0.35 * smoothstep((x - 36) / 24.0))
    if e_near < near_w:
        c = ramp('yk_snow', 6.0 + 0.8 * vnoise(x, y, 2.0, 843)) if e_near < near_w - 1.2 else ramp('yk_ice', 4.9)
        if near_w - e_near < 0.6:
            c = ramp('yk_ice', 3.6)
        return mix(c, ramp('yk_miles_haze', 4.6), 0.35 * smoothstep((x - 36) / 24.0))
    return None


# ---- trees on the rims

def rim_spruce(im, L):
    """Small dark spruce along the far wall's rim, a little taller toward the panel's right side, held below row 26
    between the side columns on the face; two tall ones and a birch on the near rim."""
    rnd = random.Random(850)
    art = L['art']
    x = -1.0
    while x < N + 1:
        top_row = rim_row(L, int(max(0, min(N - 1, x))))
        h = (2.0 + 2.8 * rnd.random()) * (1.6 if art else 1.0)
        if x > BEND_X:
            h *= 0.6
        foot = top_row + 0.8
        top = foot - h
        if not art and 10 <= x <= 54:
            top = max(top, 26.4)
        clear = 45 <= x <= 55                        # the bridge's end stands clear against the sky
        if foot - top >= 1.2 and vnoise(x, 0, 4.0, 851) > 0.3 and not clear:
            far_spruce(im, x, foot, foot - top, 0.35 + 0.18 * (foot - top), rnd.randint(0, 999),
                       haze=0.35 * smoothstep((x - 30) / 30.0))
        x += rnd.uniform(1.2, 2.6)


def near_trees(im, L):
    tall_spruce(im, 3.0, 50.0, 30.0 if L['art'] else 24.0, 4.2, 7, lit_side=1)
    tall_spruce(im, 13.5, 57.0, 15.0, 3.0, 3, lit_side=1)


def turn(im, L, glow):
    """Where the canyon turns out of sight: the soft violet shadow of the far wall's end closing the view over the
    river's last narrow stretch, and above it a short stretch of the canyon's near rim at the panel's right edge, snow
    on its top, where the bridge lands."""
    R = L['rim']
    for y in range(int(R) - 2, N):
        for x in range(54, N):
            a = 0.7 * smoothstep((x - 55) / 7.0) * smoothstep((shore_row(L, x) - y - 0.5) / 3.0)
            a *= smoothstep((y + 0.5 - (rim_row(L, x) + 1.0)) / 3.0)
            if a > 0.02:
                put(im, x, y, mix(ramp('yk_miles_basalt', 2.6), ramp('yk_miles_haze', 2.8 + 0.6 * glow), 0.5),
                    round(a * 10) / 10)
    top = R + RIGHT_RIM
    for x in range(59, N):
        t = top - 0.6 * (x - 59) / 4.0
        for y in range(int(t), int(t) + 6):
            a = max(0.0, min(1.0, y + 1 - t)) * (1 - smoothstep((y - t - 2) / 4.0))
            c = warm_snow(0.65) if y < t + 1.2 else mix(ramp('yk_miles_basalt', 2.0), ramp('yk_miles_haze', 2.6), 0.4)
            put(im, x, y, c, a)


# ---- still pictures

_STILL = {}


def still(art, glow):
    key = (art, glow)
    if key not in _STILL:
        L = layout(art)
        kind, riv = scene_map(L)
        im = np.zeros((N, N, 3))
        sky(im, L)
        water = {}
        for y in range(N):
            for x in range(N):
                k = kind[y, x]
                if k == 1:
                    put(im, x, y, cliff_colour(L, x, y, glow))
                elif k == 2:
                    put(im, x, y, shore_colour(L, x, y))
                elif k == 4:
                    put(im, x, y, near_rim_colour(x, y))
                elif k == 3:
                    s, ph, across, hw = riv[(x, y)]
                    c = shelf(L, x, y, s, across, hw)
                    if c is None:
                        water[(x, y)] = riv[(x, y)]
                    else:
                        put(im, x, y, c)
        rim_spruce(im, L)
        turn(im, L, glow)
        _STILL[key] = (im, water)
    return _STILL[key]


# ---- the river

def water_colour(L, x, y, s, ph, across, hw, p, glow):
    """Open water: jade, deepest in the middle of the channel and paler toward the banks; pale riffles and thin white
    water lines running down toward the lower left (three riffle periods a loop); the sunlit cliff's rose wavering
    along the far bank; a dark line under each overhanging shelf; the far bend's pink in its sheen."""
    t = p / POSES
    mid = 1 - min(1.0, abs(across))
    r1 = math.cos(2 * math.pi * (ph - 3 * t + 1.1 * vnoise(across * 3.0, 0, 1.0, 860)))
    strand = vnoise(across * 6.0 + 0.02 * s, 1, 1.0, 861)
    s_ = 6.0 - 2.2 * mid ** 0.9 + 0.5 * (vnoise(s * 0.2, across * 2, 1.0, 862) - 0.5)
    s_ += 0.4 * r1 * (0.3 + 0.9 * strand)
    far = smoothstep((x - 40) / 22.0)
    s_ += 0.5 * far
    col = ramp('yk_miles_river', s_)
    line = smoothstep((vnoise(across * 9.0, 3, 1.0, 863) - 0.7) / 0.1)
    run = 0.5 + 0.5 * math.cos(2 * math.pi * (ph / 2.0 - 3 * t + 2.0 * vnoise(across * 9.0, 4, 1.0, 864)))
    if line > 0 and run > 0.4 and hw > 3:
        col = mix(col, ramp('yk_miles_river', 6.8), 0.6 * line * smoothstep((run - 0.4) / 0.3))
    refl = smoothstep((-0.35 - across) / 0.5) * (0.65 + 0.2 * r1)  # the sunlit cliff, wavering along the far bank
    col = mix(col, mix(ramp('yk_miles_rust', 5.2), ramp('yk_pink_sun', 3.6), 0.4), 0.4 * refl)
    return mix(col, ramp('yk_miles_haze', 4.4 + glow), (0.25 + 0.1 * glow) * far)


# ---- ice pans, drifting down toward the lower left

LOOPS = 3
PANS = [  # (across, first place along 0..1/LOOPS, size, seed)
    (-0.25, 0.00, 1.0, 1),
    (0.3, 0.15, 0.85, 2),
]


def pan_shape(seed, size):
    rnd = random.Random(seed * 17 + 5)
    pts = []
    for i in range(5):
        a = 2 * math.pi * (i + 0.35 * rnd.random()) / 5
        r = (0.55 + 0.45 * rnd.random()) * size
        pts.append((r * math.cos(a) * 1.4, r * math.sin(a) * 0.75))
    return pts


def pan_polys(L, p):
    P = path_samples(L)
    total = P[-1, 3]
    out = []
    for across, u0, size, seed in PANS:
        shape = pan_shape(seed, size)
        for j in range(LOOPS):
            u = (u0 + j / LOOPS + p / (POSES * LOOPS)) % 1.0
            s = 4.0 + u * (total - 4.0)
            i = int(np.searchsorted(P[:, 3], s))
            i = max(0, min(len(P) - 1, i))
            hx, hy, hw = P[i, 0], P[i, 1], P[i, 2]
            scale = 0.22 * hw + 0.3
            cx, cy = hx, hy + across * hw * 0.8
            ang = seed * 1.7 + 1.1 * math.pi * u
            ca, sa = math.cos(ang), math.sin(ang)
            pts = [(cx + scale * (a * ca - b * sa), cy + scale * 0.6 * (a * sa + b * ca)) for a, b in shape]
            out.append((pts, hw, u))
    return sorted(out, key=lambda t: t[1])


def pans(im, L, p, water):
    mask = np.zeros((N, N))
    for (x, y) in water:
        mask[y, x] = 1.0
    for pts, hw, u in pan_polys(L, p):
        fade = smoothstep(u / 0.06)
        drop = max(0.6, hw / 16.0)
        side = cover([(x, y + drop) for (x, y) in pts]) * mask * fade
        top = cover(pts) * mask * fade
        far = smoothstep((8 - hw) / 6.0)
        for arr_, col in ((side, mix(ramp('yk_ice', 3.2), ramp('yk_miles_haze', 3.0), far * 0.5)),
                          (top, None)):
            ys, xs = np.nonzero(arr_ > 0.05)
            for y, x in zip(ys, xs):
                c = col or mix(mix('#EEF2FA', warm_snow(0.45), 0.35 * noise(x, y, 7)), ramp('yk_miles_haze', 4.8),
                               far * 0.5)
                put(im, x, y, c, round(arr_[y, x] * 2) / 2)


# ---- frost smoke

_SMOKE = {}


def smoke_alphas(L):
    """Frost smoke off the open water: soft white wisps rising a few rows over the river, each pixel thickening and
    thinning once a loop as they rise and drift down the canyon."""
    art = L['art']
    if art in _SMOKE:
        return _SMOKE[art]
    _, water = still(art, 0.0)
    cells, alpha = [], {}
    for (x, y), (s, ph, across, hw) in water.items():
        if hw < 2.5:
            continue
        for dy in range(0, 6):
            q = (x, y - dy)
            if q[1] < 0 or (dy and q in water):
                continue
            a = (0.6 if dy == 0 else 0.55) * (1 - dy / 6.0) * smoothstep((hw - 2.5) / 4.0)
            a *= 0.2 + 0.8 * vnoise(x * 1.2, (y - dy) * 0.45, 2.0, 870) ** 1.4
            if a > alpha.get(q, 0.0):
                alpha[q] = a
    for q, a in alpha.items():
        if a > 0.03 and (art or not (10 <= q[0] <= 54 and q[1] < 29)):
            cells.append(q)

    def phase(x, y):
        return -y / 9.0 - x / 60.0 + 0.6 * vnoise(x * 0.5, y * 0.7, 3.0, 871)
    _SMOKE[art] = pk.veil_alpha(POSES, cells, lambda x, y: alpha[(x, y)], phase, width=0.55)
    return _SMOKE[art]


def smoke(im, L, p):
    c = mix('#F6F4FC', warm_snow(0.6), 0.25)
    for (x, y), a in smoke_alphas(L)[p].items():
        put(im, x, y, c, round(min(0.6, a) * 12) / 12)


# ---- the footbridge, seen from the side, small, further up the canyon

def bridge_geom(L):
    rx = 63
    return dict(x0=45, x1=rx, y0=rim_row(L, 45) + 0.4, y1=L['rim'] + RIGHT_RIM - 0.8, sag=2.0,
                cable=3.4)


def deck_row(B, x):
    u = max(0.0, min(1.0, (x - B['x0']) / (B['x1'] - B['x0'])))
    return B['y0'] + (B['y1'] - B['y0']) * u + B['sag'] * 4 * u * (1 - u)


def bridge(im, L):
    """A slender arc high across the canyon's turn: a dark deck two pixels deep with a gentle sag between two tiny
    plain posts on the rims, and one cable above it, sagging with it, resting on the posts' tops, high enough that the
    walker passes under it. Nothing crosses."""
    B = bridge_geom(L)
    dark = ramp('yk_wood', 0.6)
    for x in range(B['x0'], B['x1'] + 1):
        yy = deck_row(B, x + 0.5)
        y = int(math.floor(yy))
        f = yy - y
        put(im, x, y, dark, 0.85 * (1 - f) + 0.15)            # a deck two pixels deep
        put(im, x, y + 1, dark, 1.0)
        if f > 0.25:
            put(im, x, y + 2, dark, 0.85 * f)
        cy = yy - B['cable']
        if B['x0'] < x < B['x1']:
            yc = int(math.floor(cy))
            fc = cy - yc
            put(im, x, yc, ramp('yk_wood', 1.0), 0.75 * (1 - fc) + 0.05)
            if fc > 0.3:
                put(im, x, yc + 1, ramp('yk_wood', 1.0), 0.7 * fc)
    for tx in (B['x0'], B['x1']):
        yy = deck_row(B, tx + 0.5)
        for y in range(int(math.floor(yy - B['cable'] - 0.5)), int(math.floor(yy)) + 1):
            put(im, tx, y, dark)


# ---- the raven, flying down the canyon below the rim: hand-drawn, facing left, never rotated

RAVEN = {
    'small_up': ['.K...K',
                 '.KK.K.',
                 'BKKK..',
                 '...K..'],
    'small_down': ['BKKK..',
                   '.K.KK.',
                   '.....K'],
    'up': ['.K......K',
           '.KK....K.',
           '..KK..KK.',
           'BBKKKKK..',
           '....KKK..'],
    'down': ['BBKKKKK..',
             '.KKK.KKK.',
             'KK.....KK'],
}
RAVEN_COL = {'K': '#0A0A18', 'B': '#16161E'}
# (pose, sprite, left column, top row) on the face; the art version follows the same line, six rows higher
RAVEN_PATH = [(11, 'small_up', 52, 37), (12, 'small_down', 49, 39), (13, 'small_up', 46, 39), (14, 'small_down', 43, 41),
              (15, 'up', 39, 40), (16, 'down', 35, 43), (17, 'up', 31, 42), (18, 'down', 27, 45), (19, 'up', 23, 44),
              (20, 'down', 18, 47), (21, 'up', 13, 46), (22, 'down', 8, 49), (23, 'up', 3, 48), (24, 'down', -2, 51)]


def raven(im, L, p):
    for q, pose, x0, y0 in RAVEN_PATH:
        if q != p:
            continue
        if L['art']:
            y0 -= 6
        for j, row in enumerate(RAVEN[pose]):
            for i, ch in enumerate(row):
                if ch in RAVEN_COL:
                    put(im, x0 + i, y0 + j, RAVEN_COL[ch])


# ---- the walker: a tiny figure in a red parka crossing the bridge

WALKER = {0: ['R', 'P'], 1: ['R', 'p']}
WALKER_COL = {'R': '#F0E4EC', 'P': '#D8343C', 'p': '#B02838'}
WALK = (1, 14)          # the beats the walk takes, from the far wall's post across and out of the picture


def walker_px(L, j):
    a, b = WALK
    if not a <= j <= b:
        return {}
    B = bridge_geom(L)
    x0 = int(round(B['x0'] + 1 + (B['x1'] - B['x0']) * (j - a) / (b - a)))       # off the panel's edge at the end
    foot = int(math.floor(deck_row(B, x0 + 0.5)))
    rows = WALKER[j % 2]
    return {(x0, foot - len(rows) + r): WALKER_COL[ch] for r, ch in enumerate(rows)}


def lay_walker(im, L, p):
    """On a beat's first pose half-way between the last beat's place and this one's, then whole."""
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
        if 0 <= x < N and 0 <= y < N:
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
    for (x, y), (s, ph, across, hw) in water.items():
        c = water_colour(L, x, y, s, ph, across, hw, p, g)
        if (x, y - 1) not in water and y > 0:
            c = mix(c, ramp('yk_miles_river', 0.6), 0.55)          # the shadow under the overhanging far shelf
        put(im, x, y, c)
    pans(im, L, p, water)
    smoke(im, L, p)
    raven(im, L, p)
    bridge(im, L)
    lay_walker(im, L, p)
    near = still_near(art)
    col, cov = near
    im = im * (1 - cov) + col * cov
    return im


_NEAR = {}


def still_near(art):
    """The near rim's spruce and birch, in front of everything, as colour and cover."""
    if art not in _NEAR:
        L = layout(art)
        out = []
        for ground in (0.0, 255.0):
            im = np.full((N, N, 3), ground)
            near_trees(im, L)
            out.append(im)
        black, white = out
        cov = np.clip(1 - (white - black).mean(axis=2, keepdims=True) / 255.0, 0, 1)
        col = np.where(cov > 1e-3, black / np.maximum(cov, 1e-3), 0)
        _NEAR[art] = (col, cov)
    return _NEAR[art]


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
