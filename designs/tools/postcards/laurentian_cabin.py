"""laurentian-cabin: Laurentian Cabin, a design of the Québec series.

The picture. Dusk in deep winter in the Laurentians, north of Montréal. A snowshoe trail, a trodden trough of oval prints
in two staggered lines with blue shadows, winds up through deep snow from the near foreground to the door of a small log
cabin. Tall spruces heavy with snow frame the view at both edges. The cabin stands in the middle distance on the shore of
a frozen lake, against a dark stand of spruce: dark round logs with pale notched ends at the corners, a steep roof under a
thick cushion of snow, a fieldstone chimney on its gable end, one warm window of a single pane, a lantern beside the
door, a pair of snowshoes leaning on the wall and a woodpile buried under snow. Beyond it the lake lies flat and pale,
lilac in its long shadows, with a gold-rose sheen under the far shore and a few pressure ridges, and beyond that the low
rounded Laurentian hills, dark with forest under snow, stand under a sky that runs from deep blue overhead through violet
and rose to gold.

Something alive. A snowshoe hare, white with dark ear tips, about 7 px long, seen from the side in a wide scene.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the trail empty, the cabin lit, smoke rising. A clump of snow
slides off the tip of a branch of the left spruce (SLIDE), the branch springs up, the clump falls softly and bursts into
powder on the snow, which drifts and fades. The hare, startled, hops out from under the spruce, crosses to the trail and
sits up there with its ears raised, then hops on across the snow and is gone under the right spruce's lowest boughs. New snow
settles back on the branch, which sags to rest, and the loop closes on the empty trail. All the while the smoke rises in
one unbroken column and a few flakes drift down.

How it is drawn. Shapes are polygons filled with their coverage (4x4 samples a pixel), as in ile_dorleans.py. Every
material is a ramp from the dusk's blue shade to its lit colour: the series' qc_dusk, qc_snow, qc_window and qc_lamp (from
dufferin_slide.py), and this picture's qc_laurentian_* ramps for the hills, the spruce, the logs, the chimney stone, the
snowshoe and firewood timber and the hare. The near spruces are tiers of rounded snow cushions over ragged dark needles
with a bowed top (after spruce() in lapland_reindeer.py); the far ones are narrow and widen only from the tip down. The
hare is a set of fixed hand-drawn sprites, never rotated, moved on the two changing frames of each beat, with a blue
shadow behind and under it and no eye dot. The smoke is the series' single unbroken column (ile_dorleans.py).

The face. The clock and the date sit on the still deep-blue sky in the series' cream and peach. Hills and woods stay below
row 26 between the side columns; the spruces rise in the side columns; the chimney stands at x 55-56, so its smoke rises
in the right side column between the clock and the right spruce. Everything else that moves is below row 28. The art
version raises the hills, lights a few clouds, lets the smoke lean out over the sky and the snow fall everywhere.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'laurentian-cabin'
FRAMES, SPEED = 48, 200
META = {"title": "Laurentian Cabin", "category": "nature",
        "description": "A snowshoe trail winds through snowy spruces to a lit log cabin by a frozen lake in the "
                       "Laurentians at dusk, and a snowshoe hare hops across it. #quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (from dufferin_slide.py): blue-white snow, pink-gold dusk, warm window light

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
})

# ---- this picture's materials

pk.register_ramps({
    # the near Laurentian hills: dark forest under snow, lilac where the snow shows
    'qc_laurentian_hill': pk.make_ramp(['#141A4A', '#20285E', '#323874', '#4C4A88', '#6E62A0', '#9A80B4']),
    # the farther hills, hazed toward the dusk
    'qc_laurentian_far': pk.make_ramp(['#3A3478', '#4E4288', '#665296', '#8466A4', '#A880B2']),
    # spruce needles in the dusk, a dark blue-green
    'qc_laurentian_spruce': pk.make_ramp(['#060C1A', '#0A1626', '#102234', '#183040', '#24424E', '#3E6064']),
    # the cabin's round logs, weathered dark
    'qc_laurentian_log': pk.make_ramp(['#120A1C', '#221228', '#361C30', '#4E2A38', '#6C3C40', '#92584C']),
    # the chimney's fieldstone
    'qc_laurentian_stone': pk.make_ramp(['#1A1838', '#2C284C', '#443C60', '#5E5274', '#7E6E88', '#A8949E']),
    # cut wood: log ends, snowshoe frames, the door
    'qc_laurentian_wood': pk.make_ramp(['#2A1824', '#4A2A30', '#6E4038', '#946046', '#BC8660', '#E2B486']),
    # the snowshoe hare: lilac shade to warm white
    'qc_laurentian_hare': pk.make_ramp(['#3E3C78', '#6A66A0', '#9E98C8', '#CEC8E4', '#F2ECF2', '#FFFCF6']),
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


# ---- polygons with smooth edges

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


def paint(im, cov, colour):
    ys, xs = np.nonzero(cov > 0.02)
    for y, x in zip(ys, xs):
        put(im, x, y, colour(x, y) if callable(colour) else colour, cov[y, x])


def curve(f, x0, x1, step=0.5):
    out = []
    x = x0
    while x < x1:
        out.append((x, f(x)))
        x += step
    out.append((x1, f(x1)))
    return out


# ---- sky

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (8, d[1]), (14, d[2]), (19, d[3]), (22, d[4]), (25, d[5]), (28, d[7]), (31, d[9]),
                (33, d[10]), (63, d[10])]
    return [(0, d[0]), (10, d[1]), (18, d[2]), (25, d[3]), (26.5, d[4]), (27.5, d[5]), (29, d[7]), (31, d[9]),
            (33, d[10]), (63, d[10])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    if not art:
        return
    for cx, cy, w, h in ((28, 12, 15, 1.6), (44, 7, 8, 1.2), (12, 17, 7, 1.1)):   # long thin clouds, lit from below
        for y in range(int(cy - 3), int(cy + 3)):
            for x in range(int(cx - w - 2), int(cx + w) + 3):
                u = abs(x + 0.5 - cx) / w
                lo = cy + h * (1 - u * u) * 0.5 + 0.4 * (vnoise(x, 0, 3, 9) - 0.5)
                hi = cy - h * (1 - u) ** 0.5 - 0.8 * vnoise(x, 1, 4, 10)
                if u >= 1 or not hi - 0.5 <= y + 0.5 <= lo + 0.5:
                    continue
                a = min(1.0, (lo + 0.5 - (y + 0.5)), (y + 0.5) - (hi - 0.5)) * (1 - u ** 3)
                under = smoothstep((y + 0.5 - (lo - 1.2)) / 1.2)
                put(im, x, y, mix(ramp('qc_dusk', 4.6), ramp('qc_dusk', 7.4), under), 0.65 * max(0.0, min(1.0, a)))


# ---- the hills and the frozen lake

HZ = 33                                   # the lake's far shore


def dome(x, cx, half, h):
    u = (x - cx) / half
    return h * max(0.0, 1 - u * u) ** 0.6


def hill_top(x, art, far=False):
    """The skyline of the near hills (or the far ones): low rounded domes, higher at the sides; on the face, below row 26
    between the side columns."""
    k = 1.9 if art else 1.0
    if far:
        h = max(dome(x, 30, 13, 6.4), dome(x, 50, 11, 6.0), dome(x, 8, 10, 7.0))
    else:
        h = max(dome(x, -3, 17, 12.5), dome(x, 17, 11, 6.6), dome(x, 33, 8, 4.2), dome(x, 46, 9, 5.6),
                dome(x, 66, 15, 11.0))
    top = HZ - k * h - 0.35 * vnoise(x, 1, 2.5, 21 + far)
    if not art and 10.5 <= x <= 53.5:
        top = max(top, 26.2)
    return top


def hills(im, art):
    for far in ((True, False) if art else (False,)):
        pts = curve(lambda x: hill_top(x, art, far), 0, 64) + [(64, HZ + 0.5), (0, HZ + 0.5)]
        name = 'qc_laurentian_far' if far else 'qc_laurentian_hill'

        def col(x, y, far=far, name=name):
            top = hill_top(x + 0.5, art, far)
            d = y + 0.5 - top
            if far:
                return ramp(name, 4.2 - 0.25 * d + 0.6 * (vnoise(x, y, 4, 23) - 0.5))
            s = 2.0 + 0.4 * (vnoise(x, y, 2, 24) - 0.5)
            s += 2.2 * smoothstep((vnoise(x, y * 1.4, 5.5, 25) - 0.52) / 0.2)   # snowy clearings, large and smooth
            s += 1.4 * smoothstep(1.2 - d)                                       # the lit crest
            return ramp(name, s)
        paint(im, cover(pts), col)
        for x in range(N):                                    # the last light on the crest
            y = hill_top(x + 0.5, art, far)
            put(im, x, int(y + 0.5), ramp('qc_dusk', 5.0 if far else 4.2), 0.35)


def lake_shore_far(x):
    return HZ + 0.4 * (vnoise(x, 2, 3, 30) - 0.5)


def near_shore(x):
    """The near snowfield's edge over the lake: low on the left, rising to the cabin's knoll on the right."""
    base = 40.6 + 0.6 * vnoise(x, 3, 4, 31)
    return base - 3.0 * smoothstep((x - 33) / 9.0)


def lake(im, art):
    """The frozen lake: flat and pale under its snow, a gold-rose sheen under the far shore, lilac in long soft shadows."""
    for y in range(HZ, 44):
        for x in range(N):
            t = (y - HZ) / 7.0
            s = 7.4 - 1.8 * t + 0.4 * (vnoise(x * 0.3, y * 2, 3, 32) - 0.5)
            s -= 1.4 * smoothstep((vnoise(x * 0.25, y * 1.6, 4, 33) - 0.5) / 0.2)       # long lilac shadows
            s -= 1.2 * smoothstep((y + 3.0 - near_shore(x)) / 2.5)                     # the bank's shadow on the ice
            c = ramp('qc_snow', s)
            sheen = (1 - smoothstep((y - HZ - 0.5) / 3.5))                               # the sky's gold-rose on the ice
            c = mix(c, ramp('qc_dusk', 7.6 + 1.2 * sheen), 0.7 * sheen)
            put(im, x, y, c)
    for x in range(N):                                       # the far shore's dark fringe of small spruce
        y0 = lake_shore_far(x)
        tip = y0 - 0.6 - 2.2 * noise(x, 0, 34) * (noise(x // 2, 1, 35) > 0.35)
        for y in range(int(tip), int(y0) + 1):
            a = min(1.0, y + 1 - tip)
            put(im, x, y, ramp('qc_laurentian_hill', 1.0 + 0.6 * noise(x, y, 36)), a)
    # pressure ridges: thin pale lines that wander, each with a lilac shadow under it
    for x0, x1, y0, y1, seed in ((12, 31, 36.4, 35.6, 40), (19, 34, 38.6, 38.0, 41), (4, 12, 37.4, 37.8, 42)):
        for x in range(x0, x1 + 1):
            u = (x - x0) / (x1 - x0)
            y = y0 + (y1 - y0) * u + 0.5 * math.sin(x * 0.7 + seed)
            a = 0.75 * math.sin(math.pi * u) ** 0.5
            put(im, x, int(y), ramp('qc_snow', 10.0), a)
            put(im, x, int(y) + 1, ramp('qc_snow', 5.4), 0.6 * a)


# ---- far spruce: narrow, widening only from the tip down

def far_spruce(im, cx, foot, height, width, seed, tone=0.0):
    for y in range(int(foot - height), int(foot) + 1):
        t = (y - (foot - height)) / height
        w = width * (0.12 + 0.88 * t) * (0.85 + 0.3 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if a <= 0:
                continue
            s = 2.4 + tone + 0.8 * (noise(x, y, seed) - 0.5) - 0.8 * t
            put(im, x, y, ramp('qc_laurentian_spruce', s), a)
            if x + 0.5 < cx - w * 0.2 and noise(x, y, seed + 3) > 0.5 and y % 2 == seed % 2:
                put(im, x, y, ramp('qc_snow', 6.4), 0.75 * a)


def woods(im, art):
    """The dark stand of spruce on the point behind the cabin, its feet merging into one mass: the snowy roof's
    windbreak."""
    rnd = random.Random(301)
    x = 33.5
    trees = []
    while x < 64:
        ramp_up = smoothstep((x - 34) / 12.0)
        h = (rnd.uniform(2.0, 4.5) + 7.0 * ramp_up + 3.0 * vnoise(x, 0, 5, 302)) * (1.25 if art else 1.0)
        foot = 37.6 + rnd.uniform(-0.6, 0.6)
        trees.append((x, foot, h, rnd.randint(0, 999)))
        x += rnd.uniform(0.9, 2.3)
    for x, f, h, sd in sorted(trees, key=lambda t: -t[2]):
        top = f - h
        if not art and 10 <= x <= 54:
            top = max(top, 26.6)
        far_spruce(im, x, f, f - top, 1.8 + 0.2 * h, sd, tone=rnd.uniform(-0.3, 0.3))
    for x in range(33, N):
        for y in range(31, 39):
            if y >= 36.5 - 5 * smoothstep((x - 36) / 8.0):
                put(im, x, y, ramp('qc_laurentian_spruce', 1.2 + 0.6 * noise(x, y, 301)), 0.9)


# ---- the snowfield and the trail

def trail_mid(y):
    """The trail's middle at row y, from the cabin's door (row 45) to the panel's foot."""
    pts = [(43.0, 45.0), (40.4, 46.8), (37.6, 48.8), (35.0, 51.6), (34.0, 54.6), (34.6, 58.0), (36.6, 61.4), (38.0, 64.0)]
    if y <= pts[0][1]:
        return pts[0][0]
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if y <= yb:
            u = (y - ya) / (yb - ya)
            return xa + (xb - xa) * smoothstep(u) * 0.3 + (xb - xa) * u * 0.7
    return pts[-1][0]


