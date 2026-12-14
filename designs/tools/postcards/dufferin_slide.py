"""dufferin-slide: Toboggan Run, the first design of the Québec series.

The picture. Dusk on Dufferin Terrace in Québec. A long wooden toboggan slide, three lanes of ice between low wooden
walls with a row of lamps along its back wall, plunges in one long diagonal from its starting hut high on the right
down to the terrace at the bottom left. Above it on the left a grand château of our own stands on its cliff: brick in
the dusk, steep green copper roofs with snow on their ridges, a tall central tower, turrets and rows of warm windows
(no name, no sign). Beyond and far below, the wide St. Lawrence lies frozen and glowing pink and gold under the sky,
ice floes drifting on it, the far shore low and violet with its lights coming on. The sky runs from deep blue overhead
through violet and rose to gold at the horizon. Snow lies on everything, cream and pink where the sky lights it, blue
and lilac in the shade, and warm under the lamps.

Something alive. A long toboggan with three small riders in modern coats and bright toques.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds. Frame 0: the toboggan waits at the top of the chute, its riders braced. It tips over the
edge, the riders lean back, and it rushes down the chute, gaining speed, a plume of snow spraying from its nose and
sides and hanging behind it; the lamps' light slides over it as it passes each one. It shoots out onto the run-out at
the bottom, slows in a fan of spray and slides off along the terrace. Meanwhile the next toboggan is hauled out of the
starting hut onto the top, and the loop returns to frame 0. The château's windows glow steadily, a few flakes drift
and the floes glide slowly downstream.

How it is drawn. The chute is a profile across its width laid along one path, P(x), the row of the toboggan's lane at
column x, and supersampled, so its walls and lanes run as smooth diagonals rather than steps. The toboggan is drawn
column by column along that path, each rider an upright block on the deck under it, never rotated. Every material is a
ramp from the blue of the dusk shade to its lit colour, and the lamps raise a material's step along its own ramp, so
lamplight on snow passes through lilac and pink rather than grey.

The face. The clock and the date sit on the still deep-blue sky. The château's tower rises in the left-hand column
and the starting hut in the right; the chute's top is in the right-hand column and everything that moves stays below
row 28 between them. The art version raises the château and lights a few clouds in the sky, and it snows everywhere.

The qc_ ramps here start the Québec series' look: qc_dusk (the sky), qc_snow, qc_window, qc_lamp, and the river, ice,
copper, brick, timber and rock of this picture.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'dufferin-slide'
FRAMES, SPEED = 48, 200
META = {"title": "Toboggan Run", "category": "creative",
        "description": "A toboggan rushes down a long lit ice chute beside a château at dusk, snow spraying, the frozen "
                       "river glowing pink and gold below. #quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light: blue-white snow, pink-gold dusk, warm window light

pk.register_ramps({
    # the dusk sky, overhead to the horizon: deep blue, violet, rose, gold
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    # snow: blue shade, lilac, pink in the dusk light, cream, warm white
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    # a lit window: deep rose when dim, through amber to a pale gold core
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    # lamplight: what a lamp's warmth tints toward, and its globe
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    # the frozen river at dusk: violet near us, rose, then gold toward the far shore
    'qc_river': pk.make_ramp(['#2A2C78', '#54469A', '#9A64AA', '#E08CA4', '#FFB894', '#FFDCA8']),
    # the chute's ice lanes: deep blue to pale ice
    'qc_ice': pk.make_ramp(['#1E3488', '#3A62B4', '#78A2DA', '#B8D4F0', '#EAF4FF']),
    # green copper roofs
    'qc_copper': pk.make_ramp(['#0C2236', '#163C4C', '#24625E', '#3E8C78', '#7CC0A0', '#C4ECCC']),
    # the château's brick in the dusk
    'qc_brick': pk.make_ramp(['#1E1438', '#3A2044', '#5E2E48', '#8A4450', '#B86A60', '#E4A07C']),
    # the chute's timber
    'qc_timber': pk.make_ramp(['#140E2C', '#2C1C36', '#4E3040', '#7A4C48', '#AC7656', '#E0AE7A']),
    # cliff rock and the far shore
    'qc_rock': pk.make_ramp(['#0E1040', '#1E1E56', '#36306C', '#56467E', '#7E6288', '#AE8A94']),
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


# ---- the skies: the clock's ground on the face, a slower fall to gold on the art version

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (8, d[1]), (15, d[2]), (20, d[3]), (24, d[5]), (27, d[6]), (29, d[8]), (31, d[9]),
                (33, d[10]), (63, d[10])]
    return [(0, d[0]), (10, d[1]), (18, d[2]), (25, d[3]), (27, d[5]), (28, d[7]), (30, d[9]), (32, d[10]),
            (63, d[10])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


HORIZON = 31          # the far shore's foot: the river's first row is the next


# ---- the chute

TOP = 34.0            # the toboggan lane's row on the platform at the top


def _path():
    xs = np.arange(0, 64.01, 0.05)
    s = 0.5 * np.array([smoothstep((58 - x) / 5) * (1 - smoothstep((18 - x) / 14)) for x in xs])
    out = np.zeros_like(xs)
    for i in range(len(xs) - 2, -1, -1):
        out[i] = out[i + 1] + 0.5 * (s[i] + s[i + 1]) * 0.05
    return xs, TOP + out


_PX, _PY = _path()


def P(x):
    """The row of the toboggan's lane at column x (a float)."""
    return float(np.interp(x, _PX, _PY, left=_PY[0], right=_PY[-1]))


