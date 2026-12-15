"""aspen-snow: Aspen Grove, a design of the Colorado series.

The picture. Late afternoon in a stand of quaking aspen high in the Colorado Rockies at winter's end. Tall, slim
trunks of pale cream-white bark rise from deep, smooth snow and run up out of the picture: near ones wide, far ones
thin, their spacing uneven, some leaning a little, so that the grove reads in depth and never as bars or a fence. The
low sun comes from the left and a little behind them: each trunk is lit warm cream on its left side and turns
blue-grey on its right. The bark carries the aspen's dark marks as small horizontal flecks of unlike width and
height, never paired, and greys toward the snow. At the top, bare twigs fan up and out from the trunks, glowing a
faint rose-gold against the deep high-altitude blue, with a few last golden leaves on their tips. Far back, smaller
and bluer trunks stand before a lilac haze of the far grove's twigs along the snow's horizon. Across the snow, warm
cream and pink in the sun, every trunk casts a long, deep-blue shadow, and the shadows run as parallel diagonals down
toward the viewer and off to the right. A snowshoe hare in its white winter coat, black tips on its ears and a blue
shadow beside it, sits in the snow at the left. No people, no signs, no lettering.

Something alive. The hare hops out between the trunks, stops and sits up with its ears raised, then hops on and out
of the picture to the right, and later comes back in from the left to sit where it began. A breeze shivers the twigs
of one tree and shakes a sprinkle of snow down past its trunk; a last golden leaf flutters down and settles on the
snow, where it sinks into the powder. The light warms toward pink while the shadows' blue deepens, holds, and eases
back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the grove still, the hare sitting at the left. The hare
hops out, stops and sits up, hops on out of the picture (HARE); the breeze sways the twigs and sprinkles snow
(BREEZE, SPRINKLE); the leaf falls and sinks (LEAF); the light warms and eases back (GLOW_RISE, GLOW_FALL). Then the
hare hops back in from the left and everything is as in frame 0. The hare and the leaf are fixed hand-drawn sprites,
never mirrored or rotated; the hare has no eye pixel.

The series' look is Maroon Bells' (maroon_bells_snow.py), whose ramps and helpers this file repeats: co_sky,
co_alpenglow, co_snow, co_rock, co_spruce, co_ice, warm_snow(), sun_snow(), and the text pair (TEXT). This picture
adds co_aspen_bark (pale cream-white bark, blue-grey in shade), co_aspen_gold (gold-orange leaves) and
co_aspen_twig (the twigs' glow, from dusky violet to rose-gold, so that thin twigs on blue never turn khaki), and
co_aspen_hare (the hare's whites).

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. Trunks rise
through the sky only in the side columns (x 0-9 and 55-63); between them the grove is the far grove only, its trunks
and haze below row 28, and every change eases to nothing at x 10-54 above row 28 (calm_zone). The breeze and the
sprinkle are in the right side column, the leaf falls in the left one and settles on the snow below row 28. The art
version shows the whole grove: tall trunks full height, the sky between them, and the snow below.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'aspen-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Aspen Grove", "category": "nature",
        "description": "Pale aspen trunks rise from deep snow in late afternoon sun, their long blue shadows "
                       "across the snow, and a white snowshoe hare hops between them. #colorado #winter #pixelart"}
# the series' pair: a warm white clock and an alpenglow-pink date
TEXT = ('#FFFAF0', '#FFC4D6')

# ---- the Colorado series' light (maroon_bells_snow.py): deep high-altitude blue, pink alpenglow, warm red rock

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
    # aspen bark: deep blue-grey in shade, a cool pale grey, the cream-white of the bark in the sun
    'co_aspen_bark': pk.make_ramp(['#262A4E', '#424A72', '#66708E', '#8E96AE', '#B6B8C6', '#D8D4D0', '#EEE6D8',
                                   '#FAF2E2', '#FFFAF0']),
    # the last leaves: deep orange, gold-orange, gold, a pale gold
    'co_aspen_gold': pk.make_ramp(['#7A2E1A', '#B4501E', '#E07C22', '#F4A630', '#FFCC5A', '#FFE69A']),
    # the twigs against the sky: dusky violet (thinnest) through rose to a warm rose-gold (lit)
    'co_aspen_twig': pk.make_ramp(['#1E3484', '#40489A', '#6E68A4', '#A08498', '#C89C8C', '#E4B888',
                                   '#F6D492']),
    # the snowshoe hare's winter coat: blue-grey shade, lilac-white, white; its black ear tips
    'co_aspen_hare': pk.make_ramp(['#1A1828', '#3C3C5C', '#7078A8', '#A2A8D0', '#CCCCE6', '#ECEAF4',
                                   '#FFFDF8']),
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


def side_ok(art, x, y):
    """Where a still trunk or twig may stand on the face: the side columns, or anywhere below row 28."""
    return art or y >= 28 or x <= 9 or x >= 55


# ---- the story, by pose (32 a loop)

GLOW_RISE, GLOW_FALL = (5, 13), (20, 29)       # the light warms to pink and the shadows deepen, hold, ease back
BREEZE = (8, 15)                               # the twigs of one tree sway
SPRINKLE = 9                                   # the first pose of the snow's fall (seven poses)
LEAF = (10, 22)                                # the leaf lets go .. lands; it then sinks over four poses


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


def glow(p):
    """The light's warmth at pose p, in eighths."""
    return round(env(p, (GLOW_RISE, GLOW_FALL)) * 8) / 8


