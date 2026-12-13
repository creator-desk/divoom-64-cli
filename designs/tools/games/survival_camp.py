"""survival-camp: Survival Camp, a night in a survival game of our own (Games II, undated).

The picture. One small round island of firelight in a deep, strange forest. Inside it everything is cosy and
handmade: a lean-to of poles and big leaves with a patched sack in it, a pot on a bent stick over a ring of
stones, a fish and a sock on a drying line, a basket of berries, and a stump with a small hatchet. The
survivor has a patched poncho and a leaf in the hair. Outside stand twisted trunks in indigo and plum, with
pale mushrooms, and eyes.

The story, once a loop (48 frames at 200 ms):
- the survivor stirs the pot. A pair of eyes opens in the dark, then another, then five. The spoon stops
  in the air, and the eyes blink in turn;
- the fire sinks, the circle of light draws in, and the eyes come closer. The survivor takes the hatchet,
  looks at the last log, at the eyes and at the pot, shrugs, and lays the log on the fire;
- the light swells and shows who was there: a round owlish one, a long-necked one, and a tiny one with the
  biggest eyes, each with a bowl held out. The survivor laughs and ladles soup;
- the tiny one has rolled a new log in for payment. They back away with full bowls, their eyes close one
  pair after another, and the survivor stirs on.

How the light works: everything is painted once in its own colours, and each frame grades it by its distance
from the fire, in steps from firelight through plum to the forest's indigo. Nothing is blacked out, so a
pixel falls and rises once a loop. Figures move on a shared beat of three frames, and the fire changes its
shape on the same beat.

The face keeps the clock on plain dark night with a trunk in each side column; the art version has the tall
trunks all round the glow, eyes high among them, and three little pictures of our own for how the survivor
fares: a berry, a drop and a flame, which fill and empty."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import games_kit as gk  # noqa: E402
from games_kit import C, N, mix, rgb, hexc, noise, near_calm  # noqa: E402

SLUG = 'survival-camp'
FRAMES = 48
SPEED = 200
META = {"title": "Survival Camp", "category": "creative",
        "description": "A small camp in a dark forest: eyes open all round, the fire sinks, and the last log shows "
                       "three shy guests with soup bowls. #survivalgame #retrogaming #pixelart"}

# ---- colours

# the forest's air and its floor, each a ramp from the dark to the firelight
AIR = ['#0D0B2A', '#1C1240', '#321A4C', '#4E2452', '#78344E', '#9C4A4A', '#BE6846']
FLOOR = ['#141036', '#241848', '#42234E', '#68304A', '#90443E', '#B86438', '#D88A3E']
STEPS = 6
INK = '#1A0C22'
PAL = {
    'k': INK, 'w': '#FFFFFF', 'x': '#FFF0D0',
    'h': '#C2401E', 'H': '#F57A2C', 'q': '#85261E', 'f': '#E8A068', 'F': '#FFC890', 's': '#B86840', 'm': '#8C2430',  # survivor
    'P': '#F07860', 'T': '#4CE0C8', 't': '#1CAAA4', 'D': '#127080', 'o': '#FFB428', 'p': '#F0508C', 'c': '#FFE8B4',
    'b': '#70402C', 'B': '#9C6038', 'g': '#4CC83C', 'G': '#B0F04C', 'd': '#1C7440', 'e': '#2E9C40',
    'r': '#E83050', 'R': '#FF8088', 'n': '#7A3CB0', 'N': '#B070E8',                                                  # berries
    'l': '#C07A3C', 'L': '#EFB060', 'j': '#7C4424', 'J': '#54301E',                                                  # wood
    'i': '#3C4068', 'I': '#7078A8', 'a': '#262444', 'A': '#B8C4E8',                                                  # iron
    'z': '#9CC8D8', 'Z': '#E0F8FF', 'y': '#5888A8',                                                                  # fish
    'u': '#FF9440', 'U': '#FFC860',                                                                                  # soup
    'C': '#8C5CC8', 'E': '#B88CF0', 'K': '#5C3890', 'M': '#F0DCFF',                                                  # the owlish one
    'O': '#48A878', 'Q': '#88DC98', 'S': '#28705C', 'W': '#E8F8B8',                                                  # the long-necked one
    'X': '#3C78D0', 'Y': '#68B0F8', 'v': '#F0A050', 'V': '#FF88A8',                                                  # the tiny one
}

# ---- when things happen (frames)

OPEN = {'long': 2, 'owl': 4, 'tiny': 6, 'left': 7, 'top': 7, 'right': 8, 'high': 9}
BLINK = {'long': 11, 'left': 13, 'owl': 14, 'tiny': 17, 'high': 18, 'right': 20, 'top': 22}
CLOSE = {'high': 34, 'left': 35, 'top': 37, 'right': 39, 'long': 44, 'owl': 45, 'tiny': 46}
SINK, LOW, FEED, FULL = 8, 19, 27, 37                          # the fire sinks, is low, is fed, is bright again
REVEAL, HOME, DARK = 27, 41, 45                                # the guests show, turn back, and are gone
SERVED = {'long': 37, 'tiny': 39, 'owl': 40}

def at(table, k):
    return table[max(f for f in table if f <= k)]


def ease(a):
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)


def fire(k):
    """How high the fire is: 1 bright, 0 at its lowest."""
    if k < FEED:
        return 1 - ease((k - SINK) / (LOW - SINK))
    return ease((k - FEED) / (FULL - FEED))


def rows(f, x0, y0, art, flip=False):
    w = max(len(r) for r in art)
    for j, row in enumerate(art):
        for i, ch in enumerate(row):
            if ch not in '. ':
                f[(x0 + (w - 1 - i if flip else i), y0 + j)] = PAL[ch]


def outline(px, colour=INK):
    edge = {(x + a, y + b) for x, y in px for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))}
    return {**{q: colour for q in edge}, **px}


# ---- the forest

BARK = ['#1C164C', '#2E2668', '#443284', '#6A4AA0']            # indigo
PLUM = ['#2C1650', '#48206A', '#683280', '#964C98']            # and plum


def trunk(f, path, tones, twist=1.0, roots=3):
    """A twisted trunk: path of (y, centre, half width) from its top to its foot, with grooves that wind round it."""
    y0, y1 = path[0][0], path[-1][0]
    for y in range(max(0, y0), min(N, y1 + 1)):
        for (a, ca, wa), (b, cb, wb) in zip(path, path[1:]):
            if a <= y <= b:
                u = (y - a) / (b - a)
                u = u * u * (3 - 2 * u)
                c, w = ca + (cb - ca) * u, wa + (wb - wa) * u
        if y > y1 - roots:
            w += (y - y1 + roots) * 0.9
        for x in range(math.floor(c - w), math.ceil(c + w) + 1):
            s = (x - c) / w
            if abs(s) > 1:
                continue
            g = (y * 0.16 * twist + math.asin(s) / math.pi * 1.1) % 1.0
            t = 0 if g < 0.16 else 3 if g < 0.32 else 2 if g < 0.66 else 1
            if abs(s) > 0.82:
                t = max(0, t - 1)
            f[(x, y)] = tones[t]


def curl(f, pts, tones):
    """A bare branch that ends in a curl: the pixels along a line of points, its upper side lighter."""
    px = set()
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        m = max(abs(bx - ax), abs(by - ay), 1)
        for i in range(m + 1):
            px.add((round(ax + (bx - ax) * i / m), round(ay + (by - ay) * i / m)))
    for q in px:
        f[q] = tones[2]


def forest(art):
    """The dark: air, trunks and what grows on them. Air and floor are ramps, as (name, offset)."""
    f = {}
    for y in range(N):
        for x in range(N):
            edge = 45 + round(1.3 * noise(x // 2, 3, 8))
            speck = noise(x // 2, y, 21)
            f[(x, y)] = ('air', 0) if y < edge else ('floor', (-1 if speck > 0.86 else 0) - (y < edge + 2))
    if art:
        for path in ([(0, 13, 1.4), (20, 15, 1.2), (44, 14, 1.8)], [(0, 25, 1.3), (22, 23, 1.1), (44, 25, 1.7)],
                     [(0, 37, 1.2), (18, 39, 1.1), (44, 37, 1.6)], [(0, 51, 1.5), (24, 49, 1.2), (44, 51, 1.8)]):
            trunk(f, path, ['#130F36', '#181240', '#1E164A', '#1E164A'], 0.8)
        trunk(f, [(0, 19, 2.0), (12, 17, 2.4), (28, 20, 2.0), (45, 18, 3.0)], BARK, 1.1)
        trunk(f, [(0, 45, 2.6), (14, 47, 2.0), (30, 44, 2.2), (45, 46, 3.0)], PLUM, -1.1)
        curl(f, [(20, 18), (24, 14), (28, 13), (30, 15), (29, 17), (27, 17)], BARK)
        curl(f, [(44, 24), (40, 21), (37, 21), (36, 23), (38, 24)], PLUM)
        curl(f, [(46, 8), (42, 5), (39, 6), (39, 8), (41, 8)], PLUM)
    else:
        for x in range(N):                                # the far thicket, low under the date
            top = 30 + round(1.4 * math.sin(x * 0.55) + 1.2 * math.sin(x * 0.23 + 2))
            for y in range(top, 45):
                f[(x, y)] = ('air', -0.6)
        for c, w in ((26, 1.2), (36, 1.0), (46, 1.5)):
            trunk(f, [(29, c, w), (36, c + 1, w * 0.8), (44, c, w + 0.5)], ['#130F36', '#181240', '#1E164A', '#1E164A'])
    for x in range(N):                                    # bushes between the trees, against the glow
        top = 41 + round(2.2 * math.sin(x * 0.7 + 1) + 1.5 * math.sin(x * 0.31))
        for y in range(top, 46):
            if isinstance(f[(x, y)], tuple) and f[(x, y)][0] == 'air':
                f[(x, y)] = ('air', -1 if y > top else -0.5)
    trunk(f, [(0, 5, 2.6), (10, 2.5, 3.0), (22, 5, 2.6), (34, 3, 3.2), (48, 4, 4.4)], PLUM, 1.0)
    trunk(f, [(0, 59, 2.8), (12, 61.5, 2.6), (24, 59.5, 2.8), (36, 61, 3.0), (49, 60, 4.2)], BARK, -1.0)
    curl(f, [(5, 17), (8, 14), (9, 12), (8, 10), (7, 11)], PLUM)
    curl(f, [(59, 8), (56, 6), (55, 4), (56, 2), (57, 3)], BARK)
    return f


CAP = {'a': '#8C90D8', 'b': '#C8CCFF', 'c': '#F0F0FF', 's': '#A8A0D0', 't': '#6C6498'}


def mushroom(f, x, y, art):
    for j, row in enumerate(art):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(x + i, y + j)] = CAP[ch]


TALL = ["..bb..", ".bccb.", "bcbbba", "aaaaaa", "..st..", "..st..", "..st.."]
SMALL = [".bb.", "bcba", ".st.", ".st."]
SHELF = ["bccb", "abba"]


def toadstools(f, art):
    mushroom(f, 0, 55, TALL)
    mushroom(f, 6, 60, SMALL)
    mushroom(f, 60, 60, SMALL)
    mushroom(f, 1, 25, SHELF)
    mushroom(f, 59, 17, SHELF)


FERN = {'g': '#3C9048', 'G': '#7CC850', 'd': '#1E5848'}


def undergrowth(f):
    """Grass and ferns where the floor meets the trees, and some on the floor."""
    for x, y, art in ((26, 41, ["..G..", "g.g.G", ".ggg.", "..d.."]), (36, 42, [".G..g", "g.g.G", ".ggd."]),
                      (52, 43, ["G..g.", ".gG.g", ".dgg."]), (19, 56, [".G.g", "g.g.", ".dg."]), (44, 60, ["G.g", ".gd"]),
                      (30, 43, ["g.G", ".gd"])):
        for j, row in enumerate(art):
            for i, ch in enumerate(row):
                if ch != '.':
                    f[(x + i, y + j)] = FERN[ch]


# ---- the camp

LEANTO = [
    "...............jL...",
    "..............GejL..",
    ".............GeeLl..",
    "............Gegdllj.",
    "...........GggedlLj.",
    "..........GeggdJljJ.",
    ".........GgeedGJlj..",
    "........GeggdGeJlj..",
    ".......GggedGgdJlj..",
    "......GegedGgeJJlj..",
    ".....GggdGeggdJJlj..",
    "....GeggGggedJJJlj..",
    "...GggedeggdJJJJlj..",
    "..GegedGggeJJJJJlj..",
    ".GgggdGeggdJJJJJlj..",
    ".eggdGggedJJJJJJlj..",
    "GeedGeggdJJJJJJJlj..",
    "edd.egddJJJJJJJJlj..",
    "d..GeedJJJJJJJJJlj..",
    "...dddJJJJJJJJJJlj..",
]
SACK = ["..kk...",
        ".kLlk..",
        ".kllk..",
        "kLlllk.",
        "kLppljk",
        "kLppljk",
        "klllljk",
        ".kkkkk."]
POT = ["kkkkkkkkkkk",
       "kAUUuuuuUAk",
       "kIuuuuuuuik",
       "kIiiiiiiaak",
       "kIIiiiiiaak",
       ".kIiiiiaak.",
       "..kkkkkkk.."]
STUMP = [".kkkkkkkk.",
         "kLLxLLLLlk",
         "kLxLLxLLlk",
         "kkllllllkk",
         "klLjljljJk",
         "klLjljljJk",
         "klLjljljJk",
         "klljljljJJk",
         "kkkkkkkkkkk"]
HATCHET = [".....kkk",
           ".kkkkxLk",
           "kZAkxLk.",
           "kZAAILk.",
           "kZAIIk..",
           ".kAIk...",
           "..kk...."]
BASKET = ["..kRrkNnk.",
          ".kRrnNrRrk",
          "kNnRrrNnrk",
          "kLlLlLlLlk",
          "kjLjLjLjLk",
          ".kLlLlLlk.",
          ".kjLjLjLk.",
          "..kkkkkk.."]
LOG = [".kkkkkkkkk.",
       "kxLklLllLlk",
       "kLxkljllljk",
       "kxLkjjljjjk",
       ".kkkkkkkkk."]
FISH = ["..zz.",
        ".zZky",
        ".zZZy",
        "yzZZy",
        ".zZzy",
        "..zz.",
        ".zZz.",
        "zZ.Zy"]
SOCK = ["xxx", "RrR", "xxx", "RrRr", ".xxx"]


def line(x):
    """The drying line's height at column x: tied to the lean-to and the right-hand trunk, with a sag."""
    return round(30 + 2.4 * (1 - ((x - 38) / 20) ** 2))


