"""longship: Longship, a spare of Film II: Frontier and Adventure. A fjord at first light: steep walls of slate and
blue-green stand one behind another on both sides, a thin waterfall hangs on the right-hand one, and between them a
band of cold gold dawn lies on the water. Out of the fog slides a long, low ship of our own, clinker-built in dark warm
wood, with a tall carved dragon at its prow, a stern that curls up like the dragon's tail, and round shields in red,
ochre, teal and cream along the rail. Its mast is down and stowed, so the low line of the ship stays clean.

The story, once a loop, told from the fog: fog lies between the walls. It draws off to the left and the ship comes out of it, prow first,
six rowers leaning together, a steersman at the stern, a child at the prow with a lantern and one arm round the
dragon's neck. The child holds the lantern up and points; the oars rest; the large smooth back of something gentle
slides by beneath the bow and is gone. The rowers turn to one another, and the dragon's carved eye looks down. Then the
oars dip again, the ship slides into the next bank of fog, and the fog closes.

The loop begins part of the way through it, at START, so that its first frame (a thumbnail) shows the whole ship clear
of the fog and rowing. The code counts the story's own frames; a loop frame is the story's less START. Loop frames: 0-3
rowing, clear; 4-17 the lantern up, the oars at rest from 6 to 19, the creature from 7 to 18, the rowers turning from 8;
20-33 rowing on into the next bank as it closes; 34-37 the fog lies over all; 38-47 the ship comes out of it again.

The ship, its crew and its oars take a new place on even frames only, and the odd frames stand half way between, so a
passing edge cannot flicker; settled() holds the few pixels where the fog's soft edge and the ship would still beat
together. The fog moves on every frame, in wide banks with soft ends. No mast and yard (they make a cross), no horned
helmet, no rune or other sign: the shields carry plain halves, rings and bands. The face has the same fjord, its walls
in the side columns and its ship a little smaller and lower."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frontier_kit as fk  # noqa: E402
from frontier_kit import N, hexc, mix, rgb  # noqa: E402
from night_kit import fit_palette  # noqa: E402

SLUG = 'longship'
META = {"title": "Longship", "category": "creative",
        "description": "A dragon-prowed longship rows out of the fog of a fjord at dawn, and something large and gentle "
                       "slides by beneath its bow. #longship #fjord #pixelart"}
FRAMES, SPEED = 48, 200
START = 14              # the story's frame that the loop begins on; even, so that the ship still moves on even frames

# ---- colours

SKY = {True: [(0, '#12283A'), (8, '#1A3A4A'), (15, '#2E5C62'), (21, '#6C8C7C'), (26, '#BCB27E'), (30, '#EACB80'),
              (34, '#FBE3A0')],
       False: [(0, '#12283A'), (12, '#173444'), (25, '#24505A'), (28, '#5A7E74'), (31, '#A8A67A'), (34, '#E4C67C'),
               (38, '#FBE3A0')]}
SEA = {True: 34, False: 38}                     # the far edge of the water
DAWN = 33                                       # the column the dawn is behind

fk.register_ramps({
    'fr_longship_rock': fk.make_ramp(['#0B1B28', '#16333F', '#285058', '#4D7A78', '#A9B592']),
    'fr_longship_sea': fk.make_ramp(['#0A2230', '#12394A', '#2A626C', '#86A08A', '#F2D48E'])})
ROCK, WATER = 'fr_longship_rock', 'fr_longship_sea'
FOG = ['#6E9096', '#8FAEAD', '#B4C8BE', '#D6D9BE']       # its hollows .. its lit tops
HAZE = '#9DB2A4'

WOOD = {'K': '#170D10', 'D': '#2C1817', 'W': '#4A281E', 'L': '#74432B', 'V': '#5C3424', 'G': '#B9793F', 'R': '#EDB562',
        'e': '#FFF0BE', 'p': '#170D10', 't': '#F6E6C0', 'r': '#CE3F34', 'o': '#D8922F', 'g': '#2E8681'}
COAT = '#2C5C98'
RED, OCHRE, TEAL, CREAM = '#C23A30', '#DE9A34', '#2C918C', '#F0DFB4'


def ramp(name, steps):
    """Colours of a ramp at fractional steps (an array), as an array of RGB."""
    r = np.array([rgb(c) for c in fk.paint_kit.RAMPS[name]], float)
    s = np.clip(steps, 0, len(r) - 1.001)
    i = s.astype(int)
    f = (s - i)[..., None]
    return r[i] * (1 - f) + r[i + 1] * f


def blend(a, c, w):
    """Lay colour c (hex or array) over picture a by weight w (an array or a number)."""
    c = np.array(rgb(c), float) if isinstance(c, str) else c
    w = np.asarray(w, float)
    return a + (c - a) * (w[..., None] if w.ndim else w)


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def vnoise(x, y, seed, wrap=None):
    """Smooth value noise 0..1 at arrays x, y (cells one unit across); wrap: cells round which x repeats."""
    tab = np.random.RandomState(seed).rand(64, 64)
    xi, yi = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - xi, y - yi
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    at = lambda i, j: tab[(j) % 64, (i % wrap) if wrap else i % 64]     # noqa: E731
    return ((at(xi, yi) * (1 - fx) + at(xi + 1, yi) * fx) * (1 - fy)
            + (at(xi, yi + 1) * (1 - fx) + at(xi + 1, yi + 1) * fx) * fy)


YY, XX = np.mgrid[0:N, 0:N]
Y, X = YY.astype(float), XX.astype(float)


# ---- the walls of the fjord

def edge_at(points, y):
    """The column of a wall's edge at row y, from (row, column) corners."""
    return np.interp(y, [p[0] for p in points], [p[1] for p in points])


