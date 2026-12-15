"""lake-powell: Lake Powell, a design of the Arizona series.

The picture. A clear, bright morning in a red-rock cove. Smooth, sheer walls of salmon and red sandstone overlap like
the wings of a stage round a pocket of still blue-green water, and part on the left of the middle, where the lake opens
to a strip of far blue water and low, flat mesas. The walls are tall and rounded; long dark streaks of desert varnish
run down them, and near the water the stone is bleached a paler salmon, in broken patches, where the lake once stood
higher. The sun comes from the left, so the near left wall is in violet shade and the others glow. Two houseboats, one
large and one small, are nosed up to a little beach of pink sand, each on a thin line: long, low, white boats on
pontoons, with an open upper deck and a rail, uneven windows, a porch at the bow, and on the large one a yellow awning
and slide at the stern. The water runs from deep teal under the walls to bright turquoise over the sand, and the red
walls lie in it in soft, broken, level bars.

The cove is an invented one. It has no arch, no lone dome of a mountain and no lone butte on its skyline.

Something alive. A great blue heron crosses once, low and steady over the open near water, from the left edge to the
right: slate-blue and slim, its neck folded, its legs trailing, both broad bowed wings rowing slowly, its soft shadow on
the water well below it. Nothing else reaches down into its rows (`OPEN`). The boats
rock by one pixel, slowly and not together. Light thrown up by the water moves softly over the shaded wall, and
the bars of the walls' reflection slide a pixel and back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the heron over the open water at the right, clear of the
boats. The heron is a set of hand-drawn sprites, always in side view, moved by whole pixels and never turned. A wing
never lies straight across the body, which would make a cross.

The face. The clock and the date, the Arizona series' warm white and apricot gold, sit on still deep-blue sky. The walls
rise past it in the side columns only, at unlike heights; the rock between them stays at row 28 or lower, and nothing
changes at x 10-54 above row 28. The art version raises the walls.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'lake-powell'
FRAMES, SPEED = 48, 200
META = {"title": "Lake Powell", "category": "nature",
        "description": "Houseboats lie moored in a red-rock cove on Lake Powell, in still blue-green water, while a great "
                       "blue heron flies low across it. #arizona #lakepowell #pixelart"}
TEXT = ('#FFFAF0', '#FFD092')             # the Arizona series' pair

pk.register_ramps({
    # the series' clear desert day: deep blue overhead to a warm pale horizon
    'az_sky': pk.make_ramp(['#0A2060', '#103480', '#1846A0', '#2A60BC', '#5A90D8', '#9CB8E4', '#DCCCDC', '#FADCC0',
                            '#FFECC4']),
    # smooth sandstone by day: plum shade, brick, red, salmon, a pale peach light
    'az_powell_wall': pk.make_ramp(['#3A1A40', '#642844', '#963C42', '#C4543F', '#E27A50', '#F4A274', '#FFCFA2']),
    # the same stone in the shade, lit by the sky and the water
    'az_powell_shade': pk.make_ramp(['#2A1844', '#46244E', '#6A3456', '#8E4A5C', '#B46A68', '#DC9A84', '#FFD2AC']),
    # the cove: deep blue-green under the walls, teal, turquoise, a pale glint
    'az_powell_water': pk.make_ramp(['#062A4C', '#0A4668', '#0C6A84', '#14929E', '#34B8B8', '#72D8CC', '#C4F4E2']),
    # the open lake, far off
    'az_powell_lake': pk.make_ramp(['#123C84', '#1E5CA8', '#3A82C4', '#78B0DC', '#C0DCEA']),
    # beach sand: rose shade, pink-gold, cream
    'az_powell_sand': pk.make_ramp(['#7A4456', '#B87064', '#E4A47C', '#F8CE9C', '#FFEBC6']),
    # mesas far off: hazy mauve, rose
    'az_powell_far': pk.make_ramp(['#6C5490', '#9470A0', '#BE8CA4', '#E4B0AC', '#F8D2BC']),
})


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def tone(ramp, step):
    return arr(pk.shade(ramp, step))


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = math.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - math.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1, features about `scale` pixels across."""
    fx, fy = x / scale, y / scale
    x0, y0 = math.floor(fx), math.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def along(pts, x):
    return float(np.interp(x, [p[0] for p in pts], [p[1] for p in pts]))


