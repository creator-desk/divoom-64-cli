"""great-sand-dunes: Great Sand Dunes, a design of the Colorado series.

The picture. Late afternoon at the end of winter in the San Luis Valley. The tallest sand dunes in North America rise
in great smooth golden ridges across the middle of the panel, beneath the jagged, snowy Sangre de Cristo range. The
dunes are drawn as one terrain seen from the frozen creek bed: each dune a long rounded back rising to one sharp,
smoothly curving crest, with a steep slip face beyond it. The low sun comes from the left and a little behind, so the
backs facing it glow warm gold and apricot, deepening smoothly toward their feet, while the slip faces turned away
are deep amber-umber cooled with the sky's blue. White snow lies in streaks along the shaded lee sides and in the
hollows, and the crests cast their shadows over the lower ground. The highest dune lifts its summit against the dark,
forested foothills. Behind them the range stands as one rugged mass of many summits joined by notched ridges, deep in
snow with rock ribs showing on its shaded faces, its sunward faces pink with alpenglow under a deep high-altitude
blue sky. In front lies the wide, flat bed of Medano Creek, pale with ice, its sand rippled by the wind in a few long
soft lines.

A small herd of five elk (three cows, a calf and a bull with small antlers) walks in single file along a high crest
in the middle distance, seen against the bright dunes and the dark foothills beyond: tan bodies, darker necks and
legs, a pale rump. They are fixed hand-drawn sprites (two walking strides, standing with head raised), never rotated,
with no eye pixels; the bull's tines are single pixels that never cross.

Something alive. The herd walks right along the crest in clean steps, one stride a pose. Early in the loop the last
cow stops and lifts its head while the others walk on, then catches up. The file walks off the panel's right edge and
comes back in at the left, so at the end of the loop every elk stands where it stood at frame 0. A plume of sand
streams off the highest crest on the wind and settles. The sun sinks a little: the light on the dunes warms and the
shadows lengthen slightly, while the alpenglow on the range warms and eases back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the herd strung along the crest's left end, the first
light. The file walks LOOP columns in a loop, one period of its pattern, so the last pose runs into the first; the
last cow pauses (PAUSE, HEAD_UP). The plume streams and settles (PLUME); the light warms and eases back (GLOW_RISE,
GLOW_FALL).

The dunes are a height field (`height`): each dune a crest line with a height along it, a rounded windward back and a
steep slip face, joined by a smooth maximum. Each version looks at it through its own camera (CAM) and marches every
column of the panel from near to far (`raycast`), keeping what each sub-pixel sees: so near dunes hide far ones, and
the light falls on each point by its own slope, with the crests' shadows marched toward the sun. The range is painted in screen space, like the Maroon
Bells (`range_at`), from a hand-placed skyline and the spurs that run down from its summits.

The Colorado series' ramps (co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice) and warm_snow() and sun_snow()
are as in maroon_bells_snow.py; this picture adds co_dunes_sand (warm gold, apricot, amber, deep umber), co_dunes_umber
(the slip faces' shade, umber cooled toward the sky's blue) and co_dunes_elk.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. The range's
skyline stays in rows 25-28 between the side columns and rises higher only at the panel's edges; the dunes, the elk's
crest and the plume lie below row 28, and every change eases to nothing at x 10-54 above row 28 (calm_zone).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'great-sand-dunes'
FRAMES, SPEED = 48, 200
META = {"title": "Great Sand Dunes", "category": "nature",
        "description": "Huge golden sand dunes streaked with snow beneath the snowy Sangre de Cristo range, a small "
                       "herd of elk walking along a high crest above the frozen creek. #colorado #sanddunes #pixelart"}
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
    # dune sand in the low sun: deep umber, burnt amber, apricot, warm gold, pale gold
    'co_dunes_sand': pk.make_ramp(['#3A1C1E', '#6A3428', '#9A5432', '#C47A3E', '#E09C50', '#F0BA68', '#F8D490',
                                   '#FFEBC0']),
    # the slip faces' shade: deep umber to a warm amber-umber lit by the sand round it
    'co_dunes_umber': pk.make_ramp(['#24121A', '#3E1E1E', '#5A2E24', '#74402C', '#8A5236', '#9C6A48']),
    # the elk: near-black brown legs and mane, dark neck, brown-tan body, pale rump
    'co_dunes_elk': pk.make_ramp(['#24140E', '#3A2216', '#55331E', '#74482A', '#946038', '#B88A58', '#E4CC9E']),
})


def ramp(name, step):
    return pk.shade(name, step)


def vnoise(x, y, scale=4.0, seed=0):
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
    """Snow in the sun, t 0..1: a cool white, through alpenglow pink, to a peach-gold cream."""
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


def sstep(t):
    t = np.clip(t, 0.0, 1.0)
    return t * t * (3 - 2 * t)


def vramp(name, steps):
    """A ramp's colours at an array of fractional steps."""
    r = np.array([arr(c) for c in pk.paint_kit.RAMPS[name]])
    t = np.clip(np.asarray(steps, float), 0, len(r) - 1)
    i = np.minimum(len(r) - 2, t.astype(int))
    u = (t - i)[..., None]
    return r[i] + (r[i + 1] - r[i]) * u


def nz(x, y, scale, seed):
    """The kit's value noise over arrays."""
    f = np.vectorize(lambda a, b: pk.vnoise(a, b, scale, seed))
    return f(x, y)


