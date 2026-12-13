"""pines-at-dawn: Pines at Dawn, a spare design of Winter Postcards (undated).

The picture. Six tall pines stand in a row like columns, in three depths: two near ones in indigo, two behind them in
teal-grey, two in pale lilac mist. Their trunks are bare and their crowns are loose layers, each a long bank of snow on a
ragged fringe of needles, never a tidy cone. The sun is about to rise behind us. The topmost snow is already rose and apricot,
the rest is blue, and the soft, uneven edge between the two is the subject. In the open snow in front trots one orange fox. A
crested tit, four pixels long, sits on a low branch tip.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on one shared beat: of every three frames two may change and the
third holds (`pose`). The light sinks a quarter of a row a pose, four rows in all, and climbs back as slowly (`lit`), so each
place on a tree warms once and cools once. The fox (STORY) trots on, leaving blue tracks, stops under the branch, listens with
its head on one side, rises and dives nose first, so that only its hind legs and tail stick out. It comes up with a cone of
snow on its nose and no mouse. The bird flicks its tail, and the branch drops one clump on the fox's head. The fox looks up,
the bird looks away. The fox sits, shakes and trots off. The tracks and the hollow fill in, new snow gathers on the branch tip,
and the fox comes in from the left to where the loop began.

How it is drawn. Every part of a tree has a blue tone and a lit tone (SHADE, LIGHT) and `tone` goes from one to the other by
way of lilac, never grey. `layer` draws one bank of snow from its column, row, reach to each side, thickness and tilt.

The face has the same ground and story. Its near pines are slimmer and stand in the side columns, the other four are lower and
begin at row 28, and the light's edge lies there too, so nothing changes from x 10 to 54 above row 28."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, smoothstep, vnoise, near_calm  # noqa: E402

SLUG = 'pines-at-dawn'
POSES = 32
META = {"title": "Pines at Dawn", "category": "nature",
        "description": "The first rose light slides down the snowy pines while a fox hunts for breakfast, and a tiny bird has the "
                       "last word. #winter #fox #pixelart"}
TEXT = ('#101B4A', '#4A0E3C')

SKY = [(0, '#94C0EA'), (12, '#AACDEC'), (24, '#C8DAEA'), (34, '#EFDDD8'), (42, '#FFD8C0'), (63, '#FFD8C0')]

# By depth, 0 near, 1 middle, 2 far: the snow's crest, body and underside, the needles, the trunk, in blue shade and in light
SHADE = [('#92B4F0', '#6086D4', '#4463B0', '#1C2254', '#252A60'),
         ('#9FC0E4', '#789EC8', '#5C86B0', '#2E5E7C', '#3C6A88'),
         ('#CDD3EE', '#B6C0E4', '#A6B2DC', '#98A4D2', '#A4AED8')]
LIGHT = [('#FFDCB0', '#FF9E9C', '#EA7296', '#6A2C60', '#B4566C'),
         ('#FFE0C0', '#FFAEA6', '#EE8CA2', '#9A5478', '#C07A86'),
         ('#FFE8D4', '#FFCEC2', '#F4B6C0', '#DEA2B8', '#E2AEBC')]


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def put(f, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        f[(x, y)] = c


# ---- the line of light

EDGE = {True: 19.0, False: 29.5}                              # where the light ends at frame 0, on the near trees
SINK = 4.0                                                   # rows it goes down and comes back


def lit(x, y, depth, p, art):
    """How much of the sun a place on a tree has, 0..1. The line sinks a quarter of a row a pose, half the loop, and climbs as
    slowly. Light from behind us comes over a hill, so the farther trees have it a little lower down."""
    down = SINK * min(p, POSES - p) / (POSES / 2)
    uneven = 2.6 * (vnoise(x, depth * 9, 5.0, 31) - .5)
    edge = EDGE[art] + down + uneven + 1.6 * depth
    return round(8 * smoothstep((edge - y) / 5.0 + .5)) / 8


# ---- the pines

# A tree: depth, trunk (column, width, top row, foot row), and its layers from the top down:
# (column, row, reach to the left, reach to the right, how thick the snow lies, rows of needles under it, tilt)
TREES = {
    True: [
        (2, (27, 1, 13, 47), [(27, 13, 2, 2.4, 2.4, 1, 0), (28.5, 16.6, 2, 3, 2, 1, .1), (25.5, 20.4, 3.4, 2, 2, 1, -.1), (29, 25, 2.4, 3, 2, 1, .1), (26, 30, 2.6, 2, 1.8, 1, 0)]),
        (2, (13, 1, 19, 47), [(13, 19, 2, 2, 2.4, 1, 0), (14, 23, 2.4, 3, 2, 1, .1), (11.5, 27, 3, 2.4, 2, 1, -.1), (14, 31.4, 2, 2.6, 1.8, 1, .1)]),
        (1, (19, 2, 6, 48), [(19.6, 6, 2.4, 2.2, 3, 1.4, 0), (21.6, 10, 2.8, 3.6, 2.2, 1.5, .14), (17.6, 14, 4.4, 2.4, 2.4, 1.5, -.12), (21.4, 18.6, 2.6, 5, 2.4, 1.5, .1), (17, 24, 4, 3, 2.2, 1.5, -.1), (21.6, 29.6, 2, 3.4, 2, 1.3, .16)]),
        (1, (35, 2, 9, 48), [(35.6, 9, 2, 2.6, 3, 1.4, 0), (33.6, 13.4, 4, 2.4, 2.2, 1.5, -.14), (37.6, 17.4, 3, 4.6, 2.4, 1.5, .1), (33.4, 22.6, 4.6, 3, 2.4, 1.5, -.1), (37.6, 27.6, 2.4, 4, 2.2, 1.5, .14), (33.6, 33, 2.6, 2, 1.8, 1.2, -.1)]),
        (0, (6, 4, 3, 53), [(7, 1.6, 4, 4, 4, 2, 0), (10, 7, 4, 4.6, 2.8, 2, .12), (3, 12, 7, 5, 3.6, 2.4, -.08), (10.6, 18.6, 5, 5, 3, 2.2, .12), (2, 24.6, 7, 6, 3.4, 2.4, -.06), (10.4, 31.6, 3, 4.4, 2.6, 2, .16)]),
        (0, (56, 4, 4, 54), [(57.4, 4, 3.4, 3.6, 4, 2, 0), (54, 9.4, 4.8, 4, 2.8, 2, -.12), (60, 14.6, 5, 5, 3.4, 2.2, .08), (52.6, 20.4, 6.4, 5, 3.4, 2.4, -.1), (61, 26.4, 5, 5, 3, 2.2, .1), (54, 32, 4.4, 4, 2.6, 2, -.14)]),
    ],
    False: [
        (2, (27, 1, 32, 47), [(27, 31.6, 1.6, 2, 2, 1, 0), (28.4, 34.6, 2, 2.6, 1.6, 1, .1), (25.6, 38, 2.6, 2, 1.6, 1, -.1)]),
        (2, (13, 1, 33, 47), [(13, 33.6, 1.8, 2, 2, 1, 0), (14, 37.4, 2, 2.6, 1.6, 1, .1)]),
        (1, (19, 2, 31, 48), [(20, 31.4, 2.6, 1.6, 2.8, 1, -.1), (21, 34.4, 3.4, 4, 2, 1.2, .1), (17.6, 38, 4.2, 3, 2, 1.2, -.08)]),
        (1, (35, 2, 32, 48), [(35.4, 32.4, 1.8, 2.8, 2.8, 1, .1), (33.6, 35.6, 4.4, 3.2, 2, 1.2, -.08), (36.6, 39.4, 3.6, 2.2, 1.8, 1.2, .1)]),
        (0, (4, 4, 5, 53), [(6, 4.6, 4.4, 2.6, 3.4, 1.8, .06), (2, 10, 4, 4, 2.4, 1.8, -.1), (3.4, 18.4, 7, 5.6, 3.6, 2.4, -.04), (7.4, 25.4, 2.4, 2.4, 2, 1.8, .16), (8.4, 32.4, 4, 6, 3, 2.2, .1)]),
        (0, (57, 4, 7, 54), [(59, 7, 3, 3.6, 3.8, 2, -.06), (61, 14.6, 5, 5, 3.4, 2.2, .04), (57.6, 20.6, 2.4, 3, 2, 1.8, -.16), (62, 26.6, 6.6, 4, 3.4, 2.4, .04), (58, 32.4, 5.4, 5, 2.8, 1.6, -.1)]),
    ]}


def tone(depth, part, a):
    """From blue shade to rose light by way of a warm lilac, never grey."""
    dark, light = SHADE[depth][part], LIGHT[depth][part]
    half = mix(mix(dark, light, .5), '#E892C4' if part < 3 else '#6A3478', .42 if depth < 2 else .2)
    return mix(dark, half, 2 * a) if a < .5 else mix(half, light, 2 * a - 1)


def layer(f, spec, depth, p, art, seed):
    """One layer of a pine: a long, lumpy bank of snow on a ragged fringe of needles that reach out past it."""
    cx, y, left, right, thick, dark, tilt = spec
    for x in range(math.floor(cx - left - 1), math.ceil(cx + right + 1) + 1):
        u = (x - cx) / ((left if x < cx else right) + .4)
        if abs(u) >= 1.18:
            continue
        base = y + tilt * (x - cx) + 1.3 * u * u * (thick / 3.4)
        if abs(u) >= 1:                                      # bare needles at the end
            if depth < 2 and noise(x, seed, 9) > .3:
                inner = x + (1 if x < cx else -1)
                yy = round(y + tilt * (inner - cx) + 1.3 * ((inner - cx) / ((left if x < cx else right) + .4)) ** 2 * (thick / 3.4)) + 1
                put(f, x, yy, tone(depth, 3, lit(x, yy, depth, p, art)))
            continue
        high = thick * (1 - abs(u) ** 2.4) ** .7 * (.62 + .62 * vnoise(x, seed, 2.2, 3))
        top, low = round(base - high), round(base)
        fringe = max(1 if depth < 2 else 0, round(dark * (1 - u * u * .6) * (.45 + .95 * noise(x, seed, 7))))
        for yy in range(top, low + fringe + 1):
            part = 3 if yy > low else 0 if yy == top else 2 if yy == low else 1
            if depth == 0 and part == 2 and noise(x, seed, 11) > .72:
                part = 3                                     # needles that show through
            put(f, x, yy, tone(depth, part, lit(x, yy, depth, p, art)))


def pine(f, tree, p, art, seed):
    depth, (tx, width, top, foot), pads = tree
    for y in range(top, foot + 1):
        for i in range(width):
            c = tone(depth, 4, lit(tx + i, y, depth, p, art))
            if depth == 0 and i in (0, 3):                   # snow blown on one side, shade on the other
                c = mix(c, SHADE[0][2], .5) if i == 0 else mix(c, SHADE[0][3], .7)
            put(f, tx + i, y, c)
    for j, spec in enumerate(reversed(pads)):
        layer(f, spec, depth, p, art, seed * 10 + j)


# ---- the ground

def rise(x):
    return 46.4 + .9 * math.sin(x / 9.0 + 1) - .8 * smoothstep((x - 40) / 20)


# three long drifts, each a clean shape: (its top edge, crest, body, lower body)
DRIFTS = [(rise, '#DCD8EE', '#C6CFEE', '#B4C4EE'),
          (lambda x: 52.6 + 1.9 * math.sin(x / 13.0 + 3.6), '#C8D6F8', '#A6BBEC', '#98B0E8'),
          (lambda x: 60.6 + 1.0 * math.sin(x / 12.0 + .4), '#A4BAF0', '#829EE0', '#7490D6')]


def ground(f):
    for i, (edge, crest, body, low) in enumerate(DRIFTS):
        for x in range(N):
            top = round(edge(x))
            for y in range(top, N):
                t = round(4 * smoothstep((y - top - 1) / 7 + .5 * (vnoise(x * .4, y, 5.0, 17 + i) - .5))) / 4
                f[(x, y)] = crest if y == top else mix(body, low, t)


def mist(f):
    """A pale veil at the far trees' feet."""
    for x in range(N):
        for y in range(38, 47):
            f[(x, y)] = mix(f[(x, y)], '#E4DCEC', .75 * smoothstep((y - 37) / 9))


