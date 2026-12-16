"""art-class, "Art Class": a clay pot rises on a wheel in a school art room, for the Back to School series on a 64x64 LED panel.

The picture. We sit at a potter's wheel in a bright art room and look over our own hands: two brown forearms in rolled-up green sleeves come up from the
lower corners and cup a pot of wet terracotta on a round steel wheel head, which stands on a low blue-grey drum. Behind, under a tall north window's even
light: a pale lilac-grey wall, a shelf with five glass jars of paint (green, yellow, pink, blue, violet) with brushes standing in them, a child's bold
painting of the sun (our own: a plain yellow disc with unlike brush rays on blue, no face) clipped to an A-frame easel, a second sheet only begun and
pinned to the wall, and soft round splashes of the same paints on a worn concrete floor. The room is kept calmer than the jars and the sun.

Why hands. A whole child seen from the side, at a size the panel can draw (about 40 px seated), leaves a 22 cm pot about 9 px high: its rings, lip and
highlight are lost and it stops being the centre. Hands and forearms at the pot's own scale read as hands at 1x and say who makes it.

Scale (art version; the face is 0.82 of it). At the wheel head 110 px to the metre (1.1 px a centimetre). The pot at its best is 24 px high and 26 px
across (22 cm by 24 cm); the low mound 10 px (9 cm). The wheel head is 34 px across (31 cm). The easel's sheet is 16 x 18 px, an A3 sheet about 2.2 m
behind the wheel (about 38 px to the metre there). Ellipses are drawn a little flatter than true for so near an eye: a small cheat for clarity.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). Frame 0: the round jar, finished, hands cupping it. The hands
rise to its shoulder, then lay themselves over the top and press it gently down through a slump into a low mound, as potters do with clay they will
throw again. The hands go back to its sides and draw the clay up into a cone, open it, lift it into a tall pot, and swell it into the round jar of frame
0. One smear of clay on the wheel's rim goes round twice a loop (0.2 Hz). Once a loop a drop of yellow falls from a brush lying over the shelf's edge
into the yellow splash below, which shines and dries.

The face. The pale wall holds the clock and date: it is the largest plain ground in the room and needs no box, sheet or frame drawn round it. The
easels and window stand in the side columns and the pot below row 28; nothing at x 10-54 above row 28 changes.

Every pot is worked out from its distance to the wheel's axis (`pot`, `girth`), so it is symmetrical in every pose; only the light differs. Helpers:
Tones (a painting kept as ramp and step), lay_fine and rod (shapes on a grid six times finer), pot, wheel, CUP, THUMB and PRESS (hand-drawn hands),
arm, jar, splat, easel, drip."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'art-class'
FRAMES, SPEED = 48, 200
META = {"title": "Art Class", "category": "everyday",
        "description": "In a bright art room two hands raise a clay pot on a turning wheel, beside jars of paint and a child's painting of the sun, hung up to dry. #backtoschool #pottery #pixelart"}
TEXT = ('#0E1840', '#4A0830')         # clock in ink blue, date in deep plum

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # the pale wall in north light, and the window
    'bs_art_wall': pk.make_ramp(['#5E6A98', '#8292B6', '#A4B4CC', '#C0CEDA', '#DCE4E4', '#F6F6EC']),
    'bs_art_pane': pk.make_ramp(['#8CB0D4', '#A8C8E2', '#C2DCEC', '#DAECF2', '#EEF8F6', '#FFFFFC']),
    # a worn concrete floor, cool and quiet
    'bs_art_floor': pk.make_ramp(['#343A60', '#50587E', '#70789A', '#9498AE', '#BAB8C0', '#DED8D4']),
    # wet terracotta clay
    'bs_art_clay': pk.make_ramp(['#4A1A30', '#83322F', '#BA5132', '#DC7442', '#F4A26A', '#FFE4C4']),
    # the wheel's steel, and its painted stand
    'bs_art_steel': pk.make_ramp(['#2A2E50', '#4A5276', '#76829E', '#A4B0C0', '#CEDADC', '#F6FCF6']),
    'bs_art_stand': pk.make_ramp(['#16203E', '#223A5C', '#34587A', '#4E7C96', '#7CA6B2', '#B8D4D0']),
    'bs_art_wood': pk.make_ramp(['#4A3048', '#785050', '#A67A5E', '#CCA476', '#E8CC9C', '#FFF0CC']),
    'bs_art_paper': pk.make_ramp(['#7480A8', '#A2AECA', '#CED6E2', '#ECEEEC', '#FBFAF0', '#FFFFFC']),
    # brown skin and a rolled-up sleeve
    'bs_art_skin': pk.make_ramp(['#2E1226', '#57282E', '#854634', '#B06C44', '#D69A6A', '#F6CCA0']),
    'bs_art_sleeve': pk.make_ramp(['#1C3A44', '#2E5A58', '#4C7E6C', '#78A488', '#ACCAA6', '#E0EED0']),
    # the paints
    'bs_art_yellow': pk.make_ramp(['#A85A10', '#DC8A10', '#FFB810', '#FFD62C', '#FFEC78', '#FFFAD0']),
    'bs_art_orange': pk.make_ramp(['#7C2C1C', '#C04C18', '#F4761C', '#FF9A3C', '#FFC47C', '#FFE8C4']),
    'bs_art_pink': pk.make_ramp(['#641450', '#A82474', '#E84496', '#FF76B4', '#FFAED0', '#FFE0EC']),
    'bs_art_violet': pk.make_ramp(['#2A1862', '#4C2E98', '#7450CC', '#9C7CE8', '#C8B0F8', '#EEE4FF']),
    'bs_art_blue': pk.make_ramp(['#102468', '#1844A4', '#2468D4', '#4A92EC', '#8CC0F8', '#D4ECFF']),
    'bs_art_green': pk.make_ramp(['#0C3C40', '#147048', '#2CA24C', '#62C85A', '#A6E488', '#E2F8C8']),
})
WALL, PANE, FLOOR, CLAY, STEEL, STAND, WOOD, PAPER, SKIN, SLEEVE, YELLOW, ORANGE, PINK, VIOLET, BLUE, GREEN = (
    'bs_art_' + w for w in 'wall pane floor clay steel stand wood paper skin sleeve yellow orange pink violet blue green'.split())


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that shade is laid on along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, on, by):
        on = on & (self.step >= 0)
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def sprite(self, rows, x0, y0, legend):
        """A hand-drawn sprite of letters, its top left at (x0, y0); legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self, im):
        """Colour it over im, tones in half steps."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, np.round(self.step * 2) / 2)[on]


# ---- shapes on a finer grid

S = 6                                 # samples to a pixel, across and down
FY, FX = (np.mgrid[0:N * S, 0:N * S] + 0.5) / S


def rod(a, b, ra, rb):
    """The samples of a tapering round-ended rod from a to b, radii ra and rb."""
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    t = np.clip(((FX - ax) * dx + (FY - ay) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
    return np.hypot(FX - ax - t * dx, FY - ay - t * dy) < ra + (rb - ra) * t


def poly(pts):
    """The samples inside a polygon of (column, row) corners."""
    on = np.zeros(FX.shape, bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > FY) != (yj > FY)) & (FX < (xj - xi) * (FY - yi) / (yj - yi) + xi)
        j = i
    return on


def lay_fine(T, masks, full=0.5):
    """Lay shapes given on the fine grid, [(mask, ramp, step), ...], later ones on top. Each pixel goes whole to the part that covers most of it, or stays as it was if together they cover less than `full`."""
    lab = np.zeros((N * S, N * S), int)
    for i, (on, _, _) in enumerate(masks):
        lab[on] = i + 1
    cells = lab.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
    share = np.stack([(cells == i + 1).sum(-1) for i in range(len(masks))])
    best, on = share.argmax(0), share.sum(0) >= full * S * S
    for i, (_, ramp, step) in enumerate(masks):
        T.put(on & (best == i), ramp, step)


# ---- the clay

AXIS = 32.0                           # the wheel's axis, between columns 31 and 32
FLAT = 0.34                           # how flat a level circle looks

# half widths from the wheel up to the rim, at even heights, in pixels of the art version; high: the height; hole: how far the top is open, 0 to 1
SHAPES = {
    'mound': dict(high=10.0, hole=0.0, half=[11.0, 11.8, 12.0, 11.8, 11.2, 10.2, 9.0, 7.2, 4.6]),
    'cone': dict(high=19.0, hole=0.0, half=[9.6, 8.6, 8.0, 7.6, 7.2, 6.9, 6.6, 6.0, 4.0]),
    'open': dict(high=21.0, hole=0.55, half=[8.6, 8.0, 7.8, 7.6, 7.5, 7.4, 7.2, 7.0, 6.6]),
    'tall': dict(high=23.0, hole=0.8, half=[7.6, 8.2, 8.6, 8.8, 8.8, 8.6, 8.2, 7.6, 7.4]),
    'jar': dict(high=24.0, hole=1.0, half=[6.6, 9.4, 11.4, 12.6, 12.8, 12.0, 10.0, 7.6, 8.6]),
    'slump': dict(high=14.0, hole=0.7, half=[9.6, 11.6, 12.8, 13.2, 12.8, 11.6, 9.8, 8.0, 7.4]),
}


def mixed(a, b, t):
    A, B = SHAPES[a], SHAPES[b]
    f = {k: A[k] + (B[k] - A[k]) * t for k in ('high', 'hole')}
    return dict(f, half=[p + (q - p) * t for p, q in zip(A['half'], B['half'])])


def girth(shape, part, scale):
    """The clay's half width in whole pixels at a part (0 to 1) of its height."""
    return np.round(np.interp(part, np.linspace(0, 1, len(shape['half'])), shape['half']) * scale)