def camp(f):
    """What stands in the light and never moves."""
    for j, row in enumerate(LEANTO):
        for i, ch in enumerate(row):
            if ch == 'J':
                f[(1 + i, 30 + j)] = '#5A2C34' if j < 14 else '#7A3C34'
            elif ch != '.':
                f[(1 + i, 30 + j)] = PAL[ch]
    for x in range(7, 16):                                # a bed of leaves
        f[(x, 49)] = PAL['e' if x % 3 else 'G']
        f[(x, 50)] = PAL['d']
    rows(f, 9, 41, SACK)
    for x in range(18, 59):
        f[(x, line(x))] = '#E0B080'
    px = {}
    rows(px, 42, line(44) + 1, FISH)
    f.update(outline(px))
    px = {}
    rows(px, 54, line(55) + 1, SOCK)
    f.update(outline(px))
    stick = [(24, y) for y in range(40, 55)]
    stick += [(24, 39), (25, 38), (25, 37), (26, 36), (27, 35), (28, 35), (29, 34), (30, 34), (31, 35)]
    for x, y in stick:
        f[(x, y)] = PAL['L']
        if y > 36:
            f[(x - 1, y)] = PAL['j']
    for x, y in ((31, 36), (30, 37), (32, 37), (29, 38), (33, 38), (28, 39), (34, 39)):
        f[(x, y)] = PAL['I']
    rows(f, 54, 50, STUMP)
    rows(f, 50, 56, BASKET)


