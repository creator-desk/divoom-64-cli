"""klondike-sternwheeler: SS Klondike, a design of the Yukon series.

The picture. A late-winter evening in Whitehorse. The old sternwheeler SS Klondike rests high and dry on the snowy
riverbank, a museum ship in winter, propped on stacks of timber cribbing above the snow. Seen three-quarter from the
bank, her long white wooden hull runs from a low raked bow on the left to the square stern on the right: the main deck
with its freight doors, the saloon deck above it with a long row of small dark windows (two of them, far apart, with a
dim warm glow), the hurricane deck's solid white rail, the texas cabins, the small pilot house on top and, forward, one
tall black stack. At the stern her big red paddlewheel stands still, its buckets frozen and capped with snow. Fresh snow
lies heaped and rounded on every roof and rail, icicles hang under the deck edges, and the low sun lights her long
side a soft pink. No name or lettering anywhere. Behind her the frozen Yukon River lies white with blue pressure
ridges, and low hills of spruce rise under a sky that runs from deep twilight blue overhead to rose at the horizon.
On the bank a snowy path leads past a lamp post with one warm lantern, and a snow-laden spruce stands at the right.

Something alive. Three ravens sit on the boat's upper rail. One caws twice, beak open and head raised; one lifts off,
circles once over the boat and lands back in its place, and while it is away the third hops along the rail toward its
place and back. A little snow slides from a roof edge and drifts down. The pink light on the boat's side warms and
fades a little; the lantern glows steadily.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the boat at rest, three ravens on the rail.

How it is drawn. The boat is laid out in heights above her keel and drawn column by column: every line of her runs
toward a vanishing point far to the left, so the bow is a little smaller than the stern. Shapes have soft edges by
their coverage of each pixel. Every material is a ramp; the Yukon series' shared ramps (yk_twilight, yk_snow,
yk_aurora, yk_pink_sun, yk_spruce, yk_window, yk_ice, yk_rock, yk_wood, yk_smoke) and warm_snow() are copied from
aurora_tent.py, and this picture adds yk_klondike_white (her painted planking, lilac in shade to pink cream in the low
sun), yk_klondike_red (the paddlewheel), yk_klondike_stack (the black stack), yk_klondike_glass (dark window glass)
and yk_klondike_hill (the far forested hills in the twilight haze). The ravens are hand-drawn sprites, mirrored for
direction and never rotated, moved on the beat's two change frames and held on the third.

The face. The clock and the date sit on the still deep-blue sky in a cream and pale gold pair. The stack stands in the
left side column and the pilot house below row 28. The flying raven goes up the right side column, then circles
round along her side under the rail, never across the ravens still perched, so nothing at x 10-54 above row 28
changes. The art version lets the raven circle high in the sky over her, under a faint first aurora.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'klondike-sternwheeler'
FRAMES, SPEED = 48, 200
META = {"title": "SS Klondike", "category": "creative",
        "description": "The old sternwheeler SS Klondike rests on timber cribbing on the snowy riverbank in "
                       "Whitehorse at twilight, ravens on her rail. #yukon #sternwheeler #pixelart"}
TEXT = ('#FFF6E2', '#FFD596')

# ---- the Yukon series' light: blue polar twilight, pink low sun on snow, the aurora's green (from aurora_tent.py)

pk.register_ramps({
    'yk_twilight': pk.make_ramp(['#050A26', '#0A1540', '#14245E', '#26387E', '#4A4C96', '#86609E', '#D48AA4',
                                 '#FFC0A6']),
    'yk_snow': pk.make_ramp(['#0E1648', '#1E2C72', '#3A50A0', '#6E80C6', '#A8AADC', '#DCC6E4', '#FFE6E8',
                             '#FFF8F4']),
    'yk_aurora': pk.make_ramp(['#071C34', '#0A3448', '#0E5A5A', '#16886A', '#2EB878', '#7CE89A', '#D8FFD0']),
    'yk_pink_sun': pk.make_ramp(['#3E2058', '#7A3A78', '#C0608E', '#F090A4', '#FFC4BC', '#FFEEDC']),
    'yk_spruce': pk.make_ramp(['#03070F', '#06101C', '#0A1A28', '#102634', '#1A3644', '#2C4E5A']),
    'yk_window': pk.make_ramp(['#3A1430', '#7A2836', '#BC4E34', '#E8823A', '#FFB452', '#FFDC8C', '#FFF6D4']),
    'yk_ice': pk.make_ramp(['#08183C', '#0E2E5C', '#1A507E', '#3A82A4', '#7EBCC8', '#D4F2EE']),
    'yk_rock': pk.make_ramp(['#060A22', '#0C1434', '#162048', '#222E5C', '#344274', '#4C5A8C']),
    'yk_wood': pk.make_ramp(['#140C1C', '#2E1A26', '#52302E', '#7E4E3C', '#AC7654', '#DCA87C']),
    'yk_smoke': pk.make_ramp(['#262C5C', '#464E84', '#7278AA', '#A4A6CA', '#D4D2E6', '#F2EEF4']),
})

# ---- this picture's materials

pk.register_ramps({
    # her painted planking: lilac-blue in shade, pink cream where the low sun reaches
    'yk_klondike_white': pk.make_ramp(['#262A60', '#464A8A', '#7C78B0', '#B89CC4', '#EAB0C0', '#FFCAC2',
                                       '#FFE8DC', '#FFFAF4']),
    # the paddlewheel's red paint, faded by the weather
    'yk_klondike_red': pk.make_ramp(['#22091E', '#4A1028', '#7C1A30', '#AE2C38', '#D8504A', '#F28A70']),
    # the stack's black paint, with the sky's blue in its sheen
    'yk_klondike_stack': pk.make_ramp(['#05060E', '#0C0E1E', '#181C34', '#2A3050', '#464C70']),
    # dark window glass reflecting the twilight
    'yk_klondike_glass': pk.make_ramp(['#0A0E2C', '#141C44', '#22305E', '#3A4A7E', '#5E6A9C']),
    # the far bank's spruce hills in the twilight haze
    'yk_klondike_hill': pk.make_ramp(['#141C4A', '#202C62', '#34407A', '#4C5490', '#6C6AA4', '#9A84B4']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


def warm_snow(level):
    """Snow in warm light, from the lilac through the low sun's rose to a pale amber: never olive (aurora_tent.py)."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