# ---- the sky

def sky_stops(art):
    S = [(0, 0.8), (10, 1.3), (20, 2.6), (26, 4.9), (31, 7.4), (63, 7.8)] if art else \
        [(0, 0.8), (12, 1.5), (25, 2.8), (28, 4.2), (31, 6.2), (35, 7.4), (63, 7.8)]
    return [(y, pk.shade('az_sky', s)) for y, s in S]


# ---- the walls

HORIZON = {True: 32, False: 35}              # the far lake's first row

# Far to near. top and foot: (column, row) points of the rim and of the water's edge; folds: the columns where one
# rounded buttress ends and the next begins; varnish: (column, width, rows below the rim where it starts, length,
# strength); light: the stone's mean step; ring: rows of pale band
WALLS = {
    True: [
        dict(ramp='az_powell_wall', light=5.1, ring=2, folds=[10, 19, 25],
             top=[(10, 17), (18, 17), (21, 18), (23, 20), (24, 23)], foot=[(10, 35), (24, 34)],
             varnish=[(15, 2, 2, 12, 2.2), (22, 1, 3, 9, 1.4)]),
        dict(ramp='az_powell_wall', light=5.4, ring=2, folds=[32, 40, 52],
             top=[(32, 19), (33, 16), (35, 14), (40, 13), (46, 13), (52, 12)], foot=[(32, 34), (52, 36)],
             varnish=[(35, 2, 2, 12, 2.4), (39, 1, 1, 7, 1.4), (43, 2, 2, 17, 2.0)]),
        dict(ramp='az_powell_wall', light=5.0, ring=3, folds=[45, 56, 68],
             top=[(45, 11), (46, 7), (48, 4), (52, 2), (58, 1), (66, 0)], foot=[(45, 37), (66, 41)],
             varnish=[(48, 2, 3, 17, 2.2), (53, 3, 1, 24, 2.6), (58, 1, 3, 9, 1.4), (61, 3, 2, 19, 2.4)]),
        dict(ramp='az_powell_shade', light=4.5, ring=3, folds=[-6, 6, 15], caustic=True,
             top=[(-2, -6), (9, -3), (11, 0), (13, 4), (14, 9)], foot=[(-2, 44), (14, 39)],
             varnish=[(1, 2, 10, 22, 1.2), (8, 3, 7, 22, 1.2)]),
    ],
    False: [
        dict(ramp='az_powell_wall', light=6.2, ring=2, folds=[8, 16, 22],
             top=[(8, 29), (16, 29), (19, 30), (21, 32)], foot=[(8, 38), (21, 37)],
             varnish=[(12, 2, 1, 8, 2.2), (18, 1, 2, 6, 1.4)]),
        dict(ramp='az_powell_wall', light=6.7, ring=2, folds=[30, 38, 47, 58],
             top=[(30, 32), (31, 30), (33, 29), (40, 28), (58, 28)], foot=[(30, 37), (58, 40)],
             varnish=[(34, 2, 1, 8, 2.4), (41, 2, 1, 10, 2.0), (48, 2, 1, 7, 2.2), (51, 1, 2, 5, 1.3)]),
        dict(ramp='az_powell_wall', light=6.4, ring=3, folds=[55, 62, 70],
             top=[(55, 21), (56, 17), (58, 14), (61, 13), (66, 12)], foot=[(55, 41), (66, 44)],
             varnish=[(58, 2, 3, 15, 2.4), (62, 2, 2, 19, 2.2)]),
        dict(ramp='az_powell_shade', light=4.7, ring=3, folds=[-5, 5, 10], caustic=True,
             top=[(-2, 1), (4, 2), (7, 5), (9, 11)], foot=[(-2, 46), (9, 41)],
             varnish=[(1, 2, 6, 22, 1.6), (6, 2, 7, 17, 1.4)]),
    ],
}