STONES = [(22, 52, 5), (21, 55, 5), (25, 57, 5), (30, 58, 5), (35, 57, 5), (38, 55, 5), (37, 52, 5)]


def stones(f, front):
    for x, y, w in STONES:
        if (y > 54) == front:
            px = {}
            for i in range(w):
                for j in range(3):
                    if not (j == 0 and i in (0, w - 1)):
                        px[(x + i, y + j)] = '#B8A0B8' if j == 0 else '#7C6C94' if i < w - 1 and j == 1 else '#54486C'
            f.update(outline(px))


# ---- the fire

FLAME = ['#E0401C', '#FF8420', '#FFC43C', '#FFF4B8']


def flames(own, k):
    """Tongues of fire over the embers. Their shape changes on the beat and their height with the fire."""
    b = k // 3
    lv = fire(k)
    sway = (0, 1, 0, -1)[b % 4]
    for x in range(25, 38):
        for y in range(54, 57):
            if abs(x - 31) + (y - 54) * 1.5 < 7:
                own[(x, y)] = '#FF9C30' if (x + y * 2) % 5 == 0 else '#C83C20' if (x + y) % 3 else '#7C2028'
    high = 3.0 + 7.0 * lv
    tongues = [(31 + 0.4 * sway, high, 5.2),
               (27 - 0.3 * sway, high * (0.50 + 0.10 * (b % 2)), 2.6),
               (35 - 0.3 * sway, high * (0.64 - 0.10 * (b % 2)), 2.6)]
    for c, s, t in zip(FLAME, (1.0, 0.74, 0.50, 0.28), (1.0, 0.78, 0.56, 0.32)):
        for x in range(22, 41):
            for y in range(40, 56):
                for cx, h, w in tongues:
                    u = (55.6 - y) / (h * s + 0.5)
                    if 0 <= u <= 1:
                        mid = cx + sway * 1.2 * u * u
                        if abs(x - mid) <= w * t * math.sqrt(1 - u) * (1 - 0.35 * u):
                            own[(x, y)] = c