def vspan(im, x, top, bottom, colour, a=1.0):
    """Fill column x from row `top` to row `bottom` (fractional), each pixel by how much of it the span covers."""
    for y in range(max(0, int(math.floor(top))), min(N, int(math.ceil(bottom)))):
        cov = min(bottom, y + 1) - max(top, y)
        if cov > 0.04:
            put(im, x, y, colour(x, y) if callable(colour) else colour, a * min(1.0, cov))


# ---- the story, by pose

WARM = ((2, 12), (18, 28))            # the low sun's light on her side warms, holds, and fades back
CAW = ((4, 6), (8, 10))               # raven A's beak open: (first pose, first pose closed again), twice
LIFT, LAND = 11, 26                   # raven C lifts off at LIFT, flies, and is back on the rail at LAND
HOP_OUT, HOP_BACK = 19, 23            # raven B hops toward C's place while C is away, and back
SLIDE = 5                             # snow begins to slide off the roof edge


# ---- sky

def sky_stops():
    """The sky, top to bottom: deep twilight blue overhead, paling through blue and violet to rose at the horizon."""
    return [(0, ramp('yk_twilight', 2.4)), (10, ramp('yk_twilight', 2.9)), (20, ramp('yk_twilight', 3.5)),
            (25, ramp('yk_twilight', 4.1)), (29, ramp('yk_twilight', 5.1)), (33, ramp('yk_twilight', 6.0)),
            (38, ramp('yk_twilight', 6.7)), (63, ramp('yk_twilight', 6.7))]


def sky_colour(y):
    return pk.stops_colour(sky_stops(), y)


STARS = {
    True: [(4, 3, .5), (22, 5, .35), (31, 1, .45), (49, 2, .4), (58, 6, .45), (13, 2, .3)],
    False: [(2, 3, .45), (58, 3, .45), (62, 10, .3), (14, 1, .3)],
}


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(y))
    # the low sun's rose glow, off the panel to the left, low over the hills: a broad soft band, no disc
    for y in range(22, 42):
        for x in range(N):
            g = math.exp(-((x + 4) / 40.0) ** 2) * smoothstep((y - 25) / 11.0)
            put(im, x, y, ramp('yk_pink_sun', 3.4 + 1.4 * smoothstep((y - 30) / 8)), 0.7 * g)
    for x, y, a in STARS[art]:
        put(im, x, y, '#F2F0FF', a)
    if art:
        aurora(im)


def aurora(im):
    """The first faint aurora of the evening in the art version: a still green arc across the deep blue, a soft hem
    with faint rays rising from it and fading through teal into the twilight."""
    for x in range(N):
        hem = 15.0 + 5.0 * math.sin((x - 6) / 64.0 * math.pi) - 3.0 * smoothstep((x - 40) / 24.0)
        rays = 0.55 + 0.45 * vnoise(x, 0, 2.2, 591)
        for y in range(0, int(hem) + 3):
            up = hem - (y + 0.5)
            if up < -1.5:
                continue
            if up < 0:
                a = 0.28 * (1 + up / 1.5)
            else:
                a = 0.32 * math.exp(-up / 5.0) * rays + 0.06 * rays * (1 - up / 18.0)
            c = mix(ramp('yk_aurora', 4.6 - 0.12 * max(0.0, up)), ramp('yk_twilight', 3.6), smoothstep(up / 14.0))
            put(im, x, y, c, max(0.0, min(0.4, a)))


# ---- far range, hills, river

def far_range(im):
    """Far mountains beyond the river: pale, hazed, their snow lit rose on the left."""
    def top(x):
        h = max(7.5 * max(0.0, 1 - abs(x - 4) / 15.0) ** 1.2, 4.5 * max(0.0, 1 - abs(x - 24) / 12.0) ** 1.3,
                5.5 * max(0.0, 1 - abs(x - 60) / 13.0) ** 1.2, 1.5 + vnoise(x, 0, 4, 501))
        return 37.0 - h
    for x in range(N):
        t = top(x + 0.5)
        for y in range(int(t), 42):
            a = min(1.0, y + 1 - t)
            d = y - t
            lit = smoothstep((20 - x) / 20.0)
            c = mix(ramp('yk_snow', 4.6 - 0.25 * d), ramp('yk_pink_sun', 4.0 - 0.2 * d), 0.55 * lit)
            c = mix(c, sky_colour(y), 0.35)
            put(im, x, y, c, a)


