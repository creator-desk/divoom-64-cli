"""cafe-terrace: Café Terrace at Night, a spare picture of Artists II: Colour and Light.

After Vincent van Gogh, Café Terrace at Night (1888), drawn by us from the painting's composition:
never copied, traced or sampled.

The picture. Yellow against blue. At the left a great awning burns yellow over a terrace, a big
lantern hanging under it, the wall behind it glowing and the floor orange, with round white
tables. At the right a street of dark blue houses runs back to its far end, a few windows lit,
a dark green branch over it from the right edge. Rose and violet cobbles fill the front and take
the terrace's light. Above the roofs is a wedge of deep blue sky with stars like pale flowers.
The people are a few strokes each. The café's sign is left out: there is no lettering.

Face and art. The art version has the painting's whole composition. On the face the street, the
terrace and everyone on it stand eight rows lower, the awning starts below row 27, the café's
front and the branch keep to the side columns, and the sky is wide and still behind the clock.

The loop, 48 frames at 200 ms. The strokes of the sky move one pixel every three frames, and over
the still cobbles pale dabs move one pixel every six, each in a pattern that has come round to
itself when the loop joins. Each star opens once, at its own moment, and the lantern swells and sinks twice. A couple
comes up the street from the dark into the yellow light, stops, and sits down at the front table.
The pair at the table behind gets up and walks off into the blue. The waiter serves the diner at
the left, then the couple. They finish and go back down the street, and pass the other pair, who
come back to their table: everyone is where they were.
"""
import functools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, pt, mix, near_calm  # noqa: E402

SLUG = 'cafe-terrace'
FRAMES, SPEED = 48, 200
META = {"title": "Café Terrace at Night", "category": "creative",
        "description": "After Vincent van Gogh, Café Terrace at Night (1888). Diners come and go under the yellow "
                       "awning, the waiter goes from table to table, and the stars open like flowers. "
                       "#vangogh #cafe #pixelart"}

pk.register_ramps({
    'pt_cafe_sky': pk.make_ramp(['#0E1648', '#182A78', '#2448A4', '#3C70C4', '#78A8DC']),
    'pt_cafe_glow': pk.make_ramp(['#8C3C10', '#C86A12', '#EE9C18', '#FCCC30', '#FFEC84']),
    'pt_cafe_floor': pk.make_ramp(['#7C2E14', '#B44E18', '#DC7420', '#F09C3C', '#FCC468']),
    'pt_cafe_house': pk.make_ramp(['#0C1034', '#16204C', '#243468', '#3C5488', '#6880A8']),
    'pt_cafe_stone': pk.make_ramp(['#1C1C50', '#383874', '#645A98', '#A07CA4', '#D4A0A4', '#F0CC9C']),
    'pt_cafe_leaf': pk.make_ramp(['#08161C', '#10302C', '#1E4C38', '#3C7048']),
})
SKY, GLOW, FLOOR, HOUSE, STONE, LEAF = ('pt_cafe_' + s for s in ('sky', 'glow', 'floor', 'house', 'stone', 'leaf'))
INK = '#141440'
TAU = 2 * math.pi


# ---- where things are. Street level is written for the art version; `dy` lowers it on the face.

