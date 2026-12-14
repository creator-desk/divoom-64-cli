"""dancing-cranes: Dancing Cranes, a spare design of Winter Postcards (undated).

The picture. Early morning on a wide snowfield in Hokkaido. A huge pale sun, peach-gold and without rays, hangs low in
the mist, and two red-crowned cranes dance before it: snow-white, with black necks, long dark legs and a spot of red on
the crown. As on the living bird, the black of the wing is its trailing edge, the long inner feathers, and the tip is
white; folded, those feathers hang over the tail. A young one, cinnamon on head and neck, stands a little apart. Behind
them are a faint line of frosted alders and a thread of steaming stream. Pearl, peach and blue-grey keep the rest quiet.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on one shared beat: of every three frames two may change and
the third holds (`pose`). Frame 0 is the height of the dance, one bird in the air, the other bowing under it. It lands;
they bow in turn, stretch up and call with a breath each in the cold, turn about each other with wings half open, and one
tosses a tuft of dry grass. The young one has watched: it bows to nobody, jumps with its wings far too wide, turns half
round in the air and sits down hard in the snow. The dancers stop and look. It stands up, finds the tuft and tosses it
with great seriousness; they bow to it, both at once, and the dance begins again.

A crane (`crane`) is put together from a body, a neck, legs and, where they are open, two wings. The wings (`wing`) are
drawn from angles (`WINGS`), so a beat has four places each way: low, level or half raised, up, high. LEFT, RIGHT, CHICK and GRASS
are the parts of the four players, by pose. A bird that turns round keeps its feet where they were.

The face. The same field from lower down: the sun's top is at row 28, under the clock, and half of it behind the trees; the
leap is shorter and the wings a little smaller, so that nothing rises above row 28.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise, near_calm, stops_colour  # noqa: E402

SLUG = 'dancing-cranes'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Dancing Cranes", "category": "nature",
        "description": "Two red-crowned cranes bow and leap before a huge pale sun on a snowy field in Hokkaido, and a "
                       "young one tries it too. #cranes #winter #pixelart"}

pk.register_ramps({name: pk.make_ramp(keys) for name, keys in {
    # snow in morning mist: blue-grey hollows, pearl, peach where the sun reaches it
    'wp_cranes_snow': ['#8C9FC4', '#A9BAD8', '#C6D2E6', '#E2E4EC', '#FBEEE2'],
    # frosted alders, close to the mist behind them
    'wp_cranes_frost': ['#8E9AB8', '#A8B0C8', '#C2C4D4', '#DCD6DA', '#F2E6DC']}.items()})

SKY = [(0, '#A4BAD6'), (14, '#B6C6DC'), (28, '#CCD0DE'), (40, '#E2D4D6'), (52, '#EED6CC'), (63, '#EED6CC')]
SUN = [(0.0, '#FFE6B4'), (0.45, '#FFD8A2'), (0.8, '#FFCA9C'), (1.0, '#FAC8A6')]        # from its top to its foot

# Each version's numbers: the sun (column, row, radius), the first row of snow, the row the birds stand on, how high a
# leap goes, the column of each dancer's place and of the young one's.
ART = dict(sun=(32.0, 26.5, 22.5), field=46, foot=58, leap=17, left=21, right=40, young=57, span=1.0, alders=1.0, drifts=1.0, rows=1.0)
FACE = dict(sun=(32.0, 46.0, 18.6), field=52, foot=61, leap=8, left=21, right=42, young=57, span=0.84, alders=0.8, drifts=0.65, rows=0.7)


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


# ---- the cranes, in parts that face right; a part's place is measured from between the feet (row 0 the snow)

INK = {'K': '#1B1C34', 'k': '#3C4060', 'W': '#FFFFFF', 'w': '#DCE6F6', 's': '#9DB2DA', 'R': '#DC2230', 'b': '#7C7660',
       'l': '#34344C', 'L': '#6C6E88'}

BODY = {
    'fold': (-8, -14, ["........WW..",
                       "....WWWWWWW.",
                       "..WWWWWWWWWW",
                       ".KWWWWWWWWWs",
                       "KKKWWWWWwss.",
                       "KKKKwwssss..",
                       "KK.KK.ss...."]),
    'bow': (-8, -15, ["..WWWW......",
                      ".KWWWWWW....",
                      "KKWWWWWWWW..",
                      "KKKWWWWWWWW.",
                      "KKKKWWWWwws.",
                      ".KKKwssssss.",
                      ".K.K..sss..."]),
    'air': (-6, -15, ["......WWW.",
                      "....WWWWWW",
                      "...WWWWWWs",
                      "..WWWWWWws",
                      ".KWWWWWws.",
                      "KKKWWwss..",
                      "KKKsss....",
                      "KK........"])}

NECK = {
    'stand': (0, -22, ["..RR....",
                       ".WKKbbb.",
                       ".WKK....",
                       "..KK....",
                       "..KK....",
                       ".KK.....",
                       ".KK.....",
                       ".KKK....",
                       "..KKW..."]),
    'call': (0, -26, ["...b..",
                      "...b..",
                      "...b..",
                      ".RKK..",
                      ".RKK..",
                      ".WKK..",
                      ".WKK..",
                      "..KK..",
                      "..KK..",
                      "..KK..",
                      "..KK..",
                      "..KKW."]),
    'toss': (0, -23, [".....b..",
                      "....b...",
                      ".RRKb...",
                      ".WKK....",
                      ".WKK....",
                      "..KK....",
                      "..KK....",
                      "..KK....",
                      "..KKW..."]),
    'half': (0, -19, ["......RR...",
                      ".....WKKbbb",
                      "....WKKK...",
                      "....KKK....",
                      "...KKK.....",
                      "..KKK......",
                      "..KKW......"]),
    'peer': (0, -19, ["......RR..",
                      ".....WKKb.",
                      "....WKKKbb",
                      "....KKK..b",
                      "...KKK....",
                      "..KKK.....",
                      "..KKW....."]),
    'bow': (2, -14, ["...KKK....",
                     ".KKKKKK...",
                     "KKK..KKK..",
                     "KK....KK..",
                     "......KK..",
                     "......KK..",
                     ".....WKK..",
                     ".....WKKR.",
                     ".....KKR..",
                     "....bb....",
                     "....b....."]),
    'grab': (2, -14, ["...KKK.....",
                      ".KKKKKK....",
                      "KKK..KKK...",
                      "KK....KK...",
                      "......KK...",
                      "......KK...",
                      ".......KK..",
                      "......WKK..",
                      "......WKKR.",
                      "......KKKR.",
                      "......bb...",
                      "......b....",
                      "......b...."])}

# legs: lists of (x, y) corners, the near one last
LEGS = {'stand': [[(2, -8), (2, -4), (2, 0)], [(-1, -8), (-1, -4), (-1, 0)]],
        'step': [[(2, -8), (4, -4), (5, 0)], [(-1, -8), (-1, -4), (-3, 0)]],
        'crouch': [[(2, -7), (4, -4), (2, 0)], [(-1, -7), (1, -4), (-1, 0)]],
        'air': [[(1, -9), (2, -5), (0, 0)], [(-1, -9), (-1, -5), (-3, 0)]]}

# Wing positions, from high over the back to nearly folded. For the near wing (behind the neck) and the far one:
# the angle of the arm and of the hand in degrees, anticlockwise from straight ahead, and their lengths.
WINGS = {'high': ((132, 106, 7.0, 10.0), (40, 62, 6.5, 8.5)),
         'up': ((150, 134, 7.0, 10.0), (24, 40, 6.5, 8.5)),
         'level': ((168, 176, 7.0, 9.0), (10, 2, 6.5, 8.0)),
         'mid': ((159, 154, 6.8, 9.0), (17, 20, 6.3, 7.8)),
         'low': ((190, 215, 6.0, 6.5), (-8, -34, 5.5, 6.0)),
         'half': ((172, 226, 5.0, 4.5), None)}


def wing(f, sx, sy, spec, side, span, chord=7.0):
    """One open wing from its shoulder. side: 1 for the near wing, whose feathers hang to its left, -1 for the far one.
    The leading edge is white, the long inner feathers end in black, the outermost are white to the tip."""
    a1, a2, r1, r2 = spec
    a1, a2, r1, r2 = math.radians(a1), math.radians(a2), r1 * span, r2 * span
    wx, wy = sx + r1 * math.cos(a1), sy - r1 * math.sin(a1)
    tx, ty = wx + r2 * math.cos(a2), wy - r2 * math.sin(a2)
    cells = {}
    for i in range(161):
        t = i / 160.0
        x = (1 - t) ** 2 * sx + 2 * t * (1 - t) * wx + t * t * tx
        y = (1 - t) ** 2 * sy + 2 * t * (1 - t) * wy + t * t * ty
        dx, dy = 2 * (1 - t) * (wx - sx) + 2 * t * (tx - wx), 2 * (1 - t) * (wy - sy) + 2 * t * (ty - wy)
        d = math.hypot(dx, dy)
        nx, ny = side * dy / d, -side * dx / d                       # across the wing, to its feathers' ends
        lean = 0.15 + 0.75 * t                                       # the outer feathers point outward
        nx, ny = nx + lean * dx / d, ny + lean * dy / d
        e = math.hypot(nx, ny)
        c = chord * (0.80 + 0.30 * math.sin(math.pi * min(1, t * 1.25))) * (1 - 0.78 * t ** 3) * (1.0 + 0.07 * math.cos(2 * math.pi * 4.5 * t))
        for j in range(61):
            s = j / 60.0
            q = (math.floor(x + nx / e * c * s), math.floor(y + ny / e * c * s))
            n, a, b = cells.get(q, (0, 0.0, 0.0))
            cells[q] = (n + 1, a + t, b + s)
    for q, (n, a, b) in cells.items():
        t, s = a / n, b / n
        if n < 18:
            continue
        dark = 0.72 if t < 0.55 else 0.72 + 1.1 * (t - 0.55)
        far = side < 0
        f[q] = ('K' if s > dark + 0.12 else 'k') if s > dark else 's' if s > dark - 0.16 else \
            ('w' if far else 'W') if s < 0.5 else 'w'


def put(f, part, dx=0, dy=0):
    x0, y0, rows = part
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(x0 + i + dx, y0 + j + dy)] = ch


def crane(body, neck, legs, wings=None, sink=0, span=1.0):
    """A crane facing right as {(x, y): letter}. sink: how many rows its bent legs lower it; span: its wings' size."""
    f = {}
    if wings and WINGS[wings][1]:
        wing(f, 1.5, -12.5 + sink, WINGS[wings][1], -1, span)
    for i, path in enumerate(LEGS[legs]):
        for a, b in zip(path, path[1:]):
            for q in pk.line(*a, *b):
                f[(q[0], q[1] + (sink if a[1] < -5 and q[1] < -5 else 0))] = 'l' if i else 'L'
        x, y = path[-1]
        f[(x + 1, y)] = 'l' if i else 'L'
    put(f, BODY[body], 0, sink)
    if wings:
        wing(f, -0.5, -12.0 + sink, WINGS[wings][0], 1, span)
    put(f, NECK[neck], -1 if body == 'air' else 0, sink)
    return f


