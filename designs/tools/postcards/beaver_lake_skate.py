"""beaver-lake-skate: Skating on Mount Royal, a design of the Québec series.

The picture. Dusk in a snowy park on the top of a hill above Montréal. Seen from a slight rise, a small oval lake lies
frozen in the lower half of the panel: smooth pale ice, a little pink where it mirrors the sky, with skate marks curving
round it and the warm light of the lamps lying on it in soft pools. Iron lamp posts with warm lanterns stand round its
edge. Snowy banks run round it, a long low chalet with a band of warm glass stands at its left end, and tall snowy
spruces stand at the sides. Beyond the far bank the hill falls away, and far below lies the whole
city: a sprawl of warm and cool lights, a cluster of towers in silhouette against the glow, and beyond them the river,
a dark band, and the low far shore. The sky runs from deep blue overhead through violet and rose to gold. No cross, no
spire, no sign, no named building.

Something alive. Six tiny skaters in modern coats and toques, each in one muted colour (rust, teal, a mustard child,
a plum and slate couple holding hands, moss), circle the lake anticlockwise. The moss skater glides backward. Each casts
a short shadow away from the nearest lamp.

The story, once a loop (48 frames at 200 ms), in 32 poses on the shared three-frame beat (`beat`): of every three frames
two may change and the third holds. Frame 0: the skaters spaced round the lake. They glide once round it, each sprite
hand-drawn for the way it faces (right, left, away, toward; never rotated), their shadows swinging round as they pass
each lamp. As the child crosses the front of the lake it wobbles, nearly falls, and steadies. A few flakes drift and a
handful of the city's far lights dim and brighten slowly, once a loop each. At the join the ring is back where it began.

The face. The clock and the date sit on the still deep-blue sky. Tall spruces rise in both side columns; the city's
towers stop at row 26 and nothing changes above row 28 between x 10 and 54. The art version raises the towers into the
glow and lights a few clouds.

Ramps: the series' qc_dusk, qc_snow, qc_window and qc_lamp (from dufferin_slide.py), and this design's qc_beaver_*.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, noise, vnoise, smoothstep  # noqa: E402

SLUG = 'beaver-lake-skate'
FRAMES, SPEED = 48, 200
META = {"title": "Skating on Mount Royal", "category": "creative",
        "description": "Skaters circle a small lamp-lit frozen lake in a snowy hilltop park at dusk, the city's lights "
                       "spread out far below under a pink-gold sky. #quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (from dufferin_slide.py), and this design's own materials

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    # the lake's ice: deep blue at its shaded rim, pale blue-lilac, a pink sheen where it mirrors the sky
    'qc_beaver_ice': pk.make_ramp(['#24306E', '#4656A2', '#8492CE', '#BCC4EA', '#E6E0F2', '#FFF2F0']),
    # the city far below in the dusk: its ground, the haze over it, the far shore
    'qc_beaver_city': pk.make_ramp(['#181A4C', '#262660', '#363274', '#4C4086', '#6C5498', '#9A70A6', '#C890A8']),
    # spruce needles: deep teal in shade, a little moss in the light
    'qc_beaver_needle': pk.make_ramp(['#08182C', '#0E2838', '#163A46', '#22504E', '#3A6C5C']),
    # the chalet's timber
    'qc_beaver_wood': pk.make_ramp(['#1A1030', '#34203C', '#56304A', '#7E4A50', '#AE6E5C', '#E0A07A']),
    # iron: lamp posts
    'qc_beaver_iron': pk.make_ramp(['#100C28', '#1E1840', '#2E2856', '#463E70', '#6A5E8C']),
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


POSES = beat(FRAMES - 1) + 1          # 32 poses a loop


def still_fade(x, y, art):
    """1, or on the face fading to 0 over four pixels toward the clock's still space."""
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55)
    return min(1.0, max(side / 4, (y - 27) / 4 if y > 27 else 0))