def mound(f, cx, foot, half, high):
    """Snow heaped round a trunk."""
    for x in range(math.floor(cx - half), math.ceil(cx + half) + 1):
        u = (x - cx) / half
        if abs(u) < 1:
            for y in range(round(foot - high * (1 - u * u) ** 1.5), foot + 1):
                if (x, y) in f and f[(x, y)] in (SHADE[0][2], SHADE[0][3], SHADE[0][4], SHADE[1][4]) or abs(u) < .6:
                    put(f, x, y, '#A6BBEC' if half > 5 else '#C6CFEE')


# ---- the fox

INK = {'O': '#FF7018', 'L': '#FFA04A', 'D': '#D04A18', 'W': '#FFF8F0', 'K': '#2C1A38', 'e': '#1E1028', 's': '#FDFDFF', 'S': '#84A0E4'}
UPPER = [".........K.K...",
         ".........O.O...",
         ".LLL.....OOOO..",
         "WWOOO...OOOeOO.",
         "WWOOLLLLOOWWWWK",
         ".WOOOOOOOOWW...",
         "...OOOOOOOW....",
         "...OOOWWOOO...."]
FOX = {
    'trot0': UPPER + ["..OO.D..OOOO...", "..K..D..O..K...", ".K..KK..K......"],
    'trot1': UPPER + ["..OO.D..D.OO...", "..K..D..D...O..", ".K..K..K....K.."],
    'trot2': UPPER + ["....OD..DO.....", "....KK..KK.....", "....K.K..K....."],
    'trot3': UPPER + ["..DD.O..O.DD...", "..D..K..O...D..", ".K..K...K...K.."],
    'stand': UPPER + ["...O.D..O.D....", "...K.K..K.K....", "...K.K..K.K...."],
    'tilt': ["........K......",
             "........OO.K...",
             "........OOOO...",
             ".LLL....OOeOO..",
             "WWOOO..OOOOWOK.",
             "WWOOLLLOOOWWW..",
             ".W.OOOOOOOW....",
             "....OOOWWOOO...",
             "....O.D..O.D...",
             "....K.K..K.K..."],
    'rise': [".........K.K...",
             ".........OOO...",
             "........OOOeO..",
             ".......OOOOWWK.",
             "......LOOOWW...",
             "......OOOWWOK..",
             ".....LOOOWOK...",
             ".WW..OOOOW.....",
             "WWOOOOOOO......",
             ".WOOO.OOO......",
             "......D.O......",
             "......K.K......"],
    'leap': ["......LLL......",
             "....LLOOOOO.K..",
             "..LOOOOOOOOOOK.",
             ".OOOOOWWOOOOOO.",
             "WWO.OO..DWOOeO.",
             "WW.DO..KK.WWOO.",
             "W.K.K.K....WWK.",
             ".K............."],
    'stuck0': [".....K...K.",
               ".....KK..K.",
               "WW...OK..D.",
               "WWL..OO.DD.",
               "OOLL.OO.DD.",
               ".OOO.OOODO.",
               "..OOOOOOOO.",
               "...OOOOOOO.",
               "....OOOOO.."],
    'stuck1': ["..WW..K.K..",
               ".WWWL.K.KK.",
               ".WOOL.OO.D.",
               "..OOL.OO.D.",
               "..OOO.OOOD.",
               "...OOOOOOO.",
               "...OOOOOOO.",
               "...OOOOOOO.",
               "....OOOOO.."],
    'cone': [".........K.K...",
             ".........O.O...",
             ".LLL.....OOOs..",
             "WWOOO...OOOess.",
             "WWOOLLLLOOOOsss",
             ".WOOOOOOOOWWsS.",
             "...OOOOOOOW.S..",
             "...OOOWWOOO....",
             "...O.D..O.D....",
             "...K.K..K.K....",
             "...K.K..K.K...."],
    'up': ["........K....K.",
           "........OO..OO.",
           ".LLL....OOeOOW.",
           "WWOOO...OOOOW..",
           "WWOOLLLLOOWW...",
           ".WOOOOOOOOWW...",
           "...OOOOOOOW....",
           "...OOOWWOOO....",
           "...O.D..O.D....",
           "...K.K..K.K....",
           "...K.K..K.K...."],
    'capped': ["........K..K...",
               "........OOOO...",
               ".LLL....OOOOs..",
               "WWOOO...OOOess.",
               "WWOOLLLLOOOOsss",
               ".WOOOOOOOOWWsS.",
               "...OOOOOOOW.S..",
               "...OOOWWOOO....",
               "...O.D..O.D....",
               "...K.K..K.K....",
               "...K.K..K.K...."],
    'sit': [".....K..K..",
            ".....OOOO..",
            "......OOOO.",
            ".....OOOeOK",
            ".....OOWWW.",
            "....LOOWW..",
            "...LOOOWW..",
            "...OOOOWO..",
            "WLOOOOOOD..",
            "WWOOOKK.KK."],
    'shake0': ["............",
               ".....K..K...",
               "......OOO...",
               "....OOOeOK..",
               ".....OOWWW..",
               "....LOOWW...",
               "...LOOOWW...",
               "...OOOOWO...",
               "WLOOOOOOD...",
               "WWOOOKK.KK.."],
    'shake1': ["............",
               "......K..K..",
               ".......OOO..",
               ".....OOOOeO.",
               "......OOWWK.",
               "....LOOWW...",
               "...LOOOWW...",
               "...OOOOWO...",
               "WLOOOOOOD...",
               "WWOOOKK.KK.."]}