def trail_half(y):
    return 0.9 + 5.8 * max(0.0, (y - 45.0) / 19.0) ** 1.1


def cast(x, y):
    """0..1: the long blue shadow the left spruce casts over the snow toward the trail, where its snow falls."""
    ax, ay, bx, by = 8.0, 43.0, 26.0, 50.0
    dx, dy = bx - ax, by - ay
    u = max(0.0, min(1.0, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)))
    d = math.hypot(x - ax - u * dx, y - ay - u * dy)
    w = 5.6 - 2.4 * u
    return smoothstep((w - d) / (0.9 * w)) * (1 - smoothstep((u - 0.6) / 0.4))


def snowfield(im, art):
    """Deep snow from the lake's edge to the panel's foot: long folds, pink-cream where the last light reaches the
    crests, blue in the hollows, and a long blue fold across the foreground where the hare runs."""
    for x in range(N):
        top = near_shore(x)
        for y in range(int(top), N):
            d = (y - top) / (N - top)
            fold = math.sin(x * 0.11 - y * 0.42 + 2.2 * vnoise(x, y, 12, 41))
            s = 7.2 + 1.6 * fold - 0.8 * d + 0.5 * (vnoise(x, y, 5, 42) - 0.5)
            lane = math.exp(-((y - 51.2 - 0.03 * (x - 32)) / 3.4) ** 2)               # the hare's blue fold
            s -= 4.0 * lane
            s -= 3.6 * cast(x + 0.5, y + 0.5)                                            # the left spruce's shadow
            s -= 1.2 * smoothstep((y - 59) / 5)
            s += 1.4 * math.exp(-(y - top) / 1.6)                                          # the bank's lit crest
            put(im, x, y, ramp('qc_snow', s), min(1.0, y + 1 - top))
        put(im, x, int(top), ramp('qc_snow', 9.4), 0.7)                                # the bank's lit lip
        put(im, x, int(top) - 1, ramp('qc_snow', 3.6), 0.6)                           # a blue line on the ice under it


