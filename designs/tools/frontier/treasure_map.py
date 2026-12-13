"""treasure-map: Treasure Map, a design of Film II: Frontier and Adventure (undated).

The picture. An old parchment lies on a dark wooden table by candlelight: cream and honey paper,
its top still rolled, its edges scorched and torn. Everything on it is drawn in sepia ink: a small
ship, a fat sea serpent, curling waves, a ring of little mountains, squiggles for writing. In its
middle is an inked island, and the island is alive: colour wells up inside the ink until there is
turquoise water, a ring of white sand, jungle and one round green mountain with a smoking top,
while the rest of the map stays ink on paper. Round the edge: a brass candlestick, a spyglass, a
gold coin with a plain face and a feather pen. No cross marks the treasure, only a drawn chest.

The story, once a loop (48 frames at 200 ms; the file begins at START, with the island awake, so that
a thumbnail of its first frame shows the idea):
- the map lies still, all ink, and the candle hums;
- colour spreads from the island's middle to its shore, and the path lights up dot by dot, from
  the beach over a bridge and round the mountain to the chest;
- the ship sails along its wave, the serpent pops up in its way, they look at each other, and the
  serpent moves aside;
- the chest opens and its gold light falls on the sand, the paper and the candlestick. A crab
  looks in, puts on a crown and walks off with it into the water;
- the chest shuts, the colour drains from the shore inwards, the dots go out, the ship turns and
  sails home.

How it is painted: every thing on the island is drawn twice with the same shape, once in ink and
once in colour (Sheet.put), and wake() says how far each pixel has come from the one to the other.

The face keeps the clock and date on an even stretch of paper; the island lies below row 28. In the
art version the island is larger and higher, with a compass ring and the ring of mountains above."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frontier_kit as fk  # noqa: E402
from frontier_kit import N, mix, noise, rgb, line, smoothstep  # noqa: E402

SLUG = 'treasure-map'
FRAMES = 48
SPEED = 200
META = {"title": "Treasure Map", "category": "creative",
        "description": "An old map by candlelight: its inked island wakes in full colour, a dotted path "
                       "lights up, and a crab finds a crown in the treasure chest. "
                       "#treasuremap #adventure #pixelart"}
# The clock and date in dark ink: this face is pale paper, not one of the series' deep skies.
TEXT = ('#0B1238', '#4A0A24')

# ---- colours

PAPER = '#F0D69A'
PALE = '#F9E8BC'
HONEY = '#E2BA74'
AMBER = '#C88E4A'
SCORCH = '#7E4522'
CHAR = '#42200F'
INK, INK1, INK2, INK3 = '#4A2412', '#7C4826', '#AC7840', '#D6AC6A'
WOOD = ['#1C0F14', '#2A1719', '#3B211E', '#532F25', '#74442E', '#9A6038']
BRASS = ['#4E2A12', '#8A5218', '#C98A24', '#F2C040', '#FFE88A', '#FFFBD8']

SAND, SAND_LT, SAND_DK = '#FFEDC0', '#FFFAE4', '#E9C688'
WET = '#E2C08A'
FOAM = '#F6FFFA'
SEA = ['#A6F2DC', '#54DCD0', '#1FBCC8', '#1592B8', '#1872A0']
LEAF = ['#0E4A3A', '#17703C', '#2F9A3A', '#66C23C', '#B4E44E']
HILL = ['#1B6A44', '#2C8A44', '#4DAE44', '#82CF4C', '#C6EE6A']
TRUNK, TRUNK_DK = '#B8743C', '#7C4628'
GOLD = '#FFD048'
DOT = '#FF3B2E'

# ---- when things happen (frames of the story; the loop is joined at START)

START = 26                                 # the written loop's first frame, which may be its thumbnail: the island alive

WAKE, WAKE_SPAN, SOFT = 2, 8.0, 4.0        # the colour sets out; frames to the shore; a pixel's own frames
DRAIN, DRAIN_SPAN = 36, 6.5
DOTS = 9                                   # the first dot lights; one more each frame
AJAR, OPEN, CLOSING, SHUT = 20, 23, 35, 38
GLOW_UP, GLOW_DOWN = 20, 33
SHIP = {0: (0, 1), 6: (1, 1), 9: (2, 1), 27: (3, 1), 30: (4, 1), 33: (5, 1), 36: (5, -1), 39: (3, -1),
        42: (1, -1), 45: (0, -1)}          # frame: (px along its wave, the way it faces)
SERPENT = {0: (10, 0), 12: (5, 0), 15: (0, 0), 24: (1, 2), 27: (0, 4), 33: (5, 4), 36: (10, 2), 39: (10, 0)}   # (sunk, aside)

def at(table, k):
    return table[max(f for f in table if f <= k)]


def luma(c):
    r, g, b = rgb(c)
    return 0.299 * r + 0.587 * g + 0.114 * b


# ---- the two layouts

FACE = dict(cx=34.0, cy=40.8, rx=18.2, ry=7.8, sea=3.6,
            hill=(30.5, 30, 43, 8.8),
            back=[(21.5, 38, 3.2), (41.0, 37, 3.4), (37.5, 35.5, 2.6)],
            front=[(21.8, 41.5, 2.6)],
            palms=[(18, 45, -1, 6), (47, 40, 1, 6)],
            river=[(27, 41), (26, 44), (27, 47), (26, 51)], bridge=(26, 45),
            path=[(19, 47), (23, 46), (29, 45), (31, 42), (27, 38), (29, 34), (34, 33), (37, 37), (37, 40)],
            chest=(33, 41), crab=(46, 43), strip=61,
            ring=None, marks=[(13, 29, 8), (13, 32, 5)], compass=None)
ART = dict(cx=34.0, cy=29.6, rx=18.8, ry=13.2, sea=4.6,
           hill=(31.5, 10, 32, 11.0),
           back=[(20.5, 25.5, 4.2), (43.5, 24, 4.2), (39.5, 20, 3.2)],
           front=[(19.8, 31, 3.6), (39.5, 30.5, 3.0), (24, 33.5, 2.8)],
           palms=[(17, 39, -1, 8), (48, 30, 1, 8), (44, 34, -1, 6)],
           river=[(28, 29), (27, 34), (28, 38), (26, 42), (26, 46)], bridge=(27, 38),
           path=[(19, 41), (23, 39), (30, 38), (33, 34), (28, 29), (26, 23), (30, 18), (36, 19), (39, 25), (39, 30), (37, 33)],
           chest=(33, 34), crab=(45, 38), strip=59,
           ring=(16.0, 9.0), marks=[(13, 45, 6), (46, 47, 9), (48, 50, 5)], compass=(50.0, 8.0))


def trail(S):
    """The path's dots, every third pixel along it."""
    pts = [q for a, b in zip(S['path'], S['path'][1:]) for q in line(*a, *b)[:-1]]
    return pts[::3]