def hills(im):
    """The near hills across the river: low rounded ridges dark with spruce, snow in their clearings, a rose light
    on their crests to the left."""
    def top(x):
        return 37.5 - 3.2 * vnoise(x, 0, 11, 511) - 1.4 * vnoise(x, 2, 4, 512) + 1.5 * smoothstep((x - 30) / 30.0)
    for x in range(N):
        t = top(x + 0.5)
        for y in range(int(t), 43):
            a = min(1.0, y + 1 - t)
            d = y - t
            trees = vnoise(x * 1.3, y * 2.2, 2.0, 513)
            c = ramp('yk_klondike_hill', 2.6 - 0.15 * d + 1.2 * (trees > 0.62))
            if d < 1.2:
                c = mix(c, ramp('yk_pink_sun', 2.4), 0.5 * smoothstep((34 - x) / 24.0))
            put(im, x, y, c, a)


RIVER = (42, 47)                       # the frozen river's far and near edges


def river(im):
    """The frozen Yukon: white snow on the ice, long blue pressure ridges with a lit edge, and the far bank's line."""
    y0, y1 = RIVER
    for y in range(y0, y1 + 1):
        for x in range(N):
            d = (y - y0) / (y1 - y0)
            s = 5.6 + 0.6 * d + 0.4 * (vnoise(x, y, 5, 521) - 0.5)
            put(im, x, y, mix(ramp('yk_snow', s), ramp('yk_pink_sun', 4.4), 0.35 * smoothstep((30 - x) / 30.0)))
    for x in range(N):                                                    # the far bank's dark line
        put(im, x, y0, ramp('yk_klondike_hill', 1.4), 0.8)
    # pressure ridges: short broken sheets tilted up, a dark blue face below a bright edge
    for cx, cy, ln, sd in ((4, 44, 6, 1), (16, 45, 5, 2), (55, 44, 7, 3), (61, 46, 4, 4), (28, 43, 4, 5),
                           (42, 44, 5, 6)):
        for i in range(ln):
            x = cx + i
            yy = cy + (1 if i > ln * 0.6 and sd % 2 else 0)
            put(im, x, yy, ramp('yk_ice', 2.2 + 0.6 * noise(i, sd, 522)), 0.85)
            put(im, x, yy - 1, ramp('yk_ice', 5.0), 0.6)


# ---- the bank

GROUND = 47                             # the near bank's top row


def bank(im):
    """The near bank under deep snow: broad soft drifts, lilac in their hollows, rose cream on their sunlit tops."""
    for y in range(GROUND, N):
        for x in range(N):
            d = (y - GROUND) / (N - GROUND)
            drift = math.sin(x * 0.11 - y * 0.35 + 2.0 * vnoise(x, y, 10, 531))
            s = 5.0 + 0.7 * drift + 0.6 * d + 0.3 * (vnoise(x, y, 4, 532) - 0.5)
            lit = 0.35 + 0.35 * smoothstep((40 - x) / 40.0) + 0.2 * drift
            put(im, x, y, mix(ramp('yk_snow', s), warm_snow(0.4), max(0.0, lit) * 0.45))


def path(im):
    """A trodden path from the lower left toward the stern and the lamp: a shallow blue trough with a lit lip."""
    pts = [(-2, 64.0), (14, 63.0), (30, 62.4), (46, 62.0), (58, 61.6), (66, 61.2)]

    def mid(x):
        for a, b in zip(pts, pts[1:]):
            if x <= b[0]:
                u = (x - a[0]) / (b[0] - a[0])
                return a[1] + (b[1] - a[1]) * u
        return pts[-1][1]
    for x in range(N):
        m = mid(x + 0.5)
        half = 1.3 - 0.4 * x / N
        for y in range(int(m - 3), int(m + 3)):
            d = abs(y + 0.5 - m) / half
            if d < 1.4:
                a = smoothstep((1.4 - d) / 0.6) * 0.55
                put(im, x, y, ramp('yk_snow', 3.4), a)
        put(im, x, int(m + half + 0.5), warm_snow(0.55), 0.45)


# ---- the boat's geometry: heights above her keel, drawn column by column toward a far vanishing point

VPX, VPY = -110.0, 42.0               # the vanishing point of her long side
STERN = 47.0                          # the column of her stern, where the scale is 1
KEEL = 54.0                           # her keel's row at the stern
FOOT = 59.5                           # the row where her cribbing stands at the stern


def scale(x):
    return (x - VPX) / (STERN - VPX)


def Y(x, h):
    """The row of height h (pixels at the stern) above her keel at column x."""
    return VPY + (KEEL - h - VPY) * scale(x)


def ground_row(x):
    """The row of the snow under her at column x, where the cribbing stands."""
    return VPY + (FOOT - VPY) * scale(x)