def trail(im):
    """A trodden trough of snowshoe prints: two staggered lines of oval prints in blue shadow, a lit lip on the left
    bank (toward the light) and a blue one on the right."""
    for y in range(44, N):
        m, h = trail_mid(y + 0.5), trail_half(y + 0.5)
        for x in range(int(m - h - 2), int(m + h + 3)):
            u = (x + 0.5 - m) / h
            if abs(u) > 1.35:
                continue
            inside = smoothstep((1.0 - abs(u)) / 0.35)
            put(im, x, y, ramp('qc_snow', 3.8 - 0.5 * u + 0.4 * (vnoise(x, y, 2, 45) - 0.5)), 0.9 * inside)
            if -1.35 < u < -0.9:
                put(im, x, y, ramp('qc_snow', 9.6), 0.7 * (1 - abs(u + 1.12) / 0.23))
            if 0.95 < u < 1.35:
                put(im, x, y, ramp('qc_snow', 4.6), 0.45 * (1 - abs(u - 1.15) / 0.2))
    # the prints: ovals, staggered left and right, larger toward the viewer
    y = 46.2
    side = -1
    while y < N + 2:
        m, h = trail_mid(y), trail_half(y)
        size = 0.35 + (y - 45) / 19.0                     # 0.35 at the door, 1.35 at the foot
        px = m + side * 0.36 * h
        rw, rh = 0.55 + 0.55 * size, 0.6 + 1.0 * size
        for yy in range(int(y - rh - 1), int(y + rh + 2)):
            for xx in range(int(px - rw - 1), int(px + rw + 2)):
                d = ((xx + 0.5 - px) / rw) ** 2 + ((yy + 0.5 - y) / rh) ** 2
                if d < 1.25:
                    a = smoothstep((1.25 - d) / 0.5)
                    put(im, xx, yy, ramp('qc_snow', 1.8 + 0.9 * (yy + 0.5 > y)), 0.8 * a)
        y += 1.0 + 1.7 * size
        side = -side


