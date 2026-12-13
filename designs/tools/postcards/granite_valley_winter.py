"""granite-valley-winter: Valley in Winter, a spare design of Winter Postcards (undated).

The picture. A storm is clearing over a deep, U-shaped granite valley of our own, of the Sierra kind. Two sheer walls
frame it: on the left one in cold slate shadow, its hanging valley's lip letting go of a thin waterfall that the wind
turns to mist long before it lands; on the right the great wall, a tall blunt prow with long upright cracks and thin
ledges of snow, glowing apricot and rose in the one shaft of late sun that comes through a torn, slate-violet cloud. Far
up the valley a rounded dome stands in the haze. Below, all under new snow: a woods line at the walls' feet, a frozen
meadow with long blue shadows, a black river that winds out of the right-hand woods with cushions of snow on its stones
and the lit wall faint in it, and snow-heavy pines on both sides. Five small mule deer cross the meadow in a line. In
front, a person in a red jacket on snowshoes waits with a camera lifted, beside the snowman they have built, which
looks at the valley too.

The loop, 48 frames at 200 ms (9.6 s). Frame 0 is the valley at its clearest. A long, low bank of cloud drifts in from
the left (4-20) and the light on the walls and the snow dims from the foot up, through rose and lilac to blue (5-21);
a few flakes fall. The person lowers the camera (21), shrugs (24), pats the snowman's head (27) and turns to go
(30-38). Behind their back the cloud tears and the light comes back from the top of the wall down, through rose to gold
(31-44); the bank tears with it. The last deer stops (33-42), looks back at the light and then at the person. The
person turns round, throws up both arms (40) and lifts the camera again (46).

How it is drawn. Every surface is a material at a step of its ramp, with a share of the sun: each material has three
ramps, without the sun, half way (always rose or lilac) and in the full late sun, so that light comes and goes through
rose and never through grey (`colour`). `light(t, high)` says how much sun something at a height has at time t.
Everything steps on the shared beat of three frames (`pose`), the light included.

Flicker. The light takes ten frames or more to go and to come back at any pixel. The bank thickens once and thins once
at each pixel. Flakes are uneven blobs blended up and down only. The fall's mist sways in one broad curve a loop.

The face. The clock and date sit on an even band of the cloud, x 10-54 and rows 0-27, which never changes: the walls
rise in the side columns, the lit shoulder of the great wall and the dome stand below row 28, and there the cloud's
lower edge glows and lifts.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, rgb, hexc, vnoise, smoothstep, near_calm  # noqa: E402

SLUG = 'granite-valley-winter'
FRAMES = 48
META = {"title": "Valley in Winter", "category": "nature",
        "description": "Storm cloud lifts off a snowy granite valley and late sun sets the great wall alight, just as a "
                       "photographer turns to go. #mountains #winter #pixelart"}
TEXT = ('#FFFFFF', '#FFE0B0')


def ramp(*keys):
    return [np.array(rgb(c), float) for c in pk.make_ramp(list(keys))]


# Each material three times: without the sun, half-way (always rose or lilac) and in the full late sun.
MATS = {
    'rock': (ramp('#1E2450', '#36427A', '#5A6AA0', '#8694C0', '#B4C0DE'),
             ramp('#33295E', '#6A4C86', '#A8749C', '#D69CAC', '#F0C8C4'),
             ramp('#54346A', '#A0587C', '#E88C78', '#FFC07C', '#FFEBB4')),
    'snow': (ramp('#34488C', '#5670B4', '#86A0D6', '#B0C4EC', '#D8E4FA'),
             ramp('#4A4C98', '#7C78BE', '#B49CD0', '#DCBEDC', '#F2DCE8'),
             ramp('#5A62B4', '#8E92D6', '#D8B4D4', '#FFDCC4', '#FFF4DC')),
    'far': (ramp('#4C5A92', '#6474A8', '#8292C0', '#A2B2D6', '#C6D2EA'),
            ramp('#645A98', '#8A74AC', '#B294BC', '#D4B4C8', '#ECD4DC'),
            ramp('#86689C', '#B884A4', '#E4A6A4', '#FBCBAC', '#FFE8C8')),
    'pine': (ramp('#0A1838', '#10264A', '#1C3C5C', '#34586E', '#5C8090'),
             ramp('#0E1A3A', '#182A4C', '#2A4260', '#4A5E72', '#7C8494'),
             ramp('#10203C', '#1C3448', '#385050', '#6C7458', '#B4A070')),
    'water': (ramp('#0A1230', '#101C42', '#1C2E5C', '#34507E', '#6280A8'),
              ramp('#0E1232', '#1C1C48', '#3C3064', '#7C5684', '#B888A0'),
              ramp('#10142E', '#241E46', '#6A3C5E', '#D07C64', '#FFC488')),
    'storm': (ramp('#343A66', '#444A7A', '#565C8E', '#6E74A4', '#8C94BE'),
              ramp('#3C3868', '#504A7E', '#6C5C90', '#98789E', '#C49CB0'),
              ramp('#403A6A', '#584C80', '#845E88', '#D08C84', '#FFCC94')),
}


def colour(mat, step, light):
    """A material at a step of its ramp, with `light` of the sun on it, 0..1."""
    step = max(0.0, min(10.0, round(step * 2) / 2))
    i = min(9, int(step))
    three = [r[i] + (r[i + 1] - r[i]) * (step - i) for r in MATS[mat]]
    a, b, t = (three[0], three[1], 2 * light) if light < 0.5 else (three[1], three[2], 2 * light - 1)
    return a + (b - a) * t


# ---- the light's clock

def light(k, high):
    """The sun at frame k on something `high` (0 the valley floor, 1 the top of the wall): it goes from the foot up and
    comes back from the top down."""
    gone = smoothstep((k - 5 - 6 * high) / 10)
    back = smoothstep((k - 31 - 3 * (1 - high)) / 10)
    return 1 - gone + back


# ---- the picture as materials: {(x, y): (material, step, how much of the sun it takes, how high it stands)}

def inside(points, x, y):
    hit = False
    for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            hit = not hit
    return hit


def face(px, points, mat, step, sun, grain=0.9, seed=0, down=0.0):
    """One smooth face of rock, with faint upright streaks."""
    ys = [p[1] for p in points]
    for y in range(max(0, math.floor(min(ys))), min(N, math.ceil(max(ys)) + 1)):
        for x in range(N):
            if inside(points, x + 0.5, y + 0.5):
                s = step + grain * 2 * (vnoise(x * 2.2, y * 0.3, 3.0, 31 + seed) - 0.5) + down * (y - min(ys)) / (max(ys) - min(ys))
                px[(x, y)] = (mat, s, sun, max(0.0, min(1.0, (40 - y) / 38)))


def walk(points):
    out = []
    for a, b in zip(points, points[1:]):
        out += [p for p in pk.line(*a, *b) if not out or p != out[-1]]
    return out


def crack(px, points, depth=2.6):
    for x, y in walk(points):
        if (x, y) in px:
            m, s, sun, h = px[(x, y)]
            px[(x, y)] = (m, s - depth, sun * 0.92, h)


def ledge(px, points, thick=None):
    """A thin ledge of snow, with the rock dark under it."""
    way = walk(points)
    for i, (x, y) in enumerate(way):
        if (x, y) not in px:
            continue
        sun, h = px[(x, y)][2:]
        px[(x, y)] = ('snow', 8.6 if sun > 0.5 else 6.4, sun, h)
        if thick and thick[0] <= i < thick[1] and (x, y - 1) in px:
            px[(x, y - 1)] = ('snow', 9.4 if sun > 0.5 else 7.4, sun, h)
        if (x, y + 1) in px and (x, y + 1) not in way:
            m, s, sun, h = px[(x, y + 1)]
            px[(x, y + 1)] = (m, s - 1.6, sun, h)


def cap(px, x0, x1, deep, mat='rock', sun=None):
    """Snow along the top of whatever rock stands in columns x0..x1."""
    for x in range(x0, x1 + 1):
        ys = [y for y in range(N) if (x, y) in px and px[(x, y)][0] == mat]
        if not ys or min(ys) == 0:
            continue
        for i in range(deep + (noise(x // 2, 3, 91) > 0.55)):
            s, h = px[(x, min(ys) + i)][2:]
            px[(x, min(ys) + i)] = ('snow', 9.4 - 1.5 * i if s > 0.5 else 7 - 1.2 * i, s, h)


def right_wall(art):
    px = {}
    if art:
        face(px, [(50, 5), (54, 6), (55, 18), (54, 30), (58, 43), (50, 43), (52, 28), (51, 16)], 'rock', 3.6, 0.8, 0.6, 2)
        face(px, [(43, 8), (46, 5), (51, 5), (52, 16), (52, 28), (51, 43), (34, 43), (38, 33), (40, 24), (41, 14)], 'rock', 7.4, 1, 0.8, 1, -1.2)
        face(px, [(43, 8), (46, 8), (45, 18), (43, 27), (41, 36), (40, 43), (34, 43), (38, 33), (40, 24), (41, 14)], 'rock', 8.8, 1, 0.5, 3, -1.0)
        face(px, [(46, 22), (51, 18), (52, 28), (51, 43), (46, 43), (47, 32)], 'rock', 6.2, 1, 0.6, 5, -0.8)
        face(px, [(54, 6), (56, 2), (60, 1), (64, -2), (65, 43), (58, 43), (54, 30), (55, 18)], 'rock', 7.0, 1, 0.8, 4, -1.6)
        face(px, [(60, 1), (64, -2), (65, 43), (62, 43), (61, 26), (62, 14)], 'rock', 5.0, 0.9, 0.6, 6, -0.6)
        crack(px, [(48, 8), (48, 14), (49, 19)])
        crack(px, [(44, 22), (44, 29), (43, 35)], 1.8)
        crack(px, [(58, 9), (57, 17), (58, 24), (57, 29)], 2.2)
        ledge(px, [(41, 20), (44, 19), (47, 20)], (1, 4))
        ledge(px, [(47, 32), (50, 33)])
        ledge(px, [(55, 24), (58, 25), (61, 24)], (2, 5))
        ledge(px, [(57, 12), (61, 10)])
        cap(px, 42, 63, 1)
    else:
        face(px, [(53, 28), (56, 30), (56, 43), (49, 43), (51, 34)], 'rock', 3.6, 0.8, 0.6, 2)
        face(px, [(41, 31), (44, 29), (48, 28), (52, 28), (52, 36), (50, 43), (34, 43), (38, 36)], 'rock', 7.6, 1, 0.8, 1, -1.0)
        face(px, [(41, 31), (43, 30), (43, 36), (40, 43), (34, 43), (38, 36)], 'rock', 9.0, 1, 0.5, 3, -0.8)
        face(px, [(55, -1), (65, -1), (65, 43), (55, 43), (56, 30), (55, 28)], 'rock', 7.4, 1, 0.8, 4, -1.2)
        face(px, [(61, -1), (65, -1), (65, 43), (62, 43), (60, 26), (62, 12)], 'rock', 5.2, 0.9, 0.6, 6, -0.6)
        crack(px, [(58, 3), (57, 11), (58, 17)], 2.2)
        crack(px, [(47, 31), (47, 37)], 2.0)
        ledge(px, [(55, 21), (58, 22), (61, 21)], (2, 5))
        ledge(px, [(58, 8), (62, 6)])
        cap(px, 40, 53, 1)
    return px


def left_wall(art):
    """The wall in shadow: a tall blunt face, a hanging valley's lip where the fall leaps, and a buttress below it."""
    px = {}
    if art:
        face(px, [(-1, -1), (11, -1), (12, 6), (13, 16), (-1, 16)], 'rock', 3.0, 0.1, 0.7, 11, 0.6)
        face(px, [(6, -1), (11, -1), (12, 6), (13, 16), (9, 16), (8, 8)], 'rock', 4.4, 0.16, 0.6, 12)
        face(px, [(-1, 15), (13, 15), (21, 16), (22, 22), (21, 27), (24, 34), (30, 43), (-1, 43)], 'rock', 2.4, 0.1, 0.7, 13, 0.8)
        face(px, [(14, 15), (21, 16), (22, 22), (21, 27), (24, 34), (30, 43), (21, 43), (17, 33), (15, 24)], 'rock', 3.8, 0.18, 0.6, 14)
        crack(px, [(4, 2), (4, 9), (5, 14)], 1.4)
        crack(px, [(9, 19), (9, 26), (10, 33), (10, 38)], 1.4)
        ledge(px, [(13, 15), (17, 15), (21, 16)], (0, 9))
        ledge(px, [(1, 6), (5, 5)])
        ledge(px, [(2, 27), (6, 28), (10, 27)], (2, 6))
        rim(px, 0, 22)
    else:
        face(px, [(-1, -1), (5, -1), (6, 6), (6, 15), (-1, 15)], 'rock', 3.4, 0.12, 0.7, 12)
        face(px, [(-1, 14), (7, 14), (9, 17), (9, 24), (12, 31), (18, 38), (24, 43), (-1, 43)], 'rock', 2.4, 0.1, 0.7, 13, 0.8)
        face(px, [(5, 14), (7, 14), (9, 17), (9, 24), (12, 31), (18, 38), (24, 43), (15, 43), (9, 34), (6, 24)], 'rock', 3.8, 0.18, 0.6, 14)
        crack(px, [(2, 18), (2, 25), (3, 32)], 1.4)
        ledge(px, [(2, 14), (7, 14)], (0, 6))
        ledge(px, [(0, 4), (3, 3)])
        ledge(px, [(1, 26), (5, 27)])
        rim(px, 0, 10)
    return px


