"""tagish-ice-fishing: Ice Fishing, a design of the Yukon series.

The picture. A late-winter evening on Tagish Lake in the southern Yukon. The frozen lake lies vast, flat and open under
its snow, a smooth blue-lilac crossed by a few long soft wind ripples, the low sun catching pink on their lips only
toward the sunset. Low dark mountains with a ragged fringe of spruce stand round the far shore, their sunward
slopes touched with rose. Above them a wide evening sky runs from deep blue overhead through violet to a band of pink
and gold low over the far shore, brightest to the right where the sun has just gone down, and one bright star shows high
on the left. In the foreground lies a single round hole drilled in the ice: dark blue-black water inside a ring of grey
slush and broken ice, the far inside wall showing the ice's blue thickness, a little heap of ice shavings beside it. A
short jigging rod rests on a small wooden stand on the right, its tip over the hole and its line dropping into the
water, with a small red pail beyond its butt. On the left stand a folding camp stool with a red canvas seat and a green
thermos. Boot prints lead away from behind the hole across the snow toward the far shore, smaller as they go. A whiskey
jack (a grey jay: grey back, pale face and breast, a dark nape) sits on the stool, waiting. No people, signs or
lettering.

Something alive. The rod tip twitches twice and then bends; a small fish (silver-green with a pink side) bursts out of
the hole onto the snow and the rod springs straight; the fish flips twice on the snow, the whiskey jack hops along the
stool toward it and cocks its head; the fish flips back into the hole with a small splash and a ring on the water, and
the jay hops back. The pink low in the sky deepens a little and eases back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the quiet hole, the rod still, the jay on the stool. The
fish and the jay are fixed hand-drawn sprites, mirrored for direction and never rotated, and every pose of them is held
while the other moves (FISH, JAY).

How it is drawn. Shapes are polygons filled with their coverage, as in aurora_tent.py, and every material is a ramp: the
Yukon series' yk_ ramps and warm_snow() from aurora_tent.py, and this design's yk_tagish_dusk (the sky low over the far
shore, violet through rose to a pale gold), yk_tagish_water (the dark water in the hole), yk_tagish_canvas (the stool's
red canvas and the pail), yk_tagish_jay (the whiskey jack's greys) and yk_tagish_fish (the fish's silver-green and
pink).

The face. The clock and the date sit on the still deep-blue sky in the series' cream and pale gold pair. The far
mountains rise only in the side columns; across the middle they stay below row 28, and the sky there deepens only below
row 28, so nothing at x 10-54 above row 28 changes. The art version raises the mountains across the middle, lifts the
pink higher up the sky and lays a few long thin streaks of cloud across it, lit pink and gold from below.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'tagish-ice-fishing'
FRAMES, SPEED = 48, 200
META = {"title": "Ice Fishing", "category": "nature",
        "description": "A lone ice-fishing hole on frozen Tagish Lake in the Yukon under a pink evening sky: a fish "
                       "flips out onto the snow and back while a whiskey jack watches from the stool. "
                       "#yukon #icefishing #pixelart"}
TEXT = ('#FFF6E2', '#FFD596')

# ---- the Yukon series' light (aurora_tent.py): blue polar twilight, pink low sun on snow, the aurora's green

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
    # the sky low over the far shore at dusk: violet, rose, pink, a pale gold where the sun went down
    'yk_tagish_dusk': pk.make_ramp(['#4A4C96', '#6E5AA2', '#A06AA6', '#D27FA6', '#F29CA6', '#FFBCA4', '#FFD8A8',
                                    '#FFEEC4']),
    # the water in the hole: near-black blue to a deep teal-blue
    'yk_tagish_water': pk.make_ramp(['#03061A', '#060E2A', '#0A1A3E', '#102A52', '#1C4068', '#2E5C84']),
    # the stool's red canvas in the dusk: shade to the low sun's lit edge
    'yk_tagish_canvas': pk.make_ramp(['#2A0E2A', '#561830', '#86223A', '#B03644', '#D85A56', '#F08A74']),
    # the whiskey jack: dark nape through grey back to its pale face and breast
    'yk_tagish_jay': pk.make_ramp(['#1A1A30', '#34344E', '#545670', '#7C7E96', '#AAACBE', '#D8D8E2', '#F4F2F2']),
    # the fish: dark olive-green back, silver-green flank, its pink side, pale belly
    'yk_tagish_fish': pk.make_ramp(['#1C3436', '#2E5450', '#4E7C6C', '#86A890', '#C4D4BC', '#EEF2E4']),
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

# ---- polygons with smooth edges (aurora_tent.py)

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


def warm_snow(level):
    """Snow in warm light (aurora_tent.py), from lilac through the low sun's rose to a pale amber: never olive."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