# Each wall, far to near: (side, haze, [blades]), a blade its inner edge as (row, column) corners, its top first. The
# blades of a wall stand one before another, the nearest to the panel's side in front.
WALLS = {
    True: [(-1, .74, [[(24, 17), (27, 20), (31, 22), (34, 26)]]),
           (1, .70, [[(22, 47), (26, 45), (30, 44), (34, 40)]]),
           (-1, .40, [[(8, 13), (12, 15), (21, 17), (28, 18), (34, 22)], [(13, 8), (20, 13), (34, 17)]]),
           (1, .34, [[(5, 54), (9, 52), (14, 51), (20, 48), (27, 47), (34, 44)], [(9, 60), (18, 54), (34, 49)]]),
           (-1, .04, [[(-9, 8), (2, 10), (6, 13), (15, 13), (22, 16), (30, 17), (37, 21)],
                      [(-4, 2), (6, 7), (18, 8), (26, 12), (37, 15)], [(6, -2), (16, 2), (28, 4), (37, 8)]]),
           (1, 0, [[(-9, 56), (3, 55), (8, 57), (19, 54), (27, 53), (38, 49)],
                   [(10, 64), (18, 60), (28, 59), (38, 55)]])],
    False: [(-1, .72, [[(27, 13), (31, 19), (38, 25)]]),
            (1, .68, [[(27, 53), (31, 47), (38, 41)]]),
            (-1, .34, [[(22, 6), (26, 10), (30, 12), (38, 18)]]),
            (1, .30, [[(20, 58), (26, 54), (31, 52), (38, 47)]]),
            (-1, .04, [[(-9, 5), (4, 7), (8, 9), (18, 8), (25, 9), (30, 11), (41, 15)],
                       [(-3, 1), (8, 3), (20, 4), (30, 6), (41, 9)]]),
            (1, 0, [[(-9, 60), (4, 58), (9, 59), (16, 56), (25, 55), (31, 54), (42, 50)],
                    [(14, 64), (24, 60), (33, 59), (42, 55)]])]}


def foot_of(foot, x, w, haze):
    """The row a wall meets the water: a low, broken line of rocks on the near ones."""
    return foot - (np.round(2.4 * vnoise(x / 3.1, x * 0, 140 + w)) if haze < .2 else 0)


