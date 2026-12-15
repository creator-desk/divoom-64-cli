"""mesa-verde-snow: Mesa Verde, a design of the Colorado series.

The picture. Late afternoon at the end of winter on Mesa Verde, looking across a canyon at its far wall. A great
alcove is hollowed into the buff sandstone cliff: a wide, shallow arch with an irregular rim, much broader than tall,
its overhanging roof curving dark above, and on its floor, sheltered under it, a village of small stone rooms. The
rooms are tan masonry blocks stacked in three uneven tiers that climb toward the back wall, with a round tower and a
taller square tower among them; small dark doorways and windows, some T-shaped, sit at unlike heights and spacings.
The dwellings are empty and quiet: the architecture only, no people and no figures. Snow lies on the room tops, on
the floor's front lip, on short ledges of the cliff, along the flat mesa top with its rounded pinyon and juniper,
and on the steep slope of snowy juniper that falls away below into the canyon. The late sun comes from the left:
the cliff face outside the alcove glows warm gold-pink and the front rooms catch it, while the roof and the back of
the alcove lie in cool shadow. The sky is the deep blue of high altitude. No signs, no lettering.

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
lies at row 27 under them and the alcove below; every change eases to nothing at x 10-54 above row 28 (calm_zone), and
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
# art-space (xa, ya) -> pixel: x = cx + (xa - cx) * sx, y = base - (FLOOR_A - ya) * sy
# art-space (xa, ya) -> pixel: x = cx + (xa - cx) * sx, and y through a few (ya, y) knots, piecewise straight: the
# face keeps the mesa top under the date and draws the cliff above the alcove thinner, the alcove nearly full size
PLACE = {True: dict(cx=32.0, sx=1.0, sy=1.0, knots=[(-40.0, -37.0), (9.0, 12.0), (44.0, 46.0), (64.0, 65.0)]),
         False: dict(cx=32.0, sx=0.9, sy=0.84,
                     knots=[(-40.0, -11.0), (9.0, 28.0), (20.0, 34.6), (44.0, 52.8), (64.0, 64.8)])}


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
    """The mesa's flat top: the skyline of the snowy ground (the trees stand on it)."""
    return 9.0 + 0.7 * (vnoise(xa, 0, 7.0, 11) - 0.5)


ARCH_C = 31.0
# the alcove's rim, left to right, (column, row) in art-space: a wide, shallow arch, much broader than tall, its
# top long and nearly level, the right end reaching further than the left; its edge broken where slabs of rock
# have fallen away, in short pieces with small steps between them
RIM = [(-2, 46.0), (0.5, 41.5), (2.0, 39.4), (3.0, 36.4), (5.5, 35.6), (6.6, 32.8), (9.5, 31.6), (10.8, 28.6),
       (13.5, 27.6), (14.6, 25.4), (17.5, 24.6), (18.6, 22.4), (22.5, 21.6), (24, 20.2), (28.5, 19.8),
       (30, 21.2), (33.5, 20.9), (35, 22.4), (39.5, 22.0), (41, 23.8), (44.5, 23.4), (45.8, 25.4), (49.5, 25.8),
       (50.6, 28.0), (53.5, 28.4), (54.6, 30.6), (57.5, 31.2), (58.6, 33.6), (61.5, 34.4), (62.6, 37.4),
       (64.5, 39.8), (66.5, 42.6), (68, 45.0)]


def arch_top(xa):
    """The alcove's rim at column xa (art-space row), or None outside it, with a little ragged noise."""
    if not RIM[0][0] <= xa <= RIM[-1][0]:
        return None
    for (x0, y0), (x1, y1) in zip(RIM, RIM[1:]):
        if x0 <= xa <= x1:
            top = y0 + (y1 - y0) * (xa - x0) / (x1 - x0)
            break
    if top >= FLOOR_A:
        return None
    return top + 0.4 * (vnoise(xa, 0, 1.5, 16) - 0.5)