# ---- the story, by pose (0..31)

DEEPEN = ((4, 12), (20, 29))          # the pink low in the sky deepens a little and eases back


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


# The rod's tip, by pose: 0 still, 1 a twitch (one row down), 2 and 3 bending, then straight again as the fish
# comes off the hook.
ROD = {4: 1, 8: 1, 10: 2, 11: 3}

# The fish, by pose: (sprite, facing right?, x, y of its top-left). It bursts out of the hole leftward, lands, flips
# twice on the snow (turning over each time), and leaps back. Then a splash and a ring on the water in the hole.
FISH = {
    12: ('up', False, 27, 47),
    13: ('flat', False, 20, 58), 14: ('flat', False, 20, 58), 15: ('flat', False, 20, 58),
    16: ('up', True, 15, 55),
    17: ('flat', True, 15, 59), 18: ('flat', True, 15, 59), 19: ('flat', True, 15, 59),
    20: ('up', False, 19, 55),
    21: ('flat', False, 21, 58), 22: ('flat', False, 21, 58),
    23: ('down', True, 25, 51),
}
SPLASH = {12: 'burst', 24: 'splash', 25: 'ring', 26: 'ring2'}

# The whiskey jack, by pose: (sprite, x of its left edge, rows up off the seat). It waits on the stool's left end, hops
# right toward the fish, cocks its head, and hops back. Every hop is an air pose and then a landing.
JAY_HOME = 3
JAY = {14: ('hop', 4, 1), 15: ('sit', 5, 0), 16: ('sit', 5, 0), 17: ('hop', 6, 1), 18: ('sit', 7, 0),
       19: ('cock', 7, 0), 20: ('cock', 7, 0), 21: ('cock', 7, 0), 22: ('sit', 7, 0),
       23: ('sit', 7, 0), 24: ('sit', 7, 0), 25: ('hop', 6, 1), 26: ('sit', 5, 0),
       27: ('hop', 4, 1), 28: ('sit', JAY_HOME, 0)}

# ---- sky

HORIZON = 36                           # the lake's far shore


def sky_stops(art):
    """The sky, top to bottom: deep blue overhead, violet, then a wide band of pink and gold over the far shore. On the
    face it stays deep enough behind the clock and the date for the cream pair, and turns pink below row 25; the art
    version's pink climbs higher."""
    if art:
        return [(0, ramp('yk_twilight', 2.0)), (8, ramp('yk_twilight', 2.8)), (15, ramp('yk_twilight', 3.7)),
                (20, ramp('yk_tagish_dusk', 0.6)), (25, ramp('yk_tagish_dusk', 2.0)), (29, ramp('yk_tagish_dusk', 3.3)),
                (33, ramp('yk_tagish_dusk', 4.6)), (36, ramp('yk_tagish_dusk', 5.6)), (63, ramp('yk_tagish_dusk', 5.6))]
    return [(0, ramp('yk_twilight', 2.1)), (10, ramp('yk_twilight', 2.9)), (19, ramp('yk_twilight', 3.6)),
            (25, ramp('yk_twilight', 4.2)), (28, ramp('yk_tagish_dusk', 1.2)), (31, ramp('yk_tagish_dusk', 2.9)),
            (34, ramp('yk_tagish_dusk', 4.4)), (36, ramp('yk_tagish_dusk', 5.6)), (63, ramp('yk_tagish_dusk', 5.6))]


def sky_colour(y, art=False):
    return pk.stops_colour(sky_stops(art), y)


STAR = (6, 6)