# ---- the story, by pose (32 a loop)

GLOW_RISE, GLOW_FALL = (4, 13), (20, 30)       # the sun sinks and the light warms, holds, and eases back
PLUME = ((9, 14), (18, 25))                    # the sand plume streams off the high crest and settles


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


def glow(p):
    """How far the light has warmed at pose p, in eighths."""
    return round(env(p, (GLOW_RISE, GLOW_FALL)) * 8) / 8


# ---- sky

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt behind the text, paling low behind the
    range."""
    return [(0, ramp('co_sky', 1.2)), (10, ramp('co_sky', 1.9)), (20, ramp('co_sky', 2.7)),
            (26, ramp('co_sky', 3.2)), (32, ramp('co_sky', 4.0)), (40, ramp('co_sky', 5.0)),
            (63, ramp('co_sky', 5.4))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))


# ---- the Sangre de Cristo range, in screen space

# its skyline, left to right, in each version: one long mass with a high summit left of the middle, a second summit
# to the right, and lesser tops between, joined by notched ridges. On the face the middle stays below row 26 and the
# mass rises higher only at the panel's edges.
CREST = {
    True: [(-1, 15.0), (2, 13.8), (4.5, 12.4), (6, 12.9), (8, 10.6), (10, 9.8), (11.5, 10.4), (13.5, 8.0),
           (15.5, 6.2), (17.0, 5.4), (18.5, 5.9), (20, 7.4), (22, 8.6), (23.5, 8.2), (25, 9.8), (27, 11.4),
           (28.5, 12.6), (30, 12.0), (31.5, 13.2), (33.5, 12.2), (35.5, 10.4), (37.5, 9.0), (39.5, 8.2),
           (41, 8.6), (42.5, 10.0), (44, 10.6), (45.5, 12.2), (47.5, 13.0), (49, 12.4), (51, 14.0), (53, 15.2),
           (55, 14.6), (57, 16.2), (59.5, 17.4), (62, 17.0), (65, 18.4)],
    False: [(-1, 9.0), (0.5, 9.6), (1.5, 10.8), (2.5, 10.4), (3.5, 11.6), (4.5, 12.6), (5.5, 12.2), (6.5, 14.4),
            (7.5, 15.8), (8.5, 15.4), (9.5, 17.6), (10.5, 20.4), (11.5, 23.6), (12.5, 25.4), (14, 26.4), (16, 26.0),
            (18, 26.8), (20, 26.2), (22, 27.0), (24, 27.6), (26, 27.0), (28, 27.8), (30, 26.8), (32, 27.4),
            (34, 26.2), (36, 25.8), (38, 26.4), (40, 26.0), (42, 26.8), (44, 26.2), (46, 25.8), (48, 26.4),
            (50, 26.0), (51.5, 25.4), (52.5, 23.8), (53.5, 21.6), (54.5, 19.8), (55.5, 19.2), (56.5, 17.2),
            (57.5, 16.6), (58.5, 14.8), (59.5, 13.2), (60.5, 13.6), (61.5, 12.0), (62.5, 11.0), (64, 9.8)],
}
# where the range's foot meets the foothills, by version
FOOT = {True: 30.0, False: 37.0}
# the faces' edges, each running down from a top point and splaying out: a spur (an arete coming toward the viewer;
# left of it the face turns toward the low sun on the left, right of it the face turns away) or a gully (right of it
# the next sunward face begins). (kind, top x, top row, bottom x at the foot)
EDGES = {
    True: [('spur', 10.0, 9.8, 8.0), ('gully', 13.0, 9.5, 14.5), ('spur', 17.0, 5.4, 23.0),
           ('gully', 28.5, 12.6, 29.0), ('spur', 39.5, 8.2, 45.0), ('gully', 47.5, 13.0, 49.5),
           ('spur', 55.0, 14.6, 59.0)],
    False: [('spur', 1.5, 10.8, 3.0), ('gully', 4.5, 12.6, 6.0), ('spur', 7.5, 15.8, 10.0),
            ('gully', 9.5, 17.6, 12.0), ('spur', 18.0, 26.8, 21.0), ('gully', 24.5, 27.4, 25.0),
            ('spur', 36.0, 25.8, 39.0), ('gully', 44.0, 26.4, 44.5), ('spur', 55.5, 19.2, 58.0),
            ('gully', 57.5, 16.6, 59.0), ('spur', 59.5, 13.2, 62.5)],
}


def interp(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[0][1] if x < pts[0][0] else pts[-1][1]


def range_crest(art, x):
    return interp(CREST[art], x) + 0.5 * (vnoise(x, 7, 1.4, 12) - 0.5)


def edge_x(art, i, y):
    kind, tx, ty, bx = EDGES[art][i]
    t = max(0.0, (y - ty) / (FOOT[art] - ty))
    return tx + (bx - tx) * t ** 0.8 + 0.9 * (vnoise(y, i, 3.0, 21 + i) - 0.5) * min(1.0, (y - ty) / 4)


def range_at(art, x, y):
    """The range at a screen point: None above its skyline, else (snow 0..1, lit 0..1, tone, height 0..1 from the
    skyline down to its foot). The faces between the spurs and gullies turn toward the low sun on the left or away
    from it. The mass is deep in snow; rock shows in broken, tilted ledges of unlike length, more of them on the
    shaded faces and low down where the slopes steepen, and in a thin dark line along each spur's shaded side."""
    top = range_crest(art, x)
    if y < top:
        return None
    foot = FOOT[art]
    h = max(0.0, min(1.0, (y - top) / max(1.0, foot - top)))
    best = None
    for i, (kind, tx, ty, bx) in enumerate(EDGES[art]):
        if y < ty:
            continue
        ex = edge_x(art, i, y)
        if ex <= x and (best is None or ex > best[0]):
            best = (ex, kind)
    lit = 1.0
    if best is not None:
        d = x - best[0]
        lit = 1 - smoothstep((d + 0.3) / 1.0) if best[1] == 'spur' else smoothstep((d - 0.2) / 1.4)
    lit = 0.06 + 0.94 * lit
    lit *= 0.84 + 0.16 * vnoise(x, y, 4.0, 77)
    tone = vnoise(x, y, 5.0, 81) - 0.5 + 0.4 * (vnoise(x * 1.3, y, 2.0, 82) - 0.5)
    # rock: crags in large soft patches, more of them on the shaded faces and low down where the slopes steepen,
    # and a few short tilted ledges; none on the topmost cornice
    crag = 0.65 * vnoise(x * 0.8, y * 1.1, 3.2, 33) + 0.35 * vnoise(x, y, 1.6, 34)
    thr = 0.66 - 0.16 * (1 - lit) - 0.12 * h
    rock = smoothstep((crag - thr) / 0.07)
    s = y + 0.42 * (x - 32) + 1.2 * (vnoise(x, y, 9.0, 39) - 0.5)
    for k, sy in enumerate((13.5, 20.0, 26.5)):
        wob = s + (0 if art else 8) + 0.8 * (vnoise(x, k, 4.0, 40 + k) - 0.5)
        if abs(wob - sy) < 1.0:
            piece = vnoise(x, k, 3.5, 50 + k)
            rock = max(rock, smoothstep((piece - 0.6 + 0.15 * (1 - lit)) / 0.06) * (1 - smoothstep(abs(wob - sy) / 0.6)))
    near_top = 1 - smoothstep((y - top - 0.6) / 1.4)
    snow = 1 - 0.9 * rock * (1 - near_top)
    return snow, lit, tone, h