# The chute's width as seen from above, rows from P(x): the back wall, three lanes of ice with low boards between them,
# and the front wall with snow on its cap.
PROFILE = [(-7.0, 'back_cap'), (-6.0, 'back_in'), (-5.3, 'lane3'), (-4.2, 'board'), (-3.3, 'lane2'), (-2.2, 'board'),
           (-1.3, 'lane1'), (1.0, 'front_cap'), (2.0, 'front'), (3.6, None)]


def profile_at(v):
    part = None
    for v0, name in PROFILE:
        if v >= v0:
            part = name
        else:
            break
    return part if v >= PROFILE[0][0] else None


LAMPS = [9.0, 21.0, 33.0, 45.0]   # columns of the lamps along the back wall
DOOR = (59.5, 25.0)               # the starting hut's open door, warm inside


def lamp_head(x):
    """The lamp's globe: its top-left pixel."""
    return int(round(x)) - 1, int(math.floor(P(x) - 7)) - 5


def lamplight(x, y):
    """How warmly the lamps light (x, y), 0..1."""
    t = 0.0
    for lx in LAMPS:
        hx, hy = lamp_head(lx)
        d2 = ((x - hx - 1) / 5.5) ** 2 + ((y - hy - 4) / 7.0) ** 2
        t += math.exp(-d2)
    t += 0.8 * math.exp(-((x - DOOR[0]) / 4.5) ** 2 - ((y - DOOR[1] - 4) / 6.0) ** 2)
    return min(1.0, t)


def poollight(x, y):
    """The pools of lamplight on the chute itself, reaching across all its width under each lamp."""
    t = 0.0
    for lx in LAMPS:
        t += math.exp(-((x + 0.5 - lx) / 3.6) ** 2)
    t += 0.7 * math.exp(-((x - DOOR[0]) / 3.5) ** 2)
    return min(1.0, t)


def chute_colour(part, x, y, art):
    w = max(lamplight(x, y), 0.85 * poollight(x, y))
    n = vnoise(x * 1.0 + y * 2.0, y * 0.5, 3.0, 11)
    if part == 'back_cap':
        return ramp('qc_snow', 5.8 + 3.6 * w)
    if part == 'back_in':
        return ramp('qc_timber', 1.0 + 3.0 * w)
    if part.startswith('lane'):
        base = {'lane3': 5.4, 'lane2': 5.9, 'lane1': 6.4}[part]
        c = ramp('qc_ice', base + 0.7 * n + 2.6 * w)
        return mix(c, ramp('qc_lamp', 8.5), 0.3 * w * w)
    if part == 'board':
        return ramp('qc_ice', 3.8 + 2.6 * w)
    if part == 'front_cap':
        return ramp('qc_snow', 7.4 + 2.8 * w)
    if part == 'front':
        plank = 0.5 if x % 4 == 0 else 0.0
        return ramp('qc_timber', 1.6 - plank + 4.4 * w)
    return None