def sky(im, p, art):
    deep = env(p, DEEPEN)
    for y in range(HORIZON + 1):
        base = arr(sky_colour(y, art))
        for x in range(N):
            im[y, x] = base
            # the glow where the sun went down, off the panel to the right: broad, soft, no disc
            g = math.exp(-((x - 68) / 30.0) ** 2) * smoothstep((y - (18 if art else 23)) / 14.0)
            put(im, x, y, ramp('yk_tagish_dusk', 5.4 + 1.6 * smoothstep((y - 26) / 9)), 0.85 * g)
            # the pink deepens a little low in the sky; on the face only below row 28
            k = smoothstep((y - 24) / 10.0) * (1.0 if art else smoothstep((y - 28.5) / 3.5))
            a = round(deep * k * 0.32 * 10) / 10
            if a > 0:
                put(im, x, y, ramp('yk_pink_sun', 2.6), a)
    if art:
        clouds(im)
    # one bright star high on the left: a bright pixel with a faint glow to one side, never a plus
    x, y = STAR
    put(im, x, y, '#FFFBF0')
    put(im, x + 1, y, '#C8C8F0', 0.35)
    put(im, x, y + 1, '#C8C8F0', 0.2)
    for sx, sy, a in ((20, 3, .35), (45, 2, .3), (58, 9, .3), (33, 1, .25)):
        if art or not (10 <= sx <= 54):
            put(im, sx, sy, '#E8EAFF', a)


CLOUDS = [(46.0, 12.6, 18.0, 601), (18.0, 17.4, 16.0, 602), (52.0, 21.6, 14.0, 603), (8.0, 23.4, 10.0, 604)]


def clouds(im):
    """In the art version: a few long thin streaks of cloud high in the evening sky, violet on top and lit pink and gold
    underneath by the sun below the horizon, brighter toward the sunset."""
    for cx, cy, half, seed in CLOUDS:
        for x in range(int(cx - half - 1), int(cx + half + 2)):
            u = (x + 0.5 - cx) / half
            if abs(u) >= 1:
                continue
            th = (1 - u * u) * (0.9 + 0.5 * vnoise(x, 0, 3, seed))
            mid = cy + 0.6 * math.sin(x / 7.0 + seed)
            for y in range(int(mid - 2), int(mid + 3)):
                d = (y + 0.5 - mid) / max(0.3, th)
                a = math.exp(-1.6 * d * d) * smoothstep((1 - abs(u)) / 0.4) * 0.8
                if a < 0.05:
                    continue
                sun = math.exp(-((x - 64) / 40.0) ** 2)
                c = ramp('yk_tagish_dusk', 1.6 + 2.6 * smoothstep(d + 0.4) + 1.6 * sun)
                put(im, x, y, c, round(a * 10) / 10)


# ---- the far mountains and shore

def peak(x, cx, half, h, skew=0.0):
    u = (x - cx) / half
    u = u * (1 + skew) if u < 0 else u * (1 - skew)
    return h * max(0.0, 1 - abs(u)) ** 1.2


def ridge_top(x, art):
    """Low mountains round the far shore. On the face they rise only in the side columns, below row 28 elsewhere."""
    if art:
        h = max(peak(x, 4, 16, 10, 0.15), peak(x, 22, 13, 6, -0.1), peak(x, 38, 11, 4.5), peak(x, 56, 16, 8.5, -0.2),
                1.5 + vnoise(x, 0, 3, 510))
    else:
        h = max(peak(x, 1, 13, 15, 0.1), peak(x, 22, 13, 5.5, -0.1), peak(x, 38, 11, 4.5), peak(x, 63, 13, 13),
                1.5 + vnoise(x, 0, 3, 510))
    return HORIZON - 1.5 - h + 0.5 * (vnoise(x, 1, 2, 511) - 0.5)