def range_colours(cell):
    """One range pixel's colour in the first light (frame 0) and in the warmest light: sunward snow pink with
    alpenglow, shaded snow blue, rock deep plum in shade and warm red-brown in the sun."""
    snow, lit, tone, h = cell
    up = 1 - h
    snow_sun = mix(sun_snow(0.6 + 0.2 * tone), ramp('co_alpenglow', 5.6 + 0.5 * tone), 0.45 + 0.45 * up)
    snow_shade = ramp('co_snow', 4.9 + 0.6 * tone + 0.5 * up)
    rock_sun = mix(ramp('co_rock', 3.6 + 0.8 * tone), ramp('co_alpenglow', 2.6), 0.35 * up)
    rock_shade = mix(ramp('co_rock', 1.8 + 0.5 * tone), ramp('co_snow', 2.0), 0.5)
    snow_warm = mix(ramp('co_alpenglow', 6.4 + 0.5 * tone), '#FFD09A', 0.25 + 0.25 * up)
    rock_warm = mix(ramp('co_rock', 4.8 + 0.8 * tone), ramp('co_alpenglow', 3.2), 0.2 * up)
    shade = mix(rock_shade, snow_shade, snow)
    base = mix(shade, mix(rock_sun, snow_sun, snow), lit)
    warm = mix(shade, mix(rock_warm, snow_warm, snow), lit)
    return base, warm


SS = 3


def range_layer(art):
    """The range in one version: its first-light and warm images and coverage, painted at 3x3 sub-pixels."""
    base, warm = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    cov = np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            acc = [np.zeros(3), np.zeros(3)]
            hit = 0
            for j in range(SS):
                for i in range(SS):
                    cell = range_at(art, x + (i + 0.5) / SS, y + (j + 0.5) / SS)
                    if cell is None:
                        continue
                    hit += 1
                    for m, c in enumerate(range_colours(cell)):
                        acc[m] += arr(c)
            if hit:
                base[y, x], warm[y, x] = acc[0] / hit, acc[1] / hit
                cov[y, x] = hit / SS / SS
    return base, warm, cov


def foothills(im, art):
    """The forested foothills at the range's foot: a dark band of spruce and pinon, its top edge rounded into
    clumps, snow lying in a few pale patches between them."""
    foot = FOOT[art]
    for x in range(N):
        top = foot - 3.0 - 2.2 * vnoise(x, 0, 5.0, 301) - 1.0 * vnoise(x, 1, 2.0, 302)
        for y in range(int(math.floor(top)), N):
            a = min(1.0, y + 1 - top)
            d = y + 0.5 - top
            c = ramp('co_spruce', 1.6 + 0.9 * vnoise(x, y, 2.5, 303) + 0.5 * (1 - smoothstep(d / 6)))
            patch = smoothstep((vnoise(x * 0.6, y * 1.6, 2.0, 304) - 0.72) / 0.08) * (1 - smoothstep((d - 7) / 3))
            c = mix(c, ramp('co_snow', 4.6), 0.55 * patch)
            put(im, x, y, c, a)


