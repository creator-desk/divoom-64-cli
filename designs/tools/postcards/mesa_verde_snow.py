"""mesa-verde-snow: Mesa Verde, a design of the Colorado series.

The picture. Late afternoon at the end of winter on Mesa Verde, looking across a canyon at its far wall. A long,
shallow recess is hollowed into the buff sandstone cliff under an overhang: a lens much wider than tall that runs on
past both edges of the picture. The cliff above overhangs it, so its upper edge is a long, gently curved lip of stone
lit by the sun, with a dark band of shadow under it, and its back wall recedes in deep cool shade. Its floor is a flat
ledge, and on it, sheltered, stands an empty village of small stone rooms: tan masonry blocks in three tiers along
the floor's length, a round tower and a taller square tower rising toward the dark roof, and small plain dark
openings of unlike sizes, staggered in height, with one T-shaped doorway. The architecture only: no people and no
figures. Snow lies on the room tops, the floor ledge, short ledges of the cliff and the mesa's uneven top with its
rounded pinyon and juniper. Below the ledge a snowy slope of rounded dark juniper bushes, thinning downhill, breaks
over a slanting brink into the canyon, whose far wall lies in shade. The late sun comes from the left; the sky is the
deep blue of high altitude. No signs, no lettering.

Something alive. A raven glides across the canyon in front of the cliff from the left, banks, calls once with its
beak open, and glides on out at the right, its shadow sliding over the sunlit cliff beside it. Fine snow sifts off the
alcove's rim and drifts down in front of the dark roof. The sunlight on the cliff warms to a deeper rose-gold and
eases back. A little snow slides off one rooftop and drops to the floor, and the roof's snow builds up again.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the quiet village in its alcove in warm light. The light
warms and eases back (GLOW_RISE, GLOW_FALL); the raven crosses (RAVEN), banking and calling (BANK, CALL); snow sifts
off the rim (SIFT); the snow slides off the roof (SLIDE) and builds up again. Then everything is as in frame 0. The
raven is the Colorado series' set of fixed hand-drawn sprites (a V seen a little from below, a shallow glide, a call
with the beak open), never rotated, as in the Yukon series.

Materials. The Colorado series' ramps and helpers (co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice,
warm_snow(), sun_snow()), as in maroon_bells_snow.py, and this picture's own:

    co_mesa_stone     Cliff House sandstone in the sun: deep plum-brown, tan, buff, a pale cream
    co_mesa_shade     the same sandstone in the alcove's cool shadow: near-black violet, plum-brown, a dusty mauve
    co_mesa_masonry   the rooms' laid stone: warm grey-brown in shade, grey-tan, a pale buff in the sun
    co_mesa_juniper   juniper and pinyon: near-black green, deep olive-green, a dusty lit green
    co_mesa_raven     the raven: blue-black and a glossy charcoal

The cliff, the alcove and the slope are drawn once in a frame of their own (art-space, `cliff_at`) and sampled
through each version's placement (PLACE); the rooms, trees and junipers are crisp blocks placed through the same
placement, so the face's smaller village keeps its rooms, towers and doorways.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. The mesa top
lies at row 28 under them and the alcove below; every change eases to nothing at x 10-54 above row 28 (calm_zone), and
the raven crosses below row 28 there, along the cliff above the alcove. The art version shows the cliff larger, the
mesa top high under a narrow band of sky.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'mesa-verde-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Mesa Verde", "category": "nature",
        "description": "Empty stone cliff dwellings sit in a great sandstone alcove at Mesa Verde, dusted with snow "
                       "in the late sun, as a raven glides past. #colorado #mesaverde #pixelart"}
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
    # Cliff House sandstone in the sun: deep plum-brown, tan, buff, a pale cream
    'co_mesa_stone': pk.make_ramp(['#2A1626', '#4E2E36', '#7A4C44', '#A26E52', '#C2905E', '#D8AE72', '#EAC88E',
                                   '#F8E2B6']),
    # the sandstone in the alcove's cool shadow: near-black violet, plum-brown, a dusty mauve
    'co_mesa_shade': pk.make_ramp(['#0E0818', '#1C1026', '#2C1A32', '#3E263C', '#543446', '#6C4650', '#865C5E',
                                   '#A2766E']),
    # the rooms' laid stone: warm grey-brown in shade, grey-tan, a pale buff in the sun
    'co_mesa_masonry': pk.make_ramp(['#2A1E2A', '#45343C', '#64504E', '#866C62', '#A88A74', '#C6A888', '#DEC4A0',
                                     '#F2DEBC']),
    # juniper and pinyon: near-black green, deep olive-green, a dusty lit green
    'co_mesa_juniper': pk.make_ramp(['#08120E', '#0E1E18', '#162C20', '#203A28', '#2E4A30', '#425E3C',
                                     '#5A744C']),
    # the raven: blue-black and a glossy charcoal
    'co_mesa_raven': pk.make_ramp(['#08081A', '#14142A', '#24243A']),
})


def ramp(name, step):
    return pk.shade(name, step)


def vnoise(x, y, scale=4.0, seed=0):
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

# ---- the story, by pose (32 a loop)

GLOW_RISE, GLOW_FALL = (4, 12), (18, 27)       # the light on the cliff warms, holds and eases back
RAVEN = (6, 25)                                # the raven is in sight over these poses
BANK = (12, 14)                                # it banks, wings raised in a V
CALL = (14, 16)                                # and calls with its beak open
SIFT = 8                                       # fine snow sifts off the rim from this pose (twelve poses)
SLIDE = 17                                     # the roof's snow slides off from this pose


def env(p, rise, fall):
    return pk.hold(p, BEATS, rise, fall)


# ---- the placement of art-space in each version

FLOOR_A = 44.0                 # the alcove's floor, in art-space rows
# art-space (xa, ya) -> pixel: x = cx + (xa - cx) * sx, and y through a few (ya, y) knots, piecewise straight: the
# face keeps the mesa top under the date and draws the cliff above the alcove thinner, the alcove nearly full size
PLACE = {True: dict(cx=32.0, sx=1.0, sy=1.0, knots=[(-40.0, -40.0), (104.0, 104.0)]),
         False: dict(cx=32.0, sx=0.96, sy=0.84,
                     knots=[(-40.0, -16.0), (11.5, 28.4), (26.0, 34.8), (44.0, 52.4), (64.0, 64.6)])}


def to_px(art, xa, ya):
    pl = PLACE[art]
    ks = pl['knots']
    return pl['cx'] + (xa - pl['cx']) * pl['sx'], float(np.interp(ya, [k[0] for k in ks], [k[1] for k in ks]))


def to_art(art, x, y):
    pl = PLACE[art]
    ks = pl['knots']
    return pl['cx'] + (x - pl['cx']) / pl['sx'], float(np.interp(y, [k[1] for k in ks], [k[0] for k in ks]))


# ---- sky

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt lower, paler just over the mesa top."""
    if art:
        return [(0, ramp('co_sky', 1.3)), (5, ramp('co_sky', 2.0)), (10, ramp('co_sky', 2.8)),
                (14, ramp('co_sky', 3.4)), (63, ramp('co_sky', 3.4))]
    return [(0, ramp('co_sky', 1.2)), (10, ramp('co_sky', 1.9)), (20, ramp('co_sky', 2.6)),
            (26, ramp('co_sky', 3.1)), (30, ramp('co_sky', 3.6)), (63, ramp('co_sky', 3.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# ---- the cliff, drawn in art-space

def mesa_top(xa):
    """The mesa's top edge: uneven, with a few low rises and a broken step where the rim has weathered back."""
    k = math.floor((xa + 40) / 9.0)
    step = 0.9 * (noise(k, 0, 12) - 0.5)
    return 11.6 + 1.6 * (vnoise(xa, 0, 9.0, 11) - 0.5) + step + 0.4 * (vnoise(xa, 1, 2.5, 18) - 0.5)


ARCH_C, ARCH_HW, ARCH_HW_R, ARCH_H = 28.0, 46.0, 48.0, 16.5


def arch_top(xa):
    """The overhang's lip (art-space row) at column xa, or None outside the alcove: a long, gently curved line, higher
    toward the left and falling slowly to the right, so that the recess is a wide, shallow lens, much wider than tall,
    running on past both edges of the picture under the cliff."""
    u = (xa - ARCH_C) / (ARCH_HW if xa < ARCH_C else ARCH_HW_R)
    if abs(u) >= 1:
        return None
    top = FLOOR_A - ARCH_H * (1 - abs(u) ** 3.6)
    top += 0.5 * (vnoise(xa, 0, 3.0, 16) - 0.5) * min(1.0, 4 * (1 - abs(u)))
    return top if top < FLOOR_A - 0.6 else None


def roof_depth(xa):
    """How many rows of the overhang's dark underside show below its lip: the shadow band, deepest in the middle."""
    u = (xa - ARCH_C) / ARCH_HW
    return 1.6 + 3.0 * max(0.0, 1 - u * u) + 0.8 * (vnoise(xa, 1, 5.0, 14) - 0.5)


def shade_line(xa):
    """Inside the alcove the low sun reaches below this row: the front rooms are lit, the roof and back in shade."""
    return 35.5 + 0.04 * (xa - 32) + 1.4 * (vnoise(xa, 2, 6.0, 41) - 0.5)


LEDGE_FRONT = 47.0             # the floor ledge's front face runs from the floor down to here


def canyon_edge(xa):
    """Where the slope under the ledge breaks over into the canyon, which drops away at a slant: high on the right,
    low on the left."""
    return 63.5 - 0.2 * xa + 0.9 * (vnoise(xa, 5, 4.0, 19) - 0.5)


# snow on the cliff's ledges above the alcove: (row, thickness, length of its pieces, how broken, seed)
LEDGES = [(16.8, 1.4, 6.0, 0.55, 51), (21.6, 1.2, 4.5, 0.62, 53)]


def stone_colours(xa, ya):
    """Sunlit sandstone: buff and tan in level beds, long dark streaks of desert varnish hanging from the rim and
    the ledges, a little pinker toward the top. Returns (the late sun's colour, the deeper rose-gold of the warmest
    light)."""
    tone = vnoise(xa, ya, 5.0, 21) - 0.5 + 0.4 * (vnoise(xa * 0.35, ya * 1.6, 2.0, 22) - 0.5)
    bed = math.sin(ya * 1.1 + 2.2 * vnoise(xa, 0, 11.0, 23))
    seam = smoothstep((bed - 0.8) / 0.2)
    step = 4.8 + 0.8 * tone - 0.8 * seam
    col = vnoise(xa, 0, 1.6, 24)
    length = 4 + 14 * vnoise(xa, 1, 2.0, 25)
    streak = smoothstep((col - 0.7) / 0.08) * (1 - smoothstep((ya - 12 - length) / 3.0))
    step -= 1.9 * streak
    up = 1 - smoothstep((ya - 12) / 34.0)
    base = mix(ramp('co_mesa_stone', step), ramp('co_alpenglow', 4.6), 0.12 + 0.1 * up)
    warm = mix(ramp('co_mesa_stone', step + 0.4), ramp('co_alpenglow', 4.0), 0.3 + 0.1 * up)
    return base, warm


def ledge_snow(xa, ya, rows):
    """How much snow lies on the cliff's ledges at a point: short, thick, broken patches."""
    snow = 0.0
    for sy, th, ln, thr, sd in rows:
        d = ya - sy - 0.6 * (vnoise(xa, sd, 6.0, sd) - 0.5)
        if abs(d) > 2.5:
            continue
        piece = vnoise(xa, sd, ln, sd + 1)
        on = smoothstep((piece - thr) / 0.06)
        w = th * (0.6 + 0.7 * vnoise(xa, sd, 3.0, sd + 2)) * on
        snow = max(snow, smoothstep((w / 2 - abs(d)) / 0.35 + 0.5))
    return snow


def cliff_at(xa, ya):
    """The scene at an art-space point, or None in the sky: (frame-0 colour, warm-light colour, how much the light
    change reaches it 0..1, whether a shadow may fall on it 0..1)."""
    top = mesa_top(xa)
    if ya < top:
        return None
    if ya < top + 1.3:                                       # the snowy mesa top, seen edge on
        t = 0.62 + 0.2 * (vnoise(xa, 0, 4.0, 31) - 0.5)
        return sun_snow(t), warm_snow(0.72), 0.7, 0.0
    at = arch_top(xa)
    if at is not None and at <= ya < FLOOR_A:
        return alcove_at(xa, ya, at)
    if ya < FLOOR_A:                                         # the cliff face above and beside the alcove
        base, warm = stone_colours(xa, ya)
        s = ledge_snow(xa, ya, LEDGES)
        if ya < top + 2.4:
            s = max(s, smoothstep((top + 2.4 - ya) / 0.8))    # the rim's snowy brow
        if s > 0:
            base = mix(base, sun_snow(0.7), s)
            warm = mix(warm, warm_snow(0.75), s)
        under = ledge_snow(xa, ya - 1.2, LEDGES) * (1 - s)    # each snow patch's ledge shades the rock under it
        base = mix(base, ramp('co_mesa_stone', 3.0), 0.45 * under)
        warm = mix(warm, ramp('co_mesa_stone', 3.2), 0.45 * under)
        if at is None:
            nearest = min(abs(xa - (ARCH_C - ARCH_HW)), abs(xa - (ARCH_C + ARCH_HW_R)))
            lip = smoothstep((2.0 - nearest) / 1.5) * smoothstep((ya - FLOOR_A + 6) / 3)
        else:
            # the overhang's lip, its front face catching the sun: a slab thickest in the middle, broken in places
            u = abs(xa - ARCH_C) / (ARCH_HW if xa < ARCH_C else ARCH_HW_R)
            thick = 2.6 - 1.6 * u + 0.8 * (vnoise(xa, 6, 4.0, 26) - 0.5)
            lip = smoothstep((thick - (at - ya)) / 1.2) * (0.55 + 0.45 * smoothstep((vnoise(xa, 7, 3.0, 27) - 0.3) / 0.3))
            lip *= 1 - 0.6 * smoothstep((u - 0.6) / 0.3)
        base = mix(base, ramp('co_mesa_stone', 6.6), 0.75 * lip)
        warm = mix(warm, mix(ramp('co_mesa_stone', 6.8), ramp('co_alpenglow', 5.0), 0.3), 0.75 * lip)
        return base, warm, 1.0, 1.0 - s
    if ya < FLOOR_A + 1.1:                                   # the flat floor ledge's top, under snow in pieces
        if vnoise(xa, 0, 2.5, 34) > 0.28:
            t = 0.55 + 0.25 * (vnoise(xa, 0, 3.0, 32) - 0.5)
            return sun_snow(t), warm_snow(0.65), 0.6, 0.0
    if ya < LEDGE_FRONT:                                     # the ledge's front face, lit, a dark line under it
        base, warm = stone_colours(xa, ya)
        base = mix(base, ramp('co_mesa_stone', 6.0), 0.4)
        warm = mix(warm, ramp('co_mesa_stone', 6.3), 0.4)
        return base, warm, 0.9, 0.0
    edge = canyon_edge(xa)
    if ya < edge:
        return slope_at(xa, ya, edge)
    return canyon_at(xa, ya, edge)


def slope_at(xa, ya, edge):
    """The slope under the ledge, falling toward the canyon: snow, sunlit cream on the left, bluer on the right and
    toward the edge, a band of shadow right under the ledge, and a few long soft drifts slanting down it (the
    junipers stand on it, drawn after)."""
    d = ya - LEDGE_FRONT
    shade = 0.65 * smoothstep((xa - 16) / 34.0) + 0.3 * smoothstep((ya - edge + 6) / 6)
    t = 0.5 + 0.2 * (vnoise(xa, ya, 5.0, 33) - 0.5)
    c, w = sun_snow(t), warm_snow(0.6)
    blue = ramp('co_snow', 5.4)
    c, w = mix(c, blue, shade), mix(w, blue, shade)
    drift = smoothstep((vnoise(xa * 0.45 + ya * 0.6, ya * 1.6, 3.0, 95) - 0.62) / 0.12)
    c, w = mix(c, ramp('co_snow', 6.4), 0.3 * drift), mix(w, ramp('co_snow', 6.4), 0.3 * drift)
    under = smoothstep((1.6 - d) / 1.2)                      # the ledge's shadow on the snow just under it
    c, w = mix(c, ramp('co_snow', 3.6), 0.7 * under), mix(w, ramp('co_snow', 3.6), 0.7 * under)
    if ya > edge - 1.0:                                      # the snowy brink, lit
        c, w = mix(c, sun_snow(0.7), 0.6), mix(w, warm_snow(0.7), 0.6)
    return c, w, 0.6 * (1 - shade) * (1 - under), 0.0


def canyon_at(xa, ya, edge):
    """Below the brink the canyon drops away: its far wall in deep cool shade, level beds of sandstone in blue-mauve
    with a few snowy ledges, hazier and bluer the deeper it goes."""
    d = ya - edge
    bed = math.sin(ya * 1.3 + 1.6 * vnoise(xa, 0, 10.0, 96))
    step = 3.2 + 0.6 * (vnoise(xa, ya, 4.0, 97) - 0.5) - 0.5 * smoothstep((bed - 0.7) / 0.3)
    step = 4.2 + 0.9 * (vnoise(xa, ya, 4.0, 97) - 0.5) - 1.2 * smoothstep((bed - 0.6) / 0.3)
    c = mix(ramp('co_mesa_shade', step), ramp('co_snow', 3.0), 0.12 + 0.02 * d)
    s = smoothstep((-0.75 - bed) / 0.2) * smoothstep((vnoise(xa, ya, 3.0, 98) - 0.45) / 0.1)
    c = mix(c, ramp('co_snow', 5.6), 0.75 * s)
    if d < 1.0:
        c = mix(c, ramp('co_snow', 2.0), 0.6)                # the brink's shadow on the wall below
    return c, c, 0.0, 0.0


def alcove_at(xa, ya, at):
    """Inside the alcove: the overhang's dark underside just below its lip, then the back wall receding in deep
    cool shade, a little lighter low down where the light off the snow reaches it, and the low sun on its foot."""
    d = ya - at
    T = roof_depth(xa)
    if d < T:
        c = ramp('co_mesa_shade', 0.7 + 0.6 * (d / T) + 0.3 * (vnoise(xa * 0.5, d * 2, 2.0, 36) - 0.5))
        return c, c, 0.0, 0.0
    low = smoothstep((ya - (at + T)) / max(4.0, FLOOR_A - at - T))
    c = ramp('co_mesa_shade', 1.6 + 1.6 * low + 0.6 * (vnoise(xa, ya, 3.0, 35) - 0.5))
    lit = smoothstep((ya - shade_line(xa)) / 1.5 + 0.5)
    base = mix(c, ramp('co_mesa_stone', 4.0), 0.55 * lit)
    warm = mix(c, ramp('co_mesa_stone', 4.4), 0.55 * lit)
    return base, warm, 0.4 * lit, 0.0


# ---- the static picture, sampled through each version's placement

SS = 3


def cliff_layer(art):
    """The cliff in one version: frame-0 and warm-light images, coverage over the sky, light-change weight and
    shadow weight."""
    base, warm = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    cov, sunw, shw = (np.zeros((N, N)) for _ in range(3))
    for y in range(N):
        for x in range(N):
            acc = [np.zeros(3), np.zeros(3)]
            hit, sw, hw = 0, 0.0, 0.0
            for j in range(SS):
                for i in range(SS):
                    xa, ya = to_art(art, x + (i + 0.5) / SS, y + (j + 0.5) / SS)
                    cell = cliff_at(xa, ya)
                    if cell is None:
                        continue
                    hit += 1
                    acc[0] += arr(cell[0])
                    acc[1] += arr(cell[1])
                    sw += cell[2]
                    hw += cell[3]
            if hit:
                base[y, x], warm[y, x] = acc[0] / hit, acc[1] / hit
                cov[y, x] = hit / SS / SS
                sunw[y, x], shw[y, x] = sw / hit, hw / hit
    return base, warm, cov, sunw, shw


# ---- crisp things placed through the placement: rooms, trees, junipers

def px_box(art, x0, y0, x1, y1):
    """An art-space box (inclusive pixel columns and rows) in a version's pixels, edges rounded so neighbours stay
    neighbours."""
    a, b = to_px(art, x0, y0)
    c, d = to_px(art, x1 + 1, y1 + 1)
    return int(round(a)), int(round(b)), int(round(c)) - 1, int(round(d)) - 1


# the village on the alcove's flat floor, back to front in three tiers along its length: (name, x0, x1, top, base)
# in art-space, and its openings: (column from the left, row from the top, kind). Most openings are small plain
# dark rectangles of unlike sizes, staggered in height; one is a T-shaped doorway. kinds: 'win' 1x1, 'door' 1x2,
# 'tall' 1x3, 'wide' 2x2, 'big' 2x3, 'T' a 5 px lintel over a 2 px stem
ROOMS = [
    ('b1', 8, 15, 34, 39, [(5, 2, 'win')]),
    ('b2', 16, 21, 32, 39, [(2, 3, 'door')]),
    ('b3', 29, 36, 31, 39, [(1, 2, 'win')]),
    ('b4', 43, 50, 32, 39, [(5, 4, 'door')]),
    ('b5', 51, 55, 36, 39, []),
    ('m1', 5, 11, 37, 42, [(2, 2, 'door')]),
    ('m2', 12, 19, 35, 42, [(6, 1, 'tall')]),
    ('m3', 25, 31, 36, 42, [(4, 3, 'wide')]),
    ('m4', 34, 42, 35, 42, [(1, 3, 'door')]),
    ('m5', 47, 54, 36, 42, [(5, 3, 'door')]),
    ('m6', 55, 60, 39, 42, [(3, 1, 'win')]),
    ('f1', 7, 14, 40, 44, [(5, 1, 'door')]),
    ('f2', 15, 18, 41, 44, []),
    ('f3', 25, 32, 39, 44, [(2, 1, 'T')]),
    ('f4', 33, 36, 41, 44, []),
    ('f5', 43, 49, 40, 44, [(4, 1, 'wide')]),
    ('f6', 50, 54, 41, 44, []),
    ('f7', 55, 58, 42, 44, []),
]
# the round tower and the square tower: (x0, x1, top, base)
ROUND = (20, 24, 29, 44)
SQUARE = (38, 41, 28, 42)

OPENINGS = {'door': ['X', 'X'], 'tall': ['X', 'X', 'X'], 'win': ['X'], 'wide': ['XX', 'XX'],
            'big': ['XX', 'XX', 'XX'], 'T': ['XXXXX', 'XXXXX', '.XX..', '.XX..']}
SLIDE_ROOM = 'f1'


def row_scale(art, ya):
    """How many pixel rows one art-space row takes at art-space row ya in a version."""
    return to_px(art, 0, ya + 0.5)[1] - to_px(art, 0, ya - 0.5)[1]


def room_lit(art, x, y):
    xa, ya = to_art(art, x + 0.5, y + 0.5)
    return smoothstep((ya - shade_line(xa)) / 1.5 + 0.5)


def masonry(art, x, y, lit, side=False, seed=0):
    """The rooms' stone at a pixel: tan coursing in the sun, a warm grey-brown in the shade; a room's right side, turned
    from the low sun, a step darker. Returns (frame 0, warm light)."""
    tone = noise(x // 2 + seed, y, 61) - 0.5
    course = 0.25 * (y % 2)
    step = 3.2 + 3.0 * lit + 0.7 * tone - course - (1.6 if side else 0.0)
    c = ramp('co_mesa_masonry', step)
    shade = mix(c, ramp('co_snow', 2.6), 0.25 * (1 - lit))
    base = mix(shade, ramp('co_alpenglow', 5.0), 0.15 * lit)
    warm = mix(shade, ramp('co_alpenglow', 4.4), 0.28 * lit)
    return base, warm


def snow_cap(lit):
    return mix(ramp('co_snow', 6.6), sun_snow(0.75), lit), mix(ramp('co_snow', 6.6), warm_snow(0.8), lit)


def opening_colour(lit):
    return mix(ramp('co_mesa_shade', 0.4), ramp('co_mesa_shade', 1.0), lit)


ROOF_SNOW = {}      # the snow cap's pixels of the room the snow slides off, filled by village()


def village(base, warm, sunw, art):
    """The rooms back to front, then the towers in their places among them."""
    back = [r for r in ROOMS if r[0][0] == 'b']
    mid = [r for r in ROOMS if r[0][0] == 'm']
    front = [r for r in ROOMS if r[0][0] == 'f']
    order = back + [('round',)] + mid + [('square',)] + front
    for item in order:
        if item[0] == 'round':
            round_tower(base, warm, sunw, art)
            continue
        if item[0] == 'square':
            square_tower(base, warm, sunw, art)
            continue
        name, x0, x1, top, bot, opens = item
        px0, py0, px1, py1 = px_box(art, x0, top, x1, bot - 1)
        for y in range(py0, py1 + 1):
            for x in range(px0, px1 + 1):
                lit = room_lit(art, x, y)
                if y == py0:
                    c, w = snow_cap(lit)
                    if name == SLIDE_ROOM:
                        ROOF_SNOW.setdefault(art, []).append((x, y))
                else:
                    c, w = masonry(art, x, y, lit, side=(x == px1 and x1 - x0 > 3), seed=x0)
                if y == py0 + 1:                               # the snow's shadow along the roof's edge
                    c, w = mix(c, ramp('co_mesa_masonry', 1.5), 0.3), mix(w, ramp('co_mesa_masonry', 1.5), 0.3)
                base[y, x], warm[y, x] = arr(c), arr(w)
                sunw[y, x] = 0.7 * lit
        for ox, oy, kind in opens:
            gx = px0 + int(round(ox * PLACE[art]['sx']))
            gy = py0 + max(1, int(round(oy * row_scale(art, top))))
            pat = OPENINGS[kind]
            for j, row in enumerate(pat):
                for i, ch in enumerate(row):
                    x, y = gx + i - (1 if kind == 'T' else 0), gy + j
                    if ch == 'X' and px0 <= x < px1 and py0 < y <= py1:
                        c = opening_colour(room_lit(art, x, y))
                        base[y, x], warm[y, x] = arr(c), arr(c)
                        sunw[y, x] = 0.0


def round_tower(base, warm, sunw, art):
    """The round tower: a cylinder lit from the left, shading round to the right, a rounded snowy top and one small
    window high on its lit side."""
    x0, x1, top, bot = ROUND
    px0, py0, px1, py1 = px_box(art, x0, top, x1, bot - 1)
    w = px1 - px0 + 1
    for y in range(py0, py1 + 1):
        for x in range(px0, px1 + 1):
            u = (x - px0 + 0.5) / w                               # 0 at the left .. 1 at the right
            if y == py0 and (x == px0 or x == px1):
                continue                                          # the rounded top
            lit = room_lit(art, x, y)
            turn = 1.0 - 1.4 * max(0.0, u - 0.35) - 0.4 * max(0.0, 0.2 - u)
            if y == py0 or (y == py0 + 1 and (x == px0 or x == px1)):
                c, ww = snow_cap(lit * max(0.2, turn))
            else:
                c, ww = masonry(art, x, y, lit * max(0.0, turn), seed=x0)
                c = mix(c, ramp('co_mesa_masonry', 2.0 + 4.6 * max(0.0, turn) * lit), 0.5)
                ww = mix(ww, ramp('co_mesa_masonry', 2.0 + 4.6 * max(0.0, turn) * lit), 0.5)
            base[y, x], warm[y, x] = arr(c), arr(ww)
            sunw[y, x] = 0.7 * lit * max(0.0, turn)
    gx, gy = px0 + 1, py0 + max(2, int(round(5 * row_scale(art, top))))
    c = opening_colour(0.5)
    base[gy, gx], warm[gy, gx], sunw[gy, gx] = arr(c), arr(c), 0.0


def square_tower(base, warm, sunw, art):
    """The square tower, the tallest building: a lit front, its right side a step darker, a snowy top, and two
    small windows at unlike heights on unlike columns."""
    x0, x1, top, bot = SQUARE
    px0, py0, px1, py1 = px_box(art, x0, top, x1, bot - 1)
    for y in range(py0, py1 + 1):
        for x in range(px0, px1 + 1):
            lit = room_lit(art, x, y)
            lit = max(lit, 0.55)                                  # it stands out into the light
            if y == py0:
                c, w = snow_cap(lit if x < px1 else 0.2)
            else:
                c, w = masonry(art, x, y, lit, side=(x == px1), seed=x0)
            base[y, x], warm[y, x] = arr(c), arr(w)
            sunw[y, x] = 0.7 * lit * (x < px1)
    for ox, oy in ((1, 3), (2, 9)):
        gx, gy = px0 + int(round(ox * PLACE[art]['sx'])), py0 + int(round(oy * row_scale(art, top)))
        if px0 <= gx < px1 and py0 < gy <= py1:
            c = opening_colour(0.5)
            base[gy, gx], warm[gy, gx], sunw[gy, gx] = arr(c), arr(c), 0.0


# bush profiles: the height of each column, left to right, by width. Every one is a solid mound wider than tall whose
# top row is at least two pixels wide and whose sides step down a row at a time, so no pixel sticks out as an arm:
# no plus, cross, T, L, letter or number shapes
BUSHES = {4: [(2, 3, 3, 2), (1, 2, 2, 2)],
          5: [(2, 3, 3, 3, 2), (1, 2, 3, 3, 2)],
          6: [(2, 3, 4, 4, 3, 2), (1, 2, 3, 3, 3, 2)],
          7: [(2, 3, 3, 4, 4, 3, 2), (1, 2, 3, 3, 3, 2, 2)],
          8: [(2, 3, 4, 4, 4, 3, 3, 2), (2, 2, 3, 4, 4, 3, 2, 1)]}


def bush_pixels(cx, fy, width, seed):
    """A bush's pixels from BUSHES, its bottom flat on the ground at row fy, mirrored at random:
    {(x, y): (how far down it 0..1, across it -1..1)}."""
    rnd = random.Random(seed)
    prof = list(rnd.choice(BUSHES[width]))
    if rnd.random() < 0.5:
        prof = prof[::-1]
    top = max(prof)
    x0 = int(round(cx - width / 2))
    base = int(round(fy)) - 1
    out = {}
    for i, h in enumerate(prof):
        for k in range(h):
            out[(x0 + i, base - k)] = (1 - (k + 0.5) / top, (i + 0.5) / width * 2 - 1)
    return out


def juniper(base, warm, sunw, art, xa, ya, size, seed, sun=1.0, clip=None):
    """A juniper or pinyon with its foot at art-space (xa, ya): a solid, rounded, dark bush (bush_pixels), lit a
    little on its left and darkest at its foot, with a short cushion of snow along the sunward part of its top."""
    rnd = random.Random(seed)
    fx, fy = to_px(art, xa, ya)
    k = PLACE[art]['sx']
    width = max(4, min(8, int(round(2 * size * rnd.uniform(1.0, 1.25) * k))))
    pix = bush_pixels(fx, fy, width, seed)
    tops = {}
    for (x, y) in pix:
        tops[x] = min(tops.get(x, 99), y)
    xs = sorted(tops)
    snow_cols = set(xs[:max(2, int(len(xs) * 0.55))]) if width > 4 else set()
    for (x, y), (dep, side) in pix.items():
        if not (0 <= x < N and 0 <= y < N) or (clip is not None and not clip(x, y)):
            continue
        lit = max(0.0, 0.4 - side) * (1 - dep)
        step = 1.6 + 2.4 * sun * lit + 0.6 * (noise(x, y, seed) - 0.5) - 0.7 * dep
        c = ramp('co_mesa_juniper', step)
        c = mix(c, ramp('co_snow', 1.6), 0.3 * (1 - sun))
        w, sw = c, 0.0
        if y == tops[x] and x in snow_cols:
            s = sun * smoothstep((0.6 - side) / 1.0)
            c = mix(ramp('co_snow', 6.2), sun_snow(0.74), s)
            w = mix(ramp('co_snow', 6.2), warm_snow(0.75), s)
            sw = 0.5 * s
        base[y, x], warm[y, x] = arr(c), arr(w)
        sunw[y, x] = sw


def bush_shadow(base, warm, art, xa, ya, size, shade):
    """A bush's blue shadow on the snow, cast to the right by the low sun: a short low smear from its foot."""
    fx, fy = to_px(art, xa, ya)
    y = int(round(fy)) - 1
    ln = 1.5 * size * PLACE[art]['sx']
    for x in range(int(round(fx)), int(round(fx + ln)) + 2):
        if 0 <= x < N and 0 <= y < N:
            xa2, ya2 = to_art(art, x + 0.5, y + 0.5)
            if not (LEDGE_FRONT < ya2 < canyon_edge(xa2) - 1):
                continue
            a = 0.45 * max(0.0, 1 - (x - fx) / (ln + 1)) * (1 - shade)
            c = arr(ramp('co_snow', 4.6))
            base[y, x] += (c - base[y, x]) * a
            warm[y, x] += (c - warm[y, x]) * a


def _mesa_trees():
    """The mesa top's pinyon and juniper: rounded bushes of unlike size along the uneven edge, in loose clumps with
    gaps between: (xa, size, seed)."""
    rnd = random.Random(611)
    out, xa = [], -10.0
    while xa < 74:
        if vnoise(xa, 0, 6.0, 612) > 0.3:
            out.append((xa, rnd.uniform(1.1, 2.6), rnd.randint(0, 9999)))
        xa += rnd.uniform(2.2, 4.6)
    return out


def _slope_trees():
    """The slope's junipers: irregular rounded dark bushes of unlike size, thinning toward the canyon's brink, a few
    on the brink itself: (xa, ya of the foot, size, seed)."""
    rnd = random.Random(808)
    out = []
    for _ in range(400):
        xa, ya = rnd.uniform(-9, 73), rnd.uniform(LEDGE_FRONT + 2.5, 66)
        edge = canyon_edge(xa)
        if ya > edge - 0.5:
            continue
        t = (ya - LEDGE_FRONT) / max(1.0, edge - LEDGE_FRONT)
        if rnd.random() > 0.8 * (1 - 0.6 * t):
            continue
        size = rnd.uniform(1.4, 3.0) * (0.8 + 0.4 * t)
        if all(math.hypot(xa - a, (ya - b) * 1.6) > 1.3 * (size + s) for a, b, s, _ in out):
            out.append((xa, ya, size, rnd.randint(0, 9999)))
        if len(out) >= 30:
            break
    return out


MESA_TREES = _mesa_trees()
SLOPE_TREES = _slope_trees()


def trees(base, warm, sunw, art):
    clip = None
    if not art:
        clip = lambda x, y: y >= 26 or x <= 9 or x >= 55          # noqa: E731
    for xa, size, sd in MESA_TREES:
        px = to_px(art, xa, 0)[0]
        if not art and 8 < px < 56:
            size = min(size, 1.4)                                   # low on the face, under the date
        juniper(base, warm, sunw, art, xa, mesa_top(xa) + 0.9, size, 400 + sd, sun=1.0, clip=clip)
    for n, (xa, ya, size, sd) in enumerate(sorted(SLOPE_TREES, key=lambda t: t[1])):
        if not art and (size < 1.9 or n % 2):
            continue                                                # the face's shallower slope holds fewer
        shade = 0.55 * smoothstep((xa - 24) / 34.0)
        bush_shadow(base, warm, art, xa, ya, size, shade)
        juniper(base, warm, sunw, art, xa, ya, size, 500 + sd, sun=1 - shade)


# ---- the backdrop: everything that never moves, in frame 0's light and in the warm light

_BACK = {}


def backdrop(art):
    if art in _BACK:
        return _BACK[art]
    sky = np.zeros((N, N, 3))
    for y in range(N):
        sky[y, :] = arr(sky_colour(art, y))
    cb, cw, cov, sunw, shw = cliff_layer(art)
    base = sky + (cb - sky) * cov[..., None]
    warm = sky + (cw - sky) * cov[..., None]
    sunw = sunw * cov
    shw = shw * cov
    village(base, warm, sunw, art)
    trees(base, warm, sunw, art)
    if not art:
        sunw = sunw * (1 - CALM)
    _BACK[art] = (base, warm, sunw, shw)
    return _BACK[art]


# ---- the raven: the series' hand-drawn sprites, facing right, never rotated

RAVEN_SPRITES = {
    'up': ['K......K.',
           '.K....KK.',
           '.KK..KK..',
           '..KKKKKBB',
           '..KKK....'],
    'down': ['.........',
             'KK.....KK',
             '.KKK.KKK.',
             '..KKKKKBB',
             '..KK.....'],
    'call': ['..........',
             'KK.....KK.',
             '.KKK.KKK.B',
             '..KKKKKKB.',
             '..KK....B.'],
}
RAVEN_COL = {'K': ramp('co_mesa_raven', 0.0), 'B': ramp('co_mesa_raven', 1.6)}


def raven_pose(p):
    if CALL[0] <= p < CALL[1]:
        return 'call'
    if BANK[0] <= p < BANK[1] or p == CALL[1]:
        return 'up'
    return 'down'


def raven_at(p, art):
    """The raven's sprite top-left at pose p, or None out of sight: it glides in from the left along the cliff above
    the alcove, dips a little as it banks and calls, and glides on out at the right."""
    q = (p - RAVEN[0]) / (RAVEN[1] - RAVEN[0])
    if not 0 <= q <= 1:
        return None
    x = -11 + 86 * q
    if art:
        y = 16.0 + 2.0 * math.sin(math.pi * q) - 1.0 * q
    else:
        y = 28.4 + 0.6 * math.sin(math.pi * q)
    return int(round(x)), int(round(y))


def raven(im, p, art):
    at = raven_at(p, art)
    if at is None:
        return
    x0, y0 = at
    for j, row in enumerate(RAVEN_SPRITES[raven_pose(p)]):
        for i, ch in enumerate(row):
            if ch in RAVEN_COL:
                put(im, x0 + i, y0 + j, RAVEN_COL[ch])


SHADOW_OFF = {True: (6, 4), False: (5, 3)}


def raven_shadow(im, p, art, shw):
    """The raven's shadow on the sunlit cliff beside it: its own shape, cast to the right and down by the low sun,
    blurred, darkening the stone toward a cool plum. It falls only on the sunlit sandstone."""
    at = raven_at(p, art)
    if at is None:
        return
    x0, y0 = at
    ox, oy = SHADOW_OFF[art]
    rows = RAVEN_SPRITES['down' if raven_pose(p) == 'call' else raven_pose(p)]
    shape = np.zeros((len(rows) + 2, len(rows[0]) + 2))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in RAVEN_COL:
                shape[j + 1, i + 1] = 1.0
    soft = shape.copy()
    soft[1:-1, 1:-1] = (shape[1:-1, 1:-1] * 4 + shape[:-2, 1:-1] + shape[2:, 1:-1] + shape[1:-1, :-2]
                        + shape[1:-1, 2:]) / 8.0
    deep = arr(mix(ramp('co_mesa_shade', 3.4), ramp('co_snow', 2.6), 0.35))
    for j in range(soft.shape[0]):
        for i in range(soft.shape[1]):
            x, y = x0 + ox + i - 1, y0 + oy + j - 1
            if not (0 <= x < N and 0 <= y < N):
                continue
            a = round(min(1.0, soft[j, i] * 1.6) * 4) / 4 * 0.5 * shw[y, x]
            if not art:
                a *= 1 - CALM[y, x]
            if a > 0:
                im[y, x] = im[y, x] * (1 - a) + (im[y, x] * 0.35 + deep * 0.65) * a


# ---- fine snow sifting off the rim

def _sift():
    rnd = random.Random(77)
    out = []
    for i in range(9):
        out.append((SIFT + i * 1.2 + rnd.uniform(0, 0.8), 33.0 + i * 1.5 + rnd.uniform(-0.6, 0.6),
                    rnd.uniform(0.9, 1.3), rnd.uniform(-0.25, 0.15)))
    return out


SIFTS = _sift()       # (start pose, art-space column on the rim, fall a pose, drift a pose)


def sift(im, p, art):
    """Fine snow sifting off the rim and drifting down in front of the dark roof, a grain or two at a time, each
    falling about a row a pose and fading as it goes; no grain relights a pixel soon after another leaves it."""
    for s0, xa, fall, drift in SIFTS:
        q = p - s0
        if not 0 <= q < 6:
            continue
        ya = arch_top(xa) + 0.6 + fall * q
        x, y = to_px(art, xa + drift * q, ya)
        a = 0.85 * (1 - q / 7.0)
        put(im, int(x), int(y), ramp('co_snow', 8.6), a)
        if q < 4:
            put(im, int(x), int(y) - 1, ramp('co_snow', 7.4), 0.35 * a)


# ---- the snow sliding off the roof

def slide(im, p, art):
    """A little snow slides off the left end of a front room's roof (f1), drops past its wall to the floor's snowy
    lip, and the roof's snow builds up again a pixel at a time."""
    cap = sorted(ROOF_SNOW[art])
    if not cap:
        return
    lump = cap[:3]
    q = p - SLIDE
    if q < 0:
        return
    # where the lump has gone from, the roof shows bare stone until the snow builds up again
    for j, (x, y) in enumerate(lump):
        if q < 6 + 2 * (2 - j):
            put(im, x, y, mix(ramp('co_mesa_masonry', 5.6), ramp('co_alpenglow', 5.0), 0.15))
    x0, y0 = lump[0]
    if q == 0:                                  # it slips a pixel to the left, over the edge
        for (x, y) in lump:
            put(im, x - 1, y, sun_snow(0.75))
    elif q == 1:                                # tipping off the edge
        for dx, dy in ((-2, 0), (-1, 0), (-2, 1)):
            put(im, x0 + dx, y0 + dy, sun_snow(0.72))
    elif q < 5:                                 # falling, a loose clump stretching as it goes
        yy = y0 + 1 + 2 * (q - 1)
        for dx, dy, a in ((-2, 0, 0.9), (-2, 1, 0.8), (-3, 1, 0.5), (-2, -1, 0.4)):
            put(im, x0 + dx, yy + dy, ramp("co_snow", 9.4), a)


# ---- one pose

def light(p):
    """The warm light's strength at pose p, in eighths: 0 at frame 0's late gold, 1 at the deepest rose-gold."""
    return round(env(p, GLOW_RISE, GLOW_FALL) * 8) / 8


def frame_at(p, art):
    base, warm, sunw, shw = backdrop(art)
    g = light(p)
    im = base + (warm - base) * (g * sunw)[..., None]
    raven_shadow(im, p, art, shw)
    sift(im, p, art)
    slide(im, p, art)
    raven(im, p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'village')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'high blue': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
