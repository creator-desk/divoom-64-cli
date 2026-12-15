"""great-sand-dunes: Great Sand Dunes, a design of the Colorado series.

The picture. Late afternoon at the end of winter in the San Luis Valley. The tallest sand dunes in North America fill
the middle of the panel from edge to edge beneath the jagged, snowy Sangre de Cristo range: ridges of sand stacked in
depth, each one solid hill with a single sharp crest. A ridge's skyline climbs a rounded shoulder to its peak, and from
the peak the crest runs down across the ridge's front in a gentle S. The low sun comes from the left, so the back left
of each crest glows gold and apricot, brightest by the crest and deepening smoothly toward the foot, while the slip
face right of it is a smooth warm umber, darkest just under the crest and cooled with the sky's blue lower down. Snow
lies in a few soft patches down the slip faces and in the hollows at the ridges' feet. The nearest dunes are the
biggest, warmest and most saturated; the far ones, the great dune highest of all, take the pink haze toward the
range. Behind them the range stands as one rugged mass of summits joined by notched ridges, pink with alpenglow under
a deep high-altitude blue sky, above dark forested foothills. Along the bottom runs the bed of Medano Creek, pale
sand under ice with braided threads of clear ice across it.

A small herd far off on the high crest of the middle ridge: four cows and a bull, dark silhouettes against
the pale far dunes. They are fixed hand-drawn sprites a few pixels high (two walking strides, standing with the head
raised), never rotated, with no eye pixels; the bull's antlers are one beam sweeping back from the head, so they never
cross.

Something alive. The herd walks right along the crest in clean steps, with uneven gaps. Early in the loop one
cow stops and lifts its head while the others walk on, then catches up. At the crest's right end they walk behind the
near right dune, and they come out again from behind the near left one, so at the end of the loop every elk stands
where it stood at frame 0. A plume of sand streams off the great dune's peak on the wind and settles. The sun sinks a
little: the light on the dunes warms and the shade at the ridges' feet creeps up a little, while the alpenglow on the
range warms and eases back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the herd strung along the crest's left end, the first
light. The file walks LOOP columns in a loop, one period of its pattern, so the last pose runs into the first; one
cow pauses (PAUSE, HEAD_UP). The plume streams and settles (PLUME); the light warms and eases back (GLOW_RISE,
GLOW_FALL).

The dunes are drawn in screen space (RIDGES, `dune_fields`, `dune_light`): each ridge a skyline with one sharp peak
and a crest curve from the peak to the foot, sampled 3x3 a pixel. The range is painted in screen space, like the
Maroon Bells (`range_at`), from a hand-placed skyline and the spurs that run down from its summits.

The Colorado series' ramps (co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice) and warm_snow() and sun_snow()
are as in maroon_bells_snow.py; this picture adds co_dunes_sand (warm gold, apricot, amber, deep umber), co_dunes_umber
(the slip faces' shade) and co_dunes_elk.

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

# its skyline, left to right, in each version: one long crest with three broad summits of nearly one height, none
# standing above the rest and no real mountain's outline, joined by notched ridges. On the face the middle stays below row 26 and the
# mass rises higher only at the panel's edges.
CREST = {
    True: [(-1, 11.6), (1.5, 10.4), (3.5, 10.8), (5.5, 9.4), (7.5, 8.2), (9, 7.6), (10.5, 8.8), (12, 9.4),
           (14, 11.4), (16, 12.0), (18.5, 13.6), (20.5, 12.8), (22.5, 12.9), (24.5, 11.4), (26.5, 11.0),
           (28.5, 9.0), (30.5, 8.4), (32, 7.2), (33.5, 8.2), (35.5, 8.8), (37.5, 10.8), (39.5, 11.2), (41.5, 12.8),
           (43.5, 13.0), (45.5, 14.4), (47.5, 13.4), (49.5, 13.2), (52, 11.4), (54, 10.8), (55.5, 9.8), (57, 11.0),
           (59, 11.6), (61.5, 13.4), (65, 14.8)],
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
    True: [('spur', 9.0, 7.6, 17.5), ('gully', 18.5, 13.6, 22.0), ('spur', 32.0, 7.2, 41.5),
           ('gully', 45.5, 14.4, 47.0), ('spur', 55.5, 9.8, 62.0)],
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
        if y < ty and not (art and kind == 'gully'):
            continue
        ex = edge_x(art, i, max(y, ty))  # above a gully's head the sunward face still reaches the summit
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


# ---- the dunes, in screen space

# The dune field is drawn as ridges stacked in depth, far to near, each a solid mass of sand. A ridge's skyline climbs a
# rounded windward shoulder to one sharp peak and falls away beyond it; from the peak its crest runs down across the
# ridge's front in a gentle S to its foot. Left of the crest, turned to the low sun, lies the lit back; right of it the
# slip face, part of the same hill, running down to the foot. Nearer ridges are bigger, warmer and more saturated; far
# ridges take the pink haze toward the range. Rows are the art version's; the face squeezes the rows above FLOOR into a
# lower band (`face_row`), so its dunes stay below the clock.
FLOOR = 57.0
SQUEEZE = 0.73

# (name, depth 0 far .. 1 near, skyline left of the peak, skyline right of it, the crest from the peak down)
RIDGES = [
    ('great dune', 0.0,
     [(-8, 31.0), (2, 29.0), (10, 26.2), (17, 22.6), (23, 20.0)],
     [(23, 20.0), (29, 21.8), (36, 24.6), (44, 27.0), (54, 28.2), (72, 29.6)],
     [(23, 20.0), (27.0, 24.0), (28.2, 28.0), (29.8, 32.0), (33.4, 36.0), (38.0, 40.0)]),
    ('far right', 0.2,
     [(26, 33.0), (36, 30.0), (43, 27.0), (49, 24.6), (53, 23.6)],
     [(53, 23.6), (57, 24.8), (62, 26.6), (72, 28.6)],
     [(53, 23.6), (55.0, 27.0), (55.5, 30.5), (58.0, 34.0), (62.0, 37.0), (66.0, 40.0)]),
    ('elk ridge', 0.45,
     [(-8, 38.5), (2, 36.2), (10, 34.2), (18, 32.8), (27, 31.9), (36, 31.4), (41, 31.2)],
     [(41, 31.2), (47, 32.2), (54, 34.4), (61, 37.2), (72, 40.5)],
     [(41, 31.2), (44.0, 34.0), (49.0, 37.0), (56.0, 40.0), (64.0, 43.0), (72.0, 46.0)]),
    ('near right', 0.7,
     [(28, 47.0), (36, 43.4), (44, 38.4), (50, 33.8), (55, 30.0), (60, 27.6)],
     [(60, 27.6), (64, 28.0), (72, 29.6)],
     [(60, 27.6), (58.6, 33.0), (59.4, 38.0), (62.4, 43.0), (67.0, 48.0)]),
    ('near left', 1.0,
     [(-8, 29.0), (0, 27.6), (4, 27.0)],
     [(4, 27.0), (10, 28.8), (18, 32.4), (28, 37.8), (40, 43.4), (52, 47.2), (72, 50.8)],
     [(4, 27.0), (9.6, 33.0), (11.8, 40.0), (14.2, 47.0), (18.8, 54.0), (23.0, 62.0)]),
]
ELK_RIDGE = 2


def face_row(y):
    """The face's row for an art row: the rows above FLOOR squeezed down toward it."""
    return np.where(y < FLOOR, FLOOR - (FLOOR - y) * SQUEEZE, y)