# ---- the dunes: a height field seen through each version's camera

# each version's camera: the horizon's row, the vertical and horizontal focal lengths, its height over the creek bed
CAM = {True: dict(hr=30.0, fy=64.0, fx=64.0, h=9.0), False: dict(hr=36.0, fy=48.0, fx=64.0, h=9.0)}
Z_NEAR, Z_FAR = 11.0, 260.0
CREEK = 27.5        # the flat creek bed runs out to here, where the dune field begins

# Each dune: a crest line in the ground plane, its height along it, and the widths of its windward back and its slip
# face as multiples of the height. ('z', points) crests run mainly away from the viewer, their backs on the left
# (west, toward the sun) and their slip faces on the right; ('x', points) crests run across the view, their backs
# toward the viewer and their slip faces beyond. points: (along, across, height) on the crest.
DUNES = [
    # the great dune: its summit far off, its crest sweeping down toward the viewer in a long S
    ('z', [(30.0, 4.0, 0.0), (36.0, 0.0, 3.0), (44.0, -4.0, 7.5), (54.0, -5.0, 13.0), (66.0, -1.0, 19.0),
           (80.0, 6.0, 24.5), (92.0, 12.0, 26.0), (104.0, 18.0, 22.0), (118.0, 26.0, 13.0), (132.0, 34.0, 0.0)],
     2.4, 1.4),
    # a second high dune on the right, its back to the low sun
    ('z', [(40.0, 22.0, 0.0), (48.0, 21.5, 5.0), (60.0, 24.0, 10.5), (72.0, 29.0, 14.0), (86.0, 36.0, 12.5),
           (100.0, 45.0, 6.0), (112.0, 53.0, 0.0)], 2.2, 1.4),
    # a high dune on the left, its slip face toward the viewer
    ('z', [(50.0, -30.0, 0.0), (58.0, -29.0, 4.0), (68.0, -31.0, 8.0), (82.0, -36.0, 10.0), (98.0, -44.0, 7.0),
           (114.0, -54.0, 0.0)], 2.2, 1.4),
    # the elk's crest: a long ridge across the middle distance, its back toward the viewer, rising to a high point
    # left of the middle and falling away gently to the right
    ('x', [(-32.0, 38.0, 0.0), (-23.0, 37.0, 3.0), (-13.0, 36.0, 5.0), (-4.0, 35.6, 5.7), (5.0, 36.0, 5.3),
           (14.0, 37.0, 4.0), (23.0, 38.0, 2.6), (32.0, 39.0, 0.0)], 2.6, 1.4),
]
ELK_DUNE = 3
# the creek's ribbons of ice across its bed: (depth, sway, frequency, phase, half-width)
ICE = [(14.6, 1.2, 0.13, 0.4, 0.4), (21.5, 2.6, 0.075, 2.6, 0.75)]


def _prep():
    out = []
    for axis, pts, wl, wr in DUNES:
        a = np.array([p[0] for p in pts])
        c = np.array([p[1] for p in pts])
        h = np.array([p[2] for p in pts])
        out.append((axis, a, c, h, wl, wr))
    return out


_DUNES = _prep()


def _smooth_interp(a, xs, ys):
    """Catmull-Rom through (xs, ys), held flat beyond the ends."""
    a = np.clip(a, xs[0], xs[-1])
    i = np.clip(np.searchsorted(xs, a) - 1, 0, len(xs) - 2)
    u = (a - xs[i]) / (xs[i + 1] - xs[i])
    p0 = ys[np.maximum(i - 1, 0)]
    p1, p2 = ys[i], ys[i + 1]
    p3 = ys[np.minimum(i + 2, len(xs) - 1)]
    return 0.5 * (2 * p1 + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u
                  + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)


def dune_height(k, x, z):
    """One dune's height at ground points (x, z): a rounded windward back rising to the crest, a steep, slightly
    concave slip face falling from it."""
    axis, a, c, h, wl, wr = _DUNES[k]
    along, across = (z, x) if axis == 'z' else (x, z)
    hc = np.maximum(0.0, _smooth_interp(along, a, h))
    cc = _smooth_interp(along, a, c)
    s = across - cc                       # > 0 beyond the crest: right of a 'z' crest, behind an 'x' crest
    out_of = np.maximum(0.0, np.maximum(a[0] - along, along - a[-1]))
    back = np.clip(-s / np.maximum(wl * hc, 1e-3), 0, None)
    slip = np.clip(s / np.maximum(wr * hc, 1e-3), 0, None)
    u = np.minimum(back, 1.0)
    f_back = 0.6 * (1 - u) ** 2 * (1 + 2 * u) + 0.4 * (1 - u) ** 1.5
    f_slip = np.clip(1 - slip, 0, 1) ** 1.25
    f = np.where(s < 0, f_back, f_slip)
    return np.where(out_of > 0, 0.0, hc * f)


def ground(x, z):
    """The height field: a gently rising sand sheet with the dunes on it, joined by a smooth maximum, so hollows
    between dunes are rounded and only the crests are sharp."""
    base = 0.25 * sstep((z - CREEK) / 6.0) + 0.35 * sstep((z - CREEK - 8) / 40.0)
    k = 0.45
    acc = np.exp(base / k)
    for d in range(len(_DUNES)):
        acc = acc + np.exp(dune_height(d, x, z) / k) - 1.0
    return k * np.log(acc)