def rim(px, x0, x1):
    """The cloud's light along the shaded wall's outline."""
    for (x, y), (m, st, sun, h) in list(px.items()):
        if m == 'rock' and x0 <= x <= x1 and (x + 1, y) not in px and y < 30:
            px[(x, y)] = (m, st + 2.2, sun, h)


def dome(art):
    """The dome far up the valley: a long gentle shoulder on the left, a rounded crown, a steep fall on the right into the
    great wall's shadow. Darker than the hazy air behind it, its crown snowy, with a few dark water streaks."""
    px = {}
    peak, top, tall = (35.5, 22, 10) if art else (33.5, 31, 6)
    for x in range(12, 50):
        if x < peak:
            u = (peak - x - 0.5) / (14 if art else 11)
            d = top + tall * min(1.0, u ** 1.7) if u < 1 else 99
        else:
            u = (x + 0.5 - peak) / (5.5 if art else 5)
            d = top + tall * min(1.0, u ** 2.2 * 1.1) if u < 1 else 99
        low = (31 if art else 36.5) + 0.2 * abs(x - 40) + 1.2 * (vnoise(x, 2, 3, 71) - 0.5)
        for y in range(math.floor(min(d, low)), 43):
            if y < d:
                px[(x, y)] = ('far', 3.4 + (1.8 if y < low + 1.2 else 0) - 0.12 * (y - low), 0.7, 0.3)
                continue
            left = x < peak - 1
            s_ = (4.0 if left else 2.4) - 0.06 * (y - top)
            band = y - d
            if band < 1.2 and y < top + 2.5:
                s_ = 8.6 if left else 6.0                       # new snow on the crown
            elif band < 1.2:
                s_ += 1.0
            elif vnoise(x * 2.4, y * 0.3, 2.0, 74) > 0.7:
                s_ -= 1.0                                       # water streaks down the granite
            px[(x, y)] = ('far', s_, 0.85 if left else 0.5, 0.45)
    return px