BOW = 0.0                             # her stem, at the guard's height
RAKE = 7.0                            # how far aft of the stem her keel begins
H_HULL, H_MAIN, H_SALOON, H_RAIL = 4.6, 11.4, 17.9, 19.3
TEXAS = (12.0, 30.0, 22.2)            # the texas cabins: from x, to x, height of the roof
PILOT = (14.0, 20.0, 26.6)            # the pilot house: from x, to x, height of its roof
STACK = (7.0, 10.0, 12.0)             # the stack's columns (x0, x1 exclusive) and its top row


def deck_start(h):
    """The first column of each tier: the hull rakes back from the stem, the cabins begin aft of an open foredeck,
    each higher tier a little further aft."""
    if h <= H_HULL:
        return BOW + 5.0 * (1 - h / H_HULL)
    if h <= H_MAIN:
        return BOW + 5.0
    if h <= H_SALOON:
        return BOW + 6.0
    return BOW + 7.0


def sheer(x):
    """How far the guard rises toward the bow: her sheer, in rows."""
    return 1.4 * smoothstep((BOW + 8 - x) / 8.0)


# ---- the boat

def white(level):
    return ramp('yk_klondike_white', level)


def lit_side(warm):
    """Her long side in the low sun: a base step, raised a little while the light warms."""
    return 5.6 + 0.7 * warm


def under(im):
    """The snow under her, in her shadow: deep blue between the keel and the cribbing's foot."""
    for x in range(int(BOW + RAKE) - 1, int(STERN) + 1):
        top, foot = Y(x, 0), ground_row(x)
        vspan(im, x, top, foot + 0.6, lambda xx, yy: ramp('yk_snow', 1.6 + 1.6 * smoothstep((yy - foot + 2) / 3.0)))


CRIBS = (6, 15, 24, 33, 42)


def cribbing(im):
    """The timber cribbing she rests on: stacks of squared timbers laid crosswise, each course's ends warm toward
    the viewer, the courses between dark, snow on the ledges and drifted at the foot."""
    for cx in CRIBS:
        top = Y(cx, 0) + 0.2
        foot = ground_row(cx)
        n = max(3, int(round((foot - top) / 1.5)))
        for i in range(n):
            y0 = top + (foot - top) * i / n
            y1 = top + (foot - top) * (i + 1) / n
            ends = i % 2 == 1
            x0, x1 = (cx - 2, cx + 2) if ends else (cx - 1, cx + 2)
            for x in range(x0, x1 + 1):
                if ends:                                              # three timber ends side by side
                    c = ramp('yk_wood', 4.4 - 1.2 * ((x - x0) % 2 == 1) + 0.6 * (x < cx))
                else:                                                 # a long timber seen along its side
                    c = ramp('yk_wood', 2.2 + 0.6 * (x == x0))
                vspan(im, x, y0, y1, c)
            if ends:
                put(im, x0 + 1, int(y0), ramp('yk_snow', 6.2), 0.6)        # snow on a ledge
        for x in range(cx - 3, cx + 4):                                   # drifted snow at its foot
            put(im, x, int(foot), ramp('yk_snow', 5.4 + 0.6 * (x < cx)), 0.9 * (1 - abs(x - cx) / 4.5))


def hull(im, warm):
    """Her hull: white planking from the keel up to the guard, shaded as it curves under, raked up to the stem."""
    for x in range(int(BOW), int(STERN) + 1):
        top = Y(x, H_HULL) - sheer(x)
        bot = Y(x, 0)
        rake = BOW + RAKE - x
        if rake > 0:                                                      # the rake: the keel rises to the stem
            bot = top + (bot - top) * (1 - rake / RAKE) ** 0.8 + 0.6
        if bot <= top + 0.2:
            continue
        vspan(im, x, top, bot, lambda xx, yy: white(lit_side(warm) - 2.2 - 1.4 * smoothstep((yy + 0.5 - top) /
                                                                                          max(1.0, bot - top))))
        put(im, x, int(bot - 0.01), white(1.2), 0.85 if rake > 0 else 0.5)


def main_deck(im, warm):
    """The main deck: white walls with freight doors (dark, of unequal widths) and two small windows; above it the
    saloon deck overhangs as the guard, a pale band with its shadow under it."""
    doors = [(8.0, 11.0), (19.0, 21.0), (28.5, 32.0), (39.0, 41.0)]
    for x in range(int(deck_start(H_MAIN)), int(STERN) + 1):
        lo, hi = Y(x, H_HULL), Y(x, H_MAIN)
        vspan(im, x, hi, lo, white(lit_side(warm) - 0.9))
        for a, b in doors:
            if a <= x < b:
                vspan(im, x, hi + 1.6, lo - 0.3, ramp('yk_klondike_glass', 0.5 + 0.7 * (x == int(a))))
        put(im, x, int(lo), white(1.8), 0.9)                                  # the rubbing strake on the hull
    for x in (14, 25, 35):
        y = int(Y(x, 6.8))
        put(im, x, y, ramp('yk_klondike_glass', 1.2))
        put(im, x, y + 1, ramp('yk_klondike_glass', 0.8))