def art_row(y):
    return np.where(y < FLOOR, FLOOR - (FLOOR - y) / SQUEEZE, y)


def cr_curve(pts, n=16):
    """A Catmull-Rom curve through the points, sampled n times a span."""
    p = [np.array(q, float) for q in pts]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p[i]) + (-p[i - 1] + p[i + 1]) * t
                              + (2 * p[i - 1] - 5 * p[i] + 4 * p[i + 1] - p[i + 2]) * t2
                              + (-p[i - 1] + 3 * p[i] - 3 * p[i + 1] + p[i + 2]) * t3))
    out.append(p[-2])
    return np.array(out)


_RG = {}


def ridge_curves(k):
    """Ridge k's skyline (xs, ys, a sharp corner at the peak) and its crest (ys, xs), sampled."""
    if k not in _RG:
        name, depth, left, right, crest = RIDGES[k]
        a, b = cr_curve(left), cr_curve(right)
        sky = np.concatenate([a, b[1:]])
        c = cr_curve(crest)
        _RG[k] = (sky[:, 0], sky[:, 1], c[:, 1], c[:, 0])
    return _RG[k]


def skyline(k, x):
    sx, sy, _, _ = ridge_curves(k)
    return np.interp(x, sx, sy)


def crest_x(k, y):
    """The crest's column at row y, carried on straight past its last point."""
    _, _, cy, cx = ridge_curves(k)
    x = np.interp(y, cy, cx)
    slope = (cx[-1] - cx[-2]) / (cy[-1] - cy[-2])
    return np.where(y > cy[-1], cx[-1] + (y - cy[-1]) * slope, x)