# ---- the valley floor, the same in both versions

# the river as (column, row, half its width), from the valley's head to our feet
FAR_REACH = [(58, 48.2, 0.8), (53, 48.8, 1.0), (47, 49.6, 1.2)]
NEAR_REACH = [(47, 49.6, 1.2), (41, 50.8, 1.4), (35, 52.6, 1.7), (31, 55.2, 1.9), (31.5, 58.2, 2.2), (37, 61.0, 2.5),
              (45, 63.4, 2.9), (50, 66, 3.2)]
FOOT = 40


def curve(points, per=14):
    """A smooth line through the points (Catmull-Rom), as many small steps."""
    p = [points[0]] + points + [points[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(per):
            t = i / per
            out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t
                                    + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in range(3)))
    return out + [points[-1]]


def river():
    cells = set()
    for cx, cy, r in curve(FAR_REACH) + curve(NEAR_REACH):
        for y in range(FOOT, N):
            for x in range(N):
                if ((x + 0.5 - cx) / (r * 1.9 + 0.3)) ** 2 + ((y + 0.5 - cy) / r) ** 2 <= 1:
                    cells.add((x, y))
    for cx, cy, w in ((43, 50.0, 1.6), (30, 57.6, 2.0), (41, 62.2, 1.7)):          # cushions of snow on stones in it
        cells -= {(x, y) for (x, y) in cells if ((x + 0.5 - cx) / w) ** 2 + ((y + 0.5 - cy) / 1.1) ** 2 <= 1}
    return cells