SALOON_WINDOWS = [7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37, 40, 43]
SALOON_WARM = (13, 34)                 # the two windows with a dim warm glow, far apart


def saloon_deck(im, warm):
    """The saloon deck: its floor overhangs the main deck as a pale guard; its walls hold a long row of small
    windows; its roof (the hurricane deck) carries a solid rail with short posts under it."""
    for x in range(int(BOW), int(STERN) + 2):
        if x < deck_start(H_MAIN):                                              # the open foredeck's guard
            g = Y(x, H_HULL) - sheer(x)
            vspan(im, x, g - 1.0, g + 0.2, white(lit_side(warm) + 0.8))
            continue
        floor = Y(x, H_MAIN)
        vspan(im, x, floor - 0.9, floor + 0.5, white(lit_side(warm) + 1.0))     # the guard's edge
        put(im, x, int(floor + 0.5) + (x < 30), white(1.6), 0.8)                # its shadow on the wall below
    for x in range(int(deck_start(H_SALOON)), int(STERN) + 1):
        floor, roof = Y(x, H_MAIN) - 0.9, Y(x, H_SALOON)
        vspan(im, x, roof, floor, white(lit_side(warm) - 0.5))
    for wx in SALOON_WINDOWS:
        top = Y(wx, H_SALOON - 1.6)
        bot = Y(wx, H_MAIN + 1.6)
        lit = wx in SALOON_WARM
        for y in range(int(round(top)), int(round(bot))):
            c = (ramp('yk_window', 2.6 + 0.4 * (y - top)) if lit else
                 ramp('yk_klondike_glass', 0.9 + 0.6 * (y == int(round(top)))))
            put(im, wx, y, c)
    for x in range(int(deck_start(H_SALOON)) - 1, int(STERN) + 2):            # the hurricane deck's edge
        roof = Y(x, H_SALOON)
        vspan(im, x, roof - 0.8, roof + 0.2, white(lit_side(warm) + 1.0))
        put(im, x, int(roof + 0.5), white(1.6), 0.8)
    # the rail: a solid band, snow along its top, short posts under it, where no cabin stands behind it
    for x in range(int(deck_start(H_RAIL)), int(STERN) + 2):
        if TEXAS[0] - 1 <= x < TEXAS[1] + 1:
            continue
        rail, roof = Y(x, H_RAIL), Y(x, H_SALOON) - 0.8
        put(im, x, int(rail), white(lit_side(warm) + 0.6))
        if x % 3 == 0 and int(rail) + 1 < int(roof):
            put(im, x, int(rail) + 1, white(3.2), 0.9)


def texas(im, warm):
    """The texas cabins on the hurricane deck, with one small window; the snow on their roof is laid by roof_snow()."""
    x0, x1, h = TEXAS
    for x in range(int(x0), int(x1)):
        lo, hi = Y(x, H_SALOON) - 0.8, Y(x, h)
        vspan(im, x, hi, lo, white(lit_side(warm) - 0.6 - 1.4 * (x == int(x1) - 1)))
    for wx in (25,):                                                        # one window, never a pair
        y = int(Y(wx, H_SALOON + 2.2))
        put(im, wx, y, ramp('yk_klondike_glass', 1.0))


def pilot_house(im, warm):
    """The pilot house on the texas roof: a small square cabin, one unbroken band of dark glass across its side
    (two panes side by side would read as eyes), and a cap of snow on its roof."""
    x0, x1, h = PILOT
    for x in range(int(x0), int(x1)):
        lo, hi = Y(x, TEXAS[2]) - 0.4, Y(x, h)
        vspan(im, x, hi, lo, white(lit_side(warm) - 0.2 - 1.2 * (x == int(x1) - 1)))
        gy = Y(x, h - 1.2)
        if x not in (int(x0), int(x1) - 1):
            vspan(im, x, gy, gy + 1.4, ramp('yk_klondike_glass', 1.1 + 0.4 * (x == int(x0) + 1)))


def roof_snow(im):
    """Fresh snow heaped on every roof and ledge: rounded lumps, cream where the low sun reaches, a blue underside."""
    for x in range(int(BOW), int(deck_start(H_MAIN)) + 1):                 # heaped on the open foredeck
        base = Y(x, H_HULL) - sheer(x) - 1.0
        t = 1.0 + 1.2 * smoothstep((x - BOW) / 4.0)
        vspan(im, x, base - t, base + 0.2, lambda xx, yy: mix(ramp('yk_snow', 6.6), ramp('yk_pink_sun', 4.6), 0.3))
    ledges = [(deck_start(H_MAIN), STERN + 1, H_MAIN + 0.9, 0.9, 561),     # the guard
              (deck_start(H_SALOON) - 1, STERN + 1, H_SALOON + 0.8, 0.8, 562),   # the hurricane deck's edge
              (deck_start(H_RAIL), STERN + 1, H_RAIL + 1.0, 0.7, 563),          # along the rail
              (TEXAS[0] - 1, TEXAS[1] + 0.5, TEXAS[2], 1.5, 564),             # the texas roof
              (PILOT[0] - 1, PILOT[1] + 0.5, PILOT[2], 1.4, 565)]             # the pilot house roof
    for x0, x1, h, th, seed in ledges:
        for x in range(int(x0), int(math.ceil(x1))):
            if h == H_RAIL + 1.0 and TEXAS[0] - 1 <= x < TEXAS[1] + 1:
                continue
            base = Y(x, h)
            edge = min(1.0, x + 1 - x0, x1 - x)
            t = th * (0.55 + 0.7 * vnoise(x, seed, 3.5, seed)) * max(0.3, edge)
            vspan(im, x, base - t, base + 0.15,
                  lambda xx, yy: mix(ramp('yk_snow', 6.6), ramp('yk_pink_sun', 4.6), 0.3 * (xx < 30)))