def roof_depth(xa):
    """How many rows of the overhang's underside show below the rim: deep at the middle, thin at the ends."""
    u = (xa - ARCH_C) / 33.0
    return 2.0 + 6.5 * max(0.0, 1 - u * u) ** 1.2 + 1.0 * (vnoise(xa, 1, 5.0, 14) - 0.5)


def shade_line(xa):
    """Inside the alcove the low sun reaches below this row: the front rooms are lit, the roof and back in shade."""
    return 31.5 + 0.05 * (xa - 32) + 1.6 * (vnoise(xa, 2, 6.0, 41) - 0.5)


def ledge_bottom(xa):
    """Where the cliff's foot meets the snowy slope below the alcove's floor: the talus and its snow climb the foot
    unevenly, higher in a few broad tongues."""
    return 49.0 + 3.0 * (vnoise(xa, 3, 7.0, 15) - 0.5) + 1.0 * (vnoise(xa, 4, 2.5, 17) - 0.5)


# snow on the cliff's ledges: (row, thickness, length of its pieces, how broken, seed)
LEDGES = [(14.6, 1.4, 7.0, 0.58, 51), (27.0, 1.3, 4.5, 0.5, 53), (36.0, 1.3, 4.0, 0.5, 54)]


def stone_colours(xa, ya):
    """Sunlit sandstone: buff and tan in level beds, long dark streaks of desert varnish hanging from the rim and
    the ledges, a little pinker toward the top. Returns (the late sun's colour, the deeper rose-gold of the warmest
    light)."""
    tone = vnoise(xa, ya, 5.0, 21) - 0.5 + 0.4 * (vnoise(xa * 0.35, ya * 1.6, 2.0, 22) - 0.5)
    bed = math.sin(ya * 1.1 + 2.2 * vnoise(xa, 0, 11.0, 23))
    seam = smoothstep((bed - 0.8) / 0.2)
    step = 4.8 + 0.8 * tone - 0.8 * seam
    # varnish: streaks 1-2 px wide hanging down from the rim, each fading out at its own length
    col = vnoise(xa, 0, 1.6, 24)
    length = 6 + 26 * vnoise(xa, 1, 2.0, 25)
    streak = smoothstep((col - 0.7) / 0.08) * (1 - smoothstep((ya - 10 - length) / 4.0))
    step -= 1.9 * streak
    up = 1 - smoothstep((ya - 10) / 34.0)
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
    if ya < top + 1.5:                                       # the snowy mesa top, seen edge on
        t = 0.62 + 0.2 * (vnoise(xa, 0, 4.0, 31) - 0.5)
        return sun_snow(t), warm_snow(0.72), 0.7, 0.0
    at = arch_top(xa)
    if at is not None and at <= ya < FLOOR_A:
        return alcove_at(xa, ya, at)
    if at is not None and FLOOR_A <= ya < FLOOR_A + 1.2 and vnoise(xa, 0, 2.5, 34) > 0.3:
        t = 0.55 + 0.25 * (vnoise(xa, 0, 3.0, 32) - 0.5)       # the floor's front lip, under snow in pieces
        return sun_snow(t), warm_snow(0.65), 0.6, 0.0
    bot = ledge_bottom(xa)
    if ya < bot:                                             # the cliff face
        base, warm = stone_colours(xa, ya)
        if at is not None or RIM[0][0] - 1 < xa < RIM[-1][0] + 1:
            rows = LEDGES[:1]                    # no ledges inside the arch's span below its rim
        else:
            rows = LEDGES
        s = ledge_snow(xa, ya, rows)
        if ya < top + 2.6:
            s = max(s, smoothstep((top + 2.6 - ya) / 0.8))    # the rim's snowy brow
        if s > 0:
            base = mix(base, sun_snow(0.7), s)
            warm = mix(warm, warm_snow(0.75), s)
        if FLOOR_A <= ya and RIM[0][0] < xa < RIM[-1][0]:     # the floor's ledge shades the rock under it
            u = smoothstep((FLOOR_A + 2.6 - ya) / 1.6)
            base = mix(base, mix(ramp('co_mesa_stone', 3.4), ramp('co_snow', 2.4), 0.25), 0.55 * u)
            warm = mix(warm, mix(ramp('co_mesa_stone', 3.6), ramp('co_snow', 2.4), 0.25), 0.55 * u)
        # the ledge's own shadow just under each snow patch
        under = ledge_snow(xa, ya - 1.2, rows) * (1 - s)
        base = mix(base, ramp('co_mesa_stone', 3.0), 0.45 * under)
        warm = mix(warm, ramp('co_mesa_stone', 3.2), 0.45 * under)
        return base, warm, 1.0, 1.0 - s
    return slope_at(xa, ya, bot)