def creek_top(x):
    """The creek bed's soft wavy edge under the nearest dune."""
    return 56.4 + 0.8 * np.sin(x * 0.11 + 0.6) + 0.45 * np.sin(x * 0.29 + 2.0)


# the creek's braided ice threads: (row, swing, frequency, phase, width)
ICE = [(58.6, 1.3, 0.15, 0.3, 0.5), (60.0, 1.2, 0.10, 2.2, 0.42), (61.6, 1.0, 0.21, 4.0, 0.34)]

SS = 3


def dune_fields(art):
    """Per sub-pixel: which ridge (or -1 for none, len(RIDGES) for the creek) and the static fields the light needs.
    Kept once per version."""
    W = N * SS
    sxs = (np.arange(W) + 0.5) / SS
    X, Yp = np.meshgrid(sxs, sxs)
    Y = Yp if art else art_row(Yp)
    who = np.full(X.shape, -1)
    for k in range(len(RIDGES)):
        who = np.where(Y >= skyline(k, X), k, who)
    creek = Yp >= creek_top(X)
    who = np.where(creek, len(RIDGES), who)
    f = dict(X=X, Y=Y, Yp=Yp, who=who)
    # each ridge's own measures
    s = np.zeros(X.shape)      # how far down the ridge, 0 on its skyline .. 1 at its foot
    dc = np.zeros(X.shape)     # distance from the crest, + into the lit back, - into the slip face
    depth = np.zeros(X.shape)
    along = np.zeros(X.shape)
    for k, (name, dp, left, right, crest) in enumerate(RIDGES):
        m = who == k
        if not m.any():
            continue
        x, y = X[m], Y[m]
        top = crest[0][1]
        foot = crest[-1][1]
        s[m] = np.clip((y - skyline(k, x)) / (foot - top), 0, 1.5)
        dc[m] = crest_x(k, y) - x
        depth[m] = dp
        ang = math.atan2(crest[-1][1] - top, crest[-1][0] - crest[0][0])
        along[m] = x * math.cos(ang) + y * math.sin(ang)
    f.update(s=s, dc=dc, depth=depth, along=along)
    # snow: a few soft irregular patches lying down the lower slip faces and in the hollows at the ridges' feet
    n1 = nz(along * 0.13 + 3.1 * depth, (X * math.sin(0.6) - Y * math.cos(0.6)) * 0.3, 1.0, 81)
    n2 = nz(X * 0.12, Y * 0.35 + 7 * depth, 1.0, 82)
    n3 = nz(X * 0.2, Y * 0.2 + 5 * depth, 1.0, 86)
    slipsnow = (dc < -1.5) * sstep((s - 0.22) / 0.25) * sstep((n1 - 0.52) / 0.07) * sstep((n3 - 0.35) / 0.15)
    footsnow = (dc > 0) * sstep((s - 0.86) / 0.08) * sstep((n2 - 0.66) / 0.08)
    f['snow'] = np.where((who >= 0) & (who < len(RIDGES)), np.maximum(slipsnow, footsnow) * 0.9, 0.0)
    f['ripn'] = nz(X * 0.1, Y * 0.1, 1.0, 83)
    f['cn'] = nz(X * 0.08, Yp * 0.5, 1.0, 84)
    return f