def fold(w, x):
    """How a buttress turns to the light at column x: brightest left of its middle, falling into a crease at its end."""
    f = w['folds']
    for a, b in zip(f, f[1:]):
        if a <= x < b:
            u = (x + 0.5 - a) / (b - a)
            return 1.35 * math.cos(math.pi * (u - 0.32) * 1.2) - 0.6
    return 0.0


def crease(w, x):
    """Whether column x lies where one buttress steps back behind the next."""
    return any(b - 1.5 <= x < b + 0.5 for b in w['folds'][1:])


def walls(art):
    """{(x, y): (ramp, step, how much the water's light plays on it)} and each column's water edge."""
    out, edge = {}, {}
    for n, w in enumerate(WALLS[art]):
        for x in range(max(0, w['top'][0][0]), min(N - 1, w['top'][-1][0]) + 1):
            t, f = int(round(along(w['top'], x))), int(round(along(w['foot'], x)))
            edge[x] = f
            for y in range(max(0, t), f):
                d, up = y - t, f - 1 - y
                # the folds swing a little as they fall
                s = w['light'] + fold(w, x + w.get('lean', 0.05) * (y - 30))
                s += 1.0 * (vn(x * 0.4, y + 0.35 * x, 5.0, 9 + n) - 0.5)          # faint sweeping beds
                bed = (y + 0.34 * x + 5.0 * vn(x, n, 13.0, 19) + 3.0 * n) % 8.5
                s -= 0.9 * (1 - bed) if bed < 1 else 0                                  # a long sweeping seam
                if d < 2 and t > 0:
                    s += 1.3 - 0.5 * d                                                  # the rounded rim
                for vx, vw, a, ln, k in w['varnish']:
                    c = vx + 0.9 * (vn(vx, y, 8.0, 13) - 0.5)
                    if a <= d < a + ln and c - 0.5 <= x < c - 0.5 + vw:
                        s -= k * min(1.0, (d - a + 1) / 2.0) * min(1.0, 1.35 * (1 - (d - a) / ln) + 0.15)
                s -= 0.5 * max(0.0, 1 - up / 9.0)
                # the band the high water bleached: the stone's own colour, paler, its edges wandering, gone in creases
                low = w['ring'] * 0.5 - 0.6 + 1.6 * (vn(x, n, 3.4, 23) - 0.5)
                high = low + w['ring'] + 1.5 * (vn(x, n + 40, 4.2, 25) - 0.5)
                if low <= up < high and not crease(w, x) and vn(x, n + 80, 3.0, 27) > 0.2:
                    s = max(s, w['light'] - 0.2) + (2.1 if w['ramp'] == 'az_powell_wall' else 1.2)
                out[(x, y)] = (w['ramp'], s, 1.0 if w.get('caustic') else 0.0)
    return out, edge


# the tableland beyond the open lake: long level tops, one wide step
MESA = {True: [(20, 29), (27, 29), (28, 30), (36, 30)], False: [(18, 32), (25, 32), (26, 33), (36, 33)]}


# ---- the beach

# a small fan of sand at the wall's foot, between the boats, by row: (row, its left column, its right column)
BEACH = {True: [(35, 43, 51), (38, 41.6, 51), (41, 40, 51), (44, 37.6, 51), (46, 36, 52), (47, 36.6, 51.6),
                (48, 38, 50), (49, 41, 47)],
         False: [(38, 43, 51), (41, 41.6, 51), (44, 40, 51), (47, 37.6, 51), (48, 36, 52), (49, 36.6, 51.6),
                 (50, 39, 50), (51, 41, 47)]}
# the red rock the large boat's line is tied to: (column, row) of rows of light to shade
STONES = {True: [(44, 42, ['75', '42'])], False: [(43, 45, ['75', '42'])]}


