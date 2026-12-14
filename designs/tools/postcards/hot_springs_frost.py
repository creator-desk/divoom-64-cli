"""hot-springs-frost: Hot Springs, a design of the Yukon series.

The picture. A wild hot spring in the boreal forest of the Yukon at minus thirty, in the late-winter twilight. A
natural pond with a wandering shore lies in the snow in the foreground and middle, its water a warm turquoise-green,
palest over the shallow stones at its edges and deepest along its middle. Dark wet rocks of unlike sizes sit round it
in loose clusters, with stretches of low snowy bank and pale shallows between them; the rocks on the far shore and on
the right, where the steam drifts, wear white ice rims, and the near ones only a little snow. A little wooden
boardwalk, seen from the side, comes in from the right on short posts and ends in two steps that go down into the
water; it has no railing. Thick steam rises off the pool in a few large soft billows, pale lilac in their shade and
touched with pink on the side toward the low sun, spreading and thinning as they climb, clear against the dark forest
behind. Two tall boreal spruce stand at the sides under heavy white hoarfrost: narrow, leaning a touch, their short
boughs drooping at unlike heights on each side, loaded with clumps of frost over dark needles, with dark gaps between,
and thin ragged tops. The far bank is a soft dark blue-grey band of forest with only a gentle pale edge of frost along
its tops and a few bigger spruce standing out of it with frost on their boughs. The sun has just gone below the trees
to the right; its pink light rakes across the frost and the far bank's snow, crossed by long level blue shadows, and
the near shore lies in a paler lilac shade with two soft drifts. The sky runs from deep blue overhead through violet to
rose low over the far forest, and a pale moon hangs low on the left in the art version. No people, signs or lettering.

Something alive. The steam rises in slow soft billows; frost sparkles twinkle slowly on the trees and the rocks' ice,
each one once a loop; a breeze comes from the left, leans the steam over to the right, clears the low veil off the
water, shakes a small drift of frost crystals off a bough of the left-hand spruce and sends ripples across the pool;
then it eases and the steam rises straight again.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the steaming pool under the frosted trees, the steam
rising straight. The breeze rises (BREEZE) and holds: the steam leans, the crystals fall from the bough (SHED), a band
of ripples crosses the pool from left to right (RIPPLE); the breeze eases, the steam stands straight, and the loop
returns to frame 0.

How it is drawn. Shapes are drawn with soft edges by their coverage of each pixel, as in aurora_tent.py. The steam is
a heap of billows (PUFFS), each living one loop: it leaves the water flat, rises and rounds, then spreads sideways and
thins as it cools, and starts again from the water at the same phase, so the loop joins. Their edges are broken by a
noise that moves with each billow, and each is lit on its side toward the low sun, so the heap reads as steam and
never as a snowball, a face, a ghost or a fire; at the top they spread into thin level wisps. The sparkles are single
pixels of frost that brighten and fade once a loop each, a few at a time and at least 5 px apart, veiled by the steam
in front of them. The crystals are single pale pixels falling a row and a half a pose. Every material is a ramp: the
Yukon series' yk_ ramps and warm_snow() from aurora_tent.py, and this design's yk_springs_dusk (the sky low over the
far forest), yk_springs_water (the pool), yk_springs_steam (the steam), yk_springs_frost (hoarfrost in shade and light)
and yk_springs_rock (the dark wet rocks).

The face. The clock and the date sit on the still deep-blue sky in the series' cream and pale gold pair. The tall
frosted spruce stand in the side columns; across the middle the far forest is a low band of rounded crowns below row 29, and the steam rises
only a little way, lying low under the cold air and fading out before row 28 there, so nothing at x 10-54 above row 28
changes; its crystals fall from a lower bough. The art version lets the steam climb high into the sky and raises the
far forest and the moon.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'hot-springs-frost'
FRAMES, SPEED = 48, 200
META = {"title": "Hot Springs", "category": "nature",
        "description": "A wild hot spring steams in the Yukon's boreal forest at minus thirty: turquoise water among "
                       "dark rocks, every spruce and grass blade white with hoarfrost under a pink twilight sky. "
                       "#yukon #hotspring #pixelart"}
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
    # the sky low over the far forest: violet, mauve, rose, a pale pink where the sun went down
    'yk_springs_dusk': pk.make_ramp(['#4A4C96', '#6A58A0', '#9666A6', '#C474A8', '#E888AA', '#FAA4AE', '#FFC2BA',
                                     '#FFDCCC']),
    # the pool: deep teal over the vent, turquoise-green, a pale milky aqua over the shallow stones
    'yk_springs_water': pk.make_ramp(['#04202E', '#073A48', '#0B5A62', '#12807A', '#24A68E', '#56C8A6', '#A2E6C8',
                                      '#E2FFF0']),
    # the steam: lilac in its shade, pale lilac, a pink-cream where the low sun reaches it
    'yk_springs_steam': pk.make_ramp(['#3C4282', '#5E64A0', '#8A8CBE', '#B4B0D6', '#D8CCE4', '#F2DEE8', '#FFF0F0']),
    # hoarfrost: blue-lilac in the shade to white, the pink of the low sun on its lit side (yk_pink_sun)
    'yk_springs_frost': pk.make_ramp(['#1C2660', '#34428A', '#5866AE', '#8890CE', '#B8BCE6', '#E0E0F6', '#FFFCFF']),
    # the rocks round the pool: near-black wet blue to a lilac grey on their dry tops
    'yk_springs_rock': pk.make_ramp(['#05060F', '#0C0E20', '#171A34', '#25284A', '#383A60', '#56567C']),
})


KEYS = {'yk_twilight': 8, 'yk_snow': 8, 'yk_aurora': 7, 'yk_pink_sun': 6, 'yk_spruce': 6, 'yk_window': 7, 'yk_ice': 6,
        'yk_rock': 6, 'yk_wood': 6, 'yk_smoke': 6, 'yk_springs_dusk': 8, 'yk_springs_water': 8,
        'yk_springs_steam': 7, 'yk_springs_frost': 7, 'yk_springs_rock': 6}


def raw(name, step):
    """A ramp's colour at a step of its 11 (0-10), as the series' other designs give them."""
    return pk.shade(name, step)


def ramp(name, k):
    """A ramp's colour at a place among its key colours (0 = the first key), mixed between steps."""
    return pk.shade(name, k * 10.0 / (KEYS[name] - 1))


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
    """Snow in warm light (aurora_tent.py), from lilac through the low sun's rose to a pale amber: never olive."""
    if level < 0.5:
        return mix(raw('yk_snow', 5.0), raw('yk_pink_sun', 3.8), level * 2)
    return mix(raw('yk_pink_sun', 3.8), raw('yk_window', 5.6), (level - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 at the pixels where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around them."""
    dx = np.maximum(0.0, np.maximum(10 - x, x - 54))
    dy = np.maximum(0.0, y - 27)
    return 1 - np.clip(np.hypot(dx, dy) / 4.0, 0, 1) ** 2 * (3 - 2 * np.clip(np.hypot(dx, dy) / 4.0, 0, 1))


# ---- the story, by pose (0..31)

BREEZE = ((7, 12), (19, 26))          # a breeze from the left rises, holds and eases
SHED = 11                             # the first pose of the crystals' fall from the bough
RIPPLE = (9, 25)                      # the band of ripples crosses the pool between these poses


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


# ---- sky

HORIZON = 36                          # the far bank's snow line


def sky_stops(art):
    """The sky, top to bottom: deep blue overhead, violet, rose low over the far forest. On the face it stays deep
    enough behind the clock and the date for the cream pair, and turns rose below row 25."""
    if art:
        return [(0, raw('yk_twilight', 1.8)), (8, raw('yk_twilight', 2.6)), (16, raw('yk_twilight', 3.5)),
                (21, raw('yk_springs_dusk', 0.6)), (26, raw('yk_springs_dusk', 2.2)),
                (31, raw('yk_springs_dusk', 3.6)), (36, raw('yk_springs_dusk', 4.8)),
                (63, raw('yk_springs_dusk', 4.8))]
    return [(0, raw('yk_twilight', 1.9)), (10, raw('yk_twilight', 2.8)), (19, raw('yk_twilight', 3.6)),
            (25, raw('yk_twilight', 4.2)), (28, raw('yk_springs_dusk', 1.4)), (32, raw('yk_springs_dusk', 3.4)),
            (36, raw('yk_springs_dusk', 5.0)), (63, raw('yk_springs_dusk', 5.0))]


def sky_colour(y, art=False):
    return pk.stops_colour(sky_stops(art), y)


MOON = (20.5, 9.5, 1.9)               # art only: a pale full moon, low on the left


def sky(im, art):
    for y in range(HORIZON + 1):
        base = arr(sky_colour(y, art))
        for x in range(N):
            im[y, x] = base
            # the glow where the sun went down, behind the trees to the right: broad, soft, no disc
            g = math.exp(-((x - 70) / 26.0) ** 2) * smoothstep((y - (16 if art else 24)) / 14.0)
            put(im, x, y, raw('yk_springs_dusk', 5.6 + 1.4 * smoothstep((y - 26) / 9)), 0.8 * g)
    for sx, sy, a in ((14, 2, .35), (27, 5, .3), (38, 2, .4), (47, 7, .3), (33, 12, .25)):    # none over a tree's tip
        if art or not (10 <= sx <= 54):
            put(im, sx, sy, '#E8EAFF', a)
    if art:
        cx, cy, r = MOON
        for y in range(int(cy - r - 4), int(cy + r + 5)):
            for x in range(int(cx - r - 4), int(cx + r + 5)):
                d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
                put(im, x, y, '#8A8CC8', 0.2 * max(0.0, 1 - (d - r) / 2.5) if d > r else 0)
                a = max(0.0, min(1.0, r + 0.5 - d))
                if a > 0:
                    shade = smoothstep((x + 0.5 - cx) / r * 0.6 + 0.5)        # the side toward the sun a touch warmer
                    put(im, x, y, mix('#DCDCF2', '#FFF2EC', shade), a)


# ---- the far forest: a soft dark band of spruce on the far bank

def _crowns(art):
    """The far spruce's crowns: (x, foot, height, half-width at the foot, rank, seed). The back rank is hazed and
    shorter; the front rank is darker, taller toward the sides, in clumps of unlike height. A few big frosted spruce
    stand out of it (BIG_FAR)."""
    out = []
    for rank, seed in ((0, 712), (1, 710)):
        rnd = random.Random(seed)
        x = -2.0 + rank * 1.3
        while x < 66:
            side = max(smoothstep((16 - x) / 14.0), smoothstep((x - 48) / 14.0))
            clump = vnoise(x, rank, 9, seed + 1)
            h = 3.0 + 6.0 * clump + 5.0 * side + rnd.uniform(0, 1.5) + (4.0 if art else 0.0) * clump
            h *= 0.85 if rank == 0 else 1.0
            foot = HORIZON + 0.5 - (1.5 if rank == 0 else 0.0)
            if not art and 9 <= x <= 55:
                h = min(h, foot - 29.5)
            mid = not art and 9 <= x <= 55               # on the face, low rounded crowns under the date
            if mid and rank == 0:
                x += rnd.uniform(1.8, 3.2)
                continue
            out.append((x, foot, h, (2.6 + 0.25 * h) if mid else (1.1 + 0.16 * h), rank, rnd.randint(0, 999),
                        1.8 if mid else 0.8))
            x += rnd.uniform(3.0, 4.6) if mid else rnd.uniform(1.8, 3.2)
    return out


BIG_FAR = {True: [(15.5, 36.5, 15.0, 3.4, 741), (40.5, 36.5, 11.0, 2.8, 742), (49.0, 36.5, 17.0, 3.6, 743)],
           False: [(15.0, 36.5, 7.0, 2.6, 741), (40.5, 36.5, 6.5, 2.4, 742), (48.5, 36.5, 7.0, 2.6, 743)]}


def _crown_top(cx, h, w, x, seed, shape):
    """How far a far crown reaches up over column x: a narrow pointed top widening below (shape below 1), or a low
    rounded clump (shape above 1), its edge a little ragged."""
    u = abs(x + 0.5 - cx) / max(w, 0.5)
    if u >= 1:
        return 0.0
    return h * (1 - u ** shape) * (0.92 + 0.16 * noise(int(x), int(cx * 7), seed))


def far_forest(im, art):
    """The far bank's forest as a soft silhouette: a hazed blue-grey rank behind and a darker rank in front, with
    only a gentle pale edge of frost along their tops, pinker toward the low sun on the right, and a few big spruce
    standing out of it whose boughs carry clumps of frost. Dark and quiet, so the steam shows pale against it."""
    crowns = _crowns(art)
    for rank in (0, 1):
        top = np.zeros(N)
        for (cx, foot, h, w, rk, sd, shape) in crowns:
            if rk != rank:
                continue
            for x in range(int(cx - w - 1), int(cx + w + 2)):
                if 0 <= x < N:
                    top[x] = max(top[x], _crown_top(cx, h, w, x, sd, shape))
        foot = HORIZON + 0.5 - (1.5 if rank == 0 else 0.0)
        body = mix(raw('yk_springs_frost', 1.2), raw('yk_twilight', 3.2), 0.5) if rank == 1 else \
            mix(raw('yk_springs_frost', 2.4), raw('yk_springs_dusk', 2.0), 0.45)
        for x in range(N):
            tline = foot - top[x]
            sun = smoothstep((x - 20) / 40.0)
            for y in range(int(tline) - 1, HORIZON + 1):
                a = max(0.0, min(1.0, y + 1 - tline))
                if a <= 0:
                    continue
                low = smoothstep((y - (HORIZON - 4)) / 4.0)
                c = mix(body, raw('yk_springs_dusk', 2.6), 0.25 * low)
                edge = 1 - min(1.0, (y + 0.5 - tline) / 1.5)
                if edge > 0:
                    fr = mix(raw('yk_springs_frost', 5.6 if rank else 5.0), raw('yk_pink_sun', 6.6), 0.5 * sun)
                    c = mix(c, fr, (0.5 if rank else 0.3) * edge)
                put(im, x, y, c, a)
    for (cx, foot, h, w, sd) in BIG_FAR[art]:
        far_spruce(im, cx, foot, h, w, sd)


def far_spruce(im, cx, foot, h, w, seed):
    """A big spruce standing out of the far forest: a dark narrow crown whose boughs carry uneven clumps of frost,
    pale on their tops, pink on the side toward the low sun, with dark gaps between them."""
    rnd = random.Random(seed)
    top = foot - h
    body = mix(raw('yk_springs_frost', 1.0), raw('yk_twilight', 3.0), 0.5)
    for y in range(int(top), int(foot) + 1):
        t = (y + 0.5 - top) / h
        for side in (-1, 1):
            half = w * t ** 0.85 * (0.7 + 0.5 * noise(y, side, seed))
            for x in range(int(cx - 1), int(cx + half + 2)) if side > 0 else range(int(cx - half - 1), int(cx) + 1):
                if (x + 0.5 - cx) * side < 0:
                    continue
                a = max(0.0, min(1.0, half + 0.5 - abs(x + 0.5 - cx)))
                put(im, x, y, body, a)
    y = top + 1.0
    while y < foot - 1:
        t = (y - top) / h
        for side in (-1, 1):
            if rnd.random() < 0.4:
                continue
            reach = w * t ** 0.85 * rnd.uniform(0.5, 1.0)
            i0 = rnd.randint(0, 1)
            for i in range(i0, int(round(reach)) + 1):
                x = int(cx + side * (i + 0.5) - 0.5)
                u = i / max(reach, 1.0)
                yy = int(y + 0.9 * u * u)
                lit = 0.5 if side > 0 else 0.0
                c = mix(raw('yk_springs_frost', 6.4 - 2.0 * u), raw('yk_pink_sun', 6.4), lit)
                put(im, x, yy, c, 0.6 - 0.25 * u)
        y += rnd.uniform(2.2, 3.6)
    put(im, int(cx), int(top), raw('yk_springs_frost', 3.6), 0.5)


# ---- the snow round the pool

def snow(im):
    """The far bank and the near shore under deep snow. The far bank faces the low sun and glows rose, crossed by long
    blue shadows that stream level to the left from the trees; the near shore lies in a pale lilac shade, deepest under
    the boardwalk."""
    for y in range(HORIZON, N):
        for x in range(N):
            t = (y - HORIZON) / (N - HORIZON)
            s = 3.7 + 0.3 * (vnoise(x, y * 2, 8, 721) - 0.5) - 0.4 * smoothstep((t - 0.3) / 0.7)
            c = ramp('yk_snow', s)
            far = 1 - smoothstep((y - 40.5) / 2.0)
            sun = smoothstep((x + 4) / 40.0) * far
            streak = vnoise(x * 0.25, y * 0.8, 1.6, 722)
            lit = (1 - smoothstep((streak - 0.42) / 0.12)) * sun
            c = mix(c, warm_snow(0.2 + 0.15 * far), 0.5 * lit)
            if BOARD[1] + 3 <= y:
                under = smoothstep((x - 50.5) / 2.0) * (1 - smoothstep((y - BOARD[1] - 6) / 3.0))
                c = mix(c, ramp('yk_snow', 1.3), 0.6 * under)
            im[y, x] = arr(c)


# ---- the pool

PCX, PCY, PA, PB = 30.0, 49.0, 24.0, 7.6


def pool_d(x, y):
    """The pool's normalised distance from its middle: below 1 is water. Its shore wanders a little."""
    u, v = (x - PCX) / PA, (y - PCY) / PB
    ang = math.atan2(v, u)
    wob = 0.07 * math.sin(2 * ang + 0.4) + 0.06 * math.sin(3 * ang + 0.7) + 0.04 * math.sin(5 * ang + 2.1) \
        + 0.025 * math.sin(7 * ang + 4.0)
    return math.hypot(u, v) * (1 - wob)


def water_base(x, y):
    """The pool's still colour: pale aqua over the shallow stones at the shore, turquoise, deep teal over the vent
    left of the middle, and a soft rose sheen of the sky near the far shore."""
    d = pool_d(x + 0.5, y + 0.5)
    s = 2.3 + 2.8 * smoothstep((d - 0.35) / 0.6)
    s += 0.3 * (vnoise(x, y * 2, 5, 731) - 0.5)
    c = ramp('yk_springs_water', s)
    far = smoothstep((PCY - 3 - y) / 4.0)
    return mix(c, ramp('yk_springs_dusk', 3.0), 0.25 * far)


def pool(im, p, art):
    br = env(p, BREEZE)
    r0, r1 = RIPPLE
    front = -6 + 76 * smoothstep((p - r0) / (r1 - r0))       # the ripples' leading edge, left to right
    for y in range(int(PCY - PB - 2), int(PCY + PB + 3)):
        for x in range(N):
            d = pool_d(x + 0.5, y + 0.5)
            a = max(0.0, min(1.0, (1.0 - d) * PB * 1.2 + 0.5))
            if a <= 0:
                continue
            c = water_base(x, y)
            # the breeze's ripples: long level streaks catching the sky's light, a dark trough under each, in a
            # broad band that crosses the pool from left to right, the streaks sliding with it
            g = math.exp(-((x + 0.5 - front) / 16.0) ** 2) * br
            row = (y + 1) % 3
            if g > 0.03 and row < 2:
                k = vnoise((x + 0.5 - 1.5 * p) * 0.16, y // 3 * 5.3, 1.0, 811)
                streak = smoothstep((k - 0.4) / 0.12)
                if row == 0:
                    c = mix(c, mix(ramp('yk_springs_water', 7.0), raw('yk_springs_dusk', 6.4), 0.35),
                            round(min(1.0, 1.1 * g * streak) * 6) / 6)
                else:
                    c = mix(c, ramp('yk_springs_water', 1.4), round(0.6 * g * streak * 6) / 6)
            put(im, x, y, c, a)


# ---- the rocks round the pool

# The rocks round the shore, placed by hand: (angle round the pool in degrees, 0 to the right, 90 toward us; size;
# how far out of the water). Clusters of unlike sizes with stretches of low snowy bank and pale shallows between.
ROCK_PLAN = [(-170, 2.2, 1.00), (-157, 1.2, 1.06), (-146, 1.7, 1.02), (-118, 1.3, 1.04), (-106, 0.9, 1.08),
             (-74, 1.5, 1.04), (-64, 1.0, 1.08), (-40, 1.2, 1.05), (-30, 2.0, 1.03), (176, 1.6, 1.03),
             (150, 1.2, 1.05), (128, 2.4, 1.02), (112, 1.0, 1.08), (86, 1.0, 1.07), (64, 1.3, 1.04)]


def _rocks():
    rnd = random.Random(740)
    out = []
    for deg, size, out_k in ROCK_PLAN:
        ang = math.radians(deg)
        u, v = math.cos(ang), math.sin(ang)
        x = PCX + PA * out_k * u
        y = PCY + PB * out_k * v
        size *= 1 + 0.25 * max(0.0, v)                     # nearer rocks look larger
        # the ice rim grows where the steam reaches: the far shore, and the right, where the breeze leans it
        rim = max(0.5, min(1.0, 0.35 - 0.9 * v + 0.35 * u))
        if STEPS_BOX[0] <= x <= STEPS_BOX[2] and STEPS_BOX[1] <= y <= STEPS_BOX[3]:
            continue
        out.append((x, y, size * (1.25 + 0.2 * rnd.random()), size * (0.75 + 0.1 * rnd.random()), rim,
                    rnd.randint(0, 999)))
    return out


def rocks(im, near):
    """Dark wet rocks round the shore: glossy near-black where the water wets them and a lilac top, with a rim of
    white ice only where the steam drifts over them and freezes (rim). near: the rocks on our side of the pool
    (drawn over the water)."""
    for (cx, cy, rx, ry, rim, sd) in ROCKS:
        if (cy > PCY + 1) != near:
            continue
        for y in range(int(cy - ry - 2), int(cy + ry + 2)):
            for x in range(int(cx - rx - 2), int(cx + rx + 2)):
                u, v = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
                if v > 0.4:
                    v = 0.4 + (v - 0.4) * 2.4                      # a flat foot sunk in the water or snow
                rough = 1 + 0.3 * (vnoise(x, y, 1.6, sd) - 0.5)
                d = math.hypot(u, v) / rough
                a = max(0.0, min(1.0, (1 - d) * min(rx, ry) + 0.5))
                if a <= 0:
                    continue
                top = -v                                     # 1 at its top edge
                c = ramp('yk_springs_rock', 1.1 + 2.6 * smoothstep(top + 0.3) + 0.6 * u)
                patch = vnoise(x, 0, 1.6, sd + 1)
                ice = smoothstep((top - 0.25) / 0.35) * rim * smoothstep((patch - 0.3) / 0.3)
                if ice > 0.05:
                    ic = ramp('yk_springs_frost', 4.4 + 1.4 * ice)
                    if u > 0.0:
                        ic = mix(ic, ramp('yk_pink_sun', 4.3), 0.5 * smoothstep(u + 0.2))
                    c = mix(c, ic, min(1.0, ice * 1.1))
                put(im, x, y, c, a)


# ---- the boardwalk and its steps

STEPS_BOX = (43, 44, 63, 54)          # no rocks here: the boardwalk and its steps go down into the water
ROCKS = _rocks()

# The boardwalk from the side, its top-left corner at BOARD: a frosted deck on posts coming in from the right, and two
# steps going down to the left into the water, the lower one half under it. Letters: f frost on a top edge, t a
# tread or plank lit by the low sun, d dark wood (front board, stringer, risers), p a post, w a tread under the water,
# r a riser under the water.
BOARD = (44, 45)
BOARD_ROWS = [
    '........ffffffffffff',
    '........tttttttttttt',
    '.....fffdddddddddddd',
    '.....tttd...p....p..',
    '..fffddd....p....p..',
    '..wwwd......p....p..',
    '..rrr...............',
]


def boardwalk(im):
    """A little wooden boardwalk seen from the side, coming in from the right to the pool's edge: a deck of planks on
    short posts, frost along its top edge pink in the low sun, its front board dark; at its end two steps go down to the
    left into the water, the lower one half under it. No railing."""
    legend = {'f': mix(ramp('yk_springs_frost', 5.4), ramp('yk_pink_sun', 4.4), 0.45),
              't': ramp('yk_wood', 4.0),
              'd': ramp('yk_wood', 1.6),
              'p': ramp('yk_wood', 1.2),
              'w': mix(ramp('yk_wood', 3.6), ramp('yk_springs_water', 5.0), 0.5),
              'r': mix(ramp('yk_wood', 1.2), ramp('yk_springs_water', 3.0), 0.55)}
    x0, y0 = BOARD
    for j, row in enumerate(BOARD_ROWS):
        for i, ch in enumerate(row):
            if ch in legend:
                c = legend[ch]
                if ch == 't':
                    c = mix(c, ramp('yk_wood', 4.8), 0.4 * noise(x0 + i, y0 + j, 801))
                put(im, x0 + i, y0 + j, c)
    for px in (56, 61):                               # the posts' feet in the snow
        put(im, px, y0 + 7, ramp('yk_snow', 2.6), 0.5)


# ---- the tall frosted spruce at the sides

def big_spruce(im, cx, foot, height, width, seed, lean=0.0, droop=1.0):
    """A tall boreal spruce under heavy hoarfrost: a narrow dark spire, leaning a touch (lean, px per row), whose
    short boughs droop on each side at their own heights and lengths, so its two sides never mirror. Each bough is
    loaded with uneven clumps of white frost, pink on the side toward the low sun and lilac below, over a fringe of
    dark needles, with dark gaps between the boughs. The top is a thin ragged leader with small clumps of frost and
    no bright point."""
    rnd = random.Random(seed)
    top = foot - height

    def axis(y):
        return cx + lean * (foot - y)

    # the dark spire under the frost, and a short trunk at the foot
    for y in range(int(top) + 2, int(foot) + 1):
        t = (y - top) / height
        half = 0.6 + width * 0.32 * t if y < foot - 2 else 0.8
        ax = axis(y)
        for x in range(int(ax - half - 1), int(ax + half + 2)):
            a = max(0.0, min(1.0, half + 0.5 - abs(x + 0.5 - ax)))
            put(im, x, y, ramp('yk_spruce', 1.4 + 1.2 * noise(x, y, seed)), a)
    # the boughs, each side on its own heights
    for side in (-1, 1):
        y = top + 3.0 + rnd.uniform(0.0, 1.6)
        n = 0
        while y < foot - 4:
            t = (y - top) / height
            env_w = width * (0.22 + 0.78 * t ** 0.9)
            reach = env_w * rnd.uniform(0.5, 1.15) * (0.75 if n % 3 == 1 else 1.0)
            sag = droop * (0.8 + 2.4 * t) * rnd.uniform(0.7, 1.3)
            ax = axis(y)
            sun = side > 0
            for i in range(int(reach) + 2):
                u = (i + 0.5) / max(reach, 1.0)
                if u > 1.1:
                    break
                x = int(math.floor(ax + side * (i + 0.5)))
                mid = y + sag * u ** 1.7
                # the frost clump: thick and white near the middle of the bough, thinning at its drooping tip,
                # broken into clumps
                clump = vnoise(x * 1.3, y * 0.7 + side * 11, 1.5, seed + 3)
                th = (1.6 + 1.6 * t) * (1.15 - 0.55 * u) * (0.6 + 0.8 * clump)
                tip = max(0.0, min(1.0, (1.1 - u) * reach * 0.7))
                for yy in range(int(mid - 1), int(mid + th + 2)):
                    a = max(0.0, min(1.0, yy + 1 - mid)) * max(0.0, min(1.0, mid + th - yy)) * tip
                    if a < 0.08:
                        continue
                    k = min(1.0, max(0.0, (yy + 0.5 - mid) / max(0.6, th)))     # 0 on its top, 1 underneath
                    s = 6.1 - 2.6 * k ** 1.1 + 0.5 * (noise(x, yy, seed) - 0.5) - 0.6 * u
                    c = ramp('yk_springs_frost', s)
                    if sun and k < 0.55:
                        c = mix(c, ramp('yk_pink_sun', 4.1 + 0.8 * (1 - k)), 0.7 * smoothstep((u + 0.1) / 0.5))
                    put(im, x, yy, c, a)
                # dark needles hanging under the bough
                lo = int(mid + th + 0.5)
                if noise(x, lo, seed + 5) > 0.35:
                    put(im, x, lo, ramp('yk_spruce', 1.8), 0.85)
                    if u > 0.4 and noise(x, lo + 1, seed + 6) > 0.6:
                        put(im, x, lo + 1, ramp('yk_spruce', 2.2), 0.6)
            y += (2.8 + 2.0 * t) * rnd.uniform(0.75, 1.45)
            n += 1
    # the ragged leader: dark, with two small offset clumps of frost and a dim tip
    ax = axis(top)
    for j, (dx, s, a) in enumerate(((0, 1.4, 0.6), (0, 1.6, 0.9), (-1 if seed % 2 else 1, 4.6, 0.75),
                                    (0, 1.8, 0.95), (1 if seed % 2 else -1, 5.2, 0.85))):
        c = ramp('yk_springs_frost', s) if s > 2.5 else ramp('yk_spruce', s)
        put(im, int(math.floor(ax + dx + lean * -j)), int(top) + j, c, a)


def sparkles(im, p, art, veil):
    """Each chosen frost pixel brightens to a pink-white glint and fades over about six poses, once a loop; behind the
    steam (veil: its cover where it lies in front of the pixel) the glint is veiled as much."""
    for (x, y, ph) in SITES[art]:
        b = pk.bump(p / BEATS - ph, 0.2) * (1 - veil[y, x])
        if b > 0.05:
            put(im, x, y, '#FFF6F6', round(b * 0.9 * 6) / 6)


def pick_sites(im, art, count):
    """Choose sparkle pixels on the frost in the pink light (trees, rocks' ice rims, grass) of the picture without its
    steam: bright pinkish pixels, never on the moon, on the face none above row 31 between x 8 and 56, spread at
    least 5 px apart, each with its own phase."""
    rnd = random.Random(761 + art)
    L = im @ np.array([0.299, 0.587, 0.114])
    cand = []
    for y in range(3, 62):
        for x in range(1, N - 1):
            if not art and 8 <= x <= 56 and y <= 31:
                continue
            if abs(x - MOON[0]) < 5 and abs(y - MOON[1]) < 5:
                continue
            if L[y, x] > 195 and im[y, x, 0] >= im[y, x, 1]:     # frost in the pink light
                cand.append((x, y))
    rnd.shuffle(cand)
    out = []
    for q in cand:
        if all(abs(q[0] - o[0]) + abs(q[1] - o[1]) >= 5 for o in out):
            out.append(q)
        if len(out) >= count:
            break
    return [(x, y, (i * 0.618) % 1.0) for i, (x, y) in enumerate(out)]


SITES = {}


# ---- snowdrifts in the near corners

DRIFTS = [(-4.0, 22.0, 60.5, 2.2, 0.15), (40.0, 70.0, 61.0, 2.4, -0.12)]


def drifts(im):
    """Two long soft snowdrifts across the near corners: a rounded crest catching a thin pink line of the low sun, a
    lilac face below it and a blue lee behind, so the foreground is not flat."""
    for (x0, x1, top, hgt, tilt) in DRIFTS:
        for x in range(max(0, int(x0)), min(N, int(x1) + 1)):
            u = (x + 0.5 - x0) / (x1 - x0)
            crest = top - hgt * max(0.0, math.sin(math.pi * u)) ** 0.7 + tilt * (x - (x0 + x1) / 2) * 0.1
            crest += 0.5 * (vnoise(x, 0, 4, 831) - 0.5)
            for y in range(int(crest) - 1, N):
                a = max(0.0, min(1.0, y + 1 - crest))
                if a <= 0:
                    continue
                d = y + 0.5 - crest
                c = ramp('yk_snow', 4.7 - 0.35 * d)
                if d < 1.2:
                    c = mix(c, warm_snow(0.55), 0.7 * (1 - d / 1.2) * smoothstep(u * 3))
                put(im, x, y, c, a)
            put(im, x, int(crest) - 1, ramp('yk_snow', 2.0), 0.35)     # the blue lee behind the crest


# ---- steam

def _tile_grid(gx, gy, seed):
    return np.array([[noise(i, j, seed) for i in range(gx)] for j in range(gy)])


def tile_noise(x, y, cell, gx, gy, grid):
    """Smooth value noise that tiles every gx cells in x and gy cells in y; x, y arrays in pixels."""
    fx, fy = x / cell, y / cell
    x0, y0 = np.floor(fx).astype(int), np.floor(fy).astype(int)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a = grid[y0 % gy, x0 % gx]
    b = grid[y0 % gy, (x0 + 1) % gx]
    c = grid[(y0 + 1) % gy, x0 % gx]
    d = grid[(y0 + 1) % gy, (x0 + 1) % gx]
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


G2 = _tile_grid(16, 8, 782)          # 4 px cells
YS, XS = np.mgrid[0:N, 0:N].astype(float) + 0.5


def smoothstep_a(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def _puffs(art):
    """The steam's billows: (x at the water, row it leaves the water, phase, first radius, growth, rise, flat).
    Each lives one loop: it swells off the water, rises and widens, and thins away, then starts again from the water
    at the same phase, so the loop joins. The rising billows come off the whole pool, most from its middle; the flat
    ones lie low on the water and drift."""
    rnd = random.Random(820 + art)
    out = []
    n = 24 if art else 26
    slots = list(range(n))
    rnd.shuffle(slots)
    for i in range(n):
        u = -1 + 2 * (slots[i] + rnd.random()) / n
        u = math.copysign(abs(u) ** 1.25, u)
        x = PCX + 1 + u * PA * 0.72
        d = math.sqrt(max(0.0, 1 - (u * 0.72) ** 2))
        y = PCY + rnd.uniform(-0.7, 0.2) * PB * d
        rise = rnd.uniform(24, 38) if art else rnd.uniform(13, 18)
        out.append((x, y, (i * 0.618034) % 1.0, rnd.uniform(3.0, 3.8), rnd.uniform(4.2, 6.0) if art else
                    rnd.uniform(3.6, 4.8), rise, 1.0, rnd.randint(0, 999)))
    for i in range(6):
        u = rnd.uniform(-0.9, 0.9)
        x = PCX + u * PA * 0.8
        d = math.sqrt(max(0.0, 1 - (u * 0.8) ** 2))
        y = PCY + rnd.uniform(-0.6, 0.7) * PB * d
        out.append((x, y, (i * 0.618034 + 0.3) % 1.0, rnd.uniform(1.6, 2.4), 1.2, rnd.uniform(2.0, 4.0), 0.45,
                    rnd.randint(0, 999)))
    return out


PUFFS = {True: _puffs(True), False: _puffs(False)}


def steam_field(p, art):
    """The steam at pose p: its cover (0..0.85) and its light (0 in a billow's own shade .. 1 on its edge toward the
    low sun) over the whole panel, from the billows heaped together. The breeze leans each billow to the right by an
    amount that grows with its height."""
    br = env(p, BREEZE)
    keep = np.ones((N, N))
    lit_sum = np.zeros((N, N))
    w_sum = np.zeros((N, N))
    for (x0, y0, ph, r0, grow, rise, flat, sd) in PUFFS[art]:
        age = (p / BEATS + ph) % 1.0
        up = rise * (1 - (1 - age) ** 1.4)
        y = y0 - up
        h = max(0.0, up)
        x = x0 + 0.18 * h + br * (0.16 * h + 0.011 * h * h) * (1.0 if art else 0.8) \
            + (1.6 * math.sin(2 * math.pi * (age + ph)) if flat < 1 else 0.0)
        r = r0 + grow * age
        # flat as it leaves the water, round as it climbs, then spreading sideways and thinning as it cools
        rx = r * (1.0 if flat == 1 else 2.2) * (1.25 - 0.25 * smoothstep(age / 0.3) + 0.5 * smoothstep((age - 0.4) / 0.5))
        ry = r * flat * (1 - 0.15 * br * (flat == 1)) * (0.5 + 0.5 * smoothstep(age / 0.3)
                                                         - 0.3 * smoothstep((age - 0.4) / 0.5))
        strength = smoothstep(age / 0.1) * (1 - smoothstep((age - 0.3) / 0.6)) * (0.95 if flat == 1 else 0.32)
        if flat < 1:
            strength *= 1 - 0.7 * br                  # the breeze clears the low veil off the water
        if not art and flat == 1:
            strength *= 1.15
        if strength <= 0.01:
            continue
        xa, xb = max(0, int(x - rx - 2)), min(N, int(x + rx + 3))
        ya, yb = max(0, int(y - ry - 2)), min(N, int(y + ry + 3))
        if xa >= xb or ya >= yb:
            continue
        X, Y = XS[ya:yb, xa:xb], YS[ya:yb, xa:xb]
        dx, dy = (X - x) / rx, (Y - y) / ry
        dist = np.hypot(dx, dy)
        rough = 1 + (0.6 + 0.5 * age) * (tile_noise(X - x + sd % 37, Y - y + sd % 23, 2.5, 16, 8, G2) - 0.5)
        cov = smoothstep_a((1 - dist * rough) / (1.3 / max(rx, 1.0) + 0.45)) * strength
        light = np.clip(0.45 + 0.55 * (0.62 * dx - 0.78 * dy), 0, 1)
        keep[ya:yb, xa:xb] *= 1 - cov
        lit_sum[ya:yb, xa:xb] += cov * cov * light
        w_sum[ya:yb, xa:xb] += cov * cov
    a = np.clip(1 - keep, 0, 0.78)
    lit = np.where(w_sum > 1e-6, lit_sum / np.maximum(w_sum, 1e-6), 0.5)
    if not art:
        a *= 1 - calm_zone(XS - 0.5, YS - 0.5)
    return a, lit


def steam(im, art, a, lit):
    """The steam (steam_field) laid over the scene: lilac in each billow's shade, pale pink-cream on its edge toward
    the low sun, paler where it is thick."""
    sun = smoothstep_a((XS - 10) / 50.0)
    for y in range(N):
        for x in range(N):
            if a[y, x] < 0.04:
                continue
            c = ramp('yk_springs_steam', 2.9 + 1.4 * a[y, x] + 2.2 * lit[y, x])
            if lit[y, x] > 0.5:
                c = mix(c, ramp('yk_pink_sun', 4.4), 0.55 * sun[y, x] * smoothstep((lit[y, x] - 0.5) / 0.3))
            put(im, x, y, c, round(a[y, x] * 12) / 12)


# ---- falling frost crystals

BOUGH = {True: (8.0, 17.0), False: (9.5, 29.0)}     # the bough of the left-hand spruce that the breeze shakes
CRYSTALS = [(0.0, 0.0, 1.0), (1.6, 2.0, 0.8), (-0.6, 4.0, 0.9), (0.8, 6.5, 0.7), (2.4, 8.0, 0.8), (-0.2, 10.0, 0.6),
            (1.4, 12.5, 0.7), (3.0, 14.0, 0.5)]


def crystals(im, p, art):
    """A small drift of frost crystals shaken off the bough by the breeze: pink-white glints falling a row and a half a
    pose, drifting right with the wind and fading as they go, so they sparkle against the blue sky and the tree's dark
    gaps. On the face they fall below row 28."""
    q = p - SHED
    bx, by = BOUGH[art]
    for (dx, delay, k) in CRYSTALS:
        s = q - delay / 3.0
        if s < 0:
            continue
        fall = s * 1.5
        if fall > 16:
            continue
        x = bx + dx + 0.15 * fall + 0.035 * fall * fall
        y = by + 1 + fall
        if not art and 10 <= x <= 54 and y < 28.5:
            continue
        a = k * (1 - smoothstep((fall - 4) / 12.0))
        put(im, int(x), int(y), '#FFF2F6', round(a * 6) / 6)


# ---- frames

_STILL = {}


def still(art):
    """Everything behind the steam that never moves: sky, far forest, snow, rocks behind the pool."""
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        sky(im, art)
        far_forest(im, art)
        snow(im)
        _STILL[art] = im
    return _STILL[art]


def trees(im, art):
    big_spruce(im, 4.5, 47, 46 if art else 44, 8.8, 791, lean=-0.035, droop=1.1)
    big_spruce(im, 59.5, 45, 40 if art else 38, 7.8, 794, lean=0.045, droop=0.85)


def ground(im, p, art):
    rocks(im, False)
    pool(im, p, art)
    rocks(im, True)
    boardwalk(im)
    drifts(im)


_TREES = {}


def tree_mask(art):
    """Where the tall spruce stand in front of the steam."""
    if art not in _TREES:
        a, b = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
        trees(a, art)
        trees(b, art)
        _TREES[art] = np.abs(a - b).sum(axis=2) < 1
    return _TREES[art]


def frame_at(p, art):
    if art not in SITES:
        ref = still(art).copy()
        ground(ref, 0, art)
        trees(ref, art)
        SITES[art] = pick_sites(ref, art, 22)
    im = still(art).copy()
    ground(im, p, art)
    a, lit = steam_field(p, art)
    steam(im, art, a, lit)
    trees(im, art)
    sparkles(im, p, art, np.where(tree_mask(art), 0.0, a))
    crystals(im, p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'springs')


if __name__ == '__main__':
    keep = {sky_colour(y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'twilight': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