def stand(f, bird, x, y, left=False):
    """Paint a bird with its feet at (x, y)."""
    for (i, j), ch in bird.items():
        q = (x - i if left else x + i, y + j)
        if q in f:
            f[q] = INK[ch]


# ---- the young one, at most twelve rows tall: cinnamon head and neck, a white body flecked with cinnamon

INK.update({'C': '#A85A30', 'c': '#D9A27C', 'e': '#1B1C34'})
YOUNG = {
    'stand': (-5, -11, [".....CC...",
                        ".....CCbb.",
                        ".....CC...",
                        ".....CC...",
                        "....CCC...",
                        ".cWWWCW...",
                        "kWWcWWW...",
                        "kkWWWww...",
                        ".k.sss....",
                        "...l.L....",
                        "...l.L....",
                        "...ll.LL.."]),
    'crouch': (-6, -9, ["........CC..",
                        "........CCbb",
                        ".......CC...",
                        ".k....CCC...",
                        "kkcWWWWCW...",
                        ".kWWcWWWw...",
                        "..kWWWwws...",
                        "....l..L....",
                        ".....l..L...",
                        "....ll.LL..."]),
    'wide': (-8, -12, ["........CC.......",
                       "........CCbb.....",
                       "..WW....CC....WW.",
                       "WWWWWW..CC..WWWWW",
                       ".wWWWWWWCCWWWWWw.",
                       "..kkwWWWCWWWwkk..",
                       "....kkWWWWWkk....",
                       "......cWWw.......",
                       ".......ss........",
                       "......l..L.......",
                       ".....l....L......",
                       "....ll....LL....."]),
    'tilt': (-7, -12, ["WW.............",
                       "WWWW...........",
                       ".WWWW...CC.....",
                       ".kkWWW..CCbb...",
                       "..kkWWWCC......",
                       "....kWWCWWWW...",
                       "....cWWWWWWWWW.",
                       ".....WWWwkkwWWW",
                       "......ss..kk.WW",
                       ".....l..L......",
                       "....l....L.....",
                       "....l....LL...."]),
    'sit': (-7, -9, ["......CC......",
                     "......CCbb....",
                     "......CC......",
                     ".W....CC...W..",
                     "WWW..CCC..WWW.",
                     "kWWWcWWCWWWWk.",
                     ".kkWWWWWWwkk..",
                     "...WWcWWws.l.L",
                     "...wWWWwsllLL.",
                     "....sssss....."]),
    'rest': (-6, -8, ["......CC....",
                      "......CCbb..",
                      "......CC....",
                      ".....CCC....",
                      ".cWWWWCW....",
                      "kWWcWWWWw.L.",
                      "kkWWWWwwllL.",
                      ".kkwwwsss...",
                      "...sssss...."]),
    'bend': (-5, -8, ["..WWW......",
                      ".cWWWWCC...",
                      "kWWcWWWCC..",
                      "kkWWWww.CC.",
                      ".k.sss..CC.",
                      "...l.L..CC.",
                      "...l.L..bb.",
                      "...l.L..b..",
                      "...ll.LL..."]),
    'toss': (-5, -11, ["......b...",
                       ".....b....",
                       "....CC....",
                       "....CC....",
                       "....CCC...",
                       ".cWWWCW...",
                       "kWWcWWW...",
                       "kkWWWww...",
                       ".k.sss....",
                       "...l.L....",
                       "...l.L....",
                       "...ll.LL.."])}

