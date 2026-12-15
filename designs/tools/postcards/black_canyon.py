"""black-canyon: Black Canyon, a design of the Colorado series.

The picture. A clear late-winter afternoon in the Black Canyon of the Gunnison, looking straight along the gorge
from above. Two steep walls of schist and gneiss slope down and inward from the panel's sides to a narrow floor in the
bottom middle, close to symmetric but not mirrored. The left wall is in shade, a deep violet-slate with blocky rock,
a few snowy ledges and thin pale pink pegmatite streaks. The right wall's upper part catches the low sun, rose-ochre
with darker cracks, and below a ragged line it falls into shade. A thin bright snow line traces each rim against the
sky. Between the rims a band of deep high-altitude blue sky narrows toward a far notch where the canyon bends away;
two or three spurs recede into it, each farther one bluer and paler. At the bottom the Gunnison is a thin bright jade
ribbon winding from the notch to the near floor, widening toward us. A peregrine falcon, small and whole, circles in
the sky band. No people, no signs, no railing, no lettering.

Something alive. The peregrine circles high, folds its wings and stoops, a tucked teardrop, steeply down the gorge;
deep in it the bird swoops out level and climbs back along the wall to its circling. The rapids glint slowly. A
little snow sifts off the right rim down the lit wall. The low sun on the right wall and the rims warms and eases
back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the falcon soaring high, the canyon still, the first
light. The light warms (GLOW); the falcon circles, folds, stoops, pulls out and climbs back to its place (PATH);
snow sifts off the rim (SIFT). Then everything is as in frame 0. The falcon is a set of fixed hand-drawn sprites
(FALCON: soaring, a wingbeat, half-folded, the tucked stoop, pulling out), mirrored for direction and never rotated:
a dark slate back, a pale barred front, a dark head with its moustache and no eye pixel.

The ramps added to the series' (co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice, warm_snow(), sun_snow(),
copied from maroon_bells_snow.py):

    co_black_schist     the canyon's schist and gneiss: near-black violet, slate violet, a warm lit mauve-grey
    co_black_pegmatite  the pegmatite veins: dusky rose, pale pink, a pinkish white
    co_black_river      the Gunnison: near-black green-blue, dark bottle green, jade, white water
    co_black_falcon     the peregrine: dark slate head, blue-slate back, barred grey, a pale cream front

The gorge is drawn straight in each version's panel from its walls (WALLS, farthest first, the nearest covering the
rest), the floor and the river (RIVER), sampled 3 x 3 a pixel. Each pixel has two colours, in the first light and in
the warm light; a pose mixes them by how warm the light has grown, most on the sunlit wall and the rims.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. The near
rims climb above row 28 only in the side columns; between them the gorge starts at row 28, its notch at row 37.
Every change eases to nothing at x 10-54 above row 28 (calm_zone). The falcon circles in the right side column and
stoops down the gorge below row 28.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, hexc, smoothstep  # noqa: E402

SLUG = 'black-canyon'
FRAMES, SPEED = 48, 200
META = {"title": "Black Canyon", "category": "nature",
        "description": "The steep walls of the Black Canyon of the Gunnison, one in shade and one in low sun, "
                       "drop to a thread of river while a peregrine falcon stoops past them. #colorado #canyon "
                       "#pixelart"}
# the series' pair: a warm white clock and an alpenglow-pink date
TEXT = ('#FFFAF0', '#FFC4D6')

# ---- the Colorado series' light: deep high-altitude blue, pink alpenglow on snow, warm maroon and red rock

pk.register_ramps({
    # the high-altitude sky: deep navy-blue overhead, saturated cobalt, a clear pale blue at the horizon
    'co_sky': pk.make_ramp(['#061A5A', '#0C2A80', '#1640A4', '#2458C0', '#4078D2', '#74A2E2', '#B4D2F2',
                            '#E2F0FC']),
    # first and last light on snow and rock: deep rose, pink, coral-peach, pale gold
    'co_alpenglow': pk.make_ramp(['#4A1838', '#8C2E58', '#CC5274', '#F08294', '#FFAAA8', '#FFCCB8', '#FFE6CC',
                                  '#FFF6E4']),
    # snow out of the sun: deep blue shadow, clear blue, ice blue, a cool white
    'co_snow': pk.make_ramp(['#0E1E5E', '#1C3486', '#2E50AA', '#4C72C6', '#7C9ADC', '#AEC4EC', '#D8E4F6',
                             '#F6FAFF']),
    # maroon and red rock: near-black plum, maroon, brick, warm red-orange
    'co_rock': pk.make_ramp(['#1A0A1C', '#341024', '#561A2E', '#7A2834', '#A0383A', '#C4543E', '#E07A50',
                             '#F4A672']),
    # Engelmann spruce: near-black blue-green, deep green, a cool lit green
    'co_spruce': pk.make_ramp(['#030D14', '#071A20', '#0C2828', '#143830', '#1E4A3A', '#2E6046', '#467A56']),
    # lake and waterfall ice: deep blue, turquoise-blue, pale aqua
    'co_ice': pk.make_ramp(['#0A2A64', '#14488C', '#2270AE', '#3E9CC8', '#7ECAE0', '#C4ECF2', '#EEFCFC']),
})

# ---- this picture's materials

pk.register_ramps({
    # schist and gneiss: near-black violet, slate violet, a warm lit mauve-grey
    'co_black_schist': pk.make_ramp(['#08070E', '#12101C', '#1E1A2C', '#2C263C', '#3C344C', '#4E445A',
                                     '#625666', '#7A6C76', '#968688']),
    # pegmatite veins: dusky rose, pale pink, a pinkish white
    'co_black_pegmatite': pk.make_ramp(['#3A2238', '#5E3650', '#8A5068', '#B87484', '#DC9CA4', '#F2C0C0',
                                        '#FFDCD6', '#FFF2EC']),
    # the Gunnison: near-black green-blue, dark bottle green, jade, white water
    'co_black_river': pk.make_ramp(['#03100F', '#062020', '#0A302C', '#10443A', '#1A5A4A', '#2C745E',
                                    '#4E9480', '#9CCCBC', '#EEFAF4']),
    # the peregrine: dark slate head, blue-slate back, barred grey, a pale cream front
    'co_black_falcon': pk.make_ramp(['#14141E', '#262838', '#3C4258', '#586078', '#7C8498', '#A8AAB4',
                                     '#D6D2CC', '#F4EEE4']),
})

_RAMPS = {}


def R(name, step):
    """A ramp's colour at a fractional step, as a float RGB array."""
    if name not in _RAMPS:
        _RAMPS[name] = np.array([pk.rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    r = _RAMPS[name]
    s = max(0.0, min(len(r) - 1.0, step))
    i = min(len(r) - 2, int(s))
    return r[i] + (r[i + 1] - r[i]) * (s - i)


def lerp(a, b, t):
    return a + (b - a) * t


def arr(c):
    return np.array(pk.rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def vn(x, y, scale=4.0, seed=0):
    return pk.vnoise(x, y, scale, seed)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def warm_snow(t):
    """Snow in the sun, t 0..1: a cool white, through alpenglow pink, to a peach-gold cream. Mixed along the series'
    own ramps, so it never passes through olive or grey."""
    if t < 0.5:
        return lerp(R('co_snow', 9.2), R('co_alpenglow', 6.6), t * 2)
    return lerp(R('co_alpenglow', 6.6), R('co_alpenglow', 8.6), (t - 0.5) * 2)


def sun_snow(t):
    """Sunlit snow on the ground, t 0..1: from the blue at a shadow's edge, through lilac-pink, to a warm cream."""
    mid = lerp(R('co_snow', 8.4), R('co_alpenglow', 6.4), 0.4)
    if t < 0.5:
        return lerp(R('co_snow', 6.0), mid, t * 2)
    return lerp(mid, R('co_alpenglow', 8.2), (t - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


CALM = np.array([[calm_zone(x, y) for x in range(N)] for y in range(N)])

# ---- the story, by pose (32 a loop)

GLOW = ((2, 12), (20, 30))         # the rim's light warms, holds, and eases back
SIFT = 15                          # the first pose of the snow's sift off the far rim (seven poses)


def env(p, span):
    return pk.hold(p, BEATS, *span)


# ---- the gorge, drawn straight in each version's panel: walls from the farthest to the nearest. Each is (side: -1 a
# wall on the left, 1 on the right; its crest, the innermost point of its rim; its foot, where its inner edge meets
# the river; how steeply its rim climbs outward; its distance, 0 nearest to 1 at the far bend; a seed)

WALLS = {
    True: [(-1, (29.5, 24.5), (32.0, 33.0), 0.10, 1.00, 1), (1, (35.5, 23.5), (34.0, 33.0), 0.12, 1.00, 2),
           (1, (41.0, 20.0), (31.5, 41.0), 0.22, 0.72, 3), (-1, (22.0, 21.5), (29.0, 49.0), 0.25, 0.50, 4),
           (1, (48.0, 14.5), (35.5, 56.0), 0.30, 0.30, 5), (-1, (13.0, 9.0), (27.5, 80.0), 0.35, 0.00, 6),
           (1, (54.0, 7.0), (38.0, 80.0), 0.30, 0.00, 7)],
    False: [(-1, (30.0, 33.5), (32.2, 39.0), 0.10, 1.00, 1), (1, (35.0, 33.0), (34.0, 39.0), 0.12, 1.00, 2),
            (1, (40.0, 31.0), (31.8, 45.0), 0.20, 0.72, 3), (-1, (23.0, 31.5), (29.2, 51.0), 0.22, 0.50, 4),
            (1, (45.0, 29.6), (35.6, 57.0), 0.28, 0.30, 5), (-1, (15.0, 28.4), (27.8, 80.0), 0.95, 0.00, 6),
            (1, (49.5, 28.0), (37.8, 80.0), 0.90, 0.00, 7)],
}
# the river's course in the art version, from the far bend to our feet: (column, row)
RIVER_ART = [(33.0, 31.0), (32.6, 34.0), (31.0, 37.0), (29.6, 40.0), (29.8, 43.0), (31.6, 47.0), (33.2, 51.0),
             (32.8, 55.0), (31.4, 59.0), (32.2, 64.0)]
RIVER = {True: RIVER_ART,
         False: [(x, 39.0 + (y - 33.0) * 25.0 / 31.0) for x, y in RIVER_ART]}
NOTCH = {True: 31.0, False: 37.5}          # the row of the far bend, where the floor first shows


def edge_x(wall, y):
    """A wall's inner edge at a row: falling inward fast below the rim, then nearly sheer down to the river, ragged
    with ledges and buttresses."""
    side, (cx, cy), (fx, fy), _, _, sd = wall
    t = max(0.0, min(1.0, (y - cy) / (fy - cy)))
    x = cx + (fx - cx) * (1 - (1 - t) ** 1.6)
    return x + 1.1 * (vn(y, sd, 2.6, 200 + sd) - 0.5) + 0.6 * (vn(y, sd, 1.2, 210 + sd) - 0.5)


def rim_y(wall, x):
    """The row of a wall's rim at a column: climbing outward from the crest, a little uneven."""
    side, (cx, cy), _, slope, _, sd = wall
    return cy - slope * max(0.0, side * (x - cx)) + 0.8 * (vn(x, sd, 3.0, 220 + sd) - 0.5)


def inside(wall, x, y):
    side, _, (fx, fy), _, _, _ = wall
    if y > fy or y < rim_y(wall, x):
        return False
    return (x - edge_x(wall, y)) * side >= 0


def river_at(art, y):
    """The river's middle and half-width at a row."""
    pts = RIVER[art]
    if y <= pts[0][1]:
        x = pts[0][0]
    else:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if y0 <= y <= y1:
                t = smoothstep((y - y0) / (y1 - y0))
                x = x0 + (x1 - x0) * t
                break
        else:
            x = pts[-1][0]
    near = max(0.0, min(1.0, (y - pts[0][1]) / (64.0 - pts[0][1])))
    return x, 0.45 + 1.15 * near


# ---- sky

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt, paling to a clear blue low in the bend."""
    if art:
        return [(0, R('co_sky', 3.4)), (8, R('co_sky', 3.9)), (16, R('co_sky', 4.4)), (24, R('co_sky', 4.8)),
                (31, R('co_sky', 5.2))]
    return [(0, R('co_sky', 3.0)), (10, R('co_sky', 3.4)), (20, R('co_sky', 3.8)), (25, R('co_sky', 4.1)),
            (28, R('co_sky', 4.5)), (31, R('co_sky', 4.9)), (38, R('co_sky', 5.2))]


def sky_colour(art, y):
    st = sky_stops(art)
    if y <= st[0][0]:
        return st[0][1]
    for (y0, c0), (y1, c1) in zip(st, st[1:]):
        if y0 <= y <= y1:
            return lerp(c0, c1, (y - y0) / max(1, y1 - y0))
    return st[-1][1]


# ---- colours

HAZE = lerp(R('co_snow', 5.3), R('co_black_schist', 8.0), 0.4)     # the far bend's blue-violet haze
GOLD = np.array(pk.rgb('#FFD890'), float)                             # the warmest of the light on snow


def _veins():
    """Thin pegmatite streaks across the near left wall: short zigzags slanting down to the right."""
    rnd = random.Random(1717)
    out = []
    for k, (x, y) in enumerate([(4.0, 22.0), (9.0, 34.0), (2.0, 44.0), (12.0, 50.0), (5.0, 58.0)]):
        pts = [(x, y)]
        for i in range(rnd.randint(3, 5)):
            x += rnd.uniform(2.0, 4.0)
            y += rnd.uniform(0.6, 2.2) * (1 if i % 2 == 0 else 0.3)
            pts.append((x, y))
        out.append((pts, k))
    return out


VEINS = _veins()


def vein(x, y):
    """How much of a pegmatite streak covers a point, 0..1."""
    best = 0.0
    for pts, k in VEINS:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if not (min(x0, x1) - 1 <= x <= max(x0, x1) + 1 and min(y0, y1) - 1 <= y <= max(y0, y1) + 1):
                continue
            dx, dy = x1 - x0, y1 - y0
            t = max(0.0, min(1.0, ((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy)))
            d = math.hypot(x - x0 - dx * t, y - y0 - dy * t)
            best = max(best, smoothstep((0.42 - d) / 0.3 + 0.5) * smoothstep((vn(x, y, 2.0, 60 + k) - 0.3) / 0.1))
    return best


def rock_texture(x, y, sd):
    """Blocky rock: broad patches and finer grain, and the dark lines of its cracks."""
    tone = (vn(x, y, 3.2, 230 + sd) - 0.5) + 0.6 * (vn(x, y, 1.3, 240 + sd) - 0.5)
    ridge = abs(vn(x * 0.9 + 3.1 * sd, y * 0.7, 2.4, 250 + sd) - 0.5)
    crack = 1 - smoothstep(ridge / 0.05)
    return tone, crack


def wall_colour(wall, x, y, art):
    """(base, warm, glow weight) for a point of a wall."""
    side, (cx, cy), (fx, fy), _, dist, sd = wall
    tone, crack = rock_texture(x, y, sd)
    top = rim_y(wall, x)
    down = y - top
    span = min(fy, 64.0) - cy
    if side < 0:
        # the shaded left walls: deep violet-slate, with the sky's light on their upper faces
        lit = 0.0
        step = 7.7 + 0.9 * tone - 1.6 * crack - 0.6 * smoothstep(down / span) - 0.3 * (1 - dist)
        base = R('co_black_schist', step)
        warm = base
        peg = vein(x, y) if dist == 0 else 0.0
        if peg > 0:
            base = warm = lerp(base, R('co_black_pegmatite', 4.0), 0.6 * peg)
    else:
        # the right walls catch the low sun on their upper half; below a ragged line they fall into shade
        line = cy + (0.62 + 0.1 * dist) * span + 2.4 * (vn(x, y * 0.3, 2.5, 260 + sd) - 0.5) - 0.06 * (x - cx)
        lit = 1 - smoothstep((y - line) / 1.2 + 0.5)
        sun = lerp(lerp(R('co_rock', 6.0 + 0.6 * tone), R('co_alpenglow', 5.0 + 0.6 * tone), 0.5),
                   R('co_black_schist', 7.6), 0.3)
        sun = lerp(sun, R('co_rock', 4.2), 0.45 * crack)
        sun_w = lerp(lerp(lerp(R('co_rock', 6.6 + 0.5 * tone), GOLD, 0.35), R('co_black_schist', 8.0), 0.2),
                     R('co_rock', 4.6), 0.4 * crack)
        shade = R('co_black_schist', 7.0 + 0.9 * tone - 1.5 * crack - 0.6 * smoothstep((y - line) / 20.0)
                  - 0.3 * (1 - dist))
        base = lerp(shade, sun, lit)
        warm = lerp(shade, sun_w, lit)
    # snow: a bright line along the rim, and a few ledges on the shaded walls
    snow = 1 - smoothstep((down - 0.9 - 0.7 * vn(x, 0, 2.0, 270 + sd)) / 0.4 + 0.5)
    ledge = smoothstep((vn(x * 0.45, y * 2.6, 2.0, 280 + sd) - 0.86) / 0.04) * (down > 3) * (1 - crack)
    snow = max(snow, 0.7 * ledge * (side < 0))
    if snow > 0:
        cool = R('co_snow', 6.4 + 1.4 * (down < 2))
        sn = lerp(R('co_snow', 8.4), R('co_alpenglow', 6.0), 0.5) if (down < 2 or side > 0) else cool
        sn_w = lerp(R('co_alpenglow', 7.0), GOLD, 0.35) if (down < 2 or side > 0) else cool
        base = lerp(base, sn, snow)
        warm = lerp(warm, sn_w, snow)
        lit = max(lit, snow * (down < 2))
    fade = 0.62 * dist
    return lerp(base, HAZE, fade), lerp(warm, HAZE, fade), lit * (1 - 0.5 * dist)


def floor_colour(art, x, y):
    """The canyon's floor between the walls: shaded talus banks, and the river bright along them."""
    top = NOTCH[art]
    near = max(0.0, min(1.0, (y - top) / (64.0 - top)))
    tone, _ = rock_texture(x, y, 9)
    bank = lerp(R('co_black_schist', 3.8 + 0.8 * tone), HAZE, 0.5 * (1 - near))
    rx, w = river_at(art, y)
    d = abs(x - rx)
    if d < w + 0.6:
        water = lerp(R('co_black_river', 6.9 + 0.5 * (vn(y, 0, 2.0, 95) - 0.5)), R('co_black_river', 8.0),
                     0.5 * smoothstep((0.45 * w - d) / 0.4 + 0.5))
        return lerp(bank, water, smoothstep((w - d) / 0.5 + 0.5))
    return bank


def world_at(x, y, art):
    """The still world at a point of the panel: (base, warm, glow weight). The nearest wall that covers it, else the
    floor below the bend, else the sky."""
    for wall in reversed(WALLS[art]):
        if inside(wall, x, y):
            return wall_colour(wall, x, y, art)
    if y >= NOTCH[art]:
        c = floor_colour(art, x, y)
        return c, c, 0.0
    s = sky_colour(art, y)
    return s, s, 0.0


# ---- sampling the still world into each version

SS = 3


def world_layer(art):
    """The still world in one version: the first light's and the warm light's images and the glow weight."""
    base, warm = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    weight = np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            ab, aw, gw = np.zeros(3), np.zeros(3), 0.0
            for j in range(SS):
                for i in range(SS):
                    b, w, g = world_at(x + (i + 0.5) / SS, y + (j + 0.5) / SS, art)
                    ab += b
                    aw += w
                    gw += g
            base[y, x], warm[y, x], weight[y, x] = ab / SS ** 2, aw / SS ** 2, gw / SS ** 2
    return base, warm, weight


_WORLD = {}


def world(art):
    if art not in _WORLD:
        _WORLD[art] = world_layer(art)
    return _WORLD[art]


def paint_world(im, art, p):
    base, warm, weight = world(art)
    g = round(env(p, GLOW) * 8) / 8
    col = base + (warm - base) * (g * weight)[..., None]
    if not art:
        col = col + (base - col) * CALM[..., None]
    im[:] = col


def covered(art, x, y):
    """Whether a point of the river is hidden behind a wall."""
    return any(inside(w, x, y) for w in WALLS[art])


# ---- the river's rapids

def _rapids():
    rnd = random.Random(707)
    out, f = [], 0.06
    while f < 1.0:
        out.append((f, rnd.random()))
        f += rnd.uniform(0.08, 0.15)
    return out


RAPIDS = _rapids()


def rapids(im, art, p):
    """White water at a few places along the river: a fleck that brightens and dims once a loop, each at its own
    time, so the river glints slowly."""
    top = RIVER[art][0][1]
    for f, ph in RAPIDS:
        y = top + f * (64.0 - top)
        x = river_at(art, y)[0]
        if covered(art, x, y):
            continue
        x, y = int(round(x - 0.5)), int(y)
        if not (0 <= x < N and 0 <= y < N) or (not art and CALM[y, x] > 0):
            continue
        b = 0.5 + 0.5 * math.cos(2 * math.pi * (p / BEATS + ph))
        b = round(b * 4) / 4
        put(im, x, y, R('co_black_river', 7.0 + 1.6 * b), 0.4 + 0.5 * b)


# ---- snow sifting off the near right rim

SIFT_AT = {True: 57.0, False: 57.0}


def sift(im, art, p):
    """A little snow sifting off the near right rim down the lit wall: a loose stream that falls two rows a pose,
    drifting a little and thinning as it goes; each pixel lit once."""
    q = p - SIFT
    if not 0 <= q < 7:
        return
    x0 = SIFT_AT[art]
    y0 = rim_y(WALLS[art][-1], x0) + 1.5
    head = y0 + 2.6 * q
    for i in range(10):
        y = head - i * 0.9
        if y < y0:
            break
        x = x0 - 0.18 * (y - y0) + 0.4 * math.sin(y * 0.7)
        a = (1 - i / 10) * (1 - q / 8.0)
        if not art:
            a *= 1 - CALM[min(N - 1, int(y)), min(N - 1, int(x))]
        put(im, int(x), int(y), R('co_snow', 9.0), 0.9 * a)
        put(im, int(x) - 1, int(y), R('co_snow', 7.6), 0.45 * a)


# ---- the peregrine

FALCON = {
    # soaring, seen a little from below: long pointed wings in a shallow V, the dark head to the front
    'soar': ['SS.....S',
             '.SSbb.SS',
             '...bPKK.'],
    # a wingbeat while circling: the wings swept down below the body
    'beat': ['...bPKK.',
             '.SSbb.SS',
             'SS.....S'],
    # wings half folded and swept back, tipping into the stoop
    'half': ['SS....',
             '.SSb..',
             '..SbPK',
             '....KK'],
    # the stoop: a tucked teardrop diving steeply down to the right, the rounded head lowest
    'stoop': ['.S..',
              '.SS.',
              'SSS.',
              'SSSb',
              '.SbP',
              '.KKP',
              '..K.'],
    # pulling out: the body levelling, the wings half open and swept back over it
    'pull': ['SS.....',
             '.SSSb..',
             '..bbPKK'],
}
# steps of co_black_falcon: head and moustache, slate back, barred grey, pale front
FALCON_LEGEND = {'K': 0.2, 'S': 1.5, 'b': 4.6, 'P': 9.4}


def falcon_sprite(name, facing):
    rows = FALCON[name]
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, '.') for r in rows]
    if facing < 0:
        rows = [r[::-1] for r in rows]
    return rows


# where the falcon is at each pose: (sprite, facing, x, y of its top-left), by version
PATH = {
    True: ([('soar', 1, 22, 4), ('soar', 1, 24, 4), ('beat', 1, 26, 3), ('soar', 1, 28, 3), ('soar', 1, 30, 4),
            ('soar', -1, 30, 5), ('soar', -1, 28, 5), ('beat', -1, 26, 5), ('soar', -1, 25, 6),
            ('soar', -1, 26, 7)]
           + [('half', -1, 28, 9), ('half', -1, 29, 12)]
           + [('stoop', -1, 30, 16), ('stoop', -1, 31, 21), ('stoop', -1, 31, 27), ('stoop', -1, 30, 33)]
           + [('pull', -1, 27, 39), ('pull', -1, 23, 40)]
           + [('soar', -1, 20, 38), ('beat', -1, 18, 35), ('soar', 1, 18, 32), ('beat', 1, 18, 29),
              ('soar', 1, 18, 26), ('beat', 1, 18, 23), ('soar', 1, 18, 20), ('beat', 1, 18, 17),
              ('soar', 1, 18, 14), ('soar', 1, 19, 11), ('beat', 1, 19, 9), ('soar', 1, 20, 7),
              ('soar', 1, 21, 5), ('soar', 1, 21, 4)]),
    False: ([('soar', -1, 55, 11), ('soar', -1, 55, 11), ('beat', -1, 55, 10), ('soar', -1, 55, 9),
             ('soar', 1, 55, 9), ('soar', 1, 56, 10), ('beat', 1, 56, 11), ('soar', 1, 55, 11),
             ('soar', -1, 55, 12), ('soar', -1, 55, 13)]
            + [('half', -1, 56, 16), ('half', -1, 55, 20)]
            + [('stoop', -1, 52, 29), ('stoop', -1, 46, 33), ('stoop', -1, 40, 37), ('stoop', -1, 35, 42)]
            + [('pull', -1, 30, 48), ('pull', -1, 26, 49)]
            + [('soar', 1, 27, 47), ('beat', 1, 30, 45), ('soar', 1, 33, 43), ('beat', 1, 36, 41),
               ('soar', 1, 39, 39), ('beat', 1, 42, 37), ('soar', 1, 45, 35), ('beat', 1, 48, 33),
               ('soar', 1, 51, 31), ('soar', 1, 54, 28), ('beat', -1, 55, 25), ('soar', -1, 55, 21),
               ('soar', -1, 55, 17), ('soar', -1, 55, 13)]),
}


def falcon(im, art, p):
    seq = PATH[art]
    assert len(seq) == BEATS, len(seq)
    name, facing, x0, y0 = seq[p]
    for j, row in enumerate(falcon_sprite(name, facing)):
        for i, ch in enumerate(row):
            if ch in FALCON_LEGEND:
                put(im, x0 + i, y0 + j, R('co_black_falcon', FALCON_LEGEND[ch]))


# ---- one pose

def frame_at(p, art):
    im = np.zeros((N, N, 3))
    paint_world(im, art, p)
    rapids(im, art, p)
    sift(im, art, p)
    falcon(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canyon')


if __name__ == '__main__':
    keep = {hexc(sky_colour(False, y)) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'high blue': [(y, hexc(c)) for y, c in sky_stops(False)[:4]]}, keep=keep)
    pk.finish(problems, code)
