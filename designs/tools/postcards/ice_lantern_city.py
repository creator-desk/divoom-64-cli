"""ice-lantern-city: Ice Lantern City, a spare design of Winter Postcards (undated).

The picture. A palace of clear ice blocks stands in a black winter night with the lamps frozen inside it, so that its
walls glow: deep colour in the heart of each mass, pale along the edges, faint joints between the blocks. A stepped
tower with a round arch stands between two low wings, a bright slide curls down from the left one, and the frozen
square and the snow in front carry the palace's light. Two visitors look up at it, a third, small and round in a padded
yellow coat, sits at the top of the slide, and at the right a carver in a brown apron works on a small ice duck.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on one shared beat: of every three frames two may change and
the third holds (`pose`). The colour turns as a slow tide from the ground up, course by course (`stage`): from rose and
violet to turquoise, on to honey gold, and back to rose. Meanwhile the child pushes off, swoops down the slide, runs out
over the snow and bumps into the carver's block, and the duck's head falls off. Child and carver look at each other and
at the duck. The carver picks the head up, thinks, and puts it back the wrong way round. The child claps, a lamp comes on
inside the duck, and the child carries it home through the arch while the carver sets up a new block and starts again.

How it is drawn. `palace` builds two maps from plain boxes of blocks (`MASSES`): how light the ice is, and which course
each pixel belongs to. `ice` turns a step of light and a stage of the tide into a colour, from three ramps and the
three between them, brought near to each other in brightness, so that the light changes its colour and not its strength.
The square mirrors the same maps.

The face. The central tower stops under the clock, and a slim tower climbs in the right-hand column instead.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, rgb, hexc, shade, smoothstep, vnoise, near_calm  # noqa: E402

SLUG = 'ice-lantern-city'
POSES = 32
META = {"title": "Ice Lantern City", "category": "creative",
        "description": "A palace of glowing ice slowly changes colour while a child swoops down its slide and meets a "
                       "carver's little ice duck. #winter #icepalace #pixelart"}
TEXT = ('#F6F0FF', '#FFC2E4')
SKY = [(0, '#05050F'), (20, '#08081A'), (34, '#0E0D2A'), (47, '#15123A'), (63, '#15123A')]


def luma(c):
    r, g, b = rgb(c)
    return .299 * r + .587 * g + .114 * b


def near_luma(c, want, share):
    """c brought `share` of the way to the luma `want`: darker by scaling, lighter by mixing with white."""
    have = luma(c)
    want = have + (want - have) * share
    if want <= have:
        return hexc([v * want / max(1, have) for v in rgb(c)])
    return mix(c, '#FFFFFF', (want - have) / (255 - have))


# the light in the ice, from the dark of a joint to the white of an edge: rose, turquoise, honey, and what lies between
FAMILIES = [['#1C0C4C', '#4A189C', '#9A2CCC', '#EE48B4', '#FF9CD0', '#FFE8F6'],
            ['#160F58', '#2C2CAC', '#4A66E0', '#7A9CF4', '#AECBFC', '#EAF2FF'],
            ['#04224C', '#08507E', '#0E8CAC', '#28C8C4', '#8CF0DC', '#E6FFF6'],
            ['#181458', '#5044BC', '#9468EC', '#DC94F0', '#ECCCFF', '#FCF6FF'],
            ['#241050', '#7A2C7C', '#E85C40', '#FFAC20', '#FFDC78', '#FFFCE8'],
            ['#200E50', '#6A2090', '#D8427C', '#FF7C78', '#FFBCAC', '#FFF0EA']]
pk.register_ramps({f'wp_lantern_{i}': pk.make_ramp([near_luma(c, luma(r), .6) for c, r in zip(keys, FAMILIES[0])])
                   for i, keys in enumerate(FAMILIES)})
pk.register_ramps({'wp_lantern_snow': pk.make_ramp(['#0F0E30', '#20205A', '#3C3E88', '#6A6EB8', '#AEB4E4', '#F0F2FF'])})


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def stage(p, course):
    """How far the tide has come at a course of blocks: 0 rose, 1 turquoise, 2 honey, 3 rose again."""
    s = (smoothstep((p - 2 - .6 * course) / 4.5) + smoothstep((p - 12 - .5 * course) / 4.5)
         + smoothstep((p - 23 - .35 * course) / 4.5))
    return round(s * 8) / 8


def ice(s, step):
    at = (s % 3) * 2
    i = int(at)
    step = round(step * 2) / 2
    t = at - i
    c = mix(shade(f'wp_lantern_{i}', step), shade(f'wp_lantern_{(i + 1) % 6}', step), t)
    grey = luma(c)                                            # half-way between two colours, keep it as clear as they are
    c = hexc([max(0, min(255, grey + (v - grey) * (1 + t * (1 - t)))) for v in rgb(c)])
    return mix(c, '#E6F2FF', .8 * smoothstep((step - 7) / 2.5))  # the pale edges stay the cold white of clear ice


def put(f, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        f[(x, y)] = c


# ---- the palace, as maps

FOOT = 46                                                     # the palace's last row
COURSE = 4                                                    # rows to a course of blocks
ARCH = (30, 38, 40)                                           # first and last column, the row where the round part starts


def course_of(y):
    return max(0, (FOOT - y) // COURSE)


# back to front: x0, x1, top row, tone, merlons (first column, width, gap), side (columns of the shaded side)
MASSES = {True: [(43, 55, 35, 4.6, (44, 2, 2), 0), (54, 62, 27, 5.0, (54, 2, 1), 2),
                 (1, 25, 35, 4.6, (14, 2, 2), 0),
                 (30, 38, 11, 5.6, (30, 2, 5), 2), (28, 40, 19, 5.4, (28, 2, 1), 2), (25, 43, 27, 5.2, (25, 2, 2), 3),
                 (22, 46, 35, 5.4, (22, 3, 1), 3)],
          False: [(43, 55, 35, 4.6, (44, 2, 2), 0), (55, 62, 11, 5.4, (55, 2, 1), 2),
                  (1, 25, 35, 4.6, (14, 2, 2), 0),
                  (26, 42, 31, 5.2, (26, 3, 1), 3), (22, 46, 35, 5.4, (22, 3, 1), 3)]}


def blocks(seed, course, x0, x1):
    """The columns where a course's blocks end: uneven blocks, and no joint right over the one below."""
    out, x = [], x0 + 2 + round(4 * noise(seed, course, 3))
    while x < x1 - 1:
        out.append(x)
        x += 5 + round(3 * noise(x, course, seed + 5))
    return out