def pot(T, shape, foot, scale):
    """The clay on the wheel, its foot's middle on row `foot`. Every pixel is worked out from its distance to the axis, so the pot is the same on both sides; only the light differs."""
    high = round(shape['high'] * scale)
    half = np.array(shape['half']) * scale

    def wide(h):
        return girth(shape, h / high, scale)
    x = XX + 0.5 - AXIS
    h = foot - YY                                                              # height over the foot, in rows
    w = wide(np.clip(h, 0, high))
    sag = FLAT * half[0] * np.sqrt(np.clip(1 - (x / half[0]) ** 2, 0, 1))
    on = (np.abs(x) < w) & (h <= high) & (h >= 0) | (np.abs(x) < half[0]) & (h < 0) & (-h <= sag)
    u = np.clip(x / np.maximum(w, 1), -1, 1)
    tone = np.select([u < -0.80, u < -0.16, u < 0.30, u < 0.66, u < 0.86], [4.6, 5.8, 4.8, 3.6, 2.6], 1.8)
    T.put(on, CLAY, tone)
    bend = h + 0.30 * w * np.sqrt(np.clip(1 - u ** 2, 0, 1)) * (h < high - 1)      # rings left by the fingers, curved round the pot
    for r in (0.20, 0.40, 0.58, 0.76):
        T.lift(on & (np.abs(bend - r * high - 1.5) < 0.5) & (np.abs(u) < 0.9), -0.9)
    wet = on & (np.abs(u + 0.50) < 0.13) & (h > 0.18 * high) & (h < 0.86 * high)
    T.put(wet, CLAY, 8.2)
    T.put(wet & (h > 0.50 * high) & (h < 0.74 * high), CLAY, 9.4)
    if shape['hole'] > 0.05:                                                   # the lip, three rows, and the hollow
        a = wide(high)
        q = shape['hole']
        y = foot - high
        T.put((YY == y - 1) & (np.abs(x) < a - 3), CLAY, np.where(u < 0.2, 7.6, 6.2))
        T.put(((YY == y) | (YY == y + 1)) & (np.abs(x) < a), CLAY, np.where(x < 0.2 * a, 7.6, 6.0))
        T.put((YY == y) & (np.abs(x) < np.round((a - 2) * q)), CLAY, 1.2)
        T.put((YY == y + 1) & (np.abs(x) < np.round((a - 3.5) * q)), CLAY, 1.2)
    return on