WATER = river()
# the pines' long shadows, each from its foot to its tip: (x, row, x, row, half its width at the foot)
SHADOWS = [(9, 51.4, 40, 53.6, 1.6), (4, 52.6, 20, 56.6, 1.2), (15, 47.0, 34, 48.4, 0.8), (13, 43.5, 30, 44.8, 0.8),
           (25, 42.6, 44, 43.4, 0.6)]


def shadow_at(x, y):
    """How deep in a pine's shadow the snow lies, 0..1."""
    deep = 0.0
    for x0, y0, x1, y1, w in SHADOWS:
        t = (x - x0) / (x1 - x0)
        if 0 <= t <= 1:
            half = w * (1 - 0.7 * t) * (1 + 0.15 * math.sin(x * 0.9 + y0))
            deep = max(deep, smoothstep((half - abs(y + 0.5 - y0 - t * (y1 - y0))) / 0.7 + 0.5))
    return deep


def ground():
    px = {}
    for y in range(FOOT, N):
        for x in range(N):
            if (x, y) in WATER:
                continue
            rise = 2.2 * (vnoise(x * 0.5, y * 1.5, 4.5, 61) - 0.5)
            s, sun = 8.0 + rise, 1.0
            d = shadow_at(x, y)
            if d > 0.3:
                s, sun = 5.0 + 0.4 * rise, 0.42
            if (x, y + 1) in WATER:
                s = 9.6 if sun > 0.6 else 6.6                       # the rounded edge over the water
            if (x, y - 1) in WATER:
                s, sun = 4.4, 0.35                                  # and the bank that drops to it
            px[(x, y)] = ('snow', s, sun, 0.0)
    return px


# ---- pines