def glow_spill(im):
    """The window's and the lantern's warm light on the snow before the cabin."""
    for cx, cy, rx, ry, a0 in ((48.5, 45.6, 4.5, 1.6, 0.42), (40.6, 45.4, 3.0, 1.4, 0.38)):
        for y in range(int(cy - ry - 1), int(cy + ry + 2)):
            for x in range(int(cx - rx - 1), int(cx + rx + 2)):
                g = 1 - ((x + 0.5 - cx) / rx) ** 2 - ((y + 0.5 - cy) / ry) ** 2
                if g > 0:
                    put(im, x, y, ramp('qc_lamp', 7.0), a0 * g)


# ---- the cabin

CAB = {'x0': 39, 'x1': 51, 't': 37, 'b': 44, 'g': 4, 'dg': 1.0, 'ridge': 30.4}
CHIMNEY = (55, 28)                        # its left column and top row: in the right side column on the face
DOOR = (42, 43)                           # the door's columns; the trail ends at its foot


def cabin(im):
    x0, x1, t, b, g, dg, ry = CAB['x0'], CAB['x1'], CAB['t'], CAB['b'], CAB['g'], CAB['dg'], CAB['ridge']
    gx0, gx1 = x1 + 1, x1 + 1 + g
    # ---- the gable end, receding to the right, in shade: logs with their seams
    gable = [(gx0, b + 1), (gx0, t), (gx0 + g / 2, ry + 1.0), (gx1, t - dg), (gx1, b + 1 - dg)]
    paint(im, cover(gable), lambda x, y: ramp('qc_laurentian_log', 2.8 if (y - t) % 2 == 0 else 1.4))
    # ---- the front wall: round logs, each a lit top and a dark seam
    for y in range(t, b + 1):
        for x in range(x0, x1 + 1):
            top = (y - t) % 2 == 0
            s = (4.8 if top else 2.4) + 0.5 * (vnoise(x, y, 2, 61) - 0.5) - 0.6 * (y - t) / (b - t)
            put(im, x, y, ramp('qc_laurentian_log', s))
    # the notched corners: pale log ends standing out on every second course
    for y in range(t, b + 1, 2):
        put(im, x0 - 1, y, ramp('qc_laurentian_wood', 5.2))
        put(im, gx0, y, ramp('qc_laurentian_wood', 3.8))
    # ---- the window: one warm pane, no bars, a dark frame and a snowy sill
    wx = (47, 48, 49)
    for x in range(46, 51):
        for y in (38, 39, 40, 41):
            put(im, x, y, ramp('qc_laurentian_log', 0.8))
    for y in (39, 40):
        for x in wx:
            put(im, x, y, ramp('qc_window', 9.0 - 1.4 * (y - 39) - 0.3 * (x - 47)))
    for x in range(46, 51):
        put(im, x, 41, ramp('qc_snow', 8.8))
    # ---- the door: dark planks under a lintel
    d0, d1 = DOOR
    for x in range(d0 - 1, d1 + 2):
        put(im, x, 38, ramp('qc_laurentian_log', 0.8))
    for y in range(39, b + 1):
        for x in (d0, d1):
            put(im, x, y, ramp('qc_laurentian_wood', 1.2 if x == d0 else 2.0))
    # ---- the lantern on the wall left of the door, lower than the window: a dark cap over a warm glass
    put(im, d0 - 2, 40, ramp('qc_laurentian_stone', 1.0))
    put(im, d0 - 2, 41, ramp('qc_lamp', 9.6))
    put(im, d0 - 2, 42, ramp('qc_lamp', 7.0))
    # ---- the snowshoes leaning on the wall right of the door: two long pale frames with dark webbing
    for sx, top in ((d1 + 2, 39), (d1 + 3, 40)):
        for y in range(top, b + 1):
            edge = y in (top, b)
            put(im, sx, y, ramp('qc_laurentian_wood', 5.4 if edge else (4.4 if sx == d1 + 2 else 3.6)))
    # ---- the roof's front plane, under thick snow, shading toward the eave
    eave_l, eave_r = x0 - 1.8, gx0 + 0.8
    plane = [(eave_l, t + 0.3), (x0 + g / 2 - 0.6, ry), (gx0 + g / 2, ry), (eave_r, t + 0.3)]
    paint(im, cover(plane), lambda x, y: ramp('qc_snow', 9.0 - 2.4 * (y - ry) / (t - ry)
                                                + 0.6 * (vnoise(x, y, 3, 63) - 0.5)))
    for x in range(int(x0 + g / 2), int(gx0 + g / 2) + 1):                 # the ridge's lit crest
        put(im, x, int(ry), ramp('qc_snow', 10.0), 0.7)
    lip = curve(lambda x: t - 0.1 + 0.5 * (vnoise(x, 4, 2, 64) - 0.5), eave_l, eave_r)
    paint(im, cover(lip + [(eave_r - 0.3, t + 1.2), (eave_l + 0.3, t + 1.2)]),
          lambda x, y: ramp('qc_snow', 9.2 if y <= t else 6.4))
    # ---- the far rake over the gable: snow, flaring at the foot
    rk = [(gx0 + g / 2, ry - 0.6), (gx1 + 1.2, t - dg + 0.6), (gx1 + 0.4, t - dg + 1.4), (gx0 + g / 2 - 0.3, ry + 0.9)]
    paint(im, cover(rk), ramp('qc_snow', 7.4))
    # ---- the fieldstone chimney on the gable end: rounded stones, lit on the left, a cap of snow
    cx, top = CHIMNEY
    for y in range(top, b):
        for x in (cx, cx + 1):
            s = (6.4 if x == cx else 4.4) + 1.4 * (noise(x, y, 66) - 0.5) - 0.8 * ((x + y) % 3 == 0)
            put(im, x, y, ramp('qc_laurentian_stone', s))
    put(im, cx - 1, top + 1, ramp('qc_laurentian_stone', 3.6))
    put(im, cx + 2, top + 1, ramp('qc_laurentian_stone', 2.6))
    put(im, cx, top, ramp('qc_snow', 9.4))
    put(im, cx + 1, top, ramp('qc_snow', 7.8))
    put(im, cx - 1, top, ramp('qc_snow', 8.4), 0.8)
    put(im, cx + 2, top, ramp('qc_snow', 6.4), 0.6)
    # ---- the woodpile against the left wall, under snow but for a few log ends
    for y in range(41, 45):
        for x in range(34, 38):
            put(im, x, y, ramp('qc_laurentian_log', 1.2))
    for x, y in ((35, 42), (37, 42), (34, 43), (36, 43), (35, 44), (37, 44)):
        put(im, x, y, ramp('qc_laurentian_wood', 4.4 + 0.8 * noise(x, y, 67)))
    heap = curve(lambda x: 40.8 - 1.2 * max(0.0, 1 - ((x - 36.0) / 3.2) ** 2) + 0.3 * (noise(int(x), 0, 68) - 0.5),
                 32.6, 39.2)
    paint(im, cover(heap + [(39.2, 41.8), (32.6, 41.8)]), lambda x, y: ramp('qc_snow', 9.2 if y < 41 else 7.6))
    # ---- drifts against the front wall
    drift = curve(lambda x: b - 0.3 - 0.9 * vnoise(x, 3, 2.5, 69), x0 - 5, gx1 + 3)
    paint(im, cover(drift + [(gx1 + 3, b + 2.5), (x0 - 5, b + 2.5)]),
          lambda x, y: ramp('qc_snow', 8.2 - 1.4 * smoothstep((y - b + 1) / 2.5)))


