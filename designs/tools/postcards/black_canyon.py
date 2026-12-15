"""black-canyon: Black Canyon, a design of the Colorado series.

The picture. A clear late-winter afternoon on the rim of the Black Canyon of the Gunnison. We stand on the snowy
south rim at the left, at an overlook where a gnarled juniper leans out over the gulf, and look down into the slot of
the gorge. The sky and the far rim take the top third: deep high-altitude blue, a low far range and a strip of snowy
plateau glowing with pink alpenglow. Below the far rim two walls of near-black schist close into a narrow V: the far
wall across, a low sun lighting only a band along its top where the tips of its buttresses catch the light, its face
falling below that into violet shadow, bluer and blacker toward the bottom; and the near wall, dropping steeply from
our rim in shadow, the juniper dark against it. Thin pale pink pegmatite veins zigzag diagonally across the dark rock,
broken where gullies cut. At the very bottom of the V, deep below, the Gunnison is a thin jade thread with a few
white rapids, coming round a bend from behind a spur. A peregrine falcon, small and whole, circles high over the
canyon. No people, no signs, no railing, no lettering.

Something alive. The peregrine circles high, folds its wings and stoops, a tucked teardrop, steeply down past the
lit wall; deep in the gorge it swoops out level and climbs back in a long arc to its circling. The rapids sparkle
slowly. A little snow sifts off the far rim's edge into the shadow. The alpenglow on the far rim and the upper wall
warms and eases back.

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
    co_black_juniper    the rim's juniper: near-black olive, dark sage, a lit dusty green
    co_black_falcon     the peregrine: dark slate head, blue-slate back, barred grey, a pale cream front

The world is drawn once in a frame of its own (art-space, `world_at`, `ledge_at`, `tree_at`) and sampled through
each version's placement (PLACE), so the face's smaller canyon keeps the same bands and ledges. Each pixel has two
colours, in the first light and in the warm light; a pose mixes them by how warm the light has grown, most at the
rim.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. The far range
and the plateau lie still below row 26 at x 10-54 (`ceiling`); every change eases to nothing at x 10-54 above row 28
(calm_zone). The face shows the slot a little smaller, its far rim at row 30. The falcon circles in the right side
column above the rim and stoops down it into the canyon.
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
        "description": "The dark sheer walls of the Black Canyon of the Gunnison, streaked with pink pegmatite, "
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
    # the juniper: near-black olive, dark sage, a lit dusty green
    'co_black_juniper': pk.make_ramp(['#070D0A', '#0E1A14', '#18281C', '#243826', '#344A30', '#4A5E3C',
                                      '#64744C']),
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


# ---- placement: art-space (xa, ya) = (LOOK + (x - CX) / S, BASE - (BOTTOM - y) / S)

# (scale, art-space column at the panel's middle, art-space row at the panel's bottom edge): the face shows the
# slot a little smaller, its far rim under the clock at row 30
PLACE = {True: (1.0, 32.0, 64.0), False: (0.8, 30.0, 64.0)}
CX, BOTTOM = 32.0, 64.0


def to_art(art, x, y):
    s, look, base = PLACE[art]
    return look + (x - CX) / s, base - (BOTTOM - y) / s


def to_screen(art, xa, ya):
    s, look, base = PLACE[art]
    return CX + (xa - look) * s, BOTTOM - (base - ya) * s


def ceiling(art, xa):
    """On the face, the highest art-space row a still shape may reach at a column: row 26 under the clock and the
    date, nothing in the side columns. In the art version, nothing."""
    if art:
        return -99.0
    x, _ = to_screen(art, xa, 0)
    inside = 1 - smoothstep((max(9.0 - x, x - 55.0)) / 3.0)
    return -99.0 + (to_art(art, x, 26.5)[1] + 99.0) * inside


# ---- sky

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt, paling to a clear blue low over the far
    range."""
    if art:
        return [(0, R('co_sky', 1.9)), (6, R('co_sky', 2.6)), (11, R('co_sky', 3.4)), (15, R('co_sky', 4.3)),
                (19, R('co_sky', 4.8))]
    return [(0, R('co_sky', 1.8)), (10, R('co_sky', 2.5)), (20, R('co_sky', 3.1)), (25, R('co_sky', 3.7)),
            (28, R('co_sky', 4.4)), (31, R('co_sky', 4.8))]