def slope_at(xa, ya, bot):
    """The slope: snow, sunlit cream on the left, falling into blue shade toward the canyon on the right and
    below, with a few long soft drifts slanting down it (the junipers stand on it, drawn after)."""
    d = ya - bot
    shade = smoothstep((xa - 30 + 2.0 * d) / 30.0) * 0.7 + 0.3 * smoothstep((d - 9) / 6)
    t = 0.6 + 0.2 * (vnoise(xa, ya, 5.0, 33) - 0.5) - 0.03 * d
    snow, swarm = sun_snow(t), warm_snow(0.6)
    blue = ramp('co_snow', 5.6 - 0.04 * d)
    c = mix(snow, blue, shade)
    w = mix(swarm, blue, shade)
    drift = smoothstep((vnoise(xa * 0.45 + ya * 0.5, ya * 1.6, 3.0, 95) - 0.62) / 0.12)
    c, w = mix(c, ramp('co_snow', 6.6), 0.35 * drift * (1 - shade)), mix(w, ramp('co_snow', 6.6), 0.35 * drift)
    if d < 1.2:                                              # the cliff's foot, a blue crease
        c = mix(c, ramp('co_snow', 5.0), 0.5)
        w = mix(w, ramp('co_snow', 5.0), 0.5)
    return c, w, 0.6 * (1 - shade), 0.0


def alcove_at(xa, ya, at):
    """Inside the alcove: the overhang's dark underside curving back from the rim, then the back wall, lighter low
    down where the light off the snow and the floor reaches it, and the low sun on its foot."""
    d = ya - at
    T = roof_depth(xa)
    if d < T:
        # the overhang's underside: lit a little by the snow below just inside the lip, darkening as it curves back
        k = d / T
        step = 3.0 - 2.2 * smoothstep(k / 0.8) + 0.3 * (vnoise(xa * 0.5, d * 2, 2.0, 36) - 0.5)
        step += 0.8 * smoothstep((abs(xa - ARCH_C) - 20) / 10.0)
        c = mix(ramp('co_mesa_shade', step), ramp('co_snow', 2.0), 0.15 * (1 - k))
        return c, c, 0.0, 0.0
    low = smoothstep((ya - (at + T)) / max(4.0, FLOOR_A - at - T))
    ends = smoothstep((abs(xa - ARCH_C) - 18) / 12.0)          # the ends of the alcove, open to the light
    c = ramp('co_mesa_shade', 2.2 + 2.0 * low + 1.6 * ends + 0.6 * (vnoise(xa, ya, 3.0, 35) - 0.5))
    lit = smoothstep((ya - shade_line(xa)) / 1.5 + 0.5)
    lit = max(lit, 0.8 * smoothstep((10 - xa) / 6.0))            # the low sun reaches into the left end
    base = mix(c, ramp('co_mesa_stone', 4.4), 0.6 * lit)
    warm = mix(c, ramp('co_mesa_stone', 4.8), 0.6 * lit)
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


