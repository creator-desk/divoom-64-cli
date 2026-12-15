"""telluride-gondola: Box Canyon Town, a design of the Colorado series.

The picture. Dusk in a snowy box canyon high in the Colorado Rockies. Huge walls rise on three sides: on the left a
forested mountainside climbing to a rocky summit at the panel's edge, on the right a tall cliff, and across the head
of the canyon a lower, hazier wall. Their tops still hold the last pink alpenglow; below it the rock is deep plum and
blue in shade, with short thick snow on a few ledges, and snowy spruce forest covers the lower slopes. At the head of
the canyon a tall frozen waterfall hangs down the cliff: one long thin column of pale ice, uneven in width, swelling
into a broad blue ice cone at its foot. On the flat canyon floor stands a little Victorian mining town of our own:
rows of false-front shops and gabled houses in muted reds, blues, ochres and greens, their roofs heavy with snow,
their windows glowing warm gold, two street lamps on the snowy street in front. From the town's left end a gondola
line climbs diagonally up the wooded mountainside along a cleared snowy swath: one thin cable resting on the tops of
two slim towers, and small cabins of our own, warm red and deep teal with one lit window each, no lettering.
No signs, no names, no lettering, no people.

Something alive. A red cabin glides up the cable out of the bottom station while a teal one comes down from the top
edge; they pass at mid-line, and each reaches its end of the line as the next sets out. As dusk deepens the town's
windows come on one by one, each turning on once and staying on. Chimney smoke curls up from three roofs. Light snow
falls. The alpenglow on the walls' tops fades from pink to violet.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat: sixteen states, each held for two
frames and left through a 50/50 blend of it and the next, so everything moves once a beat in clean steps
and no pixel turns on, off and on again within a beat. Frame 0: early dusk, a few windows lit, the red cabin just
out of the station and the teal one just in from the top edge. The cabins step 2 px along the cable each beat and pass
at mid-line (states 5-6); the windows light in turn (states 1-10) through dark rose to amber; the alpenglow fades to
violet (states 3-11); smoke curls up the whole loop; flakes fall 2 px a beat, each fading in and out once a loop.
Then the later windows dim back slowly and the walls' pink returns (states 12-15), and each cabin is replaced by the
next one at its starting point: they are spaced exactly one loop's travel apart, so the loop closes.

How it is drawn. The walls are one skyline of three crests (left, head, right), painted as crag faces: irregular
tall cells tilted along the bedding, in four tones, with snow only on the tops of some cells, so it lies on short
thick ledges. Each wall pixel has a pink and a violet colour; a state mixes them. The forest is snow under narrow
spruce spires (the opener's spire), thinner and hazier up the slopes, cleared along the gondola's swath and round the
falls. The cable is a clean 45-degree line, the towers stand under it with nothing above it, and the cabins hang below
it by an angled hanger, so neither makes a cross. Houses face us with one door and unequal windows; no front has two
lit windows over a door.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. On the face
the side walls rise high only in the side columns and the head wall stands lower, its top at rows 29-32, so the falls
are shorter; every change eases to nothing at x 10-54 above row 28, and the snow falls there only below row 28.

Ramps: the Colorado series' co_ ramps, copied from the opener (maroon_bells_snow.py), and this picture's co_town_
ramps: windows, lamplight, the houses' paints, the cabins, steel, smoke, and the late violet light.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'telluride-gondola'
FRAMES, SPEED = 48, 200
META = {"title": "Box Canyon Town", "category": "nature",
        "description": "A gondola climbs out of a little snowy mining town in a box canyon at dusk, windows "
                       "lighting one by one under a frozen waterfall and pink canyon walls. #colorado #winter "
                       "#pixelart"}
# the series' pair: a warm white clock and an alpenglow-pink date
TEXT = ('#FFFAF0', '#FFC4D6')

# ---- the Colorado series' light (copied from the opener, maroon_bells_snow.py)

pk.register_ramps({
    'co_sky': pk.make_ramp(['#061A5A', '#0C2A80', '#1640A4', '#2458C0', '#4078D2', '#74A2E2', '#B4D2F2',
                            '#E2F0FC']),
    'co_alpenglow': pk.make_ramp(['#4A1838', '#8C2E58', '#CC5274', '#F08294', '#FFAAA8', '#FFCCB8', '#FFE6CC',
                                  '#FFF6E4']),
    'co_snow': pk.make_ramp(['#0E1E5E', '#1C3486', '#2E50AA', '#4C72C6', '#7C9ADC', '#AEC4EC', '#D8E4F6',
                             '#F6FAFF']),
    'co_rock': pk.make_ramp(['#1A0A1C', '#341024', '#561A2E', '#7A2834', '#A0383A', '#C4543E', '#E07A50',
                             '#F4A672']),
    'co_spruce': pk.make_ramp(['#030D14', '#071A20', '#0C2828', '#143830', '#1E4A3A', '#2E6046', '#467A56']),
    'co_ice': pk.make_ramp(['#0A2A64', '#14488C', '#2270AE', '#3E9CC8', '#7ECAE0', '#C4ECF2', '#EEFCFC']),
})

# ---- this picture's materials

pk.register_ramps({
    # a window from unlit (the evening's dark blue glass) through dark rose to amber and a pale gold core
    'co_town_window': pk.make_ramp(['#1A1C3C', '#2A2248', '#562A52', '#8E3A58', '#C85E5A', '#EE965A', '#FFC470',
                                    '#FFE4A4', '#FFF6DA']),
    # the houses' paints in the dusk shade: barn red, slate blue, ochre, sage green
    'co_town_red': pk.make_ramp(['#1E0C1A', '#3A1426', '#5C1E30', '#7E2C38', '#A04044', '#BE5A50']),
    'co_town_blue': pk.make_ramp(['#0E1432', '#1A244A', '#2A3A62', '#3C507C', '#526896', '#7086B0']),
    'co_town_ochre': pk.make_ramp(['#1E1418', '#3A2822', '#5C422E', '#7C5C3A', '#9C7848', '#BC965E']),
    'co_town_green': pk.make_ramp(['#0C1A1E', '#16282C', '#22403C', '#30564E', '#426C60', '#5A8676']),
    # the station's dark timber
    'co_town_timber': pk.make_ramp(['#120C16', '#22161E', '#36222A', '#4C3236', '#644444']),
    # the cabins: a warm red and a deep teal
    'co_town_cabin_red': pk.make_ramp(['#3A0E1A', '#6C1A26', '#A42C34', '#D24A44', '#F07A62']),
    'co_town_cabin_teal': pk.make_ramp(['#062228', '#0C3C44', '#14606A', '#228A90', '#48B4B4']),
    # cable and towers: a dark steel catching a little of the sky
    'co_town_steel': pk.make_ramp(['#10142A', '#1C2240', '#2C3458', '#424C72', '#5E6A8E']),
    # chimney smoke in the dusk: lilac grey
    'co_town_smoke': pk.make_ramp(['#3A3652', '#5C5674', '#827C98', '#A8A2BC', '#CCC6DA', '#ECE6F4']),
    # the late light once the pink has gone: deep violet to pale lilac
    'co_town_violet': pk.make_ramp(['#24183C', '#3A2458', '#563474', '#74488E', '#9462A8', '#B484C2', '#D2A8DA',
                                    '#ECD0EE']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def vnoise(x, y, scale=4.0, seed=0):
    return pk.vnoise(x, y, scale, seed)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


STATES = 16          # whole states a loop: frames 3b and 3b+1 hold state b, frame 3b+2 blends it into b+1


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


CALM = np.array([[calm_zone(x, y) for x in range(N)] for y in range(N)])


def interp(points, x):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return points[0][1] if x < points[0][0] else points[-1][1]


# ---- the story, by state (16 a loop)

def violet(b):
    """How far the alpenglow has faded to violet at state b, 0..1: pink to state 3, fading to 11, back by 15."""
    if b <= 3:
        return 0.0
    if b <= 11:
        return smoothstep((b - 3) / 8.0)
    return 1 - smoothstep((b - 11) / 4.0)


# ---- the canyon's geometry, by version (True: the art version, False: the face)

GEOM = {
    True: dict(
        left=[(-1, 1.0), (2, 2.2), (5, 4.6), (7, 4.0), (10, 6.6), (13, 8.4), (15, 8.0), (18, 10.4), (21, 12.2),
              (24, 13.4), (27, 15.0)],
        head=[(19, 13.6), (22, 12.4), (25, 11.6), (27.5, 12.6), (30, 11.4), (33, 12.2), (35.5, 14.0), (37.5, 14.2),
              (39.5, 12.4), (42, 11.4), (44.5, 12.0), (48, 11.0)],
        right=[(42, 13.0), (44.5, 11.8), (47, 10.6), (49.5, 8.6), (52, 7.4), (54, 7.8), (56.5, 5.4), (59, 3.8),
               (61, 4.2), (65, 2.0)],
        ftop_left=[(-1, 9.0), (6, 13.0), (12, 18.0), (18, 24.0), (24, 31.0), (30, 37.0)],
        ftop_right=[(40, 38.0), (45, 37.0), (49, 33.0), (53, 28.5), (58, 24.0), (65, 18.0)],
        ftop_head=37.0, corner=(22.5, 45.0), lip=(36.6, 17.0)),
    False: dict(
        left=[(-1, 2.0), (2, 4.6), (4.5, 8.4), (6.5, 13.0), (8, 17.6), (9.5, 23.0), (11, 28.6), (14, 29.4),
              (18, 30.6), (23, 31.4), (27, 32.6)],
        head=[(20, 31.0), (23, 30.2), (26, 29.4), (28, 30.0), (31, 29.0), (33.5, 29.4), (35.5, 30.2), (37.5, 30.4),
              (39.5, 29.4), (42, 28.8), (44.5, 29.4), (48, 29.0)],
        right=[(40, 32.0), (44, 31.0), (48, 30.0), (51, 29.4), (53, 28.6), (54.5, 23.0), (56, 17.6), (57.5, 13.0),
               (59.5, 8.6), (62, 4.6), (65, 2.0)],
        ftop_left=[(-1, 13.5), (4, 18.0), (8, 23.0), (11, 29.0), (16, 32.5), (24, 36.5), (30, 39.0)],
        ftop_right=[(40, 38.0), (45, 37.0), (49, 34.6), (53, 31.0), (56, 25.0), (60, 19.0), (65, 14.0)],
        ftop_head=38.0, corner=(22.5, 45.0), lip=(36.6, 31.0)),
}
FLOOR = 42.0                       # the canyon floor's far edge, at the head wall's foot
FALL_FOOT = 42.5


def crest_of(art, wall, x):
    return interp(GEOM[art][wall], x)


def skyline(art, x):
    """The canyon's skyline at column x: the lowest-standing (nearest) crest wherever crests overlap."""
    g = GEOM[art]
    tops = []
    if x <= g['left'][-1][0]:
        tops.append(crest_of(art, 'left', x))
    if g['head'][0][0] <= x <= g['head'][-1][0]:
        tops.append(crest_of(art, 'head', x))
    if x >= g['right'][0][0]:
        tops.append(crest_of(art, 'right', x))
    top = min(tops)
    return top + 0.7 * (vnoise(x, 0, 1.4, 12) - 0.5)


