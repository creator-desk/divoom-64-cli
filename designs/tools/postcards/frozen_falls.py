"""frozen-falls: Frozen Falls, a spare design of Winter Postcards (undated).

The picture. A tall waterfall has frozen on a dark rock step: fat, fluted columns pour over the lip, break into uneven
groups of long icicles over deep blue hollows, and stand on their own frozen feet. Late sun lies across the upper ice
and turns it to honey and rose; the rest is turquoise and glowing blue. One tiny climber in an orange jacket and a
yellow helmet is on the great middle pillar, roped from above. Below lie a round, snowed-over plunge pool with one dark
eye of open water, two firs heavy with snow, and the friend who holds the rope, beside a red sledge with a flask on it.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on one shared beat: of every three frames two may change and
the third holds (`pose`). The climber sets one tool, then the other, and steps up, twice, and crumbs of ice fall. Then
the climber leans back on the rope and looks round. A dipper bobs by the open water, slips in, comes up with a cap of
ice on its head and bobs at the friend, who raises the flask to it. The rope is paid out, the climber glides down to
where the loop began, and the dipper shakes its cap off. Behind the ice a soft glow of running water wanders down.

The ice is a list of tongues (`PILLARS`), each a tube with a lit right side, a shaded left side and a pointed or a
standing end, painted from the back to the front. They leave two maps: how light the ice is and which way it faces.
The sun and the glow only work on those maps, so the shapes stay still while the light moves.

The face. The lip lies at row 29, under the clock, and the ice climbs in the columns at both sides of the sky.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, rgb, hexc, shade, smoothstep, vnoise, near_calm  # noqa: E402

SLUG = 'frozen-falls'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Frozen Falls", "category": "nature",
        "description": "A climber in an orange jacket steps up a giant frozen waterfall while a friend holds the rope "
                       "and a little bird takes an icy dip. #winter #waterfall #pixelart"}

pk.register_ramps({name: pk.make_ramp(keys) for name, keys in {
    'wp_falls_ice': ['#0C2A74', '#0F55AC', '#1A90D2', '#4CCAE0', '#A6ECEA', '#F2FFFA'],
    'wp_falls_rose': ['#2A4CB0', '#5C74D0', '#A494DC', '#F0AEC4', '#FFD2C4', '#FFF8E8'],
    'wp_falls_honey': ['#4C5CBC', '#9078CC', '#F09CAC', '#FFBE7C', '#FFE498', '#FFFDE4'],
    'wp_falls_snow': ['#3C62A8', '#6C98D0', '#A4C8E8', '#D8ECF4', '#FFF6E4'],
    'wp_falls_rock': ['#141634', '#24284E', '#3C4270', '#686A94', '#B09CA8'],
    'wp_falls_fir': ['#0C2A3C', '#12483E', '#24694C', '#4C9058']}.items()})

SKY = [(0, '#8CD2E8'), (8, '#A2DCEA'), (16, '#BEE6E8'), (24, '#DEECDE'), (30, '#F8E8CC'), (63, '#F8E8CC')]

# Each version's lines, as (column, row) corners: the lip the ice pours over, the foot of the ice, the lower and the
# left edge of the sunlight; the climber's first place (the top left of the sprite) and the rope's place on the lip;
# the ice's first and last column.
ART = dict(lip=[(0, 1), (5, 3), (10, 7), (20, 6), (32, 4), (42, 7), (50, 6), (55, 3), (63, 1)],
           foot=[(0, 50), (12, 50), (30, 51), (50, 49), (63, 47)],
           sun=[(0, 30), (20, 33), (36, 37), (63, 27)], shade=[(0, 15), (12, 17), (40, 25)],
           climber=(27, 18), rope=33, wall=(3, 54))
FACE = dict(lip=[(0, 4), (5, 6), (8, 9), (9, 12), (10, 27), (13, 29), (22, 30), (32, 29), (42, 31), (51, 30), (54, 28), (55, 13),
                 (59, 9), (63, 7)],
            foot=[(0, 53), (12, 53), (30, 53), (50, 52), (63, 50)],
            sun=[(0, 44), (20, 46), (36, 49), (63, 41)], shade=[(0, 15), (34, 20), (50, 25)],
            climber=(27, 38), rope=33, wall=(0, 54))

# the tongues of ice, back to front: middle column, top row, half width, last row, drift in px to its end, tone, end
# ('tip' hangs free, 'foot' stands on the ground). They hang in uneven groups, with the deep ice open between them.
PILLARS = {
    True: [(6, 33, 3.4, 51, 0, 4.6, 'foot'), (20, 37, 3.0, 51, 0, 4.4, 'foot'), (45, 31, 3.4, 50, 0, 4.6, 'foot'),
           (52, 37, 3.2, 50, 0, 4.4, 'foot'), (12.5, 41, 4.4, 51, 0, 5.4, 'foot'),
           (6, 5, 2.2, 23, 0, 5.0, 'tip'), (14, 8, 2.0, 22, 0, 4.8, 'tip'), (10, 7, 3.2, 39, 0, 5.6, 'tip'),
           (22.5, 7, 2.0, 35, 0, 5.2, 'tip'), (18.5, 7, 2.8, 28, 0, 5.6, 'tip'),
           (41.5, 7, 2.0, 22, 0, 5.0, 'tip'), (52.5, 5, 1.8, 20, 0, 5.0, 'tip'), (48.5, 7, 3.2, 33, 0, 5.8, 'tip'),
           (44.5, 7, 2.2, 27, 0, 5.4, 'tip'),
           (39.5, 43, 3.6, 51, 0, 5.6, 'foot'), (24.5, 45, 2.8, 52, 0, 5.6, 'foot'),
           (31.5, 4, 6.4, 52, -0.5, 6.2, 'foot'), (25.5, 6, 2.2, 43, 0, 5.4, 'tip'), (37.5, 6, 2.0, 30, 0, 5.8, 'tip'),
           (28.6, 34, 1.9, 43, 0, 6.8, 'tip'), (32.4, 36, 1.5, 41, 0, 6.4, 'tip'), (36, 41, 2.6, 52, 0, 6.2, 'foot'),
           (28.5, 48, 2.4, 52, 0, 5.8, 'foot')],
    False: [(6, 45, 3.4, 54, 0, 4.6, 'foot'), (20, 47, 3.0, 54, 0, 4.6, 'foot'), (45, 45, 3.4, 53, 0, 4.8, 'foot'),
            (53, 44, 3.2, 53, 0, 4.6, 'foot'), (12.5, 47, 4.2, 54, 0, 5.4, 'foot'),
            (7.4, 9, 2.6, 33, 0, 5.4, 'tip'), (2.5, 5, 3.4, 43, 0, 5.8, 'tip'), (11, 27, 2.0, 41, 0, 5.2, 'tip'),
            (22.5, 30, 1.8, 43, 0, 5.2, 'tip'), (18.5, 30, 2.6, 38, 0, 5.6, 'tip'), (14.5, 30, 1.6, 36, 0, 5.0, 'tip'),
            (41.5, 31, 2.0, 39, 0, 5.0, 'tip'), (52.5, 29, 2.0, 38, 0, 5.2, 'tip'), (48.5, 31, 2.8, 47, 0, 5.8, 'tip'),
            (44.5, 31, 1.8, 42, 0, 5.4, 'tip'),
            (39.5, 48, 3.4, 54, 0, 5.6, 'foot'), (24.5, 49, 2.6, 55, 0, 5.6, 'foot'),
            (31.5, 29, 6.4, 55, -0.5, 6.2, 'foot'), (25.5, 30, 2.0, 48, 0, 5.4, 'tip'), (37.5, 30, 1.8, 43, 0, 5.8, 'tip'),
            (36, 48, 2.4, 55, 0, 6.0, 'foot')]}


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def line_of(points):
    xs, ys = zip(*points)
    return lambda x: float(np.interp(x, xs, ys))


# ---- the still picture, as maps

def rock(f, L):
    """The dark step beside the ice: upright slabs of unlike widths, each with one lit edge, broken at slanting steps."""
    lip = line_of(L['lip'])
    edges = [-2, 3, 8, 13, 24, 40, 52, 57, 61, 70]
    for x in range(N):
        for y in range(int(round(lip(x))), N):
            j = max(i for i, e in enumerate(edges) if e <= x + 0.9 * (vnoise(1, y, 6, 12) - 0.5))
            at = x - edges[j]
            z = (y + 0.7 * at + 9 * noise(j, 1, 13)) / (8 + 5 * noise(j, 2, 13))
            s = 1.6 + 3.0 * noise(j, int(z), 14) + (2.4 if at >= edges[j + 1] - edges[j] - 1 else -0.9 if at < 1 else 0)
            s += 1.6 if z % 1 < 0.13 else -0.8 if z % 1 > 0.88 else 0
            f[(x, y)] = shade('wp_falls_rock', s)


def ice(L, art):
    """The frozen fall as maps: light (a step of the ramp, nan where there is no ice), facing (-1 left .. 1 right) and
    hollow (how much of the water's glow shows through)."""
    light, face, hollow = np.full((N, N), np.nan), np.zeros((N, N)), np.zeros((N, N))
    lip, foot = line_of(L['lip']), line_of(L['foot'])
    x0, x1 = L['wall']
    for x in range(x0, x1 + 1):                                    # the deep ice at the back
        for y in range(int(round(lip(x))), int(foot(x)) + 1):
            wob = 2.0 * (vnoise(1, y, 5, 21) - 0.5)
            if art and not x0 + 1 + wob < x < x1 - 1 + wob:
                continue
            light[y, x] = 0.6 + 2.6 * vnoise(x, y * 0.22, 2.4, 22)
            hollow[y, x] = 1.0
    for i, (cx, top, w, end, drift, tone, kind) in enumerate(PILLARS[art]):
        for y in range(top, end + 1):
            t, d = (y - top) / (end - top), y - top
            half = w * (0.90 + 0.22 * vnoise(i * 7, y, 4.5, 23))
            half *= math.sqrt(min(1.0, (d + 1.2) / (0.75 * w + 0.6)))             # a rounded shoulder
            if kind == 'tip':
                half *= max(0.0, 1 - t ** 1.7) ** 0.9
                half = max(half, 0.5)
            else:
                half *= 1 + 0.30 * smoothstep((t - 0.75) / 0.25)
            mid = cx + drift * t + 0.9 * (vnoise(i * 5, y, 6.0, 24) - 0.5)
            for x in range(max(0, math.ceil(mid - half - 0.5)), min(N - 1, math.floor(mid + half - 0.5)) + 1):
                u = (x + 0.5 - mid) / max(0.8, half)
                s = tone + (1.9 if u > 0.25 else 0.5 if u > -0.35 else -1.5)
                if half > 2 and u < -0.72:
                    s -= 1.2
                if half > 2 and u > 0.80:
                    s -= 1.6
                if w > 5:                                         # the great pillar has flutes of its own
                    flute = (x + 0.5 - mid + 8.3 + 2.4 * vnoise(x * 0.12, y, 9, 25)) % 4.3
                    s = tone - 1.6 * smoothstep((t - 0.66) / 0.1) + 1.3 * u + (1.5 if 2.2 < flute < 3.4 else -1.6 if flute < 0.9 else 0.2)
                s += 1.8 if d == 0 else 0.9 if d == 1 else 0
                s += (0.9 if kind == 'tip' else -0.3) * t - 0.5
                s += 1.3 * (vnoise(x, y, 3.2, 26 + i) - 0.5)
                light[y, x], face[y, x], hollow[y, x] = s, u, 0.12
    return light, face, hollow


def snow(s):
    return shade('wp_falls_snow', s)


def cap(f, L):
    """Thick snow along the lip, lit on its right."""
    lip = line_of(L['lip'])
    for x in range(N):
        top = int(round(lip(x) + 0.8 * (vnoise(x, 3, 3.5, 31) - 0.5)))
        if abs(lip(x + 0.5) - lip(x - 0.5)) > 2:
            continue
        deep = 2 + int(round(1.7 * vnoise(x, 4, 3.0, 32)))
        if abs(lip(x + 1) - lip(x - 1)) > 4:
            deep += 1
        for j in range(deep):
            f[(x, min(63, top - 1 + j))] = snow(9.6 if j == 0 else 7.6 if j < deep - 1 else 4.6)


# small firs whose boughs carry thick pads of snow: s and S lit and shaded snow, G and g lit and shaded needles
FIRS = [["....s....",
         "....ss...",
         "...Sss...",
         "...gGGG..",
         "..Sssss..",
         ".SSsssss.",
         "..gggGG..",
         "..Sssss..",
         ".SSssssss",
         "SSSgggGGg",
         ".ggSsss..",
         "SSSSsssss",
         "SSggggGss",
         ".ggggGGG.",
         "....t...."],
        ["...s...",
         "...ss..",
         "..gGG..",
         "..Sss..",
         ".SSsss.",
         ".gggGG.",
         "..Ssss.",
         "SSSssss",
         "SgggGGs",
         ".gggGG.",
         "...t..."]]
FIR_C = {'s': '#FFF6E4', 'S': '#A4C8E8', 'G': '#2E7A50', 'g': '#12423E', 't': '#2C2438'}


def boulder(f, cx, foot, w, h):
    for x in range(math.ceil(cx - w), math.floor(cx + w) + 1):
        top = foot + 0.5 - h * math.sqrt(max(0.0, 1 - ((x - cx) / (w + 0.4)) ** 2))
        for y in range(int(round(top)), foot + 1):
            if 0 <= x < N and 0 <= y < N:
                d = y - top - 0.25 * max(0, cx - x)
                f[(x, y)] = snow(9.6 if x > cx - 1 else 7.0) if d < 1.6 else snow(4.6) if d < 2.5 else shade('wp_falls_rock', 6.5 if x > cx else 4.5)


POOL = (27, 57.0, 22.0, 5.0)                                         # the frozen pool: middle and half sizes
EYE = (25, 58.2, 7.6, 2.3)                                           # the open water in it


def ground(f, L):
    foot = line_of(L['foot'])
    for x in range(N):
        for y in range(int(round(foot(x) + 0.8 * vnoise(x, 1, 4, 41))), N):
            roll = math.sin(0.13 * x - 0.42 * y + 2.5 * vnoise(x, y, 11, 42))
            s = 7.0 + 1.7 * roll + 0.9 * smoothstep((x - 30) / 26) - 1.3 * smoothstep((54 - y) / 4)
            f[(x, y)] = snow(min(9.6, s))
    cx, cy, rx, ry = POOL
    for y in range(N):
        for x in range(N):
            d = math.hypot((x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry)
            if d < 1 and y > foot(x):
                s = 5.2 + 1.2 * (vnoise(x * 0.5, y * 1.6, 3.0, 43) - 0.5) + 0.8 * (x - cx) / rx
                if d > 0.82 and y < cy:
                    s -= 1.7
                f[(x, y)] = snow(s)
            elif d < 1.16 and y > cy:
                f[(x, y)] = snow(9.6)
    cx, cy, rx, ry = EYE
    for y in range(N):
        for x in range(N):
            edge = 1 + 0.16 * (vnoise(x, y, 2.6, 44) - 0.5)
            d = math.hypot((x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry) / edge
            if d < 1:
                f[(x, y)] = mix('#0A2A50', '#12608C', smoothstep((y - cy + 2) / 4) * 0.7)
            elif d < 1.28:
                f[(x, y)] = '#A8E8EC' if y > cy else '#4A9CC8'


SLEDGE = [".......FF.",
          ".......ff.",
          ".......ff.",
          "RRRRRRRRRr",
          ".k..k..k.r",
          "kkkkkkkkk."]
SLEDGE_C = {'R': '#F02C3C', 'r': '#B81834', 'k': '#6A1C34', 'f': '#0E6A48', 'F': '#FFF6E4'}


def still(art):
    L = ART if art else FACE
    f = {(x, y): pk.stops_colour(SKY, y) for y in range(N) for x in range(N)}
    rock(f, L)
    light, face, hollow = ice(L, art)
    over = {}
    cap(over, L)
    ground(over, L)
    pk.sprite(over, 0, 41, FIRS[0], FIR_C)
    pk.sprite(over, 57, 43, FIRS[1], FIR_C)
    boulder(over, 12, 55, 3.6, 4.0)
    boulder(over, 6, 64, 7.4, 5.4)
    return L, f, (light, face, hollow), over


# ---- the light on the ice

def sunlight(x, y, p, L):
    """How much of the late sun lies at a place in pose p, 0..1: the patch climbs three rows and eases back."""
    up = 3.0 * (0.5 - 0.5 * math.cos(2 * math.pi * p / POSES))
    edge = line_of(L['sun'])(x) + 3.0 * (vnoise(x, 2, 3.0, 51) - 0.5) - up
    side = float(np.interp(y, *zip(*L['shade'])))
    side += 2.0 * (vnoise(1, y, 4.0, 52) - 0.5) - 0.5 * up
    return smoothstep((edge - y) / 3.6 + 0.5) * smoothstep((x - side) / 3.6 + 0.5)


def running(x, y, p, L):
    """The glow of water running behind the ice: one soft patch that winds down, once a loop."""
    top, foot = line_of(L['lip'])(32), 52
    t = (p / POSES + 0.12) % 1.0
    cy = top + (foot - top) * t
    cx = 32 + 15 * math.sin(2.4 * math.pi * t + 0.6)
    d = math.hypot((x - cx) / 9.0, (y - cy) / 7.0)
    return smoothstep(1 - d) * smoothstep(t * 6) * smoothstep((1 - t) * 6)


def ice_colour(s, u, deep, sun, glow):
    s += (1.2 + 2.6 * deep) * glow
    c = shade('wp_falls_ice', s)
    if sun <= 0.01:
        return c
    m = sun * (0.78 + 0.34 * u) * (1 - 0.85 * smoothstep((deep - 0.2) / 0.5))
    s += 0.9 * sun * (1 - deep)
    warm = [c, shade('wp_falls_rose', s), shade('wp_falls_honey', s)]
    m = max(0.0, min(1.0, m)) * 2
    return mix(warm[int(min(1, m))], warm[int(min(1, m)) + 1], m - int(min(1, m)))


# ---- the climber, seen from behind

CLIMBER = {
    # both tools set: the left one high, the right one lower
    'rest': ["t.......",
             "gt......",
             "o.....tt",
             "oo.yyy.g",
             ".ooyyYoo",
             "..ooooo.",
             "..ooOO..",
             "..hhhh..",
             ".nn..nn.",
             "n.....n.",
             "bn...nb."],
    'right up': ["t.....tt",
                 "gt....g.",
                 "o.....o.",
                 "oo.yyyo.",
                 ".ooyyYo.",
                 "..ooooo.",
                 "..ooOO..",
                 "..hhhh..",
                 ".nn..nn.",
                 "n.....n.",
                 "bn...nb."],
    'left up': ["tt....tt",
                ".g....g.",
                ".o....o.",
                ".o.yyyo.",
                ".ooyyYo.",
                "..ooooo.",
                "..ooOO..",
                "..hhhh..",
                ".nn..nn.",
                "n.....n.",
                "bn...nb."],
    'step': ["tt....tt",
             ".g....g.",
             ".oyyyoo.",
             ".ooyyYo.",
             "..ooooo.",
             "..ooOO..",
             "..hhhh..",
             ".nn.nnn.",
             ".nn..nb.",
             ".n......",
             ".b......"],
    # sitting back in the harness: feet against the ice, one hand on the rope, the face turned to the view
    'look': ["......g...",
             "..yyy.o...",
             ".yyyYoo...",
             "..hhsoo...",
             "..oooo....",
             ".ooooO....",
             "go.hhhnnn.",
             "t..hhnnnnn",
             "......n..n",
             "......b..b"],
    'look left': ["......g...",
                  "..yyy.o...",
                  ".yyyYoo...",
                  "..shhoo...",
                  "..oooo....",
                  ".ooooO....",
                  "go.hhhnnn.",
                  "t..hhnnnnn",
                  "......n..n",
                  "......b..b"],
    'glide': ["......g...",
              "..yyy.o...",
              ".yyyYoo...",
              "..hhhoo...",
              "..oooo....",
              ".ooooO....",
              "go.hhhnnn.",
              "t..hhnnnnn",
              "......n..n",
              "......b..b"]}
CLIMBER_C = {'t': '#18244C', 'g': '#2A1840', 'o': '#FF5A14', 'O': '#D03810', 'y': '#FFE61E', 'Y': '#E8A80C', 'h': '#3A1450',
             'n': '#22307A', 'b': '#120E2C', 's': '#D88458'}
ROPE, ROPE_SHADE = '#F01490', '#B00C78'
# from pose: (sprite, rows climbed)
CLIMB = [(0, 'rest', 0), (3, 'right up', 0), (5, 'left up', 0), (7, 'step', 2), (8, 'rest', 3), (10, 'right up', 3), (12, 'left up', 3),
         (14, 'step', 5), (15, 'rest', 6), (17, 'look', 6), (19, 'look left', 6), (21, 'look', 6), (23, 'glide', 6), (24, 'glide', 5), (25, 'glide', 4), (26, 'glide', 3),
         (27, 'glide', 2), (28, 'glide', 1), (29, 'glide', 0), (30, 'rest', 0)]
SETS = [(3, 6, 0), (5, 0, 0), (10, 6, 3), (12, 0, 3)]                  # when a tool bites: pose, column in the sprite, rows climbed


def climb(p):
    return [c for c in CLIMB if c[0] <= p][-1]


def rope(f, p, L, friend):
    """One strand from the climber up over the lip and the other down to the friend; one slow wave runs down both."""
    x0, y0 = L['climber']
    _, name, up = climb(p)
    lip = int(round(line_of(L['lip'])(L['rope']))) - 1
    top = (L['rope'], lip)

    def strand(x1, y1, amp, col):
        wave = -8 + (y1 - lip + 16) * ((p - 15) / 11.0)                # the wave's middle, rows below the lip
        for y in range(lip, y1 + 1):
            t = (y - lip) / max(1, y1 - lip)
            sag = 1.5 * math.sin(math.pi * t) if amp > 1 else 0
            x = top[0] + (x1 - top[0]) * t - sag + amp * math.exp(-((y - lip - wave) / 4.0) ** 2) * min(1, 5 * t, 5 - 5 * t)
            x = int(round(x))
            f[(x, y)] = mix(f[(x, y)], col, 0.78 if col == ROPE_SHADE else 1)
    strand(friend[0], friend[1], 1.6, ROPE_SHADE)
    strand(x0 + 4, y0 - up + 2, 1.0, ROPE)


def crumbs(f, p, L):
    """A few crumbs of ice fall from each tool and glitter once on the way."""
    x0, y0 = L['climber']
    for i, (when, col, up) in enumerate(SETS):
        for j in range(2):
            d = p - when - j
            if 0 <= d < 6:
                side = 1 if col else -1                           # outward, clear of the climber
                x = x0 + col + side * (1 + 2 * j + (d + i) // 3)
                y = y0 - up + 2 + 3 * d + j
                if (x, y) in f:
                    f[(x, y)] = mix(f[(x, y)], '#FFFFF4', [0.8, 0.95, 1.0, 0.95, 0.7, 0.4][d])


# ---- the friend and the dipper

FRIEND = {'hold': ["...ww...",
                   "...ccc..",
                   "..CCCC..",
                   "..sssh..",
                   "G..jjJ..",
                   ".jjjjJ..",
                   "..jjGJ..",
                   "..jjJJ..",
                   "..PPP...",
                   "..P.P...",
                   ".BB.B..."],
          'pay': ["...ww...",
                  "...ccc..",
                  "..CCCC..",
                  "..sssh..",
                  "...jjJ..",
                  ".jjjjJ..",
                  "G.jjjGJ.",
                  "..jjJJ..",
                  "..PPP...",
                  "..P.P...",
                  ".BB.B..."],
          'reach': ["....ww..",
                    "...ccc..",
                    "...CCCC.",
                    "...hsss.",
                    "...jjJ..",
                    "..jjjjJJ",
                    ".Gjjj..G",
                    "..jjJJ..",
                    "..PPP...",
                    "..P.P...",
                    ".BB.B..."],
          'toast': ["FF..ww..",
                    "ff..ccc.",
                    "ff.CCCC.",
                    "Gj.sssh.",
                    ".jjjjJ..",
                    "..jjjJ..",
                    "..jjGJ..",
                    "..jjJJ..",
                    "..PPP...",
                    "..P.P...",
                    ".BB.B..."]}
FRIEND_C = {'w': '#FFF6E4', 'c': '#FFC22E', 'C': '#E08A1C', 'h': '#5A2A24', 's': '#F2B48C', 'j': '#12B4A4', 'J': '#0A7C80',
            'G': '#3A1450', 'P': '#34305C', 'B': '#1C1838', 'f': SLEDGE_C['f'], 'F': SLEDGE_C['F']}
FRIEND_AT = (44, 50)
BELAY = [(0, 'hold'), (17, 'reach'), (18, 'toast'), (23, 'reach'), (24, 'pay'), (25, 'hold'), (26, 'pay'), (27, 'hold'), (28, 'pay'),
         (29, 'hold')]

DIPPER = ["T..bb..",
          ".Tbbbbk",
          ".bbbWW.",
          ".bbWWW.",
          "..bbb..",
          "...l.l."]
DIPPER_C = {'b': '#5C3424', 'T': '#3C2020', 'W': '#FFFFFF', 'k': '#241418', 'l': '#241418'}
ICE_CAP = ["..iii..",
           ".I...I."]
ICE_CAP_C = {'i': '#FFFFFF', 'I': '#A8ECF8'}
BIRD_AT = (33, 54)
# from pose: (what it does, columns moved, facing the friend, wearing the cap)
BIRD = [(0, 'stand', 0, True, False), (6, 'bob', 0, True, False), (7, 'stand', 0, True, False), (10, 'stand', -1, False, False),
        (11, 'swim', -10, False, False), (12, 'dive', 0, False, False), (14, 'swim', -9, True, True), (16, 'stand', 0, True, True),
        (18, 'bob', 0, True, True), (19, 'stand', 0, True, True), (20, 'bob', 0, True, True), (21, 'stand', 0, True, True),
        (26, 'bob', 0, True, False), (27, 'stand', 0, True, False)]


def at_pose(story, p):
    return [c for c in story if c[0] <= p][-1]


def ring(f, p):
    """The ring the dipper leaves in the open water: it widens and is gone."""
    cx, cy, rx, ry = EYE
    for start in (11, 14):
        d = p - start
        if 0 <= d < 3:
            r = 0.40 + 0.18 * d
            for x in range(N):
                for y in range(int(cy - ry), int(cy + ry) + 2):
                    q = math.hypot((x + 0.5 - cx - 1) / rx, (y + 0.5 - cy) / ry)
                    inside = math.hypot((x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry) < 0.9
                    if inside and abs(q - r) < 0.13:
                        f[(x, y)] = mix(f[(x, y)], '#8CE0EC', 0.75 - 0.2 * d)


def dipper(f, p):
    ring(f, p)
    _, what, dx, right, capped = at_pose(BIRD, p)
    if what == 'dive':
        return
    x, y = BIRD_AT[0] + dx, BIRD_AT[1]
    rows = DIPPER
    if what == 'bob':
        y, rows = y + 1, rows[:-1]
    elif what == 'swim':
        y, rows = y + 2, rows[:3]
        for i in range(-1, 8):                                      # the waterline round its breast
            f[(x + i, y + 3)] = mix(f[(x + i, y + 3)], '#8CE0EC', 0.65 if 0 <= i < 7 else 0.35)
    for art_, colours, y_ in [(rows, DIPPER_C, y)] + [(ICE_CAP, ICE_CAP_C, y - 1)] * capped:
        pk.sprite(f, x, y_, art_ if right else [r[::-1] for r in art_], colours)
    if p in (26, 27):                                              # the cap slides off into the water
        pk.sprite(f, BIRD_AT[0] - (3 if p == 26 else 5), BIRD_AT[1] + (1 if p == 26 else 3), ["ii"], ICE_CAP_C)


# glints: column, row, the pose in which each is brightest
GLINTS = {True: [(10, 13, 2), (48, 12, 7), (36, 45, 12), (13, 45, 19), (52, 41, 25), (24, 12, 29)],
          False: [(3, 14, 2), (49, 35, 7), (36, 51, 12), (13, 50, 19), (59, 9, 25), (25, 35, 29)]}


def glints(f, p, art):
    for x, y, at in GLINTS[art]:
        s = [1.0, 0.7, 0.3][min(2, abs(p - at))] if abs(p - at) < 3 else 0
        for j, a in ((-1, 0.5), (0, 1.0), (1, 0.5)):
            if s:
                f[(x, y + j)] = mix(f[(x, y + j)], '#FFFFFA', s * a)


def paint_frame(p, art, parts):
    L, f0, maps, over = parts
    f = dict(f0)
    light, face, hollow = maps
    for y in range(N):
        for x in range(N):
            if light[y, x] == light[y, x]:
                calm = not art and near_calm(x, y)
                g = 0 if calm else running(x, y, p, L)
                f[(x, y)] = ice_colour(light[y, x], face[y, x], hollow[y, x], sunlight(x, y, 0 if calm else p, L), g)
    glints(f, p, art)
    f.update(over)
    pose_ = at_pose(BELAY, p)[1]
    pk.sprite(f, 52, 56, SLEDGE if pose_ != 'toast' else [r.replace('f', '.').replace('F', '.') for r in SLEDGE], SLEDGE_C)
    dipper(f, p)
    x, y = FRIEND_AT
    rope(f, p, L, (x + 2, y + 6))
    pk.sprite(f, x, y, FRIEND[pose_], FRIEND_C)
    crumbs(f, p, L)
    _, name, up = climb(p)
    back = 2 if name in ('look', 'look left', 'glide') else 0       # sitting back, the hand stays on the rope
    pk.sprite(f, L['climber'][0] - back, L['climber'][1] - up, CLIMBER[name], CLIMBER_C)
    return {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}


def compose(art):
    parts = still(art)
    poses = [paint_frame(p, art, parts) for p in range(POSES)]
    return [poses[pose(k)] for k in range(FRAMES)]


def paint(v):
    pk.press(v, compose(v.art), 'story')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, skies={'late light': SKY},
                                 keep=[pk.stops_colour(SKY, y) for y in range(31)])
    pk.finish(problems, code)