def wheel(T, P, p):
    """A round steel wheel head on a low stand, with one smear of clay on its rim that goes round twice a loop."""
    y, r = P['foot'], P['disc']
    x = XX + 0.5 - AXIS
    b = FLAT * r
    top = np.hypot(x / r, (YY + 0.5 - y) / b) < 1
    low = np.hypot(x / r, (YY + 0.5 - y - 3) / b) < 1
    side = (low | (np.abs(x) < r) & (YY + 0.5 > y) & (YY + 0.5 < y + 3)) & ~top
    # stand: a drum that widens toward the floor
    s = 0.60 * r + 0.10 * (YY - y)
    body = (np.abs(x) < np.round(s)) & (YY > y)
    T.put(body, STAND, np.select([x < -0.72 * s, x < -0.1 * s, x < 0.5 * s], [5.4, 4.2, 3.2], 2.0))
    T.put(body & (YY < y + b + 5.0), STAND, 1.0)
    T.put(side, STEEL, np.select([x < -0.7 * r, x < 0.2 * r, x < 0.75 * r], [5.0, 4.0, 3.0], 2.0))
    T.put(top, STEEL, np.select([x < -0.45 * r, x < 0.35 * r], [7.8, 7.0], 6.0))
    ring = np.hypot(x / (0.74 * r), (YY + 0.5 - y) / (0.74 * b))
    T.put((ring < 1), STEEL, 5.4)
    a = 2 * math.pi * 2 * p / BEATS + 0.6                                       # the smear, hidden while it is on the far side
    if math.cos(a) > 0:
        T.put(side & (np.abs(x - (r - 1) * math.sin(a)) < 1.7) & (YY + 0.5 > y + (b - 0.5) * math.cos(a)), CLAY, 6.4)