FOOT = 59
# pose by pose: (what, left column, rows off the ground)
STORY = [('trot0', 22, 0), ('trot1', 27, 0), ('trot2', 31, 0), ('stand', 32, 0), ('tilt', 32, 0), ('tilt', 32, 0), ('rise', 33, 1),
         ('leap', 36, 4), ('stuck0', 41, 0), ('stuck1', 41, 0), ('stuck0', 41, 0), ('cone', 33, 0), ('cone', 33, 0), ('capped', 33, 0),
         ('up', 33, 0), ('up', 33, 0), ('sit', 36, 0), ('sit', 36, 0), ('shake0', 36, 0), ('shake1', 36, 0), ('trot1', 38, 0),
         ('trot2', 43, 0), ('trot3', 48, 0), ('trot0', 53, 0), ('trot1', 58, 0), ('trot2', 63, 0),
         ('trot2', -8, 0), ('trot3', -3, 0), ('trot0', 2, 0), ('trot1', 7, 0), ('trot2', 12, 0), ('trot3', 17, 0)]


def fox(f, p):
    what, x, up = STORY[p]
    rows = FOX[what]
    y0 = FOOT - up - len(rows) + 1
    if not what.startswith('stuck'):
        feet = [i for i, ch in enumerate(rows[-1]) if ch != '.'] if not up else [4, 11]
        for i in range(min(feet), max(feet) + 1):
            q = (x + i, FOOT + 1)
            if q in f:
                f[q] = mix(f[q], '#4A62B4', .45)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                put(f, x + i, y0 + j, INK[ch])