def firewood(f):
    """The sticks that smoulder in the ring."""
    for x in range(25, 38):
        y = 55 - (x % 13 > 8)
        f[(x, y)] = PAL['j']
        f[(x, y + 1)] = INK


# ---- the survivor

HEAD = ["......GG....",
        ".....gGg....",
        "...kkkgkkk..",
        "..kHHHhhhhk.",
        ".kHHhhhhhhqk",
        ".kHhHfhfhhqk",
        ".khfFFfffhqk",
        ".kffffffffqk",
        ".kffffffffhk",
        ".kPffffffPk.",
        "..kffffffsk.",
        "...kccccck.."]
BODY = ["..kTTTtttDk.",
        ".kTTootttDk.",
        ".kTtoottpDDk",
        "kTtttttppDDk",
        "kcDcDcDcDcDk",
        ".kkLlkkLlkk.",
        "..kBBkkBBkk."]
SX, SY = 42, 38
# the face: eyes ('left', 'right', 'down', 'log', 'wide', 'glad') and mouth
FACES = {0: ('pot', 'smile'), 6: ('wide', 'oh'), 10: ('wideleft', 'oh'), 14: ('wideright', 'flat'),
         18: ('log', 'flat'), 20: ('wideleft', 'oh'), 22: ('pot', 'flat'), 24: ('shut', 'smile'), 26: ('log', 'smile'),
         30: ('wide', 'oh'), 33: ('shut', 'laugh'), 36: ('pot', 'smile'), 40: ('right', 'smile'), 42: ('pot', 'smile')}