_DF = {}


def fields(art):
    if art not in _DF:
        _DF[art] = dune_fields(art)
    return _DF[art]


def dune_light(art, g):
    """The dunes' and the creek's colours and coverage at warmth g."""
    f = fields(art)
    X, Y, Yp, who, s, dc, depth = f['X'], f['Y'], f['Yp'], f['who'], f['s'], f['dc'], f['depth']
    near = depth
    # the lit backs: brightest by the crest and high up, deepening smoothly toward the foot; the shade of the hollow
    # at the foot creeps up a little as the sun sinks
    dl = np.clip(dc, 0, None)
    idx = 6.7 - 2.6 * np.clip(s, 0, 1) ** 0.9 - 0.8 * (1 - np.exp(-dl / 16.0)) + 0.5 * np.exp(-dl / 1.2)
    idx -= 1.1 * sstep((s - (0.84 - 0.14 * g)) / 0.16)
    idx += 0.25 * g - 0.35 * near
    rip = sstep((np.sin(Y * 1.4 + X * 0.18 + 5.0 * f['ripn']) - 0.86) / 0.14) * (0.2 + 0.4 * near)
    idx -= 0.6 * rip * (s > 0.15)
    lit = vramp('co_dunes_sand', idx)
    lit = lit + (vramp('co_alpenglow', 4.2 + 1.6 * (1 - s)) - lit) * (0.10 * g + 0.10 * (1 - near))[..., None]
    # the slip faces: warm amber-umber, darkest just under the crest, lighter and bluer lower down where the sky and
    # the sand round them light them
    ds = np.clip(-dc, 0, None)
    sl = np.clip(s, 0, 1)
    um = vramp('co_dunes_umber', 3.5 + 1.7 * sl + 0.5 * (1 - np.exp(-ds / 8.0)) - 1.4 * np.exp(-ds / 1.4) - 0.2 * near)
    blue = vramp('co_snow', 2.6 + 1.6 * sl)
    slip = um + (blue - um) * (0.10 + 0.18 * sl)[..., None]
    low = np.maximum(sl, np.clip((Y - 40.0) / 18.0, 0, 1))     # light thrown up from the creek's ice and sand
    slip = slip + (vramp('co_dunes_sand', 3.4 + 0.4 * g) - slip) * (0.45 * low ** 1.2)[..., None]
    # the crest's edge, anti-aliased by the sub-pixels
    t = np.clip(dc + 0.5, 0, 1)[..., None]
    col = slip + (lit - slip) * t
    # snow, blue-white in the shade
    snow = vramp('co_snow', 5.8 + 0.9 * sl)
    snow = snow + (arr(warm_snow(0.4)) - snow) * 0.2
    col = col + (snow - col) * f['snow'][..., None]
    # far ridges take the pink haze of the air toward the range
    haze = mix(ramp('co_alpenglow', 5.4 + 0.4 * g), sky_colour(art, 36), 0.35)
    col = col + (arr(haze) - col) * (0.42 * (1 - depth) ** 1.3)[..., None]
    # the creek bed: pale wet sand under a skin of ice, braided threads of clear ice across it, soft sandy ripples
    cm = who == len(RIDGES)
    if cm.any():
        x, y = X[cm], Yp[cm]
        sand = vramp('co_dunes_sand', 4.3 + 0.2 * g + 0.6 * f['cn'][cm])
        sand = sand + (vramp('co_snow', 5.6 + 0.6 * np.clip((y - 57) / 6, 0, 1)) - sand) * 0.36
        rip = sstep((np.sin(x * 0.7 + y * 2.4 + 4.0 * f['cn'][cm]) - 0.8) / 0.2)
        sand = sand + (vramp('co_dunes_sand', 3.4) - sand) * (0.22 * rip)[:, None]
        wet = 1 - sstep((y - creek_top(x)) / 1.0)
        sand = sand + (vramp('co_dunes_umber', 3.6) - sand) * (0.5 * wet)[:, None]
        ice = np.zeros_like(x)
        for r0, amp, fr, ph, w in ICE:
            mid = r0 + amp * np.sin(x * fr + ph) + 0.35 * amp * np.sin(x * fr * 2.7 + 1.3 * ph)
            wd = w * (0.5 + 0.9 * nz(x * 0.09, r0, 1.0, 85))
            ice = np.maximum(ice, sstep((wd - np.abs(y - mid)) / (0.3 * wd + 0.05) + 0.5))
        icy = vramp('co_ice', 5.0 + 1.0 * ice)
        icy = icy + (vramp('co_snow', 7.2) - icy) * 0.5
        col[cm] = sand + (icy - sand) * (0.85 * ice)[:, None]
    has = (who >= 0).astype(float)
    tot = (col * has[..., None]).reshape(N, SS, N, SS, 3).sum(axis=(1, 3))
    cnt = has.reshape(N, SS, N, SS).sum(axis=(1, 3))
    return tot / np.maximum(cnt, 1e-6)[..., None], cnt / SS / SS