def stack(im):
    """One tall black stack forward of the pilot house, rising from the hurricane deck, a little flared at its top,
    a rim of snow on its crown and a rose edge where the low sun lights it."""
    x0, x1, top = STACK
    for x in range(int(x0), int(x1)):
        foot = Y(x, H_SALOON)
        s = 1.2 + 1.6 * (x == int(x0)) - 0.6 * (x == int(x1) - 1)
        vspan(im, x, top + 1, foot, ramp('yk_klondike_stack', s))
    for x in range(int(x0) - 1, int(x1) + 1):                                 # the flared crown
        put(im, x, int(top) + 1, ramp('yk_klondike_stack', 1.6 + 1.2 * (x < x0)))
        put(im, x, int(top), ramp('yk_snow', 6.4 + 0.4 * (x < x0 + 1)), 0.5 if x in (x0 - 1, x1) else 0.9)
    for y in range(int(top) + 2, int(Y(x0, H_SALOON))):
        put(im, int(x0), y, ramp('yk_pink_sun', 2.0), 0.45)


WHEEL = (48.5, 59.5, 38.0, 54.0)        # the paddlewheel's drum: left, right, top, bottom


def stern(im, warm):
    """Her square stern end in shade, and the big red paddlewheel behind it, standing still: seen from behind her
    quarter, a drum of red bucket planks with dark gaps between, its near flange a narrow dark rim, snow heaped on
    its top and caught on the buckets, icicles under it."""
    for x in range(int(STERN) + 1, int(STERN) + 3):                          # the stern face, receding
        k = x - STERN
        vspan(im, x, Y(STERN, H_SALOON) - 0.6 + 0.3 * k, Y(STERN, 0) - 0.4 * k, white(2.4 - 0.3 * k))
    x0, x1, y0, y1 = WHEEL
    ry = (y1 - y0) / 2
    cy = (y0 + y1) / 2
    for y in range(int(y0), int(math.ceil(y1))):
        dy = (y + 0.5 - cy) / ry
        if abs(dy) >= 1:
            continue
        bow_ = math.sqrt(1 - dy * dy)
        left = x0 + 1.8 * (1 - bow_)                    # the near flange's curve
        right = x1 - 1.2 * (1 - bow_)                  # the far flange's curve
        cov_y = min(1.0, (1 - abs(dy)) * ry * 1.5)
        for x in range(int(left) - 1, int(right) + 2):
            u = x + 0.5
            a = max(0.0, min(1.0, u - left + 0.5, right + 0.5 - u)) * cov_y
            if a <= 0.02:
                continue
            if u < left + 1.2:
                c = ramp('yk_klondike_red', 1.0 + 0.5 * (y % 2))             # the near flange, dark
            elif u > right - 0.8:
                c = ramp('yk_klondike_red', 1.6)                             # the far flange
            else:
                plank = (y - int(y0)) % 2 == 0
                lit = 1 - abs(dy) * 0.6
                c = ramp('yk_klondike_red', 2.6 + 1.8 * lit - 0.6 * (u - left) / (right - left) if plank
                         else 0.9 + 0.5 * lit)
                if plank and noise(x, y, 581) > 0.8 and dy < -0.3:           # snow caught on a bucket
                    c = mix(c, ramp('yk_snow', 5.6), 0.5)
            put(im, x, y, c, a)
    for x in range(int(x0) + 1, int(x1)):                                       # snow heaped on its top
        dx = (x + 0.5 - (x0 + x1) / 2) / ((x1 - x0) / 2)
        t = y0 + 0.3 + 0.8 * dx * dx
        vspan(im, x, t - 1.6 * (1 - dx * dx) - 0.3, t + 0.9,
              lambda xx, yy: ramp('yk_snow', 6.8 - 1.2 * (dx > 0.5) - 0.6 * (yy > t)))
    for x in range(int(x0) + 2, int(x1) - 1):                                   # icicles under it
        if noise(x, 0, 582) > 0.6:
            put(im, x, int(y1), ramp('yk_ice', 5.0), 0.55)
    for x in range(int(STERN) + 1, int(x0) + 2):                                # the shaft's timbers, in shade
        put(im, x, int(cy), white(1.6), 0.9)


def icicles(im):
    """Icicles under the guard and the hurricane deck's edge: short, uneven, pale blue, in small groups with gaps."""
    for x in range(int(BOW + 4), int(STERN)):
        for h, seed in ((H_MAIN, 551), (H_SALOON, 552)):
            n = noise(x, seed, 7)
            if n > 0.74 and h == H_MAIN:
                y = int(Y(x, h) + 1.0) + 1
                put(im, x, y, ramp('yk_ice', 5.4), 0.55)