# ---- near spruce, heavy with snow (after spruce() in lapland_reindeer.py)

def snow(s):
    return ramp('qc_snow', s)


def fir(s):
    return ramp('qc_laurentian_spruce', s)


def spruce(im, foot, tiers, bow, seed=0, tone=0.0, mods=None):
    """A spruce under deep snow. tiers, from the foot up: (column, row, half width, snow thickness, needle rows); bow: the
    top as blobs of snow (column, row, radius). mods: {tier index: (bare(x, y) 0..1, lift(u) rows)} for the branch that
    loses its snow: bare is how much of the cushion is gone, lift how far the tip rises (u: -1..1 across the tier)."""
    bx, by = foot
    for y in range(by - 6, by + 1):
        for x in (bx - 1, bx):
            put(im, x, y, ramp('qc_laurentian_log', 1.2))
    for i, (cx, y, w, thick, dark) in enumerate(tiers):
        bare, lift = (mods or {}).get(i, (None, None))
        for x in range(math.floor(cx - w), math.ceil(cx + w) + 1):
            u = (x - cx) / (w + .3)
            if abs(u) >= 1:
                continue
            dy = lift(u) if lift else 0.0
            sag = 1.6 * abs(u) ** 1.8 + 0.8 * (noise(x // 2, i, seed + 1) - .5) - dy
            top = y - thick * (1 - abs(u) ** 2.6) ** .5 + sag * .6
            low = y + sag
            if abs(u) < .93:
                for yy in range(round(low), round(low + dark + 1.8 * noise(x, i, seed + 7) - 1.2 * u * u) + 1):
                    put(im, x, yy, fir((4.2 if u < -.1 else 2.4) + 1.8 * (noise(x, yy, seed) - .5) - .5 * (yy - low) + .4 * tone))
            for yy in range(round(top), round(low) + 1):
                s = 9.0 - 3.8 * smoothstep((u + .3) / 1.1) - 3.0 * smoothstep((yy - top - .6) / max(2.0, low - top)) + tone
                a = bare(x, yy) if bare else 0
                c = snow(s) if a <= 0 else mix(snow(s), fir(1.8 + 2.6 * noise(x // 2, yy, 13)), a)
                put(im, x, yy, c)
    for x, y, r in bow[2:] or bow:
        reach = r + 2.6
        for yy in range(math.floor(y), math.ceil(y + reach)):
            for xx in range(math.ceil(x - r + .6), math.floor(x + r - .6) + 1):
                if noise(xx, yy, seed + 5) > .35 or yy < y + reach - 1.2:
                    put(im, xx, yy, fir(3.4 if xx < x else 2.0))
    lx, ly, lr = bow[-1]
    for j in range(1, 5):                                    # the leader: a dark spire, one pixel, widening down
        yy = math.floor(ly - lr) - j
        put(im, round(lx - 0.5), yy, fir(2.6 + 0.3 * j), 1.0 if j < 4 else 0.6)
    for x, y, r in bow:
        for yy in range(math.floor(y - r), math.ceil(y + r * .55) + 1):
            for xx in range(math.floor(x - r), math.ceil(x + r) + 1):
                if math.hypot(xx - x, (yy - y) * 1.1) <= r:
                    put(im, xx, yy, snow(8.4 + tone - 1.5 * (xx - x) / r - 1.6 * (yy - y) / r))


DROP_TIER = 2                             # the left spruce's branch that drops its snow


def left_spruce(art):
    tiers = [(3.0, 58.4, 10.2, 3.4, 3.2), (4.2, 50.8, 9.4, 3.2, 3.2), (4.2, 42.8, 10.4, 3.2, 3.0),
             (2.4, 35.4, 7.2, 3.0, 3.0), (3.4, 28.2, 5.2, 2.8, 2.8), (2.2, 21.4, 4.8, 2.6, 2.6),
             (3.0, 15.0, 3.4, 2.2, 2.6)]
    bow = [(2.8, 10.6, 1.5)]
    if art:
        tiers = tiers[:3] + [(3.4, 35.0, 7.6, 3.0, 3.0), (3.2, 27.8, 6.6, 2.8, 2.8), (3.0, 21.0, 5.6, 2.6, 2.6),
                             (3.0, 14.6, 4.4, 2.2, 2.6)]
        bow = [(3.0, 10.4, 1.7)]
    return (3, 62), tiers, bow


def right_spruce(art):
    tiers = [(64.0, 59.0, 10.8, 3.4, 3.2), (65.0, 51.0, 9.0, 3.2, 3.2), (64.2, 44.2, 8.6, 3.2, 3.0),
             (64.8, 37.0, 6.6, 3.0, 3.0), (64.2, 30.0, 6.2, 2.8, 2.8), (64.8, 23.4, 4.6, 2.6, 2.6),
             (64.5, 16.4, 3.8, 2.2, 2.6)]
    bow = [(63.8, 12.2, 1.5)]
    if art:
        tiers = tiers[:4] + [(64, 29.6, 7.0, 2.8, 2.8), (64, 22.8, 5.8, 2.6, 2.6), (64, 16.4, 4.6, 2.2, 2.6)]
        bow = [(63.4, 12.0, 1.7)]
    return (63, 63), tiers, bow


# ---- the still picture

_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        sky(im, art)
        hills(im, art)
        lake(im, art)
        woods(im, art)
        snowfield(im, art)
        cabin(im)
        trail(im)
        glow_spill(im)
        _STILL[art] = im
    return _STILL[art]


# ---- the story, by pose

SLIDE = 3              # the clump sags at SLIDE, lets go at SLIDE + 1, lands at SLIDE + 4
REGROW = (12, 26)      # new snow settles back on the branch over these poses


def branch_mods(p):
    """The dropping branch at pose p: how bare its cushion's tip is, and how far the tip lifts (negative: sags)."""
    def tip(u):
        return smoothstep((u - 0.25) / 0.45)
    if p == SLIDE:
        return {DROP_TIER: (None, lambda u: -0.9 * tip(u))}
    if p < SLIDE + 1 or p >= REGROW[1]:
        return {}
    grown = smoothstep((p - REGROW[0]) / (REGROW[1] - REGROW[0])) if p >= REGROW[0] else 0.0
    spring = {SLIDE + 1: 1.4, SLIDE + 2: 0.9}.get(p, 0.6 * (1 - grown))

    def bare(x, y):
        u = (x - 4.2) / 10.7
        gone = tip(u)
        if gone <= 0:
            return 0
        a = gone * (1 - smoothstep((1.3 * grown - 0.8 * vnoise(x, y, 2.0, 82) + 0.15) / 0.4))
        return round(4 * a) / 4
    return {DROP_TIER: (bare, lambda u: spring * tip(u))}


def falling(im, p):
    """The clump on its way down: broad and soft, breaking up as it falls, then powder on the snow."""
    q = p - SLIDE - 1
    if q < 0:
        return
    if q <= 2:
        cy = (44.2, 46.6, 49.0)[q]
        half = (3.0, 3.4, 3.8)[q]
        cx = 14.4 + 0.6 * q
        for x in range(int(cx - half - 1), int(cx + half + 2)):
            u = (x + 0.5 - cx) / half
            if abs(u) >= 1:
                continue
            top = cy - (1.6 - 0.3 * q) * (1 - u * u) ** 0.6 + 0.6 * (noise(x, q, 71) - 0.5) * q
            low = cy + (0.9 + 0.2 * q) * (1 - abs(u) ** 2.4) ** 0.5
            for y in range(round(top), round(low) + 1):
                if q == 2 and noise(x, y, 72) < 0.3:
                    continue
                put(im, x, y, snow(9.8 - 5.4 * smoothstep((y + 0.5 - top - 0.6) / max(1.2, low - top - 0.6)) - 0.6 * smoothstep(u)))
        if q >= 1:                                     # a few crumbs falling beside it
            for dx, dy in ((-2.6, -2.2), (2.8, -3.0)):
                put(im, int(cx + dx), int(cy + dy * (1.2 - 0.3 * q)), snow(8.0), 0.8)


def fallen(im, p):
    """Where the clump landed: powder spreading over the snow and fading, and a small new mound that sinks away."""
    q = p - SLIDE - 1
    if 3 <= q < 9:
        t = q - 3
        for x in range(6, 26):
            for y in range(42, 54):
                d = math.hypot((x + 0.5 - 15.0) / (3.2 + 1.2 * t), (y + 0.5 - 49.0 + 0.6 * t) / (1.8 + 0.5 * t))
                a = (0.75 - 0.11 * t) * smoothstep((1.05 - d - 0.4 * vnoise(x, y + t, 2.4, 73)) / 0.5)
                if a > 0:
                    put(im, x, y, snow(9.2), round(6 * a) / 6)
    if 3 <= q < 14:
        left = 1.0 - smoothstep((q - 7) / 7.0)
        for x in range(11, 20):
            u = (x + 0.5 - 15.2) / 4.0
            if abs(u) >= 1:
                continue
            top = 50.0 - 1.6 * left * (1 - u * u) ** 0.7
            for y in range(round(top), 51):
                put(im, x, y, snow(9.2 - 2.0 * smoothstep((u + 0.2) / 1.1)), left)


# The snowshoe hare, side view facing right. W lit white, w its lilac shade, v the deeper shade underneath, e the dark ear
# tips (never an eye: the head has no dark dot), s its blue shadow on the snow. Poses: 'crouch' on the ground between
# hops, ears laid back; 'leap' stretched out in the air, ears back; 'sit' sitting up on the trail with its ears raised.
HARE = {
    'crouch': ['...ee....',
               '....eWW..',
               '..wWWWWW.',
               '.wWWWWWWW',
               'wWWWWWWv.',
               '.vvwvvv..'],
    'leap':   ['..ee......',
               '....eWWW..',
               '.wWWWWWWWW',
               'wWWWWw.vW.',
               'v.......v.'],
    'sit':    ['....e.e.',
               '....W.W.',
               '....WWW.',
               '...wWWWW',
               '....wWW.',
               '..wWWWW.',
               '.wWWWWW.',
               'wWWWWWw.',
               '.vvWvvv.'],
}


def hare_legend():
    return {'W': ramp('qc_laurentian_hare', 9.8), 'w': ramp('qc_laurentian_hare', 7.6),
            'v': ramp('qc_laurentian_hare', 3.0), 'e': '#2A2242'}


# the hare's place and pose at each pose of the loop: (left column, foot row, sprite); None: out of sight
HARE_PATH = {10: (11, 53, 'leap'), 11: (14, 54, 'crouch'), 12: (17, 53, 'leap'),
             13: (20, 54, 'crouch'), 14: (23, 53, 'leap'), 15: (26, 54, 'crouch'), 16: (29, 53, 'leap'),
             17: (31, 54, 'crouch'), 18: (31, 54, 'sit'), 19: (31, 54, 'sit'), 20: (31, 54, 'sit'),
             21: (31, 54, 'crouch'), 22: (34, 53, 'leap'), 23: (37, 54, 'crouch'), 24: (40, 53, 'leap'),
             25: (43, 54, 'crouch'), 26: (46, 53, 'leap'), 27: (49, 54, 'crouch'), 28: (52, 53, 'leap')}


def hare(im, p):
    at = HARE_PATH.get(p)
    if not at:
        return
    x0, foot, name = at
    rows = HARE[name]
    y0 = foot - len(rows) + 1
    air = name == 'leap'
    # its blue shadow on the snow: under it, and stretched behind it (to the left, away from the light)
    sx0, sx1 = x0 - 1, x0 + len(rows[0]) - 1
    for x in range(sx0, sx1 + 1):
        u = (x + 0.5 - (sx0 + sx1 + 1) / 2) / ((sx1 - sx0 + 1) / 2)
        a = 0.6 * max(0.0, 1 - u * u) ** 0.5
        put(im, x, (foot + 1) if air else foot + 1, ramp('qc_snow', 2.6), a * (0.6 if air else 1.0))
    for j, row in enumerate(rows):                    # a blue rim behind its back, so white reads on white
        for i, ch in enumerate(row):
            if ch in 'Ww' and (i == 0 or row[i - 1] not in 'Wwve'):
                put(im, x0 + i - 1, y0 + j, ramp('qc_snow', 3.2), 0.55)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in hare_legend():
                put(im, x0 + i, y0 + j, hare_legend()[ch])


# ---- smoke and flakes

def smoke(im, art, b):
    """Smoke rising from the chimney into the still air: one soft unbroken column, dense and pale at the chimney,
    widening and thinning as it climbs, its curls drifting up half a row a pose (16 rows a loop, so the pattern repeats
    each loop), swelling and thinning once a loop. On the face it rises in the right side column; in the art version it
    leans out over the sky."""
    cx, top = CHIMNEY[0] + 1.0, CHIMNEY[1]
    side = -1 if art else 1
    rise = 0.5 * b
    swell = 0.86 + 0.14 * math.cos(2 * math.pi * (b / BEATS + 0.2))
    H = 26
    for y in range(max(0, int(top - H)), int(top)):
        up = top - y
        w = 0.9 + 0.1 * up
        lean = side * (0.012 if art else 0.004) * up * up
        drift = 0.6 * math.sin(2 * math.pi * ((y + rise) / 16.0 + 0.3))
        mid = cx + lean + drift * smoothstep(up / 8)
        curl = 0.78 + 0.22 * math.cos(2 * math.pi * ((y + rise) / 8.0 + 0.2))
        fade = smoothstep((up + 0.6) / 1.6) * (1 - smoothstep((up - 0.35 * H) / (0.65 * H)))
        for x in range(int(mid - w - 2), int(mid + w + 3)):
            d = abs(x + 0.5 - mid) / (w + 0.35)
            a = math.exp(-2.2 * d * d) * curl * fade * swell * 0.92
            if a < 0.04:
                continue
            if not art and y <= 27:
                a *= smoothstep(((x + 0.5) - 55.4) / 2.0)
                if a < 0.04:
                    continue
            lit = smoothstep((mid - (x + 0.5)) / w * 0.8 + 0.4)
            c = mix(ramp('qc_snow', 9.4 - 2.0 * smoothstep(up / 14)), ramp('qc_dusk', 8.2), 0.3 * lit)
            put(im, x, y, c, a)


def still_fade(x, y, art):
    if art:
        return 1.0
    if 10 <= x <= 54 and y <= 27:
        return 0.0
    return 1.0


def flakes(depth):
    rnd = random.Random(240 + depth)
    period, count = ((32, 5), (64, 4))[depth]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.0), rnd.random(), period)
            for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def snowfall(im, art, b, depth):
    for x0, ph, sw, sp, period in FLAKES[depth]:
        y = (ph + b / BEATS) * period - period
        while y < N + 2:
            x = x0 + sw * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth == 0 else (['oo', 'o.'] if int(x0) % 2 else ['o', 'o'])
            for q, (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                c = '#A8B0E8' if depth == 0 else '#E4E2FA'
                put(im, *q, c, a * (.5 if depth == 0 else .8) * still_fade(*q, art))
            y += period


# ---- frames

def frame_at(b, art):
    im = still(art).copy()
    smoke(im, art, b)
    snowfall(im, art, b, 0)
    fallen(im, b)
    hare(im, b)
    foot, tiers, bow = right_spruce(art)
    spruce(im, foot, tiers, bow, seed=5, tone=-0.3)
    foot, tiers, bow = left_spruce(art)
    spruce(im, foot, tiers, bow, seed=3, mods=branch_mods(b))
    falling(im, b)
    snowfall(im, art, b, 1)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {b: np.clip(frame_at(b, art), 0, 255).round() for b in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'trail')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