_FRONT = {}


def front_cover(art):
    """How much of each pixel the ridges nearer than the elk's ridge, and the creek, cover: the elk walk behind them."""
    if art not in _FRONT:
        who = fields(art)['who']
        _FRONT[art] = (who > ELK_RIDGE).astype(float).reshape(N, SS, N, SS).mean(axis=(1, 3))
    return _FRONT[art]


def elk_row(art, x):
    """The elk's crest's row at column x."""
    y = float(skyline(ELK_RIDGE, x))
    return y if art else float(face_row(y))


# ---- the elk

# Fixed hand-drawn sprites, facing right, never rotated, with no eye pixels: small dark silhouettes far off on the
# crest, a body two rows deep, long legs, the neck raised from the shoulders' hump and the head held forward. The bull
# carries antlers, one beam sweeping back from the head, so they never cross. Poses: 'a' striding, 'b' legs passing,
# 'up' standing with the head raised. Letters: b body and legs, n neck and mane, h head, a antler.
ELK_LEGEND = {'b': ('co_dunes_elk', 1.5), 'n': ('co_dunes_elk', 0.5), 'h': ('co_dunes_elk', 1.0),
              'a': ('co_dunes_elk', 4.4)}
ELK_SPRITES = {
    'cow_a': ["....nh",
              "bbbnn.",
              "bbbb..",
              "b..b..",
              "b...b."],
    'cow_b': ["....nh",
              "bbbnn.",
              "bbbb..",
              ".b.b..",
              ".b.b.."],
    'cow_up': [".....h",
               "....n.",
               "bbbnn.",
               "bbbb..",
               ".b.b..",
               ".b.b.."],
    'bull_a': ["...a...",
               "....aah",
               ".....n.",
               "bbbbnn.",
               "bbbbb..",
               "b...b..",
               "b....b."],
    'bull_b': ["...a...",
               "....aah",
               ".....n.",
               "bbbbnn.",
               "bbbbb..",
               ".b..b..",
               ".b..b.."],
}


def sprite_pixels(name, x0, y0):
    """A sprite's pixels with its top-left at (x0, y0)."""
    out = {}
    for j, row in enumerate(ELK_SPRITES[name]):
        for i, ch in enumerate(row):
            if ch in ELK_LEGEND:
                out[(x0 + i, y0 + j)] = ramp(*ELK_LEGEND[ch])
    return out