def walls(a, art):
    """Paint the walls over the sky: each blade a bright edge where the dawn catches it, a lit face, a shaded face and a
    dark foot of the next; ledges of moss across them; haze by distance and mist at the foot."""
    for w, (side, haze, blades) in enumerate(WALLS[art]):
        foot = blades[0][-1][0]
        for b, pts in enumerate(blades):
            run = np.round(edge_at(pts, Y))
            col = run + (np.random.RandomState(40 + 7 * w + b).rand(40)[(Y / 3.4).astype(int)] > .6) * -side
            inside = (X - col) * -side <= 0 if side > 0 else X <= col
            here = inside & (Y >= pts[0][0]) & (Y <= foot_of(foot, X, w, haze))
            deep = np.abs(X - col)                                      # how far in from the edge
            tilt, wide = ((.40, 4.6), (-.22, 4.8), (.28, 3.8))[(b + w) % 3]
            cell = (np.abs(X - run) + tilt * (Y - pts[0][0]) + 30) / wide           # long slanting faces of bare rock
            i = np.floor(cell).astype(int)
            tone = np.random.RandomState(60 + 5 * w + b).rand(99)[i % 99]
            s = np.where(i % 2 == 0, 3.6 + 1.6 * tone, 1.2 + 1.2 * tone)  # lit and shaded by turns
            s = s + np.where((i % 2 == 0) & ((cell - i) * wide < 1), .9, 0) - .05 * deep
            chip = vnoise(X * 0 + b, Y / 3.1, 80 + w) > .36
            s = np.where(deep < 1, np.where(chip, 7.4, 5.4), np.where(deep < 3, np.maximum(s, 4.8), s))
            s = s * (.72 + .28 * ease((Y + 4) / 30))
            c = ramp(ROCK, s)
            shelf = np.zeros((N, N), bool)                                # a few grassy shelves on the near walls
            for q in range(4 if haze < .2 else 0):
                y0, n = round(pts[0][0] + 7 + 9 * q + 2 * b), 4 - q % 2
                if 0 <= y0 < foot - 5:
                    d0 = 2 + (q * 3 + b * 2) % 5
                    shelf[y0] |= (deep[y0] >= d0) & (deep[y0] < d0 + n)
                    shelf[y0 + 1] |= (deep[y0] >= d0 + 1) & (deep[y0] < d0 + n + 1)
            c = np.where(shelf[..., None], blend(c, '#6E9660', .5), c)
            c = blend(c, SKY[art][4][1], .2 * ease((Y - foot + 26) / 22) * ease(1 - deep / 7))
            low = ease((Y - foot + 9) / 9) * (.2 if haze < .2 else .55)
            c = blend(c, HAZE, np.clip(haze + (1 - haze) * low, 0, 1))
            a = np.where(here[..., None], c, a)
    return a


FALL = {True: (58, 6, 37), False: (61, 12, 41)}         # the waterfall: column, lip, foot


def waterfall(a, k, art):
    """A thin fall on the near right-hand wall: a pale thread that shifts a pixel as it drops; soft knots of white
    slide down it, one past each pixel every twelve frames."""
    x0, top, foot = FALL[art]
    for y in range(top, foot + 1):
        u = (y - top) / (foot - top)
        x = x0 - round(1.6 * u * u) + (1 if y < top + 3 else 0)
        knot = .5 + .5 * math.cos(2 * math.pi * (y / 15 - k / 12))
        a[y, x] = blend(a[y, x], '#E4EEE2', .62 + .22 * knot)
        if y > top + 4:
            a[y, x - 1] = blend(a[y, x - 1], '#A9C6C4', .22 + .3 * u)
        if u > .6:
            a[y, min(63, x + 1)] = blend(a[y, min(63, x + 1)], '#A9C6C4', .7 * (u - .5))
    return a


# ---- the water

def water(a, art):
    """Still water: the sky's gold lane down the middle in level bars, the walls upside down at the sides."""
    sea = SEA[art]
    d = (Y - sea) / (N - sea)
    out = a.copy()
    half = 8 + 13 * np.maximum(0, d)
    bar = vnoise(X / 9 + 3 * vnoise(Y * 0, Y / 2, 5), Y / 1.25, 11)
    lane = ease(1.25 - np.abs(X - DAWN - 5 * (bar - .5)) / half)
    s = 2.6 + 1.1 * (1 - d) + lane * (6.6 - 4.4 * d) * (.55 + .6 * bar)
    s += .9 * (vnoise(X / 7, Y / 1.1, 21) - .5)
    c = ramp(WATER, s)
    mirror = np.clip(2 * sea - YY, 0, N - 1)                            # the walls, dim, upside down
    ref = a[mirror, XX]
    wall = np.where(X < DAWN, ease((edge_at([(sea, 19), (63, 9)], Y) - X) / 6),
                    ease((X - edge_at([(sea, 47), (63, 57)], Y)) / 6))
    c = blend(c, blend(ref, '#0E2A38', .5), .55 * wall)
    c = blend(c, '#F8E2A4', .5 * ease(1 - (Y - sea) / 3) * ease(1.5 - np.abs(X - DAWN) / 12))
    return np.where((Y >= sea)[..., None] & ~near_rock(art)[..., None], c, out)


def near_rock(art):
    """Where the two near walls stand below the far edge of the water."""
    out = np.zeros((N, N), bool)
    for w, (side, haze, blades) in list(enumerate(WALLS[art]))[-2:]:
        col = np.round(edge_at(blades[0], Y))
        out |= ((X >= col) if side > 0 else (X <= col)) & (Y <= foot_of(blades[0][-1][0], X, w, haze))
    return out


_STILL = {}


def still(art):
    if art not in _STILL:
        a = np.array([[rgb(fk.sky_colour(SKY[art], y))] * N for y in range(N)], float)
        g = ease(1 - np.hypot((X - DAWN) / 2.6, Y - SEA[art]) / 13) * (1 if art else ease((Y - 26) / 5))
        a = blend(a, '#FFEDB8', .4 * g)
        a = walls(a, art)
        _STILL[art] = water(a, art)
    return _STILL[art].copy()