# a tuft of dry grass: fanned, tumbling, lying
TUFT = {'fan': ["..g.g.", "g.GG..", ".gGG.g", "..GG..", "..G..."], 'side': ["....g.", "..gG.g", ".GGGg.", "gGG...", "G....."],
        'down': ["..G...", "..GG..", ".GGg..", "g.GG.g", "..g.g."], 'lie': ["..g..G", "gGGGg."]}
STRAW = {'G': '#7C4A2A', 'g': '#B98248'}


# ---- the still picture

def sun_cover(L, x, y):
    cx, cy, r = L['sun']
    return min(1.0, max(0.0, r + 0.5 - math.hypot(x + 0.5 - cx, y + 0.5 - cy)))


def backdrop(L):
    f = {}
    cx, cy, r = L['sun']
    for y in range(N):
        for x in range(N):
            f[(x, y)] = stops_colour(SKY, y)
            t = (y - cy + r) / (2 * r)
            if 0 <= t <= 1.1:
                c = stops_colour([(a * 100, b) for a, b in SUN], min(1, t) * 100)
                f[(x, y)] = mix(f[(x, y)], c, sun_cover(L, x, y))
    return f


# each alder: its column, its height and how far its crown spreads
ALDERS = [(0, 8, 3.0), (5, 13, 3.8), (11, 9, 2.8), (16, 5, 2.2), (21, 3.5, 2.0), (44, 4, 2.2), (49, 7, 2.6), (54, 11, 3.4),
          (60, 9, 3.0), (64, 12, 3.4)]


