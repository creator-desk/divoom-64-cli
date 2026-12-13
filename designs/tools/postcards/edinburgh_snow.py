"""edinburgh-snow: Edinburgh, a spare design of Winter Postcards (undated).

The picture. Winter dusk: a sky from plum-violet through cold rose to a primrose band low down. Out of the town rises a
huge black-violet crag, steep on the left and stepping down on the right, with snow on its ledges, and along its top lies
a long stepped castle of grey stone: low walls, a long range with snow on its roof, a tall block with a small turret and a
rounded battery at the right end. A thin rim of rose runs round the edges that face the afterglow. Below crowd tall old
houses with stepped gables, a little crooked, blue with snow, with rows of chimney pots and their smoke. It is drawn from
the general shape of the place: no survey, no photograph, no flag.

In the nearest attic window someone in a checked shawl (green and plum, a pattern of our own) sits with a steaming cup. A
small black terrier sleeps on a flat snowy roof at the right.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on one shared beat: of every three frames two may change and
the third holds (`pose`). The dusk deepens by one step and the windows warm one after another (`WINDOWS`). One puff of
white smoke blooms from the battery, with no fire and no light. A cushion of snow slides off the nearest roof, all the
smoke bends for a moment, the person lifts one finger from the cup without looking up, and the dog springs straight up,
lands, looks at the castle for a long time, turns round once and lies down. The puff thins, the dusk eases back and the
windows dim one after another.

The dusk moves the sky along its own rows (`sky`), so that it never leaves its palette. The smoke (`plume`) is a ribbon
that widens as it climbs, with slow lumps running up it, in a few flat strengths.

The face. The same town lower down, with fewer chimneys, and a castle drawn for its size (`far_castle`): a long block, a
square tower that stands free against the sky and the battery, over five or six broad faces of rock. All of it lies from
row 28 down, under the clock, and the smoke rises only at the sides. Nothing changes in the clock's space.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise, near_calm  # noqa: E402

SLUG = 'edinburgh-snow'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Edinburgh", "category": "creative",
        "description": "A castle on its great rock above snowy roofs and smoking chimneys at winter dusk, where a small "
                       "black dog does not care for the gun. #edinburgh #winter #pixelart"}
TEXT = ('#FFF3DC', '#FFCDB4')

pk.register_ramps({name: pk.make_ramp(keys) for name, keys in {
    'wp_edin_snow': ['#2C3268', '#4C5A96', '#7C92C8', '#B4C6EA', '#F0EAF2'],
    'wp_edin_rock': ['#120C22', '#221836', '#38284E', '#573E68', '#80587E'],
    'wp_edin_castle': ['#1C1734', '#302A4C', '#4A4468', '#6C6688', '#968EAC'],
    'wp_edin_wall': ['#1E1630', '#382A44', '#584456', '#80645E', '#AC8A74'],
    'wp_edin_slate': ['#1A1836', '#2A2A4E', '#40426C', '#5C6088']}.items()})

RIM = '#DC8A9E'
DUSK = '#17123C'

ART_SKY = [(0, '#2A1B4E'), (7, '#482B6E'), (13, '#824986'), (19, '#C67294'), (25, '#EC9E98'), (31, '#F8C49A'), (37, '#FBDCA4'),
           (63, '#FBDCA4')]
FACE_SKY = [(0, '#2A1B4E'), (14, '#3A2462'), (25, '#5A387C'), (28, '#A05E8C'), (32, '#DA8A9A'), (36, '#F4B69A'), (42, '#FBDCA4'),
            (63, '#FBDCA4')]


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


# ---- the story's numbers, by pose

GUN = 11
SLIDE = 12
JUMP = 14


def dusk(p):
    """How far the dusk has deepened, 0..1 in five flat steps."""
    return round(4 * min(smoothstep((p - 1) / 9.0), 1 - smoothstep((p - 21) / 9.0))) / 4.0


def bend(p):
    """How hard the smoke bends after the gun, 0..1."""
    d = p - GUN
    return [0, 0.45, 0.95, 1.0, 0.8, 0.55, 0.3, 0.15, 0.05][d] if 0 <= d < 9 else 0.0


def snow(s):
    return shade('wp_edin_snow', s)


def rock(s):
    return shade('wp_edin_rock', s)


def stone(s):
    return shade('wp_edin_castle', s)


def wall(s):
    return shade('wp_edin_wall', s)


# ---- each version's numbers. outline: the crag's left and right edge by rows; course: how tall its blocks are.

ART = dict(
    sky=ART_SKY, down=4, ceiling=2,
    outline=[(20, 14, 56), (24, 12, 60), (29, 11, 61), (32, 8, 62), (36, 7, 63), (41, 6, 63), (63, 4, 63)],
    course=9.0,
    ledges=[(14, 27, 24, 29), (33, 26, 41, 27), (9, 34, 15, 36), (25, 35, 37, 33), (46, 31, 57, 34), (44, 38, 49, 39)],
    castle=dict(low=(13, 18, 18, 22), range=(17, 30, 11, 14, 21), hall=(31, 38, 12, 15, 21), block=(39, 46, 9, 22),
                turret=(40, 42, 5, 9), battery=(45, 56, 16, 25), gate=(57, 61, 22, 28)),
    gun=(57.5, 16.5))
FACE = dict(
    sky=FACE_SKY, down=10, ceiling=29,
    outline=[(37, 14, 56), (40, 13, 58), (45, 11, 60), (50, 8, 62), (63, 4, 63)],
    faces=[(14, 43, 5.6), (24, 43, 3.4), (32, 43, 4.8), (42, 43, 2.8), (49, 43, 4.2), (59, 43, 2.2)],
    ledges=[(15, 40, 25, 42), (30, 45, 38, 44), (46, 41, 57, 44)],
    gun=(57.5, 33.0))


def line_of(points):
    xs, ys = zip(*points)
    return lambda x: float(np.interp(x, xs, ys))


# ---- sky, crag and castle

def sky(L, art, d):
    """The sky deepened by d: each row takes the colour of a row above it. On the face only below the clock's space."""
    out = {}
    for y in range(N):
        up = 4 * d * (1.0 if art else smoothstep((y - 27) / 8.0))
        c = pk.stops_colour(L['sky'], max(0, int(round(y - up))))
        for x in range(N):
            out[(x, y)] = c
    return out