# ---- tracks, the hole, the clump

def tracks(f, p):
    """A fox sets its feet in one line: blue prints behind it, which fill in softly from the left once it has gone by."""
    for i, x in enumerate(range(1, N, 4)):
        made = next((q for q in range(26, 58) if STORY[q % POSES][1] + 1 >= x), None)
        if made is None or 38 < x < 51:
            continue
        t, since = (p - 26) % POSES, made - 26               # both counted from the pose the fox comes in
        if t < since:
            continue
        s = 1 - smoothstep((t - 6 - 14 - .2 * x) / 6)        # gone before the fox comes in again
        for xx, c in ((x, '#5470C0'), (x + 1, '#6C88D0')):
            y = FOOT + i % 2
            if (xx, y) in f and s > 0:
                f[(xx, y)] = mix(f[(xx, y)], c, round(6 * s) / 6)


HOLE = [".hhhhhhh.", "hHHHHHHHh", ".hHHHHHh.", "..rrrrr.."]


def hole(f, p):
    """Where the fox went in: a rim of thrown snow while it is there, then a blue hollow that fills in."""
    if p < 8:
        return
    if p <= 10:
        for x in range(38, 54):
            u = (x - 45.5) / 7.6
            if abs(u) < 1:
                top = 60 - round(2.6 * (1 - u * u) ** .6 - 1.2 * noise(x, 3, 5))
                for y in range(top, 61):
                    f[(x, y)] = '#E2EAFF' if y == top else '#B8CAF4'
        return
    s = round(5 * (1 - smoothstep((p - 24) / 7))) / 5
    for j, row in enumerate(HOLE):
        for i, ch in enumerate(row):
            if ch != '.':
                q = (41 + i, 57 + j)
                f[q] = mix(f[q], {'h': '#8AA2E2', 'H': '#6480CC', 'r': '#CEDCFC'}[ch], s)