# what the arms do
POSE = {0: 'stir0', 3: 'stir1', 6: 'up', 15: 'reach', 17: 'axe', 24: 'shrug', 26: 'log', 28: 'place',
        30: 'rest', 33: 'up', 36: 'serveL', 38: 'serveF', 40: 'serveR', 42: 'stir0', 45: 'stir1'}


def face(f, x, y, look, mouth):
    k, w = INK, '#FFFFFF'
    ex = {'pot': (3, 6), 'log': (3, 6)}.get(look, (5, 8))
    if look.startswith('wide'):
        side = {'wide': None, 'wideleft': 0, 'wideright': 1}[look]
        for e in (3, 6):
            for j in (6, 7, 8):
                f[(x + e, y + j)] = f[(x + e + 1, y + j)] = w
            p = e + (side if side is not None else 0 if e == 6 else 1)
            f[(x + p, y + 7)] = f[(x + p, y + 8)] = k
    elif look == 'shut':
        for e in (2, 6):
            f[(x + e, y + 8)] = f[(x + e + 1, y + 7)] = f[(x + e + 2, y + 8)] = k
    else:
        for e in ex:
            d = 1 if look == 'log' else 0
            f[(x + e, y + 7 + d)] = k
            f[(x + e, y + 8)] = k
            if look == 'log':
                f[(x + e, y + 7)] = PAL['s']
    if mouth == 'smile':
        f[(x + 4, y + 10)] = f[(x + 5, y + 10)] = PAL['m']
    elif mouth == 'flat':
        f[(x + 4, y + 10)] = f[(x + 5, y + 10)] = f[(x + 6, y + 10)] = PAL['s']
    elif mouth == 'oh':
        f[(x + 5, y + 10)] = f[(x + 5, y + 9)] = PAL['m']
    elif mouth == 'laugh':
        for i in (4, 5, 6):
            f[(x + i, y + 9)] = PAL['m']
        f[(x + 5, y + 10)] = PAL['R']
        f[(x + 4, y + 10)] = f[(x + 6, y + 10)] = PAL['m']


def segment(ax, ay, bx, by):
    m = max(abs(bx - ax), abs(by - ay), 1)
    return [(round(ax + (bx - ax) * i / m), round(ay + (by - ay) * i / m)) for i in range(m + 1)]


def arm(f, a, b, hand=True):
    """A sleeve from the shoulder a to the hand at b."""
    px = {}
    pts = segment(*a, *b)
    for i, (x, y) in enumerate(pts):
        c = PAL['T'] if i < len(pts) * 0.55 else PAL['f']
        px[(x, y)] = c
        px[(x, y + 1)] = PAL['t'] if i < len(pts) * 0.55 else PAL['s']
    if hand:
        x, y = b
        px.update({(x, y): PAL['F'], (x + 1, y): PAL['f'], (x, y + 1): PAL['f'], (x + 1, y + 1): PAL['s']})
    f.update(outline(px))


def ladle(f, a, b, full=False):
    """The long wooden spoon from the hand at a to its bowl at b."""
    px = {q: PAL['L'] for q in segment(*a, *b)}
    x, y = b
    px.update({(x - 1, y): PAL['U' if full else 'L'], (x, y): PAL['u' if full else 'l'], (x + 1, y): PAL['l'],
               (x - 1, y + 1): PAL['l'], (x, y + 1): PAL['l']})
    f.update(outline(px))


def survivor(f, k):
    pose = at(POSE, k)
    x, y = SX, SY + (1 if pose in ('log', 'place') else 0)
    hop = -1 if k in (33, 34) else 0
    sh = (x + 2, y + 13)
    body, head = {}, {}
    rows(body, x, y + 12, BODY)
    rows(head, x, y + hop, HEAD)
    face(head, x, y + hop, *at(FACES, k))
    f.update(body)
    f.update(head)
    if pose.startswith('stir'):
        hx = {'0': 40, '1': 41}[pose[-1]]
        stick = {q: PAL['L'] for q in segment(hx + 1, 37, hx - 6, 41)}
        f.update(outline(stick))
        rows(f, 26, 42, POT[2:])                          # its bowl is in the soup
        f.update({(hx - 5, 41): PAL['L'], (hx - 6, 41): PAL['l']})
        arm(f, sh, (hx - 1, 39))
    elif pose == 'up':
        ladle(f, (40, 42), (38, 34))
        arm(f, sh, (39, 42))
    elif pose == 'rest':
        arm(f, sh, (41, 48))
    elif pose.startswith('serve'):
        b = {'L': (30, 44), 'F': (28, 49), 'R': (48, 36)}[pose[-1]]
        ladle(f, (40, 42), b, full=True)
        arm(f, sh, (39, 42))
    elif pose == 'reach':
        arm(f, (x + 10, y + 13), (x + 13, y + 10))
    elif pose == 'axe':                                    # held upright against the shoulder
        hatchet_up(f, 55, 43)
        arm(f, (x + 10, y + 14), (54, 49))
    elif pose == 'shrug':
        hatchet_up(f, 56, 41)
        arm(f, (x + 10, y + 13), (55, 47))
        arm(f, sh, (39, 47))
    elif pose in ('log', 'place'):
        lx, ly = (36, 45) if pose == 'log' else (29, 49)
        rows(f, lx - 4, ly, LOG)
        arm(f, sh, (lx + 5, ly + 1))


