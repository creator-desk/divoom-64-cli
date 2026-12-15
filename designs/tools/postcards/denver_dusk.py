"""denver-dusk: Mile High, the last design of the Colorado series.

The picture. Dusk on the high plains at the foot of the Rockies. Behind everything the long snowy wall of the Front
Range runs the whole width of the panel: one rugged range of notched peaks and saddles, its upper slopes deep in snow
streaked with rock ribs down the gullies, its lower slopes dark with forest, and a darker band of foothills along its
foot. The last light still catches the range: the snow on its faces turned toward the light glows alpenglow pink, the
faces turned away are violet, and the light lies only on the upper slopes; below a ragged line the earth's shadow has
already climbed them. The sky is deep blue overhead, passing through violet and rose to a peach-gold glow low behind
the saddles. On the flat snowy plain in front stands a compact downtown of our own, not a copy of any building: a
cluster of mid-height towers with one taller, flat, stepped and slanted tops, in deep blue silhouette with a lighter
edge where the sky catches them, snow on the low roofs and setbacks. Their windows light in warm gold and cool
white, unevenly: some floors dark, one tower almost dark, lit windows in short runs and clusters, never a full grid.
A red aircraft warning light sits on the tallest roof. Below the towers a low concrete viaduct carries a light-rail
line across the panel on slender piers. Snow lies on the plain, the far suburbs' lights scattered across it, and a
few bare cottonwoods stand on the near snow at both sides. No signs, no logos, no lettering, no people.

Something alive. A light-rail train of two cars, in our own colours (a teal body, a cream roof, a warm lit window
strip, a headlight in front and a red tail light, no lettering), glides across the viaduct from left to right. As dusk
deepens the towers' windows come on one by one, each turning on once (through a dark rose step) and staying on. The
red warning light pulses slowly, every 2.4 s, easing up and down. The earth's shadow climbs the range: the pink
retreats up to the peaks and fades toward violet. The first star appears. The far lights on the plain twinkle
gently, each at its own slow phase.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: early dusk, the range pink on its upper slopes, a few
windows lit, the train's nose just entering on the left. The train steps 4 px a pose and has gone by pose 22
(TRAIN); windows light in turn over poses 2-20 (LIGHTING); the shadow climbs and the pink fades over poses 4-18
(SHADOW); the star shows over poses 12-27 (STAR). Over the quiet poses 22-31 the later windows go out one by one, the
pink comes back down the range and the star fades, so that pose 31 runs into frame 0.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. On the face
the range stays low across the middle (its crest at rows 26-31) and rises to a high peak only in the left side
column; the tallest tower, with the warning light, stands in the right side column, and every other tower's top lies
below row 28, so all windows that light, the warning light and the star change only below row 28 or in the side
columns. The pink's change eases to nothing at x 10-54 above row 28 (`calm_zone`). The art version raises the range
high and wide behind the towers, the tallest tower in the middle.

Ramps: the Colorado series' co_ ramps, copied from the opener (maroon_bells_snow.py), and this picture's co_denver_
ramps: the dusk sky, the violet of the late light, the towers' blue, warm and cool windows, the train's teal and
cream, the viaduct's concrete, the warning light's red and the cottonwoods' bark.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'denver-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Mile High", "category": "nature",
        "description": "A downtown skyline at dusk below the snowy Front Range glowing pink, its windows lighting "
                       "one by one as a light-rail train glides across the viaduct. #colorado #city #pixelart"}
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
    # the dusk sky: deep navy overhead, cobalt, violet, rose, coral and a peach-gold glow low in the west
    'co_denver_sky': pk.make_ramp(['#050F3E', '#0A1A5C', '#13287A', '#203594', '#383E9E', '#5A469E', '#84509C',
                                   '#B45E96', '#E07888', '#F79C84', '#FFC290']),
    # the late light once the pink has gone, and the range's shade: deep violet to pale lilac
    'co_denver_violet': pk.make_ramp(['#120C2E', '#1E1442', '#2C1E58', '#3E2A6E', '#523882', '#684A96', '#8262AA',
                                      '#9E80C0', '#BCA2D4', '#DAC6E8', '#F2E8F8']),
    # the towers in silhouette: near-black navy to a dusky slate blue
    'co_denver_tower': pk.make_ramp(['#04061A', '#080C26', '#0C1232', '#121A40', '#1A244E', '#24305E', '#303E70',
                                     '#3E4E82', '#505F94', '#6472A6', '#7A88B8']),
    # a warm window from unlit (the evening's dark glass) through dark rose to amber and a pale gold core
    'co_denver_window': pk.make_ramp(['#1A1C3C', '#2A2248', '#562A52', '#8E3A58', '#C85E5A', '#EE965A', '#FFC470',
                                      '#FFE4A4', '#FFF6DA']),
    # a cool window: dark glass through lilac-blue to a cool white
    'co_denver_cool': pk.make_ramp(['#1A1C3C', '#2C2A5A', '#4A4A80', '#6E74A8', '#98A4CC', '#C4D0EC', '#E6EEFC',
                                    '#FAFCFF']),
    # the light-rail train: a teal body and a cream roof
    'co_denver_teal': pk.make_ramp(['#04181E', '#082A32', '#0E3E48', '#165A62', '#20767C', '#309496', '#4CB2AE']),
    'co_denver_cream': pk.make_ramp(['#3A3040', '#6A5A62', '#9C8A86', '#C8B8A8', '#E6D8C4', '#F8EEDC']),
    # the viaduct's concrete in the dusk: violet greys
    'co_denver_concrete': pk.make_ramp(['#14122E', '#221E40', '#342C54', '#4A3E68', '#62527C', '#7C6A90',
                                        '#9884A6', '#B6A2BE']),
    # the warning light
    'co_denver_red': pk.make_ramp(['#3A0A16', '#6E1020', '#A8182A', '#E02A30', '#FF5A48', '#FF9A80']),
    # the cottonwoods' bark
    'co_denver_bark': pk.make_ramp(['#0A0814', '#16101E', '#22182A', '#302236', '#402E44', '#544056']),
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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def interp(points, x):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return points[0][1] if x < points[0][0] else points[-1][1]


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


CALM = np.array([[calm_zone(x, y) for x in range(N)] for y in range(N)])
# where press() refuses any change on the face (paint_kit.near_calm)
HARD = np.array([[1.0 if (10 <= x <= 54 and y <= 27) else 0.0 for x in range(N)] for y in range(N)])

# ---- the story, by pose (32 a loop)

TRAIN_STEP = 4                         # px a pose
LIGHTING = (2, 20)                     # the poses the later windows come on over
DIMMING = (23, 30)                     # and go out again over
STAR = ((12, 15), (25, 28))            # the first star shows, holds and fades


def shadow_line(p):
    """How far below the crest the pink light still reaches at pose p (rows): the earth's shadow climbs the range
    over poses 4-18, holds, and sinks back over poses 22-31."""
    top, low = 12.0, -3.0
    if p <= 3:
        return top
    if p <= 18:
        return top + (low - top) * ((p - 3) / 15.0) ** 1.3
    if p <= 22:
        return low
    return low + (top - low) * smoothstep((p - 22) / 9.0)


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


# ---- each version's geometry

GEOM = {
    True: dict(
        # the range's crest, left to right: notched peaks and saddles, the highest left of centre
        crest=[(-1, 17.0), (2, 15.2), (4, 13.4), (6, 12.6), (7.5, 11.0), (9, 9.6), (10.5, 9.0), (12, 10.2),
               (13.5, 11.6), (15, 12.0), (17, 14.6), (19, 16.4), (21, 17.8), (23, 17.2), (25, 15.0), (27, 13.6),
               (28.5, 14.4), (30, 16.2), (32, 18.6), (34, 20.4), (36, 19.6), (38, 17.4), (40, 15.6), (41.5, 13.4),
               (43, 12.2), (44.5, 12.8), (46, 14.6), (48, 15.8), (49.5, 15.2), (51, 16.6), (53, 18.8), (55, 20.2),
               (57, 19.2), (59, 17.0), (61, 15.8), (63, 16.6), (65, 17.6)],
        base=35.0, hills=[(-1, 31.0), (8, 29.6), (16, 31.4), (26, 30.2), (36, 31.8), (46, 30.0), (56, 31.6),
                          (65, 30.4)],
        plain_top=35.0, deck=47, ground=54, train_top=43,
        towers=[
            # (x0, x1, top, roof, windows, how far back 0..1, lit share, warm share, seed)
            (8, 13, 39, 'flat', 'dots', 0.8, 0.5, 0.8, 11),
            (51, 57, 38, 'flat', 'bands', 0.8, 0.45, 0.7, 12),
            (13, 18, 34, 'step', 'dots', 0.7, 0.55, 0.6, 13),
            (46, 51, 32, 'slant', 'bands', 0.6, 0.5, 0.4, 14),
            (24, 28, 21, 'slant', 'bands', 0.55, 0.6, 0.3, 15),
            (40, 46, 18, 'step', 'dots', 0.45, 0.55, 0.5, 16),
            (36, 40, 25, 'crown', 'dots', 0.35, 0.15, 0.6, 17),
            (18, 24, 28, 'flat', 'bands', 0.3, 0.6, 0.7, 18),
            (29, 36, 13, 'flat', 'bands', 0.2, 0.5, 0.4, 19),
            (27, 31, 32, 'flat', 'bands', 0.1, 0.5, 0.8, 20),
            (42, 48, 36, 'flat', 'dots', 0.05, 0.55, 0.8, 21),
            (20, 25, 38, 'flat', 'dots', 0.0, 0.5, 0.9, 22),
            (33, 38, 37, 'flat', 'bands', 0.0, 0.5, 0.6, 23),
        ],
        tallest=8, star=(51, 5),
        trees=[(6, 63, 'wide', False), (15, 63, 'narrow', True), (56, 63, 'wide', True)],
    ),
    False: dict(
        crest=[(-1, 15.0), (1.5, 13.0), (3.5, 12.0), (5, 13.0), (7, 16.4), (9, 20.4), (11, 24.4), (13, 26.6),
               (16, 27.4), (19, 26.6), (22, 27.6), (25, 29.2), (28, 28.2), (31, 27.0), (34, 27.8), (37, 29.6),
               (40, 30.4), (43, 29.0), (46, 27.6), (49, 28.4), (52, 27.4), (54.5, 25.0), (57, 22.0), (59, 20.6),
               (61, 21.4), (63, 22.6), (65, 23.4)],
        base=40.0, hills=[(-1, 37.0), (8, 35.8), (16, 37.4), (26, 36.2), (36, 37.6), (46, 36.2), (56, 37.4),
                          (65, 36.6)],
        plain_top=40.0, deck=52, ground=58, train_top=48,
        towers=[
            (12, 17, 44, 'flat', 'dots', 0.8, 0.5, 0.8, 31),
            (17, 22, 39, 'step', 'dots', 0.7, 0.55, 0.6, 33),
            (48, 53, 36, 'slant', 'bands', 0.6, 0.5, 0.4, 34),
            (26, 30, 32, 'slant', 'bands', 0.55, 0.6, 0.3, 35),
            (41, 47, 30, 'step', 'dots', 0.45, 0.55, 0.5, 36),
            (37, 41, 34, 'crown', 'dots', 0.35, 0.15, 0.6, 37),
            (21, 27, 35, 'flat', 'bands', 0.3, 0.6, 0.7, 38),
            (55, 61, 13, 'flat', 'bands', 0.2, 0.5, 0.4, 39),
            (31, 37, 31, 'flat', 'bands', 0.1, 0.5, 0.8, 40),
            (50, 56, 40, 'flat', 'dots', 0.05, 0.55, 0.8, 41),
            (23, 28, 43, 'flat', 'dots', 0.0, 0.5, 0.9, 42),
            (34, 39, 41, 'flat', 'bands', 0.0, 0.5, 0.6, 43),
        ],
        tallest=7, star=(5, 5),
        trees=[(6, 63, 'wide', False), (58, 63, 'narrow', True)],
    ),
}


# ---- sky

def sky_stops(art):
    """Top to bottom: deep navy overhead, cobalt, then violet and rose to a peach-gold glow low behind the range. On
    the face the sky behind the text stays deep enough for the series' pale pair, and the glow begins lower."""
    if art:
        return [(0, ramp('co_denver_sky', 1.0)), (6, ramp('co_denver_sky', 1.8)), (11, ramp('co_denver_sky', 2.8)),
                (15, ramp('co_denver_sky', 3.8)), (19, ramp('co_denver_sky', 5.2)), (23, ramp('co_denver_sky', 6.9)),
                (27, ramp('co_denver_sky', 8.3)), (31, ramp('co_denver_sky', 9.3)), (63, ramp('co_denver_sky', 9.6))]
    return [(0, ramp('co_denver_sky', 1.6)), (8, ramp('co_denver_sky', 2.4)), (14, ramp('co_denver_sky', 3.1)),
            (20, ramp('co_denver_sky', 3.8)), (25, ramp('co_denver_sky', 4.5)), (28, ramp('co_denver_sky', 5.8)),
            (31, ramp('co_denver_sky', 7.6)), (34, ramp('co_denver_sky', 8.8)), (38, ramp('co_denver_sky', 9.4)),
            (63, ramp('co_denver_sky', 9.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))


# ---- the Front Range

def crest(art, x):
    """The range's skyline row at column x: the hand-placed crest, roughened a little away from the peaks."""
    return interp(GEOM[art]['crest'], x) + 0.7 * (vnoise(x, 3, 1.4, 12 + art) - 0.5)


def _summits(art):
    pts = GEOM[art]['crest']
    peaks, saddles = [], []
    for (x0, y0), (x1, y1), (x2, y2) in zip(pts, pts[1:], pts[2:]):
        if y1 < y0 and y1 < y2:
            peaks.append((x1, y1))
        if y1 > y0 and y1 > y2:
            saddles.append((x1, y1))
    return peaks, saddles


def edges(art):
    """The faces' edges: from each peak a spur running down and fanning a little outward (the face left of it turns
    toward the light, right of it away), and from each saddle a gully, past which the next sunward face begins."""
    peaks, saddles = _summits(art)
    base = GEOM[art]['base']
    out = []
    for i, (x, y) in enumerate(peaks):
        out.append(('spur', x, y, x + (2.5 if i % 2 else 4.0) * (base - y) / 20.0))
    for i, (x, y) in enumerate(saddles):
        out.append(('gully', x, y, x - 0.6 + 0.6 * (i % 3)))
    return out


def facing(art, x, y, eds):
    """How much a range pixel faces the light, 0..1 (lit right of a gully up to the next spur, then shaded), and
    its distance from the nearest spur's crest line."""
    best, spur = None, 99.0
    base = GEOM[art]['base']
    for kind, tx, ty, bx in eds:
        if y < ty:
            continue
        t = (y - ty) / max(1.0, base - ty)
        ex = tx + (bx - tx) * t + 0.8 * (vnoise(y, tx, 3.0, 21) - 0.5) * min(1.0, (y - ty) / 4)
        if kind == 'spur':
            spur = min(spur, abs(x - ex))
        if ex <= x and (best is None or ex > best[0]):
            best = (ex, kind)
    if best is None:
        return 0.75, spur
    d = x - best[0]
    if best[1] == 'gully':
        return smoothstep((d - 0.2) / 1.4), spur
    return 1 - smoothstep((d + 0.3) / 1.0), spur


def range_cell(art, x, y, eds):
    """A range pixel: None above the crest, else (snow 0..1, lit 0..1, depth below the crest, tone, forest 0..1)."""
    top = crest(art, x)
    if y < top:
        return None
    d = y - top
    face, spur = facing(art, x, y, eds)
    lit = (0.4 + 0.6 * face) * (0.85 + 0.15 * vnoise(x, y, 4.0, 77))
    # snow lies deep on the upper slopes. Rock shows along each spur's crest, broken, where the wind strips it, and
    # in a few rounded outcrops, more of them on the steep shaded faces and lower down: blobs, never even stripes
    broken = smoothstep((vnoise(y * 0.9, x, 2.2, 36) - 0.35) / 0.1)
    rock = smoothstep((1.2 - spur) / 0.6) * broken * smoothstep((d - 1.5) / 2.0)
    blob = vnoise(x * 0.8, y * 0.75 + 0.3 * x, 2.6, 31) + 0.2 * (vnoise(x, y, 1.6, 32) - 0.5)
    rock = max(rock, smoothstep((blob - (0.8 - 0.012 * d - 0.12 * (1 - face))) / 0.06) * smoothstep((d - 2.0) / 2.0))
    snow = 1 - rock
    ledge = smoothstep((vnoise(x * 0.5, y * 1.6 + 0.3 * x, 1.5, 33) - 0.62) / 0.08)   # tilted snow ledges lower down
    snow = max(snow, ledge * smoothstep((15 - d) / 4.0) * 0.9)
    foot = GEOM[art]['base']
    snow *= 1 - smoothstep((d - 16.0) / 3.0)
    snow *= 1 - smoothstep((y - (foot - 10.0) - 3.0 * vnoise(x, 0, 5.0, 34)) / 2.5)
    forest = smoothstep((y - (foot - 8.0) - 2.0 * vnoise(x, 0, 4.0, 35)) / 3.0)
    tone = vnoise(x, y, 5.0, 81) - 0.5
    return snow, lit, d, tone, forest


def range_colours(cell):
    """One range pixel in the pink light and in the violet late light."""
    snow, lit, d, tone, forest = cell
    up = 1 - smoothstep(d / 10.0)
    low = smoothstep((d - 8.0) / 8.0)
    snow_pink = mix(ramp('co_alpenglow', 4.4 + 1.6 * up + 0.4 * tone), ramp('co_denver_violet', 7.0),
                    0.2 + 0.25 * low)
    snow_shade = ramp('co_denver_violet', 5.8 + 1.0 * up + 0.5 * tone - 1.2 * low)
    rock_pink = mix(ramp('co_denver_violet', 3.6 + 0.6 * tone), ramp('co_alpenglow', 2.6), 0.45)
    rock_shade = ramp('co_denver_violet', 2.4 + 0.6 * tone - 0.4 * low)
    snow_vio = ramp('co_denver_violet', 6.4 + 0.9 * up + 0.4 * tone - 1.0 * low)
    rock_vio = ramp('co_denver_violet', 3.0 + 0.6 * tone - 0.4 * low)
    tree = mix(ramp('co_spruce', 1.8 + 0.8 * tone), ramp('co_denver_violet', 3.2), 0.6)
    shade = mix(rock_shade, snow_shade, snow)
    shade_pink = mix(shade, ramp('co_alpenglow', 4.2), 0.4 * up * snow)        # the alpenglow reaches the shade too
    pink = mix(shade_pink, mix(rock_pink, snow_pink, snow), lit)
    vio = mix(shade, mix(rock_vio, snow_vio, snow), lit)
    pink, vio = mix(pink, tree, forest), mix(vio, tree, forest)
    return pink, vio


_RANGE = {}


def range_layer(art):
    """The range in one version: its pink and violet images, coverage, each pixel's depth below the crest and how
    sunward it is."""
    if art in _RANGE:
        return _RANGE[art]
    eds = edges(art)
    pink, vio = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    cov, depth, lit = np.zeros((N, N)), np.full((N, N), 99.0), np.zeros((N, N))
    SS = 2
    for y in range(N):
        for x in range(N):
            acc, hit = [np.zeros(3), np.zeros(3)], 0
            dd, ll = 0.0, 0.0
            for j in range(SS):
                for i in range(SS):
                    fx, fy = x + (i + 0.5) / SS, y + (j + 0.5) / SS
                    cell = range_cell(art, fx, fy, eds)
                    if cell is None:
                        continue
                    hit += 1
                    dd += cell[2]
                    ll += cell[1]
                    for m, c in enumerate(range_colours(cell)):
                        acc[m] += arr(c)
            if hit:
                pink[y, x], vio[y, x] = acc[0] / hit, acc[1] / hit
                cov[y, x] = hit / SS / SS
                depth[y, x], lit[y, x] = dd / hit, ll / hit
    _RANGE[art] = (pink, vio, cov, depth, lit)
    return _RANGE[art]


def paint_range(im, art, p):
    """The range at pose p: pink above the ragged edge of the earth's shadow, violet below; the pink also cools a
    little as it climbs."""
    pink, vio, cov, depth, lit = range_layer(art)
    line = shadow_line(p)
    rag = RAG[art]
    amount = 1 - np.clip((depth - line - rag) / 3.0 + 0.5, 0, 1)
    amount = amount * amount * (3 - 2 * amount)
    amount *= 1 - 0.35 * (1 - (line + 3.0) / 15.0)
    col = vio + (pink - vio) * amount[..., None]
    if not art:                                        # the face keeps frame 0's light at x 10-54 above row 28
        a0 = 1 - np.clip((depth - shadow_line(0) - rag) / 3.0 + 0.5, 0, 1)
        a0 = a0 * a0 * (3 - 2 * a0)
        col0 = vio + (pink - vio) * a0[..., None]
        col = col + (col0 - col) * CALM[..., None]
    im += (col - im) * cov[..., None]


# the shadow's ragged edge: up to a row higher or lower, column by column
RAG = {a: np.array([[2.4 * (vnoise(x, 0, 4.0, 91) - 0.5) for x in range(N)] for _ in range(N)]) for a in (True, False)}


def foothills(im, art):
    """The foothills along the range's foot: a darker, lower ridge in violet shade, its top edge catching a little
    lilac, forest-dark below."""
    g = GEOM[art]
    for x in range(N):
        top = interp(g['hills'], x + 0.5) + 0.8 * (vnoise(x, 0, 2.5, 141) - 0.5)
        for y in range(int(math.floor(top)), int(g['plain_top']) + 1):
            cov = min(1.0, y + 1 - top)
            d = y + 0.5 - top
            c = mix(ramp('co_denver_violet', 2.2 + 0.5 * (vnoise(x, y, 3.0, 142) - 0.5)), ramp('co_spruce', 1.2),
                    0.35 * smoothstep(d / 3))
            if d < 1.0:
                c = mix(c, ramp('co_denver_violet', 4.2), 0.6)
            put(im, x, y, c, cov)


# ---- the plain

def plain_colour(art, x, y):
    """Snow on the plain in the dusk: lilac, a pink sheen from the glow far off, bluer and a little brighter near."""
    g = GEOM[art]
    u = (y - g['plain_top']) / (N - g['plain_top'])
    far = mix(ramp('co_denver_violet', 4.8), ramp('co_alpenglow', 3.4), 0.3)
    near = mix(ramp('co_snow', 6.0), mix(ramp('co_denver_violet', 8.0), ramp('co_alpenglow', 5.6), 0.3), 0.6)
    c = mix(far, near, smoothstep(u * 1.4))
    return mix(c, ramp('co_denver_violet', 4.4), 0.25 * (vnoise(x * 0.3, y, 5.0, 151) - 0.3))


def plain(im, art):
    g = GEOM[art]
    for y in range(int(g['plain_top']), N):
        for x in range(N):
            put(im, x, y, plain_colour(art, x, y))


def _plain_lights(art):
    """The far suburbs' lights: small warm and cool points scattered over the plain beside and behind the city,
    thicker along a few level streets, none closer than 2 px to another."""
    g = GEOM[art]
    rnd = random.Random(500 + art)
    y0, y1 = int(g['plain_top']) + 1, g['deck'] - 1
    out = []
    tries = 0
    while len(out) < (34 if art else 26) and tries < 4000:
        tries += 1
        y = rnd.randint(y0, y1)
        x = rnd.randint(0, N - 1)
        if rnd.random() < 0.5:                         # along a street: a few rows hold most of them
            y = rnd.choice([y0 + 1, y0 + 4, y0 + 7]) if y0 + 7 <= y1 else y
        if any(abs(x - a) < 3 and abs(y - b) < 2 for a, b, *_ in out):
            continue
        warm = rnd.random() < 0.7
        out.append((x, y, warm, rnd.random(), rnd.uniform(0.6, 1.0)))
    return out


PLAIN_LIGHTS = {a: _plain_lights(a) for a in (True, False)}


def plain_lights(im, art, p):
    """Each light twinkles gently at its own phase: a slow swell, 16 poses round, of a few steps of its ramp."""
    for x, y, warm, ph, s in PLAIN_LIGHTS[art]:
        t = 0.5 + 0.5 * math.cos(2 * math.pi * (p / 16.0 + ph))
        if warm:
            c = ramp('co_denver_window', 5.6 + 1.2 * s + 0.9 * t)
        else:
            c = ramp('co_denver_cool', 4.8 + 1.2 * s + 0.9 * t)
        put(im, x, y, c, 0.9)


# ---- the towers

def roof_row(t, x):
    """The top row of tower t at column x, or None where it has no body."""
    x0, x1, top, roof = t[0], t[1], t[2], t[3]
    if not x0 <= x <= x1:
        return None
    w = x1 - x0
    if roof == 'step':                                # a setback: the upper floors narrower by one each side
        return top if x0 + 1 <= x <= x1 - 1 else top + 5
    if roof == 'crown':                               # a narrow cap one row up
        return top - 1 if x0 + 1 <= x <= x1 - 1 else top
    if roof == 'slant':                               # a sloping top, high on the right
        return top + round((x1 - x) * 3.0 / max(1, w))
    return top


_TOWERS = {}


def towers(art):
    """The towers drawn once: their image and coverage, which tower owns each pixel, and each tower's window units
    (runs of pixels on one floor) with their colours and the poses they light and go out at."""
    if art in _TOWERS:
        return _TOWERS[art]
    g = GEOM[art]
    base = g['deck'] + 2
    img = np.zeros((N, N, 3))
    cov = np.zeros((N, N))
    owner = np.full((N, N), -1)
    roofs = {}
    order = sorted(range(len(g['towers'])), key=lambda i: -g['towers'][i][5])
    for i in order:
        t = g['towers'][i]
        x0, x1, top, roof, style, back, lit, warm, seed = t
        mid = x0 + (x1 - x0) * 0.55
        for x in range(max(0, x0), min(N - 1, x1) + 1):
            r = roof_row(t, x)
            for y in range(r, base + 1):
                tone = 2.6 if x < mid else 1.7                       # the face toward the glow a step lighter
                if x == x0:
                    tone += 1.3                                       # the lit edge
                tone += 1.6 * back + 0.25 * (noise(x, y // 3, seed) - 0.5)
                c = ramp('co_denver_tower', tone)
                c = mix(c, ramp('co_denver_violet', 3.0), 0.25 * back)
                if y == r:                                            # the roof's edge catches the sky
                    c = mix(c, ramp('co_denver_violet', 5.0), 0.55)
                img[y, x] = arr(c)
                cov[y, x] = 1.0
                owner[y, x] = i
            roofs.setdefault(i, {})[x] = r
    # snow on the low roofs and on the setbacks' ledges
    for i, t in enumerate(g['towers']):
        x0, x1, top, roof = t[:4]
        for x in range(max(0, x0), min(N - 1, x1) + 1):
            r = roofs[i][x]
            low = top >= (32 if art else 36)
            ledge = roof == 'step' and not x0 + 1 <= x <= x1 - 1
            if (low or ledge) and owner[r, x] == i and roof != 'slant':
                img[r, x] = arr(mix(ramp('co_denver_violet', 8.0), ramp('co_alpenglow', 5.2), 0.3))
    units = []
    for i, t in enumerate(g['towers']):
        units += _windows(art, i, t, roofs[i], owner)
    _TOWERS[art] = (img, cov, owner, units, roofs)
    return _TOWERS[art]


def _windows(art, i, t, roofs, owner):
    """A tower's window units. Floors every two rows; 'dots' towers have single windows every other column,
    'bands' towers short runs of two or three with a mullion between. Some floors stay dark, lit windows come in
    clusters, and the share lit differs from tower to tower."""
    x0, x1, top, roof, style, back, lit, warm, seed = t
    rnd = random.Random(seed * 7 + art)
    out = []
    first = max(roofs.values()) + 2
    base = GEOM[art]['deck'] - 1
    floors = list(range(first + (seed % 2), base, 2))
    dark = {f for f in floors if rnd.random() < 0.18}
    for fi, y in enumerate(floors):
        if y in dark:
            continue
        runs = []
        if style == 'dots':
            for x in range(x0 + 1, x1, 2):
                runs.append([x])
        else:
            x = x0 + 1
            while x < x1:
                ln = rnd.choice((2, 2, 3))
                run = [c for c in range(x, min(x1, x + ln))]
                if len(run) >= 2:
                    runs.append(run)
                x += ln + 1
        for run in runs:
            cells = [(x, y) for x in run if 0 <= x < N and owner[y, x] == i and roofs.get(x, 99) < y]
            if not cells:
                continue
            cl = vnoise(run[0] * 0.7, fi * 1.3, 2.0, seed)
            share = lit if lit < 0.2 else min(0.88, (0.15 if style == 'dots' else 0.25) + lit)
            if cl > share + 0.25 * (rnd.random() - 0.5):
                continue
            hue = 'co_denver_window' if rnd.random() < warm else 'co_denver_cool'
            peak = rnd.uniform(6.6, 7.8) if hue == 'co_denver_window' else rnd.uniform(5.6, 6.6)
            out.append(dict(cells=cells, hue=hue, peak=peak, start=rnd.random() < 0.3, tower=i, floor=fi))
    # no two windows of a floor lit at the start: two lit slits side by side on a dark tower read as eyes
    seen = set()
    for u in out:
        if u['start']:
            if u['floor'] in seen:
                u['start'] = False
            seen.add(u['floor'])
    return out


def _schedule(art):
    """When each later window comes on (in turn over LIGHTING) and goes out again (in turn over DIMMING)."""
    units = towers(art)[3]
    later = [u for u in units if not u['start']]
    rnd = random.Random(77 + art)
    rnd.shuffle(later)

    def near_lit(u):                 # the light spreads out from the windows already lit, so it grows in clusters
        lit = [v for v in units if v['start'] and v['tower'] == u['tower']]
        x, y = u['cells'][0]
        return min((abs(x - v['cells'][0][0]) + abs(y - v['cells'][0][1]) for v in lit), default=12)
    later.sort(key=lambda u: near_lit(u) + rnd.uniform(0, 8))
    a, b = LIGHTING
    for j, u in enumerate(later):
        u['on'] = a + (b - a) * j // max(1, len(later) - 1)
    rnd.shuffle(later)
    a, b = DIMMING
    for j, u in enumerate(later):
        u['off'] = a + (b - a) * j // max(1, len(later) - 1)


for _a in (True, False):
    _schedule(_a)


def window_level(u, p):
    """How lit a window unit is at pose p, 0..1: those lit at the start always; the rest come on through a half step
    and go out through one."""
    if u['start']:
        return 1.0
    if p < u['on'] or p > u['off'] + 1:
        return 0.0
    if p == u['on'] or p == u['off'] + 1:
        return 0.62
    return 1.0


def window_colour(u, level):
    """Through dark rose (warm) or lilac-blue (cool) to the unit's own peak, never through grey."""
    return ramp(u['hue'], 1.0 + (u['peak'] - 1.0) * level)


def paint_towers(im, art, p):
    img, cov, owner, units, roofs = towers(art)
    im += (img - im) * cov[..., None]
    for u in units:
        lev = window_level(u, p)
        if lev <= 0:
            continue
        c = window_colour(u, lev)
        for (x, y) in u['cells']:
            put(im, x, y, c)


def warning_light(im, art, p):
    """A red light on the tallest roof's right corner, pulsing slowly: up and down once every 8 poses (2.4 s),
    easing, never off. One pixel: a glow round it reads as a mast or a cross."""
    g = GEOM[art]
    t = g['towers'][g['tallest']]
    x = t[1] - 1
    y = t[2]
    lev = 0.5 - 0.5 * math.cos(2 * math.pi * p / 8.0)
    put(im, x, y, ramp('co_denver_red', 2.2 + 2.4 * lev))


# ---- the viaduct and the train

def viaduct(im, art):
    """A low concrete viaduct across the panel: the rail's lit top, the deck's face and its dark underside, on
    slender piers to the snow."""
    g = GEOM[art]
    d, gr = g['deck'], g['ground']
    for x in range(N):
        put(im, x, d, ramp('co_denver_concrete', 6.4 + 0.3 * (noise(x, 0, 601) - 0.5)))
        put(im, x, d + 1, ramp('co_denver_concrete', 3.6))
        put(im, x, d + 2, ramp('co_denver_concrete', 1.4))
    rnd = random.Random(602)
    x = 3 + (0 if art else 2)
    while x < N:
        for y in range(d + 3, gr + 1):
            put(im, x, y, ramp('co_denver_concrete', 4.2))
            put(im, x + 1, y, ramp('co_denver_concrete', 2.2))
        put(im, x - 1, gr, ramp('co_denver_concrete', 2.6), 0.5)     # a footing in the snow
        put(im, x + 2, gr, ramp('co_denver_concrete', 2.6), 0.5)
        x += rnd.choice((10, 11))


CAR = 11
TRAIN_LEN = 2 * CAR + 1


def train_rows():
    """The train left to right (tail .. nose): two cars of 11 px and a 1 px coupling, four rows: the cream roof,
    rounded at the ends; the lit window strip; the teal body with the tail light and the headlight; the dark skirt
    with the bogies."""
    rows = [[], [], [], []]
    for car in range(2):
        for c in range(CAR):
            nose, tail = car == 1 and c == CAR - 1, car == 0 and c == 0
            rows[0].append('R' if 1 <= c <= CAR - 2 else '.')
            if c in (0, CAR - 1):
                rows[1].append('F' if nose else 'T')
            else:
                rows[1].append('w' if c % 4 == 0 else 'W')
            rows[2].append('H' if nose else ('r' if tail else 'T'))
            rows[3].append('b' if c in (2, 3, CAR - 4, CAR - 3) else 't')
        if car == 0:
            for r, ch in zip(rows, '.Tgg'):
                r.append(ch)
    return [''.join(r) for r in rows]


TRAIN = train_rows()
TRAIN_LEGEND = {
    'R': ('co_denver_cream', 4.4), 'W': ('co_denver_window', 7.0), 'w': ('co_denver_window', 6.7),
    'F': ('co_denver_cool', 6.4), 'T': ('co_denver_teal', 4.6), 't': ('co_denver_teal', 2.4),
    'b': ('co_denver_teal', 0.6), 'g': ('co_denver_teal', 1.2), 'H': ('co_denver_window', 8.6),
    'r': ('co_denver_red', 3.6),
}


def train_x(p):
    """The nose's column at pose p: just in at pose 0, 4 px a pose, gone off the right edge by pose 22, and back
    just off the left edge by pose 31."""
    return 1 + TRAIN_STEP * p


def paint_train(im, art, p):
    g = GEOM[art]
    nose = train_x(p)
    x0 = nose - TRAIN_LEN + 1
    y0 = g['train_top']
    for j, row in enumerate(TRAIN):
        for i, ch in enumerate(row):
            if ch in TRAIN_LEGEND:
                name, step = TRAIN_LEGEND[ch]
                put(im, x0 + i, y0 + j, ramp(name, step))
    # the headlight's warm pool running ahead along the rail's top
    for k, a in ((1, 0.55), (2, 0.35), (3, 0.18)):
        put(im, nose + k, g['deck'], ramp('co_denver_window', 7.6), a)


# ---- the near snow and the cottonwoods

def near_snow(im, art):
    """The near plain below the viaduct: snow in soft drifts, the cottonwoods' long blue shadows."""
    g = GEOM[art]
    gr = g['ground']
    for y in range(gr + 1, N):
        for x in range(N):
            d = (y - gr) / (N - gr)
            c = plain_colour(art, x, y)
            drift = vnoise(x * 0.25, y * 1.0, 3.0, 701) - 0.5
            c = mix(c, ramp('co_denver_violet', 7.2), max(0.0, drift) * 0.5 * d)
            c = mix(c, ramp('co_snow', 4.2), max(0.0, -drift) * 0.4)
            put(im, x, y, c)


# bare cottonwoods, hand-placed: each limb a run of points up from the fork (x right, y up negative); the trunk's
# height below the fork
COTTONWOOD = {
    'wide': dict(trunk=5, limbs=[
        [(0, 0), (-1, -1), (-2, -2), (-3, -3), (-4, -3), (-5, -4), (-6, -5)],
        [(-2, -2), (-2, -3), (-3, -4), (-3, -5), (-4, -6)],
        [(0, 0), (0, -1), (-1, -2), (-1, -3), (-1, -4), (-2, -5), (-2, -6), (-2, -7)],
        [(-1, -3), (0, -4), (0, -5), (1, -6)],
        [(1, 0), (1, -1), (1, -2), (2, -3), (2, -4), (3, -5), (3, -6), (4, -7)],
        [(1, -1), (2, -1), (3, -2), (4, -3), (5, -3), (6, -4), (7, -5)],
        [(4, -3), (4, -4), (5, -5), (5, -6)]]),
    'narrow': dict(trunk=4, limbs=[
        [(0, 0), (-1, -1), (-2, -2), (-2, -3), (-3, -4), (-3, -5)],
        [(0, 0), (0, -1), (0, -2), (1, -3), (1, -4), (1, -5), (2, -6)],
        [(1, -1), (2, -1), (3, -2), (4, -3), (5, -3), (6, -4)],
        [(-2, -3), (-3, -3), (-4, -4)]]),
}


def cottonwood(im, cx, foot, kind, flip):
    """A bare cottonwood: a short stout trunk with a flared foot, forking into a few leaning limbs of unlike length
    that fork again into a broad vase, a faint haze of fine twigs round the crown so no limb ends as a bare finger,
    Hand-placed points, drawn whole pixels; no snow on the limbs (pale dots in a crown read as blossom)."""
    t = COTTONWOOD[kind]
    fx, fy = cx, foot - t['trunk']
    s = -1 if flip else 1
    pts = [(fx + s * x, fy + y) for limb in t['limbs'] for (x, y) in limb]
    # the twig haze round the upper limbs
    for y in range(fy - 9, fy):
        for x in range(fx - 9, fx + 10):
            d = min(math.hypot(x - px, y - py) for px, py in pts if py <= fy - 2)
            if 0 < d <= 1.6:
                put(im, x, y, ramp('co_denver_bark', 2.6), 0.26 * (1.8 - d))
    for limb in t['limbs']:
        for j, (x, y) in enumerate(limb):
            tip = j >= len(limb) - 2
            put(im, fx + s * x, fy + y, ramp('co_denver_bark', 2.2 if tip else 1.2), 0.75 if tip else 1.0)
    for y in range(fy + 1, foot + 1):                  # the trunk: two pixels, its lit side toward the glow
        put(im, fx, y, ramp('co_denver_bark', 1.8 if not flip else 0.8))
        put(im, fx + s, y, ramp('co_denver_bark', 0.8 if not flip else 1.8))
    put(im, fx - s, foot, ramp('co_denver_bark', 1.4), 0.7)
    put(im, fx + 2 * s, foot, ramp('co_denver_bark', 1.4), 0.6)


def trees(im, art):
    for cx, foot, kind, flip in GEOM[art]['trees']:
        cottonwood(im, cx, foot, kind, flip)


# ---- the first star

def star(im, art, p):
    """The first star: one pale pixel, a faint warm-white, swelling in and out once a loop."""
    e = round(env(p, STAR) * 4) / 4
    if e <= 0:
        return
    x, y = GEOM[art]['star']
    put(im, x, y, '#FFF4E0', 0.85 * e)


# ---- one pose

_BACK = {}


def backdrop(art):
    """What never moves behind the range, and the still layers in front of the city: the viaduct, the near snow and
    the cottonwoods, painted over black and over white so their coverage can be found."""
    if art in _BACK:
        return _BACK[art]
    behind = np.zeros((N, N, 3))
    sky(behind, art)
    lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    for im in (lo, hi):
        viaduct(im, art)
        near_snow(im, art)
        trees(im, art)
    mask = np.clip(1 - (hi - lo).mean(axis=2) / 255.0, 0, 1)
    front = lo / np.maximum(mask, 1e-6)[..., None]
    _BACK[art] = (behind, front, mask)
    return _BACK[art]


def frame_at(p, art):
    behind, front, mask = backdrop(art)
    im = behind.copy()
    star(im, art, p)
    paint_range(im, art, p)
    foothills(im, art)
    plain(im, art)
    plain_lights(im, art, p)
    paint_towers(im, art, p)
    warning_light(im, art, p)
    im = im + (front - im) * mask[..., None]
    paint_train(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        if not art:                       # nothing changes beside the clock: hold frame 0 there exactly
            for p in poses:
                poses[p] = poses[p] + (poses[0] - poses[p]) * HARD[..., None]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'mile_high')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk blue': [s for s in sky_stops(False) if s[0] <= 28]}, keep=keep)
    pk.finish(problems, code)