def sky_colour(art, y):
    st = sky_stops(art)
    if y <= st[0][0]:
        return st[0][1]
    for (y0, c0), (y1, c1) in zip(st, st[1:]):
        if y0 <= y <= y1:
            return lerp(c0, c1, (y - y0) / max(1, y1 - y0))
    return st[-1][1]


# ---- the world in art-space: the sky and the far rim take the top third; below it the slot of the gorge, the far
# wall across on the right and the near wall falling from our rim on the left, meeting at the river far below

def far_range(xa, art):
    """The low far range beyond the far rim: soft rounded snowy ridges, highest at the right."""
    top = (15.6 - 1.8 * math.exp(-((xa - 46) / 9.0) ** 2) - 2.6 * math.exp(-((xa - 68) / 8.0) ** 2)
           - 1.2 * math.exp(-((xa - 16) / 7.0) ** 2) + 0.5 * (vn(xa, 0, 3.0, 5) - 0.5))
    return max(top, ceiling(art, xa))


def plateau_top(xa, art):
    return max(17.6 + 0.5 * (vn(xa, 0, 4.0, 7) - 0.5), ceiling(art, xa) + 0.3)


def rim(xa):
    """The far rim's edge: a level plateau, broken by two shallow notches where gullies cut back into it."""
    r = 20.6 + 0.6 * (vn(xa, 0, 5.0, 11) - 0.5)
    for c, d, w in ((38.0, 1.2, 2.4), (58.5, 1.0, 2.0)):
        r += d * max(0.0, 1 - abs(xa - c) / w)
    return r


# our side's edge, top to bottom: (column, row). Left of it is our snowy rim, ending in the overlook where the
# juniper stands; right of it the near wall drops into the slot.
NEAR = [(13.0, 21.0), (11.0, 25.0), (8.5, 30.0), (6.5, 35.0), (6.0, 40.0), (7.5, 45.0), (10.5, 50.0), (14.0, 55.0),
        (17.5, 60.0), (20.0, 64.0), (21.0, 70.0)]


def near_x(ya):
    """Our rim's edge at a row, a little ragged."""
    for (x0, y0), (x1, y1) in zip(NEAR, NEAR[1:]):
        if y0 <= ya <= y1:
            x = x0 + (x1 - x0) * (ya - y0) / (y1 - y0)
            break
    else:
        x = NEAR[0][0] if ya < NEAR[0][1] else NEAR[-1][0]
    return x + 0.7 * (vn(ya, 0, 2.2, 15) - 0.5)


def river_x(ya):
    """The river's middle at a row: from where it comes round a bend high in the slot, down toward us, winding."""
    t = ya - 27.0
    return 15.5 + 0.6 * t + 2.6 * math.sin(t / 4.2) * smoothstep(t / 6) + 0.3 * (vn(ya, 0, 3.0, 13) - 0.5)


RIVER_FROM = 37.0      # above this row a spur of the near wall hides the river round its bend


def river_width(ya):
    return 0.6 + 0.9 * smoothstep((ya - 27.0) / 37.0)


def _veins():
    """The pegmatite veins: long, thin, zigzag polylines running diagonally across the walls, each a run of short
    segments that turn by unlike angles, of unlike length; (points, half-width, seed)."""
    rnd = random.Random(1717)
    starts = [(30, 22), (44, 21), (58, 23), (66, 30), (22, 31), (36, 36), (50, 40), (62, 46), (14, 36), (11, 46),
              (26, 47), (46, 54)]
    out = []
    for k, (x, y) in enumerate(starts):
        pts = [(float(x), float(y))]
        heading = rnd.choice((1, -1)) * rnd.uniform(0.6, 1.0)          # mostly diagonal, down to either side
        for _ in range(rnd.randint(4, 7)):
            ln = rnd.uniform(3.0, 8.0)
            turn = rnd.uniform(0.45, 1.0) * (1 if len(pts) % 2 else -1)
            ang = math.atan2(1.0, heading) + turn * 0.6
            x += ln * math.cos(ang)
            y += ln * math.sin(ang) * 0.8
            pts.append((x, y))
        out.append((pts, rnd.uniform(0.32, 0.5), k))
    return out