def beach(art):
    pts = BEACH[art]
    out = {}
    for y in range(pts[0][0], pts[-1][0] + 1):
        a = float(np.interp(y, [q[0] for q in pts], [q[1] for q in pts])) + 0.8 * (vn(1, y, 2.0, 31) - 0.5)
        b = float(np.interp(y, [q[0] for q in pts], [q[2] for q in pts])) + 0.8 * (vn(2, y, 2.0, 33) - 0.5)
        for x in range(int(round(a)), min(N - 1, int(round(b))) + 1):
            u = (x - a) / (b - a)
            s = 7.6 - 2.6 * smoothstep((u - 0.35) / 0.6) + 1.4 * (vn(x * 0.5, y, 2.6, 35) - 0.5)
            out[(x, y)] = ('az_powell_sand', s)
    for x, y in list(out):
        if (x, y + 1) not in out:
            out[(x, y)] = ('az_powell_sand', 3.6)              # the damp edge
    for x0, y0, rows in STONES[art]:
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != '.':
                    out[(x0 + i, y0 + j)] = ('az_powell_wall', float(ch))
    return out


# ---- the houseboats

# Hand-drawn, bow to the right. A and a the awning and its shaded edge, p posts and rail, W the upper deck's lit edge, c
# the cabin, v its shaded end under the deck, g window, G its glint, B the painted stripe, d the deck, P and q the
# pontoon's lit top and its dark side, Y and y the slide
BIG = ['.......AAAAAAAAAA.......',
       '.......aaaaaaaaaa.......',
       '.......p........p.......',
       '...pppppppppppppppppppp.',
       '...p..p...p....p...p..p.',
       '..YWWWWWWWWWWWWWWWWWWWW.',
       '..Ycccccccccccccccv...p.',
       '.YYcgGcccgggGgccggv...p.',
       '.Y.cggcccgggggccggv...p.',
       'YY.BBBBBBBBBBBBBBBB...p.',
       'y..ddddddddddddddddddddd',
       '...PPPPPPPPPPPPPPPPPPPPP',
       '....qqqqqqqqqqqqqqqqqq..']
# the small one lies the other way round, bow to the left
SMALL = ['...pppppppppp..',
         '...p...p....p..',
         '.WWWWWWWWWWWWWW',
         '.p..vccccccccc.',
         '.p..vgGgccggcc.',
         '.p..vBBBBBBBBB.',
         'ddddddddddddddd',
         '.PPPPPPPPPPPPPP',
         '...qqqqqqqqqqq.']
COAT = {'A': '#FFD458', 'a': '#D08C38', 'p': '#E8E4EC', 'W': '#FFFDF2', 'c': '#FFF2DC', 'v': '#B8A4B8', 'g': '#24406C',
        'G': '#7CC4DC', 'B': '#2C68C0', 'd': '#A898A8', 'P': '#DDE4EA', 'q': '#4A5878', 'Y': '#FFC93C', 'y': '#E09030'}
SMALL_COAT = dict(COAT, B='#F0A030', W='#FFF8E8', c='#F8E6D0')
# (its rows, its colours, left column, the row of its pontoon's dark side, the poses in which it sits a row lower)
BOATS = {True: [(SMALL, SMALL_COAT, 49, 44, ((9, 16), (23, 30))), (BIG, COAT, 15, 48, ((5, 14),))],
         False: [(SMALL, SMALL_COAT, 49, 46, ((9, 16), (23, 30))), (BIG, COAT, 15, 50, ((5, 14),))]}
LINES = {True: [((38, 45), (43, 42)), ((50, 41), (48, 39))], False: [((38, 47), (42, 45)), ((50, 43), (48, 41))]}
OPEN = {True: 52, False: 53}                 # from this row down lies nothing but open water: the heron's


def boats(art, p):
    """{(x, y): colour} for both boats, and {(x, y): (colour, strength)} for their mirrors."""
    out, mirror = {}, {}
    for rows, coat, x0, foot, dips in BOATS[art]:
        dip = int(any(a <= p < b for a, b in dips))
        n = len(rows)
        wide = len(rows[0])
        for i in range(wide):
            col = [(foot - n + 1 + j, coat[r[i]]) for j, r in enumerate(rows) if r[i] in coat]
            for y, c in col:
                if y + dip <= foot:
                    out[(x0 + i, y + dip)] = c
            # its mirror: cabin and deck, shortened, in level bars
            body = [c for y, c in col if y >= foot - 8]
            if len(body) < 4:
                continue
            for j, (at, k) in enumerate([(-3, 0.60), (-5, 0.50), (-7, 0.22)]):
                if foot + 1 + j >= OPEN[art] - (1 if art else 0):
                    break
                c = body[max(-len(body), at)]
                if c == coat['B'] and coat is SMALL_COAT:
                    c = coat['W']                                            # orange in blue water turns olive
                x = x0 + i + slide(foot + 1 + j, p)
                mirror[(x, foot + 1 + j)] = (c, k * (0.6 if i in (0, wide - 1) else 1.0))
    return out, mirror