def wall_of(art, x, y):
    """Which wall a point below the skyline belongs to: the side walls stand in front of the head wall, their far
    ends meeting it along ragged, nearly upright corners."""
    lc, rc = GEOM[art]['corner']
    jl = 1.2 * (vnoise(y, 0, 3.0, 41) - 0.5)
    if x < lc + 0.10 * (y - 20) + jl and x <= GEOM[art]['left'][-1][0]:
        return 'left'
    if x > rc - 0.08 * (y - 20) + jl and x >= GEOM[art]['right'][0][0]:
        return 'right'
    return 'head'


def foot_left(x):
    """Where the left mountainside meets the canyon floor."""
    return interp([(-1, 64.0), (8, 61.0), (16, 56.0), (22, 51.5), (27, 47.0), (31, 43.0)], x)


def foot_right(x):
    return interp([(44, 42.0), (50, 44.0), (56, 47.0), (60, 49.5), (65, 52.0)], x)


def forest_top(art, wall, x):
    g = GEOM[art]
    if wall == 'left':
        return interp(g['ftop_left'], x) + 1.6 * (vnoise(x, 0, 3.0, 51) - 0.5)
    if wall == 'right':
        return interp(g['ftop_right'], x) + 1.6 * (vnoise(x, 0, 3.0, 52) - 0.5)
    return g['ftop_head'] + 1.8 * (vnoise(x, 0, 2.6, 53) - 0.5)