VEINS = _veins()
SEGS = []
for _pts, _w, _k in VEINS:
    _s = 0.0
    for (_x0, _y0), (_x1, _y1) in zip(_pts, _pts[1:]):
        _ln = math.hypot(_x1 - _x0, _y1 - _y0)
        SEGS.append((_x0, _y0, _x1, _y1, _ln, _s, _w, _k))
        _s += _ln


def pegmatite(xa, ya):
    """How much of a pegmatite vein covers a point, 0..1: thin strokes, broken in places."""
    best = 0.0
    for x0, y0, x1, y1, ln, s0, w, k in SEGS:
        if not (min(x0, x1) - 2 <= xa <= max(x0, x1) + 2 and min(y0, y1) - 2 <= ya <= max(y0, y1) + 2):
            continue
        dx, dy = x1 - x0, y1 - y0
        t = max(0.0, min(1.0, ((xa - x0) * dx + (ya - y0) * dy) / (ln * ln)))
        d = math.hypot(xa - (x0 + dx * t), ya - (y0 + dy * t))
        s = s0 + t * ln
        on = smoothstep((vn(s, k, 3.0, 51 + k) - 0.3) / 0.08)
        best = max(best, on * smoothstep((w - d) / 0.3 + 0.5))
    return best


# the far wall's buttresses: (column at the rim, lean a row, reach of the lit face to the left, of the shaded face to
# the right, the row it starts at). Unequal widths and leans, each growing out of the plain face below the rim at its
# own row.
BUTTRESSES = [(14.0, 0.22, 4.5, 3.5, 24), (22.5, 0.30, 6.5, 2.5, 26), (30.0, 0.36, 4.0, 3.0, 31),
              (37.5, 0.30, 7.0, 3.0, 25), (46.0, 0.34, 5.0, 2.0, 29), (52.5, 0.26, 6.5, 3.5, 23),
              (61.5, 0.32, 7.5, 2.5, 28), (70.0, 0.26, 5.0, 3.0, 24), (78.0, 0.30, 6.0, 3.0, 30)]


def relief(xa, ya, kinds=BUTTRESSES):
    """How much a point of a wall faces the sun, 0..1: on the lit (left) face of a buttress, its crest, its shaded
    right face, or a dark gully between two."""
    best, lit, grow = 0.0, 0.05, 0.0
    for k, (c0, lean, wl, wr, start) in enumerate(kinds):
        c = c0 + lean * (ya - 20) + 1.4 * (vn(ya, k, 5.0, 300 + k) - 0.5)
        if xa <= c:
            h = 1 - (c - xa) / wl
            face = 0.62 + 0.25 * (c - xa) / wl if c - xa > 0.7 else 1.0
        else:
            h = 1 - (xa - c) / wr
            face = 0.12 + 0.1 * (xa - c) / wr
        if h > best:
            best, lit, grow = h, face, smoothstep((ya - start) / 5.0)
    lit = lit * smoothstep(best / 0.18) + 0.03
    lit = 0.6 + (lit - 0.6) * grow
    return max(0.0, min(1.0, lit + 0.12 * (vn(xa, ya, 2.0, 63) - 0.5)))


# the near wall's ribs, seen steeply from above and leaning back toward our rim
NEAR_RIBS = [(4.0, 0.30, 3.0, 2.0, 22), (9.0, 0.34, 2.5, 2.5, 28), (14.0, 0.38, 3.5, 2.0, 24),
             (19.0, 0.40, 2.5, 3.0, 33), (24.0, 0.42, 3.0, 2.0, 40)]


def band_line(xa):
    """The lower edge of the low sun's band across the upper far wall."""
    return rim(xa) + 11.0 + 0.05 * (xa - 30) + 2.4 * (vn(xa, 0, 4.0, 71) - 0.5)