def coast(S, x, y):
    """How far out (x, y) lies: 0 the island's middle, 1 its shore."""
    dx, dy = (x + 0.5 - S['cx']) / S['rx'], (y + 0.5 - S['cy']) / S['ry']
    th = math.atan2(dy, dx)
    r = 1 + 0.07 * math.sin(3 * th + 0.6) + 0.05 * math.sin(5 * th + 2.0)
    return math.hypot(dx, dy) / r


def out_px(S, x, y):
    """Pixels beyond the shore (negative inland)."""
    dx, dy = x + 0.5 - S['cx'], y + 0.5 - S['cy']
    d = coast(S, x, y)
    here = math.hypot(dx, dy)
    return here - here / max(d, 1e-3)


class Sheet:
    """The island drawn twice: ink[(x, y)] on the map and col[(x, y)] come alive."""

    def __init__(self):
        self.ink, self.col = {}, {}
        self.own = set()                   # the chest and the crab, which the gold does not wash out

    def put(self, x, y, col, ink=None):
        if 0 <= x < N and 0 <= y < N:
            if col:
                self.col[(x, y)] = col
            if ink:
                self.ink[(x, y)] = ink


# ---- the island

def water(s, S, lap):
    """The shallows and the beach: foam that laps in and out by a pixel, pale to deep water."""
    for y in range(N):
        for x in range(N):
            o = out_px(S, x, y)
            if o > S['sea']:
                continue
            if o > 0:
                i = 0 if o < 1.2 + lap else 1 if o < 2.2 + lap * 0.5 else 2 if o < S['sea'] - 1.0 else 3
                c = FOAM if 0.2 + lap * 0.8 < o <= 1.2 + lap * 0.6 else SEA[i]
                if lap and o <= 0.9:
                    c = SEA[0]
                s.put(x, y, c, INK1 if o < 1.0 else mix(PAPER, INK3, 0.3) if o < 2 else PAPER)
            else:
                c = WET if o > -0.9 and y > S['cy'] else SAND_DK if o > -1.7 and y > S['cy'] + 3 else SAND
                if c == SAND and (x * 5 + y * 3) % 11 == 0:
                    c = SAND_LT
                s.put(x, y, c, PALE)