# The herd, walking right along the crest: (kind, left edge at frame 0). Frame 0 has four of them strung along the
# crest's left end, the last just come out from behind the near left dune, and the fifth out of sight behind the near
# right one; the gaps between them are uneven. They walk LOOP columns a loop, going behind the near right dune and
# coming out again from behind the near left one, so every pose runs into the next and the last into the first. The
# fourth, a cow, is the one that stops and lifts its head.
HERD = [('cow', 45), ('bull', 35), ('cow', 21), ('cow', 10), ('cow', 54)]
LOOP = 58
X_HIDE = 2                    # the left edge at which an elk is wholly behind the near left dune
PAUSER = 3
PAUSE = (11, 13)              # the pausing cow stands with its head raised over these poses, then catches up
HEAD_UP = (11, 13)


def base_steps():
    """The columns the herd walks at each pose: 1 or 2, evenly mixed, LOOP in all."""
    return [round((k + 1) * LOOP / BEATS) - round(k * LOOP / BEATS) for k in range(BEATS)]


def elk_steps(i):
    """Elk i's steps at each pose. The pausing cow stands still through PAUSE, then takes one longer stride on
    some later poses until it has made up the distance."""
    st = base_steps()
    if i != PAUSER:
        return st
    lag = sum(st[p] for p in range(PAUSE[0], PAUSE[1] + 1))
    for p in range(PAUSE[0], PAUSE[1] + 1):
        st[p] = 0
    short = sorted(range(PAUSE[1] + 2, BEATS), key=lambda p: (st[p], p))[:lag]
    short.sort()
    pick = [short[round(j * (len(short) - 1) / max(1, lag - 1))] for j in range(lag)]
    assert len(set(pick)) == lag, (lag, short)
    for p in pick:
        st[p] += 1
    return st


def elk_state(i, p):
    """(sprite, left edge) of elk i at pose p."""
    kind, x0 = HERD[i]
    st = elk_steps(i)
    x = x0 + sum(st[:p])
    walked = sum(1 for q in range(p) if st[q] > 0)
    if i == PAUSER and PAUSE[0] <= p <= PAUSE[1]:
        name = kind + ('_up' if HEAD_UP[0] <= p <= HEAD_UP[1] else '_b')
    else:
        name = kind + ('_a' if (walked + i) % 2 == 0 else '_b')
    x = (x - X_HIDE) % LOOP + X_HIDE
    return name, x


def herd(im, art, p):
    """The herd at pose p: each elk stands with its feet on the crest under its middle, behind the nearer dunes."""
    front = front_cover(art)
    for i in range(len(HERD)):
        name, x = elk_state(i, p)
        rows = ELK_SPRITES[name]
        w, h = len(rows[0]), len(rows)
        foot = int(math.floor(elk_row(art, x + w / 2.0) + 0.3))
        shown = [((px, py), c, 1.0 - front[py, px]) for (px, py), c in sprite_pixels(name, x, foot - h + 1).items()
                 if 0 <= px < N and 0 <= py < N and front[py, px] < 0.98]
        # an elk shows only while at least half of it clears the nearer dunes: a lone dark pixel on a skyline reads
        # as a dot, and a stub of an elk as a smudge
        if sum(1 for _, _, a in shown if a > 0.5) < 0.5 * len(sprite_pixels(name, x, 0)):
            continue
        for (px, py), c, a in shown:
            put(im, px, py, c, a)


def plume_source(art):
    """Where the plume leaves the crest: art, the great dune's peak; face, the far right dune's peak, so that it
    streams out into the right side column below the clock."""
    k = 0 if art else 1
    x, y = RIDGES[k][3][0]
    return x + 0.5, (y if art else float(face_row(y))) + 0.5


# ---- the sand plume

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