HAZE = np.array(pk.rgb('#2C3C7A'), float)
DEEP = np.array(pk.rgb('#0A0E24'), float)       # the blue-black at the bottom of the slot
GOLD = np.array(pk.rgb('#FFD890'), float)       # the warmest of the light on snow
LEDGES = [(58.0, 23.0, 5)]


def ledge_snow(ledges, xa, ya):
    """How much snow covers a point on a wall's ledges, 0..1: short thick patches, thickest in the middle."""
    snow = 0.0
    for lx, ly, ln in ledges:
        if abs(ya - ly) < 2 and lx - 1 <= xa <= lx + ln + 1:
            t = (xa - lx) / ln
            th = 0.6 * math.sin(math.pi * max(0.0, min(1.0, t))) ** 0.6 + 0.2
            snow = max(snow, smoothstep((th - abs(ya - ly - 0.3)) / 0.35 + 0.5) * (0 <= t <= 1))
    return snow


def far_wall(xa, ya):
    """(base, warm, glow weight) for a point of the far wall: near-black schist, lit only by a band of low sun along
    its top, darker and bluer with depth to near-black at the bottom of the slot, pale pink veins across it."""
    top = rim(xa)
    lit = relief(xa, ya)
    lit = 0.72 + (lit - 0.72) * smoothstep((ya - top - 0.5) / 3.5)      # the rim's edge a level band of cliff
    sun = 1 - smoothstep((ya - band_line(xa) - 1.2 * (lit - 0.5)) / 1.4 + 0.5)
    depth = smoothstep((ya - top - 3) / 30.0)                            # 0 at the rim, 1 deep in the slot
    up = 1 - smoothstep((ya - top) / 8.0)
    tone = vn(xa, ya, 3.0, 81) - 0.5
    rock_sun = lerp(R('co_black_schist', 3.2 + 5.0 * lit + 0.4 * tone), R('co_alpenglow', 2.4), 0.3 * up * lit)
    rock_warm = lerp(R('co_black_schist', 3.6 + 5.4 * lit + 0.4 * tone), lerp(R('co_alpenglow', 3.6), GOLD, 0.25),
                     0.5 * up * lit)
    rock_shade = lerp(R('co_black_schist', (1.6 + 2.4 * lit + 0.3 * tone) * (1 - 0.7 * depth) + 0.5),
                      R('co_snow', 0.6), 0.3 * (1 - depth))
    rock_shade = lerp(rock_shade, DEEP, 0.55 * depth)                   # bluer toward the bottom of the slot
    peg = pegmatite(xa, ya) * smoothstep((lit - 0.18) / 0.1)            # broken where the gullies cut
    peg *= smoothstep((ya - band_line(xa)) / 2.5)                       # none across the sunlit band
    if peg > 0:
        rock_sun = lerp(rock_sun, R('co_black_pegmatite', 5.0 + 0.8 * lit), 0.85 * peg)
        rock_warm = lerp(rock_warm, R('co_black_pegmatite', 5.6 + 0.8 * lit), 0.85 * peg)
        rock_shade = lerp(rock_shade, R('co_black_pegmatite', 2.6 - 1.4 * depth), 0.8 * peg)
    base = lerp(rock_shade, rock_sun, sun)
    warm = lerp(rock_shade, rock_warm, sun)
    snow = smoothstep((top + 1.2 - ya) / 0.5 + 0.5) * (0.55 + 0.45 * smoothstep((vn(xa, 0, 2.5, 83) - 0.3) / 0.2))
    snow = max(snow, ledge_snow(LEDGES, xa, ya) * sun)
    if snow > 0:
        sn_sun = lerp(R('co_snow', 8.4), R('co_alpenglow', 6.0), 0.55 + 0.4 * up)
        sn_warm = lerp(lerp(R('co_alpenglow', 6.8), R('co_alpenglow', 8.0), 0.5 * up), GOLD, 0.35)
        base = lerp(base, sn_sun, snow)
        warm = lerp(warm, sn_warm, snow)
    return base, warm, sun * (0.35 + 0.65 * up)