# ---- the gondola line: one cable at 45 degrees, row = x + CABLE_K, from the bottom station up off the left edge

CABLE_K = 18
SWATH = (16.5, 26.5)               # the cleared swath under the line: rows x + 14.5 .. x + 27.5
TOWERS = (8, 19)                   # the towers' columns
STATION = (28, 35, 42, 52)         # the bottom station: x0, x1, roof top, base


def in_swath(x, y):
    d = y + 0.5 - (x + 0.5)
    return SWATH[0] <= d <= SWATH[1]


# ---- crag faces

def _cells(seed, x0, x1, y0, y1):
    rnd = random.Random(seed)
    out = []
    y = y0
    while y < y1:
        x = x0 + rnd.uniform(-2, 2)
        while x < x1:
            out.append((x, y + rnd.uniform(-2.5, 2.5), rnd.choice((0.0, 0.33, 0.66, 1.0)), rnd.random() < 0.55,
                        rnd.random() < 0.8))
            x += rnd.uniform(4.0, 7.5)
        y += rnd.uniform(5.0, 8.5)
    return out


CELLS = {w: _cells(s, -6, 70, -4, 50) for w, s in (('left', 601), ('head', 602), ('right', 603))}
TILT = {'left': -0.22, 'head': 0.12, 'right': 0.24}       # the bedding's tilt on each wall


def cell_at(wall, x, y):
    """The crag face at a point: tall cells tilted along the wall's bedding, chosen by a weighted distance."""
    yy = y + TILT[wall] * x
    best, bi = 1e9, 0
    for i, (cx, cy, *_rest) in enumerate(CELLS[wall]):
        d = (x - cx) ** 2 + ((yy - cy - TILT[wall] * cx) * 0.55) ** 2
        if d < best:
            best, bi = d, i
    return bi