def hatchet_up(f, x, y):
    px = {(x, y + j): PAL['L' if j % 3 else 'l'] for j in range(10)}
    for j, row in enumerate(("AAI", "AIi", "AIi")):
        for i, ch in enumerate(row):
            px[(x + 1 + i, y + j)] = PAL[ch]
    f.update(outline(px))


# ---- the guests

OWL = ["..kk.....kk..",
       ".kEEk...kEEk.",
       ".kEEEkkkEECk.",
       "kEEEEEEEEECCk",
       "kEEEEEEEEECCk",
       "kEEEEEEEEECCk",
       "kEEEEEEEEECCK",
       "kEEEEEEEEECCK",
       "kEEEEooEEECCK",
       "kCEMMooMMECCK",
       "kCMMMMMMMMCCK",
       "kCMMEMMEMMCKK",
       "kCMMMMMMMMCKK",
       ".kCMMEEMMCKKk",
       ".kkMMMMMCKKk.",
       "..kkkkkkkkk.."]
LONG = [".kk...kk..",
        "kQSk.kQSk.",
        "kQQSkQQSk.",
        ".kQQQQQk..",
        ".kQQQQQQkk",
        ".kQQQQQQQQk",
        ".kQQQQQQWQk",
        ".kQQQQQWWWk",
        "..kQQQOWWk",
        "..kQQSkkk.",
        "..kWQOSk..",
        "..kQQOSk..",
        "..kQQWSk..",
        "..kQQOSk..",
        "..kWQOSk..",
        ".kQQQOSk..",
        ".kQQQOOSk.",
        "kQQWWOOSk.",
        "kQWWWWOSSk",
        "kQWWWWOSSk",
        "kQQWWOOSSk",
        ".kQQOOOSSk",
        "..kkkkkkk.",
        "..kSk.kSk."]
TINY = [".kkkk....kkkk.",
        "kYYYYk..kYYYYk",
        "kYVVYkkkkYVVYk",
        "kYYVYYYYYYVYYk",
        "kYYYYYYYYYYYYk",
        "kYYYYYYYYYYYYk",
        "kYYYYYYYYYYYYk",
        "kYYYYYYYYYYYYk",
        "kYYYYYYYYYYYYk",
        "kYYYYYYYYYYYYk",
        "kYYYYYVVYYYYXk",
        ".kXYYYkkYYXXk.",
        "..kvvkXXkvvk.."]
BOWL = ["LLLLLL", "lllllj", ".lllj."]
EYES = {
    # each pair: its glow, its two eyes as (dx, rows), and the same when half open and shut
    'owl': ('#FFE24C', [".yyy.", "yyyyy", "yykky", "yykky", ".yyy."], 6, ["yyyyy", "yykky"], 2),
    'long': ('#7CFFE0', [".yy.", "yyky", "yyky", "yyky", ".yy."], 5, ["yyky", ".yy."], 2),
    'tiny': ('#FFC8E0', [".yyyy.", "yyyyyy", "yykkwy", "yykkky", "yykkky", ".yyyy."], 7, ["yyyyyy", "yykkky"], 3),
    'left': ('#FF9C6C', ["yyyy", "yyky", ".yy."], 5, ["yyyy"], 1),
    'right': ('#B4FF5C', ["..yy", ".yyy", "yyky", ".yy."], 5, [".yyy", "yyky"], 1),
    'high': ('#D8A0FF', [".yyy", "yyky", "yyy."], 5, ["yyyy"], 1),
    'top': ('#FFB8E0', [".yyy.", "yykyy", "yyyyy"], 7, ["yyyyy"], 1),
}
# where each pair is (its upper left corner), closer and closer
SPOT = {'owl': {0: (53, 28), 14: (53, 31), 19: (52, 36)},
        'long': {0: (28, 29), 12: (24, 30), 18: (20, 32)},
        'tiny': {0: (1, 46), 15: (4, 49), 20: (7, 51)},
        'left': {0: (0, 13), 16: (1, 16)},
        'right': {0: (55, 9), 21: (55, 12)},
        'high': {0: (28, 14)}, 'top': {0: (7, 3), 18: (8, 5)}}
BACK = {'owl': {41: (53, 34), 43: (53, 31)},
        'long': {41: (16, 32), 43: (9, 31)},
        'tiny': {41: (4, 51), 43: (1, 50)}}