def near_wall(xa, ya):
    """Our own wall, falling from our rim into the slot in deep shadow: near-black ribs lit only by the sky at its
    top, a few dim veins."""
    edge = near_x(ya)
    lit = relief(xa, ya, NEAR_RIBS)
    depth = smoothstep((ya - 22) / 36.0)
    sky = 1 - smoothstep((xa - edge) / 5.0)                              # the sky's light just under our rim
    c = lerp(R('co_black_schist', (1.4 + 1.6 * lit) * (1 - 0.6 * depth) + 0.6 + 1.0 * sky), R('co_snow', 1.6),
             0.35 * (1 - depth))
    peg = pegmatite(xa, ya) * smoothstep((lit - 0.18) / 0.1)
    return lerp(c, R('co_black_pegmatite', 2.0 - 1.0 * depth), 0.7 * peg)


def world_at(xa, ya, art):
    """The still world at an art-space point, back to front: (base, warm, glow weight), or None for the sky."""
    out = None
    fr = far_range(xa, art)
    if ya >= fr:
        d = ya - fr
        sl = far_range(xa + 0.7, art) - far_range(xa - 0.7, art)
        lit = smoothstep((0.15 - sl) / 0.5)
        rock = lerp(lerp(R('co_snow', 3.4), R('co_black_schist', 5.0), 0.35), HAZE, 0.2)
        snow = 1 - smoothstep((d - 1.0 - 1.4 * vn(xa, 0, 2.0, 91)) / 0.5)
        sn = lerp(R('co_snow', 5.4), lerp(R('co_snow', 7.6), R('co_alpenglow', 5.4), 0.6), lit)
        sn_w = lerp(R('co_snow', 5.6), lerp(R('co_alpenglow', 6.6), GOLD, 0.3), lit)
        out = (lerp(rock, sn, snow), lerp(rock, sn_w, snow), 0.8 * lit)
    pt = plateau_top(xa, art)
    if ya >= pt:
        # the plateaus on both sides: snow lit pink, with soft patches of dark scrub set back from the edge
        scrub = smoothstep((vn(xa, 0, 4.5, 93) - 0.55) / 0.1) * smoothstep((ya - pt - 0.3) / 0.5) \
            * (1 - smoothstep((ya - rim(xa) + 1.2) / 0.5))
        sn = lerp(R('co_snow', 7.2), R('co_alpenglow', 5.4), 0.7)
        sn_w = lerp(R('co_alpenglow', 7.0), GOLD, 0.4)
        sc = lerp(R('co_black_juniper', 2.0), R('co_black_schist', 3.0), 0.3)
        out = (lerp(sn, sc, 0.35 * scrub), lerp(sn_w, sc, 0.35 * scrub), 1.0)
    if ya >= rim(xa) or (ya >= pt + 1.5 and xa < near_x(ya)):
        rx, w = river_x(ya), river_width(ya)
        if xa < near_x(ya):
            return None                                                   # our rim: ledge_at paints it
        if xa < rx - w / 2 or (ya <= RIVER_FROM and xa < rx + 0.3):
            c = near_wall(xa, ya)
            out = (c, c, 0.0)
        elif xa <= rx + w / 2 and ya > RIVER_FROM:
            # the river, a thin bright line deep in the slot
            c = R('co_black_river', 4.4 + 1.4 * smoothstep((ya - 30) / 30) + 0.8 * (vn(ya, 0, 2.0, 95) - 0.5))
            out = (c, c, 0.0)
        else:
            out = far_wall(xa, ya)
    return out


# ---- our rim: snow lit warm on the left, its edge falling into the slot, and the overlook's juniper

def ledge_at(xa, ya):
    """Our rim: thick snow lit warm, rounded drifts with soft blue hollows, a bright lip along the edge. None off
    it."""
    if ya < plateau_top(xa, True) + 1.5 or xa >= near_x(ya):
        return None
    d = near_x(ya) - xa
    drift = vn(xa, ya * 0.5, 5.0, 112)
    sn = sun_snow(0.6 + 0.2 * (drift - 0.5) + 0.12 * smoothstep((ya - 40) / 20))
    sn = lerp(sn, sun_snow(0.15), 0.6 * smoothstep((d - 2.0) / 2.0) * smoothstep((drift - 0.58) / 0.12))
    if d < 1.0:
        sn = warm_snow(0.5)                                     # the lit lip
    elif d < 2.0:
        sn = lerp(sn, R('co_black_schist', 3.0), 0.35)          # rock showing just behind the lip
    return sn