# ---- the scene in each version

# horizon row, and the point the shadows run from (to the left of the panel, a little above the horizon)
HZ = {True: 40.0, False: 46.0}
VP = {True: (-30.0, 30.0), False: (-30.0, 36.0)}
TALL = 9.0          # a trunk is this many times as tall as its foot is below the horizon

# trunks: (foot x, foot row, width at the foot, lean in px a row upward, seed). The near ones are 4-6 px wide, the
# far ones 1-2; uneven spacing, some leaning. Feet below the horizon set their depth: nearer is lower and wider.
TRUNKS = {
    True: [
        (2.0, 48.5, 2.6, -0.018, 11),      # left edge, middle distance
        (11.5, 60.5, 6.0, 0.032, 12),      # the big near trunk at the left
        (17.5, 44.2, 1.5, 0.030, 13),      # thin, far
        (31.0, 52.0, 3.6, 0.014, 14),      # middle
        (36.5, 45.6, 2.0, -0.026, 15),     # thin, behind
        (49.5, 62.5, 5.0, -0.030, 16),     # near trunk at the right
        (60.0, 50.0, 3.0, 0.050, 17),      # right edge, leaning
        # the far grove: short trunks whose crowns dissolve into the haze
        (7.0, 41.8, 1.2, 0.010, 21), (25.5, 42.4, 1.4, -0.020, 22), (43.0, 41.4, 1.0, 0.015, 24),
        (55.0, 42.0, 1.2, 0.020, 26),
    ],
    False: [
        (4.6, 61.0, 5.6, 0.020, 31),       # the near trunk at the left
        (8.4, 50.5, 2.2, -0.012, 32),      # behind it, in the left column
        (58.6, 59.5, 5.0, -0.020, 36),     # the near trunk at the right
        (63.2, 52.0, 2.6, 0.010, 37),      # half off the right edge
        # the far grove, below row 28 in the middle
        (22.5, 47.8, 1.3, 0.010, 41), (31.0, 47.2, 1.0, -0.015, 42), (40.5, 48.2, 1.4, 0.012, 43),
    ],
}
# trunks standing out of the picture to the left: only their shadows reach in. (foot x, foot row, width)
GHOSTS = {True: [(-6.0, 55.0, 7.0), (-3.0, 46.0, 2.4), (-14.0, 60.0, 8.0)], False: [(-5.0, 55.5, 4.0), (-2.0, 50.0, 2.2)]}
# the tree whose twigs sway in the breeze and drop the sprinkle (index into TRUNKS)
SWAYER = {True: 5, False: 2}


def trunk_top(art, t):
    fx, fy, w, lean, sd = t
    top = fy - TALL * (fy - HZ[art]) * (0.75 + 0.25 * noise(sd, 0, 5))
    if not art and top < 30 and 10 <= fx <= 54:
        top = 30.0 + (fx % 3) * 0.7
    return top


def trunk_cx(t, y):
    fx, fy, w, lean, sd = t
    return fx + lean * (fy - y)


def trunk_w(art, t, y):
    """A trunk's width at row y: tapering a little upward."""
    fx, fy, w, lean, sd = t
    top = trunk_top(art, t)
    u = min(1.0, max(0.0, (fy - y) / max(1.0, fy - top)))
    return w * (1 - 0.35 * u)


def depth(art, t):
    """0 for the nearest trunks, 1 at the horizon."""
    return 1 - min(1.0, (t[1] - HZ[art]) / 22.0)


# ---- sky