def rock_colours(art, wall, x, y):
    """A wall pixel's colour in the pink light and in the violet light, and how much alpenglow it holds."""
    c = cell_at(wall, x + 0.5, y + 0.5)
    tone, ledgy, thick = CELLS[wall][c][2], CELLS[wall][c][3], CELLS[wall][c][4]
    tone = min(1.0, max(0.0, tone + 0.25 * (vnoise(x, y, 2.5, 61) - 0.5)))
    snow = 0.0
    if ledgy and abs(x + 0.5 - fall_x(art, y)) > 3.5:
        # snow lies only on the near-level tops of the cells: a sloping boundary would give a thin diagonal line
        level = all(cell_at(wall, x + 0.5 + dx, y - 0.5) != c for dx in (-1.5, 0, 1.5))
        if level and cell_at(wall, x + 0.5, y - 0.5) != c:
            snow = 1.0
        elif thick and cell_at(wall, x + 0.5, y - 1.5) != c and all(
                cell_at(wall, x + 0.5 + dx, y - 1.5) != c for dx in (-1.5, 1.5)):
            snow = 0.85
    top = skyline(art, x + 0.5)
    d = y + 0.5 - top
    band = (5.5 if wall != 'head' else 3.8) + 3.0 * (vnoise(x, 0, 4.0, 62) - 0.5)
    glow = 1 - smoothstep((d - band) / 3.0)
    rock_shade = mix(ramp('co_rock', 2.2 + 1.7 * tone), ramp('co_snow', 3.0), 0.45)
    rock_pink = mix(ramp('co_rock', 3.8 + 1.5 * tone), ramp('co_alpenglow', 3.4), 0.45)
    rock_violet = mix(ramp('co_rock', 2.6 + 0.8 * tone), ramp('co_town_violet', 3.4), 0.55)
    snow_shade = ramp('co_snow', 4.6 + 0.9 * tone)
    snow_pink = ramp('co_alpenglow', 6.0 + 0.9 * tone)
    snow_violet = ramp('co_town_violet', 5.8 + 0.9 * tone)
    pink = mix(mix(rock_shade, rock_pink, glow), mix(snow_shade, snow_pink, glow), snow)
    vio = mix(mix(rock_shade, rock_violet, glow), mix(snow_shade, snow_violet, glow), snow)
    if wall == 'head':                                     # farther: hazed toward the low sky
        haze = sky_colour(art, 34)
        pink, vio = mix(pink, haze, 0.16), mix(vio, haze, 0.16)
    return pink, vio


# ---- sky

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead at dusk, saturated cobalt behind the text, a clearer blue low
    behind the head wall."""
    return [(0, ramp('co_sky', 1.4)), (10, ramp('co_sky', 2.0)), (20, ramp('co_sky', 2.6)),
            (26, ramp('co_sky', 3.0)), (32, ramp('co_sky', 3.8)), (40, ramp('co_sky', 4.6)), (63, ramp('co_sky', 4.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# ---- the forest: snow under narrow spruce spires

def spire(im, cx, foot, height, width, seed, lit=0.5, snow=0.5, haze=0.0, art=True, clip=None):
    """A far Engelmann spruce: a narrow spire widening from its 1 px tip down, its boughs uneven, a little snow on
    the side toward the sky's light (from the opener)."""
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
            if a <= 0.05 or (clip is not None and not clip(x, y)):
                continue
            s = 1.7 + 1.3 * lit * (x + 0.5 < cx) + 0.6 * (noise(x, y, seed) - 0.5) - 0.4 * t
            c = ramp('co_spruce', s)
            if noise(x, y, seed + 3) > 1 - snow and y % 2 == seed % 2:
                c = mix(c, ramp('co_snow', 5.2), 0.55)
            c = mix(c, sky_colour(art, 40), haze)
            put(im, x, y, c, a)


def forest_floor(art, wall, x, y):
    """The snow under the trees on a slope, in the dusk's blue shade."""
    return ramp('co_snow', 4.2 + 0.9 * vnoise(x, y, 3.0, 70 + len(wall)) + (0.5 if wall == 'head' else 0.0))


def fall_x(art, y):
    """The frozen fall's middle at row y: a long column from the lip, wavering a little."""
    lx, ly = GEOM[art]['lip']
    t = (y - ly) / (FALL_FOOT - ly)
    return lx + 0.55 * math.sin(t * 5.2 + 0.6) - 0.5 * t


def fall_half(art, y):
    """The fall's half-width at row y: uneven, narrow at the lip, a small swelling, a broad cone at its foot."""
    lx, ly = GEOM[art]['lip']
    t = (y - ly) / (FALL_FOOT - ly)
    if t < 0:
        return 0.0
    w = 0.5 + 0.3 * smoothstep(t / 0.15) + 0.7 * (vnoise(y, 0, 1.3, 81) - 0.35)
    w += 0.5 * math.exp(-((t - 0.5) / 0.1) ** 2) + 0.3 * math.exp(-((t - 0.2) / 0.06) ** 2)   # ice built up
    cone = 5.0 if art else 3.0
    w += (2.2 if art else 1.1) * smoothstep((y - (FALL_FOOT - cone)) / cone) ** 1.5   # the cone at the foot
    return w


def trees(im, art):
    """Spruce on the three walls' lower slopes: small and hazy high up, larger low down, none in the swath, the falls'
    gap or the town."""
    rnd = random.Random(800 + art)
    out = []
    y = 12.0
    while y < 64:
        x = rnd.uniform(-1, 1.5)
        while x < 65:
            wall = wall_of(art, x, y)
            ft = forest_top(art, wall, x)
            floor = foot_left(x) if wall == 'left' else (foot_right(x) if wall == 'right' else FLOOR + 0.5)
            fringe = wall == 'left' and y - x < SWATH[1] + 12          # dense along the swath's edges
            ok = ft + 1.0 < y <= floor + 0.5 and vnoise(x, y, 7.0, 801) > (0.15 if fringe else 0.36)
            if wall == 'left' and SWATH[0] - 1.5 <= y - x <= SWATH[1] + 4.5:
                ok = False
            if wall == 'head' and abs(x - fall_x(art, y)) < fall_half(art, y) + 2.2:
                ok = False
            near = min(1.0, max(0.0, (y - 20) / 40))
            if ok:
                h = (2.6 + 3.2 * near) * rnd.uniform(0.75, 1.2)
                if wall == 'head':
                    h *= 0.8
                out.append((x, y, h, rnd.randint(0, 999), near, wall))
            x += rnd.uniform(1.6, 2.5) if fringe else rnd.uniform(2.2, 3.3)
        y += rnd.uniform(1.5, 2.1)
    for x, y, h, sd, near, wall in sorted(out, key=lambda t: t[1]):
        top = y - h

        def clip(px, py, wall=wall):
            if wall == 'left' and SWATH[0] <= py - px <= SWATH[1]:
                return False
            return py + 0.5 >= skyline(art, px + 0.5) + 1
        if not art and 10 <= x <= 54 and top < 28.5:
            continue
        haze = 0.25 * (1 - near) + (0.12 if wall == 'head' else 0.0)
        spire(im, x, y, h, 0.7 + 0.2 * h, sd, lit=0.5, snow=0.12, haze=haze, art=art, clip=clip)