# the juniper on the overlook, leaning out over the gulf: a twisted trunk and flat, uneven clumps of foliage, dark
# against the near wall, snow on their tops. trunk: (xa, ya) points from its root up; clumps: (xa, ya, rx, ry, seed)
TRUNK = [(3.0, 45.0), (4.4, 41.5), (4.2, 38.0), (5.8, 34.5), (8.4, 31.5), (11.0, 29.4)]
BRANCHES = [[(6.8, 33.4), (11.0, 34.0), (14.6, 32.6)]]
CLUMPS = [(12.4, 27.8, 3.8, 1.5, 1), (15.8, 31.6, 3.0, 1.3, 2), (7.6, 31.0, 2.2, 1.1, 4)]
BUSH = []


def tree_at(xa, ya):
    """The juniper at an art-space point: a colour, or None."""
    for cx, cy, rx, ry, sd in CLUMPS + BUSH:
        dx, dy = (xa - cx) / rx, (ya - cy) / ry
        r = math.hypot(dx, dy) + 0.35 * (vn(xa, ya, 1.6, 120 + sd) - 0.5)
        flat = dy + 0.25 * dx                                   # tilted: wind-swept to the right
        if r < 1.0:
            top = smoothstep((-dy - 0.15) / 0.5)
            lit = smoothstep((-dx + 0.4) / 1.2)
            c = R('co_black_juniper', 1.4 + 2.6 * lit * (1 - 0.5 * top) + 1.2 * (vn(xa, ya, 1.3, 130 + sd) - .5))
            snow = top * smoothstep((vn(xa * 1.5, 0, 1.6, 140 + sd) - 0.35) / 0.15) * (flat < -0.35)
            return lerp(c, sun_snow(0.55 + 0.2 * lit), 0.9 * snow)
    for pts, w in [(TRUNK, 0.95)] + [(b, 0.55) for b in BRANCHES]:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = x1 - x0, y1 - y0
            ln2 = dx * dx + dy * dy
            t = max(0.0, min(1.0, ((xa - x0) * dx + (ya - y0) * dy) / ln2))
            d = math.hypot(xa - x0 - dx * t, ya - y0 - dy * t)
            if d < w:
                side = (xa - x0 - dx * t) * dy - (ya - y0 - dy * t) * dx
                return lerp(R('co_black_schist', 2.0), R('co_black_schist', 6.0), 0.8 if side < 0 else 0.15)
    return None


# ---- sampling the still world into each version

SS = 3


def world_layer(art):
    """The still world in one version: the first light's and the warm light's images and the glow weight."""
    base, warm = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    weight = np.zeros((N, N))
    for y in range(N):
        sky = sky_colour(art, y)
        for x in range(N):
            ab, aw, gw = np.zeros(3), np.zeros(3), 0.0
            for j in range(SS):
                for i in range(SS):
                    xa, ya = to_art(art, x + (i + 0.5) / SS, y + (j + 0.5) / SS)
                    c = tree_at(xa, ya)
                    if c is None:
                        c = ledge_at(xa, ya)
                    if c is not None:
                        ab += c
                        aw += c
                        continue
                    w = world_at(xa, ya, art)
                    if w is None:
                        ab += sky
                        aw += sky
                    else:
                        ab += w[0]
                        aw += w[1]
                        gw += w[2]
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


# ---- the river's rapids

def _rapids():
    rnd = random.Random(707)
    out, ya = [], RIVER_FROM + 2.0
    while ya < 70:
        out.append((ya, rnd.random()))
        ya += rnd.uniform(2.5, 5.0)
    return out


RAPIDS = _rapids()