STARS = [(6, 4, 0.9, 0), (21, 2, 0.6, 3), (30, 6, 0.75, 1), (52, 3, 0.95, 2), (60, 9, 0.55, 4), (13, 10, 0.5, 5)]
FACE_STARS = [(5, 7, 0.8, 0), (59, 4, 0.8, 0), (3, 19, 0.4, 0), (61, 14, 0.45, 0)]


def stars(f, art, p):
    for x, y, a, late in STARS if art else FACE_STARS:
        up = 1.0 if not art else 0.45 + 0.55 * min(smoothstep((p - 1 - late) / 6.0), 1 - smoothstep((p - 20 - late) / 6.0))
        f[(x, y)] = mix(f[(x, y)], '#FFF0D8', a * round(4 * up) / 4.0)


def crag(f, L):
    """The great rock: blocks of stone taller than wide that lean with the crag, each one flat face with a lit left edge
    and a dark joint at its right, lighter where it turns to the afterglow at the left, and a few ledges of snow."""
    ys = [o[0] for o in L['outline']]
    left = lambda y: float(np.interp(y, ys, [o[1] for o in L['outline']]))
    right = lambda y: float(np.interp(y, ys, [o[2] for o in L['outline']]))
    seeds = [(x, y, i, None) for i, (x, y, _) in enumerate(L.get('faces', []))]
    for j in range(0 if seeds else 8):
        for i in range(-1, 11):
            seeds.append((9.0 * i + 4.5 * (j % 2) + 5.0 * (noise(i, j, 25) - 0.5), ys[0] + L['course'] * (j + 0.1) + 3.4 * (noise(i, j, 26) - 0.5), i, j))

    def face_of(x, y):
        u = x + 0.8 * (vnoise(x, y, 2.5, 27) - 0.5)
        return min(seeds, key=lambda s: 1.5 * abs(u - s[0] - 0.35 * (y - s[1]) * (0.5 if 'faces' in L else 1 if u > 30 else -0.5)) + 0.85 * abs(y - s[1]))

    cells, of = set(), {}
    for y in range(ys[0], N):
        a = int(round(left(y) + 2.0 * (noise(y // 2, 1, 4) - 0.5)))
        b = int(round(right(y) + 2.0 * (noise(y // 2, 2, 4) - 0.5)))
        for x in range(max(0, a), min(N - 1, b) + 1):
            cells.add((x, y))
            of[(x, y)] = face_of(x, y)
    for (x, y), s in of.items():
        i, j = s[2], s[3]
        tone = L['faces'][i][2] if j is None else [2.4, 5.2, 3.2, 4.2, 2.8, 5.8][int(6 * noise(i, j, 28)) % 6] - 1.6 * smoothstep((x - 12) / 46.0) + 0.6
        if of.get((x - 1, y), s) != s:
            tone += 1.5
        elif of.get((x + 1, y), s) != s:
            tone = min(tone, 1.6)
        c = rock(tone)
        f[(x, y)] = c
    for n, (x0, y0, x1, y1) in enumerate(L['ledges']):               # snow on the ledges, and the dark under it
        for x in range(x0, x1 + 1):
            t = (x - x0) / (x1 - x0)
            y = int(round(y0 + (y1 - y0) * t + 0.8 * (vnoise(x, n, 2.5, 30) - 0.5)))
            thick = 2 if 0.15 < t < 0.75 and vnoise(x, n, 2.0, 31) > 0.35 else 1
            for q in range(thick):
                if (x, y + q) in cells:
                    f[(x, y + q)] = snow((6.6 if q == 0 else 4.4) - 2.2 * smoothstep((x - 12) / 44.0))
            if (x, y + thick) in cells:
                f[(x, y + thick)] = rock(0.8)
    return cells


def block(f, x0, x1, y0, y1, tone=4.0):
    """A plain piece of masonry: lit on its left edge, shaded to the right."""
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            t = (x - x0) / max(1, x1 - x0)
            s = tone + 0.6 + (1.0 if x == x0 else 0) - 1.4 * t + 0.9 * (vnoise(x, y, 2.2, 51) - 0.5)
            f[(x, y)] = stone(s)


def roofed(f, x0, x1, ridge, eave, base, tone, hipped=1):
    """A long range: masonry under a pitched roof of snow."""
    block(f, x0, x1, eave, base, tone)
    h = eave - ridge
    for j in range(h):
        inset = hipped * (h - 1 - j)
        for x in range(x0 + inset, x1 - inset + 1):
            f[(x, ridge + j)] = snow((6.0 if j == 0 else 4.6) - 1.4 * (x - x0) / (x1 - x0))


def merlons(f, x0, x1, y, tone, lit=5.2):
    """A battlement: two up, one down, each with its cap of snow."""
    for x in range(x0, x1 + 1):
        if (x - x0) % 3 < 2:
            f[(x, y - 1)] = snow(lit)
        f[(x, y)] = stone(tone)


def far_castle(f):
    """The castle as the face shows it, drawn for its size: a long block with a level roof, a square tower that stands free
    against the sky, and the rounded battery, joined by a low wall."""
    before = dict(f)
    block(f, 14, 57, 36, 38, 3.2)                                    # the low wall
    block(f, 14, 31, 33, 38, 4.6)                                    # the long block
    for x in range(14, 32):
        f[(x, 32)] = snow(5.8 - 0.1 * (x - 14))
        f[(x, 33)] = snow(4.0 - 0.1 * (x - 14))
    for x in (18, 19, 26, 27):
        f[(x, 31)] = stone(3.4)
    for x in (17, 23, 26, 29):
        f[(x, 35)] = stone(0.6)
    block(f, 35, 41, 29, 38, 5.4)                                    # the tower and its four merlons
    for x in (35, 37, 39, 41):
        f[(x, 28)] = stone(5.0 - 0.3 * (x - 35))
    f[(38, 32)] = f[(38, 33)] = stone(1.0)                           # one slit
    for x in range(45, 57):                                          # the battery
        u = (x - 50.5) / 6.0
        for y in range(34, 40):
            if y < 39 or abs(u) < 0.6:
                f[(x, y)] = stone(6.0 - 3.6 * abs(u + 0.45) ** 1.1)
        if (x - 45) % 3 < 2:
            f[(x, 33)] = stone(4.2 - 1.2 * max(0, u))
    return {q for q in f if f[q] != before.get(q)}


def castle(f, L, art):
    if not art:
        return far_castle(f)
    C = L['castle']
    before = dict(f)
    x0, x1, y0, y1 = C['gate']                                       # the way down, in steps
    for i, x in enumerate(range(x0, x1 + 1)):
        top = y0 + i // 2
        for y in range(top, y1 + 1):
            f[(x, y)] = snow(4.4) if y == top else stone(2.6)
    x0, x1, r, e, b = C['range']
    roofed(f, x0, x1, r, e, b, 4.6)
    for i, x in enumerate(range(x0 + 2, x1 - 1, 3)):
        for y in range(e + 1, b - 1, 3):
            f[(x, y)] = stone(0.6)
    for x in ((x0 + 3, x0 + 4), (x1 - 4, x1 - 3)):                    # two broad chimneys
        for q in x:
            f[(q, r - 1)] = stone(3.4)
            f[(q, r - 2)] = snow(5.0)
    x0, x1, r, e, b = C['hall']
    roofed(f, x0, x1, r, e, b, 3.4, 0)
    for x in range(x0 + 1, x1, 2):
        for y in range(e + 1, e + 3):
            f[(x, y)] = stone(0.8)
    x0, x1, y0, y1 = C['block']
    block(f, x0, x1, y0, y1, 5.2)
    merlons(f, x0, x1, y0, 4.4)
    for dx, dy in [(2, 3), (2, 6), (5, 7), (3, 10)]:                        # never two abreast: they read as eyes
        f[(x0 + dx, y0 + dy)] = stone(0.4)
        f[(x0 + dx, y0 + dy + 1)] = stone(0.8)
    x0, x1, y0, y1 = C['turret']
    block(f, x0, x1, y0 + 1, y1, 5.4)
    for x in range(x0, x1 + 1):
        f[(x, y0)] = snow(6.0 if x < x1 else 4.2)
    x0, x1, y0, y1 = C['low']
    block(f, x0, x1, y0, y1, 3.6)
    merlons(f, x0, x1, y0, 3.8)
    x0, x1, y0, y1 = C['battery']                                    # the rounded battery, standing forward
    mid, half = (x0 + x1) / 2.0, (x1 - x0) / 2.0 + 0.5
    for x in range(x0, x1 + 1):
        u = (x - mid) / half
        sag = int(round(1.6 * math.sqrt(max(0, 1 - u * u))))
        for y in range(y0 + sag, y1 + sag - 1):
            s = 6.2 - 3.8 * abs(u + 0.45) ** 1.1 + 0.8 * (vnoise(x, y, 2.4, 53) - 0.5)
            if y - y0 - sag == 3:
                s -= 0.9
            f[(x, y)] = stone(s)
        f[(x, y0 + sag)] = snow(6.0 - 2.4 * max(0, u))
        if (x - x0) % 3 < 2:                                         # its merlons, dark against the sky
            f[(x, y0 + sag)] = stone(3.4 - 1.2 * max(0, u))
            f[(x, y0 + sag - 1)] = stone(3.8 - 1.2 * max(0, u))
    return {q for q in f if f[q] != before.get(q)}


def rim(f, cells, art):
    """The afterglow's thin edge: the left side of crag and castle, and a paler one on the right, where they meet the sky."""
    edge = []
    for (x, y) in cells:
        if not art and (x - 1, y) not in cells and (x + 1, y) not in cells:
            continue                                                 # the far tower's thin merlons stay dark
        if (x - 1, y) not in cells and x > 0:
            edge.append(((x, y), 0.66))
        elif (x + 1, y) not in cells and x < N - 1:
            edge.append(((x, y), 0.34))
        elif (x, y - 1) not in cells:
            edge.append(((x, y), 0.30))
    for q, a in edge:
        f[q] = mix(f[q], RIM, a)


CASTLE_LIGHTS = {True: [(22, 18), (25, 15), (44, 16)], False: [(20, 35), (51, 37)]}


# ---- the town. Rows are the art version's; the face puts everything L['down'] lower.

def gable(f, cx, peak, half, base, tone, lean=0.0, sw=2, sh=2, seed=0, lit=1, tint=None):
    """A tall house's end with a stepped gable, a cushion of snow on every step, leaning a little."""
    for y in range(peak, base + 1):
        j = (y - peak) // sh
        hw = min(half, 2.5 + j * sw)
        mid = cx + lean * (y - peak)
        a, b = int(math.ceil(mid - hw)), int(math.floor(mid + hw))
        prev = min(half, 2.5 + (j - 1) * sw) if j else -1
        for x in range(a, b + 1):
            s = tone - 1.3 * (x - a) / max(1, b - a) + 1.5 * (vnoise(x, y * 1.6, 2.2, 60 + seed) - 0.5)
            if x == a:
                s += 1.1
            if y > peak + 14:
                s -= 0.07 * (y - peak - 14)
            c = mix(wall(s), tint, 0.28) if tint else wall(s)
            step = abs(x - mid) > prev if j else True
            if step and (y - peak) % sh == 0 and hw > prev:
                c = snow((9.2 if x < mid else 7.0) if lit else (7.6 if x < mid else 5.6))
            f[(x, y)] = c


def plane(f, ridge, eave, base, tone=7.0, wall_tone=2.6, seed=0):
    """A roof's slope under snow, a four-sided shape from ridge = (x0, y0, x1, y1) to eave, with the wall below it."""
    rx0, ry0, rx1, ry1 = ridge
    ex0, ey0, ex1, ey1 = eave
    H = 40
    for i in range(4 * N):
        s = i / (4.0 * N - 1)
        ex, ey = ex0 + (ex1 - ex0) * s, ey0 + (ey1 - ey0) * s
        for y in range(int(round(ey)) + 1, base + 1):                 # wall first
            f[(int(round(ex)), y)] = wall(wall_tone - 0.9 * (y == int(round(ey)) + 1) - 0.8 * s)
    for i in range(4 * N):
        s = i / (4.0 * N - 1)
        for j in range(H + 1):
            t = j / H
            x = rx0 + (rx1 - rx0) * s + (ex0 + (ex1 - ex0) * s - rx0 - (rx1 - rx0) * s) * t
            y = ry0 + (ry1 - ry0) * s + (ey0 + (ey1 - ey0) * s - ry0 - (ry1 - ry0) * s) * t
            q = (int(round(x)), int(round(y)))
            v = tone + 1.7 * (1 - t) ** 3 - 1.2 * t + 1.5 * (vnoise(q[0], q[1] * 1.5, 5.0, 70 + seed) - 0.5)
            f[q] = snow(v)
            f.setdefault(('st', seed), {})[q] = (s, t)


def stack(f, x0, foot, w, h, pots, tone=4.4):
    """A chimney stack with snow on its cope and clay pots of uneven height. pots: (column from its left, height)."""
    for x in range(x0, x0 + w):
        for y in range(foot - h + 1, foot + 1):
            f[(x, y)] = wall(tone + (1.2 if x == x0 else 0) - 2.0 * (x - x0) / w - (0.9 if y == foot - h + 2 else 0))
        f[(x, foot - h + 1)] = snow(7.6 - 2.2 * (x - x0) / w)
    for dx, up in pots:
        for j in range(up):
            f[(x0 + dx, foot - h - j)] = mix('#6A3A4C', '#B46A5C', 0.8 if j == up - 1 else 0.3)


# windows: column, row, width, height, the pose it warms at, the pose it dims at (None: lit all through)
WINDOWS = [(3, 55, 2, 3, 4, 25), (12, 56, 2, 3, None, None), (23, 51, 2, 3, 5, 27), (27, 55, 2, 3, 2, 23), (25, 39, 3, 3, 3, 24),
           (34, 49, 2, 3, None, None), (38, 51, 2, 3, 6, 28), (33, 55, 2, 3, 8, 29),
           (45, 56, 2, 3, 7, 25), (51, 56, 2, 3, 9, 27),
           (59, 46, 2, 3, None, None), (62, 50, 2, 3, 2, 22), (58, 54, 2, 3, 9, 30)]


def warm_at(p, on, off):
    if on is None:
        return 1.0
    return round(4 * min(smoothstep((p - on) / 4.0), 1 - smoothstep((p - off + 3) / 4.0))) / 4.0


GLASS = ['#1C1A3C', '#4A2444', '#9A4A42', '#E08E42', '#FFC860']


def window(f, x, y, w, h, a, D):
    """A small window without bars: dark glass, then through rose to gold, with a lintel, a snowy sill and its light below."""
    level = int(round(4 * a))
    for i in range(w):
        for j in range(h):
            c = GLASS[level]
            f[(x + i, y + j + D)] = mix(c, '#FFF0B0', 0.35 * a) if j == h - 1 - (i % 2) and level == 4 else c
        f[(x + i, y + h + D)] = mix(snow(6.6), '#FFC070', 0.55 * a)
    for q in ((x - 1, y + h - 1 + D), (x + w, y + h - 1 + D), (x + w, y + h - 2 + D), (x - 1, y + h - 2 + D)):
        if q in f:
            f[q] = mix(f[q], '#E08040', 0.26 * a)


# the attic window, 9 x 10: h hair, H its light, f face, e a closed lids, g green wool, G its dark check, p plum,
# c cup, C its shade, s steam, d hand, t table, T the cloth's edge; a dot is the lamplit room
PERSON = [".........",
          "..hhhh...",
          ".hhhHhh..",
          "hhhhfff..",
          "hhhffef..",
          "..hffff..",
          ".gGgpg...",
          "gpgGgpccd",
          "GgpgGdcCd",
          "ttttttttt"]
SIT = {'h': '#3A1E34', 'H': '#6A3848', 'f': '#D88A62', 'e': '#5A2C38', 'g': '#4E7C5C', 'G': '#2C5048', 'p': '#7C3C66',
       'c': '#F4F0F4', 'C': '#A8A8CC', 'd': '#B8623E', 't': '#5C3038'}


def attic(f, p, D):
    x0, y0 = 5, 43 + D
    for i in range(-1, 10):                                          # its stone frame, the lintel and the sill's snow
        for j in range(-1, 11):
            q = (x0 + i, y0 + j)
            if i in (-1, 9) or j in (-1, 10):
                f[q] = snow(9.4 if i < 5 else 8.2) if j == 10 else wall(8.2 if i == -1 or j == -1 else 5.6)
    for j, row in enumerate(PERSON):
        for i, ch in enumerate(row):
            lamp = math.hypot(i - 7.5, j - 1.5) / 8.0
            c = mix('#FFE9A0', '#E8943C', min(1.0, lamp * 1.15))
            f[(x0 + i, y0 + j)] = SIT.get(ch, c)
    # steam: two soft pixels that take turns
    turn = p / POSES * 4
    for i, j, ph in ((7, 5, 0.0), (7, 4, 0.2), (8, 3, 0.45), (7, 2, 0.7)):
        q = (x0 + i, y0 + j)
        f[q] = mix(f[q], '#FFFDF4', round(4 * (0.45 + 0.45 * math.sin(2 * math.pi * (turn - ph)))) / 4.0 * (1 - 0.14 * (5 - j)))
    if JUMP <= p < JUMP + 5:                                          # the finger
        f[(x0 + 8, y0 + 6)] = SIT['d']
        f[(x0 + 8, y0 + 5)] = SIT['d'] if p > JUMP else f[(x0 + 8, y0 + 5)]


def dormer(f, p, x, y):
    """A little house of its own on the nearest roof, with a lit pane under a cap of snow."""
    for i in range(5):
        for j in range(5):
            f[(x + i, y + j)] = wall(5.8 - 0.8 * i)
    for i, up in ((0, 0), (1, 1), (2, 2), (3, 1), (4, 0)):
        f[(x + i, y - up)] = snow(9.8 - 0.8 * i)
        for j in range(up):
            f[(x + i, y - j)] = wall(5.0)
    f[(x - 1, y + 1)] = snow(9.4)
    f[(x + 5, y + 1)] = snow(6.0)


# ---- the dog: k coat, m and e its charcoal edge, o eye, r collar
DOG_C = {'k': '#130E1C', 'm': '#3C3556', 'e': '#514A6E', 'o': '#F2DCA0', 'r': '#D8485A'}
DOGS = {'sleep': [".....eeee..",
                  "..k.ekkkke.",
                  ".kkkekkkkke",
                  "kkmkkekkkke",
                  "kkkkkkeeekk",
                  ".eekeeeeek."],
                'stand': ["..k......",
                  ".kek....k",
                  "kkokeeeek",
                  "kkkrkkkkk",
                  "kk.kkkkk.",
                  "...kkkkk.",
                  "...k...k."],
        'look': ["k.k......",
                 "kkek....k",
                 "kokkeeeek",
                 ".kkrkkkkk",
                 "..kkkkkk.",
                 "...kkkkk.",
                 "...k...k."],
        'leap': ["...k.k.....",
                 "...kkk...k.",
                 "kkokk.eee.k",
                 "kkkkkkkkkkk",
                 "kk.rkkkkkk.",
                 "...kkkkkkk.",
                 "..kk....kk.",
                 ".kk......kk"],
                'lie': [".........",
                ".........",
                ".kk......",
                "kkokeee..",
                "kkkrkkkk.",
                "kk.kkkkkk",
                "..kkkkkkk"]}
# pose, what, mirrored, how far up
DOG = [(0, 'sleep', 0, 0), (JUMP, 'leap', 0, 2), (JUMP + 1, 'leap', 0, 4), (JUMP + 2, 'leap', 0, 2), (JUMP + 3, 'stand', 0, 0),
       (JUMP + 4, 'look', 1, 0), (JUMP + 9, 'stand', 0, 0), (JUMP + 10, 'stand', 1, 0), (JUMP + 11, 'stand', 0, 0),
       (JUMP + 12, 'lie', 0, 0), (JUMP + 14, 'sleep', 0, 0)]


def dog_at(p, D):
    """The dog's rows at pose p, and their top left corner."""
    _, what, turned, up = [s for s in DOG if s[0] <= p][-1]
    rows = [r[::-1] if turned else r for r in DOGS[what]]
    return rows, 45 - (len(rows[0]) > 9), 51 + D - up - len(rows)


def dog(f, p, D):
    rows, x0, y0 = dog_at(p, D)
    up = y0 + len(rows) < 51 + D
    for i in range(1, 8):                                            # its hollow in the snow, or its shadow under the leap
        f[(45 + i, 51 + D)] = snow(3.4 if up and 1 < i < 7 else 4.6)
    pk.sprite(f, x0, y0, rows, DOG_C)


# ---- snow that lets go

def slide(f, p, D):
    """A cushion of snow on the nearest roof: it slips down the slope, goes over the edge in soft lumps and is gone between
    the houses; new snow then covers the slates, each pixel at its own time."""
    where = f.get(('st', 1), {})
    d = p - SLIDE
    if d < 0:
        return
    grown = smoothstep((p - SLIDE - 6) / 12.0)
    moved = [0.22, 0.55, 0.9][d] if d < 3 else 9
    for q, (s, t) in where.items():
        if not (0.22 + 0.05 * noise(q[1], 1, 81) < s < 0.78 + 0.06 * noise(q[1], 2, 81) and t > 0.14):
            continue
        top = 0.14 + moved + 0.10 * (2 * s - 1) ** 2
        if t >= top:
            f[q] = snow(9.6 if t - top < 0.14 else 8.0)
            continue
        new = smoothstep((1.5 * grown - vnoise(q[0], q[1], 2.0, 82)) / 0.5)
        f[q] = mix(shade('wp_edin_slate', 5.6 if (q[1] + q[0] // 3) % 2 else 4.2), f[q], round(4 * new) / 4.0)
    for i, (cx, cy, r) in enumerate([(25.5, 47.0, 2.4), (28.6, 46.2, 1.8), (22.8, 48.0, 1.8)]):
        j = d - 1
        if 0 <= j < 4:
            y, r2 = cy + [0, 3.0, 7.5, 13.0][j] + D, r * [1, 1, 0.85, 0.7][j]
            for x in range(int(cx - 4), int(cx + 5)):
                for yy in range(int(y - 4), int(y + 5)):
                    u = math.hypot((x - cx) / 1.25, yy - y) + 0.7 * (noise(x, yy - int(y), 84 + i) - 0.5)
                    if u < r2:
                        f[(x, yy)] = snow(9.4 if yy - y < -0.3 else 6.4)


# ---- smoke

# column and row of the pot, height, lean, phase, strength
PLUMES_BACK = [(26.0, 30, 14, 0.42, 0.15, 1.0), (41.5, 33, 15, 0.36, 0.55, 1.0)]
PLUMES_FRONT = [(9.0, 30, 23, 0.26, 0.0, 1.0), (61.0, 32, 24, 0.06, 0.35, 1.0), (34.0, 39, 13, 0.40, 0.65, 0.85)]

# on the face the smoke stays at both sides of the crag
PLUMES_FACE = [(3.0, 34, 24, 0.06, 0.5, 1.0), (9.0, 30, 14, 0.10, 0.0, 1.0), (61.0, 32, 22, 0.02, 0.35, 1.0)]


def plume(f, p, L, art, plumes):
    """Soft ribbons of smoke, all in one slow wind: each widens and fades as it climbs, curls, and carries slow lumps."""
    D = L['down']
    for x0, y0, tall, lean, ph, strong in plumes:
        top = y0 + D
        tall = min(tall, top - (L['ceiling'] if art or x0 > 5 and x0 < 58 else 18) + 1)
        for y in range(int(top - tall), top + 1):
            h = top - y
            g = h / float(tall)
            cx = x0 + lean * h ** 1.08 + (0.25 + 0.085 * h) * math.sin(2 * math.pi * (h / 13.0 - 2 * p / POSES + ph))
            cx += 5.5 * bend(p) * g ** 1.3
            w = 0.75 + 0.15 * h
            lump = 0.72 + 0.28 * math.cos(2 * math.pi * (h / 6.5 - 4 * p / POSES + 2 * ph))
            for x in range(int(cx - w - 3), int(cx + w + 4)):
                q = (x, y)
                if q not in f or not art and near_calm(x, y):
                    continue
                a = math.exp(-((x - cx) / w) ** 2 * 1.3) * lump * strong * (1 - g ** 1.6) * min(1.0, 0.6 + h / 4.0)
                a = int(a * 7.5) / 5.0
                if a > 0:
                    f[q] = mix(f[q], mix('#B4A0C0', '#EADAE4', min(1.0, 0.2 + 1.4 * g)), min(0.85, a))


def puff(f, p, L, art):
    """The gun's smoke: white, small, round-lobed, with no light of its own. It blooms, drifts with the wind and thins."""
    d = p - GUN
    if not 0 <= d < 15:
        return
    gx, gy = L['gun']
    r = ([1.6, 2.7, 3.4, 3.8][d] if d < 4 else 3.8 + 0.13 * (d - 3)) * (1.0 if art else 0.8)
    a = [0.9, 1.0, 0.95][d] if d < 3 else 0.95 * (1 - (d - 2) / 13.0)
    cx, cy = gx + 0.9 * min(d, 2) + 0.12 * d, gy - 0.45 * d
    for x in range(N):
        for y in range(N):
            if (x, y) not in f or not art and near_calm(x, y):
                continue
            q = 9.0
            for dx, dy, s in ((0, 0, 1.0), (-0.75, 0.35, 0.62), (0.7, 0.42, 0.66), (0.25, -0.55, 0.66)):
                q = min(q, math.hypot(x - cx - dx * r, (y - cy - dy * r) * 1.08) / (r * s))
            q += (0.15 + 0.05 * d) * (vnoise(x - d * 0.3, y + d * 0.5, 2.4, 91) - 0.5) * 2
            if q < 1:
                low = (y - cy + 0.45 * (x - cx)) / r + 0.5 * (vnoise(x, y, 2.0, 92) - 0.5)
                lit = '#F6ECF0' if low < 0.3 else '#D6C8DE' if low < 0.75 else '#B4A6CC'
                f[(x, y)] = mix(f[(x, y)], lit, round(5 * a * smoothstep((1.05 - q) * (3.2 - 0.12 * d))) / 5.0)


# ---- falling snow

FLAKES = [["aa", "a."], ["aa"], [".a", "aa"], ["aa", ".a"]]


def snowfall(f, p, art, L):
    """A few flakes down fixed, gently winding lines, one spacing a loop, at sub-pixel places; behind the dog, and never
    over the attic window."""
    rows, dx, dy = dog_at(p, L['down'])
    hidden = {(dx + i, dy + j) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != '.'}
    hidden |= {(x, y + L['down']) for x in range(4, 15) for y in range(42, 54)}
    for i in range(9):
        near = i % 3 == 0
        x0, gap, ph = (i * 7.1 + 3.1 + 2.0 * noise(i, 1, 71)) % N, 26.0 if near else 17.0, noise(i, 2, 71)
        for j in range(-1, 5):
            y = (j + ph + p / POSES) * gap
            x = x0 + 1.3 * math.sin(y / 7.0 + x0)
            a = 0.9 if near else 0.6
            if not art:
                a *= smoothstep((y - 29) / 6.0)
            if a <= 0.02 or y >= N:
                continue
            cover = pk.part_cover(FLAKES[(i // 3 + j) % 4] if near else ["a"], {'a': '#F4ECF4' if near else '#D8D0EA'}, math.floor(x), y)
            pk.lay_part(f, cover, a, keep=lambda u, v: (u, v) not in hidden and (art or not near_calm(u, v)))


# ---- one frame

def town(f, p, L, art):
    D = L['down']
    # the long roof behind the terrace
    plane(f, (41, 39 + D, 58, 39 + D), (37, 48 + D, 61, 48 + D), 52 + D, 6.2, 2.0, 3)
    if art:
        stack(f, 39, 40 + D, 6, 5, [(1, 2), (3, 1), (4, 2)])
        stack(f, 24, 37 + D, 6, 5, [(1, 1), (2, 2), (4, 2)])
    plume(f, p, L, art, PLUMES_BACK if art else [])
    # the nearest house: its long slope to the right
    plane(f, *((9, 37 + D, 25, 35 + D), (19, 47 + D, 34, 44 + D)) if art else ((9, 48, 25, 48), (19, 57, 34, 56)), 63, 7.4, 2.4, 1)
    slide(f, p, D)
    dormer(f, p, 24, 38 + D if art else 51)
    for y in range(37 + D, 46 + D):                                  # the gable's shadow on the snow beside it
        x = 13 + (y - 37 - D) // 2 * 2
        for q, s in (((x, y), 3.8), ((x + 1, y), 5.0)):
            if q in f[('st', 1)]:
                f[q] = mix(f[q], snow(s), 0.75)
    # the middle house
    gable(f, 35, 44 + D, 6.5, 63, 5.0, 0.06, seed=2, tint='#4A4A78')
    if art:
        stack(f, 33, 44 + D, 5, 3, [(1, 2), (3, 1)])
    else:
        stack(f, 0, 48 + D, 5, 13, [(1, 1), (3, 2)], 3.6)                # a neighbour's chimney, beyond the gable
    # the terrace: a flat roof of snow behind a low wall
    for x in range(42, 58):
        for y in range(48 + D, 64):
            f[(x, y)] = snow(6.4 if y < 50 + D else 7.4) if y < 52 + D else wall(5.4 if y < 55 + D else 3.8 - 1.4 * (y == 55 + D) + 1.2 * (vnoise(x, y * 1.6, 2.2, 63) - 0.5))
        f[(x, 52 + D)] = snow(9.4 - 0.1 * (x - 42))
    for y in range(49 + D, 53 + D):                                  # where the low wall turns back
        f[(42, y)] = wall(6.0) if y > 49 + D else snow(9.0)
    dog(f, p, D)
    # the house at the right edge
    gable(f, 63, 39 + D, 7.5, 63, 5.6, -0.03, seed=3, tint='#7A4A4A')
    stack(f, 60, 39 + D, 6, 5, [(1, 2), (3, 1)])
    gable(f, 9, 36 + D, 9.5, 63, 6.2, 0.0, seed=1)
    stack(f, 7, 36 + D, 5, 4, [(0, 1), (2, 2), (4, 2)])


def paint_frame(p, art, still):
    L = ART if art else FACE
    d = dusk(p)
    f = sky(L, art, d)
    stars(f, art, p)
    f.update(still)
    town(f, p, L, art)
    if d:
        fresh = sky(L, art, d)
        for q, c in f.items():
            if len(q) == 2 and isinstance(q[0], int) and c != fresh.get(q) and (art or q[1] > 27):
                f[q] = mix(c, DUSK, 0.20 * d * (1.0 if art else smoothstep((q[1] - 26) / 6.0)))
    f = {q: c for q, c in f.items() if isinstance(q[0], int) and 0 <= q[0] < N and 0 <= q[1] < N}
    for x, y in CASTLE_LIGHTS[art]:
        f[(x, y)] = '#F2B45C'
    D = L['down']
    for x, y, w, h, on, off in WINDOWS:
        if not art and x == 25:
            y = 42                                                   # the dormer's
        if y + h + D > N - 1:
            continue
        window(f, x, y, w, h, warm_at(p, on, off), D)
    attic(f, p, D)
    puff(f, p, L, art)
    plume(f, p, L, art, PLUMES_FRONT if art else PLUMES_FACE)
    snowfall(f, p, art, L)
    return {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}


def backdrop(L, art):
    f = {}
    cells = crag(f, L)
    cells |= castle(f, L, art)
    rim(f, cells, art)
    return f


def compose(art):
    still = backdrop(ART if art else FACE, art)
    poses = [paint_frame(p, art, still) for p in range(POSES)]
    return [poses[pose(k)] for k in range(FRAMES)]


def paint(v):
    pk.press(v, compose(v.art), 'story')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'winter dusk': FACE_SKY},
                                 keep=[pk.stops_colour(s, y) for s in (ART_SKY, FACE_SKY) for y in range(47)])
    pk.finish(problems, code)