# ---- the sky

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (6, d[1]), (11, d[2]), (15, d[3]), (19, d[4]), (22, d[5]), (25, d[7]), (28, d[9]),
                (30, d[10]), (63, d[10])]
    return [(0, d[0]), (10, d[1]), (18, d[2]), (25, d[3]), (26, d[5]), (27, d[7]), (28, d[9]), (30, d[10]),
            (63, d[10])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def clouds(im, art):
    if not art:
        return
    for cx, cy, w in ((44, 15, 13), (16, 19, 9), (30, 9, 7)):
        for y in range(cy - 2, cy + 2):
            for x in range(int(cx - w), int(cx + w) + 1):
                u = ((x - cx) / w) ** 2 + ((y - cy + 0.5) / 1.6) ** 2 + 0.6 * (vnoise(x, y * 3, 3, 8) - 0.5)
                if u < 1:
                    put(im, x, y, ramp('qc_dusk', 7.0 if y >= cy else 4.8), 0.7)
    for x, y in ((24, 3), (52, 5), (9, 8), (39, 2), (58, 12)):
        put(im, x, y, '#8C90D8', 0.6)


# ---- the city far below: the far shore, the river, the sprawl of lights and the towers

SHORE = 30            # the far shore's foot
RIVER = (31, 32)      # the river's rows
SPRAWL = (33, 43)     # the city's lights, from the river down to the park's rim


def far_shore(im, art):
    for x in range(N):
        top = SHORE - 0.6 - 1.4 * vnoise(x, 0, 11.0, 5) - 0.8 * smoothstep((40 - x) / 30)
        for y in range(int(top), SHORE + 1):
            put(im, x, y, ramp('qc_beaver_city', 4.6 - 0.6 * (y - top)), min(1.0, y + 1 - top))
    for y in RIVER:
        for x in range(N):
            c = ramp('qc_beaver_city', 1.2 if y == RIVER[0] else 1.6)
            if y == RIVER[0] and vnoise(x, 3, 3.0, 2) > 0.6:
                c = mix(c, ramp('qc_dusk', 8.0), 0.45)          # the glow's sheen on the far water
            put(im, x, y, c)


def sprawl(im, art):
    """The city's ground, hazy violet near the river and deeper toward us, under the park's rim."""
    for y in range(RIVER[1] + 1, SPRAWL[1] + 1):
        for x in range(N):
            t = (y - RIVER[1] - 1) / (SPRAWL[1] - RIVER[1])
            put(im, x, y, ramp('qc_beaver_city', 3.4 - 1.4 * t + 0.6 * (vnoise(x, y, 5.0, 9) - 0.5)))


def _lights():
    """Single lights scattered over the sprawl, never two touching, none in rows or columns: warm and cool, more and
    brighter toward us. (x, y, colour, twinkle phase or None)."""
    rnd = random.Random(23)
    out, taken = [], set()
    for y in range(RIVER[1] + 1, SPRAWL[1] + 1):
        t = (y - RIVER[1] - 1) / (SPRAWL[1] - RIVER[1])
        for x in range(N):
            dens = 0.10 + 0.20 * t + 0.25 * (vnoise(x, y, 6.0, 31) - 0.5)
            if rnd.random() < dens and not any((x + dx, y + dy) in taken for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                if (x, y - 2) in taken and (x, y - 4) in taken:
                    continue                      # no little columns
                warm = rnd.random() < 0.62
                if warm:
                    c = ramp('qc_window', 7.0 + 2.6 * rnd.random() * (0.5 + t))
                else:
                    c = mix('#9AB4F0', '#E4ECFF', rnd.random())
                out.append((x, y, c, rnd.random() if rnd.random() < 0.18 else None))
                taken.add((x, y))
    for x in range(1, N, 3):                       # the far shore's lights
        if rnd.random() < 0.5:
            out.append((x, SHORE - (x % 2), '#FFD890' if rnd.random() < 0.6 else '#C8D8FF', None))
    return out


LIGHTS = _lights()


def city_lights(im, art, b):
    for x, y, c, ph in LIGHTS:
        if ph is not None:
            # a slow dimming and brightening once a loop, stepped on the beat
            a = 1.0 - 0.6 * pk.bump(b / POSES - ph, 0.5)
            put(im, x, y, c, a)
        else:
            put(im, x, y, c)


# Towers: (x0, width, top row on the art version, top row on the face, slant) in the middle distance.
TOWERS = [(14, 2, 27, 30, 0), (19, 3, 24, 29, 0), (23, 2, 21, 28, 1), (26, 4, 18, 27, 0), (31, 3, 20, 28, 0),
          (35, 2, 17, 27, -1), (38, 4, 22, 28, 0), (43, 3, 25, 29, 0), (49, 2, 28, 30, 0)]


def towers(im, art):
    rnd = random.Random(5)
    foot = 36
    for x0, w, top_a, top_f, slant in TOWERS:
        top = top_a if art else top_f
        for x in range(x0, x0 + w):
            t = top + (max(0, (x - x0) if slant > 0 else (x0 + w - 1 - x)) if slant else 0)
            for y in range(t, foot + 1):
                lit = x == x0                              # the glow catches the left edge
                c = ramp('qc_beaver_city', (2.6 if lit else 1.8) + 0.4 * (y - t) / max(1, foot - t))
                put(im, x, y, c)
        # a few lit windows, scattered single pixels, never side by side
        cols = list(range(x0 + 1, x0 + w - 1)) or [x0 + w - 1]
        for y in range(top + 2, foot, 2):
            if rnd.random() < 0.45:
                x = rnd.choice(cols)
                put(im, x, y, ramp('qc_window', 6.4 + 2.4 * rnd.random()) if rnd.random() < 0.7 else '#B8CCF4', 0.85)


# ---- the park: the far bank, spruces, the chalet

CX, CY = 32.0, 52.0       # the lake's middle
LA, LB = 25.0, 8.0        # its half-width and half-height


def lake_v(x, y):
    """Where (x, y) lies against the lake's edge: under 1 on the ice."""
    return math.hypot((x + 0.5 - CX) / LA, (y + 0.5 - CY) / LB)


def rim_top(x):
    """The far bank's top row: the hill's crest, behind which the city lies below."""
    return 41.2 + 1.2 * vnoise(x, 0, 7.0, 13) - 0.8 * math.exp(-((x - 32) / 10) ** 2)


LAMPS = [(17, 44), (32, 43), (47, 44), (4, 54), (60, 53), (9, 62), (55, 62)]   # (x, foot row)


def lantern_at(lx, foot):
    """The top-left pixel of a lamp's lantern."""
    return lx - 1, foot - 8


def lamplight(x, y):
    t = 0.0
    for lx, foot in LAMPS:
        hx, hy = lantern_at(lx, foot)
        t += math.exp(-((x - lx) / 5.0) ** 2 - ((y - hy - 3) / 6.5) ** 2)
    return min(1.0, t)


def poollight(x, y):
    """The warm pools the lamps throw on the ice and snow round their feet: flat ovals."""
    t = 0.0
    for lx, foot in LAMPS:
        t += math.exp(-((x + 0.5 - lx) / 4.2) ** 2 - ((y + 0.5 - foot - 0.5) / 2.0) ** 2)
    return min(1.0, t)


def banks(im, art):
    """Snow from the rim down to the panel's foot, round the lake: lit pink and cream on the far bank, blue and lilac
    in the near bank's shade, warm under the lamps."""
    for x in range(N):
        top = rim_top(x)
        for y in range(int(top), N):
            a = min(1.0, y + 1 - top)
            n = vnoise(x * 0.7, y * 1.3, 5.0, 31)
            w = max(lamplight(x, y) * 0.6, poollight(x, y))
            if y < CY:
                step = 6.4 - 0.25 * (y - top) + 1.2 * n
                if y - top < 1:
                    step = 8.2
            else:
                step = 4.0 + 0.35 * (y - CY) * 0.4 + 1.6 * n
            c = ramp('qc_snow', step + 2.6 * w)
            put(im, x, y, c, a)


def ice(im, art):
    """The oval lake: blue at the shaded rim, pale toward the middle, a pink sheen at the far side where it mirrors the
    glow, skate marks curving round it, and the lamps' warm pools."""
    for y in range(int(CY - LB - 1), int(CY + LB + 2)):
        for x in range(N):
            acc, cnt = np.zeros(3), 0
            for sy in (0.25, 0.75):
                for sx in (0.25, 0.75):
                    u = math.hypot((x + sx - CX) / LA, (y + sy - CY) / LB)
                    if u < 1:
                        acc += arr(ice_colour(x, y, u))
                        cnt += 1
            if cnt:
                put(im, x, y, acc / cnt, cnt / 4)
    # a lip of shaded snow round the near edge, a lit one round the far edge
    for y in range(int(CY - LB - 1), int(CY + LB + 2)):
        for x in range(N):
            u = lake_v(x, y)
            if 1.0 <= u < 1.0 + 1.0 / LB * 1.2 and y > CY - 2:
                put(im, x, y, ramp('qc_snow', 3.0 + 2.0 * poollight(x, y)), 0.8)


def ice_colour(x, y, u):
    far = smoothstep((CY + 2 - y) / 9.0)                # 1 at the far side
    step = 5.4 + 1.6 * (1 - u) - 2.8 * smoothstep((u - 0.84) / 0.16) + 0.5 * vnoise(x * 0.4, y * 1.6, 6.0, 4)
    c = ramp('qc_beaver_ice', step)
    c = mix(c, ramp('qc_dusk', 8.4), 0.32 * far * (1 - smoothstep((u - 0.85) / 0.15)))
    # skate marks: thin rings round the lake, broken into arcs
    for r, seed in ((0.58, 1), (0.66, 2), (0.79, 3), (0.86, 4)):
        d = abs(u - r) * LB
        if d < 0.45:
            ang = math.atan2((y + 0.5 - CY) / LB, (x + 0.5 - CX) / LA)
            if vnoise(ang * 9.0, seed * 7, 2.0, 41) > 0.45:
                c = mix(c, ramp('qc_beaver_ice', 9.6) if seed % 2 else ramp('qc_beaver_ice', 4.6), 0.45)
    w = poollight(x, y)
    c = mix(c, ramp('qc_lamp', 8.6), 0.55 * w)
    return c


def spruce(im, cx, base, tiers, art):
    """A snow-heavy spruce: from the top down, tiers that widen, each a rounded cushion of snow (cream on the lit left,
    lilac on the right) drooping at its ends over a ragged dark underside of needles; a bowed top."""
    y = base - 4 * len(tiers) + 1
    put(im, int(cx), y - 1, ramp('qc_beaver_needle', 2.4))
    put(im, int(cx), y, ramp('qc_snow', 8.6))
    for i, w in enumerate(tiers):
        rows = (w - 1.6, w - 0.6, w + 0.2, w - 0.4)
        for j, half in enumerate(rows):
            yy = y + 1 + j
            for x in range(int(math.floor(cx - half)), int(math.ceil(cx + half)) + 1):
                d = abs(x + 0.5 - cx - 0.5)
                if d > half + 0.01:
                    continue
                lit = x <= cx
                if j < 2 or (j == 2 and d >= half - 1.2):
                    st = (8.4 if lit else 5.4) - 0.8 * j + 1.4 * lamplight(x, yy)
                    put(im, x, yy, ramp('qc_snow', st))
                else:
                    if j == 3 and (x * 5 + i * 3) % 3 == 0:
                        continue                   # ragged needles
                    put(im, x, yy, ramp('qc_beaver_needle', 1.0 + (1.2 if lit else 0) + 0.4 * (j == 2)))
        y += 4
    for yy in range(y + 1, base + 1):
        put(im, int(cx), yy, ramp('qc_beaver_wood', 1.0))


def chalet(im, art):
    """A long low chalet at the lake's left end: a broad snowy roof, a band of warm glass under it in long panes, a
    timber gable end. Never two small windows side by side."""
    x0, x1, eave, base = 0, 13, 38, 45
    for y in range(32, eave + 1):
        t = (y - 32) / (eave - 32)
        l, r = x0, int(x1 - 4 + 5 * t)
        for x in range(l, r + 1):
            c = ramp('qc_snow', 8.4 - 1.2 * t + (0 if x < r - 1 else -2.4))
            if y == eave:
                c = ramp('qc_snow', 5.0)
            put(im, x, y, c)
    for y in range(eave + 1, base + 1):
        for x in range(x0, x1 + 1):
            put(im, x, y, ramp('qc_beaver_wood', 1.6 + (0.6 if y % 2 else 0) - (0.8 if x == x1 else 0)))
    # the glass band: long panes of warm light, divided only by thin upright mullions
    for y in (eave + 2, eave + 3, eave + 4):
        for x in range(x0, x1 - 1):
            if x in (4, 9):
                continue
            put(im, x, y, ramp('qc_window', 8.6 - 1.4 * (y - eave - 2) / 2 + 0.6 * (x % 5 == 2)))
    for x in range(x0, x1 + 1):                     # its light on the snow in front
        put(im, x, base + 1, ramp('qc_lamp', 7.0), 0.45)


# ---- lamps

def lamps(im, art, front):
    """Each lamp: a dark iron post with a 1 px cap on a lantern three by two; drawn in front of the skaters or behind."""
    for lx, foot in LAMPS:
        if (foot > 60) != front:
            continue
        hx, hy = lantern_at(lx, foot)
        for y in range(hy + 2, foot + 1):
            put(im, lx, y, ramp('qc_beaver_iron', 1.0))
        put(im, lx, hy - 1, ramp('qc_beaver_iron', 0.8))
        for i, c in enumerate(('#FFB860', '#FFF4CC', '#FFB860')):
            put(im, hx + i, hy, c)
        for i, c in enumerate(('#E8844C', '#FFD27A', '#E8844C')):
            put(im, hx + i, hy + 1, c)


def halos(im, art):
    for lx, foot in LAMPS:
        hx, hy = lantern_at(lx, foot)
        cx, cy = lx + 0.5, hy + 1.0
        for y in range(hy - 7, hy + 9):
            for x in range(lx - 7, lx + 8):
                d = math.hypot(x + 0.5 - cx, (y + 0.5 - cy) * 1.1) / 6.5
                if d < 1 and not (hx <= x <= hx + 2 and hy - 1 <= y <= hy + 1) and not (x == lx and y > hy):
                    put(im, x, y, mix('#D86A60', '#FFC878', 1 - d), 0.36 * (1 - d) ** 2 * still_fade(x, y, art))


# ---- the skaters

HAIR = '#2E1C2C'
LEGS = '#24203E'
SKIN = ['#F0BC94', '#A87048', '#E0A880', '#7A4E36', '#ECC0A0', '#C88C64']


def tone(c, f):
    """A colour darkened (f < 0) or lightened (f > 0) by |f|."""
    return mix(c, '#14102C', -f) if f < 0 else mix(c, '#FFF0E0', f)


# Six people in five groups round the ring: (name, coat, skin, start angle in turns, kind).
GROUPS = [
    ('rust', '#A8543C', SKIN[0], 0.00, 'adult'),
    ('teal', '#2E7E7E', SKIN[1], 0.20, 'adult'),
    ('child', '#BE9634', SKIN[2], 0.40, 'child'),
    ('pair', ('#7A4272', '#4E5E8C'), (SKIN[3], SKIN[4]), 0.60, 'pair'),
    ('moss', '#5E7038', SKIN[5], 0.80, 'backward'),
]

# Sprites, feet on the bottom row, drawn for a skater moving right (R), toward us (D) and away (U); left is R mirrored.
# T toque, h hair, s skin, C coat, c coat in shade, l legs. Two pixels wide in every row.
ADULT = {
    'R': [['..TT', '..hs', '.CC.', '.cC.', '.ll.', 'l.l.'],      # pushing: the back leg out, leaning on
          ['.TT.', '.hs.', '.CC.', '.Cc.', '.ll.', '.ll.']],     # gliding
    'D': [['TT', 'ss', 'CC', 'cC', 'll', 'l.'],
          ['TT', 'ss', 'Cc', 'CC', 'll', '.l']],
    'U': [['TT', 'hh', 'CC', 'Cc', 'll', '.l'],
          ['TT', 'hh', 'cC', 'CC', 'll', 'l.']],
}
CHILD = {
    'R': [['..TT', '..hs', '.CC.', '.l.l'],
          ['.TT.', '.hs.', '.CC.', '.ll.']],
    'D': [['TT', 'ss', 'CC', 'll'], ['TT', 'ss', 'Cc', 'll']],
    'U': [['TT', 'hh', 'CC', 'll'], ['TT', 'hh', 'cC', 'll']],
}
# the child's wobble crossing the front: tipping back, nearly over, then upright again
WOBBLE = [['.TT.', '.hs.', '.CC.', '.ll.'],
          ['TT..', '.hs.', '.CC.', '.ll.'],         # tipping back
          ['TT..', 'hs..', '.CC.', '..ll'],         # nearly over: feet run on ahead
          ['..TT', '.hs.', '.CC.', '.ll.'],         # thrown forward to catch it
          ['.TT.', '.hs.', '.CC.', '.ll.']]


def lane(phi):
    """The skaters' feet at angle phi (anticlockwise from above, 0 at the east end): a ring inside the shore."""
    return CX + 18.5 * math.cos(phi), CY + 0.5 - 5.0 * math.sin(phi)


def _arc():
    """The lane's angle against the share of the way round it, measured with depth counted 1.8 times its height on
    the panel: so the skaters keep their spacing at the ends of the oval instead of bunching there."""
    phis = np.linspace(-math.pi / 2, 1.5 * math.pi, 2001)
    pts = np.array([lane(p) for p in phis])
    steps = np.hypot(np.diff(pts[:, 0]), 1.8 * np.diff(pts[:, 1]))
    s = np.concatenate([[0.0], np.cumsum(steps)])
    return s / s[-1], phis


_S, _PHI = _arc()


def angle_at(turns):
    """The lane's angle a share `turns` of the way round from the middle of the front."""
    return float(np.interp(turns % 1.0, _S, _PHI))


def facing(phi, backward=False):
    """Which way a skater at phi faces, moving anticlockwise: 'R', 'L', 'U' (away) or 'D' (toward us)."""
    vx, vy = -18.5 * math.sin(phi), -5.0 * math.cos(phi)
    if backward:
        vx, vy = -vx, -vy
    if abs(vx) > 2.2 * abs(vy):
        return 'R' if vx > 0 else 'L'
    return 'U' if vy < 0 else 'D'


def lit(c, x, y, w=None):
    w = lamplight(x, y) if w is None else w
    return mix(mix(c, '#283070', 0.08), mix(c, '#FFE8B8', 0.25), min(1.0, 0.3 + 0.7 * w))


def draw(im, rows, fx, fy, legend, mirror=False):
    """A sprite with its feet's row at fy and its middle column at fx."""
    h, w = len(rows), max(len(r) for r in rows)
    x0, y0 = int(round(fx - w / 2)), int(round(fy)) - h + 1
    for j, row in enumerate(rows):
        r = row.ljust(w, '.')
        for i, ch in enumerate(r[::-1] if mirror else r):
            if ch in legend:
                put(im, x0 + i, y0 + j, lit(legend[ch], x0 + i, y0 + j))


def legend_for(coat, skin):
    return {'T': tone(coat, -0.30), 'h': HAIR, 's': skin, 'C': coat, 'c': tone(coat, -0.22), 'l': LEGS}


def sprite_rows(kind, face, p, phi, b):
    book = CHILD if kind == 'child' else ADULT
    key = 'R' if face in 'RL' else face
    rows = book[key][p % 2]
    if kind == 'child' and face == 'R' and b in WOBBLE_AT:
        rows = WOBBLE[WOBBLE_AT[b]]
    return rows


WOBBLE_AT = {}


def shadow(im, fx, fy, length=3.2):
    """A short shadow on the ice from the feet, pointing away from the nearest lamp."""
    lx, foot = min(LAMPS, key=lambda L: (L[0] - fx) ** 2 + ((L[1] - fy) * 2.4) ** 2)
    dx, dy = fx - lx, (fy - foot) * 2.4
    d = math.hypot(dx, dy) or 1.0
    ux, uy = dx / d, dy / d / 2.4
    for i in range(1, int(length) + 2):
        x, y = fx + ux * i, fy + uy * i
        q = (int(math.floor(x)), int(round(y)))
        if lake_v(*q) < 0.98:
            put(im, q[0], q[1], '#36428A', 0.6 * (1 - i / (length + 2)))


def skaters(im, b, art):
    items = []
    for name, coat, skin, start, kind in GROUPS:
        phi = angle_at(start + b / POSES)
        fx, fy = lane(phi)
        items.append((fy, name, coat, skin, kind, phi, fx))
    for fy, name, coat, skin, kind, phi, fx in sorted(items):
        p = b + int(name == 'teal')
        if kind == 'pair':
            face = facing(phi)
            far, near = ((coat[1], skin[1]), (coat[0], skin[0]))
            shadow(im, fx, fy)
            if face in 'RL':
                s = 1 if face == 'R' else -1
                # the far one a step ahead and a row up, a hand between them
                draw(im, ADULT['R'][p % 2], fx + 2.5 * s, fy - 1, legend_for(*far), mirror=s < 0)
                draw(im, ADULT['R'][(p + 1) % 2], fx - 1.0 * s, fy, legend_for(*near), mirror=s < 0)
                put(im, int(round(fx + 0.6 * s)), int(round(fy)) - 2, lit(tone(near[0], -0.1), fx, fy))
            else:
                key = face
                draw(im, ADULT[key][p % 2], fx - 2.0, fy - (1 if key == 'U' else 0), legend_for(*far))
                draw(im, ADULT[key][(p + 1) % 2], fx + 2.0, fy, legend_for(*near))
                put(im, int(round(fx)), int(round(fy)) - 1, lit(tone(near[0], -0.1), fx, fy))
            continue
        face = facing(phi, backward=kind == 'backward')
        rows = sprite_rows(kind, face, p, phi, b)
        shadow(im, fx, fy, 2.4 if kind == 'child' else 3.2)
        draw(im, rows, fx, fy, legend_for(coat, skin), mirror=face == 'L')


def _wobble():
    """The beats at which the child, crossing the front of the lake, wobbles: centred where it is nearest us."""
    start = [g for g in GROUPS if g[0] == 'child'][0][3]
    mid = round(((0.0 - start) % 1.0) * POSES)            # phi = -pi/2: the middle of the front
    return {mid - 2 + i: i for i in range(len(WOBBLE))}


WOBBLE_AT.update(_wobble())


# ---- snowflakes

def flakes(depth):
    rnd = random.Random(60 + depth)
    period, count = ((32, 6), (64, 4))[depth]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.0), rnd.random(), period)
            for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def snow(im, b, depth, art):
    for x0, ph, sway, sp, period in FLAKES[depth]:
        y = (ph + b / POSES) * period - period
        while y < N + 2:
            x = x0 + sway * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth == 0 else (['oo', 'o.'] if int(x0) % 2 else ['o', 'o'])
            for q, (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                c = mix('#A8B0E8' if depth == 0 else '#DCE0FA', '#FFE2B0', lamplight(*q))
                put(im, *q, c, a * (.5 if depth == 0 else .8) * still_fade(*q, art))
            y += period


# ---- a frame

_BACK = {}


def back(art):
    """Everything that never moves, behind the skaters (the city's twinkling lights are laid on per pose)."""
    if art not in _BACK:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(sky_colour(art, y))
        clouds(im, art)
        far_shore(im, art)
        towers(im, art)
        sprawl(im, art)
        _BACK[art] = im
    return _BACK[art].copy()


_PARK = {}


def park(art):
    """The park in front of the city: the bank, trees, chalet, ice, back lamps and halos, as colour and cover."""
    if art not in _PARK:
        out = []
        for ground in (0.0, 255.0):
            im = np.full((N, N, 3), ground)
            banks(im, art)
            for cx, base, tiers in ((24.5, 44, (1.5, 2.5)), (41.5, 44, (1.5, 2.5, 3))):
                spruce(im, cx, base, tiers, art)
            ice(im, art)
            chalet(im, art)
            spruce(im, 58.5, 52, (1.5, 2.5, 3, 3.5, 4.5, 5, 5.5, 6) if art else (1.5, 2, 2.5, 3, 3.5, 4.5, 5, 5.5, 6, 6), art)
            spruce(im, 3.5, 36, (1.5, 2.5, 3, 4, 4.5, 5) if art else (1.5, 2, 2.5, 3, 4, 4.5, 5), art)
            lamps(im, art, False)
            halos(im, art)
            out.append(im)
        black, white = out
        cover = np.clip(1 - (white - black).mean(axis=2, keepdims=True) / 255.0, 0, 1)
        colour = np.where(cover > 1e-3, black / np.maximum(cover, 1e-3), 0)
        _PARK[art] = (colour, cover)
    return _PARK[art]


def frame_at(b, art):
    im = back(art)
    city_lights(im, art, b)
    snow(im, b, 0, art)
    colour, cover = park(art)
    im = im * (1 - cover) + colour * cover
    skaters(im, b, art)
    lamps(im, art, True)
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
                poses[b] = np.clip(frame_at(b, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'skaters')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