# ---- the hands, drawn by hand: the left one; the right one is the same turned over and lit less. l lit, m shaded, k the dark line between the fingers

CUP = [                                # laid along the side of the clay, fingers up and leaning in; each finger 2 px with a shaded line between
    '.........kk...',
    '......kk.llk..',
    '...kk.ll.llmk.',
    '..kll.ll.llml.',
    '..kll.ll.llml.',
    '.kllmlllmllml.',
    '.kllmlllmllmlk',
    '.kllmlllmllmll',
    '.kllllllllllll',
    '..mlllllllllll',
    '..mllllllllll.',
    '...mllllllll..',
    '...mmlllllll..',
    '....mmlllll...']
THUMB = [                              # its thumb, on the near side of the clay
    '....mmm',
    '..mmllm',
    '.mllllm',
    'llllmm.',
    'lllmm..',
    'llmm...']
PRESS = [                              # laid over the top, fingers inward
    '...kkkk.......',
    '..klllllkkk...',
    '.kllllllmllllk',
    '.klllllmmmmmm.',
    'kllllllllllllk',
    'kllllllmmmmmm.',
    'lllllllllllll.',
    'mllllllmmmmm..',
    'mmllllllllll..',
    '.mmmlllllmm...']

def arm(T, side, wrist, scale):
    """The forearm, coming up from the bottom corner, with a rolled sleeve."""
    X, Y = wrist
    end = (X + side * 17 * scale, Y + 27 * scale)

    def at(t, off=0.0):
        return X + (end[0] - X) * t, Y + (end[1] - Y) * t + off * scale
    lit = 0.8 if side < 0 else 0.0
    lay_fine(T, [(rod(at(0), at(1), 3.4 * scale, 5.4 * scale), SKIN, 3.2 + lit), (rod(at(0, -1.0), at(1, -1.8), 2.2 * scale, 3.4 * scale), SKIN, 4.8 + lit),
                 (rod(at(0.52), at(1.2), 5.0 * scale, 7.0 * scale), SLEEVE, 2.6 + lit), (rod(at(0.54, -1), at(1.2, -2), 3.4 * scale, 5.0 * scale), SLEEVE, 4.2 + lit),
                 (rod(at(0.47, 1.6), at(0.49, -3.4), 2.2 * scale, 2.0 * scale), SLEEVE, 5.6 + lit)])