def spray(f, p):
    """The snow the dive throws up, and what the shake throws off."""
    bits = {8: [(37, 55), (39, 51), (53, 54), (51, 50)], 9: [(36, 57), (55, 57)],
            18: [(38, 48), (39, 47), (49, 49)], 19: [(36, 51), (51, 51), (52, 52), (37, 52)]}
    for x, y in bits.get(p, ()):
        put(f, x, y, '#F2F6FF')
        put(f, x + 1, y, '#D8E4FC')


BRANCH = [(55, 39), (54, 39), (53, 40), (52, 40), (51, 40), (50, 41), (49, 41), (48, 41), (47, 41), (46, 42), (45, 42), (44, 42)]


def branch(f, p):
    """The low branch, its snow, and the clump at its tip, which lets go at pose 12 and gathers again."""
    for x, y in BRANCH:
        put(f, x, y, '#1C2254')
        if x % 3:
            put(f, x, y + 1, '#252A60')
        if x > 47:
            put(f, x, y - 1, '#6086D4')
            if x > 49:
                put(f, x, y - 2, '#92B4F0')
    for x, y in ((43, 43), (42, 43), (45, 43)):
        put(f, x, y, '#1C2254')
    there = 1.0 if p < 12 else round(4 * smoothstep((p - 22) / 8)) / 4
    if there:
        clump(f, 42, 40, there)