def raycast(art, ss=3):
    """March every sub-column of the panel from near to far over the ground; for each sub-pixel keep the ground
    point it sees (x, z), or none (the sky and the range beyond)."""
    cam = CAM[art]
    W, H = N * ss, N * ss
    sx = (np.arange(W) + 0.5) / ss
    top = np.full(W, H, int)
    hx = np.full((H, W), np.nan)
    hz = np.full((H, W), np.nan)
    z = Z_NEAR
    while z < Z_FAR:
        wx = (sx - 32.0) * z / cam['fx']
        hh = ground(wx, np.full_like(wx, z))
        sy = cam['hr'] - cam['fy'] * (hh - cam['h']) / z
        sub = np.clip(np.ceil(sy * ss - 0.5).astype(int), 0, H)
        for col in np.nonzero(sub < top)[0]:
            hx[sub[col]:top[col], col] = wx[col]
            hz[sub[col]:top[col], col] = z
            top[col] = sub[col]
        z += max(0.02, 0.006 * z)
    return hx, hz


def sun_dir(g):
    """The sun's direction (toward it) at warmth g: low in the west, on the left and a little behind the viewer,
    sinking a little as the light warms."""
    elev = math.radians(17.0 - 3.0 * g)
    az = math.radians(8.0)          # how far round toward the viewer from straight left
    return np.array([-math.cos(elev) * math.cos(az), math.sin(elev), -math.cos(elev) * math.sin(az)])


def normals(x, z, e=0.08):
    hx = (ground(x + e, z) - ground(x - e, z)) / (2 * e)
    hz = (ground(x, z + e) - ground(x, z - e)) / (2 * e)
    n = np.stack([-hx, np.ones_like(hx), -hz], axis=-1)
    return n / np.linalg.norm(n, axis=-1, keepdims=True)


def cast_shadow(x, z, h, L):
    """1 where a point lies in the shadow another dune's crest casts toward the low sun, else 0, softened."""
    lh = np.array([L[0], L[2]])
    lh = lh / np.linalg.norm(lh)
    tan = L[1] / math.hypot(L[0], L[2])
    sh = np.zeros_like(x)
    for t in np.arange(0.4, 30.0, 0.5):
        px, pz = x + lh[0] * t, z + lh[1] * t
        over = ground(px, pz) - (h + 0.05 + t * tan)
        sh = np.maximum(sh, np.clip(over / 0.15, 0, 1))
    return sh


def dune_shading(art, ss=3):
    """For each sub-pixel the raycast sees: its ground point, height, normal, how the near crest lies, and the snow
    on it. Kept once per version; the light is applied per pose."""
    hx, hz = raycast(art, ss)
    m = ~np.isnan(hx)
    x, z = hx[m], hz[m]
    h = ground(x, z)
    n = normals(x, z)
    # hollows: how far a point lies below the mean of the ground round it
    r = 1.2
    mean = (ground(x + r, z) + ground(x - r, z) + ground(x, z + r) + ground(x, z - r)) / 4
    hollow = mean - h
    # how high up its own dune each point lies, 0 at the foot .. 1 on the crest
    hs = np.stack([dune_height(k, x, z) for k in range(len(_DUNES))])
    k = np.argmax(hs, axis=0)
    hc = np.stack([np.maximum(0.0, _smooth_interp(z if _DUNES[j][0] == 'z' else x, _DUNES[j][1], _DUNES[j][3]))
                   for j in range(len(_DUNES))])
    up = np.clip(hs[k, np.arange(len(x))] / np.maximum(hc[k, np.arange(len(x))], 0.5), 0, 1)
    return dict(mask=m, x=x, z=z, h=h, n=n, hollow=hollow, up=up, which=k, ss=ss)


_DS = {}


def shading(art):
    if art not in _DS:
        _DS[art] = dune_shading(art)
    return _DS[art]