def canyon(art):
    """The sky, the three walls, their forest and the frozen fall, in the pink light and in the violet light."""
    pink, vio = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    for y in range(N):
        pink[y, :] = vio[y, :] = arr(sky_colour(art, y))
    for y in range(N):
        for x in range(N):
            top = skyline(art, x + 0.5)
            if y + 1 <= top:
                continue
            cov = min(1.0, y + 1 - top)
            wall = wall_of(art, x + 0.5, y + 0.5)
            ft = forest_top(art, wall, x + 0.5)
            if y + 0.5 >= ft:
                c = forest_floor(art, wall, x, y)
                if wall == 'left' and in_swath(x, y):
                    c = mix(ramp('co_snow', 6.0 + 0.5 * vnoise(x, y, 4.0, 91)), ramp('co_town_violet', 6.2), 0.25)
                cp = cv = c
            else:
                cp, cv = rock_colours(art, wall, x, y)
            put(pink, x, y, cp, cov)
            put(vio, x, y, cv, cov)
    for im in (pink, vio):
        trees(im, art)
        frozen_fall(im, art)
    return pink, vio


def frozen_fall(im, art):
    """The frozen waterfall: one long column of pale ice from an irregular lip, lit on its left, blue on its right,
    darkening the rock a little round it, and a broad blue cone at its foot."""
    lx, ly = GEOM[art]['lip']
    for y in range(int(ly), int(FALL_FOOT) + 1):
        cx, w = fall_x(art, y + 0.5), fall_half(art, y + 0.5)
        if w <= 0:
            continue
        for x in range(int(cx - w - 2), int(cx + w + 3)):
            u = (x + 0.5 - cx) / w
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if y < ly + 1:
                a *= 0.7
            rim = max(0.0, min(1.0, w + 1.6 - abs(x + 0.5 - cx))) * (1 - a)
            if rim > 0:                                     # the wet dark rock just beside the ice
                put(im, x, y, ramp('co_rock', 1.2), 0.35 * rim)
            if a <= 0:
                continue
            t = (y - ly) / (FALL_FOOT - ly)
            step = 8.6 - 3.4 * max(0.0, u) + 0.8 * min(0.0, u) - 1.2 * t ** 2 + 0.8 * (vnoise(x, y, 1.8, 83) - 0.5)
            c = ramp('co_ice', step)
            if t < 0.25:                                    # the lip catches a little of the pink
                c = mix(c, ramp('co_alpenglow', 6.5), 0.25 * (1 - t / 0.25))
            put(im, x, y, c, a)


# ---- the canyon floor and the street

def floor_colour(x, y):
    """Snow on the canyon floor in the dusk: blue-lilac far off, paler toward us."""
    u = min(1.0, max(0.0, (y - FLOOR) / (63 - FLOOR)))
    c = ramp('co_snow', 5.0 + 1.6 * u + 0.4 * (vnoise(x, y, 5.0, 95) - 0.5))
    return mix(c, ramp('co_town_violet', 5.4 + u), 0.22)


def floor(im):
    for y in range(int(FLOOR), N):
        for x in range(N):
            f = max(foot_left(x + 0.5), foot_right(x + 0.5), FLOOR)
            if y + 1 <= f:
                continue
            put(im, x, y, floor_colour(x, y), min(1.0, y + 1 - f))


# ---- the town