# ---- the ship, facing right. Its own units: u from the stern's curl, v up from the water (row 0 the lowest strake)

HEAD = {True: ["..g..........",
               "g.gg.gWWW..LR",
               "gg.ggWLLLWWWL",
               ".gggWeeeLLLWL",
               "..ggLeepWWWWW",
               "gggWWWWWtWtWt",
               ".ggWWWDrr.r..",
               "...DWWWWWtWt.",
               ".ggDWWDWWWW..",
               "...DWL......."],
        False: ["..g.......",
                "g.ggWWW.LR",
                "gggWLLLWWL",
                ".ggLeeLLWW",
                "..gLepWWWW",
                "gggWWWtWt.",
                ".gDWWrr.r.",
                "ggDWWWWW.."]}
EYE = {True: (5, 3, 3), False: (4, 3, 2)}                  # column, row and width of the two rows of its eye


class Plan:
    """The measures of one version's ship."""

    def __init__(self, art):
        self.art = art
        self.shields = 7
        self.rowers = 6
        self.first = 6                        # the column of the first shield
        self.len = 37 if art else 36                        # stem at the rail
        self.wl = 46 if art else 51
        self.mid = self.len / 2 - .5

    def rail(self, u):
        """How high the rail stands at u: low amidships, rising to both ends."""
        t = abs(u - self.mid) / self.mid
        return (6.8 if self.art else 6.0) + (4.6 if self.art else 4.0) * t ** 2.8

    def keel(self, u):
        t = abs(u - self.mid) / self.mid
        return 7.5 * ((t - .66) / .34) ** 1.6 if t > .66 else 0.0


def ring(c1, c2):
    return [[c1 if max(abs(i - 2), abs(j - 2)) == 2 or (i == 2 and j == 2) else c2 for i in range(5)] for j in range(5)]


def half(c1, c2):
    return [[(c1 if j < 2 else c2) if (i, j) != (2, 2) else WOOD['D'] for i in range(5)] for j in range(5)]


def band(c1, c2):
    return [[c2 if j in (1, 3) else c1 for i in range(5)] for j in range(5)]


SHIELDS = [ring(RED, CREAM), half(TEAL, CREAM), ring(OCHRE, RED), band(CREAM, TEAL), half(RED, OCHRE),
           ring(TEAL, OCHRE), half(CREAM, RED)]

# hair, beard (None: none), braid, skin, fur
CREW = [('#B4502A', '#B4502A', None, '#E8B48C', '#C9B894'), ('#E9C25C', None, '#E9C25C', '#F0C49C', '#8A6A50'),
        ('#3A2420', '#4A2E26', None, '#A86E4A', '#D9CBAA'), ('#D9D2C0', '#E6E0D0', None, '#E0A884', '#6E5244'),
        ('#8A3A22', None, '#8A3A22', '#EBBB94', '#CDBB98'), ('#5E3A24', '#7A4A2A', None, '#D49A70', '#9A7A5C')]


def person(px, u, v, look, who, tall=0):
    """A head 3 wide and 3 high over a fur collar whose row is v; look -1 aft, 1 forward."""
    hair, beard, braid, skin, fur = who
    back, front = (2, 0) if look < 0 else (0, 2)
    for i in range(3):
        px[(u + i, v + 3 + tall)] = hair
        px[(u + i, v)] = fur
    px[(u + back, v + 2 + tall)] = hair
    px[(u + 1, v + 2 + tall)] = skin
    px[(u + front, v + 2 + tall)] = mix(skin, '#3A1E1A', .12)
    px[(u + back, v + 1)] = braid or mix(hair, '#1A1014', .35)
    px[(u + 1, v + 1)] = beard or skin
    px[(u + front, v + 1)] = beard or mix(skin, '#3A1E1A', .25)
    if braid:
        px[(u + back, v)] = braid


def neck(p):
    """The dragon's neck: centre columns and widths by height, from the stem to under the jaw."""
    top = 24 if p.art else 21
    L = p.len
    pts = [(4, L - 2.6, 3), (7, L - .6, 4.2), (10, L + .9, 4.6), (13, L + 1.4, 4.4), (16, L + .6, 4), (top - 5, L - .6, 4)]
    return top, pts


# The oars' poses: how far forward the blade reaches, how low it is, whether it is in the water.
POSES = {'catch': (6, -4, 1), 'pull': (2, -5, 1), 'end': (-6, -4, 1), 'lift': (-5, -1, 0), 'swing': (4, -1, 0),
         'rest': (-3, -3, 0)}