def dune_light(art, g):
    """The dunes' colours and coverage at warmth g. The backs facing the low sun glow gold to apricot, deepening
    smoothly toward their feet; slip faces and cast shadows fall to deep amber-umber cooled with the sky's blue;
    snow lies in streaks along the shaded lee sides and in the hollows, blue in shade and pink-cream where the sun
    reaches; the creek bed in front is pale with ice, rippled in a few long soft lines."""
    d = shading(art)
    L = sun_dir(g)
    x, z, h, n = d['x'], d['z'], d['h'], d['n']
    direct = np.clip(n @ L, 0, None)
    # the crests' shadows fall over the dunes, not out across the low sand sheet in front, where a lone soft
    # shadow reads as a smudge
    sh = cast_shadow(x, z, h, L) * sstep((h - 0.8) / 0.6)
    sun = direct * (1 - sh)
    up = d['up']
    lit = np.clip(sun / 0.6, 0, 1) * (0.5 + 0.5 * up ** 0.8)
    tlit = np.clip((sun - 0.01) / 0.045, 0, 1)[:, None]
    far = np.clip((z - 30) / 120.0, 0, 1)
    sky_t = np.clip(n[:, 1], 0, 1)
    # the sand: gold to apricot in the sun, deepening smoothly toward the feet of the backs; in the shade a warm
    # amber-umber, cooled toward the sky's blue where the face turns up to it and lower down
    sand_sun = vramp('co_dunes_sand', 2.1 + 4.9 * lit + 0.25 * g + 0.8 * sstep((up - 0.92) / 0.06))
    sand_sun = sand_sun + (vramp('co_alpenglow', 3.4 + 2.6 * lit) - sand_sun) * (0.16 * g * lit)[:, None]
    umber = vramp('co_dunes_umber', 1.6 + 2.2 * up + 0.6 * far + 1.2 * (1 - up) ** 3)
    blue = vramp('co_snow', 1.8 + 1.2 * sky_t + 0.6 * far)
    shade_c = umber + (blue - umber) * (0.12 + 0.22 * (1 - up))[:, None]
    # faint wind ripples along the contours of the sunlit backs, a few long soft lines
    rip = sstep((np.sin(h * 5.2 + 2.2 * nz(x * 0.12, z * 0.12, 1.0, 71) * 3.0) - 0.86) / 0.14)
    rip *= sstep((lit - 0.35) / 0.3) * (1 - up) * (z > CREEK + 2)
    sand_sun = sand_sun + (vramp('co_dunes_sand', 1.8 + 5.0 * lit + 0.5 * g) - sand_sun) * (0.55 * rip)[:, None]
    sand = shade_c + (sand_sun - shade_c) * tlit
    # snow: a few long streaks lying along the contours of the shaded lee sides, and drifts in the hollow at the
    # dunes' feet along the creek
    along = x + z
    streak = nz(h * 1.1 + 0.9 * nz(along * 0.03, h * 0.2, 1.0, 53), along * 0.035, 1.0, 51)
    lee = 1 - tlit[:, 0]
    patchy = sstep((nz(along * 0.05, h * 0.12, 1.0, 55) - 0.25) / 0.18)
    snow = lee * patchy * sstep((streak - 0.6 + 0.12 * (1 - up)) / 0.05)
    drift = nz(x * 0.09, z * 0.6, 1.0, 54)
    foot = (1 - np.clip((z - CREEK - 1.0) / 2.5, 0, 1)) * (z > CREEK + 0.8)
    snow = np.maximum(snow, foot * lee * sstep((drift - 0.58) / 0.06))
    snow *= (z > CREEK + 0.8)
    snow_shade = vramp('co_snow', 6.0 + 1.6 * sky_t)
    snow_sun = np.array([arr(sun_snow(0.5 + 0.45 * l)) for l in lit])
    snow_c = snow_shade + (snow_sun - snow_shade) * tlit
    col = sand + (snow_c - sand) * snow[:, None]
    # haze toward the range: far dunes take a little of the low sky
    col = col + (arr(sky_colour(art, 40)) - col) * (0.12 * far)[:, None]
    # the creek bed: flat wet sand, rippled in a few long soft lines, with braided ribbons of pale ice across it
    creek = z < CREEK + 1.5
    if creek.any():
        cx, cz = x[creek], z[creek]
        edge = sstep((cz - CREEK + 1.0) / 2.5)
        ice = np.zeros_like(cx)
        for z0, amp, f, ph, w in ICE:
            mid = z0 + amp * np.sin(cx * f + ph) + 0.4 * amp * np.sin(cx * f * 2.3 + 1.7 * ph)
            wd = w * (0.6 + 0.8 * nz(cx * 0.08, z0, 1.0, 63))
            ice = np.maximum(ice, sstep((wd - np.abs(cz - mid)) / (0.25 * wd + 0.05) + 0.5))
        rip = sstep((np.sin(cz * 1.3 + 0.08 * cx + 4.0 * nz(cx * 0.04, cz * 0.15, 1.0, 61)) - 0.9) / 0.1)
        rip *= sstep((nz(cx * 0.07, cz * 0.3, 1.0, 65) - 0.5) / 0.15)
        sandc = vramp('co_dunes_sand', 4.0 + 0.4 * g + 0.6 * nz(cx * 0.1, cz * 0.5, 1.0, 64))
        sandc = sandc + (vramp('co_snow', 5.0 + 0.6 * np.clip((22.0 - cz) / 8.0, 0, 1)) - sandc) * 0.26
        sandc = sandc + (vramp('co_dunes_sand', 3.0 + 0.4 * g) - sandc) * (0.4 * rip)[:, None]
        wet = sstep((cz - CREEK + 2.2) / 1.6) * (1 - sstep((cz - CREEK - 0.6) / 0.6))
        sandc = sandc + (vramp('co_dunes_umber', 3.2) - sandc) * (0.5 * wet)[:, None]
        icy = vramp('co_ice', 5.0 + 1.2 * ice)
        icy = icy + (vramp('co_snow', 7.4 + 1.6 * ice) - icy) * 0.55
        c = sandc + (icy - sandc) * ice[:, None]
        col[creek] = c + (col[creek] - c) * edge[:, None]
    # back to the panel: average the sub-pixels
    ss = d['ss']
    H = W = N * ss
    img = np.zeros((H, W, 3))
    img[d['mask']] = col
    m = d['mask'].astype(float)
    cov = m.reshape(N, ss, N, ss).mean(axis=(1, 3))
    tot = (img * m[..., None]).reshape(N, ss, N, ss, 3).sum(axis=(1, 3))
    out = tot / np.maximum(m.reshape(N, ss, N, ss).sum(axis=(1, 3)), 1e-6)[..., None]
    return out, cov