GUEST = {'owl': (OWL, -1, -3), 'long': (LONG, -1, -3), 'tiny': (TINY, 0, -4)}
DISH = {'owl': (3, 11), 'long': (2, 15), 'tiny': (13, 7)}


def spot(name, k):
    return at(BACK[name], k) if name in BACK and k >= HOME else at(SPOT[name], k)


def eye_state(name, k):
    if not OPEN[name] <= k < CLOSE[name] + 1:
        return None
    if k < OPEN[name] + 2 or k > CLOSE[name] - 2:
        return 'half'
    b = BLINK[name]
    return 'shut' if b <= k < b + 2 else 'open'


def eyes(own, name, k):
    s = eye_state(name, k)
    if not s:
        return
    glow, full, gap, half, drop = EYES[name]
    x, y = spot(name, k)
    art, dy = (full, 0) if s == 'open' else (half, drop) if s == 'half' else (['y' * len(full[0])], drop + 1)
    for side in (0, gap):
        for j, row in enumerate(art):
            if side and name == 'right':                   # its outer corners both slope down
                row = row[::-1]
            for i, ch in enumerate(row):
                if ch != '.':
                    c = {'y': glow, 'k': '#140A20', 'w': '#FFFFFF'}[ch]
                    own[(x + side + i, y + dy + j)] = c if s != 'shut' else mix(glow, '#1A1440', 0.45)


# the light on the guests, in steps: it finds them, and they step back out of it
LIGHT = {27: 0, 28: 1, 30: 2, 31: 3, 32: 4, 33: 5, 41: 4, 43: 2, 44: 1}


def guest(f, name, k):
    art, dx, dy = GUEST[name]
    x, y = spot(name, k)
    px = {}
    rows(px, x + dx, y + dy, art)
    bowl = {}
    rows(bowl, x + dx + DISH[name][0], y + dy + DISH[name][1], BOWL)
    if k >= SERVED[name]:
        bx, by = x + dx + DISH[name][0], y + dy + DISH[name][1]
        bowl.update({(bx + i, by): PAL['U' if i % 3 else 'x'] for i in range(1, 5)})
        bowl.update({(bx + i, by - 1): PAL['u'] for i in range(2, 4)})
    px.update(outline(bowl))
    return px


# ---- the log that the tiny one brings

LOGS = {0: (11, 59), 26: None, 33: (2, 59), 35: (6, 59), 37: (11, 59)}


# ---- three little pictures of how the survivor fares

ICONS = {'berry': (["..g.gg.", "...g...", ".xxxxx.", "xxxxxxx", "xxxxxxx", "xxxxxxx", ".xxxxx.", "..xxx.."], '#E8306C', '#FFA8C0'),
         'drop': (["...x...", "...x...", "..xxx..", "..xxx..", ".xxxxx.", ".xxxxx.", ".xxxxx.", "..xxx.."], '#3098F0', '#B0F0FF'),
         'flame': (["..x....", "..xx...", "..xxx..", ".xxxx.x", ".xxxxxx", "xxxxxxx", ".xxxxx.", "..xxx.."], '#FF7A20', '#FFDC58')}
SHINE = {'berry': {(2, 3), (2, 4), (4, 5)}, 'drop': {(2, 5), (2, 4)}, 'flame': {(3, 5), (3, 6), (4, 6), (2, 6), (3, 7)}}


