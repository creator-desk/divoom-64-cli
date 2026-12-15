"""animas-steam-train: Animas Canyon, a design of the Colorado series.

The picture. A clear late-winter afternoon in the San Juan mountains. A steep mountainside of warm granite rises to the
upper right, lit by the sun from the left: big crag faces in peach, salmon and tan, their joints plum, with a few
short thick snow patches on ledges, and a narrow snowy spruce clinging to a shelf of it, its blue shadow beside it.
A railway shelf is cut across the mountainside on a long diagonal, climbing to the right: the cut above it in its own
shade, two thin rails with snowy ballast between them, and a snowy shoulder with a lumpy lip along its outer edge.
Below the lip the wall drops away to the Animas River far below: deep snow in cool blue shade, ribs of granite running
down the fall line. The river winds along the canyon's floor, dark open water between white shelves of ice, the near
bank under snow. To the left, beyond the shelf, the canyon opens on a far wall in blue shade with small spruce, and a
range of snowy peaks with pink alpenglow on their sunward faces, hazed toward the deep cobalt sky of high altitude.

The train is in the library's own colours, no railroad's: a small narrow-gauge locomotive, forest green with brass
trim, a tall flared stack with a brass rim, a brass dome, a black smokebox with a headlamp and a warm lens, a maroon
cowcatcher, its tender heaped with coal, pulling two cream-and-maroon coaches whose windows glow warm. No lettering,
numbers or heralds. The track is two rails with faint ties between them near the left, never one line crossed by ties.
The train is drawn level and each of its columns stood on the track at its own column, so it climbs without turning.

Something alive. The train runs in at the left edge, climbs the shelf in clean steps of four pixels and runs out at
the right edge; then the shelf is quiet and the smoke thins before it comes again. On every beat the stack chuffs:
the chuffs make one unbroken plume, strong and lighter by turns, that rolls back over the coaches, rises a little,
spreads and drifts back over the canyon, lilac in its shade and lit pink on top, thinning to nothing. Its puffs carry
on past both edges of the panel, so it never ends in a round cap. The spruce stands in front of the plume, whole in
every frame. As the train passes beneath it, a clump of snow slides off its lowest bough and falls through its blue
shadow. Glints come and go on the river.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the locomotive has just run in at the left, the first
puffs at its stack. Poses 0-21 it crosses (front(): four pixels a pose); poses 22-28 the shelf is empty and the plume
fades; poses 29-31 the cowcatcher and smokebox come in at the left again.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. On the face
the shelf runs lower, the stack never higher than row 32 within x 10-54, and the plume there spreads level about row
30 instead of rising (FACE_CEIL); every change eases to nothing at x 10-54 above row 28 (calm_zone). The spruce stands
in the right side column. The art version raises the shelf and the granite wall into the upper right, the peaks
across the sky.

The Colorado series' ramps (co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice, warm_snow(), sun_snow()) are
the series' own, as in maroon_bells_snow.py. This picture adds co_animas_granite (sunlit granite), co_animas_shade
(granite in the canyon's shade), co_animas_loco (the locomotive's forest green), co_animas_brass, co_animas_cream and
co_animas_maroon (the coaches), co_animas_iron (wheels, rails, smokebox), co_animas_window (lamp-lit windows),
co_animas_smoke and co_animas_river.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'animas-steam-train'
FRAMES, SPEED = 48, 200
META = {"title": "Animas Canyon", "category": "nature",
        "description": "A little narrow-gauge steam train climbs a snowy granite canyon wall, its smoke trailing out "
                       "over the half-frozen river far below. #colorado #steamtrain #pixelart"}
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
    # granite in the afternoon sun: plum hollows, salmon, tan, a peach-cream on the crests
    'co_animas_granite': pk.make_ramp(['#2A1A30', '#46283E', '#68384A', '#8C4E54', '#AC6A5E', '#C88868',
                                       '#E0A87C', '#F2C89A', '#FCE4C2']),
    # granite in the canyon's shade: indigo, slate-violet, a cool mauve
    'co_animas_shade': pk.make_ramp(['#0E1236', '#1A1E4A', '#2A2C5E', '#3E3C70', '#544E80', '#6C6290',
                                     '#8A7CA4']),
    # the locomotive: a deep forest green, lit to a cool leaf green
    'co_animas_loco': pk.make_ramp(['#04120C', '#0A2418', '#123826', '#1C4E34', '#2A6844', '#448656',
                                    '#6CA874']),
    # brass trim: bronze shade to a bright yellow gleam
    'co_animas_brass': pk.make_ramp(['#3A2410', '#6A4618', '#9A6C22', '#C89A38', '#E8C462', '#FFEAA4']),
    # the coaches' cream upper panels
    'co_animas_cream': pk.make_ramp(['#5E4A44', '#9C8270', '#D2BC9C', '#F0DEBC', '#FFF4E0']),
    # the coaches' maroon lower panels and the cowcatcher
    'co_animas_maroon': pk.make_ramp(['#200812', '#3E0E1E', '#60182A', '#842434', '#A8363E', '#C85450']),
    # iron: wheels, rails, the smokebox
    'co_animas_iron': pk.make_ramp(['#0A0A14', '#181A28', '#2A2C3E', '#444658', '#646880', '#9AA0B8']),
    # lamp-lit windows and the headlamp: amber to a pale gold
    'co_animas_window': pk.make_ramp(['#6A2A10', '#B85A18', '#F09A30', '#FFC45E', '#FFE29C', '#FFF6DC']),
    # coal smoke and steam: lilac-grey shade to a pink-lit white
    'co_animas_smoke': pk.make_ramp(['#3A3652', '#585470', '#7E7A96', '#A8A2BA', '#CEC4D4', '#EEDCE2',
                                     '#FFF0EE']),
    # the river's open water: deep navy to a cold teal
    'co_animas_river': pk.make_ramp(['#040E24', '#0A1A38', '#10284C', '#183A62', '#265478', '#3C7494']),
})


def ramp(name, step):
    return pk.shade(name, step)


def vnoise(x, y, scale=4.0, seed=0):
    """The kit's value noise, with a scale that may differ across and down: (sx, sy)."""
    if isinstance(scale, tuple):
        return pk.vnoise(x / scale[0], y / scale[1], 1.0, seed)
    return pk.vnoise(x, y, scale, seed)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def warm_snow(t):
    """Snow in the sun, t 0..1: a cool white, through alpenglow pink, to a peach-gold cream. Mixed along the series'
    own ramps, so it never passes through olive or grey."""
    if t < 0.5:
        return mix(ramp('co_snow', 9.2), ramp('co_alpenglow', 6.6), t * 2)
    return mix(ramp('co_alpenglow', 6.6), ramp('co_alpenglow', 8.6), (t - 0.5) * 2)


