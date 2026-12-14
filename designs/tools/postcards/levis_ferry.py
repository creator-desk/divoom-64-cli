"""levis-ferry: River Crossing, a design of the Québec series.

The picture. Dusk on the St. Lawrence at Québec, the river packed with broken ice. A stout ferry of our own crosses it
from right to left, big and close, seen from the water off its port bow: a broad cream hull with a deep teal band, a
rounded superstructure of two decks with long rows of warm lit windows, snow on its roofs, a raked red funnel blowing a
soft plume of white steam back over its stern, and two small steady navigation lights, red and green. Its bow rides up
onto a floe and cracks it. All round it the river is a field of angular floes, white and lilac, each with a bright far
edge and a dark near side, with dark blue-pink water in the cracks, the ferry's lead and its wake. Far behind, across
the river, the old city stands on its cliff: the château's green roofs, the upper town's lit windows along the cliff
top, a lit street climbing the cliff and the lower town's lights along the shore, under a sky that runs from deep
blue overhead through violet and rose to gold at the horizon. No name, number, flag or operator's colours anywhere.

Something alive. Four gulls follow the ferry, gliding and banking over its stern and wake.

The story, once a loop (48 frames at 200 ms), told in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the bow rides up onto a floe that lies across its lead. A crack
runs out from under the stem along the floe, it splits, and the near half rears up to show its broken blue edge while
the far half is pushed off behind the bow, in a spray of ice chips and dark water that rises and falls back. The near
half settles and drifts back along the hull into the wake, the next floe drifts up the lead into place, and the bow
rides onto it at the join.
All the while the ice slides past (the ferry moves; the camera goes with it), nearer floes faster than far ones, the
funnel's steam puffs and drifts back, the gulls glide and bank, and the city's lights stay steady.

How it is drawn. The ferry is described in screen columns along its waterline W(x), which climbs gently from the bow to
the far stern, with every height scaled by the column's distance (`scale`), so it stands at a three-quarter angle with
no rotated sprite. The floes are broken sheets (`floe_shape`): a level near edge over a shaded side face, ends broken
off at a slant and a jagged far edge. They lie in rows; each row repeats every P pixels and slides P pixels a loop, P
smaller toward the horizon, so the loop joins and the ice has depth. So that the sliding ice never flashes, each row
of a floe ends in a pixel half water, and its top, ends, side and the water each lie within 20 L* of the next
(`floe_paint`). Every material is a ramp from the dusk's blue shade to its lit colour.

The face. The clock and the date sit on the still deep-blue sky. The château and its cliff rise in the left-hand
column; between x 10 and 54 the city stays below row 28, and the funnel's steam is blown back level until it is past
column 54, where it may rise. Everything that moves stays below row 28 there. The art version raises the cliff and the
château, lights a few clouds and lets the steam rise into the sky.

Ramps: the series' qc_dusk, qc_snow, qc_window, qc_lamp and qc_river (from dufferin_slide.py), its qc_rock and
qc_copper for the cliff and the château, and this design's qc_ferry_cream, qc_ferry_teal, qc_ferry_red and
qc_ferry_ice.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'levis-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "River Crossing", "category": "creative",
        "description": "A lit ferry ploughs through the ice floes of the St. Lawrence at dusk, its bow cracking a "
                       "floe, gulls following, the old city's lights on the cliff behind. #quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (from dufferin_slide.py): blue-white snow, pink-gold dusk, warm window light

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    'qc_river': pk.make_ramp(['#2A2C78', '#54469A', '#9A64AA', '#E08CA4', '#FFB894', '#FFDCA8']),
    'qc_copper': pk.make_ramp(['#0C2236', '#163C4C', '#24625E', '#3E8C78', '#7CC0A0', '#C4ECCC']),
    'qc_rock': pk.make_ramp(['#0E1040', '#1E1E56', '#36306C', '#56467E', '#7E6288', '#AE8A94']),
})

# ---- this design's: the ferry in our own colours, and the river's ice

pk.register_ramps({
    # the hull and the superstructure: cream, lilac in the shade, warm where the gold sky lights it
    'qc_ferry_cream': pk.make_ramp(['#2C2460', '#5A4C8C', '#9C8CB8', '#D8C4CC', '#F6E2D2', '#FFF8EA']),
    # the hull's broad band, deep teal
    'qc_ferry_teal': pk.make_ramp(['#061A2A', '#0A3040', '#0F4A56', '#18686C', '#2E8E86', '#7CC8B4']),
    # the funnel, a warm red
    'qc_ferry_red': pk.make_ramp(['#2A0A26', '#5E1230', '#9A2038', '#CC3C40', '#EE6E54', '#FFB088']),
    # the floes: blue side faces, lilac tops, pink-cream far edges; and the fresh broken edge, ice blue
    'qc_ferry_ice': pk.make_ramp(['#141C5C', '#283A8C', '#5268B8', '#8E98D6', '#C8BCE4', '#F0D8E4', '#FFF4EE']),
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


HORIZON = 31          # the far shore's foot; the river begins on the next row


def clouds(im, art):
    if not art:
        return
    for cx, cy, w in ((44, 15, 13), (24, 19, 9), (58, 9, 7)):
        for y in range(cy - 2, cy + 2):
            for x in range(int(cx - w), int(cx + w) + 1):
                u = ((x - cx) / w) ** 2 + ((y - cy + 0.5) / 1.5) ** 2 + 0.6 * (vnoise(x, y * 3, 3, 8) - 0.5)
                if u < 1:
                    put(im, x, y, ramp('qc_dusk', 6.6 if y >= cy else 4.6), 0.7)
    for x, y in ((31, 3), (48, 6), (20, 9), (59, 2), (38, 8), (10, 4)):
        put(im, x, y, '#8C90D8', 0.6)


# ---- the old city across the river

def cliff_top(x, art):
    """The cliff's top row at column x: a plateau on the left, falling steeply to the lower town."""
    edge, top, foot = (25.0, 20.0, 28.0) if art else (10.5, 20.0, 28.0)
    t = smoothstep((x - edge) / 3.0)
    return top + (foot - top) * t + 0.5 * vnoise(x, 1, 3.0, 4)