def crown(s, cx, cy, r):
    """A clump of jungle: lit at the upper left, scalloped, its ink twin an arc with a wash."""
    for y in range(int(cy - r - 1), int(cy + r + 2)):
        for x in range(int(cx - r - 1), int(cx + r + 2)):
            dx, dy = (x + 0.5 - cx) / r, (y + 0.5 - cy) / (r * 0.86)
            d = math.hypot(dx, dy) + 0.16 * (noise(x, y, 5) - 0.5)
            if d > 1:
                continue
            lit = -0.62 * dx - 0.78 * dy
            i = 4 if lit > 0.62 else 3 if lit > 0.2 else 2 if lit > -0.25 else 1 if lit > -0.68 else 0
            s.put(x, y, LEAF[i], INK1 if d > 0.74 and dy < 0.35 else INK2 if lit < -0.4 else INK3)


def hill(s, S):
    """The round mountain: folds of green lit from the left, and a small crater at its top."""
    cx, top, base, w = S['hill']
    for y in range(top, base + 1):
        v = (y - top + 0.8) / (base - top + 0.8)
        half = w * math.sqrt(max(0.0, 1 - (1 - v) ** 1.75)) + 0.6
        half = max(half, 2.2)
        for x in range(int(math.floor(cx - half)), int(math.ceil(cx + half)) + 1):
            u = (x + 0.5 - cx) / half
            if abs(u) > 1:
                continue
            fold = 0.16 * math.sin(x * 0.95 + (y - top) * 0.35 * (1 if u > 0 else -1))
            t = u + fold
            i = 4 if t < -0.52 else 3 if t < -0.08 else 2 if t < 0.38 else 1 if t < 0.74 else 0
            if v > 0.86:
                i = max(0, i - 1)
            edge = abs(u) > 1 - 1.15 / half
            ink = INK if edge else INK2 if t > 0.3 and (x + y * 2) % 4 == 0 else INK3 if t > 0.34 else PALE
            s.put(x, y, HILL[i], ink)
    c = int(cx)
    for x, col, ink in ((c - 2, '#C98A5A', INK), (c - 1, '#7A3A34', INK1), (c, '#5A2830', INK1), (c + 1, '#7A3A34', INK1), (c + 2, '#8E5648', INK)):
        s.put(x, top, col, ink)
    for x in (c - 2, c - 1, c + 1, c + 2):
        s.put(x, top + 1, '#B47A50' if x < c else '#84503C', INK2)


def river(s, S):
    pts = S['river']
    for a, b in zip(pts, pts[1:]):
        for (x, y) in line(*a, *b):
            if coast(S, x, y) < 1.02:
                s.put(x, y, SEA[2], INK2)
                s.put(x + 1, y, SEA[1], PALE)
    x, y = S['bridge']
    for i in range(-2, 5):
        post = i in (-2, 4)
        s.put(x + i, y - 1, '#7A3C22' if post else None, None)
        s.put(x + i, y, '#F2B466' if i % 2 else '#B86C34', INK)
        s.put(x + i, y + 1, '#7A3C22' if post else '#9A5630', INK if post else INK2)


def palm(s, x, y, lean, h, sway):
    """A palm: a curved trunk and a head of drooping fronds; sway moves the head a pixel."""
    tx = x
    for i in range(h):
        t = i / (h - 1)
        tx = int(round(x + lean * 2.2 * t * t + sway * (t > 0.8)))
        s.put(tx, y - i, TRUNK if i % 2 else TRUNK_DK, INK)
    for j, row in enumerate(("..hhg.hgg..", ".hggghggggd", "hgg.gdgd.gd", "hg..g..d..d", "g.........d")):
        for i, ch in enumerate(row):
            if ch != '.':
                s.put(tx - 5 + i + (sway if j > 2 else 0), y - h - 1 + j, LEAF[{'h': 4, 'g': 2, 'd': 1}[ch]], {'h': INK1, 'g': INK2, 'd': INK1}[ch])