def mass(T, box, seed):
    x0, x1, top, tone, (mx, mw, gap), side = box
    for y in range(top, FOOT + 1):
        c = course_of(y)
        row = (FOOT - y) % COURSE                             # 0 the lowest row of a course
        ends = blocks(seed, c, x0, x1 - side)
        lamp = x0 + 2 + (x1 - side - x0 - 4) * (.3 + .5 * noise(c // 2, seed, 12))
        for x in range(x0, x1 + 1):
            which = sum(e < x for e in ends)
            edge = min(x - x0, x1 - side - x, y - top)
            own = noise(which, c, seed + 9) - .5
            s = tone + 1.3 * own + 2.1 * math.exp(-((x - lamp) / 4.5) ** 2 - (((FOOT - y) % 8 - 3.5) / 3.5) ** 2)
            bond = .35 if noise(which, c, seed + 31) > .55 else 1.0   # some blocks are nearly frozen into one
            s += bond * (1.0 if row == COURSE - 1 else -1.0 if row == 0 else 0)
            s += -1.1 if x in ends else .7 if x - 1 in ends else 0
            s += 2.2 + 1.2 * own if edge == 0 else .8 if edge == 1 else 0
            if x > x1 - side:
                s = tone - 2.0 + own + (1.2 if x == x1 else 0) + (1.4 if y == top else 0) - (.9 if row == 0 else 0)
            if edge > 1 and c % 2 and (which + c) % 3 == 0 and row in (1, 2) and x - max([x0 - 1] + [e for e in ends if e < x]) == row + 1:
                s += 1.7                                      # a glint on the block's face
            T[(x, y)] = min(s, 9.0)
    x = mx
    while x + mw - 1 <= x1:
        for i in range(mw):
            T[(x + i, top - 1)] = 7.4 - .9 * i
            T[(x + i, top - 2)] = 9.6 - .6 * i
        x += mw + gap


# icicles under the ledges: column, first row, length
ICICLES = {True: [(26, 29, 3), (28, 29, 2), (39, 29, 3), (56, 29, 3), (59, 29, 2), (24, 37, 3), (43, 37, 2), (45, 37, 3)],
           False: [(27, 33, 1), (56, 13, 3), (57, 24, 2), (24, 37, 3), (26, 37, 2), (43, 37, 2), (45, 37, 3)]}


def palace(art):
    """{(x, y): step of light} for the palace, its arch left out."""
    T = {}
    for i, box in enumerate(MASSES[art]):
        mass(T, box, 20 + 7 * i)
    cx, top = (34, 10) if art else (58.5, 10)                   # the crown: a blunt, faceted block of the clearest ice
    for y, half in zip(range(top, top - 5, -1), (2, 2, 2, 1, 1)) if art else zip(range(top, top - 4, -1), (1.5, 1.5, .5, .5)):
        for x in range(math.ceil(cx - half), math.floor(cx + half) + 1):
            T[(x, y)] = 9.4 if x < cx else 7.6 if x == cx else 5.6
    tall = [(35, 30, 33)] if art else [(59, 17, 21), (59, 27, 31)]
    for x, a, b in tall:                                      # slim niches with the lamp close behind them
        for y in range(a, b + 1):
            T[(x, y)] = 9.8 if y > a else 8.6
            T[(x + 1, y)] = 3.4
    for x, a in ((48, 40), (51, 39), (54, 40)) if art else ((48, 40), (51, 39)):
        for y in range(a, 44):
            T[(x, y)] = 9.4
            T[(x + 1, y)] = 3.2
    for x, y, long in ICICLES[art]:
        for j in range(long):
            T[(x, y + j)] = 9.4 - .7 * j
    a0, a1, spring = ARCH
    r = (a1 - a0) / 2
    mid = (a0 + a1) / 2
    for y in range(34, FOOT + 1):
        for x in range(a0 - 2, a1 + 3):
            d = math.hypot(x - mid, min(0, y - spring))
            if d <= r + .3:
                T.pop((x, y), None)
            elif d <= r + 1.4:                                # the ring of wedge-shaped blocks round it
                T[(x, y)] = 8.8 if x < mid + 2 else 7.2
    return T


# ---- the slide: a ribbon along a smooth line

PATH = [(9.5, 31), (5, 31.4), (2.9, 35), (5, 39.4), (10, 42.6), (14.5, 46.2), (17.6, 51), (22, 55.6), (29, 57.4)]


def along(t):
    """The place at t (0..1) on the slide's middle line."""
    u = max(0, min(1, t)) * (len(PATH) - 1)
    i = min(len(PATH) - 2, int(u))
    u -= i
    P = [PATH[max(0, i - 1)], PATH[i], PATH[i + 1], PATH[min(len(PATH) - 1, i + 2)]]
    return tuple(.5 * (2 * P[1][j] + (P[2][j] - P[0][j]) * u + (2 * P[0][j] - 5 * P[1][j] + 4 * P[2][j] - P[3][j]) * u * u
                       + (3 * P[1][j] - P[0][j] - 3 * P[2][j] + P[3][j]) * u ** 3) for j in (0, 1))


def slide():
    """{(x, y): step}: the trough between two pale rims, and the thick clear ice under it."""
    line = [along(i / 160) for i in range(161)]
    S = {}
    for x, y in line[:112]:                                   # the thickness
        for d in range(1, 6):
            for i in (-1, 0, 1):
                q = (round(x + i), round(y + 1.4 + d))
                if q[1] <= 52:
                    S[q] = 3.6 + 1.8 * noise(q[0] // 4, course_of(q[1]), 77) - (1.2 if (FOOT - q[1]) % COURSE == 0 else 0) + (.8 if q[0] % 4 == 0 else 0)
    for y in range(26, 62):
        for x in range(0, 32):
            d, i = min((math.hypot(x - a, (y - b) * 1.12), i) for i, (a, b) in enumerate(line))
            if d > 2.5 - 1.3 * smoothstep((i - 128) / 32):
                continue
            side = y - line[i][1]
            S[(x, y)] = (9.8 if side > 0 else 8.6) if d > 1.5 - .8 * smoothstep((i - 128) / 32) else 6.4 if side > .4 else 7.2
    return S


GATE = {}                                                     # the small turret the slide sets out from
mass(GATE, (10, 16, 31, 5.0, (10, 1, 1), 2), 91)
GATE = {q: s for q, s in GATE.items() if q[1] < 39 - (q[0] - 10) * .2}


# ---- the ground

def shore(x):
    """The row where the snow begins, in front of the frozen square."""
    return 54.2 + 1.3 * math.sin(x / 8.5 + 1) + -3.4 * smoothstep((26 - x) / 10)


def ground(f, p, T):
    for y in range(FOOT + 1, N):
        j = y - FOOT - 1
        for x in range(N):
            reach = smoothstep(1.15 - math.hypot((x - 33) / 46, j / 19))
            s = stage(p, max(-.5, -.12 * j))
            if y < shore(x):                                  # the frozen square, a dull mirror
                sy = FOOT - round(j * 1.7 + 1.2 * (noise(y, 4, 5) - .5))
                t = [T.get((x + d, sy)) for d in (-1, 0, 1)]
                t = [2.0 if v is None else v for v in t]
                step = .25 * t[0] + .5 * t[1] + .25 * t[2] - 1.0 - .1 * j
                if noise(y, x // 7, 8) > .72:
                    step += .9
                f[(x, y)] = mix(shade('wp_lantern_snow', 2.0), ice(stage(p, course_of(sy)), step - .5), .94)
                continue
            d = y - shore(x)
            roll = vnoise(x * .5, y * 1.5, 4.0, 61)
            step = 4.6 + 2.2 * (roll - .5) - .16 * d + (1.8 if d < 1 else .5 if d < 2 else 0)
            step = round(2 * (step - 1.6 * (1 - reach))) / 2
            f[(x, y)] = mix(shade('wp_lantern_snow', step), ice(s, step * .72 + .4 + 1.8 * reach * max(0, 1 - d / 5)), .62 * round(6 * reach) / 6)


STAR = {'a': '#F4F4FF', 'b': '#A8A8D0', 'c': '#5C5C88'}
STARS = {True: [(6, 6, 'a'), (16, 13, 'b'), (22, 4, 'b'), (12, 22, 'c'), (47, 9, 'a'), (56, 5, 'b'), (60, 16, 'b'), (51, 20, 'c'), (3, 15, 'c')],
         False: [(5, 5, 'a'), (14, 2, 'b'), (48, 2, 'b'), (3, 17, 'b'), (30, 1, 'c')]}


FAR = [(15, 19, 30), (20, 22, 32), (46, 48, 31), (50, 52, 29)]             # the other palaces, small and dim: columns, top row


def far(f, p):
    for x0, x1, top in FAR:
        for y in range(top, 36):
            for x in range(x0, x1 + 1):
                if y > top or (x - x0) % 2 == 0:
                    f[(x, y)] = mix(sky_row(y), ice(stage(p, course_of(y)), 3.6 if x < x1 else 2.2), .8)


def air(level, s):
    """The night beside the palace: five levels of its light, in the tide's nearest half stage."""
    return mix('#08081C', ice(round(s * 2) / 2, 2.8), level * .075)


def sky_row(y):
    return pk.stops_colour(SKY, y // 4 * 4 + 1)


def sky(f, p, near):
    for (x, y), level in near.items():
        f[(x, y)] = air(level, stage(p, course_of(y))) if level else sky_row(y)


def haze(T, art):
    """How much of the palace's light hangs in the air round it, per sky pixel."""
    out = {}
    for y in range(FOOT + 1):
        for x in range(N):
            d = min(math.hypot(x - a, y - b) for a, b in T)
            a = max(0, 1 - d / 10) ** 1.3
            if not art:
                a *= max(smoothstep((y - 27) / 4), smoothstep((x - 54) / 4), smoothstep((9 - x) / 4))
                if near_calm(x, y):
                    a = 0
            out[(x, y)] = round(a * 5.4)
    return out


def through(f, p):
    """What one sees through the arch: the snow behind the palace, and one more small lantern far away."""
    a0, a1, spring = ARCH
    for y in range(34, FOOT + 1):
        for x in range(a0, a1 + 1):
            if math.hypot(x - (a0 + a1) / 2, min(0, y - spring)) <= (a1 - a0) / 2 + .3:
                f[(x, y)] = '#100F30' if y < 43 else shade('wp_lantern_snow', 3.5 + .5 * (y - 43))
                if x == a1 or (x == a1 - 1 and y > 37):
                    f[(x, y)] = ice(stage(p, course_of(y)), 4.5 if x == a1 else 3.0)


# ---- people and the duck

INK = '#14102C'
KID_C = {'t': '#1E9AA8', 'T': '#12607C', 'w': '#F4FBFF', 'f': '#F4B48C', 'e': INK, 'h': '#4A2438', 'y': '#FFD230', 'Y': '#E08A1C',
         'L': '#FFF0A0', 'm': '#D8344C', 'b': '#2A2050'}
KID = {'sit': ["..w...",
               "..tT..",
               ".tttT.",
               ".hfef.",
               "yLyyY.",
               "yyyYmb",
               ".YYYbb"],
       'go': ["m.w..m",
              "y.tT.y",
              "ytttTy",
              ".hfef.",
              ".yLyY.",
              ".yyyYbb",
              "..YYbbb"],
       'lean': [".w....",
                ".tT...",
                ".ttT..",
                ".hfe..",
                "yLyym.",
                "yyyybb",
                ".YYYbb"],
       'up': ["..w....",
              "..tT...",
              ".tttT..",
              ".hffe..",
              "yLyyY..",
              "yyyYmbb",
              ".YYYbb."],
       'oh': ["..w....",
              "..tT...",
              ".tttT..",
              ".hffe..",
              "yLmymY.",
              "yyyYmbb",
              ".YYYbb."],
       'down': [".......",
                "..w....",
                "..tT...",
                ".tttT..",
                "yhffe..",
                "yLyYmbb",
                ".YYYbb."],
       'clap': ["..w....",
                "..tT...",
                ".tttT..",
                ".hffe.m",
                "yLyyYYm",
                "yyyYbb.",
                ".YYYbbb"],
       'clap2': ["..w....",
                 "..tT...",
                 ".tttT..",
                 ".hffemm",
                 "yLyyYY.",
                 "yyyYbb.",
                 ".YYYbbb"],
       'back': ["..w..",
                "..T..",
                ".ttT.",
                ".hhh.",
                "yLyyY",
                "yyyyY",
                "myyYm",
                ".b.b."],
       'peek': ["..w...",
                "..tT..",
                ".tttT.",
                ".hfef.",
                "yyyyY."]}

ADULT_C = {'h': '#8E5CD8', 'H': '#5A3498', 'w': '#E8DCFF', 'k': '#4A2438', 'f': '#F0B08C', 'r': '#F04A3C', 'R': '#A0203C', 'l': '#FF9068',
           's': '#FFE07C', 'b': INK, 'g': '#2C2A5C'}
COAT = [".sss.",
        "RrlrR",
        "RrlrR",
        "RrrrR",
        "hrrrh",
        ".rrR.",
        ".g.g.",
        ".b.b."]
ADULT = {'look': ["..w..", ".hhH.", ".hhH.", ".kkk."] + COAT,
         'turn': ["..w..", ".hhH.", ".hhH.", ".kff."] + COAT}
SMALL_C = {'h': '#FFB23C', 'H': '#C86428', 'k': '#3A2030', 'f': '#F0B490', 'r': '#3C8CF4', 'R': '#2450B0', 'l': '#A0D4FF', 'b': INK}
SMALL = {'look': [".hH.", ".hH.", ".kk.", "lrrR", "rrrR", ".rR.", ".bb."],
         'turn': [".hH.", ".hH.", ".kf.", "lrrR", "rrrR", ".rR.", ".bb."],
         'up': [".hH..", ".hH.r", ".kf.r", "lrrR.", "rrrR.", ".rR..", ".bb.."]}

CARVER_C = {'u': '#CDB49C', 'U': '#8C7068', 'q': '#96503C', 'f': '#E09C74', 'e': INK, 'm': '#6A3C34', 'c': '#6CA04C', 'C': '#38683C', 'a': '#B4703C',
            'A': '#74402E', 'g': '#E8B484', 'b': INK, 'i': '#D8E4F4'}
HAT = ["..qqqq..", ".qqqqqq.", ".uuuuuU.", ".fefuU..", "ffffuU..", ".mmfuU.."]
CARVER = {'tap': HAT + ["..ccccC.",
                  "gccccCC.",
                  "iaacccC.",
                  ".aaaACC.",
                  ".aaaAC..",
                  ".aaaAC..",
                  ".bb.bb.."],
          'tap2': HAT + ["gcccccC.",
                   "igcccCC.",
                   ".aacccC.",
                   ".aaaACC.",
                   ".aaaAC..",
                   ".aaaAC..",
                   ".bb.bb.."],
          'stare': HAT + ["..ccccC.",
                    ".cccccCC",
                    ".aaacccC",
                    ".aaaAgC.",
                    ".aaaAi..",
                    ".aaaAC..",
                    ".bb.bb.."],
          'bend': ["........",
                   "........",
                   "........",
                   "..qqqq..",
                   ".qqqqqq.",
                   ".uuuuuU.",
                   ".efuuUCC",
                   "fffuuUCC",
                   ".mmuccCC",
                   "ggccaACC",
                   "..aaaAC.",
                   ".aaaaAC.",
                   ".bb.bb.."],
          'think': HAT + ["..ccgcC.",
                    "ccccccCC",
                    ".aacccC.",
                    ".aaaACC.",
                    ".aaaAC..",
                    ".aaaAC..",
                    ".bb.bb.."],
          'give': HAT + ["ggccccC.",
                   ".cccccCC",
                   ".aacccCC",
                   ".aaaACC.",
                   ".aaaAC..",
                   ".aaaAC..",
                   ".bb.bb.."]}

# the duck, too big in the bill: clear ice, w lit .. d its shaded underside; the head is a sprite of its own
DUCK = ["......w.",
        ".wwwwws.",
        "wwsssss.",
        ".sssdd.."]
HEAD = ["www",
        "wes",
        "wss"]
BILL = 2


def duck_colours(lit):
    cold = {'w': '#F4FFFF', 's': '#A8D8F4', 'd': '#6A92D8', 'e': INK, 'b': '#8CC4FF'}
    warm = {'w': '#FFF8D0', 's': '#FFD868', 'd': '#F09A34', 'e': '#4A1C28', 'b': '#F4A23C'}
    return {c: mix(cold[c], '#FFF8E0', 2 * lit) if lit < .5 and c != 'e' else mix('#FFF8E0', warm[c], 2 * lit - 1) if c != 'e' else warm[c] if lit else cold[c]
            for c in cold}


def sprite(f, rows, legend, x, y):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                put(f, x + i, y + j, legend[ch])


def shadow(f, x0, x1, y):
    for x in range(x0, x1 + 1):
        if (x, y) in f:
            f[(x, y)] = mix(f[(x, y)], '#120F38', .5)


def head(f, x, y, way, lit=0.0):
    """The duck's head with its first column at x, its bill to the left (-1) or the right (1)."""
    c = duck_colours(lit)
    rows = HEAD if way < 0 else [r[::-1] for r in HEAD]
    sprite(f, rows, c, x, y)
    for i in range(BILL):
        put(f, x - 1 - i if way < 0 else x + 3 + i, y + 1, c['b'])


BX, BY = 46, 54                                               # the carver's block: its first column and its top row


def duck(f, p):
    lit = {23: .25, 24: .7}.get(p, 1.0 if 25 <= p <= 27 else 0.0)
    x, y = BX + 1, BY - 4
    if p == 28:
        return
    if p in (29, 30):                                         # a new block, and the first corners off it
        for j in range(6):
            for i in range(7):
                if p == 29 or not (j < 3 and i > 3):
                    put(f, x + i, BY - 6 + j, '#F4FFFF' if j == 0 or i == 0 else '#8CBCE8' if i == 6 else '#B4DCF4')
        return
    sprite(f, DUCK, duck_colours(lit), x, y)
    if p <= 12 or p == 31:
        head(f, x + 1, y - 2, -1)
    elif p == 13:
        head(f, x - 3, y + 1, -1)
    elif p < 20:
        head(f, x, 60, -1)
    elif p >= 22:
        head(f, x + 1, y - 2, 1, lit)


def plinth(f, p):
    s = stage(p, 0)
    for j in range(8):
        a, b = BX + (j in (3, 4)) * 0, BX + 8 - (j == 0)
        for x in range(a, b + 1):
            i = x - BX
            step = 8.6 if j == 0 else 7.6 if i == 0 else 3.4 if i >= 7 else 5.4 + 1.5 * (vnoise(x, BY + j, 2.6, 33) - .5) * 2
            put(f, x, BY + j, ice(s, step))


CX, CY = 55, 49


def carver(f, p):
    what = 'stare'
    if p <= 11 or p >= 29:
        what = 'tap' if p % 4 < 2 else 'tap2'
    elif p == 19:
        what = 'bend'
    elif p in (20, 21):
        what = 'think'
    elif p in (22, 27, 28):
        what = 'give'
    if what == 'bend':                                        # round the block, for the head in the snow
        shadow(f, 51, 58, CY + 14)
        sprite(f, CARVER[what], CARVER_C, 50, CY + 1)
        return
    shadow(f, CX, CX + 7, CY + 13)
    nod = {15: (-1, 0), 16: (-1, 0), 17: (-1, 1), 18: (-1, 1)}.get(p, (0, 0))
    sprite(f, CARVER[what][len(HAT):], CARVER_C, CX, CY + len(HAT))
    sprite(f, HAT, CARVER_C, CX + nod[0], CY + nod[1])
    if p in (20, 21):
        for y, c in ((54, 'C'), (53, 'c'), (52, 'c'), (51, 'c'), (50, 'g')):
            put(f, CX - 1, y, CARVER_C[c])
        head(f, CX - 3, 46, -1 if p == 20 else 1)


RIDE = {4: .12, 5: .32, 6: .52, 7: .72, 8: .92}
RUN = {9: (27, 60), 10: (33, 61), 11: (37, 61), 12: (39, 61)}


def child(f, p):
    if p <= 2:
        sprite(f, KID['sit'], KID_C, 4, 25)
    elif p == 3:
        sprite(f, KID['lean'], KID_C, 4, 25)
    elif p in RIDE:
        x, y = along(RIDE[p])
        rows = KID['go']
        if 4 <= p <= 5:
            rows = [r[::-1] for r in rows]
        sprite(f, rows, KID_C, round(x) - 3, round(y) - 6)
    elif p < 28:
        x, foot = RUN.get(p, RUN[12])
        what = 'go' if p < 12 else 'oh' if p in (13, 14) else 'down' if p in (17, 18, 19) else 'up' if p < 24 or p == 27 else 'clap' if p % 2 else 'clap2'
        shadow(f, x, x + 6, foot + 1)
        sprite(f, KID[what], KID_C, x, foot - 6)
    elif p == 28:
        shadow(f, 37, 42, 61)
        sprite(f, KID['back'], KID_C, 37, 53)
        glowing(f, 41, 56)
    elif p == 29:
        shadow(f, 34, 39, 56)
        sprite(f, KID['back'], KID_C, 34, 48)
        glowing(f, 38, 51)
    elif p == 30:
        sprite(f, KID['back'], KID_C, 32, 40)
        glowing(f, 36, 43)
    else:
        sprite(f, KID['peek'], KID_C, 4, 27)


def glowing(f, x, y):
    """The duck on the child's arm, lamp and all."""
    for i, j, c in ((1, 0, '#FFF8D0'), (0, 1, '#FFD868'), (1, 1, '#FFF8D0'), (2, 1, '#FFD868'), (0, 2, '#F4A23C'), (1, 2, '#FFD868')):
        put(f, x + i, y + j, c)


def visitors(f, p):
    turned = 6 <= p <= 27
    shadow(f, 22, 31, 53)
    sprite(f, ADULT['turn' if turned else 'look'], ADULT_C, 22, 42)
    sprite(f, SMALL['up' if p in (9, 10, 24, 25) else 'turn' if turned else 'look'], SMALL_C, 27, 46)


STILL = {}


def frame(k, art):
    p = pose(k)
    if art not in STILL:
        T = palace(art)
        STILL[art] = (T, haze(T, art), slide())
    T, near, S = STILL[art]
    f = {}
    sky(f, p, near)
    for x, y, a in STARS[art]:
        f[(x, y)] = STAR[a]
    far(f, p)
    for (x, y), s in T.items():
        f[(x, y)] = ice(stage(p, course_of(y)), s)
    through(f, p)
    ground(f, p, T)
    if p == 31:
        child(f, p)
    for (x, y), s in S.items():
        put(f, x, y, ice(stage(p, course_of(y)), s))
    if p == 30:
        child(f, p)
    for (x, y), s in GATE.items():
        f[(x, y)] = ice(stage(p, course_of(y)), s)
    visitors(f, p)
    plinth(f, p)
    duck(f, p)
    carver(f, p)
    if p < 30:
        child(f, p)
    return f


KEEP = ({sky_row(y) for y in range(N)} | set(STAR.values()) | {air(level, s / 2) for level in range(1, 6) for s in range(6)}
        | {c for lit in (0.0, 1.0) for c in duck_colours(lit).values()} | {KID_C[c] for c in 'tTfyYLm'} | {ADULT_C[c] for c in 'hrRfs'}
        | {CARVER_C[c] for c in 'uUqfcCaA'})


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'tide')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'ice night': SKY[:3]},
                                 background={'gradient': [SKY[0][1], SKY[-1][1]]}, keep=KEEP)
    pk.finish(problems, code)