def hand(T, side, x, y, rows, dx=0, dy=0):
    """Lay a hand with the last column of the left one (or the first of the right one) on column x and its top on row y; dx, dy: moved on toward the axis, and down."""
    lit = 0.8 if side < 0 else 0.0
    inks = dict(l=(SKIN, 5.4 + lit), m=(SKIN, 3.6 + lit), k=(SKIN, 1.6))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in inks:
                T.dot(x - side * (i - len(row) + 1 + dx), y + j + dy, *inks[ch])


# ---- the room

SPLASH = {'big': ['...aAa...', '.aAAAaaa.', 'aAAaaaaab', '.aaaaaab.', '...abb..a'], 'mid': ['..aAa..', 'aAAaaab', '.aaaab.', 'a......'], 'low': ['.aAa.a', 'aaaab.', '.abb..'], 'wide': ['..aAAa...', 'aAAaaaab.', '..aaab..a']}


def splat(T, x, y, kind, ramp, wet=0.0):
    """A soft round splash of dry paint on the floor, drawn by hand; wet: how much brighter while a fresh drop lies on it."""
    T.sprite(SPLASH[kind], x, y, dict(a=(ramp, 4.4 + wet), A=(ramp, 5.6 + wet), b=(ramp, 3.4 + wet)))


JAR = ['gGGGg',
       'wcccw',
       'CCccd',
       'CCccd',
       'CCccd',
       'CCccd',
       'cccdd']


def jar(T, x, foot, ramp, brushes, tall=7):
    """A glass jar of paint, 5 pixels wide, with brushes standing in it: (column, how far it leans, its length, the colour on its bristles)."""
    rows = JAR[:2] + JAR[2:6][:tall - 3] + JAR[6:]
    top = foot - len(rows) + 1
    for c, lean, ln, tip in brushes:
        for i in range(ln):
            X = x + c + int(round(lean * i / ln))
            T.dot(X, top - i, *((WOOD, 3.2) if i < ln - 2 else (tip, 4.0)))
    T.sprite(rows, x, top, dict(g=(STEEL, 5.0), G=(STEEL, 8.6), w=(ramp, 6.4), c=(ramp, 4.6), C=(ramp, 6.0), d=(ramp, 2.6)))


SUN = [                                                                        # the child's painting: y sun, Y its lighter strokes, o its darker ones, b B d the sky's strokes
    'bbbBBbbbbbbddbbb',
    'bbbbbbybbbbbbbBB',
    'bybbbbyybbbbybbb',
    'byybbbbybbbyybbb',
    'bbyybbbbbbyybbbd',
    'bbbybyyyybbbbbbb',
    'BbbbyyYYyybbbbbb',
    'bbbyyYYYyyobbyyy',
    'yyybyYYyyyobyyyb',
    'byybyyyyyoobbbbb',
    'bbbbyyyyoobbbbBB',
    'bbbbbyoooybbbbbb',
    'ddbyybbbbbyybbbb',
    'bbyybbbybbbyybbb',
    'bbybbbbyybbbybbb',
    'BBbbbbbbybbbbbdd',
    'bbbbbbbbybbbbbbb',
    'bbddbbbbbbbBBbbb']


def easel(T, P):
    """A child's easel: two legs spreading to the floor and one behind, a ledge, and the sheet with the sun clipped to it."""
    x, y, foot = P['easel']
    rows = P['sun']
    w, h = len(rows[0]), len(rows)
    m = x + w / 2 - 0.5
    for i in range(foot - y - h + 1):                                           # legs
        Y = y + h + i
        o = int(round(w / 2 - 2 + 0.28 * i))
        T.dot(m + 0.5, min(Y, foot - 5), WOOD, 2.0)
        for X, s in ((m - o, 5.6), (m - o + 1, 3.6), (m + o, 4.6), (m + o + 1, 2.6)):
            T.dot(X, Y, WOOD, s)
    T.box(x - 1, y - 1, x + w, y + h, PAPER, 7.4)                              # the sheet's white edge
    T.box(x + w, y, x + w, y + h, PAPER, 5.0)
    T.sprite(rows, x, y, dict(y=(YELLOW, 6.0), Y=(YELLOW, 7.6), o=(YELLOW, 3.6), b=(BLUE, 5.0), B=(BLUE, 6.2), d=(BLUE, 4.0)))
    T.box(x - 2, y + h + 1, x + w + 1, y + h + 1, WOOD, 6.6)
    T.box(x - 2, y + h + 2, x + w + 1, y + h + 2, WOOD, 3.0)
    T.box(m, y - 3, m + 1, y - 2, WOOD, 4.0)