def rapids(im, art, p):
    """White water at a few places along the river: a pale fleck that brightens and dims once a loop, each at its own
    time, so the thread of river glints slowly."""
    for ya, ph in RAPIDS:
        x, y = to_screen(art, river_x(ya), ya)
        x, y = int(round(x)), int(y)
        if not (0 <= x < N and 0 <= y < N) or (not art and CALM[y, x] > 0):
            continue
        b = 0.5 + 0.5 * math.cos(2 * math.pi * (p / BEATS + ph))
        b = round(b * 4) / 4
        put(im, x, y, R('co_black_river', 6.8 + 1.8 * b), 0.9)


# ---- snow sifting off the far rim

SIFT_AT = 37.0


def sift(im, art, p):
    """A little snow sifting off the far rim's edge into the shadow: a loose stream that falls two rows a pose,
    drifting a little and thinning as it goes; each pixel lit once."""
    q = p - SIFT
    if not 0 <= q < 7:
        return
    x0, y0 = to_screen(art, SIFT_AT, rim(SIFT_AT) + 1.0)
    s = PLACE[art][0]
    head = y0 + 2.6 * s * q
    for i in range(10):
        y = head - i * 0.9 * s
        if y < y0:
            break
        x = x0 + 0.18 * (y - y0) + 0.4 * math.sin(y * 0.7)
        a = (1 - i / 10) * (1 - q / 8.0)
        if not art:
            a *= 1 - CALM[min(N - 1, int(y)), min(N - 1, int(x))]
        put(im, int(x), int(y), R('co_snow', 9.0), 0.9 * a)
        put(im, int(x) + 1, int(y), R('co_snow', 7.6), 0.45 * a)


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
    True: ([('soar', 1, 42, 3), ('soar', 1, 44, 3), ('beat', 1, 46, 3), ('soar', 1, 48, 3), ('soar', 1, 50, 4),
            ('soar', -1, 50, 4), ('soar', -1, 48, 3), ('beat', -1, 46, 3), ('soar', -1, 44, 3),
            ('soar', -1, 43, 4)]
           + [('half', -1, 44, 6), ('half', -1, 44, 9)]
           + [('stoop', -1, 44, 13), ('stoop', -1, 42, 18), ('stoop', -1, 40, 23), ('stoop', -1, 38, 28)]
           + [('pull', -1, 33, 33), ('pull', -1, 28, 33)]
           + [('soar', -1, 24, 31), ('beat', -1, 21, 29), ('soar', 1, 22, 26), ('beat', 1, 24, 24),
              ('soar', 1, 26, 22), ('beat', 1, 28, 20), ('soar', 1, 30, 18), ('beat', 1, 32, 16),
              ('soar', 1, 34, 13), ('soar', 1, 36, 11), ('beat', 1, 38, 9), ('soar', 1, 39, 7),
              ('soar', 1, 40, 5), ('soar', 1, 41, 4)]),
    False: ([('soar', -1, 55, 13), ('soar', -1, 55, 13), ('beat', -1, 55, 12), ('soar', -1, 55, 11),
             ('soar', 1, 55, 11), ('soar', 1, 56, 12), ('beat', 1, 56, 13), ('soar', 1, 55, 13),
             ('soar', -1, 55, 14), ('soar', -1, 55, 15)]
            + [('half', -1, 57, 17), ('half', -1, 57, 20)]
            + [('stoop', -1, 57, 24), ('stoop', -1, 56, 29), ('stoop', -1, 54, 34), ('stoop', -1, 52, 38)]
            + [('pull', -1, 47, 42), ('pull', -1, 42, 42)]
            + [('soar', -1, 37, 41), ('beat', -1, 34, 39), ('soar', 1, 36, 37), ('beat', 1, 39, 35),
               ('soar', 1, 42, 33), ('beat', 1, 45, 31), ('soar', 1, 48, 30), ('beat', 1, 51, 29),
               ('soar', 1, 55, 27), ('soar', 1, 55, 24), ('beat', -1, 55, 21), ('soar', -1, 55, 18),
               ('soar', -1, 55, 16), ('soar', -1, 55, 14)]),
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