# ---- the water

def slide(y, p):
    """How far a pair of rows of the mirror is slid: 0 or 1 pixel one way or the other, out and back once a loop."""
    return int(round(0.95 * math.sin(2 * math.pi * (p // 2 * 2 / BEATS + (y // 2) * 0.23))))


def depth(art, x, y):
    """The water's own step at (x, y): deep under the walls, turquoise over the sand toward us."""
    h = HORIZON[art]
    s = along([(h, 2.6), (h + 4, 3.0), (h + 10, 4.2), (h + 16, 5.9), (h + 20, 6.7), (63, 6.6)] if art else
              [(h, 2.6), (h + 3, 3.2), (h + 9, 4.8), (h + 14, 6.2), (h + 18, 7.0), (63, 6.8)], y)
    small = BOATS[art][0]
    s += max(0.0, 5.9 - s) * smoothstep((x - 48) / 4.0) * (y >= small[3] - 2)         # bright under the small boat
    return s + 0.9 * (vn(x * 0.35, y, 3.0, 41) - 0.5)


def water(im, art, p, edge, stone):
    """Each column mirrors its own wall at its own water's edge, in level bars that break up toward us."""
    h = HORIZON[art]
    tall = 1.5 if art else 0.9
    for x in range(N):
        e = edge.get(x, h)
        for y in range(e, N):
            xs = min(N - 1, max(0, x + slide(y, p)))
            es = edge.get(xs)
            if es is not None and y < es:
                es = None
            c = tone('az_powell_water', depth(art, x, y))
            if es is None:
                far = max(0.0, 1 - (y - h) / 8.0)
                c = c + (tone('az_powell_lake', 4.4 + 0.5 * (y - h)) - c) * smoothstep(1.3 * far)
            else:
                j = y - es
                src = (xs, es - 1 - int(round(j * tall)))
                if src in stone and j >= 0:
                    r = stone[src] * np.array([0.84, 0.66, 0.80]) + np.array([0, 4, 14])
                    far = j / (15.0 if art else 11.0)
                    bar = vn(xs * 0.42, y * 1.0, 1.7, 48) - 0.55 * far               # level bars, rarer toward us
                    k = 0.86 * smoothstep((bar - 0.08) / 0.16) * smoothstep((1.0 - far) / 0.35)
                    k *= smoothstep((OPEN[art] - y) / 3.0)
                    if x >= 48 and y >= BOATS[art][0][3] - 2:
                        k = 0.0                                          # clear water round the small boat
                    if j == 0:
                        c = tone('az_powell_water', max(5.4, depth(art, x, y)))
                        k *= 0.9 * smoothstep((vn(xs, 3, 3.0, 49) - 0.45) / 0.2)     # bright water laps the wall's foot
                    c = c + (r - c) * k
            im[y, x] = c


# ---- the light the water throws on the shaded wall

def ripple(x, y, p):
    """Soft, nearly level lines of light that wander and climb the wall slowly, broken into patches: 0..1. Each turns
    once a loop."""
    t = 2 * math.pi * p / BEATS
    a = math.sin(0.78 * y + 1.5 * math.sin(0.46 * x + 0.10 * y) + t)
    return smoothstep((a - 0.35) / 0.6) * smoothstep((vn(x * 0.7, y, 4.0, 61) - 0.25) / 0.4)


# ---- the heron

# Hand-drawn, flying right. k the dark plume, w the pale head, b bill, n the folded neck's pale bulge, s the pale top of
# the back and the wing's leading edge, S slate, D the dark flight feathers along the trailing edge, F the far wing, a
# paler sliver, l the trailing legs
HERON = {
    'up': ['..DD....FF........',
           '..DDSs..FFF.......',
           '...DDSSs.FF.......',
           '....DDSSsFF.......',
           '.....DDSSss.kw....',
           'lllllssSSSSnwwbbb.',
           '......SSSSSnn.....',
           '..................',
           '..................',
           '..................',
           '..................'],
    'level': ['..................',
              '....FFFFF.........',
              '..SSSsssssF.......',
              '.DDDDDSSSSs.......',
              '........SSS.kw....',
              'lllllssSSSSnwwbbb.',
              '......SSSSSnn.....',
              '..................',
              '..................',
              '..................',
              '..................'],
    'down': ['..................',
             '..................',
             '..................',
             '..................',
             '............kw....',
             'lllllssssssnwwbbb.',
             '......SSSSSnn.....',
             '.....DSSSs.FF.....',
             '....DDSSs...F.....',
             '....DDSs....F.....',
             '...DDD............'],
}
BIRD = {'k': '#2C3656', 'w': '#FBF8F0', 'b': '#C2AE74', 'n': '#D4D8E6', 's': '#7082AC', 'S': '#465880', 'D': '#242D4E',
        'F': '#7484B0', 'l': '#463A54'}
BEAT = ['up', 'up', 'level', 'down', 'down', 'level']
STEP = 3                                     # columns a pose
START = 45                                   # its left column in frame 0
WIDE = 17
SHADOW = 63                                  # the row of its soft shadow on the water


def flight(p):
    """The heron's left column and its wings at pose p, or None while it is away."""
    lap = BEATS * STEP
    x = (START + STEP * p + WIDE) % lap - WIDE
    return (x, BEAT[p % 6]) if x < N else None


def heron(im, art, p):
    f = flight(p)
    if not f:
        return
    x0, wings = f
    y0 = OPEN[art]
    for i, k in enumerate((0.2, 0.42, 0.55, 0.55, 0.55, 0.55, 0.42, 0.2)):       # its soft shadow, well below it
        if 0 <= x0 + 5 + i < N:
            im[SHADOW, x0 + 5 + i] += (arr('#1C5C7C') - im[SHADOW, x0 + 5 + i]) * k
    for j, r in enumerate(HERON[wings]):
        for i, ch in enumerate(r):
            x = x0 + i
            if ch in BIRD and 0 <= x < N and 0 <= y0 + j < N:
                im[y0 + j, x] = arr(BIRD[ch])


_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        for x in range(MESA[art][0][0], MESA[art][-1][0]):
            t = int(round(along(MESA[art], x)))
            for y in range(t, HORIZON[art]):
                sky[y, x] = tone('az_powell_far', 6.4 if y == t else 4.2)
        _STILL[art] = (sky, *walls(art), beach(art))
    return _STILL[art]


def frame_at(p, art):
    sky, rock, edge, sand = still(art)
    im = sky.copy()
    stone = {}
    for (x, y), (ramp, s, play) in rock.items():
        im[y, x] = stone[(x, y)] = tone(ramp, s)
        if play:
            near = max(0.0, 1 - (edge[x] - y) / (24.0 if art else 22.0))
            im[y, x] = tone(ramp, s + 2.3 * play * near * ripple(x, y, p // 2 * 2))
    water(im, art, p, edge, stone)
    hulls, mirror = boats(art, p)
    for (x, y), (c, k) in mirror.items():
        if 0 <= x < N and y < N:
            im[y, x] += (arr(c) - im[y, x]) * k
    for (x, y), (ramp, s) in sand.items():
        im[y, x] = tone(ramp, s)
    for a, b in LINES[art]:
        for x, y in pk.line(*a, *b):
            im[y, x] = arr('#6A4458')
    for (x, y), c in hulls.items():
        im[y, x] = arr(c)
    heron(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cove')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 40, 2)}
    keep |= {pk.stops_colour(sky_stops(True), y) for y in range(0, 33)} | {BIRD[c] for c in 'wbSD'}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': sky_stops(False)[:3]}, keep=keep)
    pk.finish(problems, code)