def _houses(seed, x0, x1, foot, tall):
    """A roofline of small houses: (left, width, top row, roof)."""
    rnd = random.Random(seed)
    out, x = [], x0
    while x < x1:
        w = rnd.choice((3, 4, 4, 5, 6))
        out.append((x, w, foot - rnd.choice(tall), rnd.random() < 0.6))
        x += w
    return out


def houses(im, rows, foot, lights, rnd):
    for x0, w, top, steep in rows:
        for x in range(x0, x0 + w):
            if not 0 <= x < N:
                continue
            u = abs(x + 0.5 - (x0 + w / 2)) / (w / 2)
            t = top - (1 if steep and u < 0.5 else 0)
            for y in range(t, foot + 1):
                c = ramp('qc_rock', 2.4 + (0.5 if x < x0 + w / 2 else 0) + 0.3 * (y - t) / 4)
                if y == t:
                    c = ramp('qc_snow', 3.6 if x < x0 + w / 2 else 2.8)
                put(im, x, y, c)
        for j in range(2):
            x, y = x0 + 1 + rnd.randint(0, max(0, w - 3)), top + 1 + rnd.randint(0, max(0, foot - top - 2))
            if rnd.random() < 0.75 and 0 <= x < N and not any(abs(x - u) < 2 and abs(y - v) < 2 for u, v in lights):
                put(im, x, y, ramp('qc_window', 7.2 + 2.4 * rnd.random()))
                lights.append((x, y))