def mountains(im, art):
    pts = curve(lambda x: ridge_top(x, art), -1, 65) + [(65, HORIZON + 1), (-1, HORIZON + 1)]
    summits = [4, 22, 38, 56] if art else [1, 22, 38, 63]

    def col(x, y):
        top = ridge_top(x + 0.5, art)
        d = y + 0.5 - top
        near = min(summits, key=lambda s: abs(s - x))
        sunward = x + 0.5 > near                         # the right-hand faces look toward the sunset
        gully = vnoise(x * 1.5 + 0.5 * y, y * 0.4, 2.0, 512)
        snowy = smoothstep((0.6 - gully) / 0.2) * (1 - smoothstep((d - 6) / 3))
        rock = ramp('yk_rock', 2.4 + 0.6 * sunward - 0.1 * d)
        snow = ramp('yk_snow', 2.3 - 0.1 * d) if not sunward else mix(ramp('yk_snow', 3.0),
                                                                       ramp('yk_pink_sun', 2.2), 0.55)
        c = mix(rock, snow, snowy * (0.85 if sunward else 0.6))
        return mix(c, ramp('yk_tagish_dusk', 0.4), 0.22)          # hazed by the evening air
    paint(im, cover(pts), col)
    for x in range(N):                                             # the sunset's rose on the crests
        y = ridge_top(x + 0.5, art)
        put(im, x, int(y + 0.5), ramp('yk_tagish_dusk', 2.4), 0.45)