def chute(im, art):
    for y in range(N):
        for x in range(N):
            acc, cnt = np.zeros(3), 0
            for sy in (0.125, 0.375, 0.625, 0.875):
                for sx in (0.125, 0.375, 0.625, 0.875):
                    part = profile_at(y + sy - P(x + sx))
                    if part:
                        acc += arr(chute_colour(part, x, y, art))
                        cnt += 1
            if cnt:
                im[y, x] = im[y, x] + (acc / cnt - im[y, x]) * (cnt / 16)


def lamps(im, art):
    """Each lamp: a dark post on the back wall and a lantern of three by two, warm, with a dark roof."""
    for lx in LAMPS:
        hx, hy = lamp_head(lx)
        cap = int(math.floor(P(lx) - 7))
        for y in range(hy + 2, cap + 1):
            put(im, hx + 1, y, ramp('qc_timber', 0.6))
        for i in range(3):
            put(im, hx + i, hy - 1, ramp('qc_timber', 0.8))
        for i, c in enumerate(('#FFB860', '#FFF4CC', '#FFB860')):
            put(im, hx + i, hy, c)
        for i, c in enumerate(('#E8844C', '#FFD27A', '#E8844C')):
            put(im, hx + i, hy + 1, c)


def halos(im, art):
    for lx in LAMPS:
        hx, hy = lamp_head(lx)
        cx, cy = hx + 1.5, hy + 1.0
        for y in range(max(0, hy - 9), min(N, hy + 11)):
            for x in range(max(0, hx - 9), min(N, hx + 12)):
                d = math.hypot(x + 0.5 - cx, (y + 0.5 - cy) * 1.1) / 8.5
                if d < 1 and not (hx <= x <= hx + 2 and hy - 1 <= y <= hy + 1):
                    put(im, x, y, mix('#D86A60', '#FFC878', 1 - d), 0.42 * (1 - d) ** 2.2 * still_fade(x, y, art))


def still_fade(x, y, art):
    """1, or on the face fading to 0 over four pixels toward the clock's still space."""
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55)
    return min(1.0, max(side / 4, (y - 27) / 4 if y > 27 else 0))


# ---- the far shore, the river and its floes

def far_shore_top(x):
    return HORIZON - 1.4 - 1.2 * vnoise(x, 0, 9.0, 5) - 1.2 * smoothstep((x - 40) / 20)


SHORE_LIGHTS = [15, 19, 24, 31, 36, 38, 44, 50, 53, 58, 61]


def river(im, art, b):
    for y in range(HORIZON - 4, N):
        for x in range(N):
            top = far_shore_top(x)
            if y + 0.5 >= top and y <= HORIZON:
                a = min(1.0, y + 1 - top)
                put(im, x, y, ramp('qc_rock', 2.2 + 0.8 * (y - top) / 3), a)
            elif y > HORIZON:
                t = (y - HORIZON - 1) / 18.0
                c = ramp('qc_river', 9.6 - 6.5 * min(1.0, t) ** 0.8)
                put(im, x, y, c)
    for i, x in enumerate(SHORE_LIGHTS):
        y = HORIZON - (1 if i % 3 else 0)
        put(im, x, y, '#FFD884' if i % 2 else '#FFC070')
        put(im, x, HORIZON + 2, ramp('qc_river', 10), 0.6)
    floes(im, b)


def _floe_set():
    rnd = random.Random(7)
    bands = []
    for y, period, size in ((HORIZON + 2, 16, 1), (HORIZON + 4, 16, 2), (HORIZON + 7, 32, 3), (HORIZON + 10, 32, 4),
                            (HORIZON + 14, 32, 5), (HORIZON + 18, 32, 6)):
        fl = []
        for _ in range(2 if period == 32 else 1):
            fl.append((rnd.uniform(0, period), size * rnd.uniform(1.6, 2.6), max(1, size * 0.45), rnd.random()))
        bands.append((y, period, fl))
    return bands


FLOES = _floe_set()


