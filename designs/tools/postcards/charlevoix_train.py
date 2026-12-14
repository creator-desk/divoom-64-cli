"""charlevoix-train: Charlevoix Shore, a design of the Québec series.

The picture. Dusk on the north shore of the St. Lawrence in Charlevoix, seen from out on the ice. Rounded hills rise
high behind the shore, dark with spruce in large stands and pale lilac slopes of bare birch with the snow showing
through, their crests lit rose by the last of the sun; a hazy farther range shows between them. At their foot two
farmhouses with snowy roofs and a warm lit window stand above snowy fields, smoke rising from their chimneys. Along the
shore a low snowy embankment carries the track; below it a narrow strip of snowy beach, then the river, wide and white
with broken floes and dark channels. On the right the hills fall away to a bay: across it the far shore is a low line of
steady lights. The sky runs from deep blue overhead through violet and rose to gold at the horizon. A little train in
our own colours runs along the shore: a deep teal locomotive with a cream band and a warm red stripe, and three cream
and teal coaches, each with one long band of warm lit windows divided only by thin amber posts. No name, number, flag,
logo or operator's colours anywhere.

Something alive. The train, its headlamp and its exhaust; three crows on the beach lift as it comes, wheel out over the
ice and settle again behind it; smoke rises from the farmhouses; the floes drift.

The story, once a loop (48 frames at 200 ms), told in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the locomotive is entering on the left, its headlamp beam on the
snow ahead. The train runs to the right 5 px a pose, its window light sliding over the snow beside it and its exhaust
trailing back over the coaches, and has left on the right by pose 22; the crows lift ahead of it one after another and
settle behind it; then the shore lies quiet, smoke rising and floes drifting, until the train enters again at the join.

How it is drawn. The background is painted once per version (sky, far shore, hills, fields, houses, track, beach). The
hills are rounded domes (`HILLS`, `hill_top`), far ones hazed toward the dusk, the forest from large smooth noise so no
small gaps form letters, with a few spruce tips at uneven spacing on the near crests. The train is one sprite in columns
(`TRAIN_PX`), laid at a whole-pixel column each pose: inside a coach a pixel sees only the same band go by, so only the
train's ends, the gangways and the thin posts change it, and the gangways and posts sit within 20 L* of the band beside
them so the moving train stays under the 5% flash share. Its glow on the snow is a soft patch under each coach's band,
and the headlamp's beam a soft cone mixed at most halfway toward the lamp's cream. The floes come from levis_ferry.py's
`floe_paint` (half water at each row's ends, neighbouring tones within 20 L*), in rows that each slide one period a
loop. The crows are fixed hand-drawn sprites (sitting, wings up, wings level), mirrored for direction, never rotated.

The face. The clock and the date sit on the still deep-blue sky. The tallest hill rises in the left-hand column; between
x 10 and 54 the hills stay below row 26, and everything that moves stays below row 28 there (the left farmhouse's smoke
rises in the side column). The art version raises every hill and adds a few lit clouds.

Ramps: the series' qc_dusk, qc_snow, qc_window, qc_lamp and qc_river (from dufferin_slide.py), and this design's
qc_charlevoix_spruce, qc_charlevoix_birch, qc_charlevoix_teal, qc_charlevoix_cream, qc_charlevoix_red,
qc_charlevoix_ice, qc_charlevoix_wall and qc_charlevoix_crow.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'charlevoix-train'
FRAMES, SPEED = 48, 200
META = {"title": "Charlevoix Shore", "category": "creative",
        "description": "A little lit train runs along the snowy shore of the St. Lawrence at dusk, between rounded "
                       "hills and a river of ice, crows lifting from the beach. #quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (from dufferin_slide.py): blue-white snow, pink-gold dusk, warm window light

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    'qc_river': pk.make_ramp(['#2A2C78', '#54469A', '#9A64AA', '#E08CA4', '#FFB894', '#FFDCA8']),
})

# ---- this design's

pk.register_ramps({
    # the hills' spruce forest: deep blue-green in the shade to a dusky sage where the rose light catches it
    'qc_charlevoix_spruce': pk.make_ramp(['#0E1838', '#16284A', '#1F3A58', '#2C4E64', '#44666E', '#6E8A84']),
    # bare birch and maple on the slopes, lilac-grey
    'qc_charlevoix_birch': pk.make_ramp(['#1C1A48', '#33305E', '#544878', '#7C6690', '#A88CA8', '#D4B4C4']),
    # the train in our own colours: a deep teal, a cream, a warm red
    'qc_charlevoix_teal': pk.make_ramp(['#061A2A', '#0A3040', '#0F4A56', '#18686C', '#2E8E86', '#7CC8B4']),
    'qc_charlevoix_cream': pk.make_ramp(['#2C2460', '#5A4C8C', '#9C8CB8', '#D8C4CC', '#F6E2D2', '#FFF8EA']),
    'qc_charlevoix_red': pk.make_ramp(['#2A0A26', '#5E1230', '#9A2038', '#CC3C40', '#EE6E54', '#FFB088']),
    # the floes (as levis_ferry.py's ferry ice): blue side faces, lilac tops, pink-cream far edges
    'qc_charlevoix_ice': pk.make_ramp(['#141C5C', '#283A8C', '#5268B8', '#8E98D6', '#C8BCE4', '#F0D8E4', '#FFF4EE']),
    # the farmhouses' walls: white clapboard in the dusk
    'qc_charlevoix_wall': pk.make_ramp(['#2A2458', '#4E4682', '#8478A8', '#BCA8C4', '#E6CCD0', '#FFEEE4']),
    # the crows: plum-black, never pure black
    'qc_charlevoix_crow': pk.make_ramp(['#120C22', '#1E1430', '#2E2040', '#463252', '#6A4C68']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((arr(c) if isinstance(c, str) else c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def still_fade(x, y, art):
    """1, or on the face 0 within the clock's still space (x 10-54 above row 28), fading in over two pixels."""
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55)
    return min(1.0, max(side / 2, (y - 27) / 2 if y > 27 else 0))