def pine(px, x, foot, tiers, seed=0, dim=0.0, sun=0.8):
    """A pine under new snow: a short dark trunk, then tiers from the foot up, each a rounded cushion of snow (cream on
    the lit left, lilac on the right) over a ragged hem of dark needles that hangs onto the tier below.
    tiers: (row of the hem, half width, how thick the snow lies, rows of needles) each, from the foot up."""
    for yy in range(foot - 3, foot + 1):
        px[(x, yy)] = ('pine', 0.6, 0.2, 0.08)
    for i, (y, w, thick, dark) in enumerate(tiers):
        cx = x + 0.5 + 0.5 * (noise(i, seed, 3) - 0.5)
        for xx in range(math.floor(cx - w), math.ceil(cx + w) + 1):
            u = (xx + 0.5 - cx) / (w + 0.3)
            if abs(u) >= 1:
                continue
            sag = 1.4 * abs(u) ** 1.8 + 0.7 * (noise(xx // 2, i, seed + 1) - 0.5)
            top = y - thick * (1 - abs(u) ** 2.4) ** 0.5 + sag * 0.6
            low = y + sag
            if abs(u) < 0.94:
                for yy in range(round(low), round(low + dark + 1.4 * noise(xx, i, seed + 7) - 0.9 * u * u) + 1):
                    px[(xx, yy)] = ('pine', (2.6 if u < -0.1 else 1.2) + 1.2 * (noise(xx, yy, seed) - 0.5) - dim, 0.0, 0.08)
            for yy in range(round(top), round(low) + 1):
                lit = u < 0.15
                st = (9.4 if lit else 6.6) - 1.6 * smoothstep((yy - top - 0.5) / max(1.5, low - top)) - dim
                px[(xx, yy)] = ('snow', st, sun if lit else sun * 0.35, 0.08)
    top = tiers[-1][0] - tiers[-1][2]
    px[(x, round(top) - 1)] = ('snow', 9.0 - dim, sun, 0.1)


def belt(px, art):
    """The woods along the walls' feet: little pines a step apart, each a dark point with a cap of snow."""
    for x in range(N):
        px[(x, 41)] = ('pine', 1.4 + 0.6 * noise(x, 1, 80), 0.2, 0.06)
        px[(x, 42)] = ('pine', 1.0, 0.2, 0.06) if noise(x, 2, 80) > 0.4 else px.get((x, 42), ('snow', 5.0, 0.4, 0.0))
    x = 0
    while x < N:
        side = max(0.0, abs(x - 33) - 4) / 26
        tall = round(2 + 3 * side + 2 * noise(x, 1, 81))
        for j in range(tall):
            half = (tall - j) / tall * 1.3
            for xx in range(round(x - half), round(x + half) + 1):
                if 0 <= xx < N:
                    snowy = j > 0 and xx <= x and (j % 2 == 1 or j == tall - 1)
                    px[(xx, 40 - j)] = (('snow', 6.6 if xx > 30 else 5.0, 0.7 if xx > 30 else 0.25, 0.06) if snowy else
                                        ('pine', 2.2 - side + (0.6 if xx < x else 0), 0.4 if xx > 30 else 0.1, 0.06))
        x += 2 + (noise(x, 3, 81) > 0.5)


def woods(px):
    pine(px, 4, 54, [(50, 5.2, 2.6, 2), (45, 4.6, 2.6, 2), (40, 3.9, 2.4, 2), (35, 3.2, 2.2, 2), (30.5, 2.4, 2.0, 2),
                     (26.5, 1.6, 1.8, 1)], 5, 0.4, 0.5)
    pine(px, 12, 49, [(47, 3.0, 2.0, 2), (43, 2.4, 1.8, 2), (39.5, 1.7, 1.6, 1), (36.5, 1.0, 1.4, 1)], 6, 0.2, 0.6)
    pine(px, 59, 59, [(55, 5.8, 2.8, 2), (50, 5.2, 2.8, 2), (45, 4.5, 2.6, 2), (40, 3.8, 2.4, 2), (35, 3.0, 2.2, 2),
                      (30.5, 2.2, 2.0, 1), (27, 1.4, 1.6, 1)], 7, 0.0, 0.9)
    pine(px, 52, 49, [(47, 3.0, 2.0, 2), (43, 2.4, 1.8, 2), (39.5, 1.7, 1.6, 1), (36.5, 1.0, 1.4, 1)], 8, 0.0, 0.9)


# ---- the sky

TEAR = [(8, 17.0, 0.6), (16, 14.0, 1.6), (22, 12.2, 2.6), (28, 9.6, 2.2), (34, 8.4, 2.9), (40, 5.2, 1.9), (47, 3.0, 1.3), (56, 0.0, 0.8)]
CEILING = [(2, 3, 9), (14, 2, 8), (25, 1, 9), (37, -1, 8), (48, -2, 7), (58, -3, 8), (9, 12, 6), (18, 7, 5),
           (20, 19, 6), (28, 17, 6), (36, 14, 6.5), (43, 11, 5), (50, 8, 5), (13, 20, 5)]


def air(y, art, l):
    """The clear air under the cloud, hazy towards the valley's head."""
    top = 14 if art else 27
    t = smoothstep((y - top) / (40 - top))
    return colour('far', 2.0 + 5.4 * t, l)


def tear_mid(x):
    return 9.5 - 0.07 * (x - 30) + 1.2 * math.sin(x * 0.21 + 1.0)


def sky(t, art):
    f = {}
    if not art:
        l = light(t, 0.3)
        for y in range(0, 44):
            for x in range(N):
                even = colour('storm', 2.6 + y * 0.03 + 0.5 * (vnoise(x, y * 2.2, 9, 97) - 0.5), 0.3)
                edge = 30.2 + 1.2 * math.sin(x * 0.42) + 1.0 * math.sin(x * 0.19 + 2)
                if y <= 27:
                    f[(x, y)] = even
                elif y < edge:
                    u = (y - 27) / (edge - 27)
                    f[(x, y)] = colour('storm', 3.0 + 5.6 * u, l * (0.4 + 0.6 * u))
                else:
                    f[(x, y)] = air(y, art, l)
        return f
    lo, up = light(t, 0.3), light(t, 0.9)
    for y in range(0, 44):
        for x in range(N):
            mid = tear_mid(x)
            half = 2.6 + 1.6 * vnoise(x, 7, 4.0, 95)
            d = (y + 0.5 - mid) / half                            # -1 .. 1 inside the tear
            ragged = 0.55 * (vnoise(x * 1.2, y * 0.9, 2.8, 96) - 0.5)
            open_ = 1 - abs(d) + ragged
            if y < mid:
                bill = vnoise(x * 0.9, y * 1.4, 4.2, 98)
                cloud = colour('storm', 1.4 + 2.4 * bill + 3.6 * smoothstep(1 - (mid - y) / 6) * up, up * smoothstep(1 - (mid - y) / 7))
            else:
                under = (y - mid) / 10
                cloud = colour('storm', 2.6 + 1.8 * vnoise(x * 0.8, y * 1.2, 3.6, 99) + 3.0 * smoothstep(1 - under) * up
                               - 2.0 * smoothstep(under - 0.4), up * smoothstep(1.2 - under))
                low = 19 + 2.2 * vnoise(x, 3, 6, 100)
                if y > low:
                    cloud = cloud + (air(y, art, lo) - cloud) * smoothstep((y - low) / 3)
            c = cloud
            if open_ > 0:
                glow_ = np.array(rgb(mix('#FF9E84', '#FFF0C0', smoothstep(open_ * 1.6) * (1 - 0.5 * abs(x - 26) / 40))), float)
                o = smoothstep(open_ * 3) * smoothstep(up * 1.3 - 0.1)
                c = c + (glow_ - c) * o
            f[(x, y)] = c
    return f


def still(art):
    px = {}
    px.update(dome(art))
    px.update(left_wall(art))
    px.update(right_wall(art))
    px.update(ground())
    belt(px, art)
    woods(px)
    return px


# ---- the story's clock: 48 frames on the shared beat of three (two may change, the third holds)

def pose(k):
    return k // 3 * 2 + min(k % 3, 1)


def beat_time(k):
    """The story's time, in frames, at frame k: it moves on the beat only."""
    return pose(k) * 1.5


# ---- the low bank of cloud that drifts in from the left, and tears

def bank_alpha(x, y, t, art):
    """How thick the low bank is at (x, y) at time t, 0..1: it comes in from the left (t 4-20), sits, and tears from
    its top down (t 31-42). Each pixel thickens once and thins once."""
    mid, half = (31.0, 7.5) if art else (35.0, 5.5)
    top = mid - half + 2.2 * (vnoise(x * 0.8, 1, 5.0, 111) - 0.5) + 1.6 * math.sin(x * 0.33)
    low = mid + half + 1.5 * (vnoise(x * 0.7, 2, 5.0, 112) - 0.5)
    if not top - 1.5 < y + 0.5 < low + 2.5:
        return 0.0
    body = smoothstep((y + 0.5 - top) / 2.5) * (1 - smoothstep((y + 0.5 - low) / 3.0))
    body *= 0.62 + 0.38 * vnoise(x * 0.7 + y * 0.4, y * 1.3, 4.0, 113)
    come = smoothstep((t - 4 - 15 * (x + 4) / 70) / 5)
    go = smoothstep((t - 31 - 6 * vnoise(x, y, 4.0, 114) - 2 * (y - top) / max(1.0, low - top)) / 4)
    return 0.86 * body * come * (1 - go)


# ---- the waterfall: a thin thread from a high lip that the wind turns to mist

FALL = {True: dict(x=19.0, lip=14, free=25, low=39), False: dict(x=5.0, lip=13, free=23, low=38)}


def sway(t):
    return math.sin(2 * math.pi * (t / 48 + 0.05))


def fall(f, t, art, l):
    F = FALL[art]
    lit = colour('snow', 9.6, l)
    for y in range(F['lip'], F['free'] + 1):                      # the thread, with soft streaks going down
        u = (y - F['lip']) / (F['free'] - F['lip'])
        x = F['x'] + 0.4 * u * u + 0.6 * u ** 3 * sway(t)
        streak = 0.5 + 0.5 * math.cos(2 * math.pi * (y - 2.0 * t) / 9)
        a = (0.95 - 0.3 * u) * (0.85 + 0.15 * streak)
        for xx, w in ((math.floor(x), 1 - (x - math.floor(x))), (math.floor(x) + 1, x - math.floor(x))):
            if (xx, y) in f:
                f[(xx, y)] = f[(xx, y)] + (lit - f[(xx, y)]) * a * w
    for y in range(F['free'] - 3, F['low'] + 1):                  # the mist, in one broad slow curve
        u = (y - F['free'] + 3) / (F['low'] - F['free'] + 3)
        cx = F['x'] + 0.4 + 6.5 * u ** 1.3 + 3.0 * math.sin(math.pi * u) * sway(t)
        w = 0.7 + 3.4 * u
        for x in range(math.floor(cx - 2 * w - 1), math.ceil(cx + 2 * w + 2)):
            if (x, y) not in f or (not art and x >= 10 and y <= 27):
                continue
            d = (x + 0.5 - cx) / w
            a = math.exp(-d * d) * (0.8 - 0.72 * u ** 1.4) * smoothstep((y - F['free'] + 4) / 3)
            a *= 0.45 + 0.8 * vnoise(x - cx * 0.6, y * 0.7, 2.2, 121)
            if a > 0.03:
                glow = colour('snow', 9.0 - 1.2 * u, l * 0.9 + 0.1) + np.array([10.0, 0.0, -14.0]) * l
                f[(x, y)] = f[(x, y)] + (glow - f[(x, y)]) * min(0.9, a)


# ---- the light shaft (art only): from the tear to the great wall

def shaft(f, t, px):
    s = light(t, 0.7)
    if s <= 0.02:
        return
    ax, ay, bx, by = 25.0, 9.0, 47.0, 34.0
    dx, dy = bx - ax, by - ay
    ln = math.hypot(dx, dy)
    for (x, y), c in list(f.items()):
        if (x, y) in px and px[(x, y)][0] in ('rock', 'snow', 'pine'):
            continue
        along = ((x + 0.5 - ax) * dx + (y + 0.5 - ay) * dy) / ln
        across = abs((x + 0.5 - ax) * dy - (y + 0.5 - ay) * dx) / ln
        if 0 < along < ln + 4:
            a = 0.22 * s * smoothstep((3.4 + along * 0.1 - across) / 1.0) * smoothstep(along / 6)
            if a > 0.01:
                f[(x, y)] = c + (np.array(rgb('#FFD8A4'), float) - c) * a


# ---- flakes: few, soft, slow, in two sizes, blended up and down only

FLAKES = [(6, 4, 18, 0), (14, 30, 20, 1), (24, 26, 21, 0), (33, 31, 19, 1), (40, 27, 23, 0), (47, 29, 22, 1),
          (57, 6, 20, 0), (61, 20, 24, 1), (3, 26, 25, 0), (29, 40, 24, 0), (51, 36, 26, 1), (19, 42, 27, 0)]
FLAKE_SHAPES = [((0, 0, 1.0), (1, 0, 0.55), (0, 1, 0.5)), ((0, 0, 1.0), (0, 1, 0.75))]


def flakes(f, t, art):
    for x, y0, born, size in FLAKES:
        age = t - born
        if not 0 <= age <= 16:
            continue
        y = y0 + 0.75 * age
        a = 0.9 * smoothstep(age / 3) * (1 - smoothstep((age - 12) / 4))
        for dx, dy, w in FLAKE_SHAPES[size]:
            for yy, share in ((math.floor(y + dy), 1 - (y - math.floor(y))), (math.floor(y + dy) + 1, y - math.floor(y))):
                q = (x + dx, yy)
                if q in f and (art or not near_calm(*q)):
                    f[q] = f[q] + (np.array(rgb('#ECE8F8'), float) - f[q]) * a * w * share


# ---- the river's soft mirror

def mirror(f, t, l):
    src = dict(f)
    out = {}
    for (x, y) in WATER:
        j = y - FOOT
        sy = min(35, max(0, round(35 - j * 1.0)))
        dx = 0.6 * math.sin(2 * math.pi * (t / 48 + j / 6))
        acc = np.zeros(3)
        for i, w in ((-1, 1), (0, 2), (1, 1)):
            xx = min(N - 1, max(0, round(x + dx + i)))
            acc += w * src.get((xx, sy), colour('water', 3, l))
        c = acc / 4
        base = colour('water', 1.4 + 0.6 * (j % 3 == 0) * 0, l)
        warm = max(0.0, (c[0] - c[2]) / 120)                          # the lit wall shows most in the water
        out[(x, y)] = base + (c - base) * (0.3 + 0.3 * min(1.0, warm)) * max(0.45, 1 - j / 30)
    f.update(out)


# ---- the guests

DEER = {'b': '#8A7064', 'd': '#5C4A48', 'w': '#F4ECE4', 'k': '#24202C', 'e': '#6E5650'}
DEER_POSES = {
    'a': ["..ee...",
          "kbb....",
          ".dbbbbw",
          "..bbbbw",
          "..d...d",
          ".d...d."],
    'b': ["..ee...",
          "kbb....",
          ".dbbbbw",
          "..bbbbw",
          "...d.d.",
          "...d.d."],
    'look': ["....ee...",
             "......bbk",
             "..bbbbd..",
             "..bbbbw..",
             "..d..d...",
             "..d..d..."],
    'up': ["..ee...",
           ".kbb...",
           "..d....",
           "..bbbbw",
           "..bbbbw",
           "..d..d."],
}
# where each deer starts the loop (its nose's column), and how far along it has walked at time t (0 .. 1)
DEER_START = [10, 22, 34, 46, 58]
DEER_ROW = 47      # the row of their hooves


def deer_progress(i, t):
    if i == 3:                                                    # the last of the line, which stops and looks
        if t < 33:
            return 0.62 * t / 33
        if t < 42:
            return 0.62
        return 0.62 + 0.38 * (t - 42) / 6
    return t / 48


def deer_pose(i, t, x):
    if i == 3 and 33 <= t < 42:
        return 'look' if t < 38 else 'up'
    return 'ab'[int(x) % 2]


def deer(f, t, l):
    for i, s in enumerate(DEER_START):
        x = round(s - 12 * deer_progress(i, t))
        rows = DEER_POSES[deer_pose(i, t, x)]
        top = DEER_ROW - len(rows) + 1
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                q = (x + k, top + j)
                if ch in DEER and q in f:
                    c = np.array(rgb(DEER[ch]), float)
                    f[q] = c + (colour('snow', 3.0, 0.0) - c) * 0.18 * (1 - l)


PERSON = {'h': '#2A1E2A', 'b': '#1E6A78', 's': '#E8A88C', 'R': '#D8323A', 'r': '#8E1E34', 'p': '#262A4A', 'w': '#3A2C30',
          'K': '#14141C', 'g': '#8C8CA0'}
PERSON_POSES = {
    'cam': ["..bb...",
            ".bbbb..",
            ".hhsKK.",
            ".RRrKg.",
            "RRRRr..",
            ".RRRr..",
            ".pp.p..",
            ".p..p..",
            "www.www"],
    'low': ["..bb...",
            ".bbbb..",
            ".hhhs..",
            ".RRRr..",
            "RRRRrK.",
            ".RRrr..",
            ".pp.p..",
            ".p..p..",
            "www.www"],
    'shrug': ["...bb..",
              "..bbbb.",
              "RRhhhsR",
              ".RRRRr.",
              ".RRRrK.",
              ".RRRr..",
              ".pp.p..",
              ".p..p..",
              "www.www"],
    'pat': ["..bb....s",
            ".bbbb..R.",
            ".hhhs.R..",
            ".RRRRR...",
            "RRRRr....",
            ".RRRrK...",
            ".pp.p....",
            ".p..p....",
            "www.www.."],
    'go': ["...bb..",
           "..bbbb.",
           "..shhh.",
           "..rRRR.",
           "..rRRRR",
           ".KrRRR.",
           "..p.pp.",
           "..p..p.",
           "www.www"],
    'go2': ["...bb..",
            "..bbbb.",
            "..shhh.",
            "..rRRR.",
            "..rRRRR",
            ".KrRRR.",
            "...pp..",
            "..p..p.",
            ".wwwww."],
    'arms': ["s....s.",
             "R.bb.R.",
             ".Rbbbr.",
             ".Rhhsr.",
             ".RRRRr.",
             ".RRRr..",
             ".RRrK..",
             ".p..p..",
             "www.www"],
}
PERSON_X, PERSON_FOOT = 12, 61


def person_pose(t):
    """(pose, columns moved) at time t."""
    for until, what, dx in ((21, 'cam', 0), (24, 'low', 0), (27, 'shrug', 0), (30, 'pat', 0), (33, 'go', 0), (36, 'go2', -1),
                            (40, 'go', -2), (43, 'arms', -1), (46, 'low', 0)):
        if t < until:
            return what, dx
    return 'cam', 0


SNOWMAN = ["..WWW..",
           ".WkWkS.",
           ".WWWWSo",
           "..vvvv.",
           ".WWWWS.",
           "WWWWWSS",
           "WWWWSSS",
           ".WWWSS."]


def guests(f, t, l):
    sx, sy = PERSON_X + 6, PERSON_FOOT - len(SNOWMAN) + 1
    for j, row in enumerate(SNOWMAN):
        for i, ch in enumerate(row):
            q = (sx + i, sy + j)
            if q not in f:
                continue
            if ch == 'W':
                f[q] = colour('snow', 9.8 - 0.5 * j / 7, l)
            elif ch == 'S':
                f[q] = colour('snow', 6.0, l * 0.6)
            elif ch == 'k':
                f[q] = np.array(rgb('#1A1624'), float)
            elif ch == 'o':
                f[q] = np.array(rgb('#F07A2A'), float)
            elif ch == 'v':
                f[q] = np.array(rgb('#2E7A8A'), float)
    for i in range(1, 11):                                        # its shadow, long and blue, to the right
        for q in ((sx + 3 + i, PERSON_FOOT), (sx + 2 + i, PERSON_FOOT + 1)):
            if q in f and i < 10 - (q[1] - PERSON_FOOT) * 3:
                f[q] = f[q] + (colour('snow', 4.6, 0.3) - f[q]) * 0.75 * (1 - i / 12)
    what, dx = person_pose(t)
    rows = PERSON_POSES[what]
    x0, y0 = PERSON_X + dx, PERSON_FOOT - len(rows) + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = (x0 + i, y0 + j)
            if ch in PERSON and q in f:
                f[q] = np.array(rgb(PERSON[ch]), float)
    for i in range(-1, 15):                                       # their shadows on the snow, to the right
        q = (PERSON_X + i, PERSON_FOOT + 1)
        if q in f and i > 0:
            f[q] = f[q] + (colour('snow', 4.4, 0.4) - f[q]) * 0.6 * l * (1 - i / 15)


# ---- a frame

def scene(t, art, px):
    f = sky(t, art)
    l0 = light(t, 0.0)
    for q, (m, s, sun, h) in px.items():
        if 0 <= q[0] < N and 0 <= q[1] < N:
            f[q] = colour(m, s, sun * light(t, h) + (1 - sun) * 0.0)
    if art:
        shaft(f, t, px)
    mirror(f, t, l0)
    fall(f, t, art, light(t, 0.6))
    deer(f, t, l0)
    for q, (m, s, sun, h) in px.items():                          # the near pines stand before the deer
        if h in (0.08, 0.1) and 0 <= q[0] < N and q[1] >= 34:
            f[q] = colour(m, s, sun * light(t, h))
    for (x, y) in list(f):
        a = bank_alpha(x, y, t, art)
        if a > 0.01 and (art or not near_calm(x, y)):
            fog = colour('storm', 6.4 - 0.08 * (y - 24), light(t, 0.3) * 0.6)
            f[(x, y)] = f[(x, y)] + (fog - f[(x, y)]) * a
    guests(f, t, l0)
    flakes(f, t, art)
    return {q: hexc(np.clip(np.round(c), 0, 255)) for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}


def frame(k, art, px):
    return scene(beat_time(k), art, px)


def compose(art):
    px = still(art)
    poses = {}
    out = []
    for k in range(FRAMES):
        p = pose(k)
        if p not in poses:
            poses[p] = scene(p * 1.5, art, px)
        out.append(poses[p])
    return out


def paint(v):
    pk.press(v, compose(v.art), 'valley')


SKY_STOPS = [(0, '#3E4272'), (27, '#4A4C7E')]
KEYS = [0, 9, 18, 24, 30, 34, 39, 44]

if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'storm cloud': SKY_STOPS})
    pk.review(SLUG, KEYS[::2])
    pk.finish(problems, code)