HALF_DONE = [                                                                   # a second painting, only begun and pinned to the wall: one wash of a green hill
    '.......',
    '.......',
    '.......',
    '.......',
    '.......',
    '.......',
    '.....GG',
    '..GGGGG',
    'GGGGGgg',
    'GGGgggg']

PLAN = {
    True: dict(ground=0.0, scale=1.0, foot=46, disc=17.0, floor=41, sill=24, window=(0, 21), easel=(46, 6, 51), second=(36, 5), sun=SUN,
               splats=((0, 44, 'big', YELLOW), (11, 43, 'low', PINK), (45, 58, 'mid', GREEN), (12, 59, 'wide', BLUE), (55, 47, 'big', ORANGE), (60, 43, 'low', VIOLET))),
    False: dict(ground=-0.6, scale=0.82, foot=51, disc=15.0, floor=46, sill=37, window=(0, 8), easel=(47, 28, 58), second=(40, 27), sun=SUN[1:-1],
                splats=((0, 49, 'big', YELLOW), (10, 48, 'low', PINK), (44, 60, 'mid', GREEN), (13, 60, 'wide', BLUE), (57, 59, 'mid', ORANGE), (45, 51, 'low', VIOLET))),
}


def room(art):
    """Everything that never moves."""
    P = PLAN[art]
    T = Tones()
    f = P['floor']
    T.put(YY < f, WALL, np.where(XX < (26 if art else 15), 2.6, 2.2))
    T.lift((YY < f) & (YY > f - 16), -0.5 * (not art))                       # on the face, a little less light low on the wall
    T.put((YY < f) & (YY > f - 6), WALL, 1.8)
    T.put(YY >= f, FLOOR, np.where(vn(XX, YY * 2.2, 13.0, 4) > 0.55, 2.6, 2.1) + P['ground'])
    T.box(0, f - 2, 63, f - 1, WALL, 4.0)                                       # skirting board
    T.box(0, f, 63, f, FLOOR, 1.2)
    a, b = P['window']
    s = P['sill']
    T.box(a, 0, b - 1, s, PANE, 3.0 if art else 2.0)
    T.box(b, 0, b + 1, s, PAPER, 5.4)
    T.box(b - 1, 0, b - 1, s, PAPER, 3.2)
    if art:
        T.box(10, 0, 11, s, PAPER, 5.4)
        T.box(12, 0, 12, s, PAPER, 3.2)
    T.box(0, s, 24, s, WOOD, 7.2)
    T.box(0, s + 1, 24, s + 1, WOOD, 4.6)
    T.box(0, s + 2, 24, s + 2, WALL, 2.0)
    for x, ramp, br, tall in ((0, GREEN, [(1, -1, 5, GREEN), (3, 1, 7, ORANGE)], 6), (5, YELLOW, [(2, 1, 6, YELLOW)], 7), (10, PINK, [(1, -1, 7, PINK), (3, 1, 5, BLUE)], 5),
                              (15, BLUE, [(2, -1, 6, BLUE)], 7), (20, VIOLET, [(2, 1, 5, VIOLET)], 6)):
        jar(T, x, s - 1, ramp, br, tall)
    for q in P['splats']:
        splat(T, *q)
    x, y = P['second']
    h = len(HALF_DONE)
    T.box(x - 1, y - 1, x + 8, y + h, PAPER, 5.8)
    T.sprite(HALF_DONE, x, y, dict(G=(GREEN, 6.6), g=(GREEN, 5.0)))
    T.box(x + 3, y - 2, x + 4, y - 2, PINK, 3.6)                                # pinned to the wall
    easel(T, P)
    return T