def nearest_z(art):
    """Each pixel's nearest ground depth (for the elk: what stands in front of them)."""
    d = shading(art)
    ss = d['ss']
    zz = np.full(d['mask'].shape, np.inf)
    zz[d['mask']] = d['z']
    return zz.reshape(N, ss, N, ss).min(axis=(1, 3)), zz


# ---- the elk

# Fixed hand-drawn sprites, facing right (mirrored for the left), never rotated, with no eye pixels: a dark mane and
# legs, a darker neck and head, a brown-tan body lit along the back, a pale rump. The bull carries small antlers, a
# beam leaning back with one short tine, so they never cross. Poses: 'a' mid-stride, 'b' legs passing, 'up' standing
# with the head raised. The rows' letters: m mane and legs, n neck, h head, b body, B the lit back, r rump, a antler.
ELK_LEGEND = {'m': ('co_dunes_elk', 0.3), 'n': ('co_dunes_elk', 1.0), 'h': ('co_dunes_elk', 1.6),
              'b': ('co_dunes_elk', 3.6), 'B': ('co_dunes_elk', 4.6), 'r': ('co_dunes_elk', 6.4),
              'a': ('co_dunes_elk', 5.4)}
ELK_SPRITES = {
    'bull_a': ["....a.a..",
               ".....aa..",
               "......nhh",
               "......nn.",
               "rBBBBBnn.",
               "rbbbbbbb.",
               ".mbbbbbm.",
               ".mm...mm.",
               "m..m.m..m"],
    'bull_b': ["....a.a..",
               ".....aa..",
               "......nhh",
               "......nn.",
               "rBBBBBnn.",
               "rbbbbbbb.",
               ".mbbbbbm.",
               ".m.....m.",
               ".m.....m."],
    'bull_up': [".....a.a.",
                "......aa.",
                ".......hh",
                ".......n.",
                "......nn.",
                "rBBBBBnn.",
                "rbbbbbbb.",
                ".mbbbbbm.",
                ".m.....m.",
                ".m.....m."],
    'cow_a': [".....nhh",
              ".....nn.",
              "rBBBBnn.",
              "rbbbbbb.",
              ".mbbbbm.",
              ".m....m.",
              "m.m..m.m"],
    'cow_b': [".....nhh",
              ".....nn.",
              "rBBBBnn.",
              "rbbbbbb.",
              ".mbbbbm.",
              ".m....m.",
              ".m....m."],
    'cow_up': ["......hh",
               "......n.",
               ".....nn.",
               "rBBBBnn.",
               "rbbbbbb.",
               ".mbbbbm.",
               ".m....m.",
               ".m....m."],
    'calf_a': ["....nh",
               "rBBBn.",
               "rbbbb.",
               ".m..m.",
               ".m...m"],
    'calf_b': ["....nh",
               "rBBBn.",
               "rbbbb.",
               ".m..m.",
               ".m..m."],
}


def sprite_pixels(name, facing, x0, y0):
    """A sprite's pixels with its top-left at (x0, y0), mirrored when facing left (-1)."""
    rows = ELK_SPRITES[name]
    w = len(rows[0])
    out = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ELK_LEGEND:
                xx = x0 + (i if facing > 0 else w - 1 - i)
                out[(xx, y0 + j)] = ramp(*ELK_LEGEND[ch])
    return out


def crest_screen(art, wx):
    """Where the elk's crest is on screen at ground x: (screen x, screen row of the crest's top, its depth)."""
    axis, a, c, h, wl, wr = _DUNES[ELK_DUNE]
    z = float(_smooth_interp(np.array([wx]), a, c)[0])
    hh = float(ground(np.array([wx]), np.array([z]))[0])
    cam = CAM[art]
    return 32.0 + wx * cam['fx'] / z, cam['hr'] - cam['fy'] * (hh - cam['h']) / z, z


_CREST_ROW = {}


def crest_row(art, sx):
    """The elk's crest's screen row at screen column sx."""
    if art not in _CREST_ROW:
        pts = [crest_screen(art, wx) for wx in np.arange(-40.0, 40.0, 0.25)]
        _CREST_ROW[art] = (np.array([p[0] for p in pts]), np.array([p[1] for p in pts]))
    xs, ys = _CREST_ROW[art]
    return float(np.interp(sx, xs, ys))


# The herd, lead first, walking right: (kind, left edge at frame 0, rows below the crest, steps of its own). The calf
# walks beside the lead cow on the near side, a little lower; the gaps between them are uneven. The last cow is the
# one that stops and lifts its head.
HERD = [('cow', 41, 0), ('calf', 35, 2), ('bull', 23, 0), ('cow', 13, 0), ('cow', 2, 0)]
LOOP = 74                     # the file repeats every LOOP columns and walks exactly that far in a loop
PAUSE = (9, 11)               # the last cow stands, head raised, over these poses, then catches up
HEAD_UP = (9, 11)


def base_steps():
    """The columns the herd walks at each pose: 2 or 3, evenly mixed, LOOP in all."""
    return [round((k + 1) * LOOP / BEATS) - round(k * LOOP / BEATS) for k in range(BEATS)]