def sky_stops(art):
    """Top to bottom: the deep high-altitude blue overhead, a saturated cobalt behind the text, a clear pale blue low
    behind the far grove."""
    hz = HZ[art]
    if art:                                       # a little deeper overhead, beside its darker neighbours
        return [(0, ramp('co_sky', 0.0)), (10, ramp('co_sky', 0.5)), (20, ramp('co_sky', 1.3)),
                (26, ramp('co_sky', 2.2)), (32, ramp('co_sky', 2.8)), (hz - 4, ramp('co_sky', 3.3)),
                (hz, ramp('co_sky', 4.3)), (63, ramp('co_sky', 4.3))]
    return [(0, ramp('co_sky', 1.2)), (10, ramp('co_sky', 1.9)), (20, ramp('co_sky', 2.6)),
            (26, ramp('co_sky', 3.0)), (32, ramp('co_sky', 3.5)), (hz - 4, ramp('co_sky', 3.8)),
            (hz, ramp('co_sky', 4.6)), (63, ramp('co_sky', 4.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(art):
    """The sky in both lights: a faint rose glow low on the left where the sun stands, warmer in the pink light."""
    base, warm = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    hz = HZ[art]
    for y in range(N):
        for x in range(N):
            c = arr(sky_colour(art, y))
            d = math.hypot((x + 8) / 46.0, (y - hz + 2) / 14.0)
            g = max(0.0, 1 - d) ** 1.6
            base[y, x] = arr(mix(hexc(c), ramp('co_alpenglow', 4.6), 0.22 * g))
            warm[y, x] = arr(mix(hexc(c), ramp('co_alpenglow', 4.2), 0.42 * g))
    return base, warm


# ---- the far grove: a lilac haze of twigs along the horizon, faint far trunks in it

def haze(art, im, warm):
    hz = HZ[art]
    for x in range(N):
        top = hz - 9.0 - 5.0 * vnoise(x, 0, 7.0, 301) - 1.5 * vnoise(x, 0, 2.5, 302)
        for y in range(int(top) - 1, int(hz) + 1):
            if not side_ok(art, x, y) and y < 28:
                continue
            d = smoothstep((y + 0.5 - top) / 5.0)
            fuzz = 0.75 + 0.25 * vnoise(x, y, 1.6, 303)
            a = 0.6 * d * fuzz
            lit = 1 - smoothstep(x / 64.0)               # a little rosier toward the sun
            c = mix(ramp('co_aspen_twig', 3.0 + 1.0 * lit), ramp('co_snow', 5.0), 0.45)
            cw = mix(ramp('co_aspen_twig', 3.6 + 1.0 * lit), ramp('co_snow', 5.4), 0.4)
            put(im, x, y, c, a)
            put(warm, x, y, cw, a)


# ---- snow and shadows

def drift(art, x, y):
    """The snow's soft surface: low, wide swells."""
    return vnoise(x, y * 2.2, (14.0, 5.0), 401) + 0.5 * vnoise(x, y * 2.2, (6.0, 3.0), 402)


def shadow_amount(art, x, y):
    """How deep the shade is on the snow at (x, y), 0..1: the long shadows of every trunk, and of trunks standing out
    of the picture to the left, running away from the low sun down to the right as parallel diagonals, wider as they
    come nearer; a soft wobble where the snow swells."""
    vx, vy = VP[art]
    a = 0.0
    casters = [(t[0], t[1], t[2], depth(art, t)) for t in TRUNKS[art]] + \
              [(g[0], g[1], g[2], 0.0) for g in GHOSTS[art]]
    px, py = x + 0.5, y + 0.5
    for fx, fy, w, far in casters:
        if py < fy - 0.5:
            continue
        dx, dy = fx - vx, fy - vy
        ln = math.hypot(dx, dy)
        ux, uy = dx / ln, dy / ln
        rx, ry = px - fx, py - fy
        along = rx * ux + ry * uy
        if along < -0.6:
            continue
        across = -rx * uy + ry * ux
        across += 0.5 * (vnoise(along, 0, 5.0, 411 + int(fx * 7)) - 0.5)
        half = 0.5 * (w + (2.6 if art else 1.2) * (1 - far)) * (ln + along) / ln
        reach = 26.0 + 60.0 * (1 - far)                 # far trunks' shadows are short in the picture
        fade = 1 - smoothstep((along - 0.7 * reach) / (0.3 * reach))
        a = max(a, smoothstep((half + 0.35 - abs(across)) / 0.9) * fade)
    return a


def snow(art, im, warm):
    """Deep smooth snow: warm cream and pink in the sun, bluer toward the far grove, soft swells, and the long blue
    shadows; in the pink light the sunlit snow turns rosier and the shadows a deeper blue."""
    hz = HZ[art]
    for y in range(int(hz), N):
        for x in range(N):
            u = min(1.0, (y - hz) / (63 - hz))
            s = drift(art, x, y)
            slope = drift(art, x - 1, y) - drift(art, x + 1, y)          # faces toward the sun on the left
            t = 0.3 + 0.26 * u + 0.18 * slope + 0.06 * (s - 0.7)
            dk = 0.0
            if art:                               # the art: lit snow lilac-pink, never near-white; deeper shade
                t, dk = 0.2 + 0.2 * u + 0.15 * slope + 0.05 * (s - 0.7), 0.9
            a = shadow_amount(art, x, y)
            lit = sun_snow(min(0.95, t * (1 - 0.65 * a)))
            if art:
                lit = mix(lit, mix(ramp('co_snow', 4.6), ramp('co_alpenglow', 3.2), 0.45), 0.3)
            deep = ramp('co_snow', 3.3 - dk + 0.9 * (1 - u) + 0.4 * s)
            c = mix(lit, deep, a ** 1.3)
            litw = mix(lit if art else sun_snow(min(0.95, t * (1 - 0.65 * a))), ramp('co_alpenglow', 5.6), 0.32)
            deepw = mix(ramp('co_snow', 2.7 - dk + 0.9 * (1 - u) + 0.4 * s), ramp('co_alpenglow', 1.6), 0.12)
            cw = mix(litw, deepw, a ** 1.3)
            cov = min(1.0, y + 1 - hz)
            put(im, x, y, c, cov)
            put(warm, x, y, cw, cov)


# ---- trunks

def _scars(t, top):
    """The bark's dark marks: small horizontal flecks of unlike width, at uneven heights, never two on a row."""
    fx, fy, w, lean, sd = t
    rnd = random.Random(sd * 7 + 3)
    out = []
    if w < 2.4:
        return out
    y = max(-2.0, top) + rnd.uniform(2, 6)
    while y < fy - 4:
        wide = rnd.choice((1, 2, 2, 3)) if w > 4.5 else rnd.choice((1, 1, 2))
        off = rnd.uniform(-0.25, 0.35)                 # across the trunk, -0.5 .. 0.5 of its width
        out.append((int(y), off, wide, rnd.uniform(0.45, 0.95)))
        y += rnd.uniform(3.0, 13.0) * (1.0 if w > 4.5 else 1.5)
    return out


def trunk(art, im, warm, t):
    """One aspen trunk, column by column: a bright warm rim and cream lit side toward the sun at the left, turning
    blue-grey on the right with a darker last column; bark that varies a little down its length; dark flecks; greyer
    and rougher toward the snow; far trunks hazed toward the far grove's lilac; the foot buried in a little drift."""
    fx, fy, w, lean, sd = t
    top = trunk_top(art, t)
    far = depth(art, t)
    scars = _scars(t, top)
    for y in range(max(0, int(math.floor(top))), min(N, int(math.ceil(fy)))):
        cx = trunk_cx(t, y + 0.5)
        ww = trunk_w(art, t, y + 0.5)
        ya = 1.0 if y + 1 > top + 1 else (y + 1 - top)
        if far > 0.7:                                          # a far trunk dissolves upward into the haze
            ya *= smoothstep((y + 0.5 - top - 0.25 * (fy - top)) / (0.5 * (fy - top)))
        base_y = smoothstep((y - (fy - 3.0 - 4.0 * (1 - far))) / (4.0 + 4.0 * (1 - far)))
        for x in range(int(cx - ww / 2 - 1), int(cx + ww / 2 + 2)):
            if not side_ok(art, x, y):
                continue
            l, r = max(x, cx - ww / 2), min(x + 1, cx + ww / 2)
            cov = max(0.0, r - l) * ya
            if cov <= 0.04:
                continue
            u = ((x + 0.5) - cx) / max(0.5, ww / 2)           # -1 left .. 1 right
            lit = smoothstep((0.08 - u) / 0.85)
            bark = 0.35 * (vnoise(x * 3.0, y, (3.0, 7.0), sd) - 0.5)
            step = 2.3 + 5.3 * lit + bark
            if u < -0.6:
                step += 0.6                                   # the rim toward the sun
            if u > 0.62 and ww > 2.2:
                step -= 0.7                                   # the last column, turned away
            step -= 1.6 * base_y * (0.6 + 0.4 * vnoise(x, y, 2.0, sd + 5))
            c = ramp('co_aspen_bark', step)
            cw = mix(c, ramp('co_alpenglow', 6.2 + 0.6 * lit), 0.42 * lit)
            if lit < 0.5:
                cw = mix(cw, ramp('co_snow', 2.6), 0.18 * (1 - lit))
            if far > 0:
                hz_c = mix(ramp('co_aspen_twig', 3.4), ramp('co_snow', 5.8), 0.5)
                c, cw = mix(c, hz_c, 0.55 * far), mix(cw, hz_c, 0.5 * far)
            put(im, x, y, c, cov)
            put(warm, x, y, cw, cov)
    # the flecks
    for sy, off, wide, dark in scars:
        if sy < 0 or sy >= N:
            continue
        cx = trunk_cx(t, sy + 0.5)
        ww = trunk_w(art, t, sy + 0.5)
        x0 = int(round(cx + off * ww - wide / 2))
        x0 = max(int(math.ceil(cx - ww / 2)) + 1, min(x0, int(math.floor(cx + ww / 2)) - wide))
        for x in range(x0, x0 + wide):
            if not side_ok(art, x, sy):
                continue
            u = ((x + 0.5) - cx) / (ww / 2)
            a = dark * (1.0 if u < 0.2 else 0.7)
            put(im, x, sy, ramp('co_aspen_bark', 0.4), a)
            put(warm, x, sy, ramp('co_aspen_bark', 0.4), a)
    # the foot buried in snow: a small rounded drift across it
    cx = trunk_cx(t, fy)
    ww = trunk_w(art, t, fy)
    for x in range(int(cx - ww / 2 - 2), int(cx + ww / 2 + 3)):
        d = abs(x + 0.5 - cx) / (ww / 2 + 1.5)
        if d >= 1:
            continue
        mound = fy - (1.4 + 0.25 * w) * (1 - d * d)
        for y in range(int(mound), int(fy) + 1):
            if not side_ok(art, x, y):
                continue
            cov = min(1.0, y + 1 - mound)
            side = (x + 0.5 - cx) / (ww / 2 + 1.5)
            c = sun_snow(0.72) if side < 0 else ramp('co_snow', 5.2)
            cw = mix(sun_snow(0.72), ramp('co_alpenglow', 5.8), 0.3) if side < 0 else ramp('co_snow', 4.6)
            if far > 0:
                c, cw = mix(c, ramp('co_snow', 6.0), 0.5 * far), mix(cw, ramp('co_snow', 5.6), 0.5 * far)
            put(im, x, y, c, cov)
            put(warm, x, y, cw, cov)


# ---- twigs: hand-placed branches fanning up and out, alternating sides, with a few short forks

# per trunk (by seed): (row where it leaves the trunk, side -1 left / 1 right, angle from upright in degrees,
# length, fork at, fork angle offset)
BRANCHES = {
    12: [(24, -1, 34, 9, 0.55, 16), (19, 1, 28, 9, 0.5, 18), (13, -1, 24, 9, 0.6, 14), (8, 1, 22, 8, 0.45, 18),
         (3, -1, 20, 7, 0.5, 12)],
    16: [(21, 1, 32, 9, 0.5, 16), (15, -1, 28, 8, 0.55, 18), (10, 1, 24, 8, 0.5, 14), (4, -1, 20, 7, 0.6, 12)],
    14: [(17, -1, 26, 6, 0.55, 14), (12, 1, 24, 6, 0.5, 16), (6, -1, 20, 6, 0.5, 12), (1, 1, 18, 5, 0.6, 14)],
    11: [(15, 1, 26, 6, 0.5, 14), (8, -1, 22, 5, 0.6, 12)],
    17: [(18, -1, 28, 6, 0.5, 14), (11, 1, 24, 5, 0.55, 12), (5, -1, 20, 5, 0.5, 14)],
    15: [(13, 1, 24, 5, 0.6, 12), (7, -1, 20, 4, 0.5, 12)],
    13: [(11, -1, 22, 4, 0.55, 12), (5, 1, 18, 4, 0.6, 12)],
    # the face's side trunks: branches toward the panel's edge and upward, inside the side columns
    31: [(24, -1, 34, 6, 0.6, -16), (18, 1, 22, 6, 0.55, 14), (12, -1, 30, 6, 0.5, -16), (6, 1, 18, 7, 0.6, 14),
         (1, -1, 22, 6, 0.6, -14)],
    32: [(20, -1, 26, 5, 0.6, -14), (10, 1, 12, 6, 0.5, 10)],
    36: [(23, 1, 34, 6, 0.55, 16), (17, -1, 20, 6, 0.6, -12), (11, 1, 30, 6, 0.5, 18), (5, -1, 16, 6, 0.6, -12),
         (1, 1, 22, 6, 0.6, 16)],
    37: [(18, -1, 24, 5, 0.6, -14), (9, -1, 14, 5, 0.6, -10)],
}
# the last golden leaves, on the tips of chosen branches: per version, (trunk seed, branch, 'tip' or 'fork')
LEAVES = {True: [(12, 1, 'fork'), (12, 3, 'tip'), (14, 0, 'tip'), (17, 1, 'fork'), (11, 0, 'tip'),
                 (15, 1, 'tip')],
          False: [(31, 2, 'tip'), (31, 3, 'fork'), (37, 0, 'tip'), (32, 1, 'tip')]}
TIPS = {}             # (seed, branch) -> {'tip': (x, y), 'fork': (x, y)}, filled in by branch_segments()


def branch_segments(art, t):
    """Each branch as a list of (x0, y0, x1, y1, thickness 0..1), with a curve upward toward its tip and one fork."""
    fx, fy, w, lean, sd = t
    segs = []
    for b, (row, side, ang, ln, fork_at, fork_off) in enumerate(BRANCHES.get(sd, [])):
        cx = trunk_cx(t, row) + side * trunk_w(art, t, row) * 0.4
        a = math.radians(ang)
        x, y = cx, float(row)
        n = 5
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n
            aa = a * (1 - 0.35 * u1)                         # the branch curves up toward its tip
            nx, ny = x + side * math.sin(aa) * ln / n, y - math.cos(aa) * ln / n
            segs.append((x, y, nx, ny, 1.0 - 0.55 * u0))
            if u0 <= fork_at < u1:
                fa = math.radians(ang + abs(fork_off))
                fl = ln * 0.45
                bx, by = nx, ny
                for j in range(3):
                    v1 = (j + 1) / 3
                    fa2 = fa * (1 - 0.3 * v1)
                    ex, ey = bx + side * math.sin(fa2) * fl / 3, by - math.cos(fa2) * fl / 3
                    segs.append((bx, by, ex, ey, 0.55 - 0.3 * j / 3))
                    bx, by = ex, ey
                TIPS.setdefault((sd, b), {})['fork'] = (bx, by)
            x, y = nx, ny
        TIPS.setdefault((sd, b), {})['tip'] = (x, y)
        # a short twig off the tip's other side
        segs.append((x, y, x - side * 1.2, y - 2.2, 0.35))
    return segs


def twig_strength(art, trunks, dx_of=None):
    """Each pixel's twig strength 0..1 from the branches of the given trunks, over a soft glow of the fine twigs
    round them; dx_of(y): a sideways shift (the breeze), larger toward the tips' rows."""
    s = np.zeros((N, N))
    for t in trunks:
        if not BRANCHES.get(t[4]):
            continue
        low = max(r for r, *_ in BRANCHES[t[4]]) + 2.0
        reach = 2.5 + 0.9 * max(ln for _, _, _, ln, _, _ in BRANCHES[t[4]])
        for y in range(0, int(low) + 1):
            for x in range(N):
                shift = dx_of(t, y) if dx_of is not None else 0.0
                cx = trunk_cx(t, y) + shift
                d = math.hypot((x + 0.5 - cx) / reach, (y + 0.5 - low * 0.35) / (low * 0.75))
                v = (1 - smoothstep((d - 0.35) / 0.65)) * (0.3 + 0.7 * vnoise(x - shift, y, 2.2, 600 + t[4]))
                v *= 0.2 * smoothstep((low - y) / 4.0)
                if v > s[y, x]:
                    s[y, x] = v
        for x0, y0, x1, y1, th in branch_segments(art, t):
            if dx_of is not None:
                x0, x1 = x0 + dx_of(t, y0), x1 + dx_of(t, y1)
            lo_x, hi_x = int(min(x0, x1)) - 1, int(max(x0, x1)) + 2
            lo_y, hi_y = int(min(y0, y1)) - 1, int(max(y0, y1)) + 2
            vx, vy = x1 - x0, y1 - y0
            l2 = vx * vx + vy * vy or 1e-6
            for y in range(max(0, lo_y), min(N, hi_y)):
                for x in range(max(0, lo_x), min(N, hi_x)):
                    px, py = x + 0.5 - x0, y + 0.5 - y0
                    k = max(0.0, min(1.0, (px * vx + py * vy) / l2))
                    d = math.hypot(px - k * vx, py - k * vy)
                    v = smoothstep((0.62 + 0.25 * th - d) / 0.55) * (0.45 + 0.55 * th)
                    if v > s[y, x]:
                        s[y, x] = v
    return s


def lay_twigs(art, im, warm, s):
    """Paint twig strength s over a picture: the thinnest dusky violet, the thicker rose-gold, warmer in the pink
    light."""
    for y in range(N):
        for x in range(N):
            v = s[y, x]
            if v < 0.06 or not side_ok(art, x, y):
                continue
            a = min(1.0, 0.35 + 0.75 * v)
            c = ramp('co_aspen_twig', 1.2 + 5.0 * v ** 1.6)
            cw = ramp('co_aspen_twig', 1.6 + 5.6 * v ** 1.6)
            if im is not None:
                put(im, x, y, c, a)
            if warm is not None:
                put(warm, x, y, cw, a)


def leaves(art, im, warm):
    for t in TRUNKS[art]:
        branch_segments(art, t)
    for i, (sd, b, end) in enumerate(LEAVES[art]):
        fx, fy = TIPS[(sd, b)][end]
        x, y = int(fx), int(fy)
        if side_ok(art, x, y):
            put(im, x, y, ramp('co_aspen_gold', 3.0 + 1.2 * (i % 2)))
            if warm is not None:
                put(warm, x, y, ramp('co_aspen_gold', 3.4 + 1.2 * (i % 2)))


# ---- the hare

HARE = {
    # in profile, facing right; W white, w lilac-white, v blue-grey shade, k the near ear's black tip (the far ear's
    # only blue-grey, so no two dark dots pair up as eyes). Sitting: two upright ears with a gap, a round head, a
    # rounded haunch and the long hind foot reaching forward under the chest; never a symmetric cone (a ghost)
    'sit':    ['..k.v....',
               '..W.W....',
               '...WWW...',
               '..WWWWWW.',
               '...WWWWWv',
               '.wWWWWWw.',
               'wWWWWWWv.',
               'wWWWWWWWW',
               '.vv.wvvvv'],
    'up':     ['...k.v...',
               '...W.W...',
               '...W.W...',
               '...WWW...',
               '..WWWWWW.',
               '...WWWWWv',
               '...wWWWw.',
               '.wWWWWWw.',
               'wWWWWWWv.',
               'wWWWWWWv.',
               'wWWWWWWWW',
               '.vv.wvvvv'],
    'crouch': ['...kW....',
               '....WWWW.',
               '.wWWWWWWv',
               'wWWWWWWv.',
               '.vvvvvv..'],
    'hop':    ['...kWW...',
               '.....WWWW',
               '.wWWWWWWv',
               'wWWWWWv..',
               'v......v.'],
}
HARE_LEGEND = {'W': 9.8, 'w': 7.8, 'v': 5.0, 'k': 1.2}

# the hare's place at each pose: (left column, foot row, sprite); None: out of the picture
HARE_PATH = {
    True: (['sit'] * 5 + ['crouch', 'hop', 'crouch', 'hop', 'crouch', 'hop', 'crouch', 'sit'] + ['up'] * 6 +
           ['crouch', 'hop', 'crouch', 'hop', 'crouch', 'hop', None, None, None, 'hop', 'crouch', 'hop', 'sit']),
    False: (['sit'] * 5 + ['crouch', 'hop', 'crouch', 'hop', 'crouch', 'hop', 'crouch', 'sit'] + ['up'] * 6 +
            ['crouch', 'hop', 'crouch', 'hop', 'crouch', 'hop', None, None, None, 'hop', 'crouch', 'hop', 'sit']),
}
HARE_X = {
    True: [0] * 5 + [1, 6, 12, 18, 25, 32, 38, 38] + [38] * 6 + [39, 44, 49, 54, 59, 65, None, None, None, -9, -5, -2,
                                                                    0],
    False: [11] * 5 + [12, 14, 16, 18, 20, 22, 23, 23] + [23] * 6 + [24, 30, 36, 42, 50, 58, None, None, None, -3, 2,
                                                                     7, 11],
}
HARE_FOOT = {True: 57, False: 57}
assert all(len(HARE_PATH[a]) == len(HARE_X[a]) == BEATS for a in (True, False))


def hare_state(art, p):
    name = HARE_PATH[art][p]
    if name is None:
        return None
    x = HARE_X[art][p]
    foot = HARE_FOOT[art] - (2 if name == 'hop' else 0)
    return name, x, foot


def hare(art, im, p):
    """The hare at pose p, with its blue shadow on the snow down to the right, away from the sun. The nearer trunks
    are laid over it afterwards."""
    st = hare_state(art, p)
    if st is None:
        return
    name, x0, foot = st
    rows = HARE[name]
    y0 = foot - len(rows) + 1
    ground = HARE_FOOT[art]
    vx, vy = VP[art]
    dx, dy = x0 + 3 - vx, ground - vy
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    # the shadow: each pixel of the hare laid along the ground, away from the sun
    sh = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            h = ground - (y0 + j)
            for k in (0.0, 0.5, 1.0):
                sx, sy = x0 + i + 0.5 + ux * (h + k) * 1.1, ground + 0.5 + uy * (h + k) * 0.45
                sh[(int(sx), int(sy))] = 1
    for (x, y) in sh:
        if 0 <= x < N and 0 <= y < N:
            put(im, x, y, mix(hexc(im[y, x]), ramp('co_snow', 3.4), 0.7))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in HARE_LEGEND:
                put(im, x0 + i, y0 + j, ramp('co_aspen_hare', HARE_LEGEND[ch]))


# ---- the leaf and the sprinkle

LEAF_SPRITES = {'flat': [(0, 0, 3.4), (1, 0, 2.2)], 'edge': [(0, 0, 3.0)], 'tilt': [(0, 0, 3.6), (1, 1, 2.0)],
                'tilt2': [(1, 0, 3.6), (0, 1, 2.0)]}
# the leaf's place at each pose from LEAF[0] to LEAF[1]: (x, y, sprite)
LEAF_PATH = {
    True: [(41, 10, 'flat'), (43, 14, 'tilt'), (41, 18, 'edge'), (38, 21, 'tilt2'), (36, 25, 'flat'),
           (38, 29, 'tilt'), (41, 33, 'edge'), (43, 37, 'tilt'), (41, 41, 'flat'), (39, 44, 'tilt2'),
           (40, 47, 'tilt'), (42, 49, 'flat'), (42, 50, 'flat')],
    False: [(7, 6, 'flat'), (8, 10, 'tilt'), (8, 14, 'edge'), (7, 18, 'tilt2'), (8, 22, 'flat'), (8, 25, 'tilt'),
            (11, 30, 'edge'), (14, 34, 'tilt'), (16, 38, 'flat'), (18, 42, 'tilt2'), (19, 46, 'tilt'),
            (20, 49, 'flat'), (20, 50, 'flat')],
}


def leaf(art, im, p):
    q = p - LEAF[0]
    path = LEAF_PATH[art]
    if q < 0:
        return
    if q < len(path):
        x, y, name = path[q]
        a = 1.0
    else:
        x, y, name = path[-1]
        a = 1 - (q - len(path) + 1) / 4.0          # it sinks into the powder over four poses
        if a <= 0:
            return
    for dx, dy, s in LEAF_SPRITES[name]:
        put(im, x + dx, y + dy, ramp('co_aspen_gold', s), a)


SPRINKLE_AT = {True: (55.0, 9.0), False: (62.6, 8.0)}


def sprinkle(art, im, p):
    """Fine snow shaken off the twigs: a loose stream of single grains falling two and a half rows a pose, drifting
    a little with the breeze and thinning; each pixel lit once."""
    q = p - SPRINKLE
    if not 0 <= q < 7:
        return
    sx, sy = SPRINKLE_AT[art]
    rnd = random.Random(77)
    grains = [(rnd.uniform(-1.5, 1.5), rnd.uniform(0, 5.0), rnd.uniform(0.6, 1.0)) for _ in range(9)]
    for gx, lag, b in grains:
        y = sy + 3.2 * q - lag * 1.6
        if y < sy:
            continue
        x = sx + gx + 0.10 * (y - sy) * (1 if art else -0.3)
        a = b * (1 - q / 8.0)
        put(im, int(x), int(y), ramp('co_snow', 9.4), 0.9 * a)


# ---- one pose

_STILL = {}


def still(art):
    """What never moves, in both lights, split at the hare's depth: (back, back_warm, front, front_warm, cover)."""
    if art in _STILL:
        return _STILL[art]
    back, warm = sky(art)
    haze(art, back, warm)
    snow(art, back, warm)
    hfoot = HARE_FOOT[art]
    trunks = sorted(TRUNKS[art], key=lambda t: t[1])
    fixed = [t for i, t in enumerate(TRUNKS[art]) if i != SWAYER[art]]
    s = twig_strength(art, [t for t in fixed if t[1] <= hfoot])
    lay_twigs(art, back, warm, s)                 # behind their trunks: the branches leave from the trunks' edges
    for t in trunks:
        if t[1] <= hfoot:
            trunk(art, back, warm, t)
    # the nearer trunks: painted over black and over white to find their cover
    lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    low, hiw = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    near = [t for t in trunks if t[1] > hfoot]
    sn = twig_strength(art, [t for t in near if TRUNKS[art].index(t) != SWAYER[art]])
    for im, wm in ((lo, low), (hi, hiw)):
        lay_twigs(art, im, wm, sn)
        for t in near:
            trunk(art, im, wm, t)
    cover = np.clip(1 - (hi - lo).mean(axis=2) / 255.0, 0, 1)
    front = lo / np.maximum(cover, 1e-6)[..., None]
    frontw = low / np.maximum(cover, 1e-6)[..., None]
    _STILL[art] = (back, warm, front, frontw, cover)
    return _STILL[art]


def sway(p):
    """The breeze's push at pose p, in px at the tips: a few small swings, on the beat."""
    q = p - BREEZE[0]
    seq = [0.0, 0.5, 1.0, 0.5, 1.0, 0.5, 0.0]
    return seq[q] if 0 <= q < len(seq) else 0.0


def frame_at(p, art):
    back, warm, front, frontw, cover = still(art)
    g = glow(p)
    k = (g * (1 - CALM))[..., None] if not art else g
    im = back + (warm - back) * k
    fr = front + (frontw - front) * k
    # the swaying tree's twigs, over the sky behind the near trunks
    t = TRUNKS[art][SWAYER[art]]
    push = sway(p)

    def dx_of(tt, y):
        return push * max(0.0, min(1.0, (40.0 - y) / 40.0)) ** 1.5 * 1.4
    s = twig_strength(art, [t], dx_of)
    tw = im.copy()
    lay_twigs(art, tw, None, s)
    tww = im.copy()
    lay_twigs(art, None, tww, s)
    im = tw + (tww - tw) * k
    sprinkle(art, im, p)
    leaf(art, im, p)
    hare(art, im, p)
    im = im + (fr - im) * cover[..., None]
    leaves(art, im, None)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'grove')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'high blue': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