def alders(f, L):
    """A faint line of frosted alders, taller at the sides and gone before the sun: rounded, rimed crowns, each from a
    forked foot, with the sky showing between them."""
    top = L['field']
    for x in range(N):
        for y in range(top - 1 - int(round(1.6 * vnoise(x, 3, 5.0, 8))), top + 1):
            f[(x, y)] = mix(f[(x, y)], shade('wp_cranes_frost', 2.6), 0.6)
    for i, (x0, h, w) in enumerate(ALDERS):
        h *= L['alders']
        for j in range(int(h * 0.45)):                                # the foot: two stems that part
            for way in (-1, 1):
                q = (x0 + int(round(way * 0.22 * j)), top - j)
                if q in f:
                    f[q] = mix(f[q], shade('wp_cranes_frost', 0.5), 0.7)
        cy, ry = top - h * 0.58, h * 0.42 + 0.4
        for y in range(int(cy - ry - 1), top):
            for x in range(int(x0 - w - 1), int(x0 + w + 2)):
                v = (y - cy) / ry
                u = (x - x0 - (0.5 if i % 2 else -0.5) * v * w * 0.5) / w         # each leans a little
                q = abs(u) ** 2.4 + (v * v if v < 0 else 0.45 * v * v) + 0.45 * (vnoise(x, y, 2.2, 40 + i) - 0.5)
                if q < 1 and 0 <= x < N:
                    lit = 8.2 if v + 0.35 * abs(u) < -0.25 else 5.4 if v < 0.3 else 3.4
                    f[(x, y)] = mix(f[(x, y)], shade('wp_cranes_frost', lit), 0.82)