# the clay's shapes through the loop, (pose, shape), and how the hands go with it: (pose, kind, how high up the clay their middle is, 0 to 1)
CLAY_STORY = ((0, 'jar'), (5, 'jar'), (9, 'slump'), (12, 'mound'), (16, 'mound'), (21, 'cone'), (24, 'open'), (27, 'tall'), (31, 'jar'), (32, 'jar'))
HAND_STORY = ((0, 0.52), (3, 0.52), (5, 0.80), (13, 0.42), (16, 0.42), (21, 0.62), (24, 0.80), (27, 0.80), (31, 0.52), (32, 0.52))


def story(p):
    for (a, s), (b, t) in zip(CLAY_STORY, CLAY_STORY[1:]):
        if a <= p < b:
            u = (p - a) / (b - a)
            return mixed(s, t, u * u * (3 - 2 * u))
    return SHAPES['jar']


def drip(T, P, p):
    """A brush lies on the sill with its tip over the edge; once a loop a drop of yellow lets go and lands in the splash below, which shines and dries."""
    x, s = 4, P['sill']
    kind = P['splats'][0]
    T.dot(x, s + 1, YELLOW, 5.0)
    T.dot(x, s, YELLOW, 6.4)
    for i in range(1, 5):
        T.dot(x + i, s, WOOD, 2.4)
    down = kind[1] + 1 - s - 2
    q = p - 14
    if q in (0, 1):
        T.dot(x, s + 2, YELLOW, 4.6)
    elif 2 <= q <= 5:
        y = s + 2 + int(down * ((q - 1) / 5) ** 1.6) + 1
        T.dot(x, y, YELLOW, 6.4)
        T.dot(x, y + 1, YELLOW, 4.6)
    elif 6 <= q <= 12:
        splat(T, *kind, wet=(0.8, 1.6, 1.6, 1.2, 0.8, 0.4, 0.2)[q - 6])


_ROOM = {}


def scene(art, p=0, hands=True):
    P = PLAN[art]
    if art not in _ROOM:
        _ROOM[art] = room(art)
    T = _ROOM[art].copy()
    drip(T, P, p)
    wheel(T, P, p)
    shape = story(p)
    s = P['scale']
    high = round(shape['high'] * s)
    press = {-1: 6 <= p <= 12, 1: 7 <= p <= 13}                                 # the hands change hold one after the other
    part = float(np.interp(p, [q[0] for q in HAND_STORY], [q[1] for q in HAND_STORY]))
    mid = P['foot'] - int(round(part * high))
    both = []
    for side, d in ((-1, 0), (1, 1)):
        x = 31.5 + side * (girth(shape, part, s) - 2)
        both.append((side, x, max(mid - 8, 0 if art else 28) + d))              # on the face, never above row 28
    cup = [q for q in both if hands and not press[q[0]]]
    for side, x, y in cup:
        arm(T, side, (x + side * 6.5, y + 13.5), s)
        hand(T, side, x, y, CUP)
    pot(T, shape, P['foot'], s)
    for side, x, y in cup:
        hand(T, side, x, y, THUMB, 3, 7)
    for side, d in ((1, 1), (-1, 0)):
        if hands and press[side]:
            x, y = 31.5 + side * 1.5, P['foot'] - high - 5 + d
            arm(T, side, (x + side * 11, y + 8), s)
            hand(T, side, x, y, PRESS)
    return T


def picture(art, k):
    im = np.zeros((N, N, 3))
    scene(art, beat(k)).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(picture(art, next(k for k in range(FRAMES) if beat(k) == p)), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'clay')


if __name__ == '__main__':
    walls = {f'wall {s}': [(0, pk.shade(WALL, s)), (63, pk.shade(WALL, s))] for s in (2.0, 2.5)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=walls)
    pk.finish(problems, code)