def boat(im, p, warm):
    under(im)
    cribbing(im)
    hull(im, warm)
    main_deck(im, warm)
    saloon_deck(im, warm)
    texas(im, warm)
    pilot_house(im, warm)
    stack(im)
    roof_snow(im)
    icicles(im)
    stern(im, warm)


# ---- lamp post and trees

LAMP = (62, 40)                           # the lamp post's column and the lantern's middle row


def lamp(im):
    """A lamp post by the path with one warm lantern on its top (no arm): its glow on the air and the snow."""
    x, ly = LAMP
    for y in range(ly - 4, N):                                            # its glow, laid first
        for xx in range(x - 7, x + 8):
            g = math.exp(-(((xx - x) / 3.0) ** 2 + ((y - ly) / 3.0) ** 2)) * 0.4
            g += math.exp(-(((xx - x) / 5.5) ** 2 + ((y - 61) / 2.0) ** 2)) * 0.45
            if g > 0.03:
                put(im, xx, y, warm_snow(0.9) if y > 46 else ramp('yk_window', 4.6), round(g * 12) / 12)
    for y in range(ly + 2, 62):
        put(im, x, y, ramp('yk_klondike_stack', 1.4 + 0.8 * (y > 58)))
    for dx, dy, s in ((-1, -1, 4.4), (0, -1, 5.4), (1, -1, 4.4), (-1, 0, 5.0), (0, 0, 6.0), (1, 0, 5.0),
                      (-1, 1, 3.4), (0, 1, 4.2), (1, 1, 3.4)):
        put(im, x + dx, ly + dy, ramp('yk_window', s))
    put(im, x, ly - 2, ramp('yk_klondike_stack', 1.4))                   # the lantern's cap, snow on it
    put(im, x - 1, ly - 2, ramp('yk_klondike_stack', 2.0), 0.6)
    put(im, x + 1, ly - 2, ramp('yk_klondike_stack', 1.0), 0.6)
    put(im, x, ly - 3, ramp('yk_snow', 6.6), 0.9)
    for xx in range(x - 2, x + 3):                                        # snow banked at its foot
        put(im, xx, 61 + (abs(xx - x) > 1), warm_snow(0.8), 0.8)


def spruce(im, cx, foot, height, seed):
    """A snow-laden spruce: tiers of rounded snow cushions over ragged dark needles, a bowed top."""
    top = foot - height
    for y in range(int(top), int(foot) + 1):
        t = (y - top) / height
        tier = ((y - top) % 4.0) / 4.0
        w = (0.6 + 3.6 * t) * (0.7 + 0.4 * tier) * (0.9 + 0.2 * noise(y, seed, 3))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if a <= 0:
                continue
            put(im, x, y, ramp('yk_spruce', 1.6 + 0.8 * noise(x, y, seed) - 0.5 * t), a)
            if tier < 0.3 and noise(x, y, seed + 1) > 0.25:
                put(im, x, y, ramp('yk_snow', 5.2 + 1.2 * (x < cx)), 0.9 * a)


def birch(im, x, foot, top, seed):
    """A small bare birch: a pale trunk with a few dark marks and three thin twigs of unlike length, to one side."""
    for y in range(top, foot + 1):
        put(im, x, y, ramp('yk_klondike_white', 5.6 - 0.8 * (y > foot - 3)))
        if noise(x, y, seed) > 0.72:
            put(im, x, y, ramp('yk_spruce', 2.0), 0.8)
    for (dx, dy), ln in (((1, -1), 3), ((-1, -1), 2), ((1, -1), 2)):
        y0 = top + 2 + 3 * ln % 5
        for i in range(1, ln + 1):
            put(im, x + dx * i, y0 + dy * i, ramp('yk_wood', 2.4), 0.7)


# ---- ravens: hand-drawn sprites, mirrored for direction, never rotated

# K black body, k blue-black sheen on the back, b beak, f foot. Facing left; mirrored to face right.
RAVEN = {
    'sit':  ['.kK....',
             'bKKK...',
             '..KKk..',
             '..KKKk.',
             '...KKKk',
             '...f..k'],
    'caw':  ['bkK....',
             '.KKK...',
             'b.KKk..',
             '..KKKk.',
             '...KKKk',
             '...f..k'],
    'hop':  ['.......',
             '.kK....',
             'bKKKk..',
             '..KKKKk',
             '...KK.k',
             '.......'],
    'lift': ['....k..',
             '.kK.Kk.',
             'bKKKK..',
             '..KKKk.',
             '...KKKk',
             '...f..k'],
}
# In flight, facing right and seen a little from below: wings raised in a V, and wings spread in a glide.
FLY = {
    'up':    ['K.....K..',
              '.K...KK..',
              '..KKKKKKb',
              '...KK....'],
    'glide': ['.........',
              'KKK...KK.',
              '...KKKKKb',
              '....K....'],
}
RAVEN_COL = {'K': '#07080F', 'k': '#2A2E58', 'b': '#1C1E30', 'f': '#1C1E30'}