def floes(im, b):
    for y0, period, fl in FLOES:
        shift = (b * period // BEATS) if period == 32 else (b // 2)
        for x0, w, h, seed in fl:
            for rep in range(-1, 64 // period + 2):
                cx = x0 + rep * period + shift
                for y in range(int(y0 - h), int(y0 + h) + 1):
                    for x in range(int(cx - w - 1), int(cx + w + 2)):
                        if not (0 <= x < N and HORIZON < y < N):
                            continue
                        u = ((x + 0.5 - cx) / w) ** 2 + ((y + 0.5 - y0) / h) ** 2
                        u += 0.5 * (vnoise(x - cx + 20 * seed, y * 2, 2.0, 9) - 0.5)
                        if u < 1:
                            lower = (y + 0.5 - y0) / h
                            c = ramp('qc_snow', 7.6 - 2.4 * max(0, lower)) if lower < 0.6 else ramp('qc_snow', 3.4)
                            put(im, x, y, c)


# ---- the château, on its cliff to the left

def hip(im, x0, x1, top, base, ridge, dormers=()):
    """A steep copper hip roof over columns x0..x1 from its ridge row `top` (ridge columns wide) to its eave row `base`:
    the sky-lit left hip, the front slope with its seams, the shaded right hip, snow on the ridge and the eave."""
    cx = (x0 + x1 + 1) / 2
    for y in range(top, base + 1):
        t = (y - top) / max(1, base - top)
        half = ridge / 2 + t * ((x1 - x0 + 1) / 2 - ridge / 2)
        l, r = int(round(cx - half)), int(round(cx + half)) - 1
        for x in range(l, r + 1):
            if x == l:
                c = ramp('qc_copper', 5.0)
            elif x >= r - (1 if r - l > 5 else 0):
                c = ramp('qc_copper', 1.8)
            else:
                c = ramp('qc_copper', 3.2 + (0.5 if (x - l) % 3 == 1 else 0) + 0.6 * t)
            if y == top:
                c = ramp('qc_snow', 7.0 if x < r else 4.6)
            elif y == base:
                c = ramp('qc_snow', 6.4 if x < r else 4.0)
            put(im, x, y, c)
    for x in dormers:
        put(im, x, base - 3, ramp('qc_snow', 6.2))
        put(im, x, base - 2, ramp('qc_window', 7.6))


def cone(im, cx, tip, base, w):
    """A turret's pointed copper cap, `w` columns wide at its foot, lit on the left."""
    for y in range(tip, base + 1):
        half = 0.5 + (y - tip) / max(1, base - tip) * (w / 2 - 0.5)
        for x in range(int(math.floor(cx - half + 0.5)), int(math.floor(cx + half + 0.5))):
            c = ramp('qc_copper', 4.8 if x < cx - 0.5 else 2.0 if x >= cx + half - 1.2 else 3.2)
            if y == base:
                c = ramp('qc_snow', 6.0)
            put(im, x, y, c)


def walls(im, x0, x1, y0, y1, seed, shade_right=1, rows=None):
    """Brick under the dusk, warm windows in columns, a few of them dark."""
    rnd = random.Random(seed)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            c = ramp('qc_brick', 3.4 + 0.5 * vnoise(x, y, 2.0, seed) - (1.1 if x > x1 - shade_right else 0))
            put(im, x, y, c)
    for y in (rows or range(y0 + 1, y1, 3)):
        for x in range(x0 + 1, x1 + 1 - shade_right, 2):
            r = rnd.random()
            if r < 0.15:
                c = ramp('qc_brick', 1.6)
            else:
                c = ramp('qc_window', 7.0 + 2.2 * rnd.random())
            put(im, x, y, c)
            if r >= 0.15:
                put(im, x, y + 1, ramp('qc_window', 5.6), 0.7)


def chateau(im, art):
    """The château on its cliff, our own: a long wing under a copper hip roof with dormers, a tall square tower with a
    steep hip roof in the middle of it, a turret at each end. Drawn again for each version, not scaled."""
    if art:
        wing = (0, 17, 17, 22, 40)          # x0, x1, roof ridge row, eave row, foot
        tower = (3, 11, 1, 10, 22)         # x0, x1, ridge, eave, foot (where the wing's roof hides it)
        turrets = ((0.5, 12, 16, 3), (16.0, 11, 15, 4))
    else:
        wing = (0, 16, 27, 31, 40)
        tower = (2, 9, 9, 17, 30)
        turrets = ((0.5, 19, 23, 3), (15.0, 26, 29, 4))
    x0, x1, ridge, eave, foot = wing
    # the terrace's great stone wall under it, in courses, with snow along its ledges, falling to the run-out
    for x in range(0, x1 + 8):
        top = foot - 1 + max(0, x - x1 + 2) * 1.4
        for y in range(int(top), N):
            rel = y - top
            course = int((y - foot) // 3)
            joint = (y - foot) % 3 == 2 or (x + 3 * course) % 5 == 0
            w = lamplight(x, y)
            c = ramp('qc_rock', 2.6 + 0.8 * vnoise(x, y, 2.5, 21) - (1.0 if joint else 0) + 3.4 * w)
            if rel < 1:
                c = ramp('qc_snow', 6.0 + 2.0 * w)
            put(im, x, y, c)
    # wing walls first, then the tower in front of them, then the wing's roof
    walls(im, x0, x1, eave + 1, foot, 4, rows=range(eave + 2, foot - 1, 3))
    tx0, tx1, tr, te, tf = tower
    walls(im, tx0, tx1, te + 1, tf, 9, shade_right=2, rows=range(te + 2, tf, 3))
    hip(im, x0, x1, ridge, eave, x1 - x0 - 7, dormers=range(x0 + 13, x1 - 1, 4) if not art else range(x0 + 14, x1 - 1, 4))
    walls(im, tx0, tx1, ridge, eave, 9, shade_right=2, rows=(ridge + 1,))
    hip(im, tx0, tx1, tr, te, 2, dormers=((tx0 + tx1) // 2,))
    for cx, tip, base, w in turrets:
        cone(im, cx, tip, base, w)
        l = int(math.floor(cx - w / 2 + 0.5))
        walls(im, l, l + w - 1, base + 1, eave + 2, 13, shade_right=1, rows=(base + 2,))


# ---- the hill under the chute and the terrace

def fir(im, cx, base, tiers):
    """A small snowy fir: tiers of a snow cushion over a ragged dark underside, a bowed top."""
    y = base
    put(im, cx, y, ramp('qc_timber', 1.0))
    y -= 1
    for i, w in enumerate(tiers):
        for x in range(cx - w, cx + w + 1):
            ragged = (x * 5 + i) % 3 == 0 and abs(x - cx) == w
            if not ragged:
                put(im, x, y, '#123040' if x >= cx else '#18404A')
        for x in range(cx - w + 1, cx + w):
            put(im, x, y - 1, ramp('qc_snow', 7.2 if x <= cx else 5.0))
        y -= 2
    put(im, cx, y + 1, ramp('qc_snow', 7.6))


def hill(im, art):
    """The snowy bank under the slide: in the wall's shadow at its top, lilac and blue below, warm under the lamps."""
    for x in range(N):
        y0 = int(math.floor(P(x) + 3.6))
        for y in range(y0, N):
            rel = y - (P(x) + 3.6)
            n = vnoise(x * 0.6, y * 1.2, 5.0, 31)
            w = lamplight(x, y)
            step = 2.6 + 0.04 * rel + 1.8 * n + 3.6 * w
            if rel < 1.5:
                step = 1.4 + 2.6 * w
            put(im, x, y, ramp('qc_snow', step))
    for cx, base, tiers in ((46, 54, (4, 3, 3, 2, 1)), (54, 48, (2, 2, 1)), (60, 53, (3, 3, 2, 2, 1))):
        fir(im, cx, base, tiers)
    # the terrace along the bottom: its edge of boards, snow on the walk
    for x in range(N):
        for y in (61, 62, 63):
            if y >= P(x) + 3.6:
                put(im, x, y, ramp('qc_snow', 6.6 - (y - 61) * 0.5 + 2.4 * lamplight(x, y)))
        if 60 >= P(x) + 3.6:
            put(im, x, 60, ramp('qc_timber', 1.8 + 3 * lamplight(x, 60)))


def hut(im, art):
    """The starting hut at the top right: log walls, a snowy pitched roof, and its open door, warm inside, from which the
    toboggans come out onto the chute."""
    base = int(math.floor(P(60) - 7))
    peak, eave = 13, 18
    for y in range(peak, base + 1):
        for x in range(56, N):
            if y <= eave:
                half = (y - peak) * 1.25 + 0.5
                if abs(x + 0.5 - 61.5) <= half:
                    put(im, x, y, ramp('qc_snow', 8.0 if x < 61 else 5.4))
                    if y == eave or abs(x + 0.5 - 61.5) > half - 1:
                        put(im, x, y, ramp('qc_snow', 6.6 if x < 61 else 4.4))
            elif x >= 57:
                put(im, x, y, ramp('qc_timber', 2.0 + (0.9 if (y - eave) % 2 == 0 else 0)))
    for y in range(eave + 3, base + 1):
        for x in (58, 59, 60):
            put(im, x, y, ramp('qc_window', 6.0 + 0.5 * (y - eave - 3) + (1.0 if x == 59 else 0)))


# ---- the toboggan

RIDERS = [  # toque, coat, skin
    ('#FF3C50', '#2C48B0', '#F0BC94'),
    ('#FFD23C', '#D8304C', '#A87048'),
    ('#46E0CC', '#7A3CB0', '#E8B08C'),
]
LENGTH = 12
WOOD = '#6A3030'
CURL = '#C47A4C'
HAIR = '#2A1830'


def toboggan(im, nose, pose, art):
    """The toboggan with its nose (left end) at column `nose`: pose 'brace' (sitting up, gripping) or 'lean' (leaning
    back at speed). Drawn column by column on the lane's path; each rider an upright block on the deck under it."""
    def deck_row(x):
        return int(round(P(x) - 0.6))

    def lit(c, x, y, a=0.5):
        w = lamplight(x, y)
        return mix(mix(c, '#283070', 0.22), mix(c, '#FFE8B8', 0.3), min(1.0, 0.35 + a * w))

    for i in range(LENGTH):
        x = nose + i
        d = deck_row(x)
        if i == 0:
            for j, dy in enumerate((-1, -2, -3)):
                put(im, x, d + dy, lit(CURL, x, d))
            put(im, x + 1, d - 3, lit(CURL, x, d), 0.6)
        else:
            put(im, x, d, lit(WOOD, x, d))
    for j, (toque, coat, skin) in enumerate(RIDERS):
        x = nose + 2 + 3 * j
        d = deck_row(x)
        L = lambda c, xx=x, dd=d: lit(c, xx, dd - 2)  # noqa: E731
        if pose == 'lean':
            rows = {-1: (coat, coat, None), -2: (coat, coat, None), -3: (skin, HAIR, None), -4: (None, toque, toque)}
        else:
            rows = {-1: (coat, coat, None), -2: (coat, coat, None), -3: (skin, HAIR, None), -4: (toque, toque, None)}
        for dy, cols in rows.items():
            for i, c in enumerate(cols):
                if c:
                    put(im, x + i, d + dy, L(c))
        if pose == 'brace':                 # arms forward, gripping the side rope
            put(im, x - 1, d - 2, L(coat))


# where the toboggan's nose is, beat by beat: waiting, tipping, rushing, the run-out, gone; then the next one comes out
RUN = [55, 55, 55, 55, 54, 52, 48, 43, 37, 31, 25, 19, 13, 8, 4, 1, -2, -5, -8, -11, -14, -99,
       -99, -99, 64, 63, 61, 59, 57, 56, 55, 55]
assert len(RUN) == BEATS


def where(b):
    x = RUN[b]
    if x <= -LENGTH or x >= N:
        return None
    pose = 'lean' if 5 <= b <= 18 else 'brace'
    return x, pose


# ---- spray

def spray_puffs():
    """Puffs of spray: (x, y, born at beat, rx, ry, strength, drift x, drift y). Kicked up at the nose and both sides
    while the toboggan rushes: a plume flung back over the far lanes behind the riders, a spill over the near wall,
    and a wide fan forward as it brakes on the run-out. Each hangs where it was thrown and thins over five poses."""
    rnd = random.Random(12)
    out = []
    for b in range(5, 21):
        x, speed = RUN[b], RUN[b - 1] - RUN[b]
        if speed < 3 or x < -8:
            continue
        s = min(1.0, speed / 6)
        tail = x + LENGTH - 1
        out.append((tail + 0.5, P(tail) - 5.0, b, 2.6 + 1.8 * s, 1.4 + 0.5 * s, 0.7 + 0.3 * s, 1.0, -0.7))
        out.append((x + 6.0, P(x + 6) + 1.6, b, 1.8 + 1.0 * s, 0.8, 0.45 * s, 0.6, 0.15))
        out.append((x - 0.5, P(x) - 1.5, b, 1.0 + 0.6 * s, 1.0, 0.5 * s, -0.3, -0.6))
        if b >= 14:
            out.append((x - 2.5 - rnd.random(), P(x) - 3.0, b, 2.6, 1.8, 0.75, -0.5, -0.6))
    return out


PUFFS = spray_puffs()
AGES = (0.6, 0.9, 0.66, 0.38, 0.16)


def spray(im, b, art):
    field = {}
    for x0, y0, born, rx, ry, st, dx, dy in PUFFS:
        age = b - born
        if not 0 <= age < len(AGES):
            continue
        grow = 1 + 0.28 * age
        cx, cy = x0 + dx * age, y0 + dy * age
        for y in range(int(cy - ry * grow - 2), int(cy + ry * grow + 3)):
            for x in range(int(cx - rx * grow - 2), int(cx + rx * grow + 3)):
                u = math.hypot((x + 0.5 - cx) / (rx * grow), (y + 0.5 - cy) / (ry * grow))
                u += 0.7 * (vnoise(x * 1.4 + 7 * born, y * 1.4, 1.5, 17) - 0.5)
                a = st * AGES[age] * max(0.0, min(1.0, (1.0 - u) * 2.0))
                if a > 0.03 and a > field.get((x, y), (0.0, 0))[0]:
                    field[(x, y)] = (a, (y + 0.5 - cy) / (ry * grow))
    for (x, y), (a, low) in field.items():
        c = ramp('qc_snow', 9.4 - 3.0 * smoothstep(low * 1.4))        # a lilac underside, so it shows on pale ice
        c = mix(c, ramp('qc_lamp', 9.0), 0.35 * lamplight(x, y))
        put(im, x, y, c, min(0.9, a) * still_fade(x, y, art))


# ---- snowflakes

def flakes(depth):
    rnd = random.Random(40 + depth)
    period, count = ((32, 9), (64, 5))[depth]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.0), rnd.random(), period)
            for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def snow(im, b, depth, art):
    for x0, ph, sway, sp, period in FLAKES[depth]:
        y = (ph + b / BEATS) * period - period
        while y < N + 2:
            x = x0 + sway * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth == 0 else (['oo', 'o.'] if int(x0) % 2 else ['o', 'o'])
            for q, (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                c = mix('#A8B0E8' if depth == 0 else '#DCE0FA', '#FFE2B0', lamplight(*q))
                put(im, *q, c, a * (.55 if depth == 0 else .85) * still_fade(*q, art))
            y += period


# ---- the art version's sky: a few lit clouds and faint stars

def clouds(im, art):
    if not art:
        return
    for cx, cy, w in ((40, 17, 14), (20, 21, 10), (54, 11, 8)):
        for y in range(cy - 2, cy + 2):
            for x in range(int(cx - w), int(cx + w) + 1):
                u = ((x - cx) / w) ** 2 + ((y - cy + 0.5) / 1.6) ** 2 + 0.6 * (vnoise(x, y * 3, 3, 8) - 0.5)
                if u < 1:
                    lower = y >= cy
                    put(im, x, y, ramp('qc_dusk', 6.8 if lower else 4.6), 0.75)
    for x, y in ((30, 3), (47, 6), (13, 9), (58, 2), (36, 8)):
        put(im, x, y, '#8C90D8', 0.7)


# ---- a frame

_FORE = {}


def fore(art):
    """The still things in front of the river: the château, the hill, the hut, the chute and its lamps, as colour and
    cover, painted once over black and over white to find how much each pixel covers what is behind it."""
    if art not in _FORE:
        out = []
        for ground in (0.0, 255.0):
            im = np.full((N, N, 3), ground)
            chateau(im, art)
            hill(im, art)
            hut(im, art)
            chute(im, art)
            lamps(im, art)
            halos(im, art)
            out.append(im)
        black, white = out
        cover = np.clip(1 - (white - black).mean(axis=2, keepdims=True) / 255.0, 0, 1)
        colour = np.where(cover > 1e-3, black / np.maximum(cover, 1e-3), 0)
        _FORE[art] = (colour, cover)
    return _FORE[art]


def frame(k, art):
    b = beat(k)
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    clouds(im, art)
    river(im, art, b)
    snow(im, b, 0, art)
    colour, cover = fore(art)
    im = im * (1 - cover) + colour * cover
    spray(im, b, art)
    w = where(b)
    if w:
        toboggan(im, w[0], w[1], art)
    snow(im, b, 1, art)
    return im


_CACHE = {}


def film(art):
    """The 32 poses, painted once each, laid out over 48 frames by the beat."""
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'toboggan')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