CHEST = {
    'shut': ["..........",
             "..........",
             ".kkkkkkkk.",
             "krRRggRRrk",
             "kkkkggkkkk",
             "krRRggRRrk",
             "krrrrrrrrk",
             ".kkkkkkkk."],
    'ajar': ["..........",
             ".kkkkkkkk.",
             "krRRggRRrk",
             "kkkkkkkkkk",
             "kYYYYYYYYk",
             "krRRggRRrk",
             "krrrrrrrrk",
             ".kkkkkkkk."],
    'open': [".kkkkkkkk.",
             "krRRRRRRrk",
             "krddddddrk",
             "kYWYYWYYWk",
             "kYYYWYYYYk",
             "krRRggRRrk",
             "krrrrrrrrk",
             ".kkkkkkkk."]}
CHEST_COL = {'k': '#4A1C1E', 'r': '#94402A', 'R': '#CC6A36', 'g': '#FFD24A', 'd': '#5E2824', 'Y': '#FFC832', 'W': '#FFF6C0'}
CHEST_INK = {'k': INK, 'r': INK3, 'R': PALE, 'g': INK1, 'd': INK2, 'Y': PALE, 'W': PALE}


def chest(s, S, pose):
    x0, y0 = S['chest']
    for j, row in enumerate(CHEST[pose]):
        for i, ch in enumerate(row):
            if ch != '.':
                s.put(x0 + i, y0 + j, CHEST_COL[ch], None)
                s.own.add((x0 + i, y0 + j))
    for j, row in enumerate(CHEST['shut']):
        for i, ch in enumerate(row):
            if ch != '.':
                s.put(x0 + i, y0 + j, None, CHEST_INK[ch])


CRAB = ["r.w.w.r",
        "rrkrkrr",
        ".rRRRr.",
        "r.r.r.r"]
CRAB2 = ["r.w.w.r",
         "rrkrkrr",
         ".rRRRr.",
         ".r.r.r."]
CRAB_COL = {'r': '#E0302C', 'R': '#FF6A4A', 'w': '#FFFFFF', 'k': '#2A0A18', 'G': '#FFC61E', 'J': '#C46408', 'B': '#3A50E0'}
KING = ["J.J.J", "GGBGG"]


def crab(s, S, k):
    """In from the water's edge, a look in the chest, the crown on, and away again."""
    x0, y0 = S['crab']
    if k < 23 or k >= 38:
        return
    x, y, crown_on, rows = ((x0 + 1, y0 + 1, 0, CRAB) if k < 26 else (x0 - 2, y0, 0, CRAB2) if k < 29 else
                            (x0 - 2, y0, 1, CRAB) if k < 32 else (x0, y0, 1, CRAB2) if k < 35 else (x0 + 2, y0 + 1, 1, CRAB[:2]))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.' and out_px(S, x + i, y + j) < S['sea']:
                s.put(x + i, y + j, CRAB_COL[ch])
                s.own.add((x + i, y + j))
    if crown_on:
        for j, row in enumerate(KING):
            for i, ch in enumerate(row):
                if ch != '.':
                    s.put(x + 1 + i, y - 2 + j, CRAB_COL[ch])
                    s.own.add((x + 1 + i, y - 2 + j))


def dots(s, S, k):
    """The path: each dot ink, then lit once, in turn."""
    pts = trail(S)
    for i, q in enumerate(pts):
        u = max(0.0, min(1.0, (k - (DOTS + i * 10 / (len(pts) - 1)) + 1) / 2))
        s.put(*q, mix(mix(s.col.get(q, SAND), '#5A2420', 0.6), DOT, u), INK)


def island(S, k):
    s = Sheet()
    stir = 1 if 14 <= k < 20 or 26 <= k < 32 else 0        # the waves lap and the palms sway on the same frames
    water(s, S, stir)
    for c in S['back']:
        crown(s, *c)
    hill(s, S)
    river(s, S)
    for c in S['front']:
        crown(s, *c)
    dots(s, S, k)
    for x, y, lean, h in S['palms']:
        palm(s, x, y, lean, h, stir)
    chest(s, S, 'shut' if k < AJAR or k >= SHUT else 'open' if OPEN <= k < CLOSING else 'ajar')
    crab(s, S, k)
    return s