class Place:
    def __init__(self, art):
        self.art, self.dy = art, 0 if art else 8
        d = self.dy
        self.lamp = (16, 24) if art else (16, 37)
        # awning: at the wall, its near corner, its far corner, the wall's far end
        self.awning = [(-1, 11), (27, 18), (37, 31), (31, 31)] if art else [(-1, 27), (27, 31), (37, 40), (31, 40)]
        self.floor = [(-1, 49 + d), (31, 37 + d), (40, 37 + d), (43, 45 + d), (43.5, 51 + d), (40, 54 + d), (33, 55.6 + d * .6),
                      (-1, 56.6 + d * .6)]
        if art:
            self.left = [(-1, 21, -14, 7), (21, 28, 10, 17), (28, 33, 21, 25), (33, 37, 27, 30)]
            self.right = [(52, 63, 22, 13), (46, 51, 27, 23), (41, 45, 31, 28)]
            self.stars = [(26, 6, 2, 4), (36, 4, 1, 20), (47, 7, 2, 34), (36, 15, 1, 27), (45, 17, 0, 11), (55, 3, 0, 42),
                          (41, 24, 2, 38), (28, 15, 0, 16), (51, 18, 1, 24)]
        else:
            self.left = [(-1, 8, -9, -2), (9, 28, 29, 31), (28, 33, 33, 35), (33, 37, 37, 39)]
            self.right = [(52, 63, 34, 28), (46, 51, 37, 34), (41, 45, 40, 38)]
            self.stars = [(58, 6, 2, 4), (33, 31, 1, 27), (43, 33, 1, 11), (60, 17, 1, 36)]


PLACES = {art: Place(art) for art in (False, True)}


# ---- strokes that travel: whole pixels, an even step, and a pattern that repeats exactly

def pattern(lane, period, seed, lengths):
    """One lane's strokes as (tone 0 to 1, whether a pixel is a stroke's first) over `period` px."""
    out, i, j = [], 0, 0
    while i < period:
        n = min(period - i, lengths[0] + int(noise(lane, j, seed) * (lengths[1] - lengths[0] + 1)))
        if 0 < period - i - n < lengths[0]:
            n = period - i
        out += [(noise(lane, j, seed + 1), p == 0) for p in range(n)]
        i, j = i + n, j + 1
    return out