LEAN = {'catch': -1, 'pull': 0, 'end': 1, 'lift': 1, 'swing': 0, 'rest': 0}


def ship(p, pose, lantern, eye, look):
    """The ship's pixels {(u, v): colour}, and the oars' apart, for one state of its crew."""
    px, W = {}, WOOD
    L = p.len
    # the stern: the last strakes sweep up and curl over, like a tail
    tail = ([(4, 5.5, 3.2), (7, 3.2, 3), (10, 1.6, 2.6), (13, .9, 2.2), (16, 1.2, 1.8), (18, 2.2, 1.6)] if p.art else
            [(3, 4.8, 3), (6, 2.6, 2.8), (9, 1.3, 2.4), (12, .9, 2), (15, 1.8, 1.6)])
    for v in range(3, tail[-1][0] + 1):
        c, w = (np.interp(v, [t[0] for t in tail], [t[i] for t in tail]) for i in (1, 2))
        lo, hi = round(c - w / 2), round(c + w / 2 - .5)
        for u in range(lo, hi + 1):
            px[(u, v)] = W['R'] if u == hi and v > p.rail(u) else W['D'] if u == lo else W['W']
    t = tail[-1][0]
    for u, v, c in ((3, t, 'R'), (3, t + 1, 'G'), (4, t + 1, 'R'), (5, t, 'G'), (5, t - 1, 'G'), (4, t - 2, 'L')):
        px[(u, v)] = W[c]
    # the hull: strakes that follow the rail
    for u in range(2, L + 1):
        top, low = round(p.rail(u)), round(p.keel(u))
        for v in range(low, top + 1):
            d = top - v
            c = 'G' if d == 0 else 'V' if d in (4, 6, 8) else 'W'
            if v == low:
                c = 'K'
            px[(u, v)] = W[c]
    # the neck and the head
    top, pts = neck(p)
    for v in range(4, top - 3):
        c, w = (np.interp(v, [t[0] for t in pts], [t[i] for t in pts]) for i in (1, 2))
        lo, hi = round(c - w / 2), round(c + w / 2 - .5)
        for u in range(lo, hi + 1):
            s = 'R' if u == hi else 'D' if u == lo else 'L' if (v + u) % 3 == 0 and v > 8 else 'W'
            px[(u, v)] = W[s]
        if v > 14 and v % 2:
            px[(lo - 1, v)] = W['g']
    rows = HEAD[p.art]
    hu = L - (4 if p.art else 3)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                px[(hu + i, top - j)] = W[ch]
    ex, ey, ew = EYE[p.art]
    for j in range(2):
        for i in range(ew):
            px[(hu + ex + i, top - ey - j)] = W['e']
    px[(hu + ex + (ew - 1 if eye == 0 else ew - 1), top - ey - (0 if eye == 0 else 1))] = W['p']
    # the steersman, standing, and the long oar over the quarter
    sv = round(p.rail(p.first - 1))
    who = ('#CFC6B4', '#E9E2D0', None, '#DDA27C', '#A98C68')
    for v in range(sv + 1, sv + 4):
        for u in range(p.first - 1, p.first + 2):
            px[(u, v)] = '#2E5A66' if u < p.first + 1 else '#1E3E4A'
    person(px, p.first - 1, sv + 4, 1, who)
    # the rowers
    for i in range(p.rowers):
        u = p.first + 2 + 4 * i
        person(px, u + LEAN[pose], round(p.rail(u + 1)) + 2, look[i], CREW[i])
    # the child, an arm round the dragon's neck
    cu = L - 5
    cv = round(p.rail(cu + 1)) + 2
    for v in range(cv - 1, cv + 3):
        for u in range(cu, cu + 3):
            px[(u, v)] = COAT if u < cu + 2 else '#4A8CC0'
    for u in range(cu, cu + 3):
        px[(u, cv + 5)] = '#F6D46A'
        px[(u, cv + 4)] = px[(u, cv + 3)] = '#F6CBA2' if u > cu else '#D9A63E'
    px[(cu + 2, cv + 4)] = '#4A2A22'
    if lantern:
        for q in ((cu - 1, cv + 2), (cu - 1, cv + 3), (cu - 1, cv + 4), (cu + 3, cv + 2), (cu + 4, cv + 1)):
            px[q] = '#4A8CC0'
        px[(cu + 5, cv)] = px[(cu - 1, cv + 5)] = '#F6CBA2'
        lamp = (cu - 2, cv + 6)
    else:
        px[(cu + 3, cv + 1)] = px[(cu - 1, cv + 1)] = '#4A8CC0'
        lamp = (cu - 2, cv - 1)
    # the shields, each overlapping the next one forward
    for i in reversed(range(p.shields)):
        u0 = p.first + 4 * i
        v0 = round(p.rail(u0 + 2))
        for j in range(5):
            for q in range(5):
                if (q in (0, 4)) + (j in (0, 4)) < 2:
                    c = SHIELDS[i][j][q]
                    px[(u0 + q, v0 + 1 - j)] = mix(c, '#1A1420', .22 * (j > 2) + .14 * (q == 0))
    for q, c in (((0, 0), '#FFF8DC'), ((1, 0), '#FFE08A'), ((0, 1), '#FFE08A'), ((1, 1), '#FFC65C'),
                 ((0, 2), '#3A1E1A'), ((1, 2), '#3A1E1A'), ((0, -1), '#5A2E20'), ((1, -1), '#5A2E20')):
        px[(lamp[0] + q[0], lamp[1] + q[1])] = c
    # the oars
    reach, low, wet = POSES[pose]
    oars = []
    for i in range(p.rowers):
        u = p.first + 4 + 4 * i
        v = round(p.rail(u)) - 4
        oars.append([(a, b) for a, b in fk.line(u, v, u + reach, low)])
    steer = fk.line(p.first - 1, sv + 2, p.first - 5, -3)
    return px, oars, steer, lamp, wet