def sun_snow(t):
    """Sunlit snow on the ground, t 0..1: from the blue at a shadow's edge, through lilac-pink, to a warm cream."""
    if t < 0.5:
        return mix(ramp('co_snow', 6.0), mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), t * 2)
    return mix(mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), ramp('co_alpenglow', 8.2), (t - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


CALM = np.array([[calm_zone(x, y) for x in range(N)] for y in range(N)])

# ---- the layout of each version (True: art, False: face)

# the shelf: the row of the far rail at column x is T0 - SLOPE * x
GEO = {True: dict(t0=44.0, slope=0.2), False: dict(t0=50.5, slope=0.17)}
# the granite wall's rim above the shelf, left to right: (column, row)
RIM = {True: [(-1, 41.0), (6, 39.5), (11, 35.0), (16, 31.5), (21, 27.0), (27, 22.5), (31, 20.8), (35, 16.0),
              (40, 12.6), (44, 11.4), (48, 9.0), (52, 7.6), (55, 8.2), (58, 7.4), (61, 8.6), (65, 9.6)],
       False: [(-1, 47.0), (8, 45.0), (14, 41.5), (20, 39.2), (26, 36.0), (32, 34.2), (38, 31.4), (44, 29.6),
               (50, 28.2), (53, 27.4), (55.5, 21.0), (58, 15.0), (61, 11.5), (65, 8.0)]}
# the far snowy range: (column, row) of its skyline
RANGE = {True: [(-1, 21.0), (2, 19.6), (4, 17.0), (6, 15.8), (7.5, 13.4), (9, 12.4), (10.5, 13.0), (12, 15.2),
                (14, 16.6), (15.5, 15.8), (17, 16.4), (19, 13.6), (21, 11.4), (22.5, 9.8), (24, 8.8), (25.5, 9.4),
                (27, 11.2), (28.5, 11.0), (30, 13.4), (32, 15.0), (34, 14.2), (36, 13.8), (38, 16.0),
                (41, 17.4), (45, 19.0), (50, 22.0)],
         False: [(-1, 25.0), (2, 20.0), (5, 15.0), (7, 13.2), (9, 14.6), (11, 19.0), (13, 26.0), (18, 25.8),
                 (22, 27.2), (26, 25.0), (29, 24.4), (32, 25.6), (36, 27.0), (40, 28.0), (46, 30.0), (52, 33.0)]}
RANGE_SUMMITS = {True: (9.0, 24.0, 36.0), False: (7.0, 18.0, 29.0)}
# the far wall across the canyon (blue shade): (column, row) of its top
FAR = {True: [(-1, 27.5), (5, 29.0), (10, 31.5), (16, 31.0), (22, 34.0), (28, 37.0), (36, 41.0), (44, 44.0)],
       False: [(-1, 33.0), (5, 35.5), (10, 37.5), (16, 38.0), (22, 40.0), (30, 43.0), (38, 46.0), (46, 49.0)]}
# the river's middle row and half-width at the left and right edges, and how it winds
RIVER = {True: dict(y0=60.0, y1=57.0, w0=3.6, w1=2.6), False: dict(y0=60.2, y1=58.0, w0=3.3, w1=2.6)}
# on the face the plume spreads level below this row within the clock's columns
FACE_CEIL = 30.5


def interp(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[0][1] if x < pts[0][0] else pts[-1][1]


def track(art, x):
    """The far rail's row at column x (a float)."""
    g = GEO[art]
    return g['t0'] - g['slope'] * x


def trow(art, x):
    """The far rail's whole row at column x: the train and the rails both stand on it."""
    return int(math.floor(track(art, x + 0.5) + 0.5))


def rim(art, x):
    """The granite wall's skyline above the shelf: the hand-placed RIM, ragged a little."""
    return interp(RIM[art], x) + 1.1 * (vnoise(x, 0, 2.2, 11) - 0.5)


def river_mid(art, x):
    r = RIVER[art]
    u = x / 63.0
    k = 0.55 if art else 0.45
    return (r['y0'] + (r['y1'] - r['y0']) * u + k * (1.6 * math.sin(x / 8.0 + 0.6) + 0.7 * math.sin(x / 3.7 + 2.0)),
            r['w0'] + (r['w1'] - r['w0']) * u + 0.5 * math.sin(x / 6.0 + 1.0))


# ---- sky and the far range

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt behind the text, paling to a clear blue low
    over the far range."""
    return [(0, ramp('co_sky', 1.2)), (10, ramp('co_sky', 1.9)), (20, ramp('co_sky', 2.6)),
            (26, ramp('co_sky', 3.0)), (32, ramp('co_sky', 3.8)), (38, ramp('co_sky', 4.8)),
            (44, ramp('co_sky', 5.6)), (63, ramp('co_sky', 5.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))


def far_range(im, art):
    """Snowy peaks beyond the canyon: one rugged range under deep snow. Each summit throws a spur down toward us;
    left of it the face turns to the low sun and its snow is pink with alpenglow, right of it the snow is blue in
    shade. Maroon rock shows along the spurs' crests, in a few steep gullies and in short broken ledges on the tilted
    bedding, more of them in the shade; the whole range is hazed toward the sky's cobalt."""
    summits = RANGE_SUMMITS[art]
    for x in range(N):
        top = interp(RANGE[art], x + 0.5) + 0.5 * (vnoise(x, 0, 1.6, 21) - 0.5)
        for y in range(int(math.floor(top)), N):
            cov = min(1.0, y + 1 - top)
            d = y - top
            s = min(summits, key=lambda q: abs(q - x))
            sy = interp(RANGE[art], s)
            spur = s + 0.45 * (y - sy) + 1.4 * (vnoise(y, s, 3, 22) - 0.5)       # the spur leans down to the right
            lit = smoothstep((spur - (x + 0.5)) / 1.2 + 0.5)
            up = 1 - smoothstep((y - sy) / 16)
            snow_lit = mix(warm_snow(0.3 + 0.2 * up), ramp('co_alpenglow', 5.2), 0.55 * up)
            snow_sh = ramp('co_snow', 5.0 + 0.8 * vnoise(x, y, 3, 24) + 0.6 * up)
            # rock: along the spur's crest, and in a few gullies (narrow, running down and a little left)
            crest = smoothstep((0.9 - abs(x + 0.5 - spur)) / 0.5) * smoothstep((vnoise(y, 0, 2.0, 25) - 0.45) / 0.1)
            gully = smoothstep((vnoise((x + 0.35 * y) * 0.9, y * 0.18, 1.4, 26) - 0.78) / 0.05)
            band = y - 0.3 * (x - s)                                         # tilted bedding
            ledge = smoothstep((vnoise(x * 0.22, band * 1.1, 1.3, 27) - 0.64) / 0.05)
            rock = max(crest * 0.8, gully, ledge * (0.6 + 0.4 * (1 - lit))) * smoothstep((d - 1.0) / 1.5) \
                * (1 - smoothstep((d - 14) / 4))
            rock_c = mix(ramp('co_rock', 2.6 + 1.6 * lit), ramp('co_snow', 2.4), 0.35)
            c = mix(mix(snow_sh, snow_lit, lit), rock_c, 0.75 * rock)
            c = mix(c, ramp('co_sky', 3.4), 0.42 + 0.15 * smoothstep((d - 6) / 10))      # far haze, toward the cobalt
            put(im, x, y, c, cov)


# ---- the far wall across the canyon, in blue shade

def spire(im, cx, foot, height, width, seed, lit=0.5, snow=0.5, haze=0.0, art=True, haze_c=None):
    """A far Engelmann spruce: a narrow spire widening from its 1 px tip down, its boughs uneven, snow lying on the
    sunward side in a few clumps."""
    top = foot - height
    for y in range(int(math.floor(top)), int(foot) + 1):
        t = (y + 0.5 - top) / height
        if t < 0:
            continue
        w = width * (0.1 + 0.9 * t) * (0.75 + 0.5 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if y < top + 1:
                a *= (y + 1 - top)
            if a <= 0.05:
                continue
            s = 1.5 + 1.3 * lit * (x + 0.5 < cx) + 0.6 * (noise(x, y, seed) - 0.5) - 0.4 * t
            c = ramp('co_spruce', s)
            if noise(x, y, seed + 3) > 1 - snow and y % 2 == seed % 2:
                c = mix(c, sun_snow(0.5) if x + 0.5 < cx else ramp('co_snow', 5.0), 0.6)
            c = mix(c, haze_c if haze_c is not None else sky_colour(art, 40), haze)
            put(im, x, y, c, a)


def far_wall(im, art):
    """The canyon's far side: a slope of deep snow in blue shade falling to the river, a broken forest of small
    narrow spruce on it, hazed blue with distance."""
    pts = FAR[art]
    for x in range(N):
        top = interp(pts, x + 0.5) + 0.7 * (vnoise(x, 0, 1.8, 31) - 0.5)
        for y in range(int(math.floor(top)), N):
            cov = min(1.0, y + 1 - top)
            d = y - top
            c = ramp('co_snow', 3.7 + 0.5 * (vnoise(x, y, 4, 32) - 0.5) - 0.5 * smoothstep(d / 12))
            rock = smoothstep((vnoise(x * 0.7, y - 0.6 * x, 2.5, 33) - 0.7) / 0.06)
            c = mix(c, ramp('co_animas_shade', 2.4), 0.6 * rock)
            put(im, x, y, c, cov)
    rnd = random.Random(35)
    haze_c = mix(sky_colour(art, 44), ramp('co_snow', 4.6), 0.4)
    trees = []
    for _ in range(70):
        x = rnd.uniform(-1, 46)
        top = interp(pts, x)
        y = top + rnd.uniform(1.5, 14)
        if vnoise(x, y, 6.0, 36) < 0.4:
            continue
        trees.append((x, y, rnd.uniform(2.0, 3.4), rnd.randint(0, 999)))
    for x, y, h, sd in sorted(trees, key=lambda t: t[1]):
        if not art and 10 <= x <= 54 and y - h < 29:
            continue
        spire(im, x, y, h, 0.6 + 0.15 * h, sd, lit=0.2, snow=0.25, haze=0.35, art=art, haze_c=haze_c)


# ---- the granite wall above the shelf

def _crags():
    """Big crag faces on the wall, hand-placed: (x, y, half-width across the joints, tone)."""
    return [(8, 40, 4, 0.3), (14, 36, 5, -0.2), (20, 33, 5, 0.4), (25, 28, 6, -0.1), (31, 24, 6, 0.35),
            (36, 30, 5, -0.35), (40, 20, 6, 0.2), (45, 26, 6, -0.15), (47, 14, 6, 0.4), (52, 20, 5, -0.3),
            (55, 9, 6, 0.1), (58, 26, 5, 0.3), (61, 15, 5, -0.25), (30, 34, 4, 0.15), (52, 31, 4, 0.0)]


CRAGS = _crags()
# short thick snow patches on ledges of the wall: (x0, x1, row at x0, art) -- rows given for the art version and moved
# with the wall on the face
WALL_SNOW = [(22, 29, 30.5), (33, 39, 22.0), (44, 51, 17.0), (38, 44, 33.0), (52, 58, 12.0), (55, 61, 28.5),
             (13, 18, 38.0)]
# how tall the shaded cut above the rail is (rows, plus up to 3 more by noise)
CUT = {True: 5.0, False: 4.0}
# the clinging spruce on the wall: (x of its trunk, foot row) per version, and its bough the powder falls from
SPRUCE = {True: (40.0, 25.0), False: (58.0, 29.0)}


def wall_shift(art):
    """How far down the face's wall sits from the art version's, at the shelf (rows)."""
    return 0.0 if art else 7.5


def granite(art, x, y):
    """The sunlit granite at a pixel: crag faces of set tones, each lit on its upper-left and darker toward its
    lower-right joint, broken by chipped noise, with a few short thick snow patches on ledges."""
    ya = y - wall_shift(art) * (1 - 0.0 * x)
    best, tone = 1e9, 0.0
    lean = 0.0
    for cx, cy, hw, t in CRAGS:
        # distance across slanting joints: the faces are long along the bedding (rising to the right) and narrow
        # across it
        u = (x - cx) * 0.94 + (ya - cy) * 0.34
        v = -(x - cx) * 0.34 + (ya - cy) * 0.94
        d = (u / hw) ** 2 + (v / (hw * 0.6)) ** 2 + 0.6 * (vnoise(x, ya, 3.0, 41) - 0.5)
        if d < best:
            best, tone, lean = d, t, (-u / hw - v / (hw * 0.6))
    lit = 0.5 + 0.35 * max(-1.0, min(1.0, lean)) + 0.5 * tone
    lit += 0.35 * (vnoise(x, ya, 2.0, 42) - 0.5)
    step = 4.3 + 2.6 * lit
    c = ramp('co_animas_granite', step)
    # deep joints between the faces where the noise is low: plum hollows, short and irregular
    j = smoothstep((0.28 - vnoise(x * 0.9 + 0.5 * ya, ya * 1.3, 2.4, 43)) / 0.08)
    c = mix(c, ramp('co_animas_granite', 2.6), 0.55 * j)
    for x0, x1, r0 in WALL_SNOW:
        if x0 - 1 <= x <= x1 + 1:
            row = r0 - 0.3 * (x - x0)
            u = (x + 0.5 - x0) / (x1 - x0)
            th = 2.2 * math.sin(math.pi * max(0.0, min(1.0, u))) ** 0.5 + 0.5 * (vnoise(x, r0, 2, 44) - 0.5)
            if th >= 0.9 and row - th <= ya + 0.5 <= row + 0.6 and y >= rim(art, x + 0.5) + 2.5:
                c = mix(warm_snow(0.45 + 0.25 * (1 - (row - ya - 0.5) / 2)), ramp('co_snow', 6.4),
                        0.5 if ya + 0.5 > row - 0.3 else 0.0)
    return c


def near_wall(im, art):
    """The granite mountainside from the shelf up to its rim against the sky, a little snow along the rim where it
    is gentle, and the cut above the rails: blasted rock in its own shade, of uneven height."""
    for x in range(N):
        top = rim(art, x + 0.5)
        bot = trow(art, x) - 1
        for y in range(max(0, int(math.floor(top))), bot + 1):
            cov = min(1.0, y + 1 - top)
            c = granite(art, x, y)
            cut = CUT[art] + 3.0 * vnoise(x, 0, 3.5, 47) + 1.5 * (vnoise(x, 1, 1.3, 48) - 0.5)
            if y > bot - cut:                    # the cut above the shelf: blasted rock in its own shade
                k = smoothstep((y - (bot - cut)) / 1.2)
                c = mix(c, ramp('co_animas_granite', 3.4 + 1.4 * vnoise(x, y, 2.0, 49) - 0.6 * (y - bot + cut) / cut),
                        0.85 * k)
            put(im, x, y, c, cov)
        # snow along the rim, lit warm
        steep = abs(rim(art, x + 1.5) - rim(art, x - 0.5)) / 2
        for y in range(int(math.floor(top)), int(math.floor(top)) + 2):
            if 0 <= y < N and y < bot - 2 and steep < 1.2:
                a = (1.0 if y == int(math.floor(top)) else 0.55) * smoothstep((vnoise(x, 0, 3, 45) - 0.3) / 0.2)
                put(im, x, y, warm_snow(0.55), a * min(1.0, y + 1 - top))


def spruce_shadow(im, art):
    """The spruce's soft blue shadow on the sunlit granite, cast to the right and a little down by the low sun."""
    cx, foot = SPRUCE[art]
    h = len(SPRUCE_ROWS)
    for y in range(int(foot) - h + 3, int(foot) + 3):
        t = (y - (foot - h + 3)) / h
        x0 = cx + 1.5 + 2.0 * t
        for x in range(int(x0), int(x0 + 3 + 3 * t) + 1):
            if 0 <= x < N and 0 <= y < N and y < trow(art, x) - 2:
                a = 0.55 * (1 - abs(x + 0.5 - x0 - 1.5 - 1.5 * t) / (2.5 + 1.5 * t))
                if a > 0:
                    put(im, x, y, ramp('co_animas_shade', 4.6), a)


def clinging_spruce(im, art):
    """A small ragged group of spruce clinging to a shelf of the wall above the track, their feet above the stack's
    reach: a taller one leaning a little to the right, the one the snow drops from, a shorter one to its left and a
    small one half behind it on the right. Each is drawn by hand, irregular: a ragged leaning tip, drooping boughs of
    unlike length, deep green needles lit on the sunward side and snow loads mostly on the left. The face's group,
    the taller tree and the small one, stands in the right side column."""
    cx, foot = SPRUCE[art]
    for dx, dfoot, rows in SPRUCE_GROUP if art else SPRUCE_GROUP[::2]:
        h = len(rows)
        x0 = int(cx) - SPRUCE_TRUNK + dx
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in SPRUCE_LEGEND:
                    y = int(foot) + dfoot - h + 1 + j
                    if not art and 10 <= x0 + i <= 54 and y < 28:
                        continue
                    put(im, x0 + i, y, SPRUCE_LEGEND[ch]())


# hand-drawn, each irregular and leaning; s lit snow, S blue snow, m needles toward the sun, n needles in shade, t trunk
SPRUCE_MAIN = ['....n.....',
               '....nn....',
               '...mn.....',
               '...mnS....',
               '..smnn....',
               '...mmnnS..',
               '.ssmn.....',
               '..mmmnnS..',
               '.mmmn.....',
               'ssmmnnnSS.',
               '..mmmn....',
               '.smmmnnnS.',
               'mmm.tnn...',
               '....t.....']
SPRUCE_LEFT = ['..n...',
               '..mn..',
               '.smn..',
               '..mnS.',
               'ssmn..',
               '.mmnnS',
               'smmn..',
               '..tn..']
SPRUCE_SMALL = ['.n..',
                '.mn.',
                'smnS',
                '.mn.',
                'smnn',
                '.t..']
# (column offset from the main tree's box, foot offset, rows); drawn back to front
SPRUCE_GROUP = [(7, 1, SPRUCE_SMALL), (-4, 1, SPRUCE_LEFT), (0, 0, SPRUCE_MAIN)]
SPRUCE_ROWS = SPRUCE_MAIN
SPRUCE_TRUNK = 4
SPRUCE_LEGEND = {'s': lambda: warm_snow(0.3), 'S': lambda: ramp('co_snow', 7.0),
                 'm': lambda: ramp('co_spruce', 4.4), 'n': lambda: ramp('co_spruce', 2.8),
                 't': lambda: ramp('co_spruce', 1.2)}


# ---- the shelf and the track

def shelf(im, art):
    """The shelf: the far rail, a row of snowy ballast with faint ties at the near (left) end, the near rail, and a
    snowy shoulder whose outer edge is a rounded, lumpy lip of sunlit snow."""
    for x in range(N):
        r = trow(art, x)
        put(im, x, r - 1, ramp('co_animas_granite', 3.6), 0.35)          # the cut's foot, a little shaded
        put(im, x, r, ramp('co_animas_iron', 2.4))                       # the far rail
        c = mix(ramp('co_animas_shade', 4.6), sun_snow(0.5), 0.55)       # snowy ballast between the rails
        if x < 26 and x % 3 == 1:
            c = mix(c, ramp('co_animas_iron', 2.6), 0.3 * (1 - x / 26))  # faint ties, between the rails only
        put(im, x, r + 1, c)
        put(im, x, r + 2, ramp('co_animas_iron', 3.4))                   # the near rail
        lip = 1.6 + 1.2 * vnoise(x, 0, 2.6, 52)                          # the shoulder's lumpy outer edge
        for y in range(r + 3, r + 6):
            a = min(1.0, max(0.0, r + 3 + lip - y))
            if a > 0:
                put(im, x, y, sun_snow(0.85 - 0.25 * (y - r - 3) / 2 + 0.1 * vnoise(x, y, 3, 51)), a)


def drop_top(art, x):
    return trow(art, x) + 3


# low ledges of granite lying along the drop's contour, hand-placed: (column at the middle, rows below the lip,
# half length in columns, thickness in rows). Each is far wider than tall, with a level top and ragged ends.
LEDGES = [(11.0, 4.0, 7.5, 2.2), (33.0, 6.5, 10.0, 2.6), (54.0, 3.5, 6.5, 2.0)]


def ledge_at(art, x, y):
    """Where a pixel sits on a ledge: ('cap', a) on its thin snow cap, ('rock', a, lit) in its granite, ('shade', a)
    in the soft shadow on the snow under it, or None. The top follows the slope's contour; the lower edge and both
    ends are ragged, and the thickness thins toward the ends without ever rising in the middle."""
    scale = 1.0 if art else 0.6
    for cx, off, half, th in LEDGES:
        u = (x + 0.5 - cx) / (half * scale + 1.2 * (vnoise(y, cx, 1.5, 81) - 0.5))
        if abs(u) > 1:
            continue
        top = drop_top(art, x) + off * scale
        thick = th * scale ** 0.5 * (1 - abs(u) ** 3) ** 0.5 + 0.6 * (vnoise(x, cx, 1.7, 82) - 0.5)
        d = y + 0.5 - top
        if -1.0 <= d < 0:
            return ('cap', min(1.0, 1.4 * (1 - abs(u) ** 2)))
        if 0 <= d < thick:
            return ('rock', min(1.0, thick - d + 0.3), u < -0.55)
        if thick <= d < thick + 1.5:
            return ('shade', 0.45 * (1 - (d - thick) / 1.5) * (1 - abs(u)))
    return None


def drop(im, art):
    """Below the shelf's lip, the wall drops away steeply to the river: deep snow in cool blue shade, paling up
    toward the lip, with two or three low ledges of granite lying across it along the contour, each far wider than
    tall, under a thin cap of snow, with ragged ends and a soft shadow on the snow beneath. The face's drop is
    shorter, and its ledges with it."""
    for x in range(N):
        y0 = drop_top(art, x)
        mid, w = river_mid(art, x)
        y1 = int(math.floor(mid - w)) + 1
        for y in range(y0, y1 + 1):
            d = (y - y0) / max(1.0, y1 - y0)
            c = ramp('co_snow', 4.7 + 1.6 * (1 - d) + 0.5 * (vnoise(x * 0.5, y * 0.4, 2.0, 64) - 0.5))
            hit = ledge_at(art, x, y)
            if hit and hit[0] == 'cap':
                c = mix(c, ramp('co_snow', 7.4), hit[1])
            elif hit and hit[0] == 'rock':
                rock = ramp('co_animas_shade', (5.6 if hit[2] else 4.2) + 0.6 * vnoise(x, y, 2, 66))
                c = mix(c, rock, hit[1])
            elif hit and hit[0] == 'shade':
                c = mix(c, ramp('co_snow', 3.6), hit[1])
            put(im, x, y, c)


# ---- the river far below

def river_parts(art, x, y):
    """What lies at a pixel of the canyon's floor: 'water', 'far' (the ice shelf under the drop), 'near' (the ice
    shelf on the near side), 'bank' (snow beyond it) or None (above the river)."""
    mid, w = river_mid(art, x)
    d = y + 0.5 - mid
    if d < -w:
        return None
    far = 0.7 + 1.0 * vnoise(x, 0, 2.6, 71)
    near = 0.6 + 1.1 * vnoise(x, 1, 3.2, 72)
    if d < -w + far:
        return 'far'
    if d <= w - near:
        return 'water'
    if d <= w:
        return 'near'
    return 'bank'


def river(im, art):
    """Dark open water winding along the canyon's floor between white shelves of ice: opaque snowy shelves with
    crisp edges, the far one in shade, the near one lit, and the near bank deep in snow beyond, mostly in shade."""
    for x in range(N):
        for y in range(N):
            part = river_parts(art, x, y)
            if part is None:
                continue
            mid, w = river_mid(art, x)
            if part == 'far':
                c = ramp('co_snow', 6.8 + 0.8 * vnoise(x, y, 2, 73))
            elif part == 'water':
                c = ramp('co_animas_river', 1.4 + 1.8 * vnoise(x * 0.4, y * 2, 3.0, 75))
                if river_parts(art, x, y - 1) == 'far':
                    c = ramp('co_animas_river', 0.6)                 # the far shelf's dark lip on the water
            elif part == 'near':
                c = sun_snow(0.7 + 0.2 * vnoise(x, y, 2, 74))
            else:
                d = y + 0.5 - mid - w
                # the near bank, mostly in the canyon's blue shade, sun reaching it in a few warm patches
                sunny = smoothstep((vnoise(x * 0.4, y, 5, 77) - 0.55) / 0.1)
                c = mix(ramp('co_snow', 5.0 + 0.8 * vnoise(x * 0.6, y, 4, 76) - 0.1 * d), sun_snow(0.55), 0.8 * sunny)
            put(im, x, y, c)


def water_mask(art):
    return np.array([[river_parts(art, x, y) == 'water' for x in range(N)] for y in range(N)])


# glints on the open water: (column, first pose, length); each lit once a loop, on the river's middle row
GLINTS = [(6, 2, 2), (19, 9, 2), (33, 15, 2), (47, 22, 2), (58, 27, 1), (26, 30, 1), (12, 19, 1), (40, 5, 1)]


def glints(im, art, p):
    """Short pale glints come and go on the open water, each over five poses: in, held, out."""
    wm = WATER[art]
    for gx, p0, ln in GLINTS:
        q = (p - p0) % BEATS
        if q >= 5:
            continue
        a = (0.5, 0.9, 0.9, 0.5, 0.2)[q]
        mid, _ = river_mid(art, gx)
        gy = int(math.floor(mid))
        for i in range(ln + 1):
            x = gx + i
            if 0 <= x < N and wm[gy, x]:
                put(im, x, gy, mix(ramp('co_ice', 5.2), warm_snow(0.4), 0.4), a * (0.6 if i == ln else 1.0))


# ---- the train

# drawn level, rear (left) to front (right), rows 0 (top) .. 10 (the wheels' bottom, on the ballast row); each column
# is then stood on the track at its own column, so the whole train climbs the slope without turning
LOCO = ['............BBBB.....',
        '............kkkk.....',
        '...kkkkkk....kk......',
        '....gGGg....bkk.ll...',
        'cccc.GwwgGGGGGGGkllL.',
        'ggggggwwggggggggkk...',
        'gggggGgggggggggkkk...',
        'dddddddddddddddkkk...',
        'bbbbbbbbbbbbbbbbbbP..',
        '.kk.kk..kkkbkkkbkkPP.',
        '.kk.kk..kkk.kkk.kkPPP']
COACH = ['..........',
         '..........',
         '..........',
         '.rrrrrrrr.',
         'rRRRRRRRRr',
         'CCCCCCCCCC',
         'CwwCwwCwwC',
         'CwwCwwCwwC',
         'MMMMMMMMMM',
         'mkkmmmmkkm',
         '.kk....kk.']
GAP = ['.', '.', '.', '.', '.', '.', '.', '.', 'k', '.', '.']


def consist():
    """The whole train as one level sprite: two coaches, the locomotive, rear to front."""
    rows = []
    for j in range(11):
        rows.append(COACH[j] + GAP[j] + COACH[j] + GAP[j] + LOCO[j])
    return rows


TRAIN = consist()
TRAIN_LEN = len(TRAIN[0])
STACK_COL = TRAIN_LEN - 21 + 13.5           # the stack's middle, in the consist's columns
STEP = 4                                     # pixels a pose
FRONT0 = 14                                  # the front's column at pose 0


def train_legend(ch):
    return {
        'B': ramp('co_animas_brass', 8.6), 'b': ramp('co_animas_brass', 6.4), 'f': ramp('co_animas_loco', 1.2),
        'k': ramp('co_animas_iron', 1.0), 'R': ramp('co_animas_loco', 1.0), 'G': ramp('co_animas_loco', 7.0),
        'g': ramp('co_animas_loco', 4.8), 'd': ramp('co_animas_loco', 2.6), 'c': ramp('co_animas_iron', 0.6),
        'w': ramp('co_animas_window', 7.0), 'l': ramp('co_animas_brass', 5.0), 'L': ramp('co_animas_window', 9.6),
        'P': ramp('co_animas_maroon', 7.0), 'r': ramp('co_animas_maroon', 3.0),
        'C': ramp('co_animas_cream', 8.0), 'M': ramp('co_animas_maroon', 5.6), 'm': ramp('co_animas_maroon', 3.4),
    }.get(ch)


def coach_roof(ch):
    return ramp('co_animas_maroon', 2.2) if ch == 'r' else ramp('co_animas_iron', 3.4)


def phase(p):
    """The pose in the train's own pass, -8 .. 23: 0 is frame 0, 22 and on the shelf is empty."""
    return (p + 8) % BEATS - 8


def front(p):
    """The front's column at pose p (any whole number: poses before 0 and after 31 run on round the loop)."""
    return FRONT0 + STEP * phase(p)


def train_pixels(art, p):
    out = {}
    x_front = front(p)
    x_rear = x_front - TRAIN_LEN + 1
    for i in range(TRAIN_LEN):
        x = x_rear + i
        if not 0 <= x < N:
            continue
        base = trow(art, x) + 1                  # the wheels' bottom row: on the ballast, between the rails
        for j in range(11):
            ch = TRAIN[j][i]
            if ch == '.':
                continue
            y = base - 10 + j
            if ch in 'rR' and i < TRAIN_LEN - 21:
                c = coach_roof(ch)
            else:
                c = train_legend(ch)
            out[(x, y)] = c
    return out


# ---- the smoke

def puff_state(art, e, p):
    """Where the puff chuffed out at pose e is at pose p, how big, how dense and how lit: None once it has gone."""
    a = p - e
    if a < 0 or a > 15:
        return None
    sx = front(e) - TRAIN_LEN + 1 + STACK_COL + 0.5
    if not -14 <= sx <= 84:                          # past the edges too, so the plume never ends in a round cap
        return None
    sy = track(art, sx) + 1 - 10 - 0.5
    big = 1.0 if e % 2 == 0 else 0.8                   # the chuffs alternate, strong and lighter
    rise = 5.5 * (1 - math.exp(-a / 2.0)) - 0.3 * max(0.0, a - 5)
    x = sx - 1.1 * a - 0.05 * a * a
    y = sy - rise
    r = (1.9 + 0.5 * a) * (0.85 + 0.15 * big)
    if not art:
        y = max(y, FACE_CEIL + 0.6 * r)
    strength = big * math.exp(-a / 7.0) * smoothstep((13.5 - a) / 5)
    glow = min(1.0, 0.25 + 0.08 * a)                   # higher and older, the more it catches the pink light
    return x, y, r, strength, glow


YY, XX = np.mgrid[0:N, 0:N] + 0.5
SMOKE_NOISE = np.array([[vnoise(x, y, 2.2, 81) for x in range(N)] for y in range(N)])


def smoke_layer(art, p):
    """The plume at pose p: one unbroken column through the last sixteen chuffs, newest at the stack. Between two
    chuffs it is filled in by four samples, so it never breaks into separate puffs; each sample is a round billow
    with a soft 1 px edge, a little fatter at each chuff (the billows roll with the smoke), and the column's edge is
    broken by soft noise. A billow is lit mostly by where it is (higher and older, more of the pink light) and a
    little by where in it a pixel lies (its upper left). Returns lightness and alpha images."""
    pts = [st for st in (puff_state(art, e, p) for e in range(p, p - 17, -1)) if st is not None]
    clear = np.ones((N, N))
    light = np.zeros((N, N))
    wsum = np.zeros((N, N))
    samples = []
    for (x0, y0, r0, s0, g0), (x1, y1, r1, s1, g1) in zip(pts, pts[1:] + pts[-1:]):
        for k in range(4):
            t = k / 4
            samples.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, (r0 + (r1 - r0) * t) * (1 + 0.22 * math.cos(math.pi * t)),
                            s0 + (s1 - s0) * t, g0 + (g1 - g0) * t))
    for x, y, r, s, glow in samples:
        dist = np.sqrt((XX - x) ** 2 + (YY - y) ** 2) + 1.2 * (SMOKE_NOISE - 0.5)
        g = np.clip((r - dist) / 1.2 + 0.5, 0, 1)
        g = g * g * (3 - 2 * g)
        a = s * g
        clear *= 1 - 0.75 * a
        local = np.clip(0.5 + ((y - YY) + 0.6 * (x - XX)) / (1.5 * r), 0, 1)
        light += a * (0.45 * glow + 0.55 * local)
        wsum += a
    alpha = np.clip(1 - clear, 0, 0.95)
    alpha = np.round(alpha * 8) / 8
    alpha[alpha < 0.3] = 0
    if not art:
        alpha *= 1 - CALM
    return light / np.maximum(wsum, 1e-6), alpha


def smoke_colour(top):
    """Shaded lilac-grey underneath, through soft grey, to a pink-lit white on top."""
    t = np.clip(top, 0, 1)[..., None]
    lo = np.array(rgb(ramp('co_animas_smoke', 2.4)), float)
    md = np.array(rgb(ramp('co_animas_smoke', 6.8)), float)
    hi = np.array(rgb(mix(ramp('co_animas_smoke', 10.0), ramp('co_alpenglow', 7.0), 0.25)), float)
    return np.where(t < 0.5, lo + (md - lo) * (t * 2), md + (hi - md) * (t * 2 - 1))


def smoke(im, art, p):
    top, alpha = smoke_layer(art, p)
    col = smoke_colour(top)
    im += (col - im) * alpha[..., None]


# ---- the snow off the spruce

POWDER = 11          # the pose the clump slides (the train is passing under the tree)


def spruce_clump(art):
    cx, foot = SPRUCE[art]
    x0 = int(cx) - SPRUCE_TRUNK
    y = int(foot) - len(SPRUCE_ROWS) + 1 + 9
    return x0 + 8, y          # the drooping tip of the main tree's long right bough


def powder(im, art, p):
    """The clump on the lowest right bough's tip: there until it slides, then a soft lump with a short trail of
    powder falling two and a half rows a pose through the tree's blue shadow, fading; the clump builds back a pixel
    at a time."""
    px, py = spruce_clump(art)
    q = p - POWDER
    clump = [(px, py, 1.0), (px + 1, py, 0.9), (px, py - 1, 0.7)]
    for j, (x, y, a) in enumerate(clump):
        back = POWDER + 10 + 2 * j
        if POWDER <= p < back:
            continue
        put(im, x, y, warm_snow(0.4), a)
    if not 0 <= q < 6:
        return
    # a soft lump two pixels wide that falls two and a half rows a pose, drifting a little right, with a short
    # thinning trail of powder above it; it fades as it falls
    head = py + 2 + 2.5 * q
    fade = 1 - q / 6.5
    hx = px + 0.3 * q
    for dx, dy, a in ((0, 0, 1.0), (1, 0, 0.8), (0, 1, 0.7), (1, 1, 0.5)):
        put(im, int(hx) + dx, int(head) + dy, ramp('co_snow', 8.6), a * fade)
    for i in range(1, 4):
        put(im, int(hx) + (i % 2), int(head) - i, ramp('co_snow', 8.0), 0.5 * (1 - i / 4) * fade)


def spruce_and_powder(im, art, p):
    """The spruce stands in front of the plume, which rolls by behind it, whole in every frame."""
    clinging_spruce(im, art)
    powder(im, art, p)


# ---- one pose

_BACK = {}
WATER = {}


def backdrop(art):
    if art in _BACK:
        return _BACK[art]
    im = np.zeros((N, N, 3))
    sky(im, art)
    far_range(im, art)
    far_wall(im, art)
    near_wall(im, art)
    spruce_shadow(im, art)
    drop(im, art)
    river(im, art)
    shelf(im, art)
    WATER[art] = water_mask(art)
    _BACK[art] = im
    return im


def frame_at(p, art):
    im = backdrop(art).copy()
    glints(im, art, p)
    for (x, y), c in train_pixels(art, p).items():
        put(im, x, y, c)
    smoke(im, art, p)
    spruce_and_powder(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'train')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'high blue': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