def elk_steps(i):
    """Elk i's steps at each pose. The last cow stands still through PAUSE, then takes one longer stride every
    other pose until it has made up the distance."""
    st = base_steps()
    if i != len(HERD) - 1:
        return st
    lag = sum(st[p] for p in range(PAUSE[0], PAUSE[1] + 1))
    for p in range(PAUSE[0], PAUSE[1] + 1):
        st[p] = 0
    short = [p for p in range(PAUSE[1] + 2, BEATS) if st[p] == 2]
    pick = [short[round(j * (len(short) - 1) / max(1, lag - 1))] for j in range(lag)]
    assert len(set(pick)) == lag, (lag, short)
    for p in pick:
        st[p] += 1
    return st


def elk_state(i, p):
    """(sprite, left edge, foot row offset) of elk i at pose p."""
    kind, x0, dy = HERD[i]
    st = elk_steps(i)
    x = x0 + sum(st[:p])
    walked = sum(1 for q in range(p) if st[q] > 0)
    if st[p - 1 if p else BEATS - 1] == 0 or (i == len(HERD) - 1 and PAUSE[0] <= p <= PAUSE[1]):
        name = kind + ('_up' if HEAD_UP[0] <= p <= HEAD_UP[1] and kind + '_up' in ELK_SPRITES else '_b')
    else:
        name = kind + ('_a' if (walked + i) % 2 == 0 else '_b')
    w = len(ELK_SPRITES[name][0])
    x = (x + w + 1) % LOOP - w - 1
    return name, x, dy


def herd(im, art, p):
    """The herd at pose p, back to front: each elk stands with its feet on the crest under its middle."""
    for i in sorted(range(len(HERD)), key=lambda i: HERD[i][2]):
        name, x, dy = elk_state(i, p)
        rows = ELK_SPRITES[name]
        w, h = len(rows[0]), len(rows)
        foot = int(math.floor(crest_row(art, x + w / 2.0) + 0.35)) + dy
        for (px, py), c in sprite_pixels(name, 1, x, foot - h + 1).items():
            put(im, px, py, c)


# ---- the sand plume

def plume_source(art):
    """Where the plume leaves the crest: art, the great dune's summit; face, the second dune's top, so that it
    streams out into the right side column below the clock."""
    k = 0 if art else 1
    axis, a, c, h, wl, wr = _DUNES[k]
    i = int(np.argmax(h))
    z, x, hh = a[i], c[i], h[i]
    cam = CAM[art]
    return 32.0 + x * cam['fx'] / z, cam['hr'] - cam['fy'] * (hh - cam['h']) / z


def plume(im, art, p):
    """A plume of sand blowing off the crest on the wind: a soft warm veil streaming away to the right and a little
    up, thinning as it goes, its wisps travelling a pixel a pose; it lifts, streams and settles once a loop."""
    e = env(p, PLUME)
    if e <= 0:
        return
    sx, sy = plume_source(art)
    ln, rise, half = (24.0, -0.16, 1.2) if art else (13.0, -0.06, 0.9)
    col = mix(ramp('co_dunes_sand', 8.4), ramp('co_alpenglow', 7.0), 0.3)
    for y in range(N):
        for x in range(N):
            u = (x + 0.5 - sx) / ln
            if not -0.05 <= u <= 1.2:
                continue
            mid = sy - 0.4 + rise * (x + 0.5 - sx) - 1.2 * u * u
            w = half * (0.6 + 1.6 * u)
            d = abs(y + 0.5 - mid) / w
            if d > 2.2:
                continue
            wisp = 0.7 + 0.3 * math.cos(2 * math.pi * ((x - p) / 9.0 + 0.3 * (y - mid) / 3.0))
            a = math.exp(-1.5 * d * d) * smoothstep(u / 0.05 + 0.4) * (1 - smoothstep((u - 0.4) / 0.7)) * wisp * e
            a *= smoothstep((1.3 * e - u) / 0.35) * 0.85
            if not art:
                a *= 1 - CALM[y, x]
            if a > 0.03:
                put(im, x, y, col, round(a * 10) / 10)


# ---- one pose

_BACK = {}


def backdrop(art):
    if art in _BACK:
        return _BACK[art]
    im = np.zeros((N, N, 3))
    sky(im, art)
    _BACK[art] = (im, range_layer(art))
    return _BACK[art]


def frame_at(p, art):
    sk, (rb, rw, rc) = backdrop(art)
    im = sk.copy()
    g = glow(p)
    col = rb + (rw - rb) * g
    if not art:
        col = col + (rb - col) * CALM[..., None]
    im += (col - im) * rc[..., None]
    foothills(im, art)
    dc, dcov = dune_lit(art, g)
    im += (dc - im) * dcov[..., None]
    if not art:                                   # the face keeps frame 0's light by the clock
        im0 = still_at(art)
        im = im + (im0 - im) * CALM[..., None]
    plume(im, art, p)
    herd(im, art, p)
    return im


_STILL = {}


def still_at(art):
    if art not in _STILL:
        sk, (rb, rw, rc) = backdrop(art)
        im = sk.copy()
        im += (rb - im) * rc[..., None]
        foothills(im, art)
        dc, dcov = dune_lit(art, 0.0)
        im += (dc - im) * dcov[..., None]
        _STILL[art] = im
    return _STILL[art]


_LIT = {}


def dune_lit(art, g):
    if (art, g) not in _LIT:
        _LIT[(art, g)] = dune_light(art, g)
    return _LIT[(art, g)]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'dunes')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'high blue': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
