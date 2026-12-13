"""rooftop-sax: Rooftop Sax, a saxophonist on a fire escape before a huge low moon (Music I, undated).

The picture. A warm, cratered moon hangs low behind a city of rooftops. On the iron landing of a fire
escape a woman in a wine-red coat and a soft violet hat leans back with a golden horn. To the right is her
own brick house, with one lit window, a geranium in a tin and a cat asleep on the sill; to the left the
neighbours' houses, a water tank and some washing, and behind them three layers of roofs in haze.

The story, once a loop (48 frames at 200 ms):
- she plays with the horn raised against the moon. A gold ribbon of light curls out of it and settles on
  a window, which warms: a child in pyjamas looks out over the sill. A rose ribbon follows, and behind
  the next window an old couple begin to dance; the gold one's end drifts on, and from a third window a
  hand puts a plant out;
- she stops for breath, lowers the horn and opens one eye. A thin teal ribbon comes back from far off
  over the roofs: somebody is answering. She grins and plays on, and gold and teal wind round each other
  before the moon;
- the ribbons fade, the windows go dark one after another, and she is as she was.

How it keeps calm: her poses, her fingers and the dancers change only on a beat of three frames. The
ribbons keep to fixed paths and only grow, glow and fade along them, over six frames or more; windows
warm and dim over five.

The face has the sky alone behind the clock, with the moon below it. In the art version the house
stands higher, the moon is larger, and the landing has its stairs and the landing above it."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import music_kit as mk  # noqa: E402
from music_kit import C, N, rgb, hexc, mix, noise, near_calm, smoothstep, stops_colour, strokes  # noqa: E402

SLUG = 'rooftop-sax'
FRAMES = 48
SPEED = 200
META = {"title": "Rooftop Sax", "category": "creative",
        "description": "Late at night a saxophonist plays on a fire escape before a huge low moon, and her "
                       "ribbons of music warm the neighbours' windows one by one. "
                       "#saxophone #jazz #pixelart"}

# ---- colours

SKY = [(0, '#0B0A22'), (14, '#111238'), (26, '#1B1C56'), (38, '#33307E'), (50, '#5B479C'), (63, '#8A5CA4')]
MOON = ['#FFEAB8', '#FFDDA0', '#FFCC8A', '#F8B47C', '#E89A74']      # lit limb to shaded limb
HAZE = [('#A8709C', '#C88CA4'), ('#80589C', '#A074AC'), ('#5C4690', '#7C60A8')]   # wall, top edge
INK = '#1A0C28'
IRON, IRON_LT, IRON_DK = '#2B2A5E', '#7478B8', '#191840'
BRICK = ['#4A1E3A', '#6C2C40', '#8A3C46', '#A8504E', '#C86C58']
LAMP = ['#FFF0B4', '#FFD472', '#F8AC4C', '#D87C3C']
DARK_GLASS = ['#232660', '#1B1C4C']

P = {
    'k': INK,
    'H': '#6C429C', 'h': '#A070D0', 'G': '#48286C', 'r': '#FFC44C',                # her hat and its band
    'n': '#4A2030', 'N': '#84403C', 'e': '#FFE070',                                                # hair
    'f': '#D88C5C', 'F': '#F4B47C', 's': '#A85C48', 'p': '#E87460', 'm': '#8C2C3C', 'w': '#FFF6E4',
    'W': '#B2203F', 'L': '#E24A5C', 'd': '#7C1638', 'D': '#520E30', 'c': '#FFE0B0',   # the coat
    't': '#3A3C78', 'T': '#282858', 'b': '#7A3C34', 'B': '#4C2230',                # trousers, boots
}
HORN = {'hi': '#FFFBD8', 'lt': '#FFDC58', 'md': '#F4A81C', 'dk': '#B4640C', 'in': '#7A3408'}

# ---- when things happen (frames)


def at(table, k):
    """The value of a {frame: value} table at frame k: each holds until the next."""
    return table[max(f for f in table if f <= k)]


# her pose: (lean back in px at the head, the horn's swing out in degrees, face)
POSE = {0: (3, 40, 'play'), 6: (2, 34, 'play'), 12: (3, 40, 'play'), 18: (1, 27, 'play'), 21: (0, 20, 'breath'),
        24: (0, 20, 'look'), 30: (0, 20, 'grin'), 33: (1, 27, 'play'), 36: (3, 40, 'play'), 42: (2, 34, 'play'),
        45: (3, 40, 'play')}


def rise(k, start, up=6, hold=0, down=6):
    """0..1: up from `start`, held, and down again."""
    t = k - start
    if t < up:
        return smoothstep(t / up)
    return 1 - smoothstep((t - up - hold) / down)


# ---- small tools: a frame is a 64 x 64 x 3 float array

def col(c):
    return np.array(rgb(c), float)


def dot(a, x, y, c, s=1.0):
    if 0 <= x < N and 0 <= y < N and s > 0:
        a[y, x] = a[y, x] * (1 - s) + col(c) * s


def box(a, x0, y0, x1, y1, c, s=1.0):
    for y in range(max(0, y0), min(N - 1, y1) + 1):
        for x in range(max(0, x0), min(N - 1, x1) + 1):
            dot(a, x, y, c(x, y) if callable(c) else c, s)


def sprite(a, x, y, grid, pal=P, s=1.0):
    for j, row in enumerate(grid):
        for i, ch in enumerate(row):
            if ch in pal:
                dot(a, x + i, y + j, pal[ch], s)


def line(x0, y0, x1, y1):
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    return [(int(math.floor(x0 + (x1 - x0) * i / n + .5)), int(math.floor(y0 + (y1 - y0) * i / n + .5))) for i in range(n + 1)]


# ---- the sky, the moon and the roofs

def sky_and_moon(a, art, F):
    mx, my, R = (29, 30, 24) if art else (29, F - 13, 18)
    for y in range(N):
        for x in range(N):
            c = stops_colour(SKY, y)
            d = math.hypot(x - mx, y - my)
            if d > R:
                g = max(0.0, 1 - (d - R) / (17 if art else 13)) ** 1.8
                if not art:
                    g *= smoothstep((y - 25) / 5)       # none of it behind the clock
                c = mix(mix(c, '#5A3CA0', min(1, 1.1 * g)), '#E08CA0', .62 * g * g)
            a[y, x] = col(c)
    if art:
        for x, y in ((14, 3), (3, 4), (45, 3), (36, 2), (24, 1)):
            dot(a, x, y, '#B8B4F0', 0.7)
    seas = [(-.30, -.42, .30, .20), (-.52, -.10, .22, .26), (-.14, -.20, .17, .13), (.18, -.60, .16, .10),
            (-.28, .30, .20, .13), (.50, -.28, .12, .17), (.44, .30, .10, .08)]
    for y in range(N):
        for x in range(N):
            u, v = (x - mx) / R, (y - my) / R
            r = math.hypot(u, v)
            if r > 1 + .1 / R:
                continue
            t = .62 * max(0.0, (u + .62) * .62 + (v + .50) * .72) + .9 * max(0.0, r - .86)
            i = min(len(MOON) - 1, int(t * 3.6))
            c = MOON[i]
            for sx, sy, rx, ry in seas:
                if ((u - sx) / rx) ** 2 + ((v - sy) / ry) ** 2 < .8 + .45 * noise(x // 2 + 3, y // 2 + 5):
                    c = mix(c, '#DC8C74', .38)
                    break
            a[y, x] = col(c)


def roofs(a, art, F):
    """Three layers of the city in haze: plain blocks, tanks on legs, chimneys."""
    far = [(9, 5, 7), (14, 4, 9), (18, 6, 6), (24, 5, 8), (29, 7, 5), (36, 5, 9), (41, 7, 7)]
    mid = [(8, 7, 4), (15, 8, 2), (23, 6, 5), (29, 9, 3), (38, 9, 4)]
    near = [(17, 9, 0), (27, 7, 1), (35, 14, -1)]
    for (wall, top), blocks in zip(HAZE, (far, mid, near)):
        for x, w, h in blocks:
            y = F - h - 2
            box(a, x, y, x + w - 1, N - 1, wall)
            box(a, x, y, x + w - 1, y, top)
    for x, y, (wall, top) in ((15, F - 12, HAZE[0]), (39, F - 11, HAZE[0]), (24, F - 8, HAZE[1])):     # tanks
        sprite(a, x, y - 5, ["..tt..", ".ttww.", "ttwwww", ".twww.", ".twww.", ".w..w."], {'t': top, 'w': wall})
    for x, y in ((30, F - 7), (16, F - 5), (40, F - 7)):
        box(a, x, y, x + 1, y + 2, HAZE[1][0])
    for x, y in ((25, F - 4), (31, F - 2), (41, F - 3), (44, F - 3), (18, F - 4), (37, F - 8), (26, F - 7)):
        dot(a, x, y, '#FFC878', .85)
        dot(a, x, y + 1, '#E89868', .85)


# ---- the houses

def bricks(a, x0, y0, x1, y1, lit, seed=0):
    """A brick wall: lit(x, y) 0..1 picks how warm it is."""
    for y in range(y0, min(N - 1, y1) + 1):
        for x in range(x0, min(N - 1, x1) + 1):
            row = (y - y0) // 2
            joint = (y - y0) % 2 == 1 and (x + (row % 2) * 3 + 60) % 6 == 0
            t = lit(x, y) * 3.0
            h = noise((x + (row % 2) * 3) // 6 + 11 * seed, row) if noise else 0
            t += 0.5 * (h - .5)
            i = max(0, min(4, int(t + .5)))
            c = BRICK[i]
            if (y - y0) % 2 == 1:
                c = mix(c, BRICK[max(0, i - 1)], .55)
            if joint:
                c = BRICK[max(0, i - 1)]
            a[y, x] = col(c)


def washing(a, x, y, items):
    """Clothes on a line: (dx, sprite) hung from row y."""
    pal = {'a': '#48C0BC', 'A': '#90ECDC', 'w': '#F4ECF8', 'W': '#BCB0DC', 'y': '#FFC85C', 'Y': '#D88C3C', 'r': '#F07890', 'R': '#B84070'}
    for dx, grid in items:
        sprite(a, x + dx, y, grid, pal)


SHIRT = ["AA.aa", "AAaaa", "aAaaa", ".Aaa.", ".Aaa."]
SOCK = ["ww", "wW", "wW", "ww", "WWW"]
TOWEL = ["yyY", "yyY", "yyY", "yyY"]
VEST = ["r.r", "rrR", "rrR", "rrR", "RRR"]


def own_house(a, art, F):
    top = -4 if art else 28
    wx, wy = 53, F - 25

    def lit(x, y):
        d = math.hypot(x - wx, (y - wy) * .9)
        return .36 + .55 * max(0.0, 1 - d / 22) + (.30 if x <= 46 else 0)
    bricks(a, 46, top, 63, N - 1, lit, 1)
    if art:                                                     # the landing above, with washing under it
        for x in range(42, 64, 4):
            box(a, x, 0, x, 6, IRON)
        box(a, 40, 6, 63, 6, '#9C98D4')
        box(a, 40, 7, 63, 7, lambda x, y: IRON_DK if x % 3 == 0 else '#4A4A90')
        box(a, 40, 8, 63, 8, IRON_DK)
        box(a, 41, 9, 41, 10, IRON_DK)
        box(a, 41, 10, 63, 10, '#E8D8E8')
        washing(a, 47, 11, [(0, SHIRT), (6, SOCK), (10, VEST), (14, TOWEL)])
    else:                                                       # the cornice under the sky, and washing on the roof
        box(a, 45, 28, 63, 28, '#C88478')
        box(a, 45, 29, 63, 29, '#8C4A58')
        box(a, 46, 30, 63, 30, BRICK[0])
        box(a, 55, 18, 57, 27, lambda x, y: BRICK[3] if x == 55 else BRICK[2] if y % 3 else BRICK[1])
        box(a, 55, 17, 58, 17, '#C88478')
        for x, y in ((58, 20), (59, 20), (60, 21), (61, 21), (62, 21), (63, 21)):
            dot(a, x, y, '#E8D8E8')
        washing(a, 59, 21, [(0, SHIRT)])
    # the lit window, two panes one above the other
    y0 = F - 28
    box(a, 48, y0 - 1, 58, y0 + 8, '#E8B894')
    box(a, 49, y0, 57, y0 + 7, lambda x, y: LAMP[0] if abs(x - 53) + abs(y - y0 - 3) < 4 else LAMP[1])
    box(a, 49, y0, 49, y0 + 7, '#E86C50')                       # curtains
    box(a, 57, y0, 57, y0 + 7, '#E86C50')
    dot(a, 50, y0, '#E86C50')
    dot(a, 56, y0, '#E86C50')
    box(a, 49, y0 + 2, 57, y0 + 2, '#C87C50')
    box(a, 49, y0 + 3, 57, y0 + 7, '#A43C4C')                  # a red curtain behind the cat
    box(a, 47, y0 + 8, 63, y0 + 8, '#F0C8A4')                   # the sill
    box(a, 47, y0 + 9, 63, y0 + 9, '#5A2440')
    sprite(a, 59, y0 + 2, [".rr.", "rRrr", ".grg", ".gg.", "ctcc", ".cc."],
           {'r': '#F0384C', 'R': '#FF8C80', 'g': '#4CA868', 'c': '#9CA8D0', 't': '#D8E0F8'})
    sprite(a, 49, y0 + 3, ["....www..", "w.wwwwoo.", "wwwwwwoos", "kwkwwwwss", "wpwwssssw"],
           {'o': '#F08C3C', 's': '#CCA4B4', 'k': '#4A1820', 'w': '#FFF4E0', 'p': '#F08C94'})
    # the dark window she climbed out of
    box(a, 56, F - 10, 63, F, '#8C6080')
    box(a, 57, F - 9, 63, F - 1, lambda x, y: mix(DARK_GLASS[0], '#5A64B0', .5) if (x + y - F) % 9 in (0, 1) else DARK_GLASS[0])
    box(a, 57, F - 5, 63, F - 5, '#8C6080')


def neighbours(a, art, F):
    """The left-hand houses: the tall one with its tank, the low one beside it."""
    T = F - 32
    # the tank
    sprite(a, 1, T - 12, ["...aa...", "..abbc..", ".abbbcc.", "abbbbccc", ".wWwWww.", ".wWwWww.", ".kkkkkk.", ".wWwWww.",
                          ".wWwWww.", ".wWwWww.", ".l.l..l.", ".l.l..l."],
           {'a': '#8C8CCC', 'b': '#5C5CA4', 'c': '#3C3A7C', 'w': '#5C3A68', 'W': '#805080', 'k': '#33285C', 'l': '#33285C'})
    for y in range(T, N):
        for x in range(0, 11):
            c = '#3A2E6C' if x < 9 else '#5A4488' if x == 9 else '#9C6C98'
            if (y - T) % 4 == 3 and x < 9:
                c = '#33285F'
            a[y, x] = col(c)
    box(a, 0, T, 11, T, '#B07CA0')
    box(a, 0, T + 1, 11, T + 1, '#4A3A7C')
    L = F - 10
    for y in range(L, N):
        for x in range(9, 20):
            a[y, x] = col('#2E2A62' if x < 18 else '#4C4082' if x == 18 else '#7C5C94')
    box(a, 8, L, 20, L, '#9470A4')
    box(a, 9, L + 1, 19, L + 1, '#3C3472')


# ---- the windows that wake up: (x, y) of the glass, 7 wide and 8 high

def glass_places(F):
    return {'couple': (2, F - 28), 'child': (2, F - 14), 'plant': (11, F - 6)}


WAKE = {'child': 12, 'couple': 18, 'plant': 24}
SLEEP = {'child': 38, 'couple': 40, 'plant': 42}


def warm(name, k):
    return smoothstep((k - WAKE[name] + 1) / 5) * (1 - smoothstep((k - SLEEP[name] + 1) / 5))


CHILD = [".......", ".......", "..nnn..", ".nnnnn.", ".nkfkn.", ".pfffp.", ".jfmfj.", "fjjyjjf"]
DANCE = [[".gg.vv.", "ggf.fvv", ".ff.ffv", "bbbffpp", "bbb.ppp", "bbb.ppp", ".bb.ppp", ".bb.ppp"],
         ["gg..vv.", "gff.fvv", "gff.ffv", "bbbffpp", "bbb.ppp", ".bb..pp", ".bbb.pp", ".bb.ppp"]]
# the hand and its plant: (x of the pot, height, is the hand there)
POT = {0: None, 30: (3, 0, True), 33: (1, 1, True), 36: (1, 1, False), 39: (1, 1, True), 42: (3, 0, True), 46: None}
FOLK = {'n': '#7A3C28', 'f': '#E8A070', 'k': '#4A2030', 'p': '#E0607C', 'j': '#3C9CA8', 'y': '#F8F0D0', 'm': '#B04048',
        'g': '#F4F0F4', 'v': '#C4B8DC', 'b': '#4A5CA8'}


def window(a, name, k, F):
    x, y = glass_places(F)[name]
    s = warm(name, k)
    box(a, x - 1, y - 1, x + 7, y + 8, mix('#54488C', '#C87C68', s))
    g = np.zeros((N, N, 3))
    box(g, x, y, x + 6, y + 7, lambda i, j: LAMP[1] if j - y < 5 else LAMP[2])
    if name == 'child' and 18 <= k < 36:                        # up from bed, and back
        sprite(g, x, y, CHILD, FOLK)
    if name == 'couple':
        sprite(g, x, y, DANCE[(k // 6) % 2], FOLK)
    if name == 'plant' and at(POT, k):
        dx, dy, hand = at(POT, k)
        if hand:                                                # a striped sleeve and a hand, from the right
            box(g, x + dx + 3, y + 4 + dy, x + 6, y + 6 + dy, lambda i, j: '#4C8CD0' if i % 2 else '#E8F0FF')
            box(g, x + dx + 2, y + 5 + dy, x + dx + 2, y + 6 + dy, '#A85C48')
        sprite(g, x + dx - 1, y + dy, [".g.g", "gGg.", ".gGg", ".gg.", "rrrr", ".RR.", ".RR."],
               {'g': '#2C9C60', 'G': '#70D880', 'r': '#E0503C', 'R': '#B4343C'})
    for j in range(y, y + 8):
        for i in range(x, x + 7):
            if 0 <= j < N and 0 <= i < N:
                dark = col(DARK_GLASS[0] if (i - x) + (j - y) not in (4, 5) else '#343A7C')
                ember = g[j, i] * np.array([.62, .36, .42]) + np.array([20, 0, 26])        # waking through rose, not grey
                a[j, i] = dark * (1 - 2 * s) + ember * 2 * s if s < .5 else ember * (2 - 2 * s) + g[j, i] * (2 * s - 1)
    if name != 'couple':
        for i in range(x, x + 7):
            if name == 'plant' and s < .5:
                dot(a, i, y + 3, mix('#54488C', '#C87C68', s))
    box(a, x - 1, y + 8, x + 7, y + 8, mix('#8C74B0', '#FFD09C', s))


# ---- the fire escape

def landing(a, art, F):
    L = 20
    for x in range(L, 46, 4):                                   # plain upright bars under one rail
        box(a, x, F - 11, x, F, IRON)
    box(a, L - 1, F - 12, 45, F - 12, IRON_LT)
    box(a, L - 1, F - 11, 45, F - 11, IRON)


def below(a, F):
    """Under the landing in the art version: the house goes on down, and a flight of stairs with it."""
    for y in range(F + 4, N):
        for x in range(20, 46):
            a[y, x] = col(mix('#54408C', '#3C3074', (y - F - 4) / 8))
    for x, w, y in ((20, 7, F + 8), (30, 9, F + 7)):
        box(a, x, y, x + w - 1, N - 1, '#322C68')
        box(a, x, y, x + w - 1, y, '#5C509C')
    for x, y in ((23, F + 10), (32, F + 9)):
        box(a, x, y, x + 1, y + 1, '#FFC878')
    flight(a, 46, F + 6, 36, F + 16)


def platform(a, art, F):
    box(a, 18, F + 1, 63, F + 1, '#9C98D4')
    box(a, 18, F + 2, 63, F + 2, lambda x, y: IRON_DK if x % 3 == 0 else '#4A4A90')
    box(a, 18, F + 3, 63, F + 3, IRON_DK)


def flight(a, x0, y0, x1, y1):
    """Slanting stairs: two stringers and short treads between them."""
    n = abs(x1 - x0)
    for i in range(n + 1):
        x = x0 + i * (1 if x1 > x0 else -1)
        y = round(y0 + (y1 - y0) * i / n)
        dot(a, x, y - 4, IRON_LT)
        if i % 3 == 0:
            box(a, x, y - 3, x, y - 1, IRON)
        dot(a, x, y, IRON_LT if i % 3 else '#A8A8E0')
        dot(a, x, y + 1, IRON_DK)


# ---- the player. (fx, F): the middle of her feet. She faces left, three quarters to us.

HEAD = {
    'play': ["....hHHHHG...",
             "...hHHHHHHG..",
             "...hHHHHHGG..",
             "..rrrrrrrrG..",
             "hhHHHHHHHHGGG",
             "..nfFFFFnNnn.",
             "..fFFFFFfnNnn",
             "..FkkFkkfnnNn",
             "..FFFFFpsnnnn",
             "..mFFFffennNn",
             "...fffss.nnnn",
             "..........nN."],
}
HEAD['breath'] = HEAD['play'][:9] + ["..mmFFffennNn"] + HEAD['play'][10:]
HEAD['look'] = HEAD['play'][:6] + ["..FwkFFFfnNnn", "..FwkFkkfnnNn", "..FFFFFpsnnnn", "..mmFFffennNn"] + HEAD['play'][10:]
HEAD['grin'] = HEAD['play'][:6] + ["..FwkFFFfnNnn", "..FwkFkkfnnNn", "..FFFFppsnnnn", "..wwwmffennNn", "...mmfss.nnnn", "..........nN."]
COAT = ["....WccWW....",
        "...LWWcWWd...",
        "..LWWWWWWWd..",
        "..LWWWWWWWd..",
        "..LWWWWWWdd..",
        "...LWWWWWd...",
        "...LWWWWdd...",
        "...DDDeDDD...",
        "...LWWDWWd...",
        "..LWWWDWWdd..",
        "..LWWWDWWWd..",
        "..LWWdDWWWdd.",
        ".LWWWdDWWWWd.",
        ".LWWdd.DWWWdd",
        ".DDDD...DDDDD"]
LEGS = ["...tT...tT...",
        "...tT...tT...",
        "...tT...tT...",
        ".bbbB.bbbB..."]


def person(k, art, F):
    """Her pixels this frame, {(x, y): colour}, and the middle of the horn's mouth."""
    lean, swing, face = at(POSE, k)
    fx = 36
    px = {}

    def put(x, y, c):
        px[(int(x), int(y))] = c

    def shear(y):                       # px back (right) at height y over her feet
        return int(math.floor(lean * min(1.0, max(0, F - y - 4) / 14) + .5))

    def lay(x, y, grid, follow=True):
        for j, row in enumerate(grid):
            for i, ch in enumerate(row):
                if ch in P:
                    put(x + i + (shear(y + j) if follow else 0), y + j, P[ch])

    def outlined(draw):
        """Draw a part with a dark edge round it."""
        nonlocal px
        old, px = px, {}
        draw()
        part, px = px, old
        for (x, y) in part:
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q not in part:
                    px[q] = INK
        px.update(part)

    hx, hy = fx - 7 + lean, F - 29
    outlined(lambda: (lay(fx - 6, F - 3, LEGS), lay(fx - 6, F - 18, COAT)))
    outlined(lambda: lay(hx, hy, HEAD[face], follow=False))

    # the horn: neck, body, bow and bell along one bent line, widening all the way
    away = 1 if face in ('breath', 'look', 'grin') else 0
    mx, my = hx + 1 - away, hy + 9 + 2 * away
    t = math.radians(swing)
    d = np.array([-math.sin(t), math.cos(t)])                   # down the body
    u = math.radians(swing - 64)                                # up the bell
    e = np.array([math.sin(u), -math.cos(u)])
    q = np.array([-math.cos(t), -math.sin(t)])                  # from the body towards the bell
    p0 = np.array([mx, my], float)
    p1 = p0 + np.array([-3.2, -.6])
    p2 = p1 + d * 11.5
    path = [(p0, .8), (p1, .9), (p1 + d * 3, 1.1), (p1 + d * 7, 1.3), (p2, 1.5)]
    c0 = p2 + q * 2.7
    for i in range(1, 6):
        r = math.pi * i / 6
        path.append((c0 - q * 2.7 * math.cos(r) + d * 2.1 * math.sin(r), 1.5))
    b0 = c0 + q * 2.7
    path += [(b0 + e * 2, 1.6), (b0 + e * 4, 2.1), (b0 + e * 5.6, 2.8), (b0 + e * 6.6, 3.5)]
    segs = []
    for (a_, r0), (b_, r1) in zip(path, path[1:]):
        for i in range(3):
            m0, m1 = a_ + (b_ - a_) * i / 3, a_ + (b_ - a_) * (i + 1) / 3
            segs.append((*m0, *m1, r0 + (r1 - r0) * (i + .5) / 3))
    mouth = b0 + e * 7.4
    cov = {p for p, c in strokes(segs, 6).items()
           if c > .46 and (p[0] - mouth[0]) * e[0] + (p[1] - mouth[1]) * e[1] < -.2}

    def horn():
        for (x, y) in cov:
            up = (x - 1, y) not in cov or (x, y - 1) not in cov
            dn = (x + 1, y) not in cov or (x, y + 1) not in cov
            put(x, y, HORN['lt'] if up else HORN['dk'] if dn else HORN['md'])

    press = (k // 3) % 2 if face == 'play' else 0
    sh = shear(F - 15)

    def whole(p):
        return int(math.floor(p[0] + .5)), int(math.floor(p[1] + .5))

    def arm(joints):
        """A sleeve along its joints with a cuff at the wrist."""
        def sleeve():
            for (x0, y0), (x1, y1) in zip(joints, joints[1:]):
                for x, y in line(x0, y0, x1, y1):
                    for j, c in ((1, 'd'), (0, 'W'), (-1, 'L')):
                        if j != 1 or (x, y + 1) not in px:
                            put(x, y + j, P[c])
            x, y = joints[-1]
            for j in (-1, 0, 1):
                put(x, y + j, P['c'])
        outlined(sleeve)

    hi, lo = p1 + d * 3.6, p1 + d * 9
    x1, y1 = whole(hi - q * 2.2)
    x2, y2 = whole(lo - q * 2.4)
    arm([(fx - 2 + sh, F - 15), (x1 + 2, y1 + 1)])
    outlined(horn)
    side = np.array([-e[1], e[0]])
    for i in np.arange(-3.2, 3.3, .5):                          # the bell's rim and its dark throat
        put(*whole(mouth - e * .7 + side * i), HORN['hi'] if abs(i) > 1.6 else HORN['in'])
    for s in (4.0, 6.0, 8.0):                                   # keys
        put(*whole(p1 + d * s + q * .5), HORN['hi'])
    arm([(fx + 3 + sh, F - 14), (fx + 2 + sh, F - 10), (x2 + 2, y2)])
    for (x, y), up in (((x1, y1), press), ((x2, y2), 1 - press)):
        outlined(lambda: lay(x - 1, y - 1, ["FF", "Ff", "fs"], follow=False))
        for j in (0, 1):                                        # fingers over the keys: they rise and press
            put(x - 2 - (j == up), y - 1 + j, P['F'])
    return px, (float(mouth[0]), float(mouth[1]))


# ---- ribbons of light

TONE = {'gold': ('#FFF4B8', '#FFA81C', '#F07014'), 'rose': ('#FFE4EC', '#FF6A98', '#D03C80'),
        'teal': ('#E0FFF8', '#34D4CC', '#1888B0')}


SUB = [(i / 4 - .375, j / 4 - .375) for i in range(4) for j in range(4)]


def spline(pts, n=110):
    """A smooth curve through pts."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    m = len(pts) - 1
    for i in range(n + 1):
        g = min(m - 1e-6, m * i / n)
        j, t = int(g), g - int(g)
        a, b, c, d = p[j], p[j + 1], p[j + 2], p[j + 3]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


def ribbon(a, art, path, tone, head, tail, width=1.6, turns=2.0):
    """A silk band of light along path, lit between tail and head (0..1 along it, soft at both
    ends). It turns over as it goes, so it is wide, then narrow, and its two faces differ."""
    core, mid, edge = (col(c) for c in TONE[tone])
    n = len(path)
    for y in range(N):
        for x in range(N):
            if not art and y < 29 and 9 <= x <= 55:
                continue
            if np.hypot(path[:, 0] - x, path[:, 1] - y).min() > 4.5:
                continue
            total, light = 0.0, np.zeros(3)
            for ox, oy in SUB:
                dd = np.hypot(path[:, 0] - x - ox, path[:, 1] - y - oy)
                i = int(dd.argmin())
                s = i / (n - 1)
                on = smoothstep((head - s) / .25) * smoothstep((s - tail) / .25)
                turn = math.cos(math.pi * turns * s)
                w = width * (.55 + .6 * abs(turn)) * min(1, .45 + 3 * s)
                z = dd[i] / w
                if on <= 0 or z > 1.9:
                    continue
                face = mid * smoothstep(turn + .5) + (mid * .6 + edge * .4) * (1 - smoothstep(turn + .5))
                c = face + (core - face) * max(0, 1 - 1.3 * z) * .75 if z <= 1 else edge
                al = on * (.94 if z <= 1 else .5 * (1.9 - z) / .9) / len(SUB)
                total += al
                light += c * al
            a[y, x] = a[y, x] * (1 - total) + light


def braid(p0, p1, amp, cycles, phase):
    """A wave along the line p0-p1: two of them in opposite phase wind round each other."""
    (x0, y0), (x1, y1) = p0, p1
    ln = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / ln, (x1 - x0) / ln
    return [(x0 + (x1 - x0) * t + nx * amp * math.sin(2 * math.pi * cycles * t + phase),
             y0 + (y1 - y0) * t + ny * amp * math.sin(2 * math.pi * cycles * t + phase)) for t in (i / 12 for i in range(13))]


def ribbons(a, k, art, F, mouth):
    W = glass_places(F)
    mx, my = mouth
    child, couple, plant = ((x + 5, y + 2) for x, y in (W['child'], W['couple'], W['plant']))
    if art:
        gold = [(mx, my), (25, 22), (34, 20), (39, 12), (31, 6), (21, 8), (13, 15), (13, 27), child]
        rose = [(mx, my), (24, 25), (30, 19), (25, 12), (17, 13), (12, 19), couple]
        g2 = [(mx, my), (16, 22)] + braid((19, 17), (46, 7), 3.6, 1, 0)[1:]
        teal = [(45, F - 9), (43, F - 17), (46, F - 25), (44, F - 33), (47, 13)] + braid((46, 7), (19, 17), 3.6, 1, math.pi)[1:] + [(13, 22)]
    else:
        gold = [(mx, my), (20, 31), (14, 32), (12, 38), (11, 43), child]
        rose = [(mx, my), (24, 38), (29, 34), (25, 30), (18, 32), (13, 30), couple]
        g2 = [(mx, my), (20, 31), (25, 35), (30, 30), (36, 29)]
        teal = [(45, F - 9), (44, F - 18), (45, F - 26), (36, 30), (30, 35), (25, 30), (19, 34), (12, 31), (10, 40)]
    low = [(mx, my), (mx - 4, my + 5), (13, F - 13), plant]

    def go(start, up, off, down):
        return 1.3 * smoothstep((k - start) / up), 1.25 * smoothstep((k - off) / down) - .25
    ribbon(a, art, spline(rose), 'rose', *go(9, 12, 13, 13), 1.7)
    ribbon(a, art, spline(gold), 'gold', *go(2, 12, 6, 13), 1.8, 3)
    ribbon(a, art, spline(low), 'gold', *go(15, 11, 19, 11), 1.3, 1)
    ribbon(a, art, spline(teal), 'teal', *go(23, 12, 38, 9), 1.0, 3)
    ribbon(a, art, spline(g2), 'gold', *go(31, 8, 38, 9), 1.4)


# ---- all together

def compose(art):
    F = 52 if art else 59
    still = np.zeros((N, N, 3))
    sky_and_moon(still, art, F)
    roofs(still, art, F)
    neighbours(still, art, F)
    own_house(still, art, F)
    flight(still, 47, F, 63, F - 16)
    landing(still, art, F)
    platform(still, art, F)
    if art:
        below(still, F)
    _, mouth = person(0, art, F)
    out = []
    for k in range(FRAMES):
        a = still.copy()
        for name in WAKE:
            window(a, name, k, F)
        px, _ = person(k, art, F)
        ribbons(a, k, art, F, mouth)
        for (x, y), c in px.items():
            dot(a, x, y, c)
        out.append(a)
    return out


def paint(v):
    """Print the frames: what never changes goes into the backdrop, the rest into one layer."""
    frames = compose(v.art)
    a = np.stack(frames)
    q = np.clip(np.round(a / 3) * 3, 0, 255)
    moving = [dict() for _ in frames]
    for y in range(N):
        for x in range(N):
            cs = [hexc(q[k, y, x]) for k in range(FRAMES)]
            v.back.put(x, y, C(cs[0]))
            if len(set(cs)) > 1:
                assert v.art or not (10 <= x <= 54 and y < 28), f'{x, y} changes beside the clock'
                for k, c in enumerate(cs):
                    moving[k][(x, y)] = c
    v.anim('night', moving, role='light', lit=False)


if __name__ == '__main__':
    _, problems, code = mk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, background=SKY[0][1],
                                 keep=[stops_colour(SKY, y) for y in range(0, 30)])
    mk.paint_kit.finish(problems, code)