def status(own, k):
    """The berry empties a little before the soup, the drop stays, and the flame follows the fire."""
    food = 6 - min(3, max(0, (k - 2) // 8)) if k < 42 else 6
    heat = 2 + round(6 * fire(k // 2 * 2))
    for n, (name, left) in enumerate((('berry', food), ('drop', 5), ('flame', heat))):
        art, full, light = ICONS[name]
        px = {}
        for j, row in enumerate(art):
            for i, ch in enumerate(row):
                if ch == 'g':
                    px[(i, j)] = PAL['g']
                elif ch == 'x':
                    px[(i, j)] = '#2C2458' if 8 - j > left else light if (i, j) in SHINE[name] else full
        own.update({(21 + n * 8 + i, 2 + j): c for (i, j), c in outline(px, '#06051A').items()})


# ---- light

def level(x, y, k, art):
    """How much firelight reaches a pixel, 0 to STEPS: an uneven round island that draws in and swells."""
    lv = fire(k)
    cx = 33 + 3 * (1 - lv)
    rx = 21 + 22 * lv
    top = (19 + 17 * lv) if art else (18 + 10 * lv)
    ry = top if y < 49 else 13 + 8 * lv
    d = math.hypot((x - cx) / rx, (y - 49) / ry)
    d += 0.07 * (noise(x // 2, y // 2, 5) - 0.5)
    q = max(0.0, min(1.0, (1 - d) / 0.62))
    if not art and 8 < x < 56:
        q *= max(0.0, min(1.0, (y - 27.5) / 3))
    return max(0, min(STEPS, round(q * STEPS)))


def graded(c, q):
    """A colour under q steps of firelight: its own colours near the fire, plum further off, indigo in the dark."""
    r = rgb(c)
    g = lum01(c)
    night = mix(mix('#0C0A28', '#4A4690', g), c, 0.16)
    t = q / STEPS
    if t >= 1:
        return c
    warm = hexc([r[0] * 0.90, r[1] * 0.68, r[2] * 0.78])
    return mix(night, warm, t / 0.6) if t < 0.6 else mix(warm, c, (t - 0.6) / 0.4)


def lum01(c):
    r = rgb(c)
    return (0.299 * r[0] + 0.587 * r[1] + 0.114 * r[2]) / 255


_seen = {}


def lit(c, q):
    if isinstance(c, tuple):
        ramp, off = c
        return (AIR if ramp == 'air' else FLOOR)[max(0, min(STEPS, round(q + off)))]
    if (c, q) not in _seen:
        _seen[(c, q)] = graded(c, q)
    return _seen[(c, q)]


def compose(art):
    back = forest(art)
    toadstools(back, art)
    undergrowth(back)
    camp(back)
    stones(back, False)
    firewood(back)
    shelter = {(1 + i, 30 + j): back[(1 + i, 30 + j)]
               for j, row in enumerate(LEANTO) for i, ch in enumerate(row) if ch != '.'}
    frames, bodies = [], []
    for k in range(FRAMES):
        body = set()                                      # where a guest's body is the top thing
        q = {p: level(*p, k, art) for p in back}
        f = {p: lit(c, q[p]) for p, c in back.items()}

        def lay(px, least=0, most=STEPS, show=1.0, of_guest=False):
            (body.update if of_guest else body.difference_update)(px)
            for p, c in px.items():
                if p in q:
                    c = lit(c, min(most, max(q[p], least)))
                    f[p] = c if show >= 1 else mix(f[p], c, show)
        guests = REVEAL <= k < DARK
        if guests:
            lv = at(LIGHT, k)
            faint = 0.5 if k in (REVEAL, DARK - 1) else 1.0
            lay(guest(back, 'long', k), lv, lv, faint, True)
            if k >= HOME:                                 # it steps back behind the lean-to
                lay(shelter)
            lay(guest(back, 'owl', k), lv, lv, faint, True)
        own = {}
        flames(own, k)
        for name in (n for n in EYES if art or n not in ('high', 'top')):
            if name != 'tiny':
                eyes(own, name, k)
        pot = {}
        rows(pot, 26, 40, POT)
        ring = {}
        stones(ring, True)
        body.difference_update(own)
        for p, c in own.items():
            if p in q:
                f[p] = c
        lay(pot, 4)
        lay(ring, 2)
        axe = {}
        if not 17 <= k < 26:
            rows(axe, 55, 45, HATCHET)
        stump = {}
        rows(stump, 54, 50, STUMP)
        near = round(4 * fire(k))                         # tools near the survivor catch the light
        lay(stump, near - 1)
        lay(axe, near + 1)
        who = {}
        survivor(who, k)
        lay(who, 5)
        bask = {}
        rows(bask, 50, 56, BASKET)
        lay(bask, near - 1)
        if at(LOGS, k):
            lg = {}
            rows(lg, *at(LOGS, k), LOG)
            lay(lg)
        if guests:
            lay(guest(back, 'tiny', k), lv, lv, faint, True)
        own = {}
        eyes(own, 'tiny', k)
        if art:
            status(own, k)
        f.update({p: c for p, c in own.items() if p in q})
        body.difference_update(own)
        frames.append(f)
        bodies.append(body)
    return frames, bodies


def steady(frames, bodies):
    """Hold the few pixels that a moving edge would turn there, back and there again inside half a second."""
    for p in frames[0]:
        for _ in range(40):
            tone = [255 * lum01(f[p]) for f in frames]
            fast = None
            for step in (9, 11, 13):
                turns = []
                for k in range(FRAMES):
                    d = tone[k] - tone[k - 1]
                    if abs(d) >= step and (not turns or (turns[-1][1] > 0) != (d > 0)):
                        turns.append((k, d))
                fast = fast or next(((a[0], b[0], c[0]) for a, b, c in zip(turns, turns[1:], turns[2:])
                                     if c[0] - a[0] < 3), None)
            if not fast:
                break
            a, b, c = fast
            for k in range(b, c) if c - b < b - a else range(a, b):
                frames[k][p] = frames[k - 1][p]
    return frames


def paint(v):
    """Print the frames: what never changes goes into the backdrop, the rest into one layer."""
    frames = steady(*compose(v.art))
    moving = [dict() for _ in frames]
    for p in frames[0]:
        cs = [f[p] for f in frames]
        v.back.put(*p, C(cs[0]))
        if len(set(cs)) > 1:
            assert v.art or not (10 <= p[0] <= 54 and p[1] < 28), f'{p} changes beside the clock'
            for k, c in enumerate(cs):
                moving[k][p] = c
    v.anim('camp', moving, role='light', lit=False)


if __name__ == '__main__':
    _, problems, code = gk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED)
    gk.finish(problems, code)