# each house: (x0, x1, base row, wall height, kind, paint, roof rows, windows [(x, y, w, h)], door (x, w, h) or None,
# chimney column or None). Windows and doors are offsets from the wall's left and top. kinds: 'side' (a side gable:
# a broad snowy roof slab), 'front' (a small centred front gable), 'false' (a false front with a snowy cornice).
HOUSES = [
    # the back row, small and hazed, against the head wall's foot, right of the fall's ice cone
    (41, 45, 43, 3, 'false', 'co_town_ochre', 0, [(1, 1, 1, 1)], (3, 1, 2), None),
    (47, 51, 43, 3, 'side', 'co_town_green', 2, [(1, 1, 1, 1)], (3, 1, 2), 49),
    (53, 57, 44, 3, 'front', 'co_town_red', 2, [(3, 1, 1, 1)], (1, 1, 2), None),
    (59, 63, 43, 3, 'side', 'co_town_blue', 2, [(2, 1, 1, 1)], None, None),
    # the middle row
    (37, 42, 49, 5, 'false', 'co_town_red', 0, [(4, 1, 1, 2), (1, 3, 2, 2)], (4, 1, 2), None),
    (44, 49, 49, 4, 'side', 'co_town_blue', 2, [(1, 1, 1, 2)], (4, 1, 2), 46),
    (51, 56, 49, 4, 'front', 'co_town_ochre', 3, [(4, 1, 1, 2)], (1, 1, 2), None),
    (58, 63, 49, 4, 'side', 'co_town_green', 2, [(2, 1, 1, 2)], (4, 1, 2), None),
    # the front row, our side of the town's street; the first stands below the station
    (28, 35, 57, 5, 'side', 'co_town_red', 3, [(1, 1, 2, 2)], (6, 1, 3), None),
    (38, 44, 57, 5, 'side', 'co_town_green', 3, [(4, 1, 2, 2)], (1, 1, 3), None),
    (46, 51, 57, 7, 'false', 'co_town_blue', 0, [(3, 1, 1, 2), (1, 4, 3, 2)], (4, 1, 3), None),
    (53, 58, 57, 5, 'front', 'co_town_red', 3, [(1, 1, 1, 2)], (4, 1, 3), 56),
    (60, 66, 57, 5, 'side', 'co_town_ochre', 3, [(1, 1, 2, 2)], None, None),
]
# which windows are lit at frame 0, and the order the rest light in: (house, window) pairs
LIT_AT_START = {(4, 1), (10, 1), (8, 0), (6, 0), (1, 0)}
LIGHTING = [(9, 0), (0, 0), (11, 0), (5, 0), (3, 0), (12, 0), (7, 0), (2, 0), (4, 0), (10, 0)]
FIRST_LIGHT, LAST_LIGHT = 1, 10    # the states the first and the last of LIGHTING turn on in


def window_level(key, b):
    """How lit a window is at state b, 0..1: those lit at the start always; the rest come on in turn (each through a
    half step) from FIRST_LIGHT to LAST_LIGHT, and dim back together over states 12-15."""
    if key in LIT_AT_START:
        return 1.0
    i = LIGHTING.index(key)
    on = FIRST_LIGHT + round(i * (LAST_LIGHT - FIRST_LIGHT) / (len(LIGHTING) - 1))
    if b < on:
        return 0.0
    if b <= 11:
        return 1.0 if b > on else 0.55
    return max(0.0, 1.0 - (b - 11) / 4.0)


def window_colour(level, house_row):
    """A window's colour at a level 0..1, through dark rose to amber; the back row's a little dimmer."""
    top = 8.2 if house_row < 2 else 7.6
    return ramp('co_town_window', 1.0 + (top - 1.0) * level)


def house_row(i):
    return 0 if i < 4 else (1 if i < 8 else 2)


def roof_snow(x, y, x0, x1, depth):
    """Snow on a roof: pale lilac on top, a cool blue toward the eaves' underside."""
    t = depth
    c = mix(ramp('co_snow', 8.8 - 2.4 * t), ramp('co_alpenglow', 7.0), 0.18 * (1 - t))
    return c


def house_pixels(i):
    """One house's pixels {(x, y): colour}, without its windows, and its windows' pixels by window index."""
    x0, x1, base, wh, kind, paint, rh, wins, door, chim = HOUSES[i]
    row = house_row(i)
    haze = (0.28, 0.12, 0.0)[row]
    px = {}
    wall_top = base - wh + 1
    for y in range(wall_top, base + 1):
        for x in range(x0, x1 + 1):
            edge = x == x1
            c = ramp(paint, 4.4 - 0.8 * edge + 0.4 * (row == 2) - 0.4 * (y - wall_top) / max(1, wh))
            px[(x, y)] = c
    if door is not None:
        dx, dw, dh = door
        for y in range(base - dh + 1, base + 1):
            for x in range(x0 + dx, x0 + dx + dw):
                px[(x, y)] = ramp(paint, 0.6)
    if kind == 'side':                     # a broad roof slab heavy with snow, overhanging a pixel each side
        for j in range(rh):
            y = wall_top - rh + j
            inset = 1 if j == 0 else 0
            for x in range(x0 - 1 + inset, x1 + 2 - inset):
                px[(x, y)] = roof_snow(x, y, x0, x1, j / max(1, rh))
        for x in range(x0, x1 + 1):        # a blue shadow under the eaves
            px[(x, wall_top)] = mix(px[(x, wall_top)], ramp('co_snow', 2.0), 0.45)
    elif kind == 'front':                  # a small centred gable: a snowy cap over the wall
        mid = (x0 + x1) / 2
        for j in range(rh):
            y = wall_top - rh + j
            half = 0.8 + (j + 1) * ((x1 - x0) / 2 + 1) / rh
            for x in range(x0 - 1, x1 + 2):
                if abs(x + 0.5 - (mid + 0.5)) <= half:
                    px[(x, y)] = roof_snow(x, y, x0, x1, j / max(1, rh))
        for x in range(x0, x1 + 1):
            px[(x, wall_top)] = mix(px[(x, wall_top)], ramp('co_snow', 2.0), 0.45)
    else:                                  # a false front: a flat cornice, a dark moulding under its snow
        for x in range(x0 - 1, x1 + 2):
            px[(x, wall_top - 1)] = roof_snow(x, wall_top - 1, x0, x1, 0.2)
        for x in range(x0, x1 + 1):
            px[(x, wall_top)] = ramp(paint, 1.2)
    if chim is not None:
        top = wall_top - rh - 2 if kind != 'false' else wall_top - 3
        for y in (top, top + 1):
            px[(chim, y)] = ramp('co_town_timber', 1.4 + (y - top) * 0.4)
        px[(chim, top - 1)] = roof_snow(chim, top - 1, 0, 0, 0.0)
    wpx = []
    for (wx, wy, ww, wh2) in wins:
        cells = [(x0 + wx + i, wall_top + wy + j) for j in range(wh2) for i in range(ww)]
        wpx.append(cells)
    if haze:
        hz = sky_colour(True, 40)
        px = {q: mix(c, hz, haze) for q, c in px.items()}
    return px, wpx, row