# the drifts' crests, back to front: rows below the first row of snow at the left, the middle and the right
DRIFTS = [(6.0, 3.5, 5.0), (9.0, 14.5, 10.0)]


def field(f, L):
    """The wide snow: pearl with a peach glow below the sun, and long, low drifts, each with a lit crest over a blue hollow."""
    top = L['field']
    for x in range(N):
        crests = [top + L['drifts'] * (a + (b - a) * smoothstep(x / 31.0) if x < 31 else b + (c - b) * smoothstep((x - 31) / 32.0))
                  + 0.5 * math.sin(x / 9.0 + 2 * i) for i, (a, b, c) in enumerate(DRIFTS)]
        for y in range(top, N):
            d = y - top
            glow = math.exp(-((x - 32) / (17.0 + 0.9 * d)) ** 2)
            s = 4.0 + 2.2 * glow + 0.07 * d
            past = [y - c for c in crests if y >= c]
            if past:
                e = min(past)
                s += 2.2 if e < 1 else 1.1 if e < 2.2 else 0.4 if e < 4 else 0.0
            ahead = [c - y for c in crests if y < c]
            if ahead and min(ahead) < 3.2:
                s -= 1.5 - 0.4 * min(ahead)
            f[(x, y)] = shade('wp_cranes_snow', s)


# the stream's reaches by row, from the trees to the left edge: first and last column
STREAM = [(17, 23), (10, 21), (4, 15), (2, 10), (0, 9), (0, 5)]


def reaches(L):
    n = max(3, int(round(len(STREAM) * L['rows'])))
    return [(L['field'] + 1 + j, *STREAM[int(j * len(STREAM) / n)]) for j in range(n)]


def stream(f, L):
    """A thread of open water that winds from the trees to the left edge, each bend under a lip of snow."""
    for y, a, b in reaches(L):
        for x in range(a, b + 1):
            f[(x, y)] = mix('#6F8DB8', '#93ABCF', vnoise(x, y * 3, 4.0, 13))
    for y, a, b in reaches(L):
        for x in range(a, b + 1):
            if f[(x, y - 1)] and not any(yy == y - 1 and aa <= x <= bb for yy, aa, bb in reaches(L)):
                f[(x, y - 1)] = shade('wp_cranes_snow', 8.2)


# ---- what drifts: the mist, the stream's steam, and one breath and one puff of snow in the story