CLUMP = {'s': '#FBFCFF', 'S': '#9CB4EC'}


def clump(f, x, y, a=1.0):
    for j, row in enumerate((".ss.", "ssss", "SSSS")):
        for i, ch in enumerate(row):
            if ch != '.':
                q = (x + i, y + j)
                f[q] = mix(f[q], CLUMP[ch], a)


BIRD_C = {'k': '#241A34', 'w': '#FFF8F0', 'b': '#8A6658', 'c': '#D8B49C'}
BIRD = {'left': ["..kk", "kwkb", ".ccb", "..bk"],
        'flick': ["..kk", "kwkk", ".ccb", "..b."],
        'away': ["kk..", "bkwk", "bcc.", "kb.."]}


def bird(f, p):
    what = 'flick' if p in (11, 12) else 'away' if 14 <= p < 22 else 'left'
    pk.sprite(f, 46, 37, BIRD[what], BIRD_C)


def falling(f, p):
    """The clump on its way down, and on the fox's head."""
    if p == 12:
        clump(f, 42, 44)
    if 13 <= p < 18:
        x, y = (42, 47) if p in (14, 15) else (41, 47 + (p > 15))
        for j, row in enumerate((".ss", "sss", ".SS") if p in (14, 15) else (".ss.", "ssss", ".sS.")):
            for i, ch in enumerate(row):
                if ch != '.':
                    put(f, x + i, y + j, CLUMP[ch])


MOTES = {True: [(15, 7, 2), (45, 19, 9), (30, 8, 15), (51, 26, 21), (24, 27, 26)],
         False: [(2, 14, 2), (62, 11, 10), (45, 30, 17), (32, 29, 25), (8, 20, 21)]}


def motes(f, p, art):
    """Frost in the light: each swells once a loop."""
    for x, y, at in MOTES[art]:
        a = round(5 * pk.bump((p - at) / POSES, .32)) / 5
        if a and not (not art and near_calm(x, y)):
            f[(x, y)] = mix(f[(x, y)], '#FFCE4A', a)


def frame(k, art):
    p = pose(k)
    f = {(x, y): pk.stops_colour(SKY, y) for x in range(N) for y in range(N)}
    for i, tree in enumerate(TREES[art]):
        if tree[0] == 2:
            pine(f, tree, p, art, i)
    mist(f)
    ground(f)
    for i, tree in enumerate(TREES[art]):
        if tree[0] == 1:
            pine(f, tree, p, art, i)
            mound(f, tree[1][0] + .5, 49, 4, 1.6)
    for i, tree in enumerate(TREES[art]):
        if tree[0] == 0:
            pine(f, tree, p, art, i)
            mound(f, tree[1][0] + 1.5, tree[1][3] + 2, 7, 3)
    branch(f, p)
    bird(f, p)
    motes(f, p, art)
    tracks(f, p)
    if p > 10:
        hole(f, p)
    fox(f, p)
    if p <= 10:
        hole(f, p)
    spray(f, p)
    falling(f, p)
    return {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'dawn')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'pale dawn': SKY}, background={'gradient': [SKY[0][1], SKY[-1][1]]})
    pk.finish(problems, code)