def chimney_top(i):
    x0, x1, base, wh, kind, paint, rh, wins, door, chim = HOUSES[i]
    wall_top = base - wh + 1
    top = wall_top - rh - 2 if kind != 'false' else wall_top - 3
    return chim, top - 1


def station_pixels():
    """The bottom station: a broad, low-pitched snowy roof over timber walls and one long lit band of glass, behind
    the front row's first house; the cable runs into its upper left."""
    x0, x1, top, base = STATION
    px = {}
    for j in range(3):
        y = top + j
        inset = 1 if j == 0 else 0
        for x in range(x0 - 1 + inset, x1 + 2 - inset):
            px[(x, y)] = roof_snow(x, y, x0, x1, j / 3)
    for y in range(top + 3, base + 1):
        for x in range(x0, x1 + 1):
            px[(x, y)] = ramp('co_town_timber', 3.4 - 0.8 * (x == x0) - 0.6 * (y - top) / (base - top))
    for x in range(x0, x1 + 1):
        px[(x, top + 3)] = ramp('co_town_timber', 0.8)
    for x in range(x0 + 1, x0 + 6):                     # the band of glass, the cabins' hall behind it
        for y in (top + 6, top + 7):
            px[(x, y)] = ramp('co_town_window', 6.6 + 0.6 * (y == top + 6))
    return px


LAMPS = [(26, 57), (57, 60)]       # street lamps: (column, row of the lantern's top)


def lamp_pixels():
    px = {}
    for lx, ly in LAMPS:
        for y in range(ly + 2, ly + 7):
            px[(lx, y)] = ramp('co_town_steel', 0.6)
        px[(lx, ly)] = ramp('co_town_window', 8.6)
        px[(lx, ly + 1)] = ramp('co_town_window', 7.0)
    return px


def lamp_light(im):
    """The lamps' soft round glow, and their warm pools on the snow."""
    for lx, ly in LAMPS:
        for y in range(N):
            for x in range(N):
                d = math.hypot(x - lx, (y - ly - 0.5) * 1.1)
                a = 0.32 * math.exp(-(d / 2.2) ** 2)
                pool = math.hypot((x - lx) / 2.6, (y - (ly + 6.5)) / 1.1)
                a = max(a, 0.38 * math.exp(-pool ** 2))
                if a > 0.03:
                    put(im, x, y, ramp('co_town_window', 6.4), a)


def town_layer():
    """The town's pixels in front of the canyon: houses, station, lamps; and the windows' cells."""
    px, windows = {}, {}
    for i in range(len(HOUSES)):
        hp, wpx, row = house_pixels(i)
        if i == 8:                                     # the station stands behind the front row
            px.update(station_pixels())
        px.update(hp)
        for j, cells in enumerate(wpx):
            windows[(i, j)] = (cells, row)
    px.update(lamp_pixels())
    return px, windows


# ---- the gondola

CABIN = ['.dd.', 'bggb', 'bbbb', '.bb.']    # roof, one band of glass, body, a rounded floor


def cable_and_towers(im):
    """The cable at 45 degrees from the station up off the left edge, a pale steel line, and two slim towers under
    it, their tops just touching it and nothing above it."""
    for x in range(-2, STATION[0] + 1):
        put(im, x, x + CABLE_K, ramp('co_town_steel', 2.6), 1.0)
    for t in TOWERS:
        for y in range(t + CABLE_K + 1, t + CABLE_K + 8):
            put(im, t, y, ramp('co_town_steel', 1.0 + 0.4 * (y > t + CABLE_K + 1)), 1.0)
        put(im, t + 1, t + CABLE_K + 7, ramp('co_town_steel', 1.2), 0.6)        # a footing in the snow
        put(im, t - 1, t + CABLE_K + 7, ramp('co_town_steel', 1.2), 0.6)


def cabin_pixels(cx, paint, far):
    """A cabin hanging from the cable at column cx: an angled hanger, a dark roof, one band of lit glass, the body.
    The far (down) cabin hangs a row higher, so the two read as passing."""
    cy = cx + CABLE_K
    out = {(cx, cy + 1): ramp('co_town_steel', 2.6), (cx - 1, cy + 2): ramp('co_town_steel', 2.6)}
    top = cy + 3 - (1 if far else 0)
    if far:
        out.pop((cx - 1, cy + 2))
    legend = {'d': ramp(paint, 2.0), 'g': ramp('co_town_window', 7.6), 'b': ramp(paint, 5.6)}
    for j, row in enumerate(CABIN):
        for i, ch in enumerate(row):
            if ch in legend:
                out[(cx - 3 + i, top + j)] = legend[ch]
    for i in (0, 3):                       # the roof's rounded ends: half the body's colour
        out[(cx - 3 + i, top)] = ramp(paint, 3.6)
    return out