def clock(p):
    """A pose's time in the loop, 0..1: the middle of the frames that show it."""
    return (p // 2 * 3 + (1.5 if p % 2 else 0)) / FRAMES


def mist(f, L, p, art):
    """Low bands of pearl over the sun's foot and the trees. Each drifts sideways in one broad wave a loop."""
    t = clock(p)
    for y in range(L['field'] - 13, L['field'] + 5):
        d = (L['field'] - y) / 13.0
        a = 0.62 * (1 - max(0, d)) ** 1.5 if d > 0 else 0.5 * (1 + d * 2.6)
        if a <= 0:
            continue
        for x in range(N):
            if not art and near_calm(x, y):
                continue
            wave = 0.5 + 0.5 * math.sin(2 * math.pi * (x / 46.0 - t + 0.09 * y) + 1.3 * math.sin(y / 3.0))
            f[(x, y)] = mix(f[(x, y)], '#F2E4DE', a * (0.55 + 0.45 * wave))


def steam(f, L, p, art):
    """The stream's breath: soft wisps that lean to the right, rise and thin out, each place once a loop."""
    t = clock(p)
    a = {}
    for y0, x0, x1 in reaches(L):
        for x in range(x0, x1 + 6):
            for up in range(0, 12):
                q = (x, y0 - up)
                h = up / 12.0
                wisp = smoothstep((vnoise(x - 0.5 * up, y0, 3.2, 17) - 0.25) / 0.5)
                w = 0.5 + 0.5 * math.sin(2 * math.pi * (0.9 * h - t + 0.06 * x))
                a[q] = max(a.get(q, 0), 0.62 * (1 - h) ** 1.2 * wisp * (0.35 + 0.65 * w) * min(1.0, (x1 + 6 - x) / 5.0) * min(1.0, 0.4 + up / 3.0))
    for q, v in a.items():
        if q in f:
            f[q] = mix(f[q], '#FBF1EA', v)


def cloud(f, cx, cy, rx, ry, a, seed, floor=N, under=0.0):
    """A soft uneven puff. under: how blue its lower side is, against snow."""
    for y in range(int(cy - ry - 2), int(cy + ry + 3)):
        for x in range(int(cx - rx - 2), int(cx + rx + 3)):
            q = math.hypot((x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry) + 0.5 * (vnoise(x, y, 2.4, seed) - 0.5)
            if q < 1 and (x, y) in f and y <= floor:
                c = mix('#FFFDFA', '#A9BBDD', under * smoothstep((y - cy) / ry + 0.3))
                f[(x, y)] = mix(f[(x, y)], c, a * smoothstep((1 - q) * 2.4))


# ---- the story, by pose: body, neck, legs, wings, sink (rows), column offset, height (share of a leap), facing left

KEYS = {'high': ('air', 'stand', 'air', 'high', 0), 'up': ('air', 'stand', 'air', 'up', 0), 'level': ('air', 'half', 'air', 'level', 0),
        'land': ('fold', 'half', 'crouch', 'low', 2), 'half': ('fold', 'stand', 'stand', 'half', 0),
        'stand': ('fold', 'stand', 'stand', None, 0), 'dip': ('fold', 'half', 'stand', None, 0),
        'bow': ('bow', 'bow', 'stand', None, 0), 'call': ('fold', 'call', 'stand', None, 0),
        'step': ('fold', 'stand', 'step', 'half', 0),
        'grab': ('bow', 'grab', 'stand', None, 0), 'toss': ('fold', 'toss', 'stand', None, 0),
        'bowhalf': ('fold', 'bow', 'stand', 'half', 0), 'nod': ('fold', 'bow', 'stand', None, 0),
        'lift': ('fold', 'half', 'stand', 'low', 0), 'rise': ('air', 'stand', 'air', 'mid', 0),
        'peer': ('fold', 'peer', 'stand', None, 0)}

# from each pose on: what, column (0 the left place, 1 the right), height, facing left, rows nearer
LEFT = {0: ('up', 0.16, 0.86), 1: ('high', 0.2, 1.0), 2: ('up', 0.16, 0.86), 3: ('level', 0, 0.55), 4: ('land', 0), 5: ('bowhalf', 0),
        6: ('stand', 0), 9: ('call', 0), 11: ('half', 0), 12: ('step', -0.16, 0, True, 1), 13: ('half', -0.26, 0, True, 1),
        14: ('step', -0.1, 0, False, 1), 15: ('half', -0.05), 16: ('stand', 0), 22: ('peer', 0), 25: ('stand', 0), 28: ('dip', 0), 29: ('nod', 0),
        30: ('lift', 0), 31: ('rise', 0.16, 0.82)}
RIGHT = {0: ('bow', 1, 0, True), 5: ('dip', 1, 0, True), 6: ('stand', 1, 0, True), 7: ('bow', 1, 0, True),
         8: ('stand', 1, 0, True), 10: ('call', 1, 0, True), 12: ('half', 1, 0, True, -1), 13: ('step', 1.05, 0, False, -1),
         14: ('half', 1, 0, False, -1), 15: ('grab', 1), 16: ('toss', 1), 18: ('stand', 1), 22: ('peer', 1), 25: ('stand', 1),
         28: ('dip', 1), 29: ('nod', 1), 30: ('bow', 1, 0, True)}
# the young one: what, rows off the snow, facing left
CHICK = {0: ('stand', 0, True), 18: ('bend', 0, True), 19: ('crouch', 0, True), 20: ('wide', 5, True), 21: ('tilt', 6, False), 22: ('sit', 0, False, -1),
         24: ('rest', 0, False, -1), 25: ('stand', 0, False), 26: ('bend', 0, True, -5), 27: ('toss', 0, True, -5), 29: ('stand', 0, True, -1)}
# the tuft: its shape, its column and its rows above the snow
GRASS = {0: ('lie', 48, 0), 15: ('side', 48, 1), 16: ('fan', 47, 27), 17: ('side', 50, 29), 18: ('down', 51, 11), 19: ('lie', 48, 0),
         27: ('fan', 51, 16), 28: ('side', 48, 9), 29: ('lie', 48, 0)}


def now(track, p):
    return track[max(k for k in track if k <= p)]


def shadow(f, x, y, w, a):
    """A bird's soft blue shadow, which reaches toward the viewer, away from the sun."""
    for j in range(3):
        for i in range(N):
            d = abs(i + 0.5 - x) / (w * (1 - 0.18 * j))
            if d < 1 and (i, y + j) in f:
                f[(i, y + j)] = mix(f[(i, y + j)], '#8296C2', a * (1 - 0.28 * j) * min(1.0, (1 - d) * 2.5))


def dancer(f, L, what, at, up=0.0, left=False, near=0):
    x = int(round(L['left'] + (L['right'] - L['left']) * at)) + left   # a bird that turns round keeps its feet in place
    y = L['foot'] + near
    shadow(f, x + 0.5, y, 7.5 - 2.5 * up, 0.75 - 0.35 * up)
    body, neck, legs, wings, sink = KEYS[what]
    stand(f, crane(body, neck, legs, wings, sink, L['span']), x, y - int(round(L['leap'] * up)), left)


def small(f, L, what, up, left, dx=0):
    x, y = L['young'] + dx, L['foot'] + 1
    shadow(f, x + 0.5, y, 5.0, 0.65 - 0.05 * up)
    x0, y0, rows = YOUNG[what]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = (x - x0 - i if left else x + x0 + i, y - up + y0 + j)
            if ch != '.' and q in f:
                f[q] = INK[ch]


def paint_frame(p, art, still):
    L = ART if art else FACE
    f = dict(still)
    alders(f, L)
    field(f, L)
    stream(f, L)
    mist(f, L, p, art)
    steam(f, L, p, art)
    a, b = now(LEFT, p), now(RIGHT, p)
    for who in sorted((b, a), key=lambda w: w[4] if len(w) > 4 else 0):
        dancer(f, L, *who)
    d = p - 22
    if 0 <= d < 4:
        for way in (-1, 1):
            cloud(f, L['young'] + way * (7 + 0.9 * d), L['foot'] - 1.5 - 0.9 * d, 4.4 + 0.6 * d, 3.4 + 0.5 * d, [1.0, 0.85, 0.5, 0.22][d], 61 + way, under=0.9)
    small(f, L, *now(CHICK, p))
    what, x, up = now(GRASS, p)
    rows = TUFT[what]
    x += L['right'] - 40 if 15 <= p < 18 else 0
    pk.sprite(f, x - 2, L['foot'] + 1 - up - len(rows) + 1, rows, STRAW)
    for start, x in ((9, L['left'] + 3), (11, L['right'] - 3)):       # a breath each in the cold, one after the other
        d = p - start
        if 0 <= d < 3:
            cloud(f, x + 2.6 + 1.1 * d, L['foot'] - 28.6 - 0.8 * d, 2.3 + 0.6 * d, 1.7 + 0.4 * d, [0.95, 0.6, 0.25][d], 51 + start)
    return f


def compose(art):
    still = backdrop(ART if art else FACE)
    poses = [paint_frame(p, art, still) for p in range(POSES)]
    return [poses[pose(k)] for k in range(FRAMES)]


def paint(v):
    pk.press(v, compose(v.art), 'story')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, skies={'morning mist': SKY},
                                 keep=[stops_colour(SKY, y) for y in range(40)] + list(INK.values()) + list(STRAW.values()))
    pk.finish(problems, code)