# ---- the loop

def even(k):
    return k - k % 2


STROKE = [('catch', 2), ('pull', 4), ('end', 2), ('lift', 2), ('swing', 2)]
SEQ = [s for s, h in STROKE for _ in range(h)]


def state(k):
    """What the crew do at frame k: (oar pose, lantern up, the eye down, which way each rower looks)."""
    k = even(k)
    pose = 'rest' if 20 <= k < 34 else SEQ[(k - 34) % 12] if k >= 34 else SEQ[(k + 4) % 12]
    look = [-1] * 6
    if 22 <= k < 30:
        look = [1] * 6
    elif 30 <= k < 34:
        look = [1, -1, 1, -1, 1, -1]
    return pose, 18 <= k < 32, 24 <= k < 32, look


def along(k, art):
    """The column of the ship's stern at frame k: on with the pull, easing with the swing, a drift while they rest."""
    k = even(k)
    x = -6 if art else -5
    for j in range(2, k + 1, 2):
        pose = state(j)[0]
        x += 0 if pose == 'rest' and j % 4 == 0 else 1
    return x


def lay_ship(a, k, art, oars_at=None):
    """The ship at frame k, with its reflection and its lantern's light; oars_at: the frame whose oar pose it keeps."""
    p = Plan(art)
    pose, up, down, look = state(k)
    px, oars, steer, lamp, wet = ship(p, pose, up, down, look)
    if oars_at is not None:
        pose = state(oars_at)[0]
        _, oars, _, _, wet = ship(p, pose, up, down, look)
    x0, wl = along(k, art), p.wl
    top = max(v for _, v in px)
    room = N - 1 - wl
    # the reflection: the whole ship, pressed to the rows there are, broken by the water's bars
    squeeze = min(.8, (room - 1) / top)
    for j in range(1, room + 1):
        v = round((j - 1) / squeeze)
        shift = round(1.3 * math.sin(j * 1.9) * min(1, j / 4))
        for u in range(-6, p.len + 12):
            near = [rgb(px[q]) for q in ((u - 1, v), (u, v), (u + 1, v), (u, v + 1)) if q in px]
            x = x0 + u + shift
            if len(near) > 1 and 0 <= x < N:
                a[wl + j, x] = blend(a[wl + j, x], blend(np.mean(near, 0), '#0E2634', .46),
                                     .78 - .36 * j / room)
    for (u, v), c in px.items():
        x, y = x0 + u, wl - v
        if 0 <= x < N and 0 <= y < N:
            a[y, x] = rgb(c)
    for q in range(2, p.len - 3):                                       # a thin light line where it parts the water
        if 0 <= x0 + q < N:
            a[wl + 1, x0 + q] = blend(a[wl + 1, x0 + q], '#B8C4A0', .28)
    for line in oars:
        for n, (u, v) in enumerate(line):
            x, y = x0 + u, wl - v
            if 0 <= x < N and y < N:
                tip = n >= len(line) - 2
                c = '#8E5C38' if v > 0 else '#A87C50' if not tip else '#CC9C60'
                a[y, x] = blend(a[y, x], c, .85 if v > 0 else .7)
        if wet:
            u, v = line[-1]
            for q in (1, 2):                                            # a small pale ring where the blade dips
                x = x0 + u + (q if pose == 'end' else -q)
                if 0 <= x < N:
                    a[wl - v, x] = blend(a[wl - v, x], '#C8D4B4', .42 / q)
    for u, v in steer:
        if 0 <= x0 + u < N:
            a[wl - v, x0 + u] = blend(a[wl - v, x0 + u], '#8A5A36', .9 if v >= 0 else .55)
    # the lantern's light
    lx, ly = x0 + lamp[0] + .5, wl - lamp[1] - .5
    g = ease(1 - np.hypot(X - lx, Y - ly) / (6.5 if up else 5)) * (.42 if up else .3)
    g[int(ly):int(ly) + 2, np.clip([int(lx), int(lx) + 1], 0, N - 1)] = 0
    return blend(a, '#F2A850', g)