def cabins_at(b):
    """The two cabins' columns at state b: the red one climbs 2 px a state from the station, the teal one comes down
    2 px a state from the top edge; each line holds one cabin every 32 px, so the next takes its place."""
    up = [27 - 2 * b + 32 * m for m in (0, 1)]
    down = [5 + 2 * b - 32 * m for m in (0, 1)]
    return up, down


def hidden(x, y):
    """Inside the station, where the cabins go out of sight."""
    return x >= STATION[0]


def gondola(im, b):
    up, down = cabins_at(b)
    for cx in [c for c in down if c <= STATION[0] + 4]:
        for (x, y), c in cabin_pixels(cx, 'co_town_cabin_teal', True).items():
            if not hidden(x, y):
                put(im, x, y, c)
    for cx in [c for c in up if c <= STATION[0] + 4]:
        for (x, y), c in cabin_pixels(cx, 'co_town_cabin_red', False).items():
            if not hidden(x, y):
                put(im, x, y, c)


# ---- chimney smoke

SMOKE = [(1, 10.0), (5, 9.0), (11, 8.0)]       # (house, how high it climbs)


def smoke(im, art, b):
    """Smoke from three chimneys: an unbroken column, dense at the chimney, widening and thinning as it climbs, its
    sway travelling up 1 px a state (two waves a loop), leaning a little down-canyon."""
    for k, (hi, height) in enumerate(SMOKE):
        cx, cy = chimney_top(hi)
        for d in range(1, int(height) + 1):
            y = cy - d + 1
            u = d / height
            mid = cx + 0.5 + 0.22 * d + 0.7 * u * math.sin(2 * math.pi * ((d + b) / 8.0) + k * 1.7)
            w = 0.6 + 1.1 * u
            for x in range(int(mid - w - 2), int(mid + w + 3)):
                a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - mid)))
                a *= 0.95 * (1 - u) ** 0.6
                if not art and 10 <= x <= 54 and y < 29:
                    a = 0.0
                if a > 0.04:
                    put(im, x, y, ramp('co_town_smoke', 5.6 - 1.2 * u), round(a * 0.8 * 8) / 8)


# ---- falling snow

def _flakes(art):
    rnd = random.Random(900 + art)
    out = []
    for i in range(16 if art else 12):
        for _ in range(50):
            x = rnd.randint(0, 63)
            y0 = rnd.uniform(-4, 50)
            if not art and 8 <= x <= 56 and y0 < 29:
                continue
            break
        out.append((x, y0, rnd.randint(0, 15), rnd.random() < 0.4))
    return out


def flakes(im, art, b):
    """Few, soft, slow flakes in two sizes: each falls 2 px a state through a life of one loop, fading in and out,
    an uneven blob blended up and down only."""
    for x, y0, born, big in _flakes(art):
        age = (b - born) % STATES
        y = y0 + 2 * age
        a = min(1.0, (age + 1) / 3.0, (STATES - age) / 3.0)
        cells = [(x, int(y), 0.85), (x, int(y) + 1, 0.4)]
        if big:
            cells.append((x + 1, int(y), 0.55))
        for px, py, s in cells:
            if not art and 10 <= px <= 54 and py < 29:
                continue
            put(im, px, py, ramp('co_snow', 9.0), round(a * s * 8) / 8)


# ---- one state

_BASE = {}


def base(art):
    """What never changes but the light: the canyon in both lights, the floor, the cable, the town and the lamps."""
    if art in _BASE:
        return _BASE[art]
    pink, vio = canyon(art)
    for im in (pink, vio):
        floor(im)
        cable_and_towers(im)
    town, windows = town_layer()
    _BASE[art] = (pink, vio, town, windows)
    return _BASE[art]


def state_image(b, art):
    pink, vio, town, windows = base(art)
    v = violet(b)
    amount = np.full((N, N), v) if art else v * (1 - CALM)
    im = pink + (vio - pink) * amount[..., None]
    gondola(im, b)
    for (x, y), c in town.items():
        put(im, x, y, c)
    for key, (cells, row) in windows.items():
        lev = window_level(key, b)
        c = window_colour(lev, row)
        for (x, y) in cells:
            put(im, x, y, c)
        if lev > 0:                                    # a faint warm glow round a lit window
            for (x, y) in cells:
                for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    q = (x + dx, y + dy)
                    if q not in cells and q in town:
                        put(im, q[0], q[1], ramp('co_town_window', 4.6), 0.18 * lev)
    lamp_light(im)
    smoke(im, art, b)
    flakes(im, art, b)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        st = [np.clip(state_image(b, art), 0, 255) for b in range(STATES)]
        fr = []
        for k in range(FRAMES):
            b = k // 3
            fr.append(((st[b] + st[(b + 1) % STATES]) / 2 if k % 3 == 2 else st[b]).round())
        _CACHE[art] = np.stack(fr)
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canyon_town')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk blue': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