def wake(S, x, y, k):
    """How alive the island is at (x, y): 0 ink .. 1 colour, in fifths. It spreads from the middle and
    drains from the shore."""
    r = min(1.25, max(0.0, coast(S, x, y))) / 1.25 + 0.16 * (soft_noise(x, y) - 0.5)
    r = max(0.0, min(1.0, r))
    up = (k - WAKE - r * WAKE_SPAN) / SOFT
    down = (k - DRAIN - (1 - r) * DRAIN_SPAN) / SOFT
    return round(5 * max(0.0, min(1.0, up, 1 - down))) / 5


def soft_noise(x, y, scale=4.0, seed=9):
    gx, gy = x / scale, y / scale
    x0, y0 = int(gx), int(gy)
    tx, ty = smoothstep(gx - x0), smoothstep(gy - y0)
    a, b = noise(x0, y0, seed), noise(x0 + 1, y0, seed)
    c, d = noise(x0, y0 + 1, seed), noise(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def through(ink, col, a):
    """From ink to colour through a pale wash of the colour itself, never darker or lighter than
    the way from the one to the other."""
    if a <= 0:
        return ink
    if a >= 1:
        return col
    lo, hi = sorted((luma(ink), luma(col)))
    w = col
    for p in (0.6, 0.45, 0.3, 0.15):
        t = mix(col, '#FFF6D8', p)
        if lo - 8 <= luma(t) <= hi + 8:
            w = t
            break
    return mix(ink, w, a * 1.6) if a < 0.6 else mix(w, col, (a - 0.6) / 0.4)


# ---- the paper and what is drawn on it

def edges(y):
    """The parchment's left and right edge at row y: torn, with a few burnt bites."""
    l = 9.0 + 0.9 * math.sin(y * 0.42) + 0.8 * (noise(0, y // 2, 3) - 0.5)
    r = 58.2 + 0.9 * math.sin(y * 0.37 + 1.3) + 0.9 * (noise(1, y // 2, 3) - 0.5)
    for by, bl, br in ((29, 1.4, 0), (44, 0, 2.0), (51, 1.8, 0), (36, 0, 0)):
        l += bl * max(0, 1 - abs(y - by) / 2.5)
        r -= br * max(0, 1 - abs(y - by) / 2.5)
    return l, r


def foot(x):
    return 62.8 - 0.8 * math.sin(x * 0.33) - 1.4 * max(0, 1 - abs(x - 40) / 3.0)


def table(f):
    for y in range(N):
        for x in range(N):
            plank = (y + 3) // 13
            g = noise(x // 5, y, 21 + plank)
            c = WOOD[0] if (y + 3) % 13 == 0 else WOOD[3] if (y + 3) % 13 == 1 else WOOD[1] if g > 0.72 else WOOD[2]
            d = math.hypot(x - 4, (y - 20) * 0.7)
            if d < 22:
                c = mix(c, '#B4642C', 0.45 * (1 - d / 22))
            f[(x, y)] = c


def paper(f):
    """The parchment, lit from the candle's side; its top is a roll with a shadow under it."""
    for y in range(3, N):
        l, r = edges(y)
        for x in range(N):
            e = min(x + 0.5 - l, r - x - 0.5, foot(x) - y - 0.5)
            if e < 0:
                if e > -2.2 and x > l:
                    f[(x, y)] = mix(f[(x, y)], '#0C0608', 0.6)          # its shadow on the table
                continue
            if e < 0.9:
                c = CHAR if noise(x // 2, y // 2, 8) > 0.42 else SCORCH
            elif e < 1.9:
                c = SCORCH if noise(x // 2, y // 2, 8) > 0.66 else AMBER
            elif e < 3.0:
                c = HONEY
            else:
                c = PAPER
            f[(x, y)] = c
    for x in range(6, 62):                                              # the roll along its top
        for y, c in enumerate((HONEY, PALE, HONEY, AMBER)):
            if x in (6, 61):
                c = SCORCH if y in (0, 3) else CHAR
            elif x in (7, 60):
                c = AMBER
            f[(x, y)] = c
    for x in range(9, 59):
        if (x, 4) in f and not 12 <= x <= 52:
            f[(x, 4)] = mix(f[(x, 4)], SCORCH, 0.4)


def drawings(f, S):
    """The still ink: the ring of mountains, writing and the compass ring."""
    if S['ring']:
        rx, ry = S['ring']
        for dx, dy in ((-3, -3), (3, -3), (-5, 1), (5, 1), (0, 4)):
            x, y = int(rx + dx), int(ry + dy)
            for q, c in (((x, y - 1), INK), ((x - 1, y), INK1), ((x + 1, y), INK), ((x, y), PALE), ((x - 2, y + 1), INK1), ((x + 2, y + 1), INK),
                         ((x - 1, y + 1), PALE), ((x, y + 1), INK3), ((x + 1, y + 1), INK3)):
                f[q] = c
    for x, y, n in S['marks']:
        for i in range(n):
            if i % 7 < 6:
                f[(x + i, y + (1, 0, 0, 1, 1, 0)[i % 7])] = INK2
    if S['compass']:
        cx, cy = S['compass']
        for y in range(N):
            for x in range(N):
                d = math.hypot(x - cx, y - cy)
                if 3.6 <= d < 4.5:
                    f[(x, y)] = INK if x == cx or y == cy else INK2
        for dx, dy, c in ((1, -3, '#C23420'), (1, -2, '#C23420'), (0, -2, '#E0604A'), (1, -1, '#C23420'), (0, -1, '#E0604A'),
                          (0, 0, INK2), (0, 1, INK), (-1, 1, INK1), (0, 2, INK), (-1, 2, INK1), (-1, 3, INK)):
            f[(cx + dx, cy + dy)] = c


SHIP_ROWS = ["....k.......",
             "...kpk..k...",
             "..kppk.kpk..",
             ".kpppk.kppk.",
             ".kppPk.kpPk.",
             "kppPPkkkPPPk",
             "kkkkkkkkkkkk",
             "kk..k...k..k",
             "khhhhhhhhhhk",
             ".khohohohhk.",
             "..kkkkkkkk.."]
SHIP_COL = {'k': INK, 'p': '#FFF6DC', 'P': INK2, 'h': '#B4793C', 'o': INK}

SERP_HEAD = ["..k.k.......",
             ".kkkkkk.....",
             "kmWWWmmkf...",
             "kmWkWmmmkf..",
             "kmWWWmmmkff.",
             "kkkmmmmmkf..",
             "kkkklmmmkff.",
             ".kkkllmmmkf.",
             "...kllmmmmk.",
             "...kllmmmmmk"]
SERP_LOOK, SERP_NOD = "kmkWWmmmkf..", ("kmmmmmmkf...", "kmmmmmmmkf..", "kmkkkmmmkff.")     # toward the ship; its eyes shut
SERP_BACK = ["...kkkkk......",
             ".kkmmmmmkk....",
             ".kmmmmmmmmk.kk",
             "kmmkkkkkmmkkmk",
             "kmk.....kmmmk."]
SERP_COL = {'f': INK1, 'k': INK, 'm': '#B4793C', 'l': '#EFD08E', 'W': '#FFF9E4'}


def ship(f, S, k):
    along, way = at(SHIP, k)
    x0, y0 = 12 + along, S['strip'] - 11
    for j, row in enumerate(SHIP_ROWS if way > 0 else [r[::-1] for r in SHIP_ROWS]):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(x0 + i, y0 + j)] = SHIP_COL[ch]


def serpent(f, S, k):
    sunk, aside = at(SERPENT, k)
    x0, y0 = 27 + aside, S['strip'] - 10
    for j, row in enumerate(SERP_BACK):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(x0 + 9 + i, y0 + 5 + j)] = SERP_COL[ch]
    head = list(SERP_HEAD)
    if aside >= 4:
        head[2:5] = SERP_NOD
    elif k >= 18:
        head[3] = SERP_LOOK
    for j, row in enumerate(head[:10 - sunk]):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(x0 + i, y0 + j + sunk)] = SERP_COL[ch]


def sea_line(f, S):
    for y in range(N):
        for x in range(11, 57):
            if S['sea'] < out_px(S, x, y) <= S['sea'] + 0.9 and (x + 2 * y) % 5 < 3:
                f[(x, y)] = INK2
    y = S['strip'] - 1
    for x in range(12, 49):
        if x % 6 != 5:
            f[(x, y - (1 if x % 6 in (1, 2) else 0))] = INK2


# ---- what lies round the map

def candlestick(f, k, gold, breath):
    """Brass, with a short wax candle. Its right side catches the chest's gold."""
    W = {'w': '#FFF2D0', 'W': '#F0CC92', 'v': '#C8925C'}
    B = dict(zip('abcdef', BRASS))
    rows = ["...wwWv...", "...wWWv...", "...wWWv...", "...wWWv...", "...wWvv...", "...wWWv...", "...wWWv...", "...wWWv...",
            "..bcddcb..", "..deedcb..", "...cedb...", "....ec....", "....ec....", "...cedb...", "....ec....", "....ec....",
            "...cedb...", "..cdedcb..", ".ceeeddcb.", "cdefeeddcb", "bcdddcccbb", ".bbbbbbba."]
    fk.sprite(f, 0, 13, rows, {**W, **B})
    if gold > 0:
        for j, row in enumerate(rows[8:], 21):
            xs = [i for i, ch in enumerate(row) if ch != '.']
            for i in xs[-3:]:
                f[(i, j)] = mix(f[(i, j)], '#FFF0A0', 0.75 * gold)
    lean = 1 if 8 <= k < 16 or 28 <= k < 38 else 0
    flame = ["...a..", "..ab..", ".abb..", ".abcb.", ".bccb.", ".bccb.", "..cb.."]
    F = {'a': '#FF9A2E', 'b': '#FFC94A', 'c': '#FFF8D8'}
    for j, row in enumerate(flame):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(2 + i - (lean if j < 2 else 0), 5 + j)] = F[ch]
    f[(5, 12)] = CHAR


def still_life(f):
    """The spyglass, the coin and the pen."""
    # the coin: plain, with one bright edge
    fk.sprite(f, 1, 48, ["..444..", ".43333.", "4322234", "4322233", "4322232", ".33332.", "..222..", "..111.."],
           {str(i): c for i, c in enumerate(BRASS)})
    # the spyglass, its big end toward us at the lower left
    for y in range(38, N):
        for x in range(40, N):
            u = (x - 51.0) * 0.74 - (y - 60.0) * 0.67                  # along, from its big end
            v = (x - 51.0) * 0.67 + (y - 60.0) * 0.74                  # across
            half = 4.1 if u < 8.5 else 3.1 if u < 15 else 2.2
            t = v / half
            if (u / 1.9) ** 2 + (v / 4.1) ** 2 <= 1:                    # the lens, seen a little from the front
                f[(x, y)] = BRASS[1] if (u / 1.2) ** 2 + (v / 3.0) ** 2 > 1 else '#E6FBFF' if v < -0.3 else '#7CC0DC'
            elif u < 0 or abs(v) > half:
                continue
            elif u < 2.6 or 7.0 < u < 9.5 or 13.6 < u < 15.6:
                f[(x, y)] = BRASS[4 if t < -0.25 else 3 if t < 0.3 else 2 if t < 0.7 else 1]
            elif u < 9:
                f[(x, y)] = ['#C85A40', '#98383A', '#6A2030', '#401428'][0 if t < -0.4 else 1 if t < 0.1 else 2 if t < 0.6 else 3]
            else:
                f[(x, y)] = BRASS[5 if -0.6 < t < -0.2 else 3 if t < 0.35 else 2 if t < 0.7 else 1]
    # the pen: a blue-violet feather, its nib on the paper
    for y in range(3, 31):
        sx = 66.0 - (y - 3) * 0.42 - 0.9 * math.sin((y - 3) / 27 * math.pi)
        t = (y - 3) / 19
        if t <= 1:
            wl, wr = 3.8 * math.sin(math.pi * (0.12 + 0.8 * t)), 3.6 * math.sin(math.pi * (0.1 + 0.8 * t))
            for x in range(int(sx - wl), int(sx + wr) + 1):
                d = x - int(sx)
                if d < 0 and y in (12, 18) and d < -1 or d > 0 and y in (9, 15) and d > 1:
                    continue
                c = '#7FB0F0' if d <= -wl + 1.2 else '#4C7CD8' if d < 0 else '#2C489C' if d < wr - 1 else '#1E2E70'
                if x >= 55:
                    f[(x, y)] = c
        f[(int(sx), y)] = '#FFF4DC' if t < 1 else '#E4CFA0'
    f[(54, 30)] = f[(53, 31)] = INK


# ---- light

def chest_light(k):
    """The gold: up over five frames, down over six."""
    return round(min(max(0.0, (k - GLOW_UP + 1) / 5), max(0.0, 1 - (k - GLOW_DOWN) / 6), 1.0) * 6) / 6


def breath(k):
    """The candle's slow breath, once a loop, in tenths: highest in the middle of the story."""
    return round(5 * (0.5 - 0.5 * math.cos(2 * math.pi * k / FRAMES))) / 5


def light(f, S, k, art, lit):
    g, b = chest_light(k), breath(k)
    gx, gy = S['chest'][0] + 4.5, S['chest'][1] + 3.5
    for (x, y), c in list(f.items()):
        still = not art and fk.near_calm(x, y)
        fade = 1.0 if art or x < 10 or x > 54 else max(0.0, min(1.0, (y - 27) / 5))
        if still:
            continue
        d = math.hypot(x - 5, (y - 10) * 0.8)
        if d < 44 and b > 0:
            c = mix(c, '#FFB84C', 0.15 * b * fade * (1 - d / 44))
        if g > 0:
            d = math.hypot(x + 0.5 - gx, (y + 0.5 - gy) * 1.15)
            chest_px = (x, y) in lit
            if d < 24 and not chest_px:
                r, gr, bl = rgb(c)
                warm = 0.85 * min(1.0, luma(c) / 190) ** 1.5 if r >= gr >= bl else 0.3                     # sand and paper take the gold, leaves and water little
                c = mix(c, GOLD, round(warm * g * fade * (1 - d / 24) ** 1.1 * 12) / 12)
            warm = 0.3 if rgb(f[(x, y)])[0] < rgb(f[(x, y)])[1] else 1.0
            up = S['chest'][1] + 1 - y                                  # the fan of light over the open lid
            if 0 < up < 11 and abs(x + 0.5 - gx) < 4 + up * 0.6 and not chest_px:
                side = 1 - (abs(x + 0.5 - gx) / (4 + up * 0.6)) ** 2
                c = mix(c, '#FFF0A0' if warm > 0.3 else '#D4F060', round(0.85 * g * fade * side * (1 - up / 11) * 10) / 10)
        f[(x, y)] = c


def smoke(n, S):
    cx, top = S['hill'][0], S['hill'][1]
    out = []
    reach = 0.3 if top > 20 else 0.5
    for j in range(5):
        out.append(fk.puff(9 + 6 * j, cx + 0.5, top - 0.4, 12, 2.0, 1.6, vx=0.28, vy=-reach, grow=0.1, peak=1.0, colour='#F4F0F8'))
    return fk.veil_frames(out, n, levels=5, keep=lambda x, y: y >= 28 or top < 20)


def compose(art):
    S = ART if art else FACE
    base = {}
    table(base)
    paper(base)
    back = dict(base)
    drawings(base, S)
    sea_line(base, S)
    puffs = smoke(FRAMES, S)
    frames = []
    for k in range(FRAMES):
        f = dict(base)
        s = island(S, k)
        for q in s.col:
            f[q] = through(s.ink.get(q, base[q]), s.col[q], wake(S, *q, k))
        for q, c in s.ink.items():
            if q not in s.col:
                f[q] = c
        for q, (a, c) in puffs[k].items():
            f[q] = mix(f[q], c, a)
        ship(f, S, k)
        serpent(f, S, k)
        still_life(f)
        candlestick(f, k, chest_light(k), breath(k))
        f = {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}
        light(f, S, k, art, s.own)
        frames.append(f)
    return frames[START:] + frames[:START], back


def paint(v):
    frames, back = compose(v.art)
    for q, c in back.items():
        v.back.put(*q, fk.C(c))
    if not v.art:                                                       # the clock's paper is the backdrop's
        frames = [{q: c for q, c in f.items() if v.free(*q)} for f in frames]
    fk.press(v, frames, 'map')


KEEP = [PAPER, PALE, *SEA, SAND, FOAM, DOT, GOLD, *HILL, *LEAF]

if __name__ == '__main__':
    fk.SKIES = {'parchment': [(0, PAPER), (63, PAPER)]}                 # what the text lies on here
    _, problems, code = fk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 background=WOOD[2], keep=KEEP)
    fk.review(SLUG, face_keys=(0, 5, 22, 34), art_keys=(0, 5, 22, 34))
    fk.finish(problems, code)
