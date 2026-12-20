"""backgammon, "Backgammon": the dice are gathered up and rolled across a walnut backgammon board at a café table on the Bosphorus,
for Games IV: Game Night (2027-09-09, 18:00).

The picture. We are the near player, sitting at a café table in the late afternoon with a backgammon board in front of us and a big
window behind the table: pale sky, low far hills in haze, and the broad blue water of the Bosphorus with no building or landmark on it.
The board lies level with its bar upright in the middle: a dark walnut frame and field, 24 long points in rust and pale maple by turns,
six to a quarter. Our right hand (a slate-blue sleeve) comes in from the bottom edge. Our opponent sits at the far-left corner of the
table, beyond the panel's edge; his forearm in a moss-green jumper lies on the table there, the hand resting palm down beside his tulip
glass of tea. Ours stands on its saucer at the near-right corner. Both glasses steam a little.

The game, as played. 24 points, six in each quarter, a bar down the middle; 15 checkers a side; two dice thrown together into the right-
hand half of the board from the thrower's seat, where they must land flat (Wikipedia, "Backgammon", the board, set-up and rules of play;
the World Backgammon Federation's rules on the throw). We play the ivory checkers, home board at our near right; the opponent plays the
dark ones, home board at the far right. The position is a real one a few moves in: we opened with 3-1 (8/5 6/5) and the opponent
answered with the same roll and the same play, so the board stands turned half round on itself: ours 24x2, 13x5, 8x2, 6x4, 5x2; the
opponent's the same in his own count (our 1, 12, 17, 19 and 20 points). Our dice show 3 and 2 in the gap between the two right-hand
quarters. Pips are dots only; 3 and 2 are diagonal rows, so no pair of pips stands level like eyes. In Istanbul cafés tavla is mostly
thrown from the hand, so the hand is our dice cup.

Scale. Both versions are level views of the board with no perspective, as the chess table on game-night-a: each point is a whole
number of pixels wide (4 on the face, 6 on the art) and each checker as wide as its point, five to a point's length, the look-down
angle set so that a checker is 2 rows deep on the face (30 degrees) and 3 on the art. A board of 54 x 41 cm then comes out 54 x 26 px on
the face, about 114 px a metre. The art comes 1.5 times closer and shows the right-hand half, the bar and two points of the left half.
The dice are hand-set blocks 5 px (face) and 7 px (art) wide, about 2.7 times their true 16 mm, so that every pip has a rim of the
die's face round it (smaller, corner pips merge into the walnut and a die reads as a notched blob or an eye); the window and the room behind are painted level behind the table rather than cast through the camera.

The story, once a loop (48 frames at 200 ms on the shared three-frame beat, 32 poses). Frame 0: the dice lie showing 3 and 2, our hand
open on the table's near edge. Our hand goes up to the dice, closes over them and draws back; the fist shakes twice; then it opens
forward over the near-right quarter and the two dice tumble across the gap, each step shorter than the last, roll over a face or two and
stop where they lay before, 3 and 2 up. The hand goes back to its place. So the loop closes when the hand has gathered the dice back
into itself and thrown them to the same rest: the throw is the same each loop. The opponent's hand rests, the tea steams, the water
glints outside the window's side panes.

The face: the clock and date on the window's pale sky and water, between two cream mullions 46 px apart (the panes beyond run off the
panel at the same spacing); nothing at x 10-54 above row 28 changes.

Helpers: Tones (a painting kept as ramp and step per pixel), PLAN (each version laid out in pixels), window, table, board, point,
checker, CHECKERS (the position), DICE and dice poses, HANDS and the roll's timeline, glass, steam."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'backgammon'
FRAMES, SPEED = 48, 200
META = {"title": "Backgammon", "category": "creative",
        "description": "Game night at a café on the Bosphorus: the dice are gathered up and thrown across a walnut backgammon board, "
                       "tulip glasses of tea steaming beside it and the water blue in the window. #gamenight #backgammon #pixelart"}
TEXT = ('#24120C', '#3E1008')          # clock in deep walnut, date in deep rust, on the window's pale sky and water

pk.register_ramps({
    # the window: a pale late-afternoon sky, far hills in haze, the Bosphorus
    'gn_backgammon_sky': pk.make_ramp(['#4A5A74', '#7A8CA6', '#A8B8CA', '#CCD6DC', '#E8E8E0', '#FFF6E4']),
    'gn_backgammon_hills': pk.make_ramp(['#3E4A60', '#5A6880', '#7A88A0', '#9CA8BC', '#BCC4D2', '#DCE0E8']),
    'gn_backgammon_sea': pk.make_ramp(['#163450', '#265678', '#3C78A0', '#64A0C4', '#9CC6DC', '#DCF0F4']),
    # the window frame and sill, painted cream
    'gn_backgammon_paint': pk.make_ramp(['#3C3428', '#6E6452', '#A09682', '#C8BEA8', '#E6DEC8', '#FFFAEA']),
    # the café table: a pale grey marble top
    'gn_backgammon_marble': pk.make_ramp(['#2E3034', '#585C5E', '#848886', '#ACAEA8', '#CECEC4', '#EEECE2']),
    # the board: walnut frame and field, rust and maple points
    'gn_backgammon_walnut': pk.make_ramp(['#140A06', '#2C160C', '#4A2614', '#6C3C1E', '#93582C', '#BE7E44']),
    'gn_backgammon_rust': pk.make_ramp(['#2A0C06', '#561A0C', '#842A12', '#AE4220', '#D2643A', '#F09460']),
    'gn_backgammon_maple': pk.make_ramp(['#3E2A16', '#6E5232', '#A08054', '#C8A876', '#E6CC9C', '#FAEACA']),
    # the checkers and the dice
    'gn_backgammon_ivory': pk.make_ramp(['#3A3230', '#6E625A', '#A69884', '#D0C4AE', '#EEE6D4', '#FFFCF2']),
    'gn_backgammon_ebony': pk.make_ramp(['#08060A', '#18120F', '#2C221C', '#463830', '#66564A', '#8E7E70']),
    # people: our hand and the opponent's, a slate-blue shirt and a moss-green jumper
    'gn_backgammon_skin_near': pk.make_ramp(['#2A140E', '#5A3220', '#8A5636', '#B47E56', '#D6A47A', '#F2CCA4']),
    'gn_backgammon_skin_far': pk.make_ramp(['#1C0C08', '#3C1E12', '#62341E', '#8A4E2E', '#AE6E46', '#D09466']),
    'gn_backgammon_slate': pk.make_ramp(['#121A2C', '#22324E', '#364C70', '#506A92', '#7490B4', '#A8C0D8']),
    'gn_backgammon_moss': pk.make_ramp(['#141E12', '#24341E', '#3A4E2C', '#56683C', '#7A8A54', '#A8B07C']),
    # tea in the tulip glasses, and its steam
    'gn_backgammon_tea': pk.make_ramp(['#1A0604', '#3E0E06', '#6A1C0A', '#962E0E', '#BE4E1C', '#E07C3C']),
    'gn_backgammon_steam': pk.make_ramp(['#6A6A6C', '#8A8C8E', '#AAACAC', '#C8CAC8', '#E2E4E0', '#FAFAF4']),
})
SKY, HILLS, SEA, PAINT, MARBLE, WALNUT, RUST, MAPLE, IVORY, EBONY, SKIN_N, SKIN_F, SLATE, MOSS, TEA, STEAM = (
    'gn_backgammon_' + w for w in 'sky hills sea paint marble walnut rust maple ivory ebony skin_near skin_far slate moss tea steam'.split())
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def vn(x, y, scale=4.0, seed=0):
    """Smooth noise in 0..1 over arrays of places."""
    x, y = np.broadcast_arrays(np.asarray(x, float) / scale, np.asarray(y, float) / scale)
    x0, y0 = np.floor(x), np.floor(y)

    def h(a, b):
        v = np.sin(a * 127.1 + b * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (h(x0, y0) * (1 - tx) + h(x0 + 1, y0) * tx) * (1 - ty) + (h(x0, y0 + 1) * (1 - tx) + h(x0 + 1, y0 + 1) * tx) * ty


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light is laid on along each material's own ramp."""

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
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, on, by, only=None):
        on = on & (self.step >= 0)
        if only is not None:
            on &= np.isin(self.name, [self.index(n) for n in only])
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def sprite(self, rows, x0, y0, legend, flip=False):
        """A hand-drawn sprite of letters, its top left at (x0, y0); legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def is_(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, np.floor(self.step * 2 + 0.5) / 2)[on]


# ---- each version laid out in pixels. pw: a point's width (= a checker's), ch: a checker's depth in rows, L: a point's length
# (5 checkers), gap: rows between the two rows of points, bar: the bar's width, fx: the frame's width at the sides, fy its depth at
# the far and near ends, front: the board's near side in rows. x0: the panel column of the left frame's inner edge... left points
# start there; y0: the far frame's top row. glass: the bottom row of the window's glass; mull: the mullions' left columns.

PLAN = {
    False: dict(pw=4, ch=2, gap=3, bar=4, fx=1, fy=1, front=1, x0=4, y0=35, glass=24, sill=2, mull=(8, 54), mw=2,
                horizon=13, die=3),
    True: dict(pw=6, ch=3, gap=4, bar=5, fx=2, fy=2, front=2, x0=-24, y0=22, glass=15, sill=2, mull=(44,), mw=2,
               horizon=8, die=5),
}
for _P in PLAN.values():
    _P['L'] = 5 * _P['ch']
    _P['far'] = _P['y0'] + _P['fy']                         # the far points' base row
    _P['near'] = _P['far'] + 2 * _P['L'] + _P['gap'] - 1    # the near points' base row
    _P['bar_x'] = _P['x0'] + 6 * _P['pw']                   # the bar's first column
    _P['x1'] = _P['bar_x'] + _P['bar'] + 6 * _P['pw'] - 1   # the right-hand points' last column
    _P['bottom'] = _P['near'] + _P['fy']                    # the near frame's last row
    _P['gap_y'] = _P['far'] + _P['L']                       # the gap's first row


def col_x(P, c):
    """The first panel column of the points in board column c (0 at the far left, 11 at the far right)."""
    return P['x0'] + c * P['pw'] + (P['bar'] if c >= 6 else 0)


# the position, by our count (we play ivory, moving to our home board at the near right). Our point n (1-12) lies on the near row
# in board column 12 - n; n (13-24) on the far row in column n - 13. The opponent's checkers are listed by our count too.
OURS = {24: 2, 13: 5, 8: 2, 6: 4, 5: 2}
THEIRS = {1: 2, 12: 5, 17: 2, 19: 4, 20: 2}            # his own 24, 13, 8, 6 and 5 points
assert sum(OURS.values()) == 15 and sum(THEIRS.values()) == 15 and not set(OURS) & set(THEIRS)


def place(n):
    """(near row?, board column) of our point n."""
    return (True, 12 - n) if n <= 12 else (False, n - 13)


def point_colour(near, c):
    """Points alternate along each row; a point and the one facing it across the board differ."""
    return RUST if (c + (0 if near else 1)) % 2 == 0 else MAPLE


# ---- the window and the room

def window(T, art):
    """The window: sky, far hills, the water; two cream mullions (one on the art) at an even spacing that runs on past the panel; the
    bottom rail and sill. Painted level behind the table."""
    P = PLAN[art]
    g, hz = P['glass'], P['horizon']
    T.put(YY <= g, SKY, 7.6 - 1.4 * YY / max(1, hz))
    # far hills: two or three low summits running off both edges, a paler farther ridge behind
    far = hz - 1.2 - 1.6 * np.sin(XX / 64 * 5.0 + 1.3) - 0.8 * np.sin(XX / 64 * 11 + 0.4)
    near_h = hz + 0.4 - 1.9 * np.exp(-((XX - (14 if art else 18)) / 15) ** 2) - 1.3 * np.exp(-((XX - (50 if art else 48)) / 12) ** 2)
    T.put((YY >= np.floor(far)) & (YY <= hz) & (YY <= g), HILLS, 7.4)
    T.put((YY >= np.floor(near_h)) & (YY <= hz) & (YY <= g), HILLS, 6.6)
    # the water: pale near the far shore, a broad lit band, deepening toward us
    d = (YY - hz) / max(1, g - hz)
    sea = 7.4 - 1.9 * d + 0.5 * (vn(XX * 0.25, YY, 3.0, 4) - 0.5)
    T.put((YY > hz) & (YY <= g), SEA, np.clip(sea - 0.4, 5.6, 7.6))
    T.put((YY == hz + 1) & (YY <= g), SEA, 8.4)
    # mullions and the bottom rail, cream paint lit from the window's side
    for m in P['mull']:
        T.put((XX >= m) & (XX < m + P['mw']) & (YY <= g), PAINT, 7.6)
        T.put((XX == m + P['mw'] - 1) & (YY <= g), PAINT, 6.2)
    T.put((YY > g) & (YY <= g + P['sill']), PAINT, 7.8)
    T.put(YY == g + P['sill'], PAINT, 5.8)


def side_glints(T, art, p):
    """Glints on the water: on the face only in the side panes (outside the clock's columns), on the art anywhere on the water. Each
    is a short level dash that swells and fades over many poses, on its own phase."""
    P = PLAN[art]
    hz, g = P['horizon'], P['glass']
    spots = [(2, hz + 4, 3, 0.0), (58, hz + 6, 3, 0.45), (4, hz + 8, 2, 0.7), (60, hz + 3, 2, 0.2)] if not art else \
        [(6, hz + 3, 3, 0.0), (22, hz + 5, 4, 0.35), (35, hz + 2, 3, 0.6), (52, hz + 4, 3, 0.15), (28, hz + 6, 2, 0.8)]
    for x, y, w, ph in spots:
        if y > g:
            continue
        a = 0.5 + 0.5 * math.cos(2 * math.pi * (p / BEATS - ph))
        if a < 0.3:
            continue
        on = (YY == y) & (XX >= x) & (XX < x + w) & T.is_(SEA)
        T.lift(on, 1.6 * a)


def table(T, art):
    """The marble top from the sill to the bottom edge, lighter toward the window, with a soft grain."""
    P = PLAN[art]
    top = P['glass'] + P['sill'] + 1
    grain = vn(XX * 0.6 + YY * 0.9, YY * 1.4, 5.0, 3)
    T.put(YY >= top, MARBLE, 4.6 - 1.2 * (YY - top) / (N - top) + 0.6 * (grain - 0.5))
    T.put(YY == top, MARBLE, 4.4)                     # the shadow under the sill


# ---- the board

def point(T, P, near, c):
    """One long point, base at the frame, tip toward the gap; edge pixels half covered take a darker step of the point's own colour."""
    x = col_x(P, c)
    pw, L = P['pw'], P['L']
    name = point_colour(near, c)
    base = 6.4 if name == MAPLE else 5.2
    for j in range(L):
        y = P['near'] - j if near else P['far'] + j
        hw = pw / 2 * (1 - (j + 0.5) / L)
        for i in range(pw):
            off = abs(i + 0.5 - pw / 2)
            cover = np.clip(hw - off + 0.5, 0, 1)
            if cover >= 0.7:
                T.dot(x + i, y, name, base - (0.0 if near else 0.4))
            elif cover >= 0.3:
                T.dot(x + i, y, name, base - 2.2)


def board(T, art):
    """The walnut frame, the field, the bar and the 24 points."""
    P = PLAN[art]
    x_left = P['x0'] - P['fx']
    x_right = P['x1'] + P['fx']
    rows = (YY >= P['y0']) & (YY <= P['bottom'])
    cols = (XX >= x_left) & (XX <= x_right)
    T.put(rows & cols, WALNUT, 3.0)                                                       # frame
    field = (YY >= P['far']) & (YY <= P['near']) & (XX >= P['x0']) & (XX <= P['x1'])
    T.put(field, WALNUT, 2.0 + 0.4 * (vn(XX * 0.3, YY * 2.0, 2.0, 8) - 0.5))           # the field, a step below the frame
    T.put(field & (XX >= P['bar_x']) & (XX < P['bar_x'] + P['bar']), WALNUT, 3.0)       # the bar, level with the frame
    T.put((XX == P['bar_x']) & field, WALNUT, 4.2)                                         # its lit left edge
    T.put((XX == P['bar_x'] + P['bar'] - 1) & field, WALNUT, 1.6)
    T.put((YY == P['y0']) & cols, WALNUT, 5.0)                                             # the far frame's lit top edge (the window light)
    T.put((YY > P['bottom']) & (YY <= P['bottom'] + P['front']) & cols, WALNUT, 1.6)       # the near side, in shade
    T.put((YY == P['bottom'] + P['front'] + 1) & cols, MARBLE, 3.2)                        # its shadow on the table
    for c in range(12):
        for near in (False, True):
            point(T, P, near, c)


# checkers, hand-set: L the lit top, M the top, D the near half in shade, d the rim's darkest edge
CHECKER = {
    False: ['LLLL', 'DDDD'],
    True: ['.LLLL.', 'LMMMMD', '.DDDd.'],
}
CHECKER_INK = {IVORY: dict(L=(IVORY, 9.4), M=(IVORY, 8.4), D=(IVORY, 6.2), d=(IVORY, 5.0)),
               EBONY: dict(L=(EBONY, 5.4), M=(EBONY, 3.8), D=(EBONY, 1.8), d=(EBONY, 0.8))}


def checkers(T, art):
    """Every checker on its point, stacked from the frame along the point, farther ones first."""
    P = PLAN[art]
    rows = CHECKER[art]
    for side, pos in ((IVORY, OURS), (EBONY, THEIRS)):
        for n in sorted(pos):
            near, c = place(n)
            x = col_x(P, c)
            ks = range(pos[n] - 1, -1, -1) if near else range(pos[n])
            for k in ks:
                y = (P['near'] - (k + 1) * P['ch'] + 1) if near else (P['far'] + k * P['ch'])
                T.sprite(rows, x, y, CHECKER_INK[side])
            # a soft shadow row below the nearest checker of a far stack, toward us
            if not near:
                y = P['far'] + pos[n] * P['ch']
                T.lift((YY == y) & (XX >= x) & (XX < x + P['pw']) & T.is_(RUST, MAPLE, WALNUT), -1.4)


# ---- the dice. Hand-set: W the lit top face, w its shade, p a pip, F the front face, f its shaded side, k the darkest edge.
# Pips on the top face inside a 1 px rim: 3 a diagonal row, 2 two opposite corners, so no two pips stand level side by side.
DIE = {
    False: {3: ['WWWWw', 'WpWWw', 'WWpWw', 'WWWpw', 'FFFFf'],
            2: ['WWWWw', 'WpWWw', 'WWWWw', 'WWWpw', 'FFFFf'],
            'roll': ['WWWWw', 'WWWWw', 'FFFFf', 'FFpFf', 'FFFFk'],
            'edge': ['.WWw.', 'WWWWw', 'FFFFf', '.FFf.']},
    True: {3: ['WWWWWWw', 'WpWWWWw', 'WWWpWWw', 'WWWWWpw', 'WWWWWWw', 'FFFFFFf', 'FFFFFFk'],
           2: ['WWWWWWw', 'WpWWWWw', 'WWWWWWw', 'WWWWWpw', 'WWWWWWw', 'FFFFFFf', 'FFFFFFk'],
           'roll': ['WWWWWWw', 'WWWWWWw', 'FFFFFFf', 'FFFpFFf', 'FpFFFpf', 'FFFFFFf', 'kkkkkkk'],
           'edge': ['..WWw..', '.WWWWw.', 'WWWWWWw', 'FFFFFFf', '.FFpFf.', '..FFf..']},
}
DIE_INK = dict(W=(IVORY, 9.6), w=(IVORY, 8.2), p=(EBONY, 1.4), F=(IVORY, 7.2), f=(IVORY, 5.6), k=(IVORY, 4.0))

# the throw: each die's way across the gap, as (pose, x, y, face) from the moment it leaves the hand to its rest. Places are in
# board units: x in points from the bar's right edge, y in rows from the gap's first row, scaled to each version. Each step is
# shorter than the last; the die rolls over (roll, edge) while it moves and lands on its number.
REST = {3: (2.15, -0.55), 2: (4.10, 0.75)}
THROW = {
    3: [(18, 5.15, 0.30, 'edge'), (19, 4.45, -0.30, 'roll'), (20, 3.80, -0.60, 'edge'), (21, 3.25, -0.50, 'roll'),
        (22, 2.55, -0.45, 'edge'), (23, 2.15, -0.55, 3)],
    2: [(19, 5.40, 2.70, 'roll'), (20, 4.95, 2.10, 'edge'), (21, 4.55, 1.60, 'roll'), (22, 4.25, 1.05, 'edge'),
        (23, 4.10, 0.75, 2)],
}
GATHER = 10                         # the pose the hand closes over the dice; from then until the throw they are in the hand


def die_at(art, d, p):
    """(x, y, face) of die d at pose p, or None while it is in the hand."""
    P = PLAN[art]
    rest = REST[d] + (d,)
    if GATHER <= p < THROW[d][0][0]:
        return None
    where = rest
    for q, x, y, face in THROW[d]:
        if q <= p:
            where = (x, y, face)
    x, y, face = where
    if face == d and p >= THROW[d][-1][0]:
        x, y = REST[d]
    px = P['bar_x'] + P['bar'] + x * P['pw']
    py = P['gap_y'] + y * P['ch'] - (1 if art else 0)
    return int(math.floor(px + 0.5)), int(math.floor(py + 0.5)), face


def dice(T, art, p):
    for d in (3, 2):
        at = die_at(art, d, p)
        if at is None:
            continue
        x, y, face = at
        rows = DIE[art][face]
        # a soft shadow under the die, toward us and to the left, away from the window
        sh = (YY == y + len(rows)) & (XX >= x - 1) & (XX < x + len(rows[0]) - 1)
        T.lift(sh & T.is_(WALNUT, RUST, MAPLE), -1.2)
        T.sprite(rows, x, y, DIE_INK)


# ---- hands. Palm down, seen from above, drawn by hand: s skin, S its lit knuckles, m shade between fingers and under, t the thumb,
# w the wrist (darker), c the cuff of the sleeve. Our right hand comes up from the bottom edge, fingers away from us, thumb on its
# left (the inner side). The fist holds the dice; the open hand throws.

NEAR_HAND = {
    False: {
        'rest': ['.S.S.S.', '.SsSsSs', '.ssssss', 'tssssss', '.tsssss', '..wwww.', '..cccc.'],
        'reach': ['.S.S.S.', '.SsSsSs', '.ssssss', 'tssssss', '.tssss.', '..wwww.', '..cccc.'],
        'cup': ['.mmmmm.', '.SSSSSs', '.ssssss', 'tssssss', '.tssss.', '..wwww.', '..cccc.'],
        'fist': ['.SSSS..', 'tSsSsm.', 'tsssss.', '.sssss.', '.wwww..', '.cccc..'],
        'open': ['S.S.S.S', 'SsSsSsS', '.ssssss', 'tssssss', '.wwww..', '.cccc..'],
    },
    True: {
        'rest': ['..S.S.S..', '.SsSsSsS.', '.sSsSsSss', 'msssssssm', 'tssssssss', 'tssssssss', '.tsssssm.',
                 '..wwwww..', '..ccccc..', '.cccccc..'],
        'reach': ['..S.S.S..', '.SsSsSsS.', '.sSsSsSss', 'msssssssm', 'tssssssss', '.tssssss.', '..sssssm.',
                  '..wwwww..', '..ccccc..', '.cccccc..'],
        'cup': ['..mmmmm..', '.mSSSSSm.', '.sSSSSSss', 'msssssssm', 'tssssssss', '.tssssss.', '..sssssm.',
                '..wwwww..', '..ccccc..', '.cccccc..'],
        'fist': ['..SSSS...', '.SsSsSm..', '.sssssm..', 'tssssss..', 'tssssss..', '.ssssm...', '..www....',
                 '..ccc....', '.cccc....'],
        'open': ['.S.S.S.S.', '.SsSsSsS.', '.sssssss.', '.sssssss.', 'tssssssm.', '.tsssssm.', '..wwwww..',
                 '..ccccc..', '.cccccc..'],
    },
}
NEAR_INK = dict(S=(SKIN_N, 6.6), s=(SKIN_N, 5.6), m=(SKIN_N, 3.8), t=(SKIN_N, 4.8), w=(SKIN_N, 3.4), c=(SLATE, 5.6))

# the roll's timeline: (pose, hand pose, x, y) with x, y the hand's top-left in board units as the dice are (from the bar's right
# edge in points, rows from the gap's first row); the sleeve runs from the cuff to the bottom edge. Poses not listed hold the last.
ROLL = [(0, 'rest', 4.10, 5.60), (7, 'reach', 3.60, 2.20), (8, 'reach', 3.20, 0.90), (9, 'cup', 2.95, -0.05),
        (10, 'cup', 2.95, -0.05), (11, 'fist', 3.50, 1.60), (12, 'fist', 4.10, 3.00), (13, 'fist', 4.10, 3.35),
        (14, 'fist', 4.10, 2.95), (15, 'fist', 4.10, 3.35), (16, 'fist', 4.10, 2.95), (17, 'fist', 4.40, 2.10),
        (18, 'open', 4.70, 1.75), (20, 'open', 4.70, 2.30), (22, 'rest', 4.40, 4.50), (25, 'rest', 4.10, 5.60)]


def near_hand(T, art, p):
    P = PLAN[art]
    kind, hx, hy = ROLL[0][1:]
    for q, k, x, y in ROLL:
        if q <= p:
            kind, hx, hy = k, x, y
    rows = NEAR_HAND[art][kind]
    x = int(math.floor(P['bar_x'] + P['bar'] + hx * P['pw'] + 0.5))
    y = int(math.floor(P['gap_y'] + hy * P['ch'] + 0.5))
    # the sleeve: from the cuff straight down to the bottom edge, a shade darker on its right side
    cuff = [i for i, ch in enumerate(rows[-1]) if ch == 'c']
    c0, c1 = x + cuff[0], x + cuff[-1]
    yb = y + len(rows)
    T.put((YY >= yb) & (XX >= c0 - 1) & (XX <= c1 + 1), SLATE, 4.6)
    T.put((YY >= yb) & (XX == c1 + 1), SLATE, 3.4)
    T.put((YY >= yb) & (XX == c0 - 1), SLATE, 5.4)
    # a soft shadow on the board under the fingers' far side
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != '.' and 0 <= x + i < N and 0 <= y + j < N:
                on[y + j, x + i] = True
    ring = (np.roll(on, -1, 1) | np.roll(on, 1, 0)) & ~on & T.is_(WALNUT, RUST, MAPLE, MARBLE, IVORY, EBONY)
    T.lift(ring, -1.2)
    T.sprite(rows, x, y, NEAR_INK)


# the opponent's left forearm and hand on the table at the far left, from the panel's edge: fingers to the right, thumb on the near
# side (below), the wrist and a moss-green cuff to the left, the sleeve running off the edge.
FAR_HAND = {
    False: ['cc..SSSS..', 'ccwsSsSsSs', 'ccwsssssss', 'ccwmsssssm', 'cc..ttt...'],
    True: ['........SS.', 'ccwwsssSsSs', 'ccwwsssssss', 'ccwwsssssss', 'ccwwmmsssss', '......ttt..'],
}
FAR_INK = dict(S=(SKIN_F, 6.4), s=(SKIN_F, 5.4), m=(SKIN_F, 3.6), t=(SKIN_F, 4.6), w=(SKIN_F, 3.4), c=(MOSS, 5.4))


def far_hand(T, art):
    """The opponent rests his hand beside his glass while we throw. On the art he is out of the picture."""
    if art:
        return
    rows = FAR_HAND[art]
    x, y = 0, 29
    sleeve = (XX < 2) & (YY >= y - 1) & (YY <= y + 4)
    T.put(sleeve, MOSS, 4.6)          # the sleeve to the edge
    T.put(sleeve & (YY == y - 1), MOSS, 6.2)
    T.put((YY == y + len(rows)) & (XX >= 2) & (XX <= 10) & T.is_(MARBLE), MARBLE, 4.2)
    T.sprite(rows, x, y, FAR_INK)


# ---- tea: a tulip glass on a small saucer, the tea a deep amber-red seen through the glass, a pale rim and a lit edge toward the
# window. g glass rim and lit edge, G its brightest, a tea, A tea lit, b the glass's narrow waist, s saucer, S its lit rim, r its
# red band, k its shadow.
GLASS = {
    'small': ['GggG', 'gAag', '.ab.', 'gAag', '.aa.', 'sSSs', '.kk.'],
    'big': ['.GgggG.', '.gAaag.', '..Aab..', '..aab..', '.gAaag.', '.Aaaab.', '.gaaag.', '..ggg..', 'srSSSrs', '.skkks.'],
}
GLASS_INK = dict(G=(PAINT, 9.6), g=(PAINT, 8.0), a=(TEA, 4.2), A=(TEA, 6.4), b=(TEA, 3.0), s=(IVORY, 7.6), S=(IVORY, 9.0),
                 r=(RUST, 4.8), k=(MARBLE, 3.0))
GLASSES = {
    False: [('small', 11, 23), ('big', 57, 50)],
    True: [('big', 56, 49)],
}


def glasses(T, art):
    for size, x, y in GLASSES[art]:
        T.sprite(GLASS[size], x, y, GLASS_INK)


def steam(T, art, p):
    """A thin wisp over each glass, its bend climbing two lengths a loop. On the face the far glass's wisp stays left of column 10."""
    for size, x, y in GLASSES[art]:
        w = len(GLASS[size][0])
        height, amp = (6, 0.8) if size == 'small' else (9, 1.2)
        for i in range(height):
            u = i / height
            wob = amp * math.sin(2 * math.pi * (u * 1.3 - 2 * p / BEATS)) * (0.4 + u)
            sx = x + w / 2 - 0.5 + wob + 0.5 * u
            sy = y - 1 - i
            a = math.sin(math.pi * min(1.0, (u + 0.1) * 1.1)) * (1 - u) ** 0.5
            if a > 0.25:
                xi, yi = int(math.floor(sx + 0.5)), int(math.floor(sy + 0.5))
                if not art and size == 'small' and xi >= 9:
                    continue
                if 0 <= xi < N and 0 <= yi < N and T.step[yi, xi] >= 0:
                    T.lift((XX == xi) & (YY == yi), 1.3 * a, only=[SKY, SEA, HILLS, MARBLE, PAINT, WALNUT])


# ---- the whole scene

_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        window(T, art)
        table(T, art)
        board(T, art)
        checkers(T, art)
        glasses(T, art)
        far_hand(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(art, p=0):
    T = still(art).copy()
    side_glints(T, art, p)
    steam(T, art, p)
    dice(T, art, p)
    near_hand(T, art, p)
    return T


def picture(art, k):
    im = np.zeros((N, N, 3))
    scene(art, beat(k)).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            p = beat(k)
            if p not in poses:
                poses[p] = np.clip(picture(art, k), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'roll')


def ground():
    """The face's ground behind the clock and date, as stops of (row, colour) down column 31, for the check of the text."""
    im = film(False)[0]
    return [(y, hexc(im[y, 31])) for y in range(4, 26)]


if __name__ == '__main__':
    if '--look' in sys.argv:
        from PIL import Image
        out = os.path.expanduser('~/.cache/pixoo-designs/backgammon/')
        os.makedirs(out, exist_ok=True)
        poses = [int(a) for a in sys.argv[sys.argv.index('--look') + 1:]] or [0]
        row = []
        for art in (False, True):
            for p in poses:
                im = np.zeros((N, N, 3))
                scene(art, p).lay(im)
                row.append(np.clip(im, 0, 255).astype('uint8'))
        big = np.concatenate([np.pad(np.kron(r, np.ones((8, 8, 1), 'uint8')), ((0, 0), (0, 8), (0, 0))) for r in row], 1)
        Image.fromarray(big).save(out + 'look.png')
        one = np.concatenate([np.pad(r, ((0, 0), (0, 4), (0, 0))) for r in row], 1)
        Image.fromarray(np.kron(one, np.ones((2, 2, 1), 'uint8'))).save(out + 'look2.png')
        Image.fromarray(one).save(out + 'look1.png')
        print('luma', [round(float((r.astype(float) @ [0.299, 0.587, 0.114]).mean()), 1) for r in row])
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'window': ground()})
    pk.finish(problems, code)