# the village, back to front: (name, x0, x1, top, base) in art-space, and its openings: (column from the left, row
# from the top, kind). kinds: 'door' 1x2, 'tall' 1x3, 'win' 1x1, 'wide' 2x2, 'T' a T-shaped doorway
ROOMS = [
    # the back tier, against the back wall, partly in shade
    ('b1', 13, 19, 31, 38, [(1, 3, 'win')]),
    ('b2', 26, 33, 29, 38, []),
    ('b3', 43, 49, 31, 38, [(1, 4, 'win')]),
    ('b4', 34, 37, 32, 38, []),
    # the middle tier
    ('m1', 8, 13, 35, 41, [(3, 2, 'door')]),
    ('m2', 14, 21, 33, 41, [(5, 2, 'tall')]),
    ('m3', 27, 35, 33, 41, [(5, 1, 'T')]),
    ('m4', 42, 50, 33, 41, [(5, 2, 'T')]),
    ('m5', 51, 55, 35, 41, [(2, 4, 'win')]),
    # the front tier, low walls on the floor's lip
    ('f1', 10, 17, 39, 44, [(2, 1, 'door')]),
    ('f2', 18, 21, 41, 44, []),
    ('f3', 27, 33, 38, 44, [(1, 2, 'wide')]),
    ('f4', 34, 37, 40, 44, []),
    ('f5', 43, 48, 39, 44, [(1, 2, 'door')]),
    ('f6', 49, 53, 41, 44, []),
]
# the round tower and the square tower: (x0, x1, top, base)
ROUND = (22, 26, 26, 44)
SQUARE = (38, 41, 24, 41)

OPENINGS = {'door': ['X', 'X'], 'tall': ['X', 'X', 'X'], 'win': ['X'], 'wide': ['XX', 'XX'],
            'T': ['XXX', 'XXX', '.X.', '.X.']}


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
    order = ROOMS[:4] + [('round',)] + ROOMS[4:9] + [('square',)] + ROOMS[9:]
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
                    if name == 'f1':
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


# junipers and pinyon, hand-drawn: a low rounded crown, wider than tall, with a cushion of snow over its top lit on the
# sunward (left) side; never a cone, no trunk. w lit snow, W shaded snow, g lit green, G green, d dark green
JUNIPERS = {
    'xs': ['.ww.',
           'gGGd'],
    's': ['.wwW.',
          'gGGGd',
          '.Gdd.'],
    'm': ['..wwW..',
          '.wwgGW.',
          'gGGGGdd',
          '.GGGdd.'],
    'l': ['...wwW...',
          '.wwwgGWW.',
          'wgGGGGGdd',
          '.gGGGGddd',
          '..GGd.dd.'],
    'll': ['.ww...wW.',
           'wwgGwwGWd',
           'gGGGGGGdd',
           '.GGGdGGdd',
           '..dd..dd.'],
}