def city(im, art):
    """The old city across the river: the cliff and its plateau, the château on it, the upper town's roofs along
    the cliff top, a lit street climbing the cliff, the lower town along the shore. Its lights are single warm dots,
    never two side by side, and steady."""
    rnd = random.Random(11)
    lights = []
    # the cliff: rock, darker low down, with a few long snow ledges
    for x in range(N):
        ct = cliff_top(x, art)
        for y in range(int(ct), HORIZON + 1):
            if y + 0.5 < ct:
                continue
            n = vnoise(x * 0.8, y * 1.6, 2.5, 21)
            ledge = abs((y - ct) - 3.0 - 0.25 * x) < 0.5 and n > 0.4 and art
            c = ramp('qc_rock', 2.0 + 1.0 * n - 0.06 * (y - ct)) if not ledge else ramp('qc_snow', 3.2)
            put(im, x, y, c)
        put(im, x, int(ct), ramp('qc_snow', 4.2), 0.8)
    # the upper town's roofs along the plateau's edge, behind the château
    if art:
        houses(im, _houses(3, 17, 27, 20, (2, 3, 3)), 20, lights, rnd)
        street = [(13 + i, 21 + i // 2) for i in range(0, 14, 2)]
    else:
        houses(im, _houses(3, 6, 11, 20, (1, 2)), 20, lights, rnd)
        street = []
    for x, y in street:
        put(im, x, y, ramp('qc_lamp', 7.0))
        lights.append((x, y))
    # the lower town along the shore
    houses(im, _houses(7, 9 if not art else 22, N + 2, HORIZON - 1, (2, 3, 3, 4)), HORIZON - 1, lights, rnd)
    # the shore: a thin line of shore ice at the river's edge
    for x in range(N):
        put(im, x, HORIZON, ramp('qc_snow', 4.6), 0.7)
    chateau(im, art)


def chateau(im, art):
    """The château on the cliff top, small and far: a tall tower with a steep green roof, a long wing with green
    roofs and turrets, warm windows. Hand-drawn for each version."""
    legend = {
        'G': ramp('qc_copper', 3.6), 'g': ramp('qc_copper', 2.0), 'S': ramp('qc_snow', 6.2),
        'B': ramp('qc_rock', 3.6), 'b': ramp('qc_rock', 2.4), 'w': ramp('qc_window', 7.4), 'W': ramp('qc_window', 9.0),
    }
    if art:
        rows = [
            '.......S.......',
            '......GGg......',
            '......GGg......',
            '.....GGGgg.....',
            '.....GGGgg.....',
            '.....BWBbb.....',
            '.S...BBBbb..S..',
            'GGg..BwBbb.GGg.',
            'GGg.SBBBbbSGGg.',
            'BBbGGGGGggGBBb.',
            'BWbBwBWBwbBBWb.',
            'BBbBBBBBBbBBBb.',
            'BwbBWBwBWbBwBbS',
        ]
        x0, y0 = 4, 7
    else:
        rows = [
            '..S......',
            '.GGg.....',
            '.GGg.....',
            'GGGgg....',
            'BWBbb..S.',
            'BBBbb.GGg',
            'BwBbbSGGg',
            'GGGGGGBBb',
            'BWBwBbBwb',
            'BBBBBbBBb',
        ]
        x0, y0 = 0, 10
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                put(im, x0 + i, y0 + j, legend[ch])


# ---- the ferry, in screen columns

STEM_X = 18.0         # the stem's foot at the waterline
STERN_X = 55          # the far end of the hull


def W(x):
    """The waterline's row at column x (and the line of the ferry's lead, ahead and behind)."""
    return 54.0 - 0.2027 * (x - STEM_X)


def scale(x):
    """How large the ferry is at column x: 1 at the bow, smaller toward the far stern."""
    return 1.0 - 0.4 * (x - STEM_X) / (STERN_X - STEM_X)


def deck(x):
    """The deck edge's row at column x: the hull's height above W, with a sheer that lifts toward the bow."""
    return W(x) - 10.3 * scale(x) - 1.8 * smoothstep((26 - x) / 9)


def stem(y):
    """The stem's column at row y: raked forward at the top."""
    t = max(0.0, min(1.0, (y - deck(13)) / (W(STEM_X) - deck(13))))
    return 13.0 + 5.0 * t ** 1.5


T1_X = (21.0, 53.5)   # the main deckhouse's columns
T2_X = (25.0, 44.5)   # the bridge deck's
FUNNEL_X = (45.0, 49.0)
FUNNEL_TOP = 30.0


def tier1_top(x):
    return deck(x) - 6.4 * scale(x)


def tier2_top(x):
    return tier1_top(x) - 4.4 * scale(x)


def bow_lift(x, lift):
    """How far the hull at column x has risen as the bow rides up onto a floe (rows): all at the stem, none aft of
    the deckhouse's front, so the cabins stay put."""
    return lift * smoothstep((T1_X[0] - x) / 8.0)


def ferry_at(fx, fy, lift):
    """The ferry's colour at the continuous point (fx, fy), or None: funnel, bridge deck, deckhouse, hull."""
    s = scale(fx)
    # the funnel, raked back, lit on its left, with a dark cap
    base1 = tier1_top(fx)
    if FUNNEL_TOP <= fy < base1 + 0.3:
        rake = (base1 - fy) / (base1 - FUNNEL_TOP) * 1.2
        l, r = FUNNEL_X[0] + rake, FUNNEL_X[1] + rake
        if l <= fx < r:
            u = (fx - l) / (r - l)
            if fy < FUNNEL_TOP + 1.0:
                return ramp('qc_ferry_red', 0.8)
            return ramp('qc_ferry_red', 7.0 - 4.6 * u + (0.8 if fy < FUNNEL_TOP + 2 else 0))
    # the bridge deck: a rounded front, a snowy roof
    if T2_X[0] <= fx < T2_X[1]:
        top = tier2_top(fx) + 0.8 * smoothstep((T2_X[0] + 1.2 - fx) / 1.2)
        if top <= fy < base1:
            front = smoothstep((T2_X[0] + 2.5 - fx) / 2.5)
            if fy < top + 0.9:
                return ramp('qc_snow', 9.2 - 1.4 * (1 - s))
            if fy > base1 - 0.8:
                return ramp('qc_ferry_cream', 3.4)              # the shadow under its overhang
            return ramp('qc_ferry_cream', 6.4 + 2.8 * front - 1.4 * (1 - s))
    # the main deckhouse
    if T1_X[0] <= fx < T1_X[1]:
        top = base1 + 0.8 * smoothstep((T1_X[0] + 1.2 - fx) / 1.2)
        bot = deck(fx)
        if top <= fy < bot:
            front = smoothstep((T1_X[0] + 2.5 - fx) / 2.5)
            if fy < top + 0.9:
                return ramp('qc_snow', 9.4 - 1.6 * (1 - s))
            return ramp('qc_ferry_cream', 6.6 + 2.8 * front - 1.6 * (1 - s))
    # the hull: snow on the bulwark, the teal band, cream, and a deep teal boot-top at the waterline; a lifted bow
    # shows more of its wet forefoot
    up = bow_lift(fx, lift)
    d, w = deck(fx) - up, W(fx)
    if d <= fy < w and fx >= stem(fy + up) and fx < STERN_X + 0.6:
        h = fy - d
        bow = smoothstep((stem(fy + up) + 7.0 - fx) / 7.0)    # the bow's flare, facing the gold
        if h < 1.0:
            return ramp('qc_snow', 9.6 - 1.2 * (1 - s))           # snow on the bulwark
        if h < 1.0 + 2.8 * s:
            return ramp('qc_ferry_teal', 3.2 + 1.8 * bow - 0.8 * (1 - s))
        if fy >= w - up - 1.5 * s:
            return ramp('qc_ferry_teal', 1.6 + 0.8 * bow)
        lo = smoothstep((fy - (w - up - 4.0)) / 2.5)
        return ramp('qc_ferry_cream', 8.0 + 1.6 * bow - 1.4 * (1 - s) - 1.6 * lo)
    return None


_SUB = (0.125, 0.375, 0.625, 0.875)


def ferry(im, art, lift):
    """The ferry, supersampled so its long slanting edges run smooth; then its windows and lights, crisp."""
    for y in range(int(FUNNEL_TOP) - 1, N):
        for x in range(10, STERN_X + 3):
            acc, cnt = np.zeros(3), 0
            for sy in _SUB:
                for sx in _SUB:
                    c = ferry_at(x + sx, y + sy, lift)
                    if c is not None:
                        acc += arr(c)
                        cnt += 1
            if cnt:
                im[y, x] = im[y, x] + (acc / cnt - im[y, x]) * (cnt / 16)
    # the deckhouse's windows: long warm panes in one band, two rows tall near us
    rnd = random.Random(5)
    x = int(T1_X[0]) + 2
    while x < T1_X[1] - 1:
        wdt = rnd.choice((3, 3, 4, 4, 5))
        st = rnd.uniform(6.6, 8.2)
        for i in range(wdt):
            xx = x + i
            if xx >= T1_X[1] - 1:
                break
            u = (xx - T1_X[0]) / (T1_X[1] - T1_X[0])
            r0 = int(round(tier1_top(T1_X[0]) + 2.4 + (tier1_top(T1_X[1]) + 1.6 - tier1_top(T1_X[0]) - 2.4) * u))
            for j in range(2 if u < 0.6 else 1):
                put(im, xx, r0 + j, ramp('qc_window', st + (0.9 if j == 0 else -0.2)))
        x += wdt + 1
    # the bridge deck's windows, a narrower band, wrapping its rounded front
    rnd = random.Random(9)
    x = int(T2_X[0]) + 1
    while x < T2_X[1] - 1:
        wdt = rnd.choice((2, 3, 3, 4))
        st = rnd.uniform(7.0, 8.6)
        for i in range(wdt):
            xx = x + i
            if xx >= T2_X[1] - 1:
                break
            put(im, xx, int(round(tier2_top(xx + 0.5) + 1.7 * scale(xx + 0.5))), ramp('qc_window', st))
        x += wdt + 1
    # navigation lights, small and steady: red on the near (port) wing, green on the far wing beyond the bridge front
    put(im, int(T2_X[0]), int(round(tier1_top(T2_X[0]))) - 1, '#FF4A3E')
    put(im, int(T2_X[0]) - 1, int(round(tier2_top(T2_X[0]))) + 1, '#4CF08E')


# ---- the river: water, floes in rows, the lead

def water_colour(x, y):
    t = (y - HORIZON - 1) / 16.0
    return ramp('qc_river', 7.6 - 6.6 * min(1.0, max(0.0, t)) ** 0.6)


def lead_band(x):
    """The ferry's lead, open water with brash: (top, bottom) rows at column x."""
    w = W(x)
    if x < STEM_X:
        return w - 2.2, w + 3.0
    if x <= STERN_X:
        return w - 1.0, w + 3.2
    return w - 1.6 - 0.1 * (x - STERN_X), w + 2.2 + 0.14 * (x - STERN_X)


def in_lead(x, y):
    t, b = lead_band(x)
    return t <= y + 0.5 <= b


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
    """An angular broken sheet w wide and h deep, as a polygon about (0, 0): a near edge that lies level (seen low,
    a sheet's near edge runs along the water), ends broken off at a slant, and a jagged far edge of a few straight
    pieces."""
    bl = (-w / 2 + rnd.uniform(0.0, 0.25) * w, h / 2)
    br = (w / 2 - rnd.uniform(0.0, 0.25) * w, h / 2)
    le = (-w / 2, h / 2 - rnd.uniform(0.3, 0.7) * h)
    re = (w / 2, h / 2 - rnd.uniform(0.3, 0.7) * h)
    n = rnd.choice((1, 2, 2, 3))
    xs = sorted(rnd.uniform(-0.38, 0.38) * w for _ in range(n))
    top = [(x, -h / 2 + rnd.uniform(0.0, 0.4) * h) for x in xs]
    return [bl, le] + top + [re, br]


# rows of the pack: (centre row, period P = pixels a loop, floes per period, width range)
PACK_ROWS = [(32.8, 16, 2, (5, 7)), (35.0, 16, 2, (6, 8)), (38.0, 16, 1, (9, 12)), (41.5, 24, 2, (9, 12)),
             (45.5, 24, 1, (14, 18)), (49.5, 32, 1, (17, 21)), (54.5, 32, 1, (21, 25)), (60.0, 32, 1, (23, 27)),
             (66.0, 32, 1, (25, 29))]


def _pack():
    rnd = random.Random(23)
    out = []
    for yc, period, count, (w0, w1) in PACK_ROWS:
        x = rnd.uniform(0, period)
        for i in range(count):
            w = rnd.uniform(w0, w1)
            depth = (yc - HORIZON) / (N - HORIZON)
            h = max(2.0, w * (0.26 + 0.14 * depth))
            pts = floe_shape(rnd, w, h)
            out.append(dict(x=x % period, y=yc + rnd.uniform(-1.2, 1.2) * (0.4 + depth), period=period, pts=pts,
                            mask=poly_mask([(px + 0.0, py + 0.0) for px, py in pts]), tone=rnd.uniform(-0.6, 0.6),
                            thick=1 if depth < 0.55 else 2))
            x += period / count + rnd.uniform(-2, 2)
    return out


PACK = _pack()


def shift_of(period, b):
    return (period * b) // BEATS


FRESH = '#8CC8EE'          # a fresh broken edge of ice, clear blue
FRESH_FACE = ('#D4EAF8', '#9ACCEE', '#6EA6DC')     # a reared-up broken face, top to foot


def floe_paint(im, cells, ox, oy, depth, tone, thick, keep=None, fresh=None, lit=0.0):
    """Paint a floe's cells {(dx, dy)} at (ox, oy): the top surface, a bright far edge, a shaded near side `thick`
    rows deep. keep(x, y): where it may show (the lead cuts the pack). fresh: cells of a broken edge, ice blue.
    Each row's two end pixels are half water, so a floe sliding a pixel sideways changes no pixel by much: the top,
    its ends, its side face and the water are each less than 20 L* from the next."""
    shown = {(dx + ox, dy + oy) for dx, dy in cells if dy + oy > HORIZON}
    if keep:
        shown = {q for q in shown if keep(*q)}
    warm = max(0.0, 1.0 - depth * 1.4)          # far floes take the sky's rose
    haze = 0.65 * max(0.0, 1.0 - depth * 2.4) ** 1.2      # far floes melt into the glow on the water

    def tint(c, x, y):
        return mix(mix(c, ramp('qc_river', 9.0), 0.45 * warm), water_colour(x, y), haze)

    for (x, y) in shown:
        end = (x - 1, y) not in shown or (x + 1, y) not in shown
        top_edge = not end and all((x + i, y - 1) not in shown and (x + i, y) in shown for i in (-1, 0, 1))
        st = 5.8 + lit + 0.4 * tone + 0.6 * vnoise((x - ox) * 0.7, (y - oy) * 1.5, 3.0, 31) - 0.6 * depth
        c = ramp('qc_ferry_ice', 7.1 + 1.2 * lit + 0.2 * tone) if top_edge else ramp('qc_ferry_ice', st)
        if end:
            c = mix(c, water_colour(x, y), 0.5)
        put(im, x, y, tint(c, x, y))
    for (x, y) in shown:
        for t in range(1, thick + 1):
            q = (x, y + t)
            if q not in shown and (x, y + t - 1) in shown and (keep is None or keep(*q)):
                put(im, x, y + t, tint(ramp('qc_ferry_ice', 2.2 if t == 1 else 2.6), x, y + t))
    if fresh:
        for q in fresh:
            if q in shown:
                put(im, q[0], q[1], fresh[q] if isinstance(fresh, dict) else FRESH)


def pack(im, b, near):
    """The pack's floes, far rows first: near=False draws those beyond the lead, True those on our side of it."""
    for f in sorted(PACK, key=lambda f: f['y']):
        x0 = f['x'] + shift_of(f['period'], b)
        for rep in range(-2, N // f['period'] + 3):
            ox = int(math.floor(x0 + rep * f['period']))
            oy = int(math.floor(f['y']))
            if ox + 14 < 0 or ox - 14 >= N:
                continue
            beyond = oy < W(ox) - 0.5
            if beyond == near:
                continue
            depth = (oy - HORIZON) / (N - HORIZON)
            floe_paint(im, f['mask'], ox, oy, depth, f['tone'], f['thick'], keep=lambda x, y: not in_lead(x, y))


def river(im, art, b):
    for y in range(HORIZON + 1, N):
        for x in range(N):
            put(im, x, y, water_colour(x, y))
    # the lead's water: a rosy sheen along its middle, darker at its edges
    for x in range(N):
        t, bt = lead_band(x)
        for y in range(int(t), int(bt) + 1):
            if in_lead(x, y):
                u = abs(y + 0.5 - (t + bt) / 2) / max(1.0, (bt - t) / 2)
                put(im, x, y, mix(ramp('qc_river', 2.4), ramp('qc_river', 0.3), u ** 1.5))


# ---- brash in the lead: small pieces drifting back along the hull and bobbing away in the wake

def _brash():
    rnd = random.Random(5)
    out = []
    s = 0.0
    while s < 32:
        w = rnd.choice((2, 3, 3, 4, 5))
        d = rnd.uniform(-0.2, 2.0)
        out.append((s, d, w, rnd.random()))
        s += w + rnd.uniform(1.5, 4.0)
    return out


BRASH = _brash()


def brash(im, b, front):
    for s0, d, w, r in BRASH:
        for rep in range(-1, 3):
            x = int(s0 + b + rep * 32)
            if not 0 <= x < N + 4:
                continue
            y = int(round(W(x) + d))
            if x > STERN_X - 4 and ((b + int(s0 * 3)) // 4) % 2:
                y += 1                                  # bobbing in the wake
            if front != (d > 0.6):
                continue
            if STEM_X - 2 <= x <= STERN_X and not front:
                continue
            for i in range(w):
                c = ramp('qc_ferry_ice', 5.0 + 0.8 * r)
                if i in (0, w - 1):
                    c = mix(c, water_colour(x + i, y), 0.4)
                put(im, x + i, y, c)
                put(im, x + i, y + 1, ramp('qc_ferry_ice', 2.4))


# ---- the story floe: it drifts up the lead, the bow rides onto it, it cracks, splits and tips aside

FLOE_PTS = [(0, 3.2), (3, 1.2), (8, 0.2), (15, 0), (21, 0.8), (24, 2.6), (22, 5.6), (15, 7.2), (7, 7), (2, 5.6)]
FLOE = poly_mask(FLOE_PTS)
FLOE_Y = 50           # its top row
SPLIT = 6             # the pose it splits on


CRACK_PTS = [(0, 3.6), (4, 2.7), (8, 3.8), (12, 2.9), (16, 3.5), (25, 3.1)]


def crack_y(x):
    """The crack's row at column x of the floe: a zigzag along its length, from under the stem to its far end."""
    return float(np.interp(x, [p[0] for p in CRACK_PTS], [p[1] for p in CRACK_PTS]))


CRACK = {(x, int(crack_y(x + 0.5))) for x in range(0, 25)} & FLOE
FAR = {q for q in FLOE - CRACK if q[1] < crack_y(q[0] + 0.5) - 0.5}
NEAR = FLOE - CRACK - FAR
NEAR_TOP = min(q[1] for q in NEAR)
TILT = (1, 2, 3, 3, 2, 1, 1)
SHOVE = (-1, -1, -1)            # the near half shoved ahead of the bow before the ice carries it back


def floe_x(b):
    """The floe's left column at pose b: it drifts right with the ice, its right end under the stem at pose 0. From
    pose SPLIT + 1 on, the next floe is coming up the lead."""
    return b + 2 if b <= SPLIT else b - 30


def tipped(age):
    """The near half `age` poses after the split, its top at row 0: its broken far edge reared up (it pivots on its
    near edge, the end away from the bow rising most), so it shows that edge's fresh blue face, then settling flat.
    Returns its cells and the face's cells with their colours."""
    tilt = TILT[age] if age < len(TILT) else 0
    cells, fresh = set(), {}
    for (dx, dy) in NEAR:
        lift = int(round(tilt * (1.0 - 0.45 * dx / 24)))
        y = dy - NEAR_TOP + tilt
        cells.add((dx, y))
        if (dx, dy - 1) not in NEAR:
            for t in range(1, lift + 1):
                cells.add((dx, y - t))
                fresh[(dx, y - t)] = FRESH_FACE[min(len(FRESH_FACE) - 1, lift - t)]
    return cells, fresh


def half_place(age):
    """Where the near half's top lies `age` poses after the split: shoved ahead of the bow and toward us, then
    drifting back along the hull's near side, just below the waterline."""
    ox = floe_x(SPLIT - 1) + (SHOVE[age] if age < len(SHOVE) else age - len(SHOVE))
    tilt = TILT[age] if age < len(TILT) else 0
    below = int(math.ceil(W(ox + 22) + 0.6))
    return ox, min(FLOE_Y + NEAR_TOP + 1 + min(age, 1), below) - tilt


def story_floe(im, b, layer):
    """layer 'under' (before the hull, which hides what lies beneath it): the whole floe coming up the lead and under
    the bow, the crack running out from the stem along it; after the split, its far half pushed off and away behind
    the bow. 'near' (after the hull): the near half rearing up its broken edge and drifting back along the hull, and
    the last loop's near half, still drifting back."""
    if layer == 'under':
        if b != SPLIT:
            ox = floe_x(b)
            floe_paint(im, FLOE, ox, FLOE_Y, 0.75, 0.0, 2, lit=1.8)
            if 3 <= b < SPLIT:
                reach = {3: 9, 4: 3, 5: 0}[b]          # the crack runs out from under the stem
                for (cx, cy) in CRACK:
                    if cx >= reach:
                        put(im, ox + cx, FLOE_Y + cy, ramp('qc_river', 1.2 if b == 3 else 0.4))
                        if b == 5 and (cx, cy + 1) in NEAR:
                            put(im, ox + cx, FLOE_Y + cy + 1, FRESH)
        age = b - SPLIT
        if 0 <= age < 10:
            floe_paint(im, FAR, floe_x(SPLIT - 1) + age + 1, FLOE_Y - min(age, 2), 0.72, 0.0, 1,
                       lit=1.6 - 0.1 * age)
        return
    for age in (b - SPLIT, b - SPLIT + BEATS):
        if age < 0:
            continue
        ox, oy = half_place(age)
        if ox > N:
            continue
        cells, fresh = tipped(age)
        floe_paint(im, cells, ox, oy, 0.8, 0.0, 2, fresh={(ox + dx, oy + dy): c for (dx, dy), c in fresh.items()},
                   lit=1.2 - 0.8 * smoothstep((age - 4) / 12))


# ---- spray at the bow when the floe breaks: ice chips and dark water thrown up and falling back

def _spray():
    rnd = random.Random(8)
    out = []
    for i in range(20):
        ang = math.radians(rnd.uniform(100, 200))
        sp = rnd.uniform(1.0, 2.8)
        kind = 'water' if i % 3 == 0 else 'ice'
        out.append((math.cos(ang) * sp * 1.4, -abs(math.sin(ang)) * sp * 1.1 - 0.5, kind, rnd.random()))
    return out


SPRAY = _spray()
SPRAY_FADE = (0.45, 0.8, 1.0, 0.9, 0.7, 0.45, 0.25, 0.1)


def spray(im, b, art, part):
    """Ice chips and dark water thrown up and ahead from the stem's foot as the floe breaks, falling back over five
    poses, with a mound of churned foam at the foot. Dark drops show against the cream bow, pale chips against the
    dark water."""
    age = b - SPLIT
    if not 0 <= age < len(SPRAY_FADE):
        return
    cx, cy = STEM_X - 1.5, W(STEM_X) - 0.5
    t = 0.8 + min(age, 3) + 0.5 * max(0, age - 3)
    fade = SPRAY_FADE[age]
    if part == 'chips':
        for vx, vy, kind, r in SPRAY:
            if kind == 'ice':
                put(im, int(math.floor(cx + vx * t)), int(math.floor(cy + vy * t + 0.3 * t * t)),
                    ramp('qc_ferry_ice', 9.0 + r), fade)
        return
    for y in range(int(cy) - 3, int(cy) + 3):
        for x in range(int(cx) - 7, int(cx) + 4):
            u = ((x + 0.5 - cx + 1.5) / (2.6 + 0.6 * min(age, 3))) ** 2 + ((y + 0.5 - cy + 0.6) / 1.5) ** 2
            u += 0.6 * (vnoise(x * 1.5, y * 1.5 + 3 * age, 1.5, 5) - 0.5)
            if u < 1:
                low = y + 0.5 > cy
                put(im, x, y, ramp('qc_ferry_ice', 7.0 if low else 9.2), fade * min(1.0, (1 - u) * 2.5))
    for vx, vy, kind, r in SPRAY:
        x = int(math.floor(cx + vx * t))
        y = int(math.floor(cy + vy * t + 0.3 * t * t))
        if kind == 'water':
            put(im, x, y, ramp('qc_ferry_ice', 1.8), fade)
            if r > 0.5:
                put(im, x, y - 1, ramp('qc_ferry_ice', 3.4), fade)


# ---- the bow wave: churned ice and foam where the stem meets the lead, while it is not riding on a floe

BOW_WAVE = [(14, 0, 0.5), (15, 0, 0.8), (16, 0, 0.9), (17, 0, 1.0), (18, 0, 1.0), (19, 0, 0.9), (20, 0, 0.8),
            (21, 0, 0.6), (22, 1, 0.5), (24, 1, 0.4), (27, 1, 0.3), (15, 1, 0.5), (17, 1, 0.6), (19, 1, 0.4)]


def bow_wave(im, b):
    a = {6: 0.3, 7: 0.6}.get(b, 0.0 if b <= 5 or b == 31 else 1.0)
    for x, dy, st in BOW_WAVE:
        y = int(math.ceil(W(x))) + dy
        put(im, x, y, ramp('qc_ferry_ice', 6.4 + 2.4 * st), a * st)


# ---- the funnel's steam

def steam(im, b, art):
    """Puffs from the funnel top, one every four poses, blown back over the stern; on the face kept level until past
    column 54."""
    fx, fy = FUNNEL_X[0] + 2.5, FUNNEL_TOP - 0.5
    field = {}
    for born in range(0, BEATS, 4):
        a = (b - born) % BEATS
        if a <= 20:
            cx = fx + 1.1 * a
            if art:
                cy = fy - 0.45 * a - 0.025 * a * a
            else:
                cy = fy + 0.6 - max(0.0, cx - 56) * 0.6
            r = 1.2 + 0.18 * a
            st = 0.95 * (1 - a / 21) * min(1.0, 0.6 + 0.4 * a)
            for y in range(int(cy - r - 2), int(cy + r + 3)):
                for x in range(int(cx - r - 2), int(cx + r + 3)):
                    u = math.hypot((x + 0.5 - cx) / (r * 1.3), (y + 0.5 - cy) / r)
                    u += 0.6 * (vnoise((x - cx) * 1.3 + 7 * born, (y - cy) * 1.3, 1.6, 17) - 0.5)
                    al = st * max(0.0, min(1.0, (1.0 - u) * 2.0))
                    if al > field.get((x, y), (0, 0))[0]:
                        field[(x, y)] = (al, (y + 0.5 - cy) / r)
    for (x, y), (al, low) in field.items():
        c = ramp('qc_snow', 9.4 - 3.4 * smoothstep(low * 1.2 + 0.2))
        put(im, x, y, c, min(0.85, al) * still_fade(x, y, art))


# ---- gulls

GULL = {
    'v': ['GG..G', '..GG.'],
    'a': ['.GGG.', 'G...G'],
}
GULL_TONE = '#E8DEEE'


def gulls(im, b, art):
    paths = [  # centre x, centre y, radius x, radius y, phase, pose offset
        (59.0, 12.0, 2.0, 1.5, 0.0, 0),
        (59.0, 22.0, 2.0, 1.5, 0.4, 1),
        (34.0, 29.5, 2.0, 0.5, 0.65, 2),
        (59.0, 40.0, 2.0, 1.5, 0.85, 3),
    ] if not art else [
        (46.0, 17.0, 3.0, 2.0, 0.0, 0),
        (57.0, 11.0, 2.0, 2.0, 0.4, 1),
        (54.0, 24.0, 3.0, 1.5, 0.65, 2),
        (36.0, 28.0, 2.0, 1.0, 0.85, 3),
    ]
    for cx, cy, rx, ry, ph, po in paths:
        gb = (b + po) // 2 * 2 - po          # each gull moves every second pose, half of them on each
        a = 2 * math.pi * (gb / BEATS + ph)
        x, y = int(round(cx + rx * math.cos(a))), int(round(cy + ry * math.sin(a)))
        pose = 'v' if ((gb + po) // 4) % 2 == 0 else 'a'
        for j, row in enumerate(GULL[pose]):
            for i, ch in enumerate(row):
                if ch == 'G':
                    put(im, x - 2 + i, y - 1 + j, GULL_TONE)


# ---- a frame

_BACK = {}


def back(art):
    if art not in _BACK:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(sky_colour(art, y))
        clouds(im, art)
        city(im, art)
        _BACK[art] = im
    return _BACK[art].copy()


def lift_at(b):
    return {31: 1, 0: 2, 1: 2, 2: 2, 3: 2, 4: 2, 5: 1, 6: 1}.get(b, 0)


def frame(k, art):
    b = beat(k)
    im = back(art)
    river(im, art, b)
    pack(im, b, near=False)
    brash(im, b, front=False)
    story_floe(im, b, 'under')
    ferry(im, art, lift_at(b))
    bow_wave(im, b)
    brash(im, b, front=True)
    pack(im, b, near=True)
    spray(im, b, art, 'water')
    story_floe(im, b, 'near')
    spray(im, b, art, 'chips')
    steam(im, b, art)
    gulls(im, b, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            b = beat(k)
            if b not in poses:
                poses[b] = np.clip(frame(k, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'crossing')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