def far_spruce(im, cx, foot, height, width, seed):
    for y in range(int(foot - height), int(foot) + 1):
        t = (y - (foot - height)) / height
        w = width * (0.1 + 0.9 * t) * (0.85 + 0.3 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if a > 0:
                c = ramp('yk_spruce', 3.2 + 0.8 * (noise(x, y, seed) - 0.5) - 0.6 * t)
                put(im, x, y, mix(c, ramp('yk_tagish_dusk', 0.2), 0.25), a)


def shoreline(im, art):
    """The far shore's spruce: a ragged fringe in rounded stands, taller toward the sides, their feet one dark band."""
    rnd = random.Random(520)
    x = -1.0
    trees = []
    while x < 65:
        side = max(smoothstep((12 - x) / 12.0), smoothstep((x - 52) / 12.0))
        clump = vnoise(x, 0, 7, 521)
        h = 1.0 + 3.5 * clump * clump + 3.0 * side + rnd.uniform(0, 1.2)
        trees.append((x, HORIZON + 0.4 + rnd.uniform(-0.3, 0.3), h, rnd.randint(0, 999)))
        x += rnd.uniform(1.0, 2.4)
    for x, f, h, sd in sorted(trees, key=lambda t: -t[2]):
        top = f - h
        if not art and 10 <= x <= 54:
            top = max(top, 28.6)
        far_spruce(im, x, f, f - top, 0.7 + 0.15 * h, sd)
    for x in range(N):
        put(im, x, HORIZON, ramp('yk_spruce', 3.0 + 0.8 * noise(x, 0, 523)), 0.6)


# ---- the lake

# The wind's ripples on the lake's snow, placed by hand: few, long and soft, closer and fainter toward the far shore,
# with wide calm snow round the hole and the gear. Each is (middle x, row, half-length, slope, strength).
RIPPLES = [(14.0, 38.4, 7.0, 0.02, 0.35), (45.0, 38.1, 9.0, -0.02, 0.35), (29.0, 40.1, 8.0, 0.03, 0.4),
           (57.0, 40.7, 7.0, -0.03, 0.4), (8.0, 42.3, 8.0, 0.04, 0.45), (47.0, 43.0, 10.0, 0.03, 0.45),
           (25.0, 45.3, 8.0, -0.03, 0.5), (56.0, 47.0, 8.0, 0.04, 0.55), (12.0, 62.0, 10.0, -0.03, 0.55),
           (50.0, 62.4, 10.0, 0.03, 0.6)]


def lake(im, p):
    """The frozen lake under snow: smooth lilac-blue, catching the sky's pink far off and toward the sunset on the
    right, and a few long soft wind ripples on it, pink on their lips only toward the sunset, a blue lee under each."""
    deep = env(p, DEEPEN)
    for y in range(HORIZON + 1, N):
        t = (y - HORIZON) / (N - HORIZON)
        for x in range(N):
            sun = math.exp(-((x - 66) / 38.0) ** 2)
            s = 4.3 - 0.5 * t + 0.25 * (vnoise(x, y * 3, 9, 531) - 0.5)
            c = ramp('yk_snow', s)
            far = 1 - smoothstep(t / 0.45)
            c = mix(c, ramp('yk_tagish_dusk', 3.6 + 1.6 * sun), 0.5 * far + 0.18 * sun * (1 - far))
            im[y, x] = arr(c)
    for cx, cy, half, slope, k in RIPPLES:
        for x in range(int(cx - half - 1), int(cx + half + 2)):
            u = (x + 0.5 - cx) / half
            if abs(u) >= 1:
                continue
            a = smoothstep((1 - abs(u)) / 0.45) * k
            sun = math.exp(-((x - 66) / 30.0) ** 2) * smoothstep((cx - 30) / 10.0)
            yf = cy + slope * (x - cx) + 0.35 * u * u
            y0 = int(yf)
            fr = yf - y0
            lip = mix(ramp('yk_snow', 4.9), warm_snow(0.45), sun)        # pink only toward the sunset
            for yy, w in ((y0, 1 - fr), (y0 + 1, fr)):
                put(im, x, yy, lip, a * w)
                put(im, x, yy + 1, ramp('yk_snow', 3.4), 0.5 * a * w)    # its soft blue lee
            if deep > 0 and sun > 0.2:
                put(im, x, y0, ramp('yk_pink_sun', 3.2), round(a * sun * deep * 0.4 * 10) / 10)


def boot_prints(im):
    """Boot prints leading from behind the hole straight away across the lake toward the far shore, a little toward
    the sunset: pairs of short dents, blue inside with a pink lip on their far side, smaller and closer as they go."""
    pts = [(37.0, 51.2), (38.4, 48.6), (39.6, 46.4), (40.6, 44.6), (41.4, 43.0), (42.1, 41.6), (42.7, 40.4),
           (43.2, 39.4), (43.6, 38.5), (44.0, 37.7)]
    side = 1
    for i, (x, y) in enumerate(pts):
        size = (y - HORIZON) / (N - HORIZON)
        cx = x + side * (0.4 + 2.0 * size)
        side = -side
        w = 1 + (size > 0.3)
        for dx in range(w):
            put(im, int(cx) + dx, int(y), ramp('yk_snow', 2.4), 0.4 + 0.6 * min(1.0, 2 * size))
            if size > 0.12:
                put(im, int(cx) + dx, int(y) - 1, warm_snow(0.75), 0.3 + 0.5 * size)


# ---- the hole, the shavings and the splash

HOLE = (34.5, 56.2, 7.0, 2.9)          # centre x, y and half-width, half-height


def hole_d(x, y):
    """How far (x, y) lies from the hole's middle, 1 at its edge, the edge a little irregular."""
    cx, cy, rx, ry = HOLE
    ang = math.atan2((y - cy) / ry, (x - cx) / rx)
    wob = 1 + 0.08 * math.sin(3 * ang + 0.7) + 0.06 * math.sin(5 * ang + 2.1)
    e = 2.6                                   # rounder than an ellipse at its ends, so it never makes an almond
    return (abs((x - cx) / rx) ** e + abs((y - cy) / ry) ** e) ** (1 / e) / wob


def hole(im, p):
    """The hole: dark water, the far inside wall's blue ice above it, a broken ring of grey slush round it with a few
    pale chunks, heavier on the near side, so that it never reads as an eye."""
    cx, cy, rx, ry = HOLE
    for y in range(int(cy - ry - 3), int(cy + ry + 4)):
        for x in range(int(cx - rx - 3), int(cx + rx + 4)):
            d = hole_d(x + 0.5, y + 0.5)
            if d < 1.0:
                wall = y + 0.5 < cy - ry * 0.05
                if wall:
                    c = ramp('yk_ice', 3.4 - 1.6 * smoothstep((y + 0.5 - (cy - ry)) / ry) + 0.6 * noise(x, y, 540))
                else:
                    c = ramp('yk_tagish_water', 0.5 + 1.4 * smoothstep((x + 0.5 - (cx - rx)) / (2 * rx)))
                put(im, x, y, c, smoothstep((1.0 - d) / 0.2))
            elif d < 1.55:
                n = vnoise(x * 1.3, y * 2, 1.6, 541)
                near = y + 0.5 > cy
                a = smoothstep((1.55 - d) / 0.35) * smoothstep((n - 0.15 + 0.2 * near) / 0.2)
                lit = (x + 0.5 > cx) != near                    # slush lit on its sunward far side and near left
                c = mix(ramp('yk_smoke', 4.0 + 1.6 * lit + 0.8 * (n > 0.7)), ramp('yk_ice', 4.8), 0.25)
                put(im, x, y, c, 0.95 * a)
    for x, y, c in ((29, 60, 4.8), (31, 60, 4.2), (39, 60, 4.6), (41, 53, 4.0)):
        put(im, x, y, ramp('yk_ice', c))                      # broken chunks of ice round the rim
    for x in range(int(cx - rx) - 1, int(cx + rx) + 2):        # the slush's blue shadow on the near side
        if noise(x, 0, 543) > 0.3:
            put(im, x, int(cy + ry + 1.4), ramp('yk_snow', 2.4), 0.3)

    kind = SPLASH.get(p)
    if kind in ('burst', 'splash'):
        # drops thrown up and out, uneven, more to the left where the fish went
        drops = ((34, 51, 0.9), (32, 52, 0.7), (36, 50, 0.6), (38, 52, 0.8), (40, 51, 0.45), (35, 53, 1.0),
                 (37, 54, 0.9), (33, 54, 0.8), (39, 54, 0.6))
        for x, y, a in drops[::2] if kind == 'burst' else drops:
            put(im, x, y, ramp('yk_ice', 5.0), a)
    elif kind in ('ring', 'ring2'):
        # the water stirred: a little lighter for a moment, then settling; no ring and no glint, which would make an eye
        a = 0.6 if kind == 'ring' else 0.3
        for y in range(int(cy - ry), int(cy + ry) + 1):
            for x in range(int(cx - rx), int(cx + rx) + 1):
                if hole_d(x + 0.5, y + 0.5) < 0.8 and y + 0.5 >= cy - ry * 0.45:
                    put(im, x, y, ramp('yk_tagish_water', 3.4), a * 0.6)


def shavings(im):
    """The ice shavings from the auger, spread in a low ragged heap round the hole's far left rim: pale and pink on top
    toward the sunset, blue on the side away from it, a soft blue shadow to the left. Low and wide, so that it never
    reads as a small white animal."""
    cx, base, half, h = 26.0, 54.4, 5.0, 1.9
    top = lambda x: base - h * max(0.0, 1 - ((x - cx) / half) ** 2) ** 0.7 + 0.7 * (vnoise(x * 3, 0, 2.0, 550) - 0.5)
    pts = curve(top, cx - half, cx + half) + [(cx + half, base + 0.6), (cx - half, base + 0.6)]

    def col(x, y):
        u = (x + 0.5 - cx) / half
        v = (y + 0.5 - top(x + 0.5)) / h
        c = ramp('yk_snow', 6.6 - 1.6 * v - 1.6 * smoothstep((-u - 0.2) / 0.6))
        return mix(c, ramp('yk_pink_sun', 4.0), 0.4 * smoothstep((u + 0.4) / 0.6) * (1 - v))
    for x in range(int(cx - half - 3), int(cx + half - 2)):
        put(im, x, int(base + 1), ramp('yk_snow', 2.6), 0.45)          # its shadow, long toward the left
    paint(im, cover(pts), col)


# ---- the rod and its stand

ROD_BUTT = (52.5, 58.5)
ROD_TIP = (36.0, 47.5)
POST = 47


def rod_points(drop):
    """The rod from butt to tip as a list of (x, y), its last part bowed down by `drop` rows at the tip."""
    (bx, by), (tx, ty) = ROD_BUTT, ROD_TIP
    out = []
    n = 80
    for i in range(n + 1):
        u = i / n
        x = bx + (tx - bx) * u
        y = by + (ty - by) * u
        bend = smoothstep((u - 0.45) / 0.55)
        y += drop * bend * bend
        out.append((x, y))
    return out


def rod(im, p):
    """A short jigging rod resting on a small wooden stand: a cork handle at the butt, a dark blank paling to its tip
    (no coloured tip, which with the line below it would make a flag), the line dropping straight from the tip into
    the hole. The stand's post meets the rod's underside and stops there."""
    drop = ROD.get(p, 0)
    pts = rod_points(drop)
    ry = next(y for x, y in pts if x <= POST + 0.5)
    for x in range(POST - 6, POST):
        put(im, x, 59, ramp('yk_snow', 2.6), 0.4)              # the stand's shadow toward the left
    for y in range(int(ry + 1), 59):
        put(im, POST, y, ramp('yk_wood', 3.8))
        put(im, POST + 1, y, ramp('yk_wood', 2.2), 0.7)
    for x in range(POST - 2, POST + 3):
        put(im, x, 59, ramp('yk_wood', 2.4 + 1.2 * (x >= POST)))
    seen = set()
    for i, (x, y) in enumerate(pts):
        q = (int(x), int(y))
        if q in seen:
            continue
        seen.add(q)
        u = i / (len(pts) - 1)
        if u < 0.2:
            c = ramp('yk_wood', 5.0 - 1.4 * (u > 0.12))           # cork handle and reel seat
            put(im, q[0], q[1] + 1, ramp('yk_wood', 2.6), 0.8)    # the handle is two rows thick
        else:
            c = ramp('yk_rock', 1.2 + 2.6 * smoothstep((u - 0.7) / 0.3))   # the blank, paling to a fine tip
        put(im, q[0], q[1], c)
    tx, ty = pts[-1]
    lx = int(tx)
    for y in range(int(ty) + 1, int(HOLE[1] + 0.5)):          # the line: dark over the snow, pale over the hole
        over = hole_d(lx + 0.5, y + 0.5) < 1.1
        put(im, lx, y, ramp('yk_smoke', 4.6) if over else ramp('yk_rock', 3.0), 0.6)


# ---- the stool, the pail and the thermos

SEAT = (3, 13, 50)                     # the stool's seat: from x, to x, its top row


def stool(im):
    """A folding camp stool seen from the side: a red canvas seat sagging a little between its rails, two legs splayed
    outward under its ends (never crossed), a long blue shadow to the left."""
    x0, x1, y = SEAT
    for x in range(max(0, x0 - 7), x1 - 1):
        put(im, x, y + 6, ramp('yk_snow', 2.5), 0.45)
    for x in range(x0, x1 + 1):
        sag = 1 if x0 + 3 <= x <= x1 - 3 else 0
        put(im, x, y + sag, ramp('yk_tagish_canvas', 3.8 + 1.1 * (x > x1 - 4) - 0.3 * sag))
        put(im, x, y + 1 + sag, ramp('yk_tagish_canvas', 2.0))
    for (ax, ay), (bx, by) in (((x0 + 1, y + 2), (x0 - 0.6, y + 6)), ((x1 - 1, y + 2), (x1 + 0.6, y + 6))):
        for xx, yy in pk.line(ax, ay, bx, by):
            put(im, xx, yy, ramp('yk_rock', 3.2 + 1.2 * (ax > x0 + 5)))


def pail(im):
    """A small enamel pail on the snow beyond the rod's butt: a pale rim round its dark open top, a red body tapering
    to its foot, lit on its sunward side, and a thin handle arched over it."""
    x0, y0 = 55, 51
    rows = ['..hhh..',
            '.h...h.',
            'rrrrrrr',
            'rkkkkkr',
            '.BBBBb.',
            '.BBBBb.',
            '..BBb..']
    leg = {'h': ramp('yk_rock', 3.6), 'r': ramp('yk_smoke', 4.4), 'k': ramp('yk_tagish_water', 2.0),
           'B': ramp('yk_tagish_canvas', 2.6), 'b': ramp('yk_tagish_canvas', 4.2)}
    for x in range(x0 - 4, x0 + 2):
        put(im, x, y0 + 7, ramp('yk_snow', 2.6), 0.4)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in leg:
                put(im, x0 + i, y0 + j, leg[ch], 0.85 if ch == 'h' else 1.0)


def thermos(im):
    """A green thermos stood in the snow beside the stool, its pale cup for a cap."""
    x0, y0 = 16, 47
    for x in range(x0 - 4, x0):
        put(im, x, y0 + 6, ramp('yk_snow', 2.6), 0.4)
    for y in range(y0, y0 + 7):
        if y == y0:
            put(im, x0, y, ramp('yk_smoke', 4.8))
            put(im, x0 + 1, y, ramp('yk_smoke', 3.6))
        else:
            put(im, x0, y, ramp('yk_aurora', 2.4))
            put(im, x0 + 1, y, ramp('yk_aurora', 3.6 if y > y0 + 1 else 4.2))
    put(im, x0, y0 + 7, ramp('yk_snow', 4.6), 0.7)
    put(im, x0 + 1, y0 + 7, ramp('yk_snow', 4.8), 0.7)


# ---- the whiskey jack

# Drawn facing right. n the dark nape, f its pale face and forehead, b the short dark bill, g its grey back and wing,
# d the darker wing edge, w its pale breast, t its long grey tail, l a leg. No eye pixel: the dark nape gives the head
# its shape without a dot that reads as an eye.
JAY_ROWS = {
    'sit':  ['.....ff.',
             '....nffb',
             '...ngww.',
             '..gggww.',
             'ttgdgw..',
             '.t..l...'],
    'hop':  ['.....ff.',
             '....nffb',
             '...ngww.',
             'ttgggww.',
             '..gdgw..',
             '........'],
    'cock': ['........',
             '....nff.',
             '...ngfff',
             '..gggwwb',
             'ttgdgw..',
             '.t..l...'],
}


def jay_legend():
    return {'n': ramp('yk_tagish_jay', 1.2), 'f': ramp('yk_tagish_jay', 9.6), 'b': ramp('yk_tagish_jay', 0.3),
            'g': ramp('yk_tagish_jay', 4.4), 'd': ramp('yk_tagish_jay', 2.8), 'w': ramp('yk_tagish_jay', 7.0),
            't': ramp('yk_tagish_jay', 3.4), 'l': ramp('yk_tagish_jay', 1.0)}


def jay(im, p):
    kind, x, up = JAY.get(p, ('sit', JAY_HOME, 0))
    rows = JAY_ROWS[kind]
    top = SEAT[2] - len(rows) + 1 - up
    leg = jay_legend()
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in leg:
                put(im, x + i, top + j, leg[ch])


# ---- the fish

# Drawn facing right. B its dark back, S the silver-green head and flank, P its pink side, W the pale belly, T the
# forked tail. 'flat' lies on the snow; 'up' is in the air head up, 'down' in the air head down.
FISH_ROWS = {
    'flat': ['T.BBBB.',
             '.TPPPSS',
             'T.WWWW.'],
    'up':   ['....BSS',
             '..BBPPS',
             'T.BPPW.',
             '.TWW...',
             'T......'],
    'down': ['T......',
             '.TBB...',
             'T.WPPB.',
             '...WPPS',
             '....WSS'],
}


def fish_legend():
    return {'B': ramp('yk_tagish_fish', 2.2), 'S': ramp('yk_tagish_fish', 7.2), 'P': ramp('yk_pink_sun', 6.4),
            'W': ramp('yk_tagish_fish', 9.0), 'T': ramp('yk_tagish_fish', 4.0)}


def fish(im, p):
    if p not in FISH:
        return
    kind, right, x, y = FISH[p]
    rows = FISH_ROWS[kind]
    leg = fish_legend()
    w = len(rows[0])
    if kind == 'flat':                                          # its small blue shadow on the snow
        for i in range(1, w):
            put(im, x + i - 1, y + len(rows), ramp('yk_snow', 2.6), 0.35)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row if right else row[::-1]):
            if ch in leg:
                put(im, x + i, y + j, leg[ch])


# ---- frames

def frame_at(p, art):
    im = np.zeros((N, N, 3))
    sky(im, p, art)
    mountains(im, art)
    shoreline(im, art)
    lake(im, p)
    boot_prints(im)
    shavings(im)
    hole(im, p)
    pail(im)
    stool(im)
    thermos(im)
    rod(im, p)
    jay(im, p)
    fish(im, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'icehole')


if __name__ == '__main__':
    keep = {sky_colour(y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