# ---- the rows of the shore

HORIZON = 31          # the far shore across the bay; the bay's water begins on the next row
LAND = 39             # the hills' foot: the fields below it
RAIL = 47             # the rail's row; the train's wheels sit on the row above
BANK = 48             # the embankment's foot, the beach begins
SHORE = 51            # the beach's edge: the river's ice begins on the next row
BAY_X = 50            # right of this the land falls away to the bay behind the track


# ---- the sky: the clock's ground on the face, a slower fall to gold on the art version

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (8, d[1]), (15, d[2]), (21, d[3]), (25, d[5]), (28, d[7]), (30, d[9]), (32, d[10]),
                (63, d[10])]
    return [(0, d[0]), (10, d[1]), (18, d[2]), (25, d[3]), (27, d[5]), (28, d[7]), (30, d[9]), (32, d[10]),
            (63, d[10])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def clouds(im, art):
    if not art:
        return
    for cx, cy, w in ((40, 9, 11), (54, 15, 8), (22, 4, 7)):
        for y in range(cy - 2, cy + 2):
            for x in range(int(cx - w), int(cx + w) + 1):
                u = ((x - cx) / w) ** 2 + ((y - cy + 0.5) / 1.5) ** 2 + 0.6 * (vnoise(x, y * 3, 3, 8) - 0.5)
                if u < 1:
                    put(im, x, y, ramp('qc_dusk', 6.4 if y >= cy else 4.4), 0.65)


# ---- the far shore across the bay: a low dark line with steady single lights

def far_shore(im, art):
    for x in range(BAY_X - 6, N):
        top = HORIZON - 1 + (1 if vnoise(x, 2, 6.0, 41) > 0.55 else 0)
        for y in range(top, HORIZON + 1):
            put(im, x, y, mix(ramp('qc_charlevoix_birch', 1.6), ramp('qc_dusk', 8.0), 0.35))
    for x in (BAY_X - 3, BAY_X + 2, BAY_X + 6, BAY_X + 9, BAY_X + 13):
        if x < N:
            put(im, x, HORIZON, ramp('qc_lamp', 3.4))


def bay_water(x, y):
    """The bay behind the track: pale gold sheen at the far shore deepening toward the land, as the river does."""
    t = (y - HORIZON - 1) / 12.0
    return ramp('qc_river', 8.4 - 3.4 * min(1.0, max(0.0, t)) ** 0.8)


def bay(im, art):
    for y in range(HORIZON + 1, RAIL):
        for x in range(BAY_X - 6, N):
            put(im, x, y, bay_water(x, y))
    # a few still floes on the bay, small and far: level dashes with a dark near edge
    rnd = random.Random(17)
    for row in (34, 36, 38, 41):
        x = BAY_X - 6 + rnd.randint(0, 4)
        while x < N:
            w = rnd.randint(2, 5) + (row - 33) // 3
            for i in range(w):
                c = ramp('qc_charlevoix_ice', 5.6 + 0.4 * (row - 34) / 7)
                if i in (0, w - 1):
                    c = mix(c, bay_water(x + i, row), 0.5)
                put(im, x + i, row, mix(c, ramp('qc_river', 9.0), 0.3))
                if row >= 38:
                    put(im, x + i, row + 1, mix(ramp('qc_charlevoix_ice', 2.6), bay_water(x + i, row + 1), 0.4))
            x += w + rnd.randint(3, 7)


# ---- the hills: Gaussian domes, far ones hazed, forest from large smooth noise

# (centre x, crest row, half-width, haze 0..1, seed), far ones first
HILLS = {
    False: [(70, 13.0, 15, 0.7, 7, HORIZON + 1),
            (38, 27.5, 17, 0.7, 1, LAND + 1), (15, 29.0, 13, 0.7, 2, LAND + 1),
            (27, 26.5, 17, 0.3, 4, LAND + 1), (49, 29.0, 13, 0.15, 5, LAND + 1), (-3, 9.0, 15, 0.0, 6, LAND + 1)],
    True: [(70, 9.0, 15, 0.7, 7, HORIZON + 1),
           (40, 17.0, 18, 0.7, 1, LAND + 1), (14, 21.0, 13, 0.7, 2, LAND + 1),
           (31, 12.0, 19, 0.3, 4, LAND + 1), (50, 24.0, 13, 0.15, 5, LAND + 1), (2, 4.0, 21, 0.0, 6, LAND + 1)],
}


def hill_top(h, x):
    """A rounded dome: level at its crest, its flanks easing into the fields."""
    cx, crest, w, haze, seed, base = h
    u = (x + 0.5 - cx) / w
    prof = max(0.0, 1.0 - u * u) ** 1.6
    return base - (base - crest) * prof + 0.4 * (vnoise(x, seed, 3.0, 50 + seed) - 0.5)


def hills(im, art):
    """Each hill a dark forest of spruce in large smooth shades, lighter on its west side, with big lilac patches of
    bare birch with snow showing through, a faint upright grain of trunks, a rose glow on its crest and a few dark
    spruce tips standing up from it at uneven spacing. Far hills melt toward the dusk."""
    drawn_shore = False
    for h in HILLS[art]:
        cx, crest, w, haze, seed, base = h
        if base == LAND + 1 and not drawn_shore:
            far_shore(im, art)                    # across the bay, in front of the far cape, behind the near hills
            drawn_shore = True
        rnd = random.Random(seed)
        for x in range(N):
            top = hill_top(h, x)
            if top > base - 0.5:
                continue
            ty = int(math.floor(top))
            tip = haze < 0.2 and rnd.random() < 0.22 and top < base - 3
            if tip and ty - 1 >= 0:
                c = ramp('qc_charlevoix_spruce', 1.6)
                if haze:
                    c = mix(c, mix(ramp('qc_dusk', 5.6), sky_colour(art, ty - 1), 0.4), haze * 0.85)
                put(im, x, ty - 1, c, 0.85)
            for y in range(max(0, ty), base):
                d = y + 0.5 - top                                    # rows under the crest
                n = vnoise(x * 0.8, y * 1.2, 6.0, 60 + seed)          # large smooth shades
                m = vnoise(x * 0.9, y * 0.8, 5.0, 80 + seed)          # spruce stands and bare hardwood slopes
                grain = vnoise(x * 1.0, y * 0.3, 1.4, 40 + seed) - 0.5     # trunks: a faint upright grain
                left = 0.5 + 0.5 * math.tanh((cx - x) / max(3.0, w * 0.5))   # the side toward the west light
                low = min(1.0, d / 14.0)
                spruce = ramp('qc_charlevoix_spruce', 1.8 + 1.5 * left + 0.7 * (n - 0.5) + 0.4 * grain - 0.5 * low)
                hard = ramp('qc_charlevoix_birch', 3.3 + 1.4 * left + 0.5 * (n - 0.5) + 0.9 * grain - 0.7 * low)
                c = mix(spruce, hard, smoothstep((m - 0.5) / 0.07))
                a = 1.0
                glow = max(0.0, 1.0 - d / 3.0) * (0.25 + 0.45 * left)  # the crest catches the rose light
                c = mix(c, ramp('qc_dusk', 6.4), glow * 0.6)
                if d < 1.0:
                    a = min(1.0, d + 0.45)                            # anti-aliased against what lies behind
                if haze:
                    c = mix(c, mix(ramp('qc_dusk', 5.6), sky_colour(art, y), 0.4),
                            haze * (0.85 - 0.25 * min(1, d / 10)))
                put(im, x, y, c, a)


# ---- the fields at the hills' foot, the embankment, the track, the beach

def snow_lit(x, y, base):
    """The snow's colour: base step on qc_snow, warmer toward the west."""
    return ramp('qc_snow', base + 0.6 * vnoise(x * 0.6, y * 1.5, 6.0, 90))


def field_edge(y):
    """The fields' right-hand edge at row y: the shore curving away into the bay."""
    return BAY_X - 6 + 1.1 * (y - LAND) + 0.04 * (y - LAND) ** 2


def ground(im, art):
    # the fields: snow sloping down from the hills' foot to the track, shaded blue-lilac at the foot, rose toward
    # the track; a soft drift shadow across them; their edge on the bay a pale rim of shore ice
    for y in range(LAND - 1, RAIL - 1):
        edge = field_edge(y)
        for x in range(N):
            if x + 0.5 > edge + 1:
                continue
            u = (y - LAND + 1) / (RAIL - LAND)
            st = 3.6 + 1.6 * u + 0.5 * (vnoise(x * 0.5, y * 2.0, 7.0, 90) - 0.5)
            drift = vnoise(x * 0.35, y * 2.5, 5.0, 91)
            if drift > 0.66:
                st -= 0.9 * smoothstep((drift - 0.66) / 0.1)
            c = ramp('qc_snow', st)
            if x + 0.5 > edge:
                c = mix(ramp('qc_snow', 6.4), bay_water(x, y), 0.3)
            put(im, x, y, c)
    for x in range(N):
        if x + 0.5 < field_edge(LAND):
            put(im, x, LAND - 1, ramp('qc_snow', 2.8), 0.5)          # a soft blue hollow along the hills' foot
    # the embankment: a low bank of snow under the track, its top lit
    for x in range(N):
        put(im, x, RAIL - 1, ramp('qc_snow', 6.0 + 0.5 * vnoise(x * 0.6, 1, 5.0, 94)))
        put(im, x, RAIL, ramp('qc_charlevoix_birch', 0.8))                 # the rail, a dark line
        put(im, x, RAIL + 1, ramp('qc_snow', 3.2))                         # its shaded face
    # the beach: snow, rose-cream where the glow lies, a blue line of shore ice at its edge
    for y in range(BANK, SHORE):
        for x in range(N):
            put(im, x, y, ramp('qc_snow', 6.8 - 0.7 * (y - BANK) + 0.6 * (vnoise(x * 0.6, y * 1.5, 6.0, 95) - 0.5)))
    for x in range(N):
        put(im, x, SHORE, ramp('qc_snow', 3.8 + 0.8 * vnoise(x, 3, 3.0, 92)))
    # a few dark rocks half buried on the beach
    for x, y in ((7, 48), (8, 48), (27, 47), (55, 48), (56, 48)):
        put(im, x, y, ramp('qc_charlevoix_birch', 1.6))


# ---- the farmhouses: white walls, snowy roofs with a dark trim line, one lit window, a chimney

HOUSE = ['....c.....',
         '..SSSSSSS.',
         '.SSSSSSSSS',
         'tttttttttt',
         'WWWWWWWWWw',
         'WWLWWWDWWw',
         'WWlWWWDWWw']


def houses(im, art):
    out = []
    spots = [(2, LAND - 4), (31, LAND - 3)] if not art else [(2, LAND - 4), (31, LAND - 3)]
    for x0, y0 in spots:
        legend = {'S': ramp('qc_snow', 8.6), 't': ramp('qc_charlevoix_red', 1.6),
                  'W': ramp('qc_charlevoix_wall', 6.2), 'w': ramp('qc_charlevoix_wall', 3.6),
                  'L': ramp('qc_window', 8.4), 'l': ramp('qc_window', 6.8),
                  'D': ramp('qc_charlevoix_red', 2.4), 'c': ramp('qc_charlevoix_red', 1.2)}
        for j, row in enumerate(HOUSE):
            for i, ch in enumerate(row):
                if ch in legend:
                    put(im, x0 + i, y0 - len(HOUSE) + 1 + j, legend[ch])
        # the window's light on the snow in front
        for i, a in ((1, 0.3), (2, 0.5), (3, 0.3)):
            put(im, x0 + i, y0 + 1, ramp('qc_window', 7.0), a)
        out.append((x0 + 4.5, y0 - len(HOUSE) + 1))
    return out


CHIMNEYS = {False: [(6.5, LAND - 10), (35.5, LAND - 9)], True: [(6.5, LAND - 10), (35.5, LAND - 9)]}


def smoke(im, art, b, cx, top, seed, side, H):
    """Smoke from a chimney: one soft unbroken column, dense at the chimney, widening as it climbs, its curls drifting
    up half a row a pose (16 rows a loop, so it joins) (ile_dorleans.py's)."""
    rise = 0.5 * b
    swell = 0.86 + 0.14 * math.cos(2 * math.pi * (b / BEATS + seed * 0.13))
    for y in range(max(0, int(top - H)), int(top)):
        up = top - y
        w = 0.8 + 0.10 * up
        lean = side * 0.010 * up * up
        drift = 0.6 * math.sin(2 * math.pi * ((y + rise) / 16.0 + seed * 0.3))
        mid = cx + lean + drift * smoothstep(up / 8)
        curl = 0.78 + 0.22 * math.cos(2 * math.pi * ((y + rise) / 8.0 + seed * 0.21))
        fade = smoothstep((up + 0.6) / 1.6) * (1 - smoothstep((up - 0.35 * H) / (0.65 * H)))
        for x in range(int(mid - w - 2), int(mid + w + 3)):
            d = abs(x + 0.5 - mid) / (w + 0.35)
            a = math.exp(-2.2 * d * d) * curl * fade * swell * 0.9 * still_fade(x, y, art)
            if a < 0.04:
                continue
            lit = smoothstep((mid - (x + 0.5)) / w * 0.8 + 0.4)
            c = mix(ramp('qc_snow', 9.4 - 2.0 * smoothstep(up / 14)), ramp('qc_dusk', 8.2), 0.3 * lit)
            put(im, x, y, c, a)


# ---- the river: water, floes in rows sliding slowly (floe_paint from levis_ferry.py)

def water_colour(x, y):
    t = (y - SHORE - 1) / 14.0
    return ramp('qc_river', 2.6 - 2.2 * min(1.0, max(0.0, t)) ** 0.7)


def poly_mask(pts):
    """The pixels whose centres lie inside a polygon [(x, y)], relative to its own frame."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    out = set()
    for y in range(int(math.floor(min(ys))), int(math.ceil(max(ys))) + 1):
        for x in range(int(math.floor(min(xs))), int(math.ceil(max(xs))) + 1):
            px, py, inside = x + 0.5, y + 0.5, False
            j = len(pts) - 1
            for i in range(len(pts)):
                (xi, yi), (xj, yj) = pts[i], pts[j]
                if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi:
                    inside = not inside
                j = i
            if inside:
                out.add((x, y))
    return out


def floe_shape(rnd, w, h):
    """An angular broken sheet w wide and h deep: a level near edge, ends broken off at a slant, a jagged far edge."""
    bl = (-w / 2 + rnd.uniform(0.0, 0.25) * w, h / 2)
    br = (w / 2 - rnd.uniform(0.0, 0.25) * w, h / 2)
    le = (-w / 2, h / 2 - rnd.uniform(0.3, 0.7) * h)
    re = (w / 2, h / 2 - rnd.uniform(0.3, 0.7) * h)
    n = rnd.choice((2, 3, 3, 4))
    xs = sorted(rnd.uniform(-0.42, 0.42) * w for _ in range(n))
    top = [(x, -h / 2 + rnd.uniform(0.0, 0.55) * h) for x in xs]
    return [bl, le] + top + [re, br]


# rows of floes: (centre row, period P = pixels a loop, floes per period, width range); they drift right
PACK_ROWS = [(53.0, 16, 1, (6, 9)), (55.5, 16, 1, (9, 12)), (58.5, 32, 2, (11, 15)), (62.5, 32, 1, (18, 23)),
             (66.0, 32, 1, (24, 28))]


def _pack():
    rnd = random.Random(29)
    out = []
    for yc, period, count, (w0, w1) in PACK_ROWS:
        x = rnd.uniform(0, period)
        for i in range(count):
            w = rnd.uniform(w0, w1)
            depth = (yc - SHORE) / (N - SHORE)
            h = max(2.5, w * (0.26 + 0.12 * depth))
            pts = floe_shape(rnd, w, h)
            out.append(dict(x=x % period, y=yc + rnd.uniform(-1.4, 1.4), period=period, row=len(out),
                            mask=poly_mask(pts), tone=rnd.uniform(-0.6, 0.6), thick=1 if depth < 0.5 else 2))
            x += period / count + rnd.uniform(-2, 2)
    return out


PACK = _pack()


def shift_of(period, b, row):
    """How far a row has drifted at pose b: the slow rows (16 px a loop) step on alternate poses, row by row."""
    if period == 16:
        return (b + row % 2) // 2 - row % 2
    return (period * b) // BEATS


def floe_paint(im, cells, ox, oy, depth, tone, thick):
    """Paint a floe's cells {(dx, dy)} at (ox, oy): the top surface, a bright far edge, a shaded near side `thick`
    rows deep. Each row's two end pixels are half water, so a floe sliding a pixel sideways changes no pixel by much
    (levis_ferry.py's)."""
    shown = {(dx + ox, dy + oy) for dx, dy in cells if dy + oy > SHORE}
    warm = max(0.0, 1.0 - depth * 1.4)
    haze = 0.25 * max(0.0, 1.0 - depth * 2.4) ** 1.2

    def tint(c, x, y):
        return mix(mix(c, ramp('qc_river', 9.0), 0.35 * warm), water_colour(x, y), haze)

    for (x, y) in shown:
        end = (x - 1, y) not in shown or (x + 1, y) not in shown
        top_edge = not end and all((x + i, y - 1) not in shown and (x + i, y) in shown for i in (-1, 0, 1))
        st = 5.6 + 0.4 * tone + 0.6 * vnoise((x - ox) * 0.7, (y - oy) * 1.5, 3.0, 31) - 0.6 * depth
        c = ramp('qc_charlevoix_ice', 7.1 + 0.2 * tone) if top_edge else ramp('qc_charlevoix_ice', st)
        if end:
            c = mix(c, water_colour(x, y), 0.5)
        put(im, x, y, tint(c, x, y))
    for (x, y) in shown:
        for t in range(1, thick + 1):
            q = (x, y + t)
            if q not in shown and (x, y + t - 1) in shown:
                put(im, x, y + t, tint(ramp('qc_charlevoix_ice', 2.2 if t == 1 else 2.6), x, y + t))


def river(im, b):
    for y in range(SHORE + 1, N):
        for x in range(N):
            put(im, x, y, water_colour(x, y))
    for f in sorted(PACK, key=lambda f: f['y']):
        x0 = f['x'] + shift_of(f['period'], b, f['row'])
        for rep in range(-2, N // f['period'] + 3):
            ox = int(math.floor(x0 + rep * f['period']))
            if ox + 12 < 0 or ox - 12 >= N:
                continue
            oy = int(math.floor(f['y']))
            floe_paint(im, f['mask'], ox, oy, (oy - SHORE) / (N - SHORE), f['tone'], f['thick'])
    # the shore ice: a pale fringe along the beach's edge, over the floes
    for x in range(N):
        put(im, x, SHORE + 1, ramp('qc_charlevoix_ice', 5.0 + 0.8 * vnoise(x, 5, 3.0, 93)), 0.8)


# ---- the train: a locomotive and three coaches, drawn in columns, front to the right

LOCO = 12
COACH = 13
GAP = 1
COACHES = 3
TRAIN = LOCO + COACHES * (COACH + GAP)        # columns from the last coach's tail to the locomotive's nose
ROOF = RAIL - 7                               # the roof's row
SPEED_PX = 5                                  # columns a pose


def coach_px(rnd):
    """One coach, 13 columns: a teal roof, cream above and below one long band of lit windows (thin amber posts at
    uneven spacing), a teal lower body, a dark undercarriage with its wheels. {(dx, dy): colour}, dy from ROOF."""
    px = {}
    posts = {4, 8} if rnd.random() < 0.5 else {3, 7, 10}
    for dx in range(COACH):
        end = dx in (0, COACH - 1)
        if not end:
            px[(dx, 0)] = ramp('qc_charlevoix_teal', 2.2 - 0.6 * (dx in (1, COACH - 2)))
        px[(dx, 1)] = ramp('qc_charlevoix_cream', 6.8 if not end else 5.6)
        for j, st in ((2, 8.6), (3, 7.6)):
            if end:
                px[(dx, j)] = ramp('qc_charlevoix_cream', 6.2 - 0.6 * (j - 2))
            elif dx in posts:
                px[(dx, j)] = ramp('qc_window', st - 1.3)
            else:
                px[(dx, j)] = ramp('qc_window', st + 0.5 * (dx % 3 == 1))
        px[(dx, 4)] = ramp('qc_charlevoix_cream', 6.0 if not end else 5.0)
        px[(dx, 5)] = ramp('qc_charlevoix_teal', 3.6 if not end else 2.8)
        px[(dx, 6)] = ramp('qc_charlevoix_teal', 0.4 if dx in (1, 3, COACH - 4, COACH - 2) else 1.2)
    return px


def loco_px():
    """The locomotive, 12 columns, nose to the right: a deep teal hood with a snowy roof, a cream band and a warm red
    stripe along its side, the cab at the front with its raked windscreen and a side window, a headlamp at the nose's
    foot, an exhaust stack aft."""
    rows = ['..s.........',
            '.sSSSSSSSS..',
            'TTTTTTTTTTg.',
            'TTTTTTTwwTgg',
            'CCCCCCCCCCCC',
            'RRRRRRRRRRRH',
            'ttttttttttpp',
            'bbbBbbbbBbbb']
    legend = {'s': ramp('qc_charlevoix_teal', 0.4), 'S': ramp('qc_snow', 7.4),
              'T': ramp('qc_charlevoix_teal', 3.2), 'g': ramp('qc_snow', 6.6), 'w': ramp('qc_window', 7.6),
              'C': ramp('qc_charlevoix_cream', 7.0), 'R': ramp('qc_charlevoix_red', 3.6),
              'H': ramp('qc_lamp', 9.6), 't': ramp('qc_charlevoix_teal', 1.8), 'p': ramp('qc_charlevoix_teal', 3.0),
              'b': ramp('qc_charlevoix_teal', 1.2), 'B': ramp('qc_charlevoix_teal', 0.4)}
    return {(i, j - 1): legend[ch] for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in legend}


def _train():
    """The whole train {(dx, dy): colour}, dx from the last coach's tail (0) to the nose (TRAIN - 1)."""
    rnd = random.Random(4)
    px = {}
    x = 0
    for c in range(COACHES):
        for (dx, dy), col in coach_px(rnd).items():
            px[(x + dx, dy)] = col
        x += COACH
        for dy in range(1, 6):                          # the gangway between cars, in shade
            px[(x, dy)] = ramp('qc_charlevoix_cream', 5.2 if dy < 5 else 2.4)
        px[(x, 6)] = ramp('qc_charlevoix_teal', 1.2)
        x += GAP
    for (dx, dy), col in loco_px().items():
        px[(x + dx, dy)] = col
    return px


TRAIN_PX = _train()


def nose(b):
    """The column just past the nose at pose b: the train enters on the left two poses before the loop's start and
    has left on the right by pose 22; the shore is quiet from then to the join."""
    t = (b + 2) % BEATS
    return SPEED_PX * t


def train(im, b):
    x0 = nose(b) - TRAIN
    for (dx, dy), c in TRAIN_PX.items():
        put(im, x0 + dx, ROOF + dy, c)


def train_light(im, b):
    """The coaches' window light on the snow of the embankment and the beach beside them, and the headlamp's beam on the
    snow and rails ahead: both soft, lifting the snow toward the lamp's warm cream."""
    x0 = nose(b) - TRAIN
    lit = np.zeros(N + 40)
    for c in range(COACHES):
        a, z = x0 + c * (COACH + GAP) + 1, x0 + c * (COACH + GAP) + COACH - 1
        for x in range(int(a) - 2, int(z) + 3):
            if 0 <= x < N:
                lit[x] = max(lit[x], smoothstep((x + 0.5 - a + 2) / 3.0) * smoothstep((z - x - 0.5 + 2) / 3.0))
    for x in range(N):
        if lit[x] <= 0:
            continue
        for y, s in ((RAIL + 1, 0.7), (RAIL + 2, 0.55), (BANK + 1, 0.42), (BANK + 2, 0.28), (BANK + 3, 0.16)):
            put(im, x, y, ramp('qc_window', 8.6), lit[x] * s * 0.75)
    # the headlamp's beam: a cone along the track ahead, fading with distance
    nx, ny = nose(b), RAIL - 2
    for x in range(nx, min(N, nx + 22)):
        dist = x + 0.5 - nx
        reach = smoothstep((20 - dist) / 9.0) * smoothstep((dist + 0.5) / 2.0)
        half = 0.8 + 0.16 * dist
        for y in range(ny - 3, BANK + 3):
            off = abs(y + 0.5 - (ny + 0.4 + 0.12 * dist))
            a = reach * smoothstep((half + 1.3 - off) / 2.6) * 0.55
            if a > 0.02 and y >= ny - 1:
                put(im, x, y, ramp('qc_lamp', 9.4), a)


def exhaust(im, b, art):
    """The locomotive's exhaust: soft puffs left in the air where the stack passed, rising slowly, widening and
    thinning, so a plume trails back over the coaches and fades."""
    field = {}
    for age in range(0, 7):
        t = (b - age + 2) % BEATS
        if not 1 <= t <= 25:
            continue
        sx = SPEED_PX * t - TRAIN + COACHES * (COACH + GAP) + 2.5
        sy = ROOF - 1.0 - 0.7 * age
        r = 0.9 + 0.45 * age
        st = 0.85 * (1 - age / 7.0)
        for y in range(int(sy - r - 2), int(sy + r + 3)):
            for x in range(int(sx - r - 3), int(sx + r + 3)):
                u = math.hypot((x + 0.5 - sx) / (r * 1.6), (y + 0.5 - sy) / r)
                u += 0.5 * (vnoise((x - sx) * 1.3 + 7 * t, (y - sy) * 1.3, 1.6, 17) - 0.5)
                al = st * max(0.0, min(1.0, (1.0 - u) * 2.0))
                if al > field.get((x, y), 0):
                    field[(x, y)] = al
    for (x, y), al in field.items():
        put(im, x, y, ramp('qc_snow', 8.8), min(0.6, al) * still_fade(x, y, art))


# ---- crows on the beach: they lift as the train comes, wheel out over the ice, settle behind it

CROW = {
    'sit': ['..kk',
            'kkk.'],
    'up': ['k...k',
           '.k.k.',
           '..k..'],
    'level': ['kk.kk',
              '..k..'],
}
CROWS = [(18, 49), (34, 49), (49, 49)]       # where each sits (its left column, its top row)
FLIGHT = [(0, 0, 'sit'), (2, 2, 'up'), (5, 3, 'level'), (8, 4, 'up'), (11, 6, 'level'), (14, 7, 'up'),
          (16, 8, 'level'), (17, 9, 'up'), (16, 10, 'level'), (13, 10, 'up'), (9, 9, 'level'), (5, 7, 'up'),
          (2, 5, 'level'), (0, 3, 'up'), (-1, 2, 'level'), (0, 0, 'sit')]


def crows(im, b):
    for i, (cx, cy) in enumerate(CROWS):
        t = (b + 2) % BEATS
        lift = int(math.ceil((cx - 8) / SPEED_PX))        # the pose the nose comes within 8 columns
        age = t - lift
        dx, dy, pose = FLIGHT[age] if 0 <= age < len(FLIGHT) else (0, 0, 'sit')
        rows = CROW[pose]
        mirror = 8 <= age < 15
        for j, row in enumerate(rows):
            for k, ch in enumerate(row[::-1] if mirror else row):
                if ch == 'k':
                    put(im, cx + dx + k, cy + dy + j - (1 if pose != 'sit' else 0), ramp('qc_charlevoix_crow', 1.4))


# ---- a frame

_BACK = {}


def back(art):
    if art not in _BACK:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(sky_colour(art, y))
        clouds(im, art)
        bay(im, art)
        hills(im, art)
        ground(im, art)
        houses(im, art)
        _BACK[art] = im
    return _BACK[art].copy()


def frame_at(b, art):
    im = back(art)
    for (cx, top), seed, side in zip(CHIMNEYS[art], (1, 2), (1, 1)):
        smoke(im, art, b, cx, top, seed, side, 22 if (art or cx < 10) else 9)
    river(im, b)
    train_light(im, b)
    train(im, b)
    exhaust(im, b, art)
    crows(im, b)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            b = beat(k)
            if b not in poses:
                poses[b] = np.clip(frame_at(b, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'shore')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