def creature(a, k, art):
    """A long, smooth back that rises under the bow, slides aft and sinks, with one small wave before it."""
    t = (k - 20) / 13
    if not 0 < t < 1:
        return a
    row = 56 if art else 61
    cx = (57 if art else 55) - 24 * t
    high = (8 if art else 6.6) * math.sin(math.pi * t) ** .7
    long = 13 if art else 11
    for x in range(N):
        d = (x - cx) / long
        if abs(d) >= 1:
            continue
        h = high * (1 - abs(d) ** 2.1) ** .78 * (1 - .16 * d)
        for j in range(int(round(h))):
            y = row - j
            edge = round(h) - 1 - j                                     # how far under its wet crest
            c = '#0F2A3A'
            if edge == 0:
                c = '#7FB2A6' if abs(d + .1) < .17 else '#4A8086' if abs(d + .1) < .36 else '#2F5E68'
            elif edge == 1 and abs(d) < .62:
                c = '#24505C'
            a[y, x] = blend(a[y, x], c, .5 if j == 0 else 1)
    s = math.sin(math.pi * t)
    for q, w in ((-13, .5), (-12, .7), (-11, .4), (11, .3), (13, .25), (15, .18)):
        x = int(round(cx + q))
        if 0 <= x < N:
            a[row - (q < -11), x] = blend(a[row - (q < -11), x], '#E6E6C4', w * s)
    return a


def veil(k, art, t2):
    """What lies behind the ship: a low veil along the far shore and, in the art version, a wisp high on the walls."""
    thin = .42 * ease(1 - np.abs(Y - SEA[art] - 1) / 5) * (.35 + .9 * t2)
    if not art:
        return thin * ease((Y - 29) / 3)
    wisp = ease(1 - np.abs(Y - 15 - 2.5 * np.sin(X / 9)) / 4.5)
    wisp = wisp * ease((vnoise(X / 16 + 4 * k / FRAMES, Y * 0, 39, 4) - .3) / .5) * ease((np.abs(X - DAWN) - 6) / 10)
    return np.maximum(thin, .4 * wisp)


def fog(a, k, art, behind=False):
    """The banks: one lies over the whole water as the story begins and draws off to the left; the next comes in from the
    right and closes over the ship. Their tops billow; their colour runs from blue-green hollows to gold-lit crowns."""
    sea = SEA[art]
    drift = k / FRAMES
    t1 = vnoise(X / 10.67 + 6 * drift, Y / 5, 31, 6)
    t2 = vnoise(X / 16 - 4 * drift, Y / 3.4, 33, 4)
    tex = .55 * t1 + .45 * t2
    back = 78 - 106 * ease((k + 3) / 24) if k < 24 else -28             # the edge of the bank that leaves
    u = (k - 27) / 19
    come = 84 - 100 * min(1, .6 * u + .4 * ease(u)) if u > 0 else 90            # the edge of the one that comes
    wob = 9 * (vnoise(X * 0 + 1, Y / 7, 35) - .5) + 8 * (tex - .5)
    left = ease((back + wob - X) / 17 + .5)
    right = ease((X - come - wob) / 17 + .5)
    body = np.maximum(left, right)
    shut = ease((6 - k) / 6) if k < 24 else ease((k - 41) / 6)           # it stands higher as the story begins
    crown = (20 - 13 * shut if art else 29.5 - 2 * shut) + 5 * vnoise(X / 11, Y * 0, 37) * (1 if art else .5)
    body = body * ease((Y - crown) / (9 if art else 6 - 4 * shut))
    body *= 1 - .22 * ease((Y - 57) / 7)
    sun = ease(1 - np.hypot((X - DAWN) / 1.4, (Y - sea + 2) * 1.1) / 22)
    s = np.clip(-.1 + 2.1 * tex + 1.5 * sun - .02 * (Y - sea), 0, 2.99)
    s = np.round(s * 6) / 6
    r = np.array([rgb(c) for c in FOG], float)
    i = np.minimum(s.astype(int), 2)
    c = r[i] + (r[i + 1] - r[i]) * (s - i)[..., None]
    alpha = veil(k, art, t2) if behind else body
    return blend(a, c, np.round(alpha * 24) / 24)