def draw_sprite(im, rows, x0, y0, flip=False):
    w = max(len(r) for r in rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in RAVEN_COL:
                xx = x0 + (w - 1 - i if flip else i)
                put(im, xx, y0 + j, RAVEN_COL[ch])


SEATS = {'A': 31, 'B': 39, 'C': 46}       # the ravens' left columns on the rail


def perch_row(x):
    """The top row of a perched raven's sprite whose left column is x: its foot on the rail."""
    return int(Y(x + 3, H_RAIL)) - 6


def ravens(im, p, art):
    """The three ravens on the rail and the one in flight, at pose p."""
    a_open = any(a <= p < b for a, b in CAW)
    xa = SEATS['A']
    draw_sprite(im, RAVEN['caw' if a_open else 'sit'], xa, perch_row(xa))
    # B, facing right toward C: hops toward C's place while C is away, and back
    if p < HOP_OUT or p > HOP_BACK + 1:
        xb, pose = SEATS['B'], 'sit'
    elif p == HOP_OUT:
        xb, pose = SEATS['B'] + 1, 'hop'
    elif p < HOP_BACK:
        xb, pose = SEATS['B'] + 3, 'sit'
    else:
        xb, pose = SEATS['B'] + 2, 'hop'
    draw_sprite(im, RAVEN[pose], xb, perch_row(xb), flip=not (HOP_BACK <= p <= HOP_BACK + 1))
    xc = SEATS['C']
    if p < LIFT or p > LAND:
        draw_sprite(im, RAVEN['sit'], xc, perch_row(xc), flip=True)
    elif p in (LIFT, LAND):
        draw_sprite(im, RAVEN['lift'], xc, perch_row(xc), flip=True)
    else:
        x, y, facing, wing = flight(p, art)
        draw_sprite(im, FLY[wing], int(round(x)), int(round(y)), flip=(facing < 0))


def flight(p, art):
    """Raven C's circle: (x, y) of the sprite's top-left, facing (+1 right, -1 left) and wing pose, at pose p."""
    q = (p - LIFT) / (LAND - LIFT)                       # 0 at lift-off, 1 at landing
    if art:
        # up and to the right, a wide loop high over the boat to the left, and back down to the rail
        pts = [(46, 28), (52, 21), (54, 13), (47, 7), (36, 6), (25, 9), (17, 14), (16, 21), (24, 18), (36, 17),
               (45, 21), (46, 28)]
    else:
        # up the right side column, across over the boat below row 28, round in front of the decks and back
        # up the right side column, down and left low along her side, round short of the stack, back right just
        # under the rail and up to her place from the right: never across the ravens still on the rail
        pts = [(46, 28), (55, 29), (56, 20), (56, 12), (55, 22), (54, 32), (46, 40), (32, 41), (18, 40), (11, 37),
               (16, 36), (30, 36), (44, 36), (52, 31), (46, 28)]
    seg = q * (len(pts) - 1)
    i = min(len(pts) - 2, int(seg))
    u = seg - i
    (ax, ay), (bx, by) = pts[i], pts[i + 1]
    x, y = ax + (bx - ax) * u, ay + (by - ay) * u
    facing = 1 if bx >= ax else -1
    wing = ('up', 'glide')[(p - LIFT) % 2]
    return x, y, facing, wing


# ---- the sliding snow

def snow_slide(im, p):
    """A lump of snow slides off the hurricane deck's edge, falls past a freight door and breaks into a thinning
    powder before it reaches the bank. The heap it left grows back late in the loop, one pixel at a time."""
    x0 = 28
    q = p - SLIDE
    top0 = int(Y(x0 + 1, H_SALOON + 0.8) - 1.6)
    heap = ((x0 + 1, 27), (x0, 29), (x0 + 2, 31))          # each heap pixel and the pose it is back by
    for x, back in heap:
        if q < 0 or p >= back:
            put(im, x, top0, ramp('yk_snow', 6.6), 0.9)
    if not 0 <= q <= 8:
        return
    y = top0 + 2 * q
    a = 1.0 if q < 4 else max(0.0, 1.0 - (q - 3) / 6.0)
    spread = 0 if q < 4 else (q - 3) // 2
    lump = [(0, 0, 6.6), (1, 0, 6.8), (2, 0, 6.2), (0, 1, 3.6), (1, 1, 4.4), (2, 1, 3.6)]
    for dx, dy, st in lump:
        xx = x0 + dx + (dx - 1) * spread
        put(im, xx, y + dy, ramp('yk_snow', st), 0.95 * a)
    if q >= 2:                                            # the powder it trails, thin and pale
        put(im, x0 + 1, y - 2, ramp('yk_snow', 6.0), 0.3 * a)


# ---- frames

_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        sky(im, art)
        far_range(im)
        hills(im)
        river(im)
        bank(im)
        path(im)
        _STILL[art] = im
    return _STILL[art]


def frame_at(p, art):
    im = still(art).copy()
    warm = env(p, WARM)
    boat(im, p, warm)
    snow_slide(im, p)
    lamp(im)
    spruce(im, 2.5, 63, 15, 571)
    ravens(im, p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'sternwheeler')


if __name__ == '__main__':
    keep = {sky_colour(y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'twilight': sky_stops()}, keep=keep)
    pk.finish(problems, code)