class Field:
    """An area of travelling strokes: `hold` frames to a pixel, a pattern of FRAMES / hold px."""
    def __init__(self, area, angle, seed, hold, lengths):
        self.lanes, self.hold, self.period = pk.lanes(area, angle), hold, FRAMES // hold
        self.rows = {n: pattern(n, self.period, seed, lengths) for n in {v[0] for v in self.lanes.values()}}

    def at(self, q, k):
        lane, i = self.lanes[q]
        return self.rows[lane][(i - k // self.hold) % self.period]


def sky_angle(x, y):
    """Strokes lean down towards the middle from both sides, and roll a little."""
    return 0.42 * math.tanh((38 - x) / 14) + 0.22 * math.sin(x / 7 + y / 6)


def stone_angle(x, y):
    """Courses of cobbles: level, sagging a little in the middle of the street."""
    return 0.22 * math.sin((x - 40) / 16)


# ---- what stands still

@functools.lru_cache(None)
def cobble(x, y):
    """The stone at a pixel of the street: its own tone, and 1 on the joint under it or beside it.
    Courses grow taller and stones longer towards us."""
    sag = y - 1.5 * math.cos((x - 40) / 14)
    top, course = 34.0, 0
    while True:
        tall = 1.0 if top < 39 else 2.0 if top < 47 else 3.0
        if sag < top + tall:
            break
        top, course = top + tall, course + 1
    long = {1.0: 3, 2.0: 4, 3.0: 5}[tall]
    # cut the course at places of its own, so that stones differ and no joints line up
    at, n = -2.0 - 3 * noise(course, 1, 81), 0
    while at + (size := long + int(3 * noise(n, course, 83)) - 1) <= x:
        at, n = at + size, n + 1
    low, left, right = sag - top >= tall - 1, x - at < 1, at + size - x <= 1
    if tall == 1:
        gap = 0.35 * left
    elif tall == 2:
        gap = 0.45 * low + 0.45 * left
    else:
        gap = 0.6 * low + 0.6 * left + 0.35 * (right and sag - top < 1)
    return noise(n, course, 82), min(1.0, gap)


def roof(row, x):
    a, b, ya, yb = row
    return ya + (yb - ya) * (x - a) / max(1, b - a)


@functools.lru_cache(None)
def houses(art):
    """The dark fronts on both sides and the far end of the street, with their windows."""
    pl, f, d = PLACES[art], {}, PLACES[art].dy
    for x in range(37, 43):
        for y in range(29 + d + (x % 3 == 0), 38 + d):
            f[(x, y)] = pt(HOUSE, 5.2 - 0.5 * (y % 2))
    for side, rows in (('l', pl.left), ('r', pl.right)):
        for n, row in enumerate(rows):
            a, b = row[:2]
            for x in range(max(0, a), min(N - 1, b) + 1):
                top = roof(row, x)
                foot = 38 + d + (0.34 * (x - 41) if side == 'r' else 0)
                for y in range(max(0, math.ceil(top)), math.ceil(foot)):
                    g = noise(x, (y + n) // 4, 21 + n)
                    t = (3.4, 4.4, 3.4, 4.6)[n] + 1.5 * (g - 0.5)
                    if side == 'l':
                        t -= 0.4
                    if y < top + 1:
                        t += 2.2
                    if x == b and side == 'l' or x == a and side == 'r':
                        t -= 1.4
                    f[(x, y)] = pt(HOUSE, round(2 * t) / 2)
                    if side == 'l' and n == 0:      # the café's light on its own front, above the awning
                        rise = pl.awning[0][1] + 0.25 * x - y
                        f[(x, y)] = mix(f[(x, y)], '#8C7838', 0.5 * round(6 * max(0.0, 1 - rise / 9)) / 6)
    gold, amber, rust = '#FCD054', '#F0A030', '#C86C28'
    if art:
        wins = [(2, 1, 4, 6, 1), (13, 4, 3, 6, 1), (23, 13, 2, 3, 2)]
        wins += [(55, 26, 2, 4, 0), (60, 25, 2, 4, 2), (48, 29, 2, 3, 0)]
    else:
        wins = [(2, 1, 4, 7, 1), (2, 14, 4, 7, 1)]
        wins += [(55, 37, 2, 3, 0), (60, 37, 2, 3, 2), (48, 39, 2, 2, 0)]
    for x, y, w, h, kind in wins:
        for j in range(h):
            for i in range(w):
                f[(x + i, y + j)] = mix(gold, amber, j / h) if kind == 0 else mix(amber, rust, j / h)
        if kind == 1:           # shutters, folded back, with a light edge
            for j in range(h):
                for i, t in ((-2, 3.6), (-1, 2.6), (w, 3.6), (w + 1, 2.6)):
                    f[(x + i, y + j)] = pt('pt_teal', t)
    for x0, x1, t in ((52, 53, 0), (57, 61, 1), (47, 48, 0)):      # shops at street level
        for x in range(x0, x1 + 1):
            foot = math.ceil(38 + d + 0.34 * (x - 41))
            for y in range(math.floor(35.5 + d - 0.12 * (x - 41)), foot):
                f[(x, y)] = mix(gold if t else amber, rust, 0.9 * max(0, y - 36 - d) / 8)
    for x, y, c in ((39, 33 + d, gold), (41, 34 + d, amber)):
        f[(x, y)] = c
    return {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}


@functools.lru_cache(None)
def branch(art):
    """The dark branch that comes in at the right edge: leaves in dabs that hang along it."""
    f = {}
    clumps = ([(62, 3, 9), (57, 8, 7), (62, 11, 9), (55, 14, 4), (60, 18, 8), (63, 24, 6), (57, 21, 3)] if art else
              [(63, 22, 7), (60, 26, 6), (62, 31, 7), (57, 29, 4), (63, 36, 4)])
    for n, (cx, cy, d) in enumerate(clumps):
        for x, y in pk.disc(cx, cy, d):
            g = noise((x + y) // 2, (y - x) // 3, 40)
            if math.hypot(x - cx, y - cy) > d / 2 - 1 and g < 0.35:
                continue
            f[(x, y)] = pt(LEAF, round(2 * (1.6 + 7.5 * g * g + (1.2 if y < cy else 0))) / 2)
    return f


def across(p, a, b):
    """Which side of the line a-b a point is on."""
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


@functools.lru_cache(None)
def terrace(art):
    """The lit things, as {pixel: (ramp, step, how much of the lantern's light it takes)}."""
    pl, f, d = PLACES[art], {}, PLACES[art].dy
    lx, ly = pl.lamp

    def near(x, y, r):
        return math.exp(-((x - lx) ** 2 + (1.2 * (y - ly)) ** 2) / r ** 2)
    a, b, far, wall_far = pl.awning
    # the wall: from the awning's foot to the floor, strokes standing up
    wall = pk.polygon([a, wall_far, (33, 31 + d), (33, 38 + d), (-1, 51 + d)])
    for x, y in wall:
        g = noise(x, (y + x % 3) // 3, 51)
        t = 3.9 + 1.5 * (g - 0.5) + 3.0 * near(x, y, 11) - 0.04 * max(0, y - 34 - d)
        under = across((x, y), a, wall_far) / math.hypot(wall_far[0] - a[0], wall_far[1] - a[1])
        t -= 1.8 if under < 1.4 else 0.6 if under < 2.6 else 0
        f[(x, y)] = (GLOW, t, 0.9 * near(x, y, 15))
    # two tall doorways, deeper in colour, and a bright one far back
    for x0, x1, top, deep in ((2, 6, 30, 1.9), (21, 24, 33, 2.1), (28, 29, 34, 7.4)):
        for x in range(x0, x1 + 1):
            foot = 50.5 + d - 0.385 * (x + 1)
            for y in range(top + d, int(foot) + 1):
                g = noise(x, y // 3, 53)
                f[(x, y)] = (GLOW, deep + 0.9 * (g - 0.5) + (1.6 if x == x0 and deep < 5 else 0), 0.25)
    # the floor
    floor = pk.polygon(pl.floor)
    cut = pk.strokes(pk.lanes(floor, lambda x, y: -0.16), (3, 6), 5)
    for q in floor:
        x, y = q
        t = 5.4 + 2.4 * (noise(cut[q], 0, 55) - 0.5) + 1.1 * math.exp(-((x - 18) / 14) ** 2) - 0.05 * max(0, x - 26)
        if (x, y + 1) not in cut and y > 45 + d or (x + 1, y) not in cut and y > 40 + d:
            t = 2.2          # the edge of the platform
        f[q] = (FLOOR, t, 0.45 * math.exp(-((x - 17) / 15) ** 2))
    # the awning, strokes that run from the wall out to its lip
    for x, y in pk.polygon(pl.awning):
        s = across((x, y), a, b) / math.hypot(b[0] - a[0], b[1] - a[1])
        rib = math.floor(s / 2.2 + 0.015 * x)
        g = noise(rib, (x + 2 * rib) // 6, 57)
        t = 8.0 + 1.5 * (g - 0.5) - 0.05 * s + 1.0 * near(x, y, 14) - (1.3 if s % 4.4 < 1.1 else 0)
        lip = across((x, y), b, far) / math.hypot(far[0] - b[0], far[1] - b[1])
        if s < 1.6:
            t = 9.4          # its near edge catches the light
        elif lip < 1.5:
            t = 8.6
        elif lip < 2.5:
            t = 4.4
        f[(x, y)] = (GLOW, t, 0.9 * near(x, y, 17))
    return {q: v for q, v in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}


# ---- what is lit by the lantern

def lantern(k):
    """The lantern's light, 0 to 1: two slow swells a loop, the smallest at frame 0."""
    return round(8 * (0.5 - 0.5 * math.cos(TAU * k / 24))) / 8


LAMP = ['..dkd..',
        '.dgggd.',
        'dgyyygd',
        'dywwwyd',
        'dywwwyd',
        '.ywwwy.',
        '.dyyyd.',
        '..dkd..']


def lamp(f, pl, g):
    x, y = pl.lamp
    pk.lay(f, pk.sprite(LAMP, {'d': '#6C5420', 'k': '#3C3424', 'g': mix('#D8C858', '#F4E880', g), 'y': mix('#FCE878', '#FFF4B0', g),
                               'w': mix('#FFF8D0', '#FFFFF4', g)}, x - 3, y - 4))
    f[(x, y - 5)] = '#6C5420'


# ---- stars like flowers

def star(f, sx, sy, size, g, ok):
    """A star: a warm yellow heart, five or six fat pale dabs round it, and a soft blue glow. g opens
    it. Thin dabs round a white heart would be a snowflake."""
    petals, reach, dab, heart, halo = ((5, 1.35, 0.85, 0.7, 3.2), (5, 2.2, 1.1, 1.15, 4.8), (6, 2.95, 1.25, 1.6, 6.2))[size]
    cx, cy = sx + (0.5 if size == 1 else 0.0), sy + (0.5 if size == 1 else 0.0)
    reach, dab, halo = reach + 0.3 * g, dab + 0.15 * g, halo + 1.3 * g
    box = math.ceil(halo) + 1
    for y in range(sy - box, sy + box + 1):
        for x in range(sx - box, sx + box + 1):
            if (x, y) not in ok:
                continue
            r = math.hypot(x - cx, y - cy)
            hue = max(0.0, 1 - r / halo)
            c = mix(f[(x, y)], '#5C9CD8', round(8 * (0.75 + 0.25 * g) * min(1, 1.5 * hue)) / 8)
            hits = core = 0
            for i in range(4):
                for j in range(4):
                    px, py = x + (i - 1.5) / 4 - cx, y + (j - 1.5) / 4 - cy
                    th = (math.atan2(py, px) / TAU * petals + 0.31 * sx) % 1.0 - 0.5
                    rr = math.hypot(px, py)
                    hits += (rr - reach) ** 2 + (th * TAU / petals * rr) ** 2 <= dab ** 2
                    core += rr <= heart
            c = mix(c, mix('#D2DEBC', '#FFFBDC', g), round(8 * (0.82 + 0.18 * g) * (0.8 + 0.3 * noise(x // 2, y // 2, 63)) * min(1.0, hits / 14)) / 8)
            f[(x, y)] = mix(c, mix('#FBE284', '#FFF0A4', g), round(8 * min(1, core / 12)) / 8)


# ---- people, a few strokes each. Letters: h hair or hat, f face, c coat, s its shade, l legs

FAR = {'m': ['h', 'f', 'c', 'c', 'l'], 'w': ['h', 'f', 'c', 'c', 'c']}
MID = {'m': [['hh', 'ff', 'cc', 'cs', 'cs', 'l.', 'l.'], ['hh', 'ff', 'cc', 'cs', 'cs', 'll', '.l']],
       'w': [['hh', 'fh', 'cc', 'cs', 'cc', 'cs', 'cs'], ['hh', 'fh', 'cc', 'cs', 'cs', 'cs', 'cc']]}
NEAR = {'m': [['.hh.', '.ff.', 'cccs', 'cccs', 'cccs', '.cs.', '.ll.', '.ll.', '.l..'],
              ['.hh.', '.ff.', 'cccs', 'cccs', 'cccs', '.cs.', '.ll.', 'l.l.', 'l..l']],
        'w': [['.hh.', '.fh.', '.cs.', 'cccs', '.cs.', '.ccs', 'cccs', 'cccs', 'cccs'],
              ['.hh.', '.fh.', '.cs.', 'cccs', '.cs.', '.cs.', 'cccs', 'ccss', 'ccs.']]}
SIT = {'m': ['.hh.', '.ff.', 'cccs', 'cccs', 'cccs', 'lll.', 'l...'], 'w': ['.hh.', '.fh.', '.cs.', 'cccs', 'ccs.', 'cccs', 'ccs.']}
SIT_SMALL = {'m': ['hh', 'ff', 'cs', 'cs', 'll'], 'w': ['hh', 'fh', 'cs', 'cs', 'cc']}

SKIN = '#F0B884'
DRESS = {'am': ('#3C2438', SKIN, '#2C6C80', '#1C4860', '#241C40'), 'aw': ('#6C2C1C', SKIN, '#D04438', '#982838', '#982838'),
         'bm': ('#2C2030', SKIN, '#6C4C88', '#48305C', '#241C40'), 'bw': ('#54301C', SKIN, '#A8CC9C', '#6C9C88', '#6C9C88'),
         'dm': ('#3C2420', SKIN, '#344C88', '#24346C', '#241C40')}


def person(f, rows, who, x, foot, light, flip=False):
    """One figure with its feet on row `foot`. light: 1 in the café's light, 0 in the dark street."""
    legend = dict(zip('hfcsl', (mix('#3C4C8C', c, 0.4 + 0.6 * light) for c in DRESS[who])))
    pk.lay(f, pk.sprite([r[::-1] if flip else r for r in rows], legend, x, foot - len(rows) + 1))


def pair(f, who, xs, foot, size, step, light, way):
    """A man and a woman walking, their left edges at xs. way: 1 coming towards us, -1 going away."""
    for i, sex in enumerate('mw' if who == 'a' else 'wm'):
        rows = FAR[sex] if size == 'far' else (MID if size == 'mid' else NEAR)[sex][(step + i) % 2]
        if way < 0:                 # seen from behind: no face
            rows = [r.replace('f', 'h') for r in rows]
        person(f, rows, who + sex, xs[i], foot, light)


# Where a pair is as it walks: their left edges, the row their feet are on, their size, their light.
# The couple (a) keeps to the terrace's side of the street, the pair (b) to the other, and they pass.
WALK_A = [((42, 44), 40, 'far', 0.3), ((44, 46), 41, 'far', 0.4), ((47, 49), 43, 'mid', 0.55), ((43, 46), 45, 'mid', 0.7),
          ((43, 48), 47, 'near', 0.85), ((44, 49), 49, 'near', 1.0), ((37, 43), 47, 'near', 1.0), ((30, 41), 52, 'near', 1.0)]
WALK_B = [((33, 39), 44, 'mid', 1.0), ((37, 41), 45, 'mid', 1.0), ((42, 45), 46, 'mid', 0.9), ((48, 51), 47, 'mid', 0.8),
          ((54, 57), 46, 'mid', 0.65), ((56, 58), 44, 'far', 0.55), ((54, 56), 43, 'far', 0.4), ((51, 53), 42, 'far', 0.3)]


def couple_at(k):
    """The couple's (place on WALK_A, way), or None while they sit: up the street, a stop, to the
    front table; later back the same way, two frames to a pose."""
    if k < 16:
        return min(5, max(0, (k - 2) // 2)), 1
    if k < 20:
        return 6 + (k - 16) // 2, 1
    return None if k < 32 else (7 - (k - 32) // 2, -1)


def pair_at(k):
    """The pair's (place on WALK_B, way), or None while they sit."""
    if 18 <= k < 34:
        return (k - 18) // 2, -1
    return (6 - (k - 34) // 2, 1) if k >= 34 else None


WAITER = ['.hh..', '.ff..', '.ww..', 'wwwv.', 'wwwv.', 'wwwv.', 'wwwv.', '.wwv.', '.wwv.', '.d.d.']
WAITER_STEP = WAITER[:-1] + ['d..d.']
WAITER_BEND = ['......', '...hh.', '...ff.', '.wwww.', 'wwwwww', 'wwwv..', 'wwv...', 'wwwv..', 'wwwv..', '.d.d..']
WHITE = {'h': '#33202C', 'f': SKIN, 'w': '#FFFCEC', 'v': '#B4BCD0', 'd': '#28204C'}


def waiter(f, x, foot, pose, way, tray=True):
    """The waiter: a white coat and apron, plain dark hair, a small tray at his shoulder."""
    rows = {'stand': WAITER, 'step': WAITER_STEP, 'bend': WAITER_BEND}[pose]
    px = pk.sprite([r if way > 0 else r[::-1] for r in rows], WHITE, x, foot - 9)
    pk.lay(f, px)
    if tray:
        tx, ty = (x + 3, foot - 6) if pose != 'bend' else (x + 4, foot - 5)
        if way < 0:
            tx, ty = (x - 2, ty) if pose != 'bend' else (x - 3, ty)
        pk.lay(f, {(tx + i, ty): '#5C4468' for i in range(4)}, {(tx + 1, ty - 1): '#C83C30', (tx + 2, ty - 1): '#FFF4C8'})


def waiter_at(k):
    """(x, pose, way) of the waiter: two frames to a pose, two pixels a step or so."""
    if 4 <= k < 14:
        return 24 - (k - 2) // 2 * 2, ('step', 'stand')[k // 2 % 2], -1
    if 14 <= k < 18:
        return 13, 'bend', -1
    if 18 <= k < 26:
        return (13, 17, 20, 23)[(k - 18) // 2], ('stand', 'step')[k // 2 % 2], 1
    if 26 <= k < 32:
        return 24, 'bend', 1
    return 24, 'stand', 1


def table(f, cx, y, w, legs=True, things=()):
    """A round white table: its top w px across, seen a little from above, on one leg."""
    rows = [(w - 2, '#FFFBE4'), (w, '#F4ECD0'), (w - 2, '#B8A8A0')] if w > 5 else [(w, '#FFF8DC'), (w - 2, '#C0ACA0')]
    for j, (n, c) in enumerate(rows):
        for i in range(n):
            f[(cx - n // 2 + i, y + j)] = c
    if legs:
        h = 3 if w > 5 else 2
        for j in range(h):
            f[(cx, y + len(rows) + j)] = '#5C3038'
        if w > 5:
            f[(cx - 1, y + len(rows) + h - 1)] = f[(cx + 1, y + len(rows) + h - 1)] = '#5C3038'
    for x, yy, c in things:
        f[(x, yy)] = c


CHAIR = ['b....', 'b....', 'bb...', 'bsssb', 'b...b', 'b...b']


def chair(f, x, y, way=1):
    pk.lay(f, pk.sprite([r if way > 0 else r[::-1] for r in CHAIR], {'b': '#74341C', 's': '#E8B050'}, x, y))


def company(f, pl, k):
    """Everyone and their tables, the farthest first."""
    d = pl.dy
    e = k - k % 2
    # strokes of people at the back, along the wall
    for x, who in ((19, 'aw'), (22, 'dm')):
        person(f, ['h', 'f', 'c', 'c', 'l'], who, x, 44 + d, 1.0)
    pk.lay(f, {(x, 42 + d): '#FFF8DC' for x in (20, 21)}, {(21, 43 + d): '#7C4030'})
    # the back table, at the terrace's edge, with its pair
    a, b, out = couple_at(e), pair_at(e), []
    if b is None:
        person(f, SIT_SMALL['w'], 'bw', 33, 44 + d, 1.0, flip=True)
        person(f, SIT_SMALL['m'], 'bm', 39, 44 + d, 1.0)
    for who, at, walk in (('a', a, WALK_A), ('b', b, WALK_B)):
        if at:
            xs, y, size, light = walk[at[0]]
            out.append((y, who, xs, size, at[0], light, at[1]))
    late = [o for o in out if o[0] > 44]
    for y, who, xs, size, step, light, way in sorted(o for o in out if o[0] <= 44):
        pair(f, who, xs, y + d, size, step, light, way)
    table(f, 36, 41 + d, 5)
    for y, who, xs, size, step, light, way in sorted(late):
        pair(f, who, xs, y + d, size, step, light, way)
    # the diner at the left and the waiter
    person(f, SIT['m'], 'dm', 1, 49 + d, 1.0)
    table(f, 9, 45 + d, 7, things=[(8, 44 + d, '#C83C30')])
    x, pose, way = waiter_at(e)
    waiter(f, x, 49 + d, pose, way, tray=True)
    # the front table
    if a is None:
        person(f, SIT['m'], 'am', 30, 52 + d, 1.0)
        person(f, SIT['w'], 'aw', 41, 52 + d, 1.0, flip=True)
    elif a[0] < 7:
        chair(f, 30, 47 + d)
        chair(f, 40, 47 + d, -1)
    table(f, 37, 47 + d, 7, things=[(36, 46 + d, '#C83C30'), (39, 46 + d, '#8CB468')] if 28 <= e < 32 else ())


# ---- the whole picture

@functools.lru_cache(None)
def fields(art):
    """The sky's strokes and the cobbles', and the pixels the stars may light."""
    d = PLACES[art].dy
    solid = set(houses(art)) | set(terrace(art))
    sky = [(x, y) for y in range(38 + d) for x in range(N) if (x, y) not in solid]
    stones = [(x, y) for y in range(36 + d, N) for x in range(N) if (x, y) not in solid]
    stones = [q for q in stones if q[1] >= 37 + d]
    sky = [q for q in sky if q not in set(stones)]
    return Field(sky, sky_angle, 61, 3, (3, 6)), Field(stones, stone_angle, 71, 6, (3, 5))


def picture(k, art):
    pl, d = PLACES[art], PLACES[art].dy
    sky, stones = fields(art)
    f = {}
    for q in sky.lanes:
        tone, _ = sky.at(q, k)
        low = max(0.0, min(1.0, q[1] / (30 + d)))
        quiet = not art and near_calm(*q)
        f[q] = pt(SKY, round(4 * (2.0 + 2.2 * low ** 1.4 + (tone - 0.5) * (1.2 if quiet else 2.4))) / 4)
    for n, (sx, sy, size, at) in enumerate(pl.stars):
        u = (k - at) % FRAMES
        star(f, sx, sy, size, pk.swell(u, 0, 7, 9, 18), sky.lanes)
    glow = lantern(k)
    for q in stones.lanes:
        x, y = q
        tone, _ = stones.at(q, k)
        grain, joint = cobble(x, y - d)
        # the café's light falls on the stones beside it; the far side and the far end are in the dark
        lit = math.exp(-(max(0, x - 42) / 12) ** 2) * min(1.0, 0.1 + (y - 37 - d) / 12)
        t = 1.9 + 4.4 * lit + 2.8 * (grain - 0.5) - 1.6 * joint + (1.5 if tone > 0.66 else 0) * (1 - joint) + 0.4 * glow * lit
        f[q] = pt(STONE, round(4 * max(0.5, t)) / 4)
    pk.lay(f, houses(art))
    for q, (ramp, t, take) in terrace(art).items():
        f[q] = pt(ramp, round(4 * (t + 1.5 * take * glow)) / 4)
    pk.lay(f, branch(art))
    lamp(f, pl, glow)
    people = {}
    company(people, pl, k)
    pk.lay(f, people)
    return f


STILL = picture(0, False)


def frame(k, art):
    """Frame k. On the face the sky beside the clock keeps frame 0's strokes."""
    f = picture(k, art)
    if not art:
        f.update({q: c for q, c in STILL.items() if near_calm(*q)})
    return f


KEYS = (0, 8, 14, 18, 24, 28, 36, 42)

if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        pk.key_frames(SLUG, KEYS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, KEYS)
    pk.finish(problems, code)