def juniper(base, warm, sunw, art, xa, ya, kind, flip, sun=1.0, clip=None):
    """A juniper or pinyon with its foot's middle at art-space (xa, ya), from JUNIPERS, mirrored by flip (the snow
    then stays on the sunward side: only the crown's outline is mirrored)."""
    rows = JUNIPERS[kind]
    if flip:
        rows = [r[::-1].replace('W', '#').replace('w', 'W').replace('#', 'w') for r in rows]
        rows = [r.replace('g', '%').replace('d', 'g').replace('%', 'd') for r in rows]
    fx, fy = to_px(art, xa, ya)
    x0, y0 = int(round(fx - len(rows[0]) / 2)), int(round(fy)) - len(rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, y0 + j
            if ch == '.' or not (0 <= x < N and 0 <= y < N) or (clip is not None and not clip(x, y)):
                continue
            if ch in 'wW':
                lit = sun * (1.0 if ch == 'w' else 0.25)
                c = mix(ramp('co_snow', 6.4), sun_snow(0.74), lit)
                w = mix(ramp('co_snow', 6.4), warm_snow(0.75), lit)
                sw = 0.5 * lit
            else:
                step = {'g': 4.4 + 1.0 * sun, 'G': 3.4 + 0.4 * sun, 'd': 2.2}[ch] + 0.5 * (noise(x, y, 77) - 0.5)
                c = mix(ramp('co_mesa_juniper', step), ramp('co_snow', 2.4), 0.25 * (1 - sun))
                w, sw = c, 0.0
            base[y, x], warm[y, x] = arr(c), arr(w)
            sunw[y, x] = sw


def tree_shadow(base, warm, art, xa, ya, width, shade):
    """A juniper's blue shadow on the snow, cast to the right by the low sun: a long low band from its foot."""
    fx, fy = to_px(art, xa, ya)
    y = int(round(fy)) - 1
    for x in range(int(round(fx)), int(round(fx + 1.6 * width)) + 1):
        if 0 <= x < N and 0 <= y < N:
            u = (x - fx) / (1.6 * width)
            a = 0.5 * (1 - u) * (1 - shade)
            c = arr(ramp('co_snow', 5.0))
            base[y, x] += (c - base[y, x]) * a
            warm[y, x] += (c - warm[y, x]) * a


# the mesa top's pinyon and juniper: (xa, kind, flip); rounded clumps of unlike size, some touching, gaps between
MESA_TREES = [(-7, 'm', 0), (-2.5, 's', 1), (3, 'm', 1), (7.5, 'xs', 0), (12.5, 's', 0), (19, 's', 1),
              (23.5, 'm', 0), (30, 'xs', 1), (34.5, 's', 0), (38.5, 'xs', 0), (45, 'm', 1), (49.5, 's', 0),
              (55, 's', 1), (61, 'm', 0), (65.5, 's', 1), (70, 'm', 1)]
# the slope's junipers below the cliff: (xa, ya of the foot, kind, flip), in loose groups with open snow between
# them, small just under the cliff and larger toward the viewer
SLOPE_TREES = [(-6, 53.0, 's', 0), (-1.5, 51.8, 'xs', 1), (3.5, 56.8, 'm', 0), (11, 52.6, 's', 1),
               (14.5, 60.8, 'l', 0), (6.5, 64.6, 'll', 1), (20.5, 53.8, 's', 0), (25, 57.2, 'm', 1),
               (31, 64.8, 'l', 1), (34.5, 52.4, 'xs', 0), (40.5, 57.8, 'm', 0), (46.5, 52.8, 's', 1),
               (52, 56.2, 'm', 1), (57.5, 61.8, 'll', 0), (61.5, 53.4, 's', 0), (67, 57.8, 'm', 1),
               (71, 52.8, 's', 1), (-7.5, 61.4, 'l', 1), (45, 64.8, 'l', 0), (23.5, 62.2, 's', 1)]


def trees(base, warm, sunw, art):
    clip = None
    if not art:
        clip = lambda x, y: y >= 26 or x <= 9 or x >= 55          # noqa: E731
    for xa, kind, flip in MESA_TREES:
        if not art:
            px = to_px(art, xa, 0)[0]
            if 8 < px < 56 and kind != 'm':
                continue                                       # the face keeps the mesa top under the date quiet
            kind = 's'
        juniper(base, warm, sunw, art, xa, mesa_top(xa) + 1.2, kind, flip, sun=1.0, clip=clip)
    for xa, ya, kind, flip in sorted(SLOPE_TREES, key=lambda t: t[1]):
        if not art and kind == 'xs':
            continue
        shade = smoothstep((xa - 30 + 2.0 * (ya - 49)) / 30.0) * 0.7
        tree_shadow(base, warm, art, xa, ya, len(JUNIPERS[kind][0]), shade)
        juniper(base, warm, sunw, art, xa, ya, kind, flip, sun=1 - shade)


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
        y = 15.0 + 2.0 * math.sin(math.pi * q) - 1.0 * q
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
        if not 0 <= q < 9:
            continue
        ya = arch_top(xa) + 0.6 + fall * q
        x, y = to_px(art, xa + drift * q, ya)
        a = 0.85 * (1 - q / 10.0)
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