def frame(k, art):
    """The story's frame k, before the palette is fitted."""
    a = still(art)
    a = fog(waterfall(a, k, art), k, art, behind=True)
    b = lay_ship(a.copy(), k, art)
    if k % 2:                                                           # on its way to the next place
        b = b * .5 + lay_ship(a.copy(), k + 1, art, k) * .5 if k < FRAMES - 1 else b
    a = b
    a = creature(a, k, art)
    b = fog(a, k, art)
    if not art:                                                         # the clock's space and what is beside it keep still
        b[:28, 10:55] = still(False)[:28, 10:55]
    return np.clip(np.round(b), 0, 255).astype(int)


def settled(a):
    """Where the fog's soft edge meets the moving ship, a few pixels would go on, off and on within 0.5 s: such a pixel
    keeps the colour before its brief change, and nothing else is touched. a: the frames as the panel shows them."""
    a = a.copy()
    n = len(a)
    for _ in range(60):
        lum = a @ np.array([.299, .587, .114])
        d = np.roll(lum, -1, 0) - lum
        hit = False
        for y, x in zip(*np.nonzero((np.abs(d) >= fk.FLICKER_DELTA).sum(0) >= 3)):
            turns = []
            for k in range(n):
                v = d[k, y, x]
                if abs(v) >= fk.FLICKER_DELTA and (not turns or (v > 0) != turns[-1][1]):
                    turns.append((k, v > 0))
            for (k0, _), (k1, _), (k2, _) in zip(turns, turns[1:], turns[2:]):
                if (k2 - k0) * SPEED < 1000 * fk.FLICKER_SECONDS:
                    a[k1 + 1:k2 + 1, y, x] = a[k1, y, x]
                    hit = True
                    break
        light = fk.lightness(list(a))                                   # the same for the kit's blink rule, in L*
        for y, x in zip(*np.nonzero(np.ptp(light, axis=0) >= 8)):
            low = int(np.argmin(light[:, y, x]))                        # _peaks() counts from the darkest frame
            peaks = [low + p for p in fk._peaks(light[:, y, x], 8.0)]
            for p, q in zip(peaks, peaks[1:] + [peaks[0] + n] if peaks else []):
                if (q - p) * SPEED * fk.MAX_HZ < 1000 and len(peaks) > 1:
                    for k in range(p + 1, q + 1):
                        a[k % n, y, x] = a[p % n, y, x]
                    hit = True
                    break
        if not hit:
            return a
    raise ValueError('some pixels would not settle')


_FITTED = {}


def fitted():
    """Both versions' frames in one palette of 236 colours, the sky's, the shields' and the dragon's kept exact, then
    settled: fitted here, before the flicker rule is applied, so that the kit's own fit has nothing left to move."""
    if not _FITTED:
        both = {art: [{(x, y): hexc(a[y, x]) for y in range(N) for x in range(N)}
                      for a in (frame(k, art) for k in range(FRAMES))] for art in (False, True)}
        keep = {RED, OCHRE, TEAL, CREAM, COAT, *FOG, *(WOOD[c] for c in 'KDWRet')}
        keep |= {fk.sky_colour(SKY[art], y) for art in both for y in range(0, 33, 2)}
        fit_palette(both[False] + both[True], 236, keep={c.upper() for c in keep})
        for art, fr in both.items():
            done = settled(np.array([[[rgb(f[(x, y)]) for x in range(N)] for y in range(N)] for f in fr]))
            _FITTED[art] = np.roll(done, -START, axis=0)                # from the story's order to the loop's
    return _FITTED


def paint(v):
    frames = fitted()[v.art]
    if not v.art:                                                       # the sky behind the clock, from edge to edge
        for y in range(N):
            for x in range(N):
                v.back.put(x, y, fk.C(hexc(frames[0][y, x])))
    fk.press(v, [{(x, y): hexc(a[y, x]) for y in range(N) for x in range(N)} for a in frames], 'fjord')


if __name__ == '__main__':
    low = {k: min(c) for k, c in fk.text_contrast(skies={'longship': SKY[False]}).items()}
    if min(low.values()) < fk.MIN_TEXT_CONTRAST:
        raise ValueError(f'text contrast under {fk.MIN_TEXT_CONTRAST}: {low}')
    _, problems, code = fk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED,
                                 background={"gradient": [SKY[False][0][1], SKY[False][2][1]]})
    fk.finish(problems, code)
